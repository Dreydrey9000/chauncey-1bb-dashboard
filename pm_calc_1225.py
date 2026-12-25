# PM 2026-12-25 calc — every number quoted in the evening brief, computed from THIS run's pulls
import json, csv, statistics
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
ET = timezone(timedelta(hours=-5))
now_utc = datetime.now(timezone.utc)  # live clock at calc time (~6:15p ET)

look = json.load(open(BASE / 'pm_look_1225.json'))       # this run 6:05p ET
look_am = json.load(open(BASE / 'am_look_1225.json'))    # this morning 7:05a ET
zern = json.load(open(BASE / 'raw/pm_zernio_1225.json'))['accounts']  # this run 6:10p ET

rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    r['views_n'] = int(r['views']) if r['views'] not in ('', None) else None
    r['comments_n'] = int(r['comments']) if r['comments'] not in ('', None) else None
    r['is_reel_b'] = r['is_reel'] == 'True'
    r['is_story'] = '/stories/' in (r['url'] or '')

# fresh overlay from tonight's Zernio (12-22..12-25)
overlay = {}
for acct, d in zern.items():
    for p in d['posts']:
        if p['url'] and '/stories/' not in p['url']:
            overlay[p['url']] = p

def val(r, field):
    u = r['url']
    if u in overlay and overlay[u].get(field) is not None:
        return overlay[u][field]
    return r['views_n'] if field == 'views' else r['comments_n']

def ageh(iso):
    dt = datetime.fromisoformat(str(iso).replace('Z', '+00:00'))
    return (now_utc - dt).total_seconds() / 3600

print('now_utc = %s  (%.1fh ET)' % (now_utc.isoformat(), now_utc.astimezone(ET).hour))

print()
print('================ FOUNDER TODAY (12-25) ================')
for acct in ('drey_ig', 'kevin_ig'):
    todays = [r for r in rows if r['account'] == acct and r['date'] == '2026-12-25']
    print(acct, 'CSV rows dated 12-25:', len(todays))
    zp = [p for p in zern.get(acct, {}).get('posts', []) if (p['publishedAt'] or '')[:10] == '2026-12-25']
    print(acct, 'Zernio posts 12-25:', len(zp))
    for p in zp:
        print('   ', p['publishedAt'], 'v=%s c=%s' % (p['views'], p['comments']), p['url'])

# DREY feed status
drey_feed = [r for r in rows if r['account'] == 'drey_ig' and not r['is_story']]
last_feed = max(drey_feed, key=lambda r: r['ts'])
last_dt = datetime.fromisoformat(last_feed['ts'].replace('Z', '+00:00'))
dark_h = (now_utc - last_dt).total_seconds() / 3600
print('DREY last FEED post: %s (%.1fh ago = %.1f days)' % (last_feed['ts'], dark_h, dark_h / 24))

drey_dec_reels = [r for r in drey_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
dv = [val(r, 'views') for r in drey_dec_reels]
dc = [val(r, 'comments') for r in drey_dec_reels]
print('DREY Dec reels: n=%d median=%s total_comments=%d' % (len(dv), repr(statistics.median(dv)), sum(c or 0 for c in dc)))

drey_dec_statics = [r for r in drey_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
dsv = [val(r, 'views') for r in drey_dec_statics]
print('DREY Dec statics: %s' % ('n=%d median=%s' % (len(dsv), repr(statistics.median(dsv))) if dsv else 'none'))
drey_all_statics = [r for r in drey_feed if not r['is_reel_b']]
asv = [val(r, 'views') for r in drey_all_statics if val(r, 'views') is not None]
print('DREY all-history statics: n=%d median=%s' % (len(asv), repr(statistics.median(asv))))
for r in drey_all_statics:
    print('    %s %s v=%s c=%s' % (r['date'], r['ts'][11:16], val(r, 'views'), val(r, 'comments')))

# KEVIN feed status
kev_feed = [r for r in rows if r['account'] == 'kevin_ig' and not r['is_story']]
kev_last = max(kev_feed, key=lambda r: r['ts'])
print('KEVIN last FEED post: %s | %s' % (kev_last['ts'], kev_last['url']))
kev_dec_reels = [r for r in kev_feed if r['is_reel_b'] and r['date'] >= '2026-12-01']
kv = [val(r, 'views') for r in kev_dec_reels]
kc = [val(r, 'comments') for r in kev_dec_reels]
print('KEVIN Dec reels: n=%d median=%s total_comments=%d' % (len(kv), repr(statistics.median(kv)), sum(c or 0 for c in kc)))

kev_dec_statics = [r for r in kev_feed if not r['is_reel_b'] and r['date'] >= '2026-12-01']
ksv = [val(r, 'views') for r in kev_dec_statics]
print('KEVIN Dec statics: n=%d median=%s' % (len(ksv), repr(statistics.median(ksv))))

print()
print('================ VERDICTS ON STANDING PREDICTIONS ================')
# 1. Drey 12-25 11a prediction: GPT-2 reel ships or static fallback. Check:
print('DREY 12-25 prediction: did anything ship in the 11a slot?')
drey_today_z = [p for p in zern.get('drey_ig', {}).get('posts', []) if 'stories' not in p['url'] and (p['publishedAt'] or '')[:10] == '2026-12-25']
print('   feed posts today (Zernio):', [(p['publishedAt'][11:16], p['views'], p['comments']) for p in drey_today_z])

# 2. Kevin 12-24 reel final mark (12-26 11:01a): current read
k124 = next((p for p in zern.get('kevin_ig', {}).get('posts', []) if p['url'] == 'https://www.instagram.com/reel/DhVlPJMycaO/'), None)
if k124:
    k124_age = ageh('2026-12-24T16:01:08.000Z')
    print('KEVIN 12-24 reel DhVlPJMycaO: %sv/%sc at age %.1fh (final mark 12-26 11:01a ET)' % (k124['views'], k124['comments'], k124_age))

# 3. Kevin 12-23 confession static final 48h mark (9:21a today) — beat verdict
k123 = next((p for p in zern.get('kevin_ig', {}).get('posts', []) if p['url'] == 'https://www.instagram.com/p/DhS1IJgCOaP/'), None)
if k123:
    k123_age = ageh('2026-12-23T14:21:27.000Z')
    print('KEVIN 12-23 confession static DhS1IJgCOaP: %sv/%sc at age %.1fh' % (k123['views'], k123['comments'], k123_age))

# 4. Kevin stories today
kstories = [p for p in zern.get('kevin_ig', {}).get('posts', []) if 'stories' in p['url'] and (p['publishedAt'] or '')[:10] == '2026-12-25']
print('KEVIN stories today:', [(p['publishedAt'][11:16], p['views'], p['comments']) for p in kstories])

print()
print('================ LOOKALIKES (PUBLIC_PROXY, ~6:05p ET) ================')

# BEDROS — new Christmas Day reel + holiday streak
b_rows = look['bedroskeuilian']['rows']
b_am = {r['url']: r for r in look_am['bedroskeuilian']['rows']}
b_med = statistics.median([r['views'] for r in b_rows])
print('BEDROS 12-reel median: %s' % repr(b_med))
b_new = b_rows[0]
print('BEDROS NEW %s: %sv/%sc age=%.1fh cap=%r' % (b_new['url'], b_new['views'], b_new['comments'], ageh(b_new['date']), (b_new['caption'] or '')[:60]))
md = next((x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhWCLRWMA_P/'), None)
if md:
    print('BEDROS 12-24 morning-discipline DhWCLRWMA_P: %sv/%sc (am: %sv/%sc -> %+dv/+%dc) age=%.1fh' % (
        md['views'], md['comments'], b_am.get(md['url'], {}).get('views'), b_am.get(md['url'], {}).get('comments'),
        md['views'] - (b_am.get(md['url'], {}).get('views') or 0), (md['comments'] or 0) - (b_am.get(md['url'], {}).get('comments') or 0), ageh(md['date'])))
conv = next(x for x in b_rows if x['url'] == 'https://www.instagram.com/reel/DhQ8cgDMKOb/')
print('BEDROS conviction 12-22 DhQ8cgDMKOb: %sv/%sc (am: %sv/%sc)' % (conv['views'], conv['comments'], b_am.get(conv['url'], {}).get('views'), b_am.get(conv['url'], {}).get('comments')))
v_sorted = sorted([r['views'] for r in b_rows], reverse=True)
print('BEDROS views sorted desc:', v_sorted)
print('BEDROS dec dates:', [r['date'][:10] for r in b_rows if r['date'] >= '2026-12-01'])
new_rank = v_sorted.index(b_new['views']) + 1
print('BEDROS new reel rank by views: #%d of 12 | ratio vs 12-median: %.2fx' % (new_rank, b_new['views'] / b_med))

# GERARD — new young reel + room reel
g_rows = look['gerardadams']['rows']
g_med = statistics.median([r['views'] for r in g_rows])
g_am = {r['url']: r for r in look_am['gerardadams']['rows']}
print('GERARD 12-reel median: %s' % repr(g_med))
g_new = g_rows[0]
print('GERARD NEW %s: %sv/%sc age=%.1fh' % (g_new['url'], g_new['views'], g_new['comments'], ageh(g_new['date'])))
room = next((x for x in g_rows if x['url'] == 'https://www.instagram.com/reel/DhN7c9ahtkE/'), None)
if room:
    print('GERARD room 12-21 DhN7c9ahtkE: %sv/%sc (am: %sv/%sc -> %+dv/+%dc) age=%.1fh' % (
        room['views'], room['comments'], g_am.get(room['url'], {}).get('views'), g_am.get(room['url'], {}).get('comments'),
        room['views'] - (g_am.get(room['url'], {}).get('views') or 0), (room['comments'] or 0) - (g_am.get(room['url'], {}).get('comments') or 0), ageh(room['date'])))
pressure = next((x for x in g_rows if x['url'] == 'https://www.instagram.com/reel/DhTNtHoh3-n/'), None)
if pressure:
    print('GERARD pressure 12-23 DhTNtHoh3-n: %sv/%sc (am: %sv/%sc)' % (pressure['views'], pressure['comments'], g_am.get(pressure['url'], {}).get('views'), g_am.get(pressure['url'], {}).get('comments')))

# LIAM
l_rows = look['liamottley']['rows']
l_med = statistics.median([r['views'] for r in l_rows])
l_am = {r['url']: r for r in look_am['liamottley']['rows']}
print('LIAM 12-reel median: %s | newest: %s %s' % (repr(l_med), l_rows[0]['date'][:16], l_rows[0]['url']))
GB = 'https://www.instagram.com/reel/DhGMBB1Njhl/'
gb = next(x for x in l_rows if x['url'] == GB)
print('LIAM goodbye %s: %sv/%sc (am: %sv/%sc -> %+dv/+%dc) = %.2fx median' % (
    GB, gb['views'], gb['comments'], l_am.get(GB, {}).get('views'), l_am.get(GB, {}).get('comments'),
    gb['views'] - (l_am.get(GB, {}).get('views') or 0), (gb['comments'] or 0) - (l_am.get(GB, {}).get('comments') or 0), gb['views'] / l_med))

# MELTZER — 2 new reels today
m_rows = look['davidmeltzer']['rows']
m_med = statistics.median([r['views'] for r in m_rows])
print('MELTZER 12-reel median: %s' % repr(m_med))
for r in m_rows[:2]:
    print('MELTZER %s %s: %sv/%sc age=%.1fh ratio=%.2fx' % (r['date'][:16], r['url'], r['views'], r['comments'], ageh(r['date']), (r['views'] or 0) / m_med))
m901 = next(x for x in m_rows if x['url'] == 'https://www.instagram.com/reel/DhX8ZH3JdjA/')
print('MELTZER 9:01a luck reel: %sv/%sc age=%.1fh' % (m901['views'], m901['comments'], ageh(m901['date'])))
# 12-24 reels delta
for u, name in [('https://www.instagram.com/reel/DhWVZpGifbM/', '12-24 11:01p'), ('https://www.instagram.com/reel/DhVXjqWqo-p/', '12-24 9:01a')]:
    r = next((x for x in m_rows if x['url'] == u), None)
    if r:
        print('MELTZER %s: %sv/%sc age=%.1fh' % (name, r['views'], r['comments'], ageh(r['date'])))

# ROWAN
r_rows = look['rowancheung']['rows']
r_med = statistics.median([r['views'] for r in r_rows])
print('ROWAN 12-reel median: %s | newest: %s %s' % (repr(r_med), r_rows[0]['date'][:16], r_rows[0]['url']))

# 6:31a CSV story rows for Drey 12-24 (for context)
drey_stories_recent = [r for r in rows if r['account'] == 'drey_ig' and r['is_story'] and r['date'] >= '2026-12-24']
print('DREY stories 12-24+ (CSV+overlay):', [(r['ts'][11:16], val(r, 'views'), val(r, 'comments')) for r in drey_stories_recent])

print()
print('================ EXTRA GUARDRAIL NUMBERS ================')
# Kevin Dec reels day-of-week 7p-ish slot pattern? Enumerate recent reels with fresh values
print('KEVIN Dec reels (fresh):')
for r in kev_dec_reels:
    print('    %s v=%s c=%s | %s' % (r['ts'][:16], val(r, 'views'), val(r, 'comments'), r['url'].rsplit('/', 2)[-2]))
# Kevin 12-22 4p reel fresh value:
k122 = next((p for p in zern.get('kevin_ig', {}).get('posts', []) if p['url'] == 'https://www.instagram.com/reel/DhQbpPPJP18/'), None)
if k122:
    print('KEVIN 12-22 reel DhQbpPPJP18: %sv/%sc' % (k122['views'], k122['comments']))
