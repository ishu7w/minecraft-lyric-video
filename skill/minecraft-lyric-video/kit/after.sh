#!/bin/bash
# after.sh "finished.mp4" [seconds ...] : look at the SAVED film. all13.jpg = every 13th picture; fast.jpg = every picture around each set change (one row each) and around any extra seconds given
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; O=$1; shift; [ -f "$O" ] || { echo "no film: $O"; exit 1; }
N=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$O" </dev/null | tr -dc 0-9)
R=$(python3 - "$N" "$@" <<'P'
import sys
n=int(sys.argv[1]); I={l.split()[0]:l.split()[1:] for l in open('info.txt') if l.strip()}
t=sorted({round(float(x)*60) for x in I.get('joins',[])[::6]+I.get('cuts',[])+sys.argv[2:]}); a=[max(0,min(n-17,x-8)) for x in t]; b=[]
for x in a:
    if not b or x>=b[-1]+17: b.append(x)
    elif b[-1]+17<=n-17: b.append(b[-1]+17)
print(len(b),'+'.join('between(n,%d,%d)'%(x,x+16) for x in b))
P
); L=${R%% *}; E=${R#* }
ffmpeg -v error -y -i "$O" -vf "select='not(mod(n,13))',scale=142:-1,tile=14x$(( (N/13+14)/14 ))" -fps_mode vfr -frames:v 1 -q:v 3 all13.jpg </dev/null &
[ "$L" -gt 0 ] && ffmpeg -v error -y -i "$O" -vf "select='$E',scale=112:-1,tile=17x$L" -fps_mode vfr -frames:v 1 -q:v 3 fast.jpg </dev/null &
wait; echo "all13.jpg ($N pictures), fast.jpg ($L rows)"
