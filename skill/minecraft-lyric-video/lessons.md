# Lessons, song by song

Faults and fixes from 30 finished films, newest first: when two notes disagree, the one nearer the top wins. Search this file (`grep -n word lessons.md`) when something looks wrong; most faults have happened before. Words in capitals inside the examples are filler where a lyric stood.

- From Ik Tera 
- From For A Reason 
- From Bulleya 
- From Headliner 
- From Perfume 
- From Nazar Na Lag Jaaye 
- From the MS Dhoni tribute 
- From Something About You 
- From We Don't Talk Anymore 
- From "M" by Anıl Emre Daldal 
- From Ambarsariya 
- From High On You 
- From Reflections 
- From Ranjha 
- From Rakhlo Tum Chupaake 
- From American Wedding 
- From I Think They Call This Love 
- From Noormahal 
- From Line Without a Hook 
- From O Meri Laila 
- From Farak Taare (story film, people large in over 80% of it)
- Added after "Rabba"
- Added after "Chaar Kadam"
- Then the general notes: The look that worked, Learned the hard way, Render speed (tested 2026-12-24, don't repeat these)

## From Ik Tera 

Example: `kit/song-example-26.txt` + `kit/example-plan-26.md`, sets in `worlds34.py`. 20.6 s, 9 worlds, four lines sung twice, a red dupatta that runs through every world.

- **New plants (`plant(...)` in `tex.py`) have black squares behind them** until their names are in `PLANT` (cross shape) AND in `SEE` (see-through) in `eng.py`. Both lists, every time.
- **A held close shot fits best over a set change**: camera at 2.6-3.2 m through the whole of two scenes, the world and the clothes change round the couple. That gave 3 s of large faces in a film with a change every 2 s.
- **Words above and below in one close shot**: place the upper words lower than looks right (v .62 and .36), because they climb when the camera tilts down to the floor words.
- **A thing in a hand crosses the floor words** (sword over LANAB). Plant it upright in the ground after the strike: total arm angle about -78 makes it stand straight.
- **White or gold words in front of a pale moon cannot be read.** A deep orange moon (`#d9541c`) works with white words.
- **Blocks that glow at 1.0 or more turn into flat pale boards at night** (`mushc`, `mushp`). For big shapes use .2-.35. Minecraft's own red mushroom is `rshrc` + `rshrs`.
- **A veil hides more pictures than it needs to**: .03-.07 s in and .07-.12 s out is enough when the camera is fast. The first try gave 14 white pictures.
- **One word at a time when the same word comes three times quickly**: let each one go .02 s before the next, in the same place.
- `mixp` in `helpers.py` now also mixes single numbers (`hipz`, `turn`). `starrush` must come after `fly(...)`. `spots()` needs six values for each light.
- `check.sh` stopped on an `INFO_` line that holds brackets; it now skips what is not a number. When a check prints `0 new`, it did not look at anything.
- One plain picture right at a match cut (camera inside the thing it flies into) can be repaired without a render: blend the pictures before and after it, the first one enlarged about 10%, into `full/NNNN.png`, then `./done.sh` again.
- The Blender window plays the film after each build and slows the render: a file `.quiet` in the work folder stops that, the window still reloads.

## From For A Reason 

Example: `kit/song-example-25.txt` + `kit/example-plan-25.md`, sets in `worlds33.py`. 21.3 s, 12 worlds, twelve different changes, a girl singing to a boy. One golden music note leads through every world. The film starts and ends on her face on the swing, so it loops.

- **Never call a song variable `SPIN`**: `fly.py` turns the whole camera with a global of that name. Every scene was filmed from the wrong side and the build report showed nothing. (Same family as `R_`, `T`, `P`, `C`, `s`, `V3`.)
- **Things on the lens (`lensob`, `campose`, `lensring`) come after `fly(...)`**, or the camera does not exist yet.
- **A sky that must change at once**: worlds that enter with `grow` or `flip` fade their sky over 1 s. `SKB={world number: seconds}` in `song.py` sets it (night after a white page needs about .3).
- **Words standing on the floor: `FL(words, gone, t, v, share)`** works out the distance so they never sink in. Before it, low words were half under the ground.
- **A hard change with no veil (one thing fills the lens on both sides)** needs three things held for the last half picture: camera, the thing on the lens, and the people. Last line of `song.py`: `hold_cuts([...boy, girl, gls, cam...],[T5,T9])`. Without it the camera flew through his arm in one picture. Find it with `./steps.sh`, then with a ray from the camera at each tenth of a frame (`scene.ray_cast`).
- **An object that becomes another across a change** (magnifying glass, sun): give both the same round disc and colour, let it fill the picture at the change, then shrink it on the lens to the exact place and size of the sun and swap. Letters written on the glass hang on a child empty that undoes the glass's growth, so they stay readable.
- **Sun behind somebody's head**: check with a ray from the camera to the sun at four moments. At 190 m it needs z 80 or more to stand above trees and houses.
- **A palace that is a picture in a museum**: palace and museum are one place, the camera only drives back through a gold frame. The cheapest beautiful change of the film, no trick needed.
- **A giant pen (or any long thing) must lean sideways out of the picture**, not up and back: it covered both faces for half a second.
- **Lamps on the floor near the camera's path** survive a `flip` for half a second and stand beside the lens in the next world. Leave out the first pair.
- **Whisper stuck in Punjabi** (one word repeated for a minute): use `-l hi`, or `scan.sh` with short windows, and take the times where two passes agree.
- **`INFO_` lines may hold only numbers**: `check.sh` reads them. Words in them stopped it (now it skips the `floor` ones).

## From Bulleya 

Example: `kit/song-example-24.txt` + `kit/example-plan-24.md`, sets in `worlds32.py`. 25.3 s, 12 worlds, eleven different changes. One small gold bird leads through every world; the film comes out of a gold window and ends in a gold doorway of the same colour, so it loops.

- **New way of leaving: `boom`** (in `eng.py`, `STYLES` and `LW`): every block of the old set flies outward from its middle, turning. The next set enters as `cut`, already standing behind it. Give the piece under the couple's feet the same blocks in both sets, so it stays.
- **A second town upside down under water**: build the set once, in a World of its own (`WT`), move its objects into a collection, and show the collection with two instances: one turned 180 degrees round the y line through the couple, one upright. The camera sinks through a thin film of water while it rolls 180 degrees, then the picture jumps to the upright copy and nothing seems to move. The people under water are a third instance, mirrored in z, wearing the next clothes. Words that must be read across the jump are made twice with `turned()`. The person on the left before the jump stands at +x after it, with `swap()` of his pose.
- **A word that stays through a hard change**: the first copy with `out=98` (no shrink) and `gone` at `T-HF`, the second with `ent='none', gap=0` from `T+.06`, at the same place in the picture.
- **A word lying on the floor while the camera turns above it**: hang it on an empty that turns with `flatang(t)`; the floor pattern turns below, the word stays upright.
- **Words that lie at v below -.6 sink into the floor** when the camera is low. The height is `cam z + d*tan(pitch + atan(v*.973))`: bring d down to 1.5-1.9 until it is above .25.
- **Dark on pale**: in a world without colour, navy letters with a white back read far better than white ones.
- **A veil from day to night**: gold gave mud; deep blue (`#1a3f8a`, .62, .12 before, .07 after, .88) looks like nightfall.
- **Anything keyed on the lens (a kite that covers it) must go through `hold_cuts`** too, or it is missing in the one picture before the change.
- **Raised arms hide faces**: arms forward and up (first value -120 to -150) cover the face from a low camera. Use the sideways value (100 to 130) with bent elbows.
- **Low camera**: at 1.5 m it showed two bodies without heads. 2.3 m back, .15 m high, looking at chest height shows both people, faces, stamping feet and their mirror picture.
- **Camera round two runners**: go round on the side of the smaller person, let the taller one run half a metre ahead, turn both 20-50 degrees towards the lens while it passes.
- **Things on a ring** (lamps, light rings): turn the ring by half a step so that none stands exactly under the camera's path, and keep light rings smaller than half the camera's distance.
- **`.quiet`** in the work folder: the open Blender window loads each new build but does not play it. Create it before stills and render (the playing window made checks twice as slow), delete it afterwards.
- **Only seen in the finished film**: a tree near the camera hid the last letter of a word (bring the word nearer than the trees, d 3.0 instead of 4.6), and the guide bird crossed his face for a second (let it circle behind the heads, and leave its lamp in front of the faces). Look at every word and every face once in `all13.jpg`, then redo only those seconds with `./make.sh render a b`.

## From Headliner 

Example: `kit/song-example-23.txt` + `kit/example-plan-23.md`, sets in `worlds31.py`. 23.6 s, 10 worlds, nine different changes. One gold lantern is in every world; the film starts coming out of it and ends going into it.

- **No picture may show old and new at once.** Things that start or end at a hidden change were keyed a little before or after it, so one picture held a sheep of the old world or the clothes of the new one. `snapcuts(CH[1:])` at the end of `song.py` moves every on/off key within .62 of a change exactly onto it; `hold_cuts` keeps positions still in the last picture. Keep both, then look at each change with `steps.sh`.
- **Mirrors, wet floors and trusses run on after a change.** They have their own on/off times: wrap them in `rework(o, w.tin, w.tout+.03)`.
- **A light that goes out (bright day to black)** needs four things dark in the same 4 pictures: the sky (`moods` row with no sun and near-black colours), the sun block, the lamps of the set (keyed energy) and the glow. Leave one small light on: her lantern carries the eye into the next world. A short weak black veil (.05-.06 s, strength .7-.8) takes the edge off.
- **A veil that looks muddy or grey**: a pale colour washes out, more strength does not help. Use the strong colour: `veil(T9,'#ff5f93',2.4,.08,.17,.86)` gave a clean pink, `#ffb8cc` stayed grey at 1.1, 1.8 and 2.6.
- **The sun can turn into the moon**: one empty turns 180 degrees, gold side and white side, worlds sink and rise meanwhile. The cart of the old world bursts into its own blocks at the change, or it is just gone.
- **Things behind a head**: a tree right behind his hair looked like a green hat. Look at what stands behind each head in every still.
- **"Couple faces the camera 100 % of the time" from `sizes.py`**: give each scene one or two turns towards each other or to the word (yaw +50 to +90 for .5 s, tied to the word). The hall got much better when both looked round at PAST.
- **Coaster**: camera keys dense along the rails and always above them (`RIDE`, `ztr`), words fixed to the cart's empty, rails fall away after the change.
- **Straight-down camera** needs at least .4 m sideways between camera and target, or the picture spins.
- **Words from sheer colours**: pale violet on a pale sun could not be read; navy with a yellow back could. White on foam and pink on pink failed again. The last words (violet and white over a white dress) were only seen after the full render: check every word on the clothes behind it, not only on the sky.
- `movehalo` was visible from the start of its world (yellow haze over people). The version in `worlds31.py` clears the old on/off keys first.
- **Punjabi word times**: whisper in Hindi mode with the words in Devanagari as a hint, whole song in pieces of 60 s (`scan.sh`), never more than two whispers at the same time.

## From Perfume 

Example: `kit/song-example-22.txt` + `kit/example-plan-22.md`, sets in `worlds30.py`. 19.5 s, 12 worlds, eleven different changes, slow for two lines, fast from line three. Built for many changes, a fast and slow camera and more glow.

- **Short worlds need fast waves.** A world of 0.8-1.6 s was still building when the next one came. Before `start()`: `LW.update(drop=.03,swirl=.02,rise=.03)` and shorter `STYLES[...]` (.46-.55 s); after it `WD[i].q=.2` to `.35`. The set functions read `q`, so set it before they run.
- **The sky jumps in one picture when a `moods` entry starts at the same time as its world's own row.** The row then blends from itself to itself. Start the mood before the change and end it on the change: `(T5-.30, row, .30)`.
- **Words on the floor sink into it when placed with `LINE` at v -.6.** Use `ROW(..., (x, y, None))`: None puts the letters exactly on the ground.
- **A word on a gate you drive through is hidden by his head.** Fix it to the vehicle: a frame on an empty that moves with the cart, words with `stick(word, empty, t)`. For a far thing that must keep its size (the sun), do the same with an empty that follows the ride.
- **Bright red turns salmon.** Emission of .4 for blocks, 1.15 for the sun, colour near `#ff2a10`. `heartS(R,('hrt','hrt'))`: two different blocks give a chessboard.
- **Grey glow behind the words** = the sun's direction points into the picture. Put it behind the camera (negative y).
- **A lantern behind a U made it read as an O.** Look at each star word large, with what hangs behind it.
- `bub30` (worlds30) is the see-through soap bubble with a rim of blocks; the older `bubble` is solid and hides what is in it.
- The camera check now skips people who are parked under the ground.
- **Two faults were only fixed after the full render (v1 to v2), so look for them in step 7:** people close to the lens who appear in one picture (let them slide in from outside the picture: x offset 1.7 m, gone in .3 s), and a new word landing on top of an old one (give the old word an end time at the new word's hit, put the new one in its place).
- A `veil` between two bright things must have the colour the camera shows, not the block's colour: `#ff6a58` between the red sun and the red heart; `#ff2a10` made a two-picture red flash that `blink.py` found.
- `./make.sh render a b` on the newest build fits the old pictures exactly when only that part changed: compare the pictures at both ends with ffmpeg `psnr` (over 80 = the same).

## From Nazar Na Lag Jaaye 

Example: `kit/song-example-21.txt` + `kit/example-plan-21.md`, sets in `worlds29.py`. 21.4 s, 7 scenes. The black teeka he draws on her forehead stays in every world and is the black the film starts and ends in.

- **Mirrors: `probe` must sit .02 above the water.** At exactly the same height it shows nothing at all, and every film before this one had dead mirrors. Fixed inside `probe`. Water: `water(...,mir=.5)`. Floors of blocks: `wet(w,.004,x0,x1,y0,y1,.10,.80,tint)` plus `probe(w,.004,...)`. Keep the camera low (.4-1.2 m) so the mirror fills the lower third.
- **Only one mirror may cover a place at a time.** The lake's `probe` stayed on 1.2 s after the hard change, so in the Nether two mirrors fought over the floor and one of the three render processes drew no reflection: every 3rd picture different, a flicker no still shows. Fixed in `probe` (off at a `cut`). `./py flick.py` finds this in `full/`: a run that shows up for one process only is a fault, the same run in all three is just fast movement. **Since 31 Dec 2026 the kit does this by itself**: `one_mirror()` in `eng.py` (called by `finish_film`) switches the leaving mirror off the moment the new one at the same height comes on. Before that, five pictures of For A Reason v1 (5.0-5.3 s) had the wrong reflection, and no check saw it: `flick.py` looks for one render process that differs, but here every process picked by chance.
- **`flick.py` also reports real movement** (falling petals, a ring of light rushing past, a pen flying in): 8 false alarms in For A Reason. Look at each stretch it names before rendering anything again.
- **A dark `veil` at a change shows as a black gap.** Take the colour of what fills the lens at that moment (here the blue light of the falling drop) and let it rise for about .06 s.
- **Words over a mirror** need a gap of about .25 m to the water, or the letters grow together with their reflection and cannot be read. The place of a word is its middle, not its foot.
- **Two worlds at the same time, one above the other**: the desert floor breaks (`sandfall`) and they fall through the hole into the cave below, no cut at all. The falling blocks must be faster than the people, or they pile up in front of the lens. Best change so far.
- **Do not put a change of clothes in `hold_cuts`** when the person is moving: it freezes them for one picture. Only real cuts go in there.
- **Custom lamp keys need an off key** at the end of their world (`w.tout`), or the lamp burns in all later worlds (two round lights on the Nether floor). Round glare on a wet floor: `specular_factor=0`.
- **Sun and moon framed by a gate**: `framed(zf)` in the song file puts them on the line from the lens through the gate at every moment, so camera moves cannot lose them.
- **Hand to a face**: `reach.py` finds the arm angles in 1 s (stand .30 m from the middle each). Take the hand away soon after, the forearm hides the mouth. After the touch let them step apart by .1 m, or his head covers half of her face.
- **Wings**: turn them with `tw=42` for a flying pair seen from the front, or they are thin lines. For a hug use the two joints (bend 1 about 60, bend 2 about 80).
- **Dive to dive**: at the change both sides look straight down at the same flat ground, and the light of the next world comes .5 s before it (`moods`).
- Trees must keep out of the cone of the camera: two crowns beside the couple hid the whole portal.
- `shadow_resolution_scale=.7` stops "Shadow buffer full" in big worlds.

## From the MS Dhoni tribute 

- **Words are the song's lines, also in a themed edit.** Years, scores and made-up story words do not belong on screen. The theme goes in the scenes, clothes and at most one sign that belongs to the place (a scoreboard).
- **17 worlds in 30 s was too much, 13 was right.** No forced changes: walk into light, ball at the lens, train, rain, paper, a plain glide.
- **Keep the lines in `lyrics.txt`** and read them with `LY` and `Z(line,(word,second),...)`: no typing faults, and times can move without touching the words.
- **Short words need `b=50`, not `99`**: the quick exit starts about .25 s before the end, so a word sung .4 s before a hard change was gone before it could be read. With 50 it stays until the change hides it.
- **Words in a narrow tunnel**: put them on an empty that copies the whole camera (`LK`), close to the lens (1.6 m), or the walls, ceiling and head hide them.
- **An object at the lens across a hard change** needs keys on half steps and `hold_cuts` on its own action, or one picture shows both places.
- **`soft.sh` prints times with 4 decimals**: start a row a little after the picture (`+.00005`), or the picture on the change is taken just before it and looks broken.
- **A raised arm leans the other way**: with the arm up (x about -160), `armR` y must be positive to lean away from the face, `armL` y negative.
- **Look at each word cut out at full size before the render.** An elbow poking through one letter made an A look like an N; the small sheets did not show it. A word near a person goes closer to the lens than the arm (here .70 m).
- The bulb font has only some capitals: no space, no numbers. Use `ROW` with the block letters for signs.
- Never name a constant `RX` or `RY` (kit functions). Check a new texture name against `atlas.json` first.
- Trains stay behind the platform, never between it and the camera. Big yellow clouds hid the steps.
- `try.sh sheet t1 t2 ...` builds and renders stills only when the build worked.

## From Something About You 

- **A picture taken for a cover came out white**: the `veil` flash had already started. Take it before `tc - a` (here 25.11 for a change at 25.17).
- **A word turned by hand** (not through `W_`): letters stand in local X and Z, depth is Y. For a camera with axes x, y, z use `Matrix((x,-z,y)).transposed()`; on a flat thing with rotation M use `M @ Rotation(-90,'X')`. With (x,y,z) the word is seen from its edge.
- **A flat thing that faces a camera on +y** needs `Rz(180) @ Rx(90-lean)`; without the 180 you see its back.
- **Flying through a letter**: be on the line through its hole well before (key 2.3 m in front, then one `rush` to behind it). A key right at the letter drifts sideways and clips the stem. Middle of the first letter = word middle - (word width/2 - letter width/2) * block size.
- **Words in a scene where the couple rises**: `stick` them (`on=` in `LINE`) to an empty that follows `ZB(t)`, or they sink over the faces.
- **Behind a counter** the camera must be near (1.6-2.2 m) and above it (z about 1.95), or half the picture is counter.
- **Pouring**: the bottle covers the pourer's face unless the glass stands on the other side of the pair.
- **Words on a crowded wall** (bottles): white or neon with navy sides; gold and ice disappear.
- **Bright flat colours go pale** in the render: flames want strong red/orange at strength 1-2.6, not 2-5; pastel clouds want colours twice as strong as they should look.
- **One-picture flashes in the finished film**: the camera beside a sled brushed two poles and a tree, and a neon ring as wide as the camera's path crossed the lens. `CAMERA HITS 0` and the join sheets showed nothing. Keep everything on the camera's side at least 1.2 m outside its path, make rings wider than the camera's distance, and run `./py blink.py film.mp4` on every saved film: it lists such pictures in a few seconds. Then `./make.sh render from to` for that part and save again.
- `soft.sh sheet.jpg 14 "from step" ...` makes one row of small stills per slow change (about 20 s for five rows). Use it next to `check.sh joins`, which only shows hard changes.
- `who.py` tells which thing is at a spot of the picture: `-- seconds u v`.

## From We Don't Talk Anymore 
Example: `kit/song-example-18.txt` + `kit/example-plan-18.md`, sets in `worlds26.py` (after `worlds25`, before `acts`). 19.5 s, 6 worlds, loops through the photo on his phone.
- **"Realistic" was tried and dropped** (too slow, not a proper finish). What works: the block world, mixed with highly animated things (neon, koi of light, turning gears, light trails, rain rings, planes that carry words).
- `start(styles=[...])` holds one pair per CHANGE: (how the old world leaves, how the new one arrives). One pair in the wrong place leaves old set pieces standing for half a second.
- **Dive into a picture** (phone, photo, card): tilt it 14 degrees towards the camera, put the camera on its normal (`off(PHL,PHN,d)`), last key as 'line'. A picture that lies flat makes the camera roll 90 degrees at the end. Render the picture again (`shots.sh`) after every change to that world, then build again.
- **Sun into a round thing**: `glowmat` disc of the same colour on the new object, then change its colour and shrink it. A flat plate in front shows as a square.
- A train or car that arrives needs a front and a start outside the picture. A long train that is simply switched on pops in on one picture.
- Words that hang while the camera comes closer climb out at the top: place them at the time of the LAST third of their life, not the first.
- Three lines in turn (one above the other): the later line must be lower. `carried(..., lift)` lets planes lift a line to make room, so the order still reads right.
- Things that fly at random (butterflies) can end on a face in the first and last picture: try seeds with a small script that follows them past the faces.
- **Loop check**: put the last and first picture of the saved film side by side. Confetti still in the air jumps at the loop: `burst2(..., end, rnd)` in the example shrinks every piece away by `end`. First camera key at `PD*.99`, not less, or the picture jumps in size.
- Mouth of a second man: 2 pixels wide, soft colour. 4 dark pixels look like a moustache.
- A strong lamp near a shiny floor burns a white spot: `specular_factor` 0 and under 100 W.

## From "M" by Anıl Emre Daldal 
Example: `kit/song-example-17.txt` + `kit/example-plan-17.md`, sets in `worlds25.py` (after `worlds24`, before `acts`). 36 s, 11 worlds, loops through a mosaic lamp. Turkish song with English words on screen.
- **Translation on screen ("allign the translation words with the songs")**: time the Turkish words first, then put each English word at the moment the Turkish word with that meaning is sung, not in English order. Where the order differs, stack the words so the line still reads right (the end of the line is sung first, its beginning lands above it).
- Sets: `carsi` (bazaar street of mosaic lamps), `nazaragac` (wish tree of blue beads), `oda(w,clay)` (pottery room that flips into a tile room), `bogaz` (bed that is a boat, night Bosphorus), `laleler` (tulip field with a word grown in it), `cay` (rowing on a lemon slice in a tea glass), `kapadokya` (carpet that unrolls), `sarnic` (cistern), `balonlar` (sky of balloons), `bulutgece` (above the clouds), `semahane` (star floor, lamps). Things: `lampM lamps nazarS signS vaseS jarS spoonS heartS balonS yaliS camiS kizkulesi`. Outfits: `mcarsi mnazar mcomlek mcini mgece mlale mcay mkapa msarnic mdans`, girl's last one `mnur`.
- A person who builds herself (`born()` in the example): golden hands, arms, body, head, one after the other on the words.
- **Words with `out=99` in `WS_ FX LINE LX`**: gone exactly at the given time in a quick shrink (new exit `quick` in `eng.py`). Use this always; no more words that vanish in one picture.
- `LINE((('AS',t),('I',t)),...)` for two words next to each other; separate `WS_` calls came out in the wrong order.
- Cloth or balloon that sweeps past the lens (`sweep`, `sweepup`): `d=.70`, or hands and lanterns poke through it. `sweep` takes two brightness values `(before, after)` so the cloth does not jump in colour.
- `seablocks` stay after their world has gone: sink them (`sinksea`). `grown` takes .46 s a block: `grownq` is the quick one.
- A white round glare on a shiny floor seen from above is the sun or moon light's mirror spot: set the SUN light's `specular_factor` to 0 for that shot. A burnt-out sail or wall: a `lamp` stands too close to it.
- Petals that fly at the lens: keep their way to the camera short (.4), or one covers the whole picture.
- A thing that replaces a person must start half a picture before the person goes, or there is one empty picture.

## From Ambarsariya 
Example: `kit/song-example-16.txt` + `kit/example-plan-16.md`, sets in `worlds24.py` (load before `acts`). 16.6 s, 6 scenes, loops through the gem of a kohl bottle. A seller follows her through every world and she says no.
- Sets: `makeup` (city of kohl bottles, lipsticks, brushes), `factory(w,V,tp)` (belt, gears, falling gold, sign with bulbs, the name on the control desk), `stitchland(w,HS)` (embroidered land that turns black and then to flowers with two `flip`s), `moonyard(w,wd)` (scaffold at the moon; the dirt is its own `World`, so it can be washed off), `drunkstreet(w,t0,t1)` (street that sways), `kohlshop(w,wf)` (shelves that slide in; flowers grow from the bottles). Things: `surmeS gemof lipS compactS brushT polishS bangleS combS jhumS salaiS bucketS goldpour goldball bubble`. `golden(d,who)` in `ward.py` = the same person as a gold statue.
- `sweepup(t,cloth,size)`: her scarf flies up over the lens and hides the change (about 14 pictures fully covered). `goldball` = even gold patch for ball-to-ball changes.
- **Never use the kit's one-word global names in a song (`R_`, `T`, `P`, `C`, `s`, `V3`).** A star loop set `R_`, which was the camera's steps per second: the camera ran at 3 steps a second, all whips were gone and every jump came .25 s late. The build report did not show it; `./steps.sh` over the first change did. `fly.py` now has its own name (`CAMR`).
- So run `./steps.sh` over every change right after the first full build, before fixing small things.
- `"$BLENDER" -b film.blend --python infront.py -- 5.80 5.82` lists which objects are in front of the lens at those seconds. Use it when something unknown sweeps past.
- A set that sinks (`rise` as leaving) must have no roof beam, lamp string or sign between the camera and the girl.
- White words with navy backs on a pink set; pink or ruby ones vanish. A sign in the back of a set: check that nothing carried or hanging in the middle covers it (ladle, parasol).
- Words that end at a change: give them a real out time about .3 s before it, or they vanish in one picture.

## From High On You 
Example: `kit/song-example-15.txt` + `kit/example-plan-15.md`, sets in `worlds23.py` (load before `acts`). 10.9 s, 5 scenes plus 4 seasons in one of them, loops through a stolen heart.
- Sets: `melasky` + `train` (heart roller coaster over a fair), `ringhouse(w,SW)` (round house in a town; four more worlds `SW` give each season its own ground and trees), `chesshall(w,topple)` with `queenS` (queens that fall outwards), `eyelights` (only her eyes in the dark), `vault`. Things: `wheelo` (turning painted wheel), `scooterS`, `archS`, `tag(text,size,colour)` for small signs such as the name, `rig(empty,fn,t0,t1)` moves an empty with a whole matrix.
- Seasons on one spot: small extra `World`s that `flip` into each other (q .13). A full turn takes about .6 s, so give each season at least .75 s.
- `SPIN(t)`: the camera turns round the house with him. Stick words to an empty that turns the same way (`on=RG`), or they drift out. `check_words` numbers are wrong for those words (9.00!): judge them from `./check.sh words`.
- Object to object change (wheel to wheel): both sides need one plain colour in the middle and the camera about 5 cm from it (`.072+.052`), then hold it for .07 s before the `hit`. At 13 cm the ground and mudguard showed.
- Loop into a small glowing heart: arrive .075 s before the end and stay, aim below the notch.
- A pose at a hard change must start .002 s BEFORE the change (`ov(...,T-.002,...)`), or the first two pictures show the old pose blurred.
- Things held in a raised hand land on the word. Let them fly away (`lever2`) or keep them below the head.
- Bursts near the lens give big white squares: reach under half the camera's distance, blocks .03 or less.
- A `cat` with no file waits for typing and hangs the whole command (happened twice): never write a bare `cat`, and add `</dev/null` to every script call.
- Punjabi word times: `slow.sh start end speed "known words" pa` (slowed-down window) and `voc.py from to picture` (voice band with .1 s marks). Check the tempo by hand.

## From Reflections 
Example: `kit/song-example-14.txt` + `kit/example-plan-14.md`, sets in `worlds22.py` (load before `acts`). 32.6 s, 10 worlds, 9 changes, loops through her eye. One idea carries it: everyone he meets is a mirror of himself.
- Sets: `starsky` (giant star, small stars on golden threads), `avenue` (one street twice: grey rain, then colour, changed with `flip`), `toytown` + `fallsky` (fall over a toy town that is a stage), `theatre` (puppet stage, hall, the name in bulbs), `thornwood` (black thorns, then the same wood in flowers; `_thorn(b)` swaps the blocks), `twoworlds` (night above, day upside down below), `mirrorgarden`, `sunterrace`. Things: `wings(P,t0,t1,burn,flap)`, `umbman`, `puppetS`, `crossS`, `mirframe`, `bulbtext`, `threads`.
- **Pictures of the film inside the film:** `shots.txt` lists moments, `./shots.sh` makes them (10 s), `mirrorat` hangs them in mirrors, `screenat(t,d,picture,t0,t1,shape,...)` hangs one exactly where the camera will be at time t, so diving into a puddle, mirror or eye fills the view with the next scene. Order: build, `./shots.sh`, build. `him` = what she sees; its place comes from the `sign eye` line in `build.log`.
- `sweep(tc,S,size,...)`: any block shapes that sweep past the lens and hide a change (here pieces of glass).
- `rod(A,B,t0,t1)`: a thread between two moving places (puppet strings that snap).
- `LINE((('WE',.14),('WERE',.44)),out,gone,t,u,v,d,share)`: words of one line, same block size, real gap. Use it for every pair of words; placing them one by one glued them together.
- `SP(w)`: on and off exactly at a hard change. `show()` is half a picture wide on both sides and left one bad picture; `eng.py` now has blocks complete on the first picture of a `cut` world.
- `LW` in `eng.py`: how long a set waits before it leaves. `STYLES['rise']=((0,0,-18),.46); LW['rise']=.02` makes a whole street drop away in half a second.
- Facing each other: the one at -x has yaw below 180, the one at +x above (`180+sg*30` with sg -1 and 1). With the sign wrong, wings and backs cover the faces.
- Crowds near the camera path: leave out the walkers that end up there, or one falls past the lens.
- Words on something that glows: put them in front of its halo too (3.7 m here), dark letters on gold.
- `edits.py`: `from edits import ed; ed(file,[(old,new),...])` says when an old text is not there exactly once.

## From Ranjha 
Example: `kit/song-example-13.txt` + `kit/example-plan-13.md`, sets in `worlds21.py`. 15.3 s, 7 worlds, loops through a glowing soul heart. Load `worlds21` before `acts`.
- Sets: `mahalnadi` (palace balcony over a night river, his bank), `dardpool` (tree of glass tears), `taanesquare` (crooked red town, pointing crowd and hands, globe, arrows), `safedmahal` (white palace, minarets that topple, sinks), `shaambadal` (sunset islands), `takhtland` (village on a golden throne as big as a hill), `hazara` (village court in bloom).
- Things: `soul(t0,t1,P)` + `movehalo` + `soultail` (light that flies anywhere), `mor(...)` (giant peacock to ride; the tail opens at `topen` and grows), `tajS` (crown), `palacewall`, `villagerS`, `handS`, `spearS`, `buffaloS` (white ox), `hutS`, `dropS`, `fluteS`. Outfits: boy `rnadi rped rmor rtakht`, girl `hmahal hrooh htaane hrani hmor htakht`.
- New hidden change: a block cloud that sweeps past the lens (`CB` in the example). A white fade alone looked like a fade. Keep the cloud small and fast: fully covered for about 5 pictures.
- Riding: camera must stay at the side (x 3 to 4 m), the peacock's neck hides the riders from the front. Turn their heads towards the lens.
- Words behind a tall thing (neck, tower): bring the word nearer than the thing (d about 3), or lift the camera.
- Clouds near the flight path fill the picture: keep `puffs` at least 24 m below or 50 m away.
- Worlds with q of about .2 to .35 leave and arrive fast enough for 2 s scenes. The old world leaves with its OWN q.
- `ZB(t)` = height of the couple's ground; the camera follows it (used for the landing).
- `big.sh` and `check.sh` share the folder `chk`: never run them at the same time.
- Never let the camera travel through a person: `CAMERA HITS 0` and `check.py` both miss it (it shows the inside of the head for about 5 pictures). To go "into" someone: the glowing heart grows, camera rushes to it (`off(S1,(0,-1,0),.16)`, kind `rush`), short warm `veil`, then a `cut` point behind the back at the same second. After every save, look at a sheet of every 13th picture and at every single picture around each fast change.
- Words lying on the ground: no pink or ruby on a floor with glowing pink stone. `gd:ice` with `inkb` back reads on red, gold and pink.

## From Rakhlo Tum Chupaake 
Example: `kit/song-example-12.txt` + `kit/example-plan-12.md`, sets in `worlds20.py`. 22 s, 11 worlds, loops through a stamp.
- New set changes in `eng.py`: `flip` (every block turns over in place: rain to morning on the same street) and `swirl` (everything whirls round the middle). Others used: walls that fall open (`fold`), into a wax heart, into a letter, a giant stamp.
- With `flip`, far ground must be `slabk`, not `slabg`: one giant block turning over sweeps across the sky.
- `multiw` = `multi` that comes and goes with the change. Plain `multi` stands in the next two worlds. `prop` in `worlds20.py` grows and shrinks; `prop_` stays still (for things that are the same before and after a flip).
- Sets: `glasshouse`, `festyard` + `giantenv`, `skypost` + `wingenv`, `stamper`, `giantdesk`, `booktower20` + `glyphs`, `cafe(day)` + `clockS`, `splitisle` + `lettersteps`, `desert`, `snowroad`, `cherryroad`. Outfits: girl `likhna sajna udaas subah shaam milan`; boy `dak subah shaam reti barf milan`.
- Words on a moving thing: `RIDE` (on the letter) and `RUN` (with the running couple) in the example.
- A camera behind a flying thing must stay behind it until it lands, or it flies through it: one blank picture.
- Butterflies stay lower than the words and get `near_` 2.6.
- `fly.py`: the old small move before second 0 is gone, so a film can start exactly on a full picture.
- `u` in `W()` is in half pictures: two words side by side need `u` about -.60 and .24 for widths .24 and .44.
- 1,330 pictures at 1.5M faces: 17 minutes.

## From American Wedding 
Example: `kit/song-example-11.txt` + `kit/example-plan-11.md`, sets in `worlds19.py` (drivein, dreamlake with `hearttree`, ballroom + `gownS`, boulevard + `limoS`, courthouse), props `bouquetS`, `ringboxS`, `diamond`, `carfull` (car with wheels), `pal2` (palm), `bulbs`, `flagS`, `fanS`.
- **Film inside the film:** a cinema screen shows the film's own last picture at the start (perfect loop) and the first picture of the next scene when the camera flies in. `exr.sh` makes both, wide (4:3), with motion blur off. Take the first picture of a hard-cut world half a frame late (98.5, not 98): at the exact frame its blocks have no size yet. Order: build, `./exr.sh`, build; again after any change to those two scenes.
- Things that end on a hard change must end at `T - .5/FPS`, or they stand in the first picture of the next world.
- Lamps in hard-cut worlds are at full strength at once (fixed in `eng.py`).
- Halos and light beams between the camera and a screen grey the picture: give the halo `near_=8` and end the beams before the camera's last place.
- A white veil looks grey: use strength 7 and a warm colour, .055 s before and .085 s after.
- Bursts near a close camera throw big blocks at the lens: keep the reach below the camera's distance.
- `post-glow.txt` = stronger glow (copy over `post.txt` when glow is asked for).
- Red gown needs a blue/white/gold room; a red floor or beige walls swallow it. A bouquet needs separate roses with leaves between, or it reads as an ice cream.
- Point one camera with a long lens (36) from high up for straight-down shots, or the head hides the dress.

## From I Think They Call This Love 
- `kit/song-example-10.txt` (plan: `example-plan-10.md`; the plan still names the giant face, which was dropped): 8 worlds, loops through a moon in a lake.
- A landscape shaped like a giant girl's face with huge eyes looked bad and was thrown out. No giant or realistic faces. For "your eyes", hold on the girl's own face.
- `sparkle(girl, spans, stone_spans)` in `worlds18.py`: smile, thin lashes, soft brows, glints, blush. Use it in every film with close shots. The girl's skin has no mouth of its own any more, so without `sparkle` she has no mouth.
- `worlds18.py`: `gardenland` (garden like one huge flower with a moon lake, for shots from above), `bed` (swinging bed), `crescent` (paper moon swing), `garden` (stone garden that turns to colour), `diner` (the name neon), `cardland`/`cardword`/`fallcards`, `booktower`/`bookobj`/`openbook`, `popbook` (pop-up book). Outfits: `moonlit pyjama shy spring statue rocker polka jester queen bookish ball cosy`.
- `hold_cuts(...)` in the example: at a hard change the sky was half mixed for one picture. Keep it, right after `sky()`.
- A whole view that turns into a picture on a card: `piccard()` + `exr.sh` (build, `exr.sh`, build again; repeat whenever the scene before it changes).
- `b.sh` = build with a short report. `ed.py file` = safe "old ==> new" edits from stdin.
- Limit swinging things to the film's length (`t1=99` wrote 40 s of useless movement).

## From Noormahal 
- `kit/song-example-9.txt` (plan: `example-plan-9.md`): 6 Punjabi scenes, 5 hidden changes (red curtain, mirror to ektara, gate light, moon to moon in water, phulkari to phulkari), loops through the moon.
- `worlds17.py`: `gaon` (lane), `doliS` (palanquin), `curtains`, `shaadi`, `darwaza` (palace gate), `ektaraS`, `soundrings`, `horse`, `khet` (mustard fields), `baoli` (stepwell), `phulkari`, `chhat` (rooftop), `tentS`/`flapS`, `haar` (garland). Outfits in `ward.py`: `ndukh nraat nektara nsawar ndulha`, `ndoli nkudi nsawar ndulhan`, helpers `pagri` `odhni`.
- Song parts far apart can be joined on the beat when the chorus is the same recording (`cwin.sh a b` gives word times on the clip).
- Under a cloth roof, words at the top are hidden behind it and the build check does not see that. Put them low (v about -.56) and closer than the arms (d about .5 in a close shot). Always look at `words.jpg` for every single word.
- Clear one word before the next in the same place: `gone` time at least .07 s before the next word is sung.
- Never pick blocks out with `empty.children[-1]`: the order is not the order of making. Keep the list `solo()` returns.
- A whip must not cross a person: `CAMERA HITS 0` misses them. One grey picture outside a change in the "nearly plain frames" list means it did.
- 1,980 pictures at 748k faces took 26 minutes.

## From Line Without a Hook 
- One bad picture (camera inside leaves for a single frame: the checks miss it, a full-screen green picture in `all.jpg` shows it): `fix-one-picture.py` cuts the leaves near the lens and redraws only that picture, then `make.sh save`. Set `j` and the object name in it; it writes to `seam/new_NNNN.png`, look before copying to `full/`.
- `worlds16.py`: `shipS` (galleon, broken or whole), `rigging`, `lighthouse` + `seabeam`, `seablocks` (moving block sea, can calm down), `stormsky`, `rockS`, `cabin`, `painting`, `valley` (60 m cliffs to fall past), `skyisle`, `raft`, `slabS` (stone slabs), `clockruin`, `wavewall` (giant wave that turns into petals), `lifering` (the name), `scarf(fn)` (cloth from small blocks between any two points), `wingS`.
- Words as weight: stones with the words land on her one by one and push her down. A word set with out=99 stays in every later scene: call `gone([word], change time)`.
- A flight from far to near goes past walls and masts, not through them: add one more point beside the ship (`rush` then `hit`).
- `bigdrop` and similar things meant only for a change: give them their own short `World`, or they sit in front of a face for the whole scene.
- Gold words vanish on gold or beige sets: white with a dark back there. White vanishes on foam and cloud: gold with a navy back.
- A close hug: the arm nearest the lens stays low (about -46 to -54), or it hides the face.
- Raising both arms and waving: the side number must be negative for L and positive for R once the arm is above the head.

## From O Meri Laila 
- `kit/song-example-7.txt` (plan: `example-plan-7.md`): 7 scenes, 6 hidden changes, loops. It loads `worlds15.py` after `worlds14.py`.
- `worlds15.py`: `littleworld` (round planet that turns under the walker) + `orrery` (sun and moon on a golden ring), `boards` (signpost whose boards are the words), `scale` (giant golden scale), `attic`/`sandook` (trunk that throws out toys), `rooftop` (giant kurta on a line, kites, water tank with the name), `coinobj`, `lotuslake` (lotus that closes over the couple), `dargah` (thousands of hanging threads, town below). Helpers: `multi` (hundreds of block things in one mesh, fast), `rolls`/`ridew`/`kid` (things and words that ride on a turning world), `Extra` (one more person, for example a second Laila).
- `veil(t,colour,strength,before,after)` in song-example-7: soft light on the lens at a hidden change. Better than plates placed in the world: no edges, and the new set fades in.
- `calm_rim()` in song-example-7: the light behind the couple flashed on things close to the lens when the camera flew over him. Call it after `fly`.
- `FPS` is 30 in the scripts (pictures are at half steps), so one picture is `.5/FPS`.
- A hidden thing has no fresh place: read `matrix_world` 3 pictures before it is hidden, not at the change.
- A fast move out to a wide view goes straight out from the lens first: keep trees away from that side (`avoid` in `littleworld`).
- Words in front of ropes or chains: put them 2.5 m from the lens, not behind.
- Couple facing each other: yaw about 138 (him) and 220 (her), so both faces show.
- Word times: `wins.sh a-b c-d` runs short windows one after another (three at once runs out of memory).

## From Farak Taare (story film, people large in over 80% of it)
- `kit/song-example-6.txt` (plan: `example-plan-6.md`): one small story in 6 scenes, 5 hidden changes, one camera, and it loops. Copy the layout, not the sets.
- `worlds14.py`: `pages`/`pageword` (words on letters hung from strings), `houseS` (tiny house he holds), `courtyard`, `fear` (giant with a mouth), `hall` with furniture that flies off, `crackwall`, `homecar`/`doorsea` (house that is a train), `smokeword`, `paperbird`+`flypath`, `cloudtrain`, `dawnhome` (a house that builds itself). Add it to the load list after worlds13.
- New outfits: likha, khaali, safar, barish. 46 new blocks (letters, damask, parquet, brick with light in the cracks, coloured roofs and doors).
- Words on a held letter: parent them to the letter, size .014-.025, entrance `rise`, front lifted off the page (`-.004-vs*.5`), or small words sink in. Check the last word has time to be read before the camera dives in.
- A thing that builds itself (`grown`) stays about half a second after its scene. Hide its objects at the exact change (see `HOME_`).
- Look at every change picture by picture (`step.sh`): it showed the camera going through his back, which the hit check misses inside `PASS` times. Steer round him with one more camera point.
- Glow plates: strength 1.9-2.4 for lit windows, or they look grey. Better than a plate that vanishes: make it part of the set (the lit board that rolls up).
- Hanging-page words high in the frame need `rot` from `view()` (`face=True` in example 6) and em about 1.15 at night; otherwise the camera looks up under them and dark letters stick out above their page. Check each word at 400 px wide, not only in the small sheet.

## Added after "Rabba"
- `song-example-5.txt`: 12 scenes and 11 scene changes in 30 s, one camera. Copy its layout, not its sets.
- `worlds12.py`: `candle`, `chandelier`, `beatheart`, `chalet`, `cabinS` (cable car), `penguinS`, `snowmanS`, `waxwave`, plus the snow town, ice hall, slide, lake, candle hall and wax canyon. `worlds13.py`: `bigeye`, `telescopeS`, `couplecopy` (mirror images), `twinstar`, `seahouse`, `namesign`, `airballoon`, `crescentS`, plus the star tower, mirror hall, star garden, hill town, balloon market and moonrise.
- `ward.py`: 6 more outfit pairs: snow, skate, wax, star, sea, chaand. `tex.py`: 69 more blocks.
- `fly.py`: `_pose(..., zt)` keeps the camera height right when the ground is at another height after a hidden jump.
- `ride()` in the example makes a word fly along with the couple. Keep it 3-4 m from the camera, or walls get in front of it.
- `steps.sh "k1 4.98 5.28" "k2 6.4 6.8"`: every picture of several scene changes. Call it with bash scripts, because zsh does not split "a b c".
- Give a word about 0.5 s to leave before `gone()`, or it vanishes in one picture.
- Hang name boards in front of window shutters (about 1 m from the wall) and zoom in to read them.

## Added after "Chaar Kadam"
- Plain sets look generic. Build designed sets: near, middle and far layers, carved buildings, props, patterned floors, plus 4 or more moving effects each.
- `worlds10.py`: palettes and building parts (`haveli`, `tower`, `fort`, `arcade`, `dome`, `chhatri`, `mandala`, `prop`, `lampstring`, `paving`). `worlds11.py`: `puffobj`, `carousel`, `windmill`, `wfall`, `heartgate`, `crystals`, `tierfountain`. `fx.py`: falling flowers, orbs, halos, butterflies, blooms, comets, aurora, lanterns, whale, spots, garlands. Reuse the parts, never the finished sets.
- `song.py` in the kit is now that film; it is also `song-example-4.txt`.
- `half.sh name t...` half-size stills, `step.sh name from to` every picture of a change, `quick.sh` the whole film each 0.1 s.
- Two floors at the same height flicker: raise the top one 1.5 cm. "Shadow buffer full": pool size 1024 in `stage.py`.
- Things that spin or float in the middle of a set land on words: keep them to the sides (x beyond 6).
- 1.9 million faces rendered at about 1.2 s a picture, 3 at once.

## The look that worked
- Several colours per world, not one. Calm textures (little noise), designed floors (marble, wet road, paths), no big empty ground.
- `sky()` rows end with: soft-light colour, ambient colour, rim colour, rim strength. Ambient stops black shadows; the rim light stands behind the couple.
- Word fronts `gd:gold|fire|ruby|ice|rose|mint|violet` are bevelled gradient letters.
- `WORLD.q` below 1 makes a world build faster. `clouds(..., dk=.3)` makes old clouds leave sooner.
- `camera(..., shakes=((time, metres),...))` for hits. `rain()` must come after `camera()`.
- `./fin.sh 3.4 12.6 ...` shows pictures at final quality in `fin.jpg`. Look at these before the full render, not only the small ones.

## Learned the hard way
- Before the full render, picture each word at 3 moments (start, middle, just before it leaves): a rising taxi covered one letter for half a second and only showed up afterwards.
- To redo part of a film: move those pictures out of `full/`, run `./make.sh render` again (it only does missing ones), then save.
- See-through leaf shadows made each picture 5 times slower. They are off; keep them off.
- Same for water: a wide see-through sea casting shadows took 9-40 s a picture. `water` no longer casts any (same look, under 2 s). Time one picture from every world before the long render.
- White caps on every stroke made words unreadable: only the top edge gets a cap (`tops`).
- Dark outlines (`dark_wool`, `navy_wool`) make words readable on any background.
- Night worlds need a strong soft light by the camera or faces go black.
- A mirror floor needs a dark water colour; pale water looks washed out.
- Let the old world's words leave about 0.3 s before the change so two words never overlap. Same inside a world: a leaving word stays fully visible for about 0.25 s after its out time and is gone after 0.5 s. If the next word uses the same spot, set out 0.4 s before it. A line above another sinks into it when it leaves: keep both until the end.
- `./words.sh VIDEO out.jpg 10 times...` shows chosen moments of the finished video. Do this with every word (0.3 s after it is sung) on half-size stills BEFORE the render.
- zsh doesn't split variables: put loops in bash scripts.
- Raise arms by the side (second number, up to 156), not the front: from the front, hands cover the face.
- The beat finder can guess the wrong tempo (a third too fast or slow, or half). Check that drum hits land on the bars; `./py beats.py audio/song.wav audio/beats.json 92` sets a known tempo.
- On slow songs, faces in a side-on close-up need turning about 40 degrees to the camera, or hair hides them.
- Set `WIND(t)` in `song.py` to blow her hair. Loose particles keep clear of the lens by themselves.
- Before the long render, picture the whole film every half second (`sheet.sh` at 13%, about 2 min). It finds things the word and change sheets miss.
- `fix.py FILE` takes `old ==> new` lines and stops if an old text isn't there exactly once.

## Render speed (tested 2026-12-24 and again 2026-12-30, don't repeat these)
- **How it works now**: `render.sh` gives each picture a fingerprint (`fp.py`: places, shapes, blocks, colours, lamps, sky, camera) and only makes pictures whose fingerprint changed. Same fingerprint = same picture, tested on 1,280 pictures. Checks take pictures from the render (`grab.py`). So the render starts early and fixes cost little.
- **8 samples** (was 10): average difference to an 80-sample picture 1.21 of 255 against 1.11, not visible; 14% faster. 7: 1.38, 6: 1.54, 5: 1.65 (noise starts to show).
- The graphics chip is the limit. 3 renders at once is the best setting: 4 and 5 were no faster in a fair test, and 5-6 used up the memory.
- No gain: one continuous animation render, uncompressed pictures, still copies of finished worlds, worlds in tiles, half or quarter reflections, simpler shadow settings (steps, resolution, pool, fewer casters), fast GI off, probe or cubemap size, fog off, no relief, hiding see-through things.
- All shadows together cost 14-30%, reflections about 20%, motion blur 5%, depth blur 3%. Not worth losing.
- Other apps matter most. The same test took 1.1 s a picture on a quiet Mac and 2.1 s later while a browser was playing. Suggest pausing video in other apps, and keep a laptop plugged in.
- If one world is far slower than the rest, look for see-through materials that cast shadows (`use_transparent_shadow`). That was the one big fix.
- When timing anything, test the normal setup right before and after: the Mac's speed drifts by 15%.

## Build speed 
- A build went from 35 s to 8 s: blocks are made with numpy, a whole world at once (`facegen` in `eng.py`), and keyframes of places, turns and sizes are collected and written in one go. **`keys_done()` must run before anything reads curves** (`keysof`, `mats`, `hold_cuts`, `snapcuts`, `finish_film` do it; `frame_set` does it by itself). A new function that reads `fcurves` must call it first.
- Never change a running bash script in place: bash reads it bit by bit. `render.sh` is read as a whole first, so it is safe.
