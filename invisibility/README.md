# Invisibility

Make yourself (or just your clothes) invisible in photos, videos or live on webcam.
Optional CRT glitches or rainbow stripes inside the invisible area.

This is an original rebuild of the idea behind decayingsun's *Invisibility .tox*
(that one is a paid Patreon post and is **not** included here). It uses the same
public recipe the creator described: cut the person out with a mask, then fill the
hole with the empty background (a clean plate) or with the area next to the silhouette.

## Setup (once)

```bash
pip install opencv-python numpy onnxruntime
# ffmpeg is needed for video output: https://ffmpeg.org (or `brew install ffmpeg`)
```

The 15 MB person-matting model (Robust Video Matting) downloads automatically on first run.

## Use it

```bash
python cloak.py me.mp4                       # you disappear
python cloak.py me.mp4 --crt 0.6             # + CRT glitch inside the invisible area
python cloak.py me.mp4 --crt 0.6 --refract 4 # + "predator" wobble
python cloak.py me.mp4 --target clothes      # only clothes vanish, head and hands float
python cloak.py me.mp4 --target color --color "#1f7a3a"   # one cloth colour vanishes
python cloak.py me.mp4 --style rainbow       # the rainbow/zebra ghost from the reel
python cloak.py photo.jpg --crt 0.5          # photos work too
python cloak.py --webcam                     # live
```

Output is saved next to the input as `<name>_cloak.mp4` / `.jpg` (or use `-o`).

### Webcam keys
| Key | Action |
|---|---|
| **B** | grab the empty background. Step out of frame during the 3 s countdown. Do this first. |
| 1 / 2 | invisible / rainbow |
| C | CRT on/off |
| T | whole body / clothes only |
| R | record to `cloak_<time>.mp4` |
| Q | quit |

## Getting it to look perfect

1. **Lock the camera** on a tripod. If it moves, the background won't line up.
2. **Shoot a few seconds of the empty scene** (before or after you walk in) and pass it
   with `--plate empty.jpg` (or `--plate empty.mp4`). This is how you get *completely* invisible.
3. No plate? For video the script learns the background as you move around. For a single photo it
   borrows pixels from beside you (`--offset` sets how far). That works best when there's plenty of
   plain background around you.
4. A plain background (sky, a wall, a field) hides the seams best, as in the reel.

### What each mode is good at
- `--target body`: the most reliable mode.
- `--target clothes`: detects skin by colour, so beige/tan/pink clothes can count as skin and stay visible.
  For a guaranteed result, wear a solid, saturated colour and use `--target color`.
- `--target color`: the classic invisibility-cloak trick. It doesn't need the AI model and is the fastest option.
  Avoid that colour appearing anywhere else in the shot.

## TouchDesigner version

`touchdesigner/invisibility.frag` is a GLSL TOP shader with the same look (invisible + CRT + rainbow).

1. **Movie File In TOP** (or Video Device In) → this is input 0.
2. **Cache TOP** after it, with Cache Size 1. Pulse *Replace Single* while the frame is empty → input 1 (clean plate).
3. Mask → input 2:
   - Windows/NVIDIA: **NVIDIA Background TOP** → its matte, via a Channel Mix into red.
   - Mac: [AppleVisionMask](https://github.com/aaronmylespereira/AppleVisionMask-TouchDesigner).
   - Pre-rendered: a matte video. `python cloak.py clip.mp4 --save-mask` works for stills.
     For video, any rotoscope or matte export works.
4. Mask → **Blur TOP** (size ~40) → input 3.
5. **GLSL TOP**: set *Pixel Shader* to a Text DAT containing `invisibility.frag`, wire inputs 0-3,
   and add the uniforms listed at the top of the file on the *Vectors* page (`uTime` = `absTime.seconds`).
