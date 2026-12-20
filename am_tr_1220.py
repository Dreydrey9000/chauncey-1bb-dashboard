# AM 2026-12-20 transcripts for pick candidates (Meltzer 12-16 outlier + Bedros 12-14 window #1)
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
    ('davidmeltzer', 'https://www.instagram.com/reel/Dg_ezr4J8lS/'),
    ('bedroskeuilian', 'https://www.instagram.com/reel/Dg76q2ksQtn/'),
]
out = {}
for user, url in TARGETS:
    print('=' * 15, user, url, flush=True)
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': url}})
        # parse the text payload for title + first segments
        txt = None
        if isinstance(res, dict):
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    txt = c['text']
                    break
        info = {'raw_len': len(txt or '')}
        try:
            d = json.loads(txt)
            info['title'] = d.get('title')
            info['duration'] = d.get('duration')
            segs = (d.get('transcript') or {}).get('segments') or []
            info['n_segments'] = len(segs)
            info['first_600'] = ' '.join(s.get('text', '') for s in segs[:14])[:600]
            info['last_400'] = ' '.join(s.get('text', '') for s in segs[-10:])[:400]
        except Exception as e2:
            info['parse_error'] = repr(e2)[:120]
            info['head_400'] = (txt or '')[:400]
        print(json.dumps(info, indent=1)[:1800])
        out[url] = {'text': txt}
    except Exception as e:
        print('FAILED:', repr(e)[:300])
        out[url] = {'error': repr(e)[:300]}
json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/transcripts_am_20261220.json', 'w'), indent=1, default=str)
print('saved')
