# AM 2026-12-21: transcripts for candidate reels (get_instagram_transcript, arg = video_url)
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
        with urllib.request.urlopen(req, timeout=180) as resp:
            raw = resp.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        if e.code == 406 and accept != 'text/event-stream':
            return rpc(method, params, notif, accept='text/event-stream')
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
        raise RuntimeError('no JSON payload in SSE')
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:300])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

CANDS = [
    ('bedros', 'https://www.instagram.com/reel/DhMGykmstiW/'),   # new 12-20 11:40p ET, 213k/7h
    ('meltzer_new_1221', 'https://www.instagram.com/reel/DhMP5AYKo3p/'),  # 12-20 8:00p ET
    ('meltzer_1220_pm', 'https://www.instagram.com/reel/DhLrLvvCjPF/'),  # 12-20 2:39p ET
    ('meltzer_1218', 'https://www.instagram.com/reel/DhF05uxpEXB/'),     # 12-18 8:09a ET, 8.1k
    ('liam_goodbye', 'https://www.instagram.com/reel/DhGMBB1Njhl/'),     # 12-18, matured 30,075
]

out = {}
for name, vurl in CANDS:
    print('=' * 16, name, vurl, flush=True)
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': vurl}})
        txt = None
        if isinstance(res, dict):
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    txt = c['text']
        out[name] = {'url': vurl, 'raw': txt}
        print((txt or '')[:1500])
    except Exception as e:
        out[name] = {'url': vurl, 'error': repr(e)[:250]}
        print('FAILED:', repr(e)[:250])

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_1221.json', 'w'), indent=1)
print('\nsaved am_tr_1221.json')
