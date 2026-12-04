#!/usr/bin/env python3
"""AM 2026-12-04 supplement: Drey comment evidence + noon-auto winners' content + Kevin reference reels."""
import csv, statistics as st
from datetime import datetime, timezone, timedelta

ET = timezone(timedelta(hours=-5))
rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
feed = [r for r in rows if '/stories/' not in (r['url'] or '')]

def iv(r):
    try: return int(float(r['views'] or 0))
    except: return 0

def ic(r):
    try: return int(float(r['comments'] or 0))
    except: return 0

def ets(r):
    return datetime.fromisoformat(r['ts']).astimezone(ET)

drey = [r for r in feed if r['account'] == 'drey_ig']
print('=== DREY: reels with any comments, all-time ===')
for r in sorted([r for r in drey if ic(r) > 0], key=ic, reverse=True)[:10]:
    print('  %s v=%5d c=%d theme=%s | %s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), ic(r), r['theme'], (r['content'] or '')[:90].replace('\n', ' ')))

print('\n=== DREY: top noon autos content ===')
for r in sorted([r for r in drey if r['date'] >= '2026-11-01' and 11 <= ets(r).hour <= 12], key=iv, reverse=True)[:4]:
    print('  %s v=%5d c=%d | %s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), ic(r), (r['content'] or '')[:150].replace('\n', ' ')))

print('\n=== DREY: last 5 reels (theme + close) ===')
for r in sorted(drey, key=lambda x: x['ts'])[-5:]:
    print('  %s v=%5d c=%d %s | %s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), ic(r), r['theme'], (r['content'] or '')[-80:].replace('\n', ' ')))

kevin = [r for r in feed if r['account'] == 'kevin_ig']
print('\n=== KEVIN: reference reels content ===')
for needle in ['DdMUHkUx2_z']:
    for r in kevin:
        if needle in r['url']:
            print('  11-24 10:50a room v=%d c=%d | %s' % (iv(r), ic(r), (r['content'] or '')[:200].replace('\n', ' ')))
k1112 = [r for r in kevin if r['date'] == '2026-11-12']
for r in k1112:
    print('  11-12 %s v=%d c=%d %s | %s' % (ets(r).strftime('%H:%M'), iv(r), ic(r), r['theme'], (r['content'] or '')[:120].replace('\n', ' ')))

print('\n=== KEVIN: 12-03 10:58a reel (yesterday morning, wrong vehicle?) ===')
for r in kevin:
    if r['date'] == '2026-12-03' and r['is_reel'] == 'True':
        print('  %s v=%d c=%d %s | %s' % (ets(r).strftime('%H:%M'), iv(r), ic(r), r['theme'], (r['content'] or '')[:200].replace('\n', ' ')))

print('\n=== KEVIN: top comment reels (what draws his comments) ===')
for r in sorted([r for r in kevin if ic(r) > 0], key=ic, reverse=True)[:8]:
    print('  %s v=%5d c=%d %s | %s' % (ets(r).strftime('%m-%d %H:%M'), iv(r), ic(r), r['theme'], (r['content'] or '')[:90].replace('\n', ' ')))
