# 12-25 AM: insert two prediction rows before '## Graded' (script insert, not patch — table corruption pitfall)
from pathlib import Path
p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()

row_drey = ("| 2026-12-25 AM | Drey | Christmas Day Friday — TODAY is the 11a filming slot (8th straight brief asking; feed on its 11th straight dark day since 12-15 11:01a ET; the 12-24 stories read 103v/0c and 79v/2c): the GPT-2 ANALOGY reel ships — “your business in January is GPT-2, it can barely string two invoices together, you kept training it every month and it gets less stupid” — one take, 45–60s, operator pain in the first 3s, one real number on screen [verified result], zero hashtags/slogan; Bedros’ Christmas Eve competitor-contrast reel (312,478v/61c at ~16h, +127,624v/+27c overnight from 184,854v/34c, #9 of his 12 most recent by views, 0.84x his 12-reel median 371,552.5) is the frame proof — beats the Dec reels median 118 (n=17, 12-25 6:31a snapshot, 1 comment total across 17) AND draws ≥1 comment. Static fallback (GPT-2 analogy line 1 + one receipt number): beats the statics median 364 (n=5, 12-25 snapshot) AND ≥1 comment | >118 @48h AND ≥1 comment (reel) / >364 @48h AND ≥1 comment (static) | medium | — |\n")

row_kevin = ("| 2026-12-25 AM | Kevin | Christmas Day 10a–12p: the ROOM-WEALTH reel (standing since 12-24 PM — Meltzer’s social-wealth skeleton at Kevin’s scale): “Everybody talks about health wealth and financial wealth. Nobody talks about ROOM wealth — five people who hold your standards when you’re sliding” [one verified moment from his own room], calm coach register, faith/family detail, 30–45s, quiet CTA “Comment room and I’ll send the details”; Gerard’s 12-21 room reel matured overnight to 132,130v/71c = 1.28x his 12-reel median (102,985, #3 of 12 by views) is the lane proof — beats the Dec reels median 425 (n=15, fresh overlay) AND draws ≥1 comment (the 11-04 room reel 4,845v/53c is the standing proof). VERDICT LOGGED: the 12-24 masculine/feminine reel read 126v/0c at ~20h (CSV 6:31a and 7:10a Zernio overlay agree — distribution stall, not lag) = 0.30x the 425 median; needs a 3.4x climb by 11:01a ET tomorrow — MISS, final mark 12-26 11:01a. The 12-23 confession static read 2,082v/1c at ~46h = 1.25x the Dec statics median 1,661.5 (n=20) — BEAT locked barring a crash (final 48h mark 9:21a ET today). If filming is off: confession-register static only — beats 1,661.5 | >425 @48h AND ≥1 comment (reel) / >1,661.5 @48h (confession static); 12-24 reel MISS final mark 12-26 11:01a | medium | — |\n")

marker = '## Graded'
assert marker in src, 'Graded marker missing'
assert src.count('| 2026-12-25 AM |') == 0, 'rows already inserted'
pre, post = src.split(marker, 1)
# trim trailing blank lines of pre, then add rows + blank separation
stripped = pre.rstrip('\n')
new = stripped + '\n\n' + row_drey + row_kevin + '\n' + marker + post
p.write_text(new)
print('inserted; rows now:', new.count('\n| 2026'), '+ header rows')
