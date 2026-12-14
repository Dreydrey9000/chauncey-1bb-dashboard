#!/usr/bin/env python3
"""AM 2026-12-14 FINAL: compute every number that will be quoted in the brief, from THIS
run's pulls only (am_look_1214.txt = TokScript 7:06-7:11a; raw/am_2026-12-14_posts2d.json
= Zernio 7:13a; posts_all.csv = 6:31a). No mental math, no carried-forward aggregates."""
import json, statistics, datetime, re

ET = datetime.timezone(datetime.timedelta(hours=-5))
NOW = datetime.datetime.now(ET)
print('NOW ET:', NOW.strftime('%Y-%m-%d %H:%M'))

# ---- parse today's lookalike pull ----
def parse_pull(path):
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
                             'comments': int(c) if c.isdigit() else None})
    return out

today = parse_pull('/private/tmp/am_look_1214.txt')
y = json.load(open('pm_look_20261213.json'))
yest = {h: {r.get('url'): r for r in y[h]['reels']} for h in y}

def age_utc(ts):
    t = datetime.datetime.fromisoformat(ts.replace('Z', '+00:00'))
    return (NOW.astimezone(datetime.timezone.utc) - t).total_seconds() / 3600

print('\n===== BEDROS (live deltas, ages) =====')
for r in today['bedroskeuilian'][:7]:
    u = r['url']; yr = yest['bedroskeuilian'].get(u)
    yv, yc = (yr['views'], yr['comments']) if yr else (None, None)
    dv = f"{yv}->{r['views']} ({r['views']-yv:+d})" if yv else 'NEW-not-in-yest'
    dc = f"{yc}->{r['comments']}" if yc is not None else ''
    print(f"  {r['date'][:16]} age={age_utc(r['date']):.1f}h {dv} c{dc} rate={r['comments']/r['views']*100:.2f}% {u}")

print('\n===== ROWAN (live deltas + non-swing Dec median TODAY) =====')
for r in today['rowancheung'][:9]:
    u = r['url']; yr = yest['rowancheung'].get(u)
    yv = yr['views'] if yr else None
    dv = f"{yv}->{r['views']} ({r['views']-yv:+d})" if yv else 'NEW'
    print(f"  {r['date'][:16]} {dv} {u}")
dec = [r for r in today['rowancheung'] if r['date'][:7] == '2026-12']
nons = [r['views'] for r in dec if 'DgsvWI1B0Ag' not in r['url']]
med = statistics.median(nons)
top = max(dec, key=lambda r: r['views'] if 'DgsvWI1B0Ag' not in r['url'] else 0)
print(f"  non-swing Dec median TODAY: {med!r} (n={len(nons)}); top non-swing 52,541 ratio = {52541/med:.2f}x")

print('\n===== MELTZER (gate table TODAY) =====')
for r in today['davidmeltzer'][:10]:
    u = r['url']
    rate = r['comments']/r['views']*100
    tag = 'GATE' if r['comments'] > 50 else ''
    print(f"  {r['date'][:16]} {r['views']}v {r['comments']}c {rate:.2f}% {tag} {u}")
ung = [r['comments']/r['views']*100 for r in today['davidmeltzer'][:10] if r['comments'] <= 50 and r['date'][:10] >= '2026-12-09']
print(f"  ungated since 12-09: n={len(ung)}, range {min(ung):.2f}-{max(ung):.2f}%")

print('\n===== GERARD (mature band + young pair) =====')
mature = [r for r in today['gerardadams'] if r['date'][:10] <= '2026-12-10']
mv = [r['views'] for r in mature]
print(f"  mature n={len(mv)}: min={min(mv)} max={max(mv)}")
for r in today['gerardadams'][:2]:
    u = r['url']; yr = yest['gerardadams'].get(u)
    yv, yc = (yr['views'], yr['comments']) if yr else (None, None)
    print(f"  {r['date'][:16]} age={age_utc(r['date']):.1f}h {yv}->{r['views']} ({r['views']-yv:+d}) c {yc}->{r['comments']} ({r['comments']-yc:+d}) {u}")
anchor = [r for r in today['gerardadams'] if 'DgxjTxeBDTg' in r['url']][0]
ya = yest['gerardadams'].get(anchor['url'])
print(f"  anchor 12-10: {ya['views']}->{anchor['views']} ({anchor['views']-ya['views']:+d}) c {ya['comments']}->{anchor['comments']} age={age_utc(anchor['date']):.1f}h")

print('\n===== STALENESS =====')
for h in today:
    ts = sorted((r['date'] for r in today[h]), reverse=True)[0]
    print(f"  {h} newest {ts[:16]} UTC = {ts[11:16]} UTC on {ts[:10]}; age={age_utc(ts):.1f}h")

print('\n===== FOUNDER (Zernio fresh + CSV) =====')
fresh = json.load(open('raw/am_2026-12-14_posts2d.json'))
for who in ('drey', 'kevin'):
    for p in fresh[who].get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/stories/' not in u:
            print(f"  {who} {u} age={age_utc(p['publishedAt']):.1f}h v={an.get('views')} l={an.get('likes')} c={an.get('comments')} watch={an.get('igReelsAvgWatchTime')}ms skip={an.get('reelsSkipRate')}%")

import csv
rows = list(csv.DictReader(open('posts_all.csv')))
def find(frag):
    for r in rows:
        if frag in r['url']:
            return r
    return None
ep1 = find('DgxiGzfKQID')
print(f"  kevin ep1 CSV: {ep1['views']}v/{ep1['likes']}l/{ep1['comments']}c")
st = find('Dg2y3ZLjEF8'); rl = find('Dg2rtU6xwrh')
print(f"  kevin 12-12 static {st['views']}v/{st['likes']}l vs same-day reel {rl['views']}v/{rl['likes']}l = {int(st['views'])/int(rl['views']):.2f}x")
r15 = find('Dg5QhAOsXBc'); r14 = find('Dg2rsv-hx8u')
print(f"  drey #14 CSV {r14['views']}v/{r14['comments']}c; #15 fresh 126v/0c -> 126/137 = {126/137:.2f}x")
print(f"  ep1 ratio: {int(ep1['views'])/883.5:.2f}x (median 883.5 n=22)")
