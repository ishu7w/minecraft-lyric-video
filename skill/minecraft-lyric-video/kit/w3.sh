#!/bin/bash
# w3.sh a b ... : word times (song seconds) from short windows given in song seconds
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; while [ $# -gt 1 ]; do ffmpeg -v error -y -ss $1 -to $2 -i audio/song16.wav audio/q.wav; whisper-cli -m "$WHISPER_MODEL" -f audio/q.wav -l en -ml 1 -sow -ojf -mc 0 -dtw $WHISPER_DTW -nfa -of audio/q >/dev/null 2>&1; python3 - $1 <<'Q'
import json,sys
a=float(sys.argv[1]); d=json.load(open('audio/q.json')); print(a,' '.join('%s %.2f'%(x['text'].strip(),a+x['offsets']['from']/1000) for x in d['transcription']))
Q
shift 2; done
