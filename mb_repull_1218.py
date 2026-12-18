#!/usr/bin/env python3
"""Morning Brief 2026-12-18 corrected: 14d window = 2026-12-04..2026-12-18 (from_date = 14 days ago).
Re-pull daily-metrics + follower-stats, rebuild parsed data."""
import json, urllib.request, urllib.error, ast, os

RAW = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw'
OUT = '/Users/andrethomas/.hermes/workspaces/chauncey/site/raw_brief'
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
FD, TD = '2026-12-04', '2026-12-18'
ACCOUNTS = {
    'drey': '6a1c7e1e2b2567671a7f25ee',
    'kevin': '6a1c97b22b2567671a7ff845',
}

def get(url):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read().decode()

def unwrap(raw):
    res = json.loads(raw)
    if isinstance(res, dict) and 'result' in res and isinstance(res['result'], str):
        try:
            return ast.literal_eval(res['result'])
        except Exception:
            return json.loads(res['result'])
    return res

dm = {}
for name, acc_id in ACCOUNTS.items():
    url = (f"https://getlate.dev/api/v1/analytics/daily-metrics?platform=instagram"
           f"&accountId={acc_id}&fromDate={FD}&toDate={TD}&attribution=received")
    dm[name] = unwrap(get(url))
    print(name, 'days:', len(dm[name]['dailyData']),
          'first:', dm[name]['dailyData'][0]['date'],
          'last:', dm[name]['dailyData'][-1]['date'])

with open(RAW + '/mb_dm_1218b.json', 'w') as f:
    json.dump(dm, f, indent=1, default=str)

fol = unwrap(get(f"https://getlate.dev/api/v1/accounts/follower-stats?accountIds=6a1c7e1e2b2567671a7f25ee,6a1c97b22b2567671a7ff845&fromDate={FD}&toDate={TD}"))
with open(RAW + '/mb_fol_1218b.json', 'w') as f:
    json.dump(fol, f, indent=1, default=str)
for acc in fol.get('accounts', []):
    print(acc['username'], 'current:', acc['currentFollowers'], 'growth:', acc['growth'],
          f"({acc['growthPercentage']}%)", 'points:', acc['dataPoints'])

# rebuild parsed with true prior7 (12-04..12-10)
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
        'prior7': window('2026-12-04', '2026-12-10'),
    }
    l7, p7 = parsed[name]['last7'], parsed[name]['prior7']
    print(name, 'last7:', json.dumps(l7))
    print(name, 'prior7 (7 true days):', json.dumps(p7))
    for k in ['reach', 'interactions']:
        if p7[k]:
            print(f"  WoW {k}: {l7[k]} vs {p7[k]} = {(l7[k]-p7[k])/p7[k]*100:+.1f}%")

with open(os.path.join(OUT, 'parsed2_2026-12-18.json'), 'w') as f:
    json.dump(parsed, f)
print('Saved parsed2_2026-12-18.json (corrected window)')
