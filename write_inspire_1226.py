# Write inspire.js 2026-12-26 AM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'  # right single curly quote
Q = '\u201c'  # left double curly quote
Q2 = '\u201d'  # right double curly quote
DASH = '\u2014'
GE = '\u2265'
ARROW = '\u2192'
MULT = '\u00d7'
S = "  "  # no-op keep simple

content = f'''// Daily inspiration brief — study → imitate → tweak (AM edition, 7:00a ET)
// Generated 2026-12-26 morning by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~7:05a ET pull, saved as am_look_1226.json + am_look2_1226.json — all 5 profiles ok: bedroskeuilian 12, gerardadams 12, liamottley 12, rowancheung 12, davidmeltzer 12; transcripts via get_instagram_transcript: Bedros 128.6s, Meltzer 25.6s, Gerard 54.8s — saved as am_tr_1226.json / am_tr_meltzer_1226.json; Liam's transcript from the 12-23 pull am_tr_1223.json, this run's two retry attempts timed out after 50s). Founder stats = OFFICIAL_API (Zernio REST ~7:05a ET, raw/am_zernio_1226.json, window 12-21→12-26 overlay on posts_all.csv 12-26 6:31a snapshot; every median/ratio/count quoted computed by script against THIS run's pulls, am_calc_1226.py + am_calc2_1226.py). Cross-run deltas vs pm_look_1225.json (~6:03p ET 12-25). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2026-12-26 (AM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhGMBB1Njhl/',
      who: 'liamottley',
      views: 36032,
      comments: 117,
      why: 'LIAM{A}S GOODBYE REEL IS THE FRESH PROOF IN YOUR LANE {DASH} 36,032v/117c = 2.52x his 12-reel median (14,286), his #3 comment reel of the last twelve (117c, behind only 236c and 156c), +176v since yesterday evening (matured, not growing). It{A}s a 6.9-minute origin montage titled simply "goodbye." {DASH} the question that started his channel ("how can I use this technology to build my dream life?"), real archive clips of every era, the honest fall ("I{A}d become the guy I swore to never become{DASH} under the pressure I became a bad partner, a bad leader, and a bad friend"), no gloss. He has posted nothing since {DASH} this is his sign-off, and it out-drew everything else he made this quarter.'
    }},
    tweak: 'THE TWEAK: make this reel, but a 60{DASH}90s version in the builder register, not 6.9 minutes: open on YOUR question ("how do I get this business out of my head and into a system?"), 3{DASH}4 real archive moments from the build [verified clips], the version that broke, what it runs at now {DASH} one real number on screen [verified result]. No gloss, no slogan, no hashtags. The mechanic is earned reflection, and the feed has been dark 11 straight days {DASH} a year-end origin reel is the one post a dark week earns instead of excuses. TODAY IS THE 11A SLOT (10th straight brief asking; if the camera isn{A}t open by noon, ship the GPT-2 analogy as a static: analogy line + one receipt number).'
    ,
    postIdeas: [
      'THE YEAR-END ORIGIN REEL above (Liam{A}s skeleton) {DASH} beat the Dec reels median 118 (n=17, 1 comment total across all 17) AND draw {GE}1 comment.',
      'The GPT-2 analogy as a STATIC if filming stays off {DASH} his five statics ever all landed 310{DASH}516v (median 366, n=5) = 3.1x the Dec reels median: the most reliable vessel he has. Beat >366 AND {GE}1 comment.',
      'For January: cut the "question {ARROW} broken version {ARROW} what runs now" structure into a 3-part series filmed in one sitting {DASH} it converts the origin reel into a month of posts and ends the dark-week cycle.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhX8ZH3JdjA/',
      who: 'davidmeltzer',
      views: 121074,
      comments: 13,
      why: 'THE SKELETON YOU PICKED YESTERDAY IS NOW HIS #1 REEL OF 2026 {DASH} the 9:01a Christmas-morning luck equation matured overnight to 121,074v/13c = 31.09x his 12-reel median (3,894), +83,422v/+6c overnight, #1 of his ten 2026 reels by views. A 25.6s one-take: "What you pay attention to, what you give intention to, equals the coincidences, the consequences, the outcomes." He also shipped a 6:01p follow-up (now 2,916v/3c, +2,815v overnight) {DASH} 10 reels in the last 5 days, every single morning, through Christmas.'
    }},
    tweak: 'THE TWEAK: make this reel, but swap the luck equation for the ROOM equation in the calm-coach register: "Luck looks random from the outside. It isn{A}t. Attention + intention + the right five people in the room = the outcomes you keep calling coincidences." 25{DASH}35s, one take, one specific moment from his own room [one verified story], quiet CTA: "Comment room and I{A}ll send the details." No hashtags, no hype. The register proof is his own 12-19 identity reel {DASH} 2,340v/1c at 30{DASH}45s in this exact calm voice {DASH} and the overnight maturation is the reminder: these numbers are read at 24{DASH}48h, not at 9h.'
    ,
    postIdeas: [
      'TODAY 10a{DASH}12p: the ROOM-WEALTH reel (4th straight brief). Beat the Dec reels median 431 (n=15) AND draw {GE}1 comment {DASH} only 3 of his 15 Dec reels drew any comment at all (15 total); the 11-04 room reel (4,846v/53c) is the standing proof the room theme converts.',
      'VERDICTS FINAL: the 12-24 masculine/feminine reel finished at 127v/0c at 44h = 0.29x the median {DASH} MISS. The 12-23 confession static finished at 2,305v/1c at 70h = 1.37x the Dec statics median 1,686 (n=20) {DASH} BEAT. Confession is the comment register; the teaching-monologue reel is not.',
      'If filming is off: people-in-frame static (Dec leaders: Out west 8,000v/5c, Family 5,210v/1c) or confession static {DASH} beat >1,686.'
    ]
  }},
  note: 'AM EDITION 12-26, Saturday (~7:05a ET TokScript 5/5 profiles, ~7:05a Zernio). DREY: feed entering its 11th straight dark day (last feed post 12-15 11:01a ET); 4 morning stories today (285v/1c, 59v/2c, 47v/0c, 19v/0c). KEVIN: no feed post since the 12-24 reel; verdicts final today {DASH} 12-24 reel 127v/0c = MISS (0.29x), 12-23 confession static 2,305v/1c = BEAT (1.37x, #8 of his 20 Dec statics). SCAN (PUBLIC_PROXY): BEDROS{A} Christmas Day reel matured to 292,045v/63c (+173,005v/+15c overnight) = 0.82x his median, 12 straight December reels since 12-09; conviction 12-22 at 343,114v/188c still his comment king. MELTZER{A}S luck reel matured to 121,074v/13c = 31.09x his median, #1 of his 2026 reels, 10 reels in 5 days. GERARD{A}S Christmas dance matured to 3,145v/30c {DASH} 1 comment per 105 views vs his room reel{A}s 1 per 1,863: engagement density 18x higher; his room reel 134,152v/72c = #2 of his 12. LIAM quiet since the goodbye reel (36,032v/117c, +176v). ROWAN quiet since 12-21 (302,763v/131c). Founder stats OFFICIAL_API (Zernio ~7:05a overlay on 12-26 6:31a CSV); every median/ratio/count computed by script this run (am_calc_1226.py + am_calc2_1226.py). All posts pending human approval.'
}};
'''

out = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/site/inspire.js')
out.write_text(content)
print('written', len(content), 'chars')
# verify no straight apostrophe inside JS string literals (outside comments)
body = content.split('window.INSPIRE', 1)[1]
bad = [ln for ln in body.splitlines() if "'" in ln.replace("',", '').replace("('", '')]
print('lines with suspicious straight quotes:', len(bad))
for b in bad[:5]:
    print('  >', b[:120])
