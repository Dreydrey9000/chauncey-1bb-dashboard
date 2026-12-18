#!/usr/bin/env python3
"""Morning Brief 2026-12-18: WoW + yesterday stats. Clean version."""
import json

RAW = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw'
dm = json.load(open(RAW + '/mb_dm_1218.json'))

for name in ['drey', 'kevin']:
    days = dm[name]['dailyData']
    d17 = next((d for d in days if d['date'] == '2026-12-17'), None)
    mm = d17['metrics']
    inter = (mm['likes'] or 0) + (mm['comments'] or 0) + (mm['shares'] or 0) + (mm['saves'] or 0)
    er = inter / mm['reach'] * 100 if mm['reach'] else 0
    pc = d17.get('postCount')
    print(f"{name.upper()} 12-17: posts={pc} reach={mm['reach']} impr={mm['impressions']} "
          f"likes={mm['likes']} comm={mm['comments']} shares={mm['shares']} saves={mm['saves']} "
          f"inter={inter} ER={er:.2f}%")

    def window(a, b):
        tot = {'posts': 0, 'reach': 0, 'impressions': 0, 'likes': 0, 'comments': 0,
               'shares': 0, 'saves': 0, 'inter': 0}
        for d in days:
            if a <= d['date'] <= b:
                x = d['metrics']
                tot['posts'] += d.get('postCount') or 0
                tot['reach'] += x['reach'] or 0
                tot['impressions'] += x['impressions'] or 0
                tot['likes'] += x['likes'] or 0
                tot['comments'] += x['comments'] or 0
                tot['shares'] += x['shares'] or 0
                tot['saves'] += x['saves'] or 0
                tot['inter'] += (x['likes'] or 0) + (x['comments'] or 0) + (x['shares'] or 0) + (x['saves'] or 0)
        return tot

    cur = window('2026-12-11', '2026-12-17')
    prior = window('2026-12-05', '2026-12-10')
    print(f"  last7  (12-11..12-17): {cur}")
    print(f"  prior7 (12-05..12-10): {prior}")
    for k in ['reach', 'inter']:
        if prior[k]:
            pct = (cur[k] - prior[k]) / prior[k] * 100
            print(f"  WoW {k}: {cur[k]} vs {prior[k]} = {pct:+.1f}%")
    print()
