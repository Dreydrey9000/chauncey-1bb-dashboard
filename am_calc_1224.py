# AM 2026-12-24 calc — every number quoted in the brief, computed from THIS run's pulls
import json, csv, statistics
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime(2026, 12, 24, 12, 15, 0, tzinfo=timezone.utc)  # run clock ~7:15a ET

look = json.load(open(BASE / 'am_look_1224.json'))
look_pm = json.load(open(BASE / 'pm_look_1223.json'))
zern = json.load(open(BASE / 'am_zernio_1224.json'))

# ---- CSV (6:31a 12-24 snapshot) ----
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

# fresh overlay from Zernio (12-21..12-24)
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
    dt = datetime.fromisoformat(iso.replace('Z', '+00:00'))
    return (now_utc - dt).total_seconds() / 3600

print('================ FOUNDER (OFFICIAL_API: CSV 6:31a + Zernio 7:10a overlay) ================')

# DREY
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
last_feed = max(drey_feed, key=lambda r: r['ts'])
print('DREY last FEED post:', last_feed['ts'], last_feed['url'])
dark_days = (datetime(2026, 12, 24) - datetime.fromisoformat(last_feed['ts'][:10])).days
print('DREY dark days (incl today):', dark_days)

drey_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
dv = [val(r, 'views') for r in drey_dec_reels]
dc = [val(r, 'comments') for r in drey_dec_reels]
print('DREY Dec reels: n=%d median=%s total_comments=%d' % (len(dv), repr(statistics.median(dv)), sum(c or 0 for c in dc)))

drey_statics = [r for r in drey_feed if not r['is_reel_b']]
sv = [r['views_n'] for r in drey_statics if r['views_n'] is not None]
print('DREY statics all-history: n=%d median=%s' % (len(sv), repr(statistics.median(sv))))

drey_wed_stories = [r for r in rows if r['account'] == 'drey_ig' and r['date'] == '2026-12-23' and r['is_story']]
print('DREY Wed stories:', [(r['ts'][11:16], r['views_n'], r['comments_n']) for r in drey_wed_stories], 'sum_c=', sum(r['comments_n'] or 0 for r in drey_wed_stories))
drey_new_story = [r for r in rows if r['account'] == 'drey_ig' and r['date'] == '2026-12-24' and r['is_story']]
print('DREY 12-24 stories:', [(r['ts'][11:16], r['views_n'], r['comments_n']) for r in drey_new_story])

# KEVIN
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
kev_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in kev_dec_reels]
kc = [val(r, 'comments') for r in kev_dec_reels]
print('KEVIN Dec reels: n=%d median=%s total_comments=%d' % (len(kv), repr(statistics.median(kv)), sum(c or 0 for c in kc)))

kev_dec_statics = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
ksv = [val(r, 'views') for r in kev_dec_statics]
print('KEVIN Dec statics: n=%d median=%s' % (len(ksv), repr(statistics.median(ksv))))

conf = overlay.get('https://www.instagram.com/p/DhS1IJgCOaP/', {})
conf_v, conf_c = conf.get('views'), conf.get('comments')
med_ks = statistics.median(ksv)
print('KEVIN confession static DhS1IJgCOaP: %sv/%sc, age=%.1fh, ratio vs Dec statics median %s = %.2fx' % (
    conf_v, conf_c, ageh('2026-12-23T14:21:27Z'), repr(med_ks), conf_v / med_ks))
print('  (prior evening read: 969v/1c at 7.6h -> maturation +%dv)' % (conf_v - 969))

top_statics = sorted(kev_dec_statics, key=lambda r: -(val(r, 'views') or 0))[:5]
print('KEVIN top-5 Dec statics by views:')
for r in top_statics:
    print('   %s %sv/%dc | %s' % (r['date'], val(r, 'views'), val(r, 'comments') or 0, (r['content'] or '')[:50].replace(chr(10), ' ')))

print()
print('================ LOOKALIKES (PUBLIC_PROXY, this run ~7:05a ET) ================')

# BEDROS
b_rows = look['bedroskeuilian']['rows']
b_pm = {r['url']: r for r in look_pm['bedroskeuilian']['rows']}
ANA = 'https://www.instagram.com/reel/DhMGykmstiW/'   # 12-20 analogy reel
CONV = 'https://www.instagram.com/reel/DhQ8cgDMKOb/'  # 12-22 conviction reel
POD = 'https://www.instagram.com/reel/DhRWeJAO4Ie/'   # 12-23 podcast collab clip
b_other11 = [r['views'] for r in b_rows if r['url'] != ANA]
b_med = statistics.median(b_other11)
print('BEDROS other-11 Dec median: %s (n=%d)' % (repr(b_med), len(b_other11)))
for u, name in [(ANA, 'analogy 12-20'), (CONV, 'conviction 12-22'), (POD, 'podcast-collab 12-23')]:
    r = next(x for x in b_rows if x['url'] == u)
    p = b_pm.get(u, {})
    print('  %s: %sv/%sc (pm: %sv/%sc -> +%dv/%+dc) age=%.1fh' % (
        name, r['views'], r['comments'], p.get('views'), p.get('comments'),
        r['views'] - (p.get('views') or 0), (r['comments'] or 0) - (p.get('comments') or 0),
        ageh(r['date'])))
print('  podcast-collab ratio vs other-11 median: %.2fx' % (next(x for x in b_rows if x['url'] == POD)['views'] / b_med))
print('  conviction ratio vs other-11 median: %.2fx' % (next(x for x in b_rows if x['url'] == CONV)['views'] / b_med))
com_sorted = sorted([r['comments'] or 0 for r in b_rows], reverse=True)
print('  conviction comment rank: %dc = rank %d of 12 Dec reels' % (next(x for x in b_rows if x['url'] == CONV)['comments'], com_sorted.index(next(x for x in b_rows if x['url'] == CONV)['comments']) + 1))
print('  comment ranking (desc):', com_sorted)
sr = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhOXeCiMfO1/')
print('  12-21 story reel: %sv/%sc (pm %sv -> +%dv)' % (sr['views'], sr['comments'], b_pm.get(sr['url'], {}).get('views'), sr['views'] - b_pm.get(sr['url'], {}).get('views')))

# GERARD
g_rows = look['gerardadams']['rows']
g_pm = {r['url']: r for r in look_pm['gerardadams']['rows']}
ROOM = 'https://www.instagram.com/reel/DhN7c9ahtkE/'
PRES = 'https://www.instagram.com/reel/DhTNtHoh3-n/'
g_other11 = [r['views'] for r in g_rows if r['url'] != ROOM]
g_med = statistics.median(g_other11)
print('GERARD other-11 Dec median: %s (n=%d)' % (repr(g_med), len(g_other11)))
for u, name in [(ROOM, 'room 12-21'), (PRES, 'pressure 12-23')]:
    r = next(x for x in g_rows if x['url'] == u)
    p = g_pm.get(u, {})
    print('  %s: %sv/%sc (pm: %sv/%sc -> +%dv/%+dc) age=%.1fh' % (
        name, r['views'], r['comments'], p.get('views'), p.get('comments'),
        r['views'] - (p.get('views') or 0), (r['comments'] or 0) - (p.get('comments') or 0),
        ageh(r['date'])))
print('  room ratio vs other-11 median: %.2fx' % (next(x for x in g_rows if x['url'] == ROOM)['views'] / g_med))

# LIAM
l_rows = look['liamottley']['rows']
l_pm = {r['url']: r for r in look_pm['liamottley']['rows']}
GB = 'https://www.instagram.com/reel/DhGMBB1Njhl/'
l_dec = [r['views'] for r in l_rows if r['date'] >= '2026-12-01' and r['url'] != GB]
gb = next(x for x in l_rows if x['url'] == GB)
print('LIAM goodbye: %sv/%sc (pm: %sv/%sc -> +%dv) age=%.1fh; other-Dec median %s (n=%d) = %.2fx' % (
    gb['views'], gb['comments'], l_pm.get(GB, {}).get('views'), l_pm.get(GB, {}).get('comments'),
    gb['views'] - (l_pm.get(GB, {}).get('views') or 0), ageh(gb['date']),
    repr(statistics.median(l_dec)), len(l_dec), gb['views'] / statistics.median(l_dec)))
print('LIAM newest post:', l_rows[0]['date'][:16], '— nothing new since' if l_rows[0]['url'] == GB else '')

# ROWAN
rw_rows = look['rowancheung']['rows']
rw_dec = [r['views'] for r in rw_rows if r['date'] >= '2026-12-01']
rw_med = statistics.median(rw_dec)
top = max(rw_rows, key=lambda r: r['views'] if r['date'] >= '2026-12-01' else 0)
print('ROWAN Dec reels: n=%d median=%s; top = %s %sv/%sc = %.2fx; newest post %s' % (
    len(rw_dec), repr(rw_med), top['date'][:10], top['views'], top['comments'],
    top['views'] / rw_med, rw_rows[0]['date'][:16]))

# MELTZER
m_rows = look['davidmeltzer']['rows']
m_dec = [r['views'] for r in m_rows if r['date'] >= '2026-12-01']
m_med = statistics.median(m_dec)
m_top = max((r for r in m_rows if r['date'] >= '2026-12-01'), key=lambda r: r['views'])
print('MELTZER Dec reels: n=%d median=%s; top = %s %sv/%sc = %.2fx' % (
    len(m_dec), repr(m_med), m_top['date'][:10], m_top['views'], m_top['comments'], m_top['views'] / m_med))
young = [r for r in m_rows if ageh(r['date']) < 12]
print('MELTZER young (<12h):', [(r['date'][11:16], r['views'], r['comments'], 'age %.1fh' % ageh(r['date'])) for r in young])

print()
print('Christmas Eve note: Bedros podcast collab clip posted by bfmpod channel, collab-shared to his grid — 211,419v at 35.7h with zero self-filming.')
