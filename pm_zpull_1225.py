# PM 2026-12-25: Zernio REST evening pull — post-level 3-day window for both founders.
# Fields: platformPostUrl/content/publishedAt; per-post stats in `analytics` sub-dict.
# Saves flat {drey_ig: {total, posts:[{publishedAt,url,content,views,likes,comments,reach}]}} to raw/pm_zernio_1225.json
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

out, failed = {}, []
for key, acc_id in accounts:
    url = (f"{BASE}/analytics?platform=instagram&accountId={acc_id}"
           f"&fromDate={from_date}&toDate={to_date}&limit=50&page=1")
    try:
        data = unwrap(get(url))
        posts = []
        for p in (data.get('posts') or []):
            a = p.get('analytics') or {}
            posts.append({
                'publishedAt': p.get('publishedAt'),
                'url': p.get('platformPostUrl'),
                'content': p.get('content'),
                'views': a.get('views'),
                'likes': a.get('likes'),
                'comments': a.get('comments'),
                'reach': a.get('reach'),
            })
        posts.sort(key=lambda p: str(p.get('publishedAt') or ''), reverse=True)
        out[key] = {'total': data.get('totalPosts'), 'posts': posts}
        print(f"=== {key} OK: {len(posts)} posts in {from_date}..{to_date}")
        for p in posts:
            print(f"  {p['publishedAt']} | v={p['views']} l={p['likes']} c={p['comments']} | {p['url']}")
            cap = str(p['content'] or '')
            if cap:
                print(f"      {cap[:110].replace(chr(10), ' ')}")
    except urllib.error.HTTPError as e:
        failed.append(key)
        print(f"{key}: HTTP {e.code} {e.read()[:200]}")
    except Exception as e:
        failed.append(key)
        print(f"{key}: FAILED {type(e).__name__}: {e}")

with open(os.path.join(OUT, 'pm_zernio_1225.json'), 'w') as f:
    json.dump({'window': [from_date, to_date], 'accounts': out, 'failed': failed}, f, default=str)
print('SUMMARY failed=' + json.dumps(failed))
