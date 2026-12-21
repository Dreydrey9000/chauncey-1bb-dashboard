# AM 2026-12-21: append the two prediction rows to PREDICTIONS.md (before the ## Graded section)
import io

P = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md'
src = open(P, encoding='utf-8').read()
marker = '\n## Graded'
assert marker in src, 'Graded marker not found'
rows = (
'| 2026-12-21 AM | Drey | Monday (6th straight dark day; 11a slot dark since 12-15): the PERSONAL-ANALOGY reel in Bedros’ new 11:40p skeleton (177s one-take, 213,239v/31c in ~7h = 0.42x his other-11 median 512,354 on pace to 500k+) — “your business in January is GPT-2, it can barely string two invoices together, you keep training it every month” — plain PERSONAL analogy, no tool demo, no hook-teaching, 45–60s, one take, one real number on screen, operator pain in the first 3s, zero hashtags/slogan — beats the Dec reels median 118 (n=17) AND draws ≥1 comment (Dec reels hold exactly 1 comment total; Bedros’ 12-17 confession-arc draw of 149c is the register proof). Static fallback (GPT-2 analogy as line 1 + receipt): beats the statics median 364 (n=6) AND ≥1 comment | >118 @48h AND ≥1 comment (reel) / >364 @48h AND ≥1 comment (static) | medium | — |\n'
'| 2026-12-21 AM | Kevin | Monday 10a–12p: the LOSS-THROUGH-ONE-PERSON reel in Meltzer’s Sunday 2:39p skeleton (24s, 1,976v/5c at ~16h = 0.62x his 2026 median 3,167 — mechanic proof, not scale: biggest loss of the year told through ONE person in the room, the lesson arriving in HER words) — extreme personal stake in the first 3s, calm coach register, faith/family detail, 30–45s — beats the Dec reels median 521 (n=12, yesterday was n=13 before the 12-20 6s clip settled the population) AND draws ≥1 comment (the 12-19 recap reel’s 2,148v/41l/1c = #3 Dec reel at 4.12x median proves the personal story lane; his 6s micro-clip lane is 0-for-3 on comments — 111v, 118v — while the same 6.0s vessel with a caption held 2,904v, so the caption carries the mechanic). 5–8p static mirror (people-in-frame): beats the Dec statics median 1,733 (n=17) | >521 @48h AND ≥1 comment (reel) / >1,733 @48h (static) | medium | — |\n'
)
if '2026-12-21 AM | Drey' in src:
    raise SystemExit('rows already present — refusing to duplicate')
open(P, 'w', encoding='utf-8').write(src.replace(marker, '\n' + rows + marker, 1))
print('appended 2 rows')

# verify: row count and no duplicate ids
import re
n = len(re.findall(r'^\| 2026', src, re.M)) + 2
after = open(P, encoding='utf-8').read()
n2 = len(re.findall(r'^\| 2026', after, re.M))
ids = re.findall(r'^\| (2026-12-\d+ [AP]M \| \w+)', after, re.M)
from collections import Counter
dupes = [k for k, v in Counter(ids).items() if v > 1]
print('open+graded rows now:', n2, '| duplicates:', dupes or 'none')
