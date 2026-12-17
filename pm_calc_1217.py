#!/usr/bin/env python3
"""PM 2026-12-17: evening delta stats. Every number quoted in the PM brief must
be computed here. Sources: posts_all.csv (6:30a refresh) + raw/pm_delta_2026-12-17.json
(fresh 6p Zernio pull) + raw/lk_pm_20261217.json (evening TokScript pull).
Feed-only (exclude /stories/) for founder medians. No int() truncation on medians."""
import json, csv, statistics, datetime, re

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(f'{D}/posts_all.csv', newline='')))
fresh = json.load(open(f'{D}/raw/pm_delta_2026-12-17.json'))

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

overlay = {}
for who in ('drey', 'kevin'):
    for p in (fresh.get(who, {}) or {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/reel/' in u or '/p/' in u:
            overlay[u] = an

def val(r, k):
    if r['url'] in overlay:
        v = num(overlay[r['url']].get(k))
        if v is not None:
            return v
    return num(r.get(k))

def feed(acc, pred=lambda r: True):
    return [r for r in rows if r['account'] == acc and '/stories/' not in r['url'] and pred(r)]

now = datetime.datetime.now(datetime.timezone.utc)
print('NOW(UTC):', now.isoformat())

# ---- what shipped today (feed) ----
print('\n=== TODAY 12-17 FEED POSTS (founders) ===')
for acc in ('drey_ig', 'kevin_ig'):
    tod = feed(acc, lambda r: r['date'] == '2026-12-17')
    if not tod:
        print(f'{acc}: NONE — no feed post today')
    for r in tod:
        print(f"{acc}: {r['ts']} {'reel' if '/reel/' in r['url'] else 'static'} v={val(r,'views')} c={val(r,'comments')} l={val(r,'likes')} theme={r['theme']} | {r['url']}")

# ---- DREY medians + today calls ----
print('\n=== DREY ===')
dre_dec_reels = feed('drey_ig', lambda r: r['date'] >= '2026-12-01' and '/reel/' in r['url'])
drv = [val(r, 'views') for r in dre_dec_reels if val(r, 'views') is not None]
print(f'Dec reels: n={len(drv)} median={statistics.median(drv)!r}')
dre_dec_stats = feed('drey_ig', lambda r: r['date'] >= '2026-12-01' and '/p/' in r['url'])
dsv = [val(r, 'views') for r in dre_dec_stats if val(r, 'views') is not None]
print(f'Dec statics: n={len(dsv)} median={statistics.median(dsv) if dsv else "none this month"}')
# last statics for the fallback lane quote
dre_stats_any = feed('drey_ig', lambda r: '/p/' in r['url'])
dre_sv_any = [val(r, 'views') for r in dre_stats_any if val(r, 'views') is not None]
recent_stat = dre_stats_any[-1] if dre_stats_any else None
if recent_stat:
    print(f"last static ever: {recent_stat['date']} v={val(recent_stat,'views')} c={val(recent_stat,'comments')} | {str(recent_stat['content'])[:50].replace(chr(10),' ')}")
print(f'all-history statics: n={len(dre_sv_any)} median={statistics.median(dre_sv_any)!r}' if dre_sv_any else 'no statics ever')
dre_dec_feed_c = [val(r, 'comments') or 0 for r in dre_dec_reels + dre_dec_stats]
print(f'Dec reels+statics comments total: {int(sum(dre_dec_feed_c))} | posts with >=1 comment: {sum(1 for c in dre_dec_feed_c if c)}')
# reel #17 final verdict
for r in rows:
    if r['url'] == 'https://www.instagram.com/reel/Dg-aMwGitMF/':
        v17, c17 = val(r, 'views'), val(r, 'comments')
        print(f"reel#17 (12-15 16:01 UTC): v={v17} c={c17} | ratio vs Dec reels median {statistics.median(drv)!r}: {v17/statistics.median(drv):.2f}x")
# drey slot history: what time did his Dec reels ship (UTC hour)?
print('Drey Dec reel ship hours (UTC):', sorted(r['ts'][11:13] for r in dre_dec_reels))

# ---- KEVIN medians + today calls ----
print('\n=== KEVIN ===')
kev_dec_reels = feed('kevin_ig', lambda r: r['date'] >= '2026-12-01' and '/reel/' in r['url'])
krv = [val(r, 'views') for r in kev_dec_reels if val(r, 'views') is not None]
print(f'Dec reels: n={len(krv)} median={statistics.median(krv)!r}')
kev_dec_stats = feed('kevin_ig', lambda r: r['date'] >= '2026-12-01' and '/p/' in r['url'])
ksv = [val(r, 'views') for r in kev_dec_stats if val(r, 'views') is not None]
print(f'Dec statics: n={len(ksv)} median={statistics.median(ksv)!r}')

# midnight reel verdict (48h was ~5:16 UTC 12-19; check age)
midnight = next(r for r in rows if r['url'] == 'https://www.instagram.com/reel/DhCZ9kMydLe/')
mv = val(midnight, 'views'); mc = val(midnight, 'comments')
age_h = (now - datetime.datetime(2026, 12, 17, 5, 16, 18, tzinfo=datetime.timezone.utc)).total_seconds() / 3600
print(f'midnight 6s reel: v={mv} c={mc} l={val(midnight,"likes")} at age {age_h:.1f}h | ratio vs Dec reels median {statistics.median(krv)!r}: {mv/statistics.median(krv):.2f}x')
print(f'  watch_ms={val(midnight,"watch_ms")} skip={val(midnight,"skip")} dur_s={val(midnight,"dur_s")}')

# 12-16 statics compounding
for label, url in [('family', 'https://www.instagram.com/p/DhBGZCdxoX-/'),
                   ('lie', 'https://www.instagram.com/p/DhBY7JJSkPu/'),
                   ('5prompts', 'https://www.instagram.com/p/DhAxQowihIR/'),
                   ('mind-input 12-15', 'https://www.instagram.com/p/Dg--qcNmLuB/')]:
    for r in rows:
        if r['url'] == url:
            v, c, l = val(r, 'views'), val(r, 'comments'), val(r, 'likes')
            print(f'{label}: v={v} c={c} l={l} | vs Dec statics median {statistics.median(ksv)!r}: {v/statistics.median(ksv):.2f}x (theme={r["theme"]})')
            break

# Kevin Dec comments census (fresh)
print('\nKEVIN Dec comment census (feed, fresh overlay):')
tot = 0
for r in kev_dec_reels + kev_dec_stats:
    c = val(r, 'comments') or 0
    if c:
        tot += c
        print(f"  {r['date']} {'reel' if '/reel/' in r['url'] else 'static'} {int(c)}c | {str(r['content'])[:60].replace(chr(10),' ')}")
print('Dec feed comment total:', int(tot))

# Kevin 0-comment reel run (fresh)
print('\nKEVIN last 6 reels (fresh):')
for r in sorted(kev_dec_reels, key=lambda r: r['ts'], reverse=True)[:6]:
    print(f"  {r['ts']} v={val(r,'views')} c={val(r,'comments')} | {str(r['content'])[:50].replace(chr(10),' ')}")

# ---- story deltas today ----
print('\n=== TODAY STORIES (fresh pull) ===')
for who in ('drey', 'kevin'):
    for p in (fresh.get(who, {}) or {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        if '/stories/' in u and (p.get('publishedAt') or '').startswith('2026-12-17'):
            an = p.get('analytics') or {}
            print(f"{who}: {p['publishedAt'][11:16]} UTC v={an.get('views')} c={an.get('comments')} reach={an.get('reach')}")

# ---- LOOKALIKES ----
print('\n=== LOOKALIKES (lk_pm_20261217.json) ===')
try:
    lk = json.load(open(f'{D}/raw/lk_pm_20261217.json'))
except FileNotFoundError:
    print('NOT SAVED YET')
    lk = {}
for u, d in lk.items():
    print(f'--- {u} ---')
    if 'error' in d:
        print('  ERROR:', d['error'])
        continue
    for r in d['reels']:
        print(f"  {r['date']} v={r['views']} l={r['likes']} c={r['comments']} | {r['url']}")
        print(f"      {str(r['caption'])[:100].replace(chr(10),' ')}")
    vv = []
    for r in d['reels']:
        try:
            x = float(r['views'])
            if x > 0:
                vv.append(x)
        except (TypeError, ValueError):
            pass
    if vv:
        print(f'  views median (n={len(vv)}): {statistics.median(vv)!r} | zeros excluded: {12-len(vv)}')
