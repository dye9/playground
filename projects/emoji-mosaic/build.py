#!/usr/bin/env python3
"""Build the emoji mosaic outputs from one shader core.
  python3 build.py           -> index.html (web tool) + td/emoji_mosaic.glsl (TouchDesigner GLSL TOP)
  python3 build.py --atlas   -> also td/emoji_atlas.png + td/emoji_atlas.json (needs Pillow + Noto Color Emoji)
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
core = (HERE / "core.glsl").read_text()
web = (HERE / "web.template.html").read_text()
assert "/*CORE*/" in web
(HERE / "index.html").write_text(web.replace("/*CORE*/", core))
td = (HERE / "td/wrapper.glsl").read_text()
assert "//CORE" in td
(HERE / "td/emoji_mosaic.glsl").write_text(td.replace("//CORE", core))
print("wrote index.html, td/emoji_mosaic.glsl")

if "--atlas" in sys.argv:
    from PIL import Image, ImageDraw, ImageFont
    emoji = re.search(r'const EMOJI = \((.*?)\)\.split', web, re.S).group(1)
    emoji = [e for e in " ".join(re.findall(r'"([^"]*)"', emoji)).split(" ") if e]
    GRID, TILE = 16, 128
    font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)  # bitmap font: size 109 only
    items, seen = [], set()
    for ch in dict.fromkeys(emoji):
        im = Image.new("RGBA", (136, 136), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((68, 72), ch, font=font, anchor="mm", embedded_color=True)
        bbox = im.getbbox()
        if not bbox:
            continue
        im = im.resize((100, 100), Image.LANCZOS)
        tile = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0)); tile.alpha_composite(im, (14, 16))
        b = tile.tobytes(); px = [tuple(b[i:i + 4]) for i in range(0, len(b), 4)]
        a = sum(p[3] for p in px) / 255
        if a / (TILE * TILE) < 0.04:
            continue
        key = tile.tobytes()[::97]
        if key in seen:
            continue
        seen.add(key)
        lum = sum(p[3] / 255 * (0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]) / 255 for p in px) / a
        items.append((lum, ch, tile))
        if len(items) == GRID * GRID:
            break
    items.sort(key=lambda x: x[0])
    atlas = Image.new("RGBA", (GRID * TILE, GRID * TILE), (0, 0, 0, 0))
    for i, (_, _, tile) in enumerate(items):
        atlas.paste(tile, ((i % GRID) * TILE, (i // GRID) * TILE))
    atlas.save(HERE / "td/emoji_atlas.png", optimize=True)
    (HERE / "td/emoji_atlas.json").write_text(json.dumps(
        {"count": len(items), "grid": GRID, "tile": TILE, "order_dark_to_bright": [c for _, c, _ in items],
         "font": "Noto Color Emoji (SIL Open Font License 1.1)"}, ensure_ascii=False, indent=1))
    print(f"wrote td/emoji_atlas.png ({len(items)} emojis)")
