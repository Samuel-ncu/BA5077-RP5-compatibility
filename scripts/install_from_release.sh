#!/usr/bin/env bash
set -euo pipefail
key=${1:-aiot-cv}
case "$key" in aiot-cv|aiot-yolo|aiot-edge) key=${key#aiot-};; *) exit 2;; esac
archive="wheels-$key-trixie-arm64.tar.gz"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ $# -ge 2 ]]; then bundle=$2; else
 bundle="$tmp/$archive"
 curl -fL --retry 2 "https://github.com/Samuel-ncu/BA5077-RP5-compatibility/releases/download/trixie-2026/$archive" -o "$bundle"
fi
python3 -c 'import sys,tarfile; t=tarfile.open(sys.argv[1]); t.extractall(sys.argv[2],filter="data")' "$bundle" "$tmp"
bash "$(dirname "$0")/install_env.sh" "$key" "$tmp/wheels-$key"
