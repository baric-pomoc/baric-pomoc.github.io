"""Narration -> wav/voice.wav + timing.json. Each scene starts at its storyboard time unless the read runs long."""
import numpy as np,json,os,sys,soundfile as sf,scipy.signal as sg
from script import *
from kokoro_onnx import Kokoro
SR=48000;M=os.environ['TD_MODELS'];O=os.environ['WP_OUT'];os.makedirs(O,exist_ok=True)
k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin')
ST=.62*k.get_voice_style('am_michael')+.38*k.get_voice_style('am_onyx');P=.95
cache={}
def say(t,sp):
    q=t
    for a,b in SAY.items(): q=q.replace(a,b)
    a,sr=k.create(q,voice=ST.astype(np.float32),speed=sp/P,lang='en-us');a=sg.resample_poly(a,round(SR/P/100),sr//100)
    e=np.convolve(np.abs(a),np.ones(480)/480,'same');i=np.where(e>e.max()*.015)[0];a=a[max(i[0]-960,0):i[-1]+2400];a[:480]*=np.linspace(0,1,480);a[-1200:]*=np.linspace(1,0,1200);return a
GAP,PAR,LEAD,TAIL=.42,.80,.55,.70
t=0;out=[];T=[]
for name,s0,s1,L in SCENES:
    clips=[(x,None if x=='|' else say(x,.93)) for x in L];talk=sum(len(a)/SR for _,a in clips if a is not None)
    lead=.35 if name=='hook' else LEAD+(1.1 if name[0]=='s' and name[1:].isdigit() else 0)
    np_=sum(x=='|' for x in L);ns=len(L)-np_
    base=lead+talk+(ns-1-np_)*GAP+np_*PAR+TAIL;room=(s1-s0)-base
    g=float(np.clip(1+room/((ns-1-np_)*GAP+np_*PAR),.75,1.6))
    st=t;c=st+lead;sent=[]
    for i,(x,a) in enumerate(clips):
        if a is None: c+=(PAR-GAP)*g;continue
        out.append((c,a));sent.append(dict(t0=round(c,3),t1=round(c+len(a)/SR,3),text=SHOW.get(x,x)));c+=len(a)/SR+GAP*g
    end=c-GAP*g+TAIL;t=max(end,st+min(s1-s0,end-st+1.0)) if name!='final' else end+5.0
    T.append(dict(name=name,t0=round(st,3),t1=round(t,3),sent=sent));print(name,round(st,1),round(t,1),'brief',s0,s1,'talk',round(talk,1),'gap x',round(g,2),flush=True)
N=int(t*SR);v=np.zeros(N)
for c,a in out: i=int(c*SR);v[i:i+len(a)]+=a
# gentle broadcast chain: low cut, warmth, presence, compression
v=sg.sosfilt(sg.butter(2,65,'hp',fs=SR,output='sos'),v);b=sg.sosfilt(sg.butter(1,[95,210],'bp',fs=SR,output='sos'),v);p=sg.sosfilt(sg.butter(1,[2600,5200],'bp',fs=SR,output='sos'),v);v=v+.28*b+.16*p
e=np.sqrt(np.maximum(sg.fftconvolve(v*v,np.ones(2400)/2400,'same'),1e-9));th=.09;v*=np.where(e>th,(e/th)**-.35,1);v*=.80/np.abs(v).max()
sf.write(f'{O}/voiceover.wav',v,SR,subtype='PCM_24');json.dump(T,open(f'{O}/timing.json','w'),indent=1);print('total',t,'words',sum(len(x.split()) for s in SCENES for x in s[3]))
