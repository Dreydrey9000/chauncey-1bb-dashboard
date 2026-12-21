# PM 2026-12-21 transcripts for tonight's 3 new lookalike reels (arg name is video_url per pitfalls 12-17)
import json, urllib.request, urllib.error

ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
key = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        key = line.split('=', 1)[1].strip().strip('"').strip("'")
if not key:
    raise SystemExit('no MCP_TOKSCRIPT_API_KEY in profile .env')

URL = 'https://api.tokscript.com/mcp'
MID = 1

def rpc(method, params=None, notif=False, accept='application/json, text/event-stream'):
    global MID
    body = {'jsonrpc': '2.0', 'method': method}
    if params is not None:
        body['params'] = params
    if not notif:
        body['id'] = MID
        MID += 1
    hdr = {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'Accept': accept}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=hdr)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        if e.code == 406 and accept != 'text/event-stream':
            return rpc(method, params, notif, accept='text/event-stream')
        if e.code == 406 and accept == 'text/event-stream':
            return rpc(method, params, notif, accept='application/json')
        raise
    try:
        j = json.loads(raw)
        if 'result' in j or 'error' in j:
            if 'error' in j:
                raise RuntimeError('rpc error: ' + json.dumps(j['error'])[:300])
            return j['result']
    except json.JSONDecodeError:
        pass
    if notif and not raw.strip():
        return None
    payload = None
    for line in raw.splitlines():
        if line.startswith('data:'):
            chunk = line[5:].strip()
            if not chunk:
                continue
            try:
                j = json.loads(chunk)
            except json.JSONDecodeError:
                continue
            if 'result' in j or 'error' in j:
                payload = j
    if payload is None:
        raise RuntimeError('no JSON payload in SSE; first 200 chars: ' + raw[:200])
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:300])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

REELS = [
    ('rowancheung', 'https://www.instagram.com/reel/DhNwD3MRmpF/'),
    ('gerardadams', 'https://www.instagram.com/reel/DhN7c9ahtkE/'),
    ('bedroskeuilian', 'https://www.instagram.com/reel/DhOXeCiMfO1/'),
]
out = {}
for who, u in REELS:
    print('=' * 15, who, u, '=' * 15, flush=True)
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        text = ''
        if isinstance(res, dict):
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    text = c.get('text', '')
                    break
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = {'raw': text[:1500]}
        out[who] = data
        print(json.dumps(data, ensure_ascii=False)[:900])
    except Exception as e:
        print('  FAILED:', repr(e)[:200])
        out[who] = {'error': repr(e)[:200]}

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_tr_1221.json', 'w'), ensure_ascii=False, indent=1)
print('\nsaved pm_tr_1221.json')
