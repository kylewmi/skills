#!/bin/zsh
# Usage: new.sh <workdir> <section_count> [brand_hex ...] [--bg=cream]
set -eu
set -o pipefail
(( $# >= 2 )) || { print -u2 "usage: new.sh <workdir> <section_count> [brand_hex ...]"; exit 1; }
d=${1:A}
n=$2
shift 2
[[ $n == <1-> ]] || { print -u2 "Expected a positive section count"; exit 1; }
S=${0:A:h:h}
PY=${PYTHON:-python3}
mkdir -p "$d/out"
[[ ! -e "$d/p.html" ]] || { print -u2 "p.html exists — not overwriting"; exit 1; }
pal=$("$PY" -I "$S/scripts/palette.py" "$n" "$@" | grep -v '^/\*' | tr '\n' ' ')
"$PY" -I - "$S" "$pal" "$d" <<'PY'
from pathlib import Path
import sys, re, shutil
root, palette, work = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
text = (root / "assets/template.html").read_text(encoding="utf-8")
text = text.replace("file://__SKILL__", root.as_uri())
avatar = root / "assets/avatar.jpg"
if avatar.is_file() and not (work / "me.jpg").exists():
    shutil.copyfile(avatar, work / "me.jpg")
if not (work / "me.jpg").is_file():
    text = text.replace('<img src="me.jpg">', '')
text = re.sub(r"/\*PALETTE\*/.*?/\*END\*/", lambda _: "/*PALETTE*/" + palette + "/*END*/", text, flags=re.S)
with (work / "p.html").open('x', encoding='utf-8') as out:
    out.write(text)
PY
echo "ready: $d/p.html"
echo "render: \"$S/scripts/render.sh\" \"$d\" p:1200"
