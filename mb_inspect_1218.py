#!/usr/bin/env python3
"""Inspect parsed2_2026-12-15.json structure for chart input format."""
import json

d = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/site/raw_brief/parsed2_2026-12-15.json'))
print('keys:', list(d.keys()))
print('drey keys:', list(d['drey'].keys()))
print('drey last7:', json.dumps(d['drey']['last7']))
print('drey prior7:', json.dumps(d['drey']['prior7']))
print('drey by_day sample:', json.dumps(dict(list(d['drey']['by_day'].items())[:3])))
print('kevin by_day sample:', json.dumps(dict(list(d['kevin']['by_day'].items())[:3])))
