# PM 2026-12-22: full single-post records (caption + retention) for Kevin's two posts today + Liam prior values
import json, urllib.request

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']
API = 'https://getlate.dev/api/v1'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

for name, aid in [('kevin_ig', '6a1c97b22b2567671a7ff845')]:
    d = get(f'analytics?platform=instagram&accountId={aid}&fromDate=2026-12-22&toDate=2026-12-22&limit=50&page=1')
    for p in d.get('posts', []):
        an = p.get('analytics') or {}
        print('=== POST', p.get('platformPostUrl'))
        print('caption FULL:', json.dumps(str(p.get('content') or ''))[:800])
        print('views', an.get('views'), 'likes', an.get('likes'), 'comments', an.get('comments'),
              'avgWatchMs', an.get('igReelsAvgWatchTime'), 'skipRate', an.get('reelsSkipRate'),
              'completion', an.get('completionRate'), 'reach', an.get('reach'), 'impressions', an.get('impressions'),
              'videoDur', an.get('videoDurationSeconds'))
        print()

# Liam prior values from saved pulls
import glob
for f in ['am_look_1221.json', 'pm_look_1221.json', 'am_look_1220.json']:
    try:
        d = json.load(open(f))
        if 'liamottley' in d:
            for r in (d['liamottley'].get('rows') or []):
                if 'DhGMBB1Njhl' in str(r.get('url')):
                    print('PRIOR', f, 'liam goodbye:', r.get('views'), 'v /', r.get('likes'), 'l /', r.get('comments'), 'c')
    except Exception as e:
        print(f, 'ERR', repr(e)[:120])
