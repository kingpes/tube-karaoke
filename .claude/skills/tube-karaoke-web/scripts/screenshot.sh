#!/bin/bash
# Screenshot pages with headless Firefox (no Chrome on this Mac).
#   bash .claude/skills/tube-karaoke-web/scripts/screenshot.sh <out-dir> <width>x<height> <path> [<path>…]
# Example:
#   bash .claude/skills/tube-karaoke-web/scripts/screenshot.sh "$SCRATCH" 390x1600 / ja/ "privacy.html?lang=en"
# Run from the project root. Animations that hide content until scrolled (.reveal, .fade-up) are forced visible
# through a temporary copy of each page (_shot.html), deleted afterwards.
set -euo pipefail
OUT="$1"; SIZE="$2"; shift 2
W="${SIZE%x*}"; H="${SIZE#*x}"
FF=/Applications/Firefox.app/Contents/MacOS/firefox
PROFILE="$OUT/ffprof"; mkdir -p "$PROFILE"
PORT=8765
python3 -m http.server $PORT >/dev/null 2>&1 &
SERVER=$!; disown $SERVER
trap 'kill $SERVER 2>/dev/null; find . -name _shot.html -delete' EXIT
sleep 1
FORCE='<style>.hero{min-height:860px!important}.reveal,.fade-up{opacity:1!important;transform:none!important}.hero h1 .line>span{transform:none!important}</style></head>'
for P in "$@"; do
  FILE="${P%%\?*}"; QUERY=""; [[ "$P" == *\?* ]] && QUERY="?${P#*\?}"
  [[ "$FILE" == "/" || "$FILE" == "" ]] && FILE="index.html"
  [[ "$FILE" == */ ]] && FILE="${FILE}index.html"
  DIR=$(dirname "$FILE")
  sed "s|</head>|$FORCE|" "$FILE" > "$DIR/_shot.html"
  NAME=$(echo "${FILE%.html}-${W}" | tr '/' '_')
  "$FF" --headless --profile "$PROFILE" --window-size="$W,$H" --screenshot "$OUT/$NAME.png" \
    "http://localhost:$PORT/$DIR/_shot.html$QUERY" >/dev/null 2>&1
  rm -f "$DIR/_shot.html"
  echo "$OUT/$NAME.png"
done
