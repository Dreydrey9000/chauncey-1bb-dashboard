#!/usr/bin/env python3
"""Morning Brief 2026-12-18 step 2: build parsed data (by_day, last7, prior7) for chart + site.
Sources: dashboard/raw/mb_dm_1218.json (14d daily-metrics REST)."""
import json, os

RAW = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw'
OUT = '/Users/andrethomas/.hermes/workspaces/chauncey/site/raw_brief'
dm = json.load(open(RAW + '/mb_dm_1218.json'))

parsed = {}
for name in ['drey', 'kevin']:
    days = dm[name]['dailyData']
    by_day = {}
    for d in days:
        m = d['metrics']
        by_day[d['date']] = {
            'posts': d.get('postCount') or 0,
            'reach': m.get('reach') or 0,
            'impressions': m.get('impressions') or 0,
            'likes': m.get('likes') or 0,
            'comments': m.get('comments') or 0,
            'shares': m.get('shares') or 0,
            'saves': m.get('saves') or 0,
            'clicks': m.get('clicks') or 0,
        }

    def window(a, b):
        t = {'posts': 0, 'reach': 0, 'impressions': 0, 'likes': 0, 'comments': 0,
             'shares': 0, 'saves': 0, 'clicks': 0, 'interactions': 0}
        for date, v in by_day.items():
            if a <= date <= b:
                for k in ['posts', 'reach', 'impressions', 'likes', 'comments', 'shares', 'saves', 'clicks']:
                    t[k] += v[k]
                t['interactions'] += v['likes'] + v['comments'] + v['shares'] + v['saves']
        return t

    parsed[name] = {
        'by_day': by_day,
        'last7': window('2026-12-11', '2026-12-17'),
        'prior7': window('2026-12-05', '2026-12-10'),
    }
    print(name, 'last7:', json.dumps(parsed[name]['last7']))
    print(name, 'prior7:', json.dumps(parsed[name]['prior7']))

path = os.path.join(OUT, 'parsed2_2026-12-18.json')
with open(path, 'w') as f:
    json.dump(parsed, f)
print('Saved', path)
