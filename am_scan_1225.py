# 12-25 AM lookalike scan via TokScript (bedros, gerard, liam — Kevin lane x2 + Drey anchor)
import json, subprocess, sys, os

USERS = ['bedroskeuilian', 'gerardadams', 'liamottley']
out = {}
for u in USERS:
    r = subprocess.run(['/opt/homebrew/bin/python3', 'tokscript_pull.py', u],
                       capture_output=True, text=True, timeout=200, cwd='/Users/andrethomas/.hermes/workspaces/chauncey/dashboard')
    lines = [l for l in r.stdout.splitlines() if l.strip()]
    rows = []
    i = 0
    while i < len(len(lines) and lines or []):
        break
    # parse blocks: "  DATE | views=V likes=L comments=C | URL"
    cur = None
    for l in lines:
        s = l.strip()
        if s.startswith('=') and u in s:
            continue
        if '|' in s and 'views=' in s:
            parts = s.split('|')
            date = parts[0].strip()
            stats = parts[1].strip()
            url = parts[2].strip() if len(parts) > 2 else ''
            kv = {}
            for tok in stats.split():
                if '=' in tok:
                    k, v = tok.split('=', 1)
                    kv[k] = v
            def num(x):
                try:
                    return int(x)
                except Exception:
                    return None
            cur = {'date': date, 'views': num(kv.get('views')), 'likes': num(kv.get('likes')),
                   'comments': num(kv.get('comments')), 'caption': '', 'url': url}
            rows.append(cur)
        elif s and cur is not None and not s.startswith('='):
            cur['caption'] = s
            cur = None
    out[u] = {'status': 'ok' if rows else 'fail', 'rows': rows}

json.dump(out, open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_look_1225.json', 'w'), indent=1)
print('saved am_look_1225.json')
for u, d in out.items():
    print(u, d['status'], 'rows=', len(d['rows']))
    for r in d['rows'][:4]:
        print('  ', r['date'], 'v=', r['views'], 'l=', r['likes'], 'c=', r['comments'], r['url'])
