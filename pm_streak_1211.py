#!/usr/bin/env python3
"""PM 2026-12-11: enumerate the exact rows of Drey's 0-comment feed streak (incl today's fresh reel)."""
import csv, json

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
FRESH = json.load(open(BASE + '/raw/pm_delta_2026-12-11.json'))

def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def is_story(r):
    return '/stories/' in (r.get('url') or '') or not str(r.get('content', '')).strip()

rows = []
for r in csv.DictReader(open(BASE + '/posts_all.csv', newline='', encoding='utf-8')):
    if r['account'] != 'drey_ig' or is_story(r):
        continue
    rows.append(r)

csv_urls = {r['url'] for r in rows}
entries = [(r['date'], r['ts'], r['is_reel'], fnum(r['views']), fnum(r['comments']) or 0, r['url']) for r in rows]
for p in FRESH['fresh']['drey_ig']:
    u = p.get('url') or ''
    if '/stories/' in u or u in csv_urls:
        continue
    d = str(p['posted_at'])[:10]
    entries.append((d, str(p['posted_at']), 'True' if '/reel/' in u else 'False',
                    fnum(p.get('views')), fnum(p.get('comments')) or 0, u))
entries.sort(key=lambda e: e[1], reverse=True)

n = 0
print('=== streak rows (newest first, feed only) ===')
for d, ts, reel, v, c, u in entries:
    if c > 0:
        print(f'-- BREAK at {d} com={c} | {u}')
        break
    n += 1
    print(f'{n:3d} {d} {"REEL" if reel == "True" else "STAT"} views={v:.0f} com={c} | {u.split("/")[-2]}')
print(f'TOTAL 0-comment feed posts: {n}')
