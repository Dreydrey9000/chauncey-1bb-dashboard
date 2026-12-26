# 12-26 AM: insert two prediction rows before '## Graded' (script insert, not patch — table corruption pitfall)
from pathlib import Path
p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()

row_drey = ("| 2026-12-26 AM | Drey | Saturday, feed entering day 11 dark (since 12-15 11:01a ET; the reel ask has gone unanswered through 9 straight briefs — non-shipment is the pattern, so the ask changes shape): 11a = film the YEAR-END ORIGIN reel in Liam's goodbye skeleton (36,032v/117c = 2.52x his 12-reel median 14,286, his #3 comment reel of the last 12; 6.9-minute origin montage with real archive clips and an honest fall) — \"the question that started the build\" (how do I get this business out of my head and into a system?) → 3–4 real archive moments [verified clips] → the version that broke → what it runs at now, one real number on screen [verified result], builder register, 60–90s not 6.9 minutes; if the camera isn't open by noon, ship the GPT-2 analogy as a STATIC (analogy line + one receipt number) — statics median 366 (n=5, all five landed 310–516) = 3.1x the Dec reels median 118 (n=17) — beat >366 AND ≥1 comment | reel: >118 @48h AND ≥1 comment / static: >366 AND ≥1 comment | medium | — |\n")

row_kevin = ("| 2026-12-26 AM | Kevin | Saturday 10a–12p: the ROOM-WEALTH reel, 4th straight brief (Meltzer's luck skeleton matured overnight into his #1 2026 reel: 121,074v/13c = 31.09x his 12-reel median 3,894, +83,422v overnight; 25.6s one-take, shipped 9:01a Christmas morning plus a 6:01p follow-up — 10 reels in 5 days): \"Luck looks random from the outside. It isn't. Attention + intention + the right five people in the room = the outcomes you keep calling coincidences\" [one verified story from his own room], calm coach register, 25–35s, quiet CTA \"Comment room and I'll send the details\" — beat the Dec reels median 431 (n=15) AND ≥1 comment (only 3 of 15 Dec reels drew any; 15 comments total). VERDICTS FINAL TODAY: the 12-24 masc/fem reel read 127v/0c at 44h = 0.29x the 431 median — MISS confirmed (formal mark 11:01a; the needed 3.4x climb brought +1 view in 24h). The 12-23 confession static read 2,305v/1c at 70h = 1.37x the Dec statics median 1,686 (n=20) — BEAT final. If filming is off: confession or people-in-frame static (Dec leaders Out west 8,000v/5c, Family 5,210v/1c) — beat >1,686 | reel: >431 @48h AND ≥1 comment / static: >1,686 @48h | medium | — |\n")

marker = '## Graded'
assert marker in src, 'Graded marker missing'
assert src.count('| 2026-12-26 AM |') == 0, 'rows already inserted'
pre, post = src.split(marker, 1)
stripped = pre.rstrip('\n')
new = stripped + '\n\n' + row_drey + row_kevin + '\n' + marker + post
p.write_text(new)
print('inserted; rows now:', new.count('\n| 2026'), 'total header rows')
