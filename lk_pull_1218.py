#!/usr/bin/env python3
"""AM 2026-12-18 lookalike scan via TokScript MCP direct RPC.
Rotation: rowancheung (in), liamottley, bedroskeuilian, gerardadams (meltzer rotated out).
Saves raw/lk_am_20261218.json. Diffs vs raw/lk_am_20261217.json for what's NEW."""
import json, urllib.request, urllib.error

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
        raise RuntimeError('no JSON payload in SSE; first 200 chars: ' + raw[:200])
    if 'error' in payload:
        raise RuntimeError('rpc error: ' + json.dumps(payload['error'])[:300])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

USERS = ['rowancheung', 'liamottley', 'bedroskeuilian', 'gerardadams']

def extract_items(res):
    if not isinstance(res, dict):
        return None
    content = res.get('content') or []
    for c in content:
        if c.get('type') == 'text':
            try:
                data = json.loads(c['text'])
            except json.JSONDecodeError:
                continue
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                for k in ('posts', 'reels', 'videos', 'data', 'items', 'results'):
                    if isinstance(data.get(k), list):
                        return data[k]
    return None

out = {}
for user in USERS:
    print('=' * 20, user, '=' * 20)
    try:
        res = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': user, 'count': 12}})
        items = extract_items(res)
        if not items:
            out[user] = {'error': 'no text payload', 'raw': json.dumps(res, default=str)[:800]}
            print('  NO TEXT PAYLOAD')
            continue
        rows = []
        for it in items:
            if not isinstance(it, dict):
                continue
            stats = it.get('stats') if isinstance(it.get('stats'), dict) else {}
            flat = {**it, **stats}
            def g(*names, default=''):
                for n in names:
                    if flat.get(n) not in (None, ''):
                        return flat.get(n)
                return default
            url = str(g('url', 'link', 'permalink', 'web_link'))
            if url and '/reel/' not in url and 'instagram.com' in url:
                continue
            rows.append({
                'url': url,
                'views': g('views', 'viewCount', 'playCount', 'play_count'),
                'likes': g('likes', 'likeCount', 'like_count'),
                'comments': g('comments', 'commentCount', 'comment_count'),
                'date': g('date', 'taken_at', 'createdAt', 'created_at', 'timestamp'),
                'caption': str(g('caption', 'title', 'text'))[:400],
            })
        rows = sorted(rows, key=lambda r: str(r['date']), reverse=True)
        out[user] = {'username': user, 'reels': rows}
        for r in rows:
            print(f"  {r['date']} | views={r['views']} likes={r['likes']} comments={r['comments']} | {r['url']}")
            print(f"      {r['caption'][:110].replace(chr(10), ' ')}")
    except Exception as e:
        out[user] = {'error': repr(e)[:300]}
        print('  FAILED:', repr(e)[:200])

path = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_am_20261218.json'
with open(path, 'w') as f:
    json.dump(out, f, indent=1, default=str)
print('\nSaved:', path)

# diff vs yesterday's AM pull
try:
    prev = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_am_20261217.json'))
    print('\n=== NEW vs 12-17 AM pull ===')
    for user in USERS:
        if user not in prev or 'reels' not in prev.get(user, {}):
            continue
        prev_urls = {r['url'] for r in prev[user]['reels']}
        if 'reels' not in out.get(user, {}):
            continue
        for r in out[user]['reels']:
            if r['url'] not in prev_urls:
                print(f"  NEW {user}: {r['date']} views={r['views']} likes={r['likes']} comments={r['comments']} {r['url']}")
                print(f"      {r['caption'][:150].replace(chr(10), ' ')}")
except Exception as e:
    print('diff skipped:', repr(e)[:200])
