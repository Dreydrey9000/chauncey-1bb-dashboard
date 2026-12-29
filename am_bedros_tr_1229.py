# AM 1229: Bedros 12-28 "law" reel transcript (imitation target for Kevin)
import json, sys
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import tokscript_pull as tp

tp.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
tp.rpc('notifications/initialized', notif=True)

URL = 'https://www.instagram.com/reel/Dhf1MXKM1ml/'
try:
    res = tp.rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': URL}})
    txt = json.dumps(res, default=str)
    raw = open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_bedros_tr_1229.txt', 'w')
    raw.write(txt)
    raw.close()
    print('saved, len', len(txt))
    import re
    m = re.search(r'"title": "([^"]*)"', txt)
    d = re.search(r'"duration": ([0-9.]+)', txt)
    print('title:', m.group(1) if m else None)
    print('duration:', d.group(1) if d else None)
    segs = re.findall(r'"text": "([^"]*)"', txt)
    print('segments:', len(segs))
    for s in segs[:40]:
        print('  >', s)
except Exception as e:
    print('FAILED:', repr(e)[:300])
