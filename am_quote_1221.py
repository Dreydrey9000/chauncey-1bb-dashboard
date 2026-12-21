# AM 2026-12-21: compute EVERY quoted number for the brief from THIS run's pulls
import json, statistics

look = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1221.json'))
calc = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_calc_1221.out'))

def num(x):
    if x in (None, '', 'None'):
        return None
    return float(x)

def vals(handle):
    return [num(r['views']) for r in look[handle]['rows'] if num(r['views']) is not None]

print('=== LOOKALIKE (am_look_1221.json, this run) ===')
for h in ('liamottley', 'bedroskeuilian', 'davidmeltzer'):
    v = vals(h)
    print(f"{h}: n={len(v)} views median={statistics.median(v)!r} max={max(v)!r}")
    for r in look[h]['rows'][:4]:
        print(f"   {r['date'][:19]} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")

liam = look['liamottley']['rows']
gb = [r for r in liam if 'DhGMBB1Njhl' in r['url']][0]
liam_rest = [num(r['views']) for r in liam if 'DhGMBB1Njhl' not in r['url'] and num(r['views']) is not None]
print('LIAM goodbye (DhGMBB1Njhl):', gb['views'], 'v', gb['likes'], 'l', gb['comments'], 'c')
print('  vs other-11 median:', repr(statistics.median(liam_rest)), 'n=', len(liam_rest))
print('  ratio views:', round(float(gb['views']) / statistics.median(liam_rest), 2))
print('  ratio comments:', round(float(gb['comments']) / statistics.median([num(r['comments']) for r in liam if 'DhGMBB1Njhl' not in r['url'] and num(r['comments']) is not None]), 2))

bed = look['bedroskeuilian']['rows']
newb = [r for r in bed if 'DhMGykmstiW' in r['url']][0]
bed_rest = [num(r['views']) for r in bed if 'DhMGykmstiW' not in r['url'] and num(r['views']) is not None]
print('\nBEDROS new (DhMGykmstiW, 12-20 23:40 UTC):', newb['views'], 'v', newb['likes'], 'l', newb['comments'], 'c')
print('  other-11 median:', repr(statistics.median(bed_rest)), 'n=', len(bed_rest))
print('  ratio vs other-11 median:', round(float(newb['views']) / statistics.median(bed_rest), 2))
conf = [r for r in bed if 'DhD-1J3yFVH' in r['url']][0]
print('BEDROS 12-17 confession arc (DhD-1J3yFVH):', conf['views'], 'v', conf['comments'], 'c  (520,531 per 12-20 AM commit)')

melt = look['davidmeltzer']['rows']
melt_2026 = [r for r in melt if r['date'] >= '2026']
melt_v = [num(r['views']) for r in melt_2026 if num(r['views']) is not None]
melt_c = [num(r['comments']) for r in melt_2026 if num(r['comments']) is not None]
print('\nMELTZER 2026 rows n=', len(melt_2026), 'median views:', repr(statistics.median(melt_v)), 'median comments:', repr(statistics.median(melt_c)))
m1 = [r for r in melt if 'DhMP5AYKo3p' in r['url']][0]
m2 = [r for r in melt if 'DhLrLvvCjPF' in r['url']][0]
print('MELTZER new 12-20 8p (DhMP5AYKo3p):', m1['views'], 'v', m1['likes'], 'l', m1['comments'], 'c  ratio:', round(float(m1['views']) / statistics.median(melt_v), 2))
print('MELTZER 12-20 2:39p (DhLrLvvCjPF):', m2['views'], 'v', m2['likes'], 'l', m2['comments'], 'c  ratio:', round(float(m2['views']) / statistics.median(melt_v), 2))
room = [r for r in melt if 'Dg_ezr4J8lS' in r['url']][0]
print('MELTZER 12-16 room-standards (Dg_ezr4J8lS):', room['views'], 'v', room['comments'], 'c  (yesterday: 29,208v/22c)')
print('  rank of room among 2026 rows views:', sorted([num(r['views']) for r in melt_2026], reverse=True).index(num(room['views'])) + 1, 'of', len(melt_2026))
newest_sorted = sorted([num(r['views']) for r in melt_2026], reverse=True)
print('  rank of m2 among melt 2026 views:', newest_sorted.index(num(m2['views'])) + 1, 'of', len(melt_2026))
print('  rank of m1 among melt 2026 views:', newest_sorted.index(num(m1['views'])) + 1, 'of', len(melt_2026))

print('\n=== FOUNDER (am_calc_1221.out) ===')
print('Drey Dec reels median:', calc['drey_dec_reels_median'], 'n=', calc['drey_dec_reels_n'], 'comments total:', calc['drey_dec_comments_total'])
print('Drey statics all median:', calc['drey_statics_all_median'], 'n=', calc['drey_statics_all_n'])
print('Drey dark since:', calc['drey_last_feed']['date'], 'stories by date:', calc['drey_stories_by_date'])
print('Kevin Dec reels median:', calc['kevin_dec_reels_median'], 'n=', calc['kevin_dec_reels_n'])
print('Kevin Dec statics median:', calc['kevin_dec_statics_median'], 'n=', calc['kevin_dec_statics_n'])
print('Kevin Dec comments total:', calc['kevin_dec_comments_total'])
print('Kevin 12-19 recap reel (DhJFpqjya-L): 2148v/41l/1c (CSV); yesterday AM 2009, PM 2115, ratio to 535:', round(2148 / calc['kevin_dec_reels_median'], 2))
print('Kevin 12-20 reading reel full:', calc['kevin_1220_reel_full'])

# Kevin comment-getter slice
cg = calc['kevin_dec_comment_getters']
print('Kevin Dec comment getters n=', len(cg))
for r in cg:
    print(f"   {r['date']} reel={r['is_reel']} theme={r['theme']} v={r['views']} c={r['comments']}")
