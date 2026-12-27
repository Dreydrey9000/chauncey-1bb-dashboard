# PM 2026-12-27 calc part 3 — exact URLs + final rank/rate checks for every quoted claim
import json, statistics
from pathlib import Path
BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
look = json.load(open(BASE / 'pm_look_1227.json'))

# Meltzer luck reel URL (12-25T14:01) and cadence
m = look['davidmeltzer']['rows']
luck = [r for r in m if r['date'].startswith('2026-12-25T14')][0]
print('MELTZER luck: %s %sv/%sc' % (luck['url'], luck['views'], luck['comments']))
m_med = statistics.median([r['views'] for r in m])
print('  %.2fx median %s | rank %d of %d' % (luck['views']/m_med, repr(m_med),
      sorted([r['views'] for r in m], reverse=True).index(luck['views'])+1, len(m)))
since23 = [r for r in m if r['date'] >= '2026-12-23']
below = [r for r in since23 if r['views'] < m_med]
print('  reels since 12-23: n=%d, below-median: n=%d' % (len(since23), len(below)))

# Bedros repost comment-rate vs 200k+ originals
b = look['bedroskeuilian']['rows']
rep = [r for r in b if r['date'].startswith('2026-12-27')][0]
rate = rep['comments']/rep['views']
big = [(r['views'], r['comments'], r['comments']/r['views']) for r in b if r['views'] >= 200000 and r['url'] != rep['url']]
print('BEDROS repost %s: %sv/%sc rate=%.5f' % (rep['url'], rep['views'], rep['comments'], rate))
print('  200k+ originals max rate: %.5f (all below repost: %s)' % (max(x[2] for x in big), all(x[2] < rate for x in big)))
print('  repost rank by views: %d of %d' % (sorted([r['views'] for r in b], reverse=True).index(rep['views'])+1, len(b)))

# Liam goodbye exact
l = look['liamottley']['rows']
gb = [r for r in l if 'DhGMBB1Njhl' in r['url']]
print('LIAM goodbye: %s %sv/%sc' % (gb[0]['url'], gb[0]['views'], gb[0]['comments']) if gb else 'NOT FOUND')

# Gerard dance exact
g = look['gerardadams']['rows']
dance = [r for r in g if 'DhYVIypz5F3' in r['url']]
print('GERARD dance: %s %sv/%sc' % (dance[0]['url'], dance[0]['views'], dance[0]['comments']) if dance else 'NOT FOUND')
g_med = statistics.median([r['views'] for r in g])
print('  dance = %.2fx median, view rank %d of %d, comment rank %d of %d' % (
    dance[0]['views']/g_med, sorted([r['views'] for r in g], reverse=True).index(dance[0]['views'])+1, len(g),
    sorted([r['comments'] for r in g], reverse=True).index(dance[0]['comments'])+1, len(g)))

# Kevin Dec reels comment stats (recompute, do not carry AM forward)
import csv
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
zern = json.load(open(BASE / 'raw' / 'pm_zern_1227.json'))['accounts']
overlay = {p['url']: p for d in zern.values() for p in d['posts'] if p['url'] and '/stories/' not in p['url']}
def val(r, f):
    if r['url'] in overlay and overlay[r['url']].get(f) is not None:
        return overlay[r['url']][f]
    return int(r[f]) if r[f] not in ('', None) else None
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and '/stories/' not in (r['url'] or '')]
k_dec_reels = [r for r in kev_feed if r['is_reel'] == 'True' and r['date'] >= '2026-12-01']
commented = [r for r in k_dec_reels if (val(r, 'comments') or 0) > 0]
print('KEVIN Dec reels: n=%d, with comments: n=%d, total comments: %d' % (len(k_dec_reels), len(commented), sum(val(r, 'comments') or 0 for r in k_dec_reels)))

# Drey: two-day personal streak ranks vs Dec reels
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and '/stories/' not in (r['url'] or '')]
d_dec = [r for r in drey_feed if r['is_reel'] == 'True' and r['date'] >= '2026-12-01']
NEW = overlay['https://www.instagram.com/reel/DhdUKjsBYHL/']
CONV = overlay['https://www.instagram.com/reel/DhavVGvhzX0/']
allv = [val(r, 'views') for r in d_dec] + [NEW['views']]
med = statistics.median(allv)
print('DREY Dec reels n=%d median=%s' % (len(allv), repr(med)))
print('  12-26 confession %sv rank %d; 12-27 question %sv rank %d; both beats: %s' % (
    CONV['views'], sorted(allv, reverse=True).index(CONV['views'])+1, NEW['views'], sorted(allv, reverse=True).index(NEW['views'])+1,
    CONV['views'] > med and NEW['views'] > med))
# how many Dec reels drew comments
d_com = [r for r in d_dec if (val(r, 'comments') or 0) > 0]
print('  Dec reels with comments before today: n=%d; +12-26 (2c) +12-27 (1c) -> last 2 days: 2 of 2' % len(d_com))
