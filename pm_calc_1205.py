#!/usr/bin/env python3
"""PM 2026-12-05 calc: beat/miss + all quoted numbers, from THIS run's pulls + posts_all.csv."""
import csv, json, re, datetime, statistics
from collections import defaultdict

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/pm_delta_2026-12-05.json'))['fresh']
NOW = datetime.datetime(2026, 12, 5, 23, 15)  # ~pull time UTC
TODAY = '2026-12-05'

def ets(ts):
    t = str(ts).replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    dt = datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S')
    return dt - datetime.timedelta(hours=5)

def med(vals):
    return statistics.median(vals) if vals else None

def is_story(r):
    return '/stories/' in (r.get('url') or '') or not str(r.get('content', '')).strip()

def feed(acct):
    out = []
    for r in csv.DictReader(open(CSV, newline='', encoding='utf-8')):
        if r['account'] != acct or is_story(r):
            continue
        try:
            v = float(r['views'])
        except (TypeError, ValueError):
            continue
        out.append((v, r))
    out.sort(key=lambda p: p[1]['ts'])
    return out

print('######## FOUNDER FRESH (today + yesterday finals) ########')
for key in ('drey_ig', 'kevin_ig'):
    print('==', key)
    for p in FRESH[key]:
        u = p.get('url') or ''
        if '/stories/' in u:
            continue
        dt = ets(p['posted_at'])
        ageh = (NOW - dt).total_seconds() / 3600
        tag = 'REEL' if '/reel/' in u else 'STAT'
        print(f"  {dt.date()} {dt.strftime('%a %I:%M%p ET')} {tag} age={ageh:.1f}h views={p['views']} likes={p.get('likes')} com={p.get('comments')} | {u}")
        print(f"     cap: {str(p.get('caption',''))[:130]}")

print()
print('######## MEDIANS (posts_all.csv, feed-only, since 11-01) ########')
for acct in ('drey_ig', 'kevin_ig'):
    f = [(v, r) for v, r in feed(acct) if r['date'] >= '2026-11-01']
    reels = [v for v, r in f if r['is_reel'] == 'True']
    stats_ = [v for v, r in f if r['is_reel'] != 'True']
    print(f"{acct}: since-11-01 reels n={len(reels)} med={med(reels)!r} | statics n={len(stats_)} med={med(stats_)!r}")
    allv = [v for v, r in f]
    print(f"   all feed n={len(allv)} med={med(allv)!r}")

print()
print('######## DREY: 11a run series + comment streak ########')
drey = feed('drey_ig')
run11 = []
for v, r in drey:
    if r['date'] >= '2026-11-30' and '/reel/' in (r['url'] or ''):
        h = ets(r['ts']).hour
        if h == 11:
            run11.append((r['date'], int(v), r['url']))
print('11a-slot reels (CSV):', run11)
print('11a series:', [v for _, v, _ in run11], 'median =', med([v for _, v, _ in run11]) if run11 else None)
# comment streak: CSV feed posts with 0 comments, most recent first
streak = 0
for v, r in reversed(drey):
    try:
        c = int(float(r['comments'] or 0))
    except ValueError:
        c = 0
    if c == 0:
        streak += 1
    else:
        print('streak breaks at:', r['date'], r['url'], 'comments=', r['comments'])
        break
print('CSV 0-comment feed streak (most recent N):', streak)
com_reels = [(int(float(r['views'])), int(float(r['comments'] or 0)), r['date'], r['url']) for v, r in drey if r['is_reel'] == 'True']
com_reels = [x for x in com_reels if x[1] > 0]
print('drey reels ever with comments:', com_reels)
# fresh overlays for the 12-04 reel wobble
print()
print('Zernio wobble check DgiFVpBqmkF (12-04 11a reel):')
print('  7:03a AM pull read: 96  | tonight read:', [p['views'] for p in FRESH['drey_ig'] if 'DgiFVpBqmkF' in (p.get('url') or '')])
print('DgkqIeYs0pY (today 11a reel) comments field:', [(p['views'], p.get('likes'), p.get('comments')) for p in FRESH['drey_ig'] if 'DgkqIeYs0pY' in (p.get('url') or '')])

print()
print('######## KEVIN: statics/reels recent + comment engine ########')
kev = feed('kevin_ig')
rec = [(v, r) for v, r in kev if r['date'] >= '2026-11-20']
for v, r in rec:
    print(f"  {r['date']} {'REEL' if r['is_reel']=='True' else 'STAT'} views={int(v)} com={r['comments']} theme={r['theme']} | {(r['url'] or '')}")
coms = [(int(float(r['comments'] or 0)), int(v), r['date'], r['is_reel'] == 'True', r['url']) for v, r in kev if r['date'] >= '2026-11-01']
coms = [c for c in coms if c[0] > 0]
print('kevin since-11-01 posts with comments:', coms)

print()
print('######## LOOKALIKES (this run pulls) ########')
def parse_tok(path):
    out = {}
    cur = None
    for line in open(path):
        m = re.match(r'=+ (\w+) =+', line.strip())
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        m = re.match(r"\s+(\S+) \| views=(\S+) likes=(\S*) comments=(\S*) \| (\S+)", line)
        if m and cur:
            out[cur].append({'date': m.group(1), 'views': m.group(2), 'likes': m.group(3), 'comments': m.group(4), 'url': m.group(5)})
    return out

lk = {}
for p, names in [(BASE + '/raw/tokscript_pm_2026-12-05.txt', ['liamottley', 'bedroskeuilian', 'davidmeltzer']),
                 (BASE + '/raw/tokscript_pm_2026-12-05_rowan.txt', ['rowancheung']),
                 (BASE + '/raw/tokscript_pm_2026-12-05_gerard.txt', ['gerardadams'])]:
    lk.update(parse_tok(p))

for who, items in lk.items():
    print(f'== {who} ({len(items)} reels)')
    for it in items[:12]:
        print('  ', it['date'], 'views=', it['views'], 'likes=', it['likes'], 'com=', it['comments'], it['url'])
    vals = [int(x['views']) for x in items if str(x['views']).isdigit()]
    print('   window median =', med(vals), 'n =', len(vals))
    today_items = [x for x in items if x['date'].startswith(TODAY)]
    print('   posted today =', len(today_items))

print()
print('######## QUOTED CLAIMS ########')
# Rowan deltas
row = lk['rowancheung']
def find(u):
    for x in row:
        if u in x['url']:
            return x
r_dg = find('DgiYSi5x0yP'); r_robot = find('Dgftn5DBBmw')
print('rowan 12-04 demo now:', r_dg['views'], r_dg['comments'], '| was 17,691 at 7a -> delta =', int(r_dg['views']) - 17691, f"({(int(r_dg['views'])/17691-1)*100:.1f}%)")
print('rowan 12-03 robot now:', r_robot['views'], '| was 36,442 at 7a -> delta =', int(r_robot['views']) - 36442, f"({(int(r_robot['views'])/36442-1)*100:.1f}%)")
row_sorted = sorted([int(x['views']) for x in row[:9]], reverse=True)
print('rowan window top-9 sorted:', row_sorted)
print('rank of today demo in window:', sorted([int(x['views']) for x in row[:9]], reverse=True).index(int(r_dg['views'])) + 1, 'of', min(9, len(row)))

# Gerard
ger = lk['gerardadams']
g_new = [x for x in ger if 'Dgkdi2IRxIB' in x['url']][0]
g_vals = sorted([int(x['views']) for x in ger[:10]], reverse=True)
print('gerard new reel:', g_new['views'], g_new['comments'], 'posted', g_new['date'])
print('gerard last-10 sorted:', g_vals)
print('gerard rank of new in last-10:', g_vals.index(int(g_new['views'])) + 1)
g_age = (NOW - datetime.datetime.strptime(g_new['date'][:19], '%Y-%m-%dT%H:%M:%S')).total_seconds()/3600
print(f'gerard new reel age: {g_age:.1f}h')
print('gerard comment rate:', 111 / int(g_new['views']))

# Bedros
bed = lk['bedroskeuilian']
b_new = [x for x in bed if 'DgkoSLJxJML' in x['url']][0]
b_age = (NOW - datetime.datetime.strptime(b_new['date'][:19], '%Y-%m-%dT%H:%M:%S')).total_seconds()/3600
b_band = [int(x['views']) for x in bed[:12] if int(x['views']) >= 176000]
print('bedros new reel:', b_new['views'], b_new['comments'], f'age={b_age:.1f}h')
print('bedros 176k+ reels in last 12:', len(b_band), 'of 12:', sorted(b_band, reverse=True))
print('bedros comment rate:', 46 / int(b_new['views']))

# Liam
lia = lk['liamottley']
l_new = [x for x in lia if 'Dgg1xSESLpG' in x['url']][0]
print('liam client-voice now:', l_new['views'], l_new['comments'], '| 6,790 at 6p yesterday, 7,920 at 7a -> delta today =', int(l_new['views']) - 7920, f"({(int(l_new['views'])/7920-1)*100:.1f}%)")
l_sorted = sorted([int(x['views']) for x in lia[:12]], reverse=True)
print('liam last-12 sorted:', l_sorted, '| rank of client-voice:', l_sorted.index(int(l_new['views'])) + 1)

# Meltzer
mel = lk['davidmeltzer']
for x in mel[:5]:
    age = (NOW - datetime.datetime.strptime(x['date'][:19], '%Y-%m-%dT%H:%M:%S')).total_seconds()/3600
    print(f"meltzer {x['date']} age={age:.1f}h views={x['views']} com={x['comments']} {x['url']}")
m_conf = [x for x in mel if 'Dgi1birlv8r' in x['url']][0]
print('meltzer 12-04 confession now:', m_conf['views'], m_conf['comments'], '| was 2,529 at ~13h this morning')

# Kevin rates
print('kevin 11-04 room reel rate check: 53/4812 =', 53/4812)
print('ratio kevin room vs gerard new:', (53/4812) / (111/int(g_new['views'])))
