# Setting it up on a new computer

For Claude: go through this with the person, one step at a time. Say in one short sentence what the step is for, run the command yourself where you can, then run `./setup.sh check` again and tell them what is done and what comes next. Ask before every download and every install (name, size, from where). Skip everything that already says OK. Never ask for passwords: if a command needs one (sudo, an installer), give the person the command and let them run it.

All commands run in `~/.claude/skills/minecraft-lyric-video/kit`.

## Step 0: look
`./setup.sh check` lists what is there, what is missing and the command for this computer. The last line says what to do first.

## Step 1: Blender (free, about 400 MB; draws the film)
1. **Mac:** `brew install --cask blender`, or download it from https://www.blender.org/download/ and drag it into Applications. **Windows:** `winget install BlenderFoundation.Blender` or the installer from the same page. **Linux:** the file from the same page, unpacked in the home folder, or `sudo snap install blender --classic`. Version 5.3 or newer.
2. Ask the person to open Blender once by hand and close it again. On a Mac this is where the system asks whether the app may be opened.
3. That is all. No add-ons, no settings, no Blender knowledge: the scripts drive it from outside, without a window.
4. Blender somewhere unusual? Put `BLENDER="/full/path/to/blender"` into `~/.minecraft-lyric-video/settings`.

## Step 2: ffmpeg (free; joins pictures and song into a video)
Mac `brew install ffmpeg`, Windows `winget install Gyan.FFmpeg`, Ubuntu `sudo apt install ffmpeg`. On a Mac without Homebrew: https://brew.sh first.

## Step 3: Python with numpy and Pillow (free; small helpers)
Python 3.9 or newer is on most computers. When only numpy or Pillow is missing: `./setup.sh python`. It makes an own small folder (`~/.minecraft-lyric-video/venv`) and leaves the computer's Python alone.

## Step 4: whisper (free, runs offline; hears when each word is sung)
1. The program: Mac `brew install whisper-cpp`. Windows: the zip from https://github.com/ggml-org/whisper.cpp/releases, its files go into `~/.minecraft-lyric-video/bin`. Linux: build https://github.com/ggml-org/whisper.cpp and put `whisper-cli` there.
2. The listening model: `./setup.sh model` (3.1 GB, best word times) or `./setup.sh model small` (1.6 GB). It comes from huggingface.co/ggerganov/whisper.cpp, is checked after the download, and goes on where it stopped when the internet breaks.

## Step 5: test
`./setup.sh test` builds a tiny film of 3 worlds, makes pictures and half a second of finished video, and says how long a real film will take on this computer. Show the person `~/.minecraft-lyric-video/test/test.jpg`. Want `TEST PASSED`.

## Step 6: the first video
Say that everything is ready and ask for two things only:
1. **the song file** (mp3, wav, m4a or a video with the song),
2. **the lyrics**: the lines they want to see.

Then go on with "Making one, step by step" in `SKILL.md`.

## What the computer needs
- Memory: 16 GB is good (three Blenders work at once), 8 GB works with one. Set `JOBS=1`, `2` or `3` in `~/.minecraft-lyric-video/settings` to change it.
- Space: 1 GB for the programs, 1.6-3.1 GB for the model, about 5 GB free while a film is made.
- A graphics card Blender can draw with. A server without one cannot render.
- Built and tested on a Mac (Apple M4, 16 GB). Linux and Windows are written in but not tested. On Windows the scripts need Git Bash, which comes with Git for Windows.

## When something does not work

| You see | Do |
|---|---|
| `command not found: brew` | install Homebrew from https://brew.sh, open a new terminal |
| `TEST FAILED: the build made no film` | read `~/.minecraft-lyric-video/test/.b.txt`; mostly an old Blender: get 5.3 or newer |
| `TEST FAILED: no pictures` | the graphics card is not used: update its driver; on Linux start it from the desktop, not over ssh |
| pictures take more than 5 s each | close browsers and video apps, plug the laptop in, set `JOBS=1` |
| whisper prints nothing | `./setup.sh check` again: program and model are two separate things |
| wrong words or times | give the language to `new.sh` (en, hi, pa, es ...) and use `./slow.sh` with the known words |
