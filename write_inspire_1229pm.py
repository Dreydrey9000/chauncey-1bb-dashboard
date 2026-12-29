# Write inspire.js 2026-12-29 PM with Unicode curly apostrophes (verified convention, no escaping)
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
// Generated 2026-12-29 evening by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~6:10p ET pull, saved as pm_look_1229.json — all 5 profiles ok: bedroskeuilian 12, gerardadams 12, liamottley 12, rowancheung 12, davidmeltzer 12; transcripts pm_tr_1229.json). Founder stats = OFFICIAL_API (Zernio REST ~6:10p ET, raw/pm_zern_1229.json, window 12-27→12-29 overlay on posts_all.csv 12-29 6:31a snapshot + gap-mined raw/am_zern_1229.json from the aborted AM run; every median/ratio/count quoted computed by script this run, pm_calc_1229.py). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2026-12-29 (PM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/Dhi6PnfMDYJ/',
      who: 'bedroskeuilian',
      views: 20702,
      comments: 23,
      why: 'BEDROS 3:13p ET TODAY: 20,702v/23c at 3.0h (young {DASH} no verdict, re-check at 6a) {DASH} a 47.5s origin-law reel: grew up with money issues and the belief that money is for the rich {DASH} then {Q}all of a sudden I{A}m making this kind of money{Q2} {DASH} the limiting belief broke {DASH} {Q}sales is merely a transference of feelings{Q2} {DASH} and the law: one big win breaks the limiter forever, but you might work thousands of hours to get there. His 12-reel window median is 307,641.5 (comment median 142) {DASH} the daily on-camera engine, 12 reels since 12-12, zero production. The lesson for your series is the DESTINATION: his confession ends in the belief it broke plus one law. Your reels have the confession and the question; the answer is the missing leg. Also tonight: his 12-28 law reel read 272,957v/152c at 31.7h {DASH} the comments matured from 53c on this morning{A}s aborted-run pull to 152c, now above his comment median 142.'
    }},
    tweak: 'THE TWEAK {DASH} tomorrow 12-30 11a is series day 5 and the LAST regular filming day of 2026 (dark from 12-31 6p): the ANSWER reel. {Q}Sometimes it{A}s not a gift, they{A}re just getting rid of their junk {DASH} here{A}s what I actually got rid of this year{Q2}: the decision or system behind it [verified detail], one plain analogy, question at the end, no takeaway. The answer has rolled four straight briefs while the series keeps winning without it: today{A}s 11:10a junk-question reel read 387v/1c/5l at 7.1h = 3.06x the Dec reels median 126.5 (n=20), #4 of 21 {DASH} daily-metrics agrees (387v/1c), so it is a real read, not lag; the 48h mark ({GE}2 comments AND >126.5 views, formal 12-31 morning) already has the views leg met. The 12-28 cooking reel closed FINAL at 1,000v/3c = mark MET on both legs. If the camera stays off: a zero-filming confession static, one analogy line + one receipt number [verified result].',
    postIdeas: [
      'TOMORROW 11a day 5: the answer reel (above). Series ledger: 12-26 confession 910v/2c, 12-27 question 1,741v/2c (#1 of 21), 12-28 cooking 1,000v/3c (FINAL, mark MET), today 387v/1c at 7.1h (#4 of 21). Every December reel comment (9 of 9) sits on a personal post {DASH} the 17 reels between 12-01 and 12-15 drew 1 comment combined (the 12-11 bot-day confession, also personal). The register is undefeated; the answer is what converts a laugh into a builder{A}s post.',
      'Questions keep beating statements in this register: the two question reels sit at 1,741v and 387v while no teaching reel this month passed 260v. Keep the question at the end of every reel.',
      'January note: 4 consecutive 11a slots (11:05{EN}11:10a ET). Hold the slot fixed through the first week of January before judging the series.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhgojloR3LX/',
      who: 'davidmeltzer',
      views: 61120,
      comments: 12,
      why: 'MELTZER{A}S 12-28 6:01p SLOT REEL, MATURED: 61,120v/12c at 24.2h = 14.2x his December median 4,305.5 (n=10). Last night it read 96v minutes after publish {DASH} too young to judge; tonight{A}s pull is the truth. His 9a reel the same day did 62,202v/8c {DASH} the 12-28 pair are his December standouts at ~14x while his typical reel sits at 2k{EN}6k. The register is the story: {Q}One of the biggest challenges in business is learning to appreciate your progress while pursuing something greater{Q} {DASH} {Q}give yourself permission to enjoy the process, and have faith in the things that are compounding beyond your awareness.{Q2} 24 seconds, on camera, gratitude + compounding + faith {DASH} your exact register at 767k scale. His fresh 6:01p slot reel just published tonight (92v at 0.2h, young {DASH} re-check at 6a).'
    }},
    tweak: 'THE TWEAK {DASH} the year-in-review ROOMS reel rolls a SIXTH straight brief and tomorrow 12-30 10a{EN}12p is the final 2026 window (dark from 12-31 6p). Meltzer{A}s appreciate-progress skeleton is your version: {Q}the theme of my year was great people{Q2} (your own 12-26 caption) + 3{EN}4 real 2026 room moments [verified clips] + one line on the room you{A}re building next year + quiet {Q}comment room and I{A}ll send the details{Q2} CTA, 30{EN}60s, calm-coach register, phone footage fine. Gerard{A}s 12-28 {Q}Forge{Q2} matured to 107,867v/61c at 24.8h = 1.02x his median 106,149.5 (last night{A}s 927v young-read resolved) {DASH} family-in-frame + comment-CTA keeps compounding. If the camera stays off: a people-in-frame photo carousel, same caption spine {DASH} your December people statics (Out west 10,874v/10c, Family 5,390v/1c) say polish is not the variable, people in frame are.',
    postIdeas: [
      'TOMORROW 10a{EN}12p: the year-in-review ROOMS reel (above) {DASH} final 2026 window, rolled since 12-24.',
      'TODAY{A}S READS, both provisional: the 9:19a static ({Q}Have you lost yourself in the endless distractions?{Q2}) read 511v/0c/10l at 8.9h = 0.29x your statics median 1,766.5 (n=22), #23 of 23 {DASH} your statics mature overnight (the 12-23 confession went 969v {ARROW} 1,905v), so verdict at the morning refresh. The 2:53p love-over-numbers reel (273v/0c at 3.3h) is too young to call. The 12-28 explainer static FINAL: 1,247v/1c = MISS vs >1,920.',
      'Year-thread: your 2:53p reel ({Q}Why do we think we have to go get success in order to feel the love{Q2}) and the year-review are the same story {DASH} the number was never the target. Close the year with the room CTA.'
    ]
  }},
  note: 'PM EDITION 12-29 (~6:10p ET: TokScript 5/5, Zernio 2/2). THE 12-29 AM EDITION NEVER DELIVERED {DASH} it aborted mid-run (inspire.js written, never committed or deployed; the live site served the 12-28 PM edition until tonight); this edition covers the gap and mined the aborted run{A}s on-disk pulls for overnight values, cited as prior-run output. DREY: today{A}s 11:10a junk-question reel 387v/1c/5l at 7.1h = 3.06x the Dec reels median 126.5 (n=20), #4 of 21 {DASH} provisional, 48h mark formal 12-31 morning (views leg met, 1 of 2 comments); the 12-28 cooking reel FINAL 1,000v/3c = mark MET both legs; 9 of 9 December reel comments sit on personal posts; 4 straight 11a slots. KEVIN: today{A}s 9:19a static 511v/0c at 8.9h = 0.29x statics median 1,766.5 (n=22), #23 of 23 {DASH} provisional, verdict at the morning refresh; the 2:53p reel 273v/0c at 3.3h too young; the 12-28 explainer FINAL 1,247v/1c = MISS. The year-in-review ROOMS reel rolls a sixth time {DASH} tomorrow 10a{EN}12p is the last 2026 window. SCAN (PUBLIC_PROXY): Bedros shipped a 3:13p origin-law reel, 20,702v/23c at 3h (young); his 12-28 law reel comments matured 53 {ARROW} 152c. Meltzer{A}s 12-28 pair both ~14x his December median (61,120v/12c at 6:01p; 62,202v/8c at 9a); his fresh 6:01p slot reel is live at 92v (young). Gerard{A}s Forge matured to 107,867v/61c = 1.02x his median. Liam dark 11.3 days; Rowan dark 8.3 days. Founder stats OFFICIAL_API; every median/ratio/count computed by script this run (pm_calc_1229.py). All posts pending human approval.'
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
