#!/usr/bin/env python3
"""Verify 2026-12-18 morning brief artifacts: chart PNGs (2 copies), data md files, site build."""
import os, glob

ok = True
briefs = '/Users/andrethomas/.hermes/workspaces/chauncey/briefs/morning_2026-12-18.png'
assets = '/Users/andrethomas/.hermes/workspaces/chauncey/site/assets/morning_2026-12-18.png'
drey = '/Users/andrethomas/.hermes/workspaces/chauncey/site/data/drey/2026-12-18.md'
kevin = '/Users/andrethomas/.hermes/workspaces/chauncey/site/data/kevin/2026-12-18.md'
index = '/Users/andrethomas/.hermes/workspaces/chauncey/site/index.html'

for p, desc in [(briefs, 'briefs chart'), (assets, 'site chart'), (drey, 'drey md'), (kevin, 'kevin md'), (index, 'site index')]:
    exists = os.path.exists(p)
    size = os.path.getsize(p) if exists else 0
    print(f"{desc}: {'OK' if exists and size > 0 else 'MISSING'} ({size} bytes) — {p}")
    ok = ok and exists and size > 0

# site index should reference the new date + chart
src = open(index).read()
for needle in ['December 18, 2026', '2026-12-18', 'morning_2026-12-18.png']:
    hit = needle in src
    print(f"index references {needle!r}: {hit}")
    ok = ok and hit

print('ALL OK' if ok else 'CHECK FAILED')
