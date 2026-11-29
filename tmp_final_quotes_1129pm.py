# FINAL quoted stats for the 2026-11-29 PM brief (story-excluded everywhere, fresh-override).
# Sources: posts_all.csv (6:31a snapshot) + raw/pm_delta_2026-11-29.json (6:02p fresh pull).
import csv, json, os, statistics
from datetime import datetime, timezone, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
ET = timezone(timedelta(hours=-5))

rows = []
with open(os.path.join(BASE, 'posts_all.csv'), newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if '/stories/' in (r.get('url') or '') or (r.get('content') or '').strip() == '':
            continue
        rows.append(r)

pm = json.load(open(os.path.join(BASE, 'raw', 'pm_delta_2026-11-29.json')))
fresh = {}
for acct, posts in pm.get('fresh', {}).items():
    if isinstance(posts, list):
        for o in posts:
            if '/stories/' in (o.get('url') or ''):   # story rows NEVER count as statics
                continue
            fresh[o['url']] = (o, acct)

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
            fo, _ = fresh[r['url']]
            if fo.get('views') is not None:
                it['views'] = fo['views']
            if fo.get('comments') is not None:
                it['comments'] = fo['comments']
        out.append(it)
    known = {i['url'] for i in out}
    for url, (fo, facct) in fresh.items():
        if facct == acct and url not in known:
            out.append({'url': url, 'ts': fo.get('posted_at'), 'date': '2026-11-29',
                        'is_reel': 'True' if '/reel/' in url else 'False', 'theme': '?',
                        'views': fo.get('views'), 'comments': fo.get('comments') or 0})
    out.sort(key=lambda i: str(i['ts']), reverse=True)
    return out

def med(items, pred=lambda i: True):
    vals = [i['views'] for i in items if i['views'] is not None and pred(i)]
    return (statistics.median(vals), len(vals)) if vals else (None, 0)

drey, kev = merged('drey_ig'), merged('kevin_ig')

print("=== QUOTED NUMBERS (feed-only, story-excluded, fresh-override 6:02p) ===")
m, n = med(drey, lambda i: i['is_reel'] == 'True' and i['date'] >= '2026-11-01')
print(f"drey_ig reels since 11-01: median={m!r} (n={n})")
m, n = med(drey, lambda i: i['is_reel'] == 'False' and i['date'] >= '2026-11-01')
print(f"drey_ig statics since 11-01: median={m!r} (n={n})")
m, n = med(drey, lambda i: i['theme'] in ('confession', 'room'))
print(f"drey_ig confession/room all-time: median={m!r} (n={n})")
m, n = med(drey, lambda i: i['theme'] == 'ai_systems' and i['date'] >= '2026-10-30')
print(f"drey_ig ai_systems since 10-30: median={m!r} (n={n})")

m, n = med(kev, lambda i: i['is_reel'] == 'False' and i['date'] >= '2026-11-01')
print(f"kevin_ig statics since 11-01: median={m!r} (n={n})")
m, n = med(kev, lambda i: i['is_reel'] == 'True' and i['date'] >= '2026-10-30')
print(f"kevin_ig reels since 10-30: median={m!r} (n={n})")

# Kevin 15-19h ET reels since 10-01 (AM quoted 1,503.5 n=10) — recompute with fresh
def ets(ts):
    try:
        return datetime.fromisoformat(ts.replace('Z', '+00:00')).astimezone(ET)
    except Exception:
        return None

win, other = [], []
for i in kev:
    if i['is_reel'] != 'True' or i['views'] is None:
        continue
    t = ets(i['ts'])
    if t is None or t < datetime(2026, 10, 1, tzinfo=ET):
        continue
    (win if 15 <= t.hour <= 19 else other).append(i['views'])
print(f"kevin_ig reels 15-19h ET since 10-01: median={statistics.median(win)!r} (n={len(win)})")
print(f"kevin_ig reels other hours since 10-01: median={statistics.median(other)!r} (n={len(other)})")

# Beat/miss specifics
print("\n=== beat/miss ===")
noon = [i for i in drey if i['url'] == 'https://www.instagram.com/reel/DgVUdSmSirm/'][0]
print(f"drey noon reel (12:04p ET, ~6h old): views={noon['views']} comments={noon['comments']}")
prev_eve = [i for i in drey if i['url'] == 'https://www.instagram.com/reel/DgTf3Epyame/'][0]
print(f"drey yesterday 7:03p reel (on-camera pricing, ~23h): views={prev_eve['views']} (~{prev_eve['views']/146:.1f}x reels median 146)")
d1127 = [i for i in drey if i['url'] == 'https://www.instagram.com/reel/DgQK_4Nox2Q/'][0]
print(f"drey 11-27 noon reel FINAL: views={d1127['views']} vs 441 call")
sat = [i for i in kev if i['url'] == 'https://www.instagram.com/p/DgTYxwOig_5/'][0]
print(f"kevin saturday 6:01p static FINAL: views={sat['views']} vs statics median (above)")
m, n = med(kev, lambda i: i['is_reel'] == 'False' and i['date'] >= '2026-11-01')
print(f"  -> {sat['views']/m:.2f}x statics median")

streak = 0
last_c = None
for i in drey:
    if (i['comments'] or 0) == 0:
        streak += 1
    else:
        last_c = i
        break
print(f"drey_ig zero-comment streak: {streak} feed posts; last comment {last_c['ts']} ET = {ets(last_c['ts'])}")

# Kevin personal statics since 11-01 (brother + 11-18)
pers = [i for i in kev if i['is_reel'] == 'False' and i['date'] in ('2026-11-15', '2026-11-18')]
for i in sorted(pers, key=lambda x: -x['views']):
    print(f"kevin personal static: {i['views']} views {i['date']} {i['url']}")
