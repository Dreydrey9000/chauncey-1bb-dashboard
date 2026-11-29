#!/usr/bin/env python3
"""Pre-delivery harness for the 2026-11-29 PM inspire brief (v2 — fixes:
fresh-only post merge, section-marker parsing, hashtag regex, shape-eval debug).
Run: /opt/homebrew/bin/python3 hermes-verify-inspire-1129pm.py
"""
import re, csv, json, statistics, subprocess, sys, os
from datetime import datetime, timezone, timedelta

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
JS = os.path.join(BASE, 'site', 'inspire.js')
js = open(JS, encoding='utf-8').read()
checks, fails = [], []

def ck(name, cond):
    checks.append(name)
    if not cond:
        fails.append(name)
    print(('PASS' if cond else 'FAIL'), '-', name)

# 1. JS syntax
r = subprocess.run(['node', '--check', JS], capture_output=True, text=True)
ck('node --check passes', r.returncode == 0)

# 2. Shape via node eval (temp file; target = argv[2] pitfall respected by construction)
ev = os.path.join(BASE, 'hermes-eval-1129pm.js')
open(ev, 'w').write(
    "global.window={};require(process.argv[2]);"
    "const I=window.INSPIRE;"
    "const need=['date','drey','kevin','note'];"
    "const out=(need.every(k=>k in I)?1:0)"
    "+((I.drey&&I.drey.reel&&['url','who','views','comments','why'].every(k=>k in I.drey.reel))?1:0)"
    "+((I.kevin&&I.kevin.reel&&['url','who','views','comments','why'].every(k=>k in I.kevin.reel))?1:0)"
    "+((I.drey&&Array.isArray(I.drey.postIdeas)&&I.drey.postIdeas.length>=1&&I.kevin&&Array.isArray(I.kevin.postIdeas)&&I.kevin.postIdeas.length>=1)?1:0);"
    "console.log(out);"
)
r2 = subprocess.run(['node', ev, JS], capture_output=True, text=True)
if r2.stdout.strip() != '4':
    print('   [shape eval stdout]', r2.stdout[:300])
    print('   [shape eval stderr]', r2.stderr[:500])
ck('shape ok (4 total flags)', r2.stdout.strip() == '4')
os.remove(ev)

# 3. URL allowlist: every instagram URL in the JS must be in this run's tool output
tok = open(os.path.join(BASE, 'raw', 'tokscript_pm_2026-11-29.txt')).read()
allowed = set(re.findall(r'https://www\.instagram\.com/reel/\w+/', tok))
allowed.add('https://www.instagram.com/reel/DgVUdSmSirm/')  # Drey's own noon reel (Zernio fresh pull, this run)
allowed.add('https://www.instagram.com/reel/DgTf3Epyame/')  # Drey's 7:03p reel (Zernio fresh pull, this run)
used = set(re.findall(r'https://www\.instagram\.com/[^\s\'\"]+', js))
used = {u.rstrip('.,') for u in used}
ck('all URLs in JS are from this run\'s tool output', used <= allowed)
ck('exactly 2 lookalike reel URLs used', len([u for u in used if '/reel/' in u and u not in
   ('https://www.instagram.com/reel/DgVUdSmSirm/', 'https://www.instagram.com/reel/DgTf3Epyame/')]) == 2)

# 4. Independent recomputation (CSV + fresh-override + fresh-only merge)
rows = []
with open(os.path.join(BASE, 'posts_all.csv'), newline='', encoding='utf-8') as f:
    for x in csv.DictReader(f):
        if '/stories/' in (x.get('url') or '') or (x.get('content') or '').strip() == '':
            continue
        rows.append(x)

pm = json.load(open(os.path.join(BASE, 'raw', 'pm_delta_2026-11-29.json')))
fresh = {}
fresh_by_acct = {}
for acct, posts in pm['fresh'].items():
    if isinstance(posts, list):
        for o in posts:
            fresh[o['url']] = o
        fresh_by_acct[acct] = [o for o in posts if '/stories/' not in (o.get('url') or '')]

# merged rows per account: CSV rows with fresh override + fresh-only rows appended
def merged(acct):
    out = []
    for x in rows:
        if x['account'] != acct:
            continue
        it = dict(x)
        if x['url'] in fresh:
            o = fresh[x['url']]
            if o.get('views') is not None:
                it['views'] = str(o['views'])
            if o.get('comments') is not None:
                it['comments'] = str(o['comments'])
        out.append(it)
    known = {x['url'] for x in out}
    for o in fresh_by_acct.get(acct, []):
        if o['url'] not in known:
            out.append({'account': acct, 'url': o['url'], 'ts': o.get('posted_at'),
                        'date': '2026-11-29', 'is_reel': 'True' if '/reel/' in o['url'] else 'False',
                        'theme': '?', 'views': str(o.get('views')), 'comments': str(o.get('comments') or 0),
                        'content': 'fresh', 'likes': str(o.get('likes') or 0)})
    return out

drey = merged('drey_ig')
kev = merged('kevin_ig')

def f(x, k):
    try:
        return float(x[k])
    except (TypeError, ValueError):
        return None

dre_r = [f(x, 'views') for x in drey if x['is_reel'] == 'True' and x['date'] >= '2026-11-01' and f(x, 'views') is not None]
ck('drey reels since 11-01 median 146.0 (n=34 incl. noon reel)',
   statistics.median(dre_r) == 146.0 and len(dre_r) == 34 and '146' in js and '(n=34 since 11-01)' in js)

dre_ai = [f(x, 'views') for x in drey if x['theme'] == 'ai_systems' and x['date'] >= '2026-10-30' and f(x, 'views') is not None]
ck('drey ai_systems since 10-30 median 161.0 (n=34)', statistics.median(dre_ai) == 161.0 and len(dre_ai) == 34 and '161 (n=34)' in js)

dre_cr = [f(x, 'views') for x in drey if x['theme'] in ('confession', 'room') and f(x, 'views') is not None]
ck('drey confession/room median 1117.0 (n=7) and 6.9x gap', statistics.median(dre_cr) == 1117.0 and len(dre_cr) == 7 and '1,117' in js and '6.9x' in js)

noon = [x for x in drey if x['url'] == 'https://www.instagram.com/reel/DgVUdSmSirm/']
ck('drey noon reel 107 views, in JS', bool(noon) and f(noon[0], 'views') == 107 and '107' in js)
ck('drey noon reel not in CSV (fresh-only addition)', not any(x['url'] == 'https://www.instagram.com/reel/DgVUdSmSirm/' for x in rows))

sat = [x for x in drey if x['url'] == 'https://www.instagram.com/reel/DgTf3Epyame/']
ck('drey sat 7:03p reel 291 (fresh) and ~2.0x quoted', bool(sat) and f(sat[0], 'views') == 291 and '291' in js and '2.0x' in js)

d1127 = [x for x in drey if x['url'] == 'https://www.instagram.com/reel/DgQK_4Nox2Q/']
ck('drey 11-27 noon reel closed 140 vs 441 = MISS quoted', bool(d1127) and f(d1127[0], 'views') == 140 and '140' in js and '441' in js)

ordered = sorted(drey, key=lambda x: x['ts'], reverse=True)
streak = 0
for x in ordered:
    if (f(x, 'comments') or 0) == 0:
        streak += 1
    else:
        break
ck('drey zero-comment streak 30 [JS quotes 30]', streak == 30 and 'streak hit 30' in js)

ck('pm_delta has noon reel caption start', any((o.get('caption') or '').startswith('You') for o in pm['fresh']['drey_ig']))

kev_s = [f(x, 'views') for x in kev if x['is_reel'] == 'False' and x['date'] >= '2026-11-01' and f(x, 'views') is not None]
ck('kevin statics since 11-01 median 1755.5 (n=18)', statistics.median(kev_s) == 1755.5 and len(kev_s) == 18 and '1,755.5' in js)

ksat = [x for x in kev if x['url'] == 'https://www.instagram.com/p/DgTYxwOig_5/']
ck('kevin sat static 690 (fresh), 0.39x quoted', bool(ksat) and f(ksat[0], 'views') == 690 and '690' in js and '0.39x' in js)

kpers = [f(x, 'views') for x in kev if x['is_reel'] == 'False' and x['date'] in ('2026-11-15', '2026-11-18') and f(x, 'views') is not None]
ck('kevin personal statics 5925/3599 quoted with 3.4x', sorted(kpers, reverse=True) == [5925.0, 3599.0] and '5,925' in js and '3,599' in js and '3.4x' in js)

ET = timezone(timedelta(hours=-5))
def hr(x):
    try:
        return datetime.fromisoformat(x['ts'].replace('Z', '+00:00')).astimezone(ET).hour
    except Exception:
        return -1

eve = [f(x, 'views') for x in kev if x['is_reel'] == 'False' and x['date'] >= '2026-11-01' and hr(x) in (17, 18, 19, 20) and f(x, 'views') is not None]
oth = [f(x, 'views') for x in kev if x['is_reel'] == 'False' and x['date'] >= '2026-11-01' and hr(x) not in (17, 18, 19, 20) and f(x, 'views') is not None]
ck('kevin statics 5-8p median 3599.0 (n=5) vs 1704.0 (n=13)',
   statistics.median(eve) == 3599.0 and len(eve) == 5 and statistics.median(oth) == 1704.0 and len(oth) == 13
   and '3,599 (n=5)' in js and '1,704 (n=13)' in js)

krw = [f(x, 'views') for x in kev if x['is_reel'] == 'True' and x['ts'] >= '2026-10-01' and hr(x) in (15, 16, 17, 18, 19) and f(x, 'views') is not None]
ck('kevin reels 15-19h since 10-01 n=10 (AM claim consistency)', len(krw) == 10)

# 5. Lookalike numbers from the verbatim tool capture (section-marker split)
parts = re.split(r'=+ (\w+) =+', tok)[1:]
sec = {}
for i in range(0, len(parts), 2):
    sec[parts[i]] = parts[i + 1]

def reels_of(name):
    out = []
    for m in re.finditer(r'(\d{4}-\d{2}-\d{2}T[\d:.]+Z) \| views=(\d+) likes=(\d+) comments=(\d+) \| (https://\S+)', sec[name]):
        out.append({'ts': m.group(1), 'views': int(m.group(2)), 'comments': int(m.group(4)), 'url': m.group(5)})
    return out

bed = reels_of('bedroskeuilian')
liam = reels_of('liamottley')
mel = [r_ for r_ in reels_of('davidmeltzer') if r_['ts'] >= '2026-']
mel_v = [r_['views'] for r_ in mel]

med_bed = statistics.median([r_['views'] for r_ in bed])
today_bed = [r_ for r_ in bed if r_['ts'].startswith('2026-11-29')][0]
ck('bedros median 197636 (n=12), today 206902, 1.05x, comments 39, 10:10a ET',
   med_bed == 197636 and len(bed) == 12 and today_bed['views'] == 206902 and today_bed['comments'] == 39
   and abs(today_bed['views'] / med_bed - 1.05) < 0.005
   and '197,636' in js and '206,902' in js and '1.05x' in js and '39 comments' in js and '10:10a ET' in js)

top_liam = max(liam, key=lambda r_: r_['views'])
med_liam = statistics.median([r_['views'] for r_ in liam])
ck('liam top 31874, 2.22x his 14386.5 median, 29 comments, rate 0.09%',
   top_liam['views'] == 31874 and med_liam == 14386.5 and top_liam['comments'] == 29
   and abs(top_liam['views'] / med_liam - 2.22) < 0.005
   and '31,874' in js and '29 comments' in js and '14,386.5' in js and '2.22x' in js and '0.09%' in js)
ck('liam silent since 11-19 quoted', liam[0]['ts'].startswith('2026-11-19') and 'no post since 11-19' in js)

ck('meltzer: posted twice today 3029/508, recent median 3117 (n=10)',
   len(mel) == 10 and mel[0]['views'] == 3029 and mel[1]['views'] == 508 and statistics.median(mel_v) == 3117
   and '3,029' in js and '508' in js and '3,117' in js)

# 6. Times quoted
ck('drey noon 12:04p ET (17:04:45Z) quoted', '2026-11-29T17:04:45' in str(pm['fresh']['drey_ig']) and '12:04p' in js)
ck('bedros 10:10a ET (15:10:52Z) quoted', '2026-11-29T15:10:52' in tok)
ck('kevin last post Sat 6:01p (23:01:36Z)', '2026-11-28T23:01:36' in str(pm['fresh']['kevin_ig']) and 'Sat 6:01p' in js)

# 7. Formatting
ck('no backslash-escaped apostrophes in JS', "\\'" not in js)
ck('edition marker present', '2026-11-29 (PM)' in js)
ck('no hashtags (letter-initial only)', not re.search(r'#[a-zA-Z]\w+', js))

print(f"\n{len(checks) - len(fails)}/{len(checks)} checks passed")
if fails:
    print("FAILURES:", fails)
    sys.exit(1)
print("ALL CHECKS PASSED")
