#!/usr/bin/env python3
"""Morning Brief 2026-12-18: follower stats for both founders via Zernio REST."""
import json, urllib.request, urllib.error, ast, os

RAW = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw'
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
FD, TD = '2026-12-05', '2026-12-18'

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

try:
    ids = '6a1c7e1e2b2567671a7f25ee,6a1c97b22b2567671a7ff845'
    url = (f"https://getlate.dev/api/v1/accounts/follower-stats?accountIds={ids}"
           f"&fromDate={FD}&toDate={TD}")
    res = unwrap(get(url))
    with open(RAW + '/mb_fol_1218.json', 'w') as f:
        json.dump(res, f, indent=1, default=str)
    print('FOLLOWERS OK:')
    print(json.dumps(res, indent=1, default=str)[:3000])
except Exception as e:
    print(f'FOLLOWERS FAILED: {type(e).__name__}: {e}')
