"""Make a vpype SVG web-friendly: responsive viewBox, themeable stroke, draw-on ready.

usage: python3 webify.py in.svg out.svg [--stroke 1.5] [--keep-size]
"""
import argparse
import re
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("dst")
ap.add_argument("--stroke", type=float, default=1.5)
ap.add_argument("--keep-size", action="store_true", help="keep width/height attributes")
a = ap.parse_args()

tree = ET.parse(a.src)
root = tree.getroot()

if "viewBox" not in root.attrib:
    w = float(re.sub(r"[a-z]+$", "", root.get("width", "1000")))
    h = float(re.sub(r"[a-z]+$", "", root.get("height", "1000")))
    root.set("viewBox", f"0 0 {w:g} {h:g}")
if not a.keep_size:
    root.attrib.pop("width", None)
    root.attrib.pop("height", None)

# Drop vpype/inkscape metadata
for el in list(root):
    if el.tag.split("}")[-1] in ("metadata",):
        root.remove(el)

root.set("fill", "none")
root.set("stroke", "currentColor")
root.set("stroke-width", f"{a.stroke:g}")
root.set("stroke-linecap", "round")
root.set("stroke-linejoin", "round")
root.set("class", (root.get("class", "") + " line-art").strip())

count = 0
for el in root.iter():
    tag = el.tag.split("}")[-1]
    for k in [k for k in el.attrib if "inkscape" in k or "sodipodi" in k]:
        el.attrib.pop(k)
    for k in ("stroke", "fill", "stroke-width", "style"):
        if tag != "svg" and k in el.attrib:
            el.attrib.pop(k)
    if tag in ("path", "polyline", "line", "polygon"):
        el.set("pathLength", "1")  # lets CSS animate any path with dasharray 1
        count += 1

tree.write(a.dst, xml_declaration=False, encoding="unicode")
print(f"[webify] {a.dst}: {count} paths")
