#!/bin/bash
# fp.sh film.blend out.json : fingerprints of all pictures (3 at once), each joined with its neighbours because of the motion blur
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; o=$2; for k in 0 1 2 3; do "$B" --factory-startup -b "$1" --python fp.py -- $k 4 "$o.$k" </dev/null 2>&1 | grep -E "Error|line [0-9]" & done; wait
python3 - "$o" <<'P'
import json,sys,hashlib,os
o=sys.argv[1]; R={}
for k in range(4): R.update({int(a):b for a,b in json.load(open(f'{o}.{k}')).items()}); os.remove(f'{o}.{k}')
n=len(R); json.dump([hashlib.blake2b((R[max(0,j-1)]+R[j]+R[min(n-1,j+1)]).encode(),digest_size=8).hexdigest() for j in range(n)],open(o,'w')); print(n,'pictures')
P
