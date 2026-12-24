#!/bin/bash
# mux.sh IN OUT TRACK(a|b|c)
IN=$1; OUT=$2; M=/tmp/dk/music/$3.m4a
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
FS=$(python3 -c "print(max(0,$D-1.5))")
ffmpeg -y -v error -i "$IN" -i "$M" -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.3,afade=t=out:st=$FS:d=1.5" -c:a aac -b:a 160k -t "$D" -movflags +faststart "$OUT"
