#!/bin/bash
# fin.sh seconds... : finished-quality pictures with the glow, side by side in fin.jpg (shows how long each takes)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; mkdir -p fin; a=("$@"); n=${#a[@]}
for k in $KS; do l=(); for((i=k;i<n;i+=JOBS));do l+=("${a[$i]}"); done; [ ${#l[@]} -gt 0 ] && "$B" --factory-startup -b film.blend --python still.py -- fin 100 16 "${l[@]}" 2>&1 | grep -E "STILL|Error" & done; wait
in=(); for t in "${a[@]}"; do ffmpeg -v error -y -i fin/$t.png -filter_complex "$(cat post.txt)" -map "[v]" -frames:v 1 fin/p$t.png; in+=(-i fin/p$t.png); done
[ $n -gt 1 ] && ffmpeg -v error -y "${in[@]}" -filter_complex "hstack=$n,scale=$((n*500)):-1" -q:v 3 fin.jpg || ffmpeg -v error -y "${in[@]}" -q:v 3 fin.jpg
