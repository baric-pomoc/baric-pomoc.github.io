"""What do we need on a rainy day?  (cozy house, then the garden)"""
from act import *
from ep1 import vis,mix
import sets7
SC=.85
def qmat(p,e,sc=1): return Matrix.Translation(Vector(p))@Euler(e).to_matrix().to_4x4()@Matrix.Scale(sc,4)
def mlerp(A,B,u):
    a,qa,sa=A.decompose();b,qb,sb=B.decompose();return Matrix.Translation(a.lerp(b,u))@qa.slerp(qb,u).to_matrix().to_4x4()@Matrix.Scale(sa[0]*(1-u)+sb[0]*u,4)
from mathutils import Euler
def grip(sx,g,pole=None,o=.036):
    """wrist target (root space) so that the closed fist sits exactly on point g"""
    a=np.array(kids.SH)*np.array((sx,1,1));g=np.asarray(g,float);t=g.copy()
    for _ in range(6): e,w=kids.ik(a,t,kids.UA,kids.FA,pole or (sx*.55,.8,-.45));d=(w-e)/np.linalg.norm(w-e);t=g-d*o
    return t
class Ep(Dir):
    def __init__(s,cam):
        super().__init__(8,cam);n0=set(bpy.context.scene.objects);s.h=sets7.Cozy();s.tab=sets7.Table();s.bag=sets7.Bag()
        # little magic rain cloud for the umbrella test
        s.mc=empty('mcl');m=mat('mclm','#f4f8ff',rough=1,emit=.35);[uv_sphere('mp',1,m,s.mc,(a,0,b_),20,12,(c,c*.7,c*.8)) for a,b_,c in((0,0,.10),(-.11,-.02,.075),(.11,-.02,.08),(.05,.05,.075),(-.06,.045,.07))]
        w=bpy.context.scene.world;s.hin=[o for o in bpy.context.scene.objects if o not in n0];s.w1=w
        w2=bpy.data.worlds.new('w2');bpy.context.scene.world=w2;n1=set(bpy.context.scene.objects);s.g=sets7.RainyGarden();s.hout=[o for o in bpy.context.scene.objects if o not in n1];s.w2=w2
        s.vis0={o:o.hide_render for o in s.hin+s.hout};s.mode=None
        s.th=kids.Theo();s.mi=kids.Mira();s.mi.book_on=False;s.po=animals.Pogo();s.sp=Sparks(60);s.um=sets7.Umbrella();s.bo=sets7.Boots();s.sg=sets7.Shades();s.dr=sets7.Drops();s.sg.o.rotation_mode='QUATERNION'
        s.shoe0=[[c for c in e.children] for e in s.th.shoe];s.wear=[sets7.boot_mesh(e) for e in s.th.shoe];s.wm=[[c for c in e.children] for e in s.wear]
    def place(s,out):
        """show either the house or the garden"""
        if s.mode==out: return
        s.mode=out;bpy.context.scene.world=s.w2 if out else s.w1
        for o in s.hin: o.hide_render=True if out else s.vis0[o]
        for o in s.hout: o.hide_render=s.vis0[o] if out else True
        for a in s.shoe0:
            for c in a: c.hide_render=out
        for a in s.wm:
            for c in a: c.hide_render=not out
    def pg(s,t,pl,yaw,look,paws=(None,None),**k):
        a=dict(sit=1);a.update(k);s.pet(s.po,t,pl,yaw,look,reach=[None if p is None else tuple(rt(pl,yaw,p[:3]))+((p[3],) if len(p)>3 else()) for p in paws],**a)
    def shades(s,A,w):
        """w=0 at matrix A, w=1 worn on Pogo's nose"""
        bpy.context.view_layer.update();H=s.po.head.matrix_world@qmat((0,-.158,.040),(-.10,0,0));M=mlerp(A,H,w) if w<1 else H;p,q,sc=M.decompose();s.sg.o.location=p;s.sg.o.rotation_quaternion=q;s.sg.o.scale=(sc[0],)*3
    def frame(s,t):
        s.meta={};s.place(t>=19);s.sp.off();s.dr.begin();th,mi,po,cam=s.th,s.mi,s.po,s.cam;V=np.array((0,-5,.9));TZ=.27;TY=-.30
        pS,pB,pU=np.array((-.405,TY-.02,TZ+.058)),np.array((-.160,TY,TZ+.004)),np.array((.415,TY-.10,TZ+.036));aU=np.array((-.80,.36,-.03));off=np.array((0,-60,0));s.mc.location=off
        S0=qmat(pS,(-.12,0,.10));gripU=lambda p,ax,o,tw=2.5:(s.um.open(o),s.um.put(p,ax,tw,SC))
        if t<19: s.h.weather(t,sm((t-1.45)/.75),sm((t-1.95)/.8));s.bag.o.location=off
        if t<4:                                    # 1 sunshine ... then rain
            vis(th,False);vis(po,False);s.tab.r.location=off;s.um.o.location=off;s.bo.put(off);s.shades(qmat(off,(0,0,0)),0)
            ml=(.21,.58);sx,sy=.485,.72;B0=np.array((sx,sy,.505));rc=sm((t-.30)/.40);lf=sm((t-.85)/.40);tn=sm((t-1.70)/.35);bk=sm((t-2.35)/.35);yw=mix(mix(.50,.15,lf),mix(-1.10,-.05,bk),tn) if t>1.6 else mix(.50,.15,lf)
            hs=rt(ml,yw,B0);B1=np.array((.155,-.075,.43));gp=mixv(hs,B1,lf);h=mixv(rest(1),grip(1,gp),rc);gs=sm((t-2.05)/.22)*(1-.5*sm((t-3.4)/.4));win=np.array((-.15,1.7,1.3));look=mixv(mixv(B0,V,lf),win,sm((t-1.55)/.25));look=mixv(look,V,sm((t-2.25)/.3))
            s.kid(mi,t,ml,yw,look,hold=.8,smile=.95-.75*sm((t-1.9)/.3)+.35*sm((t-3.2)/.4),brow=.6+.8*gs,brow_ang=.18*gs,wideeye=.85*gs,jaw=.40*bump_(t,1.85,2.4),tilt=.07*lf*(1-tn)-.07*bk,lean=.13*rc*(1-lf),hands=[mixv(rest(-1),(-.085,-.125,.640),gs),h],hk=('open' if gs>.4 else 'relax','fist' if rc>.7 else 'open'),palm=((.8,.5,0) if gs>.4 else None,(-1,.1,0)),z=.02*bump_(t,1.85,2.1)+.012*abs(math.sin(t*4.5))*(1-sm((t-1.4)/.2)),side=.12*math.sin(t*3)*(1-tn))
            s.bag.o.location=mixv(B0,s.wpos(mi,gp),sm((t-.68)/.15));s.bag.o.rotation_euler=(.10*math.sin(t*5)*math.exp(-max(t-1.2,0)*1.5)*lf,.07*math.sin(t*3.6)*lf,yw*.9*lf)
            u=sm((t-1.3)/2.4);aim(cam,mixv((.10,-4.15,1.10),(.02,-3.05,1.12),u),mixv((.02,.6,.98),(.03,.8,1.02),u),28,fstop=4.5,focus=(.2,.4,.9))
        elif t<13:                                 # 2-3 three things on the table, which one?
            s.tab.r.location=(0,TY,0)
            def item(P,t0,t1): u=sm((t-t0)/(t1-t0));return mixv(np.array((P[0]*.72,-.03,.20)),P,u)+np.array((0,0,.30*math.sin(math.pi*min(u,1))))+np.array((0,0,.010*bump_(t,t1,t1+.12))),float(t>t0-.02)
            p1,v1=item(pS,3.70,4.35);p2,v2=item(pB,4.35,4.98);p3,v3=item(pU,4.95,5.62);s.bo.put(p2 if v2 else off,(0,0,.45));gripU(p3 if v3 else off,aU,0);wr=sm((t-6.55)/.45)
            tx=K(t,(4.0,-.20),(4.35,-.20),(4.62,-.10),(4.95,-.10),(5.3,.10),(5.65,.10),(6.1,.0));tl=(tx,.06);cur,g=(p1,1-sm((t-4.36)/.12)) if t<4.5 else (p2,sm((t-4.42)/.12)*(1-sm((t-5.0)/.12))) if t<5.1 else (p3-np.array((.22,-.10,.0)),sm((t-5.02)/.12)*(1-sm((t-5.66)/.14)))
            r=.075;hT=[mixv(rest(-1),rt(tl,0,cur+np.array((-r,.04,.02))),g),mixv(rest(1),rt(tl,0,cur+np.array((r,.04,.02))),g)];ask=sm((t-5.8)/.25)*(1-sm((t-7.3)/.3));hT=[mixv(hT[0],(-.200,-.10,.585),ask),mixv(hT[1],(.200,-.10,.585),ask)]
            pr=sm((t-7.05)/.3);pl=(-.43,-.04);pg_=(-.55,-.27,.30)
            s.kid(th,t,tl,.0,mixv(cur+np.array((0,-.1,.1)),V,sm((t-5.65)/.2)) if t<7.2 else mixv(V,(pl[0],-.2,.55),bump_(t,7.2,9.2)*(t<9)),hold=.7,smile=.85,brow=.65+.3*ask,tilt=.06*ask,lean=.16*g,hands=hT,hk=('open','open') if g>.3 or ask>.3 else('relax','relax'),palm=((1,.1,0),(-1,.1,0)) if g>.4 else((.2,.2,1),(-.2,.2,1)) if ask>.4 else(None,None))
            gr=sm((t-6.05)/.35);ho=gr*(1-sm((t-7.05)/.25));bpy.context.view_layer.update();cyc=sm((t-7.6)/.2);hp=.6
            face=mixv((0,-.4,.30),V,pr);face=mixv(face,(.0,-.4,.35),bump_(t,8.95,9.05)*0)
            SGp=np.array(s.sg.o.location) if t>4 else pS;sway=pr*(1-sm((t-9)/.2))
            tgt=mixv(pS,(pl[0]+.02,pl[1]-.36,.56),wr);ears=.2+.35*pr+.15*math.sin(t*9)*sway
            s.pg(t,pl,.32*(1-pr)+.12*pr+.10*math.sin(t*2.6)*sway,face if t<9 else mixv(V,(.2,-.3,.35),bump_(t,11.0,12.3)),((*(tgt+np.array((-.085,.03,-.02))),ho),(*(tgt+np.array((.085,.03,-.02))),ho)) if ho>.01 else (None,None),by=-.03*ho*(1-wr),pitch=.10*ho*(1-wr)-.07*pr,wag=.4+.5*pr,wagf=11,ears=ears,wideeye=.4,brow=.8,smile=.6+.4*pr,jaw=.12+.18*pr,tongue=.5,tilt=.07*(1-pr)+.12*math.sin(t*2.6)*sway+.16*bump_(t,9.1,10.0),nod=-.13*pr*(1-sm((t-9)/.3)))
            s.shades(S0 if t>4.4 else qmat(p1,(-.12,0,.10)),wr)
            # Mira
            ml=(.42,.10);my=-.30;a=sm((t-9.55)/.3)*(1-sm((t-12.6)/.35));c=pU+np.array((-.18,.08,.03));e=pB+np.array((.03,0,.12));sw=sm(((t-9.9)%2.6-1.0)/.35)-sm(((t-9.9)%2.6-2.25)/.3) if t>9.9 else 0
            s.kid(mi,t,ml,my,mixv(mixv((0,-.35,.35),(pl[0],-.2,.6),sm((t-7.1)/.25)*(1-sm((t-9)/.2))),V,sm((t-9.95)/.25)*(1-.6*bump_(t,11.5,12.6))),smile=.9,brow=.7,tilt=-.07*sm((t-10)/.3)+.02*math.sin(t*2),lean=.08*a,hands=[mixv(rest(-1),mixv((-.195,-.075,.475),(-.215,-.080,.535),sw)+np.array((-.01,0,-.008))*math.sin(t*6),a),mixv(rest(1),(.05,-.13,.52),.0)],hk=('point' if a>.4 else 'relax','relax'),palm=((.35,-.9,-.2) if a>.4 else None,None))
            if t<7.5: u=sm((t-4)/3.5);aim(cam,mixv((0,-4.35,1.12),(0,-4.15,1.08),u),(0,0,.68),29,fstop=5,focus=(0,-.2,.5))
            elif t<9: u=sm((t-7.5)/1.5);aim(cam,mixv((-.30,-2.75,.70),(-.33,-2.50,.68),u),(-.37,-.05,.52),26,fstop=3.2,focus=(-.40,-.3,.52));s.sp.twinkle(t,[(-.62,-.15,.80),(-.20,-.15,.82),(-.40,.0,.90)],.030)
            else: aim(cam,(0,-4.2,1.08),(0,0,.68),29,fstop=5,focus=(0,-.2,.5))
        elif t<16.4:                               # 4 umbrella and boots
            s.tab.r.location=(0,TY,0);pk=sm((t-13.95)/.28);up=sm((t-14.2)/.55);ml=(.42,.10);my=-.30
            gu=sm((t-13.1)/.35)*(1-.7*sm((t-15.0)/.5));P1=np.array((.205,-.10,.50));ax=mixv(aU/np.linalg.norm(aU),(.02,-.05,1),up);pq=mixv(pU,P1,up)+np.array((0,0,.05*math.sin(math.pi*up)));gripU(pq,ax,0)
            gz=np.array(pq)+np.array(ax)/np.linalg.norm(ax)*.30*SC
            if gu>.02: s.halo(gz,.30-.14*up,(.85-.62*up)*gu)
            hR=mixv(rest(-1),grip(-1,rt(ml,my,pq)),pk)
            s.kid(mi,t,ml,my,mixv(mixv(pU,gz,up),V,sm((t-14.5)/.3)*(1-bump_(t,15.3,16.2)*.8)),smile=1,brow=.75,tilt=-.05,lean=.15*pk*(1-up),hands=[hR,mixv(rest(1),(.06,-.12,.53),.0)],hk=('fist' if pk>.8 else 'open','relax'),palm=((.6,.1,-.6) if up<.4 else (.8,.5,0),None))
            tl=(-.07,.06);b1=sm((t-14.95)/.25);b2=sm((t-15.2)/.4);pb=mixv(pB,(-.08,-.17,.525),b2)+np.array((0,0,.008*math.sin(t*9)*b2));s.bo.put(pb,(0,0,mix(.45,.12,b2)))
            if b2>.02: s.halo(pb+np.array((0,0,.07)),.17,.20*b2*(1-sm((t-16)/.3)))
            hT=[mixv(rest(-1),rt(tl,0,pb+np.array((-.115,.02,.065))),b1),mixv(rest(1),rt(tl,0,pb+np.array((.115,.02,.065))),b1)];s.kid(th,t,tl,0,mixv(mixv(gz,pb,sm((t-14.8)/.2)),V,sm((t-15.55)/.25)),smile=.95,brow=.75,lean=.16*b1*(1-b2),hands=hT,hk=('open','open') if b1>.3 else('relax','relax'),palm=((1,.1,0),(-1,.1,0)) if b1>.4 else(None,None))
            pl=(-.43,-.04);o=sm((t-15.35)/.45);g=sm((t-15.1)/.22)*(1-sm((t-15.95)/.25));low=qmat((pl[0]+.05,-.335,TZ+.075),(-.35,0,.15));bpy.context.view_layer.update();tg=mixv((pl[0]+.02,pl[1]-.36,.555),(pl[0]+.05,-.335,TZ+.08),o)
            s.pg(t,pl,.16+.16*sm((t-14)/.4),mixv(mixv(V,gz,sm((t-13.4)/.3)),pb if t<15.9 else mixv(pb,V,.5),sm((t-15.2)/.3)),((*(tg+np.array((-.095,.03,-.01))),g),(*(tg+np.array((.095,.03,-.01))),g)) if g>.01 else(None,None),wag=.5,wagf=9,ears=.25+.5*sm((t-15.6)/.2),wideeye=.45+.65*sm((t-15.6)/.2),brow=.8+.5*o,smile=.8-.35*o,jaw=.15+.40*sm((t-15.65)/.2),tongue=.3,tilt=.08*math.sin(t*2))
            s.shades(low,1-o);s.sp.burst(t,13.12,pU+np.array((-.25,.05,.12)),1.2,.42,.026,0,30);s.sp.burst(t,15.25,(-.03,-.2,.58),1.0,.36,.024,30,24)
            u=sm((t-13)/3.4);aim(cam,mixv((0,-4.2,1.08),(0,-4.05,1.06),u),(0,0,.70),29,fstop=5,focus=(0,-.2,.5))
        elif t<19:                                 # the umbrella test under a tiny magic cloud
            s.tab.r.location=off;v=t-16.4;op=sm((v-.18)/.42);op=op+.10*math.sin(math.pi*np.clip((v-.60)/.35,0,1))*0;tl=(-.06,.06);G_=np.array((.10,-.075,.655));kick=.10*bump_(t,16.95,17.25);ax=np.array((-.17+.03*math.sin(t*2.2),-.04+.02*math.sin(t*1.7)+kick,1));G_=G_+np.array((0,0,.018*bump_(t,16.55,17.0)));gripU(G_,ax,op,.4);s.bag.o.location=off
            top=G_+ax/np.linalg.norm(ax)*s.um.L*SC;C=np.array((0,-.12,1.50+.012*math.sin(t*2)));cl=pop(t,17.0,.4);s.mc.location=C if cl>.02 else off;s.mc.scale=(max(cl,1e-3)*1.05,)*3
            def surf(a,b):
                ph=6.283*a;u=.15+.80*math.sqrt(b);r=.345*SC*math.sin(u*1.18)/math.sin(1.18);z=-.150*SC*(1-math.cos(u*1.18))/(1-math.cos(1.18));n_=np.array((math.cos(ph),math.sin(ph),.6));return top+np.array((r*math.cos(ph),r*math.sin(ph)*.9,z+.006)),n_
            s.dr.bounce(t,17.35,18.95,surf,34,3,.0105,.27)
            s.kid(th,t,tl,.0,mixv(top,V,sm((t-17.45)/.3)),smile=1,brow=.8,wideeye=.2*bump_(t,16.5,17.4),hands=[mixv(rest(-1),rt(tl,0,G_+np.array((-.03,-.03,.10))),1-sm((v-.45)/.35)),grip(1,rt(tl,0,G_),(1,.2,-.8))],hk=('open' if v<.7 else 'relax','fist'),palm=(None,(-.8,.5,0)),pole=[None,(1,.2,-.8)],tilt=-.06)
            ml=(.44,.12);pb=np.array((.30,-.16,.44));s.bo.put(pb+np.array((0,0,.015*abs(math.sin(t*5)))),(0,0,-.25));my=-.50;h=[rt(ml,my,pb+np.array((-.10,.015,.065))),rt(ml,my,pb+np.array((.095,.055,.065)))]
            s.kid(mi,t,ml,my,mixv(top,V,sm((t-18.0)/.3)),smile=1,brow=.8,tilt=.06,hands=h,hk=('open','open'),palm=((1,.1,0),(-1,.1,0)))
            pl=(-.46,-.12);w=sm((t-17.45)/.3);J=bump_(t,17.4,17.72);s.pg(t,pl,.38,mixv(top+np.array((0,0,.25)),V,sm((t-18.35)/.3)),((-.62,-.36,.43,.8*w),(-.33,-.42,.43,.8*w)),z=.05*J,wag=.7,wagf=12,ears=.3+.5*J,wideeye=.45+.4*(1-sm((t-18.3)/.3)),brow=1,smile=.95,jaw=.42,tongue=.5,tilt=.10);s.sg.o.location=off
            s.sp.burst(t,16.60,top+np.array((0,.10,-.05)),1.2,.70,.030,0,46);u=sm(v/2.5);aim(cam,mixv((0,-4.05,1.05),(0,-4.25,1.06),u),(0,0,.96),28.5,fstop=5,focus=(0,-.1,.8))
        else:                                      # 5 puddle time
            s.bo.put(off);s.sg.o.location=off;s.tab.r.location=off;s.bag.o.location=off
            PX,PY=s.g.PX,s.g.PY;H=((19.22,19.72),(20.42,20.90),(20.98,21.44),(22.62,23.10),(23.75,24.22));L=[b_ for _,b_ in H];s.g.animate(t,L)
            z=0;ln=0;pre=0
            for a,b_ in H: u=(t-a)/(b_-a);z=max(z,4*u*(1-u) if 0<u<1 else 0);ln=max(ln,bump_(t,b_-.01,b_+.22));pre=max(pre,bump_(t,a-.16,a+.03))
            x0=sm((t-19.22)/.5);pl=(mix(.10,PX,x0),mix(-.02,PY+.02,x0));lau=sm((t-21.5)/.2)*(1-sm((t-22.3)/.2));wd=.05*math.sin(t*7)*(1-min(z*4,1))
            s.pg(t,pl,.12*math.sin(t*1.7),mixv(V,(-.3,.0,.9),bump_(t,21.8,22.6)*.6),sit=0,z=.17*z,squash=-.05*z+.11*ln+.07*pre,legs=(-.75*z,-.75*z,.65*z,.65*z),wag=.95,wagf=15,ears=.20+.95*z,wideeye=.35,squint=.10*lau,brow=1,smile=1,jaw=.45+.25*lau*abs(math.sin(t*13)),tongue=.8,tilt=.10*math.sin(t*3.3),nod=-.05*z)
            for i,b_ in enumerate(L): s.dr.splash(t,b_-.02,(PX,PY,.03),40,.42,(.10,.15,.14,.15,.16)[i],5+i)
            ml=(.41,.10);my=-.28;G_=np.array((.255,-.045,.655+.006*math.sin(t*3)));ax=np.array((.20+.04*math.sin(t*1.8),-.02,1));gripU(G_,ax,1,.4+.15*math.sin(t*.9));bn=max(bump_(t,a,a+.34) for a in(20.95,21.5,22.7,23.9))
            s.kid(mi,t,ml,my,mixv(mixv(V,(0,PY,.4),sm((t-19.3)/.2)*(1-sm((t-21.6)/.3))),V,sm((t-21.6)/.3)),smile=1,brow=.7,tilt=-.05+.04*math.sin(t*2.2),hands=[grip(-1,rt(ml,my,G_),(-1,.2,-.8)),mixv(rest(1),(.15,-.10,.56+.03*math.sin(t*6)),sm((t-19.8)/.3))],hk=('fist','open'),palm=((.8,.5,0),(-.3,.8,.3)),pole=[(-1,.2,-.8),None],side=.18*math.sin(t*2.4))
            top=G_+ax/np.linalg.norm(ax)*s.um.L*SC
            def surf(a,b):
                ph=6.283*a;u=.15+.80*math.sqrt(b);r=.345*SC*math.sin(u*1.18)/math.sin(1.18);z_=-.150*SC*(1-math.cos(u*1.18))/(1-math.cos(1.18));return top+np.array((r*math.cos(ph),r*math.sin(ph)*.9,z_+.006)),np.array((math.cos(ph),math.sin(ph),.6))
            s.dr.bounce(t,18.0,25.5,surf,16,9,.0075)
            # Theo stomps proudly in his boots, then throws his arms up
            st=sm((t-19.3)/.2)*(1-sm((t-22.0)/.25));k=t*2.0;lf=[max(math.sin(math.pi*2*k*.5+i*math.pi),0)*st for i in(0,1)];ar=sm((t-22.2)/.25);J=max(bump_(t,a,a+.36) for a in(22.75,23.85));tl=(-.42,.08)
            s.kid(th,t,tl,.24,mixv(mixv(V,(PX,PY,.4),sm((t-19.4)/.2)*(1-sm((t-21.9)/.25))),V,0),smile=1,brow=.75,feet=[(-.055,-.05*lf[0],.085*lf[0],0),(.055,-.05*lf[1],.085*lf[1],0)],hands=[mixv((-.165,-.05-.06*lf[1],.46+.05*lf[1]),(-.20,-.07,.78),ar),mixv((.165,-.05-.06*lf[0],.46+.05*lf[0]),(.20,-.07,.78),ar)],hk=('fist','fist') if ar<.4 else('open','open'),palm=(None,None) if ar<.4 else((.2,1,0),(-.2,1,0)),pole=[(-.8,.2,-.9),(.8,.2,-.9)] if ar>.4 else None,z=.05*J+.012*st*abs(math.sin(2*math.pi*k*.5)),side=.10*math.sin(2*math.pi*k*.5)*st)
            um=np.array((top[0],top[1]));s.g.rain.at(t,.9,lambda p:(math.hypot(p[0]-um[0],p[1]-um[1])<.31 and p[2]<1.15) or (p[1]<-.45 and abs(p[0])<.3 and .3<p[2]<.8))
            u=sm((t-19)/6);aim(cam,mixv((0,-4.15,1.02),(0,-4.45,1.06),u),mixv((0,0,.62),(0,0,.67),u),28,fstop=5,focus=(0,-.2,.6))
            s.sp.burst(t,23.72,(0,.4,1.15),1.5,.9,.030,0,50)
    def wpos(s,k,g):
        """root-space grip point -> world, following the leaning chest"""
        bpy.context.view_layer.update();return np.array(k.root.matrix_world@(k.Mc@(Vector(g)-Vector((0,0,.36)))))
