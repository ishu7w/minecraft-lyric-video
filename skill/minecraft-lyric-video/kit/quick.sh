#!/bin/bash
# quick.sh [t0 t1]: one small picture every 0.1 s of the film -> q1.jpg q2.jpg ... (9 columns of 1 s? no: 20 columns = 2 s a row)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; mkdir -p prev; rm -f prev/*.png q?.jpg
for k in 0 3 6; do "$B" --factory-startup -b film.blend --python prev.py -- $k 9 "$@" 2>&1 | grep -E "Error|line [0-9]" & done; wait
ffmpeg -v error -y -framerate 10 -pattern_type glob -i 'prev/*.png' -vf "scale=120:-1,tile=17x5" q%d.jpg; ls q?.jpg
