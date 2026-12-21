# Append the two PM prediction rows to PREDICTIONS.md (before ## Graded), with duplication guard
P = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md'
src = open(P, encoding='utf-8').read()
marker = '\n## Graded'
assert marker in src, 'Graded marker not found'
rows = (
'| 2026-12-21 PM | Drey | Tuesday before noon: the PERSONAL-ANALOGY reel in Bedros’ 12-20 11:42p skeleton (matured to 476,324v/39c at ~23h = 1.30x his other-11 median 366,281) — “your business in January is GPT-2, it can barely string two invoices together, you keep training it every month” — plain PERSONAL analogy, no tool demo, no hook-teaching, 45–60s, one take, one real number on screen, operator pain in the first 3s, zero hashtags/slogan — beats the Dec reels median 118 (n=17, 12-21 snapshot) AND draws ≥1 comment (Dec reels hold exactly 1 comment total). Static fallback (GPT-2 analogy as line 1 + receipt number): beats the all-history statics median 364 (n=6) AND ≥1 comment | >118 @48h AND ≥1 comment (reel) / >364 @48h AND ≥1 comment (static) | medium | — |\n'
'| 2026-12-21 PM | Kevin | Tuesday 10a–12p: the ROOM reel in Gerard’s new 11:40a skeleton (103,782v/49c at ~6.4h = 1.02x his other-11 median 102,083 — on median pace in an afternoon): one real change the 10-reach-outs-a-day challenge made on his calls [one verified moment], the room framed as right people + accountability + no pretending, then a comment-word CTA (“Comment room and I’ll send you the details”), calm coach register, faith/family detail, 30–45s — beats the Dec reels median 507 (n=13, 12-21 snapshot with the 12-20 reel backfilled) AND draws ≥1 comment (his 11-04 room reel 4,812v/53c is the lane proof). EVENING STATIC RULE: people-in-frame only (last two text statics 635v and 582v/8l/0c = 0.34x the Dec statics median 1,733 n=17 are his two worst Dec statics back-to-back; people-in-frame leads Dec: family 4,826v, discipline 3,885v/6c) — beats 1,733 | >507 @48h AND ≥1 comment (reel) / >1,733 @48h (people-in-frame static) | medium | — |\n'
)
if '2026-12-21 PM | Drey' in src:
    raise SystemExit('rows already present — refusing to duplicate')
open(P, 'w', encoding='utf-8').write(src.replace(marker, '\n' + rows + marker, 1))
print('appended 2 rows')

import re
after = open(P, encoding='utf-8').read()
n2 = len(re.findall(r'^\| 2026', after, re.M))
ids = re.findall(r'^\| (2026-12-\d+ [AP]M \| \w+)', after, re.M)
from collections import Counter
dupes = [k for k, v in Counter(ids).items() if v > 1]
print('open+graded rows now:', n2, '| duplicates:', dupes or 'none')
