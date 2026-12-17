#!/usr/bin/env python3
"""PM 2026-12-17 lookalike scan via TokScript MCP direct RPC.
Rotation tonight: rowancheung (Drey lane, last scanned 12-14), davidmeltzer
(Kevin lane, rate-limited this morning — retry), gerardadams (re-check the
young 12-16 micro-clip), bedroskeuilian (anchor 12-14 reel re-check).
Rate-limit protocol: if the WHOLE batch fails, wait 240s and retry (max 3 rounds).
Saves raw/lk_pm_20261217.json."""
import json, time, urllib.request, urllib.error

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

def pull_user(user):
    res = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': user, 'count': 12}})
    items = extract_items(res)
    if not items:
        return {'error': 'no text payload', 'raw': json.dumps(res, default=str)[:800]}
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
    return {'username': user, 'reels': rows}

USERS = ['rowancheung', 'davidmeltzer', 'gerardadams', 'bedroskeuilian']
out = {}
for round_no in range(1, 4):
    failed = []
    for user in USERS:
        if user in out:
            continue
        try:
            r = pull_user(user)
            out[user] = r
            print('=' * 20, user, '=' * 20)
            if 'error' in r:
                print('  ERROR:', r['error'])
                failed.append(user)
                continue
            for row in r['reels']:
                print(f"  {row['date']} | views={row['views']} likes={row['likes']} comments={row['comments']} | {row['url']}")
                print(f"      {row['caption'][:110].replace(chr(10), ' ')}")
        except Exception as e:
            msg = repr(e)[:200]
            print(f"  {user} FAILED: {msg}")
            failed.append(user)
    if not failed:
        break
    remaining = [u for u in failed if u not in out or 'error' in out.get(u, {})]
    if not remaining:
        break
    print(f"\n>>> batch failures: {remaining} — rate-limit protocol: waiting 240s (round {round_no}) <<<")
    time.sleep(240)

path = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lk_pm_20261217.json'
with open(path, 'w') as f:
    json.dump(out, f, indent=1, default=str)
print('\nSaved:', path)
print('Users with full data:', [u for u, r in out.items() if 'reels' in r])
print('Users failed:', [u for u, r in out.items() if 'error' in r])
