# 12-27 AM: insert two prediction rows before '## Graded' (script insert, not patch — table corruption pitfall)
from pathlib import Path
p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()

row_drey = ("| 2026-12-27 AM | Drey | Sunday, the morning after the dark streak broke: the 12-26 11:07a ET confession reel (\"every time i say yes to everybody else i say no to her\") read 751v/2c/12 likes at 20.1h = 6.28x the Dec reels median 119.5 (n=18), #1 of 18 December reels — and it extends the register proof: 5 of his 7 ever-commented reels are confession/personal (Häagen-Dazs 1,999v/6c, 300 pounds 1,619v/9c, room-question 1,725v/3c) while teaching reels sit at 118–260v/0c. Today: (a) ZERO-FILMING repost-take — peer operator-pain clip + one overlay line + a question (Bedros shipped exactly this at 7:39p ET last night: a Jeff Dudan \"your top performer will leave you\" repost, 4,920v/7c at 11.6h, young), or (b) Monday 11a confession part 2 — \"what I actually did about it\", one real detail [verified detail]. Note: the 12-26 PM brief never delivered; this row covers the gap | repost-take: >119.5 @48h AND ≥1 comment / part 2: ≥751v OR ≥2 comments to confirm the series | medium | — |\n")

row_kevin = ("| 2026-12-27 AM | Kevin | Year-in-review ROOMS reel before year-end (Gerard's Christmas family-dance skeleton matured overnight to 156,850v/115c = 1.52x his 12-reel median 103,169.5, #2 of 12 by views AND comments — family+faith+gratitude out-drew all his polished teaching reels): \"the theme of my year was great people\" (his own 12-26 caption) + 3–4 real 2026 room moments [verified clips] + one line on the room he is building next year + quiet \"comment room\" CTA, 30–60s, calm-coach register, phone footage fine. Lane proof: people-in-frame statics Out west 8,043v/5c, Family 5,271v/1c, 12-26 Christmas 2,624v/1c/63 likes = 1.39x the Dec statics median 1,891 (n=21); the 11-04 room reel (4,846v/53c) remains his comment king. Yesterday's marks already met and tracking PASS at ~17–20h: Tesla teaching reel 566v/1c (>431 AND 1 comment), Christmas people static 2,624v (>1,686). The 12-26 PM brief never delivered; this row covers the gap | reel: >493 @48h AND ≥1 comment (only 4 of 16 Dec reels drew any) / static fallback: >1,891 @48h | medium | — |\n")

marker = '## Graded'
assert marker in src, 'Graded marker missing'
assert src.count('| 2026-12-27 AM |') == 0, 'rows already inserted'
pre, post = src.split(marker, 1)
stripped = pre.rstrip('\n')
new = stripped + '\n\n' + row_drey + row_kevin + '\n' + marker + post
p.write_text(new)
print('inserted; rows now:', new.count('\n| 2026'), 'total header rows')
assert new.count('\n| 2026') == 93, 'row count off (expected 93)'
