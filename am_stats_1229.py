# AM 1229: compute founder stats for the brief from posts_all.csv (6:31a snapshot)
import csv, statistics, json
from collections import Counter

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['is_reel'] = r['is_reel'] == 'True'

def fmt_med(x):
    m = statistics.median(x)
    return repr(m) if isinstance(m, float) else str(m)

# DREY IG reels, Dec 2026
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
d_dec_views = [r['views'] for r in d_dec]
print('DREY Dec IG reels: n=%d median=%s' % (len(d_dec_views), fmt_med(d_dec_views)))
for r in d_dec:
    print('  %s %-6s v=%5d c=%d  %s' % (r['date'], r['theme'], r['views'], r['comments'], r['url'].split('?')[0]))
med_d = statistics.median(d_dec_views)

# Drey reels posted in the 12-15..12-18 window (confession series zone) vs before
for lo, hi, label in [('2026-12-01', '2026-12-14', 'Dec 1-14'), ('2026-12-15', '2026-12-31', 'Dec 15+'), ('2026-12-20', '2026-12-31', 'Dec 20+')]:
    x = [r for r in d_dec if lo <= r['date'] <= hi]
    v = [r['views'] for r in x]
    c = [r['comments'] for r in x]
    print('  %s: n=%d median=%s comments_total=%d' % (label, len(v), fmt_med(v) if v else 'n/a', sum(c)))

# Confession theme all-time for Drey
d_conf = [r for r in rows if r['account'] == 'drey_ig' and r['theme'] == 'confession' and r['is_reel']]
print('DREY confession reels all-time: n=%d median=%s' % (len(d_conf), fmt_med([r['views'] for r in d_conf])))

print()
# KEVIN IG feed statics (not reels, not stories), Dec 2026
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
sv = [r['views'] for r in k_statics]
rv = [r['views'] for r in k_reels]
print('KEVIN Dec IG: statics n=%d median=%s | reels n=%d median=%s' % (len(sv), fmt_med(sv) if sv else 'n/a', len(rv), fmt_med(rv) if rv else 'n/a'))
print('  statics comments total:', sum(r['comments'] for r in k_statics), '| reels comments total:', sum(r['comments'] for r in k_reels))
for r in k_statics:
    print('  static %s %-6s v=%5d c=%d  %s' % (r['date'], r['theme'], r['views'], r['comments'], r['url'].split('?')[0]))
for r in k_reels:
    print('  reel  %s %-6s v=%5d c=%d  %s' % (r['date'], r['theme'], r['views'], r['comments'], r['url'].split('?')[0]))

# Kevin identity/room themes
for th in ['identity', 'room', 'confession']:
    x = [r for r in rows if r['account'] == 'kevin_ig' and r['theme'] == th and not r['is_reel'] and '/stories/' not in r['url']]
    v = [r['views'] for r in x]
    print('  kevin %s statics all-time: n=%d median=%s' % (th, len(v), fmt_med(v) if v else 'n/a'))

print()
# Yesterday (12-28) posts by founder, any account
for acc in ['drey_ig', 'kevin_ig', 'drey_tt', 'kevin_tt']:
    x = [r for r in rows if r['account'] == acc and r['date'] == '2026-12-28']
    for r in x:
        print('  12-28 %s %-6s %-6s v=%5d c=%d  %s' % (acc, 'reel' if r['is_reel'] else 'static', r['theme'], r['views'], r['comments'], r['url'].split('?')[0]))
print()
# Last 3 days Drey reels for the series arc
for r in sorted([r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-24'], key=lambda r: r['date']):
    print('  DREY recent %s %-6s v=%5d c=%d  %s' % (r['date'], r['theme'], r['views'], r['comments'], r['content'][:60].replace('\n', ' ')))
