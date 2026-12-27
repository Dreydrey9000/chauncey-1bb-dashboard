# Write inspire.js 2026-12-27 PM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'  # right single curly quote
Q = '\u201c'  # left double curly quote
Q2 = '\u201d'  # right double curly quote
DASH = '\u2014'
GE = '\u2265'
ARROW = '\u2192'
MULT = '\u00d7'

content = f'''// Daily inspiration brief — study → imitate → tweak (PM edition, 6:00p ET)
// Generated 2026-12-27 evening by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~6:05p ET pull, saved as pm_look_1227.json — all 5 profiles ok: bedroskeuilian 12, gerardadams 12, liamottley 12, rowancheung 12, davidmeltzer 12). Founder stats = OFFICIAL_API (Zernio REST ~6:05p ET, raw/pm_zern_1227.json, window 12-22→12-27 overlay on posts_all.csv 12-27 6:31a snapshot; every median/ratio/count quoted computed by script against THIS run{A}s pulls, pm_calc_1227.py + pm_calc2_1227.py + pm_calc3_1227.py). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2026-12-27 (PM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhbqKl7gUZ4/',
      who: 'bedroskeuilian',
      views: 7646,
      comments: 7,
      why: 'BEDROS{A} PEER-REPOST IS THE ZERO-FILMING OBJECT LESSON — 7,646v/7c at 22.5h (+2,726v since this morning), #12 of his 12 by views, yet the HIGHEST comment rate in his whole window: 0.092% vs 0.060% max on his 200k+-view originals. The repost of a peer{A}s operator-pain clip (Jeff Dudan, {Q}your top performer will leave you{Q2}) out-comments every polished original he ships. A repost{A}s job is comments, not views — at Drey{A}s scale it feeds the same personal-register proof his own confession series just confirmed twice.'
    }},
    tweak: 'THE TWEAK — but note you already beat this pattern today: your 11:05a ET question reel ({Q}four kids, three houses, one wife. ONE.{Q2}) read 524v/1c/7 likes at 7.1h = 4.33x the Dec reels median 121 (n=19), #2 of 19, and the 12-26 confession matured to 840v/2c (#1 of 19). Your two personal reels in two days are the two best reels of your month. So the repost stays the ZERO-FILMING FALLBACK only: peer clip that names the drowning-operator pain + one overlay line + your question. TOMORROW 11a is series day 3: {Q}what I actually did about it{Q2} {DASH} the answer to your own confession, one real detail [verified detail], same phone footage, same register, question at the end not a takeaway.'
    ,
    postIdeas: [
      'MONDAY 11a: series day 3 — {Q}what I actually did about it{Q2}, one real detail [verified detail]. Beat {GE}524v OR {GE}2 comments and the confession register is a spine, not a streak.',
      'Zero-filming fallback (any day): the Bedros repost-take — peer operator-pain clip + one overlay line + your question. Beat >121 AND {GE}1 comment.',
      'January planning: 3 of 19 December reels drew comments and two of those shipped in the last 48 hours {DASH} personal first, teaching second, is now a twice-tested rule, not a theory.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhYVIypz5F3/',
      who: 'gerardadams',
      views: 157048,
      comments: 115,
      why: 'GERARD{A}S CHRISTMAS FAMILY DANCE PLATEAUED AT 157,048v/115c = 1.52x his 12-reel median 103,207 (n=12), #2 of 12 by views AND comments (+198v since morning {DASH} it has matured; this is near-final). The lane proof for the standing year-in-review ROOMS reel: family+faith+gratitude phone footage out-drew every polished teaching reel in his feed, exactly the register of Kevin{A}s own 12-26 Christmas people static (3,054v/1c/69 likes = 1.62x his Dec statics median 1,891, n=21, #7 of 21, still accruing).'
    }},
    tweak: 'THE TWEAK: 4 days left in 2026 {DASH} tomorrow is the last comfortable filming window before New Year{A}s Eve. The year-in-review ROOMS reel: {Q}the theme of my year was great people{Q2} (your own 12-26 caption) + 3{DASH}4 real 2026 room moments [verified clips] + one line on the room you{A}re building next year + quiet {Q}comment room and I{A}ll send the details{Q2} CTA, 30{DASH}60s, calm-coach register, phone footage fine. This is the destination play: the year-end reflection is the natural door into 1BB.'
    ,
    postIdeas: [
      'MONDAY 10a{DASH}12p: the year-in-review ROOMS reel above. Beat >495 (Dec reels median, n=16) AND {GE}1 comment {DASH} only 4 of 16 December reels drew any (16 comments total).',
      'Verdicts formal at the morning refresh: the 12-26 Tesla teaching reel reads 644v/1c at 30.6h = 1.30x median (mark met); the 12-26 Christmas people static 3,054v = 1.62x statics median (mark met). Both tracking PASS.',
      'If filming stays off: people-in-frame static (Dec leaders Out west 8,043v/5c, Family 5,271v/1c) {DASH} beat >1,891.'
    ]
  }},
  note: 'PM EDITION 12-27, Sunday evening (~6:05p ET TokScript 5/5 profiles, ~6:05p Zernio). DREY: shipped day 2 {DASH} the 11:05a ET question reel (four kids, three houses, one wife. ONE.) read 524v/1c/7 likes at 7.1h = 4.33x the Dec median 121 (n=19), #2 of 19; the 12-26 confession matured 751 {ARROW} 840v/2c, #1 of 19 {DASH} the top two December reels shipped in the last two days, both personal. 1 morning story (76v/1c). KEVIN: feed quiet today; both 12-26 posts tracking PASS (Tesla reel 644v/1c = 1.30x; Christmas static 3,054v/1c/69l = 1.62x, #7 of 21), verdicts formal at the morning refresh. SCAN (PUBLIC_PROXY): MELTZER shipped two more today (9a ET 1,505v/2c = 0.38x his median 3,944; 6p ET 99v at 0.2h {DASH} too young to judge) {DASH} 10 reels in 5 days and 6 of the 10 sit below his median: the volume engine is running but the second spike has not come; one 199k outlier is not a cadence. BEDROS: christmas reel 295,716v/177c still accruing slowly; the repost comment-rate story above is the real lesson. LIAM: goodbye reel 36,404v/117c (#1 of 12 by views) still unfollowed {DASH} 9 days dark. ROWAN quiet since 12-21 (309,366v/136c). Founder stats OFFICIAL_API (Zernio ~6:05p overlay on the 12-27 6:31a CSV); every median/ratio/count computed by script this run. All posts pending human approval.'
}};
'''

out = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/site/inspire.js')
out.write_text(content)
print('written', len(content), 'chars')
body = content.split('window.INSPIRE', 1)[1]
bad = [ln for ln in body.splitlines() if "'" in ln.replace("',", '')]
print('lines with suspicious straight quotes:', len(bad))
for b in bad[:5]:
    print('  >>', b[:100])
print('OK')
