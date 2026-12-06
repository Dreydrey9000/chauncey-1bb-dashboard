#!/usr/bin/env python3
"""AM 1206: verify Kevin monologue run + statics series + comment-getters, and Drey statics."""
import csv, json, os, statistics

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
            r['_v'] = fresh.get(r['url'], int(float(r['views'] or 0)))
            r['_c'] = int(float(r['comments'] or 0))
        except Exception:
            continue
        rows.append(r)

def feed(r):
    return '/stories/' not in (r.get('url') or '')

print('=== KEVIN reels since 11-20 (fresh views) ===')
for r in rows:
    if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and feed(r) and (r['date'] or '') >= '2026-11-20':
        print('  %s %s v=%-6d c=%d theme=%s %s' % (r['date'], (r['ts'] or '')[11:16], r['_v'], r['_c'], r['theme'], r['url'].split('/')[-2]))

print('\n=== KEVIN statics since 11-10 (fresh views) ===')
stat = []
for r in rows:
    if r['account'] == 'kevin_ig' and r['is_reel'] == 'False' and feed(r) and (r['date'] or '') >= '2026-11-10':
        stat.append(r['_v'])
        print('  %s %s v=%-6d c=%d theme=%s %s' % (r['date'], (r['ts'] or '')[11:16], r['_v'], r['_c'], r['theme'], r['url'].split('/')[-2]))
print('kevin statics since 11-10: n=%d median=%r' % (len(stat), statistics.median(stat)))

print('\n=== KEVIN comment-getters since 11-01 (any format, feed) ===')
for r in rows:
    if r['account'] == 'kevin_ig' and feed(r) and (r['date'] or '') >= '2026-11-01' and r['_c'] > 0:
        print('  %s v=%-6d c=%d reel=%s theme=%s :: %s' % (r['date'], r['_v'], r['_c'], r['is_reel'], r['theme'], (r['content'] or '')[:60].replace('\n', ' ')))

print('\n=== DREY statics since 11-01 ===')
for r in rows:
    if r['account'] == 'drey_ig' and r['is_reel'] == 'False' and feed(r) and (r['date'] or '') >= '2026-11-01':
        print('  %s v=%-6d c=%d :: %s' % (r['date'], r['_v'], r['_c'], (r['content'] or '')[:50].replace('\n', ' ')))
