#!/usr/bin/env python3
"""PM 2026-12-14 calc: every number quoted in tonight's brief, from THIS run's pulls + posts_all.csv.
Fresh overlay: raw/evening_2026-12-14_posts2d.json (12-13..12-14 window) on posts_all.csv (6:31a snapshot).
Lookalikes: pm_look_20261214.json (TokScript, ~6:01-6:19p ET pulls) cross-checked vs pm_look_20261213.json.
AM baselines: site/inspire.js (2026-12-14 AM edition numbers, quoted in-file)."""
import csv, json, statistics, datetime, os

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
CSV = BASE + '/posts_all.csv'
FRESH = json.load(open(BASE + '/raw/evening_2026-12-14_posts2d.json'))
LK = json.load(open(BASE + '/pm_look_20261214.json'))
LKY = json.load(open(BASE + '/pm_look_20261213.json'))
NOW_UTC = datetime.datetime.utcnow().replace(microsecond=0)
NOW_ET = NOW_UTC - datetime.timedelta(hours=5)
TODAY = '2026-12-14'
print('calc now (UTC):', NOW_UTC, '| (ET):', NOW_ET)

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

# ---------- fresh feed posts (12-13..12-14) ----------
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

# full captions of today's founder posts (hashtag / gate checks)
print('\n######## FULL CAPTIONS (today) ########')
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        dt = ets(p['posted_at'])
        if dt.date().isoformat() != TODAY:
            continue
        cap = str(p.get('caption') or '')
        tags = [w for w in cap.split() if w.startswith('#')]
        print(f"--- {key} {dt.strftime('%I:%M%p')} {'REEL' if '/reel/' in p['url'] else 'STATIC'} ({p['url'].rsplit('/', 2)[-2]})")
        print(f"    hashtags={len(tags)} {tags} | has ROOM gate: {'ROOM' in cap.upper()} | len={len(cap)}")
        print(f"    cap: {cap[:400]}")

# ---------- medians with fresh overlay (CSV feed-only since 11-01) ----------
overlay = {}
overlay_com = {}
for key in ('drey', 'kevin'):
    for p in fresh_feed[key]:
        v = fnum(p.get('views'))
        if v is not None:
            overlay[p['url']] = v
        overlay_com[p['url']] = fnum(p.get('comments')) or 0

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

# ---------- Drey slot run 12-01..12-14 (teaching reels, fresh overlay) ----------
print('\n######## DREY slot run 12-01..12-14 (reels) ########')
run_rows = []
for v, r in drey_all:
    if r['date'] >= '2026-12-01' and r['is_reel'] == 'True':
        com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
        run_rows.append((r['date'], v, com, r['url']))
for p in fresh_feed['drey']:
    if '/reel/' in p['url'] and ets(p['posted_at']).date().isoformat() == TODAY:
        run_rows.append((TODAY, fnum(p['views']), fnum(p['comments']) or 0, p['url']))
run_rows.sort(key=lambda x: (x[0], x[3]))
run_vals = [v for _, v, _, _ in run_rows]
run_coms = [c for _, _, c, _ in run_rows]
print(f"n={len(run_vals)} med={med(run_vals)!r} total_comments={sum(run_coms):.0f}")
for d, v, c, u in run_rows:
    print(f"  {d} views={v:.0f} com={c:.0f} | {u}")

# mature slot run (exclude today's young reel #16)
mature_vals = [v for d, v, c, u in run_rows if d != TODAY]
print(f"mature slot run (12-01..12-13) n={len(mature_vals)} med={med(mature_vals)!r}")

# reel #15 verdict (mature, 31h)
r15 = [p for p in fresh_feed['drey'] if '/reel/' in p['url'] and ets(p['posted_at']).date().isoformat() == '2026-12-13']
if r15:
    p = r15[0]
    dt = ets(p['posted_at'])
    ageh = (NOW_ET - dt).total_seconds() / 3600
    m = med(drey_reels)
    print(f"\nreel #15 (12-13 11a): views={p['views']} com={p['comments']} at {ageh:.1f}h -> {fnum(p['views'])/m:.2f}x fresh reels median {m!r} (AM read: 126v/0c at 20.4h)")

# reel #16 young read + daily metrics lag check
r16 = [p for p in fresh_feed['drey'] if '/reel/' in p['url'] and ets(p['posted_at']).date().isoformat() == TODAY]
if r16:
    p = r16[0]
    dt = ets(p['posted_at'])
    ageh = (NOW_ET - dt).total_seconds() / 3600
    print(f"reel #16 (today 11a): views={p['views']} reach={p.get('views') and ''} at {ageh:.1f}h skip={p['skip']} watch={p['watch']} saves={p['saves']}")
dm = json.load(open(BASE + '/daily_drey_ig.json'))
today_dm = [d for d in dm['dailyData'] if d['date'] == TODAY]
if today_dm:
    t = today_dm[0]['metrics']
    print(f"DREY daily-metrics {TODAY}: posts={today_dm[0]['postCount']} impressions={t['impressions']} reach={t['reach']} comments={t['comments']} saves={t['saves']}")
    print(f"  -> per-post views {r16[0]['views']} vs day impressions {t['impressions']}: {'DISAGREE (per-post lag signature)' if t['impressions'] != fnum(r16[0]['views']) else 'AGREE'}")

# ---------- Kevin: mature verdict 12-13, young reads today, skip enumeration, comment run ----------
kr = [p for p in fresh_feed['kevin'] if '/reel/' in p['url'] and ets(p['posted_at']).date().isoformat() == '2026-12-13']
if kr:
    p = kr[0]
    dt = ets(p['posted_at'])
    ageh = (NOW_ET - dt).total_seconds() / 3600
    m = med(kev_reels)
    print(f"\nKEVIN 12-13 5:25p reel: views={p['views']} likes={p['likes']} com={p['comments']} at {ageh:.1f}h -> {fnum(p['views'])/m:.2f}x fresh reels median {m!r} (AM read: 320v/6l/0c at 14.0h; retention best-in-days 7.0s watch, skip 67.6%)")
kty = [p for p in fresh_feed['kevin'] if ets(p['posted_at']).date().isoformat() == TODAY]
for p in kty:
    dt = ets(p['posted_at'])
    ageh = (NOW_ET - dt).total_seconds() / 3600
    tag = 'REEL' if '/reel/' in p['url'] else 'STATIC'
    print(f"KEVIN today {dt.strftime('%I:%M%p')} {tag}: views={p['views']} likes={p['likes']} com={p['comments']} skip={p['skip']} watch={p['watch']} at {ageh:.1f}h")
dmk = json.load(open(BASE + '/daily_kevin_ig.json'))
tdmk = [d for d in dmk['dailyData'] if d['date'] == TODAY]
if tdmk:
    t = tdmk[0]['metrics']
    print(f"KEVIN daily-metrics {TODAY}: posts={tdmk[0]['postCount']} impressions={t['impressions']} reach={t['reach']} likes={t['likes']} comments={t['comments']}")

# Kevin skip rates, last 8 reels (fresh overlay where available)
print('\nKEVIN last 8 reels skip/watch (fresh overlay):')
kr_rows = [(v, r) for v, r in kevin_all if r['is_reel'] == 'True'][-8:]
for p in fresh_feed['kevin']:
    if '/reel/' in p['url']:
        for i, (v, r) in enumerate(kr_rows):
            if r['url'] == p['url']:
                kr_rows[i] = (fnum(p['views']), r)
skips = []
for v, r in kr_rows:
    s = fnum(r['skip'])
    skips.append((r['date'], s, v))
    print(f"  {r['date']} skip={s} views={v:.0f}")
today_skip = fnum(kty[0]['skip']) if kty and '/reel/' in kty[0]['url'] else None
others = [s for d, s, v in skips if s is not None]
if today_skip is not None:
    print(f"today reel skip={today_skip} vs prior max {max(others) if others else None}: {'WORST of recent run' if today_skip > (max(others) if others else -1) else 'not worst'}")

# Kevin comment run on reels since 12-01 (enumerate)
print('\nKEVIN reels since 12-01 (fresh overlay comments):')
krows = [(v, r) for v, r in kevin_all if r['is_reel'] == 'True' and r['date'] >= '2026-12-01']
for v, r in krows:
    com = overlay_com.get(r['url'], fnum(r['comments']) or 0)
    print(f"  {r['date']} views={v:.0f} com={com:.0f} | {r['url'][-15:]}")
for p in fresh_feed['kevin']:
    if '/reel/' in p['url'] and ets(p['posted_at']).date().isoformat() == TODAY:
        print(f"  {TODAY} views={fnum(p['views']):.0f} com={fnum(p['comments']):.0f} | {p['url'][-15:]} (today, young)")

# Kevin 12-12 static vs reel (CSV)
st1212 = [r for r in csv.DictReader(open(CSV, newline='', encoding='utf-8'))
          if r['account'] == 'kevin_ig' and r['date'] == '2026-12-12' and '/p/' in r['url']]
if st1212:
    print(f"\nKEVIN 12-12 static (CSV): views={st1212[0]['views']} | same-day reel 195 -> ratio {fnum(st1212[0]['views'])/195:.2f}x")

# ---------- LOOKALIKES (tonight + cross-check vs yesterday) ----------
print('\n######## LOOKALIKES ########')
def getr(handle, url):
    for x in LK[handle]['reels']:
        if url in x['url']:
            return x
    return None
def getr_y(handle, url):
    for x in LKY.get(handle, {}).get('reels', []):
        if url in x['url']:
            return x
    return None

# Rowan
rw = LK['rowancheung']['reels']
new = [x for x in rw if str(x['date']).startswith(TODAY)]
print(f"rowan: new today = {len(new)}")
if new:
    x = new[0]
    dt = datetime.datetime.strptime(str(x['date'])[:19], '%Y-%m-%dT%H:%M:%S')
    ageh = (NOW_UTC - dt).total_seconds() / 3600
    print(f"  NEW {x['url']} posted {dt.strftime('%I:%M%p')} ET, age={ageh:.1f}h views={x['views']} likes={x['likes']} com={x['comments']}")
dec = [x for x in rw if str(x['date']).startswith('2026-12')]
swing = 'DgsvWI1B0Ag'
nons = [fnum(x['views']) for x in dec if fnum(x['views']) is not None and swing not in x['url'] and not str(x['date']).startswith(TODAY)]
print(f"  Dec reels n={len(dec)}; non-swing excluding today n={len(nons)} med={med(nons)!r} vals={sorted(nons, reverse=True)}")
r11 = getr('rowancheung', 'Dg0a6_xBqt_')
r11y = getr_y('rowancheung', 'Dg0a6_xBqt_')
print(f"  12-11 anchor: tonight v={r11['views']} c={r11['comments']} | yesterday v={r11y['views']} | AM file quoted 52,541")
print(f"  delta since AM: {fnum(r11['views'])-52541:.0f} | delta since yesterday 6p: {fnum(r11['views'])-fnum(r11y['views']):.0f}")
rnew_ratio = fnum(new[0]['views']) / med(nons) if new and med(nons) else None
print(f"  new reel vs non-swing Dec median: {rnew_ratio:.2f}x")

# Bedros
bb = LK['bedroskeuilian']['reels']
bnew = [x for x in bb if str(x['date']).startswith(TODAY)]
print(f"\nbedros: new today = {len(bnew)}")
if bnew:
    x = bnew[0]
    dt = datetime.datetime.strptime(str(x['date'])[:19], '%Y-%m-%dT%H:%M:%S')
    ageh = (NOW_UTC - dt).total_seconds() / 3600
    print(f"  NEW {x['url']} posted {dt.strftime('%I:%M%p')} ET, age={ageh:.1f}h views={x['views']} likes={x['likes']} com={x['comments']}")
    print(f"  caption: {x['caption'][:160]}")
b12 = getr('bedroskeuilian', 'Dg0FHhmMLQ4')
b12y = getr_y('bedroskeuilian', 'Dg0FHhmMLQ4')
print(f"  12-11 anchor tonight: v={b12['views']} l={b12['likes']} c={b12['comments']} | yesterday: v={b12y['views']} l={b12y['likes']} c={b12y['comments']}")
print(f"  -> likes delta {fnum(b12['likes'])-fnum(b12y['likes']):.0f} (NEGATIVE = tonight's Bedros fields unreliable)")
bl = getr('bedroskeuilian', 'Dg1WJF9O1ak')
bly = getr_y('bedroskeuilian', 'Dg1WJF9O1ak')
print(f"  12-12 late reel tonight: v={bl['views']} l={bl['likes']} c={bl['comments']} | yesterday: v={bly['views']} l={bly['likes']} c={bly['comments']}")

# Meltzer
mz = LK['davidmeltzer']['reels']
mznew = [x for x in mz if str(x['date']).startswith(TODAY)]
mzlast = [x for x in mz if str(x['date']).startswith('2026-12-12')]
gate = getr('davidmeltzer', 'DgvtaUvhiSd')
gatey = getr_y('davidmeltzer', 'DgvtaUvhiSd')
print(f"\nmeltzer: new today = {len(mznew)}; last post {mzlast[0]['date'][:16] if mzlast else '?'}")
if mzlast:
    dt = datetime.datetime.strptime(str(mzlast[0]['date'])[:19], '%Y-%m-%dT%H:%M:%S')
    print(f"  dark {(NOW_UTC.date()-dt.date()).days} days")
print(f"  gate reel: tonight c={gate['comments']} | yesterday c={gatey['comments']} | stable: {gate['comments']==gatey['comments']}")
ungated = [x for x in mz if str(x['date']).startswith('2026-12') and 'DgvtaUvhiSd' not in x['url']]
print(f"  ungated Dec reels comment counts: {[x['comments'] for x in ungated]}")

# Gerard
ga = LK['gerardadams']['reels']
ganew = [x for x in ga if str(x['date']).startswith(TODAY)]
g13 = getr('gerardadams', 'Dg5gthbh8NF')
g13y = getr_y('gerardadams', 'Dg5gthbh8NF')
print(f"\ngerard: new today = {len(ganew)}; 12-13 6:28p reel tonight v={g13['views']} l={g13['likes']} c={g13['comments']} vs yesterday v={g13y['views']} l={g13y['likes']} c={g13y['comments']}")
likethree = [x['url'][-8:] for x in ga if str(x.get('likes')) == '3']
print(f"  rows with likes=3 tonight: {len(likethree)} {likethree}")
print(f"  views=0 rows tonight: {sum(1 for x in ga if fnum(x['views']) in (0, None))}/{len(ga)}")

# Liam
print(f"\nliam: {'ERROR: ' + str(LK['liamottley'].get('error'))} — last verified post 2026-12-04 (from 12-13 pull)")
liamy = LKY['liamottley']['reels'][0]['date']
print(f"  yesterday pull newest: {liamy}")

# views availability across tonight's pull
for h in LK:
    vv = [fnum(x.get('views')) for x in LK[h].get('reels', [])]
    print(f"views field {h}: {[v for v in vv if v is not None]}")
