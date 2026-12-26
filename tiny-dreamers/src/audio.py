"""Voices (Kokoro neural TTS, en-US, formant-raised to child voices), foley, music, lip-sync tracks."""
import numpy as np,json,sys,os,scipy.signal as sg,soundfile as sf
from story import *
SR=48000;R=os.environ.get('TD_MODELS','models');OUT=os.environ.get('TD_OUT','out')
rng=np.random.default_rng(7)
V=dict(mira=('af_heart',1.17),theo=('af_nova',1.24),pogo=('am_puck',1.52))
VOWEL={}
for ch,v in {'ɑ':(.9,0,0),'æ':(.9,.6,0),'ʌ':(.7,0,0),'ə':(.45,0,0),'ɚ':(.4,0,.4),'ɔ':(.8,0,.6),'O':(.65,0,.8),'A':(.65,.6,0),'I':(.85,.3,0),'W':(.85,0,.5),'Y':(.7,0,.6),'ɛ':(.65,.4,0),'ɜ':(.45,0,.5),'i':(.35,.9,0),'ɪ':(.4,.5,0),'u':(.35,0,1),'ʊ':(.4,0,.7),'o':(.6,0,.8),'e':(.6,.5,0),'a':(.9,.2,0),'ᵊ':(.3,0,0)}.items(): VOWEL[ch]=v
CONS={'m':(0,0,0),'b':(0,0,0),'p':(0,0,0),'w':(.2,0,1),'f':(.1,.2,0),'v':(.1,.2,0),'ɹ':(.25,0,.5),'l':(.35,.2,0),'ð':(.25,.1,0),'θ':(.25,.1,0),'s':(.15,.5,0),'z':(.15,.5,0),'t':(.2,.3,0),'d':(.2,.3,0),'n':(.2,.2,0),'k':(.3,.1,0),'ɡ':(.3,.1,0),'ʃ':(.2,0,.6),'h':(.4,0,0),'ʧ':(.2,0,.5),'j':(.2,.5,0),'ŋ':(.25,.1,0),'ɾ':(.25,.2,0),'ʤ':(.2,0,.5)}
def env_of(a,w=.012):
    n=int(SR*w);return np.sqrt(np.maximum(sg.fftconvolve(a*a,np.ones(n)/n,'same'),0))
def tts(k,text,who,maxl):
    voice,p=V[who]
    text=text.replace('MOO','moo').replace('COW','cow');ph=k.tokenizer.phonemize(text,'en-us');sp=.95
    for _ in range(6):
        a,sr=k.create(text,voice=voice,speed=sp/p if sp/p>.5 else .5,lang='en-us');L=len(a)/sr/p
        if L<=maxl or sp>1.9: break
        sp*=min(max(L/maxl,1.03),1.3)
    a=sg.resample_poly(a,round(SR/p/100),sr//100);a=a-a.mean()
    e=env_of(a);i=np.where(e>e.max()*.02)[0];a=a[max(i[0]-400,0):i[-1]+1500];f=600;a[:200]*=np.linspace(0,1,200);a[-f:]*=np.linspace(1,0,f)
    a=sg.sosfiltfilt(sg.butter(2,110,'hp',fs=SR,output='sos'),a);a=a/np.sqrt(np.mean(a[env_of(a)>.05*env_of(a).max()]**2))*.13
    return np.tanh(a*1.4)/1.4*1.0,ph
def visemes(a,ph):
    """phoneme sequence spread over voiced time, opened by the real loudness envelope"""
    seq=[(VOWEL.get(c) or CONS.get(c),(1.7 if c in VOWEL else .8)) for c in ph if c in VOWEL or c in CONS or c in ',!?.' ] ;seq=[(x or (0,0,0),w) for x,w in seq]
    if not seq: seq=[((.5,0,0),1)]
    e=env_of(a,.03);e=e/np.percentile(e,95);act=np.cumsum(np.clip(e,0,1)**.5+.03);act/=act[-1];b=np.cumsum([w for _,w in seq]);b=b/b[-1]
    n=int(len(a)/SR*FPS)+2;O=[]
    for f in range(n):
        i=min(int((f+.0)/FPS*SR),len(a)-1);x=seq[min(int(np.searchsorted(b,act[i])),len(seq)-1)][0];g=np.clip(e[i]*1.15,0,1)**.6;O.append((x[0]*g*1.1,x[1]*g,x[2]*min(g*1.4,1)))
    O=np.array(O);K_=np.array([.22,.56,.22]);return np.stack([np.convolve(O[:,j],K_,'same') for j in range(3)],1)
def formant(src,F,bw):
    o=0
    for (f,g),b in zip(F,bw): 
        r=np.exp(-np.pi*b/SR);a1=-2*r*np.cos(2*np.pi*f/SR);o=o+g*sg.lfilter([1-r],[1,a1,r*r],src)
    return o
def moo(L,f0=165,kid=1.,breath=.03,seed=0,vib=5.5):
    n=int(L*SR);t=np.arange(n)/SR;u=t/L;r=np.random.default_rng(seed)
    f=f0*np.interp(u,[0,.15,.6,1],[.80,1.04,1.0,.80])*(1+.012*np.sin(2*np.pi*vib*t)+.006*np.convolve(r.normal(size=n),np.ones(900)/30,'same'))
    ph=np.cumsum(f)/SR;s=2*(ph%1)-1;s=sg.lfilter([1],[1,-.90],s)*.12+breath*r.normal(size=n)*(.5+.5*s)
    m=np.interp(u,[0,.14,.26,1],[0,0,1,1])           # m -> oo
    M=formant(s,[(250*kid,1.),(900*kid,.10),(2200*kid,.02)],[70,160,300]);O=formant(s,[(360*kid,1.),(820*kid,.75),(2350*kid,.16),(3300*kid,.06)],[80,110,220,300])
    y=M*(1-m)*.8+O*m;y*=np.interp(u,[0,.06,.2,.75,1],[0,.6,1,.9,0]);return y/np.abs(y).max()*.42
def mooviz(L):
    n=int(L*FPS)+2;u=np.arange(n)/(L*FPS);j=np.interp(u,[0,.14,.28,.8,1],[0,0,.75,.7,0]);return np.stack([j,0*j,np.clip(j*1.4,0,1)],1)
# ---- instruments
def note(m): return 440*2**((m-69)/12)
def marimba(m,L=.9,v=1):
    t=np.arange(int(L*SR))/SR;f=note(m);return v*(np.sin(2*np.pi*f*t)*np.exp(-t*6)+.28*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*16)+.10*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*38))*np.minimum(t*900,1)
def bell(m,L=1.8,v=1):
    t=np.arange(int(L*SR))/SR;f=note(m);return v*sum(g*np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r,g,d in((1,.7,2.6),(2.0,.35,4),(3.01,.18,6),(5.4,.07,11)))*np.minimum(t*1200,1)
def pluck(m,L=1.1,v=1):
    f=note(m);n=int(SR/f);r=np.random.default_rng(m);b=np.convolve(r.uniform(-1,1,n+6),np.ones(7)/7,'valid');N=int(L*SR);x=np.zeros(N);x[:n]=b[:n]
    y=sg.lfilter([1],np.r_[1,np.zeros(n-2),-.497,-.497],x);return v*y*np.exp(-np.arange(N)/SR*1.8)*1.6
def pad(ms,L,v=1):
    t=np.arange(int(L*SR))/SR;y=0
    for m in ms:
        for d in(-.06,.05): f=note(m+d);y=y+np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t+1)
    return v*y/len(ms)/2*np.minimum(np.minimum(t/.5,1),np.maximum((L-t)/.6,0).clip(0,1))
def shaker(v=1): n=int(.06*SR);return v*sg.lfilter(*sg.butter(2,6000,'hp',fs=SR),rng.normal(size=n))*np.exp(-np.arange(n)/SR*70)
def sparkle(L=1.,v=1,lo=84):
    y=np.zeros(int((L+1)*SR));sc=[0,2,4,7,9,12,14,16,19,21,24]
    for i in range(int(L*16)): p=int(i/16*SR);b=bell(lo+sc[min(int(i/(L*16)*11),10)],.7,.16*(1-.4*i/(L*16)));y[p:p+len(b)]+=b
    return y*v
def rattle(L=.6):
    y=np.zeros(int((L+.2)*SR));r=np.random.default_rng(2)
    for i in range(int(L*15)):
        p=int((i/15+r.uniform(0,.02))*SR);n=int(.07*SR);t=np.arange(n)/SR;y[p:p+n]+=(np.sin(2*np.pi*r.uniform(190,330)*t)*np.exp(-t*60)+.25*r.normal(size=n)*np.exp(-t*140))*r.uniform(.5,1)*np.sin(np.pi*(i+.5)/(L*15))
    return y*.35
def boing(L=.5,f=220,up=1.9): t=np.arange(int(L*SR))/SR;return np.sin(2*np.pi*np.cumsum(f*(1+(up-1)*(t/L)+.10*np.sin(2*np.pi*13*t)*np.exp(-t*4)))/SR)*np.exp(-t*6)*np.minimum(t*200,1)*.35
def whoosh(L=.5,v=1):
    n=int(L*SR);x=rng.normal(size=n);u=np.linspace(0,1,n);y=sg.sosfilt(sg.butter(2,[500,2600],'bp',fs=SR,output='sos'),x);return v*y*np.sin(np.pi*u)**2*.16
def thud(v=1): t=np.arange(int(.16*SR))/SR;return v*np.sin(2*np.pi*(95*t-120*t*t))*np.exp(-t*30)*.4
def creak(L=.8):
    t=np.arange(int(L*SR))/SR;f=np.interp(t/L,[0,.5,1],[210,330,270]);p=np.cumsum(f/9)/SR;s=(p%1<.12)*1.;return formant(s*(1+.3*rng.normal(size=len(t))),[(520,1.),(1150,.6),(2100,.2)],[60,90,160])*np.sin(np.pi*t/L)*1.2
def birds(L=.5,f=3400): t=np.arange(int(L*SR))/SR;return np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*11*t))/SR)*np.clip(np.sin(2*np.pi*5.5*t),0,1)**2*np.exp(-t*3)*.05

def add(b,a,t,g=1.,pan=0.):
    i=int(round(t*SR));n=min(len(a),b.shape[0]-i)
    if n<=0: return
    l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414;b[i:i+n,0]+=a[:n]*g*l;b[i:i+n,1]+=a[:n]*g*r
def music(ep):
    N=int(DUR*SR);b=np.zeros((N,2));C=[(48,(60,64,67,72)),(45,(57,60,64,69)),(41,(57,60,65,69)),(43,(59,62,67,71))]
    beat=.5   # 120 bpm; bar = 2 s
    mel={1:[(0,79),(.5,76),(1,72),(1.5,76),(2,81),(2.5,76),(3,79),(4,77),(4.5,81),(5,84),(5.5,81),(6,83),(6.5,79),(7,74)],2:[(0,72),(.5,76),(1,79),(1.5,84),(2,83),(2.5,79),(3,76),(4,81),(4.5,77),(5,72),(5.5,77),(6,79),(6.5,83),(7,86)]}[ep]
    def full(t0,t1,v=1,lead=True):
        t=t0;i=0
        while t<t1-.01:
            bass,ch=C[int(i//4)%4]
            if i%2==0: add(b,pluck(bass+(7 if i%4==2 else 0),.9),t,.30*v)
            else:
                for j,m in enumerate(ch[:3]): add(b,pluck(m+0,.5),t+j*.012,.13*v,-.35)
            add(b,marimba(ch[(i*2)%4]+0),t,.15*v,.3);add(b,marimba(ch[(i*2+1)%4]),t+.25,.10*v,.3);add(b,shaker(),t+.25,.05*v,.5)
            t+=beat;i+=1
        if lead:
            for k in range(int((t1-t0)//8)+1):
                for (d,m) in mel:
                    if t0+k*8+d<t1-.2: add(b,bell(m,1.2),t0+k*8+d,.11*v,.15)
    def myst(t0,t1,v=1):
        t=t0;i=0;s=[57,60,64,60,58,61,64,61]
        while t<t1-.01: add(b,marimba(s[i%8],.6),t,.16*v,-.2 if i%2 else .2);t+=.5;i+=1
        add(b,pad((57,64,69),t1-t0+.3),t0,.045*v)
    if ep==1:
        full(0,1.0,.8,False);add(b,bell(79),0,.12);add(b,bell(84),.5,.10);myst(1.0,6.0);full(6,12,.62,True)
        add(b,pad((60,67,74),3.3,1),11.9,.05)
        for i,t in enumerate(np.arange(12,15,.5)): add(b,marimba((67,67)[i%2],.4),t,.05)
        for i,m in enumerate((67,69,71,72,74,76)): add(b,marimba(m),15.0+i*.16,.12+.01*i)
        full(16,24,1.0);end=24.0
    else:
        full(0,5.4,.72);add(b,pad((60,64,71),1.6),5.3,.05);full(6.8,10.8,.75);add(b,pad((57,64,72),1.4),10.7,.05);full(12,16,.8);full(16,20,.85);full(20,24,1.0);end=24.0
    for i,m in enumerate((60,64,67,72,76,79,84)): add(b,bell(m,1.2),end+i*.045,.14);add(b,pluck(m-12,1.),end+i*.03,.12)
    add(b,pluck(36+12,1.),end,.35);return b
def reverb(x,L=.7,w=.12,seed=1):
    r=np.random.default_rng(seed);n=int(L*SR);h=r.normal(size=(n,2))*np.exp(-np.arange(n)/SR*8)[:,None];h=sg.lfilter(*sg.butter(1,4500,fs=SR),h,axis=0);h/=np.sqrt((h**2).sum(0));return x+w*np.stack([sg.fftconvolve(x[:,i],h[:,i])[:len(x)] for i in(0,1)],1)
def build(ep):
    from kokoro_onnx import Kokoro
    k=Kokoro(f'{R}/kokoro-v1.0.onnx',f'{R}/voices-v1.0.bin');N=int(DUR*SR);vo=np.zeros((N,2));fx=np.zeros((N,2));nf=int(DUR*FPS)
    tr={w:np.zeros((nf+40,3)) for w in('mira','theo','pogo','cow')}
    def lay(w,t,v): i=int(round(t*FPS));tr[w][i:i+len(v)]=np.maximum(tr[w][i:i+len(v)],v[:max(0,len(tr[w])-i)])
    pn=dict(mira=.12,theo=-.12,pogo=0);rep=[];ref=tts(k,"Hello there!",'mira',2)[0]
    for (t,w,tx,mx) in LINES[ep]:
        a,ph=tts(k,tx,w,mx);add(vo,a,t,1.15,pn[w]);lay(w,t,visemes(a,ph));rep.append((t,round(t+len(a)/SR,2),w,tx,ph))
    for (t,w,L) in MOOS[ep]:
        if w=='cow': a=moo(L,150 if t<10 else 185,1.05,.03);g=1.0 if t<21 else .35
        else: a=moo(L,dict(mira=300,theo=262,pogo=235)[w],dict(mira=1.45,theo=1.35,pogo=1.25)[w],.02,3,6.5);g=.9 if w=='pogo' and t<22 else .6
        add(vo if w!='cow' else fx,a,t,g,pn.get(w,0));lay(w,t,mooviz(L))
    for (t,L) in YAY[ep]:
        for w,d in(('mira',0),('theo',.03),('pogo',.05)): a,ph=tts(k,"Yay!",w,L);add(vo,a,t+d,.8,pn[w]);lay(w,t+d,visemes(a,ph))
    for (t,w,L) in LAUGH[ep]:
        a,ph=tts(k,"Ha ha ha!",w,L);add(vo,a,t,.65,pn[w]);lay(w,t,visemes(a,ph)*[1,1,.2]+[0,.3,0])
    if ep==1:
        for t,L in((.75,.5),(3.05,.7),(14.95,.35)): add(fx,rattle(L),t,.9)
        add(fx,whoosh(.7),.6,.8);add(fx,bell(69,1.2),.8,.10);add(fx,bell(70,1.2),1.0,.08)
        add(fx,boing(.5),4.12,.9);add(fx,thud(),4.62,.8)
        for i,t in enumerate((7.65,8.75,9.85)): add(fx,boing(.18,420+90*i,1.7),t-.05,.55);add(fx,bell(76+[0,2,4][i],.9),t,.12)
        add(fx,creak(.75),15.15,.35);add(fx,sparkle(1.0),15.5,.55);add(fx,sparkle(.7,1,79),17.2,.6)
        for i in range(4): add(fx,thud(),16.0+.18*i,.35)
        for t in(17.35,17.85,18.35): add(fx,boing(.22,300,1.6),t,.35)
        add(fx,boing(.35,260,1.5),20.95,.35);add(fx,sparkle(.9),24.0,.45)
    else:
        add(fx,sparkle(1.1),.05,.7);add(fx,sparkle(.6,1,88),5.6,.35)
        for t,ms in((7.55,(76,)),(13.05,(76,79)),(18.0,(76,79,84))):
            for i,m in enumerate(ms): add(fx,bell(m,1.8),t+.22*i,.34)
            add(fx,sparkle(.7),t+.1,.45);add(fx,whoosh(.7),t+.2,.7)
        add(fx,sparkle(.4,1,88),11.2,.35);add(fx,sparkle(.4,1,88),15.2,.35);add(fx,boing(.3,300,1.6),15.35,.45);add(fx,thud(),15.75,.4)
        for i,t in enumerate((20.2,20.68,21.1)): add(fx,bell(76+[0,3,8][i],1.4),t,.22)
        for t in(22.9,23.3,23.7): add(fx,boing(.2,320,1.5),t,.25)
        add(fx,sparkle(1.0),23.2,.65)
    for t,f in((.3,3500),(5.2,3900),(10.9,3300),(13.6,3700),(19.5,3600)): add(fx,birds(.6,f),t,.5,.6)
    mu=music(ep);act=sg.fftconvolve(np.abs(vo).sum(1),np.ones(9600)/9600,"same");duck=1-.55*np.clip(act/.05,0,1);duck=sg.fftconvolve(duck,np.ones(4800)/4800,"same");duck[:2400]=duck[2400]
    mix=reverb(vo,.4,.05)+reverb(fx,.8,.12)*.8+reverb(mu,.9,.15)*.72*duck[:,None]
    fo=int(.35*SR);mix[-fo:]*=np.linspace(1,0,fo)[:,None]**.7;mix=np.tanh(mix*1.25)/1.25;mix*=.84/np.abs(mix).max()
    os.makedirs(OUT,exist_ok=True);sf.write(f'{OUT}/ep{ep}.wav',mix,SR,subtype='PCM_24');json.dump({w:np.round(v[:nf],3).tolist() for w,v in tr.items()},open(f'{OUT}/lips{ep}.json','w'))
    for r in rep: print(*r)
    m=vo.sum(1);q=(mu*duck[:,None]*.72).sum(1);on=act>.03;print('voice/music dB during speech',round(20*np.log10(np.sqrt((m[on]**2).mean())/np.sqrt((q[on]**2).mean())),1),'len',len(mix)/SR)
    sf.write(f'{OUT}/vo{ep}.wav',vo.sum(1)/2,SR)
if __name__=='__main__': build(int(sys.argv[1]))
