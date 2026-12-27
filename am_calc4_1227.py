# AM 2026-12-27 calc part 4 — the 11-04 room reel claim, precisely
import csv
from pathlib import Path
BASE = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
rows = list(csv.DictReader(open(BASE / 'posts_all.csv')))
for r in rows:
    if r['account'] == 'kevin_ig' and r['date'] == '2026-11-04' and r['is_reel'] == 'True':
        print('11-04 reel: %sv/%sc %s theme=%s' % (r['views'], r['comments'], r['url'], r['theme']))
        print('  caption:', (r['content'] or '')[:150])
