# What the @beepbop3d channel does, and the rules taken from it

The channel that inspired this kit: https://www.youtube.com/@beepbop3d/shorts . Notes in our own words, nothing of the channel is copied here. Read this before planning a story.

## Characters first
From 16 of the videos, seen as pictures every 0.5 s, without sound. Full list: `comparison.md`.

**What the numbers say (16 videos, against early films of this kit)**
| | Channel, average | "A chill edit", its best known one | Five early films of this kit |
|---|---|---|---|
| Person large (45% of picture width or taller) | 15% of the time, 15 of 16 have some | 20% | 63 / 55 / 11 / 4 / 1% |
| Longest close hold (60% or taller) | 1.0 s | 3.5 s, the longest of all 16 | 2.0 / 2.4 / 1.3 / 0 / 0.1 s |
| Nobody in the picture | 43% | 55% | 0-10% |
| Scene length | 2.4 s | 2.5 s | 2.5-5 s |
| Words on or in something, not in the air | about 3 of 4 scenes | nearly all | few in the last three films |
| Real Minecraft blocks | about 7 of 10 scenes | all | few in the last three films |

So the channel is NOT close all the time. It shows people big at the moment that matters and leaves them out of travel shots. Early films of this kit showed them small in every shot, which is the worst of both. Keep the fast camera and the big sets, and bring the camera back to the people. Size without a story is not enough.

**Rules**
1. **Story in one line first**: who wants what, what changes, how it ends. 15 of the 16 have one. Every scene moves it on.
2. **Size**: `./make.sh size` before every render. Fix every line that says FIX. Large at least 25%, one close hold of 3-5 s on the most emotional line, camera almost still, both people big.
3. **Two sizes only**: people big and acting, or a travel shot that is about the place and the word. Not a small couple standing in the middle of every shot.
4. **One prop, one action, one reaction**: `act_offer`, `handheld`, `flowerS`, `act_turn`, `act_walkoff`, `act_sad`, `act_sit`, `act_look`. They look at each other, seen from the side or behind too, not always at us.
5. **First word within 1 s** (theirs: usually within half a second; ours 1.4-2.6 s).
6. **Worlds: improvise.** Invent the place from the line of the song; never rebuild one of the channel's scenes. Start from real Minecraft blocks and a place players know, then change it into something new (a village street whose river is the night sky, a library with trees for shelves). The style of this kit: detailed carved buildings, near/middle/far layers, patterned floors, rich colour combinations, falling flowers, glow and lights, a little beyond imagination. One clear landmark per scene, so the detail supports it.
7. **Words belong to the thing**: on a sail, sign, carpet, road, book, wall, water, sun, moon, or made of it. At least half of them. One key word bigger or in another colour. Styles: `style='serif'|'italic'|'slab'|'heavy'`, no dark box. `word(..., (x,y,.1), (-90,0,180))` lies on the floor.
8. **Scene change through the story**: her ear on his heart, then into the heart; the lamp goes out and she is gone; his frozen arm is the windmill blade of the first picture.
9. **People stay, the world changes** (Stereo Heart: nine changes about every 0.5 s while they keep walking; Fairy, Circles, Better days too). Good on a fast line.
10. **Pull back to a surprise**: the place turns out to be inside something else (town in a portal in an eye, market on a postcard, ship in a bottle).
11. **Light tells the story**: sunset to night, summer to winter in one shot. Neighbouring scenes go dark and bright, cold and warm.
12. **End**: loop or a clear end of the story. A true loop is in 4 of 16, so it is a choice, not a must.
13. **Clothes suit each scene** : rain coat in rain, winter wear in snow, festive wear at a festival. Same faces, hair and body colours in every scene, so they are still known at once. Change clothes inside a scene change, not in the middle of acting.

**Not different, so leave alone**: colour strength, contrast and how busy the picture is measure the same as his. Keep falling flowers, glow and detailed sets.
**Can't copy**: his behind-the-scenes shows worlds exported from the real game (jmc2obj, MCprep). This kit needs no Minecraft: blocks and buildings are made in code.
Working example: `song-example-story.txt` (6 s test).
