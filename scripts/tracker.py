#!/usr/bin/env python3
"""Autoblast Trial Reels tracker — stdlib only.

Tracks creative variants per account queue, view checks at 30m/24h/7d,
flags winners above threshold, exports a winner-pack checklist.
Data lives in a JSON file (default: tracker-data.json beside this script,
override with --data). Nothing here posts anywhere.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

DEFAULT_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tracker-data.json")
THRESHOLDS = [(10000, 3), (5000, 2), (1000, 1)]  # (views, tier), high first
ACCOUNTS = ("account-a", "account-b", "account-c")
CHECK_TIMES = ("30m", "24h", "7d")


def load(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"variants": []}


def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def tier_for(views):
    for limit, tier in THRESHOLDS:
        if views >= limit:
            return tier
    return 0


def find(data, vid):
    for v in data["variants"]:
        if v["id"] == vid:
            return v
    sys.exit(f"No variant with id {vid}")


def cmd_add(args, data):
    if args.account not in ACCOUNTS:
        sys.exit(f"account must be one of {ACCOUNTS}")
    n = len(data["variants"]) + 1
    vid = f"v{n:03d}"
    while any(v["id"] == vid for v in data["variants"]):
        n += 1
        vid = f"v{n:03d}"
    data["variants"].append({
        "id": vid, "account": args.account, "hook": args.hook,
        "caption": args.caption or "", "cover_text": args.cover or "",
        "variable_tested": args.variable or "hook",
        "video_path": args.video or "", "status": "queued",
        "posted_at": None, "post_link": None, "checks": {},
        "tier": 0, "loser_reason": None, "next_change": None,
    })
    print(f"Added {vid} [{args.account}] {args.hook}")


def cmd_post(args, data):
    v = find(data, args.id)
    v["status"] = "testing"
    v["posted_at"] = datetime.now(timezone.utc).isoformat()
    v["post_link"] = args.link
    print(f"{v['id']} now testing (posted {v['posted_at']})")


def cmd_check(args, data):
    if args.at not in CHECK_TIMES:
        sys.exit(f"--at must be one of {CHECK_TIMES}")
    v = find(data, args.id)
    v["checks"][args.at] = args.views
    v["tier"] = max(v["tier"], tier_for(args.views))
    if v["tier"] >= 1:
        v["status"] = "winner"
    print(f"{v['id']} {args.at}: {args.views} views -> tier {v['tier']} ({v['status']})")


def cmd_list(args, data):
    rows = data["variants"]
    if args.account:
        rows = [v for v in rows if v["account"] == args.account]
    if args.status:
        rows = [v for v in rows if v["status"] == args.status]
    if not rows:
        print("(no variants)")
        return
    for v in rows:
        checks = " ".join(f"{k}={n}" for k, n in v["checks"].items()) or "-"
        print(f"{v['id']} [{v['account']}] {v['status']} tier{v['tier']} "
              f"checks:{checks} hook: {v['hook']}")


def cmd_winners(args, data):
    wins = [v for v in data["variants"]
            if max(v["checks"].values(), default=0) >= args.threshold]
    if not wins:
        print(f"No winners above {args.threshold} views yet.")
        return
    for v in wins:
        best = max(v["checks"].items(), key=lambda kv: kv[1])
        print(f"\n# Winner pack — {v['id']} ({v['account']})")
        print(f"- Hook: {v['hook']}")
        print(f"- Trial result: {best[1]} views at {best[0]} (tier {v['tier']})")
        print(f"- Video file: {v['video_path'] or '(set path)'}")
        print(f"- Cover text: {v['cover_text']}")
        print("- Approved by user: [ ] yes")
        for platform in ("TikTok", "YouTube Shorts", "Facebook Reels", "Threads", "LinkedIn"):
            print(f"- [ ] {platform}: native upload + platform caption")


def cmd_lose(args, data):
    v = find(data, args.id)
    v["status"] = "loser"
    v["loser_reason"] = args.reason
    v["next_change"] = args.next
    print(f"{v['id']} logged as loser. Reason: {args.reason} | Next test: {args.next}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", default=DEFAULT_DATA, help="JSON data file path")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add"); a.set_defaults(fn=cmd_add)
    a.add_argument("--account", required=True); a.add_argument("--hook", required=True)
    a.add_argument("--caption"); a.add_argument("--cover")
    a.add_argument("--variable"); a.add_argument("--video")

    a = sub.add_parser("post"); a.set_defaults(fn=cmd_post)
    a.add_argument("id"); a.add_argument("--link", required=True)

    a = sub.add_parser("check"); a.set_defaults(fn=cmd_check)
    a.add_argument("id"); a.add_argument("--views", type=int, required=True)
    a.add_argument("--at", required=True)

    a = sub.add_parser("list"); a.set_defaults(fn=cmd_list)
    a.add_argument("--account"); a.add_argument("--status")

    a = sub.add_parser("winners"); a.set_defaults(fn=cmd_winners)
    a.add_argument("--threshold", type=int, default=1000)

    a = sub.add_parser("lose"); a.set_defaults(fn=cmd_lose)
    a.add_argument("id"); a.add_argument("--reason", required=True)
    a.add_argument("--next", required=True)

    args = p.parse_args()
    data = load(args.data)
    args.fn(args, data)
    save(args.data, data)


if __name__ == "__main__":
    main()
