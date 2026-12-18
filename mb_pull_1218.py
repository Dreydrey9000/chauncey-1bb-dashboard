#!/usr/bin/env python3
"""Morning Brief pull 2026-12-18: 14d daily-metrics for both founders
via Zernio REST (getlate.dev/api/v1, key ~/.zernio/config.json). Saves raw/mb_dm_1218.json."""
import json, urllib.request, urllib.error, ast, os

WS = '/Users/andrethomas/.hermes/workspaces/chauncey'
RAW = WS + '/dashboard/raw'
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']

FD, TD = '2026-12-05', '2026-12-18'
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

health = None
try:
    health = unwrap(get('https://getlate.dev/api/v1/accounts/health'))
    print('HEALTH OK:', json.dumps(health)[:600])
except Exception as e:
    print(f'HEALTH FAILED: {type(e).__name__}: {e}')
print()

out = {}
for name, acc_id in ACCOUNTS.items():
    try:
        url = (f"https://getlate.dev/api/v1/analytics/daily-metrics?platform=instagram"
               f"&accountId={acc_id}&fromDate={FD}&toDate={TD}&attribution=received")
        data = unwrap(get(url))
        out[name] = data
        print(f"===== {name.upper()} daily-metrics {FD}..{TD} =====")
        print(json.dumps(data)[:400])
    except Exception as e:
        out[name] = {'error': f'{type(e).__name__}: {e}'}
        print(f"{name}: FAILED {type(e).__name__}: {e}")
    print()

with open(RAW + '/mb_dm_1218.json', 'w') as f:
    json.dump(out, f, indent=1, default=str)
print('Saved mb_dm_1218.json')
