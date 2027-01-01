# AM 2027-01-01 calc — every quoted number computed here (CSV + fresh overlay + this run's scan)
import csv, json, statistics, datetime, os

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
NOW = datetime.datetime(2027, 1, 1, 12, 20)  # ~7:20a ET = 12:20 UTC (pull time)

def ageh(ts_utc):
    t = datetime.datetime.fromisoformat(str(ts_utc).replace('Z', '+00:00')).replace(tzinfo=None)
    return (NOW - t).total_seconds() / 3600

# ---------- founder rows ----------
rows = []
with open(os.path.join(BASE, 'posts_all.csv')) as f:
    for r in csv.DictReader(f):
        rows.append(r)

def dec(r):
    return r['date'].startswith('2026-12')

# fresh overlay from this run's Zernio pull
z = json.load(open(os.path.join(BASE, 'raw', 'am_zern_0101.json')))
overlay = {}
new_posts = {}
for key in ('drey_ig', 'kevin_ig'):
    for p in z['accounts'][key]['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay[p['url']] = p
            new_posts[p['url']] = (key, p)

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

# ---------- DREY: December IG reels (CSV Dec + the two new 12-31-ET reels from the pull) ----------
drey_reels = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] == 'True' and dec(r)]
# add the two new reels (posted 12-31 ET evening, absent from the 6:31a CSV snapshot)
for url in ('https://www.instagram.com/reel/Dhok1-4losJ/', 'https://www.instagram.com/reel/Dho1NOdAgrJ/'):
    key, p = new_posts[url]
    drey_reels.append({'account': 'drey_ig', 'date': '2026-12-31', 'ts': p['publishedAt'], 'url': url,
                       'views': p['views'], 'comments': p['comments'], 'likes': p['likes'],
                       'is_reel': 'True', 'theme': 'confession'})
# de-dup by url (CSV may already have the 11:04a one)
seen = {}
for r in drey_reels:
    seen[r['url']] = r
drey_reels = sorted(seen.values(), key=lambda r: r['ts'])

print('=== DREY Dec IG reels (n=%d), fresh overlay ===' % len(drey_reels))
series = {'DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA', 'Dhid3WdBJdP', 'DhlCWlvBQzZ',
          'DhnnLZOA5r7', 'Dhok1-4losJ', 'Dho1NOdAgrJ'}
for r in drey_reels:
    tag = 'SERIES' if any(s in r['url'] for s in series) else 'teach'
    print('  %s %-9s %5dv %2dc %2dl  age %5.1fh  %s | %s' % (
        r['date'], tag, V(r), C(r), L(r), ageh(r['ts']), r['url'].split('/')[-2], r.get('theme')))
dv = [V(r) for r in drey_reels]
dc = [C(r) for r in drey_reels]
dm = statistics.median(dv)
print('  median views: %s   n=%d' % (repr(dm), len(dv)))
s_reels = [r for r in drey_reels if any(s in r['url'] for s in series)]
t_reels = [r for r in drey_reels if not any(s in r['url'] for s in series)]
print('  personal/series reels n=%d  comments total=%d' % (len(s_reels), sum(C(r) for r in s_reels)))
print('  teaching reels n=%d  comments total=%d' % (len(t_reels), sum(C(r) for r in t_reels)))
print('  teaching max views: %d  teaching median: %s (n=%d)' % (max(V(r) for r in t_reels), repr(statistics.median([V(r) for r in t_reels])), len(t_reels)))
print('  total Dec reel comments: %d' % sum(dc))
top5 = sorted(dv, reverse=True)[:5]
print('  Dec top-5 reel views: %s' % top5)
top5urls = [r['url'] for r in sorted(drey_reels, key=lambda r: -V(r))[:5]]
print('  top-5 all series? %s  top5: %s' % (all(any(s in u for s in series) for u in top5urls), [u.split('/')[-2] for u in top5urls]))
# key reels today
for tag, sc in (('12-31 11:04a question', 'DhnnLZOA5r7'), ('12-31 8:03p GRILL', 'Dhok1-4losJ'), ('12-31 10:25p THANKYOU', 'Dho1NOdAgrJ')):
    r = [x for x in drey_reels if sc in x['url']][0]
    print('  %s: %dv/%dc/%dl age %.1fh ratio %.2fx rank #%d of %d' % (
        tag, V(r), C(r), L(r), ageh(r['ts']), V(r) / dm, sorted(dv, reverse=True).index(V(r)) + 1, len(dv)))
# comment velocity comparison at ~7-9h: day5/day6 read 0c at ~7h (from prior-run records); today
print('  grill 591v at 6.2h vs day-5 545v at 7.1h, day-6 275v at 7.0h (prior-run records)')

# ---------- KEVIN: December IG reels/statics ----------
kev_reels = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and dec(r)]
for url in ('https://www.instagram.com/reel/DhoRf5DBylW/', 'https://www.instagram.com/reel/Dhoiroqyj_V/'):
    key, p = new_posts[url]
    kev_reels.append({'account': 'kevin_ig', 'date': '2026-12-31', 'ts': p['publishedAt'], 'url': url,
                      'views': p['views'], 'comments': p['comments'], 'likes': p['likes'],
                      'is_reel': 'True', 'theme': 'identity'})
seen = {}
for r in kev_reels:
    seen[r['url']] = r
kev_reels = sorted(seen.values(), key=lambda r: r['ts'])

kev_statics = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'False' and dec(r)
               and '/stories/' not in r['url'] and r['content'].strip()]
url_st = 'https://www.instagram.com/p/DhnZEbZDNX0/'
if url_st in new_posts:
    key, p = new_posts[url_st]
    kev_statics.append({'account': 'kevin_ig', 'date': '2026-12-31', 'ts': p['publishedAt'], 'url': url_st,
                        'views': p['views'], 'comments': p['comments'], 'likes': p['likes'],
                        'is_reel': 'False', 'theme': 'room'})
seen = {}
for r in kev_statics:
    seen[r['url']] = r
kev_statics = sorted(seen.values(), key=lambda r: r['ts'])

print()
print('=== KEVIN Dec IG reels (n=%d), fresh overlay ===' % len(kev_reels))
for r in kev_reels:
    print('  %s %5dv %2dc %2dl  age %5.1fh  %s | %s' % (
        r['date'], V(r), C(r), L(r), ageh(r['ts']), r['url'].split('/')[-2], r.get('theme')))
kv = [V(r) for r in kev_reels]
kl = [L(r) for r in kev_reels]
km = statistics.median(kv)
print('  median views: %s (n=%d)  median likes: %s' % (repr(km), len(kv), repr(statistics.median(kl))))
print('  reels with comments: %d of %d' % (sum(1 for r in kev_reels if C(r) > 0), len(kev_reels)))
# identity reels = his best?
ident = [(V(r), r['url'].split('/')[-2]) for r in kev_reels if r.get('theme') == 'identity']
print('  identity reels: %s' % sorted(ident, reverse=True))
print('  top-3 reels by views: %s' % [(V(r), r['url'].split('/')[-2], r.get('theme')) for r in sorted(kev_reels, key=lambda r: -V(r))[:3]])
sur = [r for r in kev_reels if 'DhoRf5DBylW' in r['url']][0]
art = [r for r in kev_reels if 'Dhoiroqyj_V' in r['url']][0]
print('  SURRENDER 5:14p: %dv/%dc/%dl age %.1fh ratio %.2fx rank #%d of %d  likes rank #%d (of %d, median %s)' % (
    V(sur), C(sur), L(sur), ageh(sur['ts']), V(sur) / km, sorted(kv, reverse=True).index(V(sur)) + 1, len(kv),
    sorted(kl, reverse=True).index(L(sur)) + 1, len(kl), repr(statistics.median(kl))))
print('  ARTIST 7:47p: %dv/%dc/%dl age %.1fh ratio %.2fx' % (V(art), C(art), L(art), ageh(art['ts']), V(art) / km))
cond = [r for r in kev_reels if 'DhlPNyWvYaK' in r['url']][0]
print('  conduct 12-30 (closed PASS): %dv/%dc/%dl' % (V(cond), C(cond), L(cond)))

print()
print('=== KEVIN Dec IG statics (n=%d, feed-only), fresh overlay ===' % len(kev_statics))
sv = [V(r) for r in kev_statics]
sm = statistics.median(sv)
for r in sorted(kev_statics, key=lambda r: -V(r))[:8]:
    print('  %s %6dv %2dc %2dl  age %5.1fh  %s | %s' % (
        r['date'], V(r), C(r), L(r), ageh(r['ts']), r['url'].split('/')[-2], r.get('theme')))
print('  statics median views: %s (n=%d)' % (repr(sm), len(sv)))
print('  statics with comments: %d of %d' % (sum(1 for r in kev_statics if C(r) > 0), len(kev_statics)))
recap = [r for r in kev_statics if 'DhnZEbZDNX0' in r['url']][0]
hh = [r for r in kev_statics if 'DhlhAP6CN78' in r['url']][0]
print('  1BB recap static 9a 12-31: %dv/%dc/%dl age %.1fh ratio %.2fx rank #%d of %d  (mark >1,540 AND >=2c, formal TODAY 9a ET)' % (
    V(recap), C(recap), L(recap), ageh(recap['ts']), V(recap) / sm, sorted(sv, reverse=True).index(V(recap)) + 1, len(sv)))
print('  happy-hour static: %dv/%dc/%dl age %.1fh (mark >1,611, formal TODAY 3:31p ET)' % (V(hh), C(hh), L(hh), ageh(hh['ts'])))
# comment counts of statics
sc_sorted = sorted([C(r) for r in kev_statics], reverse=True)
print('  statics comment counts sorted desc: %s' % sc_sorted[:8])

# ---------- lookalikes this run ----------
look = json.load(open(os.path.join(BASE, 'am_look_0101.json')))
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

b = look['bedroskeuilian']
bv = sorted([p['views'] for p in b], reverse=True)
bm = statistics.median([p['views'] for p in b])
org = [p for p in b if 'Dhi6PnfMDYJ' in p['url']][0]
guest = [p for p in b if 'DhltmB9NIDu' in p['url']][0]
print('BEDROS window median %s | origin-law FINAL: %dv/%dc age %.1fh ratio %.3fx rank #%d of %d | overnight delta vs 563387: %+d' % (
    repr(bm), org['views'], org['comments'], ageh(org['ts']), org['views'] / bm, bv.index(org['views']) + 1, len(bv), org['views'] - 563387))
print('BEDROS guest reel: %dv/%dc age %.1fh ratio-to-median %.4f%%' % (guest['views'], guest['comments'], ageh(guest['ts']), 100 * guest['views'] / bm))

m = look['davidmeltzer']
mdec = [p for p in m if str(p['ts'])[:4] == '2026']
mdv = [p['views'] for p in mdec]
mm = statistics.median(mdv)
print('MELTZER Dec reels n=%d median %s' % (len(mdec), repr(mm)))
for p in sorted(mdec, key=lambda p: str(p['ts'])):
    print('   %s %sv %sc' % (str(p['ts'])[:16], p['views'], p['comments']))
pair = [p for p in mdec if p['url'].endswith(('DhgojloR3LX/', 'DhfqvtqPZwN/'))]
for p in pair:
    print('   PAIR %s: %dv/%dc ratio %.1fx' % (str(p['ts'])[:16], p['views'], p['comments'], p['views'] / mm))
nye = [p for p in mdec if 'DhoW93ShSey' in p['url']][0]
print('   NYE 6p reel: %dv/%dc age %.1fh' % (nye['views'], nye['comments'], ageh(nye['ts'])))

g = look['gerardadams']
yr = [p for p in g if 'Dhls5N1Tusn' in p['url']][0]
gm = statistics.median([p['views'] for p in g])
print('GERARD year-review FINAL: %dv/%dc age %.1fh ratio %.3fx | overnight delta vs 88652: %+d' % (
    yr['views'], yr['comments'], ageh(yr['ts']), yr['views'] / gm, yr['views'] - 88652))
def _naive(ts):
    t = datetime.datetime.fromisoformat(str(ts))
    if t.tzinfo is not None:
        t = t.replace(tzinfo=None)
    return t

print('GERARD latest ts: %s (dark %.1fd)' % (str(max(str(p['ts']) for p in g))[:16], (NOW - _naive(max(str(p['ts']) for p in g))).total_seconds() / 86400))

liam_latest = max(str(p['ts']) for p in look['liamottley'])
rowan_dec = [p for p in look['rowancheung'] if str(p['ts'])[:7] == '2026-12']
rowan_latest = max(str(p['ts']) for p in rowan_dec)
print('LIAM latest %s (dark %.1fd) | ROWAN latest Dec %s (dark %.1fd)' % (
    str(liam_latest)[:16], (NOW - _naive(liam_latest)).total_seconds() / 86400,
    str(rowan_latest)[:16], (NOW - _naive(rowan_latest)).total_seconds() / 86400))

# transcripts on disk
import re
print()
print('=== TRANSCRIPTS am_tr_0101.json ===')
tr = json.load(open(os.path.join(BASE, 'am_tr_0101.json')))
for k, v in tr.items():
    titles = re.findall(r'"title": "([^"]{0,80})', v)
    durs = re.findall(r'"duration": ([0-9.]+)', v)
    print('%s: duration=%s title-head=%r' % (k, durs[:1], titles[:1][0][:80] if titles else '-'))
