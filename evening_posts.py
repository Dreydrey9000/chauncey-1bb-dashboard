#!/usr/bin/env python3
"""Evening check context: pull today's individual posts (analytics endpoint, today only)
for both founders so the analysis can name what actually ran today."""
import json, urllib.request, urllib.error, datetime, ast, sys

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']
today = datetime.date.today().isoformat()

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
           f"&accountId={acc_id}&fromDate={today}&toDate={today}&limit=50&page=1")
    try:
        data = unwrap(get(url))
    except Exception as e:
        print(f"{name}: FAILED {type(e).__name__}: {e}")
        sys.exit(1)
    posts = data.get('posts') or []
    print(f"\n===== {name.upper()} — {len(posts)} post(s) today =====")
    for p in posts:
        cap = (p.get('caption') or '')[:90].replace('\n', ' ')
        print(f"- {p.get('publishedAt')} | type={p.get('type')} | views={p.get('views')} reach={p.get('reach')} likes={p.get('likes')} comments={p.get('comments')} shares={p.get('shares')} saves={p.get('saves')}")
        print(f"  cap: {cap}")
    out[name] = data

path = f"/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/evening_{today}_posts.json"
with open(path, 'w') as f:
    json.dump(out, f, indent=1, default=str)
print(f"\nSaved: {path}")
