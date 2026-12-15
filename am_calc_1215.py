#!/usr/bin/env python3
"""AM 2026-12-15 calc: compute every number quoted in the brief from THIS run's pulls.
Sources: am_look_20261215.json (lookalikes), pm_look_20261214.json (yesterday deltas),
raw/am_2026-12-15_posts2d.json (fresh founder posts overlay), posts_all.csv (6:31a snapshot).
Feed-post medians exclude /stories/ rows. Exact float medians via repr-friendly print."""
import json, csv, statistics, datetime

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'

look = json.load(open(f'{D}/am_look_20261215.json'))
look_pm = json.load(open(f'{D}/pm_look_20261214.json'))
fresh = json.load(open(f'{D}/raw/am_2026-12-15_posts2d.json'))

rows = []
with open(f'{D}/posts_all.csv', newline='') as f:
    for r in csv.DictReader(f):
        rows.append(r)

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

# --- overlay fresh Zernio values onto CSV rows (match by URL) ---
overlay = {}
for who in ('drey', 'kevin'):
    for p in fresh.get(who, {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/reel/' in u or '/p/' in u:
            overlay[u] = {'views': num(an.get('views')), 'likes': num(an.get('likes')),
                          'comments': num(an.get('comments')), 'skip': num(an.get('reelsSkipRate')),
                          'watch': num(an.get('igReelsAvgWatchTime')),
                          'ts': p.get('publishedAt'), 'cap': p.get('content')}

# apply overlay + append brand-new posts not in CSV
seen_urls = {r['url'] for r in rows}
for u, o in overlay.items():
    if u not in seen_urls:
        continue  # handled separately below if needed

def val(r, k):
    v = num(r.get(k))
    if r['url'] in overlay and overlay[r['url']].get(k) is not None:
        return overlay[r['url']][k]
    return v

# --- DREY: December reels ---
drey_dec = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01'
            and '/reel/' in r['url']]
drey_dec_vals = [val(r, 'views') for r in drey_dec if val(r, 'views') is not None]
drey_dec.sort(key=lambda r: r['ts'])
print('=== DREY December reels (fresh overlay) ===')
for r in drey_dec:
    print(f"  {r['date']} {r['ts'][11:16]} {r['url'].split('/')[-2]} v={val(r,'views')} "
          f"c={val(r,'comments')} l={val(r,'likes')} skip={val(r,'skip')} theme={r['theme']}")
print(f"  December reels n={len(drey_dec_vals)} median={statistics.median(drey_dec_vals)!r} mean={statistics.mean(drey_dec_vals):.1f}")
slot = [r for r in drey_dec if '16:0' in r['ts'] or '15:5' in r['ts']]
slot_vals = [val(r, 'views') for r in slot if val(r, 'views') is not None]
print(f"  11a-slot reels n={len(slot)} median={statistics.median(slot_vals)!r} "
      f"comments_total={int(sum(val(r,'comments') or 0 for r in slot))}")
drey_dec_statics = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01'
                    and '/p/' in r['url']]
ds_vals = [val(r, 'views') for r in drey_dec_statics if val(r, 'views') is not None]
print(f"  December statics n={len(ds_vals)} " + (f"median={statistics.median(ds_vals)!r}" if ds_vals else "(none in December)"))

# all 2026 reels for Drey (fresh values) — comment streak since last commented reel
drey_all_reels = sorted([r for r in rows if r['account'] == 'drey_ig' and '/reel/' in r['url']],
                        key=lambda r: r['ts'])
zero_run, i = 0, len(drey_all_reels) - 1
while i >= 0 and (val(drey_all_reels[i], 'comments') or 0) == 0:
    zero_run += 1
    i -= 1
print(f"  reels since last comment: {zero_run}")

# --- KEVIN: December reels + statics ---
kev_dec_reels = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01'
                 and '/reel/' in r['url']]
kev_dec_reels.sort(key=lambda r: r['ts'])
print('=== KEVIN December reels (fresh overlay) ===')
for r in kev_dec_reels:
    print(f"  {r['date']} {r['ts'][11:16]} {r['url'].split('/')[-2]} v={val(r,'views')} "
          f"c={val(r,'comments')} l={val(r,'likes')} skip={val(r,'skip')} watch={val(r,'watch')} theme={r['theme']}")
kv = [val(r, 'views') for r in kev_dec_reels if val(r, 'views') is not None]
print(f"  December reels n={len(kv)} median={statistics.median(kv)!r}")
kev_dec_statics = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01'
                   and '/p/' in r['url']]
ks = [val(r, 'views') for r in kev_dec_statics if val(r, 'views') is not None]
print(f"  December statics n={len(ks)} median={statistics.median(ks)!r}")
for r in kev_dec_statics:
    print(f"  STATIC {r['date']} {r['url'].split('/')[-2]} v={val(r,'views')} l={val(r,'likes')} c={val(r,'comments')} theme={r['theme']}")

# ratio: Kevin Dec statics median vs reels median
print(f"  statics/reels ratio Dec: {statistics.median(ks) / statistics.median(kv):.2f}x")

# Kevin reels with comments this month
for r in kev_dec_reels:
    if (val(r, 'comments') or 0) > 0:
        print(f"  COMMENTED reel: {r['date']} {r['url'].split('/')[-2]} v={val(r,'views')} c={val(r,'comments')} theme={r['theme']}")

# --- lookalikes ---
print('=== LOOKALIKES (am pull 2026-12-15) ===')
now = datetime.datetime(2026, 12, 15, 7, 5, 0)  # ET morning run time (approx, set after poll)
for u, d in look.items():
    reels = d.get('reels') or []
    if d.get('error') or not reels:
        print(f"  {u}: FAILED/empty — {d.get('error')}")
        continue
    print(f"  --- {u}: n={len(reels)}")
    for it in reels:
        ts = it['date']
        try:
            t = datetime.datetime.fromisoformat(ts.replace('Z', '+00:00'))
        except ValueError:
            t = None
        age = ''
        if t:
            age = f"{(now.replace(tzinfo=datetime.timezone.utc) - t).total_seconds()/3600:.1f}h"
        print(f"    {ts} | v={it['views']} l={it['likes']} c={it['comments']} | age={age} | {it['url'].split('/')[-2]}")
        cap = (it.get('caption') or '')[:110].replace('\n', ' ')
        if cap:
            print(f"        {cap}")
    vals = [num(it['views']) for it in reels if num(it['views']) not in (None, 0)]
    if vals:
        print(f"    median views (nonzero) n={len(vals)} = {statistics.median(vals)!r}")
    likes = [num(it['likes']) for it in reels if num(it['likes']) is not None]
    if likes:
        print(f"    median likes n={len(likes)} = {statistics.median(likes)!r}")

# --- deltas vs yesterday PM pull ---
print('=== DELTAS vs pm_look_20261214 ===')
for u in look:
    pm = {it['url']: it for it in (look_pm.get(u, {}).get('reels') or [])}
    for it in look.get(u, {}).get('reels') or []:
        if it['url'] in pm:
            p = pm[it['url']]
            for k in ('views', 'likes', 'comments'):
                a, b = num(p.get(k)), num(it.get(k))
                if a is not None and b is not None and a != 0 and b != 0 and b != a:
                    print(f"  {u} {it['url'].split('/')[-2]} {k}: {a} -> {b}")
