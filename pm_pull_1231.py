# PM 2026-12-31 founder pull — Zernio REST daily-metrics, received attribution, 12-27..12-31
# Writes raw/pm_zern_1231.json: {daily: {drey_ig, kevin_ig}}
import json, os, urllib.request, urllib.error

BASE = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'

ACCOUNTS = [
    ('drey_ig',  'instagram', '6a1c7e1e2b2567671a7f25ee'),
    ('kevin_ig', 'instagram', '6a1c97b22b2567671a7ff845'),
]
fd, td = '2026-12-27', '2026-12-31'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

out = {'daily': {}}
for key, platform, aid in ACCOUNTS:
    got = None
    for path in (
        f'analytics/daily-metrics?platform={platform}&accountId={aid}&fromDate={fd}&toDate={td}&attribution=received',
        f'analytics/daily-metrics?platform={platform}&accountId={aid}&fromDate={fd}&toDate={td}',
    ):
        try:
            got = get(path)
            break
        except Exception as e:
            last = repr(e)[:200]
            continue
    if got is None:
        print('%s: daily-metrics unavailable (%s)' % (key, last))
        out['daily'][key] = 'unavailable'
    else:
        out['daily'][key] = got
        print('=== %s daily 12-27..12-31 (received):' % key)
        for d in (got.get('dailyData') or []):
            print(' ', d)

with open(os.path.join(BASE, 'raw', 'pm_zern_1231.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved raw/pm_zern_1231.json')
