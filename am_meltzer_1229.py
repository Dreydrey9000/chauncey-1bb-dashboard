# Retry davidmeltzer once (single-profile reels pull), 2026-12-29 AM
import json, sys
sys.path.insert(0, '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
import tokscript_pull as tp

tp.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'chauncey-brief', 'version': '1.0'}})
tp.rpc('notifications/initialized', notif=True)

try:
    res = tp.rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': 'davidmeltzer', 'count': 12}})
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
    print('items:', len(items) if items else 0)
    if items:
        for it in sorted(items, key=lambda x: str(x.get('timestamp') or ''), reverse=True):
            stats = it.get('stats') if isinstance(it.get('stats'), dict) else {}
            it = {**it, **stats}
            def g(*names, default=''):
                for n in names:
                    if it.get(n) not in (None, ''):
                        return it.get(n)
                return default
            print(' ', g('date', 'taken_at', 'createdAt', 'created_at', 'timestamp'), '| views=', g('views', 'viewCount', 'playCount'), '| comments=', g('comments', 'commentCount'), '|', g('url', 'link', 'permalink'))
    else:
        print('RAW (truncated):', json.dumps(res, default=str)[:1200])
    json.dump({'davidmeltzer': {'ok': bool(items), 'items': items}}, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229_meltzer.json', 'w'), default=str)
except Exception as e:
    print('FAILED:', repr(e)[:300])
