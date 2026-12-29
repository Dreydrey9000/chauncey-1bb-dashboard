# AM 1229 part 2: theme distribution + Kevin stats + recent Drey captions
import csv, statistics
from collections import Counter

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['is_reel'] = r['is_reel'] == 'True'

def fmt_med(x):
    if not x:
        return 'n/a'
    m = statistics.median(x)
    return repr(m) if isinstance(m, float) else str(m)

print('DREY IG themes (all-time, feed):')
for th, n in Counter(r['theme'] for r in rows if r['account'] == 'drey_ig').most_common():
    v = [r['views'] for r in rows if r['account'] == 'drey_ig' and r['theme'] == th]
    print('  %-12s n=%3d median=%s' % (th, n, fmt_med(v)))

print()
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-15']
print('DREY Dec 15+ reels detail:')
for r in d_dec:
    print('  %s v=%5d c=%d %s' % (r['date'], r['views'], r['comments'], r['content'][:100].replace('\n', ' ')))

print()
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
sv = [r['views'] for r in k_statics]
rv = [r['views'] for r in k_reels]
print('KEVIN Dec IG: statics n=%d median=%s | reels n=%d median=%s' % (len(sv), fmt_med(sv), len(rv), fmt_med(rv)))
print('  statics comments total:', sum(r['comments'] for r in k_statics), '| reels comments total:', sum(r['comments'] for r in k_reels))
for r in k_statics:
    print('  static %s %-10s v=%5d c=%d %s' % (r['date'], r['theme'], r['views'], r['comments'], r['content'][:60].replace('\n', ' ')))
for r in k_reels:
    print('  reel  %s %-10s v=%5d c=%d %s' % (r['date'], r['theme'], r['views'], r['comments'], r['content'][:60].replace('\n', ' ')))

print()
print('12-28 posts all accounts:')
for acc in ['drey_ig', 'kevin_ig', 'drey_tt', 'kevin_tt']:
    for r in rows:
        if r['account'] == acc and r['date'] == '2026-12-28':
            print('  %s %-6s %-10s v=%5d c=%d %s' % (acc, 'reel' if r['is_reel'] else 'static', r['theme'], r['views'], r['comments'], r['url'].split('?')[0]))

print()
print('KEVIN IG themes (all-time statics medians, top):')
for th, n in Counter(r['theme'] for r in rows if r['account'] == 'kevin_ig').most_common(12):
    v = [r['views'] for r in rows if r['account'] == 'kevin_ig' and r['theme'] == th and not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
    if v:
        print('  %-12s statics n=%3d median=%s' % (th, len(v), fmt_med(v)))
