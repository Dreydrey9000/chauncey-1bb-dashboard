#!/usr/bin/env python3
"""Evening check pull: Zernio daily-metrics REST (MCP OAuth revoked 2026-09-24).
Writes raw JSON to dashboard/raw/evening_<date>_daily.json for both founders."""
import json, urllib.request, urllib.error, datetime, time, sys

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']

today = datetime.date.today()
from_date = (today - datetime.timedelta(days=4)).isoformat()
to_date = today.isoformat()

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
        import ast
        try:
            return ast.literal_eval(res['result'])
        except Exception:
            return json.loads(res['result'])
    return res

out = {}
failures = []
for name, acc_id in ACCOUNTS.items():
    url = (f"https://getlate.dev/api/v1/analytics/daily-metrics?platform=instagram"
           f"&accountId={acc_id}&fromDate={from_date}&toDate={to_date}"
           f"&attribution=received")
    data = None
    try:
        data = unwrap(get(url))
        mode = 'attribution=received'
    except urllib.error.HTTPError as e:
        body = b''
        try:
            body = e.read()
        except Exception:
            pass
        print(f"{name}: HTTP {e.code} with attribution=received — {body[:300]!r}")
        try:
            url2 = (f"https://getlate.dev/api/v1/analytics/daily-metrics?platform=instagram"
                    f"&accountId={acc_id}&fromDate={from_date}&toDate={to_date}")
            data = unwrap(get(url2))
            mode = 'no-attribution-param'
        except Exception as e2:
            print(f"{name}: FAILED both — {type(e2).__name__}: {e2}")
            failures.append(name)
            continue
    if data is not None:
        out[name] = {'mode': mode, 'data': data}
        print(f"=== {name} ({mode}) ===")
        print(json.dumps(data, indent=1, default=str)[:4000])
    time.sleep(1)

if not out:
    print("NO DATA PULLED")
    sys.exit(1)

path = f"{BASE}/raw/evening_{today.isoformat()}_daily.json"
with open(path, 'w') as f:
    json.dump(out, f, indent=1, default=str)
print(f"\nSaved: {path}")
print(f"accounts_pulled={list(out.keys())} failures={failures}")
