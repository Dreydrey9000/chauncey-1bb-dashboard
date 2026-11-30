#!/usr/bin/env python3
"""Supplementary exact stats for 2026-11-30 AM brief: reel watch-through,
last-30 medians, and latest Kevin captions. All quoted numbers print here.
"""
import csv
import statistics

CSV = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv"
rows = list(csv.DictReader(open(CSV, encoding='utf-8')))

def to_f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

def med(vals):
    v = [x for x in vals if x is not None]
    return statistics.median(v) if v else None

# Reel watch-through: watch_ms / (dur_s * 1000)
for acct in ('drey_ig', 'kevin_ig'):
    reels = feed_only([r for r in rows if r['account'] == acct and r.get('is_reel') == 'True'])
    ratios = []
    for r in reels:
        w, d = to_f(r['watch_ms']), to_f(r['dur_s'])
        if w and d:
            ratios.append(w / (d * 1000.0))
    print(acct, 'reel watch-through median:', repr(med(ratios)), 'n=', len(ratios))

# Last-30 (2026-11-01+) medians
for acct in ('drey_ig', 'kevin_ig'):
    sub = feed_only([r for r in rows if r['account'] == acct and r['date'] >= '2026-11-01'])
    reels = [r for r in sub if r.get('is_reel') == 'True']
    statics = [r for r in sub if r.get('is_reel') != 'True']
    print(acct, 'last30: n=', len(sub),
          'reels med=', repr(med([to_f(r['views']) for r in reels])), 'n_reels=', len(reels),
          'statics med=', repr(med([to_f(r['views']) for r in statics])), 'n_statics=', len(statics))

# All-time medians, labeled
for acct in ('drey_ig', 'kevin_ig'):
    sub = feed_only([r for r in rows if r['account'] == acct])
    reels = [r for r in sub if r.get('is_reel') == 'True']
    statics = [r for r in sub if r.get('is_reel') != 'True']
    print(acct, 'ALL-TIME: reels med=', repr(med([to_f(r['views']) for r in reels])), 'n=', len(reels),
          'statics med=', repr(med([to_f(r['views']) for r in statics])), 'n=', len(statics))

# Kevin latest 5 feed posts with captions
print('\n=== KEVIN IG latest 5 ===')
ksub = sorted(feed_only([r for r in rows if r['account'] == 'kevin_ig']), key=lambda r: r['ts'], reverse=True)[:5]
for r in ksub:
    print('>>', r['date'], '| views', r['views'], '| reel', r['is_reel'], '| theme', r['theme'])
    print('   ', r['content'][:260].replace('\n', ' | '))
    print()

# Like rates on candidate imitation reels (from this run's pull)
cands = {
    'rowan 11-18': (5459, 122522),
    'rowan 11-23': (1904, 95338),
    'bedros 11-29': (2222, 213291),
    'gerard 11-27': (None, 152866),
}
print('\n=== candidate like rates ===')
for k, (l, v) in cands.items():
    if l and v:
        print(k, 'likes/views =', repr(round(l / v * 100, 2)), '%')
    else:
        print(k, 'likes unavailable')
