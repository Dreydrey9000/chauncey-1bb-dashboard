#!/usr/bin/env python3
"""AM 2026-12-17: fresh-overlay stats for the brief. Every number quoted in the
AM brief must be computed here. Sources: posts_all.csv (6:30a refresh) +
raw/am_delta_20261217.json (fresh 3-day Zernio pull, run this morning).
Feed-only (exclude /stories/). No int() truncation on medians."""
import json, csv, statistics, datetime

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = []
with open(f'{D}/posts_all.csv', newline='') as f:
    for r in csv.DictReader(f):
        rows.append(r)
fresh = json.load(open(f'{D}/raw/am_delta_20261217.json'))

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

def feed(acc, pred):
    return [r for r in rows if r['account'] == acc and '/stories/' not in r['url'] and pred(r)]

now = datetime.datetime.now(datetime.timezone.utc)
print('NOW(UTC):', now.isoformat())

# ---- DREY ----
print('\n=== DREY ===')
# December reels/statics medians (fresh overlay)
dre_reels = feed('drey_ig', lambda r: r['date'] >= '2026-12-01' and '/reel/' in r['url'])
dre_statics = feed('drey_ig', lambda r: r['date'] >= '2026-12-01' and '/p/' in r['url'])
drv = [val(r, 'views') for r in dre_reels if val(r, 'views') is not None]
dsv = [val(r, 'views') for r in dre_statics if val(r, 'views') is not None]
print(f'Dec reels: n={len(drv)} median={statistics.median(drv)!r}')
print(f'Dec statics: n={len(dsv)} median={statistics.median(dsv) if dsv else "none this month — last one:"}')
sorted_rv = sorted(drv, reverse=True)
print(f'Dec reel views sorted desc: {sorted_rv}')

# reel #17 (12-15) current
for r in rows:
    if r['url'] == 'https://www.instagram.com/reel/Dg-aMwGitMF/':
        print(f"reel#17 12-15: v={val(r,'views')} l={val(r,'likes')} c={val(r,'comments')}")

# last 7 feed posts (any type) for streak context
dre_recent = sorted(feed('drey_ig', lambda r: True), key=lambda r: r['ts'], reverse=True)[:7]
for r in dre_recent:
    kind = 'reel' if '/reel/' in r['url'] else 'static'
    print(f"  {r['ts']} | {kind:6} | v={val(r,'views')} c={val(r,'comments')} | {r['url']}")

# ---- KEVIN ----
print('\n=== KEVIN ===')
kev_reels = feed('kevin_ig', lambda r: r['date'] >= '2026-12-01' and '/reel/' in r['url'])
kev_statics = feed('kevin_ig', lambda r: r['date'] >= '2026-12-01' and '/p/' in r['url'])
krv = [val(r, 'views') for r in kev_reels if val(r, 'views') is not None]
ksv = [val(r, 'views') for r in kev_statics if val(r, 'views') is not None]
print(f'Dec reels: n={len(krv)} median={statistics.median(krv)!r}')
print(f'Dec statics: n={len(ksv)} median={statistics.median(ksv)!r}')

# specific quoted posts
for url in ['https://www.instagram.com/p/DhBY7JJSkPu/', 'https://www.instagram.com/p/DhBGZCdxoX-/',
            'https://www.instagram.com/p/DhAxQowihIR/', 'https://www.instagram.com/reel/DhCZ9kMydLe/']:
    for r in rows:
        if r['url'] == url:
            print(f"{url}: v={val(r,'views')} l={val(r,'likes')} c={val(r,'comments')} ts={r['ts']} theme={r['theme']}")
            break

# midnight reel age
posted = datetime.datetime(2026, 12, 17, 5, 16, 18, tzinfo=datetime.timezone.utc)
print(f'midnight reel age at now: {(now - posted).total_seconds()/3600:.1f}h')

# family static ratio vs Dec statics median
fam_v = val(next(r for r in rows if r['url'] == 'https://www.instagram.com/p/DhBGZCdxoX-/'), 'views')
med = statistics.median(ksv)
print(f'family static ratio vs Dec statics median: {fam_v / med:.2f}x (base median {med!r} n={len(ksv)})')
lie_v = val(next(r for r in rows if r['url'] == 'https://www.instagram.com/p/DhBY7JJSkPu/'), 'views')
print(f'"lie" static ratio vs Dec statics median: {lie_v / med:.2f}x')
ai_v = val(next(r for r in rows if r['url'] == 'https://www.instagram.com/p/DhAxQowihIR/'), 'views')
print(f'5-prompts static ratio vs Dec statics median: {ai_v / med:.2f}x')

# Dec comment census (fresh overlay)
print('\nKEVIN Dec comment census (feed posts, fresh overlay):')
tot = 0
for r in kev_statics + kev_reels:
    c = val(r, 'comments') or 0
    if c:
        tot += c
        print(f"  {r['date']} {'reel' if '/reel/' in r['url'] else 'static'} {int(c)}c | {str(r['content'])[:60].replace(chr(10),' ')}")
print('Dec comment total:', int(tot))

# Kevin recent reels comment run (last 6)
print('\nKEVIN last 6 reels (fresh):')
for r in sorted(kev_reels, key=lambda r: r['ts'], reverse=True)[:6]:
    print(f"  {r['ts']} v={val(r,'views')} c={val(r,'comments')} | {str(r['content'])[:50].replace(chr(10),' ')}")
