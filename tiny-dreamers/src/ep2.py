from act import *
from ep1 import vis,mix
FL=np.array((.62,.72,0.));TR=np.array((-.42,1.15,0.));CN=np.array((.36,-.02,0.));R=.085
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(2,cam);s.g=Garden(tree=(TR[0],TR[1]));s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.sp=Sparks(70)
        gm=mat('gold','#ffc21a',rough=.22,metal=.35,emit=.55,spec=.6);s.st=[star_mesh('star%d'%i,R,gm) for i in range(3)]
        st=mat('stem2','#4f9a3a',rough=.7);s.big=flower('big',[st,mat('pp','#ff6fae',rough=.55,sheen=.3,noise=(30,.08)),mat('pc','#ffd04a',rough=.8,bump=('noise',300,.6))],.50,3);s.big.location=FL
        for dx,dy,k,q in((-.20,.12,'daisy',1.7),(.24,.10,'cosmos',1.5),(.34,-.02,'daisy',1.5),(-.12,-.10,'lav',1.2),(.14,-.12,'daisy',1.2),(-.28,-.02,'tulip2',1.3),(.05,.22,'lav',1.7),(.44,.12,'tulip',1.5)): s.g.put(FL[0]+dx,FL[1]+dy,k,q)
        s.can=watering_can(tuple(CN),.25)
        for dx,dy,k in((.30,.16,'daisy'),(.38,.30,'cosmos'),(-.42,.42,'daisy'),(.10,.42,'lav')): s.g.put(CN[0]+dx,CN[1]+dy,k,1.)
    def frame(s,t):
        s.meta={};s.g.animate(t);s.sp.off();th,mi,po=s.th,s.mi,s.po;cam=s.cam
        s.big.rotation_euler=(.02*math.sin(t*1.7),.03*math.sin(t*1.3),0);head=FL+np.array((0,-.03,.50));A=s.st;br=.8+.2*math.sin(t*3.14)
        for o in A: o.hide_render=True
        s.can.location=tuple(CN)
        vis_can=True
        if t<3:                    # --- 1 THE CHALLENGE
            vis(mi,False);pl=np.array((-.05,-.30));fly=sm((t-.95)/.75);g0=np.array((.20,-.82,.13));p=g0*(1-fly)+np.array((1.25,.9,.75))*fly+np.array((0,0,.75*math.sin(math.pi*fly)))
            conf=sm((t-1.0)/.4);lk=mixv(p,(-.8+1.6*math.sin((t-1.2)*2.4)*1.0,-2.2,.7),sm((t-1.55)/.25))
            if t>=1.8: lk=mixv((-.9,-1.6,.5),(-.4,-.1,.85),sm((t-1.95)/.3))
            aim(cam,mixv((0,-5.4,1.10),(.0,-2.9,.72),sm(t/1.8)),mixv((0,0,.88),(.02,-.2,.56),sm(t/1.8)),mix(33,27,sm(t/1.8)),fstop=3.5,focus=(0,-.4,.5)) if t<1.8 else aim(cam,mixv((-.16,-3.6,.80),(-.16,-3.4,.80),sm((t-1.8)/1.2)),(-.16,0,.67),26,fstop=3.2,focus=(-.2,-.1,.6))
            if fly<.99: s.star(0,A[0],R,p,t*2.2,1.0*(1-sm((fly-.8)/.2)),br,t)
            s.pet(po,t,pl,.12,lk,wag=.5*(1-conf)+.1,ears=.5+.4*conf,wideeye=.7,brow=1.1,smile=.3,tilt=.20*sm((t-1.0)/.4)*(1 if t<1.8 else .3),z=.05*bump_(t,.95,1.2))
            if t<1.8: vis(th,False)
            else: q=sm((t-1.85)/.25);tl=(-.42,.18);s.kid(th,t,tl,.22,(-.1,-5,1.),smile=.85,brow=.8,wideeye=.3,tilt=.05,lean=.04,hands=[mixv(rest(-1),(-.205,-.100,.735),q),None],hk=('three' if q>.3 else 'relax','relax'),palm=((.0,-1,0) if False else (0,1,0),None),pole=[(-.8,.2,-.9),None])
            s.sp.twinkle(t,[(-.75,.5,.35),(.62,.4,.5),(.5,1.6,.75),(-.5,1.7,.55),(.9,.9,.3),(-.25,1.2,.95),(.25,.6,.22),(-.95,1.3,.6)],.045)
        elif t<9:                  # --- 2 STAR ONE, BEHIND THE FLOWER
            s.can.location=(3.,3.,-3.)
            vis(th,False);vis(po,False);wk=sm((t-3.0)/.0001);u=np.clip((t-3.0)/1.15,0,1);x=-.62+.70*(1-(1-u)**1.6);mv=1-sm((t-3.95)/.25);ph=t*1.75;ml=(x,.42)
            f=sm((t-7.45)/1.1);hid=head+np.array((.075,.085,.035+.006*math.sin(t*4)));out=np.array((.40,.15,1.02));p=hid*(1-f)+out*f+np.array((.10*math.sin(math.pi*f),-.10*math.sin(math.pi*f),.10*math.sin(math.pi*f)));p[2]+=.02*f*math.sin(t*3)
            found=sm((t-6.6)/.25);look=mixv(mixv((.6,-2.5,.9),(.35,-5,1.),sm((t-3.6)/.3)*(1-sm((t-5.0)/.4))),p,max(sm((t-5.05)/.4),0));
            fe=walk(ph,.17);fe=[tuple(mixv(a,((-1,1)[i]*.052,0,0,0),1-mv)) for i,a in enumerate(fe)];ar=swing_arms(ph);yaw=K(t,(3.6,1.25),(4.2,.62));h=[mixv(ar[0],rest(-1),1-mv),mixv(mixv(ar[1],rest(1),1-mv),toward(ml,yaw,1,p if f<.05 else mixv(hid,p,f)),found*(1-.0*f))]
            think=sm((t-5.0)/.3)*(1-sm((t-6.5)/.25));h[0]=mixv(h[0],(-.075,-.120,.615),think)
            s.kid(mi,t,ml,yaw,look,smile=mix(.6,.95,found),brow=.5+.5*bump_(t,3.7,5.1)+.4*found,wideeye=.5*found,tilt=.08*think,feet=fe,z=.012*abs(math.sin(2*math.pi*ph))*mv+.04*bump_(t,6.85,7.15),hands=h,hk=('point' if think>.4 else 'relax','point' if found>.35 else 'relax'),palm=((.2,1,0) if think>.3 else None,(0,0,-1) if found>.3 else None),swing=(-.35*mv,.25*mv*math.sin(4*math.pi*ph)),pole=[(-.7,.2,-.9) if think>.2 else None,None])
            s.star(0,A[0],R,p,(t-7.45)*3.2*f if t<8.6 else (t-7.45)*3.2,1+.25*bump_(t,7.6,8.4),br*(.55+.45*f)+.5*bump_(t,7.6,8.6),t)
            s.sp.twinkle(t,[p+np.array((.05,-.06,.07)),p+np.array((-.02,-.05,.10))],.035*(1-f)+.0001);s.sp.burst(t,7.55,hid,1.2,.45,.026,4,40)
            z=sm((t-3.6)/3.2);w=sm((t-7.5)/.9);C=mixv((.26,-3.9,.95),(.36,-2.95,.88),z);T=mixv((.26,.4,.66),(.38,.5,.66),z);C=mixv(C,(.32,-3.5,1.0),w);T=mixv(T,(.32,.4,.76),w);aim(cam,C,T,28,fstop=3.2,focus=(.4,.55,.6))
        elif t<15:                 # --- 3 STAR TWO, BEHIND THE TREE
            s.can.location=(3.,3.,-3.)
            vis(mi,False);pk=sm((t-10.95)/.5);f=sm((t-12.95)/1.2);hid=TR+np.array((.02,.22,.80));peek=TR+np.array((.205,.16,.82));out=np.array((.10,.12,1.36));s1=np.array((.32,.12,1.36))
            p=mixv(hid,peek,pk);p[0]+=.012*math.sin(t*5)*pk*(1-f);p=p*(1-f)+out*f+np.array((.16*math.sin(math.pi*f),-.25*math.sin(math.pi*f),.0));o=np.array((math.cos(t*1.6),0,math.sin(t*1.6)))*.018*f
            tl=(.46,.20);yaw=-.62;pt=sm((t-9.6)/.35);look=mixv(mixv((-.2,-5,1.),TR+np.array((.1,0,.8)),sm((t-10.5)/.35)),p,sm((t-11.3)/.3));look=mixv(look,(-.1,-5,1.),sm((t-13.25)/.25)*(1-sm((t-13.85)/.3))*.8)
            tg=mixv(TR+np.array((.12,0,.80)),p,sm((t-13)/.3));s.kid(th,t,tl,yaw,look,smile=mix(.7,1,sm((t-12.2)/.2)),brow=.6+.5*sm((t-11.2)/.3),wideeye=.5*sm((t-11.2)/.3),lean=.05,z=.05*bump_(t,12.3,12.6)+.05*bump_(t,13.2,13.5),hands=[mixv(rest(-1),toward(tl,yaw,-1,tg),pt),mixv(rest(1),(.17,-.10,.70),sm((t-13.1)/.25))],hk=('point' if pt>.35 else 'relax','fist' if t>13.2 else 'relax'),palm=((0,0,-1) if pt>.3 else None,(-.3,-1,0) if t>13.2 else None))
            trn=sm((t-11.9)/.35);H=max(bump_(t,12.5,12.9),bump_(t,13.2,13.6));s.pet(po,t,(-.02,-.42),mix(.75,-.25,trn),mixv((1.6+.3*math.sin(t*2.2),-1.2,.3+.15*math.sin(t*3)),p,trn),wag=.3+.6*trn,wagf=9+4*trn,ears=.35+.4*trn+.4*H,brow=.8,wideeye=.4+.4*trn,smile=.4+.6*trn,jaw=.15+.5*trn,tongue=.8*trn,z=.12*H,tilt=.10*(1-trn)*math.sin(t*2))
            if t>12.9: s.star(1,A[1],R,p+o,(t-12.9)*3*f,1.25+.1*f*bump_(t,13.9,14.7),br+.6*bump_(t,13.9,14.8),t)
            else: s.star(1,A[1],R,p,.25*math.sin(t*3),1.25,br*(.25+.6*pk),t)
            en=sm((t-12.5)/.9);s.star(0,A[0],R,s1+np.array((.6*(1-en),0,.55*(1-en)))-o,t*1.4,en,br+.6*bump_(t,13.9,14.8),t)
            s.sp.twinkle(t,[TR+np.array((.17,-.02,.95)),TR+np.array((.20,-.02,.70))],.045*(1-f)+.0001);s.sp.burst(t,14.05,(.2,.05,1.36),1.1,.4,.024,4,36)
            z=sm((t-11.6)/1.3);aim(cam,mixv((.03,-5.2,1.18),(.06,-3.95,1.00),z),mixv((.0,0,1.10),(.06,0,.86),z),mix(33,30,z),fstop=4,focus=(.1,.4,.8))
        elif t<20:                 # --- 4 STAR THREE, ON THE WATERING CAN
            top=CN+np.array((0,0,.235+R*.90));f=sm((t-17.95)/1.1);s1=np.array((.02,.0,1.18));s2=np.array((.42,.0,1.18));m3=np.array((.22,.0,1.34));p=top*(1-f)+m3*f+np.array((-.12*math.sin(math.pi*f),-.14*math.sin(math.pi*f),0))
            H=max(bump_(t,15.35,15.72),bump_(t,15.8,16.15));tn=sm((t-15.12)/.3);pt=sm((t-16.1)/.25)*(1-sm((t-17.9)/.2))
            pl=(-.28,-.38);vis(th,False);s.pet(po,t,pl,.75*tn,mixv((-.6,-2,.6),mixv(p,(0,-5,.7),.35*bump_(t,16.2,17.1)),tn),wag=.9,wagf=14,ears=.4+.6*H+.3*tn,wideeye=.8*tn,brow=1,smile=1,jaw=.45*tn,tongue=.5,z=.17*H,squash=-.06*H,legs=(-.5*H-1.35*pt,-.5*H,.45*H,.45*H),pitch=-.05*pt,roll=.05*pt)
            s.star(2,A[2],R,p,(t-17.95)*3*f if t>17.95 else .3*math.sin(t*2),1+.2*bump_(t,18.0,18.8),br+.5*bump_(t,18.9,19.9),t);s.sp.twinkle(t,[p+np.array((.09,-.05,.06)),p+np.array((-.09,-.05,.02)),p+np.array((.02,-.06,.11))],.034)
            if t<17.2: vis(mi,False);u=(t-15)/2.2;aim(cam,mixv((-.14,-3.5,.70),(.06,-3.9,.74),sm((t-16.0)/.9)),mixv((-.16,-.2,.56),(.06,-.1,.50),sm((t-15.9)/.9)),mix(26,29,sm((t-15.9)/.9)),fstop=3.5,focus=(-.15,-.4,.5))
            else:
                ml=(.44,.50);yaw=-.30;pg=sm((t-17.3)/.25)*(1-sm((t-18.9)/.3));en=sm((t-18.1)/.9);cl=sm((t-18.9)/.3)
                s.kid(mi,t,ml,yaw,mixv(mixv(p,(.1,-5,.9),sm((t-17.45)/.2)*(1-sm((t-18.2)/.3))*.8),p,0),smile=.95,brow=.8,wideeye=.4,lean=.06,hands=[mixv(mixv(rest(-1),toward(ml,yaw,-1,top),pg),(-.030,-.135,.63),cl),mixv(rest(1),(.030,-.135,.63),cl)],hk=('point' if pg>.35 else ('open' if cl>.4 else 'relax'),'open' if cl>.4 else 'relax'),palm=((0,0,-1) if pg>.3 else ((.9,.4,0) if cl>.3 else None),(-.9,.4,0) if cl>.3 else None),z=.04*bump_(t,19.0,19.3))
                s.star(0,A[0],R,s1+np.array((-.55*(1-en),0,.6*(1-en))),t*1.4,en,br+.5*bump_(t,18.9,19.9),t);s.star(1,A[1],R,s2+np.array((.55*(1-en),0,.6*(1-en))),t*1.4+1,en,br+.5*bump_(t,18.9,19.9),t);s.sp.burst(t,19.0,(.22,-.05,1.25),1.2,.5,.026,4,50)
                u=(t-17.2)/2.8;aim(cam,mixv((.08,-4.3,.92),(.08,-4.6,1.0),sm((t-17.8)/1.2)),mixv((.09,0,.60),(.09,0,.76),sm((t-17.8)/1.2)),29,fstop=3.5,focus=(.3,.1,.5))
        else:                      # --- 5 CELEBRATION
            s.can.location=(3.,3.,-3.);c=[20.2,20.68,21.1];V=np.array((0,-5,.95));mg=sm((t-23.35)/.7);jy=max(bump_(t,23.25,23.62),bump_(t,23.68,24.02));wv=sm((t-24.0)/.25)
            for i in range(3):
                q=np.array(((-.30,0,.30)[i],-.05,(1.24,1.34,1.24)[i]+.018*math.sin(t*2.4+i)));k=bump_(t,c[i]-.02,c[i]+.45);a=(t-23.35)*5+i*2.094;ce=np.array((0,-.30,1.02));orb=ce+np.array((math.cos(a),.3*math.sin(a),math.sin(a)*.8))*.17*(1-.75*mg);p=mixv(q,orb,mg);s.star(i,A[i],R,p,t*1.1+3.14*k,(1+.45*k)*(1-.35*mg),br+.8*k+.3*mg,t)
            n=sum(t>=x-.05 for x in c);hk='fist' if n==0 else('point','two','three')[n-1];r_=sm((t-20.0)/.2)*(1-sm((t-21.9)/.3));tl=(-.37,.14);ml=(.37,.14);up=np.array((0,-.6,1.4))
            L=mixv(mixv(V,up,.0),V,1)
            s.kid(th,t,tl,.12,mixv(V,up,.5*bump_(t,21.6,22.3)),smile=.9,brow=.7,tilt=-.04,z=.09*jy,nod=.07*max(bump_(t,x,x+.3) for x in c),hands=[mixv(mixv(rest(-1),(-.205,-.100,.715),r_),mixv((-.16,-.05,.86),(-.195,-.075,.80),wv),sm((t-23.15)/.2)),mixv(rest(1),(.16,-.05,.86),sm((t-23.15)/.2)*(1-wv))],hk=(hk if r_>.25 and t<22.1 else('open' if t>23.2 else 'relax'),'open' if 23.2<t<24.2 else 'relax'),palm=((.35*math.sin(t*14)*wv,1,0) if (r_>.2 or t>23.2) else None,(0,1,0) if 23.2<t<24.2 else None),pole=[(-.8,.2,-.9),(.8,.2,-.9) if t>23.1 else None])
            hrt=sm((t-21.9)/.3)*(1-sm((t-23.1)/.15));s.kid(mi,t,ml,-.12,mixv(mixv(V,up,.5*bump_(t,20.0,21.8)),V,0),smile=.95,brow=.6,tilt=.07,z=.09*jy,hands=[mixv(mixv(rest(-1),(-.028,-.135,.63),hrt),(-.16,-.05,.86),sm((t-23.15)/.2)*(1-wv)),mixv(mixv(rest(1),(.028,-.135,.63),hrt),mixv((.16,-.05,.86),(.195,-.075,.80),wv),sm((t-23.15)/.2))],hk=('open' if hrt>.4 or 23.2<t<24.2 else 'relax','open' if hrt>.4 or t>23.2 else 'relax'),palm=((.9,.4,0) if hrt>.3 else((0,1,0) if 23.2<t<24.2 else None),(-.9,.4,0) if hrt>.3 else ((.35*math.sin(t*14+1)*wv,1,0) if t>23.2 else None)),pole=[(-.8,.2,-.9) if t>23.1 else None,(.8,.2,-.9) if t>23.1 else None],swing=(0,.3*jy))
            H=max([bump_(t,a,a+.4) for a in(22.45,22.9,23.3,23.72)]+[0]);s.pet(po,t,(0,-.40),0,mixv(V,(0,-.9,1.3),max(.7*bump_(t,20.1,21.6),0)),wag=1,wagf=14,ears=.35+.6*H,wideeye=.5,brow=.9,smile=1,jaw=.5,tongue=.8,z=.15*H,squash=-.05*H,legs=(-.4*H,-.4*H,.4*H,.4*H),tilt=.1*math.sin(t*2.2))
            if t>23.3: s.sp.burst(t,23.7,(0,-.3,1.05),1.7,.85,.034,0,70)
            u=(t-20)/5;aim(cam,mixv((0,-4.75,1.02),(0,-4.45,1.0),sm(u)),(0,0,.90),29,fstop=4,focus=(0,-.1,.7))
