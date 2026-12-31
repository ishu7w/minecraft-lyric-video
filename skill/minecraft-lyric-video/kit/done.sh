#!/bin/bash
# done.sh "Song Name" : saves the film with the song, then every check of the finished film at the same time (all13.jpg, fast.jpg, single bad pictures, flicker)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; f=$(python3 left.py); echo "$f"; case "$f" in *"all done") ;; *) exit 1;; esac
python3 flick.py > .flick.txt 2>&1 & ./make.sh save "$1" </dev/null 2>&1 | tee .save.txt; O=$(grep "^SAVED" .save.txt | sed 's/^SAVED //;s/ (whole film.*//'); [ -f "$O" ] || { wait; exit 1; }
./after.sh "$O" & python3 blink.py "$O" > .blink.txt 2>&1 & wait; cat .flick.txt .blink.txt </dev/null
