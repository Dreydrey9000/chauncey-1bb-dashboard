#!/usr/bin/env python3
"""Inspect full field set of candidate reel items from this run's pull."""
import json

PULL = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/lookalikes_2026-11-30-am.json"
pull = json.load(open(PULL, encoding='utf-8'))

targets = {
    'rowancheung': ['Df5ejpsugWO', 'DgGPgbAxxU3', 'DgQD3Yxxlz9'],
    'gerardadams': ['DgQMZLuB5Nh', 'DgISjnjB8zk'],
    'bedroskeuilian': ['DgGwHT0xwXY', 'Dfz90dQs2sF', 'DgVHRJtsE91'],
}
for user, codes in targets.items():
    for it in pull['data'][user]['items']:
        if not isinstance(it, dict):
            continue
        s = json.dumps(it)
        if any(c in s for c in codes):
            print('=' * 10, user, '=' * 10)
            print(json.dumps(it, indent=1, default=str)[:1800])
            print()
