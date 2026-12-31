# ./py part.py START END KEY=regex KEY=regex ...   cuts the clip and prints the times of the main words in VIDEO seconds
import sys,os,json,re,subprocess as sp,numpy as np; from sound import *
a,b=float(sys.argv[1]),float(sys.argv[2]); K=dict(x.split('=',1) for x in sys.argv[3:]); lang=open('audio/lang').read().strip()
sp.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i','audio/song.wav','-af',f'afade=t=in:d=0.04,afade=t=out:st={b-a-.2}:d=0.2','audio/clip.wav'],check=True)
P=[]                                       # two passes that start at different places, run together, to catch mistakes
for k,s in enumerate((max(0,a-3),max(0,a-.5))): sp.run(['ffmpeg','-v','error','-y','-ss',str(s),'-t',str(b+2-s),'-i','audio/song16.wav',f'audio/p{k}.wav'],check=True); P.append((s,sp.Popen(['whisper-cli','-m',os.environ['WHISPER_MODEL'],'-f',f'audio/p{k}.wav','-l',lang,'-ml','1','-sow','-ojf','-mc','0','-nf','-dtw',os.environ['WHISPER_DTW'],'-nfa','-of',f'audio/p{k}'],stdout=sp.DEVNULL,stderr=sp.DEVNULL)))
for k,(s,p) in enumerate(P):
    p.wait(); print('pass',k+1,end=': ')
    for x in json.load(open(f'audio/p{k}.json',encoding='utf8',errors='replace'))['transcription']:
        d=[q['t_dtw'] for q in x['tokens'] if q.get('t_dtw',-1)>0]
        for n,r in K.items():
            if re.search(r,x['text'].strip(),re.I): print(n,round((s+d[0]/100 if d else s+x['offsets']['from']/1000)-a,2),end=' | '); break
    print()
y,sr=load('audio/clip.wav'); D=stft(y); H,Q=hpss(D); f=np.fft.rfftfreq(2048,1/sr); t=np.arange(D.shape[1])*512/sr
print('drum hits',[round(x,2) for x in drums(D,Q,f,t)]); print('voice starts',[round(x,2) for x in voice(H,f,t)])
B=json.load(open('audio/beats.json')); print('beat',B['period'],'s; bars',[round(k-a,2) for k in B['downbeats'] if a<=k<=b]); print('frames for start():',round((b-a)*30))
