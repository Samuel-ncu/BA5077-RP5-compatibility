#!/usr/bin/env bash
set -euo pipefail
key=${1:?expected cv, yolo or edge}
case "$key" in cv|yolo|edge) ;; *) exit 2;; esac
repo=$(cd "$(dirname "$0")/.." && pwd)
env="$HOME/venvs/aiot-$key"
mkdir -p "$HOME/venvs"
/usr/bin/python3 -m venv --system-site-packages "$env"
py="$env/bin/python"
args=(--prefer-binary)
if [[ $# -eq 2 ]]; then args+=(--only-binary=:all: --no-index --find-links "$2"); fi
"$py" -m pip install "${args[@]}" -r "$repo/requirements/requirements-$key.txt"
"$py" -c 'from picamera2 import Picamera2; import libcamera'
case "$key" in
 cv) "$py" -c 'import cv2, numpy, pytesseract; print(cv2.__version__,cv2.legacy.TrackerCSRT_create)' ;;
 yolo) "$py" -c 'import torch, torchvision, flask, ultralytics; assert torch.version.cuda is None; print(torch.__version__)' ;;
 edge) "$py" -c 'from mediapipe.tasks.python import vision; from ai_edge_litert.interpreter import Interpreter; import cvzone; print(vision.HandLandmarker)' ;;
esac
echo "$py"
