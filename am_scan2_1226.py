# Save rowan+meltzer rows (from this run's direct pull) + pull Meltzer's luck-reel transcript
import json, subprocess, urllib.request, urllib.error

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'

# --- transcript for Meltzer's Christmas-morning luck reel (this run) ---
ENV = '/Users/andrethomas/.hermes/profiles/chauncey/.env'
key = None
for line in open(ENV):
    line = line.strip()
    if line.startswith('MCP_TOKSCRIPT_API_KEY='):
        key = line.split('=', 1)[1].strip().strip('"').strip("'")
if not key:
    raise SystemExit('no key')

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
    with urllib.request.urlopen(req, timeout=90) as resp:
        raw = resp.read().decode('utf-8', 'replace')
    try:
        j = json.loads(raw)
        if 'error' in j:
            raise RuntimeError(json.dumps(j['error'])[:200])
        if 'result' in j:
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
    if 'error' in (payload or {}):
        raise RuntimeError(json.dumps(payload['error'])[:200])
    return (payload or {}).get('result')

rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
rpc('notifications/initialized', notif=True)

res = rpc('tools/call', {'name': 'get_instagram_transcript', 'arguments': {'video_url': 'https://www.instagram.com/reel/DhX8ZH3JdjA/'}})
parsed = None
for c in (res.get('content') or []):
    if c.get('type') == 'text':
        try:
            parsed = json.loads(c['text'])
        except json.JSONDecodeError:
            parsed = c['text']
print('meltzer luck reel: duration=%s' % (parsed.get('duration') if isinstance(parsed, dict) else '?'))
if isinstance(parsed, dict):
    for s in (parsed.get('transcript') or {}).get('segments', []):
        print('  [%.0f] %s' % (s.get('start', 0), s.get('text', '')))
json.dump({'meltzer_1225': parsed}, open(BASE + '/am_tr_meltzer_1226.json', 'w'), indent=1)

# --- rowan + meltzer scan rows from this run's direct pull output ---
rowan = [
    {'date': '2026-12-21T15:00:47.000Z', 'views': 302763, 'likes': 8583, 'comments': 131, 'caption': '', 'url': 'https://www.instagram.com/reel/DhNwD3MRmpF/'},
    {'date': '2026-12-18T19:00:40.000Z', 'views': 67739, 'likes': 408, 'comments': 18, 'caption': '', 'url': 'https://www.instagram.com/reel/DhGdINkxnuU/'},
    {'date': '2026-12-17T17:00:13.000Z', 'views': 30143, 'likes': 410, 'comments': 79, 'caption': '', 'url': 'https://www.instagram.com/reel/DhDqjEBx4-6/'},
    {'date': '2026-12-16T23:07:59.000Z', 'views': 38358, 'likes': 493, 'comments': 11, 'caption': '', 'url': 'https://www.instagram.com/reel/DhBv110ByCH/'},
    {'date': '2026-12-15T18:50:08.000Z', 'views': 61779, 'likes': 1742, 'comments': 25, 'caption': '', 'url': 'https://www.instagram.com/reel/Dg-tidRBrbB/'},
    {'date': '2026-12-14T18:34:28.000Z', 'views': 63305, 'likes': 1406, 'comments': 13, 'caption': '', 'url': 'https://www.instagram.com/reel/Dg8G8xmhbI9/'},
    {'date': '2026-12-11T18:55:04.000Z', 'views': 65480, 'likes': 1661, 'comments': 17, 'caption': '', 'url': 'https://www.instagram.com/reel/Dg0a6_xBqt_/'},
    {'date': '2026-12-10T18:31:35.000Z', 'views': 39487, 'likes': 587, 'comments': 12, 'caption': '', 'url': 'https://www.instagram.com/reel/DgxzcNVhL70/'},
    {'date': '2026-12-09T16:15:08.000Z', 'views': 21042, 'likes': 221, 'comments': 19, 'caption': '', 'url': 'https://www.instagram.com/reel/Dgu_B74xwJJ/'},
    {'date': '2026-06-11T21:16:17.000Z', 'views': 1335517, 'likes': 92243, 'comments': 341, 'caption': '', 'url': 'https://www.instagram.com/reel/DZddnLvOmMC/'},
    {'date': '2025-10-10T18:45:27.000Z', 'views': 697427, 'likes': 6972, 'comments': 1295, 'caption': '', 'url': 'https://www.instagram.com/reel/DPo6Y-zCQlN/'},
    {'date': '2025-09-18T00:44:59.000Z', 'views': 162975, 'likes': 4680, 'comments': 83, 'caption': '', 'url': 'https://www.instagram.com/reel/DOuVQIKDYzQ/'},
]
meltzer = [
    {'date': '2026-12-25T23:00:21.000Z', 'views': 2916, 'likes': 56, 'comments': 3, 'caption': '', 'url': 'https://www.instagram.com/reel/DhY6Hx7zHvn/'},
    {'date': '2026-12-25T14:00:57.000Z', 'views': 121074, 'likes': 4138, 'comments': 13, 'caption': '', 'url': 'https://www.instagram.com/reel/DhX8ZH3JdjA/'},
    {'date': '2026-12-24T23:01:00.000Z', 'views': 3945, 'likes': 95, 'comments': 11, 'caption': '', 'url': 'https://www.instagram.com/reel/DhWVZpGifbM/'},
    {'date': '2026-12-24T14:00:36.000Z', 'views': 3843, 'likes': 113, 'comments': 4, 'caption': '', 'url': 'https://www.instagram.com/reel/DhVXjqWqo-p/'},
    {'date': '2026-12-24T02:00:45.000Z', 'views': 6994, 'likes': 164, 'comments': 10, 'caption': '', 'url': 'https://www.instagram.com/reel/DhUFLW6Bbak/'},
    {'date': '2026-12-23T22:23:06.000Z', 'views': 2099, 'likes': 43, 'comments': 4, 'caption': '', 'url': 'https://www.instagram.com/reel/DhTsRQFpUNu/'},
    {'date': '2026-12-22T14:01:02.000Z', 'views': 42309, 'likes': 1246, 'comments': 15, 'caption': '', 'url': 'https://www.instagram.com/reel/DhQOBHhTvWA/'},
    {'date': '2026-12-22T00:00:44.000Z', 'views': 2250, 'likes': 62, 'comments': 4, 'caption': '', 'url': 'https://www.instagram.com/reel/DhOt2iAhBfO/'},
    {'date': '2026-12-21T14:00:59.000Z', 'views': 2351, 'likes': 23, 'comments': 1, 'caption': '', 'url': 'https://www.instagram.com/reel/DhNpN0bhJqy/'},
    {'date': '2026-12-21T01:00:27.000Z', 'views': 2805, 'likes': 60, 'comments': 6, 'caption': '', 'url': 'https://www.instagram.com/reel/DhMP5AYKo3p/'},
    {'date': '2024-09-11T22:45:57.000Z', 'views': 1745776, 'likes': 44235, 'comments': 246, 'caption': '', 'url': 'https://www.instagram.com/reel/C_y0ttisK-h/'},
    {'date': '2024-08-22T22:01:14.000Z', 'views': 1181349, 'likes': 53031, 'comments': 465, 'caption': '', 'url': 'https://www.instagram.com/reel/C-_PsvEPf7V/'},
]
json.dump({'rowancheung': {'status': 'ok', 'rows': rowan}, 'davidmeltzer': {'status': 'ok', 'rows': meltzer}},
          open(BASE + '/am_look2_1226.json', 'w'), indent=1)
print('saved am_look2_1226.json')
