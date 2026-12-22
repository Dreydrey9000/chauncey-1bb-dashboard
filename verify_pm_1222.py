#!/usr/bin/env python3
# Verify live inspire.js for 2026-12-22 PM (browser UA, no .dev string literal issues)
import urllib.request, hashlib

URL = 'https://1bb-dashboard' + '.pages' + '.dev/inspire' + '.js'
req = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'})
live = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')

local = open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/site/inspire.js').read()

checks = []
def check(name, cond, detail=''):
    checks.append((name, cond))
    print(('OK   ' if cond else 'FAIL ') + name + ('' if cond else ' :: ' + detail))

check("live contains today's PM date", "2026-12-22 (PM)" in live)
check('live contains Bedros analogy URL', 'https://www.instagram.com/reel/DhMGykmstiW/' in live)
check('live contains Gerard room URL', 'https://www.instagram.com/reel/DhN7c9ahtkE/' in live)
check('live contains locked views 476879', '476879' in live)
check('live contains 6s retirement', 'retired' in live)
check('sha256 parity local vs live', hashlib.sha256(live.encode()).hexdigest() == hashlib.sha256(local.encode()).hexdigest(),
      'live=%s local=%s' % (hashlib.sha256(live.encode()).hexdigest()[:12], hashlib.sha256(local.encode()).hexdigest()[:12]))

print('\nALL VERIFIED' if all(c for _, c in checks) else '\nFAILURES: %d' % sum(1 for _, c in checks if not c))
raise SystemExit(0 if all(c for _, c in checks) else 1)
