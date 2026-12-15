#!/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
OUTPUT="$ROOT/ImageFilter.dmg"

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "Run this script on macOS." >&2
  exit 1
fi
if [[ -e "$OUTPUT" ]]; then
  echo "ImageFilter.dmg already exists. Rename it before building again." >&2
  exit 1
fi

WORK="$(mktemp -d "${TMPDIR:-/tmp}/imagefilter-build.XXXXXX")"
cleanup_build_directory() {
  rm -rf "$WORK"
}
trap cleanup_build_directory EXIT

python3 -m venv "$WORK/venv"
"$WORK/venv/bin/python" -m pip install --upgrade pip
"$WORK/venv/bin/python" -m pip install "$ROOT" pyinstaller

"$WORK/venv/bin/python" -m PyInstaller \
  --noconfirm --clean --windowed --onedir \
  --name "Image Filter" \
  --paths "$ROOT/src" \
  --distpath "$WORK/dist" \
  --workpath "$WORK/work" \
  --specpath "$WORK" \
  "$ROOT/app.py"

mkdir -p "$WORK/stage"
ditto "$WORK/dist/Image Filter.app" "$WORK/stage/Image Filter.app"
ln -s /Applications "$WORK/stage/Applications"
hdiutil create -volname "Image Filter" -srcfolder "$WORK/stage" -format UDZO "$OUTPUT"
hdiutil verify "$OUTPUT"
echo "Created: $OUTPUT"
