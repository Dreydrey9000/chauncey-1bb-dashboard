# AM 1229: full captions for Drey Dec 15+ reels + Kevin 12-28 static + day-2 'one goal' reel number
import csv

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
print('=== DREY recent reels, full captions ===')
for r in rows:
    if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-26':
        print('--- %s v=%s c=%s %s' % (r['date'], r['views'], r['comments'], r['url']))
        print(r['content'])
        print()
print('=== KEVIN 12-28 static full caption ===')
for r in rows:
    if r['account'] == 'kevin_ig' and r['date'] == '2026-12-28':
        print('--- %s v=%s c=%s %s' % (r['date'], r['views'], r['comments'], r['url']))
        print(r['content'])
