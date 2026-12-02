#!/usr/bin/env bash
# Build the Bencho interaction bench (7 blocks + sounds) into one self-contained HTML page.
#   build.sh [out-dir]          default: ~/.cache/bencho-bench/dist/index.html
# Pinned deps install once into ~/.cache/bencho-bench (override with BENCH_HOME).
# To use other blocks: copy this folder's app.tsx, change the imports (see ../INDEX.md), re-run.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${BENCH_HOME:-$HOME/.cache/bencho-bench}"
OUT="${1:-$WORK/dist}"
mkdir -p "$WORK" "$OUT"
cd "$WORK"
if [ ! -d node_modules/esbuild ]; then
  echo "[bench] installing pinned packages..." >&2
  cp "$HERE/package.json" "$HERE/package-lock.json" .
  npm ci --silent --no-audit --no-fund --ignore-scripts   # locked versions, no install scripts
fi
rm -rf src && mkdir src
cp -r "$HERE/../blocks/." src/                # blocks/<name>/ -> src/<name>/ (imports in app.tsx are ./<name>/...)
cp -r "$HERE/../sounds" src/sounds
cp "$HERE/../tokens.css" "$HERE/app.tsx" "$HERE/bench.css" src/
rm -rf dist-tmp
./node_modules/.bin/esbuild src/app.tsx --bundle --minify --format=iife --jsx=automatic --loader:.css=css \
  --define:process.env.NODE_ENV='"production"' --outdir=dist-tmp --log-level=warning
python3 -I - "$OUT" <<'EOF'
import sys
out = sys.argv[1]
css = open('dist-tmp/app.css').read()
js = open('dist-tmp/app.js').read().replace('</script', '<\\/script')
font = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">\n'
page = ('<title>Bencho on trial</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n' + font
        + f'<style>{css}</style>\n<div id="root"></div>\n<script>{js}</script>\n')
open(out + '/index.html', 'w').write(page)
print(f"[bench] wrote {out}/index.html ({len(page) // 1024} KB)")
EOF
