#!/usr/bin/env python3
"""Inspect full field structure of mb_dm_1218.json (daily-metrics REST)."""
import json

d = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/mb_dm_1218.json'))
print('top keys:', list(d.keys()))
for name in ['drey', 'kevin']:
    dd = d[name]
    print(f"\n{name} keys: {list(dd.keys()) if isinstance(dd, dict) else type(dd)}")
    if isinstance(dd, dict):
        days = dd.get('dailyData', [])
        print(f"  {len(days)} dailyData rows; first row keys:")
        if days:
            print('  row keys:', list(days[0].keys()))
            print('  metrics keys:', list(days[0]['metrics'].keys()))
            print('  12-17 full row:', json.dumps(next(r for r in days if r['date'] == '2026-12-17'), default=str))
        for k in dd:
            if k != 'dailyData':
                v = dd[k]
                print(f"  {k}: {json.dumps(v, default=str)[:300]}")
