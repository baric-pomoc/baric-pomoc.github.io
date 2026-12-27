"""Sharing is fun!  (playroom, friendship)"""
from act import *
from ep1 import vis,mix
import worlds
A=.150;R0=.024;F=R0+A/2          # block size, rug height, block centre when resting
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(6,cam);s.g=worlds.Playroom();s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.sp=Sparks(60)
        s.B={c:worlds.Block(c,k) for c,k in(('red','star'),('blue','heart'),('yellow','ring'),('green','star'),('purple','heart'),('orange','star'))}
    def pg(s,t,pl,yaw,look,paws=(None,None),**k):
        a=dict(sit=1);a.update(k);s.pet(s.po,t,pl,yaw,look,reach=[None if p is None else tuple(rt(pl,yaw,p[:3]))+((p[3],) if len(p)>3 else()) for p in paws],**a)
    def hold(s,loc,yaw,p,r=.100):
        """two-handed grip targets around a block centre"""
        q=rt(loc,yaw,p);return [q+np.array((-r,.012,-.005)),q+np.array((r,.012,-.005))]
    def frame(s,t):
        s.meta={};s.g.animate(t);s.sp.off();th,mi,po,cam,B=s.th,s.mi,s.po,s.cam,s.B;V=np.array((0,-5,.9))
        P={c:((0,-50,0),(0,0,0)) for c in B};grip=dict(hk=('open','open'),palm=((1,.1,0),(-1,.1,0)))
        if t<8:                                    # 1 the problem, 2 Mira's reaction
            pl=(0,0);hg=sm((t-2.55)/.35);tap=(1-sm((t-1.35)/.3));by=.045*abs(math.sin(t*7.2))*tap
            r0=np.array((-.115,-.43,F+by));b0=np.array((.115,-.43,F+.045*abs(math.cos(t*7.2))*tap));sq=.008*math.sin(t*3.2)*hg;rk=.10*math.sin(t*3.2)*sm((t-5)/.6)*(1-sm((t-7)/.6))
            rh=np.array((-.079,-.285+sq,.235));bh=np.array((.079,-.285+sq,.235));P['red']=(mixv(r0,rh,hg),(0,0,mix(.18,.12,hg)));P['blue']=(mixv(b0,bh,hg),(0,0,mix(-.22,-.12,hg)))
            pw=[mixv(np.array(P['red'][0])+np.array((-.03,.02,.085)),(-.085,-.385,.255),hg),mixv(np.array(P['blue'][0])+np.array((.03,.02,.085)),(.085,-.385,.255),hg)]
            u=np.clip((t-.05)/1.35,0,1);x=1.02-.58*(1-(1-u)**1.6);mv=1-sm((t-1.15)/.25);ml=(x,.10);W=stride(t*1.7,mv);yw=K(t,(.8,-1.2),(1.4,-.50));sad=sm((t-3.55)/.35)*(1-.8*sm((t-6.75)/.4));hop_=sm((t-6.75)/.4)
            fm=np.array((ml[0],ml[1]-.1,.85));lookM=mixv((0,-.2,.55),(0,-.45,.25),.7*bump_(t,3.4,5.0));inv=bump_(t,1.35,2.75);W['hands'][0]=mixv(mixv(W['hands'][0],toward(ml,yw,-1,(0,-.4,.35),.195),inv),(-.045,-.135,.50),max(sad,hop_));W['hands'][1]=mixv(W['hands'][1],(.045,-.135,.50),max(sad,hop_))
            s.kid(mi,t,ml,yw,lookM,smile=.95-1.12*sad*(1-.0)+.0*hop_,brow=.6-.1*sad+.4*hop_,brow_ang=.85*sad+.35*hop_,tilt=.10*inv-.09*sad+.08*hop_,nod=.10*sad,wideeye=.35*hop_,hk=('open' if inv>.4 else 'relax','relax'),palm=((.2,.3,1) if inv>.4 else(.5,.8,0) if sad>.4 else None,(-.5,.8,0) if sad>.4 else None),**W)
            lkb=np.array((0,-.42,.16));L=mixv(lkb,fm,sm((t-1.55)/.25));L=mixv(L,V*.6+fm*.4,bump_(t,2.9,4.0)*.6) if t<4 else mixv(mixv(fm,(-.42,-.1,.85),sm((t-5.35)/.25)),mixv(lkb,fm,sm((t-7.2)/.3)),sm((t-6.55)/.25))
            gl=sm((t-6.4)/.5);s.pg(t,pl,0,L,pw,wag=.7*(1-hg)+.15*hg,wagf=11,ears=.25+.35*tap*abs(math.sin(t*7.2))+.35*bump_(t,2.5,3.3)-.22*gl,wideeye=.35+.5*bump_(t,2.45,3.6),brow=.6+.5*hg,smile=1-.75*hg,jaw=.45*(1-hg),tongue=.8*(1-hg),tilt=.09*math.sin(t*3.5)*tap+.10*gl,squash=.03*bump_(t,2.7,3.1),headz=-.008*hg)
            if t<4: vis(th,False)
            else: q=sm((t-5.0)/.25)*(1-sm((t-6.85)/.3));u2=np.clip((t-3.7)/.9,0,1);xt=-.92+.48*(1-(1-u2)**1.6);m2=1-sm((t-4.4)/.2);tl=(xt,.10);W=stride(t*1.7+.3,m2);yt=K(t,(4.1,1.2),(4.6,.50));W['hands'][1]=mixv(W['hands'][1],toward(tl,yt,1,(-.02+.09*math.sin((t-5.3)*5)*(5.3<t<6.6),-.32,.26),.205),q);s.kid(th,t,tl,yt,mixv(mixv((ml[0],ml[1],.85),(0,-.35,.3),sm((t-4.8)/.25)),(0,-.2,.6),sm((t-5.9)/.3)),smile=.65,brow=.7,brow_ang=.25,lean=.09*q,tilt=.05,hk=('relax','point' if q>.35 else 'relax'),palm=(None,(0,0,-1) if q>.35 else None),**{k:v for k,v in W.items() if k!='lean'})
            if t<2.75: u=sm(t/2.75);aim(cam,mixv((.06,-4.1,1.02),(.10,-3.9,.98),u),(.12,0,.62),28,fstop=3.6,focus=(0,-.3,.4))
            elif t<4: u=(t-2.75)/1.25;aim(cam,mixv((.10,-2.95,.74),(.08,-2.70,.72),sm(u)),(.10,0,.50),25,fstop=3,focus=(0,-.3,.4))
            else: u=sm((t-4)/4);aim(cam,mixv((0,-4.5,1.08),(0,-4.2,1.03),u),(0,0,.66),29,fstop=4,focus=(0,-.1,.6))
        elif t<13:                                 # 3 the funny accident
            pl=(-.17,.02);yw=.72;T=np.array((.10,-.33));P['blue']=((*T,F),(0,0,.25))
            def carry(a,b,t0,t1,h): u=sm((t-t0)/(t1-t0));return mixv(a,b,u)+np.array((0,0,h*math.sin(math.pi*min(u*1.0,1))))
            rs=np.array((-.10,-.36,F));P['red']=(carry(rs,(T[0]+.012,T[1],F+A),8.25,9.25,.22),(0,0,mix(-.3,.12,sm((t-8.3)/.9))))
            ys=np.array((.36,-.30,F));P['yellow']=(carry(ys,(T[0]-.028,T[1]-.01,F+2*A),9.65,10.6,.30),(0,0,mix(.9,-.12,sm((t-9.7)/.8))))
            wb=sm((t-10.55)/.3)*(1-sm((t-11.42)/.05));a=.085*math.sin((t-10.55)*13)*wb*(.5+.8*(t-10.55))
            if t>10.55 and t<11.35:
                for c,k in(('red',1),('yellow',2)): p,r=P[c];P[c]=(np.array(p)+np.array((A*k*a*.75,0,-.004*k*abs(a))),(0,a*(.6+.4*k),r[2]))
            if t>=11.35:                            # ballistic tumble, two soft bounces, settle flat
                for c,k,e,sp_,ax in(('red',1,(.34,-.50),math.pi/2,1),('yellow',2,(-.075,-.62),-math.pi,1)):
                    d=.34+.12*k;u=np.clip((t-11.35)/d,0,1);z0=F+A*k;zz=z0+(F-z0)*u*u+.05*math.sin(math.pi*u)*k;v=t-11.35-d
                    if v>0: zz=F+.055*bump_(v,0,.24)+.018*bump_(v,.24,.38)
                    r_=sm(u)*sp_+.10*math.sin(v*24)*math.exp(-v*9)*(v>0);ed=.030*abs(math.sin(2*r_));P[c]=((*mixv((T[0],T[1]),e,min(u*1.0+.0,1)),zz+ed),(0,r_,mix(.12,.45*k,sm(u))))
                j=max(0,1-(t-11.35)/.4);P['blue']=((T[0]-.05*sm((t-11.35)/.25),T[1]+.02*sm((t-11.35)/.25),F),(0,.06*math.sin(t*40)*j,.25+.35*sm((t-11.35)/.3)))
            h1=sm((t-8.05)/.2)*(1-sm((t-9.3)/.25));h2=sm((t-9.45)/.2)*(1-sm((t-10.6)/.2));rp,yp=np.array(P['red'][0]),np.array(P['yellow'][0]);hld=lambda p:[p+np.array((-.080,.035,.0)),p+np.array((.030,.085,.0))]
            w=max(h1,h2);src=rp if t<9.38 else yp;pw=[(*q,w) for q in hld(src)] if w>.01 else [None,None];shk=sm((t-11.4)/.12)
            if t>11.4: pw=[(-.27,-.20,.36,sm((t-11.5)/.2)*(1-sm((t-12.75)/.2))),(-.02,-.30,.36,sm((t-11.5)/.2)*(1-sm((t-12.75)/.2)))]
            top=src+np.array((0,0,.05)) if t<10.6 else np.array((T[0]+.1*a,T[1],.42));L=mixv(top,mixv((.05,-.55,.10),(.5,-3.5,.9),sm((t-11.95)/.25)),shk);pr=bump_(t,10.5,11.0)
            s.pg(t,pl,yw-.35*shk,L,pw,by=-.03*w,pitch=.12*w,wag=.35+.4*pr,wagf=12,ears=.2+.9*pop(t,11.38,.35)*(1-.6*sm((t-12.4)/.4)),wideeye=.35+.9*shk,squint=.45*w*(1-shk),brow=.7+.7*shk,smile=.9-.7*shk,jaw=.50*shk*(1-sm((t-11.85)/.1)),tongue=.55*w,tilt=.10*math.sin(t*2.6)*w,z=.05*bump_(t,11.42,11.66),nod=0)
            su=sm((t-11.45)/.15);tk=np.array((T[0],T[1],.35));ml=(.45,.36);tl=(-.47,.40)
            hc=lambda sx:mixv(mixv(rest(sx),(sx*.045,-.135,.50),1),(sx*.105,-.135,.640),su)
            s.kid(mi,t,ml,-.42,tk,smile=.45-.35*su,brow=.6+.7*su,wideeye=.95*su,hands=[hc(-1),hc(1)],hk=('open' if su>.4 else 'relax',)*2,palm=((.9,.4,0),(-.9,.4,0)),jaw=.40*su*(1-sm((t-12.5)/.3)),z=.025*bump_(t,11.42,11.65));s.kid(th,t,tl,.42,tk,smile=.55-.4*su,brow=.6+.7*su,wideeye=.9*su,jaw=.35*su*(1-sm((t-12.5)/.3)),hands=[mixv(rest(-1),(-.17,-.12,.66),su),mixv(rest(1),(.17,-.12,.66),su)],hk=('open' if su>.4 else 'relax',)*2,palm=((.2,1,0),(-.2,1,0)) if su>.4 else(None,None),z=.025*bump_(t,11.45,11.7))
            u=sm((t-8)/3);v=sm((t-11.4)/.5);aim(cam,mixv(mixv((.03,-3.75,.92),(.03,-3.45,.90),u),(.0,-3.8,.95),v),(.0,0,.53),28,fstop=3.6,focus=(0,-.2,.4))
        elif t<18:                                 # 4 the solution
            pl=(-.19,-.02);py=.62;ml=(.36,.03);my=-.62;red0=np.array((.27,-.40,F));gr=sm((t-13.25)/.3);lf=sm((t-13.6)/.45);dn=sm((t-15.0)/.4);rp=mixv(mixv(red0,(.17,-.22,.335),lf),(.33,-.42,F),dn);P['red']=(rp,(0,0,mix(.45,-.45,lf)))
            ps=sm((t-14.55)/.55);P['blue']=(mixv((.075,-.40,F),(-.04,-.34,F),ps),(0,0,mix(.6,.35,ps)))
            yl0=np.array((-.17,-.36,F));pk=sm((t-15.35)/.45);gv=sm((t-16.05)/.75);yp=mixv(mixv(yl0,(-.045,-.225,.275),pk),(.155,-.185,.345),gv)+np.array((0,0,.03*math.sin(math.pi*gv)));P['yellow']=(yp,(0,0,mix(.9,-.1,pk)))
            tk=sm((t-16.55)/.25);G1=s.hold(ml,my,rp);G2=s.hold(ml,my,yp)
            hd=[mixv(mixv(rest(-1),G1[0],gr),rt(ml,my,np.array(P['blue'][0])+np.array((.09,.03,.03))),sm((t-14.4)/.18)*(1-sm((t-15.05)/.2))),mixv(rest(1),G1[1],gr)]
            opn=sm((t-15.55)/.3);off=mixv((-.10,-.185,.43),G2[0],tk),mixv((.03,-.215,.43),G2[1],tk);hd=[mixv(hd[0],off[0],opn),mixv(hd[1],off[1],opn)]
            pf=np.array((pl[0]+.05,pl[1]-.1,.55));mf=np.array((ml[0]-.05,ml[1]-.1,.62));KN=dict(KNEEL);KN['crouch']=.185;KN['lean']=.16+.12*gr*(1-lf)+.10*bump_(t,14.4,15.2)+.10*dn*(1-opn)
            s.kid(mi,t,ml,my,mixv(mixv(rp,pf,sm((t-13.75)/.3)),yp,.5*bump_(t,16.0,17.0)),smile=.95,brow=.6+.3*bump_(t,13.8,15.4),tilt=.09*sm((t-13.9)/.3),hands=hd,hk=('open','open'),palm=((1,.1,0),(-1,.1,0)) if opn<.3 or tk>.5 else((.3,.2,1),(-.3,.2,1)),**KN)
            hp=sm((t-14.9)/.5);w=sm((t-15.2)/.2)*(1-sm((t-16.95)/.3));pw=[tuple(yp+np.array((-.085,.02,-.02)))+(w,),tuple(yp+np.array((.0,.085,-.03)))+(w*(1-.6*gv),)] if w>.01 else [None,None]
            H=.0;s.pg(t,pl,py,mixv(mixv(mf,yp,bump_(t,15.3,16.0)),mf,gv),pw,by=-.03*w,pitch=.10*w,wag=.2+.7*hp,wagf=6+8*hp,ears=-.12*(1-hp)+.35*hp+.2*bump_(t,16.7,17.4),wideeye=.55,brow=.9,smile=.15+.85*hp,jaw=.30*hp*(1-bump_(t,16.6,17.5)),tongue=.6*hp,tilt=.12*(1-hp)+.08*hp*math.sin(t*3),nod=.10*(1-hp))
            s.kid(th,t,(-.40 if t<15.5 else -.47,.42),.35,mixv(mf,yp,sm((t-15.8)/.3)),smile=.55+.4*hp,brow=.6,hands=[None,mixv(rest(1),(.03,-.12,.52),1)],palm=(None,(-.3,1,0)))
            if t<15.5: u=sm((t-13)/2.5);aim(cam,mixv((.08,-3.9,.98),(.07,-3.65,.95),u),(.05,0,.55),28,fstop=3.6,focus=(.1,-.2,.5))
            else: u=sm((t-15.5)/2.5);aim(cam,mixv((.05,-2.75,.68),(.06,-2.50,.66),u),(.065,-.05,.44),27,fstop=3,focus=(.03,-.2,.4))
        else:                                      # 5 teamwork, 6 the lesson
            Y=-.40;base=dict(red=(-.155,Y,F),blue=(0,Y,F),green=(.155,Y,F),yellow=(-.078,Y,F+A),purple=(.078,Y,F+A),orange=(0,Y,F+2*A));rz=dict(red=.03,blue=-.04,green=.02,yellow=-.05,purple=.04,orange=.0)
            for c in base: P[c]=(np.array(base[c]),(0,0,rz[c]))
            t6=t>=22;ml=(.43,-.10);tl=(-.43,-.10);my,ty=-.55,.55;pl=(0,.02);yS=np.array((.30,-.30,.33));pS=np.array((-.30,-.30,.33));KN=dict(KNEEL);KN['crouch']=.175
            def place(c,start,t0,t1): u=sm((t-t0)/(t1-t0));return mixv(start,base[c],u)+np.array((0,0,.09*math.sin(math.pi*u)))+np.array((0,0,.006*math.sin(max(t-t1,0)*40)*math.exp(-max(t-t1,0)*14)))
            if not t6:
                P['purple']=(place('purple',yS,18.15,18.75),(0,0,.04));P['yellow']=(place('yellow',pS,18.55,19.15),(0,0,-.05));P['orange']=(place('orange',(.10,-.30,.24),19.25,20.0),(0,0,mix(.4,0,sm((t-19.3)/.6))))
            cel=sm((t-20.15)/.2);J=max(bump_(t,a,a+.34) for a in(20.25,20.65,21.05)) if t<22 else max(bump_(t,24.0,24.35),0);LK=np.array((0,Y,.40))
            if not t6:
                gm=1-sm((t-18.85)/.2);gt=1-sm((t-19.25)/.2);up=[(-.185,-.085,.80),(.185,-.085,.80)]
                G=s.hold(ml,my,np.array(P['purple'][0]));hm=[mixv(mixv(rest(-1) if i==0 else rest(1),G[i],gm),up[i],cel) for i in(0,1)];T_=s.hold(tl,ty,np.array(P['yellow'][0]));ht=[mixv(mixv(rest(-1) if i==0 else rest(1),T_[i],gt),up[i],cel) for i in(0,1)];hk=('open','open')
                KM={**KN,'crouch':KN['crouch']*(1-cel),'lean':KN['lean']*(1-cel)};fe=[tuple(mixv(a,b,cel)) for a,b in zip(KN['feet'],((-.052,0,0,0),(.052,0,0,0)))];KM['feet']=fe;pole=[(-.8,.2,-.9),(.8,.2,-.9)] if cel>.4 else None
                pmM=((1,.1,0),(-1,.1,0)) if gm>.5 else ((.2,1,0),(-.2,1,0)) if cel>.4 else (None,None);pmT=((1,.1,0),(-1,.1,0)) if gt>.5 else ((.2,1,0),(-.2,1,0)) if cel>.4 else (None,None)
                s.kid(mi,t,ml,my+.2*cel,mixv(LK,V,.6*cel),smile=1,brow=.6+.3*cel,hands=hm,hk=hk if gm>.4 or cel>.4 else('relax','relax'),palm=pmM,z=.055*J,pole=pole,**KM);s.kid(th,t,tl,ty-.2*cel,mixv(LK,V,.7*cel),smile=1,brow=.6+.3*cel,hands=ht,hk=hk if gt>.4 or cel>.4 else('relax','relax'),palm=pmT,z=.055*J,pole=pole,**KM)
                w=1-sm((t-20.05)/.2);op=np.array(P['orange'][0]);pw=[(*(op+np.array((-.080,.04,-.01))),w),(*(op+np.array((.080,.04,-.01))),w)] if cel<.5 else [(-.21,-.05,.62,cel),(.21,-.05,.62,cel)]
                cn=bump_(t,19.2,20.1);s.pg(t,pl,0,mixv(op+np.array((0,-.12,.0)),V,cel),pw,by=-.035*w,pitch=.10*w,wag=.8,wagf=13,ears=.25+.5*cel+.4*J,squint=.45*cn,wideeye=.5*cel,brow=.9,smile=1,jaw=.10+.5*cel,tongue=.4+.4*cel,z=.06*J,squash=-.03*J,tilt=.06*cn)
                s.sp.burst(t,20.12,(0,.25,1.02),1.6,.95,.032,0,60);u=sm((t-18)/4);aim(cam,mixv((0,-4.35,1.04),(0,-4.15,1.02),u),(0,0,.62),29,fstop=4.4,focus=(0,-.3,.4))
            else:
                for c in P: P[c]=(np.array(base[c])+np.array((-.29,.42,0)),(0,0,rz[c]))
                pl=(-.10,-.22);ml=(.33,-.16);my=-.70;py=.55;ct=np.array((.105,-.285,.515));hi=sm((t-22.1)/.42)*(1-sm((t-23.35)/.45));sm_=sm((t-22.75)/.35);wind=.05*bump_(t,22.15,22.6);HP=ct+np.array((-.028-wind,-.004,0));HM=ct+np.array((.020+wind,.004,-.035));pu=.03*bump_(t,22.62,22.95);end=sm((t-22.85)/.3);dnn=1-sm((t-24.0)/.3)*0
                s.pg(t,pl,py*(1-.45*end),mixv((ml[0]-.05,ml[1]-.1,.62),V,end),[(-.23,-.38,.10,0),(*(HP-np.array((pu,0,-pu*.3))),hi)],wag=.95,wagf=14,ears=.3+.5*bump_(t,22.5,23.0)+.4*J,wideeye=.45,brow=1,smile=1,jaw=.45*(t<22.9 or t>24.3),tongue=.85,z=.03*J,tilt=.07*math.sin(t*2.6))
                KM={**KN,'crouch':.150,'lean':.05};h=mixv(rest(-1),rt(ml,my,HM+np.array((pu,0,pu*.3))),hi);s.kid(mi,t,ml,my*(1-.25*end),mixv((pl[0]+.05,pl[1]-.1,.55),V,end),smile=1,brow=.7,tilt=-.07,hands=[h,None],hk=('open' if hi>.3 else 'relax','relax'),palm=((-.9,-.5,0) if hi>.3 else None,None),pole=[(-.5,.3,-.9),None],**KM)
                s.kid(th,t,(-.44,.20),.35,mixv((.05,-.3,.55),V,end),smile=1,brow=.7,z=.045*J,**clap(t))
                s.sp.burst(t,22.55,ct+np.array((0,-.05,.03)),.95,.42,.026,0,24);s.sp.burst(t,23.5,(0,.1,1.1),1.5,.9,.032,24,36);u=sm((t-22)/3);aim(cam,mixv((0,-3.75,.92),(0,-4.05,.98),u),mixv((.02,0,.56),(0,0,.62),u),28.5,fstop=4,focus=(0,-.2,.5))
        for c,(p,r) in P.items(): B[c].put(p,r)
