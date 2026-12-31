#!/bin/bash
# finish.sh frames seconds output.mp4 : checks the count, adds glow and the original song
set -e; n=$(ls full/[0-9]*.png | wc -l | tr -d ' '); [ "$n" = "$1" ] || { echo "only $n of $1 pictures"; exit 1; }
mkdir -p "$(dirname "$3")"; [ -e "$3" ] && { echo "already exists: $3"; exit 1; }
ffmpeg -v error -framerate 60 -i full/%04d.png -i audio/clip.wav -filter_complex "$(cat post.txt)" -map "[v]" -map 1:a -c:v libx264 -preset faster -crf 17 -maxrate 30M -bufsize 45M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -t $2 "$3"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of compact "$3"; ls -lh "$3" | awk '{print $5}'
