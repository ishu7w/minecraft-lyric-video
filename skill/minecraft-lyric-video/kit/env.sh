# env.sh : finds Blender, whisper, its model and Python on this computer. Every script here reads it.
# Your own places go in ~/.minecraft-lyric-video/settings, one per line:  BLENDER="/path/to/blender"   WHISPER_MODEL="/path/to/model.bin"   JOBS=2   DEST="$HOME/Movies/Edits"
MLV_HOME="${MLV_HOME:-$HOME/.minecraft-lyric-video}"; [ -f "$MLV_HOME/settings" ] && . "$MLV_HOME/settings"
for d_ in "$MLV_HOME/bin" "$MLV_HOME/venv/bin" "$MLV_HOME/venv/Scripts"; do [ -d "$d_" ] && PATH="$d_:$PATH"; done          # venv = Python with numpy and Pillow, made by setup.sh when needed
command -v python3 >/dev/null 2>&1 || python3(){ python "$@"; }
if [ -z "$BLENDER" ]; then
  for b_ in /Applications/Blender.app/Contents/MacOS/Blender "$HOME/Applications/Blender.app/Contents/MacOS/Blender" "$(command -v blender 2>/dev/null)" /snap/bin/blender "$HOME"/blender*/blender /opt/blender*/blender "/c/Program Files/Blender Foundation"/Blender*/blender.exe; do [ -x "$b_" ] && BLENDER="$b_"; case "$b_" in /Applications*|"$HOME/App"*) [ -x "$b_" ] && break;; esac; done
fi
if [ -z "$WHISPER_MODEL" ]; then
  for m_ in "$MLV_HOME/models/ggml-large-v3.bin" "$HOME/.cache/whisper/ggml-large-v3.bin" "$MLV_HOME/models/ggml-large-v3-turbo.bin" "$HOME/.cache/whisper/ggml-large-v3-turbo.bin"; do [ -s "$m_" ] && { WHISPER_MODEL="$m_"; break; }; done
fi
case "$WHISPER_MODEL" in *turbo*) WHISPER_DTW=large.v3.turbo;; *) WHISPER_DTW=large.v3;; esac
if [ -z "$JOBS" ]; then                                      # how many Blenders work at once: 3 with 16 GB of memory, 2 with 12, else 1
  r_=$( { { sysctl -n hw.memsize || /usr/sbin/sysctl -n hw.memsize; } 2>/dev/null || awk '/MemTotal/{print $2*1024}' /proc/meminfo 2>/dev/null; } | head -1); JOBS=$(awk -v r="${r_:-0}" 'BEGIN{g=r/2^30; print (g>15?3:(g>11?2:1))}')
fi
B="$BLENDER"; KS=$(seq 0 $((JOBS-1))); export BLENDER WHISPER_MODEL WHISPER_DTW JOBS PATH
mt(){ python3 -c "import os,sys;print(int(os.path.getmtime(sys.argv[1])))" "$1"; }              # when a file was last changed
