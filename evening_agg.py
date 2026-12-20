#!/usr/bin/env python3
"""Aggregate raw/evening_check.json (canonical daily-metrics, attribution=received).
Prints per-day: posts, reach, likes, comments, shares, saves, ER — plus post-level
context for today. ER = (likes+comments+shares+saves) / reach."""
import json, datetime
from collections import defaultdict

BASE = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
d = json.load(open(f'{BASE}/raw/evening_check.json'))
window = d['window']
print(f"Window: {window[0]} .. {window[1]} (daily-metrics, attribution=received, UTC dates)\n")

for key in ['drey_ig', 'kevin_ig']:
    daily = (d['daily'].get(key) or {}).get('dailyData') or []
    print(f"===== {key} =====")
    print(f"{'date':<12}{'posts':>6}{'reach':>8}{'likes':>7}{'comm':>6}{'shares':>8}{'saves':>7}{'ER%':>7}")
    for row in daily:
        m = row.get('metrics') or {}
        inter = (m.get('likes') or 0) + (m.get('comments') or 0) + (m.get('shares') or 0) + (m.get('saves') or 0)
        er = (inter / m['reach'] * 100) if m.get('reach') else 0.0
        print(f"{row.get('date'):<12}{row.get('postCount') or 0:>6}{m.get('reach') or 0:>8}"
              f"{m.get('likes') or 0:>7}{m.get('comments') or 0:>6}{m.get('shares') or 0:>8}"
              f"{m.get('saves') or 0:>7}{er:>7.2f}")
    print()

# today's posts context (post-level, by reach)
print("===== today's posts (post-level context, by reach) =====")
for key in ['drey_ig', 'kevin_ig']:
    posts = (d['postlevel'].get(key) or {}).get('posts') or []
    today = window[1]
    todays = [p for p in posts if (p.get('publishedAt') or '')[:10] == today]
    todays.sort(key=lambda p: (p.get('analytics') or {}).get('reach') or 0, reverse=True)
    print(f"--- {key}: {len(todays)} posts today")
    for p in todays:
        a = p.get('analytics') or {}
        mt = p.get('mediaProductType') or p.get('mediaType') or '?'
        print(f"  {p.get('publishedAt','')[11:16]}Z {mt:<8} reach={a.get('reach')} likes={a.get('likes')} "
              f"comm={a.get('comments')} shares={a.get('shares')} saves={a.get('saves')} "
              f"views={a.get('views')} | {(p.get('content') or '')[:55]!r}")
    print()
