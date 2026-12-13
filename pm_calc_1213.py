#!/usr/bin/env python3
"""PM 2026-12-13 calc: every number quoted in tonight's brief, from THIS run's pulls + posts_all.csv.
Fresh overlay: raw/evening_2026-12-13_posts2d.json (12-12..12-13 window) on posts_all.csv (6:31a snapshot).
Lookalikes: pm_look_20261213.json (TokScript, pulled ~6:01-6:07p ET).
AM baselines for deltas: site/inspire.js (2026-12-13 AM edition numbers, quoted in-file)."""
import csv, json, statistics, datetime, os

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/evening_2026-12-13_posts2d.json'))
LK = json.load(open(BASE + '/pm_look_20261213.json'))
NOW_UTC = datetime.datetime.utcnow().replace(microsecond=0)
NOW_ET = NOW_UTC - datetime.timedelta(hours=5)
TODAY = '2026-12-13'
print('calc now (UTC):', NOW_UTC, '| (ET):', NOW_ET)
print('lookalike json mtime:', datetime.datetime.fromtimestamp(os.path.getmtime(BASE + '/pm_look_20261213.json')).strftime('%H:%M:%S ET'))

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

# ---------- fresh feed posts (12-12..12-13) ----------
fresh_feed = {}
for key in ('drey', 'kevin'):
    rows = []
    for p in FRESH[key]['posts']:
        u = p.get('platformPostUrl') or p.get('url') or ''
        if '/stories/' in u:
            continue
        an = p.get('analytics') or {}
        dt = ets(p['publishedAt'])
        ageh = (NOW_ET - dt).total_seconds() / 3600
        tag = 'REEL' if '/reel/' in u else 'STAT'
        print(f"{key.upper()} {dt.date()} {dt.strftime('%a %I:%M%p ET')} {tag} age={ageh:.1f}h views={an.get('views')} likes={an.get('likes')} com={an.get('comments')} saves={an.get('saves')} skip={an.get('reelsSkipRate')} watchms={an.get('igReelsAvgWatchTime')} reach={an.get('reach')} | {u}")
        rows.append({'url': u, 'views': an.get('views'), 'likes': an.get('likes'),
                     'comments': an.get('comments'), 'saves': an.get('saves'),
                     'posted_at': p['publishedAt'], 'caption': p.get('content'),
                     'skip': an.get('reelsSkipRate'), 'watch': an.get('igReelsAvgWatchTime')})
    fresh_feed[key] = rows

# ---------- medians with fresh overlay (CSV feed-only since 11-01) ----------
overlay = {}
overlay_com = {}
overlay_like = {}
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        v = fnum(p.get('views'))
        if v is not None:
            overlay[p['url']] = v
        overlay_com[p['url']] = fnum(p.get('comments')) or 0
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
print(f"\ndrey reels n={len(drey_reels)} med={med(drey_reels)!r}")
print(f"drey statics n={len(drey_stats)} med={med(drey_stats)!r}")
print(f"kevin reels n={len(kev_reels)} med={med(kev_reels)!r}")
print(f"kevin statics n={len(kev_stats)} med={med(kev_stats)!r}")

# ---------- Drey slot run 12-01..12-13 (CSV reels + today's fresh reel #15) ----------
print('\n######## DREY slot run 12-01..12-13 (teaching reels) ########')
run_rows = []
for v, r in drey_all:
    if r['date'] >= '2026-12-01' and r['is_reel'] == 'True':
        com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
        run_rows.append((r['date'], v, com, r['url']))
# append today's reel #15 (not in CSV)
for p in fresh_feed['drey']:
    if '/reel/' in p['url'] and ets(p['posted_at']).date().isoformat() == TODAY:
        run_rows.append((TODAY, fnum(p['views']), fnum(p['comments']) or 0, p['url']))
run_rows.sort(key=lambda x: (x[0], x[3]))
run_vals = [v for _, v, _, _ in run_rows]
run_coms = [c for _, _, c, _ in run_rows]
print(f"n={len(run_vals)} med={med(run_vals)!r} total_comments={sum(run_coms):.0f}")
for d, v, c, u in run_rows:
    print(f"  {d} views={v:.0f} com={c:.0f} | {u}")

# hashtag check on today's reel
cap15 = ''
for p in fresh_feed['drey']:
    if ets(p['posted_at']).date().isoformat() == TODAY and '/reel/' in p['url']:
        cap15 = str(p.get('caption') or '')
tags = [w for w in cap15.split() if w.startswith('#')]
print(f"reel #15 hashtags: {len(tags)} -> {tags}")

# same-age comparison: reel #14 at ~7.2h yesterday evening read 103 (raw/evening_2026-12-12_posts.json)
print('reel #14 same-age baseline (12-12 6p pull): 103v')

# ---------- 12-12 verdicts (mature reads tonight) ----------
print('\n######## 12-12 POSTS VERDICTS (tonight) ########')
for key, medvals, label in (('drey', drey_reels, 'reels median'),
                            ('kevin', kev_reels, 'reels median'),
                            ('kevin', kev_stats, 'statics median')):
    m = med(medvals)
    for p in fresh_feed[key]:
        dt = ets(p['posted_at'])
        if dt.date().isoformat() != '2026-12-12':
            continue
        v = fnum(p.get('views'))
        ratio = v / m if (v is not None and m) else None
        ageh = (NOW_ET - dt).total_seconds() / 3600
        print(f"{key} {dt.strftime('%I:%M%p')} {('/reel/' in p['url']) and 'REEL' or 'STAT'} age={ageh:.1f}h views={v} vs {label} {m!r} -> {ratio:.2f}x com={p.get('comments')} likes={p.get('likes')}")

# ---------- today's posts (young) ----------
print('\n######## TODAY (2026-12-13) ########')
for key, medvals, label in (('drey', drey_reels, 'reels median'),
                            ('kevin', kev_reels, 'reels median')):
    m = med(medvals)
    for p in fresh_feed[key]:
        dt = ets(p['posted_at'])
        if dt.date().isoformat() != TODAY:
            continue
        v = fnum(p.get('views'))
        ratio = v / m if (v is not None and m) else None
        ageh = (NOW_ET - dt).total_seconds() / 3600
        print(f"{key} {dt.strftime('%I:%M%p')} REEL age={ageh:.1f}h views={v} vs {label} {m!r} -> {ratio:.2f}x com={p.get('comments')} likes={p.get('likes')} skip={p.get('skip')} watch={p.get('watch')}")

# ---------- lookalikes ----------
print('\n######## LOOKALIKES (pm_look_20261213.json) ########')
def flook(x):
    return fnum(x.get('views'))

# Rowan Dec
rowan_dec = [x for x in LK['rowancheung']['reels'] if str(x.get('date') or '').startswith('2026-12')]
rowan_swing_url = 'https://www.instagram.com/reel/DgsvWI1B0Ag/'
rowan_no_swing = [flook(x) for x in rowan_dec if flook(x) is not None and x.get('url') != rowan_swing_url]
print(f"rowan 12-xx n={len(rowan_dec)} | non-swing n={len(rowan_no_swing)} med={med(rowan_no_swing)!r} vals={sorted(rowan_no_swing, reverse=True)}")
for x in rowan_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
rowan_today = [x for x in rowan_dec if str(x.get('date') or '').startswith(TODAY)]
print(f"rowan posted today: {len(rowan_today)}")
# 12-11 anchor + swing deltas vs AM inspire.js values (48232, 331593)
r11 = [x for x in rowan_dec if x.get('url') == 'https://www.instagram.com/reel/Dg0a6_xBqt_/'][0]
print(f"rowan 12-11 now: v={r11.get('views')} c={r11.get('comments')} (AM was 48,232v/9c)")
swing = [x for x in rowan_dec if x.get('url') == rowan_swing_url][0]
print(f"rowan swing now: v={swing.get('views')} c={swing.get('comments')} (AM was 331,593v/74c)")

# Liam
liam = LK['liamottley']['reels']
liam_last = datetime.datetime.strptime(str(liam[0].get('date'))[:19], '%Y-%m-%dT%H:%M:%S')
liam_dark = (NOW_UTC.date() - liam_last.date()).days
print(f"\nliam: last={liam[0].get('date')} dark={liam_dark} days")

# Bedros
bedros_dec = [x for x in LK['bedroskeuilian']['reels'] if str(x.get('date') or '').startswith('2026-12')]
bedros_all_vals = [flook(x) for x in LK['bedroskeuilian']['reels'] if flook(x) is not None]
print(f"\nbedros last-12 med={med(bedros_all_vals)!r}")
for x in bedros_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
bedros_today = [x for x in bedros_dec if str(x.get('date') or '').startswith(TODAY)]
print(f"bedros posted today: {len(bedros_today)}")
b_monster = [x for x in bedros_dec if x.get('url') == 'https://www.instagram.com/reel/Dg0FHhmMLQ4/'][0]
print(f"bedros 12-11 monster now: v={b_monster.get('views')} c={b_monster.get('comments')} (AM was 364,735v/81c)")
b_late = [x for x in bedros_dec if x.get('url') == 'https://www.instagram.com/reel/Dg1WJF9O1ak/'][0]
print(f"bedros 12-12 late now: v={b_late.get('views')} c={b_late.get('comments')} (AM was 6,017v/10c)")

# Meltzer
meltzer_dec = [x for x in LK['davidmeltzer']['reels'] if str(x.get('date') or '').startswith('2026-12')]
gate_url = 'https://www.instagram.com/reel/DgvtaUvhiSd/'
gate = [x for x in meltzer_dec if x.get('url') == gate_url][0]
gv, gc = fnum(gate.get('views')), fnum(gate.get('comments'))
print(f"\nmeltzer gate now: v={gv} c={gc} rate={100.0*gc/gv:.2f}% (AM was 1,432v/209c)")
meltzer_ungated = [x for x in meltzer_dec if str(x.get('date') or '').startswith('2026') and x.get('url') != gate_url and fnum(x.get('views')) is not None and fnum(x.get('views')) < 20000]
print(f"meltzer ungated since 12-09: n={len(meltzer_ungated)} comments range={min(fnum(x.get('comments')) for x in meltzer_ungated):.0f}-{max(fnum(x.get('comments')) for x in meltzer_ungated):.0f}")
for x in meltzer_ungated:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')}")
meltzer_today = [x for x in meltzer_dec if str(x.get('date') or '').startswith(TODAY)]
print(f"meltzer posted today: {len(meltzer_today)}")

# Gerard
gerard_dec = [x for x in LK['gerardadams']['reels'] if str(x.get('date') or '').startswith('2026-12')]
print(f"\ngerard 12-xx n={len(gerard_dec)}")
for x in gerard_dec:
    print(f"  {x.get('date')} v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
gerard_today = [x for x in gerard_dec if str(x.get('date') or '').startswith(TODAY)]
print(f"gerard posted today: {len(gerard_today)}")
for x in gerard_today:
    dt = ets(x.get('date'))
    ageh = (NOW_ET - dt).total_seconds() / 3600
    print(f"  TODAY {dt.strftime('%I:%M%p ET')} age={ageh:.1f}h v={x.get('views')} c={x.get('comments')} | {x.get('url')}")
g10 = [x for x in gerard_dec if x.get('url') == 'https://www.instagram.com/reel/DgxjTxeBDTg/'][0]
print(f"gerard 12-10 anchor now: v={g10.get('views')} c={g10.get('comments')} (AM was 125,148v/81c)")
# gerard last-12 range excluding the 11-21 outlier
gv12 = sorted([flook(x) for x in LK['gerardadams']['reels'] if flook(x) is not None], reverse=True)
print(f"gerard last-12 vals desc: {gv12}")

# Kevin statics vs reels yesterday ratio
print(f"\nkevin yesterday: static 1,030v vs reel ep2 194v -> {1030/194:.2f}x")
