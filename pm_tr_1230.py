# PM 2026-12-30 transcripts — mechanics of tonight's candidate featured lookalike reels
import json, os, re, time

BASE = os.path.dirname(os.path.abspath(__file__))
ENV = {}
with open(os.path.expanduser('~/.hermes/profiles/chauncey/.env')) as fh:
    for line in fh:
        line = line.strip()
        if line.startswith('MCP_TOKSCRIPT_API_KEY='):
            ENV['key'] = line.split('=', 1)[1].strip().strip('"').strip("'")

KEY = ENV['key']
URL = 'https://api.tokscript.com/mcp'
ID = 1800

import urllib.request

def rpc(method, params, sid=None):
    global ID
    body = {'jsonrpc': '2.0', 'method': method, 'params': params}
    if sid is not None:
        body['id'] = sid
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={'Authorization': 'Bearer ' + KEY,
                 'Content-Type': 'application/json',
                 'Accept': 'application/json, text/event-stream'})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read().decode()
    result = None
    for ln in raw.splitlines():
        if ln.startswith('data:'):
            payload = ln[5:].strip()
            if not payload:
                continue
            try:
                j = json.loads(payload)
            except Exception:
                continue
            if isinstance(j, dict) and 'result' in j:
                result = j['result']
    return result, raw

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-cron', 'version': '1.0'}}, sid=ID); ID += 1
try:
    rpc('notifications/initialized', {})
except Exception:
    pass

TARGETS = [
    ('bedros_new_1230', 'https://www.instagram.com/reel/DhltmB9NIDu/'),
    ('gerard_new_1230', 'https://www.instagram.com/reel/Dhls5N1Tusn/'),
    ('meltzer_9a_1230', 'https://www.instagram.com/reel/Dhk0XK-BBqE/'),
    ('meltzer_6p_1230_new', 'https://www.instagram.com/reel/DhlyFRin_WG/'),
]
out = {}
for name, u in TARGETS:
    try:
        res, raw = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}}, sid=ID); ID += 1
        txt = ''
        if res:
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    txt = c['text']
        m = re.search(r'"title"\s*:\s*"([^"]*)"', txt)
        dur = re.search(r'"duration"\s*:\s*([0-9.]+)', txt)
        segs = re.findall(r'"text"\s*:\s*"([^"]{15,400})"', txt)
        out[name] = {'url': u, 'title': m.group(1) if m else None,
                     'duration': float(dur.group(1)) if dur else None,
                     'segs_head': segs[:12]}
        print('=== %s | title=%r | duration=%s' % (name, out[name]['title'], out[name]['duration']))
        for s in segs[:8]:
            print('   seg: %s' % s[:110])
    except Exception as e:
        out[name] = {'url': u, 'error': repr(e)[:200]}
        print('%s FAILED %r' % (name, e))
    time.sleep(3)

with open(os.path.join(BASE, 'pm_tr_1230.json'), 'w') as fh:
    json.dump(out, fh, indent=1)
print('saved pm_tr_1230.json')
