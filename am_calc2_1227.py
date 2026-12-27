# AM 2026-12-27 calc part 2 — enumeration needed for the brief (no eyeballing)
import json, csv, statistics, glob, os
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
look = json.load(open(BASE / 'am_look_1227.json'))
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

print('=== MELTZER rows (this run) ===')
for r in look['davidmeltzer']['rows'][:6]:
    print('  %s %sv/%sc %s' % (r['date'][:16], r['views'], r['comments'], r['url'].rsplit('/', 2)[-2]))

print()
print('=== DREY reels ever with comments (enumerate, CSV+overlay) ===')
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
for r in sorted([r for r in drey_feed if r['is_reel_b'] and (val(r, 'comments') or 0) > 0], key=lambda r: val(r, 'views'), reverse=True):
    print('  %s %sv/%sc %s | %s' % (r['date'], val(r, 'views'), val(r, 'comments'), r['url'].rsplit('/', 2)[-2], (r['content'] or '')[:60]))

print()
print('=== DREY 12-26 reel row in CSV (full) ===')
for r in drey_feed:
    if r['url'] == 'https://www.instagram.com/reel/DhavVGvhzX0/':
        print('  date=%s ts=%s views=%s comments=%s theme=%s' % (r['date'], r['ts'], r['views'], r['comments'], r['theme']))

print()
print('=== KEVIN Dec statics leaders (captions from CSV) ===')
k_dec_stats = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story'] and not r['is_reel_b'] and r['date'] >= '2026-12-01']
for r in sorted(k_dec_stats, key=lambda r: val(r, 'views'), reverse=True)[:5]:
    print('  %s %sv/%sc %s | %s' % (r['date'], val(r, 'views'), val(r, 'comments'), r['url'].rsplit('/', 2)[-2], (r['content'] or '')[:70]))

print()
print('=== KEVIN 12-26 posts rows in CSV ===')
for r in rows:
    if r['account'] == 'kevin_ig' and r['date'] in ('2026-12-26',) and not ('/stories/' in (r['url'] or '')):
        print('  date=%s ts=%s views=%s comments=%s is_reel=%s theme=%s' % (r['date'], r['ts'], r['views'], r['comments'], r['is_reel'], r['theme']))

print()
print('=== DREY Dec reels: the 3 commented ones (context for register claim) ===')
d_dec = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
for r in sorted(d_dec, key=lambda r: val(r, 'views'), reverse=True)[:5]:
    print('  %s %sv/%sc %s | %s' % (r['date'], val(r, 'views'), val(r, 'comments'), r['url'].rsplit('/', 2)[-2], (r['content'] or '')[:60]))
