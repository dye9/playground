#!/usr/bin/env bash
# Pull components from a GitHub UI library on demand (shallow clone, cached), without installing the library.
#   pull-component.sh <owner/repo> [name-pattern]
# Prints the license head and the files matching the pattern; then copy what you need into the project.
# Always keep the library's LICENSE/notice with copied code; check Commons Clause / Pro terms first.
set -euo pipefail
REPO="${1:?usage: pull-component.sh owner/repo [pattern]}"; PAT="${2:-}"
DIR="${UI_LIBS_HOME:-$HOME/.cache/ui-libs}/$(echo "$REPO" | tr '/' '__')"
if [ ! -d "$DIR/.git" ]; then mkdir -p "$(dirname "$DIR")"; git clone -q --depth 1 "https://github.com/$REPO" "$DIR"; fi
cd "$DIR"
echo "== $REPO @ $(git rev-parse --short HEAD) ($(git log -1 --format=%cd --date=short))"
for f in LICENSE LICENSE.md license LICENSE.txt; do [ -f "$f" ] && { echo "== license: $(head -c 160 "$f" | tr '\n' ' ')"; break; }; done
if [ -n "$PAT" ]; then echo "== files matching '$PAT':"; git ls-files | grep -i -- "$PAT" | grep -v -E '\.(png|jpe?g|webp|gif|svg|mp4|woff2?)$' | head -40; fi
echo "== cached at $DIR"
