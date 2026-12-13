#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash prepare.sh
g++ -o build/film -O3 -march=native -ffast-math -fopenmp -std=c++17 film.cpp
if [[ "${1:-}" = preview ]]; then
  build/film 2 5 10 13.8 18 21.5 25 29 32.3 36 40.5 45 50.5 54.9 59 | ffmpeg -v error -f rawvideo -s 1920x816 -pixel_format rgb24 -i - -vf "scale=480:204,tile=3x5" -frames:v 1 -q:v 2 -y build/board.jpg
  exit
fi
python3 score.py
build/film | ffmpeg -v error -f rawvideo -s 1920x816 -pixel_format rgb24 -framerate 24 -i - -i build/music.wav -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -color_primaries bt709 -colorspace bt709 -color_trc bt709 -c:v libx264 -preset veryfast -threads 4 -crf 16 -c:a aac -b:a 256k -movflags +faststart -y Taian.mp4
