# AM 2026-12-20 founder stats ground truth (posts_all.csv, 6:31a snapshot; csv-module parsing)
import csv, statistics, json

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))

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

out = {}

# DREY: December feed posts
drey_dec = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['date'] >= '2026-12-01']
drey_dec_sorted = sorted(drey_dec, key=lambda r: r['ts'])
out['drey_dec_feed_n'] = len(drey_dec)
out['drey_dec_median_views'] = statistics.median([num(r, 'views') for r in drey_dec]) if drey_dec else None
out['drey_dec_comments_total'] = sum(num(r, 'comments') or 0 for r in drey_dec)
out['drey_dec_rows'] = [
    {'date': r['date'], 'ts': r['ts'], 'is_reel': r['is_reel'], 'theme': r['theme'],
     'views': num(r, 'views'), 'comments': num(r, 'comments'), 'likes': num(r, 'likes'), 'url': r['url']}
    for r in drey_dec_sorted]

# Drey: last feed post
out['drey_last_feed'] = {'ts': drey_dec_sorted[-1]['ts'], 'url': drey_dec_sorted[-1]['url'],
                          'views': num(drey_dec_sorted[-1], 'views'), 'comments': num(drey_dec_sorted[-1], 'comments')} if drey_dec_sorted else None
# Drey: last 6 days feed-post count by date
from collections import Counter
cnt = Counter(r['date'] for r in rows if r['account'] == 'drey_ig' and is_feed(r))
out['drey_feed_by_date_last8'] = {d: cnt.get(d, 0) for d in sorted(cnt)[-8:]}

# Drey: 0-comment feed streak
streak = []
for r in reversed(drey_dec_sorted):
    if (num(r, 'comments') or 0) == 0:
        streak.append({'date': r['date'], 'is_reel': r['is_reel'], 'theme': r['theme'], 'views': num(r, 'views')})
    else:
        break
out['drey_zero_comment_streak'] = {'n': len(streak), 'rows': streak}

# Drey statics all-history median
drey_stat = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'False']
out['drey_statics_all_n'] = len(drey_stat)
out['drey_statics_all_median'] = statistics.median([num(r, 'views') for r in drey_stat]) if drey_stat else None

# Drey best comment reels all-time
drey_reels = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'True']
by_comments = sorted(drey_reels, key=lambda r: -(num(r, 'comments') or 0))[:8]
out['drey_top_comment_reels'] = [
    {'date': r['date'], 'views': num(r, 'views'), 'comments': num(r, 'comments'), 'url': r['url'], 'theme': r['theme']}
    for r in by_comments]

# KEVIN: December feed posts
kev_dec = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['date'] >= '2026-12-01']
kev_dec_sorted = sorted(kev_dec, key=lambda r: r['ts'])
out['kevin_dec_feed_n'] = len(kev_dec)
kev_dec_reels = [r for r in kev_dec if r['is_reel'] == 'True']
kev_dec_stat = [r for r in kev_dec if r['is_reel'] == 'False']
out['kevin_dec_reels_n'] = len(kev_dec_reels)
out['kevin_dec_reels_median'] = statistics.median([num(r, 'views') for r in kev_dec_reels]) if kev_dec_reels else None
out['kevin_dec_statics_n'] = len(kev_dec_stat)
out['kevin_dec_statics_median'] = statistics.median([num(r, 'views') for r in kev_dec_stat]) if kev_dec_stat else None
out['kevin_dec_comments_total'] = sum(num(r, 'comments') or 0 for r in kev_dec)
out['kevin_dec_reel_comments'] = sum(num(r, 'comments') or 0 for r in kev_dec_reels)
out['kevin_dec_static_comments'] = sum(num(r, 'comments') or 0 for r in kev_dec_stat)
out['kevin_dec_rows'] = [
    {'date': r['date'], 'ts': r['ts'], 'is_reel': r['is_reel'], 'theme': r['theme'],
     'views': num(r, 'views'), 'comments': num(r, 'comments'), 'likes': num(r, 'likes'), 'url': r['url']}
    for r in kev_dec_sorted]

# Kevin's 12-19 identity reel detail (the fresh one)
k1220 = [r for r in kev_dec_sorted if r['date'] == '2026-12-19' and r['is_reel'] == 'True']
out['kevin_1219_reel'] = [
    {'ts': r['ts'], 'views': num(r, 'views'), 'comments': num(r, 'comments'), 'likes': num(r, 'likes'),
     'shares': num(r, 'shares'), 'saves': num(r, 'saves'), 'watch_ms': num(r, 'watch_ms'), 'skip': num(r, 'skip'),
     'dur_s': num(r, 'dur_s'), 'url': r['url'], 'theme': r['theme']} for r in k1220]

# Kevin Dec reels sorted by views (top 5) + comment getters
out['kevin_dec_top_reels'] = [
    {'date': r['date'], 'views': num(r, 'views'), 'comments': num(r, 'comments'), 'url': r['url'], 'theme': r['theme']}
    for r in sorted(kev_dec_reels, key=lambda r: -(num(r, 'views') or 0))[:5]]
out['kevin_dec_comment_getters'] = [
    {'date': r['date'], 'is_reel': r['is_reel'], 'views': num(r, 'views'), 'comments': num(r, 'comments'), 'url': r['url']}
    for r in sorted(kev_dec, key=lambda r: -(num(r, 'comments') or 0)) if (num(r, 'comments') or 0) > 0]

# Kevin best comment reels all-time
kev_reels_all = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['is_reel'] == 'True']
by_c = sorted(kev_reels_all, key=lambda r: -(num(r, 'comments') or 0))[:6]
out['kevin_top_comment_reels'] = [
    {'date': r['date'], 'views': num(r, 'views'), 'comments': num(r, 'comments'), 'url': r['url'], 'theme': r['theme']}
    for r in by_c]

# Kevin statics Dec top 3 (compounding check)
out['kevin_dec_top_statics'] = [
    {'date': r['date'], 'ts': r['ts'], 'views': num(r, 'views'), 'comments': num(r, 'comments'), 'url': r['url'], 'theme': r['theme']}
    for r in sorted(kev_dec_stat, key=lambda r: -(num(r, 'views') or 0))[:5]]

print(json.dumps(out, indent=1, default=str))
