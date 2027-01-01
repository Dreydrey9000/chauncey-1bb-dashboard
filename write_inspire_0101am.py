# Write inspire.js 2027-01-01 AM with Unicode curly apostrophes (verified convention, no escaping)
from pathlib import Path

A = '\u2019'
EN = '\u2013'
DASH = '\u2014'
Q = '\u201c'
Q2 = '\u201d'
ARROW = '\u2192'
MULT = '\u00d7'
GE = '\u2265'

content = f'''// Daily inspiration brief — study → imitate → tweak (AM edition, 7:00a ET)
// Generated 2027-01-01 morning by Chauncey. Provenance: lookalike stats = PUBLIC_PROXY (TokScript public API ~7:05a ET pull, saved as am_look_0101.json — all 5 profiles ok: liamottley 12, rowancheung 12, bedroskeuilian 12, davidmeltzer 12, gerardadams 12; transcripts am_tr_0101.json + am_tr_0101_rowan.json). Founder stats = OFFICIAL_API (Zernio REST ~7:03a ET, raw/am_zern_0101.json, window 12-27→1-1 overlay on posts_all.csv 12-31 6:31a snapshot; every median/ratio/count quoted computed by script this run, am_calc_0101.py). Pre-deploy harness run from /private/tmp. All posts pending human approval.
window.INSPIRE = {{
  date: '2027-01-01 (AM)',
  drey: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhgojloR3LX/',
      who: 'davidmeltzer',
      views: 61650,
      comments: 13,
      why: 'THE 21{MULT} OUTLIER PAIR: Meltzer{A}h December looks like his 9a/6p treadmill {DASH} ten reels inside 2,251{EN}6,202v, median 2,922.5 {DASH} except BOTH 12-28 reels broke out to 61,650v/13c and 62,489v/8c, each 21x his Dec median. Same skeleton both times: ~24s (transcript-verified 23.98s and 23.72s), year-end reflection in coach register {DASH} the 6p one is {Q}we expect progress to be apparent almost instantaneously… if we can manage the emotional attachment to outcomes, you{A}d get rid of 100% of the anxiety{Q2}; the 9a is {Q}if all you{A}re worried about is keeping what you have, you{A}re going to end up with nothing{Q2} (scarcity {ARROW} abundance). Calendar reflection + one belief shift + a calm law at the end. It is a New Year{A}s timing effect you can borrow today, and it landed on his account with a follower base barely 2x the size of the December series you are running.'
    }},
    tweak: 'THE TWEAK {DASH} TODAY, Jan 1, first 2027 window, 10a{EN}12p ET: the ANSWER reel, ninth straight brief {DASH} and the New Year{A}s mirror is wide open after last night{A}s hat trick: the 11:04a question reel matured to 313v/0c at 20.3h (2.30x, #7 of 25, comments leg at 0 of 1, formal 11:04a TODAY); the 8:03p GRILL question reel {Q}this grill takes 40 minutes to cook anything. whats the worst thing u ever bought?{Q2} read 591v/0c/0l at 11.3h {DASH} your fastest-ever start, beating day 5{A}s 545v at 7.1h and day 6{A}s 275v at 7.0h, already #6 of 25 (4.35x the Dec reels median 136, n=25); and the 10:25p {Q}Thank you guys for a great year{Q2} reel drew 3c/13l in 8.9h on just 176v {DASH} your FIRST three-comment reel since the series began (8 prior series reels: 2/2/5/1/2/0/0/0c). Take the grill question and ANSWER it on camera: {Q}here{A}s what I actually did about it{Q2} {DASH} the decision or system built instead [verified detail], one plain analogy, question at the end, no takeaway. If dark: the answer ships Jan 2, and the thank-you reel{A}s comment pull says run a follow-up static that names the room [verified moment].',
    }},
    postIdeas: [
      'JAN 1 10a{EN}12p: the ANSWER reel (above) {DASH} the December series is the entire top 5 (1,811/1,768/1,059/970/740v) and holds 15 of 16 Dec reel comments while 17 teaching reels drew 1 combined, max 261v, median 118. The answer is the only untested leg, and Meltzer{A}s 21x pair shows year-end reflection carrying far past baseline.',
      'Comment depth over comment count: your thank-you reel just did 3c on 176v {DASH} 1 comment per 59 views vs the dating reel{A}s 2c on 1,811v (1 per 906). Personal warmth converts the small audience deepest; keep one warm, non-question post per week through January.',
      'Formal marks: the 12-31 11:04a question reel {GE}1 comment AND >136 views @48h {DASH} formal 11:04a TODAY (313v/0c now, views leg met); the 8:03p grill reel {GE}1 comment AND >136 views @48h, formal 1-2 8:03p ET (591v/0c now); answer reel (if shipped today): {GE}2 comments AND >136 views @48h. If the grill reel hits a comment by 8:03p tomorrow, both Dec 31 legs pass.'
    ]
  }},
  kevin: {{
    reel: {{
      url: 'https://www.instagram.com/reel/DhgojloR3LX/',
      who: 'davidmeltzer',
      views: 61650,
      comments: 13,
      why: 'SAME 21{MULT} PAIR, READ FOR KEVIN{A}S LANE: both 12-28 Meltzer reels (61,650v/13c and 62,489v/8c = 21x his Dec median 2,922.5) are calm-coach year-end reflection {DASH} ~24s, transcript-verified: the 6p is {Q}No business is where they want to be… manage the emotional attachment to outcomes{Q2}; the 9a is {Q}when you live out of fear of losing what you have, you stop looking for opportunities to grow{Q2}. No hook, no volume, no editing {DASH} one belief shift delivered quietly. The calendar gave the pair 21x; the register is the same one your best reels run (identity: 2,998v and 2,432v are your two Dec best, 2,458v other). One day before the year turns is when that register is at peak pull {DASH} and today is that day.'
    }},
    tweak: 'THE TWEAK {DASH} TODAY, Jan 1: your New Year{A}s post already shipped at 5:14p yesterday {DASH} the surrender year-review reel {Q}This year has been a year of surrender… I let go and allowed God to work through me{Q2} {DASH} and it is the right reel at the right time: 651v/2c/43l at 14.1h, 1.08x the reels median 601.5 (n=20), with 43 LIKES = your 3rd-highest reel of December and #3-of-20 by likes (median 11.5) {DASH} 3.7x the likes median on a views-median reel. The 2 comments already tie your 3rd-best reel comment count of the month. Verdict 1-2 5:14p: {GE}1 comment @48h, met. The 7:47p follow-on artist reel ({Q}The artist who never ships isn{A}t an artist they are a fantasist{Q2}) read 252v/0c at 11.5h {DASH} 0.42x, verdict 1-2 7:47p. TODAY{A}S ONE MOVE: the New Year{A}s STANDARDS post, fifth straight brief {DASH} {Q}The standard I{A}m holding the room to in 2027{Q2} + one real 2026 room moment [verified clip] + quiet line pointing at the Jan 8 happy hour. If the camera stays off: people-in-frame photo carousel {DASH} 14 of 26 Dec statics drew comments vs 6 of 20 reels; your top statics are people photos (13,499v/12c, 5,450v, 5,190v).',
    }},
    postIdeas: [
      'JAN 1: the standards post (above) {DASH} the identity register owns your lane{A}s top slots (identity reels 2,998v and 2,432v are your two best of December) and 14 of 26 Dec statics drew comments vs 6 of 20 reels. Meltzer{A}s quiet-register pair just did 21x his baseline on exactly this calendar day.',
      'Double down on the happy-hour funnel while the New Year{A}s window is open: 1,296v/4c/25l on the club recap and the surrender reel{A}s 43 likes say the room is leaning in {DASH} every post through Jan 8 ends pointed at the room (free happy hour, Fri Jan 8, 4{EN}6p, Central Park downtown St. Pete, DM me HAPPY HOUR).',
      'Formal marks: the 12-30 happy-hour static >1,611 @48h {DASH} formal TODAY 3:31p ET (942v/0c/8l now, trending miss, verdict logged either way); the surrender reel {GE}1 comment @48h (met, 2c now); the artist reel {GE}1 comment AND >601.5 views @48h, formal 1-2 7:47p ET; the Jan 1 standards post: >1,556.5 views AND {GE}2 comments @48h (either format).'
    ]
  }},
  note: 'AM EDITION 2027-01-01 (~7:05a ET: TokScript 5/5, Zernio 2/2). DREY: shipped THREE reels on New Year{A}s Eve after the 6p pull {DASH} the 11:04a question matured 313v/0c (2.30x, formal 11:04a today), the 8:03p GRILL question is his fastest start ever (591v at 11.3h, 4.35x, #6 of 25, beating day 5{A}s 545v and day 6{A}s 275v at the same age), and the 10:25p thank-you drew 3c/13l in 8.9h on 176v {DASH} his first 3-comment reel of the series (1 comment per 59 views vs the dating reel{A}s 1 per 906). Today: the ANSWER reel, ninth straight brief. KEVIN: shipped TWO evening reels after the 6p pull {DASH} the 5:14p surrender year-review is the right register at the right time (651v/2c/43l at 14.1h, 1.08x, 43 likes = 3rd-highest reel of Dec, 3.7x the likes median, comment leg already met) and the 7:47p artist reel 252v/0c (young, verdict 1-2 7:47p). The 12-31 9a 1BB recap static 1,296v/4c/25l (0.83x, comments leg met, views formal was 9a today {DASH} missed 1,540, room responds even below median). Happy-hour static formal TODAY 3:31p: >1,611 (942v now, trending miss). SCAN (PUBLIC_PROXY): MELTZER 21x OUTLIER PAIR {DASH} both 12-28 reels (61,650v/13c, 62,489v/8c) broke out of his 2,251{EN}6,202v treadmill (Dec median 2,922.5, n=10): ~24s transcript-verified year-end reflection, the only engine-scale reels in his window; his NYE 6p reel matured 38 {ARROW} 1,505v/4c (0.5x, register day not slot day). Bedros{A} origin-law FINAL: 564,350v/204c = 1.61x his window median 351,288, #2 of 12, +963v overnight (plateau); his guest reel finished 8,513v/6c = 2.4% of baseline {DASH} guests never ride the engine. Gerard{A} year-review FINAL: 88,911v/48c = 0.86x median 103,368, +259v overnight (plateaued, band basement). Rowan{A}s Dec best is a 66.2s robot-mountain-bike spectacle clip (318,798v, transcript-pulled) {DASH} AI-news spectacle lane, the contrast profile doing contrast things. Liam dark 13.8 days; Rowan dark 10.9 days; Gerard dark 1.6d. Founder stats OFFICIAL_API; every median/ratio/count computed by script this run (am_calc_0101.py). All posts pending human approval.'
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

