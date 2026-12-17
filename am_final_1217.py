#!/usr/bin/env python3
"""AM 2026-12-17 FINAL math: every number quoted in the AM brief, computed here.
Sources: raw/lk_am_20261217.json (TokScript, ~11:50a ET pull), raw/am_delta_20261217.json
(Zernio REST, ~7:00a ET), posts_all.csv (6:30a refresh)."""
import json, csv, statistics, datetime

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
lk = json.load(open(f'{D}/raw/lk_am_20261217.json'))
fresh = json.load(open(f'{D}/raw/am_delta_20261217.json'))
rows = list(csv.DictReader(open(f'{D}/posts_all.csv', newline='')))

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

PULL = datetime.datetime(2026, 12, 17, 11, 50, tzinfo=datetime.timezone.utc)  # TokScript success ~11:46-11:50a ET window start (16:46-16:50 UTC)
print('pull reference time (UTC):', PULL.isoformat())

# ============ LOOKALIKE (PUBLIC_PROXY) ============
print('\n=== LOOKALIKE — from THIS run\'s pull only ===')
bed = lk['bedroskeuilian']['reels']
ger = lk['gerardadams']['reels']
lia = lk['liamottley']['reels']

b14 = next(r for r in bed if r['url'] == 'https://www.instagram.com/reel/Dg76q2ksQtn/')
b14age = (PULL - datetime.datetime.fromisoformat(b14['date'].replace('Z', '+00:00'))).total_seconds() / 3600
print(f"Bedros 12-14 hypnotic-rhythm: views={b14['views']} likes={b14['likes']} comments={b14['comments']} age={b14age:.1f}h")
bv = sorted(float(r['views']) for r in bed)
print(f"Bedros 12-reel views median={statistics.median(bv)!r}")
big = [r for r in bed[:6] if float(r['views']) > 300000]
print(f"Bedros newest 6 over 300k: {len(big)} of 6")

g16 = next(r for r in ger if r['url'] == 'https://www.instagram.com/reel/DhA3uNuBMdQ/')
g16age = (PULL - datetime.datetime.fromisoformat(g16['date'].replace('Z', '+00:00'))).total_seconds() / 3600
print(f"Gerard 12-16 micro-clip: views={g16['views']} comments={g16['comments']} age={g16age:.1f}h (likes reads 3 = provider artifact, not quoted)")
gc = sorted(float(r['comments']) for r in ger)
print(f"Gerard 12-reel comments median={statistics.median(gc)!r}")

lia_last = datetime.datetime.fromisoformat(lia[0]['date'].replace('Z', '+00:00'))
print(f"Liam newest: {lia[0]['date']} ({(PULL - lia_last).total_seconds()/86400:.1f} days ago) views={lia[0]['views']} c={lia[0]['comments']}")

# ============ DREY (OFFICIAL_API) ============
print('\n=== DREY ===')
dre_reels_dec = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01' and '/reel/' in r['url']]
dre_reels_nov = [r for r in rows if r['account'] == 'drey_ig' and '2026-11-01' <= r['date'] < '2026-12-01' and '/reel/' in r['url']]
drv = [val(r, 'views') for r in dre_reels_dec + dre_reels_nov if val(r, 'views') is not None]
print(f'fresh reels since 11-01: n={len(drv)} median={statistics.median(drv)!r}')
dec_rv = [val(r, 'views') for r in dre_reels_dec if val(r, 'views') is not None]
print(f'Dec reels: n={len(dec_rv)} median={statistics.median(dec_rv)!r}')
dec_c = sum(val(r, 'comments') or 0 for r in dre_reels_dec)
print(f'Dec reels comment total: {int(dec_c)} (n={len(dre_reels_dec)} reels)')
dre_stat = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-11-01' and '/p/' in r['url']]
dsv = [val(r, 'views') for r in dre_stat if val(r, 'views') is not None]
print(f'statics since 11-01: n={len(dsv)} median={statistics.median(dsv)!r}')
r17 = next(r for r in rows if r['url'] == 'https://www.instagram.com/reel/Dg-aMwGitMF/')
v17 = val(r17, 'views')
print(f"reel#17: v={v17!r} c={val(r17,'comments')!r} ratio_vs_dec_median={v17/statistics.median(dec_rv):.2f}x ratio_vs_fresh_median={v17/statistics.median(drv):.2f}x")
r17age = (datetime.datetime(2026,12,17,11,50,tzinfo=datetime.timezone.utc) - datetime.datetime.fromisoformat(r17['ts'])).total_seconds()/3600
print(f'reel#17 age: {r17age:.1f}h')
# feed comment streak since 11-12
dre_feed = sorted([r for r in rows if r['account'] == 'drey_ig' and '/stories/' not in r['url']], key=lambda r: r['ts'])
streak = 0
for r in reversed(dre_feed):
    if (val(r, 'comments') or 0) == 0:
        streak += 1
    else:
        print(f'streak breaker: {r["ts"]} {int(val(r,"comments") or 0)}c')
        break
print(f'Drey 0-comment feed streak: {streak} posts')

# ============ KEVIN (OFFICIAL_API) ============
print('\n=== KEVIN ===')
kev_reels_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/reel/' in r['url']]
kev_stat_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/p/' in r['url']]
krv = [val(r, 'views') for r in kev_reels_dec if val(r, 'views') is not None]
ksv = [val(r, 'views') for r in kev_stat_dec if val(r, 'views') is not None]
print(f'Dec reels: n={len(krv)} median={statistics.median(krv)!r}')
print(f'Dec statics: n={len(ksv)} median={statistics.median(ksv)!r}')
for url, label in [('https://www.instagram.com/p/DhBGZCdxoX-/', 'family static'),
                   ('https://www.instagram.com/p/DhBY7JJSkPu/', 'lie static'),
                   ('https://www.instagram.com/p/DhAxQowihIR/', '5-prompts static'),
                   ('https://www.instagram.com/reel/DhCZ9kMydLe/', 'midnight 6s reel')]:
    r = next(r for r in rows if r['url'] == url)
    v = val(r, 'views'); c = val(r, 'comments') or 0; l = val(r, 'likes')
    med = statistics.median(ksv) if '/p/' in url else statistics.median(krv)
    age = (datetime.datetime(2026,12,17,11,50,tzinfo=datetime.timezone.utc) - datetime.datetime.fromisoformat(r['ts'])).total_seconds()/3600
    print(f'{label}: v={v!r} l={l!r} c={int(c)} age={age:.1f}h ratio={v/med:.2f}x')
# Dec comment census totals
tot = sum(val(r, 'comments') or 0 for r in kev_stat_dec + kev_reels_dec)
print(f'Kevin Dec comment total (feed): {int(tot)}')
people_story_c = sum(val(r, 'comments') or 0 for r in kev_stat_dec + kev_reels_dec if (val(r, 'comments') or 0) > 0)
print(f'  (all from people-in-frame/story rows — census: {[ (r["date"], int(val(r,"comments") or 0)) for r in kev_stat_dec + kev_reels_dec if (val(r,"comments") or 0) > 0 ]})')
# midnight reel extras
mid = next(r for r in rows if r['url'] == 'https://www.instagram.com/reel/DhCZ9kMydLe/')
print(f"midnight reel: dur={mid['dur_s']}s skip={mid['skip']} watch={mid['watch_ms']}ms caption_empty={not bool(mid['content'])}")
