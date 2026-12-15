#!/usr/bin/env python3
"""AM 2026-12-15: since-11-01 window medians (fresh overlay) for prediction-target continuity."""
import json, csv, statistics

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = []
with open(f'{D}/posts_all.csv', newline='') as f:
    for r in csv.DictReader(f):
        rows.append(r)
fresh = json.load(open(f'{D}/raw/am_2026-12-15_posts2d.json'))

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

overlay = {}
for who in ('drey', 'kevin'):
    for p in fresh.get(who, {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/reel/' in u or '/p/' in u:
            overlay[u] = an

def val(r, k):
    if r['url'] in overlay:
        v = num(overlay[r['url']].get(k))
        if v is not None:
            return v
    return num(r.get(k))

for acc in ('drey_ig', 'kevin_ig'):
    reels = [r for r in rows if r['account'] == acc and r['date'] >= '2026-11-01' and '/reel/' in r['url']]
    statics = [r for r in rows if r['account'] == acc and r['date'] >= '2026-11-01' and '/p/' in r['url']]
    rv = [val(r, 'views') for r in reels if val(r, 'views') is not None]
    sv = [val(r, 'views') for r in statics if val(r, 'views') is not None]
    rc = sum(val(r, 'comments') or 0 for r in reels)
    print(f"{acc} since-11-01: reels n={len(rv)} median={statistics.median(rv)!r} comments_total={int(rc)}; "
          f"statics n={len(sv)} median={statistics.median(sv)!r}")

# Kevin God/fear static age and value; ep1 faith reel current
for r in rows:
    if r['url'] == 'https://www.instagram.com/p/Dg8bHm8SS7X/':
        print(f"God/fear static (12-14 4:30p ET): v={val(r,'views')} l={val(r,'likes')} c={val(r,'comments')}")
    if r['url'] == 'https://www.instagram.com/reel/DgxiGzfKQID/':
        print(f"ep1 faith reel (12-10): v={val(r,'views')} l={val(r,'likes')} c={val(r,'comments')}")

# Drey reel #16 age check: posted 16:00:32 UTC 12-14; run at ~12:05 UTC 12-15
import datetime
t0 = datetime.datetime(2026, 12, 14, 16, 0, 32, tzinfo=datetime.timezone.utc)
t1 = datetime.datetime(2026, 12, 15, 12, 5, 0, tzinfo=datetime.timezone.utc)
print(f"Drey reel #16 age at pull: {(t1-t0).total_seconds()/3600:.1f}h; 48h verdict at 12-16 11a ET")
t0 = datetime.datetime(2026, 12, 14, 21, 30, 51, tzinfo=datetime.timezone.utc)
print(f"Kevin static age at pull: {(t1-t0).total_seconds()/3600:.1f}h; 48h verdict at 12-16 4:30p ET")
t0 = datetime.datetime(2026, 12, 14, 18, 34, 28, tzinfo=datetime.timezone.utc)
print(f"Rowan 12-14 reel age: {(t1-t0).total_seconds()/3600:.1f}h")
t0 = datetime.datetime(2026, 12, 14, 16, 51, 24, tzinfo=datetime.timezone.utc)
print(f"Bedros 12-14 reel age: {(t1-t0).total_seconds()/3600:.1f}h")
