#!/usr/bin/env python3
"""PM 2026-12-14 lookalike pull: SAME tokscript_pull.py rpc path, but saves JSON per handle
(views+likes+comments+date+url+caption) so pm_calc_1214.py can compute medians from THIS run.
Retries each handle once after 260s when rate-limited. Saves pm_look_20261214.json."""
import json, os, sys, time, importlib.util

spec = importlib.util.spec_from_file_location(
    'tp', '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/tokscript_pull.py')
tp = importlib.util.module_from_spec(spec)
# suppress the __main__ block: it reads sys.argv — set argv to the users we want, harmless
sys.argv = ['tokscript_pull.py', 'liamottley']
spec.loader.exec_module(tp)

rpc = tp.rpc  # already initialized? No: exec_module runs module top-level which does initialize.

def pull(username, count=12):
    res = rpc('tools/call', {'name': 'get_instagram_user_reels',
                             'arguments': {'username': username, 'count': count}})
    items = None
    if isinstance(res, dict):
        content = res.get('content') or []
        for c in content:
            if c.get('type') == 'text':
                if c.get('isError'):
                    raise RuntimeError('provider rate-limit: ' + c['text'][:120])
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
    if not items:
        raise RuntimeError('no items parsed')
    out = []
    for it in items:
        if not isinstance(it, dict):
            continue
        stats = it.get('stats') if isinstance(it.get('stats'), dict) else {}
        m = {**it, **stats}
        def g(*names, default=''):
            for n in names:
                if m.get(n) not in (None, ''):
                    return m.get(n)
            return default
        url = str(g('url', 'link', 'permalink', 'web_link'))
        if '/reel/' not in url:
            continue
        out.append({'url': url,
                    'views': g('views', 'viewCount', 'playCount', 'play_count'),
                    'likes': g('likes', 'likeCount', 'like_count'),
                    'comments': g('comments', 'commentCount', 'comment_count'),
                    'date': str(g('date', 'taken_at', 'createdAt', 'created_at', 'timestamp')),
                    'caption': str(g('caption', 'title', 'text'))[:200]})
    return out

USERS = ['rowancheung', 'liamottley', 'bedroskeuilian', 'davidmeltzer', 'gerardadams']
result = {}
for u in USERS:
    for attempt in (1, 2):
        try:
            result[u] = {'username': u, 'reels': pull(u)}
            print(u, 'ok n=', len(result[u]['reels']))
            break
        except Exception as e:
            print(u, 'attempt', attempt, 'FAILED:', repr(e)[:160])
            if attempt == 1:
                print('  waiting 260s before retry...')
                time.sleep(260)
            else:
                result[u] = {'username': u, 'reels': [], 'error': repr(e)[:200]}

path = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/pm_look_20261214.json'
with open(path, 'w') as f:
    json.dump(result, f, indent=1)
print('saved', path)
