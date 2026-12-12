#!/usr/bin/env bash
# One-time setup for the video editor (tools/assemble.py): free local voiceover (Kokoro).
set -euo pipefail
pip install -q kokoro-onnx soundfile numpy
DIR="${XPLANE_TTS_DIR:-$HOME/.cache/xplane-tts}"
mkdir -p "$DIR"
BASE=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do
  [ -s "$DIR/$f" ] || curl -sSfL -o "$DIR/$f" "$BASE/$f"
done
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing: install it (apt-get install -y ffmpeg)"; exit 1; }
echo "Editor ready. Voice model in $DIR"
