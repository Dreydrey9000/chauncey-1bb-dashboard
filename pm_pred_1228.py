# PM 2026-12-28 — append open predictions (one-shot writer, run once). Verify counts after.
from pathlib import Path

p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()
assert '2026-12-28 PM' not in src, 'rows already appended — DO NOT re-run'

A, Q, Q2, EN, ARR, MULT, DASH, GE = '\u2019', '\u201c', '\u201d', '\u2013', '\u2192', '\u00d7', '\u2014', '\u2265'

rows = f'''
| 2026-12-28 PM | Drey | Evening delta: today{A}s 11a cooking-confession reel read 441v/2c/8l at ~7h = #3 of 20 Dec reels (median 121, n=19) {DASH} the AM mark {Q}{GE}2 comments OR {GE}1,633v{Q2} is MET on the comment leg (3 comment-marked days in a row: 12-26, 12-27, 12-28, all personal, 4 Dec reels with comments total). The 12-27 question reel matured 1,633 {ARR} 1,697v/2c/12l (#1). The AM day-3 {Q}answer{Q2} reel did NOT ship {DASH} the confession shipped instead. Tomorrow 11a day 4: confession + the answer in ONE reel {DASH} {Q}I{A}d rather work more than cook, so here{A}s what I actually did about it{Q2} {DASH} the system built instead [verified detail], one plain analogy, question at the end. Mechanism proof: Bedros{A} fresh on-camera law reel 135,125v/48c at 42min (same chair, same register, zero production) | day 4: {GE}2 comments AND >121 views @48h (both legs) | medium | — |
| 2026-12-28 PM | Kevin | Evening delta: today{A}s 9a AI-systems static ({Q}owners who block time to approve content{Q2}) read 834v/0c/7l at 9.2h = 0.43{MULT} the Dec statics median 1,920 (n=21), #22 of 22 {DASH} MISS. The 12-26 pair verdicts now FORMAL at 51.8{EN}54.7h and both PASS: Tesla reel 717v/1c = 1.29{MULT} Dec reels median 557 (n=15); Christmas people static 3,390v/1c/80l = 1.77{MULT} median 1,920, #6 of 21. Explainer statics vs people statics last 9 days: 1,069/834 vs 2,609/3,390. The AM year-in-review ROOMS reel did NOT ship {DASH} it rolls to tomorrow 10a{EN}12p, the LAST 2026 filming window: {Q}the theme of my year was great people{Q2} + 3{EN}4 real room moments [verified clips] + next-year room line + {Q}comment room{Q2} CTA (Gerard{A}s 12-25 year-review holds 157,316v/115c) | reel: >496 @48h AND {GE}1 comment / static fallback: >1,920 @48h | medium | — |
'''

marker = '\n\n## Graded'
assert marker in src
src = src.replace(marker, rows + marker, 1)
p.write_text(src)
print('appended; total rows:', src.count('| 2026'))
print('PM rows:', src.count('| 2026-12-28 PM |'))
