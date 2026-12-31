#!/bin/bash
# early.sh n1 n2 ... : finished pictures (numbers in full/) with the glow, side by side -> early.jpg
cd "$(dirname "$0")"; in=(); f=""; g=""; n=0
for k in "$@"; do p=$(ls full/*$(printf %04d $k).* 2>/dev/null | head -1); [ -n "$p" ] || continue; in+=(-i "$p"); f+="[$n:v]scale=540:-1[a$n];"; g+="[a$n]"; n=$((n+1)); done
[ $n -gt 1 ] || { echo "too few pictures yet"; exit 0; }
ffmpeg -v error -y "${in[@]}" -filter_complex "${f}${g}hstack=inputs=$n[x];$(sed 's/\[0:v\]/[x]/;s/sigma=12/sigma=6/;s/sigma=44/sigma=22/;s/,vignette=angle=0.34//' post.txt)" -map "[v]" -frames:v 1 -q:v 3 early.jpg && echo ok $n
