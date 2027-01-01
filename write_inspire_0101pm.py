# Write inspire.js 2027-01-01 PM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'
EN = '\u2013'
DASH = '\u2014'
Q = '\u201c'
Q2 = '\u201d'
ARROW = '\u2192'
MULT = '\u00d7'
GE = '\u2265'

content = f'''// Daily inspiration brief — study → imitate → tweak (PM edition, 6:00p ET)
// Generated 2027-01-01 evening by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~6:05p ET pull, saved as pm_look_0101.json — 5/5 profiles ok; transcript pm_tr_0101.py output). Founder stats = OFFICIAL_API (Zernio REST ~6:07p ET, raw/pm_zern_0101.json, window 12-28→1-1 overlay + fresh-only fold on posts_all.csv 12-31 6:31a snapshot; is_reel re-derived from URLs (snapshot misfiled newest rows); every median/ratio/count quoted computed by script this run, pm_calc_0101.py + pm_check_0101.py + pm_lock_0101.py). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2027-01-01 (PM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/Dhp7M4qzALS/',
      who: 'gerardadams',
      views: 98977,
      comments: 13,
      why: 'THE GRATITUDE MICRO-CLIP MIRROR: Gerard posted the scan{A}s only new reel today at 8:36a — a 4.27-second blessing clip, title {Q}A new year, 365 days of blessings. Thank you, God. 🙏🏽{Q2}, transcript {Q}We don{A}t have to worry.{Q2} — reading 98,977v/13c at 9.5h = 0.95x his 12-reel median 103,686 (#9 of 12), tracking engine baseline on day one of the year. No hook, no edit, no length: four seconds of warmth at 99k views. The mirror is already running on your account: your 10:25p thank-you reel just drew 11 comments on 431 views — 1 comment per 39 views, your ALL-TIME #1 commented reel of 77 — while your question reels own the views (top 3 of 28, led by the grill at 1,397v). Warmth converts your small audience deepest; the question pulls the reach. Same clip, two jobs.'
    }},
    tweak: 'THE TWEAK — TOMORROW, Jan 2, 10a–12p ET: the ANSWER reel, tenth straight brief, and tonight{A}s data gave it its final shape: your two engines have names. Questions win views — the 12-31 grill question matured to 1,397v/0c/7l (9.94x the Dec+Jan reels median 140.5, #3 of 28) — and warmth wins comments — the thank-you reel{A}s 11c is your all-time reel record (1 per 39 views; the dating reel runs 1 per 918). The answer reel is the first fusion of both: take the grill question ({Q}this grill takes 40 minutes to cook anything. whats the worst thing u ever bought?{Q2}) and ANSWER it on camera in the warm register — {Q}here{A}s what I actually did about it{Q2} — the decision or system built instead [verified detail], one plain analogy, question at the end, no takeaway. Your 4:00p 44-second year-review reel (17v at 2.1h, slogan + 1BB mention) is too young to judge — re-check at 6a before spending another year-review slot. If dark: the answer ships Jan 3.',
    postIdeas: [
      'JAN 2 10a–12p: the ANSWER reel (above) — the personal family (11 reels since 12-26) holds 23 of 24 Dec+Jan reel comments while 17 teaching reels drew 1 combined; the answer is the only untested leg, and today{A}s two more question reels (379v #8 of 28, 239v) confirmed the format without advancing it.',
      'Warm cadence: keep one warm non-question post per week through January — the thank-you reel did 11c/36l on 431v (all-time comment #1, likes #2 behind the 300-pounds reel{A}s 64). Gratitude is your comment engine; pair each with a question reel for reach.',
      'Formal marks: the 12-31 8:03p grill reel {GE}1 comment AND >136 views @48h — formal TOMORROW 8:03p ET (1,397v now, views met, 0 comments); the thank-you reel {GE}12 comments AND >431 views, formal TOMORROW 10:25p ET (11c/431v now); the 4:00p year-review reel {GE}1 comment AND >140.5 views @48h, formal TOMORROW 4:00p ET (17v now, young — no verdict until then).'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/Dhp7M4qzALS/',
      who: 'gerardadams',
      views: 98977,
      comments: 13,
      why: 'SAME 4-SECOND BLESSING CLIP, READ FOR YOUR LANE: {Q}A new year, 365 days of blessings. Thank you, God.{Q2} — Gerard{A}s entire Jan 1 post is faith + gratitude in 4.27s, 98,977v/13c at 9.5h (0.95x his median 103,686). That is your exact register at engine scale, and your account just proved the same law: the surrender year-review ({Q}I let go and allowed God to work through me{Q2}) matured overnight to 1,273v/4c/97l — 97 likes = #1 of your 20 Dec+Jan reels, 2.12x the reels median 601.5 — and today{A}s year-gratitude static did 2,597v/76l. The gratitude window runs through Jan 2; the register does the work, not the production.'
    }},
    tweak: 'THE TWEAK — TOMORROW, Jan 2: the STANDARDS post, sixth straight brief, and tonight{A}s data says ship it WARM: the surrender reel matured 651v/2c/43l {ARROW} 1,273v/4c/97l overnight (2.12x the reels median 601.5, 97 likes = #1 of 20), and today{A}s year-gratitude static opened at 2,597v/3c/76l = 1.66x the statics median 1,568 (n=28), #10 of 28, 76 likes #7. Your one move: {Q}The standard I{A}m holding the room to in 2027{Q2} + one real 2026 room moment [verified clip] + a quiet line pointing at the Jan 8 happy hour (free, Fri Jan 8, 4–6p, Central Park downtown St. Pete, DM me HAPPY HOUR). If the camera stays off: people-in-frame photo carousel — 16 of 28 Dec+Jan statics drew comments vs 6 of 20 reels. The 8:31p happy-hour follow-up static (325v/1c at 2.6h) is too young — verdict at 6a.',
    postIdeas: [
      'JAN 2: the standards post (above) — the warm register owns your lane right now: surrender reel 2.12x/97l (#1 of 20), gratitude static 1.66x/76l, while the artist monologue reel sits at 327v/0c (0.54x, trending miss) — the 8th monologue-style reel under median, consistent with the monthly STOP.',
      'Keep every post pointed at the Jan 8 room through Jan 8: the recap static drew 4c, the surrender reel 4c/97l, the gratitude static 3c/76l — the room leans in on every warm post; the happy-hour CTA is the conversion leg.',
      'Formal marks: the gratitude static >1,568 views AND {GE}3 comments @48h — formal TOMORROW 3:13p ET (2,597v/3c now, both legs met); the 8:31p follow-up static >1,568 AND {GE}1 comment, formal TOMORROW 8:31p ET (325v now, young); the artist reel {GE}1 comment AND >601.5 @48h, formal TOMORROW 7:47p ET (327v/0c, trending miss).'
    ]
  }},
  note: 'PM EDITION 2027-01-01 (~6:05p ET: TokScript 5/5, Zernio 2/2). DREY: shipped three more reels today — the 8:03a purpose question 239v/0c (1.70x), the 11:12a early/late question 379v/0c/2l (2.70x, #8 of 28), and a 4:00p 44-second year-review with the slogan (17v at 2.1h, too young, re-check 6a). The 12-31 8:03p grill reel matured to 1,397v/0c/7l = 9.94x, #3 of 28; the 10:25p THANK-YOU reel exploded on comments: 431v/11c/36l at 19.7h — 11 comments = all-time #1 of 77 reels (1 per 39 views; prior record 9c on the 300-pounds reel), 36 likes all-time #2 behind that same reel{A}s 64. Closed verdicts: the 12-30 dating reel PASSED (1,835v/2c, both legs, 55.1h); the 12-31 11:04a question reel FAILED the comments leg (334v/0c, views met). KEVIN: the 3:13p year-gratitude static 2,597v/3c/76l = 1.66x (BEAT, #10 of 28, likes #7); the 8:31p happy-hour follow-up static 325v/1c at 2.6h (young, verdict 6a). Overnight: the surrender reel 1,273v/4c/97l (2.12x, likes #1 of 20); the artist monologue 327v/0c (0.54x, trending miss, formal 1-2 7:47p). Closed: the 12-30 happy-hour static MISSED final (974v vs >1,611); the 12-31 recap static missed the views leg by 89v (1,451 vs >1,540; 4 comments met). SCAN (PUBLIC_PROXY): GERARD posted the scan{A}s only new reel today — 8:36a, a 4.27s blessing clip ({Q}A new year, 365 days of blessings. Thank you, God.{Q2} / {Q}We don{A}t have to worry.{Q2}) at 98,977v/13c = 0.95x his median 103,686, #9 of 12, tracking baseline. Meltzer and Bedros dark on New Year{A}s Day; Meltzer{A}s 12-28 outlier pair plateaued (62,540v/8c, 61,712v/13c = 20.8x/20.5x his 2026 median 3,012, n=10) and his NYE-day reels settled at 1,667v/4c and 1,573v/3c (0.55x/0.52x — register day, not slot day). Bedros{A} origin-law reel 563,920v/203c = 1.63x median 345,895.5, #2 of 12 (plateau). Liam dark 14.3 days; Rowan dark 11.3 days. Founder stats OFFICIAL_API; every median/ratio/count computed by script this run. Pre-deploy harness from /private/tmp. All posts pending human approval.'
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
