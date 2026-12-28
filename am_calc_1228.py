# AM 2026-12-28 calc — every number quoted in the brief, computed from THIS run's pulls
# Sources: am_look_1228.json (5 profiles, ~7:07a ET), raw/am_zern_1228.json (Zernio ~7:05a ET),
#          posts_all.csv (12-28 6:31a snapshot), pm_look_1227.json + raw/pm_zern_1227.json (last evening's pull),
#          am_look_1227.json + am_tr_1227.json (yesterday morning, for cross-run deltas + Gerard duration)
import json, csv, statistics
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
now_utc = datetime.now(timezone.utc)

look = json.load(open(BASE / 'am_look_1228.json'))
look_pm = json.load(open(BASE / 'pm_look_1227.json'))
look_am27 = json.load(open(BASE / 'am_look_1227.json'))
zern = json.load(open(BASE / 'raw' / 'am_zern_1228.json'))['accounts']
zern_pm = json.load(open(BASE / 'raw' / 'pm_zern_1227.json'))['accounts']

rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

overlay = {}
for acct, d in zern.items():
    for p in d['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay[p['url']] = p
overlay_pm = {}
for acct, d in zern_pm.items():
    for p in d['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay_pm[p['url']] = p

def val(r, field):
    u = r['url']
    if u in overlay and overlay[u].get(field) is not None:
        return overlay[u][field]
    return r['views_n'] if field == 'views' else r['comments_n']

def ageh(iso):
    dt = datetime.fromisoformat(str(iso).replace('Z', '+00:00'))
    return (now_utc - dt).total_seconds() / 3600

def row_by_url(u):
    for d in look.values():
        for r in d['rows']:
            if r['url'] == u:
                return r
    raise KeyError(u)

print('now_utc used: %s' % now_utc.isoformat())
print('================ FOUNDER (OFFICIAL_API: CSV 6:31a + Zernio ~7:05a overlay) ================')

# ---- DREY ----
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
d_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
dv = [val(r, 'views') for r in d_dec_reels]
dc = [val(r, 'comments') for r in d_dec_reels]
d_med = statistics.median(dv)
print('DREY Dec reels: n=%d median=%s' % (len(dv), repr(d_med)))

Q = 'https://www.instagram.com/reel/DhdUKjsBYHL/'   # 12-27 question reel (series day 2)
C = 'https://www.instagram.com/reel/DhavVGvhzX0/'   # 12-26 confession (series day 1)
oq, oc = overlay.get(Q, {}), overlay.get(C, {})
print('DREY 12-27 question reel: %sv/%sc/%sl reach=%s age=%.1fh = %.2fx median' % (
    oq.get('views'), oq.get('comments'), oq.get('likes'), oq.get('reach'), ageh(oq.get('publishedAt')), (oq.get('views') or 0) / d_med))
print('   caption: %r' % oq.get('content', '')[:130])
print('   last evening (pm_zern 6:05p): %sv/%sc -> overnight +%dv/+%dc' % (
    overlay_pm.get(Q, {}).get('views'), overlay_pm.get(Q, {}).get('comments'),
    oq.get('views') - (overlay_pm.get(Q, {}).get('views') or 0),
    (oq.get('comments') or 0) - (overlay_pm.get(Q, {}).get('comments') or 0)))
dv_sorted = sorted(dv, reverse=True)
print('   view rank: %d of %d' % (dv_sorted.index(oq.get('views')) + 1, len(dv)))
print('DREY 12-26 confession: %sv/%sc age=%.1fh rank %d of %d (yesterday pm: %sv)' % (
    oc.get('views'), oc.get('comments'), ageh(oc.get('publishedAt')),
    dv_sorted.index(oc.get('views')) + 1, len(dv), overlay_pm.get(C, {}).get('views')))
d_com = [r for r in d_dec_reels if (val(r, 'comments') or 0) > 0]
print('DREY Dec reels with comments: n=%d of %d (urls: %s)' % (
    len(d_com), len(d_dec_reels), [r['url'].rsplit('/', 2)[-2] for r in d_com]))
# all-time ever-commented reels (overlay only covers 12-23..28)
d_reels_all = [r for r in drey_feed if r['is_reel_b']]
d_comm_all = [r for r in d_reels_all if (val(r, 'comments') or 0) > 0]
print('DREY reels EVER with comments: n=%d' % len(d_comm_all))
print('DREY series compounding: day2 %sv at %.1fh vs day1 %sv at %.1fh' % (
    oq.get('views'), ageh(oq.get('publishedAt')), oc.get('views'), ageh(oc.get('publishedAt'))))
# stories today + dark check
d_today = [p for p in zern['drey_ig']['posts'] if str(p['publishedAt']).startswith('2026-12-28')]
print('DREY posts 12-28 so far: %s' % [(str(p['publishedAt'])[11:16], p['views'], p['comments'], 'story' if '/stories/' in (p['url'] or '') else 'feed') for p in d_today])

print()

# ---- KEVIN ----
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
k_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
k_dec_stats = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in k_dec_reels]
ksv = [val(r, 'views') for r in k_dec_stats]
k_med_r, k_med_s = statistics.median(kv), statistics.median(ksv)
print('KEVIN Dec reels: n=%d median=%s | Dec statics: n=%d median=%s' % (len(kv), repr(k_med_r), len(ksv), repr(k_med_s)))

T = 'https://www.instagram.com/reel/DhayhUWSv2E/'   # 12-26 Tesla teaching reel
X = 'https://www.instagram.com/p/DhbG1t5EWtJ/'      # 12-26 Christmas people static
ot, ox = overlay.get(T, {}), overlay.get(X, {})
print('KEVIN Tesla reel: %sv/%sc age=%.1fh = %.2fx reels median (mark >431 @48h)' % (
    ot.get('views'), ot.get('comments'), ageh(ot.get('publishedAt')), (ot.get('views') or 0) / k_med_r))
print('KEVIN Christmas static: %sv/%sc/%sl age=%.1fh = %.2fx statics median (mark >1,686 @48h)' % (
    ox.get('views'), ox.get('comments'), ox.get('likes'), ageh(ox.get('publishedAt')), (ox.get('views') or 0) / k_med_s))
ks_sorted = sorted(ksv, reverse=True)
print('   static rank: %d of %d' % (ks_sorted.index(ox.get('views')) + 1, len(ksv)))
print('   Dec statics leaders:', [(r['url'].rsplit('/', 2)[-2], val(r, 'views'), val(r, 'comments')) for r in sorted(k_dec_stats, key=lambda r: val(r, 'views'), reverse=True)[:3]])
k_com = [r for r in k_dec_reels if (val(r, 'comments') or 0) > 0]
print('KEVIN Dec reels with comments: n=%d of %d, %d comments total' % (
    len(k_com), len(k_dec_reels), sum(val(r, 'comments') or 0 for r in k_dec_reels)))
# 11-04 room reel comment king (CSV, all-time)
k_room1104 = [r for r in kev_feed if r['is_reel_b'] and 'DdU' in str(r['url'])]
room_king = sorted([r for r in kev_feed if r['is_reel_b']], key=lambda r: val(r, 'comments') or 0, reverse=True)[0]
print('KEVIN comment king reel (all-time): %s %sv/%dc' % (room_king['url'].rsplit('/', 2)[-2], val(room_king, 'views'), val(room_king, 'comments')))
print('KEVIN newest post: %s %sv/%sc' % (str(zern['kevin_ig']['posts'][0]['publishedAt'])[:16], zern['kevin_ig']['posts'][0]['views'], zern['kevin_ig']['posts'][0]['comments']))

print()
print('================ LOOKALIKES (PUBLIC_PROXY, this run ~7:07a ET; prev = pm 6:05p ET last evening) ================')

# LIAM
l_rows = look['liamottley']['rows']
l_pm = {r['url']: r for r in look_pm['liamottley']['rows']}
l_gb = row_by_url('https://www.instagram.com/reel/DhGMBB1Njhl/')
l_med = statistics.median([r['views'] for r in l_rows])
lv_sorted = sorted([r['views'] for r in l_rows], reverse=True)
lc_sorted = sorted([r['comments'] or 0 for r in l_rows], reverse=True)
dark_h = (now_utc - datetime.fromisoformat(l_rows[0]['date'].replace('Z', '+00:00'))).total_seconds() / 3600
print('LIAM 12-reel median: %s' % repr(l_med))
print('  goodbye: %sv/%sc/%sl age=%.1fh = %.2fx median | views rank %d of 12, comments rank %d of 12' % (
    l_gb['views'], l_gb['comments'], l_gb['likes'], dark_h, l_gb['views'] / l_med,
    lv_sorted.index(l_gb['views']) + 1, lc_sorted.index(l_gb['comments'] or 0) + 1))
print('  vs last evening %sv (+%dv), vs yesterday morning %sv' % (
    l_pm.get(l_gb['url'], {}).get('views'), l_gb['views'] - (l_pm.get(l_gb['url'], {}).get('views') or 0),
    [r for r in look_am27['liamottley']['rows'] if r['url'] == l_gb['url']][0]['views']))
print('  dark: %.1f days since newest (%s)' % (dark_h / 24, l_rows[0]['date'][:16]))
tr = json.load(open(BASE / 'am_tr_1228.json'))
import re as _re
tr_raw = tr['liam_goodbye']['raw'] or ''
m_t = _re.search(r'"title":\s*"([^"]*)"', tr_raw)
m_d = _re.search(r'"duration":\s*([0-9.]+)', tr_raw)
print('  transcript: title=%r duration=%ss' % (m_t.group(1) if m_t else None, m_d.group(1) if m_d else None))

# GERARD
g_rows = look['gerardadams']['rows']
g_pm = {r['url']: r for r in look_pm['gerardadams']['rows']}
g_dance = row_by_url('https://www.instagram.com/reel/DhYVIypz5F3/')
g_med = statistics.median([r['views'] for r in g_rows])
gv_sorted = sorted([r['views'] for r in g_rows], reverse=True)
gc_sorted = sorted([r['comments'] or 0 for r in g_rows], reverse=True)
print('GERARD median: %s' % repr(g_med))
print('  dance: %sv/%sc = %.2fx median, views rank %d of 12, comments rank %d of 12; vs last evening %sv (+%dv)' % (
    g_dance['views'], g_dance['comments'], g_dance['views'] / g_med,
    gv_sorted.index(g_dance['views']) + 1, gc_sorted.index(g_dance['comments'] or 0) + 1,
    g_pm.get(g_dance['url'], {}).get('views'), g_dance['views'] - (g_pm.get(g_dance['url'], {}).get('views') or 0)))
tr27 = json.load(open(BASE / 'am_tr_1227.json'))
gd = json.loads(tr27['gerard_dance']['raw']) if 'gerard_dance' in tr27 else {}
print('  dance duration (yesterday transcript): %s' % gd.get('duration'))
print('  newest gerard post: %s' % g_rows[0]['date'][:16])

# BEDROS
b_rows = look['bedroskeuilian']['rows']
b_pm = {r['url']: r for r in look_pm['bedroskeuilian']['rows']}
b_med = statistics.median([r['views'] for r in b_rows])
b_rep = row_by_url('https://www.instagram.com/reel/DhbqKl7gUZ4/')
b_christ = row_by_url('https://www.instagram.com/reel/DhYaxXeMmI8/')
print('BEDROS median: %s' % repr(b_med))
print('  repost: %sv/%sc age=%.1fh (last evening %sv/%sc -> +%dv/+%dc)' % (
    b_rep['views'], b_rep['comments'], ageh(b_rep['date']),
    b_pm.get(b_rep['url'], {}).get('views'), b_pm.get(b_rep['url'], {}).get('comments'),
    b_rep['views'] - (b_pm.get(b_rep['url'], {}).get('views') or 0),
    (b_rep['comments'] or 0) - (b_pm.get(b_rep['url'], {}).get('comments') or 0)))
rate = b_rep['comments'] / b_rep['views']
big_max = max(r['comments'] / r['views'] for r in b_rows if r['views'] >= 200000)
bv_sorted = sorted([r['views'] for r in b_rows], reverse=True)
print('  repost comment rate: %.3f%% vs %.3f%% max on 200k+ originals; views rank %d of 12' % (
    rate * 100, big_max * 100, bv_sorted.index(b_rep['views']) + 1))
print('  christmas: %sv/%sc (last evening %sv/%sc)' % (
    b_christ['views'], b_christ['comments'],
    b_pm.get(b_christ['url'], {}).get('views'), b_pm.get(b_christ['url'], {}).get('comments')))
print('  newest bedros post: %s' % b_rows[0]['date'][:16])

# MELTZER
m_rows = look['davidmeltzer']['rows']
m_pm = {r['url']: r for r in look_pm['davidmeltzer']['rows']}
m_med = statistics.median([r['views'] for r in m_rows])
print('MELTZER median: %s n=%d' % (repr(m_med), len(m_rows)))
for r in m_rows[:4]:
    pm_v = m_pm.get(r['url'], {}).get('views')
    print('  %s %sv/%sc (last evening: %s)' % (r['date'][:16], r['views'], r['comments'], pm_v if pm_v is not None else 'not-in-pull'))
m_since = [r for r in m_rows if r['date'] >= '2026-12-23']
print('  posts since 12-23: %d; below-median among them: %d' % (
    len(m_since), len([r for r in m_since if r['views'] < m_med])))

# ROWAN
r_row = look['rowancheung']['rows'][0]
print('ROWAN newest: %s %sv/%sc (last evening: %sv)' % (
    r_row['date'][:16], r_row['views'], r_row['comments'],
    {r['url']: r for r in look_pm['rowancheung']['rows']}.get(r_row['url'], {}).get('views')))
