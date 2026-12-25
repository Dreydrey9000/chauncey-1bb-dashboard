# 12-25 AM: read the full Bedros transcript text + compute the one number still needed (morning-discipline rank by views)
import json, statistics
j = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_1225.json'))
txt = ' '.join(s.get('text', '') for s in j['transcript']['segments'])
print('FULL BEDROS 12-24 TRANSCRIPT (43.5s):')
print(txt)
print()
look = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1225.json'))
b = look['bedroskeuilian']['rows']
MD = 'https://www.instagram.com/reel/DhWCLRWMA_P/'
views_sorted = sorted([(r['views'], r['date'][:10]) for r in b], reverse=True)
md = next(x for x in b if x['url'] == MD)
print('views ranking (desc):', views_sorted)
print('morning-discipline views rank: %d of 12' % ([v for v, _ in views_sorted].index(md['views']) + 1))
b_med = statistics.median([r['views'] for r in b])
print('12-reel median:', repr(b_med), 'md ratio:', round(md['views'] / b_med, 2))
# overnight delta direction vs pm pull
pm = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_look_1224.json'))
pmmd = next(x for x in pm['bedroskeuilian']['rows'] if x['url'] == MD)
print('pm: %sv/%sc -> am: %sv/%sc = %+dv/%+dc' % (pmmd['views'], pmmd['comments'], md['views'], md['comments'], md['views'] - pmmd['views'], md['comments'] - pmmd['comments']))
# conviction reel final overnight state
CONV = 'https://www.instagram.com/reel/DhQ8cgDMKOb/'
conv = next(x for x in b if x['url'] == CONV)
pmconv = next(x for x in pm['bedroskeuilian']['rows'] if x['url'] == CONV)
print('conviction pm: %sv/%sc -> am: %sv/%sc' % (pmconv['views'], pmconv['comments'], conv['views'], conv['comments']))
com_sorted = sorted([(r['comments'] or 0, r['date'][:10]) for r in b], reverse=True)
print('comment rank conviction: %d of 12 (%dc); md: %d of 12 (%dc)' % (
    [c for c, _ in com_sorted].index(conv['comments']) + 1, conv['comments'],
    [c for c, _ in com_sorted].index(md['comments']) + 1, md['comments']))
# Kevin masculine reel maturation (12-24 16:01Z) from CSV snapshot 6:31a + prior reads
print()
print('Kevin 12-24 masculine reel: CSV 6:31a = 126v/0c; pm brief ~7h read = 55v (young read); fresh overlay check next')
# Drey last 6 stories reads
rows = __import__('csv').DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'))
dr = [r for r in rows if r['account'] == 'drey_ig' and '/stories/' in r['url'] and r['date'] >= '2026-12-23']
print('Drey stories 12-23+:', [(r['date'], r['ts'][11:16], r['views'], r['comments']) for r in dr])
