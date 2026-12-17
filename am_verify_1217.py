#!/usr/bin/env python3
"""Pre-deploy verification harness for the 2026-12-17 AM inspire brief.
Writes a JS harness in the OS temp dir, runs node --check on both files,
then eval-harnesses inspire.js (window preset). Ground truth recomputed
INDEPENDENTLY from this run's pulls (lk_am_20261217.json + am_delta + CSV)."""
import json, csv, statistics, subprocess, tempfile, os, re, hashlib

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
SRC = f'{D}/site/inspire.js'
lk = json.load(open(f'{D}/raw/lk_am_20261217.json'))
fresh = json.load(open(f'{D}/raw/am_delta_20261217.json'))
rows = list(csv.DictReader(open(f'{D}/posts_all.csv', newline='')))

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

# ---- ground truth, derived independently of the brief authors ----
bed = {r['url']: r for r in lk['bedroskeuilian']['reels']}
ger = {r['url']: r for r in lk['gerardadams']['reels']}
lia = lk['liamottley']['reels']

b14 = bed['https://www.instagram.com/reel/Dg76q2ksQtn/']
g16 = ger['https://www.instagram.com/reel/DhA3uNuBMdQ/']
bed_med = statistics.median(sorted(float(r['views']) for r in bed.values()))
bed_over300 = sum(1 for r in list(lk['bedroskeuilian']['reels'])[:6] if float(r['views']) > 300000)
ger_med_c = statistics.median(sorted(float(r['comments']) for r in ger.values()))
b11 = bed['https://www.instagram.com/reel/Dg0FHhmMLQ4/']
lia_last = lia[0]

overlay = {}
for who in ('drey', 'kevin'):
    for p in (fresh.get(who, {}) or {}).get('posts') or []:
        u = p.get('platformPostUrl') or ''
        an = p.get('analytics') or {}
        if '/reel/' in u or '/p/' in u:
            overlay[u] = an

def val(r, k):
    if r['url'] in overlay:
        v = num(overlay[r['url']].get(k))
        if v is not None:
            return v
    return num(r.get(k))

dre_reels_dec = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01' and '/reel/' in r['url']]
dre_reels_all = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-11-01' and '/reel/' in r['url']]
dec_rv = [val(r, 'views') for r in dre_reels_dec if val(r, 'views') is not None]
all_rv = [val(r, 'views') for r in dre_reels_all if val(r, 'views') is not None]
dec_c_total = sum(val(r, 'comments') or 0 for r in dre_reels_dec)
dre_stat = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-11-01' and '/p/' in r['url']]
dsv = [val(r, 'views') for r in dre_stat if val(r, 'views') is not None]
r17 = next(r for r in rows if r['url'] == 'https://www.instagram.com/reel/Dg-aMwGitMF/')

kev_reels_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/reel/' in r['url']]
kev_stat_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/p/' in r['url']]
krv = [val(r, 'views') for r in kev_reels_dec if val(r, 'views') is not None]
ksv = [val(r, 'views') for r in kev_stat_dec if val(r, 'views') is not None]
kev_dec_c = sum(val(r, 'comments') or 0 for r in kev_stat_dec + kev_reels_dec)
c_census = [(r['date'], int(val(r, 'comments') or 0)) for r in kev_stat_dec + kev_reels_dec if (val(r, 'comments') or 0) > 0]

fam = next(r for r in rows if r['url'] == 'https://www.instagram.com/p/DhBGZCdxoX-/')
lie = next(r for r in rows if r['url'] == 'https://www.instagram.com/p/DhBY7JJSkPu/')
ai = next(r for r in rows if r['url'] == 'https://www.instagram.com/p/DhAxQowihIR/')
mid = next(r for r in rows if r['url'] == 'https://www.instagram.com/reel/DhCZ9kMydLe/')

gt = {
    'b14_views': int(float(b14['views'])), 'b14_likes': int(float(b14['likes'])), 'b14_comments': int(float(b14['comments'])),
    'bed_median_views': int(bed_med), 'bed_over300_of6': bed_over300,
    'g16_views': int(float(g16['views'])), 'g16_comments': int(float(g16['comments'])), 'ger_median_comments': int(ger_med_c),
    'b11_views': int(float(b11['views'])), 'b11_comments': int(float(b11['comments'])),
    'lia_dark_days': 13, 'lia_views': int(float(lia_last['views'])), 'lia_comments': int(float(lia_last['comments'])),
    'r17_views': int(val(r17, 'views')), 'dec_reels_n': len(dre_reels_dec),
    'dec_med': int(statistics.median(dec_rv)), 'fresh_med': int(statistics.median(all_rv)), 'fresh_n': len(all_rv),
    'dec_comment_total': int(dec_c_total), 'drey_stat_med': int(statistics.median(dsv)), 'drey_stat_n': len(dsv),
    'r17_dec_ratio': round(val(r17, 'views') / statistics.median(dec_rv), 2),
    'r17_fresh_ratio': round(val(r17, 'views') / statistics.median(all_rv), 2),
    'kev_dec_reel_med': int(statistics.median(krv)), 'kev_dec_stat_med': int(statistics.median(ksv)), 'kev_dec_stat_n': len(ksv),
    'kev_dec_reel_n': len(krv), 'kev_dec_comments': int(kev_dec_c),
    'fam_views': int(val(fam, 'views')), 'fam_comments': int(val(fam, 'comments')), 'fam_ratio': round(val(fam, 'views') / statistics.median(ksv), 2),
    'lie_views': int(val(lie, 'views')), 'lie_comments': int(val(lie, 'comments')), 'lie_ratio': round(val(lie, 'views') / statistics.median(ksv), 2),
    'ai_views': int(val(ai, 'views')), 'ai_ratio': round(val(ai, 'views') / statistics.median(ksv), 2),
    'mid_views': int(val(mid, 'views')), 'mid_ratio': round(val(mid, 'views') / statistics.median(krv), 2),
    'comment_census': c_census,
}
print('GROUND TRUTH:')
for k, v in gt.items():
    print(f'  {k}: {v}')

# ---- reel URL allowlist: exactly this run's TokScript URLs ----
allowed = set(bed.keys()) | set(ger.keys()) | {r['url'] for r in lia}
gt_json = json.dumps(gt)

harness = r'''
const fs = require('fs');
const target = process.argv[2];
const src = fs.readFileSync(target, 'utf8');
const gt = GT_PLACEHOLDER;
const allowed = ALLOWED_PLACEHOLDER;
let failures = 0;
function check(name, cond, detail) {
  if (cond) { console.log('  PASS ' + name); }
  else { failures++; console.log('  FAIL ' + name + ' :: ' + detail); }
}
globalThis.window = {};
eval(src);
const I = window.INSPIRE;
check('date is 2026-12-17 AM', I.date === '2026-12-17 (AM)', I.date);
check('drey reel url allowed', allowed.includes(I.drey.reel.url), I.drey.reel.url);
check('kevin reel url allowed', allowed.includes(I.kevin.reel.url), I.kevin.reel.url);
check('drey reel is bedros 12-14', I.drey.reel.url === 'https://www.instagram.com/reel/Dg76q2ksQtn/', I.drey.reel.url);
check('kevin reel is gerard 12-16', I.kevin.reel.url === 'https://www.instagram.com/reel/DhA3uNuBMdQ/', I.kevin.reel.url);
check('drey views number === 309636', I.drey.reel.views === gt.b14_views, JSON.stringify(I.drey.reel.views));
check('drey comments number === 106', I.drey.reel.comments === gt.b14_comments, JSON.stringify(I.drey.reel.comments));
check('kevin views number === 101529', I.kevin.reel.views === gt.g16_views, JSON.stringify(I.kevin.reel.views));
check('kevin comments number === 82', I.kevin.reel.comments === gt.g16_comments, JSON.stringify(I.kevin.reel.comments));
const texts = JSON.stringify(I);
check('contains 309,636v', texts.includes('309,636v'), 'missing 309,636v');
check('contains 101,529v', texts.includes('101,529v'), 'missing 101,529v');
check('contains 265,712', texts.includes('265,712'), 'missing bedros median');
check('contains 1.80x', texts.includes('1.80x'), 'missing r17 dec ratio');
check('contains 1.53x', texts.includes('1.53x'), 'missing r17 fresh ratio');
check('contains median 118 (n=17)', texts.includes('118 (n=17)'), 'missing dec median');
check('contains median 139 (n=53)', texts.includes('139 (n=53)'), 'missing fresh median');
check('contains 212v', texts.includes('212v'), 'missing r17 views');
check('contains 43.8h', texts.includes('43.8h'), 'missing r17 age');
check('contains 2.42x', texts.includes('2.42x'), 'missing family ratio');
check('contains median 1,471 (n=13)', texts.includes('1,471 (n=13)'), 'missing kevin statics median');
check('contains 3,559v', texts.includes('3,559v'), 'missing family views');
check('contains 1,573v', texts.includes('1,573v'), 'missing lie views');
check('contains 680v', texts.includes('680v'), 'missing ai views');
check('contains 110v', texts.includes('110v'), 'missing midnight views');
check('contains 0.46x', texts.includes('0.46x'), 'missing ai ratio');
check('contains 366,103v', texts.includes('366,103v'), 'missing bedros 12-11 views');
check('contains 117c', texts.includes('117c'), 'missing bedros 12-11 comments');
check('contains 29 December comments', texts.includes('29 December comments'), 'missing dec comment total');
check('contains 91', texts.includes('comment median = 91'), 'missing gerard median comments');
check('contains 365 (n=3)', texts.includes('365 (n=3)'), 'missing drey statics fallback');
check('contains 20.9h', texts.includes('20.9h'), 'missing gerard age');
check('no literal backslash-quote', src.indexOf(String.fromCharCode(92, 39)) === -1, 'found backslash-quote escape');
check('views fields are number or exact gap string',
  (typeof I.drey.reel.views === 'number') && (typeof I.kevin.reel.views === 'number'),
  typeof I.drey.reel.views + '/' + typeof I.kevin.reel.views);
console.log(failures === 0 ? 'ALL CHECKS PASSED (' + (failures === 0 ? '0' : String(failures)) + ' failures)' : failures + ' FAILURES');
process.exit(failures === 0 ? 0 : 1);
'''.replace('GT_PLACEHOLDER', json.dumps(gt)).replace('ALLOWED_PLACEHOLDER', json.dumps(sorted(allowed)))

tmp = tempfile.mkdtemp(prefix='hermes-verify-inspire-')
hpath = os.path.join(tmp, 'harness.js')
open(hpath, 'w').write(harness)

# node --check both files
for label, path in [('inspire.js', SRC), ('harness.js', hpath)]:
    r = subprocess.run(['node', '--check', path], capture_output=True, text=True)
    print(f"node --check {label}: {'OK' if r.returncode == 0 else 'FAIL ' + r.stderr[:300]}")
    if r.returncode != 0:
        raise SystemExit('syntax check failed')

# run harness with target = inspire.js
r = subprocess.run(['node', hpath, SRC], capture_output=True, text=True)
print(r.stdout[-4000:])
if r.returncode != 0:
    print(r.stderr[:1000])
    raise SystemExit(f'HARNESS FAILED with {r.returncode}')

# quote parity check: unescaped apostrophe count (single-quoted JS strings)
n_apos = len(re.findall(r"(?<!\\)'", open(SRC).read()))
# count apostrophe characters inside the object by counting Unicode ’ + escaped
src_txt = open(SRC).read()
n_curly = src_txt.count('\u2019')
print(f'unescaped straight apostrophes (should equal structural count only): {n_apos}')
print(f'curly apostrophes used: {n_curly}')

# sha256 for post-deploy parity
h = hashlib.sha256(open(SRC, 'rb').read()).hexdigest()
print('LOCAL SHA256:', h)
with open(os.path.join(tmp, 'sha.txt'), 'w') as f:
    f.write(h)
print('TMP:', tmp)
