# AM 2026-12-19 quote computation — every number that will appear in the brief, derived here
import json, statistics, csv

look = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1219.json'))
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

q = {}

# Liam goodbye reel (Dec 18, ~7.3h old at 7:52a ET pull... compute age: posted 2026-12-18T16:31 ET? date string is local? Assume UTC 16:31 = 11:31a ET. Pull at 7:52a ET 12-19 = ~20.4h)
from datetime import datetime, timezone, timedelta
ET = timezone(timedelta(hours=-5))
pull = datetime(2026, 12, 19, 7, 52, tzinfo=ET)
liam_post = datetime(2026, 12, 18, 16, 31, tzinfo=timezone.utc).astimezone(ET)
q['liam_age_h'] = round((pull - liam_post).total_seconds() / 3600, 1)
q['liam_views'] = look['liamottley']['rows'][0]['views']
q['liam_likes'] = look['liamottley']['rows'][0]['likes']
q['liam_comments'] = look['liamottley']['rows'][0]['comments']
q['liam_url'] = look['liamottley']['rows'][0]['url']
q['liam_duration_s'] = 412.757
# Liam history before this reel (n=11 in pull)
prior = [r['views'] for r in look['liamottley']['rows'][1:]]
q['liam_prior_n'] = len(prior)
q['liam_prior_median'] = statistics.median(prior)
q['liam_vs_prior_median'] = round(q['liam_views'] / q['liam_prior_median'], 2)
prior_c = [r['comments'] for r in look['liamottley']['rows'][1:]]
q['liam_prior_comment_median'] = statistics.median(prior_c)
# Bedros confession arc numbers for context: from yesterday's PM pull (lk_pm_20261218.json) — not re-pullable (rotation today excludes bedros). Do not quote new bedros numbers.
pm = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_pm_20261218.json'))
bed = [r for r in pm['bedroskeuilian']['reels']]
q['bedros_1217'] = {'views': bed[0]['views'], 'comments': bed[0]['comments'], 'url': bed[0]['url']}
q['bedros_prior_median_12'] = statistics.median([r['views'] for r in bed])

# Rowan NEW 12-18 7:00p ET reel
row = look['rowancheung']['rows'][0]
q['rowan_new'] = {'date': row['date'], 'views': row['views'], 'comments': row['comments'], 'likes': row['likes'], 'url': row['url']}
row_dec = [r for r in look['rowancheung']['rows'] if r['date'][:7] == '2026-12']
q['rowan_dec_median'] = statistics.median([r['views'] for r in row_dec])
q['rowan_dec_n'] = len(row_dec)
# rank of new reel among last 10 (excluding it? no — among Dec window)
q['rowan_new_rank_dec'] = sorted([r['views'] for r in row_dec], reverse=True).index(row['views']) + 1
# Rowan's comment-gate reel 12-17 maturation
rg = [r for r in look['rowancheung']['rows'] if r['url'].endswith('DhDqjEBx4-6/')][0]
q['rowan_gate'] = {'views': rg['views'], 'comments': rg['comments'], 'url': rg['url']}
pm_row_gate = [r for r in pm['rowancheung']['reels'] if r['url'].endswith('DhDqjEBx4-6/')][0]
q['rowan_gate_pm'] = pm_row_gate
# Rowan comment median last 12
q['rowan_comment_median_12'] = statistics.median([r['comments'] for r in look['rowancheung']['rows']])

# Gerard: pick the 12-17 brother clip maturation (Kevin's imitation target from yesterday)
gg = [r for r in look['gerardadams']['rows'] if r['url'].endswith('DhDp5dtBG0-/')][0]
q['gerard_1217'] = {'views': gg['views'], 'comments': gg['comments'], 'url': gg['url']}
ger_dec = [r for r in look['gerardadams']['rows'] if r['date'][:7] == '2026-12']
q['gerard_dec_median'] = statistics.median([r['views'] for r in ger_dec])
q['gerard_dec_n'] = len(ger_dec)
q['gerard_comment_median_12'] = statistics.median([r['comments'] for r in look['gerardadams']['rows']])

# Founder stats
drey_dec = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['date'] >= '2026-12-01']
q['drey_dec_reels_n'] = len(drey_dec)
q['drey_dec_median'] = statistics.median([num(r, 'views') for r in drey_dec])
q['drey_dec_comments'] = sum(num(r, 'comments') or 0 for r in drey_dec)
drey_stat = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'False']
q['drey_statics_median'] = statistics.median([num(r, 'views') for r in drey_stat])
q['drey_statics_n'] = len(drey_stat)
drey_last = sorted(drey_dec, key=lambda r: r['ts'])[-1]
q['drey_last_feed'] = {'ts': drey_last['ts'], 'views': num(drey_last, 'views'), 'url': drey_last['url']}
# days without feed post
q['days_since_drey_feed'] = (datetime(2026, 12, 19) - datetime(2026, 12, 15)).days
# 0-comment streak
streak = 0
for r in sorted(drey_dec, key=lambda r: r['ts'], reverse=True):
    if (num(r, 'comments') or 0) == 0:
        streak += 1
    else:
        break
q['drey_0c_streak'] = streak
# Drey best comment reels
drey_reels_all = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'True']
top = sorted(drey_reels_all, key=lambda r: -(num(r, 'comments') or 0))[:3]
q['drey_top_comment_reels'] = [{'date': r['date'], 'views': num(r, 'views'), 'c': num(r, 'comments')} for r in top]

kev_dec = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['date'] >= '2026-12-01']
kev_reels = [r for r in kev_dec if r['is_reel'] == 'True']
kev_stat_dec = [r for r in kev_dec if r['is_reel'] == 'False']
q['kevin_dec_reels_median'] = statistics.median([num(r, 'views') for r in kev_reels])
q['kevin_dec_reels_n'] = len(kev_reels)
q['kevin_dec_statics_median'] = statistics.median([num(r, 'views') for r in kev_stat_dec])
q['kevin_dec_statics_n'] = len(kev_stat_dec)
q['kevin_dec_comments_total'] = sum(num(r, 'comments') or 0 for r in kev_dec)
q['kevin_dec_reel_comments'] = sum(num(r, 'comments') or 0 for r in kev_reels)
q['kevin_dec_static_comments'] = sum(num(r, 'comments') or 0 for r in kev_stat_dec)
# Kevin's midnight 6s clip verdict (12-16 11:16p, 48h window ended 12-18 11:16p; now ~32h past 48h)
q['kevin_midnight_clip'] = {'views': 111, 'comments': 0}
# Kevin top statics
q['kevin_top_statics'] = [{'date': r['date'], 'views': num(r, 'views'), 'c': num(r, 'comments'), 'theme': r['theme']} for r in sorted(kev_stat_dec, key=lambda r: -(num(r, 'views') or 0))[:3]]
# Kevin Dec comment getters
q['kevin_dec_comment_getters_n'] = len([r for r in kev_dec if (num(r, 'comments') or 0) > 0])
# yesterday's Power static at ~30h
q['kevin_power_static'] = {'views': 904, 'comments': 2}
# yesterday's feel-good static 848v/2c at ~6h
q['kevin_new_static'] = {'views': 848, 'comments': 2, 'ts': '2026-12-19 01:50 ET'}
# Kevin best comment reel all-time
kev_reels_all = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['is_reel'] == 'True']
ktop = sorted(kev_reels_all, key=lambda r: -(num(r, 'comments') or 0))[:3]
q['kevin_top_comment_reels'] = [{'date': r['date'], 'views': num(r, 'views'), 'c': num(r, 'comments')} for r in ktop]
# Kevin comment getter detail
q['kevin_dec_comment_getters'] = [
    {'date': r['date'], 'reel': r['is_reel'], 'views': num(r, 'views'), 'c': num(r, 'comments'), 'theme': r['theme']}
    for r in sorted(kev_dec, key=lambda r: -(num(r, 'comments') or 0))[:6]]

# 4 straight comment-getting statics for Kevin? enumerate
recent_stat = sorted(kev_stat_dec, key=lambda r: r['ts'])[-6:]
q['kevin_recent_statics'] = [{'date': r['date'], 'views': num(r, 'views'), 'c': num(r, 'comments'), 'theme': r['theme']} for r in recent_stat]

print(json.dumps(q, indent=1, default=str))
