# CORRECTED evening stats 2026-11-29 PM — drey-only rows (previous script mixed Kevin URLs in).
# Sources: posts_all.csv (6:31a snapshot) + raw/pm_delta_2026-11-29.json (this run's 6:02p fresh pull).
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
            fresh[o['url']] = (o, acct)

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def ets(ts):
    try:
        return datetime.fromisoformat(ts.replace('Z', '+00:00')).astimezone(ET)
    except Exception:
        return None

def merged(acct):
    out = []
    for r in rows:
        if r['account'] != acct:
            continue
        it = {'url': r['url'], 'ts': r['ts'], 'date': r['date'], 'is_reel': r['is_reel'],
              'theme': r['theme'], 'views': num(r['views']), 'comments': num(r['comments']) or 0,
              'account': acct}
        if r['url'] in fresh:
            fo, facct = fresh[r['url']]
            if facct == acct:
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
                        'views': fo.get('views'), 'comments': fo.get('comments') or 0, 'account': acct})
    out.sort(key=lambda i: str(i['ts']), reverse=True)
    return out

# --- DREY ---
drey = merged('drey_ig')
streak = 0
last_c = None
for i in drey:
    if (i['comments'] or 0) == 0:
        streak += 1
    else:
        last_c = i
        break
print(f"drey_ig zero-comment streak: {streak} feed posts (fresh-override)")
if last_c:
    print(f"  last commented: {last_c['url']} {last_c['ts']} ({last_c['comments']} comments)")

slog = 0
for i in drey[:11]:
    pass  # caption check done separately via full Zernio captions

def med(items, pred=lambda i: True):
    vals = [i['views'] for i in items if i['views'] is not None and pred(i)]
    return (statistics.median(vals), len(vals)) if vals else (None, 0)

print(f"drey_ig reels since 11-01: {med(drey, lambda i: i['is_reel']=='True' and i['date']>='2026-11-01')!r}")
print(f"drey_ig statics since 11-01 (drey only): {med(drey, lambda i: i['is_reel']=='False' and i['date']>='2026-11-01')!r}")

# hour buckets for reels since 11-01 (ET hour), fresh-override
noon, eve, other = [], [], []
for i in drey:
    if i['is_reel'] != 'True' or i['date'] < '2026-11-01' or i['views'] is None:
        continue
    t = ets(i['ts'])
    if t is None:
        continue
    h = t.hour
    if 11 <= h <= 13:
        noon.append(i['views'])
    elif 17 <= h <= 21:
        eve.append(i['views'])
    else:
        other.append(i['views'])
print(f"drey_ig reels 11a-1p ET since 11-01: median={statistics.median(noon)!r} (n={len(noon)})")
print(f"drey_ig reels 5-9p ET since 11-01: median={statistics.median(eve)!r} (n={len(eve)})")
print(f"drey_ig reels other hours since 11-01: median={statistics.median(other)!r} (n={len(other)})")

# --- KEVIN ---
kev = merged('kevin_ig')
print(f"\nkevin_ig statics since 11-01: {med(kev, lambda i: i['is_reel']=='False' and i['date']>='2026-11-01')!r}")
print(f"kevin_ig reels since 10-30: {med(kev, lambda i: i['is_reel']=='True' and i['date']>='2026-10-30')!r}")
print("kevin_ig last 5 feed posts (fresh-override):")
for i in kev[:5]:
    print(f"  {i['ts']} | views={i['views']} comments={i['comments']} reel={i['is_reel']} {i['url']}")

# Kevin top reels since 10-30 (all-time #1 check with fresh overlay)
print("\nkevin_ig top 5 reels since 10-30:")
for i in sorted([x for x in kev if x['is_reel']=='True' and x['date']>='2026-10-30' and x['views'] is not None],
                key=lambda x: -x['views'])[:5]:
    print(f"  {i['views']} views | {i['date']} | {i['url']}")

# Drey top reels since 10-30
print("\ndrey_ig top 5 reels since 10-30:")
for i in sorted([x for x in drey if x['is_reel']=='True' and x['date']>='2026-10-30' and x['views'] is not None],
                key=lambda x: -x['views'])[:5]:
    print(f"  {i['views']} views | {i['date']} | {i['url']}")
