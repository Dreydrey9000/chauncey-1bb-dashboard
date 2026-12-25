# 12-25 PM: insert one prediction row before '## Graded' (script insert, not patch — table corruption pitfall)
from pathlib import Path
p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()

row_kevin = ("| 2026-12-25 PM | Kevin | Saturday 10a–12p: the ROOM-WEALTH reel (standing since 12-24 PM — Meltzer's social-wealth skeleton at Kevin's scale): “Everybody talks about health wealth and financial wealth. Nobody talks about ROOM wealth — five people who hold your standards when you're sliding,” [one verified moment from his own room], calm coach register, faith/family detail, 30–45s, quiet CTA “Comment room and I'll send the details.” Christmas-everywhere lane proof: Bedros shipped a Christmas Day 1:26p ET boundaries/ROI-of-people reel (119,040v/48c at ~4.7h = #10 of his 12 most recent by views) and Meltzer shipped 9:01a ET (37,652v/7c at ~9.1h = 10.37x his 12-reel median 3,629.5); Kevin's own 12-19 Christmas-readiness identity reel drew 2,317v/1c at 30–45s — beats the Dec reels median 425 (n=15, fresh overlay tonight) AND draws ≥1 comment (11-04 room reel 4,845v/53c is the standing proof). If filming is off: people-in-frame or confession static only — beats the Dec statics median 1,661.5 (n=20). VERDICTS: the 12-24 masculine/feminine reel read 127v/0c at ~31h — MISS trajectory, final mark 12-26 11:01a ET; the 12-23 confession static read 2,168v/1c at ~57h = 1.30x the Dec statics median 1,661.5 (n=20) — BEAT confirmed | >425 @48h AND ≥1 comment (reel) / >1,661.5 @48h (people-in-frame/confession static); 12-24 reel final 12-26 11:01a; confession static BEAT confirmed | medium | — |\n")

marker = '## Graded'
assert marker in src, 'Graded marker missing'
assert src.count('| 2026-12-25 PM |') == 0, 'rows already inserted'
pre, post = src.split(marker, 1)
stripped = pre.rstrip('\n')
new = stripped + '\n\n' + row_kevin + '\n' + marker + post
p.write_text(new)
print('inserted; total row count now:', new.count('\n| 2026'))
