# PM 2026-12-23: Zernio fresh pull — did Drey/Kevin post anything today (evening)? 3-day window.
import json, urllib.request

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']
API = 'https://getlate.dev/api/v1'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

for name, aid in [('drey_ig', '67d2fbc3d72fa6b672f79fa4'), ('kevin_ig', '6a1c97b22b2567671a7ff845')]:
    print('=' * 15, name, '=' * 15)
    d = get(f'analytics?platform=instagram&accountId={aid}&fromDate=2026-12-21&toDate=2026-12-23&limit=50&page=1')
    posts = d.get('posts', [])
    print('posts returned:', len(posts), '| totalPosts:', d.get('overview', {}).get('totalPosts'))
    for p in posts:
        an = p.get('analytics') or {}
        print('---', p.get('publishedAt'), p.get('platformPostUrl'))
        print('   views', an.get('views'), '| likes', an.get('likes'), '| comments', an.get('comments'),
              '| reach', an.get('reach'), '| avgWatchMs', an.get('igReelsAvgWatchTime'),
              '| completion', an.get('completionRate'), '| videoDur', an.get('videoDurationSeconds'))
        print('   caption[:180]:', str(p.get('content') or '')[:180].replace('\n', ' '))
