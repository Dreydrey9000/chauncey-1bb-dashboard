#!/usr/bin/env python3
"""Evening beat/miss ground truth: Zernio REST (getlate.dev) — post-level 3-day window
(verified caller pattern: evening_pull.py / pm_inspire_pull.py; fields platformPostUrl/content/publishedAt,
per-post stats in `analytics` sub-dict). Writes raw/pm_pull_1221.json."""
import json, urllib.request, urllib.error, ast, datetime, os

KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
BASE = 'https://getlate.dev/api/v1'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw')

def get(url):
    req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + KEY})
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
from_date = (today - datetime.timedelta(days=3)).isoformat()
to_date = today.isoformat()

accounts = [
    ('drey_ig', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', '6a1c97b22b2567671a7ff845'),
]

postlevel, failed = {}, []
for key, acc_id in accounts:
    url = (f"{BASE}/analytics?platform=instagram&accountId={acc_id}"
           f"&fromDate={from_date}&toDate={to_date}&limit=50&page=1")
    try:
        postlevel[key] = unwrap(get(url))
        posts = postlevel[key].get('posts') or []
        print(f"=== {key} post-level OK: {len(posts)} posts in {from_date}..{to_date}")
        for p in posts:
            a = p.get('analytics') or {}
            print(f"  {p.get('publishedAt')} | views={a.get('views')} likes={a.get('likes')} comments={a.get('comments')} | {p.get('platformPostUrl')}")
            cap = str(p.get('content') or '')
            print(f"      {cap[:110].replace(chr(10),' ')}")
    except urllib.error.HTTPError as e:
        failed.append(key)
        print(f"{key}: HTTP {e.code} {e.read()[:200]}")
    except Exception as e:
        failed.append(key)
        print(f"{key}: FAILED {type(e).__name__}: {e}")

with open(os.path.join(OUT, 'pm_pull_1221.json'), 'w') as f:
    json.dump({'window': [from_date, to_date], 'postlevel': postlevel, 'failed': failed}, f, default=str)
print("SUMMARY failed=" + json.dumps(failed))
