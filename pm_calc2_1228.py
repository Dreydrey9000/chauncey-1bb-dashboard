# PM 2026-12-28 — stats part 2: Kevin medians + lookalike fresh posts + deltas vs AM pull (all numbers by script)
import csv, json, statistics
from datetime import datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(BASE + '/posts_all.csv')))
pm = json.load(open(BASE + '/raw/pm_zern_1228.json'))
am = json.load(open(BASE + '/raw/am_zern_1228.json'))
look_pm = json.load(open(BASE + '/pm_look_1228.json'))
look_am = json.load(open(BASE + '/am_look_1228.json'))

def fmt(x):
    return repr(x) if isinstance(x, float) else str(x)

overlay = {}
for acct in ('drey_ig', 'kevin_ig'):
    for p in pm['accounts'][acct]['posts']:
        overlay[p['url']] = p

def val(r, k):
    p = overlay.get(r['url'])
    if p is not None and p.get(k) is not None:
        return p[k] or 0
    try:
        return int(r[k] or 0)
    except Exception:
        return 0

def feed(acct, reel):
    out = []
    for r in rows:
        if r['account'] != acct or not ('2026-12-01' <= r['date'] <= '2026-12-28'):
            continue
        if '/stories/' in r['url'] or not (r['content'] or '').strip():
            continue
        if reel and r['is_reel'] != 'True':
            continue
        if not reel and r['is_reel'] == 'True':
            continue
        out.append(r)
    return out

# Kevin medians
for m, reel in (('REELS', True), ('STATICS', False)):
    sel = feed('kevin_ig', reel)
    vs = [val(r, 'views') for r in sel]
    print('Kevin Dec %s: n=%d median=%s' % (m, len(sel), fmt(statistics.median(vs))))
    for t in sorted(sel, key=lambda r: -val(r, 'views'))[:6]:
        print('   %s %sv %sc %s' % (t['date'], val(t, 'views'), val(t, 'comments'), t['theme']))

# Drey reel rank with today included
d = feed('drey_ig', True)
dvs = sorted([val(r, 'views') for r in d], reverse=True)
today_drey = [p for p in pm['accounts']['drey_ig']['posts'] if '2026-12-28' in p['publishedAt'] and '/reel/' in p['url']]
if today_drey:
    v = today_drey[0]['views']
    rank = 1 + sum(1 for x in dvs if x > v)
    print('\nDrey today reel %sv: rank %d of %d Dec reels (median %s, n=%d); top3=%s' % (
        v, rank, len(dvs) + 1, fmt(statistics.median(dvs)), len(dvs), dvs[:3]))

# Kevin static rank with today
kst = feed('kevin_ig', False)
kvs = sorted([val(r, 'views') for r in kst], reverse=True)
today_kev = [p for p in pm['accounts']['kevin_ig']['posts'] if '2026-12-28' in p['publishedAt'] and '/p/' in p['url']]
if today_kev:
    v = today_kev[0]['views']
    rank = 1 + sum(1 for x in kvs if x > v)
    med = statistics.median(kvs)
    print('Kevin today static %sv: rank %d of %d Dec statics (median %s, n=%d); ratio %s' % (
        v, rank, len(kvs) + 1, fmt(med), len(kvs), fmt(round(v / med, 2))))

# 48h verdicts on the 12-26 Kevin pair (fresh values)
print('\n=== Kevin 12-26 pair 48h verdict (fresh pm values) ===')
for p in pm['accounts']['kevin_ig']['posts']:
    if '2026-12-26' in p['publishedAt'] and '/stories/' not in p['url']:
        dt = datetime.fromisoformat(p['publishedAt'])
        age = (datetime.fromisoformat('2026-12-28T18:15:00-05:00') - dt).total_seconds() / 3600.0
        print('%s | %sv %sc %sl | age %.1fh | %s | %s' % (
            p['publishedAt'][:16], p['views'], p['comments'], p['likes'], age,
            'REEL' if '/reel/' in p['url'] else 'STATIC', (p['content'] or '')[:70].replace('\n', ' ')))

# Drey 12-27 reel fresh value vs AM
print('\n=== Drey 12-27 reel (series day 2) AM -> PM ===')
for p in pm['accounts']['drey_ig']['posts']:
    if '2026-12-27' in p['publishedAt'] and '/reel/' in p['url']:
        prev = None
        for q in am['accounts']['drey_ig']['posts']:
            if q['url'] == p['url']:
                prev = (q['views'], q['comments'], q['likes'])
        print('%s | now %sv %sc %sl | am %s | %s' % (p['publishedAt'][:16], p['views'], p['comments'], p['likes'], prev, (p['content'] or '')[:80].replace('\n', ' ')))

# Lookalike deltas pm vs am
print('\n=== LOOKALIKE pm vs am ===')
for h in look_pm:
    if isinstance(look_pm[h], dict) and 'error' in look_pm[h]:
        print(h, 'ERROR', look_pm[h]['error']); continue
    for rp in look_pm[h]:
        u = rp['url']
        amst = None
        if h in look_am and not isinstance(look_am[h], dict):
            for ap in look_am[h]:
                if ap['url'] == u:
                    amst = (ap['views'], ap['comments'], ap['likes'])
        print('%s | %s | %sv %sc %sl | am=%s' % (h, str(rp['ts'])[:16], rp['views'], rp['comments'], rp['likes'], amst))
