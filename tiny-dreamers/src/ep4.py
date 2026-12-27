"""Which fruit disappeared?  (picnic, visual memory)"""
from act import *
from ep1 import vis,mix
import worlds
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(4,cam);s.g=worlds.Picnic();s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.sp=Sparks(60)
    def frame(s,t):
        s.meta={};g=s.g;g.animate(t);s.sp.off();th,mi,po,cam=s.th,s.mi,s.po,s.cam;V=np.array((0,-5,1.05));tl=(-.42,.53);ml=(.42,.53);pl=(0,.585);PZ=.272;hb,rb,qb=g.home['banana'];hb=np.array(hb);rb=np.array(rb);B=np.array((0,.10,.60))
        ml=ml if t<18 else(.50,.53);drop=.13*(1-sm(t/.26))+.018*bump_(t,.26,.44);g.bk.location=np.array(g.BK)+np.array((0,0,drop))
        H=dict(g.home);hop=[.05*bump_(t,.24+.02*i,.46+.03*i) for i in range(5)]
        for i,k in enumerate(H): p,r,q=H[k];H[k]=(np.array(p)+np.array((0,0,drop+hop[i])),tuple(np.array(r)+np.array((0,.10*bump_(t,.24,.6)*(-1)**i,0))),q)
        back=np.array((.05,.86,.50));peek=np.array((.205,.735,.70));R1=np.array((.1,1.25,.35))
        def pogo(look,reach=None,**k):
            a=dict(sit=1,z=PZ,by=-.02);a.update(k);s.pet(po,t,pl,a.pop('yaw',0),look,reach=[None if r is None else tuple(rt((*pl,a['z']),0,r[:3]))+((r[3],) if len(r)>3 else ()) for r in reach] if reach else None,**a)
        edge=[(-.10,.385,.455),(.10,.385,.455)]
        onT=lambda sx:np.array((sx*.085,-.185,.445))
        if t<4:                                    # 1 look at the fruit
            u=sm((t-.55)/2.1);aim(cam,mixv((.0,-2.5,1.02),(0,-4.25,1.24),u),mixv((0,.10,.565),(0,.10,.77),u),mix(21.5,29,u),fstop=mix(5,4,u),focus=(0,.1,.6))
            p=sm((t-.7)/.35)*(1-sm((t-2.5)/.35));c2=sm((t-2.5)/.4);s.kid(th,t,tl,.42,mixv(B,V,c2*.9),smile=.95,brow=.8,wideeye=.4*(1-c2),lean=.10*(1-c2),z=.02*bump_(t,.6,.9),hands=[mixv(rest(-1),(-.165,-.10,.72),p),mixv(rest(1),toward(tl,.42,1,(-.05,.1,.62)),p)],hk=('open' if p>.4 else 'relax',)*2,palm=((.2,1,0) if p>.4 else None,(-.2,.2,1) if p>.4 else None))
            rl=1-sm((t-.45)/.4);s.kid(mi,t,ml,-.42,mixv(B,V,sm((t-1.6)/.4)*(1-.0)),smile=.95,brow=.5,lean=.12*rl+.03,hands=[mixv((-.17,-.13,.50),(-.215,-.10,.52+drop),rl),mixv(rest(1),(.02,-.20,.50+drop),rl)],hk=('open','open' if rl>.4 else 'relax'),palm=((.5,.2,1) if rl<.5 else(1,.2,0),None))
            pogo(mixv((0,-.6,.60),V,sm((t-2.6)/.4)),edge,wag=.8,wagf=12,ears=.35+.2*bump_(t,.2,.8),wideeye=.6,brow=.9,smile=1,jaw=.5,tongue=.95,tilt=.08*math.sin(t*2.6),nod=.10*bump_(t,1.0,2.2))
        elif t<8:                                  # 2 Pogo's little trick
            lx=K(t,(4.0,0),(4.25,0),(4.42,-1),(4.82,-1),(5.0,1),(5.38,1),(5.55,.05));lz=K(t,(4.0,.42),(4.3,.75),(5.4,.75),(5.6,.40));look=np.array((lx*1.4,-.75 if abs(lx)<.5 else -.6,lz));inn=sm((t-6.62)/.3)
            a=sm((t-5.55)/.42);b=sm((t-6.0)/.65);r=mixv(edge[1],hb+np.array((.035,.03,.03)),a)
            if b>0: r=np.array(K(b,(0,tuple(hb+np.array((.035,.03,.03)))),(.45,(.235,.36,.80)),(1,tuple(peek+np.array((-.03,-.05,-.12))))))
            if t>5.97: bp=np.array(K(b,(0,tuple(hb)),(.45,(.235,.33,.83)),(1,tuple(peek))));H['banana']=(bp,tuple(rb*(1-b)+R1*b),qb*(1-.06*b))
            wsl=.006*math.sin(t*30)*inn
            pogo(mixv(look,(-.55+.0*t,-1.6,1.75),inn),[edge[0],tuple(r)],wag=.25+.5*inn,wagf=16,ears=.55*bump_(t,4.1,5.6)-.10*inn,wideeye=.5*(1-inn)+.3*inn,squint=.35*bump_(t,4.4,5.9),brow=.5+.9*inn,smile=1,jaw=.10*(1-inn)+.10*inn,tongue=0,tilt=.10*lx+.13*inn*math.sin(t*2.4),by=-.02-.045*a*(1-b),pitch=.16*a*(1-b),headz=.008*inn)
            bf=np.array((-1.6,.4,1.5));s.kid(th,t,tl,K(t,(4,-.55),(6.9,-.55),(7.2,.2)),mixv(bf,(0,.4,.9),sm((t-7.05)/.25)),smile=.7,brow=.8,hold=.8)
            q=sm((t-6.62)/.22);s.kid(mi,t,ml,K(t,(4,.55),(6.55,.55),(6.9,-.55)),mixv((1.7,.4,1.45),(pl[0]+.05,.45,.88),q),smile=.7-.35*q,brow=.6+.7*q,wideeye=.8*q,hold=.75,lean=.06*q,hands=[mixv(rest(-1),(-.175,-.135,.66),sm((t-6.75)/.25)),None],hk=('open' if q>.5 else 'relax','relax'),palm=((.2,-1,.1) if q>.5 else None,None))
            u=sm((t-4)/1.6);v=sm((t-6.1)/.7);aim(cam,mixv(mixv((0,-3.85,1.20),(0,-3.5,1.17),u),(.10,-3.25,1.16),v),mixv((0,.35,.80),(.10,.45,.86),v),mix(25,21,v),fstop=3.4,focus=(0,.4,.8))
        elif t<18:                                 # 3 missing fruit, 4 let the child think
            H['banana']=(back,tuple(R1),1.2);ask=sm((t-13.2)/.3);th4=sm((t-14.75)/.3)*(1-sm((t-17.5)/.3))
            sh=sm((t-8.45)/.25);s.kid(th,t,tl,.42,mixv(B+np.array((.05,0,.02)),mixv(V,B,th4),sm((t-10.6)/.35)*(1-0*ask)),smile=.7-.75*sh*(1-sm((t-11)/.6))-.15,brow=.4+.9*sh,wideeye=.9*sh*(1-sm((t-11)/.8)),lean=.10*sh*(1-ask)+.09*th4,tilt=-.07*th4,hands=[mixv(rest(-1),(-.085,-.125,.690),sh*(1-sm((t-10.8)/.4))),mixv(mixv(rest(1),(.085,-.125,.690),sh*(1-sm((t-10.8)/.4))),(.045,-.128,.672),th4)],hk=('open' if 8.6<t<11 else 'relax','open' if 8.6<t<11 else 'point' if th4>.5 else 'relax'),palm=((.9,.4,0) if t<11 else None,(-.9,.4,0) if t<11 or th4>.3 else None),pole=[(-.7,.3,-.8),(.7,.3,-.8)])
            pts=[np.array(H[k][0]) for k in('grapes','apple','orange','pear')];j=min(max(int((t-14.75)/.62),0),3);k1=max(j-1,0);a=sm(((t-14.75)-.62*j)/.22) if t>14.75 else 1;tg=mixv(pts[k1],pts[j],a) if t>14.75 else pts[0]
            pt=sm((t-14.4)/.3)*(1-sm((t-17.35)/.3));s.kid(mi,t,ml,-.42,mixv(mixv(B,V,ask),tg,.85*pt),smile=.45+.4*ask,brow=.7+.3*ask,wideeye=.4*(1-ask),tilt=.09*ask*(1-pt),lean=.03+.10*pt,hands=[mixv((-.17,-.13,.50),toward(ml,-.42,-1,tg,.205),pt),mixv(rest(1),(.17,-.10,.70),bump_(t,13.3,14.6))],hk=('point' if pt>.4 else 'relax','open' if 13.5<t<14.4 else 'relax'),palm=((0,-.2,-1),(-.1,1,0) if 13.5<t<14.4 else None))
            gg=max(bump_(t,14.3,17.6),0)**.4 if 14.3<t<17.6 else 0;sk=.010*math.sin(t*27)*gg
            pogo(mixv((-.9 if t<11 else .9,-1.8,1.55),(0,-3,.9),gg),[(-.045+sk*.5,.365,.800,gg) if gg>.02 else None,None],wag=.5+.4*gg,wagf=15,ears=-.05+.25*gg,brow=1.1,wideeye=.25*(1-gg),squint=.75*gg,smile=1,tilt=.10*math.sin(t*1.7)*(1-gg),nod=.06*gg,squash=sk*.8,headz=sk*.5)
            u=sm((t-8.9)/1.6);aim(cam,mixv((0,-3.1,1.16),(0,-4.15,1.24),u),mixv((0,.10,.62),(0,.10,.72),u),mix(20.5,27.2,u),fstop=5,focus=(0,.1,.62))
        else:                                      # 5 the answer, 6 happy ending
            a=sm((t-18.35)/.65);b=sm((t-22.05)/.55);up=np.array((.232,.31,.815));wg=.02*math.sin(t*9)*(1-b)
            p1=np.array(K(a,(0,tuple(back)),(.5,(.33,.50,.66)),(1,tuple(up))));bp=mixv(p1,hb,b)+np.array((0,0,.12*math.sin(math.pi*b)+.03*bump_(t,22.60,22.85)));rr=mixv(R1*(1-a)+np.array((.1,-1.25,.1))*a,rb,b)
            H['banana']=(bp+np.array((wg,0,0)),tuple(rr+np.array((0,2.5*wg,0))),mix(1.2,qb,a));rch=bp+np.array((-.045,.03,-.065));oo=bump_(t,20.5,21.5);fin=sm((t-22.75)/.3)
            ln=sm((t-22.0)/.4)*(1-sm((t-22.75)/.3));pogo(mixv(mixv((0,-3,.95),V,.5),mixv((.25,-1.2,.7),V,fin),b),[edge[0] if t>20.45 and oo<.2 or t<20.4 else (-.075,.345,.715,sm((t-20.45)/.2)*(1-sm((t-21.35)/.2))),tuple(rch)+(1-sm((t-22.65)/.25),)],by=-.02-.045*ln,pitch=.16*ln,wag=.8,wagf=13,ears=.2+.75*pop(t,18.9)*(1-b)+.3*fin,wideeye=1.1*sm((t-18.7)/.25)*(1-b),brow=1.2,smile=1,jaw=.15+.35*fin,tongue=.8*fin,tilt=.12*oo,squint=0,nod=.05*oo)
            tq=sm((t-18.95)/.25);lkp=np.array((.12,.35,.95));yay=max(bump_(t,23.75,24.1),bump_(t,24.2,24.55));p=sm((t-19.15)/.22)*(1-sm((t-21.6)/.3));wv=sm((t-23.3)/.3)
            s.kid(th,t,tl,mix(.42,.62,tq)*(1-.65*fin),mixv(mixv(B,lkp,tq),V,fin),smile=.45+.5*tq,brow=.5+.6*tq,wideeye=.6*tq*(1-fin),z=.045*max(bump_(t,19.2,19.5),yay),hands=[mixv(rest(-1),(-.195,-.085,.80),wv),mixv(rest(1),toward(tl,.62,1,(.1,.45,.92)),p)],hk=('open' if wv>.3 else 'relax','point' if p>.35 else 'relax'),palm=((.35*math.sin(t*13),1,0) if wv>.3 else None,(0,0,-1) if p>.35 else None),pole=[(-.8,.2,-.9),None])
            C=clap(t,3.4,.61) if t>23.0 else dict(hands=[mixv((-.17,-.13,.50),(-.12,-.15,.62),bump_(t,19,21.5)),None],hk=('relax','relax'));lf=bump_(t,20.95,21.95)
            s.kid(mi,t,ml,mix(-.42,-.62,tq)*(1-.65*fin),mixv(mixv(B,lkp,tq),V,fin),smile=.6+.4*tq,brow=.5+.4*tq,laugh=.55*lf,z=.045*yay,tilt=.07*fin,**C)
            if 18.5<t<21: s.sp.burst(t,18.95,up+np.array((0,-.05,.0)),1.3,.55,.028,0,28)
            if t>22.5: s.sp.burst(t,22.62,hb+np.array((0,-.1,.05)),1.2,.6,.028,0,26);s.sp.burst(t,23.45,(0,.2,1.25),1.5,.95,.032,26,34)
            u=sm((t-18)/.9)*(1-sm((t-21.75)/.6));aim(cam,mixv((0,-4.15,1.24),(.05,-3.8,1.22),u),mixv((0,.10,.72),(.05,.2,.80),u),mix(27.2,27.5,u),fstop=4.5,focus=(0,.3,.7))
        g.place(**H)
