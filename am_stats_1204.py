#!/usr/bin/env python3
"""AM 2026-12-04 brief stats — every quoted number computed here. Sources: posts_all.csv (6:31a snapshot) + this run's TokScript pulls (hardcoded below)."""
import csv, statistics as st
from datetime import datetime, timezone, timedelta

ET = timezone(timedelta(hours=-5))
NOW = datetime(2026, 12, 4, 12, 5, 0, tzinfo=timezone.utc)  # ~7:05a ET at script write

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
feed = [r for r in rows if '/stories/' not in (r['url'] or '')]

def iv(r, k='views'):
    try: return int(float(r[k] or 0))
    except: return 0

def ic(r):
    try: return int(float(r['comments'] or 0))
    except: return 0

def ts(r):
    return datetime.fromisoformat(r['ts'])

def ets(r):
    return ts(r).astimezone(ET)

def med(v):
    return st.median(v) if v else None

def fnum(x):
    if x is None: return 'n/a'
    return repr(x) if isinstance(x, float) else f'{x:,}'

print('NOW (ET):', NOW.astimezone(ET).isoformat())

# ============ DREY ============
drey = [r for r in feed if r['account'] == 'drey_ig']
d11 = [r for r in drey if r['date'] >= '2026-11-01']
dreels11 = [r for r in d11 if r['is_reel'] == 'True']
dstatic11 = [r for r in d11 if r['is_reel'] != 'True']
print('\n=== DREY since 11-01 ===')
print('reels n=%d median=%s' % (len(dreels11), fnum(med([iv(r) for r in dreels11]))))
print('statics n=%d median=%s' % (len(dstatic11), fnum(med([iv(r) for r in dstatic11]))))
ai_reels = [r for r in dreels11 if r['theme'] == 'ai_systems']
room_reels = [r for r in dreels11 if r['theme'] == 'room']
print('ai_systems reels n=%d median=%s' % (len(ai_reels), fnum(med([iv(r) for r in ai_reels]))))
print('room reels since 11-01 n=%d values=%s' % (len(room_reels), sorted([iv(r) for r in room_reels], reverse=True)))

dreels_all = [r for r in drey if r['is_reel'] == 'True' and iv(r) > 0]
top5 = sorted(dreels_all, key=iv, reverse=True)[:6]
print('all-time top reels:')
for r in top5:
    print('  %s %s v=%s theme=%s %s' % (ets(r).strftime('%m-%d %H:%M'), r['shortcode'] if 'shortcode' in r else r['url'].split('/')[-2], iv(r), r['theme'], (r['content'] or '')[:40].replace('\n', ' ')))

# comment streak: newest feed post backwards while comments==0
streak = 0
for r in sorted(drey, key=ts, reverse=True):
    if iv(r, 'comments') == 0 and iv(r) > 0:
        streak += 1
    else:
        if iv(r) > 0:
            break
print('0-comment feed-post streak (newest backwards):', streak)

# slot table since 11-01: ET hour + views
print('\nDrey feed posts since 11-01 (ET time | views | reel | theme):')
for r in sorted(d11, key=ts):
    print('  %s v=%5d %s %s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), 'REEL ' if r['is_reel'] == 'True' else 'STAT', r['theme']))

# hour buckets
for lo, hi, label in [(11, 11, '11a ET'), (12, 12, '12p ET (noon)'), (13, 13, '1p ET')]:
    b = [iv(r) for r in d11 if lo <= ets(r).hour <= hi]
    print('%s bucket: n=%d values=%s median=%s' % (label, len(b), sorted(b), fnum(med(b))))

hook_trio = [85, 116, 87]
print('hook trio 11a (12-01,12-02,12-03): %s median=%s' % (hook_trio, fnum(med(hook_trio))))
y = [r for r in drey if r['url'].endswith('DgfgpRPJVQn/')]
if y: print('yesterday 11:01a hook reel now: v=%d (CSV snapshot)' % iv(y[0]))

# ============ KEVIN ============
kevin = [r for r in feed if r['account'] == 'kevin_ig']
k11 = [r for r in kevin if r['date'] >= '2026-11-01']
kreels11 = [r for r in k11 if r['is_reel'] == 'True']
kstatic11 = [r for r in k11 if r['is_reel'] != 'True']
print('\n=== KEVIN since 11-01 ===')
print('reels n=%d median=%s' % (len(kreels11), fnum(med([iv(r) for r in kreels11]))))
print('statics n=%d median=%s' % (len(kstatic11), fnum(med([iv(r) for r in kstatic11]))))
kstat_all = [r for r in kevin if r['is_reel'] != 'True']
print('statics ALL-TIME n=%d median=%s' % (len(kstat_all), fnum(med([iv(r) for r in kstat_all]))))
eve_statics = [r for r in kstat_all if 17 <= ets(r).hour <= 19]
print('5-8p ET statics ALL-TIME n=%d median=%s' % (len(eve_statics), fnum(med([iv(r) for r in eve_statics]))))
kstat_theme = {}
for r in kstat_all:
    kstat_theme.setdefault(r['theme'], []).append(iv(r))
for t, v in sorted(kstat_theme.items(), key=lambda kv: -med(kv[1])):
    print('  static theme %-12s n=%d median=%s' % (t, len(v), fnum(med(v))))

kreels_all = [r for r in kevin if r['is_reel'] == 'True']
print('Kevin top 6 reels all-time:')
for r in sorted(kreels_all, key=iv, reverse=True)[:6]:
    print('  %s v=%s c=%d theme=%s' % (ets(r).strftime('%m-%d %H:%M'), fnum(iv(r)), ic(r), r['theme']))
print('Kevin reels since 11-01 with >=1 comment: %d of %d' % (sum(1 for r in kreels11 if ic(r) >= 1), len(kreels11)))
kroom_reels = [r for r in kreels_all if r['theme'] == 'room']
print('room reels all-time n=%d top5=%s comments=%s' % (len(kroom_reels), sorted([iv(r) for r in kroom_reels], reverse=True)[:5], sorted([ic(r) for r in kroom_reels], reverse=True)[:5]))

# named posts
for tag, needle in [('11-24 room', '7,727-ish'), ]:
    pass
named = [r for r in kreels_all if iv(r) in range(7700, 7760)] + [r for r in kreels_all if iv(r) in range(7200, 7215)] + [r for r in kreels_all if iv(r) in range(4800, 4825)]
print('Kevin named reels (7.7k / 7.2k / 4.8k):')
for r in named:
    print('  %s v=%d c=%d theme=%s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), ic(r), r['theme']))
klast = [r for r in k11 if r['date'] >= '2026-12-01']
print('Kevin feed since 12-01:')
for r in sorted(klast, key=ts):
    print('  %s v=%5d c=%d %s %s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), ic(r), 'REEL ' if r['is_reel'] == 'True' else 'STAT', r['theme']))

# ============ LOOKALIKES (this run's pulls) ============
print('\n=== LOOKALIKES (this run) ===')
bedros = [7464, 543963, 183964, 219308, 176177, 257875, 236220, 188730, 228156, 446528, 183818, 215238]
print('bedros last-12 median=%s  morning 543,963 vs same-day 5:58p 7,464 ratio=%.1fx' % (fnum(med(bedros)), 543963 / 7464))
meltzer = [3062, 1867, 1515, 10718, 5145, 45457, 3155, 3677, 1886, 2964]
print('meltzer last-10 median=%s  12-02 8:50p outlier 45,457 = %.1fx median' % (fnum(med(meltzer)), 45457 / med(meltzer)))
rowan = [28957, 35176, 20722, 43731, 33929, 29161, 48169, 80098, 99357]  # since 11-23
print('rowan since-11-23 n=%d median=%s  robot reel 12-03 aged 17,540 -> 28,957' % (len(rowan), fnum(med(rowan))))
liam_other = [5371, 15222, 19281, 12827, 13950, 30620, 12832, 11155, 17491, 14034, 10756]
print('liam prior-11 median=%s  new today 4,578 @~2.6h, 42 likes, 3 comments' % fnum(med(liam_other)))
print('liam comment-rich reels (views/comments): 30,620/225  12,827/138  17,491/106  11,155/99  10,756/92')
gerard_tribute = 129105
print('gerard 12-02 tribute now 129,105/105c; his 12-03 3:56p evening reel 2,691')

# ============ AGES (this run) ============
for label, iso in [('liam new', '2026-12-04T04:24:51'), ('bedros morning', '2026-12-02T16:05:03'), ('meltzer outlier', '2026-12-02T01:50:53')]:
    d = datetime.fromisoformat(iso + '+00:00')
    age = (NOW - d).total_seconds() / 3600
    print('%s age = %.1fh' % (label, age))
