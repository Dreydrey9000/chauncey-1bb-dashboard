#!/usr/bin/env python3
"""AM 1206: enumerate the exact 31 feed posts in Drey's 0-comment streak."""
import csv, json, os

BASE = os.path.dirname(os.path.abspath(__file__))
fresh = {}
d = json.load(open(os.path.join(BASE, 'raw/pm_delta_2026-12-06.json')))
for acct, posts in d['fresh'].items():
    if isinstance(posts, list):
        for p in posts:
            if p.get('url') and p.get('views') is not None:
                fresh[p['url']] = int(p['views'])

rows = []
with open(os.path.join(BASE, 'posts_all.csv')) as f:
    for r in csv.DictReader(f):
        try:
            r['_c'] = int(float(r['comments'] or 0))
        except Exception:
            r['_c'] = 0
        rows.append(r)

dre_feed = [r for r in rows if r['account'] == 'drey_ig' and '/stories/' not in (r.get('url') or '')]
dre_feed.sort(key=lambda r: r['ts'] or '')
streak = []
for r in reversed(dre_feed):
    if r['_c'] == 0:
        streak.append(r)
    else:
        print('last comment-getter: %s %s c=%d :: %s' % (r['date'], r['url'], r['_c'], (r['content'] or '')[:40]))
        break
streak.reverse()
print('streak length:', len(streak))
for r in streak:
    print('  %s reel=%-5s theme=%-10s :: %s' % (r['date'], r['is_reel'], r['theme'], (r['content'] or '')[:55].replace('\n', ' ')))
