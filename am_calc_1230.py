# AM 2026-12-30 master calc — every quoted number derived here (CSV 6:31a + this run's pulls)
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

# Fresh overlay from this run's Zernio pull (am_zern_1230, ~7:05a ET)
overlay = {}
fresh = json.load(open(DASH + '/raw/am_zern_1230.json'))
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

print()
print('=== TODAY 2026-12-30: any new posts? ===')
for acc in ('drey_ig', 'kevin_ig'):
    todays = [p for p in fresh['accounts'][acc].get('posts', []) if str(p['publishedAt'])[:10] == '2026-12-30']
    print('%s: %d posts today' % (acc, len(todays)))
    for p in todays:
        print('  %s v=%s c=%s' % (p['url'], p['views'], p['comments']))

print()
print('=== DREY Dec reels (CSV + overlay) ===')
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
for r in sorted(d_dec, key=lambda x: x['date']):
    print('  %s %s v=%5d c=%d l=%d' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes']))
d_med = med([r['views'] for r in d_dec])
print('DREY Dec reels: n=%d median=%s' % (len(d_dec), f(d_med)))
n_commented = sum(1 for r in d_dec if r['comments'] > 0)
tot_c = sum(r['comments'] for r in d_dec)
print('Dec reels with comments: %d of %d; total comments %d' % (n_commented, len(d_dec), tot_c))

junk = [r for r in d_dec if 'Dhid3WdBJdP' in r['url']]
if junk:
    r = junk[0]
    allv = sorted([x['views'] for x in d_dec], reverse=True)
    print('12-29 junk-question reel: v=%d c=%d l=%d age=%.1fh ratio=%s rank=%d of %d' % (
        r['views'], r['comments'], r['likes'], aget(r['ts']),
        f(r['views'] / d_med), allv.index(r['views']) + 1, len(allv)))
    print('  mark (>=2c AND >%s views, formal 12-31 11:10a ET): views leg %s / comments leg %s' % (
        f(d_med), 'MET' if r['views'] > d_med else 'NOT', 'MET' if r['comments'] >= 2 else 'NOT (1 of 2)'))

series = [r for r in d_dec if any(s in r['url'] for s in ('DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA', 'Dhid3WdBJdP'))]
for r in sorted(series, key=lambda x: x['date']):
    print('series %s %s v=%d c=%d l=%d age=%.1fh' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes'], aget(r['ts'])))
cook = [r for r in d_dec if 'Dhf43C2hbmA' in r['url']][0]
print('12-28 cooking reel: v=%d c=%d (mark >=2c AND >%s: %s / %s)' % (
    cook['views'], cook['comments'], f(d_med),
    'MET' if cook['views'] > d_med else 'NOT', 'MET' if cook['comments'] >= 2 else 'NOT'))
print('11a slot streak (ts, shortcode):')
for ts, u in sorted([(r['ts'], r['url'].rstrip('/').split('/')[-1]) for r in d_dec if r['date'] >= '2026-12-26']):
    print('  %s %s' % (ts, u))
print('series comments total: %d of %d Dec reel comments' % (sum(r['comments'] for r in series), tot_c))
teach = [r for r in d_dec if r not in series]
print('non-series (teaching/other) Dec reels: n=%d comments total %d' % (len(teach), sum(r['comments'] for r in teach)))
q = [r for r in d_dec if '?' in r['content']]
print('reels ending in question mark: n=%d views=%s' % (len(q), [r['views'] for r in q]))

print()
print('=== KEVIN Dec (CSV + overlay) ===')
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
k_smed = med([r['views'] for r in k_statics])
k_rmed = med([r['views'] for r in k_reels])
print('statics n=%d median=%s | reels n=%d median=%s' % (len(k_statics), f(k_smed), len(k_reels), f(k_rmed)))
k_static = [r for r in k_statics if 'DhiRfsmy3AZ' in r['url']]
if k_static:
    r = k_static[0]
    alls = sorted([x['views'] for x in k_statics], reverse=True)
    print('12-29 9:19a static (lost-in-distractions): v=%d c=%d l=%d age=%.1fh ratio=%s rank=%d of %d' % (
        r['views'], r['comments'], r['likes'], aget(r['ts']), f(r['views'] / k_smed), alls.index(r['views']) + 1, len(alls)))
    print('  vs mark >%s: %s' % (f(k_smed), 'MISS' if r['views'] <= k_smed else 'PASS'))
k_reel29 = [r for r in k_reels if 'Dhi303qIGI2' in r['url']]
if k_reel29:
    r = k_reel29[0]
    allr = sorted([x['views'] for x in k_reels], reverse=True)
    print('12-29 2:53p love-over-numbers reel: v=%d c=%d l=%d age=%.1fh ratio=%s rank=%d of %d' % (
        r['views'], r['comments'], r['likes'], aget(r['ts']), f(r['views'] / k_rmed), allr.index(r['views']) + 1, len(allr)))
expl = [r for r in k_statics if 'DhfqxkQDCmH' in r['url']]
if expl:
    print('12-28 explainer static: v=%d c=%d (FINAL vs >1920: %s)' % (expl[0]['views'], expl[0]['comments'], 'MISS' if expl[0]['views'] <= 1920 else 'PASS'))
print('Kevin Dec: reels with comments %d of %d; statics with comments %d of %d' % (
    sum(1 for r in k_reels if r['comments'] > 0), len(k_reels),
    sum(1 for r in k_statics if r['comments'] > 0), len(k_statics)))
k_people = [r for r in k_statics if r['theme'] in ('identity', 'room')]
for r in sorted(k_people, key=lambda x: -x['views'])[:4]:
    print('  people static %s theme=%s v=%d c=%d' % (r['date'], r['theme'], r['views'], r['comments']))
print('explainer/people split last 8 days:')
for r in sorted(k_statics, key=lambda x: x['date'])[-8:]:
    print('  %s theme=%-10s v=%5d c=%d %s' % (r['date'], r['theme'], r['views'], r['comments'], r['url'].rstrip('/').split('/')[-1]))

print()
print('=== LOOKALIKES (am_look_1230.json — this run) ===')
look = json.load(open(DASH + '/am_look_1230.json'))
def lk(h):
    items = look.get(h)
    if not isinstance(items, list):
        return []
    return [{'ts': str(x.get('ts')), 'v': x.get('views'), 'c': x.get('comments'), 'l': x.get('likes'), 'url': x.get('url')} for x in items if x.get('views') is not None]

bed = lk('bedroskeuilian')
bmed = med([x['v'] for x in bed])
bcmed = med([x['c'] for x in bed])
print('BEDROS n=%d median=%s comment-median=%s' % (len(bed), f(bmed), f(bcmed)))
origin = [x for x in bed if 'Dhi6PnfMDYJ' in x['url']][0]
bv = sorted([x['v'] for x in bed], reverse=True)
print('BEDROS origin-law (12-29 3:15p): v=%d c=%d age=%.1fh ratio=%s rank=%d of %d | comment rank %d of %d' % (
    origin['v'], origin['c'], aget(origin['ts']), f(origin['v'] / bmed), bv.index(origin['v']) + 1, len(bed),
    sorted([x['c'] for x in bed], reverse=True).index(origin['c']) + 1, len(bed)))
print('  overnight: 20,702v/23c at 3.0h (12-29 PM pull) -> %dv/%dc = %.1fx views' % (origin['v'], origin['c'], origin['v'] / 20702))
law = [x for x in bed if 'Dhf1MXKM1ml' in x['url']][0]
print('BEDROS 12-28 law reel: v=%d c=%d (plateau check vs 272,957v/152c last night)' % (law['v'], law['c']))
over100k = sum(1 for x in bed if x['v'] > 100000)
print('BEDROS reels over 100k: %d of %d' % (over100k, len(bed)))

mel = lk('davidmeltzer')
mel26 = [x for x in mel if x['ts'][:4] == '2026']
mmed = med([x['v'] for x in mel26])
mcmed = med([x['c'] for x in mel26])
print('MELTZER 2026 n=%d median=%s comment-median=%s' % (len(mel26), f(mmed), f(mcmed)))
luck = [x for x in mel26 if 'DhX8ZH3JdjA' in x['url']][0]
mv = sorted([x['v'] for x in mel26], reverse=True)
print('MELTZER 12-25 9a luck reel: v=%d c=%d ratio=%s rank=%d of %d | gap to #2: %d v' % (
    luck['v'], luck['c'], f(luck['v'] / mmed), mv.index(luck['v']) + 1, len(mel26), mv[0] - mv[1]))
apprec = [x for x in mel26 if 'DhgojloR3LX' in x['url']][0]
print('MELTZER 12-28 6p appreciate-progress: v=%d c=%d ratio=%s' % (apprec['v'], apprec['c'], f(apprec['v'] / mmed)))
new6p = [x for x in mel26 if 'DhjNWxPhson' in x['url']][0]
print('MELTZER fresh 12-29 6p service reel: v=%d c=%d age=%.1fh ratio=%s rank=%d of %d' % (
    new6p['v'], new6p['c'], aget(new6p['ts']), f(new6p['v'] / mmed), mv.index(new6p['v']) + 1, len(mel26)))
nine_a = [x['v'] for x in mel26 if x['ts'][11:13] == '14']
six_p = [x['v'] for x in mel26 if x['ts'][11:13] == '23']
print('meltzer 9a-slot(14Z) values: %s' % nine_a)
print('meltzer 6p-slot(23Z) values: %s' % six_p)

ger = lk('gerardadams')
gmed = med([x['v'] for x in ger])
gcmed = med([x['c'] for x in ger])
forge = [x for x in ger if 'DhgjqQ7Tf9Y' in x['url']][0]
print('GERARD n=%d median=%s comment-median=%s | Forge: v=%d c=%d ratio=%s' % (len(ger), f(gmed), f(gcmed), forge['v'], forge['c'], f(forge['v'] / gmed)))

liam = lk('liamottley')
print('LIAM last post %s -> dark %.1f days' % (max(x['ts'] for x in liam)[:16], aget(max(x['ts'] for x in liam)) / 24))
rowan26 = [x for x in lk('rowancheung') if x['ts'][:4] == '2026']
print('ROWAN last 2026 post %s -> dark %.1f days' % (max(x['ts'] for x in rowan26)[:16], aget(max(x['ts'] for x in rowan26)) / 24))
rout = max(rowan26, key=lambda x: x['v'])
print('ROWAN window outlier: %s v=%d c=%d %s' % (rout['ts'][:16], rout['v'], rout['c'], rout['url']))
rv = sorted([x['v'] for x in rowan26], reverse=True)
print('ROWAN 2026 n=%d median=%s; only 6-figure reel: %d of %d' % (len(rowan26), f(med([x['v'] for x in rowan26])), sum(1 for x in rowan26 if x['v'] >= 100000), len(rowan26)))
