#!/usr/bin/env python3
"""PM 2026-11-30: grade morning predictions + exact medians for quoted stats."""
import csv, json, statistics, datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
FR = json.load(open(BASE + '/raw/pm_delta_2026-11-30.json'))['fresh']

def med(vals):
    return statistics.median(vals) if vals else None

def fmt(x):
    if x is None: return 'None'
    if isinstance(x, float) and x == int(x): return f"{int(x):,}"
    if isinstance(x, float): return f"{x:,.1f}"
    return f"{x:,}"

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

# Blend fresh into CSV for Drey
blended = {}
for v, r in feed('drey_ig'):
    blended[r['url']] = (v, r)
for p in FR['drey_ig']:
    u = p['url'] or ''
    if '/stories/' in u or u not in blended:
        continue
    if p['views'] is not None:
        blended[u] = (float(p['views']), blended[u][1])
# add today's fresh-only post (12:07p reel not in CSV)
for p in FR['drey_ig']:
    u = p['url'] or ''
    if '/stories/' in u or u in blended:
        continue
    if p['views'] is not None:
        blended[u] = (float(p['views']), {'url': u, 'is_reel': 'True' if '/reel/' in u else 'False',
                                          'theme': 'ai_systems', 'date': '2026-11-30', 'ts': p['posted_at'], 'content': p['content'] or 'x'})

drey_rows = list(blended.values())
# Drey reels since 11-01 (blended)
d_reels = [v for v, r in drey_rows if r['is_reel'] == 'True' and r['date'] >= '2026-11-01']
print(f"drey reels since 11-01 (blended with fresh): n={len(d_reels)} med={fmt(med(d_reels))}")

# young reel trajectory: today's reel at 5.9h = 119; yesterday noon reel settled at 110; 11-28 noon 145
# Also: what do noon auto reels look like settled? n=16 med 140 (from earlier calc)

# Drey: did today's post beat/miss?
# Today's reel: 119 views at ~5.9h vs last-30 reels median 146 (n=35 settled). Not settled yet — will likely end under.
print()
print('== drey today: reel DgX5Ri_TsbM (12:07p ET): 119 views @5.9h, 0 likes, 0 comments')
print('   vs 30d reels median 146.0 (n=35, settled, through 6:30a CSV)')
print('   noon auto reels since 11-01 settled: med 140 (n=16)')
print('   => MISS so far; even if it doubles by EOD it stays near median, under the 11-28 pricing reel 292')

print()
print('== kevin today: NO post. Dark since Sat 11-28 6:01p ET (783 views static, 0 comments).')
# Kevin statics 5-8p since 11-01
k30 = [(v, r) for v, r in feed('kevin_ig') if r['date'] >= '2026-11-01']
k_stat = [v for v, r in k30 if r['is_reel'] == 'False']
print(f"kevin statics since 11-01: n={len(k_stat)} med={fmt(med(k_stat))}")
# 5-8p statics
def ets(ts):
    t = ts.replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    dt = datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S')
    return dt - datetime.timedelta(hours=5)
eve = [v for v, r in k30 if r['is_reel'] == 'False' and 17 <= ets(r['ts']).hour <= 20]
else_ = [v for v, r in k30 if r['is_reel'] == 'False' and not (17 <= ets(r['ts']).hour <= 20)]
print(f"kevin statics 5-8p ET: n={len(eve)} med={fmt(med(eve))} values={[int(v) if v==int(v) else v for v in sorted(eve)]}")
print(f"kevin statics elsewhere: n={len(else_)} med={fmt(med(else_))}")

print()
print('== morning prediction grading ==')
print('1. Drey films on-camera proof reel before 12:03p auto-slot: UNRUN — 12:07p post was another template auto (AI teacher caption). Grade: missed (day 1 of the new directive).')
print('2. Kevin posts 5-8p ET personal static: UNRUN — no post today at all. Grade: missed.')
print('3. Drey comment-word test (BOTTLENECK): not present in 12:07p caption (fresh full caption checked: closes with question + Follow line). Grade: not run.')

print()
print('== quote-ready lookalike numbers ==')
LK = json.load(open(BASE + '/pm_look_20261130.json'))
ger = LK['gerardadams']['reels']
g12 = [int(x['views']) for x in ger[:12]]
print(f"gerard today reel DgXk1F9hdun: views=140,644 (pulled ~6:05p; posted 2:05p ET? — publishDate in transcript tool says 23:05Z = 6:05p ET — clock skew; reels pull says 14:05Z = 9:05a ET), likes unavailable, com=63")
print(f"gerard last-12 med={fmt(med(g12))} n=12; in-band 98k-158k: {sum(1 for v in g12 if 98000 <= v <= 158000)} of 12")
row = LK['rowancheung']['reels']
r_today = [x for x in row if str(x['date']).startswith('2026-11-30')][0]
r_nov = [int(x['views']) for x in row if str(x['date']).startswith('2026-11') and str(x['date']) < '2026-11-30T20']
print(f"rowan today reel DgYQykkBMq5: views={int(r_today['views']):,} likes={r_today['likes']} com={r_today['comments']} posted 3:27p ET, 2.7h old")
print(f"rowan Nov reels before today: n={len(r_nov)} med={fmt(med(r_nov))} max={max(r_nov):,}")
bed = LK['bedroskeuilian']['reels']
b_med = med([int(x['views']) for x in bed[:12]])
newest = bed[0]
print(f"bedros newest 11-29 reel DgVHRJtsE91: views={int(newest['views']):,} com={newest['comments']}; last-12 med={fmt(b_med)}")
print(f"bedros posted today: {sum(1 for x in bed if str(x['date']).startswith('2026-11-30'))}")

print()
print('== kevin room reel (volleyball) fresh check ==')
vb = [p for p in FR['kevin_ig'] if 'DgIUQyCjMAT' in (p['url'] or '')]
if vb:
    print('volleyball reel views now:', vb[0]['views'], 'com', vb[0]['comments'])
else:
    print('volleyball reel not in 3-day fresh window (posted 11-24); CSV says 7,516')

print()
print('== drey all-time top room reels (blended) ==')
room = sorted([(v, r) for v, r in drey_rows if r['theme'] == 'room'], key=lambda kv: -kv[0])[:5]
for v, r in room:
    print(f"  {fmt(v)} {r['date']} {r['url']}")
