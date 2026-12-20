# PM 2026-12-20 stats: CSV + fresh overlay medians, lookalike ratios, ET age math, daily-metrics lag cross-check.
import json, csv, statistics, datetime, urllib.request, os

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = os.path.join(BASE, 'posts_all.csv')
ev = json.load(open(os.path.join(BASE, 'raw', 'evening_check.json')))
lk = json.load(open(os.path.join(BASE, 'pm_look_1220.json')))

# ---- 1. fresh overlay: map url -> fresh analytics from tonight's Zernio pull
fresh = {}
for key in ('drey_ig', 'kevin_ig'):
    for p in (ev['postlevel'].get(key) or {}).get('posts') or []:
        pa = p.get('analytics') or {}
        u = p.get('platformPostUrl')
        if u:
            fresh[u] = {'views': pa.get('views'), 'likes': pa.get('likes'), 'comments': pa.get('comments'),
                        'reach': pa.get('reach'), 'ts': p.get('publishedAt'), 'content': str(p.get('content') or '')}

rows = []
with open(CSV) as f:
    for r in csv.DictReader(f):
        rows.append(r)

def num(x):
    try:
        return int(float(x))
    except Exception:
        return None

def views_of(r):
    v = num(r.get('views'))
    if r.get('url') in fresh and fresh[r['url']]['views'] is not None:
        v = fresh[r['url']]['views']
    return v

def comments_of(r):
    c = num(r.get('comments'))
    if r.get('url') in fresh and fresh[r['url']]['comments'] is not None:
        c = fresh[r['url']]['comments']
    return c

# ---- 2. Founder medians
def is_feed(r):
    u = r.get('url') or ''
    return '/stories/' not in u

drey_ig = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r)]
kevin_ig = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r)]

# Drey Dec reels (is_reel True, date 2026-12-*)
drey_dec_reels = [r for r in drey_ig if r.get('is_reel') == 'True' and r['date'].startswith('2026-12')]
dv = [views_of(r) for r in drey_dec_reels]
dv = [v for v in dv if v is not None]
print('DREY Dec reels: n=%d median=%r values=%s' % (len(dv), statistics.median(dv), sorted(dv)))

# Drey all-history statics (is_reel False, feed)
drey_statics = [r for r in drey_ig if r.get('is_reel') == 'False']
ds = [views_of(r) for r in drey_statics]
ds = [v for v in ds if v is not None]
print('DREY statics all-history: n=%d median=%r' % (len(ds), statistics.median(ds)))

# Drey last feed post
dl = max(drey_ig, key=lambda r: r['ts'])
print('DREY last feed post: %s %s v=%s c=%s' % (dl['date'], dl['url'], views_of(dl), comments_of(dl)))

# Kevin Dec reels: CSV + fresh overlay + today's new reel from fresh pull (not in CSV)
kevin_dec_reels = [r for r in kevin_ig if r.get('is_reel') == 'True' and r['date'].startswith('2026-12')]
kv_rows = []
for r in kevin_dec_reels:
    kv_rows.append({'url': r['url'], 'date': r['date'], 'ts': r['ts'], 'views': views_of(r), 'comments': comments_of(r)})
# add today's reel(s) from fresh not in CSV
for u, fr in fresh.items():
    if 'kclavier' in u and '/reel/' in u and fr['ts'] and fr['ts'][:10] == '2026-12-20':
        if not any(x['url'] == u for x in kv_rows):
            kv_rows.append({'url': u, 'date': '2026-12-20', 'ts': fr['ts'], 'views': fr['views'], 'comments': fr['comments']})
kvv = [x['views'] for x in kv_rows if x['views'] is not None]
kvv_sorted = sorted(kvv)
print('KEVIN Dec reels: n=%d median=%r values=%s' % (len(kvv), statistics.median(kvv), kvv_sorted))
rank = 1 + sum(1 for v in kvv if v > (fresh.get('https://www.instagram.com/reel/DhLSIfqxzSg/', {}) or {}).get('views'))
print('KEVIN today reel rank among Dec reels (1=best): %d' % rank)

# Kevin Dec statics
kevin_dec_statics = [r for r in kevin_ig if r.get('is_reel') == 'False' and r['date'].startswith('2026-12')]
ksv = [views_of(r) for r in kevin_dec_statics]
ksv = [v for v in ksv if v is not None]
print('KEVIN Dec statics: n=%d median=%r' % (len(ksv), statistics.median(ksv)))

# Kevin recent posts w/ fresh values (12-16..12-20)
print('\nKEVIN recent feed posts (fresh overlay):')
for r in sorted(kevin_ig, key=lambda x: x['ts'])[-8:]:
    print('  %s v=%s c=%s %s' % (r['ts'][:16], views_of(r), comments_of(r), (r['url'] or '')[-30:]))
for u, fr in fresh.items():
    if 'kclavier' in u and '/reel/' in u and fr['ts'] and fr['ts'][:10] == '2026-12-20' and not any(x['url'] == u for x in [{'url': r['url']} for r in kevin_ig]):
        print('  NEW %s v=%s c=%s %s' % (fr['ts'][:16], fr['views'], fr['comments'], u))

# ---- 3. Lookalike stats (tonight's pull)
rowan = [r for r in lk['rowancheung']['rows'] if str(r['date']) >= '2026-12-0' and str(r['date']) <= '2026-12-2']
dec_window = [r for r in rowan if '2026-12-09' <= str(r['date'])[:10] <= '2026-12-19']
rv = sorted(int(r['views']) for r in dec_window)
print('\nROWAN Dec window (12-09..12-18, n=%d): median=%r values=%s' % (len(rv), statistics.median(rv), rv))
today_rowan = lk['rowancheung']['rows'][0]
print('ROWAN today: %s v=%s l=%s c=%s %s' % (today_rowan['date'], today_rowan['views'], today_rowan['likes'], today_rowan['comments'], today_rowan['url']))
med = statistics.median(rv)
print('ROWAN ratio today/median = %.2fx' % (int(today_rowan['views']) / med))

gerard = lk['gerardadams']['rows']
g_dec = [r for r in gerard if '2026-12' in str(r['date'])[:7]]
gv = sorted(int(r['views']) for r in g_dec)
print('\nGERARD Dec reels: n=%d median=%r' % (len(gv), statistics.median(gv)))
print('GERARD newest: %s v=%s l=%s c=%s %s' % (gerard[0]['date'], gerard[0]['views'], gerard[0]['likes'], gerard[0]['comments'], gerard[0]['url']))
gc = sorted(int(r['comments']) for r in g_dec)
print('GERARD Dec comments median=%r' % statistics.median(gc))
g_recent_sorted = sorted(g_dec, key=lambda r: int(r['views']), reverse=True)
print('GERARD rank of 12-17 reel by views among Dec (n=%d): %d' % (len(gv), 1 + [r['url'] for r in g_recent_sorted].index('https://www.instagram.com/reel/DhDp5dtBG0-/')))

# ---- 4. Age math in ET
def age_et(ts_utc):
    t = datetime.datetime.fromisoformat(ts_utc.replace('Z', '+00:00'))
    now = datetime.datetime.now(datetime.timezone.utc)
    h = (now - t).total_seconds() / 3600.0
    return h
print('\nAGES (hours, ET-based UTC math):')
print('  Kevin today reel: %.1fh' % age_et('2026-12-20T16:01:00Z'))
print('  Kevin recap 12-19 reel (fresh v=%s): %.1fh' % (fresh.get('https://www.instagram.com/reel/DhJFpqjya-L/', {}).get('views'), age_et('2026-12-19T19:35:53Z')))
print('  Rowan today reel: %.1fh' % age_et(today_rowan['date'][:19] + 'Z' if not str(today_rowan['date']).endswith('Z') else today_rowan['date']))
print('  Gerard 12-17 reel: %.1fh' % age_et('2026-12-17T16:54:32Z'))
print('  Kevin out-west static: %.1fh' % age_et('2026-12-19T13:39:27Z'))
print('  Kevin Friday static: %.1fh' % age_et('2026-12-19T01:50:36Z'))

# ---- 5. daily-metrics cross-check (12-04 rule: agree => not lag)
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'
def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

for name, acc in (('kevin_ig', '6a1c97b22b2567671a7ff845'), ('drey_ig', '6a1c7e1e2b2567671a7f25ee')):
    try:
        d = get(f'analytics/daily-metrics?platform=instagram&accountId={acc}&fromDate=2026-12-20&toDate=2026-12-20')
        print('\ndaily-metrics %s today: %s' % (name, json.dumps(d)[:600]))
    except Exception as e:
        print('\ndaily-metrics %s FAILED: %r' % (name, e))
