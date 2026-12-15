---
name: toolkit-audit
description: Audit installed skills, plugins, MCP connectors and CLAUDE.md for token cost and ROI; prune, demote, and propose the highest-ROI new tools.
disable-model-invocation: true
argument-hint: "[quick | full]  (full adds discovery research)"
---

# Toolkit audit: the skill doctor

Goal: keep Claude lean. Everything always-on has to earn its tokens. Read
`.claude/toolkit/registry.md` (in dye9/playground) first (user profile + history).

## 1. Inventory and measure (estimate tokens as chars ÷ 4)
- **Skills:** `.claude/skills/*/SKILL.md` (and `~/.claude/skills` if present). Always-on cost is
  roughly the name + description of each auto skill. Manual-only skills
  (`disable-model-invocation: true`) cost 0. Also check that each body stays under ~300 lines
  with heavy details in reference files.
- **CLAUDE.md** files (repo root, `.claude/`, `~/.claude/`): loaded every turn, so count all of it.
- **Hooks/settings:** `.claude/settings*.json`. Check what runs and whether it's still needed.
- **MCP connectors/plugins:** the connected servers in this session. Note duplicates, e.g. two
  ElevenLabs servers, or several image generators covering the same job.
- **Registry drift:** installed but not logged, logged but missing, or a "Bookmark" that's now relevant.

## 2. Diagnose each item
Ask: when was it last useful (check the user + git log), does it duplicate something native or
another tool, is the upstream project still maintained (pinned version vs. latest), and is its
description triggering at the wrong times or never?
Also check skill/CLAUDE.md text for instructions written for older models (Anthropic, "Unhobbling agent
harnesses", 2026-12-08): verification rituals ("double-check", review after every step), boosters
(IMPORTANT/MUST/CRITICAL), scripted reasoning, fixed step orders where order doesn't matter, rules with no
"when/why", mandatory sub-agents. Keep checks on *finished* work and user-approval gates. In a terminal
session the user can also run `/doctor prompt-audit`.
Classify: **Keep** · **Demote** (auto → manual-only, CLAUDE.md line → skill) ·
**Trim** (shorten the description/body) · **Remove** · **Update** (bump pin).

## 3. Discover (full mode only, keep it tight)
Research what's currently highest-ROI for the user's work (registry profile): official Anthropic
skills/plugins, `SearchPlugins`/`SearchSkills`, well-maintained repos. Score candidates with the
tool-scout rubric (`${CLAUDE_SKILL_DIR}/../tool-scout/SKILL.md` §3) and propose **at most 3**, each with
the gap it fills. "Nothing worth adding" is a valid answer.

## 4. Report, then act on approval
```
Always-on cost: ~N tokens/turn (before) → ~M (after proposed changes)
| item | type | cost | verdict | why |
Proposals: …
```
Removals, demotions and new installs need the user's OK. Trims and registry fixes can be done
directly. Afterwards, update the registry (`Last audit:` date + changes), commit, and offer a PR.
