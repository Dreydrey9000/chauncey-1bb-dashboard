#!/usr/bin/env python3
"""Corrected ET hour buckets for Kevin statics last 30 days.
5-8p ET = UTC hours 22,23,0,1 (EST, UTC-5)."""
import csv
import statistics
from datetime import datetime, timedelta

CSV = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv"
rows = list(csv.DictReader(open(CSV, encoding='utf-8')))

def to_i(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None

def feed_only(sub):
    return [r for r in sub if '/stories/' not in (r.get('url') or '') and (r.get('content') or '').strip()]

ksub = feed_only([r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-11-01'])

def hour_et(r):
    dt = datetime.fromisoformat(r['ts'])
    return (dt - timedelta(hours=5)).hour  # EST

eve = [to_i(r['views']) for r in ksub if r.get('is_reel') != 'True' and hour_et(r) in (17, 18, 19, 20)]
other = [to_i(r['views']) for r in ksub if r.get('is_reel') != 'True' and hour_et(r) not in (17, 18, 19, 20)]
print('KEVIN statics 5-8p ET (UTC 22-01) last30: n=', len(eve), 'median=', repr(statistics.median(eve)))
print('KEVIN statics other-hours last30: n=', len(other), 'median=', repr(statistics.median(other)))

# Kevin reels by window last30 too
krecv = [to_i(r['views']) for r in ksub if r.get('is_reel') == 'True' and hour_et(r) in (17, 18, 19, 20)]
print('KEVIN reels 5-8p ET last30: n=', len(krecv), 'values=', krecv)

# Drey: does noon vs 5p matter? ts pattern shows 00:02/17:03 UTC = 7:02p/12:03p ET
dsub = feed_only([r for r in rows if r['account'] == 'drey_ig' and r['date'] >= '2026-11-01'])
noon = [to_i(r['views']) for r in dsub if hour_et(r) in (11, 12, 13)]
eve5 = [to_i(r['views']) for r in dsub if hour_et(r) in (17, 18, 19, 20)]
print('DREY 11a-1p ET last30: n=', len(noon), 'median=', repr(statistics.median(noon)))
print('DREY 5-8p ET last30: n=', len(eve5), 'median=', repr(statistics.median(eve5)))

# Kevin days since last post at 7a ET Nov 30
last_k = max(r['ts'] for r in feed_only([r for r in rows if r['account'] == 'kevin_ig']))
print('KEVIN last post ET:', (datetime.fromisoformat(last_k) - timedelta(hours=5)).strftime('%Y-%m-%d %H:%M'))
