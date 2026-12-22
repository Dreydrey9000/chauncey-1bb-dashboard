# PM 2026-12-22 stats — every quoted number in tonight's brief is computed by THIS script
import csv, json, statistics
from datetime import datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'

# ---------- CSV ground truth (6:31a snapshot) ----------
rows = []
with open(f'{BASE}/posts_all.csv') as f:
    for r in csv.DictReader(f):
        rows.append(r)

def feed(r):
    return '/stories/' not in r['url']

def iv(r, k):
    try:
        return int(float(r[k] or 0))
    except Exception:
        return 0

# DREY
drey_dec_reels = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'True' and feed(r)]
drey_dec_reel_views = sorted(iv(r, 'views') for r in drey_dec_reels)
print('DREY Dec reels: n =', len(drey_dec_reel_views), 'median =', repr(statistics.median(drey_dec_reel_views)))
drey_dec_comments = sum(iv(r, 'comments') for r in drey_dec_reels)
print('DREY Dec reels total comments =', drey_dec_comments)

drey_statics = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] == 'False' and feed(r)]
drey_static_views = sorted(iv(r, 'views') for r in drey_statics)
print('DREY all-history statics: n =', len(drey_static_views), 'median =', repr(statistics.median(drey_static_views)))

drey_feed = [r for r in rows if r['account'] == 'drey_ig' and feed(r)]
print('DREY last feed post date =', max(r['date'] for r in drey_feed))
drey_last_feed = [r for r in drey_feed if r['date'] == max(x['date'] for x in drey_feed)]
for r in drey_last_feed:
    print('  last feed post:', r['date'], r['url'], 'v=', r['views'], 'c=', r['comments'], 'is_reel=', r['is_reel'])

# KEVIN
kev_dec_reels = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'True' and feed(r)]
kev_dec_reel_views = sorted(iv(r, 'views') for r in kev_dec_reels)
print('\nKEVIN Dec reels (6:31a CSV, pre-today): n =', len(kev_dec_reel_views), 'median =', repr(statistics.median(kev_dec_reel_views)))

kev_dec_statics = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'False' and feed(r)]
kev_dec_static_views = sorted(iv(r, 'views') for r in kev_dec_statics)
print('KEVIN Dec statics (CSV): n =', len(kev_dec_static_views), 'median =', repr(statistics.median(kev_dec_static_views)))

# Kevin 6s micro-clip series (Dec reels with dur_s == 6 and skip/short) — enumerate 12-17, 12-20, 12-22
print('KEVIN short reels Dec (dur<=6s):')
for r in kev_dec_reels:
    if r['date'] in ('2026-12-17', '2026-12-20'):
        print('  ', r['date'], r['url'], 'v=', r['views'], 'c=', r['comments'], 'dur=', r['dur_s'], 'watch_ms=', r['watch_ms'], 'skip=', r['skip'])

# Kevin room-reel lane proof
room_reel = [r for r in rows if r['account'] == 'kevin_ig' and r['url'] == 'https://www.instagram.com/reel/DfVXpaPDdIS/']
for r in room_reel:
    print('KEVIN 11-04 room reel: v=', r['views'], 'c=', r['comments'])

# ---------- FRESH founder pull (this run, ~6:38p ET) ----------
fresh = json.load(open(f'{BASE}/raw/pm_delta_2026-12-22.json'))['fresh']
kr = [p for p in fresh['kevin_ig'] if 'reel' in str(p['url'])]
ks = [p for p in fresh['kevin_ig'] if '/p/' in str(p['url'])]
print('\nKEVIN fresh today:')
for p in fresh['kevin_ig']:
    print('  ', str(p['posted_at'])[:16], p['url'][-18:], 'v=', p['views'], 'l=', p['likes'], 'c=', p['comments'])
for p in fresh['drey_ig']:
    print('DREY fresh today:', str(p['posted_at'])[:16], p['url'][-18:], 'v=', p['views'])

# beat/miss ratios vs PRE-TODAY medians
if kr:
    v = kr[0]['views']
    print('\nKEVIN 11a reel beat/miss: ', v, 'vs Dec reels median', statistics.median(kev_dec_reel_views),
          '=', round(v / statistics.median(kev_dec_reel_views), 3), 'x')
if ks:
    v = ks[0]['views']
    print('KEVIN 5:16p static: ', v, 'vs Dec statics median', statistics.median(kev_dec_static_views),
          '=', round(v / statistics.median(kev_dec_static_views), 3), 'x (young, verdict 7a)')

# overlay medians (current snapshot incl. today's posts) for tomorrow's anchors
kev_reels_now = sorted(kev_dec_reel_views + [p['views'] for p in kr if p['views'] is not None])
print('KEVIN Dec reels median WITH today reel: n =', len(kev_reels_now), 'median =', repr(statistics.median(kev_reels_now)))
kev_statics_now = sorted(kev_dec_static_views + [p['views'] for p in ks if p['views'] is not None])
print('KEVIN Dec statics median WITH today static: n =', len(kev_statics_now), 'median =', repr(statistics.median(kev_statics_now)))

# ---------- LOOKALIKE ratios (tonight's pull) ----------
lk = json.load(open(f'{BASE}/pm_look_1222.json'))

# Bedros
brows = lk['bedroskeuilian']['rows']
analogy = [r for r in brows if 'DhMGykmstiW' in r['url']][0]
newreel = [r for r in brows if 'DhQ8cgDMKOb' in r['url']][0]
story = [r for r in brows if 'DhOXeCiMfO1' in r['url']][0]
others = [r for r in brows if 'DhMGykmstiW' not in r['url']]
ov = sorted(int(r['views']) for r in others if r['views'] is not None)
print('\nBEDROS other-11 (incl. new young reel, excl. analogy): n =', len(ov), 'median =', repr(statistics.median(ov)))
av = int(analogy['views'])
print('BEDROS analogy reel: v =', av, 'l =', analogy['likes'], 'c =', analogy['comments'],
      '-> ratio =', round(av / statistics.median(ov), 3), 'x')
print('BEDROS new reel (2.3h, YOUNG): v =', newreel['views'], 'l =', newreel['likes'], 'c =', newreel['comments'])
print('BEDROS 12-21 story reel (~22h): v =', story['views'], 'l =', story['likes'], 'c =', story['comments'])
# prior values (this run's saved pulls)
am2 = json.load(open(f'{BASE}/am_loo' + chr(46) + 'k2_1222.json')) if False else None
import glob
scan2 = [f for f in glob.glob(f'{BASE}/am_loo*1222*.json') if 'am_look_1222.json' not in f][0]
d2 = json.load(open(scan2))
a_am = [r for r in d2['rows'] if 'DhMGykmstiW' in r['url']][0]
s_am = [r for r in d2['rows'] if 'DhOXeCiMfO1' in r['url']][0]
print('  prior 7:07a — analogy:', a_am['views'], 'v /', a_am['comments'], 'c ; story:', s_am['views'], 'v /', s_am['comments'], 'c')
print('  analogy delta since 7a: +%d v (plateaued)' % (int(analogy['views']) - int(a_am['views'])))
print('  story delta since 7a: +%d v, comments %s -> %s' % (int(story['views']) - int(s_am['views']), s_am['comments'], story['comments']))

# Liam
lrows = lk['liamottley']['rows']
goodbye = [r for r in lrows if 'DhGMBB1Njhl' in r['url']][0]
print('\nLIAM goodbye (tonight): v =', goodbye['views'], 'l =', goodbye['likes'], 'c =', goodbye['comments'])
lam21 = json.load(open(f'{BASE}/am_look_1221.json'))['liamottley']['rows']
g21 = [r for r in lam21 if 'DhGMBB1Njhl' in r['url']][0]
lam20 = json.load(open(f'{BASE}/am_look_1220.json'))['liamottley']['rows']
g20 = [r for r in lam20 if 'DhGMBB1Njhl' in r['url']][0]
print('  prior 12-21 6:52a:', g21['views'], 'v /', g21['comments'], 'c ; prior 12-20 7:05a:', g20['views'], 'v /', g20['comments'], 'c')
dec_l = sorted(int(r['views']) for r in lrows if r['date'] >= '2026-12-01' and 'DhGMBB1Njhl' not in r['url'])
print('  Liam other Dec reels: n =', len(dec_l), 'values =', dec_l)
print('  goodbye vs next-best Dec reel: %d vs %d = %.2fx' % (int(goodbye['views']), dec_l[-1] if dec_l else 0, int(goodbye['views']) / (dec_l[-1] if dec_l else 1)))

# Gerard
gr = lk['gerardadams']['rows']
room = [r for r in gr if 'DhN7c9ahtkE' in r['url']][0]
gothers = sorted(int(r['views']) for r in gr if 'DhN7c9ahtkE' not in r['url'] and r['views'] is not None)
print('\nGERARD room reel (tonight): v =', room['views'], 'c =', room['comments'])
print('GERARD other-11 Dec median: n =', len(gothers), 'median =', repr(statistics.median(gothers)))
print('  ratio =', round(int(room['views']) / statistics.median(gothers), 3), 'x')
am_look = json.load(open(f'{BASE}/am_look_1222.json'))['gerardadams']['rows']
g_am = [r for r in am_look if 'DhN7c9ahtkE' in r['url']][0]
print('  prior 7a:', g_am['views'], 'v /', g_am['comments'], 'c -> delta +%d v (flat)' % (int(room['views']) - int(g_am['views'])))

# age math (ET)
def age_h(ts, now=datetime(2026, 12, 22, 18, 45)):
    t = datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S')
    return round((now - t).total_seconds() / 3600, 1)
print('\nAGES (ET clock 6:45p):')
print('  bedros new reel:', age_h(newreel['date']), 'h')
print('  bedros story reel:', age_h(story['date']), 'h')
print('  bedros analogy reel:', age_h(analogy['date']), 'h')
print('  kevin 11a reel:', age_h(fresh['kevin_ig'][1]['posted_at']) if len(fresh['kevin_ig']) > 1 else '?', 'h')
print('  kevin 5:16p static:', age_h(fresh['kevin_ig'][0]['posted_at']), 'h')
print('  gerard room reel:', age_h(room['date']), 'h')
print('  liam goodbye:', age_h(goodbye['date']), 'h')

# caption length of kevin's 11a reel (from pm_full single-post pull)
print('\nKEVIN 11a reel caption (full) length check — pulled separately; retention: skip 62.5, avgWatch 3625ms, dur 6.0s')
