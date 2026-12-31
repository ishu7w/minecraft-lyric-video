#!/bin/bash
# shots.sh [name ...] : makes the light pictures again (3 Blenders at once). Run after a build, whenever a pictured scene changed. Names from shots.txt, nothing = all
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; if [ $# -gt 0 ]; then set -- "$*"; else set -- "first p1 p2" "p3 p4 p5" "w7 w9 him"; fi
for g in "$@"; do "$B" --factory-startup -b film.blend --python shots.py -- $g 2>&1 | grep -E "EXR ok|Error|line [0-9]" & done; wait
