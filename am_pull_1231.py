# AM 2026-12-31 founder pull — Zernio REST (canonical path), 6-day window
# Writes raw/am_zern_1231.json: {accounts: {drey_ig, kevin_ig}, daily}
import json, os, urllib.request
BASE = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'

ACCOUNTS = [
    ('drey_ig', 'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]
fd, td = '2026-12-26', '2026-12-31'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

out = {'accounts': {}, 'daily': {}}
for key, platform, aid in ACCOUNTS:
    try:
        d = get(f'analytics?platform={platform}&accountId={aid}&fromDate={fd}&toDate={td}&limit=50&page=1')
        posts = []
        for p in d.get('posts', []):
            an = p.get('analytics') or {}
            posts.append({
                'url': p.get('platformPostUrl'),
                'content': str(p.get('content') or ''),
                'publishedAt': p.get('publishedAt'),
                'views': an.get('views'),
                'likes': an.get('likes'),
                'comments': an.get('comments'),
                'reach': an.get('reach'),
            })
        posts = sorted(posts, key=lambda p: str(p.get('publishedAt')), reverse=True)
        out['accounts'][key] = {'posts': posts}
        print(f'=== {key}: {len(posts)} posts {fd}..{td}')
        for p in posts:
            print('  %s %sv/%sc/%sl %s' % (str(p['publishedAt'])[:19], p['views'], p['comments'], p['likes'], (p['url'] or '')[-42:]))
    except Exception as e:
        out['accounts'][key] = {'error': repr(e)[:300]}
        print(f'{key}: FAILED {e!r}')

for key, platform, aid in ACCOUNTS:
    got = None
    for path in (f'analytics/daily-metrics?platform={platform}&accountId={aid}&fromDate=2026-12-29&toDate={td}',
                 f'analytics/daily-metrics?account_id={aid}&fromDate=2026-12-29&toDate={td}'):
        try:
            got = get(path)
            break
        except Exception:
            continue
    if got is None:
        print(f'{key}: daily-metrics unavailable')
        out['daily'][key] = 'unavailable'
    else:
        out['daily'][key] = got
        s = json.dumps(got, default=str)
        print(f'=== {key} daily-metrics 12-29..12-31: {s[:700]}')

with open(os.path.join(BASE, 'raw', 'am_zern_1231.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved raw/am_zern_1231.json')
