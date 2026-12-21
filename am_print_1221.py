# AM 2026-12-21: print the founder stats digest from am_calc_1221.out
import json
d = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_calc_1221.out'))

print("=== DREY Dec feed rows ===")
for r in d['drey_dec_rows']:
    print(f"{r['date']} {r['ts'][:16]} reel={r['is_reel']} theme={r['theme']:<10} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")
print("n:", d['drey_dec_n'], "| reels:", d['drey_dec_reels_n'], "median:", d['drey_dec_reels_median'])
print("comments total Dec:", d['drey_dec_comments_total'])
print("last feed:", json.dumps(d['drey_last_feed']))
print("feed by date:", d['drey_feed_by_date'])
print("stories by date:", d['drey_stories_by_date'])
print("statics all: n=", d['drey_statics_all_n'], "median=", d['drey_statics_all_median'])
print("0-comment streak n:", d['drey_zero_comment_streak_n'])
for r in d['drey_zero_comment_streak_rows']:
    print(f"   {r['date']} reel={r['is_reel']} theme={r['theme']} v={r['views']}")
print("top comment reels all-time:")
for r in d['drey_top_comment_reels_all']:
    print(f"   {r['date']} v={r['views']} c={r['comments']} theme={r['theme']} {r['url']}")

print()
print("=== KEVIN Dec feed rows ===")
for r in d['kevin_dec_rows']:
    print(f"{r['date']} {r['ts'][:16]} reel={r['is_reel']} theme={r['theme']:<10} v={r['views']} l={r['likes']} c={r['comments']} {r['url']}")
print("n:", d['kevin_dec_n'], "| reels:", d['kevin_dec_reels_n'], "median:", d['kevin_dec_reels_median'],
      "| statics:", d['kevin_dec_statics_n'], "median:", d['kevin_dec_statics_median'])
print("comments total Dec:", d['kevin_dec_comments_total'])
print("12-19 rows:", json.dumps(d['kevin_1219_rows'], indent=1))
print("12-20 rows:", json.dumps(d['kevin_1220_rows'], indent=1))
print("12-20 reel full:", json.dumps(d['kevin_1220_reel_full'], indent=1))
print("12-21 rows:", json.dumps(d['kevin_1221_rows'], indent=1))
print("stories by date:", d['kevin_stories_by_date'])
print("top Dec reels:", json.dumps(d['kevin_dec_top_reels'], indent=1))
print("top Dec statics:", json.dumps(d['kevin_dec_top_statics'], indent=1))
print("comment getters:", json.dumps(d['kevin_dec_comment_getters'], indent=1))
print("top comment reels all-time:", json.dumps(d['kevin_top_comment_reels_all'], indent=1))
