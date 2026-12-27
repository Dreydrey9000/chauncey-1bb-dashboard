# PM 2026-12-27 calc part 2 — ranks, Meltzer cadence count, remaining quoted numbers
import json, statistics
from pathlib import Path
from datetime import datetime, timezone, timedelta

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime(2026, 12, 27, 23, 10, 0, tzinfo=timezone.utc)
look = json.load(open(BASE / 'pm_look_1227.json'))

# Meltzer cadence: reels since 12-22
m_rows = look['davidmeltzer']['rows']
m_recent = [r for r in m_rows if r['date'] >= '2026-12-22']
print('MELTZER reels since 12-22: n=%d' % len(m_recent))
for r in sorted(m_recent, key=lambda x: x['date']):
    print('  %s %sv/%sc' % (r['date'][:16], r['views'], r['comments']))
m_med = statistics.median([r['views'] for r in m_rows])
print('MELTZER 12-reel median: %s | 9a reel 1505 = %.2fx | 6p reel 99v at 0.2h (too young)' % (repr(m_med), 1505/m_med))

# Liam goodbye ranks
l_rows = look['liamottley']['rows']
l_med = statistics.median([r['views'] for r in l_rows])
l_top = max(l_rows, key=lambda r: r['views'] == max(x['views'] for x in l_rows) and r['comments'] or -1)
gb = max(l_rows, key=lambda r: r['comments'])
print('LIAM goodbye url=%s %sv/%sc' % (gb['url'], gb['views'], gb['comments']))
l_comments = sorted([r['comments'] for r in l_rows], reverse=True)
print('  = %.2fx median %s | view rank %d of %d | comment rank %d of %d (next best %dc)' % (
    gb['views']/l_med, repr(l_med), sorted([r['views'] for r in l_rows], reverse=True).index(gb['views'])+1, len(l_rows),
    l_comments.index(gb['comments'])+1, len(l_rows), l_comments[1]))

# Gerard dance ranks
g_rows = look['gerardadams']['rows']
g_med = statistics.median([r['views'] for r in g_rows])
dance = max(g_rows, key=lambda r: r['comments'])
print('GERARD dance url=%s %sv/%sc' % (dance['url'], dance['views'], dance['comments']))
g_views = sorted([r['views'] for r in g_rows], reverse=True)
g_comments = sorted([r['comments'] for r in g_rows], reverse=True)
print('  = %.2fx median %s | view rank %d of %d | comment rank %d of %d' % (
    dance['views']/g_med, repr(g_med), g_views.index(dance['views'])+1, len(g_rows),
    g_comments.index(dance['comments'])+1, len(g_rows)))

# Bedros repost + originals
b_rows = look['bedroskeuilian']['rows']
b_med = statistics.median([r['views'] for r in b_rows])
repost = [r for r in b_rows if r['date'].startswith('2026-12-27')][0]
print('BEDROS repost url=%s %sv/%sc age check' % (repost['url'], repost['views'], repost['comments']))
christ = [r for r in b_rows if r['date'].startswith('2026-12-25')][0]
print('BEDROS christmas: %sv/%sc | median %s' % (christ['views'], christ['comments'], repr(b_med)))

# Rowan
r_rows = look['rowancheung']['rows']
r_new = r_rows[0]
print('ROWAN newest: %s %sv/%sc' % (r_new['date'][:16], r_new['views'], r_new['comments']))
