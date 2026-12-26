from act import *
import act
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(1,cam);s.g=Garden(tree=(1.02,1.15));s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.co=animals.Cow();s.box=MysteryBox((.45,.42,0),-.10);s.sp=Sparks(70)
    def frame(s,t):
        s.meta={};s.g.animate(t);s.sp.off();V=(0,-4.2,1.05);B=np.array((.45,.30,.45));th,mi,po,co=s.th,s.mi,s.po,s.co;cam=s.cam
        for o in(th,mi,po,co): vis(o,True)
        if t<3:                       # --- 1 THE MYSTERY
            sh=max(bump_(t,.75,1.3),.7*bump_(t,2.3,2.8));s.box.pose(t,shake=sh);vis(co,False);vis(th,False)
            u=np.clip(t/1.05,0,1);x=-1.02+.90*(u-.12*u*u*u);w=1-sm((t-.80)/.25);stop=sm((t-.85)/.3);crp=sm((t-2.0)/1.0)
            tr=trot(t*2.9,.55);loc=(x+.10*crp,-.18+.02*crp);look=mixv((x+1,-1.4,.5),B,stop)
            s.pet(po,t,loc,K(t,(.7,1.15),(1.15,.78),(2.0,.55)),look,wag=.6*(1-.8*stop),ears=.95*pop(t,.95),wideeye=.9*stop,brow=1.1*stop,smile=.5*(1-stop),jaw=.35*(1-stop)+.22*sm((t-2.1)/.3),tongue=.6*(1-stop),
                  legs=tuple(np.array(tr['legs'])*w),z=tr['z']*w,roll=tr['roll']*w,tilt=.16*sm((t-2.0)/.5),pitch=.04*crp)
            ml=(-.53,.55);s.kid(mi,t,ml,.45,mixv((x,-.1,.45),B,sm((t-1.5)/.5)*.6),smile=.45,brow=.7,tilt=.08,hands=[None,mixv(rest(1),(.115,-.150,.700),sm((t-.95)/.35))],hk=('relax','open'),palm=(None,(-.7,.2,0)))
            if t<2.02: aim(cam,mixv((.02,-4.5,.92),(.03,-4.2,.88),t/2),(.03,0,.66),33,fstop=2.4,focus=(x,-.3,.5))
            else: vis(mi,False);u=(t-2)/1.;aim(cam,mixv((.22,-2.75,.62),(.18,-2.45,.62),sm(u)),(loc[0]+.06,-.2,.52),25,fstop=2.4,focus=(loc[0]+.05,-.45,.5))
        elif t<6:                     # --- 2 THE CLUE
            sh=1.0*bump_(t,3.0,3.8)+.8*bump_(t,3.5,4.6);s.box.pose(t,shake=min(sh,1),q=pop(t,3.45));vis(co,False)
            j=bump_(t,4.12,4.62);x=K(t,(4.12,.04),(4.62,-.08));land=max(0,1-abs(t-4.70)/.12)*.12
            s.pet(po,t,(x,-.32),.62,B,wag=.15,ears=.8+.5*j,wideeye=1,brow=1.2,smile=0,z=.20*j,squash=land-.08*j+.07*bump_(t,4.0,4.14),legs=(-.7*j,-.7*j,.6*j,.6*j),pitch=-.18*j,jaw=.7*bump_(t,4.05,5.0)+.12,tilt=.1*sm((t-5)/.5))
            tl=(-.46,.24);p=sm((t-4.7)/.3);h=mixv(rest(1),toward(tl,.45,1,B+np.array((0,0,.15))),p)
            s.kid(th,t,tl,.45,B,smile=.55,brow=.8*sm((t-4.2)/.3),wideeye=.7*sm((t-4.2)/.3),lean=.10*p,hands=[None,h],hk=('relax','point' if p>.35 else 'relax'),palm=(None,(0,0,-1) if p>.3 else None),z=.02*bump_(t,4.7,4.95))
            vis(mi,False)
            if t<4.05: vis(po,False);vis(th,False)
            if t<4.05: u=(t-3)/1.05;aim(cam,mixv((.36,-3.05,.72),(.37,-2.85,.72),u),(.40,.2,.60),25,fstop=2.6,focus=(.45,.1,.4))
            else: u=(t-4.05)/1.95;aim(cam,mixv((.04,-4.6,.95),(.04,-4.35,.93),sm(u)),(.05,0,.66),31,fstop=2.6,focus=(-.15,-.1,.6))
        elif t<15:                    # --- 3 + 4 GUESSING / CHILD ANSWERS
            s.box.pose(t);vis(co,False);ask=sm((t-11.85)/.35);up=np.array((.0,-.9,1.75))
            it=K(t,(7.5,1.95),(7.75,1.95),(8.6,1.95),(8.85,1.65),(9.7,1.65),(9.95,1.40),(11.6,1.40));lk=np.array((-.10,-1.0,it));cv=np.array((0,-5,1.05));L=mixv(lk,cv,ask)
            ml=(.40,.12);p=sm((t-6.2)/.35)*(1-sm((t-11.7)/.3));p2=sm((t-12.75)/.35);h=mixv(mixv(rest(-1),toward(ml,-.2,-1,(-.62,-.15,it-.30),.200),p),(-.155,-.135,.745),p2);pt=p>.4;op=p2>.4
            s.kid(mi,t,ml,-.20,mixv(lk,cv,max(ask,sm((t-6.0)/.2)*(1-sm((t-7.2)/.4)))),smile=.75,brow=.6+.5*bump_(t,12.0,14.8),tilt=.09*ask,hands=[h,None],hk=('point' if (pt or op) else 'relax','relax'),palm=((0,-.3,-1) if pt else ((.0,1,0) if op else None),None))
            tl=(-.40,.12);bk=[sm((t-a)/.15)*(1-sm((t-a-.5)/.2)) for a in(7.6,8.7,9.8)];s.kid(th,t,tl,.20,mixv(lk,cv,max(ask,.0)),smile=.7,brow=.4+.5*max(bk),tilt=-.07*ask-.05*bk[0]+.05*bk[2],nod=.08*max(bk),
                  hands=[mixv(rest(-1),(-.07,-.125,.655),sm((t-10.8)/.4)*(1-sm((t-14.7)/.3))),None],hk=('relax','relax'),palm=((.3,.9,0) if t>10.9 else None,None),pole=[(-.6,.3,-.9),None])
            s.pet(po,t,(0,-.32),0,L,wag=.35,ears=.25+.3*ask,tilt=.0+.24*sm((t-12.1)/.4)*(1-sm((t-14.6)/.3)),brow=.7,wideeye=.4,smile=.6,jaw=.25,tongue=.5)
            aim(cam,(0,-4.35,1.20),(0,0,1.055),mix(29.6,29.0,sm((t-11.9)/3)),fstop=3.2,focus=(0,0,.7))
        elif t<20:                    # --- 5 THE BIG REVEAL
            o=sm((t-15.12)/.7);fr=pop(t,15.55,.6)*(math.pi/2-.03);s.box.pose(t,shake=.5*bump_(t,14.9,15.3),lid=1.9*pop(t,15.12,.55),front=max(fr,0))
            wk=sm((t-16.0)/1.1);cy=.47-1.10*wk;cx=.45-.33*wk;sc=.42+.38*sm((t-16.1)/1.0);mv=bump_(t,15.95,17.15)**.4 if 15.95<t<17.15 else 0;tr=trot(t*2.3,.42)
            cs=(cx,cy);hop=[bump_(t,a,a+.42) for a in(17.25,17.75,18.25,18.75)];H=max(hop)
            s.pet(co,t,cs,K(t,(16.2,-.15),(17.1,-.02)),mixv((-.3+.6*math.sin((t-16.3)*2.2),-3,.7),(.05,-5,.8),sm((t-18.2)/.3)),wag=.5,wagf=6,scale=sc,smile=.8,wideeye=.45,ears=.25+.25*math.sin(t*5)*bump_(t,16.5,18),legs=tuple(np.array(tr['legs'])*mv),z=tr['z']*mv,tilt=.12*sm((t-18.4)/.4),jaw=.0)
            if t<15.45: vis(co,False)
            if 15.4<t: s.sp.burst(t,15.45,(.45,.2,.55),1.5,.95,.032,0,38)
            s.sp.burst(t,17.2,(.1,-.3,.7),1.4,.95,.03,38,32)
            pl=(-.27,-.55);s.pet(po,t,pl,.70*(1-sm((t-18.3)/.3))+.2*sm((t-18.3)/.3),(cx,cy-.2,.55),wag=.9,wagf=15,ears=.45+.6*H,wideeye=.7,brow=.9,smile=1,jaw=.65,tongue=.9,z=.20*H,squash=-.07*H+.07*(1-H)*(1 if 17.2<t<19.2 else 0),legs=(-.5*H,-.5*H,.5*H,.5*H))
            tl=(-.44,.30);p=sm((t-16.95)/.25);s.kid(th,t,tl,.50,(cx,cy-.1,.6),smile=.95,brow=1,wideeye=.6,lean=.08,z=.055*max(bump_(t,17.2,17.5),bump_(t,17.55,17.85)),hands=[mixv(rest(-1),(-.17,-.10,.71),p),mixv(rest(1),toward(tl,.50,1,(cx,cy,.5)),p)],hk=('fist' if p>.4 else 'relax','point' if p>.35 else 'relax'),palm=((.3,-1,0),(0,0,-1)))
            if t<17.05:
                vis(mi,False);u=(t-15)/2.05;aim(cam,mixv((.08,-5.0,1.02),(.05,-4.6,.98),sm(u)),mixv((.08,0,.68),(.03,0,.64),sm(u)),31,fstop=3.2,focus=(cx,cy-.1,.4))
            elif t<18.42:
                vis(mi,False);u=(t-17.05)/1.37;aim(cam,mixv((-.06,-4.6,1.0),(-.06,-4.4,.98),u),(-.06,0,.66),29,fstop=3.2,focus=(-.2,-.2,.6))
            else:
                ml=(cx+.40,cy+.38);s.kid(mi,t,ml,-.55,mixv((cx,cy-.2,.6),(0,-5,.9),sm((t-18.6)/.35)*.85),smile=.95,brow=.7,crouch=.13,lean=.10,tilt=-.10,feet=[(-.05,-.07,0,0),(.055,.075,0,.35)],hands=[mixv(rest(-1),(-.20,-.13,.50),1),None],hk=('open','relax'),palm=((0,.2,-1),None))
                vis(th,False);vis(po,False);u=(t-18.42)/1.58;aim(cam,mixv((.18,-3.05,.72),(.20,-2.80,.70),sm(u)),(.29,cy,.60),28,fstop=2.8,focus=(cx,cy-.25,.5))
        else:                         # --- 6 INTERACTIVE ENDING
            s.box.pose(t,lid=1.9,front=math.pi/2-.03)
            lf=bump_(t,21.35,22.25)**.5 if 21.35<t<22.25 else 0;ask=sm((t-22.0)/.3);yay=max(bump_(t,23.75,24.1),bump_(t,24.15,24.5));V=np.array((0,-5,.95));cl=(.24,-.46);pl=(-.24,-.46)
            s.pet(co,t,cl,-.42+.1*ask,mixv((pl[0],pl[1]-.4,.5),V,ask),scale=.80,wag=.95,wagf=7,smile=.9,wideeye=.3,tilt=.14*math.sin(t*3.6),nod=.10*math.sin(t*4.4)*(1-.6*ask),ears=.3+.3*math.sin(t*6),tailup=.9+.2*math.sin(t*5))
            im=bump_(t,20.9,21.7);s.pet(po,t,pl,.40*(1-ask),mixv((cl[0],cl[1]-.3,.55),mixv((.1,-2.5,1.3),V,ask),max(ask,im)),wag=.8,wagf=13,ears=.3+.8*im+.4*yay,wideeye=.6*(1-im),squint=.7*im,brow=.9,smile=.9,jaw=.35,tongue=.4*(1-im),nod=-.32*im,squash=-.05*im,z=.09*yay)
            tl=(-.41,.20);ml=(.41,.20)
            wv=sm((t-23.9)/.3);cup=sm((t-22.3)/.3)*(1-sm((t-24.0)/.25))
            s.kid(th,t,tl,.14,mixv((pl[0]+.05,pl[1]-.5,.45),V,ask),laugh=lf,smile=.9,brow=.5,tilt=-.05,z=.05*yay,hands=[mixv(rest(-1),(-.195,-.075,.80+.0*t),wv),None],hk=('open' if wv>.3 else 'relax','relax'),palm=((.35*math.sin(t*14),1,0) if wv>.3 else None,None),pole=[(-.8,.2,-.9),None])
            s.kid(mi,t,ml,-.14,mixv((pl[0]+.05,pl[1]-.5,.45),V,ask),laugh=lf*.95,smile=.9,brow=.6+.4*bump_(t,22.1,23.5),tilt=.09*ask,z=.05*yay,hands=[None,mixv(mixv(rest(1),(.135,-.13,.735),cup),(.195,-.075,.80),wv)],hk=('relax','open' if max(cup,wv)>.35 else 'relax'),palm=(None,((-.3,1,.2) if wv<.3 else (.35*math.sin(t*14+1),1,0)) if max(cup,wv)>.3 else None),pole=[None,(.8,.2,-.9)])
            if t>23.6: s.sp.burst(t,23.75,(0,.1,1.15),1.5,1.0,.032,0,70)
            if t<22.1: u=(t-20)/2.1;aim(cam,mixv((0,-4.35,1.22),(0,-4.15,1.20),sm(u)),(0,0,.62),29,fstop=3.5,focus=(0,-.4,.6))
            else: u=(t-22.1)/2.9;aim(cam,mixv((0,-4.4,1.15),(0,-4.65,1.18),sm(u)),(0,0,.78),28.5,fstop=4,focus=(0,-.2,.6))
def mix(a,b,u): return a*(1-u)+b*u
def vis(o,v):
    """park unused actors far behind the camera"""
    if not v: o.root.location=(0,-60,0)
