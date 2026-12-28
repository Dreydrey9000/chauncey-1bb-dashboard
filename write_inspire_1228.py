# Write inspire.js 2026-12-28 AM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'  # right single curly quote
Q = '\u201c'  # left double curly quote
Q2 = '\u201d'  # right double curly quote
DASH = '\u2014'
GE = '\u2265'
ARROW = '\u2192'
MULT = '\u00d7'

content = f'''// Daily inspiration brief — study → imitate → tweak (AM edition, 7:00a ET)
// Generated 2026-12-28 morning by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~7:07a ET pull, saved as am_look_1228.json — all 5 profiles ok: bedroskeuilian 12, gerardadams 12, liamottley 12, rowancheung 12, davidmeltzer 12; Liam transcript via get_instagram_transcript title {Q}goodbye.{Q2} duration 412.757s — saved as am_tr_1228.json; Bedros transcript 502{A}d, not needed). Founder stats = OFFICIAL_API (Zernio REST ~7:05a ET, raw/am_zern_1228.json, window 12-23{ARROW}12-28 overlay on posts_all.csv 12-28 6:31a snapshot; every median/ratio/count quoted computed by script against THIS run{A}s pulls, am_calc_1228.py). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2026-12-28 (AM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhGMBB1Njhl/',
      who: 'liamottley',
      views: 36500,
      comments: 117,
      why: 'LIAM{A}S {Q}GOODBYE.{Q2} ORIGIN MONTAGE IS THE LESSON AND THE WARNING {DASH} 36,500v/117c/1,309l = 2.55x his 12-reel median 14,308.5, #1 of 12 by views, #3 by comments: a 6.9-minute personal origin story with zero teaching is the biggest thing he has shipped all quarter {DASH} and he has been dark 9.8 days since it posted (2026-12-18). The most personal thing he made is the biggest thing he made; the polished teaching engine is not what carries his views or comments.'
    }},
    tweak: 'THE TWEAK {DASH} your own series is already proving his lesson: the 12-27 question reel ({Q}four kids, three houses, one wife. ONE.{Q2}) matured overnight 524 {ARROW} 1,633v/2c/13l at 20.1h = 13.50x your Dec reels median 121 (n=19), #1 of 19, and the 12-26 confession sits at 885v/2c (#2). Two days, two personal reels, the two best reels of your month. TODAY 11a = series day 3 in the Liam format: {Q}what I actually did about it{Q2} {DASH} the answer to the 12-26 confession told in REAL footage (the actual thing you changed [verified detail]), 60{DASH}90s not 6.9 minutes, same phone register, question at the end, no takeaway.',
    postIdeas: [
      'TODAY 11a: series day 3 {DASH} {Q}what I actually did about it{Q2}, one real detail [verified detail], real footage of the change. Beat {GE}1,633v OR {GE}2 comments @48h and the confession register is a spine, not a streak.',
      'Camera off? Zero-filming repost-take: peer operator-pain clip + one overlay line + your question. Bedros{A} repost matured to 8,924v/8c at 35.6h = 0.090% comment rate, the highest in his whole window (0.060% max on his 200k+ originals). Beat >121 AND {GE}1 comment.',
      'January note: 3 of 19 December reels drew comments {DASH} all personal, two of them in the last 48h; the other 16 drew zero combined. Personal first, teaching second is a twice-compounded rule now.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhYVIypz5F3/',
      who: 'gerardadams',
      views: 157225,
      comments: 115,
      why: 'GERARD{A}S FAMILY DANCE HOLDS AT 157,225v/115c = 1.52x his 12-reel median 103,236.5, still #2 of 12 by views AND comments {DASH} family+faith+gratitude phone footage out-drew every polished teaching reel in his feed. It is the exact register of your own 12-26 Christmas people static, which reads 3,306v/1c/77l at 40.7h = 1.72x your Dec statics median 1,920 (n=21), #6 of 21, still accruing. Lane proof: your Dec people-in-frame statics (Out west 9,078v/6c, Family 5,325v/1c) out-drew every polished reel all month, and the 11-04 room reel (4,849v/53c) is still your comment king.'
    }},
    tweak: 'THE TWEAK: this is the last comfortable filming window of 2026 (today + Tue 12-29; 12-30/31 read as NYE-family). The year-in-review ROOMS reel, TODAY 10a{DASH}12p: {Q}the theme of my year was great people{Q2} (your own 12-26 caption) + 3{A}4 real 2026 room moments [verified clips] + one line on the room you{A}re building next year + quiet {Q}comment room and I{A}ll send the details{Q2} CTA. 30{DASH}60s, calm-coach register, phone footage fine {DASH} Gerard proves polish is not the variable. This is the destination play: the year-end reflection is the natural door into 1BB.',
    postIdeas: [
      'TODAY 10a{DASH}12p: the year-in-review ROOMS reel above. Beat >496 (Dec reels median, n=16) AND {GE}1 comment {DASH} only 4 of 16 December reels drew any (16 comments total).',
      'Verdicts on the 12-26 pair, both marks cleared with hours to spare: Tesla teaching reel 694v/1c = 1.40x (>431 AND 1 comment), Christmas people static 3,306v/1c/77l = 1.72x (>1,686). Formal 48h marks pass 11:32a and 2:29p ET {DASH} the 6p brief records them.',
      'Camera off? People-in-frame static {DASH} December leaders Out west 9,078v/6c, Family 5,325v/1c. Beat >1,920.'
    ]
  }},
  note: 'AM EDITION 12-28, Monday (~7:07a ET TokScript 5/5 profiles, ~7:05a Zernio). DREY: the 12-27 question reel matured overnight 524 {ARROW} 1,633v/2c/13l at 20.1h = 13.50x the Dec reels median 121 (n=19), #1 of 19; the 12-26 confession 885v/2c (#2) {DASH} the two best December reels shipped in the last two days, both personal; 1 story this morning (06:48a, young). Today 11a = confession series day 3. KEVIN: feed quiet since 12-26; both 12-26 posts past their marks and accruing (Tesla reel 694v/1c = 1.40x; Christmas static 3,306v/1c/77l = 1.72x, #6 of 21); today 10a{DASH}12p is the last comfortable pre-NYE filming window {DASH} the year-in-review ROOMS reel. SCAN (PUBLIC_PROXY): quiet morning {DASH} no lookalike shipped since last evening (Gerard dark since 12-25, Bedros since 7:39p, Liam 9.8 days, Rowan since 12-21). Meltzer{A} 6p reel from last night {DASH} 99v when flagged too-young {DASH} matured to 4,595v/1c, just above his 4,411.5 median, but 6 of his 10 reels in 5 days sit below it: volume engine running, second spike not here. Founder stats OFFICIAL_API (Zernio ~7:05a overlay on 12-28 6:31a CSV); every median/ratio/count computed by script this run. All posts pending human approval.'
}};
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
