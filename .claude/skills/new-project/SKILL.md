---
name: new-project
description: Set up a new website or game repo from the starter (CLAUDE.md, CI, toolkit plugin, branch rules, Vercel). Use when starting a new project or its repo.
---

# New project

Every real website or game gets its own repo; `dye9/playground` stays the toolkit. Done = the repo has the
starter files, `main` is protected, CI passes on the first PR, and (for sites) Vercel posts a preview link.

1. **Repo.** On the user's computer: `gh repo create dye9/<name> --private --clone`. In a cloud session the
   user creates the empty repo on github.com and adds it to the session (`add_repo`). Use kebab-case names.
2. **Starter.** Copy `${CLAUDE_SKILL_DIR}/starter/` (dotfiles included: `cp -r starter/. <repo>/`). It brings
   `CLAUDE.md`, `.claude/settings.json` (loads this toolkit), CI, a PR template, `.gitignore`, `.worktreeinclude`.
3. **Stack.** Games: run `game-design` first and follow its engine pick. Sites: the lightest stack that fits
   (plain Vite for one-pagers and web games, Next.js only when it needs routing, server code or CMS).
   Fill in the `CLAUDE.md` blanks: what it is, the exact dev/test/build commands, the done-check, gotchas.
4. **First commit** on `main` (`chore: scaffold from starter`), push.
5. **Rules.** `bash ${CLAUDE_SKILL_DIR}/scripts/protect.sh dye9/<name> ci`: squash-merge only, branches
   deleted after merge, `main` protected (PRs, CI must pass, no force-push or deletion).
6. **Vercel** (sites and web games): import the repo, either with the Vercel tools if connected or by the user
   at vercel.com/new. Every PR then gets a preview link, and merging to `main` deploys. Ask before creating it.
7. **Prove it:** open a tiny PR (e.g. README), show the green CI run and the preview link, then merge.
