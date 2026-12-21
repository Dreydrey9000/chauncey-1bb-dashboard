# AM 2026-12-21 founder stats ground truth (posts_all.csv, morning snapshot; csv-module parsing)
import csv, statistics, json
from collections import Counter

CSV = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
rows = list(csv.DictReader(open(CSV)))

def is_feed(r):
    return '/stories/' not in r['url'] and r['content'].strip() != ''

def num(r, k):
    v = r[k]
    if v in ('', None):
        return None
    try:
        return float(v)
    except ValueError:
        return None

def row(r):
    return {'date': r['date'], 'ts': r['ts'], 'is_reel': r['is_reel'], 'theme': r['theme'],
            'views': num(r, 'views'), 'likes': num(r, 'likes'), 'comments': num(r, 'comments'),
            'url': r['url']}

out = {}

# ---------- DREY ----------
d = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['date'] >= '2026-12-01']
d = sorted(d, key=lambda r: r['ts'])
out['drey_dec_rows'] = [row(r) for r in d]
out['drey_dec_n'] = len(d)
dreels = [r for r in d if r['is_reel'] == 'True']
out['drey_dec_reels_n'] = len(dreels)
out['drey_dec_reels_median'] = statistics.median([num(r, 'views') for r in dreels]) if dreels else None
out['drey_dec_comments_total'] = sum(num(r, 'comments') or 0 for r in d)
out['drey_last_feed'] = row(d[-1]) if d else None
cnt = Counter(r['date'] for r in rows if r['account'] == 'drey_ig' and is_feed(r))
out['drey_feed_by_date'] = dict(sorted(cnt.items())[-10:])
scnt = Counter(r['date'] for r in rows if r['account'] == 'drey_ig' and '/stories/' in r['url'])
out['drey_stories_by_date'] = dict(sorted(scnt.items())[-4:])
dstat = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'False']
out['drey_statics_all_n'] = len(dstat)
out['drey_statics_all_median'] = statistics.median([num(r, 'views') for r in dstat]) if dstat else None
drey_reels_all = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'True']
out['drey_top_comment_reels_all'] = [row(r) for r in sorted(drey_reels_all, key=lambda r: -(num(r, 'comments') or 0))[:8]]
streak = []
for r in reversed(d):
    if (num(r, 'comments') or 0) == 0:
        streak.append(row(r))
    else:
        break
out['drey_zero_comment_streak_n'] = len(streak)
out['drey_zero_comment_streak_rows'] = streak

# ---------- KEVIN ----------
k = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['date'] >= '2026-12-01']
k = sorted(k, key=lambda r: r['ts'])
out['kevin_dec_rows'] = [row(r) for r in k]
out['kevin_dec_n'] = len(k)
kreels = [r for r in k if r['is_reel'] == 'True']
kstat = [r for r in k if r['is_reel'] == 'False']
out['kevin_dec_reels_n'] = len(kreels)
out['kevin_dec_reels_median'] = statistics.median([num(r, 'views') for r in kreels]) if kreels else None
out['kevin_dec_statics_n'] = len(kstat)
out['kevin_dec_statics_median'] = statistics.median([num(r, 'views') for r in kstat]) if kstat else None
out['kevin_dec_comments_total'] = sum(num(r, 'comments') or 0 for r in k)
out['kevin_dec_top_reels'] = [row(r) for r in sorted(kreels, key=lambda r: -(num(r, 'views') or 0))[:6]]
out['kevin_dec_top_statics'] = [row(r) for r in sorted(kstat, key=lambda r: -(num(r, 'views') or 0))[:6]]
out['kevin_dec_comment_getters'] = [row(r) for r in sorted(k, key=lambda r: -(num(r, 'comments') or 0)) if (num(r, 'comments') or 0) > 0]
out['kevin_1219_rows'] = [row(r) for r in k if r['date'] == '2026-12-19']
out['kevin_1220_rows'] = [row(r) for r in k if r['date'] == '2026-12-20']
out['kevin_1221_rows'] = [row(r) for r in k if r['date'] == '2026-12-21']
for r in k:
    if r['date'] == '2026-12-20' and r['is_reel'] == 'True':
        out['kevin_1220_reel_full'] = {**row(r), 'shares': num(r, 'shares'), 'saves': num(r, 'saves'),
                                        'watch_ms': num(r, 'watch_ms'), 'skip': num(r, 'skip'), 'dur_s': num(r, 'dur_s')}
kscnt = Counter(r['date'] for r in rows if r['account'] == 'kevin_ig' and '/stories/' in r['url'])
out['kevin_stories_by_date'] = dict(sorted(kscnt.items())[-4:])
k_reels_all = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['is_reel'] == 'True']
out['kevin_top_comment_reels_all'] = [row(r) for r in sorted(k_reels_all, key=lambda r: -(num(r, 'comments') or 0))[:6]]

print(json.dumps(out, indent=1, default=str))
