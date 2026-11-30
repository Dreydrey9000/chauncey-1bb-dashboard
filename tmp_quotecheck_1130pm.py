#!/usr/bin/env python3
"""PM 2026-11-30: ground-truth every number I plan to quote in the evening brief."""
import csv, json, statistics, datetime

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(BASE + '/posts_all.csv', encoding='utf-8')))

def to_i(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

def med(vals):
    return statistics.median(vals) if vals else None

drey = feed_only([r for r in rows if r['account'] == 'drey_ig'])
kev = feed_only([r for r in rows if r['account'] == 'kevin_ig'])

def ets(ts):
    t = ts.replace('T', ' ').replace('Z', '').replace('+00:00', '').strip()
    return datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S') - datetime.timedelta(hours=5)

# 1. Kevin 5,925 static — find date + confirm 18:00 ET
for r in kev:
    v = to_i(r['views'])
    if v == 5925:
        print('kevin 5925 static:', r['date'], r['ts'], '->', ets(r['ts']).strftime('%a %I:%M%p ET'), r['theme'], r['url'])
    if v == 7331:
        print('kevin 7331 static:', r['date'], ets(r['ts']).strftime('%a %I:%M%p ET'), r['theme'], r['url'])

# 2. Kevin 9-01 send-them reel: 3,414 views, 18 comments
for r in kev:
    if 'Dcwm24nggBE' in r['url']:
        print('kevin 9-01 send-them reel:', r['date'], 'views', r['views'], 'com', r['comments'], r['url'])

# 3. Kevin last-30d max comments
k30 = [r for r in kev if r['date'] >= '2026-11-01']
coms = [(to_i(r['comments']), r['date'], r['url']) for r in k30]
print('kevin last-30d max comments:', max(coms))
coms_all = [(to_i(r['comments']), r['date']) for r in kev if r['comments']]
print('kevin ALL-TIME max comments:', max(coms_all))

# 4. Drey noon autos since 11-01: n=16 med 140
d30 = [r for r in drey if r['date'] >= '2026-11-01']
noon = [to_i(r['views']) for r in d30 if r['is_reel'] == 'True' and ets(r['ts']).hour == 12]
print('drey noon reels since 11-01: n=%d med=%s' % (len(noon), med(noon)))

# 5. Drey 30d reels median 146.0 n=35
dreels30 = [to_i(r['views']) for r in d30 if r['is_reel'] == 'True']
print('drey reels since 11-01: n=%d med=%s' % (len(dreels30), med(dreels30)))

# 6. Drey 11-28 pricing reel 292; 11-12 reel 1,662; 10-27 pair 2,746/2,731
for code in ('DgTf3Epyame', 'DfpjSHOD02u', 'De-58dpFku_', 'De_YYCzAoCq'):
    for r in drey:
        if code in r['url']:
            print(f'drey {code}:', r['date'], 'views', r['views'], ets(r['ts']).strftime('%I:%M%p'), r['theme'])

# 7. Drey zero-comment streak with today's fresh post added
FR = json.load(open(BASE + '/raw/pm_delta_2026-11-30.json'))['fresh']['drey_ig']
fresh_urls = {p['url']: p for p in FR if p['url'] and '/stories/' not in p['url']}
streak = 0
for r in reversed(drey):
    c = to_i(r['comments']) or 0
    if c == 0:
        streak += 1
    else:
        print('drey last commented:', r['date'], r['url'], 'com', r['comments'])
        break
# today's fresh post not in CSV
extra = [p for p in fresh_urls.values() if not any(p['url'] == r['url'] for r in drey)]
print('fresh posts not in CSV:', [(p['url'], p['views'], p['comments']) for p in extra])
if extra and all((to_i(str(p['comments'])) or 0) == 0 for p in extra):
    streak += len(extra)
print('drey zero-comment streak (CSV + fresh):', streak)

# 8. Kevin 5-8p statics since 11-01: med 3,632 (n=5) vs elsewhere 1,711 (n=13)
eve = [to_i(r['views']) for r in k30 if r['is_reel'] == 'False' and 17 <= ets(r['ts']).hour <= 20]
else_ = [to_i(r['views']) for r in k30 if r['is_reel'] == 'False' and not (17 <= ets(r['ts']).hour <= 20)]
print('kevin 5-8p statics: n=%d med=%s' % (len(eve), med(eve)))
print('kevin other statics: n=%d med=%s' % (len(else_), med(else_)))
print('ratio:', round(med(eve) / med(else_), 2))

# 9. Drey today's post: only one ET-today
today = [p for p in fresh_urls.values() if ets(p['posted_at']).date().isoformat() == '2026-11-30']
print('drey ET-today posts:', [(p['url'], p['views'], p['likes'], p['comments']) for p in today])

# 10. Kevin dark hours
last_k = kev[-1]
print('kevin last post:', last_k['date'], ets(last_k['ts']).strftime('%a %I:%M%p ET'), 'views', last_k['views'], last_k['url'])
now_et = datetime.datetime(2026, 11, 30, 18, 5)
print('dark hours:', round((now_et - ets(last_k['ts'])).total_seconds() / 3600, 1))

# 11. Kevin volleyball reel 7,516 and reels median 1,172.5
kr30 = [to_i(r['views']) for r in k30 if r['is_reel'] == 'True']
print('kevin reels since 11-01: n=%d med=%s' % (len(kr30), med(kr30)))
for r in kev:
    if 'DgIUQyCjMAT' in r['url']:
        print('kevin volleyball:', r['date'], 'views', r['views'])
print('volleyball ratio:', round(7516 / 1172.5, 2))

# 12. Bedros 217,784 vs last-12 median
print('bedros: 217784 / 201696.5 =', round(217784 / 201696.5, 2))

# 13. Kevin statics median 1,780 (n=18)
kstat = [to_i(r['views']) for r in k30 if r['is_reel'] == 'False']
print('kevin statics since 11-01: n=%d med=%s' % (len(kstat), med(kstat)))
