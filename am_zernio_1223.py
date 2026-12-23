#!/usr/bin/env python3
"""AM 2026-12-23 inspire brief: fresh Zernio REST overlay of recent posts (3-day window)
for Drey IG + Kevin IG, saved to am_zernio_1223.json. Official API."""
import json, urllib.request, datetime, ast

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'.replace('~', '/Users/andrethomas')))['apiKey'] if False else json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']

ACCOUNTS = [
    ('drey_ig', 'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]

today = datetime.date.today()
from_date = (today - datetime.timedelta(days=4)).isoformat()
to_date = today.isoformat()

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
                'ts': p.get('publishedAt'),
                'url': p.get('platformPostUrl'),
                'content': str(p.get('content') or '')[:200],
                'views': a.get('views'), 'likes': a.get('likes'),
                'comments': a.get('comments'), 'shares': a.get('shares'), 'saves': a.get('saves'),
            })
        out[key] = {'status': 'ok', 'n': len(rows), 'rows': rows}
        print(key, 'ok n=', len(rows))
        for r in rows:
            print('  ', r['ts'], r['url'], 'v=', r['views'], 'l=', r['likes'], 'c=', r['comments'])
    except Exception as e:
        out[key] = {'status': 'failed', 'error': repr(e)[:200]}
        print(key, 'FAILED', repr(e)[:150])

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_zernio_1223.json', 'w'), indent=1)
print('saved am_zernio_1223.json')
