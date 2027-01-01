#!/usr/bin/env python3
"""Monthly pattern review 2027-01-01 — 30/60/90 medians + significance + content-class analysis.
Data: posts_all.csv rebuilt 2027-01-01 06:31a ET from OFFICIAL_API Zernio pulls (same run).
Window: feed posts only (stories excluded) for founder medians; theme/format aggregates feed-only.
Significance: Mann-Whitney U (normal approx, tie-corrected) on views; p<0.05 = real trend.
Data honesty: saves reported only where the API populates them (IG accounts), never as zero-claims.
"""
import csv, statistics, math, datetime
from collections import Counter

PATH = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
TODAY = datetime.date(2027, 1, 1)
rows = []
for r in csv.DictReader(open(PATH, newline='', encoding='utf-8')):
    r['date_dt'] = datetime.date.fromisoformat(r['date'])
    for k in ('views', 'reach', 'likes', 'comments', 'shares', 'saves'):
        r[k] = int(r[k] or 0)
    r['er_f'] = float(r['er']) if r['er'] not in ('', None) else None
    r['reel'] = r['is_reel'] == 'True'
    r['feed'] = '/stories/' not in r['url']
    rows.append(r)

def med(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None

def repr_med(vals):
    m = med(vals)
    return repr(m) if m is not None else 'unavailable'

def mann_whitney(a, b):
    n1, n2 = len(a), len(b)
    if n1 < 3 or n2 < 3:
        return None
    allv = sorted([(v, 1) for v in a] + [(v, 2) for v in b])
    ranks = []
    i = 0
    while i < len(allv):
        j = i
        while j < len(allv) and allv[j][0] == allv[i][0]:
            j += 1
        avg = (i + 1 + j) / 2.0
        for k in range(i, j):
            ranked = (allv[k][1], avg)
            ranks.append(ranked)
        i = j
    r1 = sum(rk for g, rk in ranks if g == 1)
    U1 = r1 - n1 * (n1 + 1) / 2
    mu = n1 * n2 / 2
    tie_counts = Counter(v for v, _ in allv)
    tie_term = sum(t**3 - t for t in tie_counts.values())
    N = n1 + n2
    sd = math.sqrt(n1 * n2 / 12 * ((N + 1) - tie_term / (N * (N - 1))))
    if sd == 0:
        return None
    z = (U1 - mu) / sd
    p = 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))
    return U1, z, p

def q(vals, p):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    idx = p * (len(vals) - 1)
    lo, hi = int(math.floor(idx)), int(math.ceil(idx))
    return vals[lo] + (vals[hi] - vals[lo]) * (idx - lo)

ACCOUNTS = ['drey_ig', 'kevin_ig', 'drey_tt', 'kevin_tt', 'club_ig']
print(f'=== posts_all.csv: {len(rows)} rows, {min(r["date"] for r in rows)} -> {max(r["date"] for r in rows)} ===')
print(f'=== feed-only rows: {sum(1 for r in rows if r["feed"])}; stories excluded from medians ===')

for acct in ACCOUNTS:
    d = [r for r in rows if r['account'] == acct and r['feed']]
    allw = [r for r in rows if r['account'] == acct]
    if not d:
        print(f'\n--- {acct}: NO FEED POSTS in window ---')
        continue
    print(f'\n--- {acct} (feed n={len(d)}, incl stories n={len(allw)}) ---')
    print(f'{"window":<8}{"n":>4}{"medViews":>11}{"p25":>7}{"p75":>7}{"medER%":>8}{"medSaves":>9}{"medComm":>7}{"medLikes":>9}{"medReach":>10}')
    for label, days in (('30d', 30), ('60d', 60), ('90d', 90)):
        cut = TODAY - datetime.timedelta(days=days)
        w = [r for r in d if r['date_dt'] > cut]
        if not w:
            print(f'{label:<8}{0:>4}  (no posts)')
            continue
        print(f'{label:<8}{len(w):>4}{med([r["views"] for r in w]):>11}'
              f'{q([r["views"] for r in w], .25):>7.0f}{q([r["views"] for r in w], .75):>7.0f}'
              f'{(med([r["er_f"] for r in w]) or 0):>8.1f}'
              f'{med([r["saves"] for r in w]):>9.0f}{med([r["comments"] for r in w]):>7.0f}'
              f'{med([r["likes"] for r in w]):>9.0f}{med([r["reach"] for r in w]):>10.0f}')
    c30 = TODAY - datetime.timedelta(days=30)
    c60 = TODAY - datetime.timedelta(days=60)
    r30 = [r['views'] for r in d if r['date_dt'] > c30]
    r3160 = [r['views'] for r in d if c60 < r['date_dt'] <= c30]
    r6190 = [r['views'] for r in d if r['date_dt'] <= c60]
    for name, a, b in (('30d vs 31-60d', r30, r3160), ('31-60d vs 61-90d', r3160, r6190)):
        mw = mann_whitney(a, b)
        if mw:
            U, z, p = mw
            flag = ' *** REAL TREND' if p < 0.05 else ' (not significant)'
            print(f'  views {name}: med {med(a):.0f} vs {med(b):.0f}  z={z:+.2f} p={p:.3f}{flag}')
        else:
            print(f'  views {name}: n too small ({len(a)} vs {len(b)}) — cannot test')

# ---- content class: top/bottom 10 per IG account (feed only) ----
for acct in ('drey_ig', 'kevin_ig'):
    d = [r for r in rows if r['account'] == acct and r['feed']]
    print(f'\n=== {acct} TOP 10 by views (feed) ===')
    for r in sorted(d, key=lambda r: -r['views'])[:10]:
        snippet = ' '.join((r['content'] or '').split())[:95]
        print(f'  {r["date"]} {r["views"]:>7,}v er={r["er"] or "?"}% s={r["saves"]:>3} c={r["comments"]:>3} '
              f'{"REEL" if r["reel"] else "STAT"} [{r["theme"]}] {snippet}')
    print(f'=== {acct} BOTTOM 10 by views (feed) ===')
    for r in sorted(d, key=lambda r: r['views'])[:10]:
        snippet = ' '.join((r['content'] or '').split())[:95]
        print(f'  {r["date"]} {r["views"]:>7,}v er={r["er"] or "?"}% s={r["saves"]:>3} c={r["comments"]:>3} '
              f'{"REEL" if r["reel"] else "STAT"} [{r["theme"]}] {snippet}')
    print(f'=== {acct} theme aggregates (90d feed) ===')
    groups = {}
    for r in d:
        groups.setdefault(r['theme'], []).append(r)
    for th, g in sorted(groups.items(), key=lambda kv: -(med([r['views'] for r in kv[1]]) or 0)):
        print(f'  [{th:<12}] n={len(g):>3}  medV={med([r["views"] for r in g]):>7.0f}  '
              f'medER={med([r["er_f"] for r in g]) or 0:>5.1f}  totSaves={sum(r["saves"] for r in g):>4}  '
              f'totComm={sum(r["comments"] for r in g):>3}')
    reels = [r for r in d if r['reel']]
    stats_ = [r for r in d if not r['reel']]
    if reels and stats_:
        print(f'  format: REEL n={len(reels)} medV={med([r["views"] for r in reels]):.0f} totC={sum(r["comments"] for r in reels)} | '
              f'STATIC n={len(stats_)} medV={med([r["views"] for r in stats_]):.0f} totC={sum(r["comments"] for r in stats_)}')

# exact medians quoted in the report (repr, no truncation)
print('\n=== exact quoted medians (repr) ===')
for acct in ('drey_ig', 'kevin_ig'):
    d = [r for r in rows if r['account'] == acct and r['feed']]
    for label, days in (('30d', 30), ('60d', 60), ('90d', 90)):
        cut = TODAY - datetime.timedelta(days=days)
        w = [r for r in d if r['date_dt'] > cut]
        print(f'{acct} {label}: medViews={repr_med([r["views"] for r in w])} medER={repr_med([r["er_f"] for r in w])} '
              f'medSaves={repr_med([r["saves"] for r in w])} medComm={repr_med([r["comments"] for r in w])} n={len(w)}')

# cadence
print('\n=== cadence: posts in last 14 / 30 days per account (feed) ===')
for acct in ACCOUNTS:
    d = [r for r in rows if r['account'] == acct and r['feed']]
    n14 = len([r for r in d if r['date_dt'] > TODAY - datetime.timedelta(days=14)])
    n30 = len([r for r in d if r['date_dt'] > TODAY - datetime.timedelta(days=30)])
    print(f'  {acct:<10} 14d={n14:>2}  30d={n30:>2}')

# mix hypothesis check: theme -> bucket mapping via keywords
print('\n=== monthly mix check (feed, last 30d) — theme x account ===')
for acct in ('drey_ig', 'kevin_ig', 'club_ig'):
    d = [r for r in rows if r['account'] == acct and r['feed'] and r['date_dt'] > TODAY - datetime.timedelta(days=30)]
    if not d:
        continue
    cnt = Counter(r['theme'] for r in d)
    print(f'  {acct}: ' + ', '.join(f'{k}={v}' for k, v in cnt.most_common()))
