#!/usr/bin/env python3
"""Morning lookalike pull for 2026-11-30 AM.
Calls TokScript get_instagram_user_reels (count 12) for the rotation handles
and saves verbatim structured JSON to raw/lookalikes_2026-11-30-am.json.
Every number quoted in the brief must come from this file.
"""
import json
import os
import sys
import urllib.request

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
USERS = ['rowancheung', 'gerardadams', 'bedroskeuilian']
OUT = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lookalikes_2026-11-30-am.json'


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

out = {}
for user in USERS:
    try:
        res = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': user, 'count': 12}})
        items = None
        if isinstance(res, dict):
            content = res.get('content') or []
            for c in content:
                if c.get('type') == 'text':
                    try:
                        data = json.loads(c['text'])
                    except json.JSONDecodeError:
                        continue
                    if isinstance(data, list):
                        items = data
                    elif isinstance(data, dict):
                        for k in ('posts', 'reels', 'videos', 'data', 'items', 'results'):
                            if isinstance(data.get(k), list):
                                items = data[k]
                                break
                        if items is None and any(isinstance(v, dict) and ('views' in v or 'viewCount' in v or 'shortcode' in v) for v in data.values()):
                            items = list(data.values())
        out[user] = {'ok': bool(items), 'items': items or [], 'error': None}
        print(user, '->', len(items or []), 'items')
    except Exception as e:
        out[user] = {'ok': False, 'items': [], 'error': repr(e)[:300]}
        print(user, '-> FAILED:', repr(e)[:200])

with open(OUT, 'w', encoding='utf-8') as f:
    json.dump({'pulled_at': '2026-11-30T07:00:54-05:00', 'rotation': USERS, 'data': out}, f, indent=1, default=str)
print('saved', OUT)
