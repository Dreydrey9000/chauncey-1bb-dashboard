# PM 2026-12-23: transcripts for the two reference reels (Bedros 12-22 conviction, Gerard 12-23 fresh)
import json, urllib.request, urllib.error, time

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
        raise RuntimeError('no JSON payload in SSE')
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:300])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

def transcript(video_url):
    res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': video_url}})
    if isinstance(res, dict):
        for c in res.get('content') or []:
            if c.get('type') == 'text':
                try:
                    data = json.loads(c['text'])
                    if isinstance(data, dict):
                        return data
                except json.JSONDecodeError:
                    return {'raw_text': c['text'][:2000]}
    return {'unparsed': json.dumps(res, default=str)[:800]}

out = {}
for name, url in [
    ('bedros_conv_1222', 'https://www.instagram.com/reel/DhQ8cgDMKOb/'),
    ('gerard_new_1223', 'https://www.instagram.com/reel/DhTNtHoh3-n/'),
]:
    print('pulling transcript for', name, flush=True)
    try:
        out[name] = transcript(url)
        tr = out[name].get('transcript') or {}
        segs = tr.get('segments') or []
        print('  title:', str(out[name].get('title'))[:160])
        print('  duration:', out[name].get('duration'), '| segments:', len(segs))
        for s in segs[:12]:
            print('   ', round(s.get('start', 0), 1), '->', round(s.get('end', 0), 1), ':', str(s.get('text'))[:100])
    except Exception as e:
        out[name] = {'error': repr(e)[:300]}
        print('  FAILED:', repr(e)[:200])

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_tr_1223.json', 'w'), indent=1)
print('\nsaved pm_tr_1223.json')
