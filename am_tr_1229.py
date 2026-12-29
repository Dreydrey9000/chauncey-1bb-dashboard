# AM 1229: transcript retries — rowan DhNwD3MRmpF (Drey target), bedros Dhf1MXKM1ml retry, gerard DhgjqQ7Tf9Y
import json, sys, re
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import tokscript_pull as tp

tp.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
tp.rpc('notifications/initialized', notif=True)

TARGETS = [
    ('rowan', 'https://www.instagram.com/reel/DhNwD3MRmpF/'),
    ('bedros', 'https://www.instagram.com/reel/Dhf1MXKM1ml/'),
    ('gerard', 'https://www.instagram.com/reel/DhgjqQ7Tf9Y/'),
]
for name, url in TARGETS:
    try:
        res = tp.rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': url}})
        txt = json.dumps(res, default=str)
        open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_%s_1229.txt' % name, 'w').write(txt)
        m = re.search(r'"title": "([^"]*)"', txt)
        d = re.search(r'"duration": ([0-9.]+)', txt)
        segs = re.findall(r'"text": "([^"]*)"', txt)
        print('=== %s: title=%r duration=%s segments=%d' % (name, m.group(1) if m else None, d.group(1) if d else None, len(segs)))
        for s in segs[:30]:
            print('  >', s)
    except Exception as e:
        print('=== %s FAILED: %r' % (name, e[:200]))
