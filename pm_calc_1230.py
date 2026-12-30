# PM 2026-12-30 master calc — every quoted number derived here (CSV 6:31a + fresh overlay + this run's pulls)
import csv, json, statistics
from datetime import datetime, timezone, timedelta

ET = timezone(timedelta(hours=-5))
NOW = datetime.now(ET)
print('RUN CLOCK (ET):', NOW.isoformat())

DASH = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(DASH + '/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['likes'] = int(r['likes']) if r['likes'] else 0
    r['is_reel'] = r['is_reel'] == 'True'

# Fresh overlay: tonight's Zernio pull (raw/pm_zern_1230.json ~6:05p ET) wins
overlay = {}
fresh = json.load(open(DASH + '/raw/pm_zern_1230.json'))
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        overlay[u] = {'views': p['views'] or 0, 'comments': p['comments'] or 0, 'likes': p['likes'] or 0}
for r in rows:
    u = r['url'].split('?')[0]
    if u in overlay:
        o = overlay[u]
        r['views'], r['comments'], r['likes'] = o['views'], o['comments'], o['likes']

def med(x): return statistics.median(x) if x else None
def f(m):
    if m is None: return 'n/a'
    if isinstance(m, float): return repr(m)
    return str(m)

def aget(ts):
    t = str(ts).strip()
    if t.endswith('Z'): t = t[:-1]
    if len(t) == 16: t += ':00'
    dt = datetime.fromisoformat(t)
    if dt.tzinfo is None: dt = dt.replace(tzinfo=timezone.utc)
    return (NOW.astimezone(timezone.utc) - dt).total_seconds() / 3600

# ---------- TODAY'S POSTS ----------
print()
print('=== TODAY 2026-12-30 (Zernio REST tonight — raw/pm_zern_1230.json) ===')
today_posts = {}
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc]['posts']:
        if str(p['publishedAt'])[:10] != '2026-12-30':
            continue
        isreel = '/reel/' in (p['url'] or '')
        a = aget(p['publishedAt'])
        print('%s | %s | reel=%s | v=%s c=%s l=%s reach=%s | age=%.1fh' % (
            acc, p['url'], isreel, p['views'], p['comments'], p['likes'], p.get('reach'), a))
        print('   CAPTION: %r' % p['content'][:220])
        today_posts[p['url']] = dict(p, age=a, isreel=isreel, acc=acc)

print()
print('=== daily-metrics 12-30 endpoint agreement ===')
for acc in ('drey_ig', 'kevin_ig'):
    dd = fresh['daily'][acc]
    if isinstance(dd, dict):
        for day in dd.get('dailyData', []):
            if day.get('date') == '2026-12-30':
                m = day.get('metrics') or {}
                print('%s: postCount=%s views=%s likes=%s comments=%s reach=%s' % (
                    acc, day.get('postCount'), m.get('views'), m.get('likes'), m.get('comments'), m.get('reach')))

# ---------- DREY ----------
print()
print('=== DREY Dec reels (CSV 6:31a + overlay) ===')
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
for r in sorted(d_dec, key=lambda x: x['date']):
    print('  %s %s v=%5d c=%d l=%d' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes']))
d_med = med([r['views'] for r in d_dec])
print('DREY Dec reels: n=%d median=%s' % (len(d_dec), f(d_med)))
n_commented = sum(1 for r in d_dec if r['comments'] > 0)
tot_c = sum(r['comments'] for r in d_dec)
print('Dec reels with comments: %d of %d; total comments %d' % (n_commented, len(d_dec), tot_c))

d_today = [p for p in today_posts.values() if p['acc'] == 'drey_ig'][0]
allv = sorted([r['views'] for r in d_dec] + [d_today['views']], reverse=True)
print('TODAY reel: v=%s c=%s l=%s age=%.1fh ratio_vs_median=%s rank=%d of %d' % (
    d_today['views'], d_today['comments'], d_today['likes'], d_today['age'],
    f(d_today['views'] / d_med), allv.index(d_today['views']) + 1, len(allv)))

series = [r for r in d_dec if any(s in r['url'] for s in ('DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA', 'Dhid3WdBJdP'))]
print('series ledger (12-26 onward, fresh values):')
for r in sorted(series, key=lambda x: x['date']):
    print('  %s %s v=%d c=%d l=%d age=%.1fh' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes'], aget(r['ts'])))
junk = [r for r in d_dec if 'Dhid3WdBJdP' in r['url']][0]
print('12-29 junk-question reel mark (>=2c AND >%s views, formal 12-31 11:10a ET): views leg %s / comments leg %s (%d of 2)' % (
    f(d_med), 'MET' if junk['views'] > d_med else 'NOT', 'MET' if junk['comments'] >= 2 else 'NOT', junk['comments']))
print('series comments total: %d of %d Dec reel comments' % (sum(r['comments'] for r in series), tot_c))
teach = [r for r in d_dec if r not in series]
print('non-series (teaching/other) Dec reels: n=%d comments total %d' % (len(teach), sum(r['comments'] for r in teach)))
q = [r for r in d_dec if r['content'].rstrip().endswith('?')]
nq = [r for r in d_dec if not r['content'].rstrip().endswith('?')]
print('reels ending in question mark: n=%d views=%s' % (len(q), sorted([r['views'] for r in q], reverse=True)))
print('statement reels: n=%d views=%s max=%d' % (len(nq), sorted([r['views'] for r in nq], reverse=True), max(r['views'] for r in nq)))

# ---------- KEVIN ----------
print()
print('=== KEVIN Dec (CSV 6:31a + overlay) ===')
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
k_smed = med([r['views'] for r in k_statics])
k_rmed = med([r['views'] for r in k_reels])
k_slmed = med([r['likes'] for r in k_reels])
print('statics n=%d median=%s | reels n=%d median=%s | reels likes-median=%s' % (
    len(k_statics), f(k_smed), len(k_reels), f(k_rmed), f(k_slmed)))
k_today = [p for p in today_posts.values() if p['acc'] == 'kevin_ig']
k_tr = [p for p in k_today if p['isreel']][0]
k_ts = [p for p in k_today if not p['isreel']][0]
allr = sorted([r['views'] for r in k_reels] + [k_tr['views']], reverse=True)
alls = sorted([r['views'] for r in k_statics] + [k_ts['views']], reverse=True)
print('KEVIN today reel (12:55p conduct): v=%s c=%s l=%s age=%.1fh ratio=%s rank=%d of %d (young, matures overnight)' % (
    k_tr['views'], k_tr['comments'], k_tr['likes'], k_tr['age'], f(k_tr['views'] / k_rmed), allr.index(k_tr['views']) + 1, len(allr)))
print('KEVIN today static (3:31p happy-hour room): v=%s c=%s l=%s reach=%s age=%.1fh ratio=%s rank=%d of %d (YOUNG, no verdict)' % (
    k_ts['views'], k_ts['comments'], k_ts['likes'], k_ts.get('reach'), k_ts['age'], f(k_ts['views'] / k_smed), alls.index(k_ts['views']) + 1, len(alls)))
lovest = [r for r in k_reels if 'Dhi303qIGI2' in r['url']]
if lovest:
    r = lovest[0]
    print('12-29 2:53p love-over-numbers reel (fresh): v=%d c=%d l=%d age=%.1fh ratio=%s rank=%d of %d' % (
        r['views'], r['comments'], r['likes'], aget(r['ts']), f(r['views'] / k_rmed), allr.index(r['views']) + 1, len(allr)))
lostst = [r for r in k_statics if 'DhiRfsmy3AZ' in r['url']]
if lostst:
    print('12-29 9:19a static (FINAL graded MISS this morning): v=%d c=%d (fresh)' % (lostst[0]['views'], lostst[0]['comments']))
print('Kevin Dec: reels with comments %d of %d; statics with comments %d of %d' % (
    sum(1 for r in k_reels if r['comments'] > 0), len(k_reels),
    sum(1 for r in k_statics if r['comments'] > 0), len(k_statics)))
expl = [r for r in k_statics if 'DhfqxkQDCmH' in r['url']]
if expl:
    print('12-28 explainer static (FINAL MISS): v=%d c=%d (fresh)' % (expl[0]['views'], expl[0]['comments']))
k_people = [r for r in k_statics if r['theme'] in ('identity', 'room')]
for r in sorted(k_people, key=lambda x: -x['views'])[:4]:
    print('  people static %s theme=%s v=%d c=%d' % (r['date'], r['theme'], r['views'], r['comments']))
kl_sorted = sorted([r['likes'] for r in k_reels], reverse=True)
print('Kevin Dec reels likes top-5: %s (today conduct reel l=%s)' % (kl_sorted[:5], k_tr['likes']))

# ---------- LOOKALIKES (this run + prior-run disk values for maturation arcs) ----------
print()
print('=== LOOKALIKES (pm_look_1230.json — this run) ===')
look = json.load(open(DASH + '/pm_look_1230.json'))
amlook = json.load(open(DASH + '/am_look_1230.json'))
pmlook29 = json.load(open(DASH + '/pm_look_1229.json'))
def lk(src, h):
    items = src.get(h)
    if not isinstance(items, list):
        return []
    return [{'ts': str(x.get('ts')), 'v': x.get('views'), 'c': x.get('comments'),
             'l': x.get('likes'), 'url': x.get('url')} for x in items if x.get('views') is not None]

bed = lk(look, 'bedroskeuilian')
bmed = med([x['v'] for x in bed])
bcmed = med([x['c'] for x in bed])
bv = sorted([x['v'] for x in bed], reverse=True)
print('BEDROS n=%d median=%s comment-median=%s' % (len(bed), f(bmed), f(bcmed)))
origin = [x for x in bed if 'Dhi6PnfMDYJ' in x['url']][0]
print('BEDROS 12-29 origin-law reel NOW: v=%s c=%s age=%.1fh ratio=%s rank=%d of %d' % (
    origin['v'], origin['c'], aget(origin['ts']), f(origin['v'] / bmed), bv.index(origin['v']) + 1, len(bed)))
am_o = [x for x in lk(amlook, 'bedroskeuilian') if 'Dhi6PnfMDYJ' in x['url']]
pm29_o = [x for x in lk(pmlook29, 'bedroskeuilian') if 'Dhi6PnfMDYJ' in x['url']]
print('  arc: 12-29 PM pull %sv/%sc -> 12-30 AM pull %sv/%sc -> tonight %sv/%sc' % (
    pm29_o[0]['v'] if pm29_o else '?', pm29_o[0]['c'] if pm29_o else '?',
    am_o[0]['v'] if am_o else '?', am_o[0]['c'] if am_o else '?', origin['v'], origin['c']))
bednew = [x for x in bed if 'DhltmB9NIDu' in x['url']]
if bednew:
    print('BEDROS NEW today 5:21p ET: v=%s c=%s age=%.1fh (YOUNG, no verdict, re-check 6a)' % (
        bednew[0]['v'], bednew[0]['c'], aget(bednew[0]['ts'])))
law = [x for x in bed if 'Dhf1MXKM1ml' in x['url']][0]
print('BEDROS 12-28 law reel: v=%s c=%s (plateau check vs AM 273,330v/152c... wait AM brief said 273,330? recompute from am_look disk)' % (law['v'], law['c']))
am_law = [x for x in lk(amlook, 'bedroskeuilian') if 'Dhf1MXKM1ml' in x['url']]
print('  12-28 law arc: AM %sv/%sc -> tonight %sv/%sc' % (
    am_law[0]['v'] if am_law else '?', am_law[0]['c'] if am_law else '?', law['v'], law['c']))
over100k = sum(1 for x in bed if x['v'] > 100000)
print('BEDROS reels over 100k: %d of %d' % (over100k, len(bed)))

mel = lk(look, 'davidmeltzer')
mel26 = [x for x in mel if x['ts'][:4] == '2026']
mmed = med([x['v'] for x in mel26])
mv = sorted([x['v'] for x in mel26], reverse=True)
print('MELTZER 2026 n=%d median=%s' % (len(mel26), f(mmed)))
for x in sorted(mel26, key=lambda x: x['ts'], reverse=True):
    print('  %s v=%s c=%s %s' % (x['ts'][:16], x['v'], x['c'], x['url'].rstrip('/').split('/')[-1]))
m9a = [x for x in mel26 if 'Dhk0XK-BBqE' in x['url']][0]
print('MELTZER today 9a reel: v=%s c=%s age=%.1fh ratio=%s rank=%d of %d' % (
    m9a['v'], m9a['c'], aget(m9a['ts']), f(m9a['v'] / mmed), mv.index(m9a['v']) + 1, len(mel26)))
m6p = [x for x in mel26 if 'DhlyFRin_WG' in x['url']][0]
print('MELTZER fresh 6p reel tonight: v=%s c=%s age=%.2fh (YOUNG, minutes old, no verdict)' % (m6p['v'], m6p['c'], aget(m6p['ts'])))
nine_a = [x['v'] for x in mel26 if x['ts'][11:13] == '14']
six_p = [x['v'] for x in mel26 if x['ts'][11:13] == '23']
print('meltzer 9a-slot(14Z) values: %s' % nine_a)
print('meltzer 6p-slot(23Z) values: %s' % six_p)
pair1228 = [x for x in mel26 if x['url'] and ('DhfqvtqPZwN' in x['url'] or 'DhgojloR3LX' in x['url'])]
print('meltzer 12-28 pair: %s' % [(x['v'], x['c']) for x in pair1228])

ger = lk(look, 'gerardadams')
gmed = med([x['v'] for x in ger])
gcmed = med([x['c'] for x in ger])
print('GERARD n=%d median=%s comment-median=%s' % (len(ger), f(gmed), f(gcmed)))
gernew = [x for x in ger if 'Dhls5N1Tusn' in x['url']]
if gernew:
    g = gernew[0]
    print('GERARD NEW today 5:18p ET: v=%s c=%s age=%.1fh (YOUNG but fast start; re-check 6a)' % (g['v'], g['c'], aget(g['ts'])))
forge = [x for x in ger if 'DhgjqQ7Tf9Y' in x['url']][0]
print('GERARD 12-28 Forge reel: v=%s c=%s ratio=%s (AM read 108,135v/62c)' % (forge['v'], forge['c'], f(forge['v'] / gmed)))
am_forge = [x for x in lk(amlook, 'gerardadams') if 'DhgjqQ7Tf9Y' in x['url']]
print('  Forge arc: AM %sv/%sc -> tonight %sv/%sc' % (am_forge[0]['v'] if am_forge else '?', am_forge[0]['c'] if am_forge else '?', forge['v'], forge['c']))

liam = lk(look, 'liamottley')
print('LIAM last post %s -> dark %.1f days' % (max(x['ts'] for x in liam)[:16], aget(max(x['ts'] for x in liam)) / 24))
rowan26 = [x for x in lk(look, 'rowancheung') if x['ts'][:4] == '2026']
print('ROWAN last 2026 post %s -> dark %.1f days' % (max(x['ts'] for x in rowan26)[:16], aget(max(x['ts'] for x in rowan26)) / 24))
