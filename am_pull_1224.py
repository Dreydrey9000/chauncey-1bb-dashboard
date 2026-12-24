# AM pull 2026-12-24 — save lookalike reels JSON + transcripts for the two anchor reels
import json, os, urllib.request, sys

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

USERS = ['liamottley', 'rowancheung', 'bedroskeuilian', 'gerardadams', 'davidmeltzer']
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
        rows = []
        if items:
            items = sorted(items, key=lambda it: str(it.get('timestamp') or ''), reverse=True)
        for it in (items or []):
            if not isinstance(it, dict):
                continue
            stats = it.get('stats') if isinstance(it.get('stats'), dict) else {}
            it = {**it, **stats}
            def g(*names, default=''):
                for n in names:
                    if it.get(n) not in (None, ''):
                        return it.get(n)
                return default
            url = str(g('url', 'link', 'permalink', 'web_link'))
            if url and '/reel/' not in url and 'instagram.com' in url:
                continue
            rows.append({
                'date': str(g('date', 'taken_at', 'createdAt', 'created_at', 'timestamp')),
                'views': g('views', 'viewCount', 'playCount', 'play_count'),
                'likes': g('likes', 'likeCount', 'like_count'),
                'comments': g('comments', 'commentCount', 'comment_count'),
                'duration_s': it.get('duration_s'),
                'caption': str(g('caption', 'title', 'text'))[:200],
                'url': url,
            })
        out[user] = {'status': 'ok', 'rows': rows}
        print(user, 'ok', len(rows), 'newest:', rows[0]['date'][:19] if rows else 'none')
    except Exception as e:
        out[user] = {'status': 'failed', 'error': repr(e)[:200]}
        print(user, 'FAILED', repr(e)[:150])

with open('am_look_1224.json', 'w') as f:
    json.dump(out, f, indent=1)

# Transcripts for the two anchor reels (mechanic honesty: captions come back empty)
TR = {
    'bedros_podcast_1223': 'https://www.instagram.com/reel/DhRWeJAO4Ie/',
    'gerard_room_1221': 'https://www.instagram.com/reel/DhN7c9ahtkE/',
}
trs = {}
for k, u in TR.items():
    try:
        res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': u}})
        txt = None
        if isinstance(res, dict):
            for c in (res.get('content') or []):
                if c.get('type') == 'text':
                    try:
                        txt = json.loads(c['text'])
                    except json.JSONDecodeError:
                        continue
        trs[k] = txt
        if txt:
            print('transcript', k, 'ok duration:', txt.get('duration'), '| title:', str(txt.get('title'))[:60])
        else:
            print('transcript', k, 'EMPTY')
    except Exception as e:
        trs[k] = {'error': repr(e)[:200]}
        print('transcript', k, 'FAILED', repr(e)[:150])

with open('am_tr_1224.json', 'w') as f:
    json.dump(trs, f, indent=1)
print('saved am_look_1224.json + am_tr_1224.json')
