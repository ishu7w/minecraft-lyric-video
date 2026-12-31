#!/bin/bash
# edge.sh out.jpg first step count : finished pictures side by side, to see when a word reaches the edge
cd "$(dirname "$0")"; rm -f ".eg_$1.txt"; for ((i=0;i<$4;i++)); do echo "file '$PWD/full/$(printf %04d $(($2+i*$3))).png'" >> ".eg_$1.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i ".eg_$1.txt" -vf "crop=iw:ih*0.42:0:0,scale=240:-1,tile=${4}x1" -frames:v 1 -q:v 3 "$1"
