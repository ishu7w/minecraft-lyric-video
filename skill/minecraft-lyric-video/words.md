# How the words work

From the sound to a word that stands in the world at the right second.

## 1. When is each word sung?
1. `new.sh` turns the song into sound files and listens to all of it once (`audio/words.json`, rough times).
2. Find the person's lines in it. Their spelling is the one that counts; the listening is only used for the times.
3. `./py part.py 71.7 92.4 HELLO=hello WORLD=world` cuts the part and listens twice. It prints times in **video seconds** (0 = first picture), plus drum hits, voice starts and bars.
4. For unclear words: `./wins.sh 75-78` (short window), `./slow.sh 75 78 0.7 "the words you know" en` (slowed down), `./py voc.py 75 78 v.png` (a picture of the voice with marks every .1 s).
5. Two passes disagree: take the time next to a "voice start". A word that comes .05 s early feels right, .1 s late feels wrong.
6. Another language than the picture's: time the sung words first, then give each translated word the time of the sung word with that meaning.

## 2. The lines are typed once
The lines stand in `lyrics.txt`. `song.py` reads them (`LY`) and picks words by number: `Z(0,(0,.30),(1,.62))` = line 0, first word at .30 s, second at .62 s. So there are no typing faults, and a time can change without touching a word.

## 3. A word is a thing
- `font.py` holds block letters, 5 wide and 7 high. `fontstyles.json` has four bigger styles: `heavy`, `serif`, `italic`, `slab`.
- `Word` builds each letter from small cubes with depth: a front (`gd:gold`, `gd:fire`, `gd:ruby`, `gd:ice`, `gd:rose`, `gd:mint`, `gd:violet` are shaded; any block name works too) and a darker back that makes it readable on every background.
- The letters are in the scene, so they get light, shadow, glow, haze and mirror pictures like everything else. That is why they look as if they belong there.

## 4. Four ways to place words

| Function | For |
|---|---|
| `LINE(words, 99, gone, t, right, up, distance, share, ...)` | in front of the camera as it stands at second t. right/up from -1 to 1, share = part of the picture's width. Sizes work out by themselves |
| `FL(words, gone, t, v, share)` | standing on the floor in front of the lens |
| `ROW(words, gone, metres, place, rot=...)` | fixed in the world: on a wall, a gate, a road, a sail. Height `None` = exactly on the ground |
| `FX(word, sung, 99, gone, size, place, turn)` | one word with its own exact place |

- `hung(...)` adds cords, so a word hangs on something. `stick(word, empty, t)` and `on=` tie it to a moving thing (a cart, a wheel, a flying carpet).
- Entrances: `ent='drop'`, `'rise'`, `'pop'`, `'flip'`, `'hang'`, `'none'`.
- Leaving: 99 as the end means a quick shrink that is over exactly at `gone`. Before a hard change `gone` is `T-HF`. Two words of one line are always one `LINE(...)`.

```python
LINE(Z(0,(0,.30),(1,.62)),99,T1-HF,1.2,0,.60,4.8,.80,ent='drop',front='gd:gold',back='navy_wool',em=1.3)     # two words in the sky
FL(Z(0,(2,2.30)),T2-HF,3.2,-.62,.70,ent='rise',front='white',back='curt')                                      # one on the floor
ROW(Z(1,(0,4.1),(1,4.5)),T3-HF,3.2,(PX,6.0,3.1),front='gd:ice',back='inkb')                                    # painted on a gate
```

## 5. Make them belong
- At least half of the words sit on, hang from or are made of something in the world: a sign, a sail, steps, a path, a banner, the moon, a drum skin, a mirror sea.
- One star word per line: 2-3 times larger, its own colour. Small words stand beside it.
- The word is made of what it says: fire glows, ice is clear, a falling word falls.
- Old words may stay behind and get small while the camera goes on.
- A word never says something the song does not say.

## 6. Can it be read?
- `./b.sh` prints where every word is at five moments: `!` = it leaves the picture, `FACE` = it covers a face.
- `./check.sh words` shows each word early, in the middle and late. Look at every one, at the size of a phone.
- Readable for at least .6 s, the star word 1-2 s. A new word on the place of an old one: the old one ends .4 s before.
- Colours that disappear: gold on gold, pink on pink, white on foam or cloud. Dark letters with a white back on pale worlds.
- Keep clear of the top 8% and the bottom 18% of the picture, where the buttons of Shorts, Reels and TikTok are.
- Look at what stands behind: a lantern behind a U makes it an O, an elbow makes an A an N.
