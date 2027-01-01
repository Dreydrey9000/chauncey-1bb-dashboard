# AM 2027-01-01 transcripts — Meltzer's 12-28 outlier pair (captions empty in reels pull)
# get_instagram_transcript via same RPC path; video_url arg (pitfall 2026-12-17). Save raw + regex-extract title/duration.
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
ID = 1900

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

TARGETS = [
    ('meltzer_1228_6p', 'https://www.instagram.com/reel/DhgojloR3LX/'),
    ('meltzer_1228_9a', 'https://www.instagram.com/reel/DhfqvtqPZwN/'),
]

out = {}
for name, url in TARGETS:
    try:
        res, raw = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': url}}, sid=ID); ID += 1
        out[name] = raw
        print('=== %s (%s): %d bytes raw' % (name, url.split('/')[-2], len(raw)))
        # full JSON if parseable
        parsed = None
        if res is not None:
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    try:
                        parsed = json.loads(c['text'])
                    except Exception:
                        pass
        if parsed:
            print('  title: %r' % parsed.get('title'))
            print('  duration: %r' % parsed.get('duration'))
            segs = parsed.get('segments') or parsed.get('transcript') or []
            if isinstance(segs, list):
                text = ' '.join(str(s.get('text', s) if isinstance(s, dict) else s) for s in segs)
            else:
                text = str(segs)
            print('  transcript: %s' % text[:600])
        else:
            titles = re.findall(r'"title": "([^"]{0,120})', raw)
            durs = re.findall(r'"duration": ([0-9.]+)', raw)
            print('  (fallback) titles=%s durs=%s' % (titles[:3], durs[:3]))
            print('  raw head: %s' % raw[:300].replace('\n', ' '))
    except Exception as e:
        print('%s FAILED: %r' % (name, e))
        out[name] = 'FAILED: ' + repr(e)[:200]

with open(os.path.join(BASE, 'am_tr_0101.json'), 'w') as f:
    json.dump(out, f)
print('saved am_tr_0101.json')
