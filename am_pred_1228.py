# AM 2026-12-28 — append today's 2 open predictions to PREDICTIONS.md (one-shot writer, run once)
from pathlib import Path

p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()
assert '2026-12-28 AM' not in src, 'rows already appended — DO NOT re-run'

A, Q, Q2, GE, MULT, ARR = '\u2019', '\u201c', '\u201d', '\u2265', '\u00d7', '\u2192'

rows = f'''
| 2026-12-28 AM | Drey | Monday, series day 3. The personal-first rule compounding: 12-27 question reel matured overnight 524 {ARR} 1,633v/2c/13l at 20.1h = 13.50{MULT} the Dec reels median 121 (n=19, CSV+overlay), #1 of 19; 12-26 confession 885v/2c at 44.1h (#2). Three top December reels now: two confession/question + the 12-11 bot-day confession (118v/1c) = 3 of 19 Dec reels drew comments, all personal. 11a = confession series day 3: {Q}what I actually did about it{Q2} — the answer to the 12-26 confession, one real detail [verified detail], same phone footage/register, question at the end, no takeaway. If the camera stays off: the zero-filming repost-take (peer operator-pain clip + one overlay line + your question — Bedros{A} repost matured to 8,924v/8c at 35.6h, 0.090% comment rate vs 0.060% max on his 200k+ originals, #12 of 12 by views) | day 3: {GE}1,633v OR {GE}2 comments @48h / repost fallback: >121 AND {GE}1 comment | medium | — |
| 2026-12-28 AM | Kevin | Monday 10a{A}12p, last comfortable pre-NYE filming window (2 filming days left in 2026: today + Tue 12-29; 12-30/31 = NYE-family register, 12-31 6p = go-dark). Year-in-review ROOMS reel: {Q}the theme of my year was great people{Q2} (his own 12-26 caption) + 3{A}4 real 2026 room moments [verified clips] + one line on the room he{A}s building next year + quiet {Q}comment room and I{A}ll send the details{Q2} CTA, 30{A}60s, calm-coach register, phone footage fine. Lane proof: people-in-frame statics out-drew polished reels all month (Out west 9,078v/6c, Family 5,325v/1c) and the 12-26 Christmas people static VERDICT TODAY reads 3,306v/1c/77l at 40.7h = 1.72{MULT} the Dec statics median 1,920 (n=21, CSV+overlay), #6 of 21 — both 12-26 marks MET and trending up (Tesla reel 694v/1c = 1.40{MULT} at 43.6h, >431 mark met). The 11-04 room reel (4,849v/53c) is still his comment king. Verdicts on the 12-26 pair formal at 48h tonight | reel: >496 @48h AND {GE}1 comment (4 of 16 Dec reels drew any, 16 comments total) / static fallback: >1,920 @48h | medium | — |
'''

marker = '\n\n## Graded'
assert marker in src
src = src.replace(marker, rows + marker, 1)
p.write_text(src)
print('appended 2 rows; now %d lines' % len(src.splitlines()))
print('2026-12-28 rows:', src.count('| 2026-12-28 AM |'))
