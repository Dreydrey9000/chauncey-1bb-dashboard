# 12-25 AM: inspect transcript payload shape (crashed before save)
import json
from tokscript_pull import rpc

res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/DhWCLRWMA_P/'}})
text = None
for c in (res.get('content') or []):
    if c.get('type') == 'text':
        text = c['text']
        break
j = json.loads(text)
json.dump(j, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_1225.json', 'w'), indent=1)
print('keys:', list(j.keys()))
tr = j.get('transcript')
print('transcript type:', type(tr).__name__)
print(json.dumps(j, indent=1)[:2000])
