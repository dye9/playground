---
name: game-design
description: Game design from idea to brief, engine choice, playable prototype, playtest, balance and scope check (web, Godot, Unity, Unreal). Use when the user wants to make, design or tune a game.
argument-hint: "[idea | brief | engine | prototype | playtest | balance | scope] [notes]"
---

# Game design (solo creative)

Pick the step from the argument, or from where the project is. Keep each game in its own folder
(`projects/<game>/`) with a `brief.md` at its root. That brief is the source of truth every later step reads.
Ideas adapted from Claude-Code-Game-Studios (MIT, Donchitos), minus its 49 agents, hooks and sprint process.

## 1. Idea: find the concept
- Ask at most 3 questions: the feeling or fantasy, the platform/audience, and the time budget (jam weekend, month, longer).
- Pitch **3 contrasting concepts**, each: one-line hook, the core verb (what the player *does* every
  few seconds), why it's fun, the riskiest assumption, and a scope size (S/M/L).
- The user picks or remixes one. Never start building before a pick.

## 2. Brief: one page, not a design bible
Write `brief.md` with these sections: Hook · Core loop (verb → feedback → reward → repeat) · Player
fantasy · Pillars (3 at most, each a sentence you can say "no" with) · Controls · Art & audio direction (2–3
references) · **Out of scope** (the list that saves the project) · Riskiest question · Success = …
For a small change later, add a short "Change" section (what, why, tuning knobs, done-when)
instead of rewriting the brief.

## 3. Engine: choose per game, strategically
Default: **prototype on the web first** (fastest proof of fun, testable in any session), then move only if a row below demands it.

| Pick | When the game needs… | Why / trade-off |
|---|---|---|
| **Web** (Phaser 2D · three.js 3D · PixiJS) | jams, small–medium 2D or stylized 3D, interactive art, portfolio pieces, share-by-link, mobile browser | Zero install; Claude builds *and* plays it (Playwright input + screenshots) in cloud sessions. Weak at huge worlds and console export. |
| **Godot 4** | a real indie release: bigger 2D/3D, tilemaps, physics, animation tools, desktop/mobile export | Free, light, text-based scenes (`.tscn`/`.gd`) Claude writes directly. Install **Godot MCP** (Coding-Solo/godot-mcp) on your own computer when a Godot project starts, so Claude can run the game and read its errors. |
| **Unity** | commercial mobile, AR/VR, Asset Store-heavy projects | Huge ecosystem, C#. Heavy; needs a local machine. |
| **Unreal 5** | high-fidelity/realistic 3D, cinematic, large worlds | Best visuals, heaviest. Use Epic's official `unreal-engine-skills-for-claude-code-plugin` only then. |

State the pick with a one-line reason tied to the brief. Switching later is normal: the web prototype answers "is it fun?" first.

## 4. Prototype: answer one question, fast
- Name the **one question** it answers (e.g. "Is the dash-and-grapple loop fun for 60 seconds?").
- Greybox first: shapes, no art; juice (screen shake, particles, sound) only after the loop is fun.
- Web: one folder, `index.html` + modules, pinned CDN versions. Claude must **play it**: script inputs with
  Playwright, take screenshots at key moments, check the console is clean, and fix it before handing over.
- Timebox it. Finish with a verdict: **Proceed** (what's proven) · **Pivot** (what to change) · **Kill** (what was learned).
- Reuse the house visuals when they fit: `web-effects` (Paper Shaders, R3F), `line-art`, the voxel
  technique in `qr-anamorph`. SFX: `sound-design` skill (earshot: game set, takes, levels). Music: ACE-Step 1.5 locally (bookmarked).
  3D: `threejs-ref` (r186 topics). Trailers: `video` skill (HTML → MP4).
- Realistic/organic 3D models (animals, characters, props): don't hand-code them in three.js. Generate a 4-view
  turnaround (front, left, back, right; same lighting, plain background) with an image model (prompting:
  `web-effects/reference/image-prompting.md`), then Krea
  `generate_3d` with `tripo/h3.5` (multiview, GLB; quote first with `preflight`). Hunyuan3D 3.6 / Meshy 7.5 also take
  4 views. Rig-ready low-poly: `tripo/p2` (quads, FBX). Rigging is a separate step. Costs the user's credits: ask first.

- Menus and HUD: apply `${CLAUDE_SKILL_DIR}/../web-effects/reference/ui-craft.md` where it serves the game's style
  (contrast, hierarchy, tabular digits for scores and timers); style follows the game world first.

## 5. Playtest: turn sessions into decisions
Report with: Session info (who, build, minutes) · Focus question · First 5 minutes (did they get it without
help?) · What worked · Pain points · Confusion · **Moments of delight** · Bugs · Top 3 actions.
Separate *what players did* (observed) from *what they said* (opinions). Fix confusion before adding content.

## 6. Balance: find the broken numbers
Read the tuning data (costs, damage, timers, XP curves, drop rates) and the brief. Report: Health
(Healthy / Concerns / Critical) · Outliers (values >2× their peers) · **Degenerate strategies** (one
option dominates; infinite loops of resource gain) · Progression (time-to-next-reward curve, dead zones) ·
fixes as specific number changes. Prefer a small simulation script over guessing.

Before release: `${CLAUDE_SKILL_DIR}/../web-effects/reference/launch-checklist.md` (platform rules, age ratings, privacy, refunds).

## 7. Scope check: protect the finish line
Compare the brief's scope with what exists or is planned. List additions not in the brief, removals, and a
bloat score (% growth). Recommend cuts, starting with what doesn't serve a pillar. Verdict: On track / Trim / Cut hard.
A finished small game beats an unfinished big one.
