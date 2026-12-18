#!/usr/bin/env python3
"""AM 2026-12-18 pre-draft verification: compute EVERY number that will be quoted in today's brief."""
import csv, statistics, datetime, json

CSV = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
rows = []
with open(CSV) as f:
    for r in csv.DictReader(f):
        try:
            r['views_n'] = float(r['views']) if r['views'] else None
            r['comments_n'] = float(r['comments']) if r['comments'] else None
            r['likes_n'] = float(r['likes']) if r['likes'] else None
        except ValueError:
            r['views_n'] = r['comments_n'] = r['likes_n'] = None
        rows.append(r)

now = datetime.datetime(2026, 12, 18, 12, 15, 0)  # UTC, approx pull time

print('--- DREY ---')
drey_dec = [r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-12-01'
            and '/stories/' not in r['url'] and r['views_n'] is not None]
dr = [r for r in drey_dec if r['is_reel'] == 'True']
ds = [r for r in drey_dec if r['is_reel'] != 'True']
med = statistics.median([r['views_n'] for r in dr])
print('Dec reels median:', repr(med), 'n=', len(dr))
sv = sorted([r['views_n'] for r in dr], reverse=True)
print('Dec reel views sorted desc:', sv)
print('reel#17 214v rank:', sv.index(214.0) + 1, 'ratio vs median:', round(214.0/med, 3))
tot_c = sum(r['comments_n'] for r in drey_dec)
print('Dec reels+statics total comments:', tot_c, '(reels only:', sum(r['comments_n'] for r in dr), ')')
r13 = [r for r in dr if 'Dg0G57tvDdm' in r['url']][0]
print('reel#13 (question close):', r13['views_n'], 'v /', r13['comments_n'], 'c')
# Drey all-history statics median (feed, non-reel, non-story, has views)
drey_statics_all = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] != 'True'
                    and '/stories/' not in r['url'] and r['views_n'] is not None]
print('Drey ALL-HISTORY statics median:', repr(statistics.median([r['views_n'] for r in drey_statics_all])), 'n=', len(drey_statics_all))
print('  last static date:', max((r['ts'] for r in drey_statics_all), default='none'))
# Drey stories last 24h with comments
drey_stories = [r for r in rows if r['account'] == 'drey_ig' and '/stories/' in r['url'] and r['ts'] >= '2026-12-17']
print('Drey stories since 12-17:')
for r in drey_stories:
    print('   ', r['ts'][:16], 'v=', r['views_n'], 'c=', r['comments_n'])
# no feed post since 12-15?
drey_feed_sorted = sorted([r for r in rows if r['account'] == 'drey_ig' and '/stories/' not in r['url']], key=lambda r: r['ts'])
print('Drey last feed post:', drey_feed_sorted[-1]['ts'][:16], drey_feed_sorted[-1]['url'])

print()
print('--- KEVIN ---')
kev_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01'
           and '/stories/' not in r['url'] and r['views_n'] is not None]
kr = [r for r in kev_dec if r['is_reel'] == 'True']
ks = [r for r in kev_dec if r['is_reel'] != 'True']
kmed_r = statistics.median([r['views_n'] for r in kr])
kmed_s = statistics.median([r['views_n'] for r in ks])
print('Dec reels median:', repr(kmed_r), 'n=', len(kr), '| Dec statics median:', repr(kmed_s), 'n=', len(ks))
mid = [r for r in kr if 'DhCZ9kMydLe' in r['url']][0]
print('midnight reel:', mid['views_n'], 'v /', mid['comments_n'], 'c | ratio:', round(mid['views_n']/kmed_r, 3),
      '| completion:', round(float(mid['watch_ms'])/1000/float(mid['dur_s'])*100, 1), '% of', mid['dur_s'], 's')
kc_reels = [r for r in kr if (r['comments_n'] or 0) > 0]
kc_stats = [r for r in ks if (r['comments_n'] or 0) > 0]
print('Dec comments from reels:', sum(r['comments_n'] for r in kc_reels), 'across', len(kc_reels), 'reels:',
      [(r['date'], int(r['comments_n'])) for r in kc_reels])
print('Dec comments from statics:', sum(r['comments_n'] for r in kc_stats), 'across', len(kc_stats), 'statics:',
      [(r['date'], int(r['comments_n'])) for r in kc_stats])
print('Dec comment total:', sum(r['comments_n'] for r in kev_dec))
fam = [r for r in ks if 'DhBGZCdxoX-' in r['url']][0]
lie = [r for r in ks if 'DhBY7JJSkPu' in r['url']][0]
p5 = [r for r in ks if 'DhAxQowihIR' in r['url']][0]
pw = [r for r in rows if r['account'] == 'kevin_ig' and 'DhEbGXsy4V4' in r['url']][0]
pw_age = (now.replace(tzinfo=datetime.timezone.utc) - datetime.datetime.fromisoformat(pw['ts'])).total_seconds()/3600
print('family static:', fam['views_n'], 'v /', fam['comments_n'], 'c | ratio:', round(fam['views_n']/kmed_s, 3))
print('lie static:', lie['views_n'], 'v /', lie['comments_n'], 'c | ratio:', round(lie['views_n']/kmed_s, 3))
print('5-prompts static:', p5['views_n'], 'v | ratio:', round(p5['views_n']/kmed_s, 3))
print('power-vs-force static:', pw['views_n'], 'v | ratio:', round(pw['views_n']/kmed_s, 3), '| age h:', round(pw_age, 1))
conf = [r for r in kr if 'Dg0d_xwM3qL' in r['url']]
if conf:
    print('12-11 brotherhood confession reel:', conf[0]['views_n'], 'v /', conf[0]['comments_n'], 'c')
bro = [r for r in rows if r['account'] == 'kevin_ig' and 'Dd4WTbaAQyY' in r['url']]
# 12-02 brotherhood reel comment count
kc_all_dec = [(r['date'], r['is_reel'], int(r['comments_n']), int(r['views_n'])) for r in kev_dec if (r['comments_n'] or 0) > 0]
for x in kc_all_dec:
    print('   comment row:', x)

print()
print('--- LOOKALIKE (this run) ---')
lk = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_am_20261218.json'))
rowan = lk['rowancheung']['reels']
recent8 = [r for r in rowan if str(r['date']) >= '2026-12-08'][:8]
rv = sorted([float(r['views']) for r in recent8], reverse=True)
rl = sorted([float(r['likes']) for r in recent8], reverse=True)
r15 = [r for r in rowan if 'Dg-tidRBrbB' in r['url']][0]
r17 = [r for r in rowan if 'DhDqjEBx4-6' in r['url']][0]
now = now.replace(tzinfo=datetime.timezone.utc)
age15 = (now - datetime.datetime.fromisoformat(r15['date'].replace('Z', '+00:00'))).total_seconds()/3600
print('rowan last-8 views sorted desc:', rv, 'median:', repr(statistics.median(rv)))
print('rowan 12-15 reel:', r15['views'], 'v /', r15['likes'], 'l /', r15['comments'], 'c | views rank:', rv.index(float(r15['views']))+1, 'of', len(rv), '| likes rank:', rl.index(float(r15['likes']))+1, '| age h:', round(age15, 1))
print('rowan 12-17 reel:', r17['views'], 'v /', r17['likes'], 'l /', r17['comments'], 'c')
ger = lk['gerardadams']['reels']
gc = sorted([float(r['comments']) for r in ger])
g17 = [r for r in ger if 'DhDp5dtBG0-' in r['url']][0]
age17 = (now - datetime.datetime.fromisoformat(g17['date'].replace('Z', '+00:00'))).total_seconds()/3600
print('gerard 12-reel comments sorted:', gc, 'median:', repr(statistics.median(gc)))
print('gerard 12-17 reel:', g17['views'], 'v /', g17['likes'], 'l /', g17['comments'], 'c | age h:', round(age17, 1))
liam_newest = lk['liamottley']['reels'][0]
print('liam newest:', liam_newest['date'][:16], liam_newest['url'])
print('bedros in pull:', 'bedroskeuilian' in lk, '| error:', lk.get('bedroskeuilian', {}).get('error'))
