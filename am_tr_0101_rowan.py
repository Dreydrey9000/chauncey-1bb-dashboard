# Rowan 12-21 Dec-best reel transcript (caption empty in reels pull)
import json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
ENV = {}
with open(os.path.expanduser('~/.hermes/profiles/chauncey/.env')) as f:
    for line in f:
        line = line.strip()
        if line.startswith('MCP_TOKSCRIPT_API_KEY='):
            ENV['key'] = line.split('=', 1)[1].strip().strip('"').strip("'")

KEY = ENV['key']
URL = 'https://api.tokscript.com/mcp'
ID = 1950

import urllib.request

def rpc(method, params, sid=None):
    global ID
    body = {'jsonrpc': '2.0', 'method': method, 'params': params}
    if sid is not None:
        body['id'] = sid
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={'Authorization': 'Bearer ' + KEY,
                 'Content-Type': 'application/json',
                 'Accept': 'application/json, text/event-stream'})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read().decode()
    events = []
    for ln in raw.splitlines():
        if ln.startswith('data:'):
            payload = ln[5:].strip()
            if payload:
                events.append(payload)
    result = None
    for ev in events:
        try:
            j = json.loads(ev)
        except Exception:
            continue
        if isinstance(j, dict) and 'result' in j:
            result = j['result']
    return result, raw

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-cron', 'version': '1.0'}}, sid=ID); ID += 1
try:
    rpc('notifications/initialized', {})
except Exception:
    pass

url = 'https://www.instagram.com/reel/DhNwD3MRmpF/'
try:
    res, raw = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': url}}, sid=ID); ID += 1
    parsed = None
    if res is not None:
        for c in (res.get('content') or []):
            if c.get('type') == 'text':
                try:
                    parsed = json.loads(c['text'])
                except Exception:
                    pass
    print('raw bytes: %d' % len(raw))
    if parsed:
        print('title: %r' % str(parsed.get('title'))[:200])
        print('duration: %r' % parsed.get('duration'))
        segs = parsed.get('segments') or []
        text = ' '.join(str(s.get('text', '')) for s in segs if isinstance(s, dict))
        print('transcript: %s' % text[:700])
    else:
        titles = re.findall(r'"title": "([^"]{0,120})', raw)
        durs = re.findall(r'"duration": ([0-9.]+)', raw)
        print('(fallback) titles=%s durs=%s' % (titles[:3], durs[:3]))
        print('raw head: %s' % raw[:400].replace('\n', ' '))
    with open(os.path.join(BASE, 'am_tr_0101_rowan.json'), 'w') as f:
        json.dump({'rowan_1221': raw}, f)
    print('saved am_tr_0101_rowan.json')
except Exception as e:
    print('FAILED: %r' % e)
