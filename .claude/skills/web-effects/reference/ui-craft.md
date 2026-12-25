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
- **Size icons from the text, not in pixels.** Inline icons `width/height: 1.25em` (≈ the line's cap-to-descender height; `1em` for dense UI), stroke weight matched to the font weight, `gap: 0.4em`. Then they scale with the label. Hardcoded px icons are a tell of AI-made UI.

## Color
- **Tinted neutrals, not pure grey.** The reel says "slightly blue"; better: tint toward the *brand* hue (warm
  brand → warm greys). Pure #888 looks unconsidered.
- **Text on colored backgrounds:** use a dark/light *tint of that background's hue* instead of pure black/white.
- **One hue across a color's shade ramp.** Pro refinement: shift the hue a few degrees as shades darken
  (warmer or cooler) to avoid muddy darks. Use OKLCH for even steps.
- **Dark mode: tone brand colors down** (less chroma, adjusted lightness). Full-saturation brand colors vibrate on dark.
- **Muted text still passes contrast.** Captions and meta text need 4.5:1 too; the light-grey caption is the most common fail.

## Depth
- **Layered small shadows beat one big blur:** e.g. `0 1px 2px rgb(0 0 0 / .06), 0 4px 8px rgb(0 0 0 / .06),
  0 12px 24px rgb(0 0 0 / .08)`, tinted toward the background hue in warm palettes.

## Forms & copy
- **Buttons say what happens** ("Send message", "Create account"), never "Submit".
- **Labels above fields.** Placeholders vanish on typing, so they're hints at most, never the label.

## Feel & trust
- **Speed is UX:** respond to every tap within ~100 ms (pressed state, optimistic update); show a skeleton
  shaped like the real content past ~300 ms; never a blank screen. Reserve space for images/fonts (no layout shift).
- **Feels-fast checklist:** show cached data first, refresh behind it (stale-while-revalidate); blurred/dominant-colour
  image placeholders; debounce search ~200ms and abort old requests so stale results never overwrite new ones;
  `srcset`/`sizes` + AVIF/WebP so phones never get desktop images; prefetch the next page on hover/`touchstart`;
  preload the main font with a size-matched fallback (`size-adjust`) so text doesn't jump; virtualize lists only
  past ~500 rows (it breaks Ctrl+F); fire on `pointerdown` only for tabs/menus/selection, never for destructive or
  draggable actions (people press, then drag away to cancel).
- **Errors build trust when they're specific:** say what happened, keep the user's input, give the fix
  ("Card declined. Try another card or check the expiry date."), place the message next to the field. Never blame the user.
- **Micro-animations are short and purposeful:** 120–250 ms, ease-out, on state changes only (press, toggle,
  success); honour `prefers-reduced-motion`.
- **Less on screen:** one job per view; progressive disclosure for the rest.
- **Show people their own numbers** (progress, streaks, stats) in dashboards and games; it's the most-read content.

## Polish details (the "make it pop" vocabulary)
- **Type:** big headlines get negative tracking (≈ -0.01 to -0.03em), small caps/labels get positive;
  keep `font-kerning: normal`; no widows/orphans (`text-wrap: balance` on headings, `pretty` on paragraphs);
  body line length 45–75ch; pick fonts with a generous x-height for small UI text.
- **Optical center:** visually center icons/play triangles/text in pills by eye, nudging slightly up/right; math center looks low.
- **Touch & safe areas:** targets ≥ 44×44px (pad the hit area, not the icon); respect `env(safe-area-inset-*)` on full-bleed mobile.
- **Affordance:** things that act look actionable (fill, border, cursor, pressed state); things that don't, don't.
- **Motion:** origin-aware (menus/popovers grow from the trigger: `transform-origin` at the anchor);
  interruptible (CSS transitions or springs, never fixed keyframes for hover/toggle, so reversing mid-way is smooth);
  stagger list items 20–40ms, cap the total ≈ 300ms; shared-element transitions (View Transitions API) for card → detail.
- **Combo box over a long `<select>`:** type-to-filter for 10+ options (countries, fonts).

## Conversion
- **Landing-page primary CTA should feel unmistakably dominant:** size *and* contrast, isolation (space around it)
  and position. Only one primary per view, and per card or dialog too: the second action goes secondary.

## Corners that look native (concentric + squircle)
From the @guhmp4 "day 3" reel (Apple's corner concentricity, iOS 26). Checked 2026-12-02.
- **Nested corners share a centre:** inner radius = outer radius - padding (never below ~4px; 0 if the gap is
  bigger than the outer radius). A 24px card with 8px padding holds a 16px image, not another 24px one.
  Mismatched nested radii are the single most common "looks amateur" tell.
- **Web:** set it once with variables so it survives resizing:
  `.card { --r: 24px; --pad: 8px; border-radius: var(--r); padding: var(--pad); }`
  `.card > * { border-radius: max(4px, calc(var(--r) - var(--pad))); }`
- **Squircle (smooth, Apple-style) corners on the web:** `corner-shape: squircle` next to `border-radius`.
  Chromium 139+ and Firefox 163+; Safari only from 27.3 desktop, not iOS yet (caniuse, Dec 2026). Wrap it in
  `@supports (corner-shape: squircle)`: other browsers keep normal rounded corners, which is a fine fallback.
  A squircle looks less round than the same radius, so bump the radius ~1.5x inside that block.
- **SwiftUI (iOS 26+):** `.containerShape(.rect(cornerRadius: 24))` on the parent, `ConcentricRectangle()` for the
  children (`corners: .concentric, isUniform: true` keeps all four rounded). Older iOS: `ContainerRelativeShape`.
  Use `RoundedRectangle(cornerRadius:style: .continuous)` for squircles.
- Games/UI kits: same rule for nested panels, buttons in dialogs, and slots in inventories.

## Avatars (no grey ghosts)
Source: @designmotionhq reel (2026-12).
- **No photo:** two initials on a color picked by hashing the name (same person, same color everywhere). Check initials-vs-fill contrast (4.5:1) on every palette color.
- **Shape carries meaning:** circles for people, rounded squares for teams/orgs.
- **Stacks:** overlap ~30% with a 2px ring in the surface color; after four faces show `+N`.
- **Status dot:** ~25% of the avatar, bottom right, same 2px ring.
- **Fixed sizes** (24/32/40/64px), initials at ~40% of the diameter. Always set `alt` or `aria-label` with the full name.

## When to bend them
- Playful or experimental sites (see `portfolio-inspo.md`): centered poetic copy, image-based nav, or
  oversized type are valid if they are deliberate and still readable.
- Games: HUD/menus follow the same readability rules (contrast, hierarchy, tabular numbers for scores/timers),
  but style serves the game's world first.
- Pair with a **UX-laws review** (proximity, Von Restorff, Hick, peak-end…) when the user asks for one.
