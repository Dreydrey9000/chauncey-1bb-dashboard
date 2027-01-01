# PM 2027-01-01 final number lock — every remaining quoted figure for the brief
import csv, json, statistics
from datetime import datetime, timezone, timedelta

ET = timezone(timedelta(hours=-5))
NOW = datetime.now(ET)
DASH = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(DASH + '/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['likes'] = int(r['likes']) if r['likes'] else 0
    r['is_reel'] = (r['is_reel'] == 'True') or ('/reel/' in r['url'])

fresh = json.load(open(DASH + '/raw/pm_zern_0101.json'))
overlay = {}
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        overlay[u] = {'views': int(p['views'] or 0), 'comments': int(p['comments'] or 0), 'likes': int(p['likes'] or 0)}
for r in rows:
    u = r['url'].split('?')[0]
    if u in overlay:
        r['views'], r['comments'], r['likes'] = overlay[u]['views'], overlay[u]['comments'], overlay[u]['likes']
csv_urls = set(r['url'].split('?')[0] for r in rows)
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        if u not in csv_urls and '/stories/' not in u:
            rows.append({'account': acc, 'url': u, 'content': str(p.get('content') or ''),
                         'ts': p['publishedAt'], 'date': str(p['publishedAt'])[:10],
                         'views': int(p['views'] or 0), 'comments': int(p['comments'] or 0),
                         'likes': int(p['likes'] or 0), 'is_reel': '/reel/' in u, 'theme': 'fresh'})

d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
d_med = statistics.median([r['views'] for r in d_dec])
allv = sorted([r['views'] for r in d_dec], reverse=True)
grill = [r for r in d_dec if 'Dhok1-4losJ' in r['url']][0]
ty = [r for r in d_dec if 'Dho1NOdAgrJ' in r['url']][0]
print('Dec+Jan reels n=%d median=%s' % (len(d_dec), repr(d_med)))
print('grill rank: %d of %d; ratio %s' % (allv.index(grill['views']) + 1, len(allv), repr(grill['views'] / d_med)))
print('thank-you rank by views: %d of %d; ratio %s' % (allv.index(ty['views']) + 1, len(allv), repr(ty['views'] / d_med)))

pers_shorts = ['DhavVGvhzX0', 'DhdUKjsBYHL', 'Dhf43C2hbmA', 'Dhid3WdBJdP', 'DhnnLZOA5r7', 'Dhok1-4losJ',
               'Dho1NOdAgrJ', 'Dhp3TBXq1dh', 'DhqM7ANo7bL', 'Dhqt7T1MSxO', 'DhlCWlvBQzZ']
pers = [r for r in d_dec if any(s in r['url'] for s in pers_shorts)]
teach = [r for r in d_dec if not any(s in r['url'] for s in pers_shorts)]
tot_c = sum(r['comments'] for r in d_dec)
print('personal family: n=%d comments=%d | teaching: n=%d comments=%d | total comments %d | personal share %d of %d' % (
    len(pers), sum(r['comments'] for r in pers), len(teach), sum(r['comments'] for r in teach), tot_c,
    sum(r['comments'] for r in pers), tot_c))
print('early/late ratio: %s | purpose ratio: %s' % (
    repr([r for r in d_dec if 'DhqM7ANo7bL' in r['url']][0]['views'] / d_med),
    repr([r for r in d_dec if 'Dhp3TBXq1dh' in r['url']][0]['views'] / d_med)))

# Kevin: gratitude static + recap needs
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_smed = statistics.median([r['views'] for r in k_statics])
grat = [r for r in k_statics if 'DhqGSpQF0dT' in r['url']][0]
recap = [r for r in k_statics if 'DhnZEbZDNX0' in r['url']][0]
hh = [r for r in k_statics if 'DhlhAP6CN78' in r['url']][0]
print('kevin statics n=%d median=%s' % (len(k_statics), repr(k_smed)))
print('gratitude: v=%d c=%d l=%d ratio=%s | recap needs +%dv by 1-2 9a (now %d) | happy-hour FINAL %d vs 1611' % (
    grat['views'], grat['comments'], grat['likes'], repr(grat['views'] / k_smed), 1540 - recap['views'], recap['views'], hh['views']))
ksc = sorted([r['views'] for r in k_statics], reverse=True)
print('gratitude static rank: %d of %d' % (ksc.index(grat['views']) + 1, len(ksc)))

# club account thank-you (CSV 6:31a snapshot only)
club = [r for r in rows if r['account'] == 'club_ig' and 'Dho268OByOC' in r['url']]
if club:
    print('club thank-you (CSV 6:31a): v=%d c=%d' % (club[0]['views'], club[0]['comments']))

# Kevin commented-posts streak (room/warm register)
k_recent = sorted([r for r in k_dec if r['date'] >= '2026-12-29'], key=lambda x: x['ts'])
for r in k_recent:
    if '/stories/' not in r['url']:
        print('  %s %s reel=%s v=%d c=%d l=%d' % (r['ts'][:16], r['url'].rstrip('/').split('/')[-1], r['is_reel'], r['views'], r['comments'], r['likes']))
