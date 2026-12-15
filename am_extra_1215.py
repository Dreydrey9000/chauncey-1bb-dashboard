#!/usr/bin/env python3
"""AM 2026-12-15 extra numbers for the brief — all computed against this run's data."""
import json, csv, statistics

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
look = json.load(open(f'{D}/am_look_20261215.json'))
rows = []
with open(f'{D}/posts_all.csv', newline='') as f:
    for r in csv.DictReader(f):
        rows.append(r)

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def overlay_val(r, k):
    fresh = json.load(open(f'{D}/raw/am_2026-12-15_posts2d.json'))
    for who in ('drey', 'kevin'):
        for p in fresh.get(who, {}).get('posts') or []:
            if (p.get('platformPostUrl') or '') == r['url']:
                an = p.get('analytics') or {}
                v = num(an.get(k))
                if v is not None:
                    return v
    return num(r.get(k))

# 1. Drey statics (all in CSV)
drey_statics = [r for r in rows if r['account'] == 'drey_ig' and '/p/' in r['url']]
dv = [num(r['views']) for r in drey_statics if num(r['views']) is not None]
print(f"DREY statics all-CSV: n={len(dv)} median={statistics.median(dv)!r}")
for r in drey_statics:
    print(f"  {r['date']} {r['url'].split('/')[-2]} v={r['views']} theme={r['theme']}")

# 2. Kevin worst IG reel views (all CSV, fresh overlay for Dec rows)
kev_reels = [r for r in rows if r['account'] == 'kevin_ig' and '/reel/' in r['url']]
kv = [(overlay_val(r, 'views'), r['date'], r['url'].split('/')[-2]) for r in kev_reels]
kv_clean = [(v, d, u) for v, d, u in kv if v is not None]
kv_clean.sort()
print(f"KEVIN worst 3 IG reels all-CSV: {kv_clean[:3]}")

# 3. Rowan December reels window count
row_dec = [it for it in look['rowancheung']['reels']
           if it['date'] >= '2026-12-01']
vals = sorted(num(it['views']) for it in row_dec if num(it['views']))
in_range = [v for v in vals if 17872 <= v <= 54067]
print(f"ROWAN December reels n={len(vals)} sorted={vals}")
print(f"  in [17872,54067]: n={len(in_range)} of {len(vals)}; swing(s): {[v for v in vals if v > 54067]}")
non_swing = [v for v in vals if v < 100000]
print(f"  non-swing median n={len(non_swing)} = {statistics.median(non_swing)!r}")

# 4. Bedros last 9 reels >=30 comments
bed = [it for it in look['bedroskeuilian']['reels'] if it['date'] >= '2026-12-01']
bed.sort(key=lambda it: it['date'])
com = [(num(it['comments']), it['date'][:10]) for it in bed]
ge30 = [c for c, d in com if (c or 0) >= 30]
print(f"BEDROS Dec reels n={len(com)} comments={com}")
print(f"  >=30c: n={len(ge30)} of {len(com)}")

# 5. exact ratios
print(f"DREY reel16/median: {130/117.5:.3f}x")
print(f"KEVIN static/reel same-day: {1050/18:.2f}x")
print(f"KEVIN Dec statics/reels medians: {1374/459.5:.3f}x")

# 6. Kevin Dec medians recheck (reels n, statics n)
kev_dec_reels = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/reel/' in r['url']]
kev_dec_statics = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/p/' in r['url']]
kvr = [overlay_val(r, 'views') for r in kev_dec_reels if overlay_val(r, 'views') is not None]
kvs = [overlay_val(r, 'views') for r in kev_dec_statics if overlay_val(r, 'views') is not None]
print(f"KEVIN Dec reels n={len(kvr)} median={statistics.median(kvr)!r}; statics n={len(kvs)} median={statistics.median(kvs)!r}")

# 7. Drey Dec reels median + slot run (recheck)
drey_dec = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01' and '/reel/' in r['url']
            and '16:0' in r['ts']]
dv_slot = [overlay_val(r, 'views') for r in drey_dec if overlay_val(r, 'views') is not None]
c_slot = sum(overlay_val(r, 'comments') or 0 for r in drey_dec)
print(f"DREY 11a-slot Dec reels n={len(dv_slot)} median={statistics.median(dv_slot)!r} comments_total={int(c_slot)}")

# 8. Liam last post age + his best in window
liam = [it for it in look['liamottley']['reels'] if num(it['views'])]
liam.sort(key=lambda it: str(it['date']), reverse=True)
print(f"LIAM latest post: {liam[0]['date']}; best-in-window: {max((num(it['views']), it['url'].split('/')[-2], num(it['comments'])) for it in liam)}")

# 9. Meltzer gated reel + quiet days
mel = [it for it in look['davidmeltzer']['reels'] if it['date'] >= '2026-12-01']
mel.sort(key=lambda it: str(it['date']), reverse=True)
print(f"MELTZER latest post: {mel[0]['date']} ({mel[0]['url'].split('/')[-2]}, c={mel[0]['comments']})")
best_c = max((num(it['comments']), it['url'].split('/')[-2], str(it['date'][:10])) for it in mel)
print(f"MELTZER best comments in Dec: {best_c}")

# 10. Gerard 12-13 faith reel current numbers
ger = look['gerardadams']['reels']
for it in ger:
    if it['date'] >= '2026-12-13':
        print(f"GERARD {it['date']} {it['url'].split('/')[-2]} l={it['likes']} c={it['comments']}")
ger_dec = [it for it in ger if it['date'] >= '2026-12-01']
ger_dec.sort(key=lambda it: str(it['date']), reverse=True)
print(f"GERARD latest post: {ger_dec[0]['date']}")
