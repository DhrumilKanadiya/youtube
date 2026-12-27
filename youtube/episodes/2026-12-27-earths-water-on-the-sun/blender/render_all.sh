#!/bin/bash
# render_all.sh <tex_dir> <frames_dir> <shot ...>   (resumes if interrupted)
TEX=$1 OUT=$2; shift 2
D="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OUT"
for s in "$@"; do
  python3 -I "$D/scenes.py" "$s" "$TEX" "$OUT/$s" > "$OUT/log_$s.txt" 2>&1
  echo "DONE $s $(date +%T) $(ls "$OUT/$s" | grep -vc tmp)"
done
