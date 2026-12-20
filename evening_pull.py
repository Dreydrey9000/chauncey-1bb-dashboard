#!/usr/bin/env python3
"""Evening check pull: CANONICAL Zernio daily-metrics endpoint (attribution=received)
for Drey + Kevin IG — the REST equivalent of mcp__zernio__analytics_get_daily_metrics.
Post-level pull kept only as secondary context (per-post detail).
Writes raw/evening_check.json."""
import json, urllib.request, urllib.error, ast, datetime, os

KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
BASE = 'https://getlate.dev/api/v1'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw')

def get(url):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read())

def unwrap(res):
    if isinstance(res, dict) and 'result' in res and isinstance(res['result'], str):
        try:
            return ast.literal_eval(res['result'])
        except Exception:
            return json.loads(res['result'])
    return res

today = datetime.date.today()
from_date = (today - datetime.timedelta(days=4)).isoformat()
to_date = today.isoformat()

accounts = [
    ('drey_ig', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', '6a1c97b22b2567671a7ff845'),
]

daily, postlevel, failed = {}, {}, []
for key, acc_id in accounts:
    # 1) canonical daily-metrics, attribution=received
    url = (f"{BASE}/analytics/daily-metrics?platform=instagram&accountId={acc_id}"
           f"&fromDate={from_date}&toDate={to_date}&attribution=received")
    try:
        daily[key] = unwrap(get(url))
        print(f"=== {key} daily-metrics OK ({from_date}..{to_date})")
    except urllib.error.HTTPError as e:
        failed.append(key + ':daily')
        print(f"{key} daily-metrics: HTTP {e.code} {e.read()[:200]}")
    except Exception as e:
        failed.append(key + ':daily')
        print(f"{key} daily-metrics: FAILED {type(e).__name__}: {e}")

    # 2) post-level for per-post context only (NOT for daily aggregation)
    url2 = (f"{BASE}/analytics?platform=instagram&accountId={acc_id}"
            f"&fromDate={from_date}&toDate={to_date}&limit=50&page=1")
    try:
        postlevel[key] = unwrap(get(url2))
        print(f"{key} post-level OK: {len(postlevel[key].get('posts') or [])} posts")
    except Exception as e:
        failed.append(key + ':posts')
        print(f"{key} post-level: FAILED {type(e).__name__}: {e}")

with open(os.path.join(OUT, 'evening_check.json'), 'w') as f:
    json.dump({'window': [from_date, to_date], 'daily': daily,
               'postlevel': postlevel, 'failed': failed}, f, default=str)
print("SUMMARY daily=" + json.dumps(list(daily.keys())) + " failed=" + json.dumps(failed))
