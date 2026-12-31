#!/bin/bash
# big.sh sheet.jpg columns t1 t2 ... : large stills of any moments in one sheet
cd "$(dirname "$0")" || exit 1; O=$1; C=$2; shift 2; D=bg_$$; mkdir -p $D; i=0; for t in "$@"; do printf '%s 45 8 %s/b%03d.png\n' $t $D $i; i=$((i+1)); done > $D/l.txt
./pics.sh $D/l.txt; ffmpeg -v error -y -pattern_type glob -i "$D/b*.png" -vf "tile=${C}x$(((i+C-1)/C)),scale='min(2000,iw)':-1" -frames:v 1 -q:v 3 $O </dev/null; rm -rf $D
