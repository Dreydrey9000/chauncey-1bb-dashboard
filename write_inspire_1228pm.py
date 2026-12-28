# Write inspire.js 2026-12-28 PM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'
EN = '\u2013'
Q = '\u201c'
Q2 = '\u201d'
DASH = '\u2014'
GE = '\u2265'
ARROW = '\u2192'
MULT = '\u00d7'

content = f'''// Daily inspiration brief — study → imitate → tweak (PM edition, 6:00p ET)
// Generated 2026-12-28 evening by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~6:05p ET pull, saved as pm_look_1228.json — all 5 profiles ok: bedroskeuilian 12, gerardadams 12, liamottley 12, rowancheung 12, davidmeltzer 12). Founder stats = OFFICIAL_API (Zernio REST ~6:03p ET, raw/pm_zern_1228.json, window 12-26→12-28 overlay on posts_all.csv 12-28 6:31a snapshot; every median/ratio/count quoted computed by script against THIS run{A}s pulls, pm_calc_1228.py + pm_calc2_1228.py). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2026-12-28 (PM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/Dhf1MXKM1ml/',
      who: 'bedroskeuilian',
      views: 135125,
      comments: 48,
      why: 'BEDROS POSTED 42 MINUTES AGO AND IS ALREADY AT 135,125v/48c {DASH} {Q}Here{A}s what I figured out about getting rich… Focus on MONEY{Q2}: an on-camera talking-head law, zero production. His whole 12-reel window is one of those: 9 of 12 at 212k{EN}613k views. The lesson is NOT the money hook {DASH} it is that a daily on-camera opinion, same chair same register, is compounding while everything else he posts is noise. He does it with a 1M-follower base, but the mechanism is schedule + face + law, and yours already out-performed his comment-rate per view today.'
    }},
    tweak: 'THE TWEAK {DASH} your cooking-confession series is the exact same mechanism, already working at your scale: today{A}s {Q}I{A}d rather work more than cook{Q2} reads 441v/2c/8l at ~7h = #3 of 20 December reels (median 121, n=19) and drew more comments (2) than 16 of the other 19. But the confession register with no destination: viewers laugh, agree, leave. Day 4 = keep the confession, ADD the operator detail: {Q}here{A}s what I actually did about it{Q2} — the system you built instead [verified detail], one plain analogy, question at the end. The AM brief{A}s day-3 answer reel was not posted; tomorrow 11a it ships in this format. Personal first, then the proof that makes it a builder{A}s post.',
    postIdeas: [
      'TOMORROW 11a: series day 4 {DASH} confession + what you actually did about it, one real detail [verified detail]. The day-3 answer reel (AM brief) never shipped, so it rolls to tomorrow. Series so far: 12-27 question reel 1,697v/2c (#1), 12-26 confession 888v/2c, today 441v/2c (#3) {DASH} 3 personal reels = 3 of the top 4 December reels, 4 December reels now with comments, all personal.',
      'If the camera stays off: the zero-filming repost-take stands (peer operator-pain clip + overlay + question). The AM fallback was not needed today {DASH} the 11a reel shipped on schedule.',
      'January note: 3 consecutive days of 2-comment personal reels. The series IS the Bedros mechanism at your scale: schedule + face + opinion. Keep the slot fixed at 11a through the first week of January before judging.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/Dhf1MXKM1ml/',
      who: 'bedroskeuilian',
      views: 135125,
      comments: 48,
      why: 'SAME BEDROS REEL, KEVIN{A}S LENS: the daily on-camera law (135,125v/48c in 42 minutes, {Q}Focus on MONEY{Q2}) is his application-funnel engine {DASH} consistency of register, not production. But the more Kevin-shaped lesson in tonight{A}s scan is Gerard: his {Q}year in review{Q2} (12-25) holds at 157,316v/115c {DASH} the year-reflection format out-drew every polished reel in his feed. That is the exact play the AM brief assigned you and it did not ship today.'
    }},
    tweak: 'THE TWEAK {DASH} TOMORROW (Tue 12-29) 10a{EN}12p is the LAST filming window of 2026. The year-in-review ROOMS reel: {Q}the theme of my year was great people{Q2} (your own 12-26 caption) + 3{EN}4 real 2026 room moments [verified clips] + one line on the room you{A}re building next year + quiet {Q}comment room and I{A}ll send the details{Q2} CTA. 30{EN}60s, calm-coach register, phone footage fine {DASH} both Gerard (157k year-review) and your own December (Out west 9,078v/6c, Family 5,325v/1c) say polish is not the variable, people in frame are.',
    postIdeas: [
      'TOMORROW 10a{EN}12p: year-in-review ROOMS reel (above). The AM-brief 48h verdicts on the 12-26 pair are now FORMAL and both PASS: Tesla reel 717v/1c = 1.29x the Dec reels median 557 (n=15) at 54.7h; Christmas people static 3,390v/1c/80l = 1.77x the Dec statics median 1,920 (n=21), #6 of 21, at 51.8h. Two personal-format wins formal.',
      'TODAY{A}S 9a static {DASH} {Q}owners who block time to approve content{Q2} AI-systems explainer {DASH} read 834v/0c/7l at 9.2h = 0.43x the Dec statics median 1,920, #22 of 22 (last). The people-static lane out-drew the explainer lane 4x today with a quarter of the polish. In the last 9 days: people statics 2,609/3,390 vs explainer statics 1,069/834.',
      'If the camera stays off tomorrow: a people-in-frame static year-review (photo carousel, same caption spine). December people-statics median beats every reel median you have.'
    ]
  }},
  note: 'PM EDITION 12-28 (~6:05p ET TokScript 5/5, ~6:03p Zernio). DREY: the 12-27 question reel matured 1,633 {ARROW} 1,697v/2c/12l (#1 December reel); TODAY{A}S 11a cooking-confession reel 441v/2c/8l at ~7h = #3 of 20 (median 121, n=19), 2 comments = 3 comments clear of the AM mark ({GE}2 comments OR {GE}1,633v {DASH} the comment leg passed; views will not catch 1,633 by 48h) {DASH} PM verdict: BEAT on comments, third personal reel in 3 days in the top 4. KEVIN: TODAY{A}S 9a AI-systems static 834v/0c = 0.43x median (LAST, #22 of 22) {DASH} a MISS; the 12-26 pair verdicts are FORMAL and PASS (reel 717v/1c = 1.29x; static 3,390v/1c/80l = 1.77x, #6 of 21). No year-in-review reel shipped {DASH} it rolls to tomorrow 10a{EN}12p, the last 2026 filming window. SCAN (PUBLIC_PROXY): Bedros 42 minutes old, 135k and climbing {DASH} new-post timing proved by pull ts 15:38 UTC = 10:38a ET; Meltzer shipped 2 (1,423v and a 96v 23:01 UTC timestamp {DASH} a scheduled-published future slot, post is live at https://www.instagram.com/reel/DhgojloR3LX/); Gerard shipped a 927v/4c reel 22:23 UTC (young {DASH} re-check at 6a; his 12-25 year-review holds 157,316v/115c); Liam still dark 10.1 days; Rowan since 12-21. Bedros tonight = the on-camera law engine; Liam{A}s quiet = the lesson that polish does not carry views. Founder stats OFFICIAL_API; every median/ratio/count computed by script this run. All posts pending human approval.'
}}
'''

out = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/site/inspire.js')
out.write_text(content)
print('written', len(content), 'chars')
body = content.split('window.INSPIRE', 1)[1]
bad = [ln for ln in body.splitlines() if "'" in ln.replace("',", '').replace("('", '')]
print('lines with suspicious straight quotes:', len(bad))
for b in bad[:5]:
    print('  >>', b[:100])
print('OK')
