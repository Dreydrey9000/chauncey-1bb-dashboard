# Lookalike medians from THIS run's pull (raw/tokscript_pm_2026-11-29.txt verbatim capture).
import re, statistics

txt = open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/raw/tokscript_pm_2026-11-29.txt').read()
sections = re.split(r'=+ (\w+) =+', txt)[1:]  # pairs: name, body
data = {}
for i in range(0, len(sections), 2):
    name = sections[i]
    body = sections[i+1]
    reels = []
    for m in re.finditer(r'(\d{4}-\d{2}-\d{2}T[\d:.]+Z) \| views=(\d+) likes=(\d+) comments=(\d+) \| (https://\S+)', body):
        ts, v, l, c, url = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5)
        reels.append({'ts': ts, 'views': v, 'likes': l, 'comments': c, 'url': url})
    data[name] = reels
    print(f"{name}: {len(reels)} reels parsed")

for name, reels in data.items():
    views = [r['views'] for r in reels]
    coms = [r['comments'] for r in reels]
    print(f"\n{name}: views median={statistics.median(views)!r} (n={len(views)}); comments median={statistics.median(coms)!r}")
    newest = reels[0]
    print(f"  newest: {newest['ts']} {newest['url']} views={newest['views']} comments={newest['comments']}")
    # top reel
    top = max(reels, key=lambda r: r['views'])
    print(f"  top: {top['ts']} {top['url']} views={top['views']} comments={top['comments']} (comment rate {top['comments']/top['views']*100:.2f}%)")

# Bedros: today's reel vs his median; ratio
b = data['bedroskeuilian']
med_b = statistics.median([r['views'] for r in b])
today_reel = [r for r in b if r['ts'].startswith('2026-11-29')]
print(f"\nbedros today: {today_reel[0]['url']} views={today_reel[0]['views']} vs 12-reel median={med_b!r} -> {today_reel[0]['views']/med_b:.2f}x median, ~8h old")
# top 6 band
top6 = sorted([r['views'] for r in b], reverse=True)[:6]
print(f"bedros top 6 views: {top6}")

# Liam: top reel stats vs median
li = data['liamottley']
med_li = statistics.median([r['views'] for r in li])
top = max(li, key=lambda r: r['views'])
print(f"\nliam top: {top['url']} views={top['views']} ({top['views']/med_li:.2f}x his median {med_li!r}), comments={top['comments']} vs median {statistics.median([r['comments'] for r in li])!r}")
newest_li = li[0]
print(f"liam newest: {newest_li['ts']} — days silent since 11-19")

# Meltzer recent 10 median (exclude 2024)
me = [r for r in data['davidmeltzer'] if r['ts'] >= '2026-']
med_me = statistics.median([r['views'] for r in me])
print(f"\nmeltzer: {len(me)} recent reels, median={med_me!r}; posted today: {[r['url'] for r in me if r['ts'].startswith('2026-11-29')]} views={[r['views'] for r in me if r['ts'].startswith('2026-11-29')]}")
