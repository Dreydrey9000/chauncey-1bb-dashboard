#!/usr/bin/env python3
"""AM 2026-12-14: LIVE lookalike deltas vs yesterday 6p pull (pm_look_20261213.json uses
{username, reels} rows keyed by 'date'), staleness, Meltzer gate table, Rowan non-swing
median, Gerard anchor, Bedros window. Derived here, no mental math."""
import json, statistics

y = json.load(open('pm_look_20261213.json'))

def dget(r):
    return str(r.get('date') or r.get('timestamp') or '')

def rows12(handle):
    return [r for r in y[handle]['reels'] if dget(r)[:10] >= '2026-12-08']

print('===== STALENESS (newest post per handle in YESTERDAY pull) =====')
for h in ['rowancheung', 'liamottley', 'bedroskeuilian', 'davidmeltzer', 'gerardadams']:
    ts = sorted((dget(r) for r in y[h]['reels']), reverse=True)
    print(f"  {h} newest: {ts[0][:16] if ts and ts[0] else 'NONE'} (n={len(y[h]['reels'])})")

print()
print('===== YESTERDAY EVENING VALUES (12-08+) — for delta math vs this morning =====')
for h in ['rowancheung', 'bedroskeuilian', 'davidmeltzer', 'gerardadams']:
    for r in rows12(h):
        u = r.get('url') or ''
        print(f"  {h} {dget(r)[:16]} {r.get('views')}v {r.get('comments')}c {u}")

print()
print('===== MELTZER GATE TABLE (12-08 onward, yesterday values) =====')
for r in rows12('davidmeltzer'):
    u = r.get('url') or ''
    v, c = r.get('views'), r.get('comments')
    rate = (c / v * 100) if v and c is not None else None
    print(f"  {dget(r)[:16]} {v}v {c}c rate={rate and round(rate, 2)}% {u}")

print()
print('===== ROWAN Dec posts, non-swing median (yesterday values) =====')
vals = []
for r in y['rowancheung']['reels']:
    if dget(r)[:7] != '2026-12':
        continue
    u = r.get('url') or ''
    v = r.get('views')
    tag = ' [SWING-excluded]' if 'DgsvWI1B0Ag' in u else ''
    if not tag:
        vals.append(v)
    print(f"  {dget(r)[:10]} {v}v {u}{tag}")
print('  non-swing Dec median:', repr(statistics.median(vals)), 'n=', len(vals))

print()
print('===== BEDROS window (12-08+, yesterday values) =====')
for r in rows12('bedroskeuilian'):
    u = r.get('url') or ''
    print(f"  {dget(r)[:16]} {r.get('views')}v {r.get('comments')}c {u}")

print()
print('===== GERARD young + anchor (yesterday values) =====')
for r in rows12('gerardadams'):
    u = r.get('url') or ''
    print(f"  {dget(r)[:16]} {r.get('views')}v {r.get('comments')}c {u}")

print()
print('===== LIAM window (yesterday values) =====')
for r in y['liamottley']['reels'][:6]:
    print(f"  {dget(r)[:16]} {r.get('views')}v {r.get('comments')}c {r.get('url') or ''}")
