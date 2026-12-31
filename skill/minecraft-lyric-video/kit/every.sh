#!/bin/bash
# every.sh step out.jpg cols [from to] : sheet of every n-th finished picture
cd "$(dirname "$0")"; n=$1; o=$2; c=$3; a=${4:-0}; b=${5:-99999}; rm -f .ev.txt; for f in full/[0-9]*.png; do k=$((10#$(basename $f .png))); [ $k -ge $a ] && [ $k -le $b ] && [ $(((k-a)%n)) -eq 0 ] && echo "file '$PWD/$f'" >> .ev.txt; done
r=$(( ($(wc -l < .ev.txt)+c-1)/c )); ffmpeg -v error -y -f concat -safe 0 -i .ev.txt -vf "scale=150:-1,tile=${c}x$r" -frames:v 1 -q:v 3 $o
