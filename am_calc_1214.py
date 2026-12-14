#!/usr/bin/env python3
"""AM 2026-12-14: diff today's TokScript lookalike pull vs yesterday 6p pull; compute all
founder medians/verdicts from posts_all.csv (6:31a) + fresh AM Zernio overlay. Every quoted
number derived here (pitfalls: no mental math, no carried-forward aggregates)."""
import json, csv, statistics, datetime, re

ET = datetime.timezone(datetime.timedelta(hours=-5))
NOW = datetime.datetime.now(ET)
print('NOW ET:', NOW.isoformat())

# ---------- 1. Lookalike diff ----------
def parse_pull(path):
    """Parse tokscript_pull.py text output into {handle: [(date,url,views,comments,likes)]}"""
    out, cur = {}, None
    for line in open(path):
        m = re.match(r'=+ (\w+) =+', line.strip())
        if m and 'instagram' not in line:
            cur = m.group(1); out[cur] = []; continue
        rm = re.match(r'\s*(\S+) \| views=(\S*) likes=(\S*) comments=(\S*) \| (\S+)', line)
        if rm and cur:
            d, v, l, c, u = rm.groups()
            out[cur].append({'date': d, 'url': u,
                             'views': int(v) if v.isdigit() else None,
                             'likes': int(l) if l.isdigit() else None,
                             'comments': int(c) if c.isdigit() else None})
    return out

today = parse_pull('/private/tmp/am_look_1214.txt')
yest_raw = json.load(open('pm_look_20261213.json'))
def parse_yest(res):
    items = None
    if isinstance(res, dict):
        for c in res.get('content') or []:
            if c.get('type') == 'text':
                try: data = json.loads(c['text'])
                except Exception: continue
                if isinstance(data, dict):
                    for k in ('posts', 'reels', 'videos', 'data', 'items', 'results'):
                        if isinstance(data.get(k), list): items = data[k]; break
    return items or []

print('\n===== LOOKALIKE DIFF (vs 12-13 6:02p pull) =====')
for handle in ['liamottley', 'rowancheung', 'bedroskeuilian', 'davidmeltzer', 'gerardadams']:
    ymap = {}
    for it in parse_yest(yest_raw.get(handle, {})):
        u = it.get('url') or it.get('link') or ''
        st = it.get('stats') if isinstance(it.get('stats'), dict) else {}
        it2 = {**it, **st}
        ymap[u] = (it2.get('views'), it2.get('comments'))
    for r in today.get(handle, []):
        yv, yc = ymap.get(r['url'], (None, None))
        if yv is None and r['date'] >= '2026-12-12':
            print(f"  {handle} NEW {r['url']} {r['date']} views={r['views']} likes={r['likes']} c={r['comments']}")
        elif yv is not None:
            dv = (r['views'] or 0) - (yv or 0)
            dc = (r['comments'] or 0) - (yc or 0)
            if r['date'] >= '2026-12-08':
                print(f"  {handle} LIVE {r['url']} {r['date'][:10]} {yv}->{r['views']}v ({dv:+d}) c {yc}->{r['comments']} ({dc:+d}) likes={r['likes']}")

# ---------- 2. Founder CSV + fresh overlay ----------
rows = list(csv.DictReader(open('posts_all.csv')))
for r in rows:
    r['views'] = int(r['views'] or 0); r['comments'] = int(r['comments'] or 0)
    r['likes'] = int(r['likes'] or 0); r['is_reel'] = r['is_reel'] == 'True'

fresh = json.load(open('raw/am_2026-12-14_posts2d.json'))
overlay = {}
for who in ('drey', 'kevin'):
    for p in fresh[who].get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if u and '/stories/' not in u:
            overlay[u] = an
print('\nFRESH OVERLAY keys:', {k.split('/')[-2]: v.get('views') for k, v in overlay.items()})

def feed(acct):
    out = []
    for r in rows:
        if r['account'] != acct: continue
        if '/stories/' in r['url'] or not r['content'].strip(): continue
        out.append(r)
    return out

def since(d, rows_):
    return [r for r in rows_ if r['date'] >= d]

for acct, label in (('drey_ig', 'DREY'), ('kevin_ig', 'KEVIN')):
    fr = [r for r in feed(acct)]
    for r in fr:
        if r['url'] in overlay:
            r['views'] = overlay[r['url']].get('views', r['views']) or 0
            r['comments'] = overlay[r['url']].get('comments', r['comments']) or 0
            r['likes'] = overlay[r['url']].get('likes', r['likes']) or 0
    s = since('2026-11-01', fr)
    reels = [r['views'] for r in s if r['is_reel']]
    stats_ = [r['views'] for r in s if not r['is_reel']]
    print(f"\n{label} since 11-01 (fresh-overlay): reels median {statistics.median(reels)!r} (n={len(reels)}), statics median {statistics.median(stats_)!r} (n={len(stats_)})")
    if acct == 'drey_ig':
        slot = [r for r in since('2026-12-01', fr) if r['is_reel'] and r['url'] in
                (x['url'] for x in since('2026-12-01', fr))]
        # enumerate the 11a teaching run: reels since 12-01 (all are the 11a/noon auto)
        run = [r for r in since('2026-12-01', fr) if r['is_reel']]
        print('  11a-slot teaching run since 12-01 (enumerate):')
        for i, r in enumerate(run, 1):
            print(f"    #{i} {r['date']} {r['views']}v/{r['comments']}c {r['url'].split('/')[-2]}")
        print(f"    run median {statistics.median([r['views'] for r in run])!r} (n={len(run)}), comments total {sum(r['comments'] for r in run)}")
        # 0-comment feed streak since last comment
        last_c = None
        for r in fr:
            if r['comments'] > 0: last_c = r
        streak = 0
        for r in reversed(fr):
            if r['comments'] > 0: break
            streak += 1
        print(f"  last commented feed post: {last_c['date']} {last_c['url'].split('/')[-2]} {last_c['views']}v/{last_c['comments']}c; 0-comment streak since = {streak} feed posts")
        # statics enumerate
        print('  statics since 11-01 (enumerate):')
        for r in s:
            if not r['is_reel']:
                print(f"    {r['date']} {r['views']}v/{r['comments']}c {r['url'].split('/')[-2]}")
    else:
        # Kevin: last commented reel + faith lane rows
        reels_fr = [r for r in fr if r['is_reel']]
        last_c = None
        for r in reels_fr:
            if r['comments'] > 0: last_c = r
        streak = 0
        for r in reversed(reels_fr):
            if r['comments'] > 0: break
            streak += 1
        print(f"  last commented REEL: {last_c['date']} {last_c['url'].split('/')[-2]} {last_c['views']}v/{last_c['comments']}c; reel 0c-run since = {streak}")
        for r in s[-6:]:
            print(f"    {r['date']} reel={r['is_reel']} {r['views']}v/{r['likes']}l/{r['comments']}c theme={r['theme']} cap={r['content'][:60]!r}")

# ages
def age(published_utc):
    t = datetime.datetime.fromisoformat(published_utc.replace('Z', '+00:00'))
    return (NOW - t.astimezone(ET)).total_seconds() / 3600

print('\n===== VERDICT ROWS =====')
for who in ('drey', 'kevin'):
    for p in fresh[who].get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/stories/' not in u:
            print(f"  {who} {u} pub={p['publishedAt']} age={age(p['publishedAt']):.1f}h views={an.get('views')} likes={an.get('likes')} c={an.get('comments')} watchms={an.get('igReelsAvgWatchTime')} skip={an.get('reelsSkipRate')} reach={an.get('reach')}")

# Drey #14 from CSV (not in 2-day pull window)
for r in rows:
    if r['account'] == 'drey_ig' and 'Dg2rsv' in r['url']:
        t = datetime.datetime.fromisoformat(r['ts'])
        print(f"  drey_ig #14 CSV-today {r['url']} age={(NOW - t.astimezone(ET)).total_seconds()/3600:.1f}h views={r['views']} c={r['comments']}")
    if r['account'] == 'drey_ig' and 'DgxiGzfKQID' in r['url']:
        t = datetime.datetime.fromisoformat(r['ts'])
        print(f"  kevin ep1 (DgxiGzfKQID) CSV-today age={(NOW - t.astimezone(ET)).total_seconds()/3600:.1f}h views={r['views']} c={r['comments']} likes={r['likes']}")
    if r['account'] == 'kevin_ig' and 'Dg0d_xwM3qL' in r['url']:
        t = datetime.datetime.fromisoformat(r['ts'])
        print(f"  kevin travel (Dg0d_xwM3qL) CSV-today age={(NOW - t.astimezone(ET)).total_seconds()/3600:.1f}h views={r['views']} c={r['comments']}")
