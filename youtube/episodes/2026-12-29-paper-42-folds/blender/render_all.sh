#!/bin/bash
# TEX=<texture dir> render_all.sh <frames_dir> <shot ...>   (resumes if interrupted; two shots render at a time)
OUT=$1; shift
D="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OUT"
one() { THREADS=2 python3 -I "$1/scenes.py" "$3" "$2/$3" > "$2/log_$3.txt" 2>&1; echo "DONE $3 $(date +%T) $(ls "$2/$3" | grep -vc tmp)"; }
export -f one
printf '%s\n' "$@" | xargs -P2 -I{} bash -c 'one "$0" "$1" "$2"' "$D" "$OUT" {}
