# UI craft defaults (guidelines, not rules)

Source: @ryannaghib "20 design tips" reel (2026-11), plus judgment notes. These are **defaults**:
apply them when nothing better is called for, and break them on purpose when the concept or brand
wants something else (a playful portfolio, a game HUD or an editorial layout can bend most of these).
Use them as a final **polish pass** before shipping, not as a checklist that flattens the design.

## Layout & spacing
- **Destructive away from primary.** Keep Delete far from Save: different side, or a different style (text vs filled).
- **More horizontal than vertical padding** on buttons and pills (≈2:1, e.g. 10px × 20px).
- **Headings: more space above than below.** They belong to the content that follows.
- **Stacked text:** space it by the *smaller* text's size, not the larger one's.
- **Mixed sizes on one line align on the baseline**, not the center (`align-items: baseline`).
- **Empty states get a CTA:** say what will appear and offer the first action.

## Type
- **Don't center long paragraphs.** Left-align body text; centering is fine for a short hero line.
- **If everything is bold, nothing stands out.** Body regular; save weight for hierarchy.
- **Tighter line-height for headlines** (≈1.05–1.2) than body (≈1.45–1.6).
- **Sentence case for labels and buttons** ("Save changes", not "Save Changes"). Title case reads louder and slower.
- **Tabular figures in tables** (`font-variant-numeric: tabular-nums`) so digits line up.
- **Button text ≈ 40–50% of button height** (44px button → 16–18px text). A rough ratio, not a formula.

## Color
- **Tinted neutrals, not pure grey.** The reel says "slightly blue"; better: tint toward the *brand* hue (warm
  brand → warm greys). Pure #888 looks unconsidered.
- **Text on colored backgrounds:** use a dark/light *tint of that background's hue* instead of pure black/white.
- **One hue across a color's shade ramp.** Pro refinement: shift the hue a few degrees as shades darken
  (warmer or cooler) to avoid muddy darks. Use OKLCH for even steps.
- **Dark mode: tone brand colors down** (less chroma, adjusted lightness). Full-saturation brand colors vibrate on dark.

## Depth
- **Layered small shadows beat one big blur:** e.g. `0 1px 2px rgb(0 0 0 / .06), 0 4px 8px rgb(0 0 0 / .06),
  0 12px 24px rgb(0 0 0 / .08)`, tinted toward the background hue in warm palettes.

## Forms & copy
- **Buttons say what happens** ("Send message", "Create account"), never "Submit".
- **Labels above fields.** Placeholders vanish on typing, so they're hints at most, never the label.

## Conversion
- **Landing-page primary CTA should feel unmistakably dominant:** size *and* contrast, isolation (space around it)
  and position. Only one primary per view.

## When to bend them
- Playful or experimental sites (see `portfolio-inspo.md`): centered poetic copy, image-based nav, or
  oversized type are valid if they are deliberate and still readable.
- Games: HUD/menus follow the same readability rules (contrast, hierarchy, tabular numbers for scores/timers),
  but style serves the game's world first.
- Pair with a **UX-laws review** (proximity, Von Restorff, Hick, peak-end…) when the user asks for one.
