#!/bin/bash
# sheet.sh folder cols pct seconds...
. "$(dirname "$0")/env.sh"
d=$1; c=$2; p=$3; shift 3; a=("$@"); n=${#a[@]}
for k in $KS; do l=(); for((i=k;i<n;i+=JOBS));do l+=("${a[$i]}"); done; [ ${#l[@]} -gt 0 ] && "$B" --factory-startup -b film.blend --python still.py -- $d $p 12 "${l[@]}" 2>&1 | grep -E "Error|line [0-9]|STILL" & done; wait
in=(); for f in "${a[@]}"; do in+=(-i "$d/$f.png"); done; w=$((1080*p/100)); h=$((1920*p/100)); L=$(python3 -c "print('|'.join(f'{i%$c*$w}_{i//$c*$h}' for i in range($n)))")
ffmpeg -v error -y "${in[@]}" -filter_complex "xstack=inputs=$n:layout=$L:fill=black" $d.png
