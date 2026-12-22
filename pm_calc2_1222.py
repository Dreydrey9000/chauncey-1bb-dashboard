# PM 2026-12-22 CORRECTED stats — UTC->ET ages, no-double-count overlay medians
import csv, json, statistics
from datetime import datetime, timedelta

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = []
with open(f'{BASE}/posts_all.csv') as f:
    for r in csv.DictReader(f):
        rows.append(r)

def feed(r):
    return '/stories/' not in r['url']

def iv(r, k):
    try:
        return int(float(r[k] or 0))
    except Exception:
        return 0

fresh = json.load(open(f'{BASE}/raw/pm_delta_2026-12-22.json'))['fresh']
ET = timedelta(hours=-5)

def age_h(ts_utc):
    t = datetime.strptime(ts_utc[:19], '%Y-%m-%dT%H:%M:%S') + ET
    now = datetime(2026, 12, 22, 18, 50)
    return round((now - t).total_seconds() / 3600, 1)

print('AGES (ET, now 6:50p):')
kr = [p for p in fresh['kevin_ig'] if '/reel/' in str(p['url'])][0]
ks = [p for p in fresh['kevin_ig'] if '/p/' in str(p['url'])][0]
print('  kevin 11a reel:', age_h(kr['posted_at']), 'h — v', kr['views'], 'l', kr['likes'], 'c', kr['comments'])
print('  kevin 5:16p static:', age_h(ks['posted_at']), 'h — v', ks['views'], 'l', ks['likes'], 'c', ks['comments'])
lk = json.load(open(f'{BASE}/pm_look_1222.json'))
newr = [r for r in lk['bedroskeuilian']['rows'] if 'DhQ8cgDMKOb' in r['url']][0]
print('  bedros new reel:', age_h(newr['date']), 'h — v', newr['views'], 'l', newr['likes'], 'c', newr['comments'])
story = [r for r in lk['bedroskeuilian']['rows'] if 'DhOXeCiMfO1' in r['url']][0]
print('  bedros 12-21 story:', age_h(story['date']), 'h — v', story['views'], 'c', story['comments'])
ana = [r for r in lk['bedroskeuilian']['rows'] if 'DhMGykmstiW' in r['url']][0]
print('  bedros analogy:', age_h(ana['date']), 'h — v', ana['views'], 'c', ana['comments'])
groom = [r for r in lk['gerardadams']['rows'] if 'DhN7c9ahtkE' in r['url']][0]
print('  gerard room:', age_h(groom['date']), 'h — v', groom['views'], 'c', groom['comments'])
lgb = [r for r in lk['liamottley']['rows'] if 'DhGMBB1Njhl' in r['url']][0]
print('  liam goodbye:', age_h(lgb['date']), 'h — v', lgb['views'], 'l', lgb['likes'], 'c', lgb['comments'])

# ---- Kevin Dec medians: CSV + fresh overlay with UPDATES-IN-PLACE and only NEW posts added ----
kev_reels = {r['url']: iv(r, 'views') for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'True' and feed(r)}
kev_statics = {r['url']: iv(r, 'views') for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'False' and feed(r)}
# fresh: only 12-22 posts are NEW; 12-19..12-21 rows already in CSV -> update in place
updates_r, adds_r, updates_s, adds_s = 0, 0, 0, 0
for p in fresh['kevin_ig']:
    u = str(p['url'])
    if '/reel/' in u:
        if u in kev_reels:
            if kev_reels[u] != p['views']:
                print('  UPDATE reel', u[-15:], kev_reels[u], '->', p['views'])
            kev_reels[u] = p['views']; updates_r += 1
        else:
            kev_reels[u] = p['views']; adds_r += 1
    elif '/p/' in u:
        if u in kev_statics:
            if kev_statics[u] != p['views']:
                print('  UPDATE static', u[-15:], kev_statics[u], '->', p['views'])
            kev_statics[u] = p['views']; updates_s += 1
        else:
            kev_statics[u] = p['views']; adds_s += 1
print('fresh reels: %d updates + %d adds ; statics: %d updates + %d adds' % (updates_r, adds_r, updates_s, adds_s))
rv = sorted(kev_reels.values())
sv = sorted(kev_statics.values())
print('KEVIN Dec reels overlay: n =', len(rv), 'median =', repr(statistics.median(rv)))
print('KEVIN Dec statics overlay: n =', len(sv), 'median =', repr(statistics.median(sv)))
csv_rv = sorted(iv(r, 'views') for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'True' and feed(r))
csv_sv = sorted(iv(r, 'views') for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and r['is_reel'] == 'False' and feed(r))
print('KEVIN 6:31a CSV medians: reels', repr(statistics.median(csv_rv)), '(n=%d) ; statics' % len(csv_rv), repr(statistics.median(csv_sv)), '(n=%d)' % len(csv_sv))

# statics family: last three aphorism-register statics
print('\nKevin recent statics (CSV+fresh):')
for u, v in sorted(kev_statics.items(), key=lambda kv: kv[1]):
    print('  ', v, u[-16:])

# 6s micro-clip series
print('\nKevin 6s reel series (v at read): 12-17: 111 ; 12-20: 118 ; 12-22 (7.9h):', kr['views'])
print('16/520 =', round(16 / 520, 3), 'x')

# Drey anchors unchanged
print('\nDREY anchors: Dec reels median 118 (n=17), 1 comment total; statics all-history median 364 (n=6); feed dark since 12-15')
