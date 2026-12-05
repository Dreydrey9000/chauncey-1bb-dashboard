#!/usr/bin/env python3
"""Transcript pull for inspire picks — 2026-12-05 PM run (video_url argument)."""
import json, os, time, urllib.request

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

def rpc(method, params=None, notif=False):
    global MID
    body = {'jsonrpc': '2.0', 'method': method}
    if params is not None:
        body['params'] = params
    if not notif:
        body['id'] = MID
        MID += 1
    hdr = {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
           'Accept': 'application/json, text/event-stream'}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=hdr)
    with urllib.request.urlopen(req, timeout=180) as resp:
        raw = resp.read().decode('utf-8', 'replace')
    try:
        j = json.loads(raw)
        if 'error' in j:
            raise RuntimeError('rpc error: ' + json.dumps(j['error'])[:200])
        return j.get('result')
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
        raise RuntimeError('no SSE payload; head: ' + raw[:200])
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:200])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {},
                   'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

TARGETS = [
    ('bedroskeuilian', 'https://www.instagram.com/reel/DgkoSLJxJML/'),
    ('gerardadams',    'https://www.instagram.com/reel/Dgkdi2IRxIB/'),
    ('rowancheung',    'https://www.instagram.com/reel/DgiYSi5x0yP/'),
    ('davidmeltzer',   'https://www.instagram.com/reel/DgkqPCNw2fN/'),
]
out = {}
for who, u in TARGETS:
    print('=' * 15, who, u)
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        txt = ''
        if isinstance(res, dict):
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    txt += c.get('text', '')
        if not txt:
            txt = json.dumps(res, default=str)[:600] + ' [UNSTRUCTURED]'
        print(txt[:1800])
        out[who] = txt[:4000]
    except Exception as e:
        print('  FAILED:', repr(e)[:200])
        out[who] = 'FAILED: ' + repr(e)[:200]
    time.sleep(20)

with open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/transcripts_pm_2026-12-05.json', 'w') as f:
    json.dump(out, f)
print('saved raw/transcripts_pm_2026-12-05.json')
