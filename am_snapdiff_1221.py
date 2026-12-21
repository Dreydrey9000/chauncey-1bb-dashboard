# AM 2026-12-21: diff Kevin Dec reel populations across CSV snapshots (git history)
import csv, io, subprocess

SNAPS = [
    ('12-19 6:31a', '6d27a03'),
    ('12-20 6:31a', 'eca840b'),
    ('12-21 6:52a', 'ac34f17'),
]

def load(rev):
    out = subprocess.run(['git', 'show', rev + ':posts_all.csv'], capture_output=True, text=True,
                         cwd='/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
    return list(csv.DictReader(io.StringIO(out.stdout)))

for label, rev in SNAPS:
    rows = load(rev)
    reels = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True'
             and r['date'] >= '2026-12-01' and r['content'].strip() and '/stories/' not in r['url']]
    print(f"--- {label} ({rev}): {len(reels)} Kevin Dec reels")
    for r in sorted(reels, key=lambda x: x['ts']):
        print(f"    {r['ts'][:16]} v={r['views']} c={r['comments']} dur={r['dur_s']} {r['url']}")

# Also confirm no Drey Dec reel population change
for label, rev in SNAPS:
    rows = load(rev)
    reels = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] == 'True'
             and r['date'] >= '2026-12-01' and r['content'].strip() and '/stories/' not in r['url']]
    print(f"--- {label}: {len(reels)} Drey Dec reels")
