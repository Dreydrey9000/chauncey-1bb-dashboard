#!/usr/bin/env python3
"""AM 2026-12-15: pull transcript for Liam's top-comment reel DeM2nCtmhr2 (empty caption in
the reels pull) so the brief describes its mechanic from tool output, not guesswork."""
import json, sys, importlib.util

spec = importlib.util.spec_from_file_location(
    'tp', '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/tokscript_pull.py')
tp = importlib.util.module_from_spec(spec)
sys.argv = ['tokscript_pull.py', 'liamottley']
spec.loader.exec_module(tp)
rpc = tp.rpc

res = rpc('tools/call', {'name': 'get_instagram_transcript',
                         'arguments': {'video_url': 'https://www.instagram.com/reel/DeM2nCtmhr2/',
                                       'format': 'json'}})
print(json.dumps(res, default=str)[:3000])
