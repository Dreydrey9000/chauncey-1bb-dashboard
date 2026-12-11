#!/usr/bin/env python3
"""PM 2026-12-11 final lock: 0-comment streak and 12-01.. series INCLUDING today's fresh-only reel."""
import csv, json, statistics, datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/pm_delta_2026-12-11.json'))

def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def is_story(r):
    return '/stories/' in (r.get('url') or '') or not str(r.get('content', '')).strip()

# CSV feed rows for drey since 11-01
rows = []
for r in csv.DictReader(open(CSV, newline='', encoding='utf-8')):
    if r['account'] != 'drey_ig' or is_story(r):
        continue
    rows.append(r)

# fresh feed posts not in CSV (today's 11a reel)
csv_urls = {r['url'] for r in rows}
fresh_extra = []
for p in FRESH['fresh']['drey_ig']:
    u = p.get('url') or ''
    if '/stories/' in u or u in csv_urls:
        continue
    fresh_extra.append(p)

print('fresh-only posts (not in 6:31a CSV):')
for p in fresh_extra:
    print(f"  {p['posted_at']} v={p['views']} com={p['comments']} | {p['url']}")

# streak: newest first across CSV rows + fresh extras
entries = [(r['date'], fnum(r['comments']) or 0, r['url']) for r in rows]
for p in fresh_extra:
    d = str(p['posted_at'])[:10]
    entries.append((d, fnum(p.get('comments')) or 0, p['url']))
entries.sort(key=lambda e: e[0], reverse=True)
streak = 0
for d, c, u in entries:
    if c > 0:
        print(f'streak broken at {d} com={c} | {u}')
        break
    streak += 1
print('0-COMMENT STREAK (incl today):', streak)

# 12-01 onward reel series incl. today
series = []
for r in rows:
    if r['date'] >= '2026-12-01' and r['is_reel'] == 'True':
        series.append(fnum(r['views']))
for p in fresh_extra:
    if '/reel/' in (p.get('url') or ''):
        series.append(fnum(p['views']))
print(f'12-01..12-11 reels n={len(series)} med={statistics.median(series)!r}')
print('values:', [int(v) for v in series])
print('today same-age comparison: yesterday reel #12 read 91 at ~7h (12-10 PM pull); today 32 at 7.1h')

# kevin nothing today check
kd = json.load(open(BASE + '/daily_kevin_ig.json'))
today = [x for x in kd['dailyData'] if x['date'] == '2026-12-11'][0]
print(f"kevin today: postCount={today['postCount']}, views accrued on older posts={today['metrics']['views']}")
