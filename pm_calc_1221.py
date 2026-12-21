# PM 2026-12-21 medians + beat/miss verdicts + lookalike numbers (script-computed only)
# Ground truth: raw/pm_pull_1221.json (founder, fresh) + posts_all.csv (12-21 6:52a) + pm_look_1221.json + am_look_1221.json (prior reads)
import csv, json, statistics, datetime, zoneinfo

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard'
et = zoneinfo.ZoneInfo('America/New_York')
now = datetime.datetime.now(et)
now_utc = datetime.datetime.now(datetime.timezone.utc)
print(f"NOW ET {now.isoformat()} / UTC {now_utc.isoformat()}")

csv_rows = list(csv.DictReader(open(f'{D}/posts_all.csv')))
def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

# ---------- FOUNDER FRESH PULL ----------
fresh = json.load(open(f'{D}/raw/pm_pull_1221.json'))
posts = fresh['postlevel']
founder = {}
for acc in ('drey_ig', 'kevin_ig'):
    rows = []
    for p in (posts.get(acc, {}).get('posts') or []):
        a = p.get('analytics') or {}
        rows.append({
            'ts': p.get('publishedAt'), 'url': p.get('platformPostUrl'),
            'views': fnum(a.get('views')), 'likes': fnum(a.get('likes')), 'comments': fnum(a.get('comments')),
            'caption': str(p.get('content') or ''),
        })
    founder[acc] = rows
    print(f"\n=== {acc}: {len(rows)} posts 12-18..12-21 (fresh {now_utc.strftime('%H:%M')} UTC) ===")
    for r in rows:
        kind = 'reel' if '/reel/' in str(r['url']) else ('story' if '/stories/' in str(r['url']) else 'static')
        print(f"  {r['ts']} {kind:6} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")

# ---------- CSV-BASED MEDIANS (this snapshot) ----------
def feed_rows(acc):
    out = []
    for r in csv_rows:
        if r['account'] == acc and r['url'] and '/stories/' not in r['url'] and r['url'].strip():
            v = fnum(r['views'])
            if v is not None:
                out.append(r)
    return out

def med(vals, n=None):
    vs = sorted([v for v in vals if v is not None])
    if not vs:
        return None, 0
    return statistics.median(vs), len(vs)

# overlay fresh values onto CSV rows by URL (for dec medians + streaks)
overlay = {}
for acc, rows in founder.items():
    for r in rows:
        overlay[r['url']] = (r['views'], r['likes'], r['comments'])

print("\n=== MEDIANS (posts_all.csv 12-21 6:52a, fresh-pull overlay) ===")
mstats = {}
for acc in ('drey_ig', 'kevin_ig'):
    rows = feed_rows(acc)
    # overlay
    for r in rows:
        if r['url'] in overlay:
            v, l, c = overlay[r['url']]
            r['views'], r['comments'] = str(v), str(c)
    reel_v = [fnum(r['views']) for r in rows if r['is_reel'] == 'True' and r['date'] >= '2026-12-01']
    stat_v = [fnum(r['views']) for r in rows if r['is_reel'] == 'False' and r['date'] >= '2026-12-01']
    mr, nr = med(reel_v)
    ms, ns = med(stat_v)
    mstats[acc] = {'reel_med': mr, 'reel_n': nr, 'static_med': ms, 'static_n': ns}
    print(f"{acc}: Dec reels median {mr} (n={nr}) | Dec statics median {ms} (n={ns})")

# all-history statics median for Drey (feed statics)
for acc in ('drey_ig',):
    rows = [r for r in feed_rows(acc) if r['is_reel'] == 'False']
    vall = [fnum(r['views']) for r in rows]
    ma, na = med(vall)
    print(f"drey_ig all-history statics median {ma} (n={na})")

# ---------- TODAY'S FOUNDER POSTS + VERDICTS ----------
print("\n=== TODAY 12-21 (ET) FOUNDER POSTS ===")
today = '2026-12-21'
verdicts = {}
for acc in ('drey_ig', 'kevin_ig'):
    today_posts = [r for r in founder[acc] if str(r['ts']).startswith(today)]
    # also CSV rows dated today (may be stale)
    csv_today = [r for r in feed_rows(acc) if r['date'] == today]
    print(f"{acc}: fresh-pull today: {len(today_posts)} | csv today: {len(csv_today)}")
    for r in today_posts:
        kind = 'reel' if '/reel/' in str(r['url']) else ('story' if '/stories/' in str(r['url']) else 'static')
        print(f"  {r['ts']} {kind} v={r['views']} l={r['likes']} c={r['comments']}")
    verdicts[acc] = {'fresh': today_posts, 'csv': csv_today}

# Kevin today static beat/miss vs Dec statics median
k_today = [r for r in verdicts['kevin_ig']['fresh'] if '/stories/' not in str(r['url'])]
if k_today:
    t = k_today[0]
    base = mstats['kevin_ig']['static_med']
    ratio = t['views'] / base if base else None
    print(f"\nKEVIN VERDICT: today's static {t['views']}v vs Dec statics median {base} = {ratio:.2f}x -> {'BEAT' if ratio and ratio>1 else 'MISS'}")

# Drey: last feed post date from CSV (union fresh)
drey_feed = [r for r in feed_rows('drey_ig')]
drey_feed.sort(key=lambda r: r['date'])
last = drey_feed[-1]
print(f"\nDREY LAST FEED POST: {last['ts']} ({last['date']}) v={overlay.get(last['url'], (last['views'],0,0))[0]} {last['url']}")
dark_days = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(last['date'])).days
print(f"DREY DARK DAYS since last feed post: {dark_days}")

# Kevin 12-20 reading reel DhLSIfqxzSg verdict vs Dec reels median (AM called it young)
r20 = [r for r in founder['kevin_ig'] if 'DhLSIfqxzSg' in str(r['url'])]
if r20:
    t = r20[0]
    base = mstats['kevin_ig']['reel_med']
    print(f"KEVIN 12-20 reading reel now: {t['views']}v vs Dec reels median {base} = {t['views']/base:.2f}x")

# Kevin 12-19 recap reel matured value
r19 = [r for r in founder['kevin_ig'] if 'DhJFpqjya-L' in str(r['url'])]
if r19:
    print(f"KEVIN 12-19 recap reel now: {r19[0]['views']}v {r19[0]['likes']}l {r19[0]['comments']}c")

# ---------- LOOKALIKES ----------
print("\n=== LOOKALIKES (pm_look_1221.json, this run) ===")
lk = json.load(open(f'{D}/pm_look_1221.json'))
am_lk = json.load(open(f'{D}/am_look_1221.json'))
for who in ('rowancheung', 'gerardadams', 'bedroskeuilian'):
    rows = lk[who]['rows']
    # prior reads for cross-run deltas
    prior = None
    if who in am_lk:
        prior = {r['url']: r for r in am_lk[who].get('rows', [])}
    print(f"\n{who}:")
    views_all = [fnum(r['views']) for r in rows if fnum(r['views']) not in (None, 0)]
    m, n = med(views_all)
    # other-11 median for the newest reel if posted today
    newest = rows[0]
    others = [fnum(r['views']) for r in rows[1:] if fnum(r['views']) not in (None, 0)]
    mo, no = med(others)
    print(f"  all-12 median {m} (n={n}) | other-11 median {mo} (n={no})")
    print(f"  newest: {newest['date'][:16]} v={newest['views']} l={newest['likes']} c={newest['comments']} {newest['url']}")
    if prior and newest['url'] in prior:
        pv = fnum(prior[newest['url']]['views'])
        print(f"    prior(AM 7:06a) v={pv}")
    # any post dated today
    today_rows = [r for r in rows if str(r['date']).startswith('2026-12-21')]
    print(f"  posted today: {len(today_rows)}")
    for r in today_rows:
        ratio = fnum(r['views']) / mo if mo else None
        print(f"    {r['date'][:16]} v={r['views']} l={r['likes']} c={r['comments']} ratio_vs_other11={f'{ratio:.2f}x' if ratio else 'n/a'} {r['url']}")

# Bedros 12-20 23:42 analogy reel matured value (AM pick)
b = lk['bedroskeuilian']['rows']
target = [r for r in b if 'DhMGykmstiW' in r['url']]
if target:
    t = target[0]
    am_v = None
    if 'bedroskeuilian' in am_lk:
        for r in am_lk['bedroskeuilian'].get('rows', []):
            if 'DhMGykmstiW' in r['url']:
                am_v = fnum(r['views'])
    print(f"\nBEDROS 12-20 analogy reel (AM pick): now v={t['views']} c={t['comments']} (AM 7:06a read 213,239v/31c -> +{((fnum(t['views'])-am_v)/am_v*100):.0f}% in ~13h)")
    mo = med([fnum(r['views']) for r in b if 'DhMGykmstiW' not in r['url'] and fnum(r['views']) not in (None,0)])[0]
    print(f"  vs his other-11 median {mo} = {fnum(t['views'])/mo:.2f}x")

# Meltzer + Liam from AM pull (evening re-read via prior values only — not re-pulled this run)
print("\n=== AM-only profiles (not re-pulled PM; cite AM values as ~7a ET reads) ===")
for who in ('liamottley', 'davidmeltzer'):
    rows = am_lk[who].get('rows', [])
    print(f"{who}: newest {rows[0]['date'][:16]} v={rows[0]['views']} c={rows[0]['comments']} {rows[0]['url']}" if rows else f"{who}: none")

json.dump({'now': now.isoformat(), 'mstats': mstats, 'verdicts': {k: {'fresh': v['fresh']} for k, v in verdicts.items()}, 'drey_dark_days': dark_days}, open(f'{D}/pm_ctx_1221.json', 'w'), default=str)
print("\nsaved pm_ctx_1221.json")
