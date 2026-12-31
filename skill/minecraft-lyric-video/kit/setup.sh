#!/bin/bash
# setup.sh check        what is installed, what is missing and the command that gets it. Changes nothing
# setup.sh python       makes an own small Python place with numpy and Pillow (only needed when check says so)
# setup.sh model        downloads the listening model, 3.1 GB (best word times).   setup.sh model small = 1.6 GB, for a computer with little space
# setup.sh test         builds a tiny film of 3 worlds, makes pictures of it and says how long a real film will take
cd "$(dirname "$0")" || exit 1; . ./env.sh; case "$(uname -s)" in Darwin) OS=mac;; Linux) OS=linux;; *) OS=win;; esac; MISS=0; NEXT=""
ok(){ printf 'OK       %-22s %s\n' "$1" "$2"; }; note(){ printf 'NOTE     %-22s %s\n' "$1" "$2"; }
no(){ printf 'MISSING  %-22s %s\n' "$1" "$2"; MISS=$((MISS+1)); [ -n "$NEXT" ] || NEXT="$1: $2"; }
how(){ # program -> how to get it on this computer
  if [ $OS = mac ] && ! command -v brew >/dev/null 2>&1 && [ "$1" != blender ]; then echo "install Homebrew first (https://brew.sh), then: brew install $2"; return; fi
  case $OS:$1 in
    mac:blender) command -v brew >/dev/null 2>&1 && echo "brew install --cask blender   (or the installer from https://www.blender.org/download/)" || echo "download it from https://www.blender.org/download/ and drag it into Applications";;
    linux:blender) echo "download the Linux file from https://www.blender.org/download/, unpack it in your home folder (or: sudo snap install blender --classic)";;
    win:blender) echo "winget install BlenderFoundation.Blender   (or the installer from https://www.blender.org/download/)";;
    mac:*) echo "brew install $2";;
    linux:whisper) echo "build whisper.cpp (https://github.com/ggml-org/whisper.cpp) and put whisper-cli into $MLV_HOME/bin";;
    linux:*) command -v apt >/dev/null 2>&1 && echo "sudo apt install $3" || echo "install $3 with your package manager";;
    win:whisper) echo "get the Windows zip from https://github.com/ggml-org/whisper.cpp/releases and put its files into $MLV_HOME/bin";;
    win:ffmpeg) echo "winget install Gyan.FFmpeg";; win:python) echo "winget install Python.Python.3.13";;
  esac; }
check(){
  echo "Computer: $(uname -sm), Blenders at once: $JOBS"
  if [ -x "$BLENDER" ]; then v=$("$BLENDER" --version 2>/dev/null </dev/null | head -1 | grep -oE "[0-9]+\.[0-9]+(\.[0-9]+)?"); ok Blender "$v   $BLENDER"; case "$v" in 5.[3-9]*|5.[1-9][0-9]*|[6-9].*) ;; *) note Blender "made and tested with 5.3; version $v is not tested. If the test fails, get the newest one";; esac; else no Blender "$(how blender)"; fi
  if command -v ffmpeg >/dev/null 2>&1; then ffmpeg -hide_banner -encoders 2>/dev/null </dev/null | grep -q libx264 && ok ffmpeg "$(ffmpeg -version | head -1 | cut -d' ' -f3)" || no ffmpeg "this ffmpeg cannot write mp4 (libx264 is missing). $(how ffmpeg ffmpeg ffmpeg)"; else no ffmpeg "$(how ffmpeg ffmpeg ffmpeg)"; fi
  if python3 -c 1 >/dev/null 2>&1; then ok Python "$(python3 -V 2>&1 | cut -d' ' -f2)"; if python3 -c "import numpy,PIL" 2>/dev/null; then ok "numpy, Pillow" "$(python3 -c 'import numpy,PIL;print(numpy.__version__,PIL.__version__)')"; else no "numpy, Pillow" "./setup.sh python"; fi; else no Python "$(how python python python3\ python3-venv)"; fi
  command -v whisper-cli >/dev/null 2>&1 && ok whisper-cli "$(command -v whisper-cli)" || no whisper-cli "$(how whisper whisper-cpp)"
  [ -s "$WHISPER_MODEL" ] && ok "listening model" "$WHISPER_MODEL" || no "listening model" "./setup.sh model   (3.1 GB, or: ./setup.sh model small   1.6 GB)"
  f=$(df -Pk "$HOME" | awk 'NR==2{printf "%.0f",$4/1048576}'); [ "${f:-0}" -ge 8 ] && ok "free space" "$f GB" || note "free space" "only $f GB free. A film needs about 5 GB while it is being made"
  if [ $MISS = 0 ]; then echo "READY. Next: ./setup.sh test"; else echo "NOT READY: $MISS missing. Do this first -> $NEXT"; return 1; fi; }
model(){
  if [ "$1" = small ]; then n=ggml-large-v3-turbo.bin; h=1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69; else n=ggml-large-v3.bin; h=64d182b440b98d5203c4f9bd541544d84c605196c4f7b845dfa11fb23594d1e2; fi
  mkdir -p "$MLV_HOME/models"; o="$MLV_HOME/models/$n"; [ -s "$o" ] && { echo "already there: $o"; return; }
  curl -fL -C - --retry 5 -o "$o.part" "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/$n" || { echo "the download stopped: run the same command again, it goes on where it was"; return 1; }
  s=$(python3 -c "
import hashlib,sys
h=hashlib.sha256(); f=open(sys.argv[1],'rb')
for b in iter(lambda:f.read(1<<22),b''): h.update(b)
print(h.hexdigest())" "$o.part"); [ "$s" = "$h" ] || { echo "the file is not complete or not the right one: delete $o.part and run it again"; return 1; }
  mv "$o.part" "$o"; echo "SAVED $o"; }
pyth(){ python3 -m venv "$MLV_HOME/venv" && { p="$MLV_HOME/venv/bin/python3"; [ -x "$p" ] || p="$MLV_HOME/venv/Scripts/python.exe"; "$p" -m pip install -q numpy pillow && echo "SAVED $MLV_HOME/venv"; }; }
tst(){
  W="$MLV_HOME/test"; rm -rf "$W"; mkdir -p "$W"; for f in *; do case "$f" in song-example-*|example-plan-*|__pycache__) ;; *) cp -R "$f" "$W"/;; esac; done; cd "$W" || return 1; cp starter.py song.py; echo "HELLO BLOCK WORLD" > lyrics.txt; mkdir -p audio
  ffmpeg -v error -y -f lavfi -i "sine=f=70:d=6,volume='lt(mod(t,0.5),0.08)':eval=frame" -ac 2 -ar 44100 audio/clip.wav </dev/null
  echo "building a tiny film ..."; t0=$(date +%s); ./b.sh </dev/null; [ -f film.blend ] || { echo "TEST FAILED: the build made no film. Look at $W/.b.txt"; return 1; }; t1=$(date +%s)
  echo "making pictures ..."; ./big.sh test.jpg 3 1.2 3.2 5.2 </dev/null; [ -s test.jpg ] || { echo "TEST FAILED: no pictures. Blender needs a graphics card it can draw with; look at the messages above"; return 1; }
  mkdir -p full; ./fp.sh film.blend full/now.json > .r.txt 2>&1; seq 60 95 | tr '\n' ' ' > full/todo.txt; m=$(mt film.blend)                 # 0.6 s of film, finished quality
  for k in $KS; do "$B" --factory-startup -b film.blend --python render60.py -- $k $JOBS full 8 $m </dev/null > full_$k.log 2>&1 & done; wait
  ffmpeg -v error -y -framerate 60 -start_number 60 -i full/%04d.png -i audio/clip.wav -filter_complex "$(cat post.txt)" -map "[v]" -map 1:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest test.mp4 </dev/null; [ -s test.mp4 ] || { echo "TEST FAILED: ffmpeg made no film"; return 1; }
  python3 - $((t1-t0)) <<'P'
import glob,re,sys
t=sorted(float(m) for f in glob.glob('full_*.log') for m in re.findall(r'^F \d+ ([\d.]+)',open(f,errors='replace').read(),re.M)); n=max(1,len(glob.glob('full_*.log')))
if not t: print('TEST FAILED: the render made no pictures. Look at the full_*.log files'); sys.exit(1)
k=t[len(t)//2]/n; print('build %s s, one finished picture about %.1f s. A film of 25 s (1500 pictures) with full worlds takes about %.0f to %.0f minutes to render here.'%(sys.argv[1],k,1500*k*1.3/60,1500*k*2.6/60)); print('TEST PASSED')
P
  r=$?; echo "look at $W/test.jpg: three worlds, a boy and a girl, the words HELLO, BLOCK, WORLD (and test.mp4, half a second of finished film)"; return $r; }
case "$1" in check|"") check;; python) pyth;; model) model "$2";; test) tst;; *) sed -n 2,5p "$0";; esac
