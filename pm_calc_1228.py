# PM 2026-12-28 — stats for the evening delta (CSV + fresh pm pull overlay; every quoted number computed here)
import csv, json, statistics
from datetime import datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(BASE + '/posts_all.csv')))
pm = json.load(open(BASE + '/raw/pm_zern_1228.json'))

def fmt(x):
    return repr(x) if isinstance(x, float) else str(x)

# overlay fresh values on CSV (fresh pull wins)
overlay = {}
for acct in ('drey_ig', 'kevin_ig'):
    for p in pm['accounts'][acct]['posts']:
        overlay[p['url']] = (p['views'], p['comments'], p['likes'], p['publishedAt'], p['content'])

def val(r, k):
    v = overlay.get(r['url'], (None,)*5)[{'views':0,'comments':1,'likes':2}[k]] if r['url'] in overlay else None
    if v is None:
        try:
            v = int(r[k] or 0)
        except Exception:
            v = 0
    return v or 0

# --- today's posts with ages
now = datetime.fromisoformat('2026-12-28T18:15:00-05:00')
print('=== TODAY 2026-12-28 (fresh pm pull values) ===')
for acct in ('drey_ig', 'kevin_ig'):
    for p in pm['accounts'][acct]['posts']:
        ts = p['publishedAt']
        if '2026-12-28' in ts:
            dt = datetime.fromisoformat(ts)
            age = (now - dt).total_seconds() / 3600.0
            print('%s | %s | %sv %sc %sl | age %.1fh | %s | %s' % (
                acct, ts[:16], p['views'], p['comments'], p['likes'], age,
                'REEL' if '/reel/' in (p['url'] or '') else ('STORY' if '/stories/' in (p['url'] or '') else 'STATIC'),
                (p['content'] or '')[:90].replace('\n', ' ')))

# --- medians December (feed only)
def feed(acct, m, reel=None):
    out = []
    for r in rows:
        if r['account'] != acct or r['date'] < '2026-12-01' or r['date'] > '2026-12-28':
            continue
        u = r['url']
        if '/stories/' in u or not (r['content'] or '').strip():
            continue
        if reel is True and r['is_reel'] != 'True':
            continue
        if reel is False and r['is_reel'] == 'True':
            continue
        out.append(r)
    return out

for acct in ('drey_ig', 'kevin_ig'):
    for m, reel in (('REELS', True), ('STATICS', False)):
        sel = feed(acct, m, reel)
        vs = [val(r, 'views') for r in sel]
        med = statistics.median(vs)
        top = sorted(sel, key=lambda r: -val(r, 'views'))[:6]
        print('\n== %s Dec %s: n=%d median=%s' % (acct, m, len(sel), fmt(med)))
        for t in top:
            print('   %s %sv %sc %s' % (t['date'], val(t, 'views'), val(t, 'comments'), t['theme']))

# --- rank of today's posts
d = feed('drey_ig', 'r', True)
dvs = sorted([val(r, 'views') for r in d], reverse=True)
print('\nDrey Dec reels sorted desc:', dvs)
k = feed('kevin_ig', 's', False)
kvs = sorted([val(r, 'views') for r in k], reverse=True)
print('Kevin Dec statics sorted desc:', kvs)
kr = feed('kevin_ig', 'r', True)
krvs = sorted([val(r, 'views') for r in kr], reverse=True)
print('Kevin Dec reels sorted desc:', krvs)
print('Kevin Dec reels n=%d median=%s comments:' % (len(krvs), fmt(statistics.median(krvs))))
for r in feed('kevin_ig', 'r', True):
    print('   %s %sv %sc %s' % (r['date'], val(r, 'views'), val(r, 'comments'), r['theme']))

