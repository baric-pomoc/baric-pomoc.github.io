"""Soundtracks for episodes 3-6: voices, animal voices, foley, four different little scores."""
from audio import *
import audio
F=lambda n:int(n*SR)
def quack(L=.20,f0=420,seed=0,v=1):
    """soft duckling peep-quack: nasal formant buzz with a quick pitch drop"""
    n=F(L);t=np.arange(n)/SR;u=t/L;f=f0*np.interp(u,[0,.18,1],[.86,1.12,.74]);ph=np.cumsum(f)/SR;s=sg.lfilter([1],[1,-.8],2*(ph%1)-1)*.2+np.random.default_rng(seed).normal(size=n)*.025
    y=formant(s,[(1150,1.),(2300,.75),(3600,.30)],[130,200,320]);y*=np.interp(u,[0,.08,.55,1],[0,1,.8,0]);return y/np.abs(y).max()*.30*v
def peeps(n=2,f0=470,gap=.19,v=1,seed=0):
    y=np.zeros(F(gap*n+.3))
    for i in range(n): q=quack(.17,f0*(1+.05*(i%2)),seed+i);p=F(i*gap);y[p:p+len(q)]+=q
    return y*v
def meow(L=.75,f0=520):
    n=F(L);t=np.arange(n)/SR;u=t/L;f=f0*np.interp(u,[0,.25,.6,1],[.85,1.22,1.12,.72])*(1+.012*np.sin(2*np.pi*6.5*t));ph=np.cumsum(f)/SR;s=sg.lfilter([1],[1,-.92],2*(ph%1)-1)*.12+np.random.default_rng(1).normal(size=n)*.012
    i=formant(s,[(420,1.),(2500,.5),(3400,.15)],[90,180,300]);a=formant(s,[(980,1.),(1750,.7),(3100,.25)],[130,180,300]);o=formant(s,[(520,1.),(980,.5),(2900,.08)],[90,130,300])
    w=[np.interp(u,[0,.18,.35,1],[1,.7,0,0]),np.interp(u,[0,.18,.42,.75,1],[0,.3,1,.35,0]),np.interp(u,[.5,.8,1],[0,1,1])]
    norm=lambda x:x/np.abs(x).max();y=norm(i)*w[0]*.7+norm(a)*w[1]+norm(o)*w[2]*.8;y*=np.interp(u,[0,.10,.7,1],[0,1,.75,0]);return norm(y)*.34
def poptone(f=520,L=.12): t=np.arange(F(L))/SR;return np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/L))/SR)*np.exp(-t*26)*np.minimum(t*900,1)*.5
def wood(f=620,v=1): t=np.arange(F(.12))/SR;return v*(np.sin(2*np.pi*f*t)*np.exp(-t*55)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*90)+.12*rng.normal(size=len(t))*np.exp(-t*160))*.4
def slide(L=.7,a=900,b=260): t=np.arange(F(L))/SR;f=a*(b/a)**(t/L)*(1+.012*np.sin(2*np.pi*7*t));p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.2*np.sin(2*p))*np.minimum(np.minimum(t/.03,1),(L-t)/.08).clip(0,1)*.16
def step(v=1): n=F(.09);t=np.arange(n)/SR;return v*sg.lfilter(*sg.butter(2,900,fs=SR),rng.normal(size=n))*np.exp(-t*48)*.5
def cloth(v=1): return whoosh(.28,v*.8)
def slap(): n=F(.11);t=np.arange(n)/SR;return sg.sosfilt(sg.butter(2,[700,4200],'bp',fs=SR,output='sos'),rng.normal(size=n))*np.exp(-t*62)*.55
def water(T,v=1):
    n=F(T);r=np.random.default_rng(6);x=sg.sosfilt(sg.butter(2,[300,1500],'bp',fs=SR,output='sos'),r.normal(size=n));t=np.arange(n)/SR;x*=(.6+.4*np.sin(2*np.pi*.35*t))*.035
    for i in range(int(T*2.2)): p=int(r.uniform(0,n-9000));q=np.arange(5200)/SR;x[p:p+5200]+=np.sin(2*np.pi*np.cumsum(r.uniform(420,900)*(1+3.5*q))/SR)*np.exp(-q*48)*.035*r.uniform(.3,1)
    return x*v
CH={3:([(43,(59,62,67)),(48,(60,64,67)),(50,(57,62,66)),(43,(59,62,67))],[(0,79),(.5,83),(1,86),(1.5,83),(2,84),(3,83),(4,81),(4.5,78),(5,81),(5.5,86),(6,83),(7,79)]),
 4:([(41,(60,65,69)),(46,(58,62,65)),(48,(58,60,64)),(41,(60,65,69))],[(0,77),(.75,81),(1,84),(2,82),(2.5,79),(3,77),(4,76),(4.5,79),(5,82),(5.5,79),(6,81),(7,77)]),
 5:([(48,(60,64,67)),(45,(57,60,64)),(41,(57,60,65)),(43,(59,62,67))],[(0,76),(1,79),(2,72),(3,76),(4,77),(5,81),(6,79),(7,74)]),
 6:([(50,(62,66,69)),(47,(59,62,66)),(43,(59,62,67)),(45,(57,61,64))],[(0,78),(.5,81),(1,86),(2,83),(2.5,81),(3,78),(4,79),(5,83),(6,81),(6.5,78),(7,76)])}
def score(ep,D):
    b=np.zeros((F(D),2));C,mel=CH[ep]
    def full(t0,t1,v=1,lead=True,soft=False):
        t=t0;i=0
        while t<t1-.01:
            bass,ch=C[int(i//4)%4]
            if i%2==0: add(b,pluck(bass+(7 if i%4==2 else 0),.9),t,.30*v)
            elif not soft:
                for j,m in enumerate(ch): add(b,pluck(m,.5),t+j*.012,.13*v,-.35)
            add(b,marimba(ch[i%3]),t,.14*v,.3);add(b,marimba(ch[(i*2+1)%3]+12*(ep==5)),t+.25,.09*v,.3)
            if not soft: add(b,shaker(),t+.25,.05*v,.5);add(b,wood(900,.10*v),t+(.25 if ep==3 else 0),.4,-.4) if i%2 else None
            t+=.5;i+=1
        if lead:
            for k in range(int((t1-t0)//8)+1):
                for d,m in mel:
                    if t0+k*8+d<t1-.2: add(b,bell(m,1.2) if ep!=6 else marimba(m,.8),t0+k*8+d,.11*v,.15)
    def think(t0,t1,v=1,key=57):
        for i,t in enumerate(np.arange(t0,t1-.01,.5)): add(b,marimba(key+(0,7,3,7,0,8,3,7)[i%8]+12,.5),t,.09*v,.2*(-1)**i);add(b,wood(1200 if i%2 else 900,.35),t,.10*v)
        add(b,pad((key,key+7,key+10),t1-t0+.3),t0,.035*v)
    def sneak(t0,t1,v=1):
        for i,t in enumerate(np.arange(t0,t1-.01,.25)):
            m=(41,None,44,None,46,None,47,48,None,47,46,None,44,None,41,None)[i%16]
            if m: add(b,pluck(m+12,.35),t,.26*v);add(b,marimba(m+12,.35),t,.14*v)
    def fin(t):
        root=C[0][0]
        for i,k in enumerate((12,16,19,24,28,31,36)): add(b,bell(root+k,1.2),t+i*.05,.13);add(b,pluck(root+k-12,1.),t+i*.03,.11)
        add(b,pluck(root,1.),t,.35)
    if ep==3: full(1.5,7,.60);think(7,11,.9,55);full(11,13.4,.55,False,True);full(13.4,17,1.0);full(17,21.5,.85);fin(21.75)
    if ep==4: full(0,4,.85);sneak(4,8,1.);think(8.4,18,.8,53);full(19.0,22,.75);full(22,23.75,.95);fin(23.75)
    if ep==5: full(0,12,.52,True,True);full(12,13.35,.42,False,True);full(13.5,16,.85);full(16,20,.42,False,True);full(20,21,.95);fin(20.95)
    if ep==6:
        full(0,2.9,.72);add(b,pad((59,62,66),5.2),2.9,.06);[add(b,marimba(m,1.0),3.5+i*.5,.10) for i,m in enumerate((66,62,59,62,66,69,66,62,64))]
        sneak(8,11.2,.55);add(b,pad((62,66,69),5.),13,.055);full(13.5,18,.50,True,True);full(18,20.05,.62,False);full(20.05,23.7,1.0);fin(23.8)
    return b
def build(ep):
    from kokoro_onnx import Kokoro
    D=DURS[ep];k=Kokoro(f'{R}/kokoro-v1.0.onnx',f'{R}/voices-v1.0.bin');N=F(D);vo=np.zeros((N,2));fx=np.zeros((N,2));nf=round(D*FPS);tr={w:np.zeros((nf+60,3)) for w in('mira','theo','pogo','cow','duck')};pn=dict(mira=.14,theo=-.14,pogo=0)
    def lay(w,t,v): i=round(t*FPS);v=v[:len(tr[w])-i];tr[w][i:i+len(v)]=np.maximum(tr[w][i:i+len(v)],v)
    rep=[]
    for t,w,tx,mx in LINES[ep]:
        a,ph=tts(k,tx,w,mx,.84);add(vo,a,t,1.15,pn[w]);lay(w,t,visemes(a,ph));rep.append((t,round(t+len(a)/SR,2),mx,w,tx))
    def cow(t,L,g,f=185): a=moo(L,f,1.05,.03);add(fx,a,t,g);lay('cow',t,mooviz(L))
    def pmoo(t,L,g,f,rise=1): a=moo(L,f,1.25,.02,3,6.5);add(vo,a,t,g);lay('pogo',t,mooviz(L))
    A=lambda s,t,g=1.,p=0.:add(fx,s,t,g,p)
    def laugh(t,w,L):
        a,ph=tts(k,"Ha ha ha!",w,L);add(vo,a,t,.65,pn[w]);lay(w,t,visemes(a,ph)*[1,1,.2]+[0,.3,0])
    if ep==3:
        cow(.0,1.35,1.75,155);A(boing(.28,330,1.6),.36,.45);A(whoosh(.3),.42,.5);A(thud(),.72,.5)
        for i in range(4): A(step(),3.1+i*.27,.35,.3)
        for i,t in enumerate((3.38,4.70,5.88)): A(poptone(480+80*i),t,.55)
        A(peeps(2,440),4.12,.95,-.2);A(moo(.62,205,1.12,.03),5.22,.62);A(meow(.68),6.42,.85,.1)
        A(creak(1.0),11.15,.40);A(rattle(.5),11.0,.35)
        for i in range(5): A(step(),12.0+i*.23,.4)
        cow(13.05,.85,1.0);A(sparkle(1.0),13.45,.5)
        for t in(13.55,14.0,14.45): A(boing(.22,300,1.6),t,.30)
        A(sparkle(.6,1,79),14.95,.35);cow(16.55,.42,.45)
        pmoo(17.55,.62,.85,270);laugh(18.35,'theo',.8);laugh(18.42,'mira',.8);A(whoosh(.35),19.1,.5);pmoo(19.45,.85,1.25,215);A(moo(.5,190,1.05),20.3,.4);A(sparkle(1.),21.3,.55)
    if ep==4:
        A(thud(),.26,.9);A(wood(300),.26,.8);A(rattle(.25),.26,.30);A(cloth(),.0,.6)
        for t in(4.42,5.0): A(cloth(),t-.02,.45)
        A(slide(.55,300,760),5.55,.55);A(poptone(620),5.98,.9);A(slide(.6,880,300),6.05,.6);A(cloth(),6.3,.6);A(boing(.3,240,1.5),6.72,.35)
        A(slide(.45,520,240),8.45,.5)
        for i,t in enumerate((14.75,15.37,15.99,16.61)): A(bell(72+(0,2,4,5)[i],.8),t,.10)
        A(slide(.6,280,820),18.32,.55);A(poptone(560),18.93,1.1);A(sparkle(.9),18.97,.55);A(boing(.35,260,1.5),20.55,.4)
        laugh(21.0,'mira',.8);A(slide(.45,700,420),22.05,.35);A(thud(),22.60,.6);A(rattle(.2),22.6,.2);A(sparkle(.8),22.65,.5);A(sparkle(.9,1,79),23.5,.4)
    if ep==5:
        for t in(.12,.34): A(quack(.19,430),t,1.0,.2);lay('duck',t,mooviz(.19))
        A(boing(.25,320,1.6),.42,.32);A(peeps(2,440),2.45,.8)
        def wd(t0,t1,p): [A(step(),t,.22,p) for t in np.arange(t0,t1,.165)]
        for a in((0,1.0,.3),(3.0,3.95,-.4),(4.2,5.3,.2),(7.0,8.3,.2),(8.9,10.1,.3),(12.6,13.3,.4),(20.1,21.6,0)): wd(*a)
        for i,t in enumerate((4.45,5.75,8.6,10.45)): A(bell((72,74,76,77)[i],1.4),t-.04,.28);A(poptone(420+50*i),t-.05,.5);A(quack(.18,430+18*i,i),t+.62,.75,(-.5,-.25,0,.25)[i])
        A(slide(.35,350,560),12.1,.25);A(sparkle(1.3),13.42,.75);[A(bell(m,2.),13.45+i*.06,.22) for i,m in enumerate((79,84,88))]
        for t in(13.42,13.9,14.38): A(boing(.22,300,1.6),t,.3)
        A(peeps(3,450),14.95,.6)
        for i,t in enumerate((16.6,17.25,17.9,18.55,19.2)): A(bell((72,74,76,77,79)[i],1.3),t-.03,.24)
        A(sparkle(.6),19.55,.3);A(peeps(2,430),20.12,.6,-.3);A(peeps(3,480),21.3,.8,.2);A(sparkle(.8),20.3,.4)
    if ep==6:
        for t in np.arange(.2,1.5,.436): A(wood(560),t,.40);A(wood(660),t+.218,.35)
        for i in range(4): A(step(),.25+i*.29,.35,.4)
        A(cloth(),2.58,.8);A(wood(500),2.86,.5);A(boing(.22,230,1.3),2.95,.3)
        for i in range(3): A(step(),3.95+i*.28,.3,-.4)
        A(cloth(),8.3,.4);A(wood(560),9.24,.7);A(cloth(),9.7,.4);A(wood(680),10.59,.7);A(rattle(.75),10.6,.55);A(slide(.42,760,230),11.30,.75)
        for i,(t,f) in enumerate(((11.81,420),(11.94,520),(12.06,440),(12.20,560),(12.33,480))): A(wood(f),t,.75-.1*i,.2);A(thud(),t,.45-.07*i)
        A(cloth(),13.6,.4);A(wood(560),14.55,.3);A(bell(81,1.4),14.55,.12);A(cloth(),16.05,.5);A(sparkle(.7,1,88),16.75,.45);[A(bell(m,1.8),16.75+i*.12,.16) for i,m in enumerate((74,78,81))]
        A(wood(560),18.74,.7,.2);A(wood(620),19.14,.7,-.2);A(wood(760),19.99,.85);A(sparkle(1.2),20.1,.75)
        a,ph=tts(k,"Yay!",'mira',.7);add(vo,a,21.72-.0,.0);A(slap(),22.52,1.15);A(sparkle(.6),22.55,.5);A(sparkle(.9,1,79),23.6,.4)
    if ep!=6:
        for t,f in((.9,3500),(5.4,3900),(9.9,3300),(12.4,3700),(17.4,3600),(20.3,3450)): A(birds(.6,f),t,.45,.6)
        r=np.random.default_rng(9);am=sg.sosfilt(sg.butter(1,[300,1800],'bp',fs=SR,output='sos'),r.normal(size=N));add(fx,am*.006*(1+.5*np.sin(np.arange(N)/SR*.7)),0)
    if ep==5: add(fx,water(D),0,.9)
    mu=score(ep,D);act=sg.fftconvolve(np.abs(vo).sum(1),np.ones(9600)/9600,'same');duck=1-.60*np.clip(act/.05,0,1);duck=sg.fftconvolve(duck,np.ones(4800)/4800,'same');duck[:2400]=duck[2400];duck[-2400:]=duck[-2400]
    mix=reverb(vo,.4,.05)+reverb(fx,.8,.10)*.85+reverb(mu,.9,.15)*.70*duck[:,None];fo=F(.30);mix[-fo:]*=np.linspace(1,0,fo)[:,None]**.7;mix=np.tanh(mix*1.25)/1.25;mix*=.84/np.abs(mix).max()
    os.makedirs(OUT,exist_ok=True);sf.write(f'{OUT}/ep{ep}.wav',mix,SR,subtype='PCM_24');json.dump({w:np.round(v[:nf],3).tolist() for w,v in tr.items()},open(f'{OUT}/lips{ep}.json','w'));json.dump([[r[0],r[1],r[3],r[4]] for r in rep],open(f'{OUT}/subs{ep}.json','w'))
    print('EP',ep,'len',len(mix)/SR)
    for i,r in enumerate(rep): print(*r,'  <-- LONG' if r[1]-r[0]>r[2]+.08 else '','<-- OVERLAP' if i+1<len(rep) and rep[i+1][0]<r[1] else '')
    m=vo.sum(1);q=(mu*duck[:,None]*.70).sum(1);on=act>.03;print(' voice over music dB',round(20*np.log10(np.sqrt((m[on]**2).mean())/np.sqrt((q[on]**2).mean())),1))
if __name__=='__main__':
    for e in sys.argv[1:]: build(int(e))
