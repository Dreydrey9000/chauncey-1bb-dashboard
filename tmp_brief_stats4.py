#!/usr/bin/env python3
"""Final grounding for 2026-11-30 AM brief: Drey comment streak, Kevin
statics-by-hour last 30d, Kevin statics sequence. Prints exact values only."""
import csv
import statistics

CSV = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv"
rows = list(csv.DictReader(open(CSV, encoding='utf-8')))

def to_i(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

# Drey IG: comment streak + last 6 posts
dsub = sorted(feed_only([r for r in rows if r['account'] == 'drey_ig']), key=lambda r: r['ts'], reverse=True)
streak = 0
for r in dsub:
    c = to_i(r['comments']) or 0
    if c > 0:
        break
    streak += 1
print('DREY IG zero-comment streak (feed posts, newest first):', streak)
for r in dsub[:6]:
    print('  ', r['date'], r['ts'][11:16], '| views', r['views'], '| comments', r['comments'], '| reel', r['is_reel'], '|', r['theme'])

# Kevin IG statics by hour bucket, last 30 days (2026-11-01+)
ksub = feed_only([r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-11-01'])
eve = [to_i(r['views']) for r in ksub if r.get('is_reel') != 'True' and 17 <= int(r['ts'][11:13]) <= 20]
other = [to_i(r['views']) for r in ksub if r.get('is_reel') != 'True' and not (17 <= int(r['ts'][11:13]) <= 20)]
print('KEVIN statics 5-8p ET last30: n=', len(eve), 'median=', repr(statistics.median(eve)))
print('KEVIN statics other-hours last30: n=', len(other), 'median=', repr(statistics.median(other)))

# Kevin last 6 feed posts sequence
kseq = sorted(feed_only([r for r in rows if r['account'] == 'kevin_ig']), key=lambda r: r['ts'], reverse=True)[:6]
print('KEVIN last 6 feed posts (newest first):')
for r in kseq:
    print('  ', r['date'], r['ts'][11:16], '| views', r['views'], '| reel', r['is_reel'], '|', r['theme'])

# Kevin days since last post (ts is UTC; last kevin_ig post)
last_k = max(r['ts'] for r in feed_only([r for r in rows if r['account'] == 'kevin_ig']))
print('KEVIN last post ts (UTC):', last_k)
last_d = max(r['ts'] for r in feed_only([r for r in rows if r['account'] == 'drey_ig']))
print('DREY last post ts (UTC):', last_d)

# Kevin personal statics since 11-01: top 3 statics
kstat = [r for r in ksub if r.get('is_reel') != 'True']
kstat.sort(key=lambda r: to_i(r['views']) or 0, reverse=True)
print('KEVIN top 3 statics last30:')
for r in kstat[:3]:
    print('  ', r['date'], r['ts'][11:16], '| views', r['views'], '|', r['content'][:80].replace('\n', ' '))
