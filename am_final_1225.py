# 12-25 AM final: enumerate Drey statics (n=6 yesterday vs n=5 today) + every ratio/number quoted in the brief
import csv, statistics, json
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r.get('views') not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r.get('comments') not in ('', None) else 0
    r['is_reel_b'] = r.get('is_reel') == 'True'
    r['is_story'] = '/stories/' in (r.get('url') or '')

print('=== DREY statics (feed, not story, not reel) — enumerate ===')
ds = [r for r in rows if r['account'] == 'drey_ig' and not r['is_reel_b'] and not r['is_story']]
for r in ds:
    print('  %s %s v=%s c=%s | %s' % (r['date'], r['ts'][11:16], r['views_n'], r['comments_n'], (r['content'] or '')[:60].replace(chr(10), ' ')))
sv = [r['views_n'] for r in ds if r['views_n'] is not None]
print('DREY statics: n=%d median=%s' % (len(sv), repr(statistics.median(sv))))

print()
print('=== quoted numbers, computed here ===')
print('Kevin confession static 2082 / Dec statics median:', repr(statistics.median([1407, 3002, 3125, 3755, 2774, 1409, 1337, 1374, 1832, 1491, 1256, 5089, 4228, 1377, 2199, 6554, 848, 1119, 837, 2082])))
zern = json.load(open(BASE / 'am_zernio_1225.json'))
conf = next(p for p in zern['kevin_ig']['posts'] if p['url'] == 'https://www.instagram.com/p/DhS1IJgCOaP/')
print('confession overlay views/comments:', conf['views'], conf['comments'])
med = statistics.median([1407, 3002, 3125, 3755, 2774, 1409, 1337, 1374, 1832, 1491, 1256, 5089, 4228, 1377, 2199, 6554, 848, 1119, 837, 2082])
print('2082/%s = %.4f' % (repr(med), 2082 / med))
masc = next(p for p in zern['kevin_ig']['posts'] if p['url'] == 'https://www.instagram.com/reel/DhVlPJMycaO/')
print('masculine overlay views/comments:', masc['views'], masc['comments'])
kv = [547, 939, 54, 425, 785, 2953, 2413, 195, 567, 22, 111, 2317, 118, 50, 126]
print('Kevin Dec reels median (n=%d): %s ; 126/median = %.4f' % (len(kv), repr(statistics.median(kv)), 126 / statistics.median(kv)))
# what climb would be needed to beat 425
print('climb needed for 425 from 126: %.1fx' % (425 / 126))

look = json.load(open(BASE / 'am_look_1225.json'))
b = look['bedroskeuilian']['rows']
bv = sorted([r['views'] for r in b], reverse=True)
md = next(x for x in b if x['url'] == 'https://www.instagram.com/reel/DhWCLRWMA_P/')
bmed = statistics.median([r['views'] for r in b])
print('BEDROS md rank by views: %d of 12; ratio vs median %.4f; median %s' % (bv.index(md['views']) + 1, md['views'] / bmed, repr(bmed)))
print('BEDROS md overnight: pm 184854/34 -> am 312478/61 = %+d / %+d' % (312478 - 184854, 61 - 34))
conv = next(x for x in b if x['url'] == 'https://www.instagram.com/reel/DhQ8cgDMKOb/')
print('BEDROS conviction: am %sv/%sc vs pm 388364v/214c (quote both, no direction)' % (conv['views'], conv['comments']))
bc = sorted([(r['comments'] or 0) for r in b], reverse=True)
print('BEDROS conviction comment rank: %d of 12 (%dc)' % (bc.index(conv['comments']) + 1, conv['comments']))

g = look['gerardadams']['rows']
gv = sorted([r['views'] for r in g], reverse=True)
room = next(x for x in g if x['url'] == 'https://www.instagram.com/reel/DhN7c9ahtkE/')
gmed = statistics.median([r['views'] for r in g])
print('GERARD room rank by views: %d of 12; %sv/%sc; ratio vs 12-median %s = %.4f' % (gv.index(room['views']) + 1, room['views'], room['comments'], repr(gmed), room['views'] / gmed))
print('GERARD room overnight: pm 130655v/70c -> am %sv/%sc' % (room['views'], room['comments']))
pres = next(x for x in g if x['url'] == 'https://www.instagram.com/reel/DhTNtHoh3-n/')
print('GERARD 12-23 reel: %sv/%sc vs 12-median ratio %.4f' % (pres['views'], pres['comments'], pres['views'] / gmed))

l = look['liamottley']['rows']
lmed = statistics.median([r['views'] for r in l])
gb = next(x for x in l if x['url'] == 'https://www.instagram.com/reel/DhGMBB1Njhl/')
print('LIAM goodbye: %sv/%sc = %.4fx 12-median %s; overnight pm 35384 -> %+d' % (gb['views'], gb['comments'], gb['views'] / lmed, repr(lmed), gb['views'] - 35384))

print()
print('DREY Dec reels median check: n=%d median=%s' % (
    len([r for r in rows if r['account'] == 'drey_ig' and r['is_reel_b'] and not r['is_story'] and r['date'] >= '2026-12-01']),
    repr(statistics.median([int(r['views']) for r in rows if r['account'] == 'drey_ig' and r['is_reel_b'] and not r['is_story'] and r['date'] >= '2026-12-01' and r['views'] not in ('', None)]))))
print('DREY dark days since 12-15 (12-16..12-25):', len(['16', '17', '18', '19', '20', '21', '22', '23', '24', '25']))
