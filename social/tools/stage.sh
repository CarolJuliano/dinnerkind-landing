#!/bin/bash
for d in /tmp/dk/out3/*/; do b=$(basename "$d"); n=${b:0:3}; o=/tmp/dkrepo/social/p/$n; mkdir -p $o
 i=1; for f in "$d"*.jpg; do cp "$f" $o/t$(printf %02d $i).jpg; i=$((i+1)); done
 i=1; for f in "/tmp/dk/out45b/$b/"*.jpg; do cp "$f" $o/f$(printf %02d $i).jpg; i=$((i+1)); done
 cp /tmp/dk/vid3/s$n.mp4 $o/v.mp4; done
