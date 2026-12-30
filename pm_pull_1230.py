# PM 2026-12-30 founder pull — Zernio REST (canonical path), 3-day window for evening beat/miss
# Writes raw/pm_zern_1230.json: {accounts: {...posts...}, daily: {...}}
import json, os, urllib.request, urllib.error

BASE = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'

ACCOUNTS = [
    ('drey_ig',  'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]
fd, td = '2026-12-28', '2026-12-30'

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
                'views': an.get('views'), 'likes': an.get('likes'),
                'comments': an.get('comments'), 'reach': an.get('reach'),
            })
        posts = sorted(posts, key=lambda p: str(p.get('publishedAt')), reverse=True)
        out['accounts'][key] = {'posts': posts}
        print('=== %s: %d posts %s..%s' % (key, len(posts), fd, td))
        for p in posts:
            print('  %s %sv %sc %sl %s' % (str(p['publishedAt'])[:19], p['views'], p['comments'], p['likes'], (p['url'] or '')[-42:]))
    except Exception as e:
        out['accounts'][key] = {'error': repr(e)[:300]}
        print('%s: FAILED %r' % (key, e))

for key, platform, aid in ACCOUNTS:
    got = None
    for path in (f'analytics/daily-metrics?platform={platform}&accountId={aid}&fromDate=2026-12-28&toDate={td}',
                 f'analytics/daily-metrics?account_id={aid}&fromDate=2026-12-28&toDate={td}'):
        try:
            got = get(path)
            break
        except Exception:
            continue
    if got is None:
        print('%s: daily-metrics unavailable' % key)
        out['daily'][key] = 'unavailable'
    else:
        out['daily'][key] = got
        s = json.dumps(got, default=str)
        print('=== %s daily-metrics 12-28..12-30: %s' % (key, s[:800]))

with open(os.path.join(BASE, 'raw', 'pm_zern_1230.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved raw/pm_zern_1230.json')
