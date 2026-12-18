#!/usr/bin/env python3
"""Morning Brief 2026-12-18: posts 12-11..12-18 per founder for WHY analysis."""
import json, urllib.request, urllib.error, ast, os

RAW = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw'
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
FD, TD = '2026-12-11', '2026-12-18'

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

out = {}
for name, acc_id in ACCOUNTS.items():
    url = (f"https://getlate.dev/api/v1/analytics?platform=instagram"
           f"&accountId={acc_id}&fromDate={FD}&toDate={TD}&limit=50&page=1")
    data = unwrap(get(url))
    posts = data.get('posts') or []
    print(f"===== {name.upper()} — {len(posts)} post(s) {FD}..{TD} =====")
    rows = []
    for p in posts:
        u = p.get('platformPostUrl') or p.get('url') or ''
        an = p.get('analytics') or {}
        cap = str(p.get('content') or '').replace('\n', ' ')[:110]
        mpt = p.get('mediaProductType') or ''
        print(f"- {p.get('publishedAt')} | {mpt} | {u}")
        print(f"   views={an.get('views')} likes={an.get('likes')} comments={an.get('comments')} "
              f"shares={an.get('shares')} saves={an.get('saves')} reach={an.get('reach')} "
              f"lastupd={an.get('lastUpdated')}")
        print(f"   cap: {cap}")
        rows.append({'publishedAt': p.get('publishedAt'), 'type': mpt, 'url': u,
                     'views': an.get('views'), 'likes': an.get('likes'),
                     'comments': an.get('comments'), 'shares': an.get('shares'),
                     'saves': an.get('saves'), 'reach': an.get('reach'),
                     'caption': cap})
    out[name] = rows
    print()

with open(RAW + '/mb_posts_1218.json', 'w') as f:
    json.dump(out, f, indent=1, default=str)
print('Saved mb_posts_1218.json')
