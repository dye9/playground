# Edward Skeletrix: Phase 4, Visual Design, and How It Was Applied

*Written 2026-12-05. Sources: his website (edwardskeletrix.com, also served at edwardkingbassiv.com) captured on 2026-12-05; the* Body of Work *cover and singles grid (Genius, Wikipedia); Instagram captions (Phase 1b); critics' descriptions (Phase 1).*

## 1. What his visual language is

He works in **two opposite worlds**, and the contrast between them is the signature.

### World A: the room (his website, 2026)
- **Format:** the homepage is not a page. It's a **WebGL game room** in a low-poly, PS1-era horror style: a dim cell behind bars, a pixelated figure, a body on the floor, dashed floor-tile lines. A hidden **"CONSOLE"** with a `>` prompt ("Esc close"). It runs on Shopify, so the store sits inside the game. *(This also supports Phase 2's prediction 1: work arriving inside non-music containers.)*
- **HUD:** a red pixel **timer (2:47)** and **three red pixel hearts**, top right. That's the only bright colour on screen.
- **Colours (read from the site's code):**
  - background `#05070D`, a blue-black, not neutral black
  - alarm red `#FF2438`, used only for the HUD
  - ice white `#EEF0FF`
  - lavender grey `#C7CDEA` for links
  - corners: 4px radius
- **Type:** plain `system-ui` (the device's own font), and **every text size is 16px**. No typographic hierarchy at all. The game does the talking.
- **Texture:** low resolution, visible pixels, dim and cold light. Matches the 2023 "dim color palette and rough resolution preference" (Welcome, 2025).

### World B: the gallery (*Body of Work*, Instagram, shows)
- **Standard cover:** almost empty white, a pale square case and a clear disc. Clinical, plastic and transparent. That echoes the materials in his wall labels ("Transparent Thermoplastic Polyurethane Pleated Sheets").
- **Singles cover:** a vertical column of numbers, 1–26. The tracklist itself becomes the image.
- **Captions written as wall labels:** dimensions, materials and his legal name ("111" x 72" / By Edward King Bass IV / …"). Or a single line ("This is not designer.").
- **Self-timer photography:** "If I'm in the picture, it was taken on a self-timer."

### Rules that run through both
1. **One loud colour, used for a signal only.** Red appears only where it means something: time, life, danger.
2. **Plain type and no styling.** The format carries the meaning (a game, a wall label, a numbered list), not fonts.
3. **Borrowed formats:** game HUD, museum label, numbered series, console.
4. **Subtraction:** empty white, blank captions, few elements.
5. **Small "off" touches:** double periods (".."), misspellings, cold blue instead of neutral black.

## 2. How it was applied to your two pages

| His rule | On your pages | Why it doesn't hurt usability |
|---|---|---|
| Two worlds | **Light theme = the gallery** (white, cool plastic greys, wall-label headers). **Dark theme = the room** (his exact blue-black, ice text, alarm red). | It follows your phone's light or dark setting, so there's nothing to switch. |
| His site's font | `system-ui` for all reading text | Loads instantly; the clearest font on any device. |
| Pixel HUD | **Silkscreen** pixel font only for numbers and short labels (timer, stage numbers, rule numbers, progress), never for sentences | Pixel fonts are hard to read in paragraphs, so they're kept to a few characters at 15px or larger. |
| Timer and three hearts | The card's pause is now a **working 1:30 timer** with three pixel hearts: leave, change, accept | Turns the picture into a tool. Large tap targets, and a screen reader announces only the start and the end. |
| Wall labels | Page headers are written as wall labels (title / attribution / medium and year) | Same information as before, just formatted differently. |
| Red as a signal | Red marks only the timer, stage 5 (the door), the "don't" items and progress | Red text passes WCAG AA contrast in both themes (darker red `#C8102E` on white, his `#FF2438` on blue-black). |
| Numbered series | Rules, practices and stages carry pixel numbers; progress is a 20-segment pixel bar | Shows at a glance how far you are. |
| Subtraction | Decoration removed; no images behind text | Cleaner to scan. |
| ".." | One line at the very bottom of each page | A nod to him that never gets in the way. |

**Making it easier for you:** the two pages link to each other; the guide has a **sticky jump bar** to every section; worksheets show "Saved in this browser"; nothing loads except one small font.

## 3. What was deliberately not borrowed
- **The single 16px size.** Without the game around it, flat type would make the guide hard to scan, so headings keep their hierarchy.
- **Low-res, dim imagery behind text.** It would fail contrast.
- **The WebGL room itself.** Heavy, and it blocks users without WebGL. It would add friction to a page you open every week.
