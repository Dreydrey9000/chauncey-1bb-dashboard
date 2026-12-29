# AM 1229: pull bedroskeuilian reels and save to am_look_1229_bedros.json
import json, sys
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import tokscript_pull as tp

tp.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
tp.rpc('notifications/initialized', notif=True)

res = tp.rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': 'bedroskeuilian', 'count': 12}})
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
print('bedros items:', len(items) if items else 0)
json.dump({'bedroskeuilian': {'ok': bool(items), 'items': items}}, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229_bedros.json', 'w'), default=str)
print('saved')
