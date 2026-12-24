# AM 2026-12-24 enumeration — Kevin Dec comments per post + last activity check
import json, csv, statistics
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
zern = json.load(open(BASE / 'am_zernio_1224.json'))
overlay = {}
for acct, d in zern.items():
    for p in d['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay[p['url']] = p

def val(r, field):
    u = r['url']
    if u in overlay and overlay[u].get(field) is not None:
        return overlay[u][field]
    return int(r['views']) if field == 'views' and r['views'] else (int(r['comments']) if field == 'comments' and r['comments'] else 0)

print('=== KEVIN Dec FEED posts (reels R / statics S), views+comments (overlay) ===')
for r in rows:
    if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/stories/' not in r['url']:
        tag = 'R' if r['is_reel'] == 'True' else 'S'
        print('  %s %s %-9s %6sv %2dc | %s' % (r['date'], r['ts'][11:16], tag, val(r, 'views'), val(r, 'comments'), (r['content'] or '')[:42].replace(chr(10), ' ')))

print()
print('=== KEVIN last post of ANY kind (incl stories) ===')
last = max((r for r in rows if r['account'] == 'kevin_ig'), key=lambda r: r['ts'])
print('  ', last['ts'], last['url'])

print()
print('=== DREY last feed + 12-23/24 stories ===')
last_d = max((r for r in rows if r['account'] == 'drey_ig' and '/stories/' not in r['url']), key=lambda r: r['ts'])
print('  last FEED:', last_d['ts'], last_d['url'])
for r in rows:
    if r['account'] == 'drey_ig' and r['date'] in ('2026-12-23', '2026-12-24'):
        print('   ', r['date'], r['ts'][11:16], 'story' if '/stories/' in r['url'] else 'FEED', '%sv %sc' % (r['views'], r['comments']))

print()
print('=== confession static 48h window math ===')
# posted 2026-12-23T14:21:27Z; 48h mark = 2026-12-25 09:21 ET; at 12-24 7:15a ET it is 21.9h old
print('  DhS1IJgCOaP 1,617v/1c at 21.9h; beat line 1,417 (12-23 PM row) -> met; final 48h mark 12-25 9:21a ET')
