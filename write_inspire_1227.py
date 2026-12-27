# Write inspire.js 2026-12-27 AM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'  # right single curly quote
Q = '\u201c'  # left double curly quote
Q2 = '\u201d'  # right double curly quote
DASH = '\u2014'
GE = '\u2265'
ARROW = '\u2192'
MULT = '\u00d7'

content = f'''// Daily inspiration brief — study → imitate → tweak (AM edition, 7:00a ET)
// Generated 2026-12-27 morning by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~7:05a ET pull, saved as am_look_1227.json — all 5 profiles ok: bedroskeuilian 12, gerardadams 12, liamottley 12, rowancheung 12, davidmeltzer 12; transcripts via get_instagram_transcript: Gerard 54.8s, Bedros 56.3s — saved as am_tr_1227.json). Founder stats = OFFICIAL_API (Zernio REST ~7:05a ET, raw/am_zpull_1227.json, window 12-22→12-27 overlay on posts_all.csv 12-27 6:31a snapshot; every median/ratio/count quoted computed by script against THIS run{A}s pulls, am_calc_1227.py + am_calc2_1227.py + am_calc3_1227.py + am_calc4_1227.py). NOTE: the 12-26 PM edition never delivered (no commit after 12-26 AM; live site served 12-26 AM through this run) — this edition covers the gap; cross-run lookalike deltas are vs the 12-26 AM pull. Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2026-12-27 (AM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhYVIypz5F3/',
      who: 'gerardadams',
      views: 156850,
      comments: 115,
      why: 'GERARD{A}S CHRISTMAS FAMILY DANCE IS THE OVERNIGHT STORY — 156,850v/115c, up from 3,145v/30c yesterday morning (+153,705v/+85c in ~24h), = 1.52x his 12-reel median (103,169.5), #2 of 12 by views AND #2 by comments. The mechanic: his baby daughter dancing to Jingle Bells, caption all gratitude (family, faith, health, {Q}grateful for the gift of being a dad{Q2}), zero teaching, zero polish — 54.8 seconds of phone footage. It out-drew every polished reel in his feed (room reel 134,957v/73c, teaching reels ~102k). Personal + family + seasonal beats the production engine, again.'
    }},
    tweak: 'THE TWEAK: you already proved the same rule yesterday — your 11:07a confession reel (751v/2c at 20.1h = 6.28x your Dec reels median 119.5, n=18, #1 of 18) did what 17 teaching reels in December could not: it drew comments. So make this Gerard skeleton in the BUILDER register: one real family moment from the build year — [verified clip: one moment with your daughter] — over a single honest line about what the build cost and paid back, no numbers-on-screen, no lesson. 30–60s, phone footage, phone audio. If it needs a second beat, close on the question, not a takeaway: {Q}what did the year actually cost you?{Q2}'
    ,
    postIdeas: [
      'TODAY (zero filming): the repost-take — Bedros shipped exactly this at 7:39p ET last night (peer operator-pain clip + overlay). Pick a peer{A}s clip that names the drowning-operator pain, add one overlay line + your question. Bedros{A} repost: 4,920v/7c at 11.6h, still young. Beat >119.5 and {GE}1 comment.',
      'MONDAY 11a: confession part 2 — {Q}what I actually did about it{Q2} (one real detail [verified detail]). The 12-26 reel{A}s 2 comments prove the register converts; part 2 tests whether the SERIES holds. Beat {GE}751v or {GE}2 comments.',
      'For January: the confession line becomes the spine of the channel — 5 of your 7 ever-commented reels are confession/personal (top three: 1,999v/6c, 1,619v/9c, 1,725v/3c), and the other 17 December reels drew 1 comment combined. Ship confession first, teach second.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhYVIypz5F3/',
      who: 'gerardadams',
      views: 156850,
      comments: 115,
      why: 'THIS ONE IS YOUR LANE MORE THAN DREY{A}S — the same reel from Kevin{A}s side reads as faith+family+gratitude in the calm-coach register: 156,850v/115c = 1.52x his median, #2 of 12 by views and comments. It mirrors your own 12-26 Christmas static ({Q}great people have been the theme of the year{Q2} — 2,624v/1c/63 likes at 16.8h, 1.39x the Dec statics median 1,891, n=21) and your Dec people-statics leaders (Out west 8,043v/5c, Family 5,271v/1c). The room theme is Kevin{A}s strongest comment lane: the 11-04 room reel (4,846v/53c) is still his comment king.'
    }},
    tweak: 'THE TWEAK: make this reel, but as the YEAR-IN-REVIEW ROOMS version: {Q}the theme of my year was great people{Q2} (your own caption) + 3–4 real room moments from 2026 [verified clips] + one line on the room you{A}re building next year, quiet CTA {Q}comment room and I{A}ll send the details.{Q2} 30–60s, calm voice, phone footage is fine — Gerard proved polish is not the variable. This is the destination play: the year-end reflection is the natural door into 1BB.'
    ,
    postIdeas: [
      'TODAY, filming optional: the year-in-review ROOMS reel above. Beat the Dec reels median 493 (n=16) AND {GE}1 comment — only 4 of 16 Dec reels drew any (16 total comments).',
      'Marks already met and tracking PASS at ~17–20h: 12-26 Tesla teaching reel 566v/1c (>431 AND 1 comment), 12-26 Christmas people static 2,624v (>1,686). Verdicts formal at 48h — tomorrow morning{A}s refresh.',
      'If filming stays off: people-in-frame static (Dec leaders Out west 8,043v/5c, Family 5,271v/1c) — beat >1,891.'
    ]
  }},
  note: 'AM EDITION 12-27, Sunday (~7:05a ET TokScript 5/5 profiles, ~7:05a Zernio). The 12-26 PM brief never delivered — this edition covers the gap. DREY: dark streak BROKEN at 11 days — the 12-26 11:07a ET confession reel read 751v/2c/12 likes at 20.1h = 6.28x the Dec reels median 119.5 (n=18), #1 of 18 December reels; 1 morning story today (41v). KEVIN: shipped 2 yesterday — Tesla teaching reel 566v/1c (1.15x, mark met) + Christmas people static 2,624v/1c/63 likes (1.39x, #8 of 21 Dec statics, mark met, still accruing: +62 views in 34 minutes this morning); 1 evening story (172v/1c). SCAN (PUBLIC_PROXY): GERARD{A}S Christmas dance matured to 156,850v/115c = 1.52x his median, #2 of 12 views and comments. BEDROS: 12-25 Christmas reel 294,987v/177c (+2,942v/+114c — now his #2 comment reel of the window, behind conviction 193c); shipped a repost at 7:39p ET last night (Jeff Dudan {Q}your top performer will leave you{Q2} operator-pain story, 4,920v/7c at 11.6h, young). MELTZER: luck reel kept maturing to 195,287v/15c = 46.18x his median, +74,213v since yesterday morning; posted 2 more (2,366v/1c, 1,991v/2c) — 10 reels in 5 days, two a day, through Christmas. LIAM goodbye: 36,252v/117c (+220v), still no return post. ROWAN quiet since 12-21 (307,728v/134c). Founder stats OFFICIAL_API (Zernio ~7:05a overlay on 12-27 6:31a CSV); every median/ratio/count computed by script this run (am_calc_1227.py + am_calc2/3/4). All posts pending human approval.'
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
assert '{AGhost}' not in content, 'template typo AGhost present'
print('OK')
