# AM 2026-12-28 lookalike scan — TokScript direct MCP, 5 profiles, saves am_look_1228.json
import json, os, sys, statistics, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tokscript_pull import rpc

USERS = ['bedroskeuilian', 'gerardadams', 'liamottley', 'rowancheung', 'davidmeltzer']
out = {}
for user in USERS:
    try:
        res = rpc('tools/call', {'name': 'get_instagram_user_reels', 'arguments': {'username': user, 'count': 12}})
        items = None
        if isinstance(res, dict):
            for c in res.get('content') or []:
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
        if not items:
            print(user, 'UNPARSED')
            out[user] = {'rows': [], 'error': 'unparsed'}
            continue
        items = sorted(items, key=lambda it: str(it.get('timestamp') or it.get('date') or ''), reverse=True)
        rows = []
        for it in items:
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
            if url and '/reel/' not in url:
                continue
            rows.append({
                'url': url,
                'views': g('views', 'viewCount', 'playCount', 'play_count'),
                'likes': g('likes', 'likeCount', 'like_count'),
                'comments': g('comments', 'commentCount', 'comment_count'),
                'date': str(g('date', 'taken_at', 'createdAt', 'created_at', 'timestamp')),
                'caption': str(g('caption', 'title', 'text'))[:120],
            })
        out[user] = {'rows': rows, 'pulled': datetime.datetime.now().isoformat()}
        med = statistics.median([r['views'] for r in rows]) if rows else None
        print('%s: n=%d median=%s newest=%s' % (user, len(rows), med, rows[0]['date'][:16] if rows else '-'))
    except Exception as e:
        out[user] = {'rows': [], 'error': repr(e)[:200]}
        print(user, 'FAILED:', repr(e)[:150])

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'am_look_1228.json'), 'w') as f:
    json.dump(out, f, default=str)
print('saved am_look_1228.json')
