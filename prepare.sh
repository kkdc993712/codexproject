#!/usr/bin/env bash
set -eu
mkdir -p build
for name in mount dai detail food night lake; do
    ffmpeg -v error -y -i assets/$name.png -pix_fmt rgb24 -f rawvideo build/$name.rgb
done
python3 type.py
