---
name: humanize
description: Rewrite text so it reads like a specific person wrote it, by removing AI writing tells (stock vocabulary, filler, contrast patterns, flat rhythm). Run only when the user asks to humanize text.
disable-model-invocation: true
argument-hint: "[text or file to humanize] [optional: a sample of your own writing]"
---

# Humanize text

Runs **only on request**. Based on Wikipedia's "Signs of AI writing" (descriptive, not proof: humans write
this way too). The aim is writing that sounds like **one real person**, not defeating a detector.
Never promise a text will "pass" detection; no method can.

## Process
1. **Voice first.** If the user gave a sample of their own writing, note its sentence length, punctuation,
   vocabulary level, humor, swearing/slang, and how it opens and ends. No sample? Ask for a paragraph, or
   proceed with plain, direct, conversational English and say so.
2. **Fix the meaning before the surface.** Most "AI feel" is emptiness, not vocabulary. Cut sentences that only
   announce or summarize, replace vague claims with a specific (name, number, example, small story), and keep
   a real opinion where the original hedged.
3. **Rewrite**, keeping every fact, name, number and the user's intent unchanged. Never invent facts,
   quotes, sources or personal experiences. Don't add fake typos or errors.
4. **Check:** `python3 -I .claude/skills/humanize/scripts/tells.py file.txt` (or pipe text in). It counts tells
   offline with no model usage. Fix what it flags if it makes the text better; ignore false alarms (a
   word that fits is fine). Re-read once for rhythm out loud.
5. **Return the rewrite**, plus a one-line note of what changed. Don't dump the checklist.

## What to change
- **Stock vocabulary** (replace with the plain word): additionally, align with, boasts, bolstered, crucial,
  deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate,
  landscape (abstract), meticulous, pivotal, robust, showcase, tapestry, testament, underscore, valuable,
  vibrant. Also: leverage, seamless, unlock, elevate, game-changer.
- **"Serves as / stands as / functions as"** → **is / are**. Plain `is` and `has` are human.
- **Contrast pattern** ("not just X, but Y", "it's not X, it's Y", "more than just"): state the point once, directly.
- **Corrective disclaimers** (mid-2026 tell): "rather than [verified]", "does not establish", "should not be
  confused with". Cut unless truly needed.
- **Rule of three:** triplets everywhere ("fast, simple, and powerful"). Use two, or one, or four. Vary it.
- **Filler frames:** "In today's...", "It's worth noting", "In conclusion", "Overall,", "When it comes to",
  "plays a crucial role", "a testament to". Delete; start with the content.
- **Stiff synonyms** → plain ones: used (not utilized), wrote (not authored), tried (not attempted), moved (not relocated).
- **Chatbot leftovers:** "I hope this helps", "Certainly!", "Let me know if...", "Here is a...". Remove.
- **Formatting tells in prose:** Title Case headings → sentence case; heavy **bold**; bullet lists with bold
  lead-ins (`- **Label**: ...`); emoji section markers; headings used as decoration. Use paragraphs unless a
  list is truly a list.

## Rhythm and punctuation (the part simple rules miss)
- **Em dashes:** the reel's "ban them all" is outdated. Newer models avoid them, and the new tell is *flat*
  prose made only of commas and periods. Don't ban; **vary**: use a colon, parentheses, a question, a short
  fragment, a semicolon where each fits. Zero or a few em dashes is fine. A text full of them is not.
- **Vary sentence length** on purpose: a long one, then a short one. Fragments are allowed. Start some sentences
  with "And" or "But" if the voice allows.
- **Human habits worth keeping:** qualifiers ("pretty", "probably", "I think"), the occasional wordy phrase
  ("in order to", "the fact that"), a specific opinion, a detail only the writer would know.

## Limits and ethics
- If the user must disclose AI help (school, journals, some employers, platform rules), say so briefly and
  leave the decision to them. Don't help hide authorship where it's prohibited.
- Rewriting a user's own draft, marketing copy, emails and posts is fine. Never fabricate experience or credentials.
- Not suited to legal, medical or technical text where precise wording matters: edit lightly and flag it.
