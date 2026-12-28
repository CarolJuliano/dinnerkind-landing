#!/bin/bash
# stage5.sh N... : copy LIGHT renders into repo p/NNN and rebuild video
for n in "$@"; do N=$(printf %03d $n); o=/tmp/dkrepo/social/p/$N
 d19=$(ls -d /tmp/dk/L19/$N*/); d45=$(ls -d /tmp/dk/L45/$N*/)
 rm -f $o/t*.jpg $o/f*.jpg
 i=1; for f in "$d19"*.jpg; do cp "$f" $o/t$(printf %02d $i).jpg; i=$((i+1)); done
 i=1; for f in "$d45"*.jpg; do cp "$f" $o/f$(printf %02d $i).jpg; i=$((i+1)); done
done
python3 /tmp/dkrepo/social/music/vid2.py "$@"
