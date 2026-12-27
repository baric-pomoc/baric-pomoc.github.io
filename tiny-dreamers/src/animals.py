"""Pogo the puppy, the baby cow, and duck / lion portrait models."""
from lib import *

class Quad:
    """Chibi four-legged character. Faces -Y. Body parts are rigid, fur hides the joins."""
    def __init__(s,name): s.name=name;s.root=empty(name);s.body=empty(name+'_b',s.root);s.dens=1.0
    def part(s,name,f,lo,hi,step,parent,mat,colf,n=0,L=.02,flow=None,hm=None,dens=None,rad=.0016,**k):
        v,fc=sdf_mesh(f,lo,hi,step);o=mesh_obj(name,v,fc,mat,parent,colf(v)*.8)
        if n: fur(name+'_fur',f,v,fc,int(n*2.0*s.dens),L,flow,colf,hm,parent,rad=rad*.62,clump=.38,dens=dens,seed=len(name)*7,**k)
        return o
    lo_=50;lt_=.04
    def eyes_(s,c,r,iris,dark,skin,yawo=.22,lash=False):
        me=eye_mat(s.name+'iris',iris,dark,R=.80,P=.50);hl=mat('hl','#ffffff',emit=1.6);dk=mat('dk','#24150e',rough=.5);ld=mat('lidm',skin,rough=.7);s.eyes=[]
        for sx in(-1,1):
            e=empty('eye',s.head,(sx*c[0],c[1],c[2]));e.scale=(r,r*.95,r*1.12);e.rotation_euler=(-.05,0,sx*yawo)
            ball=uv_sphere('ball',1,me,e,seg=48,rings=32);L=[]
            for sg in(1,-1):
                v=[];f=[];n,m=33,15;R=1.07
                for i in range(m):
                    a=i/(m-1)*np.pi/2
                    for j in range(n): b=-np.pi*.04+np.pi*1.08*j/(n-1);v.append((R*math.cos(a)*math.cos(b),-R*math.cos(a)*math.sin(b),sg*R*math.sin(a)))
                for i in range(m-1):
                    for j in range(n-1): q=(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j);f.append(q if sg>0 else q[::-1])
                o=mesh_obj('lid',v,f,ld,e);b=np.linspace(.0,np.pi,30);tube_obj('rim',np.stack([np.cos(b),-np.sin(b),0*b],-1)*(R+.004),(.05+.03*np.sin(b)) if sg>0 else .04,dk,o,10)
                if lash and sg>0:
                    for q in(.35,.62,.9):
                        b_=q if sx>0 else np.pi-q;a=np.array((math.cos(b_),-math.sin(b_),0))*R;d=np.array((math.cos(b_),-math.sin(b_)*.8,.3));P=np.array([a+d*.38*u+np.array((0,0,.35*u*u)) for u in np.linspace(0,1,7)]);tube_obj('l',P,np.linspace(.05,.008,7),dk,o,8)
                L.append(o)
            hs=[]
            for a,b_,rr in((-.30,.36,.17),(.24,-.28,.075)):
                d=np.array((a,-1,b_));d/=np.linalg.norm(d);h=uv_sphere('hl',1,hl,e,seg=16,rings=10,scale=(rr,.03,rr*.92));h.location=d;h.rotation_euler=(0,0,math.atan2(a,1));hs.append(h)
            s.eyes.append((e,ball,L[0],L[1],hs))
    def eye_pose(s,blink=0,wideeye=0,squint=0,gaze=(0,0),smile=0,yawo=.22):
        b=float(np.clip(blink,0,1))
        for i,(e,ball,up,lo,hs) in enumerate(s.eyes):
            sx=(-1,1)[i];ball.rotation_euler=(-float(np.clip(gaze[1],-.35,.35)),0,float(np.clip(gaze[0],-.5,.5))-sx*yawo*.8)
            up.rotation_euler=(-(math.radians(s.lo_+20*wideeye-14*squint)*(1-b)+math.radians(-16)*b),sx*s.lt_,0)
            lo.rotation_euler=(math.radians(48+8*wideeye-26*squint-12*smile)*(1-b)+math.radians(17)*b,sx*-.05,0)
            for h in hs: h.hide_render=bool(b>.45)
    def pose(s,loc=(0,0,0),yaw=0,pitch=0,roll=0,z=0,squash=0,head=(0,0,0),ears=0,ear2=None,tail=0,tailup=0,jaw=0,tongue=0,legs=(0,0,0,0),legz=(0,0,0,0),scale=1,brow=0,headz=0,sit=0,by=0,reach=None,legr=(0,0,0,0),**ek):
        """head yaw,pitch(+down),roll ; legs swing angles FR FL BR BL ; squash>0 flattens."""
        s.root.location=(loc[0],loc[1],loc[2]+z);s.root.rotation_euler=(0,0,yaw);q=1-squash
        s.root.scale=(scale/math.sqrt(q),scale/math.sqrt(q),scale*q)
        # sit 0..1: rump on the floor, chest up, front paws free (reach = root-space targets for the two front paws)
        pitch=pitch-.80*sit;s.body.location=Vector(s.piv)+Vector((0,by,-.095*sit));s.body.rotation_euler=(pitch,roll,0)
        s.head.location=Vector(s.h0)+Vector((0,-.045*sit,headz-.010*sit));s.head.rotation_euler=(head[1]+.80*sit,head[2],head[0]);tailup=tailup-.75*sit
        for i,l in enumerate(s.legs):
            hind=i>1;sx=(-1,1)[i%2];l.rotation_euler=(legs[i]+(-.62*sit if hind else .35*sit),legr[i]-sx*(.22*sit if hind else 0),sx*.25*sit if hind else 0);l.location=Vector(s.l0[i])+Vector((sx*.018*sit if hind else 0,0,legz[i]));l.scale=(1,1,1)
        if reach is not None:
            B=Matrix.Translation(s.body.location)@s.body.rotation_euler.to_matrix().to_4x4();Bi=B.inverted()
            for i in(0,1):
                if reach[i] is None: continue
                q=reach[i];w=q[3] if len(q)>3 else 1;d=Bi@Vector(q[:3])-Vector(s.l0[i]);n=max(d.length,1e-4);Q=Vector((0,0,-1)).rotation_difference(d);l=s.legs[i];Q0=l.rotation_euler.to_quaternion();l.rotation_euler=Q0.slerp(Q,w).to_euler();l.scale=(1,1,1+(min(max(n/.165,.75),1.75)-1)*w)
        for i,e in enumerate(s.ears): 
            sx=(-1,1)[i];v=ears if (ear2 is None or i==0) else ear2;s.ear_pose(e,sx,v)
        s.tail.rotation_euler=(s.t0-tailup,0,tail)
        s.jaw.rotation_euler=(jaw*s.jmax,0,0);s.tong.location=Vector(s.g0)+Vector((0,-.022*tongue,.004*tongue-.004*jaw));s.tong.hide_render=bool(jaw<.05)
        for i,b in enumerate(s.brows): b.location=Vector(s.b0[i])+Vector((0,0,.012*brow))
        s.eye_pose(**ek)

class Pogo(Quad):
    def __init__(s,dens=1.0):
        super().__init__('Pogo');s.dens=dens
        G=np.array(lin('#EDB862'));D=np.array(lin('#A8692A'));W=np.array(lin('#fff6e6'));skin=mat('pskin',rough=.85,attr=True,spec=.15);hm=hair_mat('pfur',rough=.55,spec=.25);hm2=hm
        s.piv=(0,.02,.27)
        # ---- body (coords relative to piv)
        fb=lambda p:U(.09,ell(p,(0,.075,-.005),(.120,.135,.118)),ell(p,(0,-.075,.015),(.112,.105,.125)),cap(p,(0,-.08,.06),(0,-.135,.15),.075,.070))
        def cb(p):
            w=sm((-(p[:,1])-.125+.10*np.clip(p[:,2],-.1,.1)-0*np.abs(p[:,0]))/.03)*sm((.082-np.abs(p[:,0]))/.03)*sm((.13-p[:,2])/.03)
            return G*(1-w[:,None])+W*w[:,None]
        fl=lambda p:np.stack([p[:,0]*.6,.55+0*p[:,0],-.9+0*p[:,0]],-1)
        s.part('body',fb,(-.16,-.26,-.15),(.16,.24,.26),.009,s.body,skin,cb,9000,.030,fl,hm,rad=.0019)
        # ---- legs
        s.legs=[];s.l0=[]
        for (x,y) in((-.066,-.105),(.066,-.105),(-.070,.115),(.070,.115)):
            e=empty('leg',s.body);s.legs.append(e);s.l0.append((x,y,-.075))
            fL=lambda p:U(.03,cap(p,(0,0,.02),(0,0,-.13),.046,.038),ell(p,(0,-.016,-.160),(.045,.055,.034)))
            fL2=lambda p:np.maximum(fL(p),-(p[...,2]+.192))
            s.part('leg',fL2,(-.07,-.09,-.21),(.07,.07,.09),.0065,e,skin,lambda p:np.tile(G,(len(p),1))*(1+.12*sm((-p[:,2]-.12)/.05)[:,None]),1500,lambda p:np.where(p[:,2]<-.14,.010,.020),lambda p:np.stack([0*p[:,0],.1+0*p[:,0],-1+0*p[:,0]],-1),hm,rad=.0018)
            tm=mat('toe','#8a5a26',rough=.9)
            for q in(-.014,.014): tube_obj('toe',spline([(q,-.060,-.146),(q,-.071,-.162),(q*.95,-.069,-.178)],8),.0022,tm,e,6)
        # ---- tail
        s.tail=empty('tail',s.body,(0,.195,.035));s.t0=0
        T=spline([(0,-.02,-.01),(0,.05,.035),(0,.085,.105),(0,.055,.165)],9);ft=lambda p:U(.03,*[cap(p,T[i],T[i+1],r,r2) for i,(r,r2) in enumerate(zip([.022,.026,.030,.032,.030,.026,.021,.015],[.026,.030,.032,.030,.026,.021,.015,.008]))])
        s.part('tail',ft,(-.05,-.06,-.05),(.05,.14,.20),.007,s.tail,skin,lambda p:G*(1-.0)+(W-G)*(.75*sm((p[:,2]-.12)/.04))[:,None],2600,.038,lambda p:np.stack([0*p[:,0],.3-p[:,2]*2,.8+0*p[:,0]],-1),hm,rad=.0019,gravity=.05)
        # ---- head (own local coords, origin = skull centre)
        s.h0=(0,-.185,.275);s.head=empty('head',s.body,s.h0)
        def fh(p):
            k=ell(p,(0,.0,.012),(.158,.140,.140));k=U(.05,k,ell(p,(0,-.045,-.045),(.135,.10,.085)))
            for x in(-1,1): k=U(.03,k,ell(p,(x*.030,-.150,-.052),(.043,.050,.034)))
            k=U(.03,k,ell(p,(0,-.135,-.030),(.046,.060,.034)))
            for x in(-1,1): k=S(.025,k,ell(p,(x*.066,-.150,.026),(.040,.034,.042)))
            k=np.maximum(k,-U(.02,ell(p,(0,-.13,-.098),(.060,.085,.026)))) if False else k
            return k
        def ch(p):
            m=np.exp(-((p-np.array((0,-.165,-.055)))/np.array((.075,.06,.040)))[:,:]**2).prod(1)
            bl=np.exp(-((p[:,0]/.020)**2))*sm((p[:,2]-.0)/.05)*sm((-p[:,1])/.06)*.55
            w=np.clip(m*1.6+bl,0,1)[:,None];return G*(1-w)+W*w
        ec=np.array((.066,-.120,.026))
        dn=lambda p:1-.98*(np.exp(-(((np.abs(p[:,0])-ec[0])/.041)**2+((p[:,2]-ec[2])/.046)**2)**2)*(p[:,1]<-.05))
        Lh=lambda p:np.interp(p[:,1],[-.19,-.13,-.06,.05],[.006,.010,.020,.030])
        fl=lambda p:np.stack([p[:,0]*3,1.0+0*p[:,0],-.15+p[:,2]*2.5-.9*np.exp(-((p[:,2]+.08)/.05)**2)],-1)
        s.part('head',fh,(-.19,-.23,-.16),(.19,.17,.18),.0065,s.head,skin,ch,15000,Lh,fl,hm,dens=dn,rad=.0016,gravity=.1,nclump=1500)
        # tuft
        rng=np.random.default_rng(3);TP=[];TC=[]
        for k in range(7):
            a=(k-3)*.33;b=np.array((a*.030,-.045,.150));L=.055-.006*abs(k-3)
            for j in range(70):
                o=rng.normal(0,.007,3);u=np.linspace(0,1,6)[:,None];TP.append(b+o*(1-.7*u)+np.array((a*.6,-.35,1))*L*u+np.array((a*.2,-.5,-.35))*L*u*u);TC.append(G*rng.uniform(.95,1.2))
        strands('tuft',np.array(TP),.0017,np.array(TC),hm,s.head)
        nose=mat('nose','#3B2A20',rough=.22,spec=.6,bump=('noise',260,.12));sdf_obj('nose',lambda p:U(.012,ell(p,(0,0,.003),(.026,.017,.0145)),ell(p,(0,-.002,-.009),(.013,.013,.011))),(-.04,-.03,-.03),(.04,.03,.03),.003,nose,s.head,loc=(0,-.198,-.027))
        dk=mat('mline','#4a2a18',rough=.8)
        for x in(-1,1):
            def mz(q): return -.060-.024*math.sin(q*math.pi*.62)
            P=[]
            for q in np.linspace(0,1,14):
                X=x*(.0+.062*q);Z=-.062-.023*math.sin(min(q*1.25,1)*math.pi*.5)+.022*max(q-.62,0)/.38
                y=-.26
                for _ in range(60): y+=float(fh(np.array([[X,y,Z]]))[0])*.8
                P.append((X,y-.0015,Z))
            tube_obj('ml',np.array(P),np.linspace(.0030,.0022,14),dk,s.head,8)
        tube_obj('phil',np.array([(0,-.206,-.040),(0,-.2055,-.050),(0,-.2005,-.062)]),.0024,dk,s.head,8)
        # jaw
        s.jaw=empty('jaw',s.head,(0,-.075,-.080));s.jmax=.50
        fj=lambda p:U(.02,ell(p,(0,-.066,-.012),(.040,.052,.020)),ell(p,(0,-.02,-.010),(.050,.050,.024)))
        s.part('jaw',fj,(-.07,-.14,-.05),(.07,.05,.03),.005,s.jaw,skin,lambda p:np.tile(W*.97,(len(p),1)),1300,.010,lambda p:np.stack([0*p[:,0],1+0*p[:,0],-.3+0*p[:,0]],-1),hm,rad=.0015,dens=lambda p:(p[:,2]<-.004).astype(float)+.001)
        mm=mat('pm','#6b1a22',rough=.6);uv_sphere('mi',1,mm,s.jaw,(0,-.056,.0025),24,14,(.034,.050,.0085))
        s.g0=(0,-.072,.010);s.tong=uv_sphere('tng',1,mat('tng','#ee7f8c',rough=.35,sss=.1),s.jaw,s.g0,24,14,(.024,.045,.0075))
        # ears
        s.ears=[]
        for x in(-1,1):
            e=empty('ear',s.head,(x*.118,-.010,.098));s.ears.append(e)
            fe=lambda p,x=x:U(.03,ell(p,(x*.012,0,-.035),(.040,.018,.050)),ell(p,(x*.020,-.004,-.110),(.050,.017,.068)))
            ce=lambda p:G+(D-G)*(sm((-p[:,2]-.035)/.095))[:,None]
            s.part('ear',fe,(-.09,-.05,-.20),(.09,.05,.04),.0065,e,skin,ce,2600,lambda p:np.interp(-p[:,2],[0,.1,.18],[.016,.022,.032]),lambda p:np.stack([0*p[:,0],.0*p[:,0],-1+0*p[:,0]],-1),hm,rad=.0017)
        s.eyes_(ec,.040,'#7a4a26','#2a140a',(G[0]*.80,G[1]*.75,G[2]*.7))
        bm=mat('pbrow',tuple(D*1.1),rough=.9);s.brows=[];s.b0=[]
        for x in(-1,1): s.b0.append((x*.058,-.128,.086));o=uv_sphere('br',1,bm,s.head,s.b0[-1],16,10,(.017,.008,.0070));o.rotation_euler=(.5,x*.25,x*.35);s.brows.append(o)
        # collar + bone tag
        le=mat('collar','#7A4E2D',rough=.5,bump=('noise',90,.25));a=np.linspace(0,2*np.pi,50)
        def fs(z,sg):
            y=sg*.4
            for _ in range(80): y-=sg*float(fb(np.array([[0,y,z]]))[0])*.8
            return y
        F_=np.array((0,fs(.055,-1)-.020,.055));B_=np.array((0,-.045,.165));c=(F_+B_)/2;q=(F_-B_)/2
        P=c+np.stack([np.sin(a)*.112,0*a,0*a],-1)+np.cos(a)[:,None]*q;tube_obj('coll',P,.0145,le,s.body,12,caps=False)
        wb=mat('bone','#ffffff',rough=.35);bn=empty('bone',s.body,F_+np.array((0,-.016,-.036)));bn.scale=(1.35,)*3
        fbn=lambda p:U(.006,box(p,(0,0,0),(.018,.0045,.0075),.004),*[ell(p,(sx*.019,0,sz*.0085),(.0100,.0050,.0100)) for sx in(-1,1) for sz in(-1,1)])
        sdf_obj('bone',fbn,(-.035,-.01,-.025),(.035,.01,.025),.0018,wb,bn);br=mat('brass2','#d0a040',rough=.25,metal=1);tube_obj('rg',np.stack([.006*np.cos(a),0*a,.014+.006*np.sin(a)],-1),.0016,br,bn,8,caps=False)
        s.pose()
    def ear_pose(s,e,sx,v): e.rotation_euler=(-.05-.25*v,-sx*(.20+.62*v),0)

class Cow(Quad):
    def __init__(s,dens=1.0):
        super().__init__('Cow');s.dens=dens
        W=np.array(lin('#fbf7f0'));B=np.array(lin('#2b2523'));P_=np.array(lin('#f2b3ad'));skin=mat('cskin',rough=.85,attr=True,spec=.2);hm=hair_mat('cfur',rough=.55,spec=.25)
        s.piv=(0,.02,.33)
        def blot(p,cs): 
            q=p+.010*np.sin(p[:,[1,2,0]]*42);w=np.zeros(len(p))
            for c,r in cs: w=np.maximum(w,sm((1-np.linalg.norm((q-np.array(c))/np.array(r),axis=1))/.10+.5))
            return w[:,None]
        fb=lambda p:U(.09,ell(p,(0,.085,.0),(.125,.150,.125)),ell(p,(0,-.080,.010),(.115,.110,.125)),cap(p,(0,-.10,.05),(0,-.155,.12),.070,.066))
        bs=[((.11,.13,.05),(.075,.085,.09)),((-.12,.02,.04),(.07,.085,.085)),((-.05,.24,.05),(.075,.06,.07)),((.10,-.07,.09),(.055,.06,.05))]
        s.part('cbody',fb,(-.17,-.27,-.16),(.17,.27,.22),.009,s.body,skin,lambda p:W+(B-W)*blot(p,bs),10000,.013,lambda p:np.stack([p[:,0]*.5,.9+0*p[:,0],-.5+0*p[:,0]],-1),hm,rad=.0018)
        s.legs=[];s.l0=[];hf=mat('hoof','#5b463d',rough=.45)
        for i,(x,y) in enumerate(((-.066,-.105),(.066,-.105),(-.072,.130),(.072,.130))):
            e=empty('leg',s.body);s.legs.append(e);s.l0.append((x,y,-.085))
            fL=lambda p:np.maximum(U(.03,cap(p,(0,0,.02),(0,0,-.19),.046,.035),sph(p,(0,-.003,-.115),.038)),-(p[...,2]+.205))
            k=i in(1,2);s.part('leg',fL,(-.06,-.06,-.22),(.06,.06,.08),.0065,e,skin,lambda p,k=k:W+(B-W)*(sm((p[:,2]+.055)/.02)*k)[:,None],1500,.010,lambda p:np.stack([0*p[:,0],.1+0*p[:,0],-1+0*p[:,0]],-1),hm,rad=.0017)
            sdf_obj('hf',lambda p:np.maximum(np.maximum(S(.006,cap(p,(0,-.004,-.20),(0,-.008,-.245),.036,.041),box(p,(0,-.05,-.24),(.003,.03,.05),.002)),-(p[...,2]+.244)),p[...,2]+.200),(-.06,-.07,-.26),(.06,.06,-.18),.0045,hf,e)
        s.tail=empty('tail',s.body,(0,.228,.055));s.t0=0
        T=spline([(0,-.02,0),(0,.035,.010),(0,.060,-.055),(0,.058,-.14)],14);tube_obj('tl',T,np.linspace(.013,.008,14),mat('tlm',tuple(W*.9),rough=.9),s.tail,10)
        rng=np.random.default_rng(3);TP=[];TC=[];u=np.linspace(0,1,7)
        for j in range(500):
            a=rng.random()*6.28;q=math.sqrt(rng.random());r=.008+.018*np.sin(np.pi*np.clip(u*.8,0,1));TP.append(T[-1]+np.stack([q*r*np.cos(a),q*r*np.sin(a),.01-.075*u*rng.uniform(.8,1.1)],-1));TC.append(B*rng.uniform(.8,1.8))
        strands('tt',np.array(TP),.0017,np.array(TC),hm,s.tail)
        s.h0=(0,-.215,.245);s.head=empty('head',s.body,s.h0)
        def fh(p):
            k=ell(p,(0,.0,.015),(.142,.128,.138));k=U(.05,k,ell(p,(0,-.05,-.04),(.115,.10,.085)));k=U(.045,k,ell(p,(0,-.125,-.058),(.080,.062,.052)))
            for x in(-1,1):
                k=S(.022,k,ell(p,(x*.066,-.138,.032),(.036,.030,.040)));k=S(.008,k,ell(p,(x*.030,-.184,-.040),(.0085,.012,.0065)))
            return k
        def ch(p):
            m=sm((-p[:,1]-.108-.25*np.clip(p[:,2]+.03,0,1)*1.6)/.022)[:,None]*sm((.012-p[:,2])/.02)[:,None]
            q=p.copy();b=sm((np.abs(p[:,0]+.004*np.sin(p[:,2]*50))-.024-.10*np.clip(-p[:,2]-.02,0,1)*2)/.012)*sm((p[:,2]+.055)/.02)
            c=W+(B-W)*b[:,None];return c*(1-m)+P_*m
        ec=np.array((.066,-.112,.032));dn=lambda p:(1-.98*(np.exp(-(((np.abs(p[:,0])-ec[0])/.040)**2+((p[:,2]-ec[2])/.046)**2)**2)*(p[:,1]<-.05)))*np.where((p[:,1]<-.125)&(p[:,2]<.0),.05,1)
        s.part('chead',fh,(-.18,-.21,-.14),(.18,.15,.18),.0060,s.head,skin,ch,13000,lambda p:np.interp(p[:,1],[-.18,-.12,-.05],[.003,.006,.013]),lambda p:np.stack([p[:,0]*3,1+0*p[:,0],p[:,2]*2.5],-1),hm,dens=dn,rad=.0015,gravity=.05)
        TP=[];TC=[]
        for k in range(9):
            a=(k-4)*.25;b=np.array((a*.045,-.055+.004*abs(k-4),.143));L=.060-.004*abs(k-4)
            for j in range(60):
                o=rng.normal(0,.007,3);v=np.linspace(0,1,6)[:,None];TP.append(b+o*(1-.6*v)+np.array((a*.9,-.75,.65))*L*v+np.array((a*.1,-.15,-.9))*L*v*v);TC.append(W*rng.uniform(.8,1.0))
        strands('tuft',np.array(TP),.0017,np.array(TC),hm,s.head)
        dk=mat('mline2','#8a4a48',rough=.8);P=[]
        for q in np.linspace(-1,1,25):
            X=.050*q;Z=-.083+.016*q*q;y=-.26
            for _ in range(60): y+=float(fh(np.array([[X,y,Z]]))[0])*.8
            P.append((X,y-.001,Z))
        tube_obj('ml',np.array(P),.0028,dk,s.head,8)
        s.jaw=empty('jaw',s.head,(0,-.06,-.082));s.jmax=.42;ps=mat('cj',tuple(P_*.97),rough=.7,sss=.1)
        sdf_obj('jw',lambda p:ell(p,(0,-.058,-.008),(.052,.056,.022)),(-.07,-.13,-.05),(.07,.02,.03),.005,ps,s.jaw)
        uv_sphere('mi',1,mat('pm','#6b1a22',rough=.6),s.jaw,(0,-.058,.006),24,14,(.043,.048,.010));s.g0=(0,-.066,.014);s.tong=uv_sphere('tng',1,mat('tng','#ee7f8c',rough=.35),s.jaw,s.g0,24,14,(.026,.040,.007))
        s.ears=[];pi=mat('pinkear','#eea29c',rough=.8)
        for x in(-1,1):
            e=empty('ear',s.head,(x*.122,.010,.070));s.ears.append(e);fe=lambda p,x=x:S(.006,ell(p,(x*.055,0,0),(.066,.018,.036)),ell(p,(x*.058,-.020,-.0),(.050,.012,.024)))
            s.part('ear',fe,(-.14,-.05,-.06),(.14,.05,.06),.0055,e,skin,lambda p,x=x:np.where(((p[:,1]<-.004)&(np.abs(p[:,2])<.022)&(np.abs(p[:,0]-x*.058)<.046))[:,None],P_,B*1.2),1500,.010,lambda p,x=x:np.stack([x+0*p[:,0],0*p[:,0],0*p[:,0]],-1),hm,rad=.0015,dens=lambda p,x=x:1-.97*((p[:,1]<-.004)&(np.abs(p[:,2])<.022)))
        hn=mat('horn','#e8d6b4',rough=.5)
        for x in(-1,1): sdf_obj('horn',lambda p,x=x:cap(p,(0,0,0),(x*.012,0,.030),.017,.010),(-.04,-.03,-.03),(.04,.03,.06),.004,hn,s.head,loc=(x*.070,.0,.138))
        s.eyes_(ec,.039,'#6a4128','#20100a',tuple(B*1.3),lash=True);s.brows=[];s.b0=[]
        # bell
        le=mat('collar2','#c9543f',rough=.6);a=np.linspace(0,2*np.pi,50);c=np.array((0,-.135,.085));q=np.array((0,-.80,.60))
        tube_obj('coll',c+np.stack([np.sin(a)*.110,0*a,0*a],-1)+np.cos(a)[:,None]*q*.106,.012,le,s.body,12,caps=False)
        bm=mat('bell','#e8b23a',rough=.22,metal=1);sdf_obj('bell',lambda p:np.maximum(U(.01,ell(p,(0,0,0),(.022,.022,.026)),ell(p,(0,0,-.022),(.028,.028,.010))),-(p[...,2]+.027)),(-.035,-.035,-.04),(.035,.035,.035),.003,bm,s.body,loc=c+q*.126+np.array((0,-.004,-.034)))
        s.pose()
    def ear_pose(s,e,sx,v): e.rotation_euler=(0,sx*(.28-.75*v),sx*.15)

class Lion(Quad):
    """Portrait bust."""
    def __init__(s):
        super().__init__('Lion');G=np.array(lin('#F0B65A'));M=np.array(lin('#A9561F'));W=np.array(lin('#fff3dc'));skin=mat('lskin',rough=.85,attr=True,spec=.15);hm=hair_mat('lfur',rough=.5,spec=.3)
        s.piv=(0,0,0);s.h0=(0,0,.02);s.legs=[];s.l0=[];s.tail=empty('t',s.body);s.t0=0
        fb=lambda p:ell(p,(0,.05,-.20),(.12,.11,.14));s.part('b',fb,(-.15,-.1,-.36),(.15,.2,-.04),.009,s.body,skin,lambda p:np.tile(G,(len(p),1)),4000,.015,lambda p:np.stack([0*p[:,0],0*p[:,0],-1+0*p[:,0]],-1),hm)
        s.head=empty('head',s.body)
        def fh(p):
            k=ell(p,(0,0,.01),(.140,.125,.130));k=U(.05,k,ell(p,(0,-.04,-.045),(.115,.095,.075)))
            for x in(-1,1): k=U(.022,k,ell(p,(x*.027,-.128,-.050),(.038,.036,.030)))
            k=U(.03,k,cap(p,(0,-.10,.04),(0,-.140,-.022),.022,.024))
            for x in(-1,1): k=S(.022,k,ell(p,(x*.062,-.132,.030),(.036,.030,.038)))
            return k
        ch=lambda p:G+(W-G)*np.clip(1.7*np.exp(-(((p-np.array((0,-.14,-.062)))/np.array((.07,.06,.035)))**2).sum(1)),0,1)[:,None]
        ec=np.array((.062,-.104,.030));dn=lambda p:1-.98*(np.exp(-(((np.abs(p[:,0])-ec[0])/.039)**2+((p[:,2]-ec[2])/.044)**2)**2)*(p[:,1]<-.05))
        s.part('lh',fh,(-.17,-.19,-.14),(.17,.15,.17),.006,s.head,skin,ch,11000,lambda p:np.interp(p[:,1],[-.16,-.08],[.005,.012]),lambda p:np.stack([p[:,0]*3,1+0*p[:,0],p[:,2]*2],-1),hm,dens=dn,rad=.0015)
        rng=np.random.default_rng(1);TP=[];TC=[];u=np.linspace(0,1,8)[:,None]
        for k in range(150):
            a=k*2.399;ring=k%3;b=np.array((math.sin(a)*.128,.0+.035*ring,math.cos(a)*.122+.005));d=np.array((math.sin(a),-.18+.16*ring,math.cos(a)));L=(.105,.12,.13)[ring]*rng.uniform(.85,1.15);c=M*rng.uniform(.75,1.5)
            sw=np.cross(d,(0,1,0))*rng.choice((-1,1))*.35
            for j in range(48): o=rng.normal(0,.013,3);TP.append(b+o*(1-.8*u**1.5)+d*L*u+sw*L*u*u);TC.append(c*rng.uniform(.8,1.25))
        strands('mane',np.array(TP),.0021,np.array(TC),hm,s.head)
        nose=mat('ln','#8b4236',rough=.3);sdf_obj('nose',lambda p:U(.012,ell(p,(0,0,.003),(.024,.014,.011)),ell(p,(0,0,-.007),(.010,.011,.010))),(-.04,-.03,-.03),(.04,.03,.03),.003,nose,s.head,loc=(0,-.162,-.026))
        dk=mat('ml3','#6a3418',rough=.8)
        for x in(-1,1):
            P=[]
            for q in np.linspace(0,1,12):
                X=x*.050*q;Z=-.058-.020*math.sin(min(q*1.25,1)*math.pi/2)+.018*max(q-.6,0)/.4;y=-.24
                for _ in range(60): y+=float(fh(np.array([[X,y,Z]]))[0])*.8
                P.append((X,y-.001,Z))
            tube_obj('ml',np.array(P),.0026,dk,s.head,8)
        s.jaw=empty('jaw',s.head,(0,-.06,-.074));s.jmax=.4;sdf_obj('j',lambda p:ell(p,(0,-.050,-.010),(.038,.042,.018)),(-.06,-.11,-.05),(.06,.02,.03),.005,mat('lj',tuple(W),rough=.8),s.jaw);s.g0=(0,-.05,.006);s.tong=uv_sphere('tng',1,mat('tng','#ee7f8c',rough=.35),s.jaw,s.g0,20,12,(.02,.034,.006))
        s.ears=[]
        for x in(-1,1):
            e=empty('ear',s.head,(x*.100,.0,.125));s.ears.append(e);fe=lambda p:S(.008,ell(p,(0,0,0),(.043,.022,.043)),ell(p,(0,-.022,0),(.026,.014,.026)));s.part('ear',fe,(-.06,-.05,-.06),(.06,.05,.06),.005,e,skin,lambda p:np.tile(G,(len(p),1)),1200,.010,lambda p:p*1.0,hm,rad=.0015)
        s.eyes_(ec,.037,'#9a6424','#2e1808',tuple(G*np.array((.8,.75,.7))));s.brows=[];s.b0=[];s.pose()
    def ear_pose(s,e,sx,v): e.rotation_euler=(0,sx*.35,0)

YEL=np.array(lin('#FFD242'))*np.array((1.22,1.10,1.0))
class Duck(Quad):
    def __init__(s):
        super().__init__('Duck');Y=YEL;skin=mat('dskin',rough=.85,attr=True,spec=.15);hm=hair_mat('dfur',rough=.6,spec=.2);ye=lambda p:np.tile(Y,(len(p),1))
        s.piv=(0,0,0);s.h0=(0,0,.02);s.legs=[];s.l0=[];s.tail=empty('t',s.body);s.t0=0
        fb=lambda p:ell(p,(0,.06,-.20),(.145,.15,.125));dw=lambda p:np.stack([p[:,0]*2,.6+0*p[:,0],-.6+0*p[:,0]],-1)
        s.part('b',fb,(-.18,-.12,-.36),(.18,.24,-.04),.009,s.body,skin,ye,7000,.022,dw,hm)
        s.ears=[]
        for x in(-1,1):
            e=empty('w',s.body,(x*.135,.03,-.17));s.ears.append(e);s.part('w',lambda p:ell(p,(0,.03,-.02),(.026,.075,.055)),(-.05,-.08,-.1),(.05,.14,.06),.007,e,skin,lambda p:ye(p)*.93,2200,.022,lambda p:np.stack([0*p[:,0],1+0*p[:,0],-.7+0*p[:,0]],-1),hm)
        s.head=empty('head',s.body);ec=np.array((.066,-.100,.030));fh0=lambda p:U(.05,ell(p,(0,0,.015),(.138,.128,.132)),ell(p,(0,-.03,-.035),(.12,.10,.08)))
        def fh(p):
            k=fh0(p)
            for x in(-1,1): k=S(.022,k,ell(p,(x*.066,-.128,.030),(.036,.028,.040)))
            return k
        dn=lambda p:1-.98*(np.exp(-(((np.abs(p[:,0])-ec[0])/.039)**2+((p[:,2]-ec[2])/.044)**2)**2)*(p[:,1]<-.05))
        s.part('dh',fh,(-.17,-.17,-.14),(.17,.15,.17),.006,s.head,skin,ye,14000,lambda p:np.interp(p[:,1],[-.13,-.05],[.010,.020]),lambda p:np.stack([p[:,0]*3,1+0*p[:,0],p[:,2]*2-.2],-1),hm,dens=dn,rad=.0017)
        rng=np.random.default_rng(3);TP=[];TC=[];u=np.linspace(0,1,8)[:,None]
        for k in range(3):
            a=(k-1)*.5
            for j in range(80): o=rng.normal(0,.006,3);TP.append(np.array((0,0,.14))+o*(1-.8*u)+np.array((a*.5,-.1,1))*.07*u+np.array((a,.5,-.35))*.05*u*u);TC.append(Y*rng.uniform(.9,1.1))
        strands('t',np.array(TP),.0018,np.array(TC),hm,s.head)
        bk=mat('beak','#F58A1F',rough=.4,sss=.1)
        fbk=lambda p:U(.02,ell(p,(0,-.135,-.022),(.052,.062,.017)),ell(p,(0,-.105,-.012),(.040,.040,.024)))
        sdf_obj('bk',fbk,(-.07,-.22,-.06),(.07,-.04,.03),.0045,bk,s.head);dk=mat('nst','#a8550d')
        for x in(-1,1): uv_sphere('n',1,dk,s.head,(x*.015,-.139,-.0045),10,6,(.004,.006,.003))
        s.jaw=empty('jaw',s.head,(0,-.08,-.038));s.jmax=.35;sdf_obj('j',lambda p:ell(p,(0,-.045,-.003),(.043,.052,.012)),(-.06,-.12,-.03),(.06,.03,.03),.0045,mat('bk2','#E87A14',rough=.4),s.jaw)
        s.g0=(0,-.045,.005);s.tong=uv_sphere('tng',1,mat('tng','#ee7f8c'),s.jaw,s.g0,20,12,(.02,.034,.006));s.full()
        s.eyes_(ec,.037,'#5a3a22','#1c0f08',tuple(Y*np.array((.92,.86,.8))));s.brows=[];s.b0=[];s.pose()
    def full(s): pass
    def ear_pose(s,e,sx,v): e.rotation_euler=(.1,-sx*(.25+1.1*v),sx*.1)
class Duckling(Duck):
    """whole baby duck: bust + legs, webbed feet and a perky tail"""
    lo_=60;lt_=-.16
    def full(s):
        Y=YEL;skin=mat('dskin2',rough=.85,attr=True,spec=.15);hm=hair_mat('dfur2',rough=.6,spec=.2);ye=lambda p:np.tile(Y,(len(p),1));s.piv=(0,0,.425);s.h0=(0,0,-.012)
        s.part('tl',lambda p:U(.03,ell(p,(0,.19,-.15),(.055,.06,.045)),cap(p,(0,.20,-.14),(0,.275,-.075),.036,.012)),(-.08,.1,-.22),(.08,.32,-.03),.007,s.body,skin,ye,1600,.022,lambda p:np.stack([0*p[:,0],1+0*p[:,0],.8+0*p[:,0]],-1),hm,gravity=.0)
        og=mat('dfoot','#F58A1F',rough=.5,sss=.05);s.legs=[];s.l0=[]
        def ft(p):
            k=ell(p,(0,-.030,-.158),(.046,.056,.013))
            for a in(-.55,0,.55): k=U(.012,k,cap(p,(0,.012,-.156),(math.sin(a)*.078,-.030-math.cos(a)*.062,-.160),.013,.011))
            return np.maximum(U(.012,k,cap(p,(0,0,.03),(0,.008,-.150),.017,.014)),-(p[...,2]+.169))
        for x in(-1,1): e=empty('leg',s.body);s.legs.append(e);s.l0.append((x*.062,.055,-.255));sdf_obj('ft',ft,(-.11,-.13,-.19),(.11,.06,.06),.005,og,e)
class Cat(Quad):
    """Fluffy orange tabby (portrait bust)."""
    def __init__(s):
        super().__init__('Cat');G=np.array(lin('#F59A3C'));D=np.array(lin('#C9621A'));W=np.array(lin('#fff4e2'));skin=mat('kskin',rough=.85,attr=True,spec=.15);hm=hair_mat('kfur',rough=.5,spec=.3)
        s.piv=(0,0,0);s.h0=(0,0,.02);s.legs=[];s.l0=[];s.tail=empty('t',s.body);s.t0=0
        fb=lambda p:ell(p,(0,.05,-.20),(.125,.115,.14));wb=lambda p:G+(W-G)*(sm((.075-np.abs(p[:,0]))/.03)*(p[:,1]<0))[:,None]
        s.part('b',fb,(-.16,-.1,-.36),(.16,.2,-.04),.009,s.body,skin,wb,6500,.032,lambda p:np.stack([p[:,0],0*p[:,0],-1+0*p[:,0]],-1),hm)
        s.head=empty('head',s.body)
        def fh(p):
            k=ell(p,(0,0,.008),(.150,.125,.124));k=U(.05,k,ell(p,(0,-.03,-.045),(.128,.095,.072)))
            for x in(-1,1): k=U(.02,k,ell(p,(x*.025,-.122,-.048),(.034,.030,.026)))
            for x in(-1,1): k=S(.022,k,ell(p,(x*.066,-.130,.022),(.038,.030,.036)))
            return k
        def ch(p):
            m=np.clip(1.8*np.exp(-(((p-np.array((0,-.13,-.062)))/np.array((.062,.05,.034)))**2).sum(1)),0,1)[:,None]
            st=(np.sin(np.abs(p[:,0])*150+1.2)>.25)*sm((p[:,2]-.055)/.02)*(np.abs(p[:,0])<.075);ck=(np.sin((p[:,2]+.02)*170)>.35)*sm((np.abs(p[:,0])-.098)/.012)*sm((.03-p[:,2])/.02)
            c=G+(D-G)*np.clip(st+ck,0,1)[:,None]*.9;return c*(1-m)+W*m
        ec=np.array((.066,-.100,.022));dn=lambda p:1-.98*(np.exp(-(((np.abs(p[:,0])-ec[0])/.040)**2+((p[:,2]-ec[2])/.042)**2)**2)*(p[:,1]<-.05))
        s.part('kh',fh,(-.19,-.19,-.14),(.19,.15,.17),.006,s.head,skin,ch,15000,lambda p:np.interp(p[:,1],[-.15,-.09,-.03],[.006,.014,.026])+.018*sm((np.abs(p[:,0])-.11)/.03),lambda p:np.stack([p[:,0]*4,1+0*p[:,0],p[:,2]*2-.2],-1),hm,dens=dn,rad=.0016,gravity=.1)
        nose=mat('kn','#ee8a86',rough=.35);sdf_obj('nose',lambda p:U(.010,ell(p,(0,0,.003),(.017,.011,.008)),ell(p,(0,0,-.005),(.007,.009,.008))),(-.03,-.03,-.03),(.03,.03,.03),.0025,nose,s.head,loc=(0,-.151,-.026))
        dk=mat('ml4','#7a3a18',rough=.8);wh=mat('whisk','#fffdf5',rough=.4,emit=.2)
        for x in(-1,1):
            P=[]
            for q in np.linspace(0,1,12):
                X=x*.044*q;Z=-.054-.017*math.sin(min(q*1.25,1)*math.pi/2)+.018*max(q-.6,0)/.4;y=-.24
                for _ in range(60): y+=float(fh(np.array([[X,y,Z]]))[0])*.8
                P.append((X,y-.002,Z))
            tube_obj('ml',np.array(P),.0026,dk,s.head,8)
            for j in(-1,0,1): tube_obj('wk',spline([(x*.042,-.146,-.046+.007*j),(x*.115,-.158,-.040+.020*j),(x*.195,-.135,-.050+.036*j)],12),np.linspace(.0017,.0005,12),wh,s.head,6)
        s.jaw=empty('jaw',s.head,(0,-.055,-.070));s.jmax=.42;sdf_obj('j',lambda p:ell(p,(0,-.050,-.010),(.034,.040,.017)),(-.06,-.11,-.05),(.06,.02,.03),.005,mat('kj',tuple(W),rough=.8),s.jaw);uv_sphere('mi',1,mat('pm','#7a1f28',rough=.6),s.jaw,(0,-.044,.002),20,12,(.028,.038,.008));s.g0=(0,-.05,.006);s.tong=uv_sphere('tng',1,mat('tng','#ee7f8c',rough=.35),s.jaw,s.g0,20,12,(.018,.032,.006))
        s.ears=[];pk=mat('kpe','#f3a79c',rough=.8)
        for x in(-1,1):
            e=empty('ear',s.head,(x*.090,.005,.088));s.ears.append(e);fe=lambda p,x=x:cap(p*np.array((1,2.0,1)),(0,0,0),(x*.030,0,.092),.050,.008)*.6
            s.part('ear',fe,(-.09,-.05,-.06),(.09,.05,.13),.005,e,skin,lambda p:G+(D-G)*(sm((p[:,2]-.04)/.05)*.7)[:,None],2200,.013,lambda p,x=x:np.stack([x*.4+0*p[:,0],.2+0*p[:,0],1+0*p[:,0]],-1),hm,rad=.0015,dens=lambda p,x=x:1-.97*((p[:,1]<-.008)&(np.abs(p[:,0]-x*.3*np.clip(p[:,2],0,1))<.030)&(p[:,2]>.0)))
            sdf_obj('pe',lambda p,x=x:cap(p*np.array((1,3.0,1)),(0,0,0),(x*.022,0,.062),.031,.006)*.4,(-.07,-.04,-.05),(.07,.04,.10),.004,pk,e,loc=(0,-.017,.004))
        s.eyes_(ec,.038,'#5fa83c','#123a10',tuple(G*np.array((.85,.75,.6))));s.brows=[];s.b0=[];s.pose()
    def ear_pose(s,e,sx,v): e.rotation_euler=(0,sx*(.12+.3*v),sx*.12)
def clone(q,name):
    """second actor sharing all mesh / fur data (cheap in memory and in the ray tracer)"""
    import copy
    M={};L=[q.root]+list(q.root.children_recursive)
    for o in L: M[o]=o.copy();bpy.context.scene.collection.objects.link(M[o])
    for o in L:
        if o.parent in M: M[o].parent=M[o.parent];M[o].matrix_parent_inverse=o.matrix_parent_inverse
    def mp(v):
        if isinstance(v,bpy.types.Object): return M.get(v,v)
        if isinstance(v,(list,tuple)): return type(v)(mp(x) for x in v)
        return v
    c=copy.copy(q)
    for k,v in list(q.__dict__.items()): c.__dict__[k]=mp(v)
    c.name=name;return c
