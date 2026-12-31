#!/bin/bash
# prep.sh "song file" [language: hi, en, auto]   -> audio/, beats, first rough word times (under 1 minute for a whole song)
. "$(dirname "$0")/env.sh"
H_="$(cd "$(dirname "$0")" && pwd)"; mkdir -p audio; cd audio || exit 1; L=${2:-auto}; W=$L; [ "$L" = pa ] && W=hi          # the whole-song pass hears Punjabi best as Hindi; part.py and slow.sh still use pa
ffmpeg -v error -y -i "$1" -ar 44100 song.wav </dev/null & ffmpeg -v error -y -i "$1" -ac 1 -ar 16000 song16.wav </dev/null & wait
PYTHONPATH="$H_" python3 "$H_/beats.py" song.wav beats.json > beats.log 2>&1 &
whisper-cli -m "$WHISPER_MODEL" -f song16.wav -l $W -ml 1 -sow -ojf -mc 0 -nf -bs 1 -bo 1 -of words > w.log 2>&1 </dev/null; wait       # -nf -bs 1 -bo 1: one try for each piece, so it cannot get stuck
tail -3 beats.log; echo "$L" > lang
python3 - <<'P'
import json,wave; W=json.load(open('words.json',encoding='utf8',errors='replace'))['transcription']; q=wave.open('song16.wav'); D=q.getnframes()/16000; prev=0; print(len(W),'words in',round(D),'s, long gaps:')
run=1; last=None; st=0
for x in W:
    a,b=[x['offsets'][k]/1000 for k in ('from','to')]; t=x['text'].strip().lower()
    if a-prev>1.5: print(f'  {prev:.1f} -> {a:.1f}')
    if t==last and t: run+=1
    else: run=1; st=a
    if run==9: print(f'  !! the same word again and again from {st:.0f} s: listen there with ./wins.sh {st:.0f}-{st+6:.0f}')
    last=t; prev=b
if D-prev>20: print(f'  !! nothing heard after {prev:.0f} s')
P
