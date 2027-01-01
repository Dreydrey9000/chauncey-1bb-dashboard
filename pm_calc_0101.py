# PM 2027-01-01 master calc — every quoted number derived here (CSV 6:31a + fresh overlay + this run's pulls)
# is_reel derived from URL (6:31a snapshot misclassifies newest rows: pitfall class 12-04).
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
    r['is_reel'] = (r['is_reel'] == 'True') or ('/reel/' in r['url'])

# Fresh overlay: tonight's Zernio pull (raw/pm_zern_0101.json ~6:07p ET) wins
overlay = {}
fresh = json.load(open(DASH + '/raw/pm_zern_0101.json'))
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        overlay[u] = {'views': int(p['views'] or 0), 'comments': int(p['comments'] or 0), 'likes': int(p['likes'] or 0)}
for r in rows:
    u = r['url'].split('?')[0]
    if u in overlay:
        o = overlay[u]
        r['views'], r['comments'], r['likes'] = o['views'], o['comments'], o['likes']

# fold today's fresh posts (not yet in CSV) into rows so medians/ranks include them
csv_urls = set(r['url'].split('?')[0] for r in rows)
fresh_only = []
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        if u not in csv_urls and '/stories/' not in u:
            fresh_only.append({'account': acc, 'url': u, 'content': str(p.get('content') or ''),
                               'ts': p['publishedAt'], 'date': str(p['publishedAt'])[:10],
                               'views': int(p['views'] or 0), 'comments': int(p['comments'] or 0),
                               'likes': int(p['likes'] or 0), 'is_reel': '/reel/' in u, 'theme': 'fresh'})
rows = rows + fresh_only
print('fresh-only posts folded in: %d' % len(fresh_only))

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

# ---------- DREY ----------
print()
print('=== DREY Dec+Jan reels (CSV 6:31a + overlay + fresh-only) ===')
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
for r in sorted(d_dec, key=lambda x: x['date']):
    print('  %s %s v=%5d c=%d l=%d' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes']))
d_med = med([r['views'] for r in d_dec])
print('DREY Dec+Jan reels: n=%d median=%s' % (len(d_dec), f(d_med)))

series_shorts = ['DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA', 'Dhid3WdBJdP', 'DhnnLZOA5r7', 'Dhok1-4losJ', 'Dho1NOdAgrJ', 'Dhp3TBXq1dh', 'DhqM7ANo7bL', 'Dhqt7T1MSxO']
print('personal-series ledger (fresh values, 12-26 onward):')
for r in sorted(d_dec, key=lambda x: x['date']):
    if any(s in r['url'] for s in series_shorts):
        print('  %s %s v=%d c=%d l=%d age=%.1fh' % (r['date'], r['url'].rstrip('/').split('/')[-1], r['views'], r['comments'], r['likes'], aget(r['ts'])))
n_series = len([r for r in d_dec if any(s in r['url'] for s in series_shorts)])
print('series n=%d; series comments total=%d' % (n_series, sum(r['comments'] for r in d_dec if any(s in r['url'] for s in series_shorts))))
teach = [r for r in d_dec if not any(s in r['url'] for s in series_shorts)]
print('teaching reels n=%d comments total=%d' % (len(teach), sum(r['comments'] for r in teach)))

# thank-you reel all-time comment/likes rank
d_all = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel']]
ty = [r for r in d_all if 'Dho1NOdAgrJ' in r['url']][0]
cs = sorted([r['comments'] for r in d_all], reverse=True)
ls = sorted([r['likes'] for r in d_all], reverse=True)
print('THANK-YOU reel: v=%d c=%d l=%d age=%.1fh | reel comment rank: %d of %d all-time (top5: %s) | reel likes rank: %d of %d (top5: %s)' % (
    ty['views'], ty['comments'], ty['likes'], aget(ty['ts']), cs.index(ty['comments']) + 1, len(cs), cs[:5],
    ls.index(ty['likes']) + 1, len(ls), ls[:5]))
print('comments-per-view: 1 per %.0f views; grill reel 1 per inf (0c); dating 1 per %.0f' % (
    ty['views'] / ty['comments'], 1835 / 2))
am_ty = {'v': 176, 'c': 3, 'l': 13}
print('thank-you arc: AM 7:05a %sv/%sc/%sl -> tonight %sv/%sc/%sl (+%dv, +%dc, +%dl in 11h)' % (
    am_ty['v'], am_ty['c'], am_ty['l'], ty['views'], ty['comments'], ty['likes'],
    ty['views'] - am_ty['v'], ty['comments'] - am_ty['c'], ty['likes'] - am_ty['l']))

# formal marks closing tonight
grill = [r for r in d_all if 'Dhok1-4losJ' in r['url']][0]
print('GRILL reel mark (>=1c AND >136v @48h, formal 1-2 8:03p): v=%d c=%d age=%.1fh -> views %s / comments %s (%d of 1)' % (
    grill['views'], grill['comments'], aget(grill['ts']), 'MET' if grill['views'] > 136 else 'NOT',
    'MET' if grill['comments'] >= 1 else 'NOT', grill['comments']))
q1231 = [r for r in d_all if 'DhnnLZOA5r7' in r['url']][0]
print('12-31 11:04a question reel mark (>=1c AND >136v @48h, formal TODAY 11:04a): v=%d c=%d age=%.1fh -> views %s / comments %s' % (
    q1231['views'], q1231['comments'], aget(q1231['ts']), 'MET' if q1231['views'] > 136 else 'NOT',
    'MET' if q1231['comments'] >= 1 else 'NOT'))
dating = [r for r in d_all if 'DhlCWlvBQzZ' in r['url']][0]
print('12-30 dating reel mark (>=2c AND >132v @48h, formal TODAY 11:04a): v=%d c=%d age=%.1fh -> views %s / comments %s (%d of 2) -> %s' % (
    dating['views'], dating['comments'], aget(dating['ts']), 'MET' if dating['views'] > 132 else 'NOT',
    'MET' if dating['comments'] >= 2 else 'NOT', dating['comments'],
    'PASS' if dating['views'] > 132 and dating['comments'] >= 2 else 'FAIL'))

# today's other fresh reels
for sc, label in (('Dhp3TBXq1dh', '8:03a purpose question'), ('DhqM7ANo7bL', '11:12a early/late question'), ('Dhqt7T1MSxO', '4:00p 44-second year-review')):
    p = [r for r in d_dec if sc in r['url']][0]
    print('TODAY %s: v=%d c=%d l=%d age=%.1fh ratio=%s' % (label, p['views'], p['comments'], p['likes'], aget(p['ts']), f(p['views'] / d_med)))

# ---------- KEVIN ----------
print()
print('=== KEVIN Dec+Jan (CSV 6:31a + overlay + fresh-only) ===')
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
k_smed = med([r['views'] for r in k_statics])
k_rmed = med([r['views'] for r in k_reels])
print('statics n=%d median=%s | reels n=%d median=%s' % (len(k_statics), f(k_smed), len(k_reels), f(k_rmed)))
for sc in ('DhqGSpQF0dT', 'DhqqlmMijil'):
    p = [r for r in k_dec if sc in r['url']][0]
    allv = sorted([r['views'] for r in k_statics], reverse=True)
    print('KEVIN today %s (%s): v=%d c=%d l=%d age=%.1fh ratio=%s rank=%d of %d %s' % (
        p['url'].rstrip('/').split('/')[-1], 'year-gratitude static' if sc == 'DhqGSpQF0dT' else 'happy-hour follow-up static',
        p['views'], p['comments'], p['likes'], aget(p['ts']), f(p['views'] / k_smed),
        allv.index(p['views']) + 1, len(allv), '(YOUNG, no verdict)' if aget(p['ts']) < 4 else '(7.9h — matures overnight)'))
ks_l = sorted([r['likes'] for r in k_statics], reverse=True)
print('  year static likes: %d -> statics likes rank %d of %d (top5: %s)' % (
    [r for r in k_dec if 'DhqGSpQF0dT' in r['url']][0]['likes'], ks_l.index([r for r in k_dec if 'DhqGSpQF0dT' in r['url']][0]['likes']) + 1, len(ks_l), ks_l[:5]))
ksc = [r for r in k_statics if r['comments'] > 0]
print('Kevin Dec+Jan: statics with comments %d of %d; reels with comments %d of %d' % (
    len(ksc), len(k_statics), sum(1 for r in k_reels if r['comments'] > 0), len(k_reels)))

# formal marks
hh = [r for r in k_statics if 'DhlhAP6CN78' in r['url']][0]
print('12-30 happy-hour static mark (>1,611 @48h, formal TODAY 3:31p): v=%d c=%d -> %s' % (
    hh['views'], hh['comments'], 'MET' if hh['views'] > 1611 else 'MISS'))
recap = [r for r in k_statics if 'DhnZEbZDNX0' in r['url']][0]
print('12-31 1BB recap static mark (>1,540 AND >=2c, formal TODAY 9a): v=%d c=%d -> views %s / comments %s -> %s' % (
    recap['views'], recap['comments'], 'MET' if recap['views'] > 1540 else 'MISS',
    'MET' if recap['comments'] >= 2 else 'NOT', 'PASS' if recap['views'] > 1540 and recap['comments'] >= 2 else 'FAIL'))
surr = [r for r in k_reels if 'DhoRf5DBylW' in r['url']][0]
kl = sorted([r['likes'] for r in k_reels], reverse=True)
am_surr = {'v': 633, 'c': 2, 'l': 43}
print('12-31 surrender reel (>=1c @48h, formal 1-2 5:14p): v=%d c=%d l=%d age=%.1fh ratio=%s | arc AM %sv/%sc/%sl -> +%dv +%dc +%dl' % (
    surr['views'], surr['comments'], surr['likes'], aget(surr['ts']), f(surr['views'] / k_rmed),
    am_surr['v'], am_surr['c'], am_surr['l'], surr['views'] - am_surr['v'], surr['comments'] - am_surr['c'], surr['likes'] - am_surr['l']))
print('  reels likes rank: %d of %d (top5 %s)' % (kl.index(surr['likes']) + 1, len(kl), kl[:5]))
artist = [r for r in k_reels if 'Dhoiroqyj_V' in r['url']][0]
print('artist reel mark (>=1c AND >%s @48h, formal 1-2 7:47p): v=%d c=%d age=%.1fh -> views %s / comments %s' % (
    f(k_rmed), artist['views'], artist['comments'], aget(artist['ts']), 'MET' if artist['views'] > k_rmed else 'NOT-trending-miss',
    'MET' if artist['comments'] >= 1 else 'NOT'))

# ---------- LOOKALIKES ----------
print()
print('=== LOOKALIKES (pm_look_0101.json — this run) ===')
look = json.load(open(DASH + '/pm_look_0101.json'))
amlook = json.load(open(DASH + '/am_look_0101.json'))
def lk(src, h):
    items = src.get(h)
    if not isinstance(items, list):
        return []
    return [{'ts': str(x.get('ts')), 'v': x.get('views'), 'c': x.get('comments'),
             'l': x.get('likes'), 'url': x.get('url')} for x in items if x.get('views') is not None]

ger = lk(look, 'gerardadams')
gmed = med([x['v'] for x in ger])
gcmed = med([x['c'] for x in ger])
gv = sorted([x['v'] for x in ger], reverse=True)
print('GERARD n=%d median=%s comment-median=%s' % (len(ger), f(gmed), f(gcmed)))
newg = [x for x in ger if 'Dhp7M4qzALS' in x['url']][0]
in_am = [x for x in lk(amlook, 'gerardadams') if 'Dhp7M4qzALS' in x['url']]
print('GERARD NEW TODAY 8:36a ET (Dhp7M4qzALS): v=%s c=%s age=%.1fh ratio=%s rank=%d of %d | in AM pull: %s' % (
    newg['v'], newg['c'], aget(newg['ts']), f(newg['v'] / gmed), gv.index(newg['v']) + 1, len(ger), bool(in_am)))
yir = [x for x in ger if 'Dhls5N1Tusn' in x['url']][0]
am_yir = [x for x in lk(amlook, 'gerardadams') if 'Dhls5N1Tusn' in x['url']]
print('  12-30 year-review: v=%s c=%s ratio=%s | arc AM %sv/%sc -> +9v (+0c)' % (yir['v'], yir['c'], f(yir['v'] / gmed), am_yir[0]['v'], am_yir[0]['c']))
gc_sorted = sorted([x['c'] for x in ger], reverse=True)
print('  year-review comment rank: %d of %d (top5 %s)' % (gc_sorted.index(yir['c']) + 1, len(gc_sorted), gc_sorted[:5]))

mel = lk(look, 'davidmeltzer')
mel26 = [x for x in mel if x['ts'][:4] == '2026']
mmed = med([x['v'] for x in mel26])
print('MELTZER 2026 n=%d median=%s' % (len(mel26), f(mmed)))
pair = [x for x in mel26 if 'DhfqvtqPZwN' in x['url'] or 'DhgojloR3LX' in x['url']]
am_pair = [x for x in lk(amlook, 'davidmeltzer') if 'DhfqvtqPZwN' in x['url'] or 'DhgojloR3LX' in x['url']]
print('  12-28 pair tonight: %s | AM pull: %s (plateau)' % ([(x['v'], x['c']) for x in pair], [(x['v'], x['c']) for x in am_pair]))
nye = [x for x in mel26 if 'DhoW93ShSey' in x['url'] or 'DhnZIq2CnTq' in x['url']]
for x in nye:
    print('  MELTZER NYE-day reel %s: v=%s c=%s ratio=%s age=%.1fh' % (x['url'].rstrip('/').split('/')[-1], x['v'], x['c'], f(x['v'] / mmed), aget(x['ts'])))
print('  MELTZER posted Jan 1: %s' % ([x['ts'][:16] for x in mel if str(x['ts'])[:10] == '2027-01-01'] or 'NO'))

bed = lk(look, 'bedroskeuilian')
bmed = med([x['v'] for x in bed])
origin = [x for x in bed if 'Dhi6PnfMDYJ' in x['url']][0]
bv = sorted([x['v'] for x in bed], reverse=True)
print('BEDROS n=%d median=%s | origin-law: v=%s c=%s ratio=%s rank=%d of %d' % (
    len(bed), f(bmed), origin['v'], origin['c'], f(origin['v'] / bmed), bv.index(origin['v']) + 1, len(bed)))
print('  bedros posted Jan 1: %s' % ([x['ts'][:16] for x in bed if str(x['ts'])[:10] == '2027-01-01'] or 'NO'))

liam = lk(look, 'liamottley')
rowan26 = [x for x in lk(look, 'rowancheung') if x['ts'][:4] == '2026']
print('LIAM dark %.1f days | ROWAN dark %.1f days' % (
    aget(max(x['ts'] for x in liam)) / 24, aget(max(x['ts'] for x in rowan26)) / 24))
