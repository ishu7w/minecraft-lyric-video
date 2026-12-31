#!/bin/bash
# words.sh video out.jpg cols seconds... : those moments of a finished video in one sheet
. "$(dirname "$0")/env.sh"
v=$1; o=$2; c=$3; shift 3; e=""; for t in "$@"; do e+="eq(n\\,$(python3 -c "print(round($t*60))"))+"; done
ffmpeg -v error -y -i "$v" -vf "select='${e%+}',scale=200:-1,tile=${c}x$(( ($#+c-1)/c ))" -fps_mode passthrough -frames:v 1 $o
