"""Original score + sound design, then the mix. Piano, deep bass, warm pads, soft pulse; one intensity per section."""
import numpy as np,scipy.signal as sg,soundfile as sf,os,plan
SR=48000;O=os.environ['WP_OUT'];N=int(plan.TOTAL*SR);r=np.random.default_rng(7);L=np.zeros((N+SR*8,2));DRY=np.zeros((N+SR*8,2))
f=lambda m:440*2**((m-69)/12)
def put(b,x,t,g=1.,pan=0.):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.41;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.41
_c={}
def piano(m,v):
    k=(m,round(v,1))
    if k in _c: return _c[k]
    f0=f(m);T=min(6.5,9-(m-36)*.09);t=np.arange(int(T*SR))/SR;y=0;B=.00035*2**((m-60)/14)
    for n in range(1,15):
        fn=n*f0*np.sqrt(1+B*n*n)
        if fn>7500: break
        a=n**(-1.25-.5*(1-v))*(abs(np.sin(np.pi*n*.13))+.12);d=.42+.16*n+(m-48)*.012;y=y+a*(.75*np.exp(-t*d)+.25*np.exp(-t*d*.3))*(np.sin(2*np.pi*fn*t+n)+.6*np.sin(2*np.pi*fn*1.0006*t+n*2))
    h=sg.lfilter(*sg.butter(2,[180/24000,1400/24000],'band'),r.normal(0,1,len(t)))*np.exp(-t*55)*.5;y=(y+h*v)*(1-np.exp(-t*500));y[-4800:]*=np.linspace(1,0,4800);_c[k]=y/np.abs(y).max()*v;return _c[k]
def pad(ms,T,bright=1.):
    n=int(T*SR);t=np.arange(n)/SR;o=np.zeros((n,2))
    for m in ms:
        for ch in(0,1):
            for d in(-.09,.02,.08): p=r.uniform(0,6.28);q=f(m+d*(1 if ch else -1));o[:,ch]+=sum(np.sin(2*np.pi*q*k*t+p*k)/k**(2.1-.4*bright) for k in range(1,6))
    a=int(min(2.2,T*.35)*SR);e=np.ones(n);e[:a]=np.sin(np.linspace(0,np.pi/2,a))**2;e[-a:]*=np.cos(np.linspace(0,np.pi/2,a))**2;return o*e[:,None]*(1+.12*np.sin(2*np.pi*.17*t))[:,None]/len(ms)/4
BPM=72.;Bt=60/BPM;BAR=4*Bt
PRG=dict(a=[(38,(62,65,69,72)),(34,(58,62,65,69)),(41,(60,65,69,72)),(36,(60,64,67,74))],b=[(43,(58,62,65,70)),(38,(57,62,65,69)),(34,(58,62,65,72)),(36,(55,60,64,67))],c=[(41,(60,65,69,76)),(36,(60,64,67,74)),(38,(62,65,69,72)),(34,(58,62,65,74))])
# section: progression, piano density, pulse, bass, pad brightness
SEC=dict(hook=('a',.6,.35,.7,.8),value=('b',.45,.0,.5,.6),s1=('a',.7,.45,.7,.8),s2=('b',.6,.8,.8,.9),s3=('a',.75,.65,.75,.9),s4=('c',.85,.6,.8,1.),s5=('b',.55,.15,.6,.7),combine=('c',.95,.85,.95,1.1),final=('c',.7,.0,.7,1.))
P=np.zeros((N+SR*8,2))
for name,s in plan.TM.items():
    pr,pd,pu,ba,br=SEC[name];t0=s['t0'];T=s['t1']-t0;nb=max(1,round(T/BAR));bar=T/nb;b=bar/4;pg=PRG[pr]
    for i in range(nb):
        t=t0+i*bar;u=i/max(nb-1,1);k=.75+.35*u if name!='final' else .9;root,ch=pg[i%4];last=name=='final' and i>=nb-3
        if last: root,ch=[(34,(58,62,65,69)),(36,(60,64,67,72)),(41,(60,65,69,72))][i-(nb-3)]
        y=pad([root+12,*ch],bar+2.6,br);j=int(max(t-.4,0)*SR);y=y[:len(P)-j];P[j:j+len(y)]+=y*.40*k
        tt=np.arange(int((bar+.5)*SR))/SR;q=f(root);w=(np.sin(2*np.pi*q*tt)+.35*np.sin(4*np.pi*q*tt)+.12*np.sin(6*np.pi*q*tt))*np.minimum(tt/.09,1)*np.exp(-tt*.32)*np.minimum((bar+.5-tt)/.4,1);put(DRY,w,t,.20*ba*k)
        put(L,piano(root+12,.55),t+.004,.17*pd,-.15)
        pat=[(0,0),(1,2),(1.5,1),(2.5,3),(3,2)] if pd>.65 else [(0,2),(1.5,1),(3,3)]
        for bt,n in pat:
            if r.random()<.90: put(L,piano(ch[n]+(12 if (i%4==3 and bt>2) else 0),float(np.clip(.45+.25*pd*k+r.normal(0,.05),.3,.9))),t+bt*b+r.normal(0,.008),.15*pd,.25*(n-1.5)/1.5)
        if pu:
            for e in range(8):
                tt=np.arange(int(.22*SR))/SR;q=f(ch[(e*3)%4]-12);w=sg.lfilter(*sg.butter(1,900/24000),sg.square(2*np.pi*q*tt)*.4+np.sin(2*np.pi*q*tt))*np.exp(-tt*17)*np.minimum(tt/.004,1);put(L,w,t+e*b/2,.050*pu*k*(1 if e%2==0 else .6),.5*(-1)**e)
            for e in(0,2): tt=np.arange(int(.35*SR))/SR;put(DRY,np.sin(2*np.pi*(44*tt+3.2*(1-np.exp(-tt*28))))*np.exp(-tt*11),t+e*b,.17*pu*k)
            if pu>.5: [put(DRY,sg.lfilter(*sg.butter(2,6500/24000,'high'),r.normal(0,1,2600))*np.exp(-np.arange(2600)/500),t+(e+.5)*b,.016*pu,.3) for e in range(4)]
print('notes ok',flush=True)
def ir(T,d): n=int(T*SR);t=np.arange(n)/SR;x=r.normal(0,1,(n,2))*np.exp(-t*d)[:,None]*np.minimum(t/.012,1)[:,None];return sg.sosfilt(sg.butter(1,[180,5200],'bp',fs=SR,output='sos'),x,axis=0)
R_=ir(3.4,1.9);R_/=np.sqrt((R_**2).sum(0));wet=np.stack([sg.fftconvolve(L[:,c]+.3*P[:,c],R_[:,c])[:len(L)] for c in(0,1)],1);M=L+.42*wet+P*.55+DRY
# sound design: soft whoosh on section cards, low hit on titles
FX=np.zeros_like(L);pan=0
def whoosh(T=.9): n=int(T*SR);u=np.linspace(0,1,n);x=r.normal(0,1,n);y=np.zeros(n);z=sg.sosfilt(sg.butter(2,[300,1400],'bp',fs=SR,output='sos'),x)*(1-u)+sg.sosfilt(sg.butter(2,[900,4200],'bp',fs=SR,output='sos'),x)*u;return z*np.sin(np.pi*u**1.6)**2
def hit(): t=np.arange(int(2.4*SR))/SR;return np.sin(2*np.pi*(36*t+5*(1-np.exp(-t*14))))*np.exp(-t*2.1)*np.minimum(t/.004,1)
def tick(): t=np.arange(int(.05*SR))/SR;return np.sin(2*np.pi*1900*t)*np.exp(-t*130)
for c in plan.cuts():
    if c['name'].startswith('card') or c['name'] in('title','solveit','trust','lpbi','logo','earnsave','fuse'): put(FX,whoosh(),c['t0']-.55,.16);put(FX,hit(),c['t0']+.12,.30)
    elif c['kind']=='m': put(FX,whoosh(.6),c['t0']-.38,.055,.4*(-1)**int(c['t0']))
    if c['name'] in('h_office','v_build','s2_ai','s4_edit','c_analyse','f_desk','h_apartment'):
        t=c['t0']+.2
        while t<c['t1']-.2: put(FX,tick()*r.uniform(.5,1),t,.014,r.uniform(-.2,.2));t+=r.choice([.09,.13,.17,.45],p=[.35,.3,.25,.1])
FX+=.35*np.stack([sg.fftconvolve(FX[:,c],R_[:,c])[:len(L)] for c in(0,1)],1)
M=M[:N];FX=FX[:N];M/=np.sqrt((M**2).mean());v,_=sf.read(O+'/voiceover.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N]
e=np.sqrt(np.maximum(sg.fftconvolve(v*v,np.ones(9600)/9600,'same'),1e-10));sp=(e>.012).astype(float);n=int(.45*SR);sp=np.clip(sg.fftconvolve(sp,np.hanning(n)/np.hanning(n).sum(),'same')*1.3,0,1)
vr=np.sqrt((v[e>.03]**2).mean());g=vr*10**(-14/20)*(1-sp)+vr*10**(-20.5/20)*sp
fade=np.ones(N);fade[:SR]=np.linspace(0,1,SR);k=int(4.2*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**2
mus=M*g[:,None]*fade[:,None];sf.write(O+'/music.wav',np.clip(M*.09*fade[:,None],-1,1),SR);mix=mus+FX*fade[:,None]*.75*(1-.35*sp)[:,None]+v[:,None]
sg_=sg.fftconvolve(v,R_[:24000,0]*np.exp(-np.arange(24000)/4000))[:N]*.05;mix+=sg_[:,None];mix*=.89/np.abs(mix).max();sf.write(O+'/mix.wav',mix,SR,subtype='PCM_24')
q=sp>.9;print('voice/music dB under speech',round(20*np.log10(vr/np.sqrt((mus[q]**2).mean())),1),'len',len(mix)/SR)
