# Evening inspire-brief stats for 2026-11-29 PM (this run only).
# Computes quoted numbers from posts_all.csv. Feed posts only (no stories).
import csv, statistics, sys
from collections import defaultdict

CSV = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv'
TODAY = '2026-11-29'
RECENT_FROM = '2026-10-30'  # last 30 days of data

rows = []
with open(CSV, newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if '/stories/' in (r.get('url') or '') or (r.get('content') or '').strip() == '':
            continue  # feed only
        rows.append(r)

print("feed rows:", len(rows))

def is_num(x):
    try:
        float(x); return True
    except (TypeError, ValueError):
        return False

def med(vals):
    return statistics.median(vals) if vals else None

by_acct = defaultdict(list)
for r in rows:
    by_acct[r['account']].append(r)

# --- Today's posts per founder account ---
for acct in ('drey_ig', 'drey_tt', 'kevin_ig', 'kevin_tt'):
    posts = [r for r in by_acct[acct] if r['date'] == TODAY]
    print(f"\n--- {acct} TODAY ({TODAY}): {len(posts)} post(s) ---")
    for p in posts:
        print("url:", p['url'])
        print("views:", p['views'], "reach:", p['reach'], "likes:", p['likes'],
              "comments:", p['comments'], "saves:", p['saves'], "shares:", p['shares'])
        print("theme:", p['theme'], "is_reel:", p['is_reel'], "dur_s:", p['dur_s'],
              "watch_ms:", p['watch_ms'], "er:", p['er'])
        print("caption[:200]:", (p['content'] or '').replace('\n', ' ')[:200])

# --- Medians: all-time and last-30d (feed only), exact values (no int truncation) ---
print("\n=== medians (exact) ===")
for acct in sorted(by_acct):
    all_v = [float(r['views']) for r in by_acct[acct] if is_num(r['views'])]
    rec = [float(r['views']) for r in by_acct[acct] if r['date'] >= RECENT_FROM and is_num(r['views'])]
    print(f"{acct}: all-time median views = {med(all_v)!r} (n={len(all_v)}); "
          f"since {RECENT_FROM} median = {med(rec)!r} (n={len(rec)})")

# --- Drey: confession/room vs AI-tool content (verify anchor numbers) ---
d = by_acct['drey_ig']
conf_room = [float(r['views']) for r in d if r['theme'] in ('confession', 'room') and is_num(r['views'])]
ai_sys = [float(r['views']) for r in d if r['theme'] == 'ai_systems' and is_num(r['views'])]
print(f"\ndrey_ig confession/room: median={med(conf_room)!r} (n={len(conf_room)})")
print(f"drey_ig ai_systems: median={med(ai_sys)!r} (n={len(ai_sys)})")

# --- Kevin: statics vs reels (feed only) ---
k = by_acct['kevin_ig']
statics = [float(r['views']) for r in k if r['is_reel'] == 'False' and is_num(r['views'])]
reels = [float(r['views']) for r in k if r['is_reel'] == 'True' and is_num(r['views'])]
print(f"kevin_ig statics: median={med(statics)!r} (n={len(statics)})")
print(f"kevin_ig reels: median={med(reels)!r} (n={len(reels)})")

# Kevin reel completion (watch_ms / (dur_s*1000)) where both present
comp = []
for r in k:
    if r['is_reel'] == 'True' and is_num(r['watch_ms']) and is_num(r['dur_s']) and float(r['dur_s']) > 0:
        comp.append(float(r['watch_ms']) / (float(r['dur_s']) * 1000.0))
print(f"kevin_ig reel completion: median={med(comp)!r} (n={len(comp)})")

# Kevin top themes by median views (recent window)
theme_med = {}
for theme in set(r['theme'] for r in k):
    vals = [float(r['views']) for r in k if r['theme'] == theme and is_num(r['views'])]
    if len(vals) >= 3:
        theme_med[theme] = (med(vals), len(vals))
print("\nkevin_ig theme medians (n>=3):")
for t, (m, n) in sorted(theme_med.items(), key=lambda x: -x[1][0]):
    print(f"  {t}: {m!r} (n={n})")

# Drey top themes by median views
theme_med_d = {}
for theme in set(r['theme'] for r in d):
    vals = [float(r['views']) for r in d if r['theme'] == theme and is_num(r['views'])]
    if len(vals) >= 3:
        theme_med_d[theme] = (med(vals), len(vals))
print("\ndrey_ig theme medians (n>=3):")
for t, (m, n) in sorted(theme_med_d.items(), key=lambda x: -x[1][0]):
    print(f"  {t}: {m!r} (n={n})")

# --- Last 5 distinct dates per founder (posting cadence) ---
for acct in ('drey_ig', 'kevin_ig', 'drey_tt', 'kevin_tt'):
    ds = sorted(set(r['date'] for r in by_acct[acct]))
    print(f"\n{acct} last 5 posting dates: {ds[-5:]}")
