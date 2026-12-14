# Image generation & editing (Nano Banana 3 and peers)

From Google's "Ultimate Nano Banana 3 prompting guide" (Google Cloud blog, 2026-12-08). Via the Krea MCP:
`google/nano-banana-3` (generate/edit, up to 8K), `google/nano-banana-3/layers` (split into ≤6 aligned PNG layers).
Check `get_model_schema` for which options (thinking level, transparency, SVG) Krea exposes. Spends the user's
credits: quote with `preflight`, ask first.

## Writing the prompt
- **A scene, not keywords:** subject + action + location + composition + style/specs. Leave room for copy when it's
  a hero ("cup in the left third, clean space on the right for copy").
- **Realism = a photographer's brief:** camera/lens/film/light + texture + a short "Avoid:" list (airbrushed skin, HDR, CGI sheen).
- **Positive framing** ("empty cobblestone street", not "no cars"); keep negatives for exclusions ("no logos, no watermarks").
- **Brand:** HEX colours, named web fonts, quoted copy with its role (headline, CTA).

## Editing (the four habits)
1. End every edit with a **keep clause**: "Keep X, Y, Z identical. Change nothing else."
2. **Target one element** by position, "image 2", or a coloured mark; use a mask when pixels must stay locked
   (mask the object + its shadow + reflection, base ≤ 2K).
3. **Turn on the mode** (transparent, layered SVG, upscale) *and* say it in the prompt.
4. **Branch from an approved master** in 1–2 hops (not long chains); draft at 1–2K, **upscale last**.

## Use cases for our work
- **Stickers, logos, product cutouts:** "isolated on a transparent background, thick even white die-cut contour,
  generous margin, no cast shadow"; don't mention floors/plinths.
- **Parallax / 2.5D game art and hero sections:** layers model, name every depth plane, ask to "restore hidden
  areas", high thinking so layers stay at original positions.
- **Editable ads/slides:** "layered SVG with live editable text", each text string quoted with its role.
- **3D turnarounds** (front/left/back/right, same light, plain background) feed `game-design`'s multiview → 3D step.
