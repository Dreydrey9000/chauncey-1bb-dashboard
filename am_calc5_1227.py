# enumerate meltzer + drey other-Dec-reels comments (exact rows, no eyeballing)
import json
from pathlib import Path
BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
look = json.load(open(BASE / 'am_look_1227.json'))
print('=== MELTZER all 12 rows (this run) ===')
for r in look['davidmeltzer']['rows']:
    print('  %s %sv/%sc %s' % (r['date'], r['views'], r['comments'], r['url'].rsplit('/', 2)[-2]))
recent = [r for r in look['davidmeltzer']['rows'] if r['date'] >= '2026-12-21']
print('rows >= 12-21:', len(recent))
print()
print('=== DREY Dec reels excluding 12-26, comments ===')
import csv
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    if r['account'] == 'drey_ig' and r['is_reel'] == 'True' and r['date'] >= '2026-12-01' and r['url'] != 'https://www.instagram.com/reel/DhavVGvhzX0/' and '/stories/' not in r['url']:
        c = r['comments']
        if c not in ('', '0', None):
            print('  %s %sv/%sc %s | %s' % (r['date'], r['views'], c, r['url'].rsplit('/', 2)[-2], (r['content'] or '')[:70]))
