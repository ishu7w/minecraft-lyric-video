# beats.py song.wav beats.json [bpm] : the beat of the song (bpm, seconds of each beat, bar starts, strongest hits). It can be wrong on some songs: check that drum hits land on the bars, or give the bpm
import sys,json; from sound import load,beat
b=beat(*load(sys.argv[1]),bpm=float(sys.argv[3]) if len(sys.argv)>3 else None); json.dump(b,open(sys.argv[2],'w')); print('bpm',b['bpm'],*(['(or %.0f?)'%b['maybe']] if b['maybe'] else []),'first beat',b['offset'],'bars',len(b['downbeats']),'strongest hits',b['hits'][:12])
