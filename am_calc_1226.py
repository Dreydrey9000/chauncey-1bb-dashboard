# AM 2026-12-26 calc — every number quoted in the brief, computed from THIS run's pulls
# Sources: am_look_1226.json (bedros/gerard/liam, ~7:05a), am_look2_1226.json (rowan/meltzer, ~7:10a),
#          raw/am_zernio_1226.json (Zernio REST ~7:05a), posts_all.csv (12-26 6:31a snapshot),
#          am_tr_1226.json (bedros+gerard transcripts), am_tr_meltzer_1226.json, am_tr_1223.json (liam prior pull)
import json, csv, statistics
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime(2026, 12, 26, 12, 10, 0, tzinfo=timezone.utc)  # run clock ~7:10a ET

look = json.load(open(BASE / 'am_look_1226.json'))
look2 = json.load(open(BASE / 'am_look2_1226.json'))
look_pm = json.load(open(BASE / 'pm_look_1225.json'))
zern = json.load(open(BASE / 'raw' / 'am_zernio_1226.json'))['accounts']

# ---- CSV (6:31a 12-26 snapshot) ----
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

# fresh overlay from Zernio (12-21..12-26)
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
last_feed = max(drey_feed, key=lambda r: r['ts'])
last_dt = datetime.fromisoformat(last_feed['ts'].replace('Z', '+00:00'))
print('DREY last FEED post: %s | dark_hours=%.1f' % (last_feed['ts'], (now_utc - last_dt).total_seconds() / 3600))

drey_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
dv = [val(r, 'views') for r in drey_dec_reels]
dc = [val(r, 'comments') for r in drey_dec_reels]
print('DREY Dec reels: n=%d median=%s total_comments=%d' % (len(dv), repr(statistics.median(dv)), sum(c or 0 for c in dc)))

drey_statics = [r for r in drey_feed if not r['is_reel_b']]
sv = [r['views_n'] for r in drey_statics if r['views_n'] is not None]
print('DREY statics all-history: n=%d median=%s' % (len(sv), repr(statistics.median(sv))))

# Drey stories today (12-26) — from Zernio pull
d_stories = [p for p in zern['drey_ig']['posts'] if '/stories/' in p['url'] and p['publishedAt'].startswith('2026-12-26')]
print('DREY stories 12-26: %s' % [(p['publishedAt'][11:16], p['views'], p['comments']) for p in d_stories])

# KEVIN
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
kev_last = max(kev_feed, key=lambda r: r['ts'])
kev_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in kev_dec_reels]
kc = [val(r, 'comments') for r in kev_dec_reels]
print('KEVIN Dec reels: n=%d median=%s total_comments=%d' % (len(kv), repr(statistics.median(kv)), sum(c or 0 for c in kc)))

kev_dec_statics = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
ksv = [val(r, 'views') for r in kev_dec_statics]
print('KEVIN Dec statics: n=%d median=%s' % (len(ksv), repr(statistics.median(ksv))))

# graded post finals: 12-24 reel DhVlPJMycaO, 12-23 confession static DhS1IJgCOaP
for u, name in [
    ('https://www.instagram.com/reel/DhVlPJMycaO/', 'KEVIN 12-24 masc/fem reel (final, mark was 11:01a today)'),
    ('https://www.instagram.com/p/DhS1IJgCOaP/', 'KEVIN 12-23 confession static (final, mark was 9:21a today)'),
]:
    o = overlay.get(u, {})
    print('  %s: %sv/%sc  age=%.1fh' % (name, o.get('views'), o.get('comments'), ageh(o.get('publishedAt')) if o else -1))
    if u.endswith('DhVlPJMycaO/'):
        m = statistics.median(kv)
        print('    vs Dec reels median %s = %.2fx -> %s' % (repr(m), o.get('views') / m, 'MISS' if (o.get('views') or 0) <= m else 'BEAT'))
    else:
        m = statistics.median(ksv)
        print('    vs Dec statics median %s = %.2fx -> %s' % (repr(m), o.get('views') / m, 'BEAT' if (o.get('views') or 0) > m else 'MISS'))

# Kevin stories today
k_stories = [p for p in zern['kevin_ig']['posts'] if '/stories/' in p['url'] and p['publishedAt'].startswith('2026-12-26')]
print('KEVIN stories 12-26: %s' % [(p['publishedAt'][11:16], p['views'], p['comments']) for p in k_stories])
print('KEVIN last FEED post:', kev_last['ts'], kev_last['url'])

print()
print('================ LOOKALIKES (PUBLIC_PROXY, this run ~7:05a ET) ================')

# BEDROS
b_rows = look['bedroskeuilian']['rows']
b_pm = {r['url']: r for r in look_pm['bedroskeuilian']['rows']}
b_med = statistics.median([r['views'] for r in b_rows])
b_christmas = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhYaxXeMmI8/')
b_morning = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhWCLRWMA_P/')
b_conv = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhQ8cgDMKOb/')
print('BEDROS 12-reel median: %s' % repr(b_med))
print('  christmas 12-25 18:26Z: %sv/%sc (pm: %sv/%sc -> +%dv/+%dc overnight) age=%.1fh = %.2fx median' % (
    b_christmas['views'], b_christmas['comments'], b_pm.get(b_christmas['url'], {}).get('views'), b_pm.get(b_christmas['url'], {}).get('comments'),
    b_christmas['views'] - (b_pm.get(b_christmas['url'], {}).get('views') or 0), (b_christmas['comments'] or 0) - (b_pm.get(b_christmas['url'], {}).get('comments') or 0),
    ageh(b_christmas['date']), b_christmas['views'] / b_med))
print('  morning-discipline 12-24: %sv/%sc (pm %sv -> +%dv)' % (b_morning['views'], b_morning['comments'], b_pm.get(b_morning['url'], {}).get('views'), b_morning['views'] - (b_pm.get(b_morning['url'], {}).get('views') or 0)))
print('  conviction 12-22: %sv/%sc (pm %sv -> +%dv)' % (b_conv['views'], b_conv['comments'], b_pm.get(b_conv['url'], {}).get('views'), b_conv['views'] - (b_pm.get(b_conv['url'], {}).get('views') or 0)))
v_sorted = sorted([r['views'] for r in b_rows], reverse=True)
print('  christmas view rank: %d of 12' % (v_sorted.index(b_christmas['views']) + 1))
com_sorted = sorted([(r['comments'] or 0, r['date'][:10]) for r in b_rows], reverse=True)
print('  comment ranking (desc):', com_sorted[:5])
print('  BEDROS newest post:', b_rows[0]['date'][:16], b_rows[0]['url'])
b_dec = [r for r in b_rows if r['date'] >= '2026-12-01']
print('  BEDROS Dec reels count: %d (since 12-09)' % len(b_dec))

# GERARD
g_rows = look['gerardadams']['rows']
g_pm = {r['url']: r for r in look_pm['gerardadams']['rows']}
g_med = statistics.median([r['views'] for r in g_rows])
g_new = next(x for x in g_rows if x['url'] == 'https://www.instagram.com/reel/DhYVIypz5F3/')
g_room = next(x for x in g_rows if x['url'] == 'https://www.instagram.com/reel/DhN7c9ahtkE/')
print('GERARD 12-reel median: %s' % repr(g_med))
print('  christmas-dance 12-25 17:37Z: %sv/%sc (pm: %sv/%sc -> +%dv/+%dc) age=%.1fh' % (
    g_new['views'], g_new['comments'], g_pm.get(g_new['url'], {}).get('views'), g_pm.get(g_new['url'], {}).get('comments'),
    g_new['views'] - (g_pm.get(g_new['url'], {}).get('views') or 0), (g_new['comments'] or 0) - (g_pm.get(g_new['url'], {}).get('comments') or 0), ageh(g_new['date'])))
print('  room 12-21: %sv/%sc (pm %sv -> +%dv)' % (g_room['views'], g_room['comments'], g_pm.get(g_room['url'], {}).get('views'), g_room['views'] - (g_pm.get(g_room['url'], {}).get('views') or 0)))
gv_sorted = sorted([r['views'] for r in g_rows], reverse=True)
print('  room view rank: %d of 12' % (gv_sorted.index(g_room['views']) + 1))
print('  GERARD newest post:', g_rows[0]['date'][:16], g_rows[0]['url'])

# LIAM
l_rows = look['liamottley']['rows']
l_pm = {r['url']: r for r in look_pm['liamottley']['liamottley']['rows']} if False else {r['url']: r for r in look_pm['liamottley']['rows']}
l_med = statistics.median([r['views'] for r in l_rows])
GB = 'https://www.instagram.com/reel/DhGMBB1Njhl/'
gb = next(x for x in l_rows if x['url'] == GB)
print('LIAM 12-reel median: %s' % repr(l_med))
print('LIAM goodbye 12-18: %sv/%sc (pm: %sv/%sc -> +%dv/+%dc) age=%.1fh = %.2fx median' % (
    gb['views'], gb['comments'], l_pm.get(GB, {}).get('views'), l_pm.get(GB, {}).get('comments'),
    gb['views'] - (l_pm.get(GB, {}).get('views') or 0), (gb['comments'] or 0) - (l_pm.get(GB, {}).get('comments') or 0),
    ageh(gb['date']), gb['views'] / l_med))
print('LIAM newest post:', l_rows[0]['date'][:16], l_rows[0]['url'])
print('LIAM reel count Dec: %d' % len([r for r in l_rows if r['date'] >= '2026-12-01']))

# ROWAN (contrast)
ro_rows = look2['rowancheung']['rows']
ro_new = ro_rows[0]
print('ROWAN newest: %s %sv/%sc (%s) — quiet since 12-21' % (ro_new['date'][:16], ro_new['views'], ro_new['comments'], ro_new['url']))

# MELTZER
m_rows = look2['davidmeltzer']['rows']
m_pm = {r['url']: r for r in look_pm['davidmeltzer']['rows']}
m_med = statistics.median([r['views'] for r in m_rows])
m_luck = next(x for x in m_rows if x['url'] == 'https://www.instagram.com/reel/DhX8ZH3JdjA/')
m_evening = next(x for x in m_rows if x['url'] == 'https://www.instagram.com/reel/DhY6Hx7zHvn/')
print('MELTZER 12-reel median: %s' % repr(m_med))
print('  luck 12-25 14:00Z (9:01a ET): %sv/%sc (pm: %sv/%sc -> +%dv/+%dc) age=%.1fh = %.2fx median' % (
    m_luck['views'], m_luck['comments'], m_pm.get(m_luck['url'], {}).get('views'), m_pm.get(m_luck['url'], {}).get('comments'),
    m_luck['views'] - (m_pm.get(m_luck['url'], {}).get('views') or 0), (m_luck['comments'] or 0) - (m_pm.get(m_luck['url'], {}).get('comments') or 0),
    ageh(m_luck['date']), m_luck['views'] / m_med))
print('  evening 12-25 23:00Z (6:01p ET): %sv/%sc (pm: %sv/%sc -> +%dv) age=%.1fh' % (
    m_evening['views'], m_evening['comments'], m_pm.get(m_evening['url'], {}).get('views'), m_pm.get(m_evening['url'], {}).get('comments'),
    m_evening['views'] - (m_pm.get(m_evening['url'], {}).get('views') or 0), ageh(m_evening['date'])))
mv_sorted = sorted([r['views'] for r in m_rows], reverse=True)
print('  luck view rank: %d of 12 (excluding 2024 viral oldies, rank among 2026: %d of 10)' % (
    mv_sorted.index(m_luck['views']) + 1, sorted([r['views'] for r in m_rows if r['date'] >= '2026'], reverse=True).index(m_luck['views']) + 1))
print('  MELTZER reels 12-21..25: %d (daily cadence)' % len([r for r in m_rows if r['date'] >= '2026-12-21']))

print()
print('now_utc used: %s' % now_utc.isoformat())
