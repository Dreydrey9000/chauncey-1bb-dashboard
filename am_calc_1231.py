# AM 2026-12-31 calc — every quoted number computed here (CSV + fresh overlay + this run's scan)
import csv, json, statistics, re, datetime, os

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
NOW = datetime.datetime(2026, 12, 31, 12, 10)  # ~7:10a ET = 12:10 UTC (pull time)

def ageh(ts_utc):
    t = datetime.datetime.fromisoformat(ts_utc.replace('Z', '+00:00')).replace(tzinfo=None)
    return (NOW - t).total_seconds() / 3600

# ---------- founder rows ----------
rows = []
with open(os.path.join(BASE, 'posts_all.csv')) as f:
    for r in csv.DictReader(f):
        rows.append(r)

def dec(r):
    return r['date'].startswith('2026-12')

# fresh overlay from this run's Zernio pull
z = json.load(open(os.path.join(BASE, 'raw', 'am_zern_1231.json')))
overlay = {}
for key in ('drey_ig', 'kevin_ig'):
    for p in z['accounts'][key]['posts']:
        if p['url']:
            overlay[p['url']] = p

def V(r):
    u = r['url']
    if u in overlay and overlay[u].get('views') is not None:
        return int(overlay[u]['views'])
    return int(float(r['views'] or 0))

def C(r):
    u = r['url']
    if u in overlay and overlay[u].get('comments') is not None:
        return int(overlay[u]['comments'])
    return int(float(r['comments'] or 0))

def L(r):
    u = r['url']
    if u in overlay and overlay[u].get('likes') is not None:
        return int(overlay[u]['likes'])
    return int(float(r['likes'] or 0))

# ---------- DREY: December IG reels ----------
drey_reels = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] == 'True' and dec(r)]
print('=== DREY Dec IG reels (n=%d), fresh overlay ===' % len(drey_reels))
series = {'DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA', 'Dhid3WdBJdP', 'DhlCWlvBQzZ'}
for r in sorted(drey_reels, key=lambda r: r['ts']):
    tag = 'SERIES' if any(s in r['url'] for s in series) else 'teach'
    print('  %s %-9s %5dv %2dc %2dl  age %5.1fh  %s | %s' % (
        r['date'], tag, V(r), C(r), L(r), ageh(r['ts']), r['url'].split('/')[-2], r['theme']))
dv = [V(r) for r in drey_reels]
dc = [C(r) for r in drey_reels]
print('  median views: %s   n=%d' % (repr(statistics.median(dv)), len(dv)))
s_reels = [r for r in drey_reels if any(s in r['url'] for s in series)]
t_reels = [r for r in drey_reels if not any(s in r['url'] for s in series)]
print('  series reels n=%d  comments total=%d' % (len(s_reels), sum(C(r) for r in s_reels)))
print('  teaching reels n=%d  comments total=%d' % (len(t_reels), sum(C(r) for r in t_reels)))
print('  teaching max views: %d' % max(V(r) for r in t_reels))
top5 = sorted(dv, reverse=True)[:5]
print('  Dec top-5 reel views: %s' % top5)
print('  top-5 all series? %s' % all(any(s in r['url'] for s in series) for r in sorted(drey_reels, key=lambda r: -V(r))[:5]))
tv = [V(r) for r in t_reels]
print('  teaching median: %s (n=%d)' % (repr(statistics.median(tv)), len(tv)))
# 12-30 reel detail
r30 = [r for r in drey_reels if 'DhlCWlvBQzZ' in r['url']][0]
r29 = [r for r in drey_reels if 'Dhid3WdBJdP' in r['url']][0]
print('  12-30 reel: %dv/%dc/%dl age %.1fh  ratio-to-median %.2fx  rank #%d of %d' % (
    V(r30), C(r30), L(r30), ageh(r30['ts']), V(r30) / statistics.median(dv),
    sorted(dv, reverse=True).index(V(r30)) + 1, len(dv)))
print('  12-29 reel: %dv/%dc age %.1fh  (formal 48h mark: %s)' % (
    V(r29), C(r29), ageh(r29['ts']), 'TODAY 11:10a ET' if ageh(r29['ts']) < 48 else 'passed'))
print('  12-30 formal 48h mark: 1-1 %.2fa ET' % (ageh(r30['ts']) - 24))

# ---------- KEVIN: December IG reels/statics ----------
kev_reels = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and dec(r)]
kev_statics = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'False' and dec(r)
               and '/stories/' not in r['url'] and r['content'].strip()]
print()
print('=== KEVIN Dec IG reels (n=%d), fresh overlay ===' % len(kev_reels))
for r in sorted(kev_reels, key=lambda r: r['ts']):
    print('  %s %5dv %2dc %2dl  age %5.1fh  %s | %s' % (
        r['date'], V(r), C(r), L(r), ageh(r['ts']), r['url'].split('/')[-2], r['theme']))
kv = [V(r) for r in kev_reels]
kl = [L(r) for r in kev_reels]
print('  median views: %s (n=%d)  median likes: %s' % (repr(statistics.median(kv)), len(kv), repr(statistics.median(kl))))
print('  reels with comments: %d of %d' % (sum(1 for r in kev_reels if C(r) > 0), len(kev_reels)))
cond = [r for r in kev_reels if 'DhlPNyWvYaK' in r['url']][0]
love = [r for r in kev_reels if 'Dhi303qIGI2' in r['url']][0]
print('  conduct 12-30: %dv/%dc/%dl age %.1fh ratio %.2fx rank #%d of %d  likes %.1fx' % (
    V(cond), C(cond), L(cond), ageh(cond['ts']), V(cond) / statistics.median(kv),
    sorted(kv, reverse=True).index(V(cond)) + 1, len(kv), L(cond) / statistics.median(kl)))
print('  love 12-29: %dv/%dc/%dl age %.1fh ratio %.2fx rank #%d of %d' % (
    V(love), C(love), L(love), ageh(love['ts']), V(love) / statistics.median(kv),
    sorted(kv, reverse=True).index(V(love)) + 1, len(kv)))
print()
print('=== KEVIN Dec IG statics (n=%d, feed-only), fresh overlay ===' % len(kev_statics))
for r in sorted(kev_statics, key=lambda r: -V(r))[:12]:
    print('  %s %6dv %2dc %2dl  age %5.1fh  %s | %s' % (
        r['date'], V(r), C(r), L(r), ageh(r['ts']), r['url'].split('/')[-2], r['theme']))
sv = [V(r) for r in kev_statics]
print('  statics median views: %s (n=%d)' % (repr(statistics.median(sv)), len(sv)))
print('  statics with comments: %d of %d' % (sum(1 for r in kev_statics if C(r) > 0), len(kev_statics)))
hh = [r for r in kev_statics if 'DhlhAP6CN78' in r['url']]
if hh:
    print('  happy-hour 12-30: %dv/%dc/%dl age %.1fh ratio %.2fx (mark >1,611 @48h formal 1-1 3:31p)' % (
        V(hh[0]), C(hh[0]), L(hh[0]), ageh(hh[0]['ts']), V(hh[0]) / statistics.median(sv)))
bt = [r for r in kev_statics if 'DhligCTypfs' in r['url']]
if bt:
    print('  busy-trap 12-30 11:30p: %dv/%dc/%dl age %.1fh ratio %.2fx' % (
        V(bt[0]), C(bt[0]), L(bt[0]), ageh(bt[0]['ts']), V(bt[0]) / statistics.median(sv)))

# top people statics
people = [r for r in kev_statics if r['theme'] in ('identity', 'room') or 'Family' in r['content'] or 'Christmas' in r['content'] or 'Out west' in r['content']]
print('  top statics by views (first 5): %s' % [(r['date'], V(r), C(r)) for r in sorted(kev_statics, key=lambda r: -V(r))[:5]])

# ---------- lookalikes this run ----------
look = json.load(open(os.path.join(BASE, 'am_look_1231.json')))
print()
print('=== LOOKALIKES (this run) ===')
for h in look:
    if isinstance(look[h], dict) and 'error' in look[h]:
        print(h, 'ERROR', look[h]['error'])
        continue
    vv = [p['views'] for p in look[h] if p.get('views')]
    cc = [p['comments'] for p in look[h] if p.get('comments') is not None]
    print('%s: n=%d views-median %s comments-median %s' % (
        h, len(look[h]), repr(statistics.median(vv)) if vv else '-', repr(statistics.median(cc)) if cc else '-'))
    for p in look[h][:3]:
        t = str(p['ts'])[:16]
        a = ageh(p['ts']) if p['ts'] else 0
        print('   %s %sv %sc %sl age %.1fh %s' % (t, p['views'], p['comments'], p['likes'], a, p['url'].split('/')[-2]))

g = look['gerardadams']
gv = sorted([p['views'] for p in g], reverse=True)
yr = [p for p in g if 'Dhls5N1Tusn' in p['url']][0]
gm = statistics.median([p['views'] for p in g])
gcm = statistics.median([p['comments'] for p in g])
mature = [p for p in g if 'Dhls5N1Tusn' not in p['url']]
band = [p for p in mature if 98000 <= p['views'] <= 158000]
print('GERARD year-review: %sv/%sc age %.1fh | median %s ratio %.3fx rank #%d of %d | comment-median %s | matured reels in 98k-158k band: %d of %d' % (
    yr['views'], yr['comments'], ageh(yr['ts']), repr(gm), yr['views'] / gm,
    gv.index(yr['views']) + 1, len(gv), repr(gcm), len(band), len(mature)))

b = look['bedroskeuilian']
bv = sorted([p['views'] for p in b], reverse=True)
bm = statistics.median([p['views'] for p in b])
org = [p for p in b if 'Dhi6PnfMDYJ' in p['url']][0]
guest = [p for p in b if 'DhltmB9NIDu' in p['url']][0]
print('BEDROS median %s | origin-law %sv/%sc age %.1fh ratio %.3fx rank #%d of %d' % (
    repr(bm), org['views'], org['comments'], ageh(org['ts']), org['views'] / bm, bv.index(org['views']) + 1, len(bv)))
print('BEDROS guest reel: %sv/%sc/%sl age %.1fh' % (guest['views'], guest['comments'], guest['likes'], ageh(guest['ts'])))

m = look['davidmeltzer']
sixp = [p for p in m if str(p['ts'])[11:16] >= '22:00' and str(p['ts'])[:10] >= '2026-12-25']
print('MELTZER 6p-ET slot (23:0x UTC): %s' % [(str(p['ts'])[:10], p['views'], p['comments']) for p in sorted(sixp, key=lambda p: str(p['ts']))])

liam_latest = max(str(p['ts']) for p in look['liamottley'])
rowan_latest = max(str(p['ts']) for p in look['rowancheung'] if str(p['ts'])[:4] == '2026' and str(p['ts'])[:7] == '2026-12' or 'DhNwD3MRmpF' in p['url'])
def _naive(ts):
    t = datetime.datetime.fromisoformat(str(ts))
    if t.tzinfo is not None:
        t = t.replace(tzinfo=None)
    return t
print('LIAM latest %s (dark %.1fd) | ROWAN latest Dec %s' % (str(liam_latest)[:16], (NOW - _naive(liam_latest)).total_seconds() / 86400, str(rowan_latest)[:16]))

# ---------- transcripts on disk ----------
print()
print('=== TRANSCRIPTS on disk ===')
for fn in ('pm_tr_1230.json', 'am_tr_1230.json'):
    pth = os.path.join(BASE, fn)
    if os.path.exists(pth):
        raw = open(pth, errors='replace').read()
        titles = re.findall(r'"title": "([^"]{0,90})', raw)
        durs = re.findall(r'"duration": ([0-9.]+)', raw)
        urls = re.findall(r'(Dh[A-Za-z0-9_-]{8,})', raw)
        print('%s: titles=%s durs=%s shortcodes(seen)=%s' % (fn, titles[:6], durs[:6], sorted(set(urls))[:6]))
