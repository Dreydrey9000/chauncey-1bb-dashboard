#!/usr/bin/env python3
"""Evening delta 2026-11-30 PM: fresh Zernio pull for today's founder posts (3-day window)."""
import json, urllib.request, datetime, os, ast

KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']

ACCOUNTS = [
    ('drey_ig', 'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]

from_date = '2026-11-27'
to_date = '2026-12-01'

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

out = {}
for key, platform, acc_id in ACCOUNTS:
    url = (f"https://getlate.dev/api/v1/analytics?platform={platform}"
           f"&accountId={acc_id}&fromDate={from_date}&toDate={to_date}"
           f"&limit=50&page=1")
    try:
        data = unwrap(get(url))
        posts = data.get('posts') or []
        rows = []
        for p in posts:
            a = p.get('analytics') or {}
            rows.append({
                'posted_at': p.get('publishedAt'),
                'url': p.get('platformPostUrl'),
                'content': p.get('content'),
                'views': a.get('views'),
                'likes': a.get('likes'),
                'comments': a.get('comments'),
            })
        out[key] = rows
        print(f'{key}: {len(rows)} posts in window')
    except Exception as e:
        out[key] = {'error': f'{type(e).__name__}: {e}'}
        print(f'{key}: FAILED {type(e).__name__}: {e}')

os.makedirs('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw', exist_ok=True)
with open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/pm_delta_2026-11-30.json', 'w') as f:
    json.dump({'fetched_utc': datetime.datetime.utcnow().isoformat(), 'fresh': out}, f, indent=1, default=str)
print('saved raw/pm_delta_2026-11-30.json')
