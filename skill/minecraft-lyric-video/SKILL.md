---
name: minecraft-lyric-video
description: Make a finished Minecraft-style lyric video (vertical song edit) in Blender from a song file and its lyrics, in one unbroken camera take, with the words built into the block world as real 3D objects. Use when the person sends a song (mp3, mp4, wav) or lyrics and wants a lyric video, song edit or Minecraft video, says "make one for this song", wants to change, redo or speed up one made earlier, or wants this skill set up on their computer (Blender, ffmpeg, whisper). Holds a tested kit - a boy and a girl with over 100 outfits, over 100 block worlds, moving props, effects, a fast camera, word placing, picture checks, render and save - so only one song file is written per song.
---

# Minecraft lyric video

A song goes in, a finished vertical video comes out: a block world, one couple, one small story, the lyrics standing in the world, one camera that never cuts. `kit/` does the building, checking, rendering and saving. For each song you write a plan, new sets and one file, `song.py`.

## First time on this computer
Run `kit/setup.sh check` (it changes nothing). When it does not say READY, follow `setup.md`: it takes the person through Blender and the other programs, one step at a time. When it says READY and there was never a test, run `kit/setup.sh test`. Skip all this when `~/.minecraft-lyric-video/test/test.mp4` exists.

## What to ask the person for
**Only two things: the song file and the lyrics** (the lines they want in the video). Nothing else. Then start.
- Lyrics missing: listen to the file yourself (step 2), write down the strongest part, and list the words you were not sure of.
- Song only named, no file: ask for the file. Never download songs.
- Everything else has a default. Pick it and say it in one line: the length of the lines they gave (30-45 s when they gave the whole song: the chorus), 1080x1920, 60 pictures a second, your own story and worlds, no name in the picture.
- If they want their name in the background, put it into `name.txt` in the work folder. Without it, small signs show a heart.

## Other files, read when needed

| File | Read it |
|---|---|
| `learned.md` | **first, before every plan**: how this kind of video works: camera, world changes, people, words, worlds, light, and a checklist to tick for each song |
| `worlds.md` | before building sets: how a world is made, from one block to a finished place |
| `words.md` | before placing words: from the sound to a word that stands in the world at the right second |
| `camera.md` | before writing the camera and the set changes |
| `kit/api.md` | **while writing sets and `song.py`**: every helper, world, thing, block and outfit with its inputs, written by the code itself. Read the core part (first 110 lines), search the rest with `grep -o "name([^·]*" kit/api.md` |
| `catalogue.md` | before building sets: every world, prop, effect and outfit that exists, and in which file |
| `lessons.md` | when something looks wrong: faults and fixes from 30 films, newest first. Search it with `grep -n` |
| `reference/channel.md`, `reference/comparison.md` | before planning the story: what the channel that inspired this does, measured |
| `reference/pictures/` | to see what good looks like: sheets of finished films made with this kit |
| `kit/example-plan-26.md`, `kit/song-example-26.txt` | the newest full example (9 worlds in 20.6 s, a red scarf that runs through every world). Copy its layout, never its sets. A palace that is a painting, a page that turns, a magnifying glass that becomes the sun: example 25. A prison that flies apart and a town upside down under a lake: 24. A light-out change and a world that turns over: 23. Many short worlds with fast changes: 22. Few long scenes with mirrors: 21. One man alone: 20 |

## What makes a good one
The rules this kit was built on. The person's own wishes win over this list.

**World**
- Minecraft worlds only: Overworld biomes, Nether, End, void, caves, villages. Plain 16x16 blocks, finished like a modded game on the highest settings: mirror water, polished floors, relief on blocks, bushy leaves, long sun shadows, glow, haze, soft sky. No HD textures, nothing realistic.
- New worlds for each song, invented from its lines: carved buildings, patterned floors, rich colours, near, middle and far layers, falling flowers, glow, lights, a little beyond imagination. Plain sets look generic.
- Mix the block world with highly animated things: neon, gears, koi of light, light trails, rain rings.

**Words**
- Real 3D things in the world, at least half of them lying on, hanging from or belonging to something. Never flat text on the screen.
- Only words from the lines the person gave, in their spelling. Never made-up words.
- Each word appears when it is sung, the first within about 1 second.
- With a translation: each translated word appears when the sung word with that meaning is sung.

**Story and people**
- One small story. Each scene acts out what its line means. A new world about every 2 s, longer only for the one held close shot.
- People large at least 25% of the time, and one still, close hold of 3-5 s on the most emotional line.
- Clothes suit each scene and change inside a set change, not while people act.
- The girl's face is pretty in close shots (`sparkle`). No giant faces, no realistic faces.

**Camera and changes**
- One camera, no visible cut. The world changes around the couple while the camera keeps moving.
- Fast and slow, following the music: bursts on the hits, slow glides while a word is read. Before writing the camera, mark the loud and quiet parts of the clip and make the speed difference easy to see.
- A different way of changing the set each time, never the same trick twice in a row.

**File**
- Saved in `~/Downloads/Minecraft Edits/<Song>/` (or `DEST` in `~/.minecraft-lyric-video/settings`) as a new version each time. Never overwrite one.

How to work: start right away, pick sensible defaults and say which, keep replies short and in plain words, tell the person now and then how far it is.

## Making one, step by step
All `./` scripts run inside the song's own work folder. Python scripts run through `./py` (it finds the right Python). Add `</dev/null` to script calls, and never write a bare `cat`: it waits for typing and hangs.

1. **Start** (under 1 min, run it in the background and read `learned.md` and `kit/api.md` meanwhile): `~/.claude/skills/minecraft-lyric-video/kit/new.sh <work folder> "<song file>" en` (language: en, hi, pa, es, tr... or auto). It copies the kit, finds the beat and the rough word times of the whole song, and puts the clean starter in `song.py`. Write the person's lines into `lyrics.txt`, one per row, in their spelling.
2. **Word times.** Find the lines in `audio/words.json`. `./py part.py START END KEY=regex ...` cuts `audio/clip.wav` and prints word times, drum hits, voice starts and bars in video seconds. `./wins.sh 57-60 60-63` listens again in short windows (song seconds). For fast or unclear singing: `./slow.sh start end 0.7 "known words" pa`, and `./py voc.py from to picture.png` for a picture of the voice. When two passes disagree, take the time next to a voice start. The beat finder sometimes has the wrong tempo: check that drum hits land on the bars. More: `words.md`.
3. **Plan**: `plan.md`, in the shape of `example-plan-26.md`. First the story in one line, then a table: time, world, what happens, clothes, words and what they sit on, camera, way to the next set. Changes go on drum hits, about 2 s apart, with one longer scene for the held close shot.
4. **Sets.** New worlds in a new `worldsNN.py` (next number: 35; `late_worlds()` loads it by itself), new blocks in `tex.py` just above its `N=16; RW=` line (then `./py tex.py`), new outfits in `ward.py` (`cast.py` renders a line-up). Reuse parts from `api.md`, never a whole finished set. How: `worlds.md`.
5. **`song.py`.** It arrives as a tiny film of 3 worlds that already builds. Keep its seven parts and replace what is in them: length and changes, sets, sky, people, moving things, camera, words. A new general helper goes into `helpers.py`, not into the song.
6. **Build**: `./b.sh` (about 10 s). Want `CAMERA HITS 0`. Fix each `NAME` (the song overwrote a name of the kit), each `FACE` (word on a face) and each `!` (word leaves the picture; in the last column only it is normal, the camera is leaving).
7. **Start the render early**: as soon as `./big.sh big.jpg 5 t1 t2 ...` looks right, run `./make.sh render </dev/null > .r.txt 2>&1` in the background and leave it on to the end. It works from a copy, waits while a check runs, takes over each newer build by itself, makes again only the pictures a fix really changed, and does the set changes first. `./make.sh frames` shows progress and minutes left, `./make.sh render 12.5 14` makes one part again. It needs about 2 GB of free disk space per 1,000 pictures.
8. **Look at every set change, picture by picture**: `./steps.sh` (no names = every change of the film: k01.jpg, k02.jpg ...). This finds what the numbers miss: the camera inside a person, a frame with nothing in it, a word that vanishes in one picture. Then `./check.sh film words size`, and `./big.sh` for key moments. They take finished pictures from the render, so they get faster as it runs. Run them one after the other. Read every word early, in the middle and late. Fix every line that says FIX, or know why not. **Collect all faults first, then fix them in one build**: a change of the light, the sky or something that is on all the time makes every picture new.
9. **Save**: `./done.sh "Song Name"` when `./make.sh frames` says all done. It adds glow and the song, picks the next version number, and runs every check of the finished film at the same time: picture count, black and frozen pictures, sound timing, `all13.jpg` (every 13th picture), `fast.jpg` (every picture around each set change), single pictures where something brushed the lens, flicker. Look at both sheets. For stronger glow, copy `post-glow.txt` over `post.txt` first. After a fix: build, let the render finish, `./done.sh` again (a new version).
10. **Tell the person**: where the file is, what you picked, what could not be checked (hearing the song, watching it play), and once per famous song that YouTube may claim or block it. Then offer to delete the pictures in `full/`, and wait for a yes.
11. **Keep what you learned**, see the last section.

They may like to watch: `./make.sh live` opens a Blender window that reloads after each build, `./make.sh live show` during the render. Close it when the render ends.

## Numbers that matter
- People are 1.82 m, blocks 1 m. A person faces -y at yaw 0, +y at 180. Their `R` arm is on +x at yaw 0. Raising an arm forward is negative x.
- Two people facing each other with both faces showing: about 138 for the one at -x, about 220 for the one at +x.
- Half the picture's width at distance d is `d*18/lens*0.5625`. A letter is 5 blocks wide plus a gap of 1, and 7 high.
- Word turn: camera looks +y `(0,0,0)`, -y `(0,0,180)`, -x `(0,0,90)`, +x `(0,0,-90)`. On the floor `(-90,0,0)` or `(-90,0,180)`.
- `FPS` is 30 in the scripts and pictures are at half steps, so one picture is `.5/FPS`.
- Slow dance: at `DANCE` start the boy's yaw is 450 and the girl's 990, and they stand at x -.62 and .62.
- The block sheet holds 2048 blocks, 1019 used. When it is full, make `RW` in `tex.py` bigger; `eng.py` reads the height by itself. `tex.py` also writes `atlas_n.png` (relief and wetness of every block).

## Faults that come back most
- **Words that vanish in one picture**: use `out=99` in `WS_`, `FX`, `LINE` and `LX`, which means gone exactly at the given time in a quick shrink. Two words of one line: one `LINE(...)`, not two calls.
- **Global names**: never overwrite a name of the kit in a song (`R_`, `T`, `P`, `C`, `s`, `V3`, `SPIN`). One loop that set `R_` broke the whole camera. `./b.sh` prints `NAME ...` when it happens: always fix it.
- **Hard changes**: things must end at `T - .5/FPS`, a pose must start `.002` s before, and both sides must fill the picture with the same colour. Keep `hold_cuts` right after `sky()`.
- **Camera through a person**: `CAMERA HITS 0` does not notice it. Step 8 does.
- **Unreadable words**: pink or ruby on pink, gold on gold, white on foam. Give them a dark back or another colour, and check each at the size of a phone.
- **Glare or burnt-out cloth**: a lamp too close, or the sun's mirror spot (`specular_factor` 0 for that shot).
- **Big squares at the lens**: petals and bursts must reach less than half the camera's distance.
- **Very slow pictures**: a see-through material that casts shadows. Time one picture of each world before the render.
- **Loops in zsh** do not split variables: put loops in bash scripts.

## After each song
1. `./keep.sh NN` (next number: 27) puts everything that changed back into `kit/`, keeps `song.py` and `plan.md` as example NN and writes `api.md` new. Want `KEPT` and no `BROKEN`.
2. Put what went wrong and how it was fixed at the top of `lessons.md`, and the new worlds, things and outfits in `catalogue.md`.
3. Update the example number, the next `worldsNN` and `keep.sh` numbers and the block count in this file. Change old lines instead of adding new ones that disagree with them.
