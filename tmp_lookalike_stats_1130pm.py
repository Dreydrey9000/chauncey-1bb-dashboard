#!/usr/bin/env python3
"""Lookalike stats 2026-11-30 PM: computed claims for the evening brief."""
import json, datetime, statistics

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
LK = json.load(open(BASE + '/pm_look_20261130.json'))
TODAY = '2026-11-30'

def med(vals):
    return statistics.median(vals) if vals else None

def fmt(x):
    if x is None: return 'None'
    if isinstance(x, float) and x == int(x): return f"{int(x):,}"
    if isinstance(x, float): return f"{x:,.1f}"
    return f"{x:,}"

# Rowan: newest 12 are the 2026-11 ones (plus 3 older pinned). Nov reels
row = LK['rowancheung']['reels']
nov = [x for x in row if str(x['date']).startswith('2026-11')]
print(f"rowan Nov reels n={len(nov)} med={fmt(med([int(x['views']) for x in nov]))} min={fmt(min(int(x['views']) for x in nov))} max={fmt(max(int(x['views']) for x in nov))}")
row_today = [x for x in row if str(x['date']).startswith(TODAY)]
print(f"rowan posted today: {len(row_today)}")
for x in row_today:
    print('   ', x['date'], x['views'], x['likes'], x['comments'], x['url'])
# prior best (Nov, before today)
nov_sorted = sorted(nov, key=lambda x: -int(x['views']))
for x in nov_sorted[:5]:
    print('   top:', x['date'], fmt(int(x['views'])), x['comments'], x['url'])

print()
# Gerard
ger = LK['gerardadams']['reels']
ger_today = [x for x in ger if str(x['date']).startswith(TODAY)]
print(f"gerard posted today: {len(ger_today)}")
for x in ger_today:
    print('   ', x['date'], x['views'], x['likes'], x['comments'], x['url'])
inband = sum(1 for x in ger[:12] if 98000 <= int(x['views']) <= 158000)
print(f"gerard last-12 in 98k-158k band: {inband} of 12")
med12 = med([int(x['views']) for x in ger[:12]])
print(f"gerard last-12 med={fmt(med12)}")

print()
# Bedros
bed = LK['bedroskeuilian']['reels']
bed_today = [x for x in bed if str(x['date']).startswith(TODAY)]
print(f"bedros posted today: {len(bed_today)}")
newest = bed[0]
print(f"bedros newest: {newest['date']} views={fmt(int(newest['views']))} com={newest['comments']} {newest['url']}")
med12b = med([int(x['views']) for x in bed[:12]])
print(f"bedros last-12 med={fmt(med12b)}")
# yesterday's pick performance: the 11-29 reel
r1129 = [x for x in bed if str(x['date']).startswith('2026-11-29')]
for x in r1129:
    print(f"   bedros 11-29 reel now: {fmt(int(x['views']))} views com={x['comments']} {x['url']}")

print()
print('######## DREY TODAY vs MEDIAN ########')
# Today: one reel at 12:07p ET, 119 views at ~6p (5.9h age)
# 30d reels median = 146 (n=35)
print('drey today reel: 119 views at 5.9h vs 30d reels med 146 (n=35)')
# young-reel comparison: how did recent noon reels look at similar age? CSV is end-of-day-ish
# use noon reels views at end-of-day vs same-day 6p: not available historically; quote settled values only
noon = [102, 110, 111, 116, 122, 126, 129, 140, 140, 145, 146]
print('drey noon reels since 11-01 (settled): med 140, n=16 total incl. breakout 328/505/722/995/1662')

print()
print('######## KEVIN TODAY ########')
print('kevin: NO post today (2026-11-30). Last post Sat 11-28 6:01p ET (783 views, static). Dark ~48h.')
# last 5 posts for context
import csv
rows = [r for r in csv.DictReader(open(BASE + '/posts_all.csv', newline='', encoding='utf-8'))
        if r['account'] == 'kevin_ig' and r['date'] >= '2026-11-22' and '/stories/' not in r['url'] and r['content'].strip()]
for r in rows:
    print(f"  {r['date']} {r['ts'][:16]} reel={r['is_reel']} views={r['views']} com={r['comments']} theme={r['theme']}")

print()
print('######## MEDIANS QUOTED ########')
import csv
def is_story(u, c):
    return (u and '/stories/' in u) or not (c or '').strip()
def feed(acct):
    out = []
    for r in csv.DictReader(open(BASE + '/posts_all.csv', newline='', encoding='utf-8')):
        if r['account'] != acct or is_story(r['url'], r['content']):
            continue
        try:
            v = float(r['views'])
        except (TypeError, ValueError):
            continue
        out.append((v, r))
    return out

for acct in ('drey_ig', 'kevin_ig'):
    f30 = [(v, r) for v, r in feed(acct) if r['date'] >= '2026-11-01']
    reels = [v for v, r in f30 if r['is_reel'] == 'True']
    stats_ = [v for v, r in f30 if r['is_reel'] == 'False']
    print(f"{acct} since 11-01: reels n={len(reels)} med={fmt(med(reels))} | statics n={len(stats_)} med={fmt(med(stats_))}")

# kevin 5-8p statics vs elsewhere since 11-01
f30 = [(v, r) for v, r in feed('kevin_ig') if r['date'] >= '2026-11-01']
eve = [v for v, r in f30 if r['is_reel'] == 'False' and 17 <= int(r['ts'][11:13]) - 5 <= 20]
else_ = [v for v, r in f30 if r['is_reel'] == 'False' and not (17 <= int(r['ts'][11:13]) - 5 <= 20)]
print(f"kevin statics 5-8p ET since 11-01: n={len(eve)} med={fmt(med(eve))} values={sorted(int(v) if v == int(v) else v for v in eve)}")
print(f"kevin statics elsewhere since 11-01: n={len(else_)} med={fmt(med(else_))}")
