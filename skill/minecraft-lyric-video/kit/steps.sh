#!/bin/bash
# steps.sh ["name from to" ...] : every 60-fps picture of set changes, one sheet each, all in one go. Nothing given = all changes of the film (k01.jpg ...)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; rm -rf stp; mkdir -p stp; python3 - "$@" > stp/list.txt <<'P'
import sys,math
A=[a.split() for a in sys.argv[1:]]
if not A:
    I={l.split()[0]:l.split()[1:] for l in open('info.txt') if l.strip()}; c=[float(x) for x in I.get('cuts',[])]; T=sorted(set(c+[float(x) for x in I.get('joins',[])[::6]])); D=float(I['seconds'][0]); U=[]
    for t in T:
        if not U or t-U[-1]>.05: U.append(t)
    A=[('k%02d'%(i+1),max(0,t-.17),min(D-.02,t+.23)) for i,t in enumerate(U)]
for n,a,b in A:
    for j in range(math.ceil(float(a)*60-1e-6),math.floor(float(b)*60+1e-6)+1): print('%.5f 40 6 stp/%s_%04d.png'%((j*.5-.25)/30,n,j))
P
./pics.sh stp/list.txt; for n in $(awk '{print $4}' stp/list.txt | sed 's/.*\///;s/_[0-9]*\.png//' | sort -u); do c=$(ls stp/${n}_*.png | wc -l); ffmpeg -v error -y -pattern_type glob -i "stp/${n}_*.png" -vf "tile=12x$(((c+11)/12)),scale=1800:-1,eq=contrast=1.08:saturation=1.1" -frames:v 1 -q:v 3 $n.jpg </dev/null & done; wait; echo "sheets: $(awk '{print $4}' stp/list.txt | sed 's/.*\///;s/_[0-9]*\.png//' | sort -u | tr '\n' ' ')"
