# AM 2026-12-27 calc part 3 — remaining quoted numbers
import json, csv, statistics, glob, os
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
zern = json.load(open(sorted(glob.glob(str(BASE / 'raw' / '*.json')), key=os.path.getmtime, reverse=True)[0]))['accounts']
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

kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
k_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
commented = [r for r in k_dec_reels if (val(r, 'comments') or 0) > 0]
print('KEVIN Dec reels: n=%d | drew comments: %d | total comments: %d' % (len(k_dec_reels), len(commented), sum(val(r, 'comments') or 0 for r in k_dec_reels)))
print('  commented reels:', [(r['date'], val(r, 'views'), val(r, 'comments'), r['url'].rsplit('/', 2)[-2]) for r in commented])
print('  top 6 Dec reels by views:')
for r in sorted(k_dec_reels, key=lambda r: val(r, 'views'), reverse=True)[:6]:
    print('    %s %sv/%sc %s' % (r['date'], val(r, 'views'), val(r, 'comments'), r['url'].rsplit('/', 2)[-2]))

drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
d_statics = [r for r in drey_feed if not r['is_reel_b']]
sv = [r['views_n'] for r in d_statics if r['views_n'] is not None]
print('DREY statics all-history: n=%d median=%s values=%s' % (len(sv), repr(statistics.median(sv)), sorted(sv, reverse=True)))

# Drey Dec reels total comments with the new reel
d_dec = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
print('DREY Dec reels: n=%d total_comments=%d (12-26 reel contributes 2)' % (
    len(d_dec), sum(val(r, 'comments') or 0 for r in d_dec)))
# how many Dec reels beat the old pre-12-26 top view (260)
print('  Dec reels views sorted desc:', sorted([val(r, 'views') for r in d_dec], reverse=True)[:6])

# Kevin statics Dec: total likes leaders incl 12-26 (63 likes)
k_dec_stats = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
print('KEVIN Dec statics: n=%d | 12-26 Christmas static likes=63 (from Zernio)' % len(k_dec_stats))
# Kevin's 12-26 static in CSV shows 2,562 at 6:31a vs 2,624 at 7:05a -> still accruing
o = overlay.get('https://www.instagram.com/p/DhbG1t5EWtJ/', {})
print('KEVIN 12-26 static: CSV 6:31a=%s -> Zernio 7:05a=%s (+%d in 34min)' % (
    [r['views_n'] for r in k_dec_stats if r['url'] == 'https://www.instagram.com/p/DhbG1t5EWtJ/'][0],
    o.get('views'), o.get('views') - [r['views_n'] for r in k_dec_stats if r['url'] == 'https://www.instagram.com/p/DhbG1t5EWtJ/'][0]))
