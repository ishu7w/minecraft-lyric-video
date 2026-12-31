#!/bin/bash
# cam.sh [t0 t1] : small quick film (about 2 min), sheet every 0.1 s (cam.jpg) and the camera measured against the channel
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; mkdir -p prev; [ $# -eq 0 ] && rm -f prev/*.png
for k in $KS; do "$B" --factory-startup -b film.blend --python prev.py -- $k $JOBS "$@" 2>&1 | grep -E "Error|line [0-9]" & done; wait
command -v node >/dev/null && node camscore.js || echo "(node is not installed: no camera numbers, look at cam.jpg)"
