#!/bin/bash
# render.sh folder samples [from to] : renders what is missing or changed, from a copy of film.blend. Start it at the first good build and leave it on:
# it pauses while checks run, takes over every newer build by itself, does only the pictures a fix really changed, and ends when all pictures fit the newest build.
# With from/to (seconds): makes just that part again.
. "$(dirname "$0")/env.sh"
main(){          # bash reads all of this first, so the file may be changed while it runs
cd "$(dirname "$0")" || exit 1; d=$1; n=$2; a=$3; b=$4; mkdir -p $d
if [ -f $d/pid ] && kill -0 "$(cat $d/pid)" 2>/dev/null; then echo "already running"; exit 0; fi; echo $$ > $d/pid; trap 'rm -f $d/pid snap_$$.blend*' EXIT
for try in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do
  m=$(mt film.blend); cp film.blend snap_$$.blend; ./fp.sh snap_$$.blend $d/now.json >/dev/null || exit 1; echo $m > $d/now.mt; python3 todo.py $d $a $b; a=; b=
  [ -s $d/todo.txt ] || break
  for k in $KS; do "$B" --factory-startup -b snap_$$.blend --python render60.py -- $k $JOBS $d $n $m </dev/null > ${d}_$k.log 2>&1 & done; wait
  grep -h Error ${d}_?.log | sort | uniq -c | head -5; [ "$(mt film.blend)" = "$m" ] && python3 todo.py $d | grep -q "^0 of" && break
done
echo "pictures: $(ls $d/[0-9]*.png | wc -l)"
}
main "$@"; exit
