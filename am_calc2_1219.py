# AM 2026-12-19 CORRECTED founder stats — feed = non-story URL (empty captions on reels are valid)
import csv, statistics, json

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))

def is_feed(r):
    return '/stories/' not in r['url']

def num(r, k):
    v = r[k]
    if v in ('', None):
        return None
    try:
        return float(v)
    except ValueError:
        return None

q = {}

drey_dec = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['date'] >= '2026-12-01']
drey_dec_s = sorted(drey_dec, key=lambda r: r['ts'])
q['drey_dec_feed_n'] = len(drey_dec)
q['drey_dec_reels_n'] = len([r for r in drey_dec if r['is_reel'] == 'True'])
q['drey_dec_median'] = statistics.median([num(r, 'views') for r in drey_dec])
q['drey_dec_comments'] = sum(num(r, 'comments') or 0 for r in drey_dec)
drey_stat = [r for r in rows if r['account'] == 'drey_ig' and is_feed(r) and r['is_reel'] == 'False' and r['content'].strip() != '']
q['drey_statics_median'] = statistics.median([num(r, 'views') for r in drey_stat])
q['drey_statics_n'] = len(drey_stat)

kev_dec = [r for r in rows if r['account'] == 'kevin_ig' and is_feed(r) and r['date'] >= '2026-12-01']
kev_dec_s = sorted(kev_dec, key=lambda r: r['ts'])
kev_reels = [r for r in kev_dec if r['is_reel'] == 'True']
kev_stat_dec = [r for r in kev_dec if r['is_reel'] == 'False']
q['kevin_dec_feed_n'] = len(kev_dec)
q['kevin_dec_reels_n'] = len(kev_reels)
q['kevin_dec_reels_median'] = statistics.median([num(r, 'views') for r in kev_reels])
q['kevin_dec_statics_n'] = len(kev_stat_dec)
q['kevin_dec_statics_median'] = statistics.median([num(r, 'views') for r in kev_stat_dec])
q['kevin_dec_comments'] = sum(num(r, 'comments') or 0 for r in kev_dec)
q['kevin_dec_reel_comments'] = sum(num(r, 'comments') or 0 for r in kev_reels)
q['kevin_dec_static_comments'] = sum(num(r, 'comments') or 0 for r in kev_stat_dec)
q['kevin_dec_reel_views'] = [(r['date'], num(r, 'views'), num(r, 'comments'), r['url'].split('/')[-2], len(r['content'])) for r in sorted(kev_reels, key=lambda r: r['ts'])]

# captions of Kevin's top Dec statics for accurate description
q['kevin_top_static_captions'] = [
    {'date': r['date'], 'views': num(r, 'views'), 'c': num(r, 'comments'), 'cap': r['content'][:200]}
    for r in sorted(kev_stat_dec, key=lambda r: -(num(r, 'views') or 0))[:4]]

# last-night statics ages
q['kevin_last_statics'] = [
    {'ts': r['ts'], 'views': num(r, 'views'), 'c': num(r, 'comments'), 'cap': r['content'][:120]}
    for r in kev_dec_s[-3:]]

print(json.dumps(q, indent=1, default=str))
