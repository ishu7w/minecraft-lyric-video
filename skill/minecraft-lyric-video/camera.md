# Camera and set changes

Read this before writing the `fly()` line or choosing how a set changes. Song-by-song additions are in `lessons.md`.

## Camera and set changes (measured from 5 of the channel's videos, 2026-12-26)
How much the picture moves in a second, normal / in the fast tenth:
| | Channel | First films of this kit | New test clip |
|---|---|---|---|
| Movement, % of width | 22-116 / 63-208 | 10-16 / 43-61 | 33 / 162 |
| Zoom, % | 8-127 / 104-369 | 4-5 / 23-27 | 21 / 230 |
| Lean, degrees | 3-31 / 20-95 | 1-6 / 8-32 | 8 / 33 |

What the channel does: goes from almost touching something to far away and back, again and again; 0.3-1 s bursts on the hits, then a slow glide while the word is read; leans the picture 5-15 degrees; looks straight down; stays still only for the saddest line. A camera that stays 5 m from the couple, always level, gives a flat look.

`fly([(time, place, looks at, lens, lean, kind), ...], shakes=...)` in `song.py`, after `animate()`. Kinds: `glide` even; `hit` bursts off and settles (after a change); `rush` slow start, fast end (into a change); `whip` fast in the middle; `cut` hidden jump, only while one thing fills the picture. Places are measured from the couple; `At((x,y,z))` is a fixed spot. Full working example: `song-example-camera.txt`.
- A world lasts 4-6 s: burst in, glide 1-2 s on the word, whip to a new angle or height for the next word, rush out. At least one very close and one very wide view per world, one straight-down view per film.
- Put each word where the glide is, never where the whip is.

**Ways to change the set** (`start(..., styles=[(how the old set leaves, how the new one arrives), ...])`):
| Trick | How |
|---|---|
| Into an object, out of the same object elsewhere | `solidheart` in both worlds, `heartfront(loc,size,turn)` for the spot, `rush` to `off(p,d,.6)`, `cut`, `hit` out. Style `('cut','cut')` |
| Into her eye, out of her eye in the next world and clothes | `p,d=eye(girl,t)`, `rush` to `off(p,d,.055)`, `cut` at t, `hit` out |
| Through a letter | `letter(word_object, 1)` gives the middle of the O; `glide` through it |
| Out of a window, portal, picture or screen | `gate(world, blocks, hole, loc, ...)`; start inside the hole and `hit` back. Use block names that exist in `tex.py` |
| Set slides in from both sides, falls from the sky, rises | styles `slide`, `drop`, `rise`. The ground changes in place. Keep walls out of the camera's way |
| Light jumps on each beat | `sky(rows, moods=[(time, row, seconds)])` |
| Into the moon, out of a clock face; into a record, out of a tyre | any two things of the same colour: `rush` to about .6 m (.12 m for small things), `cut`, `hit` out |
| World swaps outside a tunnel | `tunnel` and the car belong to no world; swap with `('cut','cut')` while only the wall is in view, same clothes before and after |
| Straight down: the square turns into a record | whip to a view from above, style `('grow','drop')` |
| Blocks grow outwards | style `grow` (the old one) |
- Add `PASS+=[(t0,t1)]` for the seconds when the camera goes through things, or the check complains.
- After flying through a letter, go straight on for 1.5 m before turning, or the camera clips its side wall. A whip back past a word must go under it.
- Clean path = `CAMERA HITS 0`. The path can no longer swing below a key.
- In a `cut`, both sides must fill the whole picture with the same colour: look at every frame from 0.3 s before to 0.3 s after.
