#!/usr/bin/env python3
"""AM 1206: count open predictions; check yesterday's PM pull for the AZ static."""
import json, re

# count open rows in PREDICTIONS.md
src = open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md').read()
open_sec = src.split('## Open')[1].split('## Graded')[0]
rows = [l for l in open_sec.strip().splitlines() if l.strip().startswith('|') and 'logged' not in l and not set(l.strip()) <= set('|- ')]
open_rows = [l for l in rows if ' — ' in l.split('|')[-2] or l.split('|')[-2].strip() in ('—', '')]
graded_open = [l for l in rows if l.split('|')[-2].strip() not in ('—', '')]
print('total rows in Open table:', len(rows))
print('still open (graded col empty):', len(rows) - len(graded_open))
print('graded within open table:', len(graded_open))

# yesterday's PM delta: did it contain the AZ static DglDs0bmFog?
d = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/pm_delta_2026-12-05.json'))
hits = []
for acct, posts in d['fresh'].items():
    if isinstance(posts, list):
        for p in posts:
            if p.get('url') and 'DglDs0bmFog' in p['url']:
                hits.append((acct, p))
print('AZ static in yesterday 6:02p pull:', hits if hits else 'NOT PRESENT')
