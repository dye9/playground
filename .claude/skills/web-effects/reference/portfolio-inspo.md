# Portfolio inspiration: teardowns (studied 2026-11-30)

Source: @iryna_lupan "inspo" reel. Pulled via Firecrawl (screenshots + raw HTML). mikes.cv was
offline (Vercel deployment paused), so it isn't covered.

## The shared playbook (what makes all of them feel premium)
1. **One tactile object as the hero.** A Tamagotchi, a desk, postage stamps, glass keychain
   charms, a boarding pass. The site *is* the object; navigation is "playing with it".
2. **Mostly 2D faking 3D.** Pre-rendered PNG/WebP/AVIF layers + CSS/JS motion beat real 3D for
   crispness and weight. Only TanTan uses real WebGL (three.js), and it earns it with glass.
3. **Physical motion, not UI motion.** Pendulum sway from a real pivot point, springs with
   overshoot (`cubic-bezier(0.34,1.56,0.64,1)`), drag → spring back, neighbours nudged on contact.
   Ease-out `cubic-bezier(0.22,1,0.36,1)` for entrances.
4. **Texture everywhere, subtly.** Paper grain, SVG noise/displacement filters, a faint grid,
   pixel rasters on type. Warm off-whites (cream, bone), never pure #fff panels on #000.
5. **Type pairing:** an editorial serif or pixel display font + a small mono for labels; lowercase,
   first-person, playful voice ("water my plant!", "FEED ME", "Looking for my keys.").
6. **A playful CTA instead of a contact form:** water the plant to grow it, feed the fish,
   tap to enter, peel stickers. The reward is a tiny state change.
7. **Craft details:** reduced-motion stills, light/dark asset swaps, hover captions ("featured at…"),
   "last updated" stamps, accessible hidden nav (`sr-only`) behind image-based navigation.
8. **Light stacks.** Astro, Next.js + Tailwind/CSS modules, or plain three.js from a CDN
   import map. No page builders.

## Site by site

### urjasrivastava.com: "welcome to my studio" (illustrator)
- **Stack:** Next.js (Turbopack) + Tailwind. Everything is images; almost no JS libraries.
- **Hero:** an *animated WebP* of her desk (plant, lamp, clock gently moving), with a
  `<picture><source media="(prefers-reduced-motion: reduce)">` still. Cheap and perfect.
- **Artboard scaling:** one CSS var `--k: min(100vw/2400, 100dvh/1350)`; every size/position is
  `calc(N * var(--k))`, so the whole composition scales like a Figma frame. Great for illustration sites.
- **Nav:** words in the "Lowres Pixel" font with *hand-drawn underline/scribble images* positioned
  per word; separate dark-mode image variants crossfade (opacity 300ms).
- **Projects:** a grid of "prints" with tiny random rotations (±2°) and offsets, soft two-layer
  shadows, rotate from top-center like pinned paper; hover reveals a pixel-font caption above.
- **Contact:** "water my plant!" Drag the watering can (spring `cubic-bezier(0.34,1.56,0.64,1)`,
  420ms) onto the plant; 4 growth-stage images crossfade (opacity 450ms, scale 700ms ease-out).
- **Rebuild:** easy. Illustrations + Tailwind + ~60 lines of drag JS (Pointer Events).

### cindyly.design: Tamagotchi keychain (product designer)
- **Stack:** Astro (component islands: StickerBoard, ProfilePrints, QuestsGallery, RedditReel)
  + GSAP + Microsoft Clarity analytics. Font: EditorialNew (serif) + mono.
- **Hero:** the headline reads *across* the device: "I craft for [tamagotchi] emotion." The toy is
  layered PNGs (`tama_layers/`): shell, screen, buttons. A pixel goldfish swims in the screen;
  "FEED ME" drops food. Clicking opens an expanded tank.
- **Motion structure (smart):** the chain hangs *outside* the tilt wrapper so it stays plumb while
  the shell pivots from the key loop; a separate inner wrapper does a slow continuous sway, so it
  reads as *hanging*, not placed. Name charm "cindy" swings with the chain.
- **Pixel serif:** "emotion." gets an SVG filter raster (morphology + sampling) tuned per DPR:
  2px vs 3px blocks, sub-pixel fatten so italic hairlines don't break. Obsessive and worth it.
- **Atmosphere:** a blurred "sky" (two gradient layers + wisps through an SVG displacement filter
  so the edges roll like smoke), a 24px grid layer above film grain, GSAP falling four-point
  stars on a "runway" that scrolls hero → works.
- **Other bits:** a macOS-style dock (works / quests / profile), typewriter text, two "digicam
  prints" clipped together, a sticker board with peel (clip-path + mirror) and a white
  morphology outline, status pulses (live / shipped / building).
- **Rebuild:** medium-hard. Layered renders (Krea can make them) + GSAP + SVG filters.

### billguo.me: postage stamps (visual & interaction designer)
- **Stack:** Next.js (Turbopack) + CSS Modules, AVIF stamp images at multiple sizes, a canvas
  "bloom" glow layer behind the hero, JSON-LD for SEO.
- **Look:** cream paper, editorial serif headline ("Making brand systems and the interfaces they
  live in."), mono uppercase micro-labels in a newspaper-like column grid (MENU / STAMPS / PROFILE /
  NOW). Each project is a perforated **stamp** in a tossed pile, softly blurred at depth (a
  depth-of-field fake via CSS blur), a "SPECIMEN (COMING SOON)" pill.
- **Interaction:** a works *drawer* with a drag handle (bottom sheet); Esc to go back; "Copied!"
  feedback on email; collectible stamp marks in the header.
- **Rebuild:** medium. Stamp mask (SVG perforated edge) over each project image, tossed layout
  with random rotation, blur by z-depth, a canvas glow.

### tantan-keychain.vercel.app: glass-stone assistants (experimental)
- **Stack:** *vanilla* three.js r169 via an import map from jsDelivr, no framework. Web Audio
  (`AudioContext`) for clinks, live weather/time ("San Francisco, 61°F, rain, 5:20 PM").
- **Hero:** "Looking for my keys. [Tap to enter]" on a dusk gradient. The tap is also what
  unlocks audio (browsers require a gesture). Then a keychain of glass stones (Muse, Dots,
  Instinct, Poke, Grok Bot, plus an apartment key and AirPods) you pick up and swing; each holds a note.
- **Materials:** `MeshPhysicalMaterial` glass (`transmission:1, roughness:0.07, thickness:0.45,
  ior:1.45`) and brushed brass (`metalness:1, roughness:0.3, clearcoat`). Pointer drag tilts the
  stone as it slides, nudges neighbours, then springs back into line.
- **Rebuild:** hard-ish. three.js + a simple spring/verlet chain; glass needs an HDR environment map.

## How to use this when building
Pick **one object metaphor** that fits the person or brand, render it as layered images (Krea)
or SVG, give it one real physical behaviour (hang, sway, drag, spring, peel), add paper or grain
texture and a playful CTA, and keep the stack light. Use web-effects libraries only where an
effect can't be faked with images and CSS.

## Browse on Toilet Paper: the web as a physical object (studied 2026-12-01)
Chrome extension by Zongze Chen (Zer02z2/chrome-extension-toilet-paper, MIT). Any website is printed on a
roll of toilet paper in a pastel bathroom; you scroll by unrolling it. Studied from its compiled bundle.

**Concept:** the page *is* the material. Scrolling becomes a physical act, and the interface keeps working
(links click, pages scroll) while living on paper.

**How it's built**
- **HTML-in-Canvas** (Chrome 157+, behind `chrome://flags/#canvas-draw-element`): the real page is appended
  inside `<canvas layoutsubtree>`, uploaded as a live WebGL texture with `texElementImage2D`, and re-uploaded
  only when `canvas.onpaint` reports `changedElements` (`requestPaint()` to kick it). Not production-ready
  for public sites yet: feature-detect (`'requestPaint' in HTMLCanvasElement.prototype`) and fall back.
- **Verlet cloth** for the hanging sheet: position/previous arrays, gravity 5, damping 0.985, 8 constraint
  iterations, bend stiffness 0.35, a sine "breeze" 0.2; collisions with the roll, wall and floor; stored creases ("dents").
- **Input becomes physics:** scroll distance = paper hanging length; **the roll's radius shrinks from 0.52 to
  0.23 as you read** (a progress bar you can see); scroll velocity kicks the sheet (`feedKick` 1.2); the cursor
  pushes the paper (`pointerPush` 2.5).
- **Feel:** scroll is exponentially smoothed (`scrollEase` 12), ctrl+wheel zoom uses `exp(delta·0.0015)`
  (zoom feels even at any level), and camera moves glide to goals instead of jumping.
- **Material obsession** in a custom "tissue" shader: embossed pattern, cloudy thin spots, translucency (printed on
  one side, so from behind it's a faint mirror image), ink that wicks along fibres and smudges, a **perforated
  torn edge** with noise, felt fibres, the roll's end face with rings, gaps and stray layers, and a ray-traced chrome holder.
- **Robustness:** a cover is injected at `document_start` so the raw page never flashes; a CSS failsafe animation
  removes it after 12s if the script dies; a thin loading sweep runs meanwhile.

**Steal this**
1. Map an abstract input to a physical quantity (scroll → length, progress → roll thickness).
2. Drive secondary motion from input *velocity* (kick, push, sway): that's what makes it satisfying.
3. Smooth every input exponentially; ease camera moves toward goals.
4. Imperfection sells reality: perforations, translucency, ink bleed, uneven layers.
5. Always ship a failsafe: content must never get stuck hidden.
For a portfolio: CV on a receipt, a case study on a scroll or ribbon, a game devlog on a roll of film.
Verlet cloth + text drawn to a canvas texture works today without the flag.

## landonorris.com: liquid cursor reveal (studied 2026-12-01, from its live JS bundle)
By OFF+BRAND. Webflow + three.js + GSAP ScrollTrigger + Lenis + Rive (page transitions). Your cursor leaves a
**liquid** trail across Lando's portrait that reveals his **3D helmet** underneath.
- **A real fluid simulation, not a fake trail:** GPU "stable fluids" (render-target ping-pong passes: external
  force → advection with **BFECC** → viscosity → divergence → pressure/Poisson → subtract gradient).
  Settings: `mouse_force 50`, `cursor_size 18`, **`resolution 0.1`** (the fluid runs at 10% of screen size: cheap,
  and the blur makes it look liquid), `dt 0.014`, `dissipation 0.96` (how fast the trail fades),
  `iterations_poisson 4`, `iterations_viscous 4`, `viscous 30`, no bounce. Force = mouse delta × force.
  Reference implementation of the same solver: mnmxmx "fluid-three" (MIT).
- **Composite shader:** samples the fluid texture (inverted), **`step(0.1, …)` gives a crisp liquid edge**
  (not a soft fade), then picks portrait (`tDefaultDiffuse`) vs helmet (`tHelmet`). It adds a noise-texture background,
  an **edge-detected outline** around the revealed shape, and an intro `uReveal` that slides the frame up on load.
- **The helmet is live 3D**, not a photo: a GLB rendered to its own render target with chrome-like paint
  (metalness 1, roughness 0.05, HDRI env ×3, normal map), a glass visor material, and livery skins that
  cross-fade (lime ↔ disco). It tilts toward the mouse with eased motion (intensity 0.075, ease 0.025).
- **Why it feels amazing:** physical fluid response (velocity matters), a crisp graphic edge on soft
  motion, a hidden "second self" reward, and the brand's lime/black palette everywhere.
- **Recreate:** two aligned layers (photo + alter-ego: 3D render, illustration, x-ray or line-art version),
  fluid-three solver at 0.1 res, `step()` mask, optional outline. Mobile: touch drives the same force;
  `prefers-reduced-motion` gets a static split or hover crossfade.

## 10 scroll/cursor effects and how to build them (from @niki.aroca reel, 2026-11-30)
| Effect | Build with |
|---|---|
| Liquid cursor reveal | Stable-fluids mask over two aligned layers (above) |
| Particle disintegration (≈30k particles form an object, scatter from cursor, spring back) | three.js `Points`: target positions sampled from a mesh/image; per-particle spring + cursor repulsion in the vertex shader (or GPGPU for 100k+) |
| "Agentic build" (tiny cursors draw boxes and type headlines while scrolling) | GSAP ScrollTrigger timeline: SVG cursors on motion paths, rect `stroke-dashoffset` draw-on, typewriter text |
| 3D page fly-through (page tilted back, scroll flies through) | HTML-in-Canvas (flag-only; see Toilet Paper) or CSS `perspective` + `rotateX` + scroll-driven `translateZ` fallback |
| Object click momentum (shapes knock each other, click recolours) | 2D physics: Matter.js / Rapier; cursor as a kinematic body |
| Genie scroll (cards pinch like a minimising window when scrolling fast, snap back) | WebGL planes per card; vertex bend driven by Lenis scroll **velocity**; spring back to 0 |
| 3D product flip (spins with scroll, tap to rotate) | GLB + ScrollTrigger scrub on rotation; tap adds an eased 180° |
| Hyperspace tunnel (fly through neon openings) | three.js rings/tube along z, camera z = scroll, emissive + bloom, each opening scales to fill the frame |
| Exploded view (watch rotates and separates layer by layer) | GLB with separate parts; scroll offsets each part along its own axis; reverse on scroll back |
| Spiral gallery | Image planes on a helix (cylindrical coords), group rotates/rises with scroll; slightly curved planes |
