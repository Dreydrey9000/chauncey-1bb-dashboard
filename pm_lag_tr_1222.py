# PM 2026-12-22: (1) daily-metrics lag check for Kevin's 11a reel; (2) transcript for Bedros' new 3:48p reel
import json, urllib.request

KEY = json.load(open('/Users/andrethomas/.zernio/config.json'))['apiKey']
API = 'https://getlate.dev/api/v1'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

# (1) Kevin IG daily metrics today + Drey IG (for the story + any reel)
for name, aid in [('kevin_ig', '6a1c97b22b2567671a7ff845'), ('drey_ig', '6a1c7e1e2b2567671a7f25ee')]:
    try:
        d = get(f'analytics/daily-metrics?platform=instagram&accountId={aid}&fromDate=2026-12-22&toDate=2026-12-22')
        print('===', name, 'daily-metrics 12-22:', json.dumps(d)[:600])
    except Exception as e:
        print('===', name, 'daily-metrics FAILED:', repr(e)[:200])

# (2) TokScript transcript for Bedros' new reel
ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
tkey = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        tkey = line.split('=', 1)[1].strip().strip('"').strip("'")
if not tkey:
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
    hdr = {'Authorization': 'Bearer ' + tkey, 'Content-Type': 'application/json', 'Accept': accept}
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

try:
    res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/DhQ8cgDMKOb/'}})
    txt = json.dumps(res, default=str)
    # extract title + first transcript segments
    for c in (res.get('content') or []):
        if c.get('type') == 'text':
            d = json.loads(c['text'])
            print('=== BEDROS NEW REEL (DhQ8cgDMKOb) title:', str(d.get('title'))[:300])
            print('duration:', d.get('duration'))
            segs = (d.get('transcript') or {}).get('segments') or []
            print('segments:', len(segs))
            for s in segs[:10]:
                print(f"  [{s.get('start')}-{s.get('end')}s] {s.get('text')}")
            break
except Exception as e:
    print('transcript FAILED:', repr(e)[:300])
