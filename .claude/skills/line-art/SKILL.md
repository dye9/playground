---
name: line-art
description: Generate 3D-to-SVG line-art (hidden-line removal) for websites, posters, line animations or pen plotters, using ln + vpype. Use for hero illustrations, generative backgrounds, or draw-on SVG animations.
disable-model-invocation: true
argument-hint: "[scene idea, e.g. 'wavy terrain hero, dark mode']"
---

# Line art: 3D scene → clean SVG

Pipeline: **ln** (Go, Michael Fogleman, MIT) builds a 3D scene and removes hidden lines → **vpype**
(Python, Antoine Beyeler, MIT) merges, reorders and simplifies the paths → `webify.py` makes the
SVG responsive and themeable. Typical path-travel reduction is around 80–90%, which matters for
pen plotters. On the web it means fewer, longer paths, so the SVG is smaller and draw-on
animations look smoother.

## When it fits
Good: hero/section illustrations, technical or architectural moods, generative backgrounds,
"drawing itself" intro animations, posters/prints, pen-plotter art, looping orbit animations.
Not for: UI layout, icons (use an icon set), photoreal or filled/colored illustration.

## Run it
All paths are relative to this skill's directory, `.claude/skills/line-art/`. The first run
installs the tools into `~/.cache/line-art` in about a minute (Go ≥1.21 and Python ≥3.10 needed).

```bash
bash .claude/skills/line-art/scripts/render.sh OUT.svg -preset city -seed 7 -w 1600 -h 900
```

| flag | meaning |
|---|---|
| `-preset` | `city` (skyscrapers), `surface` (wavy terrain), `spheres`, `cubes`, `obj` |
| `-obj FILE` | .obj/.stl model for `-preset obj` (auto-centered, Y-up → Z-up) |
| `-seed N` | variation; try several and pick the best |
| `-n N` | density/count (grid half-size for city, count for spheres/cubes) |
| `-w -h` | canvas px (sets the aspect ratio of the viewBox) |
| `-fov` | field of view in degrees (lower = flatter / more telephoto) |
| `-frames N` | orbit the camera 360° → `OUT_000.svg … OUT_N-1.svg` |
| `STROKE=1` env | stroke width in px (default 1.5) |

Custom scenes: edit `buildScene()` in `scripts/scene/main.go` and add a `case`. Primitives:
`ln.NewCube(min,max)`, `ln.NewSphere(c,r)`, `ln.NewCylinder(r,z0,z1)`, `ln.NewCone(r,h)`,
function surfaces via `gridFn{&ln.Function{...}}`, meshes via `ln.LoadOBJ/LoadSTL`. Compose with
`ln.NewTransformedShape(shape, ln.Translate(v).Mul(ln.Rotate(axis, radians)))`. Also available: CSG
`ln.NewIntersection/NewDifference`. Z is up. render.sh rebuilds automatically when main.go changes.

## Workflow
1. Pick a preset (or write a scene) that matches the mood. Render 3–4 seeds or camera variants.
2. Screenshot them side by side (Playwright) and pick one. Check composition and line density;
   too dense looks muddy at small sizes, so lower `-n` or raise `-fov`.
3. Embed it using `reference/web.md`: inline SVG with `currentColor` for theming, the draw-on
   CSS animation, and a frame-sequence orbit loop.
4. Check file size. If the SVG is over about 300 KB, reduce density or increase
   `linesimplify --tolerance` in render.sh.

## Output format
`<svg viewBox=… fill="none" stroke="currentColor" class="line-art">` with no width/height, so it
scales to its container. Every path has `pathLength="1"`, ready for the dash animation.
Colors come from the CSS `color` property.

## Pen plotter / print
Skip the web step: use vpype directly with `$HOME/.cache/line-art/venv/bin/vpype read raw.svg
linemerge linesort reloop linesimplify layout --fit-to-margins 1cm a4 write plot.svg`. Run
`vpype ... stat` to see pen-up distance.

Credits: ln © Michael Fogleman (MIT), vpype © Antoine Beyeler & contributors (MIT). Found via
@index.opensource.
