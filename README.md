# Minecraft lyric video

Give Claude Code a song and its lyrics. Get back a finished vertical lyric video in a Minecraft-style world: one camera that never cuts, a boy and a girl acting out the song, and the words standing in the world as real 3D things.

![A demo made with this kit](images/demo.gif)

Everything is made in code with free programs. No Minecraft, no paid tools, no Blender knowledge needed.

## Start: copy this into Claude Code

```text
Install and set up https://github.com/ishu7w/minecraft-lyric-video and guide me step by step.
```

Claude then
1. installs the skill,
2. checks your computer and guides you through Blender and the other free programs, one step at a time,
3. runs a short test,
4. asks you for two things: **the song file and the lyrics**,
5. makes the video.

After that, in any chat: *"Make a Minecraft video for this song"* with the song file and the lines you want.

<details><summary>Install by hand instead</summary>

```bash
git clone https://github.com/ishu7w/minecraft-lyric-video.git
```
```bash
bash minecraft-lyric-video/install.sh
```
The last lines tell you what is still missing. Then start Claude Code and say "make a Minecraft lyric video".
</details>

## What you get
- 1080x1920, 60 pictures a second, with your song, ready for Shorts, Reels and TikTok
- 9 to 12 different worlds in 20 to 30 seconds, each showing what its line says
- words that appear when they are sung: on a gate, on steps, on a sail, on a mirror sea
- clothes that change with the scene, mirror water, glow, falling petals
- your name on a sign in the background, if you ask for it

![Worlds made with this kit](images/worlds.jpg)

![Words are part of the world](images/words.jpg)

## What your computer needs

| | |
|---|---|
| Programs (all free) | Blender 5.3 or newer, ffmpeg, Python 3.9 or newer, whisper.cpp with a listening model (1.6 or 3.1 GB) |
| Memory | 16 GB is good, 8 GB is slower |
| Free space | about 10 GB for everything |
| System | Built and tested on a Mac (Apple M4, 16 GB). Linux and Windows are prepared but **not tested** |
| Time | on that Mac 15 to 40 minutes of rendering for 20 to 25 seconds of film, plus the time Claude needs to plan, build and check |

## How it works

| Read | About |
|---|---|
| [How a world is formed](skill/minecraft-lyric-video/worlds.md) | from one 16x16 block to a finished place, light, mirrors, changes between worlds |
| [How the words work](skill/minecraft-lyric-video/words.md) | from the sound to a word that stands in the world at the right second |
| [Camera and changes](skill/minecraft-lyric-video/camera.md) | one take, fast and slow, ways to hide a change |
| [What was learned](skill/minecraft-lyric-video/learned.md) | why this kind of video works, with a checklist |
| [Lessons from 30 films](skill/minecraft-lyric-video/lessons.md) | every fault that came up and how it was fixed |
| [Catalogue](skill/minecraft-lyric-video/catalogue.md) | all worlds, things, effects and clothes |
| [Every function](skill/minecraft-lyric-video/kit/api.md) | the cheat sheet, written by the code itself |
| [References](skill/minecraft-lyric-video/reference/) | the channel that inspired this, measured, and example pictures |
| [Setup guide](skill/minecraft-lyric-video/setup.md) | all steps, and what to do when something does not work |
| [The skill](skill/minecraft-lyric-video/SKILL.md) | the steps Claude follows for each song |

The kit has 1,019 blocks, over 100 worlds, over 100 outfits, and 26 worked example films, most with their plan.

## Songs and credit
- No songs and no lyrics are in here. The examples have filler words. Use songs you may use: YouTube and others can claim or block a video with a famous song.
- The style was learned by watching [@beepbop3d](https://www.youtube.com/@beepbop3d/shorts). Only notes in our own words are here, none of the channel's pictures, scenes or characters. Go and watch the originals.
- Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft. All block pictures are drawn by the code in this repository.
- Licence: MIT, see [LICENSE](LICENSE).
