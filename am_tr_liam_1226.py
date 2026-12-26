# Pull Liam's goodbye reel transcript (Drey-lane imitation candidate)
import json, urllib.request, urllib.error

ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
key = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        key = line.split('=', 1)[1].strip().strip('"').strip("'")
if not key:
    raise SystemExit('no key')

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
    with urllib.request.urlopen(req, timeout=90) as resp:
        raw = resp.read().decode('utf-8', 'replace')
    try:
        j = json.loads(raw)
        if 'error' in j:
            raise RuntimeError(json.dumps(j['error'])[:200])
        if 'result' in j:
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
    if 'error' in (payload or {}):
        raise RuntimeError(json.dumps(payload['error'])[:200])
    return (payload or {}).get('result')

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/DhGMBB1Njhl/'}})
parsed = None
for c in (res.get('content') or []):
    if c.get('type') == 'text':
        try:
            parsed = json.loads(c['text'])
        except json.JSONDecodeError:
            parsed = c['text']
if isinstance(parsed, dict):
    print('title:', str(parsed.get('title'))[:200].replace(chr(10), ' '))
    print('duration:', parsed.get('duration'))
    for s in (parsed.get('transcript') or {}).get('segments', []):
        print('[%.0f] %s' % (s.get('start', 0), s.get('text', '')))
json.dump({'liam_goodbye': parsed}, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_liam_1226.json', 'w'), indent=1)
print('saved')
