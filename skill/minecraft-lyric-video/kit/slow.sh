#!/bin/bash
# slow.sh start end speed "prompt" lang : word times (song seconds) from a slowed-down window, with the known words as a hint
. "$(dirname "$0")/env.sh"
f=audio/sl_$1_$3; ffmpeg -v error -y -ss $1 -to $2 -i audio/song16.wav -af "highpass=f=180,lowpass=f=6000,atempo=$3,adelay=400,apad=pad_dur=1.5" $f.wav
whisper-cli -m "$WHISPER_MODEL" -f $f.wav -l ${5:-hi} --prompt "$4" -ml 1 -sow -ojf -mc 0 -dtw $WHISPER_DTW -nfa -of $f >/dev/null 2>&1
python3 - $1 $f $3 <<'P'
import json,sys
a=float(sys.argv[1]); s=float(sys.argv[3]); d=json.load(open(sys.argv[2]+'.json',encoding='utf8',errors='replace'))['transcription']; o=[]
for x in d:
    t=[q['t_dtw'] for q in x['tokens'] if q.get('t_dtw',-1)>0]
    if x['text'].strip() and '[' not in x['text']: o.append('%s@%.2f/%.2f'%(x['text'].strip(),a+((t[0]/100-.4)*s if t else 0),a+(x['offsets']['from']/1000-.4)*s))
print(sys.argv[1],sys.argv[3],' '.join(o))
P
