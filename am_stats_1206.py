#!/usr/bin/env python3
"""AM 2026-12-06 inspire-brief stats. Every number quoted in today's brief is computed
here against THIS run's pulls: posts_all.csv (6:31a snapshot) + fresh Zernio overlay
(raw/pm_delta_2026-12-06.json) + this run's TokScript lookalike pulls (values below).
Medians printed with repr() — no int() truncation."""
import csv, json, os, statistics, datetime

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------- fresh overlay ----------
fresh = {}
try:
    d = json.load(open(os.path.join(BASE, 'raw/pm_delta_2026-12-06.json')))
    for acct, posts in d['fresh'].items():
        if isinstance(posts, list):
            for p in posts:
                if p.get('url') and p.get('views') is not None:
                    fresh[p['url']] = int(p['views'])
    print('fresh overlay posts:', len(fresh))
    print('fetched_at:', d.get('fetched_at'))
except Exception as e:
    print('NO FRESH OVERLAY:', repr(e))

def v(row):
    """views with fresh overlay applied"""
    try:
        base = int(float(row['views'] or 0))
    except Exception:
        base = 0
    return fresh.get(row['url'], base)

# ---------- load feed rows ----------
rows = []
with open(os.path.join(BASE, 'posts_all.csv')) as f:
    for r in csv.DictReader(f):
        r['_views'] = v(r)
        rows.append(r)

def is_feed(r):
    return '/stories/' not in (r.get('url') or '')

def since(r, d='2026-11-01'):
    return (r.get('date') or '') >= d

# ---------- DREY ----------
dre = [r for r in rows if r['account'] == 'drey_ig']
dre_feed = [r for r in dre if is_feed(r)]
dre_reels = [r for r in dre_feed if r['is_reel'] == 'True' and since(r)]
dre_statics = [r for r in dre_feed if r['is_reel'] == 'False' and since(r)]
dre_rv = [r['_views'] for r in dre_reels]
dre_sv = [r['_views'] for r in dre_statics]
print('\n=== DREY (since 11-01, feed only) ===')
print('reels n=%d median=%r' % (len(dre_rv), statistics.median(dre_rv)))
print('statics n=%d median=%r' % (len(dre_sv), statistics.median(dre_sv)))

# 11a slot series (16:00-16:10 UTC = 11a ET) since 12-01
slot11 = [(r['date'], r['_views'], r['url'].split('/')[-2], r['theme'])
          for r in dre_reels if '16:0' in (r['ts'] or '')[11:16] and (r['date'] or '') >= '2026-12-01']
print('11a-slot reels since 12-01:')
for s in slot11:
    print('   ', s)
s11v = [x[1] for x in slot11]
if s11v:
    print('11a median=%r n=%d' % (statistics.median(s11v), len(s11v)))

# noon slot (17:00-18:10 UTC) since 11-01
noon = [(r['date'], r['_views'], r['url'].split('/')[-2])
        for r in dre_reels if (r['ts'] or '')[11:13] in ('17',) and since(r)]
noonv = [x[1] for x in noon]
print('noon-slot reels since 11-01: n=%d median=%r' % (len(noonv), statistics.median(noonv) if noonv else None))

# 0-comment feed streak
dre_feed_sorted = sorted(dre_feed, key=lambda r: r['ts'] or '')
streak = 0
for r in reversed(dre_feed_sorted):
    try:
        c = int(float(r['comments'] or 0))
    except Exception:
        c = 0
    if c == 0:
        streak += 1
    else:
        break
print('0-comment feed streak (most recent, fresh overlay):', streak)

# comment-getting reels ever (is_reel True, any date)
cg = [(r['_views'], int(float(r['comments'] or 0)), (r['date'] or ''), r['theme'])
      for r in dre if r['is_reel'] == 'True' and is_feed(r) and int(float(r['comments'] or 0)) > 0]
print('comment-getting reels ever:', sorted(cg, reverse=True))

# ---------- KEVIN ----------
kev = [r for r in rows if r['account'] == 'kevin_ig']
kev_feed = [r for r in kev if is_feed(r)]
kev_reels = [r for r in kev_feed if r['is_reel'] == 'True' and since(r)]
kev_statics = [r for r in kev_feed if r['is_reel'] == 'False' and since(r)]
kev_rv = [r['_views'] for r in kev_reels]
kev_sv = [r['_views'] for r in kev_statics]
print('\n=== KEVIN (since 11-01, feed only) ===')
print('reels n=%d median=%r' % (len(kev_rv), statistics.median(kev_rv)))
print('statics n=%d median=%r' % (len(kev_sv), statistics.median(kev_sv)))

# yesterday's two statics, fresh
for sc in ('Dgij3ZiPLRL', 'DglDs0bmFog'):
    for r in kev_feed:
        if sc in (r['url'] or ''):
            print('static %s %s: views=%d (CSV %s) likes=%s comments=%s theme=%s' %
                  (sc, r['date'], r['_views'], r['views'], r['likes'], r['comments'], r['theme']))

# monologue reel run: last 6 kevin reels with dates+views+comments
print('kevin last 6 reels (fresh):')
for r in sorted(kev_reels, key=lambda r: r['ts'] or '')[-6:]:
    print('   %s %s v=%d c=%s theme=%s' % (r['date'], (r['ts'] or '')[11:16], r['_views'], r['comments'], r['theme']))

# room reel 11-04 and 11-24 reference points
for r in kev_feed:
    if r['url'] and ('DggCGe' in r['url'] or r['date'] in ('2026-11-04', '2026-11-24')) and r['is_reel'] == 'True':
        print('ref %s v=%d c=%s theme=%s' % (r['date'], r['_views'], r['comments'], r['theme']))

# ---------- LOOKALIKES (this run's TokScript pull values) ----------
print('\n=== LOOKALIKES (this run) ===')
rowan = [23319, 42673, 38859, 21905, 45953, 35084, 30886, 49435, 81553]  # last 9, incl fresh map demo
print('rowan last-9 median=%r ; map demo rank of 9 = %d ; robot delta +1,440 (+%.1f%%)' % (
    statistics.median(rowan), sorted(rowan, reverse=True).index(23319) + 1, 1440 / 41233 * 100))
print('rowan map demo: 21,689 (7a 12-05) -> 23,319 now = +1,630 (+%.1f%%)' % (1630 / 21689 * 100))

gerard = [164965, 92060, 129340, 126762, 143971, 153442, 135757, 128770, 128472, 2191]  # last 10
print('gerard Dgkdi2IRxIB rank of last 10 = %d ; comments 111 -> 129 overnight' % (
    sorted(gerard, reverse=True).index(164965) + 1))
print('gerard comment rate today: %.3f%% (129/164,965)' % (129 / 164965 * 100))

bedros = [292384, 7983, 544641, 184329, 219782, 176310, 258137, 236525, 188788, 228258, 461980, 183851]  # last 12
print('bedros flip-the-switch: 191,990 (6p 12-05) -> 292,384 now = +100,394 (+%.1f%%)' % (100394 / 191990 * 100))
print('bedros rank of last 12 = %d ; >=176k: %d of %d' % (
    sorted(bedros, reverse=True).index(292384) + 1,
    sum(1 for x in bedros if x >= 176000), len(bedros)))

melt = [2592, 2527, 1457, 2844, 3070, 3834, 2586, 1731, 11744, 5483]  # last 10
print('meltzer overnight pen reel 2,592 at ~7h; rank of last 10 = %d' % (sorted(melt, reverse=True).index(2592) + 1))
print('liam 12-04 client-voice: 8,130 (6p 12-05) -> 8,247 now = +117 (+%.1f%%)' % (117 / 8130 * 100))

# ---------- ratios for the brief ----------
print('\n=== QUOTE RATIOS ===')
print('drey 11a yesterday (216) / reels median 140 = %.2fx' % (216 / 140))
print('drey noon median / 11a median: %r / %r' % (statistics.median(noonv) if noonv else None,
      statistics.median(s11v) if s11v else None))
print('kevin 11-04 room reel comment rate: 53/4,812 = %.2f%% vs gerard %.3f%% = %.1fx' % (
    53 / 4812 * 100, 129 / 164965 * 100, (53 / 4812) / (129 / 164965)))
print('kevin statics/reels median ratio: %r / %r = %.2fx' % (
    statistics.median(kev_sv), statistics.median(kev_rv), statistics.median(kev_sv) / statistics.median(kev_rv)))
print('kevin 11-24 room reel 7,933 / reels median %r = %.2fx' % (
    statistics.median(kev_rv), 7933 / statistics.median(kev_rv)))
print('kevin AZ static 2,495 / statics median %r = %.2fx' % (
    statistics.median(kev_sv), 2495 / statistics.median(kev_sv)))
print('kevin circle static 2,411 / statics median = %.2fx' % (2411 / statistics.median(kev_sv)))
