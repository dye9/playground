#!/usr/bin/env bash
# Check that a sculpture page scans from the eye point (and not from the side).
#   verify.sh <page.html> "<query string>" [outDir]
# Prints {"eyeDecoded": "<text or null>", "sideDecoded": ..., "errors": [...]}; saves eye.png / side.png.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CACHE="${QRA_HOME:-$HOME/.cache/qr-anamorph}"
if [ ! -d "$CACHE/node_modules/jsqr" ]; then
  echo "[verify] installing test deps..." >&2
  mkdir -p "$CACHE" && (cd "$CACHE" && npm init -y >/dev/null && \
    npm i -s three@0.169.0 qrcode-generator@1.4.4 jsqr@1.4.0 pngjs@7.0.0 >/dev/null 2>&1)
fi
OUT="${3:-.}"; mkdir -p "$OUT"
NODE_PATH="$CACHE/node_modules:${NODE_PATH:-}:$(npm root -g)" node "$DIR/verify.cjs" "$1" "${2:-}" "$OUT"
