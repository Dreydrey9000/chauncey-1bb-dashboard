#!/usr/bin/env python3
"""Exact ratios quoted in the 2026-11-30 AM brief — every one printed here."""
# Ground: room median 1007.0 n=8; ai_systems median 195.0 n=48 (drey_ig, feed-only, all-time)
print('drey room/ai_systems =', repr(round(1007.0 / 195.0, 2)), 'x')
# Kevin all-time statics 1984.0 n=69 / reels 857.0 n=64; last30 statics 1780.0 n=18 / reels 1172.5 n=12
print('kevin statics/reels all-time =', repr(round(1984.0 / 857.0, 2)), 'x')
print('kevin statics/reels last30 =', repr(round(1780.0 / 1172.5, 2)), 'x')
# Kevin volleyball room reel 7516 vs last30 reels median 1172.5
print('kevin volleyball vs last30 reel median =', repr(round(7516 / 1172.5, 2)), 'x')
# Rowan like rates (this run): 11-18 5459/122522, 11-23 1904/95338
print('rowan 11-18 like rate =', repr(round(5459 / 122522 * 100, 2)), '%')
print('rowan 11-23 like rate =', repr(round(1904 / 95338 * 100, 2)), '%')
# Bedros newest vs median
print('bedros 11-29 vs 12-reel median =', repr(round(213291 / 200854.0, 2)), 'x')
# Gerard band check
g = [152866, 135569, 128655, 2131, 128368, 105518, 111248, 123723, 130146, 98746, 136712, 8874]
band = [v for v in g if 98000 <= v <= 158000]
print('gerard in 98k-158k band:', len(band), 'of', len(g))
# Drey top2 vs reels median
print('drey top2 avg vs reels median all-time =', repr(round(((2746 + 2731) / 2) / 152.0, 1)), 'x')
# Drey 30d reels median vs statics
print('drey last30 statics/reels =', repr(round(363.0 / 146.0, 2)), 'x (statics n=3, small)')
# Rowan last 9 reels median (excluding 3 pre-Oct virals)
r9 = [29634, 18813, 45109, 76573, 95338, 68855, 36560, 18347, 122522]
import statistics
print('rowan last-9 median =', repr(statistics.median(r9)))
