#!/usr/bin/env python3
"""AM 2026-12-18: transcript pull for candidate reels via TokScript get_instagram_transcript.
Candidates: rowancheung 12-17 DQA (Drey lane), rowancheung 12-15 (top recent), gerardadams 12-17 (Kevin lane), rowancheung 12-14."""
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

TARGETS = [
    ('rowan_1217_dqa', 'https://www.instagram.com/reel/DhDqjEBx4-6/'),
    ('rowan_1215', 'https://www.instagram.com/reel/Dg-tidRBrbB/'),
    ('rowan_1214', 'https://www.instagram.com/reel/Dg8G8xmhbI9/'),
    ('gerard_1217_brother', 'https://www.instagram.com/reel/DhDp5dtBG0-/'),
]

out = {}
for name, u in TARGETS:
    print('=' * 20, name, u, '=' * 20)
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        txt = json.dumps(res, default=str)
        print(txt[:1500])
        out[name] = {'url': u, 'raw': txt[:4000]}
    except Exception as e:
        out[name] = {'url': u, 'error': repr(e)[:300]}
        print('FAILED:', repr(e)[:200])

path = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/transcripts_am_20261218.json'
with open(path, 'w') as f:
    json.dump(out, f, indent=1, default=str)
print('\nSaved:', path)
