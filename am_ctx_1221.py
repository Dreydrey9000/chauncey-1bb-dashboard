# AM 2026-12-21: verify micro-clip history, prior-run deltas, and exact context facts
import csv, json, glob

CSV = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
rows = list(csv.DictReader(open(CSV)))

print('=== Kevin reels with dur_s == 6.0 (micro-clip lane) ===')
for r in rows:
    if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and r['dur_s'] and float(r['dur_s']) == 6.0:
        print(f"{r['ts']} v={r['views']} c={r['comments']} skip={r['skip']} watch={r['watch_ms']} {r['url']}")

print('\n=== Kevin rows dated 2026-12-16..2026-12-18 (any) ===')
for r in rows:
    if r['account'] == 'kevin_ig' and '2026-12-16' <= r['date'] <= '2026-12-18':
        print(f"{r['date']} {r['ts'][:16]} reel={r['is_reel']} v={r['views']} c={r['comments']} dur={r['dur_s']} {r['url'][:60]}")

print('\n=== Kevin 12-20 23:11 static (the 532v young one) ===')
for r in rows:
    if r['account'] == 'kevin_ig' and r['date'] == '2026-12-20':
        print(f"{r['ts']} reel={r['is_reel']} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")

print('\n=== Drey rows 12-16..12-21 (all, incl stories) ===')
for r in rows:
    if r['account'] == 'drey_ig' and r['date'] >= '2026-12-16':
        print(f"{r['date']} {r['ts'][:16]} story={'/stories/' in r['url']} v={r['views']} {r['url'][:70]}")

# prior-run pulls for cross-run deltas
print('\n=== pm_look_1220.json (yesterday 6:05p pull) — rows of interest ===')
pm = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_look_1220.json'))
for h, res in pm.items():
    print('---', h, res.get('status'))
    for r in (res.get('rows') or [])[:5]:
        print(f"   {r['date'][:19]} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")

am = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1220.json'))
print('\n=== am_look_1220.json (yesterday 7:05a pull) — rows of interest ===')
for h, res in am.items():
    print('---', h, res.get('status'))
    for r in (res.get('rows') or [])[:3]:
        print(f"   {r['date'][:19]} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")

print('\n=== pull file mtimes (UTC clock now below) ===')
import os, datetime
for f in ('am_look_1221.json', 'am_look_1220.json', 'pm_look_1220.json', 'am_tr_1221.json'):
    p = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/' + f
    print(f, datetime.datetime.utcfromtimestamp(os.path.getmtime(p)).strftime('%Y-%m-%d %H:%M:%S UTC'))
print('now UTC:', datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S'))

# Drey dark-day count and Kevin 12-19 reel rank among Dec reels
def numf(x):
    try:
        return float(x)
    except (ValueError, TypeError):
        return None

d_last = max(r['ts'] for r in rows if r['account'] == 'drey_ig' and '/stories/' not in r['url'] and r['content'].strip())
print('\nDrey last feed ts:', d_last)
k_dec_reels = sorted([numf(r['views']) for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True'
                      and r['date'] >= '2026-12-01' and r['content'].strip()], reverse=True)
print('Kevin Dec reels sorted desc:', k_dec_reels, '-> rank of 2148:', k_dec_reels.index(2148.0) + 1)
print('2148/521 =', round(2148 / 521, 3))
print('30075/23298 =', round(30075 / 23298, 4), '-> +%.0f%%' % ((30075 / 23298 - 1) * 100))
print('364/118 =', round(364 / 118, 3))
print('118/521 =', round(118 / 521, 3))
print('1823/3167 =', round(1823 / 3167, 3), ' 1976/3167 =', round(1976 / 3167, 3))
