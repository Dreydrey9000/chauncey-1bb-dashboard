# AM 2026-12-26 supplement — remaining quoted numbers
import json, csv, statistics
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
look = json.load(open(BASE / 'am_look_1226.json'))
look2 = json.load(open(BASE / 'am_look2_1226.json'))
zern = json.load(open(BASE / 'raw' / 'am_zernio_1226.json'))['accounts']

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

def val(r, field):
    u = r['url']
    if u in overlay and overlay[u].get(field) is not None:
        return overlay[u][field]
    return r['views_n'] if field == 'views' else r['comments_n']

# Drey's all-history statics enumerated
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
drey_statics = [r for r in drey_feed if not r['is_reel_b']]
print('DREY all-history statics (n=%d):' % len(drey_statics))
for r in sorted(drey_statics, key=lambda r: r['ts']):
    print('   %s v=%s c=%s | %s' % (r['ts'][:16], val(r, 'views'), val(r, 'comments'), (r['content'] or '')[:60].replace(chr(10), ' ')))
sv = sorted([val(r, 'views') for r in drey_statics])
print('   sorted views:', sv, 'median:', repr(statistics.median(sv)))

# Kevin Dec statics enumerated (leaders)
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
kev_dec_statics = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
print('KEVIN Dec statics (n=%d):' % len(kev_dec_statics))
for r in sorted(kev_dec_statics, key=lambda r: r['ts']):
    print('   %s v=%s c=%s | %s' % (r['ts'][:16], val(r, 'views'), val(r, 'comments'), (r['content'] or '')[:50].replace(chr(10), ' ')))
ksv = sorted([val(r, 'views') for r in kev_dec_statics])
print('   sorted views:', ksv, 'median:', repr(statistics.median(ksv)))

# Kevin 12-19 identity reel (fresh value)
for r in kev_feed:
    if r['date'] == '2026-12-19' and r['is_reel_b']:
        print('KEVIN 12-19 reel: %s v=%s c=%s | %s' % (r['ts'][:16], val(r, 'views'), val(r, 'comments'), (r['content'] or '')[:60].replace(chr(10), ' ')))

# Kevin Dec reels total comments + reels ever with comments (comment ground truth refresh)
kev_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
kcomments = [val(r, 'comments') or 0 for r in kev_dec_reels]
print('KEVIN Dec reels comments total: %d across n=%d reels; reels with >=1 comment: %d' % (
    sum(kcomments), len(kev_dec_reels), sum(1 for c in kcomments if c >= 1)))

# Bedros christmas comment rank (full sort)
b_rows = look['bedroskeuilian']['rows']
com_sorted = sorted([(r['comments'] or 0, r['date'][:10]) for r in b_rows], reverse=True)
print('BEDROS full comment ranking:', com_sorted)
chris = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhYaxXeMmI8/')
print('  christmas comment rank: %d of 12 (63c)' % ([c for c, _ in com_sorted].index(63) + 1))

# Meltzer: luck reel ratio check and cadence
m_rows = look2['davidmeltzer']['rows']
m_med = statistics.median([r['views'] for r in m_rows])
print('MELTZER median: %s; luck 121074 = %.2fx' % (repr(m_med), 121074 / m_med))
m26 = sorted([r['views'] for r in m_rows if r['date'] >= '2026'], reverse=True)
print('  2026 views sorted:', m26, '-> luck rank %d of %d' % (m26.index(121074) + 1, len(m26)))

# Liam goodbye: engagement depth
l_rows = look['liamottley']['rows']
l_med = statistics.median([r['views'] for r in l_rows])
gb = next(x for x in l_rows if x['url'].endswith('DhGMBB1Njhl/'))
print('LIAM goodbye: %sv/%sc; median %s = %.2fx; comments 117c vs next-best comment count in window:' % (
    gb['views'], gb['comments'], repr(l_med), gb['views'] / l_med))
print('   comment ranking:', sorted([(r['comments'] or 0, r['date'][:10]) for r in l_rows], reverse=True)[:4])

# Gerard christmas-dance comment:view ratios
g_rows = look['gerardadams']['rows']
dance = next(x for x in g_rows if x['url'].endswith('DhYVIypz5F3/'))
room = next(x for x in g_rows if x['url'].endswith('DhN7c9ahtkE/'))
print('GERARD dance: %dv/%dc = 1 comment per %.0f views; room: %dv/%dc = 1 per %.0f' % (
    dance['views'], dance['comments'], dance['views'] / dance['comments'],
    room['views'], room['comments'], room['views'] / room['comments']))

# Drey confession-theme all-time (anchor numbers)
drey_all = [r for r in drey_feed]
conf = [r for r in drey_all if r['theme'] == 'confession']
roomt = [r for r in drey_all if r['theme'] == 'room']
aitool = [r for r in drey_all if r['theme'] == 'ai_tool']
for name, grp in [('confession', conf), ('room', roomt), ('ai_tool', aitool)]:
    vv = [val(r, 'views') for r in grp if val(r, 'views') is not None]
    if vv:
        print('DREY theme=%s: n=%d median=%s' % (name, len(vv), repr(statistics.median(vv))))
all_v = [val(r, 'views') for r in drey_all if val(r, 'views') is not None]
print('DREY all feed median: n=%d median=%s' % (len(all_v), repr(statistics.median(all_v))))
