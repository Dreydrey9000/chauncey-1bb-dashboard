# read captions from the just-saved am zernio pull (newest raw json)
import json, glob, os
BASE = os.path.dirname(os.path.abspath(__file__))
f = sorted(glob.glob(BASE + '/raw/*.json'), key=os.path.getmtime, reverse=True)[0]
print('reading:', os.path.basename(f))
j = json.load(open(f))
for acct in ('drey_ig', 'kevin_ig'):
    for p in j['accounts'][acct]['posts']:
        if '/reel/' in (p['url'] or '') or '/p/' in (p['url'] or ''):
            print(acct, p['publishedAt'][:16], (p['url'] or '').rsplit('/', 2)[-2])
            print('   CAPTION:', (p['content'] or '')[:420].replace('\n', ' | '))
            print('   v=%s c=%s likes=%s reach=%s' % (p['views'], p['comments'], p['likes'], p['reach']))
