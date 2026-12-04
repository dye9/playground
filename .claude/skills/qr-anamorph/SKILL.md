---
name: qr-anamorph
description: Build a 3D sculpture (any shape or model) that is a scannable QR code from one exact viewpoint and an ordinary object from every other angle. three.js, web-ready, decoder-verified.
disable-model-invocation: true
argument-hint: "[url to encode] [shape: tree|dome|wave|model.glb] [mode: pillars|wrap]"
---

# Hidden-code sculpture (anamorphic QR)

A sculpture that looks like a normal object until you look from one spot, where it resolves
into a scannable QR code. Template: `template/index.html` (one file, three.js 0.169 + qrcode-generator 1.4.4 from jsDelivr).
Verifier: `scripts/verify.sh` renders it headless and decodes with jsQR.

## How it works (the expert version)
1. **Separate the two jobs.** Each QR module is one column. The column **top color** encodes
   the code; the column **height** carves the sculpture. Any shape works with any code.
2. **Perspective-correct frusta (the key trick).** Every column is a frustum whose four side
   faces lie on rays from the eye point `EYE = (0, eyeHeight, 0)`: top corner = base corner ×
   `(H − h)/H`. From EYE the sides are edge-on (invisible), so the tops tile into a perfect
   grid even with a real perspective camera. Off-axis, the columns lean slightly toward the eye,
   which reads as a deliberate style. Plain vertical prisms only work for an orthographic camera.
3. **The reveal shader.** Tops are unlit (lighting can't hurt contrast) and blend from a
   sculpture-colored "disguise" to the true code by `dot(dirToCamera, dirToEye)`:
   `smoothstep(0.90, 0.9994, a)`, starting about 25° off-axis and locking at about 2°. So the code is
   truly hidden from the side and "develops" as you look down. Ground shadows fade out near EYE.
4. **Scan robustness:** error correction **H** (30%), the shortest possible URL (bigger modules),
   a light quiet zone, dark modules with ≥7:1 contrast against light ones.
5. **Any model → pin-art:** `shape=model` raycasts along each EYE ray into a `.glb` to get the
   column heights, so the model becomes a pin-art version of itself with the code on top.
6. **Wrap mode (smooth models):** projective texturing. The fragment shader extends the
   EYE→fragment ray to the floor plane and samples the code there, so from EYE the mesh + floor
   reproduce the code exactly, and from elsewhere it reads as dazzle camouflage.

## Voxel mode (in `template/photo-studio.html`, Tree): the most striking version
Learned from louisraille.fr's seasonal QR tree (@louis_rlee reel), then improved:
- **Real 3D volume** (overhanging canopy, trunk, grass tufts, fallen leaves) as an InstancedMesh of boxes.
  From straight above only the **top box of each column** is visible, so that box's top face carries
  the module color. Any shape works, overhangs included. Hidden interior voxels are culled.
- **Orthographic code view.** Overhangs break a perspective EYE, so this mode reveals with a
  dolly-zoom: fly up to distance 30 while narrowing the FOV to keep the framing, then swap to an
  OrthographicCamera with the same frustum and view offset (seamless).
- **Seasonal mosaic palette** (spring/summer/autumn/winter): each dark module gets a random hue
  from the season's set with OKLab lightness pinned to 0.33–0.40 (finders 0.28), light modules 0.93–0.95
  → worst case ≥7:1 (measured 7.1–7.4). The original uses lighter ochres (prettier, scans less reliably).
- Dark ground modules become grass tufts (42%), fallen leaves (28%) or darker tiles, so the ground carries the code.
- Skipped from the reference: ambient sound, depth-of-field blur (heavy, low value).

## Photo mode (`template/photo-studio.html`)
The full interactive studio (also live as the artifact "Hidden Code Sculpture"): upload any picture.
- **Detail (sub-pillars):** each QR module is split into S×S pillars (Detail 1×/2×/4×/6×, default 4×), so the
  photo gets S× the resolution per axis (e.g. 29 modules -> 116 px across). All tops inside one module share the
  module's pinned lightness (hue follows the photo), so scanning is unaffected: tested scan-pass at every level.
  Geometry is a heightfield: walls only where a pillar stands above its neighbour (cheap even at 6×).
- **Relief without AI** (the artifact sandbox blocks the ~25 MB ML depth models): bas-relief, not brightness=height.
  Background = median OKLab of the border; foreground = smoothstep distance from it (photo sampled at 256 px).
  Height = (0.55 × wide-blurred mask dome + 0.45 × lightly blurred mask) × (0.78 + 0.22 × lightness). Using
  lightness as full height made dark features (eyes, stripes) into holes and faces unreadable. Default height 0.6.
  "Flip depth" inverts the lightness detail. The photo stays clean until ~15° from the eye (reveal smoothstep 0.965).
  For true depth in a real site, swap in Depth Anything V2 small via transformers.js.
- **Photo-colored code:** each module keeps the photo's OKLab hue/chroma but its lightness is pinned
  (dark L 0.33, light L 0.91; finder patterns + quiet zone 0.25 / 0.96), with chroma reduced until it's in
  sRGB gamut. The page audits WCAG contrast (worst dark vs worst light module), measured about 9:1 on test photos.
- **Self-check:** after every rebuild it renders the EYE view to an offscreen target and decodes it with
  jsQR (jsDelivr), then shows "✓ scan-checked · contrast X:1" or a fix hint.

## Use
1. Copy `template/index.html` into the project. Set `CONFIG` (or URL params: `text`, `mode`,
   `shape`, `model`, `eye`, `h`, `dark`, `light`) and the `sides` palette to the brand.
   - `eye` (eye height in code widths): 2–4. Lower means more dramatic lean but a tighter viewing spot.
   - `h`: max column height (0.5–1.2). The sculpture must stay below EYE.
   - New shape: add `name: (x, z) => 0..1` to `shapes` (x, z span −0.5..0.5).
2. **Verify every change:** `bash .claude/skills/qr-anamorph/scripts/verify.sh <page.html> "text=…&shape=…" <outDir>`
   must print `eyeDecoded` = the URL and `sideDecoded: null`. Look at `eye.png` and `side.png`.
   First run installs test deps into `~/.cache/qr-anamorph`.
3. UX: the "look from above" button flies the camera to EYE (ease-out quart); an accent frame and
   "aligned · scan me" appear when within 3% of EYE. Phones scanning a *screen* need the code at
   least ~3 cm across, so keep the code at ≥40% of the viewport when aligned.

## Ideas that make it feel fresh
- Brand mark as the shape (logo heightmap or `.glb`) hiding the brand's own URL.
- Seasonal: tree (built in), snowman, gift box; a portfolio "business card" sculpture.
- Physical version: export the column mesh to STL for 3D printing. Paint or print the tops
  dark/light, then photograph from EYE (a real camera at the same height above the print).
- Pair with web-effects: grain overlay, paper palette, one sculpture per view.

Tested 2026-11-30: tree, dome (eye 2.2), wave and wrap (torus knot) all decode from EYE, none from the side.
