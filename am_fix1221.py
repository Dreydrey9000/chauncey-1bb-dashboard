# AM 2026-12-21: correct the Kevin prediction row in PREDICTIONS.md (caption claim was wrong)
P = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md'
src = open(P, encoding='utf-8').read()

old = 'his 6s micro-clip lane is 0-for-3 on comments — 111v, 118v — while the same 6.0s vessel with a caption held 2,904v, so the caption carries the mechanic'
new = 'his 6s micro-clip lane is 0-for-2 on comments and views (12-17 empty-caption 111v, 12-20 full-263-char-caption 118v — the empty-caption theory died yesterday) while the 12-10 6s identity clip hit 2,904v mid-series, so the 6s vessel itself has cooled: retire it this week'
assert old in src, 'old text not found'
src = src.replace(old, new, 1)
open(P, 'w', encoding='utf-8').write(src)

import re
n = len(re.findall(r'^\| 2026', src, re.M))
print('rows now:', n, '| caption claim fixed:', new[:40] in src)
