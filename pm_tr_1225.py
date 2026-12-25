# PM 2026-12-25: transcripts for tonight's NEW lookalike reels (captions came back empty)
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
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            raw = resp.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        if e.code == 406:
            return rpc(method, params, notif, 'text/event-stream' if accept != 'text/event-stream' else 'application/json')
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
        raise RuntimeError('no JSON payload in SSE; first 200: ' + raw[:200])
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:300])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

TARGETS = [
    ('bedros_christmas_1225', 'https://www.instagram.com/reel/DhYaxXeMmI8/'),
    ('meltzer_901am_1225', 'https://www.instagram.com/reel/DhX8ZH3JdjA/'),
    ('gerard_1237pm_1225', 'https://www.instagram.com/reel/DhYVIypz5F3/'),
]

out = {}
for name, u in TARGETS:
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        text = None
        if isinstance(res, dict):
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    try:
                        text = json.loads(c['text'])
                    except json.JSONDecodeError:
                        text = {'raw': c['text'][:500]}
                    break
        out[name] = text
        if isinstance(text, dict):
            print('===', name, '| title:', repr((text.get('title') or '')[:120]), '| dur:', text.get('duration'))
            segs = (text.get('transcript') or {}).get('segments') or []
            joined = ' '.join(s.get('text', '') for s in segs[:14])
            print('   ', joined[:700])
        else:
            print('===', name, 'unparsed:', str(text)[:200])
    except Exception as e:
        out[name] = {'error': repr(e)[:200]}
        print('===', name, 'FAILED:', repr(e)[:200])

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_tr_1225.json', 'w'), indent=1)
print('saved pm_tr_1225.json')
