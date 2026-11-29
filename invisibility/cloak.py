#!/usr/bin/env python3
"""
Invisibility effect for photos, videos and your webcam.

    python cloak.py me.mp4                          # make the person invisible
    python cloak.py me.mp4 --crt 0.6                # ...with CRT glitches inside the invisible area
    python cloak.py me.mp4 --target clothes         # only clothes vanish (head/hands float)
    python cloak.py me.mp4 --target color --color "#2a8f3a"   # classic cloak: one colour vanishes
    python cloak.py me.mp4 --style rainbow          # psychedelic stripe ghost
    python cloak.py me.mp4 --plate empty.jpg        # use a shot of the empty background (best)
    python cloak.py --webcam                        # live; press B with nobody in frame

How it works:
  1. An AI matting model (Robust Video Matting) finds the person in every frame.
  2. The part to hide (body / clothes / one colour) becomes a mask.
  3. The masked area is replaced with background, from (best first):
       a clean plate you give (--plate) or grab live (B key),
       a background the script learns while you move (video),
       pixels from right next to the silhouette (--offset).
  4. Optional looks on top: CRT (scanlines, RGB split, line jitter, rolling band,
     noise, refraction) or the rainbow/zebra stripe ghost.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

import cv2
import numpy as np
import onnxruntime as ort

MODEL_URL = ("https://github.com/PeterL1n/RobustVideoMatting/releases/download/"
             "v1.0.0/rvm_mobilenetv3_fp32.onnx")
MODEL_PATH = os.path.join(os.path.expanduser("~"), ".cache", "invisibility",
                          "rvm_mobilenetv3_fp32.onnx")
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}


# --------------------------------------------------------------------------- #
# Person matting
# --------------------------------------------------------------------------- #
class Matter:
    """Robust Video Matting wrapper; keeps recurrent state across video frames."""

    def __init__(self, model_path=MODEL_PATH):
        if not os.path.exists(model_path):
            os.makedirs(os.path.dirname(model_path), exist_ok=True)
            print(f"Downloading matting model (15 MB) -> {model_path}")
            urllib.request.urlretrieve(MODEL_URL, model_path)
        self.sess = ort.InferenceSession(model_path, providers=ort.get_available_providers())
        self.reset()

    def reset(self):
        self.rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4

    def __call__(self, bgr):
        h, w = bgr.shape[:2]
        ratio = float(min(1.0, 384.0 / min(h, w)))  # model likes a ~384px short side
        src = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
        src = src.transpose(2, 0, 1)[None]
        _, pha, *self.rec = self.sess.run(None, {
            "src": src, "r1i": self.rec[0], "r2i": self.rec[1],
            "r3i": self.rec[2], "r4i": self.rec[3],
            "downsample_ratio": np.array([ratio], np.float32),
        })
        return pha[0, 0]  # HxW float32, 1 = person


# --------------------------------------------------------------------------- #
# What to hide
# --------------------------------------------------------------------------- #
def skin_mask(frame):
    """Rough skin detector (YCrCb). Used to keep face/hands when hiding clothes."""
    ycc = cv2.cvtColor(frame, cv2.COLOR_BGR2YCrCb)
    skin = cv2.inRange(ycc, (0, 135, 80), (255, 178, 130))
    k = np.ones((5, 5), np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, k)
    skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, k, iterations=2)
    return cv2.GaussianBlur(skin.astype(np.float32) / 255.0, (0, 0), 2)


def parse_color(s):
    s = s.strip().lstrip("#")
    named = {"green": "00b050", "red": "d02020", "blue": "2040d0", "yellow": "e0d020",
             "black": "101010", "white": "f0f0f0"}
    s = named.get(s.lower(), s)
    r, g, b = int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)
    return cv2.cvtColor(np.uint8([[[b, g, r]]]), cv2.COLOR_BGR2HSV)[0, 0]


def color_mask(frame, hsv_target, tol):
    """Classic 'cloak' keying: everything close to one colour becomes invisible."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV).astype(np.int16)
    h0, s0, v0 = (int(x) for x in hsv_target)
    if s0 < 50:  # black / white / grey cloth: key on brightness instead of hue
        m = (np.abs(hsv[..., 2] - v0) < tol * 2) & (hsv[..., 1] < 70)
    else:
        dh = np.abs(hsv[..., 0] - h0)
        dh = np.minimum(dh, 180 - dh)
        m = (dh < tol) & (hsv[..., 1] > 60) & (hsv[..., 2] > 35)
    m = m.astype(np.uint8) * 255
    k = np.ones((5, 5), np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k, iterations=3)
    return cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 2)


# --------------------------------------------------------------------------- #
# Background fill
# --------------------------------------------------------------------------- #
def offset_fill(frame, alpha, dx, dy, tries=6):
    """Fill the hidden area with pixels from (dx, dy) away, trying both sides and
    stepping further out if that spot is also part of the person."""
    h, w = alpha.shape
    out = frame.astype(np.float32).copy()
    need = alpha > 0.02
    grow = max(3, round(max(h, w) / 200))  # never copy soft hair/edge pixels
    solid = cv2.dilate((alpha > 0.02).astype(np.uint8), np.ones((grow, grow), np.uint8))
    for k in [s * k for k in range(1, tries + 1) for s in (1, -1)]:
        if not need.any():
            break
        M = np.float32([[1, 0, -dx * k], [0, 1, -dy * k]])
        shifted = cv2.warpAffine(frame, M, (w, h), borderMode=cv2.BORDER_REFLECT)
        shifted_a = cv2.warpAffine(solid, M, (w, h), borderMode=cv2.BORDER_CONSTANT,
                                   borderValue=1)
        ok = need & (shifted_a == 0)
        out[ok] = shifted[ok]
        need &= ~ok
    if need.any():
        out = cv2.inpaint(out.astype(np.uint8), need.astype(np.uint8) * 255, 5,
                          cv2.INPAINT_TELEA).astype(np.float32)
    return out


class BackgroundModel:
    """Clean plate: given, grabbed live, or learned from pixels nobody stands on."""

    def __init__(self, plate=None):
        self.set_plate(plate)

    def set_plate(self, plate):
        self.plate = None if plate is None else plate.astype(np.float32)
        self.seen = None if plate is None else np.ones(plate.shape[:2], bool)
        self.fixed = plate is not None

    def update(self, frame, person):
        if self.fixed:
            return
        bg = cv2.erode((person < 0.05).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
        f = frame.astype(np.float32)
        if self.plate is None:
            self.plate, self.seen = f.copy(), bg.copy()
            return
        new, old = bg & ~self.seen, bg & self.seen
        self.plate[new] = f[new]
        self.plate[old] = self.plate[old] * 0.9 + f[old] * 0.1  # follow light changes
        self.seen |= bg

    def fill(self, frame, person, dx, dy):
        if self.fixed:
            return self.plate
        off = offset_fill(frame, person, dx, dy)
        if self.plate is None:
            return off
        seen = cv2.GaussianBlur(self.seen.astype(np.float32), (0, 0), 3)[..., None]
        return self.plate * seen + off * (1 - seen)


# --------------------------------------------------------------------------- #
# Looks
# --------------------------------------------------------------------------- #
def hue_to_bgr(h):
    r = np.clip(np.abs(h * 6 - 3) - 1, 0, 1)
    g = np.clip(2 - np.abs(h * 6 - 2), 0, 1)
    b = np.clip(2 - np.abs(h * 6 - 4), 0, 1)
    return np.stack([b, g, r], -1) * 255.0


def crt(img, t, amt, rng):
    """Scanlines, RGB split, per-line jitter + tears, rolling band, grain."""
    h, w = img.shape[:2]
    u = max(h, w) / 1000.0
    yy = np.arange(h, dtype=np.float32)
    # per-scanline horizontal jitter, plus occasional big tears
    jit = np.sin(yy * 0.21 + t * 23.0) * np.sin(yy * 0.037 - t * 7.0) * 3.0 * u * amt
    if rng.random() < 0.25 * amt:
        y0 = int(rng.integers(0, h))
        jit[y0:y0 + int(rng.integers(4, 40) * u)] += rng.uniform(-25, 25) * u * amt
    mx = np.arange(w, dtype=np.float32)[None, :] + jit[:, None]
    my = np.repeat(yy[:, None], w, 1)
    split = 4.0 * u * amt
    chans = []
    for i, off in enumerate((split, 0.0, -split)):  # B, G, R shifted apart
        chans.append(cv2.remap(img[..., i], mx + off, my, cv2.INTER_LINEAR,
                               borderMode=cv2.BORDER_REFLECT))
    out = np.stack(chans, -1)
    period = max(2.0, 3.0 * u)
    scan = 1.0 - 0.45 * amt * (0.5 + 0.5 * np.cos(yy * 2 * np.pi / period))
    band = np.exp(-(((yy / h) - (t * 0.35) % 1.3 + 0.15) * 7.0) ** 2) * 40.0 * amt
    out = out * scan[:, None, None] + band[:, None, None]
    out += rng.normal(0, 12.0 * amt, (h, w, 1)).astype(np.float32)
    out[..., 1] += 6.0 * amt  # faint phosphor-green tint
    return out


def rainbow(fill, alpha, t, a):
    h, w = alpha.shape
    binm = (alpha > 0.5).astype(np.uint8)
    dist = cv2.GaussianBlur(cv2.distanceTransform(binm, cv2.DIST_L2, 5), (0, 0), 2)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    s = 1000.0 / max(h, w)
    phase = (dist * s * 0.9 + yy * s * 0.35
             + 3.0 * np.sin(xx * s * 0.04 + t * 1.3)
             + 2.0 * np.sin(yy * s * 0.02 - t * 0.9)) * a.density - t * a.speed
    stripe = np.clip((0.5 + 0.5 * np.sin(phase) - 0.5) * a.sharp + 0.5, 0, 1)[..., None]
    color = hue_to_bgr(np.mod(phase / (2 * np.pi) * a.hue_spread + t * 0.05, 1.0))
    rows = np.where(binm.any(1))[0]
    top, bot = (rows[0], rows[-1]) if len(rows) else (0, 1)
    fade = np.clip((yy - top) / max(1, bot - top), 0, 1)[..., None]
    luma = cv2.cvtColor(np.clip(fill, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    zebra = np.repeat(stripe * 255.0 * 0.85 + luma[..., None] * 0.15, 3, -1)
    color = color * (0.35 + 0.65 * stripe) + fill * 0.25
    color = color * (1 - fade * a.zebra) + zebra * fade * a.zebra
    return fill * (1 - a.strength) + color * a.strength, phase


class Effect:
    def __init__(self, a, plate=None):
        self.a = a
        self.matter = None if a.target == "color" else Matter()
        self.bg = BackgroundModel(plate)
        self.rng = np.random.default_rng(0)
        self.hsv = parse_color(a.color) if a.target == "color" else None

    def __call__(self, frame, t):
        a = self.a
        h, w = frame.shape[:2]
        person = self.matter(frame) if self.matter else None
        if a.target == "body":
            hide = person
        elif a.target == "clothes":
            hide = person * (1 - skin_mask(frame))
        else:
            hide = color_mask(frame, self.hsv, a.tolerance)
        # anything that will be hidden or is the person must not be used as background
        occ = hide if person is None else np.maximum(person, hide)
        self.bg.update(frame, occ)
        dx = a.offset if a.offset is not None else round(w * 0.12)
        fill = self.bg.fill(frame, occ, dx, a.offset_y)
        return self.compose(frame, hide, fill, t), hide

    def compose(self, frame, hide, fill, t):
        a = self.a
        h, w = hide.shape
        if a.feather > 0:
            hide = cv2.GaussianBlur(hide, (0, 0), a.feather)
        m = hide[..., None]
        fill = fill.astype(np.float32)

        # Refraction: the background seen through you wobbles slightly ("predator" look).
        if a.refract > 0 or a.style == "rainbow":
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            if a.style == "rainbow":
                ghost, phase = rainbow(fill, hide, t, a)
            else:
                ghost = fill
                edge = cv2.GaussianBlur(hide, (0, 0), 8) * 6.0
                phase = edge + np.sin(yy * 0.02 + t * 2.0) + np.sin(xx * 0.017 - t * 1.4)
            amp = a.refract * max(h, w) / 1000.0
            ghost = cv2.remap(ghost, xx + amp * np.sin(phase), yy + amp * np.cos(phase * 0.7),
                              cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        else:
            ghost = fill

        if a.crt > 0:
            ghost = crt(ghost, t, a.crt, self.rng)
            # let the glitch spill a few pixels past the outline, like a bad signal
            m = np.maximum(m, cv2.GaussianBlur(hide, (0, 0), 4 + 6 * a.crt)[..., None] * a.crt * 0.6)

        out = ghost * m + frame.astype(np.float32) * (1 - m)
        return np.clip(out, 0, 255).astype(np.uint8)


# --------------------------------------------------------------------------- #
# I/O
# --------------------------------------------------------------------------- #
def load_plate(path, size):
    if path is None:
        return None
    if os.path.splitext(path)[1].lower() in IMAGE_EXTS:
        img = cv2.imread(path)
    else:
        cap = cv2.VideoCapture(path)
        ok, img = cap.read()
        cap.release()
        img = img if ok else None
    if img is None:
        sys.exit(f"Could not read plate: {path}")
    return cv2.resize(img, size)


def process_image(a):
    img = cv2.imread(a.input)
    if img is None:
        sys.exit(f"Could not read image: {a.input}")
    h, w = img.shape[:2]
    fx = Effect(a, load_plate(a.plate, (w, h)))
    if fx.matter:
        for _ in range(2):  # let the recurrent model settle on a still image
            fx.matter(img)
    out, hide = fx(img, a.time)
    cv2.imwrite(a.output, out)
    if a.save_mask:
        cv2.imwrite(_suffix(a.output, "_mask", ".png"), (hide * 255).astype(np.uint8))
    print(f"Saved {a.output}")


def process_video(a):
    cap = cv2.VideoCapture(a.input)
    if not cap.isOpened():
        sys.exit(f"Could not open video: {a.input}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if a.max_side and max(w, h) > a.max_side:
        k = a.max_side / max(w, h)
        w, h = int(w * k), int(h * k)
    w, h = w // 2 * 2, h // 2 * 2

    fx = Effect(a, load_plate(a.plate, (w, h)))
    tmp = tempfile.mkdtemp()
    silent = os.path.join(tmp, "video.mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
         "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "18", silent], stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        out, _ = fx(cv2.resize(frame, (w, h)), a.time + i / fps)
        ff.stdin.write(out.tobytes())
        i += 1
        if i % 10 == 0 or i == n:
            print(f"\r  frame {i}/{n or '?'}", end="", flush=True)
    cap.release()
    ff.stdin.close()
    ff.wait()
    print()
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", a.input,
                        "-map", "0:v", "-map", "1:a?", "-c:v", "copy", "-c:a", "aac",
                        "-shortest", a.output])
    if r.returncode != 0:
        shutil.copy(silent, a.output)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"Saved {a.output}")


def run_webcam(a):
    cap = cv2.VideoCapture(a.camera)
    if not cap.isOpened():
        sys.exit("Could not open the webcam.")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    fx = Effect(a)
    print("Keys:  B = grab empty background (step out of frame first; 3 s countdown)\n"
          "       1 = invisible   2 = rainbow   C = CRT on/off   T = body/clothes\n"
          "       R = record on/off   Q = quit")
    win = "invisibility"
    grab_at, writer, t0 = None, None, time.time()
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        t = time.time() - t0
        if grab_at and t >= grab_at:
            fx.bg.set_plate(frame)
            grab_at = None
            print("Background captured.")
        out, _ = fx(frame, t)
        if writer is not None:
            writer.write(out)
        show = out.copy()
        if grab_at:
            cv2.putText(show, f"Step out! {grab_at - t:.0f}", (40, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 4)
        if writer is not None:
            cv2.circle(show, (30, 30), 10, (0, 0, 255), -1)
        cv2.imshow(win, show)
        k = cv2.waitKey(1) & 0xFF
        if k in (ord("q"), 27):
            break
        elif k == ord("b"):
            grab_at = t + 3
        elif k == ord("1"):
            a.style = "invisible"
        elif k == ord("2"):
            a.style = "rainbow"
        elif k == ord("c"):
            a.crt = 0.0 if a.crt > 0 else 0.6
        elif k == ord("t") and fx.matter:
            a.target = "clothes" if a.target == "body" else "body"
        elif k == ord("r"):
            if writer is None:
                name = time.strftime("cloak_%Y%m%d_%H%M%S.mp4")
                writer = cv2.VideoWriter(name, cv2.VideoWriter_fourcc(*"mp4v"), 30,
                                         (out.shape[1], out.shape[0]))
                print(f"Recording -> {name}")
            else:
                writer.release()
                writer = None
                print("Stopped recording.")
    if writer is not None:
        writer.release()
    cap.release()
    cv2.destroyAllWindows()


def _suffix(path, tag, ext=None):
    base, e = os.path.splitext(path)
    return base + tag + (ext or e)


def main():
    p = argparse.ArgumentParser(description="Invisibility effect for photos, videos and webcam.")
    p.add_argument("input", nargs="?", help="photo or video (omit with --webcam)")
    p.add_argument("-o", "--output", help="output path (default: <input>_cloak.<ext>)")
    p.add_argument("--webcam", action="store_true", help="live mode")
    p.add_argument("--camera", type=int, default=0, help="webcam index")

    g = p.add_argument_group("what disappears")
    g.add_argument("--target", choices=["body", "clothes", "color"], default="body",
                   help="body = whole person, clothes = keep skin, color = one cloth colour")
    g.add_argument("--color", default="green", help="cloth colour for --target color (name or #hex)")
    g.add_argument("--tolerance", type=int, default=12, help="colour match range")
    g.add_argument("--plate", help="photo/video of the empty background (best quality)")
    g.add_argument("--offset", type=int, help="px to the side to borrow fill from (default 12%% of width)")
    g.add_argument("--offset-y", type=int, default=0)
    g.add_argument("--feather", type=float, default=1.5, help="mask edge softness (px)")

    g = p.add_argument_group("look")
    g.add_argument("--style", choices=["invisible", "rainbow"], default="invisible")
    g.add_argument("--crt", type=float, default=0.0, help="CRT glitch inside the invisible area (0-1)")
    g.add_argument("--refract", type=float, default=0.0,
                   help="background wobble inside you (try 3-8; rainbow uses 6 by default)")
    g.add_argument("--strength", type=float, default=0.85, help="rainbow: 0 = clear, 1 = full stripes")
    g.add_argument("--density", type=float, default=1.0, help="rainbow: stripe density")
    g.add_argument("--speed", type=float, default=4.0, help="rainbow: animation speed")
    g.add_argument("--sharp", type=float, default=2.5, help="rainbow: stripe hardness")
    g.add_argument("--hue-spread", type=float, default=0.12, help="rainbow: colour cycling")
    g.add_argument("--zebra", type=float, default=0.8, help="rainbow: black/white toward the feet")
    g.add_argument("--time", type=float, default=0.0, help="animation start time")
    g.add_argument("--max-side", type=int, default=1920, help="downscale video longer side")
    g.add_argument("--save-mask", action="store_true", help="also save the mask (images)")
    a = p.parse_args()
    if a.style == "rainbow" and a.refract == 0.0:
        a.refract = 6.0

    if a.webcam:
        return run_webcam(a)
    if not a.input:
        p.error("give an input file or --webcam")
    is_img = os.path.splitext(a.input)[1].lower() in IMAGE_EXTS
    if not a.output:
        a.output = _suffix(a.input, "_cloak", None if is_img else ".mp4")
    (process_image if is_img else process_video)(a)


if __name__ == "__main__":
    main()
