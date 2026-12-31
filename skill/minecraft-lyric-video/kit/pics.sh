#!/bin/bash
# pics.sh list.txt : makes the pictures of a list (lines "seconds percent samples file"), from the render when it has them, else as quick stills with 3 Blenders. The render waits meanwhile.
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; mkdir -p .busy; touch .busy/$$; trap 'rm -f .busy/$$' EXIT; python3 grab.py "$1"; [ -s "$1.todo" ] || exit 0
for k in $KS; do "$B" --factory-startup -b film.blend --python stills.py -- "$1.todo" $k $JOBS </dev/null 2>&1 | grep -E "Error|line [0-9]" & done; wait
