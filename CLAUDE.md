# playground

Toolkit repo for a solo creative: websites, UI/UX, brand and visual assets, games. Skills live in
`.claude/skills/` and ship as the `creative-toolkit` plugin (`.claude-plugin/marketplace.json`), every tool
verdict in `.claude/toolkit/registry.md`, small experiments in `projects/`. Real sites and games get their own
repo via `new-project`. The day-to-day loop is in `WORKFLOW.md`.

## How I like to work
- A reel, TikTok, post or screenshot of a tool means: run `tool-scout` (verdict, ROI /25, log it).
- Changes go through a PR that you open and merge yourself, once the `check` CI run passes
  (`python3 scripts/check.py` runs the same check locally). Commit messages start with a type: `feat:`, `fix:`,
  `docs:`, `chore:`. Registry-only notes: commit and push to the working branch, no PR.
- Skills must use `${CLAUDE_SKILL_DIR}` paths, not `.claude/skills/...`, so they also work as a plugin in other repos.
  Add a new skill to `.claude-plugin/marketplace.json` too; the check fails otherwise.
- Ask before spending paid credits (Krea, ElevenLabs and other generations).
- Humanize text only when I ask for it.
- UI and animation kits stay in the back pocket: reach for them when a project needs them.
- Short, blunt answers. Give a recommendation, not a survey of options.

## Gotchas
- `gh` porcelain fails here (GraphQL is refused): use `gh api` REST, e.g. `gh api repos/dye9/playground/pulls --input pr.json`,
  then `gh api -X PUT repos/dye9/playground/pulls/<n>/merge -f merge_method=squash` (only squash is enabled).
- A new or changed skill only loads in sessions started after its PR merges to `main`.
