# AM inspire scan 2026-12-29: TokScript reels pull for 4 lookalikes, saves raw JSON per handle
import json, sys
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import tokscript_pull as tp

OUT = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json'
USERS = ['liamottley', 'rowancheung', 'gerardadams', 'davidmeltzer']

tp.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
tp.rpc('notifications/initialized', notif=True)

out = {}
for user in USERS:
    for attempt in range(2):
        try:
            res = tp.rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': user, 'count': 12}})
            items = None
            if isinstance(res, dict):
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
                            if items is None and any(isinstance(v, dict) and ('views' in v or 'viewCount' in v or 'shortcode' in v) for v in data.values()):
                                items = list(data.values())
            out[user] = {'ok': bool(items), 'items': items, 'error': None}
            print(user, 'OK' if items else 'EMPTY', len(items) if items else 0)
            break
        except Exception as e:
            out[user] = {'ok': False, 'items': None, 'error': repr(e)[:200]}
            print(user, 'FAILED attempt', attempt + 1, repr(e)[:120])
            if attempt == 1:
                print(user, 'excluded after two failures')

json.dump(out, open(OUT, 'w'), default=str)
print('saved', OUT)
