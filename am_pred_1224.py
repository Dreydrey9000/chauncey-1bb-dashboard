# AM 2026-12-24: append two prediction rows for the 12-24 AM edition
from pathlib import Path

p = Path('PREDICTIONS.md')
src = p.read_text()
assert src.count('## Graded') == 1

rows = """| 2026-12-24 AM | Drey | Christmas Eve, 10th dark day coming (feed dark since 12-15; a 1:46a story read 58v/0c): REPURPOSE, don't film — Bedros proved the podcast-collab clip (bfmpod posted it, him as guest, zero self-filming) at 211,419v/48c at 35.7h, +66,344v overnight: if Drey has any recorded call/demo/podcast moment from this fall, cut the strongest 45-60s with the payoff sentence at frame 0, one caption line, comment gate, zero hashtags. Friday 11a stays the GPT-2 analogy filming slot — "your business in January is GPT-2, it can barely string two invoices together, you kept training it every month it gets less stupid" — one take, 45-60s, one real number on screen [verified result], operator pain in first 3s, no slogan — beats the Dec reels median 118 (n=17, 12-24 6:31a snapshot) AND draws ≥1 comment (Dec reels hold 1 comment total across 17). Static fallback (GPT-2 analogy line 1 + receipt): beats the all-history statics median 365.5 (n=6) AND ≥1 comment | >118 @48h AND ≥1 comment (reel) / >365.5 @48h AND ≥1 comment (static) | medium | — |
| 2026-12-24 AM | Kevin | Christmas Eve 10a-12p: the ROOM reel in Gerard's 12-21 collab skeleton — 11.7s clip where the CAPTION carries the frame (curated room of high-character owners, accountability, "Comment room and I'll send the details") — one real change the 10-reach-outs-a-day challenge made on his calls [one verified moment], room as right people + accountability + no pretending, calm coach register, 30-45s — beats the Dec reels median 484 (n=14, 12-24 6:31a snapshot) AND draws ≥1 comment (11-04 room reel 4,845v/53c is the lane proof). TODAY'S VERDICT: the 12-23 confession static matured 969v → 1,617v/1c at 21.9h = 1.06x the Dec statics median 1,528.5 (n=20) — the PM miss call flipped to a BEAT on maturation (final 48h mark 12-25 9:21a ET); confession is the comment register (12-19 8c, Out west 5c, now 1c). If filming is off: confession-register or people-in-frame static only — beats 1,528.5 | >484 @48h AND ≥1 comment (reel) / >1,528.5 @48h (confession/people-in-frame static) | medium | — |

"""

src = src.replace('## Graded\n', '## Graded\n', 1)
# append the rows right before '## Graded' so they sit at the end of Open
idx = src.index('## Graded')
src = src[:idx] + rows + src[idx:]
p.write_text(src)
print('appended 2 rows; total rows now:', src.count('\n| 2026') + src.count('\n| 2026'.replace('\n', '')))
