# AM 2026-12-27 transcripts — Gerard Christmas reel + Bedros new reel (video_url arg, 50s soft-timeout tolerance)
import json, os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokscript_pull import rpc

BASE = os.path.dirname(os.path.abspath(__file__))
targets = [
    ('gerardadams', 'https://www.instagram.com/reel/DhYVIypz5F3/'),
    ('bedroskeuilian', 'https://www.instagram.com/reel/DhbqKl7gUZ4/'),
]
out = {}
for who, url in targets:
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': url}})
        text = None
        for c in res.get('content') or []:
            if c.get('type') == 'text':
                text = c['text']
                break
        out[who] = {'url': url, 'raw': text}
        try:
            data = json.loads(text)
        except Exception:
            data = None
        print('==== %s ====' % who)
        print(json.dumps(data, default=str)[:1200] if data else (str(text)[:600]))
    except Exception as e:
        out[who] = {'url': url, 'error': repr(e)[:200]}
        print(who, 'FAILED:', repr(e)[:150])

with open(os.path.join(BASE, 'am_tr_1227.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved am_tr_1227.json')
