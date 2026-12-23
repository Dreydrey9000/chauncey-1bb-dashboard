#!/usr/bin/env python3
# Fix two factual slips in the just-appended 2026-12-23 PM rows (dark-day count, static-comment gap)
path = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md'
src = open(path).read()

old1 = 'Thursday 11a (9th straight dark day Wednesday — feed dark since 12-15; 4 stories Wednesday with 4 total comments but zero feed posts):'
new1 = 'Thursday 11a (9th straight dark day coming — Wednesday ended as the 8th, feed dark since 12-15; 4 stories Wednesday with 4 total story comments, zero feed posts):'
assert src.count(old1) == 1, 'old1 not unique/found'
src = src.replace(old1, new1)

old2 = 'BUT the first Dec comment on a static in 6 posts and it is a CONFESSION'
new2 = 'BUT the first static comment in 4 posts (since the 12-19 8c confession / 4c Out west) and it is a CONFESSION'
assert src.count(old2) == 1, 'old2 not unique/found'
src = src.replace(old2, new2)

open(path, 'w').write(src)
print('fixed; total ^| 2026 rows still:', src.count('\n| 2026'))
