---
name: image-prompt
description: Write a ready-to-paste prompt for Nano Banana (or another image model) from the user's idea, using the Google prompting guide. Use when the user asks for an image prompt, a "Nano Banana prompt", or a prompt to generate or edit a picture.
---

# Image prompt

The user pastes the prompt into Nano Banana themselves, so the deliverable is the text, not a generation.
Before writing it, read `../web-effects/reference/image-prompting.md`. That's where the rules for quality live.

Turn the idea into a scene in full sentences: subject, action, place, composition, light, style. Then add whichever
blocks the idea needs:
- **Photoreal:** a photographer's brief (camera, lens, film or sensor, light, texture) and a short "Avoid:" line.
- **Brand or UI work:** HEX colours, named fonts, and each piece of text quoted with its role.
- **Cutouts, stickers, layers, SVG:** state the output mode in the prompt, using the wording from the reference.
- **Edits to an existing image:** one target per edit, and end with the keep clause.

Fill gaps with confident choices that serve the idea rather than asking questions. Ask only when a missing fact
changes the whole image, such as the exact text that has to appear.

Reply with:
1. The prompt in one code block so it copies cleanly. Write it in English prose, not a keyword list.
2. A settings line: aspect ratio, resolution (draft at 1–2K, upscale the chosen one), and any mode to switch on.
3. One or two follow-up edit prompts for the likely next tweak, each ending with its keep clause.

If the user wants me to generate the image instead, use Krea `google/nano-banana-3` and quote the price first.
