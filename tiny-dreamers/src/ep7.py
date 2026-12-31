"""Can you solve Pogo's puzzle?  (pattern recognition, magic playroom)"""
from act import *
from ep1 import vis,mix
import sets7
from story import LINES
TW=[l[0] for l in LINES[7][1:5]]           # when Theo names each shape
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(7,cam);s.g=sets7.MagicRoom();s.b=sets7.Board();s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.sp=Sparks(80)
        s.c=sets7.Shape('circle');s.t=sets7.Shape('triangle')          # the two answers
    def pg(s,t,pl,yaw,look,paws=(None,None),**k):
        a=dict(sit=1);a.update(k);s.pet(s.po,t,pl,yaw,look,reach=[None if p is None else tuple(rt(pl,yaw,p[:3]))+((p[3],) if len(p)>3 else()) for p in paws],**a)
    def frame(s,t):
        s.meta={};s.g.animate(t);s.sp.off();th,mi,po,cam,b=s.th,s.mi,s.po,s.cam,s.b;V=np.array((0,-5,1.0));E=b.slot(4);far=(0,-60,0);G=[0,0,0,0];q=1;pulse=.6;lit=.45;cs=ts=0;cp=tp=far;cg=tg=0;cr=tr_=0
        tw=[(-.60,.72,1.60),(.60,.74,1.58),(-.33,.70,1.62),(.35,.72,1.62),(-.72,.6,1.25),(.72,.6,1.22)]
        if t<4:                                    # 1 discovery
            vis(th,False);vis(mi,False);hr=math.sin(2*math.pi*2.9*(t-2.2));sc=sm((t-1.75)/.3)
            if t<1.45:
                pl=(-.02+.0*t,-.18);wo=sm((t-.42)/.22);up=np.array((.30,-2.2,1.35));s.pg(t,pl,.10,mixv((-.5,-2.0,.35),up,sm((t-.28)/.25)),wag=.25+.6*wo,wagf=11,ears=.05+.55*wo+.3*pop(t,.5,.4)*(1-wo*.3),wideeye=.25+.85*wo,brow=.5+.8*wo,smile=.45,jaw=.62*wo,tongue=.25*wo,tilt=.10*wo,z=.05*bump_(t,.42,.70),squash=-.03*bump_(t,.42,.7)+.03*bump_(t,.70,.86))
                s.sp.burst(t,.18,(0,.35,.72),1.5,.62,.030,0,46);lit=.5+.5*wo;u=sm(t/1.45);aim(cam,mixv((.10,-2.75,.70),(.05,-2.40,.66),u),(.0,-.2,.50),25,fstop=3,focus=(0,-.36,.52))
            else:
                pl=(0,-.20);bk=1-sm((t-1.75)/.32);L=mixv(V*.62,(.9,.6,1.35),bk);s.pg(t,pl,.0+.55*bk,L,((-.150+.030*hr,-.255,.560+.022*hr,sc),None),wag=.35,wagf=7,ears=.25+.2*bk,wideeye=.45+.5*bk,brow=.95,smile=.30,jaw=.25*bk,tilt=.26*sc,nod=-.03*sc)
                s.sp.burst(t,1.42,(0,.72,1.36),1.5,.95,.032,0,60);lit=1-.4*sm((t-2.2)/1);u=sm((t-1.45)/2.55);aim(cam,mixv((.12,-4.85,1.10),(0,-4.55,1.07),u),(0,.2,.93),27.6,fstop=5,focus=(0,.3,.9))
        elif t<9:                                  # 2 the pattern, one shape at a time
            for i,a in enumerate(TW): G[i]=sm((t-a+.04)/.13)*(1-.80*sm((t-a-.62)/.3))*(1-sm((t-8.6)/.3))
            i=sum(t>=a-.12 for a in TW)-1;I=max(i,0);tx=lambda k:b.slot(k);u=np.clip((t-3.9)/.75,0,1);m=1-sm((t-4.45)/.2);tl=(-.95+.50*(1-(1-u)**1.6),.12);W=stride(t*1.8,m)
            pt=sm((t-4.42)/.25);d=tx(0) if i<=0 else mixv(tx(i-1),tx(i),sm((t-TW[i]+.14)/.22));don=sm((t-7.55)/.3)
            hx=mixv((.185,-.02,.735),(.225,-.03,.665),(d[0]+.51)/.76);poke=.022*max(bump_(t,a-.06,a+.24) for a in TW);hT=np.array(hx)+np.array((.6,.15,.7))*poke
            yt=K(t,(4.2,1.1),(4.6,.42));L=mixv(d,V*.5+d*.5,.25);W['hands'][1]=mixv(W['hands'][1],hT,pt*(1-.75*don))
            s.kid(th,t,tl,yt,mixv(L,(.5,.1,.9),don),hold=.75,smile=.9,brow=.65,tilt=.05,hk=('relax','point' if .4<pt and don<.7 else 'relax'),palm=(None,(-.3,-1,0) if pt*(1-don)>.4 else None),pole=[None,(1,.3,-.8)],**W)
            ml=(.47,.13);r=sm((t-7.55)/.25);look=mixv(mixv(d,(-.3,.0,.85),.25),E,sm((t-7.2)/.25));look=mixv(look,V,.55*sm((t-8.35)/.3));s.kid(mi,t,ml,-.42,look,hold=.75,smile=.85,brow=.7+.3*r,tilt=-.08*r,hands=[mixv(rest(-1),(-.215,-.02,.70),r),mixv(rest(1),(.05,-.135,.55),.0)],hk=('point' if r>.4 else 'relax','relax'),palm=((.3,-1,0) if r>.4 else None,None),pole=[(-1,.3,-.8),None])
            pl=(.02,-.22);s.pg(t,pl,.10,mixv(d,E,sm((t-7.2)/.25)) if t<8.4 else mixv(E,V,sm((t-8.4)/.3)),wag=.45,wagf=8,ears=.2+.15*max(G),wideeye=.5,brow=.9,smile=.6,jaw=.12,tilt=.10*math.sin(t*1.6))
            q=1;pulse=.35+.65*sm((t-7.5)/.2);lit=.45;u=sm((t-4)/5);aim(cam,mixv((0,-4.55,1.08),(0,-4.28,1.08),u),(0,.25,.94),27.4,fstop=5,focus=(0,.4,1.0))
            s.meta['lab']=[(*s.proj(b.slot(i)-np.array((0,.01,.268)))[:2],i,TW[i]-.04 if i<4 else 7.66) for i in range(5)]
        elif t<13:                                 # 3 the viewer's turn
            pulse=1;lit=.38;pl=(.06,-.24);p=sm((t-9.95)/.35);kw=K(t,(10.6,1.),(12.6,1.));wv=.012*math.sin(t*6)*sm((t-10.4)/.4);L=mixv(V*.6,E,bump_(t,10.45,11.5)*.95)
            s.pg(t,pl,-.05,L,(None,(.33+wv,-.27,.56+wv,p)),wag=.5,wagf=7,ears=.25+.2*bump_(t,9.3,9.9)+.15*bump_(t,11.6,12.4),wideeye=.55,brow=1.,smile=.75,jaw=.0+.12*sm((t-11.2)/.3),tongue=.4,tilt=.15*sm((t-9.3)/.3)-.22*sm((t-11.7)/.5))
            tl=(-.47,.14);ml=(.50,.14);s.kid(th,t,tl,.35,mixv(E,V*.6,bump_(t,11.2,12.8)),smile=.7,brow=.7,tilt=.07,hands=[None,mixv(rest(1),(.035,-.125,.655),1)],hk=('relax','fist'),palm=(None,(-.2,1,.2)));s.kid(mi,t,ml,-.35,mixv(V*.6,E,bump_(t,9.8,11.4)),smile=.85,brow=.7,tilt=-.06,hands=[mixv(rest(-1),(-.035,-.130,.50),1),(.045,-.130,.50)],palm=((.5,.8,0),(-.5,.8,0)))
            u=sm((t-9)/4);aim(cam,mixv((0,-4.75,1.08),(.05,-4.34,1.12),u),mixv((0,.25,.95),(.02,.3,1.0),u),27.4,fstop=5,focus=(0,.4,1.0))
        elif t<17.05:                              # 4 circle or triangle?
            pulse=1-.6*sm((t-16.1)/.2);k1,k2=pop(t,13.02,.42),pop(t,13.22,.42);fl=sm((t-16.05)/.82);fl=fl*fl*(3-2*fl)*.35+fl*.65
            A=np.array((.25,-.60,.36+.016*math.sin(t*2.6)));B=np.array((-.29,-.60,.36+.016*math.sin(t*2.6+1.6)));M=np.array((.72,-.15,1.10))
            cp=(1-fl)**2*A+2*(1-fl)*fl*np.array((-.10,-.80,1.05))+fl*fl*E if fl>0 else A;cs=1.28*k1*(1-fl)+fl*k1;tp=B-np.array((0,0,.0));ts=1.28*k2;hiC=sm((t-14.95)/.25);cg=.12+.75*hiC+.15*math.sin(t*7)*hiC;tg=.12;cr=.0;tr_=.12*math.sin(t*1.9);q=1-sm((t-16.55)/.22)
            rc=sm((t-13.75)/.4)*(1-sm((t-15.05)/.3));wg=.018*math.sin((t-14.2)*9)*sm((t-14.2)/.2);sw=sm((t-15.35)/.25);fly=sm((t-16.05)/.2)
            pw=(B[0]+.105+wg,B[1]+.10,B[2]-.03+wg*.6,rc);L=mixv(mixv(mixv(A,B,sm((t-13.35)/.3)),A,sw),cp,fly)
            pl=(-.02,-.10);s.pg(t,pl,-.22*sm((t-13.7)/.4)*(1-sw)+.16*sw,L,(pw if rc>.01 else None,(.10,-.36,.47,.8*bump_(t,15.5,17.6))),by=-.02*rc,pitch=.08*rc,wag=.4+.5*sw,wagf=9+4*fly,ears=.2+.35*bump_(t,13.05,13.6)+.4*sw,wideeye=.45+.5*bump_(t,15.1,16.2),brow=.9,smile=.6+.35*sw,jaw=.12+.35*sw,tongue=.5,tilt=.08*rc-.06*sw)
            po_=sm((t-14.75)/.3);ml=(.47,.10);my=-.45;hM=mixv(rest(-1),np.array((-.205,-.075-.012*math.sin(t*7),.485-.010*math.sin(t*7))),po_*(1-sm((t-16.1)/.25)));hM=mixv(hM,(-.10,-.13,.60),sm((t-16.15)/.3))
            s.kid(mi,t,ml,my,mixv(mixv(A,(pl[0],-.3,.55),bump_(t,14.6,15.5)),cp,fly),smile=.95,brow=.75,tilt=.06*po_,lean=.12*po_*(1-fly),hands=[hM,mixv(rest(1),(.045,-.13,.52),fly)],hk=('point' if .4<po_ and t<16.15 else 'relax','relax'),palm=((.35,-.9,-.2) if t<16.15 and po_>.4 else None,None))
            s.kid(th,t,(-.46,.12),.42,mixv(mixv(B,A,sw),cp,fly),smile=.7+.25*sw,brow=.7+.3*fly,tilt=.05)
            s.sp.burst(t,13.0,A,.9,.30,.022,0,20);s.sp.burst(t,13.2,B,.9,.30,.022,20,20)
            for i in range(24):                    # magic trail behind the flying circle
                a=16.10+i*.032
                if a<t<a+.55: f_=sm((a-16.05)/.82);f_=f_*f_*(3-2*f_)*.35+f_*.65;p0=(1-f_)**2*A+2*(1-f_)*f_*np.array((-.10,-.80,1.05))+f_*f_*E;s.sp.put(40+i,p0+np.array((.05*math.sin(i*2.4),.03,.05*math.cos(i*1.7)-.12*(t-a))),.022*(1-(t-a)/.55))
            u=sm((t-13)/3);aim(cam,mixv((0,-4.65,1.06),(0,-4.45,1.06),u),(0,.2,.92),27.6,fstop=5,focus=(0,0,.8))
        elif t<19:                                 # the whole pattern lights up, close
            v=t-17.05;lk=mixv(E,V,sm((v-1.35)/.3));s.kid(th,t,(-.46,.12),.35,lk,smile=1,brow=1,wideeye=.35,hands=[None,mixv(rest(1),(.17,-.10,.60),1)],hk=('relax','open'),palm=(None,(-.3,1,0)));s.kid(mi,t,(.47,.10),-.40,lk,smile=1,brow=1,wideeye=.3,hands=[(-.10,-.13,.60),(.045,-.13,.52)],palm=((.5,.8,0),(-.5,.8,0)));s.pg(t,(-.02,-.10),.12,lk,(None,None),wag=.9,wagf=13,ears=.55,wideeye=.8,brow=1,smile=.95,jaw=.5,tongue=.5);q=0;pulse=0;cp=E;cs=1+.22*math.exp(-v*7)*math.cos(v*22);cg=.9
            for i in range(4): G[i]=max(sm((v-.22-.13*i)/.12)*(1-.45*sm((v-.55-.13*i)/.3)),.0)
            cg=max(.95*(1-sm((v-.15)/.2)),sm((v-.74)/.12)*(1-.40*sm((v-1.05)/.3)));lit=.6+.9*sm(v/.3);s.sp.burst(t,17.03,E+np.array((0,-.08,0)),1.0,.40,.026,0,26);s.sp.burst(t,17.75,(0,.7,1.38),1.4,1.0,.032,26,54)
            u=sm((v-.30)/.95);aim(cam,mixv((.34,-1.95,1.50),(0,-4.40+.10*v,1.10),u),mixv((.42,.8,1.53),(0,.25,.97),u),mix(24.5,27.4,u),fstop=6,focus=(0,.8,1.33))
        else:                                      # 5 celebration
            q=0;pulse=0;cp=E;cs=1;w=lambda i:.45+.40*math.sin(t*4.4-i*1.1);G=[w(i) for i in range(4)];cg=w(4);lit=1.1
            hops=(19.35,19.95,21.0,21.6,22.2,23.3,23.9);J=max(bump_(t,a,a+.42) for a in hops);ld=max(bump_(t,a+.40,a+.56) for a in hops);up=sm((t-19.15)/.2)
            pl=(.0,-.26);s.pg(t,pl,.10*math.sin(t*2.1),mixv(V,(0,.0,1.3),bump_(t,22.0,23.2)*.35),((-.27,-.33,.40+.07*J,up),(.27,-.33,.40+.07*J,up)),z=.105*J,squash=-.05*J+.06*ld,wag=.95,wagf=14,ears=.25+.75*J,wideeye=.45,brow=1,smile=1,jaw=.50,tongue=.8,tilt=.07*math.sin(t*3.1))
            ce=sm((t-19.1)/.25);C=clap(t);s.kid(th,t,(-.47,.10),.30,mixv(V,(0,-.2,.6),bump_(t,21.0,22.4)),smile=1,brow=.7,z=.030*max(bump_(t,a,a+.4) for a in(19.5,20.3,21.7,22.9)),tilt=.05*math.sin(t*2.4),**C)
            pt=sm((t-19.5)/.3);ml=(.49,.10);s.kid(mi,t,ml,-.30,mixv(mixv(V,(.1,.8,1.33),sm((t-19.4)/.25)),V,sm((t-20.7)/.3)),smile=1,brow=.75,tilt=-.05*math.sin(t*1.9),hands=[mixv(rest(-1),(-.215,-.02+.0*t,.715+.014*math.sin(t*5)),pt),mixv(rest(1),(.05,-.135,.52),pt)],hk=('point' if pt>.4 else 'relax','relax'),palm=((.3,-1,0) if pt>.4 else None,(-.5,.8,0)),pole=[(-1,.3,-.8),None],z=.02*bump_(t,21.0,21.4))
            s.sp.burst(t,19.15,(0,.65,1.30),1.7,1.05,.034,0,44);s.sp.burst(t,21.1,(0,.65,1.15),1.6,1.05,.034,44,36)
            if t>23.0: s.sp.twinkle(t,[(-.55,.6,1.62),(.55,.6,1.62),(-.25,.6,1.66),(.25,.6,1.66),(-.70,.6,1.2),(.70,.6,1.2)],.036,0)
            u=sm((t-19)/6);aim(cam,mixv((0,-4.35,1.06),(0,-4.70,1.08),u),(0,.22,.93),27.4,fstop=5,focus=(0,.2,.9))
        b.set(t,G,q,q,lit,pulse);s.c.put(cp,cs,cg,0,cr);s.t.put(tp,ts,tg,0,tr_)
        if t>=17.05: s.b.ring.scale=(1e-3,)*3
