#!/bin/bash
# render_all.sh <tex_dir> <frames_dir> <shot ...>   (resumes if interrupted; two shots render at a time)
TEX=$1 OUT=$2; shift 2
D="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OUT"
one() { THREADS=2 python3 -I "$1/scenes.py" "$4" "$2" "$3/$4" > "$3/log_$4.txt" 2>&1; echo "DONE $4 $(date +%T) $(ls "$3/$4" | grep -vc tmp)"; }
export -f one
printf '%s\n' "$@" | xargs -P2 -I{} bash -c 'one "$0" "$1" "$2" "$3"' "$D" "$TEX" "$OUT" {}
