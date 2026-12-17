#!/usr/bin/env python3
"""AM 2026-12-17 late check: did the 11a slot fire? Single-day pull for both founders."""
import json, urllib.request, ast

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']
ACCOUNTS = {'drey': '6a1c7e1e2b2567671a7f25ee', 'kevin': '6a1c97b22b2567671a7ff845'}

def get(url):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read().decode()

for name, acc_id in ACCOUNTS.items():
    url = (f"https://getlate.dev/api/v1/analytics?platform=instagram"
           f"&accountId={acc_id}&fromDate=2026-12-17&toDate=2026-12-17&limit=50&page=1")
    try:
        res = json.loads(get(url))
        if isinstance(res, dict) and isinstance(res.get('result'), str):
            try:
                res = ast.literal_eval(res['result'])
            except Exception:
                res = json.loads(res['result'])
        posts = res.get('posts') or []
        print(f"===== {name.upper()} — {len(posts)} post(s) today =====")
        for p in posts:
            u = p.get('platformPostUrl') or ''
            an = p.get('analytics') or {}
            print(f"- {p.get('publishedAt')} | {p.get('mediaProductType')} | {u}")
            print(f"   views={an.get('views')} likes={an.get('likes')} comments={an.get('comments')} lastupd={an.get('lastUpdated')}")
            cap = str(p.get('content') or '').replace('\n', ' ')[:140]
            print(f"   cap: {cap}")
    except Exception as e:
        print(f'{name}: FAILED {e!r}')
