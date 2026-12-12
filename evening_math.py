#!/usr/bin/env python3
"""Compute evening-check numbers from raw/evening_<date>_daily.json (already pulled).
Pure math on the saved JSON — no network. Prints DOD deltas, ER, flags, window stats."""
import json, datetime, sys

path = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/evening_2026-12-12_daily.json'
raw = json.load(open(path))
today = '2026-12-12'
yest = '2026-12-11'

def interactions(m):
    return (m.get('likes') or 0) + (m.get('comments') or 0) + (m.get('shares') or 0) + (m.get('saves') or 0)

def fmt(n):
    return f"{n:,}"

for name in ('drey', 'kevin'):
    print(f"\n===== {name.upper()} =====")
    days = raw[name]['data']['dailyData']
    by_date = {d['date']: d for d in days}
    t = by_date[today]['metrics']
    y = by_date[yest]['metrics']
    rows = []
    for label, key in [('posts', None), ('reach', 'reach'), ('likes', 'likes'),
                       ('comments', 'comments'), ('shares', 'shares'), ('saves', 'saves')]:
        if key is None:
            tv = by_date[today]['postCount']; yv = by_date[yest]['postCount']
        else:
            tv = t.get(key) or 0; yv = y.get(key) or 0
        delta = (tv - yv)
        pct = (delta / yv * 100) if yv else None
        flag = ''
        if pct is not None and abs(pct) > 50:
            flag = ' [FLAG >50%]'
        pct_s = f"{pct:+.0f}%" if pct is not None else ('n/a' if yv == 0 and tv == 0 else ('new' if yv == 0 else '?'))
        rows.append(f"{label}: {fmt(tv)} vs {fmt(yv)} ({pct_s}){flag}")
    ti, yi = interactions(t), interactions(y)
    ter = ti / t['reach'] * 100 if t.get('reach') else None
    yer = yi / y['reach'] * 100 if y.get('reach') else None
    print("TODAY vs YESTERDAY")
    for r in rows:
        print('  ' + r)
    print(f"  interactions: {ti} vs {yi}")
    print(f"  ER: {ter:.2f}% vs {yer:.2f}%" if ter and yer else f"  ER: {ter} vs {yer}")
    # window
    tw = {k: sum((d['metrics'].get(k) or 0) for d in days) for k in ('reach','likes','comments','shares','saves')}
    twposts = sum(d['postCount'] for d in days)
    twi = interactions({'likes': tw['likes'], 'comments': tw['comments'], 'shares': tw['shares'], 'saves': tw['saves']})
    wer = twi / tw['reach'] * 100 if tw['reach'] else 0
    print(f"5-DAY WINDOW ({days[0]['date']} – {days[-1]['date']}): {twposts} posts, reach {fmt(tw['reach'])}, interactions {twi}, ER {wer:.2f}%")
    print("reach by day: " + " -> ".join(f"{d['date'][-5:]} {fmt(d['metrics']['reach'])}" for d in days))
