# AM 1229: retry rowan + gerard transcripts once more (50s timeouts are soft misses)
import json, sys, re
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import tokscript_pull as tp

tp.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
tp.rpc('notifications/initialized', notif=True)

for name, url in [('rowan', 'https://www.instagram.com/reel/DhNwD3MRmpF/'), ('gerard', 'https://www.instagram.com/reel/DhgjqQ7Tf9Y/')]:
    try:
        res = tp.rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': url}})
        txt = json.dumps(res, default=str)
        open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_%s_1229.txt' % name, 'w').write(txt)
        try:
            inner = json.loads(json.loads(txt)['content'][0]['text'])
            print('=== %s OK title=%r dur=%s segs=%d' % (name, inner.get('title')[:80], inner.get('duration'), len(inner['transcript']['segments'])))
            for s in inner['transcript']['segments'][:25]:
                print('  >', s['text'])
        except Exception as e:
            print('=== %s RAW-PARSE-FAIL: %r | first 300: %s' % (name, e, txt[:300]))
    except Exception as e:
        print('=== %s RPC-FAIL: %r' % (name, e[:200]))
