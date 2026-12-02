#!/usr/bin/env bash
# Install earshot (sound effects for agents) once into ~/.cache/earshot-venv. Pinned, reviewed, scanned.
#   bash .claude/skills/sound-design/scripts/setup.sh           base: make sounds (no AI models, ~350 MB)
#   bash .claude/skills/sound-design/scripts/setup.sh --listen  + listening models (CPU torch, ~2 GB more)
# Prints the path of the earshot command. Re-running is a no-op.
set -euo pipefail
PIN=7a7f7c5c70d4a763a1eca4b3666af7c77e313f97   # v1.0.0, 2026-11-20, MIT. Reviewed 2026-12-02: only ffmpeg subprocesses,
                                               # network only for the optional Gemini critique and model downloads.
VENV="${EARSHOT_VENV:-$HOME/.cache/earshot-venv}"
SRC="git+https://github.com/Leonxlnx/earshot@$PIN"   # PyPI's "earshot" is a different project: never pip install earshot
if [ ! -x "$VENV/bin/earshot" ]; then
  echo "[earshot] installing pinned $PIN into $VENV ..." >&2
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install -q --disable-pip-version-check "earshot @ $SRC"
fi
if [ "${1:-}" = "--listen" ] && ! "$VENV/bin/python" -c "import torch" 2>/dev/null; then
  echo "[earshot] adding listening models (CPU torch) ..." >&2
  "$VENV/bin/pip" install -q --disable-pip-version-check torch --index-url https://download.pytorch.org/whl/cpu
  "$VENV/bin/pip" install -q --disable-pip-version-check "earshot[listen,measure] @ $SRC"
fi
"$VENV/bin/earshot" --version >&2
echo "$VENV/bin/earshot"
