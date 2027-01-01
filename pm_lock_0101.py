# PM 2027-01-01 final ratio lock for the brief text
import json, statistics
DASH = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
look = json.load(open(DASH + '/pm_look_0101.json'))
mel = [x for x in look['davidmeltzer'] if str(x['ts'])[:4] == '2026']
mmed = statistics.median([x['views'] for x in mel])
for sc in ('DhfqvtqPZwN', 'DhgojloR3LX'):
    x = [y for y in mel if sc in y['url']][0]
    print('%s: v=%s c=%s ratio=%s' % (sc, x['views'], x['comments'], repr(x['views'] / mmed)))
print('median n=%d = %s' % (len(mel), repr(mmed)))
ger = [x for x in look['gerardadams']]
gmed = statistics.median([x['views'] for x in ger])
g = [x for x in ger if 'Dhp7M4qzALS' in x['url']][0]
print('GERARD new: v=%s c=%s ratio=%s median n=%d=%s' % (g['views'], g['comments'], repr(g['views'] / gmed), len(ger), repr(gmed)))
bed = [x for x in look['bedroskeuilian']]
bmed = statistics.median([x['views'] for x in bed])
o = [x for x in bed if 'Dhi6PnfMDYJ' in x['url']][0]
print('BEDROS origin: v=%s c=%s ratio=%s' % (o['views'], o['comments'], repr(o['views'] / bmed)))
# drey series comment totals for the personal family (Dec+Jan, question+confession+thankyou+answer family)
import csv
rows = list(csv.DictReader(open(DASH + '/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['is_reel'] = (r['is_reel'] == 'True') or ('/reel/' in r['url'])
fresh = json.load(open(DASH + '/raw/pm_zern_0101.json'))
ov = {}
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        ov[u] = (int(p['views'] or 0), int(p['comments'] or 0), int(p['likes'] or 0))
for r in rows:
    u = r['url'].split('?')[0]
    if u in ov:
        r['views'], r['comments'], r['likes'] = ov[u]
csvu = set(r['url'].split('?')[0] for r in rows)
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc].get('posts', []):
        u = (p['url'] or '').split('?')[0]
        if u not in csvu and '/stories/' not in u:
            rows.append({'account': acc, 'url': u, 'ts': p['publishedAt'], 'date': str(p['publishedAt'])[:10],
                         'views': int(p['views'] or 0), 'comments': int(p['comments'] or 0),
                         'likes': int(p['likes'] or 0), 'is_reel': '/reel/' in u, 'theme': 'fresh', 'content': str(p.get('content') or '')})
d = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
dmed = statistics.median([r['views'] for r in d])
av = sorted([r['views'] for r in d], reverse=True)
print('drey n=%d median=%s' % (len(d), repr(dmed)))
print('grill v=1397 rank=%d top3=%s' % (av.index(1397) + 1, av[:3]))
ty = [r for r in d if 'Dho1NOdAgrJ' in r['url']][0]
print('thankyou v=%d c=%d l=%d' % (ty['views'], ty['comments'], ty['likes']))
# all-time drey reel comments top5 (with is_reel fixed)
da = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel']]
cs = sorted([r['comments'] for r in da], reverse=True)
ls = sorted([r['likes'] for r in da if isinstance(r['likes'], int)], reverse=True)
print('all-time reel comment top5: %s (thankyou #1? %s of %d)' % (cs[:5], cs.index(11) + 1, len(cs)))
print('all-time reel likes top5: %s (thankyou #2? %s of %d)' % (ls[:5], ls.index(36) + 1, len(ls)))
