# PM 2026-12-22 lookalike scan — Drey lane: bedroskeuilian (fresh delta on 12-20 analogy + overnight 38.6s story reel) + liamottley (dark since 12-15); Kevin lane: gerardadams (room reel maturation)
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

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

USERS = ['bedroskeuilian', 'liamottley', 'gerardadams']

def pull(user):
    res = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': user, 'count': 12}})
    items = None
    if isinstance(res, dict):
        content = res.get('content') or []
        for c in content:
            if c.get('type') != 'text':
                continue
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
                if items is None:
                    for v in data.values():
                        if isinstance(v, list) and v and isinstance(v[0], dict):
                            items = v
                            break
    if not items:
        return {'status': 'unparsed', 'raw': json.dumps(res, default=str)[:1200]}
    rows = []
    items = sorted(items, key=lambda it: str(it.get('timestamp') or ''), reverse=True)
    for it in items:
        if not isinstance(it, dict):
            continue
        stats = it.get('stats')
        if not isinstance(stats, dict):
            stats = {}
        merged = dict(it)
        merged.update(stats)
        def g(item, *names, **kw):
            default = kw.get('default', '')
            for n in names:
                v = item.get(n)
                if v is not None and v != '':
                    return v
            return default
        url = g(merged, 'url', 'link', 'permalink', 'web_link')
        if url and '/reel/' not in str(url) and 'instagram.com' in str(url):
            continue
        rows.append({
            'date': str(g(merged, 'date', 'taken_at', 'createdAt', 'created_at', 'timestamp')),
            'views': g(merged, 'views', 'viewCount', 'playCount', 'play_count', default=None),
            'likes': g(merged, 'likes', 'likeCount', 'like_count', default=None),
            'comments': g(merged, 'comments', 'commentCount', 'comment_count', default=None),
            'duration_s': g(merged, 'duration', 'durationSeconds', 'duration_s', default=None),
            'caption': str(g(merged, 'caption', 'title', 'text'))[:300],
            'url': str(url),
        })
    return {'status': 'ok', 'rows': rows}

out = {}
retry = []
for user in USERS:
    print('=' * 20, user, '=' * 20, flush=True)
    try:
        out[user] = pull(user)
    except Exception as e:
        msg = repr(e)
        if 'rate' in msg.lower():
            print('  RATE-LIMITED, will retry once after 240s:', msg[:150], flush=True)
            out[user] = {'status': 'rate_limited', 'error': msg[:200]}
            retry.append(user)
        else:
            print('  FAILED:', msg[:200], flush=True)
            out[user] = {'status': 'failed', 'error': msg[:200]}

if retry:
    print('waiting 240s to retry:', retry, flush=True)
    time.sleep(240)
    for user in retry:
        try:
            out[user] = pull(user)
            print('retry ok:', user, flush=True)
        except Exception as e:
            out[user] = {'status': 'failed_after_retry', 'error': repr(e)[:200]}
            print('retry failed:', user, repr(e)[:150], flush=True)

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_look_1222.json', 'w'), indent=1)
print('\nSaved pm_look_1222.json. Summary:')
for user, res in out.items():
    print('---', user, res.get('status'))
    for r in (res.get('rows') or [])[:12]:
        print(f"  {r['date'][:19]} | v={r['views']} l={r['likes']} c={r['comments']} | dur={r['duration_s']}")
        print(f"      {r['url']}")
        print(f"      {r['caption'][:110]}")
