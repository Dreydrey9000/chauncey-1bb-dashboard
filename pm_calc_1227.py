# PM 2026-12-27 calc — every number quoted in the brief, computed from THIS run's pulls
# Sources: pm_look_1227.json (5 profiles ~6:05p ET), raw/pm_zern_1227.json (Zernio ~6:05p ET),
#          posts_all.csv (12-27 6:31a snapshot), am_look_1227.json + AM overlay values (for deltas)
import json, csv, statistics, glob, os
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime(2026, 12, 27, 23, 10, 0, tzinfo=timezone.utc)  # run clock ~6:10p ET

look = json.load(open(BASE / 'pm_look_1227.json'))
look_am = json.load(open(BASE / 'am_look_1227.json'))
zern = json.load(open(BASE / 'raw' / 'pm_zern_1227.json'))['accounts']

rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

overlay = {}
for acct, d in zern.items():
    for p in d['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay[p['url']] = p

def val(r, field):
    u = r['url']
    if u in overlay and overlay[u].get(field) is not None:
        return overlay[u][field]
    return r['views_n'] if field == 'views' else r['comments_n']

def ageh(iso):
    dt = datetime.fromisoformat(str(iso).replace('Z', '+00:00'))
    return (now_utc - dt).total_seconds() / 3600

print('================ FOUNDER (OFFICIAL_API: CSV 6:31a + Zernio ~6:05p overlay) ================')

# ---- DREY ----
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
d_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
NEW_D = 'https://www.instagram.com/reel/DhdUKjsBYHL/'   # today 11:05a ET — NOT in 6:31a CSV
CONV_D = 'https://www.instagram.com/reel/DhavVGvhzX0/'  # 12-26 confession

# build the Dec reels view list with fresh overlay + today's new reel appended
dv = [val(r, 'views') for r in d_dec_reels] + [overlay[NEW_D]['views']]
dc = [val(r, 'comments') for r in d_dec_reels] + [overlay[NEW_D]['comments']]
d_med = statistics.median(dv)
print('DREY Dec reels (incl today): n=%d median=%s' % (len(dv), repr(d_med)))
nd = overlay[NEW_D]
print('DREY NEW 12-27 reel: %sv/%sc likes=%s age=%.1fh = %.2fx median rank=%d of %d' % (
    nd['views'], nd['comments'], nd['likes'], ageh(nd['publishedAt']), nd['views']/d_med,
    sorted(dv, reverse=True).index(nd['views'])+1, len(dv)))
print('  caption: %r' % nd['content'][:400])
cd = overlay[CONV_D]
print('DREY 12-26 confession: %sv/%sc (AM was 751v/2c) age=%.1fh' % (cd['views'], cd['comments'], ageh(cd['publishedAt'])))
# reels ever with comments
d_reels_all = [r for r in drey_feed if r['is_reel_b']]
d_commented = [r for r in d_reels_all if (val(r, 'comments') or 0) > 0]
print('DREY reels ever with comments: n=%d' % len(d_commented))
# stories today
d_stories = [p for p in zern['drey_ig']['posts'] if '/stories/' in p['url'] and p['publishedAt'].startswith('2026-12-27')]
print('DREY stories 12-27: %s' % [(p['publishedAt'][11:16], p['views'], p['comments']) for p in d_stories])

print()
# ---- KEVIN ----
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
k_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
k_dec_stats = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in k_dec_reels]
ksv = [val(r, 'views') for r in k_dec_stats]
k_med_r, k_med_s = statistics.median(kv), statistics.median(ksv)
print('KEVIN Dec reels: n=%d median=%s | Dec statics: n=%d median=%s' % (len(kv), repr(k_med_r), len(ksv), repr(k_med_s)))
TESLA = 'https://www.instagram.com/reel/DhayhUWSv2E/'
XMAS_S = 'https://www.instagram.com/p/DhbG1t5EWtJ/'
o = overlay[TESLA]
print('KEVIN Tesla reel: %sv/%sc (AM 566v/1c) age=%.1fh = %.2fx reels median' % (o['views'], o['comments'], ageh(o['publishedAt']), o['views']/k_med_r))
o = overlay[XMAS_S]
print('KEVIN Christmas static: %sv/%sc likes=%s (AM 2,624v/1c/63l) age=%.1fh = %.2fx statics median rank=%d of %d' % (
    o['views'], o['comments'], o['likes'], ageh(o['publishedAt']), o['views']/k_med_s,
    sorted(ksv, reverse=True).index(o['views'])+1, len(ksv)))
print('  Dec statics leaders:', [(r['url'].rsplit('/', 2)[-2], val(r, 'views')) for r in sorted(k_dec_stats, key=lambda r: val(r, 'views'), reverse=True)[:4]])
k_stories = [p for p in zern['kevin_ig']['posts'] if '/stories/' in p['url'] and p['publishedAt'].startswith('2026-12-27')]
print('KEVIN stories 12-27: %s' % (k_stories or 'none'))
print('KEVIN feed posts 12-27: %s' % [p['url'] for p in zern['kevin_ig']['posts'] if '/stories/' not in p['url'] and p['publishedAt'].startswith('2026-12-27')])

print()
print('================ LOOKALIKES (PUBLIC_PROXY, this run ~6:05p ET; prev = AM 7:07a pull) ================')
for user in ('bedroskeuilian', 'gerardadams', 'liamottley', 'rowancheung', 'davidmeltzer'):
    r_now = look[user]['rows']
    r_am = {r['url']: r for r in look_am[user]['rows']}
    med = statistics.median([r['views'] for r in r_now])
    print('%s: n=%d median=%s' % (user, len(r_now), repr(med)))
    for r in r_now[:4]:
        pv, pc = (r_am.get(r['url'], {}).get('views'), r_am.get(r['url'], {}).get('comments'))
        dv_ = r['views'] - pv if pv is not None else None
        print('  %s %sv/%sc (AM: %sv/%sc, +%sv) age=%.1fh' % (r['date'][:16], r['views'], r['comments'], pv, pc, dv_, ageh(r['date'])))
