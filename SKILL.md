---
name: autoblast-trial-reels
description: Trial-Reels testing system — queue creative variants per account, post as Instagram Trial Reels (approval-gated), check views at 30min/24h/7d against thresholds, prepare cross-post winner packs, and log loser analysis to improve next hooks. Use when the user wants to test reel hooks/creatives, decide what to cross-post, or run content queues.
license: MIT
author: Huzaifa Imran (github.com/huzicuvas)
version: 1.1.0
---

# Autoblast Trial Reels

Inspired by the "Instagram Autoblast" mechanic (test creatives as Trial Reels,
cross-post only winners past a view threshold), rebuilt safely: **approval-gated, never bulk auto-posting.**

## Hard rules (never break)

1. **Nothing posts without the user's approval for that specific post.** No bulk
   auto-posting, ever. One approval = one post.
2. Posting route: manual, or via a connected Instagram tool
   only after the user approves that exact video + caption.
3. Respect platform rate limits and ToS. On any 429 / rate-limit response:
   stop all calls to that platform for the task and report it.
4. Trial Reels eligibility varies by account/region — if the option isn't in
   the app, post normally to a small test or skip; never use unofficial APIs,
   bots, or session-cookie automation.
5. Sample/demo data is fictional only. Never invent view counts, results, or
   testimonials. Record only numbers the user reports or a tool returns.
6. Background/clip audio stays very low or removed; voiceover leads.
7. Sample/pilot videos 10–15 seconds unless the user says otherwise.

## Accounts (separate queues, never mixed)

| Queue | Account | Content |
| --- | --- | --- |
| `account-a` | Main account | Product / UGC-style creatives |
| `account-b` | Second account | Education / playbooks |
| `account-c` | Third account | Persona / brand content |

## Workflow

### 1. Creative variants queue
For each idea, create 2–4 variants that differ in ONE variable (hook line,
first frame, cover text, or CTA) so the test teaches something. Each variant
records: id, account queue, hook, caption, cover text, video file path,
variable being tested, status (`queued`).
Use `templates/queue.template.csv` or `scripts/tracker.py add`.

### 2. Post as Trial Reel (approval gate)
Show the user the variant (video + caption + cover). Only after he approves
that exact post: he posts it as a Trial Reel in the app (Reels → share →
Trial), or it goes via the connected Instagram connector. Record post time
and link/id in the tracker (`status: testing`).
Pace: max 1–2 trial reels per account per day unless the user says more —
flooding trials teaches nothing and risks account flags.

### 3. View checks
Check views at **30 min, 24 h, 7 d** after posting (configurable in
`config.example.json`). Record each check with `tracker.py check`.
Default thresholds: **1,000 / 5,000 / 10,000 views** (tier 1/2/3).
A variant crossing tier 1 at any check = winner candidate; tier 2/3 = strong
winner. Below tier 1 at 7 d = loser (still useful data).

### 4. Winner cross-post pack (approval gate)
For each winner, prepare a pack from `templates/winner-pack.template.md`:
same video, platform-specific captions for TikTok, YouTube Shorts, Facebook,
Threads, LinkedIn (LinkedIn only if it fits the account's pillars), cover,
hashtags, and posting order/timing. Export checklist with
`tracker.py winners`. **The user approves the pack before anything cross-posts.**
Post winners natively per platform (no watermarks from other platforms).

### 5. Loser analysis → next hooks (self-improvement loop)
For every loser, log one line: what the hook promised, where viewers likely
dropped (first 2s? payoff too late? unclear topic?), and the one change to
test next. Weekly: summarise patterns (which hook types win per account) and
propose next variant batch. The user approves new hooks before production.
This loop is human-approved — the system suggests, he decides.

## Tracker CLI

`scripts/tracker.py` (stdlib only, data in a local JSON file):

```
python3 scripts/tracker.py add --account account-a --hook "..." --caption "..." --cover "..." --variable hook
python3 scripts/tracker.py post <id> --link <url>
python3 scripts/tracker.py check <id> --views 1234 --at 24h
python3 scripts/tracker.py list [--account account-a] [--status testing]
python3 scripts/tracker.py winners [--threshold 1000]
python3 scripts/tracker.py lose <id> --reason "..." --next "..."
```

## Honest limits

- No guaranteed virality. Thresholds are decision rules, not promises.
- Trial Reels reach non-followers first; small accounts may see slow numbers —
  judge variants against each other, not against big creators.
- Cross-posting a winner does not guarantee it performs elsewhere.
- The system saves decision time; it does not replace good hooks.
