# PM 2026-12-29 master calc — every quoted number derived here (CSV + fresh overlay + this run's pulls)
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

# Fresh overlays: am_zern (aborted AM run, ~7:05a — gap-mined prior-run output) then pm_zern (tonight, wins)
overlay = {}
for fname in ('raw/am_zern_1229.json', 'raw/pm_zern_1229.json'):
    try:
        fresh = json.load(open(DASH + '/' + fname))
        for acc in ('drey_ig', 'kevin_ig'):
            for p in fresh['accounts'][acc].get('posts', []):
                u = (p['url'] or '').split('?')[0]
                overlay[u] = {'views': p['views'] or 0, 'comments': p['comments'] or 0, 'likes': p['likes'] or 0}
    except Exception as e:
        print('overlay skip', fname, e)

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
print('=== TODAY 2026-12-29 (Zernio REST tonight — raw/pm_zern_1229.json) ===')
pmz = json.load(open(DASH + '/raw/pm_zern_1229.json'))
today_posts = {}
for acc in ('drey_ig', 'kevin_ig'):
    for p in pmz['accounts'][acc]['posts']:
        if str(p['publishedAt'])[:10] != '2026-12-29':
            continue
        isreel = '/reel/' in (p['url'] or '')
        a = aget(p['publishedAt'])
        print('%s | %s | reel=%s | v=%s c=%s l=%s | age=%.1fh' % (acc, p['url'], isreel, p['views'], p['comments'], p['likes'], a))
        print('   CAPTION: %r' % p['content'])
        today_posts[p['url']] = dict(p, age=a, isreel=isreel, acc=acc)

print()
print('=== daily-metrics 12-29 endpoint agreement ===')
for acc in ('drey_ig', 'kevin_ig'):
    dd = pmz['daily'][acc]
    if isinstance(dd, dict):
        for day in dd.get('dailyData', []):
            if day.get('date') == '2026-12-29':
                m = day.get('metrics') or {}
                print('%s: postCount=%s views=%s likes=%s comments=%s' % (acc, day.get('postCount'), m.get('views'), m.get('likes'), m.get('comments')))

# ---------- DREY ----------
print()
print('=== DREY Dec reels (CSV 6:31a + overlay) ===')
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
for r in sorted(d_dec, key=lambda x: x['date']):
    print('  %s %s v=%5d c=%d' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments']))
d_med = med([r['views'] for r in d_dec])
print('DREY Dec reels: n=%d median=%s' % (len(d_dec), f(d_med)))
tot_c = sum(r['comments'] for r in d_dec)
print('Dec reel comments total (CSV set): %d across %d reels' % (tot_c, sum(1 for r in d_dec if r['comments'] > 0)))

d_today = [p for p in today_posts.values() if p['acc'] == 'drey_ig'][0]
allv = sorted([r['views'] for r in d_dec] + [d_today['views']], reverse=True)
print('TODAY reel: v=%s c=%s l=%s age=%.1fh ratio_vs_median=%s rank=%d of %d' % (
    d_today['views'], d_today['comments'], d_today['likes'], d_today['age'],
    f(d_today['views'] / d_med), allv.index(d_today['views']) + 1, len(allv)))

series = [r for r in d_dec if any(s in r['url'] for s in ('DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA'))]
for r in sorted(series, key=lambda x: x['date']):
    print('series %s %s v=%d c=%d l=%d age=%.1fh' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes'], aget(r['ts'])))
cook = [r for r in d_dec if 'Dhf43C2hbmA' in r['url']][0]
print('12-28 cooking FINAL @48h+: v=%d c=%d vs mark (>=2c AND >121v): views %s / comments %s' % (
    cook['views'], cook['comments'],
    'MET' if cook['views'] > 121 else 'NOT', 'MET' if cook['comments'] >= 2 else 'NOT'))
trio_c = sum(r['comments'] for r in series)
print('trio comments=%d + today %d = %d of %d total (incl today)' % (trio_c, d_today['comments'], trio_c + d_today['comments'], tot_c + d_today['comments']))
print('11a slot streak:')
for ts, u in sorted([(r['ts'], r['url'].rstrip('/').split('/')[-1]) for r in d_dec if r['date'] >= '2026-12-26'] + [(str(d_today['publishedAt']), 'TODAY')]):
    print('  %s %s' % (ts, u))

# ---------- KEVIN ----------
print()
print('=== KEVIN Dec (CSV 6:31a + overlay) ===')
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
k_smed = med([r['views'] for r in k_statics])
k_rmed = med([r['views'] for r in k_reels])
print('statics n=%d median=%s | reels n=%d median=%s' % (len(k_statics), f(k_smed), len(k_reels), f(k_rmed)))
for r in sorted(k_statics, key=lambda x: -x['views'])[:8]:
    print('  static %s v=%5d c=%d theme=%s %s' % (r['date'], r['views'], r['comments'], r['theme'], r['url'].rstrip('/').split('/')[-1]))
expl = [r for r in k_statics if 'owners in our community' in r['content'].lower()]
if expl:
    r = expl[0]
    print('12-28 explainer FINAL @~53h: v=%d c=%d vs mark >1920: %s' % (r['views'], r['comments'], 'MISS' if r['views'] <= 1920 else 'PASS'))
k_today_static = [p for p in today_posts.values() if p['acc'] == 'kevin_ig' and not p['isreel']]
k_today_reel = [p for p in today_posts.values() if p['acc'] == 'kevin_ig' and p['isreel']]
if k_today_static:
    p = k_today_static[0]
    alls = sorted([r['views'] for r in k_statics] + [p['views']], reverse=True)
    print('KEVIN today static: v=%s c=%s age=%.1fh ratio=%s rank=%d of %d (provisional, matures overnight)' % (
        p['views'], p['comments'], p['age'], f(p['views'] / k_smed), alls.index(p['views']) + 1, len(alls)))
if k_today_reel:
    p = k_today_reel[0]
    allr = sorted([r['views'] for r in k_reels] + [p['views']], reverse=True)
    print('KEVIN today reel: v=%s c=%s age=%.1fh ratio=%s rank=%d of %d (YOUNG, no verdict)' % (
        p['views'], p['comments'], p['age'], f(p['views'] / k_rmed), allr.index(p['views']) + 1, len(allr)))
print('Kevin Dec: reels with comments %d of %d; statics with comments %d of %d' % (
    sum(1 for r in k_reels if r['comments'] > 0), len(k_reels),
    sum(1 for r in k_statics if r['comments'] > 0), len(k_statics)))
k_people = [r for r in k_statics if r['theme'] in ('identity', 'room')]
for r in sorted(k_people, key=lambda x: -x['views'])[:5]:
    print('  people static %s theme=%s v=%d c=%d' % (r['date'], r['theme'], r['views'], r['comments']))

# ---------- LOOKALIKES (this run) ----------
print()
print('=== LOOKALIKES (pm_look_1229.json — this run) ===')
look = json.load(open(DASH + '/pm_look_1229.json'))
def lk(h):
    items = look.get(h)
    if not isinstance(items, list):
        return []
    out = []
    for it in items:
        out.append({'ts': str(it.get('ts')), 'v': it.get('views'), 'c': it.get('comments'),
                    'l': it.get('likes'), 'url': it.get('url'), 'cap': str(it.get('caption') or '')[:200]})
    return [x for x in out if x['v'] is not None]

bed = lk('bedroskeuilian')
bmed = med([x['v'] for x in bed])
bcmed = med([x['c'] for x in bed])
print('BEDROS n=%d median=%s comment-median=%s' % (len(bed), f(bmed), f(bcmed)))
for x in sorted(bed, key=lambda x: x['ts'], reverse=True)[:4]:
    print('  %s v=%s c=%s %s' % (x['ts'][:16], x['v'], x['c'], x['url']))
bednew = [x for x in bed if 'Dhi6PnfMDYJ' in x['url']][0]
print('BEDROS NEW today: ts=%s v=%s c=%s age=%.1fh ratio=%s rank=%d of %d (YOUNG)' % (
    bednew['ts'][:19], bednew['v'], bednew['c'], aget(bednew['ts']),
    f(bednew['v'] / bmed), sorted([x['v'] for x in bed], reverse=True).index(bednew['v']) + 1, len(bed)))
law = [x for x in bed if 'Dhf1MXKM1ml' in x['url']][0]
print('BEDROS 12-28 law reel tonight: v=%s c=%s age=%.1fh (AM aborted-run pull read 272,283v/53c)' % (law['v'], law['c'], aget(law['ts'])))

mel = lk('davidmeltzer')
mmed = med([x['v'] for x in mel])
mel26 = [x for x in mel if x['ts'][:4] == '2026']
mmed26 = med([x['v'] for x in mel26])
print('MELTZER window n=%d median=%s | 2026-only n=%d median=%s' % (len(mel), f(mmed), len(mel26), f(mmed26)))
for x in sorted(mel26, key=lambda x: x['ts'], reverse=True)[:8]:
    print('  %s v=%s c=%s %s | %s' % (x['ts'][:16], x['v'], x['c'], x['url'].rstrip('/').split('/')[-1], x['cap'][:60]))
sixpm = [x for x in mel if 'DhgojloR3LX' in x['url']][0]
print('MELTZER 12-28 6:01p slot reel: v=%s c=%s age=%.1fh ratio_vs_2026median=%s (12-28 PM brief read 96v at publish+1h)' % (
    sixpm['v'], sixpm['c'], aget(sixpm['ts']), f(sixpm['v'] / mmed26)))
print('  full saved caption: %r' % sixpm['cap'])
melnew = [x for x in mel if x['ts'][:10] == '2026-12-29'][0]
print('MELTZER NEW today 6:01p slot: v=%s c=%s age=%.1fh cap=%r' % (melnew['v'], melnew['c'], aget(melnew['ts']), melnew['cap'][:120]))
mel9a = [x['v'] for x in mel26 if x['ts'][11:13] == '14']
mel6p = [x['v'] for x in mel26 if x['ts'][11:13] == '23']
print('meltzer 9a-slot(14Z) values: %s' % mel9a)
print('meltzer 6p-slot(23Z) values: %s' % mel6p)

ger = lk('gerardadams')
gmed = med([x['v'] for x in ger])
gcmed = med([x['c'] for x in ger])
print('GERARD n=%d median=%s comment-median=%s' % (len(ger), f(gmed), f(gcmed)))
forge = [x for x in ger if 'DhgjqQ7Tf9Y' in x['url']][0]
print('GERARD 12-28 Forge reel tonight: v=%s c=%s age=%.1fh ratio=%s comments_vs_median=%s (12-28 PM read 927v/4c when young)' % (
    forge['v'], forge['c'], aget(forge['ts']), f(forge['v'] / gmed), f(forge['c'] / gcmed)))

liam = lk('liamottley')
last_liam = max(x['ts'] for x in liam)
rowan = lk('rowancheung')
last_rowan = max([x['ts'] for x in rowan if x['ts'][:4] == '2026'])
print('LIAM last post %s -> dark %.1f days' % (last_liam[:16], aget(last_liam) / 24))
print('ROWAN last 2026 post %s -> dark %.1f days' % (last_rowan[:16], aget(last_rowan) / 24))
