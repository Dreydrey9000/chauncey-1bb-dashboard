# AM 2026-12-21: fix the Kevin row's median-base explanation (was inaccurate)
P = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md'
src = open(P, encoding='utf-8').read()
old = 'beats the Dec reels median 521 (n=12, yesterday was n=13 before the 12-20 6s clip settled the population)'
new = 'beats the Dec reels median 521 (n=12 in the 12-21 6:52a snapshot; yesterday’s runs quoted 497 n=13 and 535 n=11 off different overlay windows — re-anchor every ratio to the current snapshot)'
assert old in src, 'target text not found'
open(P, 'w', encoding='utf-8').write(src.replace(old, new, 1))
import re
n = len(re.findall(r'^\| 2026', open(P, encoding='utf-8').read(), re.M))
print('rows:', n, '| fixed:', new[:30] in open(P, encoding='utf-8').read())
