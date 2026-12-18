#!/usr/bin/env python3
"""AM 2026-12-18 founder stats from posts_all.csv (6:31a snapshot) + verdicts on 12-17 calls."""
import csv, statistics, datetime

CSV = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
rows = []
with open(CSV) as f:
    for r in csv.DictReader(f):
        try:
            r['views_n'] = float(r['views']) if r['views'] else None
            r['comments_n'] = float(r['comments']) if r['comments'] else None
            r['likes_n'] = float(r['likes']) if r['likes'] else None
        except ValueError:
            r['views_n'] = r['comments_n'] = r['likes_n'] = None
        rows.append(r)

now = datetime.datetime(2026, 12, 18, 12, 10, 0)  # UTC approx at run time

def parse_ts(ts):
    return datetime.datetime.fromisoformat(ts)

# ---- DREY ----
print('=== DREY (Dec feed) ===')
drey_dec = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01'
            and '/stories/' not in r['url'] and r['views_n'] is not None]
drey_dec_reels = [r for r in drey_dec if r['is_reel'] == 'True']
drey_dec_stats = [r for r in drey_dec if r['is_reel'] != 'True']
print('Dec reels n=', len(drey_dec_reels), 'median=', repr(statistics.median([r['views_n'] for r in drey_dec_reels])))
if drey_dec_stats:
    print('Dec statics n=', len(drey_dec_stats), 'median=', repr(statistics.median([r['views_n'] for r in drey_dec_stats])))
# comment census
drey_dec_comments = [(r['date'], r['is_reel'], r['views_n'], r['comments_n'], r['url'], (r['content'] or '')[:60]) for r in drey_dec if (r['comments_n'] or 0) > 0]
print('Dec comment rows:')
for x in drey_dec_comments:
    print('  ', x)
# 0-comment streak enumeration
feed_dec = sorted(drey_dec, key=lambda r: r['ts'])
print('Last 8 Drey feed posts (Dec, newest first):')
for r in reversed(feed_dec[-8:]):
    print(f"   {r['ts'][:16]} reel={r['is_reel']} v={r['views_n']} c={r['comments_n']} {r['url'].split('instagram.com/')[1][:30]} | {(r['content'] or '')[:70].replace(chr(10),' ')}")
# last post of any kind
drey_all = [r for r in rows if r['account'] == 'drey_ig']
drey_all_sorted = sorted(drey_all, key=lambda r: r['ts'])
print('Drey last 4 posts of ANY kind:')
for r in drey_all_sorted[-4:]:
    kind = 'story' if '/stories/' in r['url'] else ('reel' if r['is_reel'] == 'True' else 'static')
    print(f"   {r['ts'][:16]} {kind} v={r['views_n']} c={r['comments_n']} | {(r['content'] or '')[:60].replace(chr(10),' ')}")

# ---- KEVIN ----
print()
print('=== KEVIN (Dec feed) ===')
kev_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01'
           and '/stories/' not in r['url'] and r['views_n'] is not None]
kev_dec_reels = [r for r in kev_dec if r['is_reel'] == 'True']
kev_dec_stats = [r for r in kev_dec if r['is_reel'] != 'True']
print('Dec reels n=', len(kev_dec_reels), 'median=', repr(statistics.median([r['views_n'] for r in kev_dec_reels])))
print('Dec statics n=', len(kev_dec_stats), 'median=', repr(statistics.median([r['views_n'] for r in kev_dec_stats])))
kev_dec_comments = [(r['date'], r['is_reel'], r['views_n'], r['comments_n'], (r['content'] or '')[:55]) for r in kev_dec if (r['comments_n'] or 0) > 0]
print('Dec comment rows:')
for x in kev_dec_comments:
    print('  ', x)
kev_feed_sorted = sorted(kev_dec, key=lambda r: r['ts'])
print('Kevin last 8 feed posts (newest first):')
for r in reversed(kev_feed_sorted[-8:]):
    print(f"   {r['ts'][:16]} reel={r['is_reel']} v={r['views_n']} c={r['comments_n']} theme={r['theme']} | {(r['content'] or '')[:60].replace(chr(10),' ')}")

# midnight reel verdict (12-17 05:16 UTC, age ~31h)
mid = [r for r in kev_dec_reels if 'DhCZ9kMydLe' in r['url']]
if mid:
    m = mid[0]
    print('MIDNIGHT REEL 12-17 DhCZ9kMydLe: v=', m['views_n'], 'c=', m['comments_n'], 'caption EMPTY:', not (m['content'] or '').strip())
    med = statistics.median([r['views_n'] for r in kev_dec_reels])
    print('  ratio vs Dec reels median', repr(med), ':', round(m['views_n']/med, 3), 'x')

# family static (12-16) and lie static, 5-prompts
for code, label in [('DhBGZCdxoX-', 'family static 12-16'), ('DhBY7JJSkPu', 'lie static 12-16'), ('DhAxQowihIR', '5-prompts static 12-16')]:
    hit = [r for r in kev_dec if code in r['url']]
    if hit:
        h = hit[0]
        med = statistics.median([r['views_n'] for r in kev_dec_stats])
        print(f"{label}: v={h['views_n']} c={h['comments_n']} | ratio vs Dec statics median {repr(med)} n={len(kev_dec_stats)}: {round(h['views_n']/med,3)}x")

# Power vs Force static 12-18
pw = [r for r in rows if r['account'] == 'kevin_ig' and 'DhEbGXsy4V4' in r['url']]
if pw:
    p = pw[0]
    med = statistics.median([r['views_n'] for r in kev_dec_stats])
    print(f"Power-vs-Force static 12-18: v={p['views_n']} c={p['comments_n']} ts={p['ts']} | ratio vs Dec statics median {repr(med)}: {round(p['views_n']/med,3)}x")

# ---- lookalike medians (this run) ----
print()
print('=== LOOKALIKE (this run pull) ===')
import json
lk = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_am_20261218.json'))
for u, d in lk.items():
    if 'reels' not in d:
        print(u, 'EXCLUDED (failed twice)')
        continue
    recent = [r for r in d['reels'] if str(r['date']) >= '2026-12-08']
    vv = [float(r['views']) for r in recent if str(r['views']) not in ('', '0', 'None')]
    cc = [float(r['comments']) for r in recent if str(r['comments']) not in ('', 'None')]
    print(f"{u}: recent n={len(recent)}; views median={repr(statistics.median(vv)) if vv else 'unavailable'}; comments median={repr(statistics.median(cc)) if cc else 'none'}")
    for r in d['reels'][:3]:
        print('   ', str(r['date'])[:16], 'v=', r['views'], 'l=', r['likes'], 'c=', r['comments'], r['url'])
