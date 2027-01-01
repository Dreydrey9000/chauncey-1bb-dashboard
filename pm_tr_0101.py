# PM 2027-01-01 — transcript for Gerard's new Jan 1 reel (Dhp7M4qzALS) via TokScript RPC
import json, urllib.request

ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
key = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        key = line.split('=', 1)[1].strip().strip('"').strip("'")

URL = 'https://api.tokscript.com/mcp'
ID = 1950

def rpc(method, params, sid=None):
    global ID
    body = {'jsonrpc': '2.0', 'method': method, 'params': params}
    if sid is not None:
        body['id'] = sid
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={'Authorization': 'Bearer ' + key,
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

res, raw = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/Dhp7M4qzALS/'}}, sid=ID)
txt = None
if res is not None:
    for c in (res.get('content') or []):
        if c.get('type') == 'text':
            txt = c['text']
            break
if txt is None:
    print('NO TEXT — raw head: ' + raw[:500])
else:
    print('TITLE/DURATION extraction:')
    import re
    m = re.search(r'"title":\s*"([^"]*)"', txt)
    d = re.search(r'"duration":\s*([0-9.]+)', txt)
    print('  title:', m.group(1) if m else None)
    print('  duration:', d.group(1) if d else None)
    # print first transcript segments
    try:
        j = json.loads(txt)
        segs = j.get('transcript') or j.get('segments') or []
        for s in segs[:12]:
            print('  seg:', json.dumps(s)[:160])
        print('  keys:', list(j.keys()))
    except Exception as e:
        print('  (full json parse failed: %r) raw first 1500:' % e)
        print(txt[:1500])
