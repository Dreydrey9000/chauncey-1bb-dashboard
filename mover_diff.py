#!/usr/bin/env python3
"""Daily mover diff for the refresh report (CRON_REFRESH.md step 3b).

Run AFTER gen_data.py rebuilds site/data.js. Requires .prev_day/data.js +
.prev_day/followers.json (snapshots of the previous day's files — snapshot
them BEFORE the refresh pull overwrites them; see step 2a in the runbook).

Prints, from THIS run's files only (no carried-forward numbers):
- post counts old -> new, with flags for drops (90-day window slide vs real)
- follower deltas
- top view movers among posts present in both days
- new posts since yesterday

Usage: /opt/homebrew/bin/python3 mover_diff.py
"""
import json
import os
import re
import sys

DASH = "/Users/andrethomas/.hermes/workspaces/chauncey/dashboard"
SNAPSHOT = os.path.join(DASH, ".prev_day", "data.js")


def load_data_js(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"window\.DATA\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        m = re.search(r"window\.DATA\s*=\s*(\{.*\})", text, re.S)
    return json.loads(m.group(1))


def followers_now(d, key):
    v = d.get(key)
    series = v if isinstance(v, list) else (v or {}).get("trend", [])
    return series[-1] if series else (None, None)


def main():
    if not os.path.exists(SNAPSHOT):
        print("no .prev_day/data.js snapshot — run step 2 of CRON_REFRESH.md "
              "(snapshot yesterday's files BEFORE the pull) then retry; "
              "biggest-mover comparison unavailable this run")
        sys.exit(1)
    old = load_data_js(SNAPSHOT)
    new = load_data_js(f"{DASH}/site/data.js")

    print("OLD generated:", old.get("generated"))
    print("NEW generated:", new.get("generated"))

    print("\npost counts (old -> new):")
    for key in ("drey_ig", "kevin_ig", "drey_tt", "kevin_tt", "club_ig"):
        o = old.get(key, {}).get("posts")
        n = new.get(key, {}).get("posts")
        flag = ""
        if isinstance(o, int) and isinstance(n, int) and n < o:
            flag = "  <- check: window slide or failed pull"
        print(f"  {key}: {o} -> {n}{flag}")

    print("\nfollowers (yesterday -> today):")
    for key, fk in (("drey_ig", "dreyFollowers"), ("kevin_ig", "kevinFollowers"), ("club_ig", "clubFollowers")):
        od, ov = followers_now(old, fk)
        nd, nv = followers_now(new, fk)
        delta = (nv - ov) if (isinstance(ov, int) and isinstance(nv, int)) else None
        print(f"  {key}: {od} {ov} -> {nd} {nv} (delta {delta})")

    movers = []
    for key in ("drey_ig", "kevin_ig", "drey_tt", "kevin_tt", "club_ig"):
        old_all = {p.get("url"): p.get("v") for p in old.get(key, {}).get("all", []) if p.get("url")}
        for p in new.get(key, {}).get("all", []):
            url, v = p.get("url"), p.get("v")
            prev = old_all.get(url)
            if url and prev is not None and v is not None and v != prev:
                movers.append((v - prev, key, url, prev, v, p.get("d")))
    movers.sort(reverse=True)
    print("\ntop view movers vs yesterday:")
    for delta, key, url, prev, v, d in movers[:8]:
        print(f"  {key}: {prev} -> {v} (+{delta})  {d}  {url}")
    if not movers:
        print("  (no post with both yesterday+today views changed)")

    new_posts = []
    for key in ("drey_ig", "kevin_ig", "drey_tt", "kevin_tt", "club_ig"):
        old_urls = {p.get("url") for p in old.get(key, {}).get("all", []) if p.get("url")}
        for p in new.get(key, {}).get("all", []):
            if p.get("url") and p.get("url") not in old_urls:
                new_posts.append((key, p.get("d"), p.get("v"), p.get("url")))
    print("\nnew posts since yesterday:", len(new_posts))
    for key, d, v, url in new_posts:
        print(f"  {key}: {d} views={v}  {url}")

    # dropped posts: window slide (old date == window start) vs suspicious
    print("\ndropped posts (for drop diagnosis):")
    dropped_any = False
    for key in ("drey_ig", "kevin_ig", "drey_tt", "kevin_tt", "club_ig"):
        old_urls = {p.get("url") for p in old.get(key, {}).get("all", []) if p.get("url")}
        new_urls = {p.get("url") for p in new.get(key, {}).get("all", []) if p.get("url")}
        for p in old.get(key, {}).get("all", []):
            if p.get("url") in (old_urls - new_urls):
                dropped_any = True
                print(f"  {key}: d={p.get('d')} v={p.get('v')} {p.get('url')}")
    if not dropped_any:
        print("  (none)")


if __name__ == "__main__":
    main()
