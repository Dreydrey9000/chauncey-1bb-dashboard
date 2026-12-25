# AM 2026-12-25: save fresh Zernio founder pulls (12-21 -> 12-25 window) to JSON for the calc script
import json, urllib.request

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']
API = 'https://getlate.dev/api/v1'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

out = {}
for name, aid in [('drey_ig', '6a1c7e1e2b2567671a7f25ee'), ('kevin_ig', '6a1c97b22b2567671a7ff845')]:
    d = get(f'analytics?platform=instagram&accountId={aid}&fromDate=2026-12-21&toDate=2026-12-25&limit=50&page=1')
    posts = []
    for p in d.get('posts', []):
        an = p.get('analytics') or {}
        posts.append({
            'publishedAt': p.get('publishedAt'),
            'url': p.get('platformPostUrl'),
            'content': str(p.get('content') or ''),
            'views': an.get('views'), 'likes': an.get('likes'), 'comments': an.get('comments'),
            'reach': an.get('reach'),
        })
    out[name] = {'total': d.get('overview', {}).get('totalPosts'), 'posts': posts}
    print(name, 'posts:', len(posts))

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_zernio_1225.json', 'w'), indent=1)
print('saved am_zernio_1225.json')
