# For Claude Code: installing this and guiding the person

Somebody gave you the link to this repository and wants it installed and set up. Do it in this order. Keep your messages short and in plain words; the person may never have used Blender or a terminal.

1. **Get it.** If you are not already in a copy: `git clone --depth 1 https://github.com/ishu7w/minecraft-lyric-video.git` into a temporary or project folder.
2. **Install the skill:** `bash install.sh`. It copies `skill/minecraft-lyric-video` to `~/.claude/skills/` (an older copy is kept in `~/.claude/skills-old/`) and then shows what is still missing on this computer. It downloads nothing.
3. **Guide them through what is missing**, one step at a time, after `~/.claude/skills/minecraft-lyric-video/setup.md`: Blender first, then ffmpeg, Python parts, whisper and its model. Say what each thing is for, ask before each download or install (name and size), run the commands yourself where you can, check again after each step with `~/.claude/skills/minecraft-lyric-video/kit/setup.sh check`. Never ask for a password: commands that need one are for the person to run.
4. **Test:** `~/.claude/skills/minecraft-lyric-video/kit/setup.sh test`. Show them the picture it makes and tell them how long a film will take on their computer.
5. **Ask for two things only: the song file and the lyrics** (the lines they want in the video). No other questions: everything else has a default.
6. **Make the video** after `~/.claude/skills/minecraft-lyric-video/SKILL.md`. In this session read that file directly; from the next session on, the skill starts by itself.

If the person only wants to look around: `README.md` lists what to read.

When you change this repository: the skill lives in `skill/minecraft-lyric-video`. Keep songs, lyrics, names and own paths out of it.
