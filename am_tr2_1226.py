# Transcripts for candidate imitation reels v2 — robust payload handling, saves parsed dict
import json, urllib.request, urllib.error

ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
key = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        key = line.split('=', 1)[1].strip().strip('"').strip("'")
if not key:
    raise SystemExit('no MCP_TOKSCRIPT_API_KEY')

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
        with urllib.request.urlopen(req, timeout=90) as resp:
            raw = resp.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'HTTP {e.code}')
    try:
        j = json.loads(raw)
        if 'error' in j:
            raise RuntimeError('rpc error: ' + json.dumps(j['error'])[:200])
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
    if payload is None:
        raise RuntimeError('no SSE payload')
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:200])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

TARGETS = {
    'bedros_1225': 'https://www.instagram.com/reel/DhYaxXeMmI8/',
    'gerard_1225': 'https://www.instagram.com/reel/DhYVIypz5F3/',
}

out = {}
for name, u in TARGETS.items():
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        content = (res.get('content') or []) if isinstance(res, dict) else []
        parsed = None
        for c in content:
            if c.get('type') == 'text':
                try:
                    parsed = json.loads(c['text'])
                except json.JSONDecodeError:
                    parsed = c['text']
        out[name] = parsed
        print('====', name, u)
        if isinstance(parsed, dict):
            print('  keys:', list(parsed.keys()))
            print('  title:', str(parsed.get('title'))[:150])
            print('  duration:', parsed.get('duration'))
            t = parsed.get('transcript')
            print('  transcript type:', type(t).__name__)
            if isinstance(t, list):
                for s in list(t)[:16]:
                    if isinstance(s, dict):
                        print('   [%s] %s' % (s.get('start', s.get('time', '?')), str(s.get('text', ''))[:120]))
                    else:
                        print('   ', str(s)[:120])
            elif isinstance(t, dict):
                for k, v in list(t.items())[:20]:
                    print('    %s -> %s' % (k, str(v)[:140]))
            else:
                print('  transcript:', str(t)[:700])
        else:
            print('  RAW:', str(parsed)[:800])
    except Exception as e:
        out[name] = {'error': repr(e)[:200]}
        print('====', name, u, 'FAILED:', repr(e)[:200])

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_1226.json', 'w'), indent=1)
print('saved am_tr_1226.json')
