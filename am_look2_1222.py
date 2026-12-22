# AM 2026-12-22 part 2: Bedros fresh re-pull (standing Drey pick) + Meltzer outlier transcript
import json, urllib.request, urllib.error

ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
key = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        key = line.split('=', 1)[1].strip().strip('"').strip("'")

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
    if notif and not raw.strip():
        return None
    try:
        j = json.loads(raw)
        if 'result' in j:
            return j['result']
    except json.JSONDecodeError:
        pass
    payload = None
    for line in raw.splitlines():
        if line.startswith('data:'):
            try:
                j = json.loads(line[5:].strip())
            except Exception:
                continue
            if 'result' in j:
                payload = j
    if payload is None:
        raise RuntimeError('no payload, raw first 200: ' + raw[:200])
    return payload['result']

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

# 1) Bedros reels fresh
res = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': 'bedroskeuilian', 'count': 12}})
items = None
for c in (res.get('content') or []):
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
rows = []
for it in sorted(items or [], key=lambda it: str(it.get('timestamp') or ''), reverse=True):
    if not isinstance(it, dict):
        continue
    stats = it.get('stats') or {}
    merged = dict(it)
    merged.update(stats)
    def g(item, *names, **kw):
        default = kw.get('default', '')
        for n in names:
            v = item.get(n)
            if v is not None and v != '':
                return v
        return default
    url = str(g(merged, 'url', 'link', 'permalink', 'web_link'))
    if '/reel/' not in url:
        continue
    rows.append({
        'date': str(g(merged, 'date', 'taken_at', 'createdAt', 'created_at', 'timestamp')),
        'views': g(merged, 'views', 'viewCount', 'playCount', 'play_count'),
        'likes': g(merged, 'likes', 'likeCount', 'like_count'),
        'comments': g(merged, 'comments', 'commentCount', 'comment_count'),
        'caption': str(g(merged, 'caption', 'title', 'text'))[:200],
        'url': url,
    })
print('=== bedroskeuilian fresh ===')
for r in rows[:12]:
    print(f"  {r['date'][:19]} | v={r['views']} l={r['likes']} c={r['comments']}")
    print(f"      {r['url']}")
json.dump({'status': 'ok', 'rows': rows}, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_bedros_1222.json', 'w'), indent=1)

# 2) Meltzer 12-16 outlier transcript
print()
print('=== meltzer outlier transcript (Dg_ezr4J8lS) ===')
res2 = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/Dg_ezr4J8lS/'}})
for c in (res2.get('content') or []):
    if c.get('type') == 'text':
        data = json.loads(c['text'])
        print('TITLE:', str(data.get('title') or '')[:700])
        print('DURATION:', data.get('duration'))
        print('PUBLISH:', data.get('publishDate'))
