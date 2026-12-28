# AM 2026-12-28 transcripts for the two featured imitation reels
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokscript_pull import rpc

URLS = {
    'liam_goodbye': 'https://www.instagram.com/reel/DhGMBB1Njhl/',
    'bedros_christmas': 'https://www.instagram.com/reel/DhYaxXeMmI8/',
}
out = {}
for name, u in URLS.items():
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        text = None
        for c in (res.get('content') or []):
            if c.get('type') == 'text':
                text = c['text']
                break
        out[name] = {'url': u, 'raw': text[:4000] if text else None}
        print('===', name, u)
        print((text or 'NO TEXT')[:1200])
        print()
    except Exception as e:
        out[name] = {'url': u, 'error': repr(e)[:200]}
        print(name, 'FAILED:', repr(e)[:150])

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'am_tr_1228.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved am_tr_1228.json')
