#!/usr/bin/env python3
"""Morning Brief 2026-12-18: compute all stats from mb_dm_1218.json + mb_fol_1218.json."""
import json

RAW = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw'
dm = json.load(open(RAW + '/mb_dm_1218.json'))
fol = json.load(open(RAW + '/mb_fol_1218.json'))

for name in ['drey', 'kevin']:
    data = dm[name]
    days = data.get('dailyData', [])
    print(f"===== {name.upper()} ({len(days)} days) =====")
    for d in days:
        m = d.get('metrics') or {}
        pc = d.get('postCount')
        print(f"{d['date']} posts={pc} reach={m.get('reach')} impr={m.get('impressions')} "
              f"likes={m.get('likes')} comm={m.get('comments')} shares={m.get('shares')} "
              f"saves={m.get('saves')} clicks={m.get('clicks')}")
    print()

# follower series
for acc in fol.get('accounts', []):
    print(f"===== {acc['username']} followers =====")
    print(f"current={acc['currentFollowers']} growth14d={acc['growth']} ({acc['growthPercentage']}%) "
          f"points={acc['dataPoints']}")
    s = fol.get('stats', {}).get(acc['_id'], [])
    for r in s:
        print(f"{r['date']} {r['followers']}")
    print()
