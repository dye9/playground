---
name: web-effects
description: Vetted libraries for premium website visuals (shader gradients, liquid metal/glass, 3D, generative line art). Use when designing a hero, landing page or visual effect for a site.
---

# Web effects catalog (vetted)

Pick the **lightest** option that gets the look. Every entry below was checked for license,
maintenance and real API names. Pin exact versions (pre-1.0 libraries break between minors).
Add to this list when tool-scout approves a new effects library, instead of creating a new skill.

| Effect | Use | Package (checked version) | License | Notes |
|---|---|---|---|---|
| Moving mesh/grain gradients, liquid metal, fluted glass, lens distortion, god rays, halftone, dithering, water, smoke… (30+) | **Paper Shaders** | `@paper-design/shaders-react` 0.0.82 (`@paper-design/shaders` for vanilla JS) | Apache-2.0 | **First choice.** Tiny WebGL, no three.js. Components: `MeshGradient`, `GrainGradient`, `LiquidMetal` (logo → chrome), `FlutedGlass`, `LensDistortion`, `GodRays`, `Warp`, `Water`, `HalftoneDots`, `Dithering`, `PaperTexture`… Read the props from the package types. Playground: shaders.paper.design |
| 3D gradient blobs/waves with camera presets | **ShaderGradient** | `@shadergradient/react` 2.4.20 | MIT (per npm) | Needs `three` + `@react-three/fiber`, so it's heavier. Use `ShaderGradientCanvas` + `ShaderGradient`, or pick from `presets`. Only if Paper's gradients don't fit. |
| Real 3D scenes, models, interactive objects | **React Three Fiber** | `@react-three/fiber` 9.x + `three` (+ `@react-three/drei` helpers) | MIT | Heavy (~150 KB+ gz). Lazy-load below the fold or behind interaction. |
| Sculpture that's a scannable QR code from one viewpoint only (anamorphic) | **qr-anamorph** skill: read `${CLAUDE_SKILL_DIR}/../qr-anamorph/SKILL.md` | three.js 0.169 + qrcode-generator | MIT | Template + jsQR verifier. Shapes: tree, dome, wave, any .glb; wrap mode for smooth models. |
| Live web page as a 3D texture (interactive DOM on a mesh) | **HTML-in-Canvas** | `<canvas layoutsubtree>` + WebGL `texElementImage2D` | web platform | Chrome 157+ behind a flag only: experiments and extensions, never the only path on a public site. Feature-detect and fall back. See portfolio-inspo "Toilet Paper". |
| Hanging/unrolling paper, flags, ribbons (cloth) | Verlet cloth on a three.js plane grid | three.js | MIT | ~100 lines: positions + previous, gravity, damping ≈0.985, 6–8 distance-constraint iterations, collisions. Draw your own text/images to a canvas texture. |
| Subject drawn as a crowd of emojis (video/image/webcam → emoji mosaic) | **emoji-mosaic**: `projects/emoji-mosaic/` in dye9/playground (README has the TouchDesigner steps) | WebGL2 single pass, no library | Noto atlas OFL; code ours | Same shader in web + TD GLSL TOP. Brightness picks the emoji; overlap, scatter, reel timeline built in. |
| Generative line drawings / draw-on SVG | **line-art** skill: read `${CLAUDE_SKILL_DIR}/../line-art/SKILL.md` (manual-only) | ln + vpype | MIT | Static SVG output: lightest of all, no JS runtime. |
| Apple-style "liquid glass" UI | CSS first | `backdrop-filter: blur() saturate()` + SVG `feDisplacementMap` | — | Skip `liquid-glass-js` (stale since mid-2025). The SVG displacement only renders in Chromium, so give Safari/Firefox a frosted-blur fallback. For a glass *visual* (not UI chrome), use Paper's `FlutedGlass`/`LensDistortion`. |

**Interactions + sounds (kept locally):** `bencho/INDEX.md` (43 UI blocks, 30 sounds), `bencho/starter/`, and `scripts/pull-component.sh` to fetch any other UI library's component.
**Sound design** (UI/game/video sound effects from words, level checks): `${CLAUDE_SKILL_DIR}/../sound-design/SKILL.md` (earshot).
**Choosing animation/scroll/UI libraries** (GSAP, Lenis, Motion, Rive, OGL, PixiJS…): `reference/motion-stack.md` (by job, pinned, with licenses).
**three.js work:** read the matching topic in `${CLAUDE_SKILL_DIR}/../threejs-ref/topics/` (r186 API, breaking changes).
**Video of any of this** (promo, reel, trailer): see `${CLAUDE_SKILL_DIR}/../video/SKILL.md` (HTML → MP4).
**Before launch:** `reference/launch-checklist.md` (legal, privacy, cookies, accessibility, asset rights; by what the site does).
**Polish pass:** before shipping any UI, skim `reference/ui-craft.md` (spacing, type, color, form and CTA
defaults; guidelines to bend on purpose, not rules).
**Generated images** (heroes, stickers, cutouts, parallax layers, edits): `reference/image-prompting.md`.
**Inspiration:** for portfolio or personal sites, read `reference/portfolio-inspo.md` (teardowns of
award-level playful portfolios: object-metaphor heroes, physical motion, textures, playful CTAs).
**Taste:** the user's own likes and the reasons, `reference/taste.md`; read it when picking a look or motion.

## Rules for shipping
- **One shader per view.** WebGL contexts are limited (~16) and each costs GPU/battery.
- **Fallbacks:** render a static image or CSS gradient first, then mount the shader client-side
  (`dynamic(..., { ssr:false })` in Next.js). Respect `prefers-reduced-motion` (Paper: `speed={0}`).
- **Performance:** cap the canvas at about 2× DPR, pause when off-screen (IntersectionObserver),
  and test on a mid-range phone.
- **Text on effects:** check contrast against the brightest frame; add a scrim if needed.
- **Verify visually:** screenshot with Playwright. Headless Chromium uses software WebGL, so
  allow a second or two to render before the shot.
- Repos are reference code, not assets: lift only the effect you need into the project, on a branch.
