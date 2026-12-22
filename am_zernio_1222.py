# AM 2026-12-22: fresh Zernio REST pull (3-day window) — check for fresh founder posts
import json, urllib.request, datetime

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'.replace('~', '/Users/andrethomas')))['apiKey']
API = 'https://getlate.dev/api/v1'

ACCOUNTS = [
    ('drey_ig',  'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]
fd = '2026-12-19'
td = '2026-12-22'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

out = {}
for key, platform, aid in ACCOUNTS:
    try:
        d = get(f'analytics?platform={platform}&accountId={aid}&fromDate={fd}&toDate={td}&limit=50&page=1')
        posts = d.get('posts', [])
        rows = []
        for p in posts:
            an = p.get('analytics') or {}
            rows.append({
                'url': p.get('platformPostUrl'),
                'caption': str(p.get('content') or '')[:100],
                'posted_at': p.get('publishedAt'),
                'views': an.get('views'),
                'likes': an.get('likes'),
                'comments': an.get('comments'),
            })
        out[key] = rows
        print(f'=== {key}: {len(rows)} posts since {fd}')
        for o in rows:
            print(json.dumps(o, default=str)[:340])
    except Exception as e:
        out[key] = {'error': repr(e)[:300]}
        print(f'{key}: FAILED {e!r}')

json.dump({'fetched_at': datetime.datetime.now().isoformat(), 'fresh': out}, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/am_delta_1222.json', 'w'), default=str, indent=1)
print('\nsaved raw/am_delta_1222.json')
