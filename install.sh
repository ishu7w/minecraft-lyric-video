#!/bin/bash
# install.sh : copies the skill to Claude Code's skills folder and shows what is still missing on this computer. Downloads nothing. An older copy is kept.
set -e; here="$(cd "$(dirname "$0")" && pwd)"; base="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"; n=minecraft-lyric-video; to="$base/skills/$n"
[ -f "$here/skill/$n/SKILL.md" ] || { echo "skill/$n is missing next to install.sh"; exit 1; }
mkdir -p "$base/skills"
if [ -e "$to" ]; then old="$base/skills-old/$n-$(date +%Y%m%d-%H%M%S)"; mkdir -p "$base/skills-old"; mv "$to" "$old"; echo "The older copy is kept in $old"; fi
cp -R "$here/skill/$n" "$to"; chmod +x "$to"/kit/*.sh "$to/kit/py"; echo "INSTALLED $to"; echo
"$to/kit/setup.sh" check || true
echo; echo "What to do now: $to/setup.md"
