#!/usr/bin/env python3
"""PM 2026-12-11 age math + open-prediction count, using the LIVE ET clock (not the misparsed fetch time)."""
import datetime, re

now = datetime.datetime.now()  # machine local = ET (America/New_York)
print('live clock:', now.strftime('%Y-%m-%d %H:%M:%S %Z'))

def ets(ts):
    t = str(ts).replace('T', ' ').replace('Z', '').strip()
    dt = datetime.datetime.strptime(t[:19], '%Y-%m-%d %H:%M:%S')
    return dt - datetime.timedelta(hours=5)

posts = [
    ('Drey reel #13 (today)', '2026-12-11T16:00:37.000Z', 32, 0),
    ('Kevin faith reel (12-10)', '2026-12-10T16:00:24.000Z', 2619, 0),
    ('Kevin uncertainty reel (12-09)', '2026-12-10T04:37:34.000Z', 581, 0),
    ('Rowan today post', '2026-12-11T18:55:04.000Z', 17295, 4),
    ('Bedros today post', '2026-12-11T15:48:51.000Z', 173966, 35),
    ('Meltzer 9a post', '2026-12-11T14:01:19.000Z', 1353, 1),
    ('Meltzer 6p post', '2026-12-11T23:00:33.000Z', 50, 0),
    ('Rowan 12-08 swing', '2026-12-08T19:19:36.000Z', 321934, 72),
    ('Meltzer gate reel', '2026-12-09T23:00:05.000Z', 1229, 203),
    ('Liam last', '2026-12-04T04:24:51.000Z', 9205, 6),
]
for name, ts, v, c in posts:
    dt = ets(ts)
    age = (now - dt).total_seconds() / 3600
    print(f'  {name}: posted {dt.strftime("%a %I:%M%p ET")} age={age:.1f}h views={v} com={c}')

# ratios (exact)
print('\nratios:')
print('  drey today vs reels median 139.5:', round(32 / 139.5, 2), 'x')
print('  kevin faith vs reels median 880:', round(2619 / 880, 2), 'x')
print('  kevin faith vs statics median 1769:', round(2619 / 1769, 2), 'x')
print('  kevin faith vs identity-reels median 1299:', round(2619 / 1299, 2), 'x')
print('  meltzer gate comment rate:', round(203 / 1229 * 100, 1), '%')
print('  rowan swing vs since-12-01 median 28364:', round(321934 / 28364, 1), 'x')
print('  rowan swing vs next-biggest 49310:', round(321934 / 49310, 2), 'x')
print('  bedros last-12 median: 202802.5; today 173966 = ', round(173966 / 202802.5, 2), 'x at 7.x h')
print('  drey faith-reel delta since 6:31a CSV: 2619 - 2538 =', 2619 - 2538)
print('  rowan swing delta since 7a pull: 321934 - 318375 =', 321934 - 318375, 'views;', 72 - 70, 'comments')
print('  meltzer gate delta since 7a pull: 1229 - 1137 =', 1229 - 1137, 'views;', 203 - 200, 'comments')

# count open (ungraded) predictions
src = open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md').read()
open_sec = src.split('## Open')[1].split('## Graded')[0]
rows = [l for l in open_sec.splitlines() if l.startswith('| 20')]
ungraded = [l for l in rows if '| — |' in l]
print(f'\npredictions: open-table rows={len(rows)}, ungraded (— in graded col)={len(ungraded)}')
