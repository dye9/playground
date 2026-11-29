#!/usr/bin/env bash
# Render a 3D line-art scene to a web-ready SVG.
#
#   render.sh OUT.svg [scene flags...]
#   render.sh hero.svg -preset city -seed 7 -w 1600 -h 900
#   render.sh anim/f.svg -preset surface -frames 36      # -> anim/f_000.svg ... (each optimized)
#
# Pipeline: ln (hidden-line removal) -> vpype (merge, sort, simplify) -> web cleanup
# (viewBox only, stroke=currentColor, round caps, pathLength=1 for draw-on animation).
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LINEART_HOME="${LINEART_HOME:-$HOME/.cache/line-art}"
[ -x "$LINEART_HOME/scene-bin" ] && [ -x "$LINEART_HOME/venv/bin/vpype" ] || bash "$SKILL_DIR/scripts/setup.sh"
# Rebuild if the template changed
cmp -s "$SKILL_DIR/scripts/scene/main.go" "$LINEART_HOME/scene/main.go" || bash "$SKILL_DIR/scripts/setup.sh"

OUT="${1:?usage: render.sh OUT.svg [scene flags...]}"; shift
VPYPE="$LINEART_HOME/venv/bin/vpype"
STROKE="${STROKE:-1.5}"          # stroke width in px
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

"$LINEART_HOME/scene-bin" -out "$TMP/raw.svg" "$@"

for raw in "$TMP"/raw*.svg; do
  base="$(basename "$raw" .svg)"; suffix="${base#raw}"
  ext="${OUT##*.}"; dest="${OUT%.*}${suffix}.${ext}"
  mkdir -p "$(dirname "$dest")"
  "$VPYPE" read --single-layer "$raw" \
    linemerge --tolerance 0.5px linesort linesimplify --tolerance 0.1px \
    write --color-mode none "$TMP/opt.svg"
  python3 -I "$SKILL_DIR/scripts/webify.py" "$TMP/opt.svg" "$dest" --stroke "$STROKE"
done

# Report pen-up reduction for the first frame (the metric from the original demo)
first="$(ls "$TMP"/raw*.svg | head -1)"
"$VPYPE" read --single-layer "$first" stat 2>/dev/null | grep -E "^ *Pen-up length" | head -1 | sed 's/^/[before] /' >&2 || true
"$VPYPE" read --single-layer "$first" linemerge --tolerance 0.5px linesort stat 2>/dev/null | grep -E "^ *Pen-up length" | head -1 | sed 's/^/[after]  /' >&2 || true
echo "[line-art] wrote ${OUT%.*}*.${OUT##*.}" >&2
