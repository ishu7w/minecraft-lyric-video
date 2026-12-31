#!/bin/bash
# scan.sh from to ... : quick rough text of parts of the song (hi), without word times, to find the lines you were given
. "$(dirname "$0")/env.sh"
one(){ f=audio/sc_$1; ffmpeg -v error -y -ss $1 -to $2 -i audio/song16.wav $f.wav; whisper-cli -m "$WHISPER_MODEL" -f $f.wav -l hi -bs 1 -bo 1 -mc 0 -nf -osrt -of $f >/dev/null 2>&1; echo "== $1"; python3 -c "
import re,sys
for b in open('$f.srt',errors='replace').read().strip().split('\n\n'):
    l=b.split('\n'); h,m,s=l[1].split(' ')[0].replace(',','.').split(':'); print('%.1f'%($1+int(m)*60+float(s)),' '.join(l[2:]))"; }
while [ $# -gt 0 ]; do one $1 $2; shift 2; done
