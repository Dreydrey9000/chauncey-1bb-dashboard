# 12-27 PM: insert two prediction rows before '## Graded' (script insert, not patch)
from pathlib import Path
p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()

row_drey = ("| 2026-12-27 PM | Drey | Monday 11a = confession series day 3 — \u201cwhat I actually did about it\u201d: the answer to the 12-26 confession, one real detail [verified detail], same phone footage, same register, question at the end not a takeaway. Series proof so far: 12-26 confession 840v/2c (#1 of 19 Dec reels) and the 12-27 11:05a question reel 524v/1c/7 likes at 7.1h (#2 of 19) = the top two December reels shipped in the last 2 days, both personal, while teaching reels sit 118\u2013260v/0c (3 of 19 Dec reels drew comments; two of those in the last 48h). Zero-filming fallback: the Bedros peer-repost take (his repost: 7,646v/7c at 22.5h = highest comment rate in his window 0.092% vs 0.060% max on 200k+ originals) — peer operator-pain clip + one overlay line + Drey\u2019s question | series day 3: \u2265524v OR \u22652 comments @48h to confirm the series / repost fallback: >121 AND \u22651 comment | medium | \u2014 |\n")

row_kevin = ("| 2026-12-27 PM | Kevin | Monday 10a\u201312p, last comfortable filming window of 2026: the year-in-review ROOMS reel — \u201cthe theme of my year was great people\u201d (his own 12-26 caption) + 3\u20134 real 2026 room moments [verified clips] + one line on the room he\u2019s building next year + quiet \u201ccomment room\u201d CTA, 30\u201360s, calm-coach register, phone footage fine (Gerard\u2019s Christmas family-dance skeleton plateaued at 157,048v/115c = 1.52x his median 103,207, #2 of 12 views and comments; Kevin\u2019s own 12-26 Christmas people static 3,054v/1c/69l = 1.62x his statics median 1,891 n=21, #7 of 21, tracking PASS). Destination play: year-end reflection is the natural door into 1BB. If filming off: people-in-frame static (Dec leaders Out west 8,043v/5c, Family 5,271v/1c). Verdicts on 12-26 Tesla reel (644v/1c = 1.30x, mark met) and Christmas static (3,054v = 1.62x, mark met) formal at the morning refresh | reel: >495 @48h AND \u22651 comment (4 of 16 Dec reels drew any) / static fallback: >1,891 @48h | medium | \u2014 |\n")

marker = '## Graded'
assert marker in src, 'Graded marker missing'
assert src.count('| 2026-12-27 PM |') == 0, 'rows already inserted'
pre, post = src.split(marker, 1)
stripped = pre.rstrip('\n')
new = stripped + '\n\n' + row_drey + row_kevin + '\n' + marker + post
p.write_text(new)
count = new.count('\n| 2026')
print('inserted; rows now:', count)
assert count == 95, 'row count off (expected 95)'
print('OK')
