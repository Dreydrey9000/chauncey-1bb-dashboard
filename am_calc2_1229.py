# AM 1229 part 2: lookalike stats (bedros/gerard/meltzer) from this run's saved pulls
import json, statistics
from datetime import datetime, timezone, timedelta

ET = timezone(timedelta(hours=-5))
NOW = datetime(2026, 12, 29, 7, 20, 0, tzinfo=ET)
now_utc = NOW.astimezone(timezone.utc)

def med(x):
    return statistics.median(x) if x else None

def f(m):
    if m is None:
        return 'n/a'
    return repr(m) if isinstance(m, float) else str(m)

def rows_from(path, key):
    d = json.load(open(path))
    items = d[key]['items']
    out = []
    for it in items:
        st = it.get('stats') if isinstance(it.get('stats'), dict) else {}
        out.append({'ts': str(it.get('timestamp') or it.get('date') or '')[:19], 'v': st.get('views'), 'c': st.get('comments'), 'l': st.get('likes'), 'url': it.get('url') or it.get('link')})
    return [r for r in out if r['v'] is not None]

bed = rows_from('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229_bedros.json', 'bedroskeuilian')
bmed = med([b['v'] for b in bed])
print('BEDROS: n=%d median=%s' % (len(bed), f(bmed)))
for b in sorted(bed, key=lambda x: x['ts'], reverse=True):
    print('  %s v=%7s c=%4s l=%6s %s' % (b['ts'], b['v'], b['c'], b['l'], b['url']))
law = [b for b in bed if 'Dhf1MXKM1ml' in b['url']][0]
law_ts = datetime(2026, 12, 28, 15, 38, 4, tzinfo=timezone.utc)
vr = sorted([b['v'] for b in bed], reverse=True)
cr = sorted([b['c'] for b in bed], reverse=True)
print('LAW: v=%s c=%s age=%.1fh ratio=%s views-rank=%d of %d comments-rank=%d of %d' % (law['v'], law['c'], (now_utc - law_ts).total_seconds() / 3600, f(law['v'] / bmed), vr.index(law['v']) + 1, len(vr), cr.index(law['c']) + 1, len(cr)))
big = [b for b in bed if b['v'] > 200000 and 'Dhf1MXKM1ml' not in b['url']]
law_rate = law['c'] / law['v'] * 100
big_rates = [b['c'] / b['v'] * 100 for b in big]
print('LAW comment-rate %.3f%% vs max on 200k+ originals %.3f%% (n=%d) — originals: %s' % (law_rate, max(big_rates), len(big), ['%.3f' % r for r in big_rates]))

look = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json'))
ger = rows_from('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json', 'gerardadams')
gmed = med([g['v'] for g in ger])
print('GERARD: n=%d median=%s' % (len(ger), f(gmed)))
forge = [g for g in ger if 'DhgjqQ7Tf9Y' in g['url']][0]
forge_ts = datetime(2026, 12, 28, 22, 18, 0, tzinfo=timezone.utc)
print('FORGE: v=%s c=%s age=%.1fh ratio=%s' % (forge['v'], forge['c'], (now_utc - forge_ts).total_seconds() / 3600, f(forge['v'] / gmed)))

mel = rows_from('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229_meltzer.json', 'davidmeltzer')
dec_mel = [m for m in mel if m['ts'] >= '2026-12-24']
print('MELTZER Dec 24+ rows: n=%d' % len(dec_mel))
for m in sorted(dec_mel, key=lambda x: x['ts'], reverse=True):
    ts = datetime.fromisoformat(m['ts']).replace(tzinfo=timezone.utc)
    print('  %s v=%7s c=%3s age=%5.1fh %s' % (m['ts'], m['v'], m['c'], (now_utc - ts).total_seconds() / 3600, m['url']))
mm = med([m['v'] for m in dec_mel])
print('MELTZER Dec 24+ median: %s' % f(mm))

# Liam latest + dark streak
liam = rows_from('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json', 'liamottley')
latest = max(liam, key=lambda x: x['ts'])
print('LIAM latest: %s v=%s c=%s url=%s' % (latest['ts'], latest['v'], latest['c'], latest['url']))
lt = datetime.fromisoformat(latest['ts']).replace(tzinfo=timezone.utc)
print('LIAM dark: %.1f days' % ((now_utc - lt).total_seconds() / 86400))

# Rowan latest
row = rows_from('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1229.json', 'rowancheung')
rlatest = max(row, key=lambda x: x['ts'])
rt = datetime.fromisoformat(rlatest['ts']).replace(tzinfo=timezone.utc)
print('ROWAN latest: %s v=%s url=%s | dark %.1f days' % (rlatest['ts'], rlatest['v'], rlatest['url'], (now_utc - rt).total_seconds() / 86400))
