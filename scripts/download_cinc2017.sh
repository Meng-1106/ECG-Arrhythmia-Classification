#!/usr/bin/env bash
# Download PhysioNet CinC Challenge 2017 training data.
# Requires: curl, unzip. PhysioNet account may be required for some mirrors.

set -euo pipefail

DATA_DIR="data/cinc2017"
mkdir -p "$DATA_DIR"
cd "$DATA_DIR"

echo "Downloading CinC 2017 training set (~150MB)..."
curl -L -o training2017.zip \
  "https://archive.physionet.org/files/challenge-2017/1.0.0/training2017.zip"

echo "Extracting..."
unzip -o training2017.zip

# REFERENCE.csv lives inside training2017/; copy to data root for loader
if [ -f training2017/REFERENCE.csv ]; then
  cp training2017/REFERENCE.csv .
fi

echo "Done. Verify with:"
echo "  ls training2017 | head"
echo "  wc -l REFERENCE.csv"
