#!/usr/bin/env python3
"""AM 2026-12-23 inspire brief calc — EVERY quoted number computed here against THIS run's pulls.
Sources: posts_all.csv (6:31a snapshot) + am_zernio_1223.json fresh overlay + am_look_1223.json + pm_look_1222.json."""
import csv, json, statistics, datetime, re

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/'

rows = list(csv.DictReader(open(BASE + 'posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] not in ('', None) else 0
    r['comments'] = int(r['comments']) if r['comments'] not in ('', None) else 0
    r['likes'] = int(r['likes']) if r['likes'] not in ('', None) else 0
    r['is_reel'] = r['is_reel'] == 'True'

# fresh overlay from this run's Zernio pull
fresh = json.load(open(BASE + 'am_zernio_1223.json'))
overlay = {}
for acct, res in fresh.items():
    for p in (res.get('rows') or []):
        if p.get('url') and p.get('views') is not None:
            overlay[p['url']] = p
for r in rows:
    if r['url'] in overlay:
        o = overlay[r['url']]
        r['views'] = o['views']
        r['likes'] = o['likes'] if o['likes'] is not None else r['likes']
        r['comments'] = o['comments'] if o['comments'] is not None else r['comments']

def feed(rs):
    return [r for r in rs if '/stories/' not in r['url'] and r['content']]

def dec(rs, acct):
    return feed([r for r in rs if r['account'] == acct and r['date'] >= '2026-12-01'])

# ---------- DREY ----------
drey_dec = dec(rows, 'drey_ig')
drey_dec_reels = [r for r in drey_dec if r['is_reel']]
drey_dec_statics = [r for r in drey_dec if not r['is_reel']]
drey_dec_reel_med = statistics.median([r['views'] for r in drey_dec_reels])
drey_dec_reel_comments = sum(r['comments'] for r in drey_dec_reels)
drey_all_statics = feed([r for r in rows if r['account'] == 'drey_ig' and not r['is_reel']])
drey_statics_med = statistics.median([r['views'] for r in drey_all_statics])

# dark days: last drey_ig feed post
drey_feed_all = feed([r for r in rows if r['account'] == 'drey_ig'])
drey_feed_all.sort(key=lambda r: r['ts'])
last_feed = drey_feed_all[-1]
today = datetime.date(2026, 12, 23)
last_date = datetime.date.fromisoformat(last_feed['date'])
dark_days = (today - last_date).days

print('=== DREY ===')
print(f"last feed post: {last_feed['date']} {last_feed['url']} v={last_feed['views']} c={last_feed['comments']} is_reel={last_feed['is_reel']}")
print(f"days since last feed post (incl today): {dark_days}")
print(f"Dec reels median: {repr(drey_dec_reel_med)} n={len(drey_dec_reels)} | comments total: {drey_dec_reel_comments}")
print(f"all-history statics median: {repr(drey_statics_med)} n={len(drey_all_statics)}")
top = sorted(drey_dec_reels, key=lambda r: r['views'], reverse=True)[:5]
print('top Dec reels:')
for r in top:
    print(f"  {r['date']} {r['url']} v={r['views']} c={r['comments']} theme={r['theme']}")

# ---------- KEVIN ----------
kev_dec = dec(rows, 'kevin_ig')
kev_dec_reels = [r for r in kev_dec if r['is_reel']]
kev_dec_statics = [r for r in kev_dec if not r['is_reel']]
kev_reel_med = statistics.median([r['views'] for r in kev_dec_reels])
kev_statics_med = statistics.median([r['views'] for r in kev_dec_statics])
print()
print('=== KEVIN ===')
print(f"Dec reels median: {repr(kev_reel_med)} n={len(kev_dec_reels)}")
print(f"Dec statics median: {repr(kev_statics_med)} n={len(kev_dec_statics)}")
print('Dec reels (fresh overlay):')
for r in sorted(kev_dec_reels, key=lambda r: r['ts']):
    print(f"  {r['date']} {r['ts'][11:16]} {r['url']} v={r['views']} l={r['likes']} c={r['comments']} dur={r['dur_s']} theme={r['theme']}")
print('Dec statics (fresh overlay):')
for r in sorted(kev_dec_statics, key=lambda r: r['ts']):
    print(f"  {r['date']} {r['ts'][11:16]} {r['url']} v={r['views']} l={r['likes']} c={r['comments']} theme={r['theme']} | {r['content'][:60]!r}")
# text vs people statics Dec
print('Kevin Dec statics sorted by views:')
for r in sorted(kev_dec_statics, key=lambda r: r['views'], reverse=True):
    print(f"  v={r['views']} c={r['comments']} {r['date']} {r['content'][:55]!r}")
# 11-04 room reel
room = [r for r in rows if r['account'] == 'kevin_ig' and r['url'] == 'https://www.instagram.com/reel/DfVXpaPDdIS/']
for r in room:
    print(f"11-04 room reel: v={r['views']} c={r['comments']} theme={r['theme']}")
# 6s clip verdict
clip = [r for r in rows if r['url'] == 'https://www.instagram.com/reel/DhQbpPPJP18/']
for r in clip:
    ratio = r['views'] / kev_reel_med
    print(f"12-22 6s clip: v={r['views']} c={r['comments']} = {ratio:.2f}x Dec reels median {kev_reel_med}")

# ---------- LOOKALIKES ----------
look = json.load(open(BASE + 'am_look_1223.json'))
look_pm = json.load(open(BASE + 'pm_look_1222.json'))

def dec_rows(user):
    rs = look[user]['rows']
    return [r for r in rs if r['date'] >= '2026-12-01']

print()
print('=== LOOKALIKES (this run) ===')
bed = dec_rows('bedroskeuilian')
for r in bed:
    print(f"  {r['date'][:19]} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")

def other11(rs, url):
    vals = [r['views'] for r in rs if r['url'] != url]
    return statistics.median(vals), len(vals)

bed_new = [r for r in bed if r['url'] == 'https://www.instagram.com/reel/DhRWeJAO4Ie/'][0]
bed_conv = [r for r in bed if r['url'] == 'https://www.instagram.com/reel/DhQ8cgDMKOb/'][0]
bed_analogy = [r for r in bed if r['url'] == 'https://www.instagram.com/reel/DhMGykmstiW/'][0]
bed_story = [r for r in bed if r['url'] == 'https://www.instagram.com/reel/DhOXeCiMfO1/'][0]

m_new, n_new = other11(bed, bed_new['url'])
m_conv, n_conv = other11(bed, bed_conv['url'])
print(f"Bedros NEW 12-23 reel: v={bed_new['views']} c={bed_new['comments']} | other-11 median={m_new} n={n_new} | ratio={bed_new['views']/m_new:.3f}")
print(f"Bedros 12-22 conviction reel: v={bed_conv['views']} l={bed_conv['likes']} c={bed_conv['comments']} | other-11 median={m_conv} n={n_conv} | ratio={bed_conv['views']/m_conv:.3f}")

# cross-run deltas vs last night's 6:40p pull
pm_bed = {r['url']: r for r in look_pm['bedroskeuilian']['rows']}
for label, r in [('conv 12-22', bed_conv), ('story 12-21', bed_story), ('analogy 12-20', bed_analogy)]:
    p = pm_bed.get(r['url'])
    if p:
        print(f"  {label}: {p['views']} -> {r['views']} (delta {r['views']-p['views']}), c {p['comments']} -> {r['comments']}")

# age of new + conv reels (UTC ts -> ET now 7:10a = 12:10 UTC)
now = datetime.datetime(2026, 12, 23, 12, 10)
for label, r in [('new 12-23', bed_new), ('conv 12-22', bed_conv)]:
    ts = datetime.datetime.fromisoformat(r['date'][:19])
    print(f"  {label} age: {(now-ts).total_seconds()/3600:.1f}h")

# conv reel: prior values from last night for the 7.3x claim
prior_conv = pm_bed.get(bed_conv['url'])
if prior_conv:
    print(f"  conv overnight multiple: {bed_conv['views']/prior_conv['views']:.2f}x ({prior_conv['views']} -> {bed_conv['views']})")

# Liam
liam = dec_rows('liamottley')
liam_good = [r for r in liam if r['url'] == 'https://www.instagram.com/reel/DhGMBB1Njhl/'][0]
liam_other = [r['views'] for r in liam if r['url'] != liam_good['url']]
liam_med = statistics.median(liam_other)
pm_liam = {r['url']: r for r in look_pm['liamottley']['rows']}
pl = pm_liam.get(liam_good['url'])
print(f"Liam goodbye: v={liam_good['views']} c={liam_good['comments']} | other Dec reel ratio={liam_good['views']/liam_med:.2f}x (other={liam_other})")
if pl:
    print(f"  overnight: {pl['views']} -> {liam_good['views']} (delta {liam_good['views']-pl['views']}), c {pl['comments']} -> {liam_good['comments']}")

# Gerard
ger = dec_rows('gerardadams')
ger_room = [r for r in ger if r['url'] == 'https://www.instagram.com/reel/DhN7c9ahtkE/'][0]
m_ger, n_ger = other11(ger, ger_room['url'])
pm_ger = {r['url']: r for r in look_pm['gerardadams']['rows']}
pg = pm_ger.get(ger_room['url'])
print(f"Gerard room reel: v={ger_room['views']} c={ger_room['comments']} | other-11 median={m_ger} n={n_ger} | ratio={ger_room['views']/m_ger:.3f}")
if pg:
    print(f"  overnight: {pg['views']} -> {ger_room['views']} (delta {ger_room['views']-pg['views']}), c {pg['comments']} -> {ger_room['comments']}")
