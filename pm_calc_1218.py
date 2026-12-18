#!/usr/bin/env python3
"""PM 2026-12-18 evening calc: founder medians + today's posts vs medians, from posts_all.csv (6:31a snapshot)
overlaid with the fresh evening Zernio pull (raw/pm_delta_2026-12-18.json)."""
import csv, json, statistics as st
from datetime import datetime, timezone, timedelta
from collections import defaultdict

ET = timezone(timedelta(hours=-5))
now = datetime(2026, 12, 18, 18, 0, 38, tzinfo=ET)

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
print('CSV rows:', len(rows), 'last ts:', rows[-1]['ts'], 'account:', rows[-1]['account'])

def to_et_date(ts):
    try:
        dt = datetime.fromisoformat(ts)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(ET)
    except Exception:
        return None

# Overlay: fresh evening values keyed by URL
fresh = {}
fd = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/pm_delta_2026-12-18.json'))
for name in ('drey', 'kevin'):
    for p in fd.get(name, {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/stories/' in u:
            continue
        fresh[u] = an
print('fresh non-story posts:', {k: (v.get('views'), v.get('comments')) for k, v in fresh.items()})

# Enumerate the last 12 days of founder feed posts (reels+statics, no stories) with ET dates
print('\n=== FOUNDER FEED POSTS since 12-06 (ET dates) ===')
recent = []
for r in rows:
    if '/stories/' in r['url'] or not r['url']:
        continue
    dt = to_et_date(r['ts'])
    if dt is None or dt < datetime(2026, 12, 6, tzinfo=ET):
        continue
    v = int(r['views']) if r['views'] else None
    ov = fresh.get(r['url'])
    if ov and ov.get('views') is not None:
        v = ov.get('views')
    recent.append((r['account'], dt, r['is_reel'], r['theme'], v, r['comments'], r['url']))
for acct, dt, isreel, theme, v, c, u in recent:
    print(f"  {acct:9s} {dt.strftime('%m-%d %H:%M ET')} reel={isreel:5s} theme={theme:11s} views={v:>6} comments={c:>3} {u}")

# Medians per account/theme over the last 30 days of FEED posts (Dec window: since 11-18)
def med(vals):
    vals = [x for x in vals if x is not None]
    return st.median(vals) if vals else None

by_acct = defaultdict(list)
for acct, dt, isreel, theme, v, c, u in recent:
    by_acct[(acct, isreel)].append(v)

print('\n=== MEDIANS since 12-06 (fresh-overlay values) ===')
for k in sorted(by_acct):
    vals = by_acct[k]
    print(f"  {k}: n={len(vals)} median={med(vals)!r} vals={sorted(x for x in vals if x is not None)}")

# Kevin reel medians + Drey reel medians across full CSV (all-time), fresh-overlay only for recent
for acct in ('drey_ig', 'kevin_ig'):
    all_v, dec_v = [], []
    for r in rows:
        if r['account'] != acct or '/stories/' in r['url'] or not r['url'] or r['is_reel'] != 'True':
            continue
        try:
            v = int(r['views'])
        except (ValueError, TypeError):
            continue
        all_v.append(v)
        if to_et_date(r['ts']) and to_et_date(r['ts']) >= datetime(2026, 11, 18, tzinfo=ET):
            dec_v.append(v)
    print(f"{acct} REELS all-time n={len(all_v)} median={med(all_v)!r}; since-11-18 n={len(dec_v)} median={med(dec_v)!r}")

# Today's ET date posts vs medians
print('\n=== TODAY (12-18 ET) FEED POSTS ===')
todays = [(a, d, ir, t, v, c, u) for (a, d, ir, t, v, c, u) in recent if d.date() == now.date()]
if not todays:
    print('  NONE')
for a, d, ir, t, v, c, u in todays:
    base = med(by_acct.get((a, ir), []))
    ratio = (v / base) if (v is not None and base) else None
    print(f"  {a} {d.strftime('%H:%M')} reel={ir} theme={t} views={v} comments={c} median_since_1206={base!r} ratio={ratio!r}")

# Yesterday (12-17 ET) with fresh overlay for the beat/miss verdicts
print('\n=== YESTERDAY (12-17 ET) FEED POSTS, fresh values ===')
y = [(a, d, ir, t, v, c, u) for (a, d, ir, t, v, c, u) in recent if d.date() == (now.date() - timedelta(days=1))]
for a, d, ir, t, v, c, u in y:
    base = med(by_acct.get((a, ir), []))
    ratio = (v / base) if (v is not None and base) else None
    print(f"  {a} {d.strftime('%H:%M')} reel={ir} theme={t} views={v} comments={c} median_since_1206={base!r} ratio={ratio!r}")

# Last feed post per founder
print('\n=== LAST FEED POST PER FOUNDER ===')
for acct in ('drey_ig', 'kevin_ig'):
    rr = [r for r in rows if r['account'] == acct and r['url'] and '/stories/' not in r['url']]
    if rr:
        last = rr[-1]
        dt = to_et_date(last['ts'])
        print(f"  {acct}: {last['ts']} ({dt.strftime('%m-%d %H:%M ET') if dt else '?'}) views={last['views']} theme={last['theme']} {last['url']}")
        print(f"     cap: {last['content'][:150].replace(chr(10), ' ')}")

# Kevin statics vs reels split since 12-06
kv = [x for (a, ir, t, v, c, u), in []]  # noop
ks = med([v for a, d, ir, t, v, c, u in recent if a == 'kevin_ig' and ir == 'False'])
kr = med([v for a, d, ir, t, v, c, u in recent if a == 'kevin_ig' and ir == 'True'])
print(f"\nKevin since 12-06: statics median={ks!r}, reels median={kr!r}")

# Days since each founder's last feed post
for acct in ('drey_ig', 'kevin_ig'):
    rr = [r for r in rows if r['account'] == acct and r['url'] and '/stories/' not in r['url']]
    dt = to_et_date(rr[-1]['ts'])
    print(f"{acct}: last feed post {dt.strftime('%m-%d %H:%M')} ET = {(now - dt).total_seconds()/86400:.1f} days ago")

# Drey December posting cadence: dates with feed posts
dre = sorted({d.date().isoformat() for a, d, ir, t, v, c, u in recent if a == 'drey_ig'})
kev = sorted({d.date().isoformat() for a, d, ir, t, v, c, u in recent if a == 'kevin_ig'})
print('\nDrey feed-post dates since 12-06:', dre)
print('Kevin feed-post dates since 12-06:', kev)
