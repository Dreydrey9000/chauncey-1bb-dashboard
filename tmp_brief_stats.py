#!/usr/bin/env python3
"""Morning inspire-brief stats for 2026-11-30 AM.
Computes every number quoted in the brief against THIS run's inputs
(posts_all.csv) + the fresh TokScript pull saved as JSON.
Rules (see pipeline-pitfalls): exact medians via repr, feed-only filters,
no int() truncation, every quoted stat printed by this script.
"""
import csv
import json
import statistics
import sys

CSV = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv"
PULL = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lookalikes_2026-11-30-am.json"

rows = []
with open(CSV, newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        rows.append(r)

def to_int(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    # exclude /stories/ URLs and empty content
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

def med(vals):
    v = [x for x in vals if x is not None]
    return statistics.median(v) if v else None

def stats_for(acct):
    sub = feed_only([r for r in rows if r['account'] == acct])
    reels = [r for r in sub if r.get('is_reel') == 'True']
    statics = [r for r in sub if r.get('is_reel') != 'True']
    out = {
        'n_feed': len(sub),
        'n_reels': len(reels),
        'n_statics': len(statics),
        'median_views_all': med([to_int(r['views']) for r in sub]),
        'median_views_reels': med([to_int(r['views']) for r in reels]),
        'median_views_statics': med([to_int(r['views']) for r in statics]),
    }
    themes = {}
    for r in sub:
        v = to_int(r['views'])
        if v is None:
            continue
        themes.setdefault(r['theme'], []).append(v)
    out['themes'] = {t: {'n': len(vs), 'median': statistics.median(vs), 'max': max(vs)} for t, vs in sorted(themes.items())}
    out['latest_date'] = max(r['date'] for r in sub) if sub else None
    # last 30 days of feed posts
    out['n_last30'] = sum(1 for r in sub if r['date'] >= '2026-11-01')
    return out

result = {}
for acct in ('drey_ig', 'kevin_ig', 'drey_tt', 'kevin_tt'):
    result[acct] = stats_for(acct)

# Top all-time Drey IG and Kevin IG posts (feed only)
for acct in ('drey_ig', 'kevin_ig'):
    sub = feed_only([r for r in rows if r['account'] == acct])
    top = sorted(sub, key=lambda r: to_int(r['views']) or 0, reverse=True)[:3]
    result[acct]['top3'] = [{'url': t['url'], 'views': to_int(t['views']), 'date': t['date'], 'theme': t['theme']} for t in top]

# Latest 3 posts per founder IG for "what's fresh" context
for acct in ('drey_ig', 'kevin_ig'):
    sub = sorted(feed_only([r for r in rows if r['account'] == acct]), key=lambda r: r['ts'], reverse=True)[:3]
    result[acct]['latest3'] = [{'date': r['date'], 'views': to_int(r['views']), 'theme': r['theme'], 'is_reel': r.get('is_reel')} for r in sub]

print(json.dumps(result, indent=1, default=str))
sys.stdout.write("\n--- TOKSCRIPT PULL SUMMARY ---\n")
try:
    with open(PULL, encoding='utf-8') as f:
        pull = json.load(f)
    print(json.dumps(pull, indent=1, default=str)[:6000])
except FileNotFoundError:
    print("PULL FILE NOT FOUND YET: " + PULL)
