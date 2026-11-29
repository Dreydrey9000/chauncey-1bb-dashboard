# Fetch FULL captions for Drey's two newest reels (Zernio single-window GET),
# verify slogan / comment-word close, recompute quoted medians + zero-comment streak.
# Sources: Zernio REST (this run), posts_all.csv (6:31a snapshot), raw/pm_delta_2026-11-29.json (this run).
import json, os, csv, urllib.request, statistics
from datetime import datetime, timezone, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'
ET = timezone(timedelta(hours=-5))

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

print('=== Zernio drey_ig full captions, 2026-11-28..30 UTC window ===')
d = get('analytics?platform=instagram&accountId=6a1c7e1e2b2567671a7f25ee&fromDate=2026-11-28&toDate=2026-11-30&limit=50&page=1')
for p in d.get('posts', []):
    an = p.get('analytics') or {}
    ts = p.get('publishedAt')
    try:
        et = datetime.fromisoformat(ts.replace('Z', '+00:00')).astimezone(ET)
        ts_et = et.strftime('%Y-%m-%d %I:%M%p ET')
    except Exception:
        ts_et = ts
    print(f"\n--- {p.get('platformPostUrl')} | posted {ts_et} | views={an.get('views')} likes={an.get('likes')} comments={an.get('comments')}")
    print('FULL CAPTION:')
    print(p.get('content'))

# --- fresh values from this run's pm_delta ---
pm = json.load(open(os.path.join(BASE, 'raw', 'pm_delta_2026-11-29.json')))
fresh = {}
for acct, posts in pm.get('fresh', {}).items():
    if isinstance(posts, list):
        for o in posts:
            fresh[o['url']] = o
print('\n=== fresh-pull views/comments (this run, ~6:02p ET) ===')
for url, o in fresh.items():
    print(url, 'views=', o.get('views'), 'comments=', o.get('comments'), 'likes=', o.get('likes'))

# --- CSV rows: drey_ig feed, with fresh overrides ---
rows = []
with open(os.path.join(BASE, 'posts_all.csv'), newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if '/stories/' in (r.get('url') or '') or (r.get('content') or '').strip() == '':
            continue
        rows.append(r)

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def merged(acct):
    out = []
    for r in rows:
        if r['account'] != acct:
            continue
        it = {'url': r['url'], 'ts': r['ts'], 'date': r['date'], 'is_reel': r['is_reel'],
              'theme': r['theme'], 'views': num(r['views']), 'comments': num(r['comments']) or 0}
        if r['url'] in fresh:
            fo = fresh[r['url']]
            it['views'] = fo.get('views') if fo.get('views') is not None else it['views']
            it['comments'] = fo.get('comments') if fo.get('comments') is not None else it['comments']
            it['fresh'] = True
        out.append(it)
    # add today's fresh-only posts (not yet in CSV)
    known = {i['url'] for i in out}
    for url, o in fresh.items():
        if url not in known and 'instagram.com' in url and acct == 'drey_ig':
            out.append({'url': url, 'ts': o.get('posted_at'), 'date': '2026-11-29',
                        'is_reel': 'True' if '/reel/' in url else 'False', 'theme': '?',
                        'views': o.get('views'), 'comments': o.get('comments') or 0, 'fresh': True})
    out.sort(key=lambda i: str(i['ts']), reverse=True)
    return out

drey = merged('drey_ig')
print('\n=== drey_ig newest 8 feed posts (fresh-override) ===')
for i in drey[:8]:
    print(f"{i['ts']} | views={i['views']} comments={i['comments']} reel={i['is_reel']} {i['url']}")

# zero-comment streak
streak = 0
last_commented = None
for i in drey:
    if (i['comments'] or 0) == 0:
        streak += 1
    else:
        last_commented = i
        break
print(f"\ndrey_ig zero-comment streak: {streak} feed posts; last commented post: {last_commented['url'] if last_commented else None} at {last_commented['ts'] if last_commented else None} ({last_commented['comments'] if last_commented else None} comments)")

# medians (exact, feed only)
def median_rows(acct, pred, since=None):
    vals = [i['views'] for i in merged(acct) if i['views'] is not None and pred(i) and (since is None or i['date'] >= since)]
    return statistics.median(vals), len(vals)

for label, acct, pred, since in [
    ('drey_ig reels since 11-01', 'drey_ig', lambda i: i['is_reel'] == 'True', '2026-11-01'),
    ('drey_ig statics since 11-01', 'drey_ig', lambda i: i['is_reel'] == 'False', '2026-11-01'),
    ('drey_ig ai_systems since 10-30', 'drey_ig', lambda i: i['theme'] == 'ai_systems', '2026-10-30'),
    ('kevin_ig statics since 11-01', 'kevin_ig', lambda i: i['is_reel'] == 'False', '2026-11-01'),
    ('kevin_ig reels since 10-30', 'kevin_ig', lambda i: i['is_reel'] == 'True', '2026-10-30'),
]:
    m, n = median_rows(acct, pred, since)
    print(f"{label}: median={m!r} (n={n})")
