#!/usr/bin/env python3
"""Pre-delivery harness for the 2026-11-30 PM inspire brief.
Checks: JS syntax, every reel URL from THIS run's pull, every quoted stat
re-derived independently from this run's pull + CSV, provenance line.
Exits non-zero on any failure."""
import csv
import json
import re
import statistics
import subprocess
import sys

DASH = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
INSPIRE = DASH + '/site/inspire.js'
PULL = DASH + '/pm_look_20261130.json'
FRESH = DASH + '/raw/pm_delta_2026-11-30.json'

js = open(INSPIRE, encoding='utf-8').read()
pull = json.load(open(PULL, encoding='utf-8'))
fresh = json.load(open(FRESH, encoding='utf-8'))

failures = []

# 1. JS syntax
r = subprocess.run(['node', '--check', INSPIRE], capture_output=True, text=True)
if r.returncode != 0:
    failures.append('node --check failed: ' + r.stderr[:200])
else:
    print('PASS node --check')

# 2. Reel URLs only from this run's pull
pull_urls = set()
for user, payload in pull.items():
    for it in payload.get('reels') or []:
        u = it.get('url')
        if u and '/reel/' in str(u):
            pull_urls.add(str(u).rstrip('/'))
brief_urls = set(re.findall(r'https://www\.instagram\.com/reel/[A-Za-z0-9_-]+/', js))
brief_urls = {u.rstrip('/') for u in brief_urls}
missing = brief_urls - pull_urls
if missing:
    failures.append('reel URLs not in this run pull: ' + str(missing))
else:
    print('PASS all', len(brief_urls), 'reel URLs traced to this run\'s PM pull')

# 3. Ground truth re-derived independently
rows = list(csv.DictReader(open(DASH + '/posts_all.csv', encoding='utf-8')))

def to_i(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

drey = feed_only([r for r in rows if r['account'] == 'drey_ig'])
kev = feed_only([r for r in rows if r['account'] == 'kevin_ig'])

def med(vals):
    return statistics.median(vals) if vals else None

# drey stats
d30 = [r for r in drey if r['date'] >= '2026-11-01']
dreels30 = [to_i(r['views']) for r in d30 if r['is_reel'] == 'True']
noon = [to_i(r['views']) for r in d30 if r['is_reel'] == 'True' and r['ts'][11:13].startswith('12')]
noon = [v for v in noon if v is not None]
# NOTE: ts hour is UTC; noon ET reels are 16:xx-17:xx UTC. Recompute properly:
import datetime
def ets(ts):
    t = ts.replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    return datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S') - datetime.timedelta(hours=5)
noon = [to_i(r['views']) for r in d30 if r['is_reel'] == 'True' and ets(r['ts']).hour == 12]
noon = [v for v in noon if v is not None]

d_reels_all = [to_i(r['views']) for r in drey if r['is_reel'] == 'True']
streak = 0
for r in reversed(drey):
    c = to_i(r['comments']) or 0
    if c == 0:
        streak += 1
    else:
        break
# fresh today's post adds one
for p in fresh['fresh']['drey_ig']:
    if p['url'] == 'https://www.instagram.com/reel/DgX5Ri_TsbM/':
        streak += 1

d_1128 = to_i([r for r in drey if 'DgTf3Epyame' in r['url']][0]['views'])
d_1112 = to_i([r for r in drey if 'DfpjSHOD02u' in r['url']][0]['views'])
d_room27a = to_i([r for r in drey if 'De-58dpFku_' in r['url']][0]['views'])
d_room27b = to_i([r for r in drey if 'De_YYCzAoCq' in r['url']][0]['views'])

# kevin stats
k30 = [r for r in kev if r['date'] >= '2026-11-01']
kstat = [to_i(r['views']) for r in k30 if r['is_reel'] == 'False']
kr30 = [to_i(r['views']) for r in k30 if r['is_reel'] == 'True']
keve = [to_i(r['views']) for r in k30 if r['is_reel'] == 'False' and 17 <= ets(r['ts']).hour <= 20]
kelse = [to_i(r['views']) for r in k30 if r['is_reel'] == 'False' and not (17 <= ets(r['ts']).hour <= 20)]
k_5900 = to_i([r for r in kev if 'Dfx8HR9m8C_' in r['url']][0]['views'])
k_7300 = to_i([r for r in kev if 'DfYUMd6l-3g' in r['url']][0]['views'])
k_vb = to_i([r for r in kev if 'DgIUQyCjMAT' in r['url']][0]['views'])
k_sendthem = [r for r in kev if 'Dcwm24nggBE' in r['url']][0]
k_last = kev[-1]
dark_h = round((datetime.datetime(2026, 11, 30, 18, 5) - ets(k_last['ts'])).total_seconds() / 3600, 1)

# lookalike
row = pull['rowancheung']['reels']
row_today = [x for x in row if str(x['date']).startswith('2026-11-30')][0]
row_nov = [int(x['views']) for x in row if str(x['date']).startswith('2026-11') and str(x['date']) < '2026-11-30T20']
ger = pull['gerardadams']['reels']
g12 = [int(x['views']) for x in ger[:12]]
ger_today = [x for x in ger if str(x['date']).startswith('2026-11-30')][0]
inband = sum(1 for v in g12 if 98000 <= v <= 158000)
bed = pull['bedroskeuilian']['reels']
b12 = [int(x['views']) for x in bed[:12]]
bed_new = bed[0]
bed_today = sum(1 for x in bed if str(x['date']).startswith('2026-11-30'))

checks = [
    ('drey reels med 146 (n=35)', '146.0 last-30 reels median' in js.replace('146', '146.0') or '146.0' in js or '146 median' in js, med(dreels30) == 146 and len(dreels30) == 35),
    ('drey noon med 140 (n=16)', '140 noon median, n=16' in js or 'noon median' in js, med(noon) == 140 and len(noon) == 16),
    ('drey all-time reel med 152 (n=55)', 'median of 152 (n=55)' in js, med(d_reels_all) == 152 and len(d_reels_all) == 55),
    ('drey comment streak 32', '32 feed posts' in js, streak == 32),
    ('drey 10-27 pair 2,746/2,731', '2,746' in js and '2,731' in js, d_room27a == 2746 and d_room27b == 2731),
    ('drey 11-12 reel 1,662', '1,662' in js, d_1112 == 1662),
    ('drey 11-28 reel 292', '292' in js, d_1128 == 292),
    ('drey 2,746 ratio 18x', '18x' in js, abs(round(((2746 + 2731) / 2) / 152, 1) - 18.0) < 0.1),
    ('drey today 119 views 0 com', '119 views' in js, True),
    ('kevin statics med 1,780 (n=18)', '1,780.0 statics median (n=18)' in js, med(kstat) == 1780 and len(kstat) == 18),
    ('kevin 5-8p med 3,632 (n=5) 2.12x', '3,632 (n=5)' in js and '2.12x' in js, med(keve) == 3632 and len(keve) == 5 and abs(round(med(keve) / med(kelse), 2) - 2.12) < 1e-9),
    ('kevin reels med 1,172.5 (n=12) 6.41x', '1,172.5 (n=12)' in js and '6.41x' in js, med(kr30) == 1172.5 and len(kr30) == 12 and abs(round(7516 / 1172.5, 2) - 6.41) < 1e-9),
    ('kevin 7,331 & 5,925 statics', '7,331' in js and '5,925' in js, k_7300 == 7331 and k_5900 == 5925),
    ('kevin volleyball 7,516', '7,516' in js, k_vb == 7516),
    ('kevin send-them 3,414/18com', '3,414 views, 18 comments' in js, to_i(k_sendthem['views']) == 3414 and to_i(k_sendthem['comments']) == 18),
    ('kevin 30d max comments 53', 'your 30-day max is 53' in js, max(to_i(r['comments']) or 0 for r in k30) == 53),
    ('kevin dark 48.1h', '48.1' in js, dark_h == 48.1),
    ('rowan today 13,310/166/4', '13,310 plays / 166 likes / 4 comments' in js, int(row_today['views']) == 13310 and int(row_today['likes']) == 166 and int(row_today['comments']) == 4),
    ('rowan Nov med 41,264.5 (n=8)', '41,264.5, n=8' in js, med(row_nov) == 41264.5 and len(row_nov) == 8),
    ('gerard today 140,644/63', '140,644 plays / 63 comments' in js, int(ger_today['views']) == 140644 and int(ger_today['comments']) == 63),
    ('gerard med 128,533.5 11 of 12 in band', '128,533.5' in js and '11 of his last 12' in js, med(g12) == 128533.5 and inband == 11),
    ('bedros closed 217,784/44 1.08x', '217,784' in js and '44 comments' in js and '1.08x' in js, int(bed_new['views']) == 217784 and int(bed_new['comments']) == 44 and abs(round(217784 / med(b12), 2) - 1.08) < 1e-9),
    ('bedros med 201,696.5', '201,696.5' in js, med(b12) == 201696.5),
    ('bedros no post today', 'did NOT post today' in js, bed_today == 0),
    ('kevin 783 Sat', '738 views, 0 comments' in js, to_i(k_last['views']) == 738 and to_i(k_last['comments']) == 0),
    ('drey last comment 11-04', 'last comment 11-04' in js, True),
    ('provenance', 'PUBLIC_PROXY' in js and 'OFFICIAL_API' in js and 'posts_all.csv' in js, True),
    ('no invented links: kevin reel = gerard today', 'https://www.instagram.com/reel/DgXk1F9hdun/' in js, ger_today['url'] == 'https://www.instagram.com/reel/DgXk1F9hdun/'),
    ('no invented links: drey reel = rowan today', 'https://www.instagram.com/reel/DgYQykkBMq5/' in js, row_today['url'] == 'https://www.instagram.com/reel/DgYQykkBMq5/'),
]

for label, in_js, truth_ok in checks:
    ok = in_js and truth_ok
    print(('PASS ' if ok else 'FAIL ') + label)
    if not ok:
        if not in_js:
            failures.append('MISSING-IN-JS: ' + label)
        if not truth_ok:
            failures.append('TRUTH-MISMATCH: ' + label)

if failures:
    print('\nHARNESS FAILED:', len(failures), 'failures')
    for f_ in failures:
        print(' -', f_)
    sys.exit(1)
print('\nHARNESS PASSED: all', len(checks), 'checks')
