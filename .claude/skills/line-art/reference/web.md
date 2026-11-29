# Using line-art SVGs on the web

## Embed: inline vs `<img>`
- **Inline `<svg>`** (paste the file or import it as a component) is the only option that gets
  `currentColor` theming and per-path animation. Use it for hero art.
- **`<img src>` / CSS `background-image`** is cheaper to parse but renders black-only and can't be
  animated. For a tinted background, use the SVG as a mask:
  ```css
  .bg { background: var(--accent); mask: url(city.svg) center/cover no-repeat; }
  ```

## Theming
```css
.line-art { color: #1d2a3a; width: 100%; height: auto; display: block; }
@media (prefers-color-scheme: dark) { .line-art { color: #e8e2d4; } }
.line-art.thin { stroke-width: 0.75; }          /* override per use */
.line-art { vector-effect: non-scaling-stroke; } /* optional: keep hairlines at any size */
```
(`vector-effect` must be set on the paths: `.line-art * { vector-effect: non-scaling-stroke }`.)

## Draw-on animation (lines draw themselves)
Every path has `pathLength="1"`, so one rule works for all of them:
```css
.line-art.draw * { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 2.4s ease-out forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .line-art.draw * { animation: none; stroke-dashoffset: 0; } }
```
Stagger paths for a sweeping reveal. vpype's `linesort` order roughly follows spatial position,
so index order gives a natural sweep:
```js
document.querySelectorAll('.line-art.draw > g > *').forEach((p, i, all) =>
  p.style.animationDelay = (i / all.length * 1.6) + 's');
```
Trigger on scroll with an IntersectionObserver that adds the `draw` class.

## Orbit loop (frame sequence)
`render.sh anim/f.svg -preset cubes -frames 36 -w 800 -h 600` produces 36 SVGs. Options:
- Light: stack them inline and toggle `hidden` on a timer of about 12 fps. Use 24–36 frames at
  low density, because each frame is a full SVG.
- Heavier, but smooth and small: rasterize the frames with Playwright, then encode WebM/MP4 with
  ffmpeg (`ffmpeg -framerate 24 -i f_%03d.png -c:v libvpx-vp9 -b:v 0 -crf 40 loop.webm`) and use
  `<video autoplay muted loop playsinline>`.

## Size budget
- Hero: aim for under 150 KB of inline SVG. City and spheres presets get dense, so lower `-n` or
  the canvas size.
- Gzip/brotli compresses these SVGs 4–6×, so the on-the-wire size is much smaller.
- More simplification: raise `linesimplify --tolerance` in render.sh (e.g. 0.3px).

## Composition tips
- Leave negative space for headline text: shift the camera `center` or crop with the viewBox
  (`viewBox="400 0 1200 900"`).
- Fade the art into the page with `mask-image: linear-gradient(to bottom, #000 60%, transparent)`.
- Pair thin strokes (0.75–1px) with a large, confident display typeface.
