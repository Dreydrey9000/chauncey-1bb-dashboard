#!/usr/bin/env python3
"""Verify live inspire.js deploy on Cloudflare Pages (browser UA). Markers: 2026-12-17 PM edition."""
import urllib.request, hashlib, os

url = 'https://1bb-dashboard.pages.dev/inspire.js'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'})
with urllib.request.urlopen(req, timeout=30) as r:
    body = r.read().decode('utf-8', 'replace')
print('HTTP', r.status, '| bytes:', len(body))
print('edition live:', '2026-12-17 (PM)' in body)
print('drey reel live (bedros 12-17 karmic-debt reel):', 'DhD-1J3yFVH' in body)
print('kevin reel live (gerard 12-17 send-this-to-a-brother reel):', 'DhDp5dtBG0-' in body)
print('provider-gap views string live:', "views: 'unavailable (provider gap)'" in body)
print('window.INSPIRE shape ok:', body.lstrip().startswith('// Daily inspiration brief'))
local = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site', 'inspire.js'), 'rb').read()
print('sha256 parity:', hashlib.sha256(local).hexdigest() == hashlib.sha256(body.encode()).hexdigest())
