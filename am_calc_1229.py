# AM 1229: master calc for the brief — every quoted number derived here (CSV + fresh pull overlay)
import csv, json, statistics
from datetime import datetime, timezone, timedelta

ET = timezone(timedelta(hours=-5))
NOW = datetime(2026, 12, 29, 7, 13, 0, tzinfo=ET)  # run clock

rows = list(csv.DictReader(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/posts_all.csv')))
for r in rows:
    r['views'] = int(r['views']) if r['views'] else 0
    r['comments'] = int(r['comments']) if r['comments'] else 0
    r['is_reel'] = r['is_reel'] == 'True'

# fresh overlay from am_zern_1229.json
fresh = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/am_zern_1229.json'))
overlay = {}
for acc in ('drey_ig', 'kevin_ig'):
    for p in fresh['accounts'][acc]['posts']:
        u = (p['url'] or '').split('?')[0]
        overlay[u] = {'views': p['views'] or 0, 'comments': p['comments'] or 0, 'likes': p['likes'] or 0}
for r in rows:
    if r['url'].split('?')[0] in overlay:
        o = overlay[r['url'].split('?')[0]]
        r['views'], r['comments'], r['likes'] = o['views'], o['comments'], o['likes']

def med(x):
    return statistics.median(x) if x else None

def f(m):
    if m is None:
        return 'n/a'
    return repr(m) if isinstance(m, float) else str(m)

# ---- DREY ----
d_dec = [r for r in rows if r['account'] == 'drey_ig' and r['is_reel'] and r['date'] >= '2026-12-01']
d_views = [r['views'] for r in d_dec]
print('DREY Dec reels: n=%d median=%s' % (len(d_dec), f(med(d_views))))
ranked = sorted(d_views, reverse=True)
for r in d_dec:
    print('  %s v=%5d c=%d rank=%d' % (r['date'], r['views'], r['comments'], ranked.index(r['views']) + 1))
c_cook = [r for r in d_dec if 'cook' in r['content'].lower()][0]
c_q = [r for r in d_dec if 'four kids' in r['content'].lower()][0]
c_conf = [r for r in d_dec if 'say yes' in r['content'].lower()][0]
ts_cook = datetime(2026, 12, 28, 16, 7, 43, tzinfo=timezone.utc)
ts_q = datetime(2026, 12, 27, 16, 5, 54, tzinfo=timezone.utc)
ts_conf = datetime(2026, 12, 26, 16, 7, 5, tzinfo=timezone.utc)
now_utc = NOW.astimezone(timezone.utc)
for label, r, ts in [('12-26 confession', c_conf, ts_conf), ('12-27 question', c_q, ts_q), ('12-28 cooking', c_cook, ts_cook)]:
    print('%s: v=%s c=%s likes=%s age=%.1fh rank=%d' % (label, r['views'], r['comments'], r['likes'], (now_utc - ts).total_seconds() / 3600, ranked.index(r['views']) + 1))
n_commented = sum(1 for r in d_dec if r['comments'] > 0)
print('Dec reels with comments: %d of %d' % (n_commented, len(d_dec)))
print('Dec reels total comments: %d' % sum(r['comments'] for r in d_dec))
d_dec1_14 = [r for r in d_dec if r['date'] <= '2026-12-14']
print('Dec 1-14 reels: n=%d median=%s' % (len(d_dec1_14), f(med([r['views'] for r in d_dec1_14]))))

# ---- KEVIN ----
k_dec = [r for r in rows if r['account'] == 'kevin_ig' and r['date'] >= '2026-12-01']
k_statics = [r for r in k_dec if not r['is_reel'] and '/stories/' not in r['url'] and r['content'].strip()]
k_reels = [r for r in k_dec if r['is_reel']]
print()
print('KEVIN Dec: statics n=%d median=%s | reels n=%d median=%s' % (len(k_statics), f(med([r['views'] for r in k_statics])), len(k_reels), f(med([r['views'] for r in k_reels]))))
k_expl = [r for r in k_statics if 'owners in our community' in r['content'].lower()]
for r in k_expl:
    ts = datetime(2026, 12, 28, 14, 1, 5, tzinfo=timezone.utc)
    print('12-28 explainer static: v=%s c=%s likes=%s age=%.1fh ratio_vs_medians=%s' % (r['views'], r['comments'], r['likes'], (now_utc - ts).total_seconds() / 3600, f(r['views'] / med([x['views'] for x in k_statics]))))
ks_ranked = sorted([r['views'] for r in k_statics], reverse=True)
print('explainer rank of %d statics: %d' % (len(k_statics), ks_ranked.index(k_expl[0]['views']) + 1))
k_people = [r for r in k_statics if r['theme'] == 'identity']
for r in k_people:
    print('  identity static %s v=%d c=%d' % (r['date'], r['views'], r['comments']))
print('identity statics Dec median: %s n=%d' % (f(med([r['views'] for r in k_people])), len(k_people)))
room_statics_dec = [r for r in k_statics if r['theme'] == 'room']
print('room statics Dec: n=%d median=%s' % (len(room_statics_dec), f(med([r['views'] for r in room_statics_dec]))))
disc_statics_dec = [r for r in k_statics if r['theme'] == 'discipline']
print('discipline statics Dec: n=%d values=%s' % (len(disc_statics_dec), [r['views'] for r in disc_statics_dec]))
other_statics_dec = [r for r in k_statics if r['theme'] == 'other']
print('other statics Dec: n=%d values=%s' % (len(other_statics_dec), [r['views'] for r in other_statics_dec]))
k_dec_comments = sum(r['comments'] for r in k_dec)
print('Kevin Dec total comments: %d (statics %d, reels %d)' % (k_dec_comments, sum(r['comments'] for r in k_statics), sum(r['comments'] for r in k_reels)))
# reels commented
n_k_reels_commented = sum(1 for r in k_reels if r['comments'] > 0)
print('Kevin Dec reels with comments: %d of %d' % (n_k_reels_commented, len(k_reels)))

# ---- 12-26 formal verdicts (Kevin) ----
tesla = [r for r in k_reels if 'Tesla' in r['content'] or 'Elon' in r['content']]
print()
if tesla:
    r = tesla[0]
    print('12-26 Tesla reel final: v=%d c=%d ratio vs reels med %s (n=%d)' % (r['views'], r['comments'], f(r['views'] / med([x['views'] for x in k_reels])), len(k_reels)))
christ = [r for r in k_statics if 'Christmas' in r['content']]
if christ:
    r = christ[0]
    print('12-26 Christmas static final: v=%d c=%d likes=%s rank=%d of %d' % (r['views'], r['comments'], r['likes'], ks_ranked.index(r['views']) + 1, len(ks_ranked)))

# ---- LOOKALIKES (this run) ----
print()
look = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json'))
bed = look['bedroskeuilian']['items']
bed_stats = []
for it in bed:
    st = it.get('stats') if isinstance(it.get('stats'), dict) else {}
    bed_stats.append({'ts': str(it.get('timestamp') or it.get('date') or '')[:19], 'v': st.get('views'), 'c': st.get('comments'), 'l': st.get('likes'), 'url': it.get('url') or it.get('link')})
bed_stats = [b for b in bed_stats if b['v'] is not None]
bmed = med([b['v'] for b in bed_stats])
print('BEDROS: n=%d median=%s' % (len(bed_stats), f(bmed)))
for b in sorted(bed_stats, key=lambda x: x['ts'], reverse=True)[:6]:
    print('  %s v=%s c=%s l=%s %s' % (b['ts'], b['v'], b['c'], b['l'], b['url']))
law = [b for b in bed_stats if 'Dhf1MXKM1ml' in b['url']][0]
law_ts = datetime(2026, 12, 28, 15, 38, 4, tzinfo=timezone.utc)
print('law reel: v=%s c=%s age=%.1fh ratio=%s rank=%d of %d' % (law['v'], law['c'], (now_utc - law_ts).total_seconds() / 3600, f(law['v'] / bmed), sorted([b['v'] for b in bed_stats], reverse=True).index(law['v']) + 1, len(bed_stats)))
law_rank_c = sorted([b['c'] for b in bed_stats], reverse=True).index(law['c']) + 1
print('law reel comment rank: %d of %d' % (law_rank_c, len(bed_stats)))
# law reel comment rate vs 200k+ originals
big = [b for b in bed_stats if b['v'] > 200000 and 'Dhf1MXKM1ml' not in b['url']]
law_rate = law['c'] / law['v'] * 100
big_rates = [b['c'] / b['v'] * 100 for b in big]
print('law comment rate %.3f%% vs max on 200k+ originals %.3f%% (n=%d)' % (law_rate, max(big_rates), len(big)))

ger = look['gerardadams']['items']
ger_stats = []
for it in ger:
    st = it.get('stats') if isinstance(it.get('stats'), dict) else {}
    ger_stats.append({'ts': str(it.get('timestamp') or it.get('date') or '')[:19], 'v': st.get('views'), 'c': st.get('comments'), 'url': it.get('url') or it.get('link')})
gmed = med([g['v'] for g in ger_stats])
forge_ts = datetime(2026, 12, 28, 22, 18, 0, tzinfo=timezone.utc)
forge = [g for g in ger_stats if 'DhgjqQ7Tf9Y' in g['url']][0]
print('GERARD: n=%d median=%s | forge reel v=%s c=%s age=%.1fh ratio=%s' % (len(ger_stats), f(gmed), forge['v'], forge['c'], (now_utc - forge_ts).total_seconds() / 3600, f(forge['v'] / gmed)))

# meltzer fresh file
mel = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229_meltzer.json'))['davidmeltzer']['items']
mel_stats = []
for it in mel:
    st = it.get('stats') if isinstance(it.get('stats'), dict) else {}
    mel_stats.append({'ts': str(it.get('timestamp') or it.get('date') or '')[:19], 'v': st.get('views'), 'c': st.get('comments'), 'url': it.get('url') or it.get('link')})
dec_mel = [m for m in mel_stats if m['ts'] >= '2026-12-24']
print('MELTZER Dec 24+ rows: n=%d' % len(dec_mel))
for m in sorted(dec_mel, key=lambda x: x['ts'], reverse=True):
    ts = datetime.fromisoformat(m['ts']).replace(tzinfo=timezone.utc)
    print('  %s v=%s c=%s age=%.1fh %s' % (m['ts'], m['v'], m['c'], (now_utc - ts).total_seconds() / 3600, m['url']))
