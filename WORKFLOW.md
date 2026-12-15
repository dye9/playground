# Workflow

How a website or game goes from idea to live. One page on purpose.

## The shape
```
dye9/playground   toolkit: skills (installed everywhere as a plugin), tool log, small experiments
dye9/<project>    one repo per real site or game, made with /new-project
```
Inside a project: `main` is always live. Every change is a short-lived branch with its own preview link,
merged by PR once its checks pass. No long-lived `dev` branch: the preview link is the staging site.

## The loop
1. **Plan.** "Interview me until you could write the brief." For anything big, start with `sharpen:`.
   New project? `/new-project`. A game? `game-design` writes `brief.md` first.
2. **One task, one worktree.** In Orca, each task is its own worktree and branch (`feat/hero-scroll`,
   `fix/mobile-nav`), so parallel agents never touch the same files. Two tasks that edit the same files
   run one after the other, not side by side.
3. **Prompt with a finish line.** Goal, reference, "be ambitious: …", **Done = …**, and the proof you want.
4. **Small commits** with a type prefix: `feat:` `fix:` `style:` `refactor:` `docs:` `chore:`.
   One commit, one idea. Easy to read, easy to undo.
5. **PR, even solo.** CI runs, Vercel posts a preview link. Open the link on your phone.
   For big changes: "have a fresh reviewer check this against the brief, gaps only, skip style."
6. **Read before you merge.** "Explain this diff like I'm reviewing it: what changed, what could break."
   That's how you learn the code instead of just owning it.
7. **Squash-merge.** `main` gets one clean commit per change and deploys. The branch deletes itself.

## When things go wrong
- An error: paste it and `/fix`.
- Two failed corrections: stop, start a fresh session with one better prompt.
- A bad merge: revert the PR in GitHub (one click), never force-push `main`.

## Setup on a new computer (once)
```
claude plugin marketplace add dye9/playground
claude plugin install creative-toolkit@dye9 --scope user
```
Then every repo, Orca worktree and desktop session has the toolkit. Update later with
`claude plugin update creative-toolkit@dye9`.

## Terminal, the minimum
`cd folder` move · `ls` list · `git status` what changed · `git log --oneline -5` recent history ·
`claude` start Claude here · `claude -w feat-x` Claude in a new worktree · `npm run dev` run the site.
