#!/bin/bash
# win.sh start end : words heard in one short window of the song (song seconds)
. "$(dirname "$0")/env.sh"
f=audio/win_$1; ffmpeg -v error -y -ss $1 -to $2 -i audio/song16.wav -af "adelay=300,apad=pad_dur=1.5" $f.wav
whisper-cli -m "$WHISPER_MODEL" -f $f.wav -l $(cat audio/lang) -ml 1 -sow -ojf -mc 0 -dtw $WHISPER_DTW -nfa -of $f >/dev/null 2>&1
python3 - $1 $f <<'P'
import json,sys
a=float(sys.argv[1])-.3; d=json.load(open(sys.argv[2]+'.json',encoding='utf8',errors='replace'))['transcription']; o=[]
for x in d:
    t=[q['t_dtw'] for q in x['tokens'] if q.get('t_dtw',-1)>0]
    if x['text'].strip() and '[' not in x['text']: o.append('%s@%.2f'%(x['text'].strip(),a+(t[0]/100 if t else x['offsets']['from']/1000)))
print(sys.argv[1],' '.join(o))
P
