# PM 2026-12-23 calc: every number quoted in the evening brief, computed from THIS run's pulls
import json, csv, statistics, datetime, collections

D = '/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/'
TODAY = '2026-12-23'
# ET clock at write time
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
print('now ET:', now.isoformat())

pm_look = json.load(open(D + 'pm_look_1223.json'))
am_look = json.load(open(D + 'am_look_1223.json'))
pm_z = json.load(open(D + 'pm_zernio_1223.json'))
rows = list(csv.DictReader(open(D + 'posts_all.csv')))

# ---------- 1. Lookalike deltas AM->PM for the SAME urls ----------
print('\n=== LOOKALIKE DELTAS (AM pull ~7:03a vs PM pull ~6:0xp ET) ===')
for user in ('bedroskeuilian', 'liamottley', 'gerardadams'):
    pm_rows = {r['url']: r for r in pm_look[user].get('rows', [])}
    am_rows = {r['url']: r for r in am_look[user].get('rows', [])}
    print(f'--- {user}')
    for url, pmr in pm_rows.items():
        amr = am_rows.get(url)
        if not amr:
            print(f"  NEW {pmr['date'][:19]} v={pmr['views']} l={pmr['likes']} c={pmr['comments']} {url}")
            continue
        dv = (pmr['views'] or 0) - (amr['views'] or 0)
        dc = (pmr['comments'] or 0) - (amr['comments'] or 0)
        if abs(dv) > 1000 or abs(dc) >= 1:
            print(f"  {pmr['date'][:10]} v {amr['views']}->{pmr['views']} (+{dv}) c {amr['comments']}->{pmr['comments']} (+{dc}) {url}")

# ---------- 2. Bedros conviction reel maturation (the AM hero) ----------
conv_url = 'https://www.instagram.com/reel/DhQ8cgDMKOb/'
amr = [r for r in am_look['bedroskeuilian']['rows'] if r['url'] == conv_url][0]
pmr = [r for r in pm_look['bedroskeuilian']['rows'] if r['url'] == conv_url][0]
print('\n=== BEDROS 12-22 conviction (DhQ8cgDMKOb) ===')
print('AM :', amr['views'], 'v /', amr['likes'], 'l /', amr['comments'], 'c')
print('PM :', pmr['views'], 'v /', pmr['likes'], 'l /', pmr['comments'], 'c')
# age at PM pull: posted 2026-12-22T20:48Z = 3:48p ET 12-22
post_dt = datetime.datetime(2026, 12, 22, 20, 48, tzinfo=datetime.timezone.utc)
age_h = (now - post_dt).total_seconds() / 3600
print(f'age at write: {age_h:.1f}h')
others = [r for r in pm_look['bedroskeuilian']['rows'] if r['url'] != conv_url]
vals = sorted(float(r['views']) for r in others if r['views'])
med_other = statistics.median(vals)
print(f'his other-11 Dec median: {med_other!r} (n={len(vals)})')
print('ratio:', round(float(pmr['views']) / med_other, 2))

# new reel (12-23 00:34Z = 7:34p ET 12-22): AM vs PM
new_url = 'https://www.instagram.com/reel/DhRWeJAO4Ie/'
amn = [r for r in am_look['bedroskeuilian']['rows'] if r['url'] == new_url][0]
pmn = [r for r in pm_look['bedroskeuilian']['rows'] if r['url'] == new_url][0]
post_dt2 = datetime.datetime(2026, 12, 23, 0, 34, tzinfo=datetime.timezone.utc)
age2 = (now - post_dt2).total_seconds() / 3600
print(f'\n=== BEDROS new reel DhRWeJAO4Ie age {age2:.1f}h ===')
print('AM :', amn['views'], 'v /', amn['likes'], 'l /', amn['comments'], 'c')
print('PM :', pmn['views'], 'v /', pmn['likes'], 'l /', pmn['comments'], 'c')
print('overnight total growth vs AM:', float(pmn['views']) - float(amn['views']))

# ---------- 3. Gerard: fresh reel today + room reel compounding ----------
ger_new_url = 'https://www.instagram.com/reel/DhTNtHoh3-n/'
print('\n=== GERARD fresh 12-23 reel (DhTNtHoh3-n, posted 17:56Z = 12:56p ET) ===')
gpm = pm_look['gerardadams']['rows'][0]
age3 = (now - datetime.datetime(2026, 12, 23, 17, 56, tzinfo=datetime.timezone.utc)).total_seconds() / 3600
print(f"v={gpm['views']} c={gpm['comments']} age {age3:.1f}h (young)")
room_url = 'https://www.instagram.com/reel/DhN7c9ahtkE/'
gpm_room = [r for r in pm_look['gerardadams']['rows'] if r['url'] == room_url][0]
gam_room = [r for r in am_look['gerardadams']['rows'] if r['url'] == room_url][0]
gpm_look1222 = json.load(open(D + 'pm_look_1222.json'))
gp1222 = [r for r in gpm_look1222['gerardadams']['rows'] if r['url'] == room_url]
print('=== GERARD room reel (DhN7c9ahtkE) ===')
print('1222 6:40p:', gp1222[0]['views'], 'v /', gp1222[0]['comments'], 'c (prior pull on disk)')
print('AM   :', gam_room['views'], 'v /', gam_room['comments'], 'c')
print('PM   :', gpm_room['views'], 'v /', gpm_room['comments'], 'c')
gvals = sorted(float(r['views']) for r in pm_look['gerardadams']['rows'] if r['url'] != room_url and r['views'])
gmed = statistics.median(gvals)
print(f'his other-11 median: {gmed!r} (n={len(gvals)}) | room ratio: {round(float(gpm_room["views"]) / gmed, 2)}')

# ---------- 4. Liam goodbye (Kevin-lane compounding proof) ----------
l_url = 'https://www.instagram.com/reel/DhGMBB1Njhl/'
lam = [r for r in am_look['liamottley']['rows'] if r['url'] == l_url][0]
lpm = [r for r in pm_look['liamottley']['rows'] if r['url'] == l_url][0]
print('\n=== LIAM goodbye (DhGMBB1Njhl) ===')
print('AM :', lam['views'], 'v /', lam['comments'], 'c')
print('PM :', lpm['views'], 'v /', lpm['comments'], 'c')
other_dec = [r for r in pm_look['liamottley']['rows'] if r['url'] != l_url and r['date'] >= '2026-12-01']
print('his other Dec reels:', [(r['date'][:10], r['views']) for r in other_dec])

# ---------- 5. FOUNDER data: fresh overlay on CSV ----------
print('\n=== FOUNDER TODAY (2026-12-23, Zernio PM pull) ===')
for acct in ('drey_ig', 'kevin_ig'):
    for p in pm_z[acct]['posts']:
        if (p.get('publishedAt') or '').startswith(TODAY):
            print(acct, p['publishedAt'], p['url'])
            print('   v', p['views'], 'l', p['likes'], 'c', p['comments'], 'reach', p['reach'])
            print('   caption[:160]:', p['content'][:160].replace('\n', ' '))

# Kevin today's static vs medians
kev_today = [p for p in pm_z['kevin_ig']['posts'] if (p.get('publishedAt') or '').startswith(TODAY) and '/p/' in p['url']]
if kev_today:
    kt = kev_today[0]
    print('\n=== KEVIN today static medians check ===')
    dec_s = [float(r['views']) for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/p/' in r['url'] and r['views']]
    print('Dec statics median (CSV 6:31a snapshot):', statistics.median(dec_s), 'n=', len(dec_s))
    # all-history
    all_s = [float(r['views']) for r in rows if r['account'] == 'kevin_ig' and '/p/' in r['url'] and r['views']]
    print('All-time statics median:', statistics.median(all_s), 'n=', len(all_s))
    print('ratio Dec:', round(float(kt['views']) / statistics.median(dec_s), 2))

# Kevin Dec reels median fresh (for tomorrow's line) + best Dec reels
dec_r = [float(r['views']) for r in rows if r['account'] == 'kevin_ig' and r['is_reel'] == 'True' and r['date'] >= '2026-12-01' and r['views']]
print('\nKevin Dec reels median (CSV snapshot):', statistics.median(dec_r), 'n=', len(dec_r))
# Drey Dec reels median
dec_d = [float(r['views']) for r in rows if r['account'] == 'drey_ig' and r['is_reel'] == 'True' and r['date'] >= '2026-12-01' and r['views']]
print('Drey Dec reels median (CSV snapshot):', statistics.median(dec_d), 'n=', len(dec_d))

# ---------- 6. Drey dark-day streak enumeration ----------
drey_feed = sorted([r for r in rows if r['account'] == 'drey_ig' and '/stories/' not in r['url']], key=lambda r: r['ts'])
last_feed = drey_feed[-1]
print('\nDrey last FEED post:', last_feed['ts'], last_feed['url'], 'v=', last_feed['views'])
drey_stories_today = [p for p in pm_z['drey_ig']['posts'] if (p.get('publishedAt') or '').startswith(TODAY)]
print('Drey stories today:', len(drey_stories_today), [(p['views'], p['comments']) for p in drey_stories_today])
all_comments = [int(p['comments'] or 0) for p in drey_stories_today]
print('Drey story comments today total:', sum(all_comments))

# Kevin text-static vs people-static December split (for tonight's verdict framing)
kev_dec_statics = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01' and '/p/' in r['url']]
print('\n=== Kevin Dec statics (CSV snapshot) ===')
for r in sorted(kev_dec_statics, key=lambda r: r['ts']):
    print(f"  {r['date']} v={r['views']:>5} c={r['comments']:>2} {r['content'][:60].replace(chr(10),' ')}")
