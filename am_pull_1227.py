# AM 2026-12-27 founder pull — Zernio REST (OAuth revoked; this is the canonical path)
# Writes raw/am_zpull_1227.json: {accounts: {drey_ig: {posts:[...]}, kevin_ig: {posts:[...]}}}
# Plus prints daily-metrics for freshness context (posts vs daily totals).
import json, os, urllib.request, urllib.error

BASE = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'

ACCOUNTS = [
    ('drey_ig',  'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]
fd, td = '2026-12-22', '2026-12-27'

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
            print('  %s %sv/%sc %s' % (str(p['publishedAt'])[:19], p['views'], p['comments'], (p['url'] or '')[-42:]))
    except Exception as e:
        out['accounts'][key] = {'error': repr(e)[:300]}
        print(f'{key}: FAILED {e!r}')

# daily-metrics (freshness cross-check) — try both path shapes, tolerate failure
for key, platform, aid in ACCOUNTS:
    got = None
    for path in (f'analytics/daily-metrics?platform={platform}&accountId={aid}&fromDate=2026-12-25&toDate={td}',
                 f'analytics/daily-metrics?account_id={aid}&fromDate=2026-12-25&toDate={td}'):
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
        print(f'=== {key} daily-metrics 12-25..12-27: {s[:600]}')

with open(os.path.join(BASE, 'raw', 'am_zpull_1227.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved raw/am_zpull_1227.json')
