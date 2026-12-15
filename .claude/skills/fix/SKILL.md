---
name: fix
description: Find the root cause of an error or bug, compare surgical fixes, apply the smallest one that fixes the cause, then retest. Use when the user says /fix or "fix this", or pastes an error, stack trace or broken behaviour and wants it fixed.
---

# Fix: root cause first, smallest real fix wins

A bare "fix this" makes the agent guess, and guesses pile up over rounds until nothing works. Understand the
problem first, then change as little as possible while still fixing the cause. (Method from @aikware's "two
prompts" TikTok, tightened since; lessons from earlier fixes are in `lessons.md`.)

Read `lessons.md` in this folder first. It holds causes and traps found on earlier fixes.

**Scale to the bug.** When the cause is obvious from the error (a typo, a missing import, a wrong path), just fix
it and retest, with no options list. The full steps are for anything where the cause isn't certain.

## 1. Root cause
- Reproduce the error, or find exactly where it's thrown (file:line, the input that triggers it). If you can't
  reproduce it, say so and say what you'd need.
- Where the project has tests, capture the bug as a failing test first. It confirms the cause, and the same test
  proves the fix.
- Read the code involved and what calls it before deciding anything. Check recent changes (`git log -p` on the
  file) when something "suddenly" broke.
- Research when it touches a library or tool: current docs (Context7) or the exact error text, not memory.
- State the cause in one or two sentences, with the evidence. A symptom ("x is undefined") isn't a cause
  ("the fetch resolves after first render, so x is undefined on that render").

## 2. Options, when there's a real choice
Give up to three fixes, each a few lines: what changes, which files, the risk, and what else it could affect.
Don't pad the list with weak options. If one would remove the bug class for good but touches more, include it
and say so.

## 3. Pick and apply
Choose the smallest change that fixes the root cause, not the symptom. A guard like `if (!x) return` where `x`
shows up is a band-aid when the real problem is why `x` is missing. Touch only the files the fix needs, with no
drive-by refactors or reformatting. Say which fix you picked and why in one line. If the choice depends on taste
or product direction rather than evidence, ask instead of picking.

If the same bug pattern exists elsewhere (the same wrong call or format in other files), list where, and leave
those alone unless the user says to fix them.

## 4. Retest
Rerun what failed (the failing test, the command, the page in Playwright) and show it passing. Run the nearby
tests too if there are any. If it still fails, undo that attempt before trying the next idea, so fixes don't
stack, then go back to step 1 with what you learned.

## 5. Improve this skill
If this fix taught something that would make the next one faster (a recurring cause, a misleading error message,
a first guess that was wrong, a check that found it), add one line to `lessons.md`:
`- <symptom> → <real cause> → <what found or fixed it>`. Skip it for one-off typos. Keep the file under about
40 lines: merge similar lines and drop stale ones. If a lesson changes how every fix should run, edit the steps
above instead. Commit it with the fix.
