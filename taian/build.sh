set -eo pipefail
python music.py
python arc.py | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 900x1600 -r 24 -i - -i music.wav -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -y Taian-Arc.mp4
