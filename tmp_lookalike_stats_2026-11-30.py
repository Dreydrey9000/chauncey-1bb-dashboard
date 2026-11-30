#!/usr/bin/env python3
"""Parse the 2026-11-30 AM lookalike pull: per-handle newest reels, medians,
engagement ratios, and which reels are NEW since the last brief references.
All numbers printed here are the only ones allowed into the brief.
"""
import json
import statistics

PULL = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lookalikes_2026-11-30-am.json"
with open(PULL, encoding='utf-8') as f:
    pull = json.load(f)

def g(it, *names, default=None):
    for n in names:
        v = it.get(n)
        if v not in (None, ''):
            return v
    return default

summary = {}
for user, payload in pull['data'].items():
    items = payload.get('items') or []
    parsed = []
    for it in items:
        if not isinstance(it, dict):
            continue
        stats = it.get('stats') if isinstance(it.get('stats'), dict) else {}
        flat = {**it, **stats}
        url = g(flat, 'url', 'link', 'permalink', 'web_link', default='')
        if url and '/reel/' not in str(url) and 'instagram.com' in str(url):
            continue
        views = g(flat, 'views', 'viewCount', 'playCount', 'play_count')
        likes = g(flat, 'likes', 'likeCount', 'like_count')
        com = g(flat, 'comments', 'commentCount', 'comment_count')
        date = str(g(flat, 'date', 'taken_at', 'createdAt', 'created_at', 'timestamp', default=''))
        cap = str(g(flat, 'caption', 'title', 'text', default=''))[:110].replace('\n', ' ')
        try:
            views_i = int(views)
        except (TypeError, ValueError):
            views_i = None
        try:
            likes_i = int(likes)
        except (TypeError, ValueError):
            likes_i = None
        try:
            com_i = int(com)
        except (TypeError, ValueError):
            com_i = None
        parsed.append({'url': str(url), 'views': views_i, 'likes': likes_i, 'comments': com_i, 'date': date, 'caption': cap})

    parsed.sort(key=lambda p: p['date'], reverse=True)
    vlist = [p['views'] for p in parsed if p['views'] is not None]
    summary[user] = {
        'n': len(parsed),
        'median_views': statistics.median(vlist) if vlist else None,
        'max_views': max(vlist) if vlist else None,
        'newest_date': parsed[0]['date'] if parsed else None,
        'reels': parsed,
    }
    print('=' * 16, user, '=' * 16)
    print(f"n={len(parsed)} median_views={statistics.median(vlist)!r} max={max(vlist) if vlist else None} newest={parsed[0]['date'] if parsed else None}")
    for p in parsed:
        print(f"  {p['date'][:10]} | views={p['views']} likes={p['likes']} comments={p['comments']} | {p['url']}")
        print(f"      {p['caption']}")

with open("/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/tmp_lookalike_parsed_2026-11-30-am.json", 'w', encoding='utf-8') as f:
    json.dump(summary, f, indent=1, default=str)
print("\nsaved parsed summary")
