# AM 1229 part 3: Drey Dec statics + final small numbers
import csv, json, statistics

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['is_reel'] = r['is_reel'] == 'True'

fresh = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/am_zern_1229.json'))
overlay = {}
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc]['posts']:
        u = (p['url'] or '').split('?')[0]
        overlay[u] = {'views': p['views'] or 0, 'comments': p['comments'] or 0, 'likes': p['likes'] or 0}
for r in rows:
    if r['url'].split('?')[0] in overlay:
        o = overlay[r['url'].split('?')[0]]
        r['views'], r['comments'], r['likes'] = o['views'], o['comments'], o['likes']

d_dec_s = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01' and not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
v = [r['views'] for r in d_dec_s]
print('DREY Dec statics (feed, non-story): n=%d values=%s median=%s' % (len(v), v, repr(statistics.median(v)) if v else 'n/a'))
d_dec_r = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01' and r['is_reel']]
print('DREY Dec reels median: %s n=%d' % (repr(statistics.median([r['views'] for r in d_dec_r])), len(d_dec_r)))
print('personal trio views:', [r['views'] for r in d_dec_r if r['date'] >= '2026-12-26'])
print('personal trio comments:', [r['comments'] for r in d_dec_r if r['date'] >= '2026-12-26'])
# teaching reels Dec 1-15 comments
print('Dec 1-15 reels comments total:', sum(r['comments'] for r in d_dec_r if r['date'] <= '2026-12-15'))
# Kevin statics/reels comment totals Dec (feed only, fresh)
k_s = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_r = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel']]
print('KEVIN Dec feed comments: statics %d + reels %d = %d' % (sum(r['comments'] for r in k_s), sum(r['comments'] for r in k_r), sum(r['comments'] for r in k_s) + sum(r['comments'] for r in k_r)))
print('Kevin statics median: %s n=%d' % (repr(statistics.median([r['views'] for r in k_s])), len(k_s)))
print('Kevin reels median: %s n=%d' % (repr(statistics.median([r['views'] for r in k_r])), len(k_r)))
# ratio of cooking reel vs median
cm = statistics.median([r['views'] for r in d_dec_r])
cook = [r for r in d_dec_r if 'cook' in r['content'].lower()][0]
print('cooking vs Dec reels median: %sx' % repr(cook['views'] / cm))
q = [r for r in d_dec_r if 'four kids' in r['content'].lower()][0]
print('question vs Dec reels median: %sx' % repr(q['views'] / cm))
# Gerard comment median
import json as j2
look = j2.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json'))
gc = []
for it in look['gerardadams']['items']:
    st = it.get('stats') if isinstance(it.get('stats'), dict) else {}
    if st.get('comments') is not None:
        gc.append(st['comments'])
print('Gerard comments: values=%s median=%s' % (sorted(gc), repr(statistics.median(gc))))
