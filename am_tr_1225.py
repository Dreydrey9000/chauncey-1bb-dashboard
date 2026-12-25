# 12-25 AM: Bedros morning-discipline transcript via TokScript (caption empty in scan; need mechanic + duration)
import sys
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import json
from tokscript_pull import rpc

res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/DhWCLRWMA_P/'}})
text = None
for c in (res.get('content') or []):
    if c.get('type') == 'text':
        text = c['text']
        break
j = json.loads(text)
print('duration:', j.get('duration'))
print('title:', j.get('title'))
segs = j.get('transcript') or j.get('segments') or []
for s in segs[:14]:
    if isinstance(s, dict):
        print('  [%s-%s] %s' % (s.get('start'), s.get('end'), (s.get('text') or '')[:100]))
    else:
        print('  ', str(s)[:100])
json.dump(j, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_1225.json', 'w'), indent=1)
print('saved am_tr_1225.json')
