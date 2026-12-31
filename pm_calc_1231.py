# PM 2026-12-31 evening calc — deltas, ERs, flags from raw/pm_zern_1231.json + today's post context
import json, os, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
raw = json.load(open(os.path.join(BASE, 'raw', 'pm_zern_1231.json')))
KEY = json.load(open(os.path.expanduser('~/.zernio/config.json')))['apiKey']
API = 'https://getlate.dev/api/v1'

def get(path):
    req = urllib.request.Request(f'{API}/{path}', headers={'Authorization': f'Bearer {KEY}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

for key in ('drey_ig', 'kevin_ig'):
    rows = raw['daily'][key]['dailyData']
    print('===', key)
    for d in rows:
        m = d['metrics']
        inter = (m['likes'] or 0)+(m['comments'] or 0)+(m['shares'] or 0)+(m['saves'] or 0)
        er = inter/m['reach']*100 if m['reach'] else 0
        print(f"{d['date']} posts={d['postCount']} reach={m['reach']} likes={m['likes']} comm={m['comments']} shares={m['shares']} saves={m['saves']} inter={inter} ER={er:.2f}%")
    t, y = rows[-1], rows[-2]
    tm, ym = t['metrics'], y['metrics']
    for f in ('postCount', 'reach', 'likes', 'comments', 'shares', 'saves'):
        tv, yv = t[f] if f == 'postCount' else tm[f], y[f] if f == 'postCount' else ym[f]
        if f == 'postCount':
            print(f"  posts: {tv} vs {yv}")
            continue
        tv, yv = tv or 0, yv or 0
        pct = (tv-yv)/yv*100 if yv else None
        flag = ' <<FLAG' if (pct is not None and abs(pct) > 50) else ''
        print(f"  {f}: {tv} vs {yv} -> {'n/a' if pct is None else f'{pct:+.1f}%'}{flag}")
    prev = [r for r in rows[:-1]]
    avg = {f: sum(r['metrics'][f] or 0 for r in prev)/len(prev) for f in ('reach','likes','comments','shares','saves')}
    print(f"  4-day avg: reach={avg['reach']:.1f} likes={avg['likes']:.1f} comm={avg['comments']:.1f} shares={avg['shares']:.1f} saves={avg['saves']:.1f}")
    ti = sum(tm[f] or 0 for f in ('likes','comments','shares','saves'))
    pi = sum((r['metrics']['likes'] or 0)+(r['metrics']['comments'] or 0)+(r['metrics']['shares'] or 0)+(r['metrics']['saves'] or 0) for r in prev)
    pr = sum(r['metrics']['reach'] or 0 for r in prev)
    print(f"  4-day ER={pi/pr*100:.2f}% today ER={ti/tm['reach']*100:.2f}%")
    print(f"  today reach vs 4-day avg: {(tm['reach']-avg['reach'])/avg['reach']*100:+.1f}%")
    # today's posts for context
    aid = '6a1c7e1e2b2567671a7f25ee' if key == 'drey_ig' else '6a1c97b22b2567671a7ff845'
    try:
        d = get(f'analytics?platform=instagram&accountId={aid}&fromDate=2026-12-31&toDate=2026-12-31&limit=50&page=1')
        for p in d.get('posts', []):
            an = p.get('analytics') or {}
            cap = ' '.join(str(p.get('content') or '').split())[:70]
            print(f"  POST {str(p.get('publishedAt'))[:19]} likes={an.get('likes')} comm={an.get('comments')} reach={an.get('reach')} views={an.get('views')} :: {cap}")
    except Exception as e:
        print('  post pull failed:', repr(e)[:150])
