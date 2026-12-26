# Autoblast Trial Reels

> Test reel hooks as Instagram Trial Reels, cross-post only winners. Approval-gated, never bulk auto-posting, with a stdlib tracker CLI.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-blue.svg)](#install)
[![Stars](https://img.shields.io/github/stars/huzicuvas/autoblast-trial-reels?style=social)](https://github.com/huzicuvas/autoblast-trial-reels/stargazers)

![Autoblast Trial Reels](docs/hero.png)

## Why this exists

Posting every creative everywhere teaches nothing. Trial Reels let non-followers judge first — this system turns that into a decision rule.

## What it does

- 2–4 variants per idea, one variable changed per test
- View checks at 30min / 24h / 7d against tier thresholds
- Winner cross-post packs for TikTok, Shorts, Facebook, Threads, LinkedIn
- Loser analysis loop that improves the next hook batch
- `scripts/tracker.py` — stdlib-only CLI, local JSON, posts nothing

## Install

### Muse / Muse

```bash
git clone https://github.com/huzicuvas/autoblast-trial-reels.git
cp -r autoblast-trial-reels ~/.muse/skills/autoblast-trial-reels
```

Or copy this folder into your project's `.muse/skills/` directory.

### Any agent that reads SKILL.md

Copy `SKILL.md` (and `examples/`, `templates/`, `scripts/` if present) into your agent's skills folder, then restart / reload skills.

## Use

Say: **"test these reel hooks"**

## Examples

See [`examples/`](examples/) for fictional, copy-ready examples.

## Requirements

- An AI agent that can read `SKILL.md`
- An Instagram account with Trial Reels access (creator/business)
- Python 3 for the tracker CLI (`scripts/tracker.py`, standard library only, no pip installs)
- Your approval before anything is posted — the system never auto-posts

## Install — step by step

1. Clone this repo: `git clone https://github.com/huzicuvas/autoblast-trial-reels.git`
2. Copy the folder into your agent's skills directory (for Muse: `cp -r autoblast-trial-reels ~/.muse/skills/autoblast-trial-reels`), or into your project's `.muse/skills/`.
3. Restart the agent / reload skills so it picks up `SKILL.md`.
4. Test it with one of the trigger phrases below. If the agent answers without following the skill's structure, the folder is in the wrong place — check the path in step 2.

## Before / after

**Before:** Post every hook everywhere, guess what worked, repeat the losers next week.

**After:** 2–4 hook variants run as Trial Reels, checked at 30min / 24h / 7d; only the winner gets a cross-post pack for TikTok, Shorts, Facebook, Threads and LinkedIn, and losers feed the next hook batch.

## Trigger usage

Say any of these to your agent:

- "test these reel hooks"
- "run this idea as trial reels"
- "which variant won?"


## Star this repo

If this saved you one bad output, a star helps other builders find it. ⭐

## License

MIT — see [LICENSE](LICENSE).

## Use with any AI

This skill is AI-agnostic. The same instructions work in Muse, ChatGPT, Gemini, Cursor, Windsurf, Copilot, or any chat AI — pick your route:

### Claude Code / Claude.ai
Copy this folder into your skills directory (Claude Code: `~/.claude/skills/autoblast-trial-reels/`), or upload `SKILL.md` as a Claude.ai Skill / project knowledge. Trigger it by name: “autoblast-trial-reels”.

### ChatGPT (Custom GPT / Instructions)
Create a Custom GPT (or paste into Custom Instructions) and paste the full contents of [`PROMPT.md`](PROMPT.md) as its instructions. No code needed.

### Gemini (Gems)
Create a Gem and paste the full contents of [`PROMPT.md`](PROMPT.md) as the Gem's instructions.

### Cursor / Windsurf
Add `PROMPT.md` as a rule: Cursor → `.cursor/rules/autoblast-trial-reels.mdc`; Windsurf → `.windsurf/rules/autoblast-trial-reels.md`. Or reference it with `@PROMPT.md` in chat.

### Muse
Paste `PROMPT.md` into `.github/muse-instructions.md`, or attach it in Copilot Chat.

### Any other AI (generic system prompt)
Paste the full contents of [`PROMPT.md`](PROMPT.md) as the system prompt / first message, then give your request. Works with any model that follows instructions.

> `SKILL.md` is the canonical version (standard skill frontmatter). `PROMPT.md` is the same behaviour as a copy-paste prompt with no platform-specific wording.
