# Enumerate Kevin's Dec reel rows (median drift check) + Drey Dec reels + Kevin today static full caption
import csv, statistics, json

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
rows = list(csv.DictReader(open(f'{D}/posts_all.csv')))
fresh = json.load(open(f'{D}/raw/pm_pull_1221.json'))
overlay = {}
for acc, pl in fresh['postlevel'].items():
    for p in (pl.get('posts') or []):
        a = p.get('analytics') or {}
        overlay[p.get('platformPostUrl')] = (a.get('views'), a.get('likes'), a.get('comments'))

def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

print('=== KEVIN Dec reels in 12-21 6:52a CSV (enum) ===')
k = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and r['date'] >= '2026-12-01' and '/stories/' not in r['url']]
vals = []
for r in sorted(k, key=lambda r: r['date']):
    v = fnum(r['views'])
    ov = overlay.get(r['url'])
    if ov and ov[0] is not None:
        v = float(ov[0])
    vals.append(v)
    print(f"  {r['date']} {r['ts'][:16]} v={v} c={r['comments']} fresh={'Y' if r['url'] in overlay else 'n'} {r['url']}")
print(f"n={len(vals)} median={statistics.median(vals)}")

print('\n=== KEVIN 12-20 reel in CSV? ===')
print([r['url'] for r in rows if 'DhLSIfqxzSg' in r['url']] or 'NOT in CSV')

print('\n=== DREY Dec reels (enum for median 118 n=17) ===')
d = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] == 'True' and r['date'] >= '2026-12-01' and '/stories/' not in r['url']]
dv = [fnum(r['views']) for r in d]
print(f"n={len(dv)} median={statistics.median(dv)}")
com = [r for r in d if fnum(r['comments'] or 0) > 0]
print(f"Drey Dec reels with comments: {len(com)} -> {[(r['date'], r['views'], r['comments']) for r in com]}")

print('\n=== KEVIN today static full caption ===')
for p in (fresh['postlevel']['kevin_ig'].get('posts') or []):
    if p.get('platformPostUrl') == 'https://www.instagram.com/p/DhNpQLQChzc/':
        print(p.get('content'))
        print('analytics:', p.get('analytics'))
        print('publishedAt:', p.get('publishedAt'))

print('\n=== KEVIN Dec statics (fresh overlay) enum ===')
ks = [r for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'False' and r['date'] >= '2026-12-01' and '/stories/' not in r['url'] and r['url']]
ksv = []
for r in sorted(ks, key=lambda r: r['date']):
    v = fnum(r['views'])
    ov = overlay.get(r['url'])
    if ov and ov[0] is not None:
        v = float(ov[0])
    ksv.append(v)
    print(f"  {r['date']} v={v} {r['url']}")
print(f"n={len(ksv)} median={statistics.median(ksv)}")
# Kevin Dec statics comments count
kc = [(r['date'], r['comments']) for r in ks if fnum(r['comments'] or 0) > 0]
print('Dec statics with comments:', kc)
