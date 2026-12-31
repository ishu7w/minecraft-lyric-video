#!/bin/bash
# soft.sh sheet.jpg columns "from to step" ... : small stills of slow changes, one row each (3 Blenders at once)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; O=$1; C=$2; shift 2; rm -rf soft; mkdir soft
python3 - $C "$@" > soft/list.txt <<'P'
import sys
c=int(sys.argv[1])
for r,q in enumerate(sys.argv[2:]):
    a,s=[float(x) for x in q.split()]; [print('%.4f 22 5 soft/s%02d_%02d.png'%(a+s*i,r,i)) for i in range(c)]
P
for k in $KS; do "$B" --factory-startup -b film.blend --python stills.py -- soft/list.txt $k $JOBS 2>&1 | grep -E "Error" & done; wait
ffmpeg -v error -y -pattern_type glob -i 'soft/s*.png' -vf "tile=${C}x$#,scale='min(2000,iw)':-1" -frames:v 1 -q:v 3 $O
