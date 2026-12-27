"""Can you guess who says MOO?  (farm, animal sounds)"""
from act import *
from ep1 import vis,mix
import worlds
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(3,cam);s.g=worlds.Farm();s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.co=animals.Cow();s.sp=Sparks(70)
    def frame(s,t):
        s.meta={};g=s.g;g.animate(t);s.sp.off();th,mi,po,co,cam=s.th,s.mi,s.po,s.co,s.cam;G=np.array((.32,.75,.42));V=(0,-4.6,1.1);hid=(.32,1.32)
        g.swing(.02*math.sin(t*34)*max(bump_(t,.12,1.0),bump_(t,11.0,11.75))+K(t,(11.35,0),(12.25,1.95)))
        s.pet(co,t,hid,0,(0,-3,.4),scale=.78)
        if t<3:                                   # 1 surprise
            pp=sm((t-.22)/.16);J=bump_(t,.34,.68);land=max(0,1-abs(t-.74)/.12);yw=K(t,(0,-.30),(.30,-.30),(.62,.55),(1.5,.50),(1.62,.30));pl=(-.10,-.28)
            look=mixv((-.8,-2.4,.45),(1.5,-.55,.55),sm((t-.34)/.2));look=mixv(look,(.9,-1.9,.62),sm((t-1.25)/.3)) if t<1.5 else mixv((.7,-2.2,.62),(1.4,-1.2,.6),bump_(t,2.1,3.2))
            s.pet(po,t,pl,yw,look,wag=.35*(1-pp),ears=1.0*pop(t,.24,.4)+.12*math.sin(t*20)*bump_(t,.3,1.2),wideeye=1.1*pp,brow=1.3*pp,smile=.5*(1-pp),jaw=.15+.45*pp*(1-.4*sm((t-1.6)/.4)),tongue=.2,z=.13*J,squash=.10*land-.07*J+.05*bump_(t,.24,.36),legs=(-.5*J,-.5*J,.5*J,.5*J),tilt=.10*sm((t-1.7)/.3),pitch=-.10*J)
            tl=(-.45,.30);q=sm((t-.55)/.25);s.kid(th,t,tl,K(t,(0,-.1),(.5,.45)),mixv((-.2,-1.5,.6),mixv(G,(1.0,-.9,.8),sm((t-1.5)/.01)),q),smile=.75-.45*q,brow=.3+.9*q,wideeye=.8*q,tilt=-.05*q,z=.018*bump_(t,.4,.62),lean=.04*q,
                  hands=[mixv(rest(-1),(-.105,-.150,.585),q),mixv(rest(1),(.125,-.155,.560),q)],hk=('open' if q>.4 else 'relax',)*2,palm=((.3,1,0),(-.3,1,0)) if q>.4 else(None,None))
            vis(mi,False)
            if t<1.5: aim(cam,mixv((.02,-4.4,1.0),(.02,-4.1,.96),t/1.5),(.0,0,.74),29,fstop=2.8,focus=(-.1,-.4,.5))
            else: u=sm((t-1.5)/1.5);aim(cam,mixv((.05,-3.25,.82),(.03,-3.02,.80),u),(-.19,0,.69),24.5,fstop=3.0,focus=(-.12,-.35,.6))
        elif t<11:                                # 2 clues, 3 guessing
            X=(-.42,0,.42);c=[3.45,4.75,5.95];i=K(t,(c[0]-.1,X[0]),(c[0]+.15,X[0]),(c[1]-.12,X[0]),(c[1]+.15,X[1]),(c[2]-.12,X[1]),(c[2]+.15,X[2]),(7.0,X[2]));ask=sm((t-7.15)/.3);cv=np.array((0,-5,1.1));lk=np.array((i,-1.3,1.72))
            und=np.array((X[0]+.84*(.5+.5*math.sin((t-8.6)*1.25)),-1.3,1.70));think=sm((t-8.55)/.35)*(1-sm((t-10.6)/.3));L=mixv(mixv(lk,cv,ask),und,.95*think)
            u=np.clip((t-2.95)/1.05,0,1);x=1.02-.60*(1-(1-u)**1.5);mv=1-sm((t-3.8)/.22);ml=(x,.14);yw=K(t,(3.4,-1.25),(4.0,-.22));W=stride(t*1.75,mv)
            pt=sm((t-3.95)/.3)*(1-sm((t-6.75)/.3));p2=sm((t-7.3)/.3)*(1-sm((t-8.45)/.35));h=mixv(mixv(W['hands'][0],toward(ml,yw,-1,(i,-1.0,1.45),.200),pt),(-.165,-.110,.735),p2);W['hands']=[h,W['hands'][1]];W.pop('lean')
            s.kid(mi,t,ml,yw,mixv(L,mixv(lk,(-.2,-1.5,1.0),mv),(1-ask)*mv),smile=.85,brow=.6+.4*ask,tilt=.09*ask*(1-think),hk=('point' if pt>.4 else 'open' if p2>.3 else 'relax','relax'),palm=((0,-.3,-1) if pt>.4 else(.1,1,0) if p2>.3 else None,None),**W)
            q=sm((t-7.9)/.4)*(1-sm((t-10.7)/.25));s.kid(th,t,(-.44,.14),.20,mixv(L,cv,ask*(1-think)*.9),smile=.6,brow=.5+.3*q,tilt=-.08*q,hands=[mixv(rest(-1),(-.052,-.128,.668),q),mixv(rest(1),(.03,-.115,.52),q)],hk=('point' if q>.5 else 'relax','relax'),palm=((.4,.9,0) if q>.3 else None,(-.2,1,0) if q>.3 else None),pole=[(-.6,.3,-.9),(.8,.3,-.5)])
            si=sm((t-7.25)/.45);sc=sm((t-7.8)/.3)*(1-sm((t-10.4)/.3));w=.018*math.sin(t*21)*sc
            s.pet(po,t,(0,-.30),0,mixv(L,(.5,-3,1.2),.3*sc),wag=.45*(1-sc),ears=.25+.05*sc*math.sin(t*21),sit=si,tilt=.30*sc+.12*bump_(t,4.9,5.6),brow=.8,wideeye=.35,smile=.6,jaw=.22*(1-sc),tongue=.5,reach=((-.150+.6*w,-.055,.565+w,sc),None) if sc>.01 else None)
            aim(cam,(0,-4.6,1.22),(0,0,1.03),30,fstop=3.6,focus=(0,0,.7))
        elif t<17:                                # 4 reveal
            wk=sm((t-11.95)/1.25);cx=.32-.12*wk;cy=hid[1]-1.62*wk;mv=bump_(t,11.9,13.25)**.4 if 11.9<t<13.25 else 0;tr=trot(t*2.4,.42);H=max(bump_(t,a,a+.40) for a in(13.55,14.0,14.45,14.95,15.5));mo=bump_(t,13.05,13.95)
            s.pet(co,t,(cx,cy),K(t,(12.2,0),(13.1,-.08)),mixv((-.2,-2.6,.6),V if t<14.6 else(.18,-4,.75),sm((t-12.7)/.3)),scale=.80,wag=.5,wagf=6,smile=.85,wideeye=.5,ears=.25+.25*math.sin(t*5),legs=tuple(np.array(tr['legs'])*mv),z=tr['z']*mv,nod=-.10*mo,tilt=.11*math.sin((t-14.6)*2.2)*sm((t-14.6)/.4))
            if t>12.2: s.sp.burst(t,13.45,(.2,-.3,.75),1.4,.85,.030,0,36)
            if t<14.6:
                pl=(-.25,-.42);s.pet(po,t,pl,.85,(cx,cy,.5),wag=.9,wagf=15,ears=.4+.6*H+.4*bump_(t,11.0,12.2),wideeye=.8,brow=1,smile=1,jaw=.25+.4*sm((t-12.6)/.4),tongue=.8,z=.19*H,squash=-.06*H,legs=(-.5*H,-.5*H,.5*H,.5*H))
                p=sm((t-13.6)/.22);tl=(-.44,.18);s.kid(th,t,tl,.55,(cx,cy-.05,.55),smile=.5+.5*sm((t-12.6)/.4),brow=1,wideeye=.7,lean=.07,z=.05*max(bump_(t,13.75,14.05),bump_(t,14.1,14.4)),hands=[mixv(rest(-1),(-.170,-.10,.72),p),mixv(rest(1),toward(tl,.55,1,(cx,cy,.55)),p)],hk=('fist' if p>.4 else 'relax','point' if p>.35 else 'relax'),palm=((.3,-1,0) if p>.3 else None,(0,0,-1) if p>.3 else None))
                vis(mi,False);u=sm((t-11)/3.4);aim(cam,mixv((.05,-4.75,1.02),(.02,-4.25,.96),u),mixv((.04,0,.76),(.0,0,.71),u),30,fstop=3.2,focus=(cx,min(cy,.6),.5))
            else:
                ml=(cx+.40,cy+.40);bc=bump_(t,14.98,15.35);s.kid(mi,t,ml,-.50,mixv((cx,cy-.2,.6),(0,-5,.95),sm((t-15.3)/.35)*.9),smile=1,brow=.7+.4*bc,nod=.10*bc,tilt=-.10,hands=[mixv(rest(-1),(-.205,-.125,.52+.018*math.sin(t*5)),1),None],hk=('open','relax'),palm=((0,.2,-1),None),**KNEEL)
                vis(th,False);vis(po,False);u=sm((t-14.6)/2.4);aim(cam,mixv((.22,-3.15,.78),(.24,-2.85,.76),u),(cx+.17,cy,.66),28,fstop=2.8,focus=(cx,cy-.25,.5))
        else:                                     # 5 fun ending
            cl=(.25,-.46);pl=(-.24,-.48);m1=bump_(t,17.55,18.25);inh=sm((t-18.95)/.4)*(1-sm((t-19.42)/.1));m2=bump_(t,19.45,20.35)**.7 if 19.45<t<20.35 else 0;lf=max(bump_(t,18.3,19.3)**.5 if 18.3<t<19.3 else 0,0);end=sm((t-20.45)/.3);yay=max(bump_(t,21.55,21.9),bump_(t,22.0,22.35));VV=np.array((0,-5,.95))
            nd=bump_(t,19.9,21.2)*math.sin(t*9);s.pet(co,t,cl,-.42+.32*end,mixv((pl[0],pl[1]-.35,.5),VV,end),scale=.80,wag=.95,wagf=7,smile=.95,wideeye=.3,tilt=.13*math.sin(t*3.4),nod=.16*nd,ears=.3+.35*math.sin(t*7),tailup=.9)
            s.pet(po,t,pl,.48*(1-end),mixv((cl[0],cl[1]-.25,.55),VV,max(end,.45*m2)),wag=.6+.3*end,wagf=13,ears=.25+.35*m1+.95*m2+.4*yay,wideeye=.7*(1-m1)*(1-m2)+.3*inh,squint=.5*m1+.8*m2,brow=1,smile=.9,tongue=.3,jaw=.30*end,tilt=.20*m1,nod=.05*m1-.16*inh-.36*m2,squash=.06*m1-.05*inh-.09*m2,z=.10*yay,headz=.012*inh+.02*m2,legs=(-.3*yay,-.3*yay,.3*yay,.3*yay))
            tl=(-.42,.20);ml=(.42,.20);wv=sm((t-21.3)/.3);cp=sm((t-20.6)/.25);lkp=np.array((pl[0]+.05,pl[1]-.4,.5))
            s.kid(th,t,tl,.14,mixv(lkp,VV,end),laugh=lf,smile=.95,brow=.5+.4*m2,tilt=-.05,z=.05*yay,hands=[mixv(rest(-1),(-.195,-.080,.80),wv),mixv(rest(1),(.05,-.12,.47),lf)],hk=('open' if wv>.3 else 'relax','relax'),palm=((.35*math.sin(t*13),1,0) if wv>.3 else None,None),pole=[(-.8,.2,-.9),None])
            C=clap(t) if cp>.5 else {};h0=[mixv(rest(-1),(-.045,-.125,.705),lf),None] if not C else C.pop('hands');C=C or dict(hk=('relax','relax'),palm=((.4,.9,0) if lf>.4 else None,None));s.kid(mi,t,ml,-.14,mixv(lkp,VV,end),laugh=lf*.9,smile=.95,brow=.6+.3*end,tilt=.07*end,z=.05*yay,hands=h0,**C)
            if t>21.2: s.sp.burst(t,21.35,(0,.1,1.2),1.6,1.0,.032,0,70)
            u=sm((t-17)/6);aim(cam,mixv((0,-4.55,1.16),(0,-4.30,1.13),u),(0,0,.80),29,fstop=3.8,focus=(0,-.3,.6))
