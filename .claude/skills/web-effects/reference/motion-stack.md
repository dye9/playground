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
| **Animated UI flourishes** (marquees, beams, bento, text effects) | **Magic UI** (MIT) · **React Bits** (check LICENSE first: GitHub shows no standard license) | copy-in | see left | Copy one or two components, not the library. Check it keeps contrast, reduced-motion and mobile performance. |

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
