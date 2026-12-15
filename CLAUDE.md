# playground

Toolkit repo for a solo creative: websites, UI/UX, brand and visual assets, games. Skills live in
`.claude/skills/`, every tool verdict in `.claude/toolkit/registry.md`, finished pieces in `projects/`.

## How I like to work
- A reel, TikTok, post or screenshot of a tool means: run `tool-scout` (verdict, ROI /25, log it).
- Skill changes go through a PR that you open and merge yourself. Registry-only notes: commit and push
  to the working branch, no PR.
- Ask before spending paid credits (Krea, ElevenLabs and other generations).
- Humanize text only when I ask for it.
- UI and animation kits stay in the back pocket: reach for them when a project needs them.
- Short, blunt answers. Give a recommendation, not a survey of options.

## Gotchas
- `gh` porcelain fails here (GraphQL is refused): use `gh api` REST, e.g. `gh api repos/dye9/playground/pulls --input pr.json`,
  then `gh api -X PUT repos/dye9/playground/pulls/<n>/merge -f merge_method=merge`.
- A new or changed skill only loads in sessions started after its PR merges to `main`.
