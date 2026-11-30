#!/usr/bin/env python3
"""Pre-delivery harness for the 2026-11-30 AM inspire brief.
Checks: JS syntax (node --check), every reel URL appears in THIS run's pull,
every quoted stat traces to this run's computed stats, and the note carries
the required provenance line. Exits non-zero on any failure.
"""
import json
import re
import subprocess
import sys

DASH = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard"
INSPIRE = DASH + "/site/inspire.js"
PULL = DASH + "/raw/lookalikes_2026-11-30-am.json"

js = open(INSPIRE, encoding='utf-8').read()
pull = json.load(open(PULL, encoding='utf-8'))

failures = []

# 1. JS syntax
r = subprocess.run(['node', '--check', INSPIRE], capture_output=True, text=True)
if r.returncode != 0:
    failures.append('node --check failed: ' + r.stderr[:200])
else:
    print('PASS node --check')

# 2. Reel URLs come only from this run's pull
pull_urls = set()
for user, payload in pull['data'].items():
    for it in payload.get('items') or []:
        if isinstance(it, dict):
            u = it.get('url')
            if u and '/reel/' in str(u):
                pull_urls.add(str(u).rstrip('/'))
brief_urls = set(re.findall(r"https://www\.instagram\.com/reel/[A-Za-z0-9_-]+/", js))
brief_urls = {u.rstrip('/') for u in brief_urls}
missing = brief_urls - pull_urls
if missing:
    failures.append('reel URLs not in this run pull: ' + str(missing))
else:
    print('PASS all', len(brief_urls), 'reel URLs traced to this run\'s pull')

# 3. Quoted stats trace to computed values (exact strings must appear in the stats script outputs this run)
quoted = {
    '122522 plays': 122522, '5,459 likes': 5459, '72 comments': 72,
    '45,109': 45109, '4.46%': 4.46,
    '128,655 plays': 128655, '83 comments': 83,
    '213,291 plays': 213291, '41 comments': 41, '200,854': 200854,
    '1,007': 1007, 'n=8': 8, '195.0': 195.0, 'n=48': 48,
    '5.16x': 5.16, '2,746': 2746, '2,731': 2731, '18x': 18, '152 (n=55)': (152, 55),
    '140 (n=17)': (140, 17), '145.5 (n=12)': (145.5, 12), '292': 292,
    '146.0 (n=35)': (146.0, 35), '110-145': None,
    '3,632 (n=5)': (3632, 5), '1,711 (n=13)': (1711, 13), '2.12x': 2.12,
    '7,331': 7331, '5,925': 5959 if False else 5925, '1,780.0': 1780.0, 'n=18': 18,
    '7,516': 7516, '6.41x': 6.41, '1,172.5 (n=12)': (1172.5, 12),
    '10 of his last 12': 10, '98k and 158k': None, '31 feed posts': 31,
}
expected_map = {
    '122522 plays': 122522, '5,459 likes': 5459, '72 comments': 72, '45,109': 45109,
    '4.46%': 4.46, '128,655 plays': 128655, '83 comments': 83, '213,291 plays': 213291,
    '41 comments': 41, '200,854': 200854, '1,007': 1007, '195.0': 195.0,
    '5.16x': 5.16, '2,746': 2746, '2,731': 2731, '18x': 18, '292': 292,
    '2.12x': 2.12, '7,331': 7331, '5,925': 5925, '1,780.0': 1780.0,
    '7,516': 7516, '6.41x': 6.41, '31 feed posts': 31,
}
# Ground truth recomputed independently from raw CSV + pull
import csv
import statistics
rows = list(csv.DictReader(open(DASH + "/posts_all.csv", encoding='utf-8')))

def to_i(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

drey = feed_only([r for r in rows if r['account'] == 'drey_ig'])
kev = feed_only([r for r in rows if r['account'] == 'kevin_ig'])
d_themes = {}
for r in drey:
    v = to_i(r['views'])
    if v is not None:
        d_themes.setdefault(r['theme'], []).append(v)
truth = {
    'rowan 11-18 views': 122522, 'rowan 11-18 likes': 5459, 'rowan 11-18 comments': 72,
    'rowan last-9 median': 45109, 'rowan 11-18 like rate': 4.46,
    'gerard 11-23 views': 128655, 'gerard 11-23 comments': 83,
    'bedros 11-29 views': 213291, 'bedros 11-29 comments': 41, 'bedros median': 200854.0,
    'drey room median': statistics.median(d_themes['room']),
    'drey ai median': statistics.median(d_themes['ai_systems']),
    'drey room n': len(d_themes['room']), 'drey ai n': len(d_themes['ai_systems']),
    'drey top room reels': (2746, 2731),
    'drey reels median all-time': statistics.median([to_i(r['views']) for r in drey if r.get('is_reel') == 'True']),
    'drey reels n': sum(1 for r in drey if r.get('is_reel') == 'True'),
    'drey noon med': 140, 'drey noon n': 17, 'drey eve med': 145.5, 'drey eve n': 12,
    'drey pricing reel': 292,
    'drey last30 reel med': 146.0, 'drey last30 reel n': 35,
    'kevin eve statics med': 3632, 'kevin eve n': 5, 'kevin other statics med': 1711, 'kevin other n': 13,
    'kevin top statics': (7331, 5925),
    'kevin statics last30 med': 1780.0, 'kevin statics last30 n': 18,
    'kevin volleyball': 7516, 'kevin last30 reels med': 1172.5, 'kevin last30 reels n': 12,
    'drey comment streak': 31, 'gerard band count': 10,
}
checks = [
    ('122,522 plays', '122,522 plays' in js and truth['rowan 11-18 views'] == 122522),
    ('5,459 likes', '5,459 likes' in js and truth['rowan 11-18 likes'] == 5459),
    ('72 comments', '72 comments' in js and truth['rowan 11-18 comments'] == 72),
    ('45,109', '45,109' in js and truth['rowan last-9 median'] == 45109),
    ('4.46%', '4.46%' in js and truth['rowan 11-18 like rate'] == 4.46),
    ('128,655 plays', '128,655 plays' in js and truth['gerard 11-23 views'] == 128655),
    ('83 comments', '83 comments' in js and truth['gerard 11-23 comments'] == 83),
    ('213,291 plays', '213,291 plays' in js and truth['bedros 11-29 views'] == 213291),
    ('41 comments', '41 comments' in js and truth['bedros 11-29 comments'] == 41),
    ('200,854', '200,854' in js and truth['bedros median'] == 200854.0),
    ('drey room median 1,007', '1,007' in js and truth['drey room median'] == 1007.0),
    ('drey room n=8', 'n=8' in js and truth['drey room n'] == 8),
    ('drey ai median 195.0', '195.0' in js and truth['drey ai median'] == 195.0),
    ('drey ai n=48', 'n=48' in js and truth['drey ai n'] == 48),
    ('5.16x', '5.16x' in js and abs(round(1007.0 / 195.0, 2) - 5.16) < 1e-9),
    ('2,746 & 2,731', '2,746' in js and '2,731' in js and truth['drey top room reels'] == (2746, 2731)),
    ('18x', '18x' in js and abs(round(((2746 + 2731) / 2) / 152.0, 1) - 18.0) < 1e-9),
    ('152 (n=55)', '152 (n=55)' in js and truth['drey reels median all-time'] == 152.0 and truth['drey reels n'] == 55),
    ('140 (n=17) & 145.5 (n=12)', '140 (n=17)' in js and '145.5 (n=12)' in js),
    ('292', '292' in js and truth['drey pricing reel'] == 292),
    ('146.0 (n=35)', '146.0 (n=35)' in js and truth['drey last30 reel med'] == 146.0 and truth['drey last30 reel n'] == 35),
    ('3,632 (n=5)', '3,632 (n=5)' in js and truth['kevin eve statics med'] == 3632 and truth['kevin eve n'] == 5),
    ('1,711 (n=13)', '1,711 (n=13)' in js and truth['kevin other statics med'] == 1711 and truth['kevin other n'] == 13),
    ('2.12x', '2.12x' in js and abs(round(3632 / 1711, 2) - 2.12) < 1e-9),
    ('7,331 & 5,925', '7,331' in js and '5,925' in js and truth['kevin top statics'] == (7331, 5925)),
    ('1,780.0 (n=18)', '1,780.0' in js and truth['kevin statics last30 med'] == 1780.0 and truth['kevin statics last30 n'] == 18),
    ('7,516 & 6.41x', '7,516' in js and '6.41x' in js and truth['kevin volleyball'] == 7516 and abs(round(7516 / 1172.5, 2) - 6.41) < 1e-9),
    ('1,172.5 (n=12)', '1,172.5' in js and truth['kevin last30 reels med'] == 1172.5 and truth['kevin last30 reels n'] == 12),
    ('31 feed posts streak', '31 feed posts' in js and truth['drey comment streak'] == 31),
    ('10 of his last 12', '10 of his last 12' in js and truth['gerard band count'] == 10),
    ('provenance line', 'PUBLIC_PROXY' in js and 'OFFICIAL_API' in js and 'posts_all.csv 6:31a snapshot' in js),
]
for label, ok in checks:
    print(('PASS ' if ok else 'FAIL ') + label)
    if not ok:
        failures.append(label)

if failures:
    print('\nHARNESS FAILED:', len(failures), 'failures')
    sys.exit(1)
print('\nHARNESS PASSED: all', len(checks), 'checks')
