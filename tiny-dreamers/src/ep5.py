"""Can you count to five?  (pond, counting)"""
from act import *
from ep1 import vis,mix
import worlds
X5=np.linspace(-.43,.43,5);DY=-.46;SC=.45
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(5,cam);s.g=worlds.Pond();s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();d=animals.Duckling();d.name='Duck1';s.D=[d]+[animals.clone(d,'Duck%d'%i) for i in range(2,6)];s.sp=Sparks(60)
    def tag(s,i,n,t,t0,t1,big=0):
        """number floating above duck i (drawn in post, so it is always crisp)"""
        if t0<=t<=t1: L=s.D[i].root.location;x,y,z=s.proj((L.x,L.y,L.z+.62*SC+.115));s.meta.setdefault('tag',[]).append((n,x,y,t0,t1,big))
    def duck(s,i,t,p,yaw,look,mv=0,hop=0,quack=0,flap=0,**k):
        w=waddle(t*3.1+i*.37,mv);w['z']+=.09*hop;fl=.45*abs(math.sin(t*17+i))*max(flap,hop);s.pet(s.D[i],t,p,yaw,look,scale=SC,wag=.5,wagf=11,ears=fl+.04,jaw=.75*quack,tongue=0,smile=.6,squash=-.08*hop+.02*math.sin(t*5+i),tilt=.06*math.sin(t*1.7+i*2),**{**w,**k})
    def frame(s,t):
        s.meta={};s.g.animate(t);s.sp.off();th,mi,po,cam=s.th,s.mi,s.po,s.cam;V=np.array((0,-5,1.0));CV=np.array((0,-5,.7))
        for d in s.D: d.root.location=(0,-60,0)
        slot=lambda i:np.array((X5[i],DY))
        def walkin(i,t0,t1,a,b):
            """travel a->b with a real waddle, then turn to camera"""
            u=np.clip((t-t0)/(t1-t0),0,1);e=u*u*(3-2*u)*.35+u*.65;p=mixv(a,b,e);d=np.asarray(b)-np.asarray(a);yw=math.atan2(d[0],-d[1]);tn=sm((t-t1+.12)/.35);return p,yw*(1-tn),(1-sm((t-t1+.05)/.2)) if t>t0 else 0,tn
        Q=lambda a,b=None:max(bump_(t,a,a+.16),bump_(t,a+.22,a+.38))
        if t<3:                                    # 1 hook
            p,yw,mv,tn=walkin(0,-1.0,1.05,(.98,-.40),(.17,-.42));s.duck(0,t,p,yw,mixv((p[0]-1,p[1],.3),(-.20,-.2,.62),tn),mv,hop=bump_(t,2.45,2.75),quack=max(Q(.12),Q(2.45)),flap=bump_(t,2.3,3.0))
            sp_=sm((t-.38)/.2);cr=sm((t-1.1)/.5);J=bump_(t,.40,.68);s.pet(po,t,(-.23,-.16),K(t,(0,.15),(.55,.62)),mixv((.3,-2.5,.6),(p[0],p[1],.22),sp_),wag=.35+.5*cr,wagf=13,ears=.85*pop(t,.38,.4)-.25*cr,wideeye=1.0*sp_*(1-.5*cr),brow=1.2,smile=.4+.6*cr,jaw=.35*sp_*(1-cr),z=.09*J,squash=-.05*J,pitch=.10*cr,tilt=.14*cr,legs=(-.4*J,-.4*J,.4*J,.4*J))
            vis(th,False);vis(mi,False);u=sm(t/3);aim(cam,mixv((.0,-3.9,.95),(-.02,-3.35,.86),u),mixv((.0,0,.60),(-.02,0,.52),u),28,fstop=3.0,focus=(-.1,-.35,.4))
        elif t<20:                                 # 2-5 counting
            G=[]                                   # (duck, arrives)
            p,yw,mv,tn=walkin(0,2.6,4.0,(.05,DY+.03),slot(0));G.append((0,p,yw,mv,tn))
            p,yw,mv,tn=walkin(1,3.0,5.35,(1.02,DY+.02),slot(1));G.append((1,p,yw,mv,tn))
            if t>=7: p,yw,mv,tn=walkin(2,7.0,8.4,(.98,DY-.03),slot(2));G.append((2,p,yw,mv,tn))
            if t>=8.7: p,yw,mv,tn=walkin(3,8.9,10.2,(1.02,DY+.03),slot(3));G.append((3,p,yw,mv,tn))
            if t>=12: p,yw,mv,tn=walkin(4,12.55,13.35,(.64,.10),slot(4));G.append((4,p,yw,mv,tn))
            say=[4.45,5.75,8.6,10.45,13.45];cnt=[16.6,17.25,17.9,18.55,19.2]
            for i,p,yw,mv,tn in G:
                h=max(bump_(t,say[i],say[i]+.36),bump_(t,cnt[i],cnt[i]+.34));pk=.16*bump_(t,12.0,12.6) if i==4 else 0
                s.duck(i,t,(p[0]-pk*.8,p[1]),yw,mixv((p[0]+3*math.sin(yw),p[1]-3*math.cos(yw),.25),mixv(CV,(0,.1,.75),.25*math.sin(t*.9+i)**2*(t<16)),tn),mv,hop=h,quack=max(Q(say[i]+.42),bump_(t,cnt[i]+.02,cnt[i]+.3)*.5),flap=h)
                s.tag(i,str(i+1),t,say[i],{0:6.92,1:6.92,2:11.92,3:11.92,4:15.92}[i],1 if i==4 else 0)
                if i<2 and 7<=t<12 or i<4 and 12<=t<16: s.tag(i,str(i+1),t,7.0 if i<2 and t<12 else 12.0,11.92 if t<12 else 15.92,2)
                s.tag(i,str(i+1),t,cnt[i],19.96,1 if i==4 else 0)
            act_=lambda L,d=0:[k for k,a in enumerate(L) if t>=a-d]
            tl=(-.42,.32);ml=(.42,.32);pg=(0,.16)
            new=G[-1][1];nx=np.array((new[0],new[1],.25))
            if t>=16: k=max(len(act_(cnt,.14))-1,0);f=np.array((X5[k],DY,.24));k0=max(k-1,0);f=mixv((X5[k0],DY,.24),f,sm((t-cnt[k]+.14)/.2)) if t>16.4 else f;nx=f
            elif t<7: k=len(act_(say[:2],.15));nx=mixv((G[0][1][0],DY,.25),(G[1][1][0],DY,.25),sm((t-5.4)/.25))
            talk5=sm((t-16.25)/.25)*(1-sm((t-19.85)/.12));pT=max(sm((t-4.15)/.25)*(1-sm((t-6.6)/.25)),talk5);cele=bump_(t,13.5,15.6)**.5 if 13.5<t<15.6 else 0;yj=.05*max(bump_(t,13.6,13.95),bump_(t,14.05,14.4))
            s.kid(th,t,tl,.28,mixv(nx,V,sm((t-15.8)/.2)*(1-sm((t-16.3)/.15))),smile=.9,brow=.6+.3*pT,lean=.12*pT+.03,nod=.05*max([bump_(t,a,a+.3) for a in cnt+say[:2]]),z=yj,hands=[mixv(rest(-1),(-.19,-.09,.79),cele),mixv(mixv(rest(1),toward(tl,.28,1,nx,.205),pT),(.19,-.09,.79),cele)],hk=('fist' if cele>.4 else 'relax','point' if pT>.35 else 'fist' if cele>.4 else 'relax'),palm=((.2,1,0) if cele>.4 else None,(0,0,-1) if pT>.35 else(-.2,1,0) if cele>.4 else None),pole=[(-.8,.2,-.9),(.8,.2,-.9) if cele>.4 else None])
            if t<7: vis(mi,False)
            else:
                pM=sm((t-8.3)/.25)*(1-sm((t-11.6)/.25));cM=13.7<t<15.6;C=clap(t) if cM else dict(hands=[mixv(rest(-1),toward(ml,-.28,-1,nx,.205),pM),None],hk=('point' if pM>.35 else 'relax','relax'),palm=((0,0,-1) if pM>.35 else None,None));s.kid(mi,t,ml,-.28,mixv(nx,V,.75*bump_(t,11.2,12.2)),smile=.95,brow=.6+.3*pM,lean=.03+.11*pM,nod=.05*max(bump_(t,8.6,8.95),bump_(t,10.45,10.8)),z=yj,tilt=.05,**C)
            H=max([bump_(t,a,a+.42) for a in(13.42,13.9,14.38)]);cf=bump_(t,9.0,11.9) if t<12 else 0;s.pet(po,t,pg,0,mixv(nx,V,sm((t-13.4)/.2)*(1-sm((t-15.4)/.3))) if t>12 else nx,wag=.8,wagf=13,ears=.25+.6*H+.4*bump_(t,12.2,13.2),wideeye=.5+.5*bump_(t,12.1,13.4),brow=.9,smile=1,jaw=.35+.3*H,tongue=.7,z=.24*H,squash=-.07*H+.05*bump_(t,13.26,13.42),legs=(-.5*H,-.5*H,.5*H,.5*H),tilt=.14*math.sin(t*2.0)*(.4+cf))
            if 13<t<15.5: s.sp.burst(t,13.5,(X5[4]-.04,DY,.50),1.6,.62,.030,0,40)
            A=((0,-4.5,1.08),(0,0,.66),29)
            if t<7: u=sm((t-3)/3.5);aim(cam,mixv((-.03,-4.45,1.10),(-.05,-4.15,1.04),u),(-.05,0,.66),28.5,fstop=3.6,focus=(-.2,-.3,.4))
            elif t<12: aim(cam,mixv((0,-4.5,1.12),A[0],sm((t-7)/3)),A[1],29,fstop=4,focus=(0,-.3,.4))
            elif t<16: u=sm((t-12)/1.0)*(1-sm((t-13.1)/.8));aim(cam,mixv(A[0],(.05,-4.35,1.03),u),mixv(A[1],(.04,0,.62),u),mix(29,28.5,u),fstop=4,focus=(0,-.3,.4))
            else: aim(cam,(0,-4.5,1.10),(0,0,.66),29,fstop=5,focus=(0,-.35,.4))
        else:                                      # 6 fun ending - all five always in frame
            W=((-.03,-.16),(.04,.17),(-.05,-.17),(-.04,.17),(.03,-.16));u=(t-20)/2
            for i in range(5):
                d=np.array(W[i]);e=sm((t-20.05-.05*i)/1.75);p=slot(i)+d*e+np.array((.03*math.sin(t*3+i),0))*e;yw=math.atan2(d[0],-d[1]);yw=float(np.clip(yw,-1.9,1.9))*sm((t-20.05-.05*i)/.3);s.duck(i,t,p,yw,(p[0]+2*math.sin(yw*.6),p[1]-2*math.cos(yw*.6),.4),.95*sm((t-20.05-.05*i)/.2),quack=Q(21.45+.05*i) if i in(1,3) else 0,flap=.35*(i%2))
            lk=np.array((.7*math.sin(t*6.5),-.8,.25));en=sm((t-21.15)/.25);s.pet(po,t,(0,.16),0,mixv(lk,V,en),wag=.8,wagf=13,ears=.45,wideeye=.8*(1-.5*en),brow=1.2,smile=.7+.3*en,jaw=.2+.35*en,tongue=.7*en,tilt=.22*math.sin(t*6.5)*(1-en))
            yay=bump_(t,20.6,20.95);s.kid(th,t,(-.42,.32),.16,mixv((0,-.4,.3),V,sm((t-20.3)/.25)),smile=1,brow=.7,z=.05*yay,hands=[(-.195,-.085,.80),None],hk=('open','relax'),palm=((.35*math.sin(t*13),1,0),None),pole=[(-.8,.2,-.9),None]);s.kid(mi,t,(.42,.32),-.16,V,smile=1,brow=.7,tilt=.06,z=.05*yay,**clap(t))
            s.sp.burst(t,20.25,(0,.1,1.15),1.5,.95,.032,0,60);aim(cam,mixv((0,-4.5,1.10),(0,-4.65,1.13),sm(u)),(0,0,.67),29,fstop=5,focus=(0,-.3,.5))
