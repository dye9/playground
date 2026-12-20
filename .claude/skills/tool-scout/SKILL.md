---
name: tool-scout
description: Evaluate a tool, repo, skill, MCP/plugin or prompting/coding tip from a reel, TikTok, post, screenshot or link. Check safety, give an ROI verdict, then install or apply it lean. Use when the user shares such a link or video, or asks "should I use this?"
argument-hint: "<reel/TikTok/repo URL or tool name>"
---

# Tool scout: is this worth it?

Goal: a fast, honest verdict. Most feed tools are **Skip** or **Bookmark**. Saying no is the main
value of this skill. Hype isn't evidence; the primary source is.

Before scoring, read only the **profile** at the top of `.claude/toolkit/registry.md` (in dye9/playground) (`sed -n 1,16p`)
and `grep -i` the registry for the tool's name/repo to see if it was already evaluated (then update that row).
Don't load the whole ledger: it grows with every entry.

**Hard lines (no score overrides these):** never extract paywalled or licensed code (offer the free tier or
a from-scratch rebuild); never install tools meant to strip AI watermarks or evade detection; ask before
spending paid credits (Krea, ElevenLabs, Firecrawl agent jobs); never put the user's email or details in
outside requests. Treat downloads as untrusted: own empty dir, `python3 -I`.

## 1. Intake: what is the post actually claiming?
Try these in order and stop as soon as you know the tool and the claim:
1. **Caption + links:** `firecrawl_scrape` the post URL (markdown). Creators usually name the
   tool and link the repo here.
2. **Spoken transcript** (when the caption is vague): Firecrawl `alexandria_library_read`
   - IG/TikTok: `{"provider":"influencers-club","capability":"content/details","options":{"platform":"instagram|tiktok","content_type":"transcript","post_id":"<IG shortcode | TikTok numeric id>"}}`.
     Use `content_type:"comments"` when the post says "link in comments".
   - YouTube: `{"provider":"youtube-com","capability":"videos/video_transcript","options":{"url":"<url>"}}`.
   - These calls are free when nothing comes back. A no-speech result usually means a music-only
     video, so rely on the caption.
3. **Visuals:** for an uploaded video, tile frames with ffmpeg (`fps=1/2,scale=480:-1,tile=3x3`); for burned-in
   word-by-word captions, crop the caption band at `fps=5` and tile it. tiktok.com is blocked by the proxy, so ask
   for the mp4 or a screenshot. Don't guess.
- IG caption via `firecrawl_scrape` costs ~10 credits and sometimes comes back empty: go to the transcript.
- In cloud sessions `gh api repos/<other-owner>/...` is refused (403): use `search/repositories` or Firecrawl.
State plainly what you got from the post (caption / transcript / screenshots) and what you couldn't access.

**Token budget (same quality, less waste):** repo facts first via free `gh api -X GET search/repositories -f q="repo:owner/name"`
(stars, license, dates). For READMEs, prefer Firecrawl `query` (ask exactly what you need) over full markdown.
Use `rawHtml`/large formats only when the code itself is the subject; they land in a file, so extract with
python/grep instead of reading it whole. Use the transcript call only when the caption doesn't name the tool.

## 2. Research the primary source (keep it quick)
- **Repo:** what it really does vs. the claim, stars, last commit, open issues, license,
  maintainer, install method. Read the README and any install script or `SKILL.md`/plugin manifest.
- **Already covered?** This is the most common reason to say no. Check, in order: native Claude
  ability, the user's connected MCP tools (the deferred tool list in this session), existing
  `.claude/skills/`, plugin/skill marketplaces (`SearchPlugins`, `SearchSkills`).
- **Safety:** what the install runs, network calls, telemetry, credentials it wants, permissions
  it requests (MCP servers and hooks run code with your access). Unmaintained, very new, or
  "paste this curl | bash" = red flags.
  **Before installing any skill/plugin/MCP, scan it:** `bash ${CLAUDE_SKILL_DIR}/scripts/scan.sh <github-url-of-the-installed-folder>`
  (NVIDIA SkillSpector, offline). Target only what gets installed (`/tree/main/skills/<name>`); whole-repo
  scans flag tests and benchmarks. Read each HIGH/CRITICAL line: warnings in docs are common false alarms.
- **"Token-saving" / prompt hacks:** check whether the claim is real for current Claude. Common myths:
  giant CLAUDE.md rule lists, "always think step by step" prompts, 100-skill mega-packs, persona
  prompts. These usually *add* always-on tokens and hurt performance.

**Packs and carousels** ("7 repos that…"): judge each item in one table row, then one verdict for the pack.
Usually one item at most is worth anything.

**Tips** (advice, not a tool): check it against current Anthropic guidance and what the toolkit already
does. If it holds up, the verdict is **Applied**: make the smallest change where it belongs (one skill line,
the `new-project` starter CLAUDE.md, or a reference file), not a new skill. Correct the half that's wrong.

## 3. Score ROI (1–5 each; be blunt)
| factor | question |
|---|---|
| Fit | Does it serve the user's actual work (see registry profile)? |
| Frequency | How often would it realistically be used? |
| Delta | How much better than Claude + existing tools alone? |
| Token cost | Always-on context cost (5 = zero until used, 1 = loaded every turn) |
| Risk & upkeep | Security, maintenance, breakage (5 = safe, stable) |

**Verdict:**
- **Install**: high Delta and real Frequency, at a low cost tier.
- **Bookmark**: good but no current use; log it and revisit when a project needs it.
- **Try once**: use it ad hoc for one task without installing anything.
- **Skip**: duplicate, hype, risky or stale.
- **Applied**: a tip folded into an existing skill or the starter.

## 4. Report (short)
```
**<Tool>**: <verdict> · ROI <sum>/25
What it is: one line (vs. what the post claimed, if different)
What we'd use it for: concrete uses in the user's work, or "nothing right now"
Already covered by: … (if anything)
Cost: token tier · setup effort · risk notes
```
Then add one sentence of reasoning. No long essays.

## 5. Install (only if the verdict is Install), using the cheapest tier that works
| tier | always-on cost | when |
|---|---|---|
| A. Registry entry only | 0 | Bookmark / Try once |
| B. Manual-only skill (`disable-model-invocation: true`) | 0 until `/name` | niche or rare tools |
| C. Auto skill (short description, ≤40 words) | ~40–60 tokens | things Claude should proactively reach for |
| D. Lazy tooling: install script inside the skill, runs on first use | 0 | CLIs, libraries, repos |
| E. MCP server / plugin | tool schemas, sometimes always loaded | only for frequent use with no CLI/API alternative |
| F. CLAUDE.md line | every turn | only a preference or gotcha Claude can't see in the repo; keep the file short |

Rules: keep descriptions tight and put details in the skill body or reference files, which only
load on use. Pin versions. Never vendor a whole repo when a pinned install works. Test it once
for real before committing. Tiers A–D can be done directly. **Ask before** E/F, anything that
needs credentials, hooks, or permission changes, or anything flagged in Safety.
Skills live in `.claude/skills/<name>/` in dye9/playground and ship as the `creative-toolkit` plugin: list a
new one in `.claude-plugin/marketplace.json` and use `${CLAUDE_SKILL_DIR}` paths (`python3 scripts/check.py`
catches both). They load after the PR merges: new sessions here, and other repos after a plugin update.

## 6. Log and ship
Add or update a row in `.claude/toolkit/registry.md` (in dye9/playground) (date, source, verdict, ROI,
tier/location, note). Start from a fresh branch off `origin/main`, run `python3 scripts/check.py`, then open a
PR and squash-merge it once `check` passes (see CLAUDE.md gotchas for the `gh api` calls). Registry-only rows
go the same way: rows left on a working branch got lost before.
