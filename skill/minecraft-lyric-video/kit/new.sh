#!/bin/bash
# new.sh folder "song file" [language]   starts a new song from the kit; song.py is the clean starter
K="$(cd "$(dirname "$0")" && pwd)"; [ -e "$1" ] && { echo "already exists: $1"; exit 1; }; [ -f "$2" ] || { echo "no such song: $2"; exit 1; }; mkdir -p "$1" || exit 1
for f in "$K"/*; do case "${f##*/}" in song-example-*|example-plan-*|mk-example*|__pycache__) ;; *) cp -R "$f" "$1"/;; esac; done; cp "$K/starter.py" "$1/song.py"; : > "$1/lyrics.txt"; echo "$K" > "$1/.kit"; cd "$1" && ./prep.sh "$2" "$3"
