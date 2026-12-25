# AM 2026-12-25 calc — every number quoted in the brief, computed from THIS run's pulls
import json, csv, statistics
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime(2026, 12, 25, 12, 15, 0, tzinfo=timezone.utc)  # run clock ~7:15a ET

look = json.load(open(BASE / 'am_look_1225.json'))
look_pm = json.load(open(BASE / 'pm_look_1224.json'))
zern = json.load(open(BASE / 'am_zernio_1225.json'))

# ---- CSV (6:31a 12-25 snapshot) ----
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

# fresh overlay from Zernio (12-21..12-25)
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
print('DREY last FEED post:', last_feed['ts'], last_feed['url'], '| content:', (last_feed['content'] or '')[:60].replace(chr(10), ' '))
last_dt = datetime.fromisoformat(last_feed['ts'].replace('Z', '+00:00'))
dark_days = (datetime(2026, 12, 25, tzinfo=timezone.utc) - last_dt).total_seconds() / 86400
print('DREY hours since last feed post: %.1f' % dark_days)

drey_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
dv = [val(r, 'views') for r in drey_dec_reels]
dc = [val(r, 'comments') for r in drey_dec_reels]
print('DREY Dec reels: n=%d median=%s total_comments=%d' % (len(dv), repr(statistics.median(dv)), sum(c or 0 for c in dc)))

drey_statics = [r for r in drey_feed if not r['is_reel_b']]
sv = [r['views_n'] for r in drey_statics if r['views_n'] is not None]
print('DREY statics all-history: n=%d median=%s' % (len(sv), repr(statistics.median(sv))))

drey_dec_statics = [r for r in drey_statics if r['date'] >= '2026-12-01']
dsv = [r['views_n'] for r in drey_dec_statics if r['views_n'] is not None]
print('DREY Dec statics: n=%d median=%s' % (len(dsv), repr(statistics.median(dsv))) if dsv else 'DREY Dec statics: none')
for r in drey_dec_statics:
    print('   ', r['date'], r['ts'][11:16], 'v=%s c=%s' % (val(r, 'views'), val(r, 'comments')), (r['content'] or '')[:50].replace(chr(10), ' '))

drey_recent_stories = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-23' and r['is_story']]
print('DREY stories 12-23..25:', [(r['date'], r['ts'][11:16], r['views_n'], r['comments_n']) for r in drey_recent_stories])

# confession static (12-23 DhS1IJgCOaP) maturation
conf = overlay.get('https://www.instagram.com/p/DhS1IJgCOaP/', {})
print('DREY confession-repost static DhS1IJgCOaP:', conf.get('views'), 'v /', conf.get('comments'), 'c (overlay)')

# KEVIN
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
kev_last = max(kev_feed, key=lambda r: r['ts'])
print('KEVIN last FEED post:', kev_last['ts'], kev_last['url'], '| content:', (kev_last['content'] or '')[:60].replace(chr(10), ' '))
kev_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in kev_dec_reels]
kc = [val(r, 'comments') for r in kev_dec_reels]
print('KEVIN Dec reels: n=%d median=%s total_comments=%d' % (len(kv), repr(statistics.median(kv)), sum(c or 0 for c in kc)))

kev_dec_statics = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
ksv = [val(r, 'views') for r in kev_dec_statics]
print('KEVIN Dec statics: n=%d median=%s' % (len(ksv), repr(statistics.median(ksv))))
kconf = overlay.get('https://www.instagram.com/p/DhS1IJgCOaP/', {})
# Kevin's own confession static = DhS1IJgCOaP is Drey repost; Kevin's is different. List all Dec statics:
for r in kev_dec_statics:
    u = r['url']
    o = overlay.get(u, {})
    print('    %s %s v=%s c=%s | %s' % (r['date'], r['ts'][11:16], o.get('views', r['views_n']), o.get('comments', r['comments_n']), (r['content'] or '')[:60].replace(chr(10), ' ')))

# Kevin confession static from 12-23 (find by content 'confession' or the known URL from pm briefs)
# From 12-24 PM brief: kevin confession static 0.68x. Enumerate:
print('KEVIN all Dec feed posts (fresh values):')
for r in sorted(kev_dec_statics + kev_dec_reels, key=lambda r: r['ts']):
    u = r['url']
    o = overlay.get(u, {})
    print('    %s reel=%s v=%s c=%s | %s' % (r['ts'][:16], r['is_reel_b'], o.get('views', r['views_n']), o.get('comments', r['comments_n']), (r['content'] or '')[:40].replace(chr(10), ' ')))

print()
print('================ LOOKALIKES (PUBLIC_PROXY, this run ~7:05a ET) ================')

# BEDROS
b_rows = look['bedroskeuilian']['rows']
b_pm = {r['url']: r for r in look_pm['bedroskeuilian']['rows']}
b_dec = [r for r in b_rows if r['date'] >= '2026-12-01']
b_med_all = statistics.median([r['views'] for r in b_rows])
print('BEDROS 12-reel median: %s' % repr(b_med_all))
for u, name in [
    ('https://www.instagram.com/reel/DhWCLRWMA_P/', 'morning-discipline 12-24'),
    ('https://www.instagram.com/reel/DhRWeJAO4Ie/', 'podcast-collab 12-23'),
    ('https://www.instagram.com/reel/DhQ8cgDMKOb/', 'conviction/jacked 12-22'),
    ('https://www.instagram.com/reel/DhOXeCiMfO1/', 'miracle/shopping-carts 12-21'),
    ('https://www.instagram.com/reel/DhMGykmstiW/', 'main-character analogy 12-20'),
    ('https://www.instagram.com/reel/DhD-1J3yFVH/', 'karmic-debt 12-17'),
]:
    r = next((x for x in b_rows if x['url'] == u), None)
    if not r:
        print('  MISSING', name)
        continue
    p = b_pm.get(u, {})
    print('  %s: %sv/%sc (pm: %sv/%sc -> %+dv/%+dc) age=%.1fh cap=%s' % (
        name, r['views'], r['comments'], p.get('views'), p.get('comments'),
        r['views'] - (p.get('views') or 0), (r['comments'] or 0) - (p.get('comments') or 0),
        ageh(r['date']), (r['caption'] or '')[:70]))
com_sorted = sorted([(r['comments'] or 0, r['date'][:10]) for r in b_rows], reverse=True)
print('  comment ranking (desc):', com_sorted)
conv = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhQ8cgDMKOb/')
print('  conviction comment rank: %dc = rank %d of 12' % (conv['comments'], [c for c, _ in com_sorted].index(conv['comments']) + 1))
md = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhWCLRWMA_P/')
print('  morning-discipline ratio vs 12-median: %.2fx' % (md['views'] / b_med_all))
print('  morning-discipline comment rank: %dc = rank %d of 12' % (md['comments'], [c for c, _ in com_sorted].index(md['comments']) + 1))
print('  BEDROS newest post:', b_rows[0]['date'][:16], b_rows[0]['url'])

# GERARD
g_rows = look['gerardadams']['rows']
g_pm = {r['url']: r for r in look_pm['gerardadams']['rows']}
g_med = statistics.median([r['views'] for r in g_rows])
print('GERARD 12-reel median: %s' % repr(g_med))
for u, name in [
    ('https://www.instagram.com/reel/DhTNtHoh3-n/', 'pressure 12-23'),
    ('https://www.instagram.com/reel/DhN7c9ahtkE/', 'room 12-21'),
    ('https://www.instagram.com/reel/DhDp5dtBG0-/', '12-17'),
    ('https://www.instagram.com/reel/DhA3uNuBMdQ/', '12-16'),
]:
    r = next((x for x in g_rows if x['url'] == u), None)
    if not r:
        continue
    p = g_pm.get(u, {})
    print('  %s: %sv/%sc (pm: %sv/%sc -> %+dv/%+dc) age=%.1fh' % (
        name, r['views'], r['comments'], p.get('views'), p.get('comments'),
        r['views'] - (p.get('views') or 0), (r['comments'] or 0) - (p.get('comments') or 0),
        ageh(r['date'])))
print('  GERARD newest post:', g_rows[0]['date'][:16], g_rows[0]['url'])

# LIAM
l_rows = look['liamottley']['rows']
l_pm = {r['url']: r for r in look_pm['liamottley']['rows']}
l_med = statistics.median([r['views'] for r in l_rows])
GB = 'https://www.instagram.com/reel/DhGMBB1Njhl/'
gb = next(x for x in l_rows if x['url'] == GB)
print('LIAM 12-reel median: %s' % repr(l_med))
print('LIAM goodbye %s: %sv/%sc (pm: %sv/%sc -> %+dv/%+dc) age=%.1fh = %.2fx median' % (
    GB, gb['views'], gb['comments'], l_pm.get(GB, {}).get('views'), l_pm.get(GB, {}).get('comments'),
    gb['views'] - (l_pm.get(GB, {}).get('views') or 0), (gb['comments'] or 0) - (l_pm.get(GB, {}).get('comments') or 0),
    ageh(gb['date']), gb['views'] / l_med))
print('LIAM newest post:', l_rows[0]['date'][:16], l_rows[0]['url'])

print()
print('now_utc used: %s' % now_utc.isoformat())
