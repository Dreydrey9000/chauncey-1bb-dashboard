#!/usr/bin/env python3
"""PM 2026-12-12 calc: every number quoted in tonight's brief, from THIS run's pulls + posts_all.csv.
Fresh overlay: raw/evening_2026-12-12_posts.json on posts_all.csv (6:30a snapshot).
Lookalikes: pm_look_20261212.json (TokScript, pulled ~6:07-6:10p ET)."""
import csv, json, statistics, datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/evening_2026-12-12_posts.json'))
NOW_UTC = datetime.datetime(2026, 12, 12, 23, 10, 0)
NOW_ET = NOW_UTC - datetime.timedelta(hours=5)
TODAY = '2026-12-12'
print('assumed now (ET):', NOW_ET)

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
print('\n######## FOUNDER FRESH FEED POSTS (since 12-09) ########')
fresh_feed = {}
for key in ('drey', 'kevin'):
    print('==', key)
    rows = []
    for p in FRESH[key]['posts']:
        u = p.get('platformPostUrl') or p.get('url') or ''
        if '/stories/' in u:
            continue
        an = p.get('analytics') or {}
        dt = ets(p['publishedAt'])
        ageh = (NOW_ET - dt).total_seconds() / 3600
        tag = 'REEL' if '/reel/' in u else 'STAT'
        print(f"  {dt.date()} {dt.strftime('%a %I:%M%p ET')} {tag} age={ageh:.1f}h views={an.get('views')} likes={an.get('likes')} com={an.get('comments')} | {u}")
        print(f"     cap: {str(p.get('content') or '')[:150]}")
        rows.append({'url': u, 'views': an.get('views'), 'likes': an.get('likes'),
                     'comments': an.get('comments'), 'posted_at': p['publishedAt'],
                     'caption': p.get('content')})
    fresh_feed[key] = rows

# ---------- medians with fresh overlay ----------
print('\n######## MEDIANS (CSV feed-only since 11-01, fresh overlay on 12-09..12-12) ########')
overlay = {}
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        v = fnum(p.get('views'))
        if v is not None:
            overlay[p['url']] = v
overlay_com = {}
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        overlay_com[p['url']] = fnum(p.get('comments')) or 0
overlay_like = {}
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        overlay_like[p['url']] = fnum(p.get('likes')) or 0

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

# Drey 12-01..12-12 slot run reels
drey_teach = [(v, r) for v, r in drey_all if r['date'] >= '2026-12-01']
teach_vals = [v for v, r in drey_teach if r['is_reel'] == 'True']
print(f"\ndrey 12-01..12-12 reels n={len(teach_vals)} med={med(teach_vals)!r}")
for v, r in drey_teach:
    if r['is_reel'] == 'True':
        com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
        print(f"  {r['date']} {r['ts'][11:16]}UTC views={v:.0f} com={com} | {r['url']}")

# Drey comment-getters
print('\n######## DREY: comment-getters since 11-01 (fresh overlay) ########')
com_getters = [(v, r) for v, r in drey_all if (overlay_com.get(r['url'], fnum(r['comments']) or 0) > 0)]
print(f"count: {len(com_getters)}")
for v, r in com_getters:
    com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
    print(f"  {r['date']} reel={r['is_reel']} views={v:.0f} com={com} theme={r['theme']} | {r['url']}")

# Kevin recent reels comment run
print('\n######## KEVIN: last 6 reels (fresh overlay) ########')
kev_recent_reels = [(v, r) for v, r in kevin_all if r['is_reel'] == 'True'][-6:]
for v, r in kev_recent_reels:
    com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
    lk = overlay_like.get(r['url'], fnum(r['likes']) or 0)
    print(f"  {r['date']} views={v:.0f} likes={lk} com={com} theme={r['theme']} | {r['url']}")

# Kevin last 6 statics
print('\n######## KEVIN: last 6 statics (fresh overlay) ########')
kev_recent_stats = [(v, r) for v, r in kevin_all if r['is_reel'] != 'True'][-6:]
for v, r in kev_recent_stats:
    com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
    lk = overlay_like.get(r['url'], fnum(r['likes']) or 0)
    print(f"  {r['date']} views={v:.0f} likes={lk} com={com} theme={r['theme']} | {r['url']}")

# ---------- today beat/miss ----------
print('\n######## TODAY (2026-12-12) BEAT/MISS ########')
for key, medvals, label in (('drey', drey_reels, 'reels median (since 11-01)'),
                            ('kevin', kev_reels, 'reels median (since 11-01)'),
                            ('kevin', kev_stats, 'statics median (since 11-01)')):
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

# ages of today's posts
print('\n######## TODAY POST AGES ########')
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        u = p.get('url') or ''
        if ets(p['posted_at']).date().isoformat() != TODAY:
            continue
        dt = ets(p['posted_at'])
        ageh = (NOW_ET - dt).total_seconds() / 3600
        print(f"  {key} {dt.strftime('%I:%M%p')} age={ageh:.1f}h {u}")

# ---------- lookalike analysis ----------
print('\n######## LOOKALIKES (this run, pm_look_20261212.json) ########')
LK = json.load(open(BASE + '/pm_look_20261212.json'))
def flook(x):
    return fnum(x.get('views'))

# Rowan: 2026-12 dated
rowan_dec = [x for x in LK['rowancheung']['reels'] if str(x.get('date') or '').startswith('2026-12')]
rowan_dec_vals = [flook(x) for x in rowan_dec if flook(x) is not None]
print(f"rowan 12-xx: n={len(rowan_dec_vals)} med={med(rowan_dec_vals)!r}")
for x in rowan_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
rowan_dec_no_swing = [flook(x) for x in rowan_dec if flook(x) is not None and str(x.get('url')) != 'https://www.instagram.com/reel/DgsvWI1B0Ag/']
print(f"rowan 12-xx excl swing (DgsvWI1B0Ag): n={len(rowan_dec_no_swing)} med={med(rowan_dec_no_swing)!r} vals={sorted(rowan_dec_no_swing, reverse=True)}")
swing = [x for x in rowan_dec if str(x.get('url')) == 'https://www.instagram.com/reel/DgsvWI1B0Ag/']
if swing:
    print(f"swing DgsvWI1B0Ag now: v={swing[0].get('views')} c={swing[0].get('comments')}")

# Rowan NEW today?
rowan_today = [x for x in LK['rowancheung']['reels'] if str(x.get('date') or '').startswith('2026-12-12')]
print(f"rowan posted today: {len(rowan_today)}")

# Liam
liam = LK['liamottley']['reels']
print(f"\nliam: n={len(liam)} last={liam[0].get('date')} v={liam[0].get('views')} c={liam[0].get('comments')}")
liam_dark_days = (NOW_UTC.date() - datetime.date(2026, 12, 4)).days
print(f"liam dark: {liam_dark_days} days")

# Bedros
bedros_dec = [x for x in LK['bedroskeuilian']['reels'] if str(x.get('date') or '').startswith('2026-12')]
bedros_vals = [flook(x) for x in bedros_dec if flook(x) is not None]
print(f"\nbedros 12-xx: n={len(bedros_vals)} med={med(bedros_vals)!r}")
for x in bedros_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
bedros_today = [x for x in bedros_dec if str(x.get('date') or '').startswith('2026-12-12')]
if bedros_today:
    b = bedros_today[0]
    print(f"bedros TODAY: {b.get('date')} v={b.get('views')} c={b.get('comments')} | {b.get('url')}")
# bedros last-12 median
bedros_all_vals = [flook(x) for x in LK['bedroskeuilian']['reels'] if flook(x) is not None]
print(f"bedros last-12 med={med(bedros_all_vals)!r}")

# Meltzer
meltzer_dec = [x for x in LK['davidmeltzer']['reels'] if str(x.get('date') or '').startswith('2026-12')]
print(f"\nmeltzer 12-xx: n={len(meltzer_dec)}")
for x in meltzer_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
gate = [x for x in meltzer_dec if str(x.get('url')) == 'https://www.instagram.com/reel/DgvtaUvhiSd/']
if gate:
    print(f"gate reel now: v={gate[0].get('views')} c={gate[0].get('comments')} rate={100.0*fnum(gate[0].get('comments'))/fnum(gate[0].get('views')):.1f}%")
meltzer_today = [x for x in meltzer_dec if str(x.get('date') or '').startswith('2026-12-12')]
if meltzer_today:
    m = meltzer_today[0]
    print(f"meltzer TODAY: {m.get('date')} v={m.get('views')} c={m.get('comments')} | {m.get('url')}")
    mt_age = (NOW_UTC - datetime.datetime.strptime(m.get('date')[:19], '%Y-%m-%dT%H:%M:%S')).total_seconds()/3600
    print(f"  age: {mt_age:.1f}h (UTC-based)")
# meltzer ungated 12-xx excluding 2024 pins and the gate
meltzer_ungated = [x for x in meltzer_dec if str(x.get('date') or '').startswith('2026') and str(x.get('url')) != 'https://www.instagram.com/reel/DgvtaUvhiSd/' and fnum(x.get('views')) is not None and fnum(x.get('views')) < 20000]
print(f"meltzer ungated 2026 12-xx: n={len(meltzer_ungated)}")
for x in meltzer_ungated:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')}")

# Gerard
gerard_dec = [x for x in LK['gerardadams']['reels'] if str(x.get('date') or '').startswith('2026-12')]
print(f"\ngerard 12-xx: n={len(gerard_dec)}")
for x in gerard_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
