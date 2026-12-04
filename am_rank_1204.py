#!/usr/bin/env python3
"""Rank check: where does Kevin's 7,145 static sit among ALL his feed posts?"""
import csv

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
feed = [r for r in rows if '/stories/' not in (r['url'] or '') and r['account'] == 'kevin_ig']

def iv(r):
    try: return int(float(r['views'] or 0))
    except: return 0

top = sorted(feed, key=iv, reverse=True)[:6]
for i, r in enumerate(top, 1):
    print(i, iv(r), r['date'], r['theme'], 'reel' if r['is_reel'] == 'True' else 'static')

statics = sorted([r for r in feed if r['is_reel'] != 'True'], key=iv, reverse=True)[:3]
print('top statics:')
for i, r in enumerate(statics, 1):
    print(i, iv(r), r['date'], r['theme'])

# Drey: rank of the 11-12 noon reel among drey feed posts since 11-01
drey = [r for r in rows if '/stories/' not in (r['url'] or '') and r['account'] == 'drey_ig']
d11 = sorted([r for r in drey if r['date'] >= '2026-11-01'], key=iv, reverse=True)
for i, r in enumerate(d11[:4], 1):
    print('drey since-11-01 rank', i, iv(r), r['date'], r['theme'])
