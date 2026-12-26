#!/bin/bash
# render_all.sh <python with bpy> <tex_dir> <frames_dir> <shot ...>   (resumes if interrupted)
PY=$1 TEX=$2 OUT=$3; shift 3
D="$(cd "$(dirname "$0")" && pwd)"
for s in "$@"; do
  "$PY" -I "$D/scenes.py" "$s" "$TEX" "$OUT/$s" > "$OUT/log_$s.txt" 2>&1
  echo "DONE $s $(date +%T) $(ls "$OUT/$s" | grep -vc tmp)"
done
