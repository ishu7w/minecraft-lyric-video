#!/bin/bash
# set.sh name "setcall(w)" "t,(camera),(looks at),lens" ... : test pictures of one set in a few seconds -> set_name.jpg. The set call may also set SKY_=(...)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")" || exit 1; n=$1; c=$2; shift 2; rm -f ts_${n}_*.png; "$B" --factory-startup -b --python testset.py -- "$c" "$n" "$@" </dev/null 2>&1 | grep -E "SET s|PIC s|Error|line [0-9]" | cut -c1-300
ffmpeg -v error -y -pattern_type glob -i "ts_${n}_*.png" -vf "tile=$#x1" -frames:v 1 -q:v 3 set_$n.jpg </dev/null && rm -f ts_${n}_*.png && echo set_$n.jpg
