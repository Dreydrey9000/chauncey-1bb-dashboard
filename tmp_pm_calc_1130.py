#!/usr/bin/env python3
"""PM 2026-11-30: beat/miss + medians computed from THIS run's pull + posts_all.csv."""
import csv, json, datetime, statistics

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/pm_delta_2026-11-30.json'))
FETCHED_UTC = datetime.datetime.fromisoformat(FRESH['fetched_utc'])
FR = FRESH['fresh']
NOW_ET = FETCHED_UTC - datetime.timedelta(hours=5)  # EST
TODAY = '2026-11-30'

def is_story(u, c):
    return (u and '/stories/' in u) or not (c or '').strip()

def feed(acct):
    out = []
    for r in csv.DictReader(open(CSV, newline='', encoding='utf-8')):
        if r['account'] != acct or is_story(r['url'], r['content']):
            continue
        try:
            v = float(r['views'])
        except (TypeError, ValueError):
            continue
        out.append((v, r))
    out.sort(key=lambda p: p[1]['ts'])
    return out

def med(vals):
    return statistics.median(vals) if vals else None

def ets(ts):
    t = ts.replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    dt = datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S')
    return dt - datetime.timedelta(hours=5)

def fmt(x):
    if x is None: return 'None'
    if isinstance(x, float) and x == int(x): return f"{int(x):,}"
    if isinstance(x, float): return f"{x:,.1f}"
    return f"{x:,}"

print('NOW_ET =', NOW_ET.isoformat())
print()
print('######## FOUNDER FRESH PULL (Nov 27-30 window) ########')
for key in ('drey_ig', 'kevin_ig'):
    print('==', key)
    for p in FR[key]:
        u = p['url'] or ''
        if '/stories/' in u:
            continue
        dt = ets(p['posted_at'])
        day = dt.date().isoformat()
        ageh = (NOW_ET - dt).total_seconds() / 3600
        is_reel = '/reel/' in u
        tag = 'REEL' if is_reel else 'STAT'
        print(f"  {day} {dt.strftime('%a %I:%M%p ET')} {tag} age={ageh:.1f}h views={p['views']} likes={p['likes']} com={p['comments']}")
        print(f"     url: {u}")
        print(f"     cap: {(p['content'] or '')[:150].replace(chr(10),' ')}")

print()
print('######## MEDIANS (posts_all.csv, 30d feed-only, through 11-30 6:30a snapshot) ########')
for acct in ('drey_ig', 'kevin_ig'):
    f = feed(acct)
    f30 = [(v, r) for v, r in f if r['date'] >= '2026-10-31']
    reels = [v for v, r in f30 if r['is_reel'] == 'True']
    stats_ = [v for v, r in f30 if r['is_reel'] == 'False']
    print(f"{acct}: 30d reels n={len(reels)} med={fmt(med(reels))} | statics n={len(stats_)} med={fmt(med(stats_))}")
    # last-30 reels median (11-01+)
    f30b = [(v, r) for v, r in f if r['date'] >= '2026-11-01']
    reels_b = [v for v, r in f30b if r['is_reel'] == 'True']
    stats_b = [v for v, r in f30b if r['is_reel'] == 'False']
    print(f"  since 11-01: reels n={len(reels_b)} med={fmt(med(reels_b))} | statics n={len(stats_b)} med={fmt(med(stats_b))}")
    # themes for last 30 days
    from collections import defaultdict
    th = defaultdict(list)
    for v, r in f30:
        th[r['theme']].append(v)
    for t, vs in sorted(th.items(), key=lambda kv: -med(kv[1])):
        print(f"    theme {t}: n={len(vs)} med={fmt(med(vs))} max={fmt(max(vs))}")

print()
print('######## TODAY (2026-11-30) CSV rows ########')
for r in csv.DictReader(open(CSV, newline='', encoding='utf-8')):
    if r['date'] == TODAY and r['account'] in ('drey_ig', 'kevin_ig'):
        print(f"  {r['account']} {r['ts']} reel={r['is_reel']} views={r['views']} com={r['comments']} theme={r['theme']}")
        print(f"     {r['url']}")

print()
print('######## YESTERDAY (2026-11-29) CSV rows (for context) ########')
for r in csv.DictReader(open(CSV, newline='', encoding='utf-8')):
    if r['date'] == '2026-11-29' and r['account'] in ('drey_ig', 'kevin_ig'):
        print(f"  {r['account']} {r['ts']} reel={r['is_reel']} views={r['views']} com={r['comments']} theme={r['theme']}")
        print(f"     {r['url']}")

print()
print('######## ZERO-COMMENT STREAK (drey_ig feed, from newest) ########')
f = feed('drey_ig')
streak = 0
for v, r in reversed(f):
    try:
        c = float(r['comments'])
    except (TypeError, ValueError):
        c = 0
    if c == 0:
        streak += 1
    else:
        print('last commented post:', r['date'], r['url'], 'com=', r['comments'])
        break
print('drey_ig zero-comment feed streak =', streak, '(through CSV 11-30 snapshot)')

print()
print('######## KEVIN LAST POST ########')
f = feed('kevin_ig')
v, r = f[-1]
dt = ets(r['ts'])
print(f"  {r['date']} {dt.strftime('%a %I:%M%p ET')} reel={r['is_reel']} views={r['views']} com={r['comments']} theme={r['theme']}")
print(f"     {r['url']}")
print(f"     hours ago (ET): {(NOW_ET - dt).total_seconds()/3600:.1f}")

print()
print('######## DREY TOP REELS ALL-TIME (feed, blend CSV+fresh) ########')
# build blended view: CSV rows + fresh pull rows (fresh overrides on same URL)
blended = {}
for v, r in feed('drey_ig'):
    blended[r['url']] = (v, r)
for p in FR['drey_ig']:
    u = p['url'] or ''
    if '/stories/' in u or u not in blended:
        continue
    if p['views'] is not None:
        blended[u] = (float(p['views']), blended[u][1])
top = sorted(blended.items(), key=lambda kv: -kv[1][0])[:8]
for u, (v, r) in top:
    print(f"  {fmt(v)} views {r['date']} {r['theme']} {u}")

print()
print('######## KEVIN TOP POSTS 30D (blended) ########')
blended_k = {}
for v, r in feed('kevin_ig'):
    blended_k[r['url']] = (v, r)
for p in FR['kevin_ig']:
    u = p['url'] or ''
    if '/stories/' in u or u not in blended_k:
        continue
    if p['views'] is not None:
        blended_k[u] = (float(p['views']), blended_k[u][1])
topk = sorted(blended_k.items(), key=lambda kv: -kv[1][0])[:8]
for u, (v, r) in topk:
    print(f"  {fmt(v)} views {r['date']} reel={r['is_reel']} theme={r['theme']} {u}")

print()
print('######## SLOT MATH ########')
# drey reels by ET hour since 11-01
from collections import defaultdict
for acct in ('drey_ig', 'kevin_ig'):
    f = feed(acct)
    byhour = defaultdict(list)
    for v, r in f:
        if r['date'] >= '2026-11-01':
            byhour[(r['is_reel'] == 'True', ets(r['ts']).hour)].append(v)
    print(f"== {acct} since 11-01:")
    for (isr, h), vs in sorted(byhour.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        tag = 'REEL' if isr else 'STAT'
        if len(vs) >= 2:
            print(f"   {h:02d}:00 ET {tag}: n={len(vs)} med={fmt(med(vs))} values={sorted(int(v) if v==int(v) else v for v in vs)}")
