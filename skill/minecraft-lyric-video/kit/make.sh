#!/bin/bash
# make.sh go (build + every check) | build | check [film words joins size] | size | look [seconds...] | joins | cam [t0 t1] | render | save "Song Name" | live | frames
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; c=$1; shift
val(){ grep "^$1 " info.txt | cut -d' ' -f2-; }
case $c in
build) [ -f atlas.png ] || python3 tex.py; "$B" --factory-startup -b --python song.py 2>&1 | grep -E "Error|line [0-9]|HITS|BUILT|sign|INFO_|\.\." | tee build.log; [ -f film.blend ] || exit 1; grep INFO_ build.log | sed 's/INFO_//' > info.txt; cp film.blend .l.blend && mv .l.blend live.blend;;
go) ./make.sh build && ./check.sh;;
check) ./check.sh "$@";;
look) [ $# -gt 0 ] || set -- $(val words); ./sheet.sh look 6 30 "$@" | grep Error; echo "look.png";;
size) "$B" --factory-startup -b film.blend --python sizes.py 2>&1 | grep -E "^SIZE|^CHECK|Error";;
joins) ./sheet.sh joins 6 24 $(val joins) | grep Error; "$B" --factory-startup -b --python camtest.py -- "$PWD/film.blend" 2>&1 | grep -E "px|change"; echo "joins.png";;
cam) ./cam.sh "$@" && ffmpeg -v error -y -framerate 30 -pattern_type glob -i 'prev/*.png' -vf "select='not(mod(n,5))',scale=150:-1,tile=15x$(( ($(ls prev | wc -l)+74)/75 ))" -frames:v 1 cam.jpg && echo cam.jpg;;
render) exec ./render.sh full 8 "$@";;         # start it at the first good build, in the background; or: render 12.5 14  = only that part again
frames) python3 left.py;;
save) d="${DEST:-$HOME/Downloads/Minecraft Edits}/$1"; mkdir -p "$d"; n=1; s=$(echo "$1" | tr 'A-Z ' 'a-z-'); while [ -e "$d/$s-v$n.mp4" ]; do n=$((n+1)); done; o="$d/$s-v$n.mp4"
  ./finish.sh "$(val frames)" "$(val seconds)" "$o" && python3 check.py "$o" audio/clip.wav "$(val frames)" && ffmpeg -v error -y -i "$o" -vf "fps=2,scale=200:-1,tile=11x7" -frames:v 1 all.jpg && echo "SAVED $o (whole film: all.jpg)";;
live) case "$B" in *.app/Contents/MacOS/*) open -na "${B%/Contents/MacOS/*}" --args --python "$PWD/${1:-watch}.py";; *) nohup "$B" --python "$PWD/${1:-watch}.py" >/dev/null 2>&1 & esac;;
*) sed -n 2p "$0";;
esac
