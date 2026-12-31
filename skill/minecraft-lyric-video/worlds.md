# How a world is formed

Every world is made in code from the same few steps. No Minecraft, no downloads: the blocks, the people and the light are drawn by the scripts. Names below are functions of the kit; their inputs are in `kit/api.md`.

## 1. A block
- `tex.py` draws each block as a 16x16 picture in Python (`put('name', colours)`) and puts all of them on one sheet, `atlas.png` (1019 blocks, room for 2048). It also makes `atlas_n.png`: relief and wetness of every block, taken from the same drawing. That is what gives the "shader pack" look without HD textures.
- A new block is two lines just above `N=16; RW=` in `tex.py`, then `./py tex.py`. Look at blocks with `./py lab.py out.png name name ...`.
- Calm drawings with little noise look best. Leaves, flowers and glass have holes: their names must be in `SEE` in `eng.py`, or they get a black background.

## 2. A place made of blocks
- A world is a `World` with a dictionary `w.W`: `{(x, y, z): 'block name'}`. One block is one metre. x goes right, y goes away from the camera, z goes up. The couple stands at `(PX, 0, 0)`.
- You fill the dictionary with plain Python: loops, `fillb` (a box of blocks), `ground` (land with any height and pattern), `tree`, `house`, `tower`, `arcade`, `fountain` and many more.
- `emit(w)` turns all blocks into one Blender mesh at once with numpy. Only faces you can see are made, so a world of 60,000 blocks takes about a second.
- Small things (a lantern, a guitar, a cup) are the same idea with tiny blocks: a dictionary of cells, then `prop(w, cells, size, place, turn)` with a size like .05.

## 3. Water, mirrors and light
- `water(w, height, x0, x1, y0, y1, colour, mir=.5)` is a surface with small waves. `wet(...)` is a polished skin on a floor.
- A mirror needs a `probe` at the same height. Only one mirror may cover a place at a time.
- `sky([...])` has one row per world: horizon, top, sun colour, sun strength, where the sun comes from, haze, soft light, its colour, light in the shadows, rim colour, rim strength. One low, strong sun with long shadows and one main colour per world.
- `lamp` is a light, `halo` the soft glow round it. Glow over the whole picture (`post.txt`) is added when the film is saved.

## 4. Things that move
A world where nothing moves looks dead. Four or more per world: `fall` (petals, snow, embers), `orbs`, `butterflies`, `burst` on a drum hit, `garland`, flags, birds, fish, walkers, gears, a train. `swaying()` moves all grass and flowers.

## 5. Three layers and one landmark
- Near: something close to the lens, dark or out of focus (a branch, a post, a lantern).
- Middle: the couple on a designed floor (rings, tiles, a road), never plain grass to the horizon.
- Far: hills, towers, islands in haze.
- One landmark the eye goes to first: a gate, a ship, a giant moon.

## 6. How one world becomes the next
Each world knows when it starts and ends (`start(..., changes, styles=[(how the old one leaves, how the new one arrives), ...])`). Every block has its own small delay, so the change runs over the land like a wave: a Geometry Nodes group moves, turns or shrinks each block by the time on the clock.

| Style | What you see |
|---|---|
| `grow` | blocks shrink away and grow, outward from the couple |
| `rise`, `drop`, `slide` | the set comes out of the ground, from the sky, from both sides |
| `flip` | every block turns over in place and is another block |
| `swirl` | everything whirls round the middle |
| `boom` (leaving only) | the set flies apart, every block turning |
| `cut` | swapped in one picture while one thing fills the lens (a moon, a door, petals, a letter) |

`w.q` below 1 makes a world build faster (.2 to .35 for scenes of 2 s). Things that hide a `cut`: `veil`, `cover`, `shutter`, `sweep`, `pageturn`, `solidheart`. More in `camera.md`.

## 7. The people
- `Person('boy')`, `Person('girl')`: block bodies with joints at neck, shoulders, elbows, hips and knees, faces 8x8 pixels.
- `boy.dress('name', from, to)` puts on an outfit from `ward.py`. An outfit is also only code: colours and small patterns for shirt, sleeves, trousers, hat, scarf.
- A pose is a dictionary of joint angles. `ov('boy', from, to, fade, pose)` plays a pose function over the walk or dance. `sparkle(girl, ...)` gives the girl her pretty face in close shots.

## A small world, complete
A harbour in the evening. This goes into `worldsNN.py`; try it alone in seconds with `./set.sh`.

```python
def harbour(w):
    r=random.Random(3); W=w.W
    for x in range(-14,16):                                             # a round pier of planks with a stone edge
        for y in range(-9,12):
            d=math.hypot(x-.5,y-1)
            if d<8.6: W[(x,y,-1)]='stone_bricks' if d>7.4 else ('spruce_planks' if (x+y)%4 else 'cherry_planks')
    ground(w,-60,61,34,70,lambda x,y:int(2+6*nz(x,y,.05)+(y-34)*.28),'grass_top')                       # far shore
    for x,y in((-30,42),(-18,38),(12,40),(27,44),(40,39)): tree(W,x,y,int(3+(y-34)*.28),'cherry',6,r)
    for x,y in((-6,-3),(6,-3),(-6,6),(6,6)): lamppost(W,x,y,0,4); lamp(w,(x+.5,y+.5,3.5),'#ffc070',60); halo(w,[((x+.5,y+.5,3.5),2.2)],'#ffb060',.5)
    emit(w); water(w,-1.4,-70,70,-30,60,'#2a5a8c',mir=.5); probe(w,-1.4,0,14,60,46)
    fall(w,['#ffb0d0','#ffe0ec'],140,(-9,10,-3,14,0,9),size=.12); clouds(w,34,9,'#ffd0b0',.3,0,60)
```

```bash
./set.sh harbour "harbour(w); SKY_=('#ff9a62','#4a4a9c','#ffc08a',3.2,(-.4,.7,.32),.0050,95,'#ffe8d0','#8a7a9c','#ff9a50',250)" "2,(1.5,-9,2.2),(0,8,2.6),20"
```

## Is it good enough?
- [ ] One clear main colour, very different from the world before
- [ ] A landmark, three layers, a designed floor, something alive
- [ ] Reflections in at least half of the worlds
- [ ] Nothing between the camera and the people, no tree right behind a head
- [ ] It shows what its line of the song says
