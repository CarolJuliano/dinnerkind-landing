#!/bin/bash
# vid.sh SRC_DIR OUT.mp4
d="$1"; o="$2"; t=$(mktemp)
for f in "$d"/*.jpg; do echo "file '$f'" >> $t; echo "duration 3" >> $t; done
last=$(ls "$d"/*.jpg | tail -1); echo "file '$last'" >> $t
ffmpeg -y -loglevel error -f concat -safe 0 -i $t -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -vf "scale=1080:1920,format=yuv420p,fps=30" -c:v libx264 -preset veryfast -crf 23 -c:a aac -movflags +faststart "$o"
rm $t
