# Motion and interaction stack (choose by job)

From the "20 tools to make your website s-tier" reel, checked on npm/GitHub 2026-12-01. **Pick the lightest tool
for the job; most sites need 1 or 2 of these.** The `pin` column is the newest release at least 2 weeks old; pin
exact versions (never `latest`). Evidence from teardowns: landonorris.com = three.js + GSAP ScrollTrigger + Lenis + Rive.

| Job | Reach for | Pin | License | Notes |
|---|---|---|---|---|
| **Scroll-driven animation, timelines, SVG, text** | **GSAP** (+ ScrollTrigger) | gsap 3.15.1 | custom "no charge" (free, not MIT; skim gsap.com/standard-license before putting it inside a product) | Industry default for page choreography. Pair with Lenis. |
| **Smooth scrolling** | **Lenis** | lenis 1.3.27 | MIT | Tiny. Expose scroll *velocity* for stretch/skew/genie effects. Respect `prefers-reduced-motion` (turn it off). |
| **React UI motion** (enter/exit, layout, gestures, springs) | **Motion** (ex Framer Motion) | motion 14.14.0 | MIT | First choice inside React. For vanilla JS it works too. |
| **3D scenes / models** | **three.js** / **React Three Fiber** | three 0.187.0, @react-three/fiber 9.8.2 | MIT | We pin 0.169 in older templates; see threejs-ref for renames. |
| **Light custom WebGL** (full-screen shaders, a few meshes) | **OGL** | ogl 1.0.11 | Unlicense | ~29 KB vs three's ~150 KB+. Last release Jan 2025 but tiny and stable. Or use Paper Shaders for ready-made effects. |
| **Ready-made shader effects** | **Paper Shaders** | 0.0.82 | Apache-2.0 | First choice for gradients, liquid metal, glass (see SKILL.md). |
| **Interactive vector animation** (icons, mascots, state machines) | **Rive** | @rive-app/canvas 2.51.0 | MIT | Beats Lottie when it must *react* to hover/scroll/input. |
| **Played-back After Effects animation** | **Lottie** | lottie-web 5.13.0 | MIT | Fine for simple loops; last release May 2025. Prefer Rive for anything interactive. |
| **2D games, many sprites, fast 2D rendering** | **PixiJS** | pixi.js 8.23.0 | MIT | Used by `game-design` for web 2D. |
| **Full 3D game engine in the browser** | **Babylon.js** | @babylonjs/core 9.37.0 | Apache-2.0 | Heavier than three; pick it for physics/XR/engine features. |
| **Creative coding, generative art, teaching** | **p5.js** | p5 2.4.0 | LGPL-2.1 | Sketches and prints. Fine to use; LGPL matters only if you modify and redistribute p5 itself. |
| **UI component base** | **shadcn/ui** | CLI, copy-in | MIT | Components land in your repo (you own them). Restyle to the brand; unstyled defaults look generic. |
| **Animated UI flourishes** (marquees, beams, bento, text effects) | **Magic UI** (MIT) · **React Bits** (MIT + Commons Clause) | copy-in | see left | Copy one or two components, not the library. Check contrast, reduced-motion and mobile performance. |
| **Animated everyday UI** (React, Motion-based, shadcn-style copy-in) | **Animate UI** (imskyleen/animate-ui, ~5k★) | copy-in | MIT + Commons Clause | Smoother buttons, tabs, toggles. |
| **Playful interactions + UI sounds** | **Bencho** (43 blocks + 30 sounds): **kept in this repo** at `web-effects/bencho/` | vendored, tested | MIT (+ THIRD_PARTY.md) | Game or portfolio feel. Index: `bencho/INDEX.md`. Sounds start only after a user gesture; always offer mute. Young repo: skim each block before shipping. |
| **Interfaces for AI-agent products** (agent trees, tool-call traces, handoffs) | **affectUI** (MIT, ~1k★) · **BoardUI** (MIT, ~1.3k★, described on GitHub as a design system for agentic interfaces, not dashboards as the reel says) | copy-in | MIT | Only when building an AI-agent product. Both created autumn 2026. |

## In the back pocket (kept for reuse)
- **Bencho, vendored:** `web-effects/bencho/` has all 43 blocks, 30 sounds, `tokens.css`, license and notices. `INDEX.md` lists every block with its component name, packages, props and what it does. Copy a block folder + `tokens.css`, `npm i framer-motion lucide-react`, import the component and its CSS.
- **Working demo as a starter:** `bash .claude/skills/web-effects/bencho/starter/build.sh <out-dir>` rebuilds the 7-block interaction bench (413 KB, one HTML page, pinned deps, verified from a clean install). Copy `starter/app.tsx` to use other blocks; it includes the phone `Fit` wrapper and sound wiring.
- **Every other library on demand:** `bash .claude/skills/web-effects/scripts/pull-component.sh <owner/repo> [name]` shallow-clones the repo into a cache, prints its license, and lists matching files (e.g. `magicuidesign/magicui marquee`, `DavidHDev/react-bits`, `imskyleen/animate-ui`, `shadcn-ui/ui`, `flohoeller/affectui`, `BoardUI/boardui`). Copy only what you need, keep the license, check Commons Clause or Pro terms first.
- Teardowns and recipes of the sites you liked: `portfolio-inspo.md`. Effects: `SKILL.md` catalog. Polish and launch: `ui-craft.md`, `launch-checklist.md`.

## Bencho, tested for real (2026-12-02)
Seven blocks bundled (React 19.3.1, framer-motion 13.5.1, lucide-react 1.59.0, esbuild) into one 413 KB page. Results:
- **Works unchanged.** Blocks are self-contained (component + CSS); colors come from `tokens.css`, which follows `data-theme="dark"` or the system setting. No network, eval, cookie or storage code (scanned + grepped).
- **Sounds are pure Web Audio** (`play("glint")`, 30 sounds, no files), so they work in sandboxed pages. Blocks expose no callbacks: attach sounds from outside (pointer events on a wrapper; for Slide to confirm, watch the `data-done` attribute). Audio starts only after a tap, so give a Sound on/off button.
- **Fixed-size blocks need a fit wrapper on phones** (Particles 480x400, Slingshot 360 wide): measure the natural width, `translateX` + `scale()` from `transform-origin: 0 0`, set the outer height to natural height × scale. Both blocks map pointers through `getBoundingClientRect`, so scaling is safe. Grid-centering overflowing items doesn't work (they start-align); position by hand. Give the stage the class `bench-card-stage` so Slingshot uses it as its arena.
- **Test method:** Playwright at 390 px, count `createOscillator`/`createBufferSource` calls to prove sounds fire, check no horizontal overflow, interact with every block, repeat in dark mode.

## About "Commons Clause" licenses (React Bits, Animate UI)
MIT + Commons Clause = free to use in any website, app or product, commercial included, but you may not **sell the library itself** (or a product whose value is mostly the library, e.g. repackaged as your own component kit). Client sites and portfolios are fine. Keep the copyright notice with copied components.

## Libraries to treat with care
- **Skiper UI:** no official open-source repo found; GitHub only shows unlicensed clones. Check skiper-ui.com's terms before use and never copy from the clones.
- Any "copy-paste component" library: pick **one base** (shadcn/ui) and take a few pieces. Mixing six libraries produces the template look the reel itself warns about.

## Low priority, and why
- **Anime.js:** v5.0.0 shipped today (4.5.0 is the newest ≥2-week pin). It overlaps GSAP and Motion; wait a few weeks, and use it only to match an existing project.
- **Theatre.js:** last release May 2024 (repo untouched since Aug 2024). A visual timeline editor; skip unless a project needs one.
- **Spline:** a hosted 3D editor with an embed runtime (npm shows no license). Hero embeds are heavy and tie you to its service. We can build the same scenes in three/R3F and own them.
- **Aceternity UI:** couldn't find an official repo; some components are Pro/paid. Verify terms before using any component commercially.

## How to choose (blunt)
1. Static or editorial site: CSS + GSAP ScrollTrigger + Lenis. No 3D.
2. React app: Motion + shadcn/ui, add GSAP only for scroll scenes.
3. Needs a hero "wow": Paper Shaders first, then OGL, then three/R3F, then (heavy) Babylon.
4. Games: PixiJS or Phaser (2D), three/R3F or Babylon (3D); see `game-design`.
5. Always: one effect per view, a static fallback, `prefers-reduced-motion`, test on a mid-range phone.
