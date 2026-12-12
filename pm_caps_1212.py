#!/usr/bin/env python3
"""PM 2026-12-12: full captions for today's 3 feed posts + Kevin posting-time check."""
import json, urllib.request, datetime, csv, statistics

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']

ACCOUNTS = {
    'drey': ('instagram', '6a1c7e1e2b2567671a7f25ee'),
    'kevin': ('instagram', '6a1c97b22b2567671a7ff845'),
}

def get(url):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read().decode()

for name, (platform, aid) in ACCOUNTS.items():
    url = (f"https://getlate.dev/api/v1/analytics?platform={platform}&accountId={aid}"
           f"&fromDate=2026-12-12&toDate=2026-12-12&limit=50&page=1")
    raw = get(url)
    res = json.loads(raw)
    if isinstance(res, dict) and 'result' in res and isinstance(res['result'], str):
        import ast
        try:
            res = ast.literal_eval(res['result'])
        except Exception:
            res = json.loads(res['result'])
    posts = res.get('posts', [])
    print(f"== {name}: {len(posts)} posts today")
    for p in posts:
        u = p.get('platformPostUrl') or ''
        if '/stories/' in u:
            continue
        an = p.get('analytics') or {}
        print('---', u)
        print('   v=', an.get('views'), 'l=', an.get('likes'), 'c=', an.get('comments'))
        print('   FULL CAPTION:')
        print(str(p.get('content') or ''))

# Kevin reel posting-time check since 11-01 (CSV + fresh overlay)
print('\n######## KEVIN REELS BY ET HOUR (since 11-01, fresh overlay on view counts) ########')
FRESH = json.load(open(BASE + '/raw/evening_2026-12-12_posts.json'))
overlay = {}
for key in ('drey', 'kevin'):
    for p in FRESH[key]['posts']:
        an = p.get('analytics') or {}
        if p.get('platformPostUrl') and an.get('views') is not None:
            overlay[p['platformPostUrl']] = (an.get('views'), an.get('comments'))

def ets(ts):
    t = str(ts).replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    dt = datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S')
    return dt - datetime.timedelta(hours=5)

rows = []
for r in csv.DictReader(open(BASE + '/posts_all.csv', newline='', encoding='utf-8')):
    if r['account'] != 'kevin_ig' or r['is_reel'] != 'True':
        continue
    if '/stories/' in (r.get('url') or '') or r['date'] < '2026-11-01':
        continue
    try:
        v = float(r['views'])
    except (TypeError, ValueError):
        continue
    if r['url'] in overlay:
        v = float(overlay[r['url']][0])
        com = float(overlay[r['url']][1] or 0)
    else:
        com = float(r['comments'] or 0)
    dt = ets(r['ts'])
    rows.append((dt, v, com, r['url']))

evening = [(d, v, c) for d, v, c, u in rows if d.hour >= 17]
daytime = [(d, v, c) for d, v, c, u in rows if d.hour < 17]
def stats(x, label):
    vals = [v for _, v, _ in x]
    coms = [c for _, _, c in x]
    print(f"{label}: n={len(vals)} med views={statistics.median(vals)!r} total comments={sum(coms):.0f} commented posts={sum(1 for c in coms if c>0)}")
stats(evening, 'EVENING (5p+ ET)')
stats(daytime, 'DAYTIME (<5p ET)')
print('\ntop 5 kevin reels by views:')
for d, v, c, u in sorted(rows, key=lambda t: -t[1])[:5]:
    print(f"  {d.strftime('%a %m-%d %I:%M%p')} v={v:.0f} c={c:.0f} | {u}")
print('\nall kevin reels with comments:')
for d, v, c, u in sorted(rows, key=lambda t: t[0]):
    if c > 0:
        print(f"  {d.strftime('%a %m-%d %I:%M%p')} v={v:.0f} c={c:.0f} | {u}")
