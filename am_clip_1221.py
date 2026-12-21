# AM 2026-12-21: verify the 6s micro-clip lane rows (captions + counts) before finalizing the note
import csv

CSV = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
rows = list(csv.DictReader(open(CSV)))

for r in rows:
    if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and r['dur_s'] and float(r['dur_s']) == 6.0 and r['date'] >= '2026-12-01':
        print('---', r['ts'], 'v=', r['views'], 'c=', r['comments'], 'theme=', r['theme'])
        print('    caption len:', len(r['content'].strip()), '| first 160:', repr(r['content'][:160]))
        print('    url:', r['url'])

# count consecutive 6s-clip misses (most recent first among Dec reels)
dec_reels = sorted([r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True'
                    and r['date'] >= '2026-12-01' and r['content'].strip() and '/stories/' not in r['url']],
                   key=lambda x: x['ts'])
print('\nlast 3 Kevin Dec reels:')
for r in dec_reels[-3:]:
    print(f"   {r['ts'][:16]} v={r['views']} c={r['comments']} dur={r['dur_s']} theme={r['theme']}")
