#!/bin/bash
# half.sh name seconds... : half-size finished pictures, 8 in a row -> name.jpg
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; o=$1; shift; mkdir -p half; a=("$@"); n=${#a[@]}
for k in $KS; do l=(); for((i=k;i<n;i+=JOBS));do l+=("${a[$i]}"); done; [ ${#l[@]} -gt 0 ] && "$B" --factory-startup -b film.blend --python still.py -- half 40 8 "${l[@]}" 2>&1 | grep -E "Error" & done; wait
in=(); f=""; i=0; for t in "${a[@]}"; do in+=(-i half/$t.png); f+="[$i:v]"; i=$((i+1)); done
c=${COLS_:-8}; lay=""; for((i=0;i<n;i++)); do lay+="$((i%c*432))_$((i/c*768))|"; done
ffmpeg -v error -y "${in[@]}" -filter_complex "${f}xstack=inputs=$n:layout=${lay%|}:fill=black[x];$(sed "s/\[0:v\]/[x]/;s/sigma=12/sigma=5/;s/sigma=44/sigma=18/;s/,vignette=angle=0.34//;s/\[v\]$/[y]/" post.txt);[y]scale=${WD_:-1800}:-1" -q:v 3 $o.jpg
