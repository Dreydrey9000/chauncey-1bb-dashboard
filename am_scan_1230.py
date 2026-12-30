# AM 2026-12-30 lookalike scan — TokScript direct MCP (api.tokscript.com/mcp)
# 5 profiles, count=12 reels. Writes am_look_1230.json.
import json, os, time

BASE = os.path.dirname(os.path.abspath(__file__))
ENV = {}
with open(os.path.expanduser('~/.hermes/profiles/chauncey/.env')) as f:
    for line in f:
        line = line.strip()
        if line.startswith('MCP_TOKSCRIPT_API_KEY='):
            ENV['key'] = line.split('=', 1)[1].strip().strip('"').strip("'")

KEY = ENV['key']
URL = 'https://api.tokscript.com/mcp'
ID = 1600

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

HANDLES = ['liamottley', 'rowancheung', 'bedroskeuilian', 'davidmeltzer', 'gerardadams']
SLEEPS = [20, 240]  # rate-limit backoff: pitfall 2026-12-14 says wait 4 min, retry batch
out = {}
for h in HANDLES:
    for attempt in (1, 2, 3):
        try:
            res, raw = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': h, 'count': 12}}, sid=ID); ID += 1
            reels = None
            if res is not None:
                for c in (res.get('content') or []):
                    if c.get('type') == 'text':
                        try:
                            j = json.loads(c['text'])
                            reels = j.get('posts')
                        except Exception:
                            pass
            if reels is None:
                raise RuntimeError('no posts parsed; raw head: ' + raw[:200])
            out[h] = [{'url': p.get('url') or p.get('shortcode') or p.get('permalink'),
                       'caption': str(p.get('caption') or '')[:200],
                       'ts': p.get('timestamp') or p.get('postedAt') or p.get('createdAt'),
                       'views': (p.get('stats') or {}).get('views'),
                       'likes': (p.get('stats') or {}).get('likes'),
                       'comments': (p.get('stats') or {}).get('comments')} for p in reels]
            print('=== %s: %d reels' % (h, len(reels)))
            for p in out[h]:
                print('  %s %sv %sc %s | %s' % (str(p['ts'])[:16], p['views'], p['comments'], p['url'][-30:], p['caption'][:60].replace('\n', ' ')))
            break
        except Exception as e:
            print('%s attempt %d failed: %r' % (h, attempt, e))
            if attempt == 3:
                out[h] = {'error': repr(e)[:200]}
            else:
                time.sleep(SLEEPS[min(attempt - 1, len(SLEEPS) - 1)])
    time.sleep(3)

with open(os.path.join(BASE, 'am_look_1230.json'), 'w') as f:
    json.dump(out, f, indent=1)
print('saved am_look_1230.json')
