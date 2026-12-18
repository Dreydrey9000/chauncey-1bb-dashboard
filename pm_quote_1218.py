#!/usr/bin/env python3
"""PM 2026-12-18 exact-quote calc: every number that will appear in the evening brief.
Ground truth: posts_all.csv (6:31a snapshot) + raw/lk_pm_20261218.json + raw/pm_delta_2026-12-18.json."""
import csv, json, statistics as st
from datetime import datetime, timezone, timedelta
from collections import defaultdict

ET = timezone(timedelta(hours=-5))
now = datetime(2026, 12, 18, 18, 4, 0, tzinfo=ET)
rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))

def to_et(ts):
    try:
        dt = datetime.fromisoformat(ts)
        return dt.replace(tzinfo=timezone.utc).astimezone(ET) if dt.tzinfo is None else dt.astimezone(ET)
    except Exception:
        return None

def med(vals):
    vals = [x for x in vals if x is not None]
    return st.median(vals) if vals else None

# fresh evening founder values
fresh = {}
fd = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/pm_delta_2026-12-18.json'))
for name in ('drey', 'kevin'):
    for p in fd.get(name, {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/stories/' not in u:
            fresh[u] = an

# fresh evening lookalike values
lk = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_pm_20261218.json'))

print('=== DREY IG REELS SINCE 12-01 (11a slot, fresh overlay) ===')
d1 = []
for r in rows:
    if r['account'] != 'drey_ig' or r['is_reel'] != 'True' or '/stories/' in r['url'] or not r['url']:
        continue
    dt = to_et(r['ts'])
    if dt and dt >= datetime(2026, 12, 1, tzinfo=ET):
        v = fresh.get(r['url'], {}).get('views', r['views'])
        d1.append((dt, int(v), int(r['comments']), r['url'].rsplit('/', 2)[-2]))
for dt, v, c, sc in d1:
    print(f"  {dt.strftime('%m-%d %H:%M')} views={v} comments={c} {sc}")
med_d1 = med([v for _, v, _, _ in d1])
print(f"  DREY Dec-reels (12-01+) median={med_d1!r} n={len(d1)} comments_total={sum(c for _,_,c,_ in d1)}")

# Drey streak enumeration (days without feed post + streak composition)
d_feed_all = [r for r in rows if r['account'] == 'drey_ig' and r['url'] and '/stories/' not in r['url']]
last_d = to_et(d_feed_all[-1]['ts'])
print(f"\nDrey last feed post: {last_d.strftime('%m-%d %H:%M ET')} -> {(now-last_d).total_seconds()/86400:.2f} days ago")
dre_recent = [r for r in rows if r['account']=='drey_ig' and r['url'] and '/stories/' not in r['url']]
dre_streak = [r for r in dre_recent if (to_et(r['ts']) and to_et(r['ts']) >= datetime(2026,12,15,11,tzinfo=ET))]
print('Drey streak rows (since 12-15 11a):', [(to_et(r['ts']).strftime('%m-%d'), 'reel' if r['is_reel']=='True' else 'static', r['theme'], r['views']) for r in dre_streak])

# Drey Dec reel theme medians
dth = defaultdict(list)
for r in rows:
    if r['account'] == 'drey_ig' and r['is_reel'] == 'True' and '/stories/' not in r['url'] and to_et(r['ts']) and to_et(r['ts']) >= datetime(2026,12,1,tzinfo=ET):
        dth[r['theme']].append(int(r['views']))
print('Drey Dec reel themes:', {k: (len(v), med(v)) for k, v in dth.items()})

# Kevin: Dec comment sources
print('\n=== KEVIN IG December (12-01+) with fresh overlay: comments by format/theme ===')
k1 = []
for r in rows:
    if r['account'] != 'kevin_ig' or '/stories/' in r['url'] or not r['url']:
        continue
    dt = to_et(r['ts'])
    if dt and dt >= datetime(2026, 12, 1, tzinfo=ET):
        ov = fresh.get(r['url'])
        v = int(ov.get('views') if ov and ov.get('views') is not None else r['views'])
        c = int(ov.get('comments') if ov and ov.get('comments') is not None else r['comments'])
        k1.append((dt, r['is_reel']=='True', r['theme'], v, c, r['url'].rsplit('/',2)[-2]))
kc_reels = sum(c for _, ir, _, _, c, _ in k1 if ir)
kc_stat = sum(c for _, ir, _, _, c, _ in k1 if not ir)
print(f"  Kevin Dec comments: reels_total={kc_reels} statics_total={kc_stat}")
for dt, ir, t, v, c, sc in k1:
    print(f"  {dt.strftime('%m-%d %H:%M')} {'REEL' if ir else 'STAT'} theme={t:11s} views={v:>5} comments={c:>3} {sc}")
kstat_med = med([v for _, ir, _, v, _, _ in k1 if not ir])
kstat_n = len([1 for _, ir, _, v, _, _ in k1 if not ir])
kcom_stat = [(v, c, sc) for _, ir, _, v, c, sc in k1 if not ir and c > 0]
print(f"  Kevin Dec statics median={kstat_med!r} n={kstat_n}; statics with comments: {kcom_stat}")

# Kevin 12-16 family + lie statics ratios (the compounding stories)
fam = next(((v, c) for _, ir, t, v, c, sc in k1 if sc == 'DhBGZCdxoX-'), None)
lie = next(((v, c) for _, ir, t, v, c, sc in k1 if sc == 'DhBY7JJSkPu'), None)
pvf = next(((v, c) for _, ir, t, v, c, sc in k1 if sc == 'DhEbGXsy4V4'), None)
mid = next(((v, c) for _, ir, t, v, c, sc in k1 if sc == 'DhCZ9kMydLe'), None)
prompts = next(((v, c) for _, ir, t, v, c, sc in k1 if sc == 'DhAxQowihIR'), None)
print(f"\n  family DhBGZCdxoX-: {fam} ratio={fam[0]/kstat_med!r}")
print(f"  lie    DhBY7JJSkPu: {lie} ratio={lie[0]/kstat_med!r}")
print(f"  pvf    DhEbGXsy4V4: {pvf} ratio={pvf[0]/kstat_med!r} (age {(now - datetime(2026,12,17,19,8,tzinfo=ET)).total_seconds()/3600:.0f}h)")
print(f"  midcl  DhCZ9kMydLe: {mid}")
print(f"  prompt DhAxQowihIR: {prompts} ratio={prompts[0]/kstat_med!r}")

# Kevin reels median Dec
kr_dec = [v for _, ir, _, v, _, _ in k1 if ir]
print(f"  Kevin Dec reels median={med(kr_dec)!r} n={len(kr_dec)}")

# === LOOKALIKE NUMBERS ===
print('\n=== LOOKALIKE (this run PM pull) ===')
def gnum(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

# Bedros: 12-reel median views/comments, rank of 12-17 reel
b = [r for r in lk['bedroskeuilian']['reels']]
bv = [gnum(r['views']) for r in b]
bc = [gnum(r['comments']) for r in b]
b17 = next(r for r in b if 'DhD-1J3yFVH' in r['url'])
print(f"  Bedros 12-reel median views={med(bv)!r} median comments={med(bc)!r}")
print(f"  Bedros 12-17 reel: views={b17['views']} likes={b17['likes']} comments={b17['comments']}")
print(f"  Bedros 12-17 views rank (of 12, desc): {sorted(bv, reverse=True).index(gnum(b17['views']))+1}")
print(f"  Bedros 12-17 comments rank (of 12, desc): {sorted(bc, reverse=True).index(gnum(b17['comments']))+1}")
# Bedros age
b17dt = datetime.fromisoformat(b17['date'].replace('Z', '+00:00'))
print(f"  Bedros 12-17 age: {(now - b17dt.astimezone(ET)).total_seconds()/3600:.1f}h")
# Bedros confession vs his 2 confession-adjacent older posts? duration 177.9s from transcript
print(f"  Bedros 12-17 duration: 177.9s (from transcript)")

# Rowan median for last 8
rv = [gnum(r['views']) for r in lk['rowancheung']['reels'][:8]]
print(f"  Rowan last-8 median views={med(rv)!r}")
r17 = next(r for r in lk['rowancheung']['reels'] if 'DhDqjEBx4-6' in r['url'])
print(f"  Rowan 12-17 comment-gate reel NOW: views={r17['views']} comments={r17['comments']} (AM: 21101/45)")

# Liam goodbye
li = next(r for r in lk['liamottley']['reels'] if 'DhGMBB1Njhl' in r['url'])
lidt = datetime.fromisoformat(li['date'].replace('Z', '+00:00'))
print(f"  Liam goodbye: views={li['views']} likes={li['likes']} comments={li['comments']} age={(now-lidt.astimezone(ET)).total_seconds()/3600:.1f}h caption={li['caption']!r}")
# Liam's previous post date
if len(lk['liamottley']['reels']) > 1:
    prev_li = lk['liamottley']['reels'][1]
    print(f"  Liam prior reel: {prev_li['date']} {prev_li['url']}")
else:
    print('  Liam prior reel: (only 1 reel returned this pull)')

# Liam's prior-newest from the AM pull (12 reels) for the 14-day gap
am = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_am_20261218.json'))
am_li = [r for r in am.get('liamottley', {}).get('reels', [])]
if am_li:
    print(f"  Liam AM-pull newest: {am_li[0]['date']} {am_li[0]['url']} views={am_li[0]['views']}")
    print(f"  Liam AM-pull 12-reel median views={med([gnum(r['views']) for r in am_li])!r}")

# Gerard window median (12 reels) for context
gv = [gnum(r['views']) for r in lk['gerardadams']['reels']]
print(f"  Gerard 12-reel median views={med(gv)!r} (provider gap on likes: likes=3 on most rows)")

# Liam likers-per-hour vs his own prior
print(f"  Liam goodbye likes/hour = {gnum(li['likes'])/((now-lidt.astimezone(ET)).total_seconds()/3600):.0f}")
