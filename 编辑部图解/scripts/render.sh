#!/bin/zsh
# Usage: render.sh <workdir> name[:WxH|:W] ...
set -eu
(( $# >= 2 )) || { print -u2 "usage: render.sh <workdir> name[:WxH|:W] ..."; exit 1; }
dir=${1:A}
shift
cd "$dir"
mkdir -p out
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
PY=${PYTHON:-python3}
[[ -x "$CHROME" ]] || { print -u2 'Set CHROME to the Chrome or Chromium executable.'; exit 1; }
"$PY" -I -c 'from PIL import Image'
for spec in "$@"; do
  n=${spec%%:*}
  sz=1200
  [[ $spec == *:* ]] && sz=${spec#*:}
  w=${sz%x*}
  [[ $w == <1-> && -f "$dir/$n.html" ]] || { print -u2 "Check input: $spec"; exit 1; }
  url=$("$PY" -I -c 'from pathlib import Path;import sys;print(Path(sys.argv[1]).as_uri())' "$dir/$n.html")
  opts=(--headless=new --disable-gpu --allow-file-access-from-files --virtual-time-budget=6000)
  if [[ $sz == *x* ]]; then
    h=${sz#*x}
  else
    dom=$("$CHROME" "${opts[@]}" --window-size=$w,1000 --dump-dom "$url")
    h=$(print -r -- "$dom" | grep -o 'data-h="[0-9]*"' | head -1 | tr -dc '0-9')
    g=$(print -r -- "$dom" | grep -o 'data-gaps="[^"]*"' | head -1 | sed 's/data-gaps="//;s/"$//')
    [[ -n $g && $g != none ]] && echo "⚠ DEAD SPACE in $n: $g"
  fi
  [[ $h == <1-> ]] || { print -u2 "Invalid or missing height for $n"; exit 1; }
  "$CHROME" "${opts[@]}" --hide-scrollbars --force-device-scale-factor=2 --window-size=$w,$h --screenshot="$dir/out/$n.png" "$url"
  "$PY" -I - "$dir/out/$n" "$w" "$h" <<'PY'
import sys
from PIL import Image
base = sys.argv[1]
w, h = map(int,sys.argv[2:])
with Image.open(base+'.png') as raw:
    im=raw.convert('RGB')
if im.size != (2*w,2*h):
    raise SystemExit(f'Unexpected image dimensions: {im.size}')
im.save(base+'.jpg',quality=93,subsampling=0)
im.resize((w,h),Image.Resampling.LANCZOS).save(base+'_preview.jpg',quality=88)
PY
  echo "$n ${w}x${h} → $dir/out/$n.jpg"
done
