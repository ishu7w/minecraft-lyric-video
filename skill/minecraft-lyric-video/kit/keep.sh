#!/bin/bash
# keep.sh NN : after a song, puts what changed back into the skill's kit: scripts, worlds, blocks, outfits, the song as song-example-NN.txt, plan.md as example-plan-NN.md. The starter stays the starter.
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; K="$(cat .kit 2>/dev/null || echo "$HOME/.claude/skills/minecraft-lyric-video/kit")"; [ -n "$1" ] && [ -f plan.md ] && [ -f song.py ] || { echo "keep.sh NN, with plan.md and song.py here"; exit 1; }
[ -e "$K/song-example-$1.txt" ] && { echo "song-example-$1.txt already exists: take the next number"; exit 1; }
python3 api.py || exit 1; cp song.py "$K/song-example-$1.txt"; cp plan.md "$K/example-plan-$1.md"
for f in *.py *.sh atlas*.png atlas.json fontstyles.json post*.txt api.md; do
  [ "$f" = song.py ] && continue; [ -e "$f" ] || continue
  if [ -e "$K/$f" ]; then cmp -s "$f" "$K/$f" || { cp "$f" "$K/$f"; echo "changed: $f"; }
  else case $f in worlds*.py) cp "$f" "$K/$f"; echo "new: $f";; *) echo "only here, not copied: $f";; esac; fi
done
for f in "$K"/*.py; do python3 -m py_compile "$f" || echo "BROKEN $f"; done; rm -rf "$K/__pycache__"; cmp song.py "$K/song-example-$1.txt" && cmp plan.md "$K/example-plan-$1.md" && echo KEPT
