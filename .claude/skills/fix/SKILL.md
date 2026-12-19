---
name: fix
description: Fix an error or bug at its root cause with the smallest change, then retest. Use for /fix, "fix this", or a pasted error.
---

# Fix

**Easy bug** (the error shows the cause: typo, missing import, wrong path, bad config): fix it, rerun, done.
Nothing else below applies.

**Otherwise:**
1. **Cause.** Read `lessons.md` here. Reproduce the error, as a failing test if the project has tests. Read the
   code and its callers; check `git log -p` if it "suddenly" broke, and current docs if a library is involved.
   State the cause with its evidence, not the symptom.
2. **Options.** If there's a real choice, give up to three fixes (change, files, risk). Ask if it's a taste or
   product call.
3. **Apply** the smallest change that fixes the cause, not a band-aid guard where the symptom shows. Touch only
   the files it needs. Mention the same bug elsewhere, but don't change it unasked. No comment explaining the fix; the commit message does that.
4. **Retest** what failed and nearby tests. If it still fails, undo that attempt and go back to 1.
5. **Learn.** If this taught something reusable, add one line to `lessons.md`
   (`symptom → cause → what found it`). Keep the file under ~40 lines by merging and pruning.
