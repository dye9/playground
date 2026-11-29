#!/usr/bin/env bash
# One-time (idempotent) install of the line-art toolchain into $LINEART_HOME.
# Needs: go >= 1.21, python3 >= 3.10. Takes ~1 min the first time; instant afterwards.
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LINEART_HOME="${LINEART_HOME:-$HOME/.cache/line-art}"
LN_COMMIT=12e6c6e7445909f817f1b8d5581be4255ffa1437   # fogleman/ln (MIT)
mkdir -p "$LINEART_HOME"

# vpype (path optimization) in its own venv
if [ ! -x "$LINEART_HOME/venv/bin/vpype" ]; then
  echo "[line-art] installing vpype..." >&2
  python3 -m venv "$LINEART_HOME/venv"
  "$LINEART_HOME/venv/bin/pip" install -q --disable-pip-version-check "vpype>=1.14,<2"
fi

# ln (3D -> hidden-line-removed paths) as a small Go module
SCENE="$LINEART_HOME/scene"
mkdir -p "$SCENE"
cp "$SKILL_DIR/scripts/scene/main.go" "$SCENE/main.go"   # always refresh the template
if [ ! -f "$SCENE/go.mod" ]; then
  echo "[line-art] fetching ln..." >&2
  ( cd "$SCENE" && go mod init lineart-scene >/dev/null 2>&1 \
    && go get golang.org/x/image@v0.24.0 "github.com/fogleman/ln/ln@$LN_COMMIT" \
    && go mod tidy )
fi
( cd "$SCENE" && go build -o "$LINEART_HOME/scene-bin" . )

echo "[line-art] ready: $LINEART_HOME" >&2
