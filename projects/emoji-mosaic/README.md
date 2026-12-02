# Emoji Mosaic (the "playful component" reel, reverse-engineered)

The reel (@rembagram, TouchDesigner) shows a white greyhound running on black. The dog is redrawn as a crowd
of emojis that changes from a few big emojis, to a chunky overlapping pile, to a fine mosaic.

## What the effect actually is (frame-by-frame findings)
1. **The source** is a looping video of a pale 3D greyhound on a near-black background. Only its brightness is used.
2. **Grid + threshold:** the frame is cut into square cells. A cell whose average brightness is above a threshold
   spawns one emoji. Dark cells stay empty, so the silhouette appears. A cell keeps the same emoji between frames
   (it's a window onto a fixed field), and the emojis only change when the cell turns on or off as the dog moves.
3. **Brightness picks the emoji:** the emoji set is sorted by brightness, so bright fur gets white emojis
   (💀 💬 👻 ☁️ 🇯🇵) and the shaded parts get yellows. A random offset mixes in colorful ones.
4. **Sprites bigger than their cell:** emojis overlap their neighbours (scale > 1), with scattered centres and
   a mix of sizes. That gives the dense, stacked, hand-made look.
5. **Timeline:** about 8 huge sparse emojis (0 to 2.4 s), a chunky overlapping pile (3 to 4.6 s), then a fine
   crowd (from about 6.6 s). The same keyframes are in `index.html` (`KEYS`) and in the table below.
6. Emoji style: Apple emojis (the creator works on a Mac). The web tool draws with your device's own emoji font, so
   on an iPhone or Mac you get the reel's exact look.

## Files
| File | What |
|---|---|
| `index.html` | The web tool. Open it in any browser (desktop or phone). Upload any video or image, pick a look, record a clip. |
| `td/emoji_mosaic.glsl` | The same effect as a **TouchDesigner GLSL TOP** pixel shader. |
| `td/emoji_atlas.png` / `.json` | Ready-made 16x16 emoji atlas (232 Noto emojis, sorted dark to bright) and its order. |
| `core.glsl` | The shared shader. `build.py` pastes it into both outputs, so the web and TD versions can't drift apart. |

Rebuild after editing: `python3 build.py` (add `--atlas` to regenerate the Noto atlas; needs Pillow).

## Use it in TouchDesigner (5 minutes)
1. **Movie File In TOP** (`moviefilein1`): your subject. Bright subject on dark works best (Level TOP to push contrast if needed).
2. **Movie File In TOP** (`moviefilein2`): `td/emoji_atlas.png`. For Apple emojis like the reel, open `index.html`
   on your Mac in a browser, press **Save emoji atlas**, and use that PNG instead (note the count it shows).
3. **GLSL TOP**: wire `moviefilein1` into input 0 and `moviefilein2` into input 1.
   - Paste `td/emoji_mosaic.glsl` into its pixel shader DAT (`glsl1_pixel`).
   - **Common** page: *Input Smoothness* = **Mipmap Pixels** (the shader reads blurred mip levels).
     Output resolution follows input 0; set a fixed size there if you want, e.g. 1920x1080.
   - **Vectors** page: add these uniforms (or press **TouchDesigner values** in the web tool to copy your exact settings):

| Uniform | Fine (reel's end) | Chunky | Sparse | Meaning |
|---|---|---|---|---|
| `uCell` | 1.7% of short side (18 px at 1080) | 70 px | 124 px | grid cell size in output pixels |
| `uScale` | 1.25 | 2.9 | 0.9 | sprite size / cell (>1 overlaps) |
| `uThresh` | 0.22 | 0.3 | 0.5 | brightness that spawns an emoji |
| `uJitter` | 0.6 | 0.5 | 0.4 | scatter inside the cell |
| `uRandom` | 0.55 | 0.7 | 0.8 | 0 = strict brightness match, 1 = random |
| `uSizeVar` | 0.6 | 0.5 | 0.2 | size variety |
| `uSeed` | 0 | 0 | 0 | change to re-roll; `floor(absTime.seconds*4)` re-rolls 4x a second |
| `uCount` | 232 (or the count from your own atlas) | | | emojis in the atlas |
| `uGrid` | 16 | 16 | 16 | atlas tiles per side |
| `uInvert` | 0 | 0 | 0 | 1 = dark parts get emojis |
| `uReach` | 2 | 3 | 1 | neighbour cells checked: `ceil(0.5*uScale*(1+0.45*uSizeVar) + 0.5*uJitter)`, max 4. Too low clips big sprites. |
| `uAtlasPremult` | 1 | 1 | 1 | Movie File In premultiplies PNGs. If sprite edges look dark-fringed or haloed, flip it. |
| `uTransparent` | 0 | 0 | 0 | 1 = output alpha, for compositing over other TOPs |
| `uBg` | 0.02 0.024 0.03 | | | background colour (vec3) |

4. **Reel timeline:** animate `uCell`, `uScale`, `uThresh` with an Animation COMP (or keyframe them) using these keys,
   16 s loop, ease in/out. Cell is a % of the output's short side:

| t (s) | 0 | 2.4 | 3.0 | 4.6 | 5.3 | 6.6 | 13.0 | 15.2 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| cell % | 11.5 | 11.5 | 6.5 | 6.5 | 3.4 | 1.7 | 1.7 | 11.5 | 11.5 |
| uScale | 0.9 | 0.9 | 2.9 | 2.9 | 1.6 | 1.2 | 1.35 | 0.9 | 0.9 |
| uThresh | 0.5 | 0.5 | 0.3 | 0.3 | 0.25 | 0.22 | 0.22 | 0.5 | 0.5 |

5. **Export:** Movie File Out TOP after the GLSL TOP (H.264 or ProRes). For the reel's "filmed screen" feel, film your monitor, as the creator did.

## Notes and limits
- Verified: the web build compiles and renders in Chromium (WebGL2), and the shader core is identical in both files.
  The TouchDesigner file uses TD's standard GLSL TOP names (`sTD2DInputs`, `uTDOutputInfo`, `uTD2DInfos`,
  `TDOutputSwizzle`, `vUV`) but was not run inside TouchDesigner here (no TD in this environment). If TD reports
  an error, paste it to Claude.
- Cost: each pixel checks (2*uReach+1)^2 cells. Fine looks use reach 2 (25 checks); very big overlap uses 4 (81).
  Smooth at 1080p on any recent GPU.
- Emoji fonts: Noto Color Emoji is SIL OFL 1.1 (free to use, including commercially). Apple's emoji images belong to
  Apple: fine for personal work and social posts made on your own Mac, but don't ship the Apple atlas inside a product.
- Saving clips and atlases: in the Claude page, Save asks you to confirm; opened as a local file it's a normal download.
  Recording format follows the browser (MP4 on Safari/iPhone, WebM on Chrome).
