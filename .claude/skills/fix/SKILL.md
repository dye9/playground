---
name: fix
description: Find the root cause of an error or bug, compare three surgical fixes, apply the one with the least impact, then retest. Use when the user says /fix or "fix this", or pastes an error, stack trace or broken behaviour and wants it fixed.
---

# Fix: root cause first, smallest fix wins

A bare "fix this" makes the agent guess, and guesses pile up over rounds until nothing works. Understand the
problem first, then change as little as possible. (Method from @aikware's "two prompts" TikTok, plus what this
repo has learned since, in `lessons.md`.)

Read `lessons.md` in this folder first. It holds causes and traps found on earlier fixes.

## 1. Root cause
- Reproduce the error, or find exactly where it's thrown (file:line, the input that triggers it). If you can't
  reproduce it, say so and say what you'd need.
- Read the code involved and what calls it before deciding anything. Check recent changes (`git log -p` on the
  file) when something "suddenly" broke.
- Research when it touches a library or tool: current docs (Context7) or the exact error text, not memory.
- State the cause in one or two sentences, with the evidence. A symptom ("x is undefined") isn't a cause
  ("the fetch resolves after first render, so x is undefined on that render").

## 2. Three surgical fixes
Give three options, each a few lines: what changes, which files, the risk, and what else it could affect. At
least one should be the smallest possible change. If one of them would remove the bug class for good but touches
more, include it and say so.

## 3. Pick and apply
Choose the fix that solves the root cause with the least overall impact. Touch only the files it needs, no
drive-by refactors or reformatting. Say which you picked and why in one line. If the choice depends on taste or
product direction rather than evidence, ask instead of picking.

## 4. Retest
Rerun what failed (the command, the test, the page in Playwright) and show it passing. Run the nearby tests too
if there are any. If it still fails, go back to step 1 with what you learned; don't stack another guess on top.

## 5. Improve this skill
If this fix taught something that would make the next one faster (a recurring cause, a misleading error message,
a first guess that was wrong, a check that found it), add one line to `lessons.md`:
`- <symptom> → <real cause> → <what found or fixed it>`. Skip it for one-off typos. Keep the file under about
40 lines: merge similar lines and drop stale ones. If a lesson changes how every fix should run, edit the steps
above instead. Commit it with the fix.
