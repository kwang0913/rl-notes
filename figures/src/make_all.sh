#!/usr/bin/env bash
# Regenerate every figure (SVG) in ../ ; uses the conda env vi_bmf.
set -euo pipefail
cd "$(dirname "$0")"
for f in F*.py; do
  echo "== $f"
  conda run -n vi_bmf python "$f"
done
