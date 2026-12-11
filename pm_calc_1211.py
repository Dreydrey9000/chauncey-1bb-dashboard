#!/usr/bin/env python3
"""PM 2026-12-11 calc: every number quoted in tonight's brief, from THIS run's pulls + posts_all.csv.
Fresh overlay: pm_delta_2026-12-11.json on posts_all.csv (6:31a snapshot)."""
import csv, json, statistics, datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/pm_delta_2026-12-11.json'))
NOW_UTC = datetime.datetime.strptime(FRESH['fetched_at'][:19], '%Y-%m-%dT%H:%M:%S')
NOW_ET = NOW_UTC - datetime.timedelta(hours=5)
TODAY = '2026-12-11'
print('pull time (ET):', NOW_ET)

# ---------- helpers ----------
def ets(ts):
    t = str(ts).replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    dt = datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S')
    return dt - datetime.timedelta(hours=5)

def med(vals):
    return statistics.median(vals) if vals else None

def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

def is_story(r):
    return '/stories/' in (r.get('url') or '') or not str(r.get('content', '')).strip()

def feed(acct):
    out = []
    for r in csv.DictReader(open(CSV, newline='', encoding='utf-8')):
        if r['account'] != acct or is_story(r):
            continue
        try:
            v = float(r['views'])
        except (TypeError, ValueError):
            continue
        out.append((v, r))
    out.sort(key=lambda p: p[1]['ts'])
    return out

# ---------- fresh pull table ----------
print('\n######## FOUNDER FRESH FEED POSTS (since 12-07) ########')
fresh_feed = {}
for key in ('drey_ig', 'kevin_ig'):
    print('==', key)
    rows = []
    for p in FRESH['fresh'][key]:
        u = p.get('url') or ''
        if '/stories/' in u:
            continue
        dt = ets(p['posted_at'])
        ageh = (NOW_ET - dt).total_seconds() / 3600
        tag = 'REEL' if '/reel/' in u else 'STAT'
        print(f"  {dt.date()} {dt.strftime('%a %I:%M%p ET')} {tag} age={ageh:.1f}h views={p['views']} likes={p.get('likes')} com={p.get('comments')} | {u}")
        print(f"     cap: {str(p.get('caption',''))[:160]}")
        rows.append(p)
    fresh_feed[key] = rows

# ---------- medians with fresh overlay ----------
print('\n######## MEDIANS (CSV feed-only since 11-01, fresh-overlay on 12-07..12-11) ########')

# overlay: map URL -> fresh views/comments
overlay = {}
for key in ('drey_ig', 'kevin_ig'):
    for p in fresh_feed[key]:
        v = fnum(p.get('views'))
        if v is not None:
            overlay[p['url']] = v

def overlaid_feed(acct):
    out = []
    for v, r in feed(acct):
        u = r['url']
        if u in overlay:
            v = overlay[u]
        out.append((v, r))
    return out

drey_all = [(v, r) for v, r in overlaid_feed('drey_ig') if r['date'] >= '2026-11-01']
kevin_all = [(v, r) for v, r in overlaid_feed('kevin_ig') if r['date'] >= '2026-11-01']

drey_reels = [v for v, r in drey_all if r['is_reel'] == 'True']
drey_stats = [v for v, r in drey_all if r['is_reel'] != 'True']
kev_reels = [v for v, r in kevin_all if r['is_reel'] == 'True']
kev_stats = [v for v, r in kevin_all if r['is_reel'] != 'True']
print(f"drey reels n={len(drey_reels)} med={med(drey_reels)!r}")
print(f"drey statics n={len(drey_stats)} med={med(drey_stats)!r}")
print(f"kevin reels n={len(kev_reels)} med={med(kev_reels)!r}")
print(f"kevin statics n={len(kev_stats)} med={med(kev_stats)!r}")

# Kevin identity theme median
kev_id = [v for v, r in kevin_all if r['is_reel'] == 'True' and r['theme'] == 'identity']
print(f"kevin identity reels n={len(kev_id)} med={med(kev_id)!r}")

# Drey 11a slot series (teaching run since 12-01) with fresh overlay
print('\n######## DREY: 11a/teaching slot series (12-01 onward, fresh overlay) ########')
drey_teach = []
for v, r in drey_all:
    if r['date'] >= '2026-12-01':
        drey_teach.append((v, r, fnum(r['comments'])))
teach_vals = [v for v, r, c in drey_teach if r['is_reel'] == 'True']
print(f"12-01..12-11 reels n={len(teach_vals)} med={med(teach_vals)!r}")
for v, r, c in drey_teach:
    if r['is_reel'] == 'True':
        print(f"  {r['date']} {r['ts'][:16]} views={v:.0f} com={r['comments']} {r['url']}")

# Drey 0-comment streak (feed, fresh overlay on comments too)
print('\n######## DREY: 0-comment feed streak (fresh overlay on comments) ########')
overlay_com = {}
for key in ('drey_ig', 'kevin_ig'):
    for p in fresh_feed[key]:
        overlay_com[p['url']] = fnum(p.get('comments')) or 0
streak = 0
rows_desc = list(reversed(drey_all))
for v, r in rows_desc:
    com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
    if com and com > 0:
        break
    streak += 1
print(f"0-comment streak (newest-first, feed only): {streak}")
com_getters = [(v, r) for v, r in drey_all if (overlay_com.get(r['url'], fnum(r['comments']) or 0) > 0)]
print(f"comment-getters since 11-01: {len(com_getters)}")
for v, r in com_getters:
    print(f"  {r['date']} reel={r['is_reel']} views={v:.0f} com={r['comments']} theme={r['theme']} | {r['url']}")

# Kevin comment run
print('\n######## KEVIN: reel comment run (fresh overlay) ########')
kev_recent_reels = [(v, r) for v, r in kevin_all if r['is_reel'] == 'True'][-6:]
for v, r in kev_recent_reels:
    com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
    print(f"  {r['date']} views={v:.0f} com={com} theme={r['theme']} | {r['url']}")

# ---------- today beat/miss ----------
print('\n######## TODAY (2026-12-11) BEAT/MISS ########')
for key, medvals, label in (('drey_ig', drey_reels, 'reels median'), ('kevin_ig', kev_reels, 'reels median')):
    for p in fresh_feed[key]:
        u = p.get('url') or ''
        if '/stories/' in u or ets(p['posted_at']).date().isoformat() != TODAY:
            continue
        v = fnum(p.get('views'))
        m = med(medvals)
        ratio = v / m if (v is not None and m) else None
        print(f"{key}: {u}")
        print(f"   views={v} vs {label} {m!r} -> {ratio:.2f}x" if ratio else f"   views={v}")
        print(f"   comments={p.get('comments')} likes={p.get('likes')}")

# ---------- lookalike analysis ----------
print('\n######## LOOKALIKES (this run) ########')
LK = json.load(open(BASE + '/pm_look_20261211.json'))
for who in ('liamottley', 'rowancheung', 'bedroskeuilian', 'davidmeltzer'):
    r = LK[who]
    reels = r.get('reels', [])
    print(f"== {who}: {len(reels)} reels")
    # separate 2026 entries with real dates
    dated = [x for x in reels if str(x.get('date') or '').startswith('2026') and fnum(x.get('views')) is not None]
    others = [x for x in reels if x not in dated]
    if who in ('rowancheung', 'davidmeltzer'):
        # top of the list has pinned/old viral outliers; split them
        pass
    for x in reels:
        print(f"  {x.get('date')} | v={x.get('views')} l={x.get('likes')} c={x.get('comments')} | {x.get('url')}")
    vals = [fnum(x.get('views')) for x in dated]
    if vals:
        print(f"  2026 dated: n={len(vals)} med={med(vals)!r} max={max(vals):.0f}")
    caps = [str(x.get('caption') or '')[:100] for x in dated if str(x.get('caption') or '').strip()]
    print(f"  captioned entries: {len(caps)}")
    for c in caps[:4]:
        print('    cap:', c.replace('\n', ' '))

# Drey lane medians
rowan_since_1130 = [fnum(x['views']) for x in LK['rowancheung']['reels']
                    if str(x.get('date') or '').startswith('2026-12') and fnum(x.get('views')) is not None]
print(f"\nrowan since 12-01: n={len(rowan_since_1130)} med={med(rowan_since_1130)!r}")
print('rowan values:', sorted(rowan_since_1130, reverse=True))

meltzer_2026 = [x for x in LK['davidmeltzer']['reels'] if str(x.get('date') or '').startswith('2026-12')]
print(f"\nmeltzer 12-xx: n={len(meltzer_2026)}")
for x in meltzer_2026:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")

bedros_2026 = [x for x in LK['bedroskeuilian']['reels'] if str(x.get('date') or '').startswith('2026-1')]
print(f"\nbedros 2026: n={len(bedros_2026)}")
for x in bedros_2026:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
bedros_vals = [fnum(x['views']) for x in bedros_2026]
print(f"bedros 2026 med={med(bedros_vals)!r}")

liam_last = LK['liamottley']['reels'][0]
print(f"\nliam last: {liam_last.get('date')} v={liam_last.get('views')} c={liam_last.get('comments')} | {liam_last.get('url')}")
