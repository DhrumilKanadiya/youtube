#!/bin/bash
cd /home/user/youtube/youtube/episodes/2026-12-15-dry-christmas-tree-fire/blender
for s in "$@"; do
  echo "START $s $(date +%T)"
  python3 -I scenes.py $s /tmp/frames/$s > /tmp/frames/log_$s.txt 2>&1
  echo "DONE $s $(date +%T) $(ls /tmp/frames/$s | wc -l)"
done
