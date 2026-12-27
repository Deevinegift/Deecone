#!/usr/bin/env bash
# Usage: transcribe.sh VIDEO [LANGUAGE]   e.g. transcribe.sh clip.mp4 en
# Prints a timestamped transcript. First run downloads a speech model (about 560 MB).
set -euo pipefail
VIDEO=$(realpath "$1"); LANGUAGE=${2:-}
HERE=$(cd "$(dirname "$0")" && pwd)
CACHE=${STORYLINE_CACHE:-$HOME/.cache/storyline-intelligence}
BASE=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
mkdir -p "$CACHE"
if [ ! -f "$CACHE/venv/ready" ]; then
  python3 -m venv "$CACHE/venv"
  "$CACHE/venv/bin/pip" install -q --disable-pip-version-check sherpa-onnx numpy
  touch "$CACHE/venv/ready"
fi
[ -f "$CACHE/silero_vad.onnx" ] || { curl -fsSL --retry 3 -o "$CACHE/vad.part" "$BASE/silero_vad.onnx"; mv "$CACHE/vad.part" "$CACHE/silero_vad.onnx"; }
if [ ! -f "$CACHE/sherpa-onnx-whisper-turbo/ready" ]; then
  curl -fsSL --retry 3 "$BASE/sherpa-onnx-whisper-turbo.tar.bz2" | tar xj -C "$CACHE"
  touch "$CACHE/sherpa-onnx-whisper-turbo/ready"
fi
"$CACHE/venv/bin/python" -I "$HERE/transcribe.py" "$VIDEO" "$CACHE" "$LANGUAGE"
