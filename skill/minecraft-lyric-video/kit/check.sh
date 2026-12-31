#!/bin/bash
# check.sh [film|words|joins|size ...] : every look needed, in one go. Uses pictures of the running render where it can. Nothing = all of them.
# film.jpg = the whole film each 0.5 s; words.jpg = each word early, middle, late; joins.jpg = every picture around each hidden change (one row each); plus the size check
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; [ $# -gt 0 ] || set -- film words joins size
rm -rf chk; mkdir -p chk .busy; touch .busy/$$; trap 'rm -f .busy/$$' EXIT; python3 - "$@" > chk/list.txt <<'P'
import sys,re
I={l.split()[0]:[float(x) for x in l.split()[1:] if x.replace('.','',1).replace('-','',1).isdigit()] for l in open('info.txt') if l.strip()}; D=I['seconds'][0]; w=sys.argv[1:]
if 'film' in w: [print('%.3f 20 6 chk/f%03d.png'%(i*.5+.2,i)) for i in range(int((D-.2)/.5)+1)]
if 'words' in w:
    for i in range(0,len(I['span']),2):
        a=I['span'][i]; b=min([I['span'][i+1],D-.05]+[q-.12 for q in I['cuts'] if q>a+.2]); [print('%.3f 26 6 chk/w%03d_%d.png'%(t,i//2,k)) for k,t in enumerate((min(a+.42,b),(a+.4+b)/2,max(b-.02,a+.3)))]
if 'joins' in w:
    for i,t in enumerate(I['cuts']): [print('%.4f 20 6 chk/j%02d_%02d.png'%(t+(q-9.5)/60,i,q)) for q in range(20)]
P
./pics.sh chk/list.txt &
case " $* " in *" size "*) "$B" --factory-startup -b film.blend --python sizes.py 2>&1 | grep -E "^CHECK|Error" & ;; esac; wait
m(){ ls chk/$1*.png >/dev/null 2>&1 && ffmpeg -v error -y -pattern_type glob -i "chk/$1*.png" -vf "tile=$2x$(( ($(ls chk/$1*.png | wc -l)+$2-1)/$2 )),scale='min(2000,iw)':-1" -frames:v 1 -q:v 3 $3 && echo $3; }
m f 14 film.jpg; m w 9 words.jpg; m j 20 joins.jpg; true
