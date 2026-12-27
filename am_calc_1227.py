# AM 2026-12-27 calc — every number quoted in the brief, computed from THIS run's pulls
# Sources: am_look_1227.json (5 profiles, ~7:05a ET), raw/am_zpull_1227.json (Zernio ~7:05a ET),
#          posts_all.csv (12-27 6:31a snapshot), am_look_1226.json (last DELIVERED brief's pull —
#          the 12-26 PM edition never delivered, so cross-run deltas use the 12-26 AM pull)
import json, csv, statistics, glob, os
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime(2026, 12, 27, 12, 15, 0, tzinfo=timezone.utc)  # run clock ~7:15a ET

look = json.load(open(BASE / 'am_look_1227.json'))
look_prev = json.load(open(BASE / 'am_look_1226.json'))
try:
    look_prev.update(json.load(open(BASE / 'am_look2_1226.json')))
except FileNotFoundError:
    pass
zern = json.load(open(glob.glob(str(BASE / 'raw' / '*.json'))[-1] if False else sorted(glob.glob(str(BASE / 'raw' / '*.json')), key=os.path.getmtime, reverse=True)[0]))['accounts']

# ---- CSV (12-27 6:31a snapshot) ----
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

# fresh overlay from Zernio (12-22..12-27)
overlay = {}
for acct, d in zern.items():
    for p in d['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay[p['url']] = p

def val(r, field):
    u = r['url']
    if u in overlay and overlay[u].get(field) is not None:
        return overlay[u][field]
    return r['views_n'] if field == 'views' else r['comments_n']

def ageh(iso):
    dt = datetime.fromisoformat(str(iso).replace('Z', '+00:00'))
    return (now_utc - dt).total_seconds() / 3600

print('================ FOUNDER (OFFICIAL_API: CSV 6:31a + Zernio ~7:05a overlay) ================')

# DREY
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
d_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
dv = [val(r, 'views') for r in d_dec_reels]
dc = [val(r, 'comments') for r in d_dec_reels]
d_med = statistics.median(dv)
print('DREY Dec reels: n=%d median=%s total_comments=%d' % (len(dv), repr(d_med), sum(c or 0 for c in dc)))

NEW_D = 'https://www.instagram.com/reel/DhavVGvhzX0/'
in_csv = [r for r in d_dec_reels if r['url'] == NEW_D]
print('DREY new reel in CSV 6:31a snapshot: %s' % bool(in_csv))
o = overlay.get(NEW_D, {})
print('DREY 12-26 confession reel: %sv/%sc likes=%s reach=%s age=%.1fh = %.2fx Dec median' % (
    o.get('views'), o.get('comments'), o.get('likes'), o.get('reach'), ageh(o.get('publishedAt')) if o else -1,
    (o.get('views') or 0) / d_med))
dv_sorted = sorted(dv, reverse=True)
print('  view rank among Dec reels: %d of %d' % (dv_sorted.index(o.get('views')) + 1, len(dv)))
# reels ever with comments (all history)
d_reels_all = [r for r in drey_feed if r['is_reel_b']]
d_commented = [r for r in d_reels_all if (val(r, 'comments') or 0) > 0]
print('DREY reels ever with comments: n=%d' % len(d_commented))
# dark streak check
d_feed_before = [r for r in drey_feed if r['date'] < '2026-12-26']
print('DREY prior last feed post: %s %s' % (max(d_feed_before, key=lambda r: r['ts'])['ts'], max(d_feed_before, key=lambda r: r['ts'])['url']))
# Drey stories today
d_stories = [p for p in zern['drey_ig']['posts'] if '/stories/' in p['url'] and p['publishedAt'].startswith('2026-12-27')]
print('DREY stories 12-27: %s' % [(p['publishedAt'][11:16], p['views'], p['comments']) for p in d_stories])

print()

# KEVIN
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
k_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
k_dec_stats = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in k_dec_reels]
ksv = [val(r, 'views') for r in k_dec_stats]
k_med_r = statistics.median(kv)
k_med_s = statistics.median(ksv)
print('KEVIN Dec reels: n=%d median=%s | Dec statics: n=%d median=%s' % (len(kv), repr(k_med_r), len(ksv), repr(k_med_s)))

NEW_K_R = 'https://www.instagram.com/reel/DhayhUWSv2E/'
NEW_K_S = 'https://www.instagram.com/p/DhbG1t5EWtJ/'
for u, label, med in [(NEW_K_R, '12-26 Tesla/brand TEACHING reel', k_med_r), (NEW_K_S, '12-26 Christmas PEOPLE static', k_med_s)]:
    o = overlay.get(u, {})
    print('KEVIN %s: %sv/%sc likes=%s reach=%s age=%.1fh = %.2fx median' % (
        label, o.get('views'), o.get('comments'), o.get('likes'), o.get('reach'),
        ageh(o.get('publishedAt')) if o else -1, (o.get('views') or 0) / med))
ks_sorted = sorted(ksv, reverse=True)
o = overlay.get(NEW_K_S, {})
print('  static view rank among Dec statics: %d of %d' % (ks_sorted.index(o.get('views')) + 1, len(ksv)))
# statics leaders for context
print('  Dec statics leaders:', [(r['url'].rsplit('/', 2)[-2], val(r, 'views')) for r in sorted(k_dec_stats, key=lambda r: val(r, 'views'), reverse=True)[:4]])
# 12-24 reel final recheck
o24 = overlay.get('https://www.instagram.com/reel/DhVlPJMycaO/', {})
print('KEVIN 12-24 reel (final): %sv/%sc' % (o24.get('views'), o24.get('comments')))
k_stories = [p for p in zern['kevin_ig']['posts'] if '/stories/' in p['url'] and p['publishedAt'].startswith('2026-12-27')]
print('KEVIN stories 12-27: %s' % [(p['publishedAt'][11:16], p['views'], p['comments']) for p in k_stories])

print()
print('================ LOOKALIKES (PUBLIC_PROXY, this run ~7:05a ET; prev = 12-26 AM pull) ================')

# BEDROS
b_rows = look['bedroskeuilian']['rows']
b_prev = {r['url']: r for r in look_prev['bedroskeuilian']['rows']}
b_med = statistics.median([r['views'] for r in b_rows])
b_new = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhbqKl7gUZ4/')
b_christ = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhYaxXeMmI8/')
b_conv = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhQ8cgDMKOb/')
print('BEDROS 12-reel median: %s' % repr(b_med))
print('  NEW repost 12-27 00:39Z (7:39p ET 12-26): %sv/%sc age=%.1fh (young)' % (b_new['views'], b_new['comments'], ageh(b_new['date'])))
print('  christmas 12-25: %sv/%sc (12-26 AM: %sv/%sc -> +%dv/+%dc) = %.2fx median' % (
    b_christ['views'], b_christ['comments'], b_prev.get(b_christ['url'], {}).get('views'), b_prev.get(b_christ['url'], {}).get('comments'),
    b_christ['views'] - (b_prev.get(b_christ['url'], {}).get('views') or 0), (b_christ['comments'] or 0) - (b_prev.get(b_christ['url'], {}).get('comments') or 0),
    b_christ['views'] / b_med))
print('  conviction 12-22: %sv/%sc (12-26 AM: %sv/%sc)' % (b_conv['views'], b_conv['comments'], b_prev.get(b_conv['url'], {}).get('views'), b_prev.get(b_conv['url'], {}).get('comments')))
bc_sorted = sorted([(r['comments'] or 0, r['url'].rsplit('/', 2)[-2]) for r in b_rows], reverse=True)
print('  comment ranking (desc):', bc_sorted[:4])

# GERARD
g_rows = look['gerardadams']['rows']
g_prev = {r['url']: r for r in look_prev['gerardadams']['rows']}
g_med = statistics.median([r['views'] for r in g_rows])
g_christ = next(x for x in g_rows if x['url'] == 'https://www.instagram.com/reel/DhYVIypz5F3/')
g_room = next(x for x in g_rows if x['url'] == 'https://www.instagram.com/reel/DhN7c9ahtkE/')
print('GERARD 12-reel median: %s' % repr(g_med))
print('  christmas 12-25 17:45Z: %sv/%sc (12-26 AM: %sv/%sc -> +%dv/+%dc) age=%.1fh = %.2fx median' % (
    g_christ['views'], g_christ['comments'], g_prev.get(g_christ['url'], {}).get('views'), g_prev.get(g_christ['url'], {}).get('comments'),
    g_christ['views'] - (g_prev.get(g_christ['url'], {}).get('views') or 0), (g_christ['comments'] or 0) - (g_prev.get(g_christ['url'], {}).get('comments') or 0),
    ageh(g_christ['date']), g_christ['views'] / g_med))
gv_sorted = sorted([r['views'] for r in g_rows], reverse=True)
gc_sorted = sorted([(r['comments'] or 0) for r in g_rows], reverse=True)
print('  christmas rank: views %d of 12, comments %d of 12' % (gv_sorted.index(g_christ['views']) + 1, gc_sorted.index(g_christ['comments']) + 1))
print('  room reel: %sv/%sc' % (g_room['views'], g_room['comments']))

# MELTZER
m_rows = look['davidmeltzer']['rows']
m_prev = {r['url']: r for r in look_prev['davidmeltzer']['rows']}
m_med = statistics.median([r['views'] for r in m_rows])
m_luck = next(x for x in m_rows if x['url'] == 'https://www.instagram.com/reel/DhX8ZH3JdjA/')
m_evening = next(x for x in m_rows if x['url'] == 'https://www.instagram.com/reel/DhY6Hx7zHvn/')
print('MELTZER 12-reel median: %s' % repr(m_med))
print('  luck 12-25: %sv/%sc (12-26 AM: %sv/%sc -> +%dv/+%dc) = %.2fx median' % (
    m_luck['views'], m_luck['comments'], m_prev.get(m_luck['url'], {}).get('views'), m_prev.get(m_luck['url'], {}).get('comments'),
    m_luck['views'] - (m_prev.get(m_luck['url'], {}).get('views') or 0), (m_luck['comments'] or 0) - (m_prev.get(m_luck['url'], {}).get('comments') or 0),
    m_luck['views'] / m_med))
m26 = [r for r in m_rows if r['date'] >= '2026-12-26']
print('  posts since 12-26: %d; newest: %s %sv/%sc' % (len(m26), m_rows[0]['date'][:16], m_rows[0]['views'], m_rows[0]['comments']))
print('  evening follow-up: %sv/%sc' % (m_evening['views'], m_evening['comments']))

# LIAM
l_rows = look['liamottley']['rows']
l_prev = {r['url']: r for r in look_prev['liamottley']['rows']}
l_med = statistics.median([r['views'] for r in l_rows])
l_gb = next(x for x in l_rows if x['url'] == 'https://www.instagram.com/reel/DhGMBB1Njhl/')
print('LIAM median: %s | goodbye: %sv/%sc (12-26 AM: %sv/%sc -> +%dv) = %.2fx' % (
    repr(l_med), l_gb['views'], l_gb['comments'], l_prev.get(l_gb['url'], {}).get('views'), l_prev.get(l_gb['url'], {}).get('comments'),
    l_gb['views'] - (l_prev.get(l_gb['url'], {}).get('views') or 0), l_gb['views'] / l_med))

# ROWAN
r_rows = look['rowancheung']['rows']
r_prev = {r['url']: r for r in look_prev['rowancheung']['rows']}
ro = r_rows[0]
print('ROWAN newest: %s %sv/%sc (12-26 AM: %sv) — quiet since 12-21' % (ro['date'][:16], ro['views'], ro['comments'], r_prev.get(ro['url'], {}).get('views')))

print()
print('now_utc used: %s' % now_utc.isoformat())
