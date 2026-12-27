"""Theo and Mira. Units: Mira = 1.0 tall. Characters face -Y; +X is their LEFT."""
from lib import *
from scipy.interpolate import RegularGridInterpolator

HC=.800   # head centre height
def head_f(p):
    k=ell(p,(0,.004,.018),(.136,.130,.138))
    k=U(.06,k,ell(p,(0,-.030,-.058),(.098,.090,.082)))
    for s in (-1,1): k=U(.045,k,sph(p,(s*.062,-.078,-.050),.040))
    k=U(.05,k,ell(p,(0,-.092,-.110),(.034,.024,.020)))
    k=U(.05,k,ell(p,(0,-.101,-.070),(.042,.023,.026)))
    for s in (-1,1): k=S(.03,k,ell(p,(s*.054,-.140,.006),(.040,.026,.042)))
    k=U(.022,k,ell(p,(0,-.131,-.031),(.0165,.016,.0135)),)
    k=U(.02,k,cap(p,(0,-.118,.01),(0,-.128,-.025),.008,.010))
    for s in (-1,1):
        e=ell(p,(s*.139,.012,-.012),(.017,.029,.037));e=S(.008,e,ell(p,(s*.153,.000,-.010),(.010,.018,.024)))
        k=U(.014,k,e)
    return k
_v=None
def head_mesh():
    global _v
    if _v is None: _v=sdf_mesh(head_f,(-.17,-.17,-.15),(.17,.15,.17),.0052)
    return _v
_x=np.linspace(-.125,.125,90);_z=np.linspace(-.13,.13,90)
def _front():
    X,Z=np.meshgrid(_x,_z,indexing='ij');y=np.full(X.shape,-.20)
    for _ in range(60):
        d=head_f(np.stack([X,y,Z],-1));y=y+np.clip(d,-.02,.02)*.8
    return RegularGridInterpolator((_x,_z),np.minimum(y,0),bounds_error=False,fill_value=None)
_fr=None
def front(x,z):
    global _fr
    if _fr is None: _fr=_front()
    return _fr(np.stack([np.asarray(x,float),np.asarray(z,float)],-1))

EYE=np.array((.0535,-.0985,.006)); ER=.0405
MZ=-.0700

SSS=.22
def skin_mat(name,lip):
    """Skin with an exact per-pixel mouth opening driven by object properties."""
    m=mat(name,rough=.52,attr=True,spec=.28,bump=('noise',420,.04),sss=SSS);N,L=nl(m);b=N['Principled BSDF'];out=N['Material Output']
    def M(op,a,b_=None,c=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,x in enumerate((a,b_,c)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: L.new(x,n.inputs[i])
        return n.outputs[0]
    def P(nm):
        a=N.new('ShaderNodeAttribute');a.attribute_type='OBJECT';a.attribute_name=nm;return a.outputs['Fac']
    co=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(co.outputs['Object'],s.inputs[0]);x,y,z=s.outputs
    x=M('SUBTRACT',x,P('mx'))
    u=M('DIVIDE',x,P('mw'));u2=M('MULTIPLY',u,u);inn=M('SQRT',M('MAXIMUM',M('SUBTRACT',1.0,u2),0.0))
    mid=M('ADD',P('mz'),M('MULTIPLY',P('ms'),u2))
    up=M('ADD',mid,M('MULTIPLY',P('mu'),inn));lo=M('SUBTRACT',mid,M('MULTIPLY',P('ml'),inn))
    d=M('MAXIMUM',M('SUBTRACT',z,up),M('SUBTRACT',lo,z))
    dx=M('MULTIPLY',M('SUBTRACT',M('ABSOLUTE',u),1.0),M('MULTIPLY',P('mw'),2.2));d=M('MAXIMUM',d,dx)
    front_=M('LESS_THAN',y,-.05)
    hole=M('MULTIPLY',M('LESS_THAN',d,0.0),front_)
    # lips
    r=N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=.0058;r.inputs['From Max'].default_value=.0015
    L.new(d,r.inputs['Value']);lipf=M('MULTIPLY',M('MULTIPLY',r.outputs[0],front_),.55)
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(lipf,mx.inputs[0])
    src=b.inputs['Base Color'].links[0].from_socket;L.new(src,mx.inputs[6]);mx.inputs[7].default_value=(*lin(lip),1);L.new(mx.outputs[2],b.inputs['Base Color'])
    tr=N.new('ShaderNodeBsdfTransparent');ms=N.new('ShaderNodeMixShader');L.new(hole,ms.inputs[0]);L.new(b.outputs[0],ms.inputs[1]);L.new(tr.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],out.inputs['Surface'])
    return m

# ---- hands -----------------------------------------------------------------
def hand_f(kind):
    """local: fingers -> -Z, palm normal -> +Y(back of hand -Y), thumb -> -X (mirrored for other side)"""
    curl={'open':(0,0,0,0),'relax':(.45,.5,.55,.6),'point':(0,2.3,2.4,2.4),'fist':(2.3,2.3,2.4,2.4),'two':(0,0,2.4,2.4),'three':(0,0,0,2.4)}[kind]
    spread={'open':.17,'relax':.05,'point':.03,'fist':.03,'two':.16,'three':.14}[kind]
    seg=[]
    for i,c in enumerate(curl):
        x=-.0165+i*.011;a=np.array((x,0,-.034));L0=(.0185,.0205,.0190,.0155)[i];th=(i-1.5)*spread
        ang=c*.55
        for j,l in enumerate((L0,L0*.75)):
            d=np.array((math.sin(th)*math.cos(ang),math.sin(ang),-math.cos(ang)*math.cos(th)));b=a+d*l
            seg.append((a,b,.0072-.0006*j,.0068-.0008*j));a=b;ang=c*1.15
    t0=np.array((-.015,.002,-.012))
    if kind in('fist','point','two','three'): t1=np.array((-.020,.014,-.030));t2=np.array((-.004,.020,-.036))
    else: t1=np.array((-.029,.006,-.026));t2=np.array((-.034,.009,-.042)) if kind=='open' else np.array((-.028,.012,-.044))
    def f(p):
        k=ell(p,(0,0,-.020),(.0235,.0125,.0225));k=U(.012,k,cap(p,(0,0,.020),(0,0,-.012),.0158,.0145))
        g=None
        for a,b,ra,rb in seg:
            d=cap(p,a,b,ra,rb);g=d if g is None else U(.0035,g,d)
        k=U(.010,k,g);k=U(.009,k,U(.004,cap(p,t0,t1,.0088,.0082),cap(p,t1,t2,.0082,.0070)));return k
    return f
_hc={}
HANDS=('open','relax','point','fist','two','three')
def hand_mesh(k):
    if k not in _hc: _hc[k]=sdf_mesh(hand_f(k),(-.055,-.03,-.095),(.045,.05,.03),.0026)
    return _hc[k]

def ik(a,t,l1,l2,pole):
    a=np.asarray(a,float);t=np.asarray(t,float);d=t-a;D=np.linalg.norm(d);m=(l1+l2)*.995
    if D>m: d=d/D*m;t=a+d;D=m
    D=max(D,abs(l1-l2)+1e-3);n=d/np.linalg.norm(d);x=(l1*l1-l2*l2+D*D)/(2*D);h=math.sqrt(max(l1*l1-x*x,0))
    p=np.asarray(pole,float);p=p-n*(p@n);p/=max(np.linalg.norm(p),1e-6)
    return a+n*x+p*h,t

SH=np.array((.078,.004,.605));UA,FA=.108,.100
HIP=np.array((.045,.0,.325));UL,LL=.150,.150

class Kid:
    def __init__(s,name,skin,hairc,iris,irisd,lip,seed):
        s.name=name;s.root=empty(name);s.pel=empty(name+'_pel',s.root,(0,0,.36));s.chest=empty(name+'_chest',s.pel)
        s.neck=empty(name+'_neck',s.chest,(0,.004,.285));s.head=empty(name+'_head',s.neck,(0,-.004,HC-.36-.285));s.head.scale=(1.1,)*3
        s.seed=seed;s.skinc=np.array(lin(skin));s.hairc=np.array(lin(hairc))
        s.mskin=skin_mat(name+'_skin',lip);s.mlid=mat(name+'_lid',rough=.52,attr=True,spec=.28,sss=SSS)
        s.mdark=mat(name+'_dark',tuple(s.hairc*.45),rough=.6);s.build_head(iris,irisd);s.build_limbs()
        s.book_on=True
    # head -------------------------------------------------------------------
    def build_head(s,iris,irisd):
        v,f=head_mesh();c=np.tile(s.skinc,(len(v),1))
        bl=np.zeros(len(v))
        for sx in(-1,1): bl+=.66*np.exp(-(((v[:,0]-sx*.076)/.030)**2+((v[:,2]+.044)/.021)**2))*(v[:,1]<0)
        bl+=.38*np.exp(-((v-np.array((0,-.146,-.031)))**2).sum(1)/.016**2)
        bl+=.30*np.clip((np.abs(v[:,0])-.135)/.015,0,1)
        blush=s.skinc*np.array((1.12,.60,.55));c=c*(1-bl[:,None])+blush*bl[:,None]
        s.hv=v.copy();s.face=mesh_obj(s.name+'_face',v,f,s.mskin,s.head,c)
        for k in('mx','mw','mz','ms','mu','ml'): s.face[k]=.01
        s._mk=None
        mb=mat(s.name+'_mouth','#7a1c26',rough=.7);s.bag=uv_sphere(s.name+'_bag',1,mb,s.head,scale=(.050,.040,.042));s.bag.location=(0,-.070,MZ-.005)
        s.tongue=uv_sphere('tongue',1,mat('tongue','#e8707a',rough=.4,emit=.18),s.head,scale=(.023,.026,.010))
        th=np.linspace(-1,1,17);tv=[];tf=[]
        for i,a in enumerate(th):
            x=.036*a;y=-.1130+.024*a*a
            for dy,dz in((0,.006),(-.0015,0),(0,-.0055),(.004,-.0055),(.004,.006)): tv.append((x,y+dy,dz*(1-.25*a*a)))
        for i in range(16):
            for j in range(5): k=(j+1)%5;tf.append((i*5+j,i*5+k,i*5+5+k,i*5+5+j))
        s.teeth=mesh_obj('teeth',tv,tf,mat('teeth','#fffaf2',rough=.25,emit=.30),s.head)
        me=eye_mat(s.name+'_iris',iris,irisd);hl=mat('hl','#ffffff',emit=1.6)
        s.eyes=[]
        for sx in(-1,1):
            e=empty('eye',s.head,(EYE*np.array((sx,1,1))));e.scale=(ER*1.0,ER*.96,ER*1.14);e.rotation_euler=(0,0,sx*.20)
            ball=uv_sphere('ball',1,me,e,seg=48,rings=32)
            up=s.lid(e,1,sx);lo=s.lid(e,-1,sx)
            hls=[]
            for (a,b_,r) in((-.27,.33,.135),(.20,-.26,.062)):
                d=np.array((a,-1,b_));d/=np.linalg.norm(d);h=uv_sphere('hl',1,hl,e,seg=16,rings=10,scale=(r,.03,r*.92));h.location=d*1.0;h.rotation_euler=(0,0,math.atan2(a,1));hls.append(h)
            s.eyes.append((e,ball,up,lo,hls))
        # brows
        s.brows=[mesh_obj('brow',tube_verts(np.linspace((0,0,0),(.05,0,.0),14),.004,10),tube_faces(14,10),mat(s.name+'_brow',tuple(s.hairc*.8),rough=.8,bump=('noise',300,.4)),s.head) for _ in(0,1)]
    def lid(s,e,sg,sx):
        R=1.075;v=[];f=[];n,m=33,17
        for i in range(m):
            a=(i/(m-1))*np.pi/2*1.0            # from rim (0) to pole
            for j in range(n):
                b=np.pi*j/(n-1)                # left..right via front
                b=-np.pi*.04+b*1.08
                v.append((R*math.cos(a)*math.cos(b),-R*math.cos(a)*math.sin(b),sg*R*math.sin(a)))
        for i in range(m-1):
            for j in range(n-1):
                q=(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j);f.append(q if sg>0 else q[::-1])
        c=np.tile(s.skinc*np.array((.99,.93,.90)),(len(v),1))
        o=mesh_obj('lid',v,f,s.mlid,e,c)
        b=np.linspace(.04,np.pi-.04,30);p=np.stack([np.cos(b),-np.sin(b),np.zeros(30)],-1)*(R+.005)
        if sg>0:
            r=.020+.045*np.sin(b)**.6;tube_obj('lash',p,r,s.mdark,o,10,flat=None)
            if s.name=='Mira':
                for q,l in((.20,.30),(.38,.34),(.60,.30),(.86,.24)):
                    b_=q if sx>0 else np.pi-q
                    a=np.array((math.cos(b_),-math.sin(b_),0))*R;d=np.array((math.cos(b_)*1.0,-math.sin(b_)*.9,.25));d/=np.linalg.norm(d)
                    P=np.array([a+d*l*u+np.array((0,0,.38*l*u*u)) for u in np.linspace(0,1,7)]);tube_obj('l',P,np.linspace(.042,.006,7),s.mdark,o,8)
        else: tube_obj('rim',p,.018,mat('lr',tuple(s.skinc*np.array((.86,.66,.60)))),o,8)
        return o
    # limbs ------------------------------------------------------------------
    def build_limbs(s):
        s.nm=s.mlid;sk=lambda n:np.tile(s.skinc,(n,1))
        s.arm=[];s.sl=[];s.leg=[];s.hnd=[]
        n=22;f=tube_faces(n,14)
        for i in(0,1):
            s.arm.append(mesh_obj('arm',np.zeros((n*14+2,3)),f,s.nm,s.root,sk(n*14+2)))
            s.leg.append(mesh_obj('leg',np.zeros((n*14+2,3)),f,s.nm,s.root,sk(n*14+2)))
            hs={}
            for k in HANDS:
                v,fc=hand_mesh(k);v=v.copy()
                if i==0: v[:,0]*=-1;fc=fc[:,::-1]       # i=0 : character's right (-X)
                c=np.tile(s.skinc,(len(v),1));w=np.clip((-v[:,2]-.045)/.03,0,1)[:,None]*.35;c=c*(1-w)+c*np.array((1.08,.7,.66))*w
                hs[k]=mesh_obj('hand_'+k,v,fc,s.nm,s.root,c)
            s.hnd.append(hs)
        s.neckm=tube_obj('neck',np.linspace((0,.012,.235),(0,.002,.36),8),np.array([.042,.035,.031,.030,.030,.032,.036,.04]),s.nm,s.chest,18)
        me=s.neckm.data;a=me.attributes.new('Col','FLOAT_COLOR','POINT');c=np.ones((len(me.vertices),4),np.float32);c[:,:3]=s.skinc*.93;a.data.foreach_set('color',c.ravel())
    def shoes(s,main,sole,lace):
        def up(p): 
            k=U(.02,ell(p,(0,-.030,.020),(.034,.048,.026)),ell(p,(0,.018,.028),(.028,.032,.032)));k=np.maximum(k,-(p[...,2]-.006));k=S(.006,k,cap(p,(0,.016,.05),(0,.020,.09),.021));return k
        def so(p): return np.maximum(U(.02,ell(p,(0,-.030,.006),(.037,.052,.03)),ell(p,(0,.018,.006),(.031,.036,.03))),np.abs(p[...,2]-.006)-.0075)
        def toe(p): return I(.004,ell(p,(0,-.032,.019),(.0365,.050,.024)),p[...,1]+.052)
        s.shoe=[]
        mm,ms,ml=mat('shoe',main,rough=.6,bump=('weave',160,.25)),mat('sole',sole,rough=.6),mat('lace',lace,rough=.7)
        for i in(0,1):
            e=empty('foot',s.root);sdf_obj('shoe',up,(-.05,-.09,-.005),(.05,.07,.08),.0035,mm,e);sdf_obj('sole',so,(-.05,-.1,-.01),(.05,.07,.03),.0032,ms,e);sdf_obj('toe',toe,(-.05,-.1,-.01),(.05,.0,.06),.0032,ms,e)
            for y,z in((-.036,.0475),(-.024,.0535),(-.012,.0585)):
                P=np.array([(x,y,z-9*x*x) for x in np.linspace(-.019,.019,9)]);tube_obj('lace',P,.0032,ml,e,8)
            for q in(-1,1):
                a=np.linspace(0,2*np.pi,14);P=np.stack([q*(.010+.009*np.cos(a)),-.010+.004*np.sin(a)-0.003,.062+.007*np.sin(a)],-1);tube_obj('bow',P,.0024,ml,e,8)
            s.shoe.append(e)
    # pose -------------------------------------------------------------------
    def face_pose(s,smile=.6,jaw=0,wide=0,rnd=0,brow=0,brow_ang=0,browL=None,blink=0,squint=0,wideeye=0,gaze=(0,0)):
        """jaw 0..1; wide -1..1; rnd 0..1; gaze yaw,pitch radians."""
        w=(.0275+.0135*smile+.007*wide)*(1-.52*rnd);cu=.0200*smile*(1-.7*rnd)
        mu=.0008+.0050*jaw+.0045*rnd*jaw;ml=.0009+.029*jaw*(1-.1*rnd)
        if smile>.8: mu*=.6
        z=MZ-.45*cu+.002*rnd
        for k,x in zip(('mx','mw','mz','ms','mu','ml'),(0,w,z,cu,mu,ml)): s.face[k]=float(x)
        s.face.update_tag()
        key=(round(smile,2),round(jaw,2),round(squint,2),round(rnd,2))
        if key!=s._mk:
            s._mk=key;v=s.hv.copy()
            low=sm((MZ+.004-v[:,2])/.03)*sm((-v[:,1]+.01)/.08)
            v[:,2]-=low*jaw*.017;v[:,1]+=low*jaw*.004
            for sx in(-1,1):
                g=np.exp(-(((v[:,0]-sx*.066)/.030)**2+((v[:,2]+.050)/.024)**2))*(v[:,1]<0)
                v[:,2]+=g*.007*max(smile,0);v[:,1]-=g*.007*max(smile,0);v[:,0]+=g*sx*.003*smile
            g=np.exp(-((v[:,0]/.03)**2+((v[:,2]-MZ)/.022)**2))*(v[:,1]<0);v[:,1]-=g*.007*rnd
            set_co(s.face,v)
        s.teeth.location=(0,-.004*rnd,z+mu*.6+.0005);s.teeth.scale=((1-.45*rnd),1,1);s.teeth.hide_render=bool(jaw<.12)
        s.tongue.location=(0,-.082,z-ml-.001);s.tongue.hide_render=bool(jaw<.12)
        for i,(e,ball,up,lo,hls) in enumerate(s.eyes):
            sx=(-1,1)[i];yaw,pit=gaze;yaw=np.clip(yaw,-.6,.6);pit=np.clip(pit,-.4,.4)
            ball.rotation_euler=(-pit,0,yaw-sx*.20*.75)
            op=math.radians(53+14*wideeye-17*squint)+pit*.35
            cl=math.radians(-14)
            lw=math.radians(50+8*wideeye-30*squint-12*max(smile-.5,0))
            b=np.clip(blink,0,1);up.rotation_euler=(-(op*(1-b)+cl*b),-sx*.05,0)
            lo.rotation_euler=((lw*(1-b)+math.radians(15)*b),sx*-.05,0)
            for h in hls: h.hide_render=bool(b>.45)
        for i in(0,1):
            sx=(-1,1)[i];br=brow if (browL is None or i==0) else browL
            u=np.linspace(0,1,14);x=sx*(.022+.062*u);zz=.071+.013*np.sin(np.pi*(.30+.52*u))-.006*u+.017*br+brow_ang*(.5-u)*.03-.005*b
            y=front(x,zz)-.0025;P=np.stack([x,y,zz],-1);r=.0068*np.interp(u,[0,.25,.7,1],[.65,1,.8,.28])
            set_co(s.brows[i],tube_verts(P,r,10,flat=.7))
    def pose(s,loc=(0,0,0),yaw=0,crouch=0,lean=0,side=0,twist=0,head=(0,0,0),hands=None,hk=('relax','relax'),palm=(None,None),feet=None,pole=None,swing=0,breath=0,scale=1,local=False,**fc):
        """hands: [right,left] targets in chest-rest space (root coords). feet: [(x,y,z,pitch)]*2."""
        s.root.location=loc;s.root.rotation_euler=(0,0,yaw);s.root.scale=(scale,)*3
        s.pel.location=(side*.03,0,.36-crouch);s.pel.rotation_euler=(lean*.35,side*.10,twist*.3)
        s.chest.rotation_euler=(lean*.65,side*.12,twist*.7);s.chest.scale=(1+.006*breath,1+.012*breath,1)
        hy,hp,hr=head;s.neck.rotation_euler=(hp*.4-lean*.5,hr*.35,hy*.35);s.head.rotation_euler=(hp*.6,hr*.65,hy*.65)
        Mc=Matrix.Translation(s.pel.location)@s.pel.rotation_euler.to_matrix().to_4x4()@s.chest.rotation_euler.to_matrix().to_4x4()
        s.Mc=Mc;Mp=Matrix.Translation(s.pel.location)@s.pel.rotation_euler.to_matrix().to_4x4()
        tc=lambda p:np.array(Mc@(Vector(p)-Vector((0,0,.36))))
        tp=lambda p:np.array(Mp@(Vector(p)-Vector((0,0,.36))))
        hands=hands or [None,None];feet=feet or [None,None];pole=pole or [None,None];s.ap=[];s.lp=[]
        for i in(0,1):
            sx=(-1,1)[i];a=tc(SH*np.array((sx,1,1)));t=hands[i]
            t=tc((sx*.150,-.022,.415)) if t is None else np.asarray(t,float)
            po=pole[i] if pole[i] is not None else (sx*.55,.8,-.45)
            e,w=ik(a,t,UA,FA,po);P=spline([a,a*.5+e*.5,e,e*.5+w*.5,w],22)
            P=P*.6+.4*np.array(P);r=np.interp(np.linspace(0,1,22),[0,.25,.5,.75,1],[.030,.027,.0235,.0215,.0170])
            set_co(s.arm[i],tube_verts(P,r,14));s.ap.append((a,e,w,P))
            d=(w-e);d/=np.linalg.norm(d);pn=palm[i];pn=np.array((-sx*.9,.35,0) if pn is None else pn,float);pn=pn-d*(pn@d);pn/=np.linalg.norm(pn)
            Z=-d;Y=pn;X=np.cross(Y,Z);R=Matrix([[X[j],Y[j],Z[j],0] for j in range(3)]+[[0,0,0,1]])
            for k,o in s.hnd[i].items():
                o.hide_render=k!=hk[i]
                if k==hk[i]: o.matrix_basis=Matrix.Translation(Vector(w+d*.004))@R
            h=tp(HIP*np.array((sx,1,1)));ft=feet[i] if feet[i] is not None else (sx*.052,0,0,0)
            fx,fy,fz,fp=ft;ank=np.array((fx,fy+.018*math.cos(fp)+.0,fz+.055+.02*abs(math.sin(fp))));
            k,_=ik(h,ank,UL,LL,(sx*.12,-1,.1));P=spline([h,h*.5+k*.5,k,k*.5+ank*.5,ank],22)
            r=np.interp(np.linspace(0,1,22),[0,.3,.5,.75,1],[.042,.036,.030,.029,.0205]);set_co(s.leg[i],tube_verts(P,r,14));s.lp.append((h,k,ank,P))
            s.shoe[i].location=(fx,fy,fz);s.shoe[i].rotation_euler=(fp,0,sx*.14)
        s.lastR=R;s.dress(swing,crouch);s.face_pose(**fc)
    def dress(s,swing,crouch): pass

def torso_f(p):
    k=U(.05,ell(p,(0,.004,.545),(.076,.054,.070)),ell(p,(0,.0,.445),(.074,.060,.075)))
    k=U(.03,k,cap(p,(-.066,.006,.603),(.066,.006,.603),.026));k=U(.02,k,cap(p,(0,.010,.60),(0,.008,.632),.040,.036));return k
off=np.array((0,0,.36))
def fold(p,a=1): return a*(.0022*np.sin(34*p[...,0]+22*p[...,2]+5*np.sin(18*p[...,2]))+.0018*np.sin(52*p[...,2]-26*np.abs(p[...,0])+3*np.sin(30*p[...,0])))

class Theo(Kid):
    def __init__(s):
        super().__init__('Theo','#C48C66','#3B2618','#8E7A3C','#3a2c10','#a8483f',3)
        tee=mat('tee','#F28C28',rough=.85,sheen=.35,bump=('weave',190,.35),noise=(9,.05))
        def f(p):
            q=p+off;k=torso_f(q)-.0075+fold(q,.9)*np.clip((.60-q[...,2])/.05,0,1)
            hem=cap(q,(0,0,.40),(0,0,.46),.086,.072)*1.0
            hem=ell(q,(0,.0,.42),(.092,.074,.085))+fold(q,.8);k=U(.03,k,hem)
            k=np.maximum(k,.388-q[...,2]);k=np.maximum(k,-sph(q,(0,.004,.664),.044));return k
        s.tee=sdf_obj('tee',f,(-.13,-.11,.0),(.13,.11,.30),.0042,tee,s.chest)
        s.tf=f;s.mtee=tee;rib=mat('rib','#dd7a1c',rough=.9,sheen=.3,bump=('weave',300,.4))
        a=np.linspace(0,2*np.pi,40);s_=np.stack([.0405*np.sin(a),.004-.0405*np.cos(a),.281+.004*np.cos(a)],-1);tube_obj('collar',s_,.0068,rib,s.chest,10,caps=False)
        # atom symbol sitting on the shirt
        wh=mat('white','#ffffff',rough=.8)
        def onshirt(x,z,o=.0012):
            y=np.full(len(x),-.2)
            for _ in range(40): y=y+f(np.stack([x,y,z],-1))*.8
            return np.stack([x,y-o,z],-1)
        c=np.array((.030,.203))
        for an in(0,np.pi/3,2*np.pi/3):
            u=.028*np.cos(a);w=.0098*np.sin(a);x=c[0]+u*math.cos(an)-w*math.sin(an);z=c[1]+u*math.sin(an)+w*math.cos(an);tube_obj('orbit',onshirt(x,z),.0018,wh,s.chest,8,caps=False)
        d=uv_sphere('dot',.0052,wh,s.chest,seg=16,rings=10);d.location=onshirt(np.array([.030]),np.array([.203]))[0]
        # shorts
        s.mkh=mat('khaki','#C9B48A',rough=.9,sheen=.2,bump=('weave',210,.4),noise=(12,.05))
        g=lambda p:U(.03,ell(p+off,(0,.004,.375),(.082,.064,.050)),ell(p+off,(0,.004,.345),(.080,.062,.040)))
        sdf_obj('pelvis',g,(-.12,-.1,-.09),(.12,.1,.09),.005,s.mkh,s.pel)
        s.sh=[mesh_obj('short',np.zeros((18*24+2,3)),tube_faces(18,24),s.mkh,s.root) for _ in(0,1)]
        s.slv=[mesh_obj('sleeve',np.zeros((16*20+2,3)),tube_faces(16,20),tee,s.root) for _ in(0,1)]
        s.sock=[mesh_obj('sock',np.zeros((8*14+2,3)),tube_faces(8,14),mat('sock','#ffffff',rough=.9,bump=('weave',260,.3)),s.root) for _ in(0,1)]
        s.shoes('#ffffff','#F28C28','#F28C28')
        # satchel: strap from character's right shoulder (-X) to left hip (+X)
        le=mat('leather','#7A4E2D',rough=.55,bump=('noise',90,.25),noise=(20,.12));br=mat('brass','#c9973f',rough=.25,metal=1)
        def strap(sgn):
            u=np.linspace(0,1,26);P=[]
            for q in u:
                x=-.062+.158*q;z=.262-.235*q
                if sgn<0: 
                    y=-.2
                    for _ in range(40): y+=f(np.array([[x,y,z]]))[0]*.8
                    y=min(y,-.02)-.002
                else:
                    y=.2
                    for _ in range(40): y-=f(np.array([[x,y,z]]))[0]*.8
                    y=max(y,.02)+.002
                P.append((x,y,z))
            return np.array(P)
        F=strap(-1);B=strap(1);top=np.array([(-.064,-.012,.282),(-.064,.012,.283)])
        P=spline(np.vstack([F[::-1][::3],top,B[::3]]),60);tube_obj('strap',P,.0085,le,s.chest,10,flat=.28)
        bag=empty('bag',s.chest,(.112,.0,-.005));bag.rotation_euler=(0,.12,.0)
        sdf_obj('bagb',lambda p:box(p,(0,0,0),(.020,.048,.036),.012),(-.04,-.07,-.05),(.04,.07,.05),.0035,le,bag)
        sdf_obj('flap',lambda p:np.maximum(box(p,(0,0,.006),(.0235,.051,.035),.013),-(p[...,2]+.008+.10*np.abs(p[...,1])*0)),(-.04,-.07,-.05),(.04,.07,.06),.0035,le,bag)
        sdf_obj('buckle',lambda p:np.maximum(box(p,(0,0,0),(.003,.009,.010),.002),-box(p,(0,0,0),(.01,.005,.006),.001)),(-.01,-.02,-.02),(.01,.02,.02),.0015,br,bag,loc=(.0245,0,-.006))
        s.mg=empty('mag',s.chest,(.040,-.086,.075));an=np.linspace(0,2*np.pi,30)
        tube_obj('cord',spline([(.02,-.075,.14),(.034,-.086,.115),(.040,-.088,.100)],10),.0016,le,s.chest,6)
        tube_obj('ring',np.stack([.017*np.cos(an),0*an,-.002+.017*np.sin(an)],-1),.0030,br,s.mg,10,caps=False);tube_obj('hd',np.array([(0,0,-.019),(0,0,-.03),(0,0,-.045)]),.0036,le,s.mg,10)
        uv_sphere('lens',1,mat('lens','#e8f6ff',rough=.05,spec=.7),s.mg,(0,0,-.002),20,12,(.016,.002,.016))
        s.glasses();s.hair()
    def glasses(s):
        g=mat('tort','#8A5A2B',rough=.18,spec=.6,noise=(70,.55),coat=.5);a=np.linspace(0,2*np.pi,48);R=.0515
        for sx in(-1,1):
            c=np.array((sx*.0560,-.151,.004));th=sx*.17
            P=np.stack([c[0]+R*np.cos(a)*math.cos(th),c[1]+R*np.cos(a)*math.sin(th)*1.0,c[2]+R*np.sin(a)*.98],-1);tube_obj('rim',P,.0040,g,s.head,10,caps=False)
            tube_obj('temple',spline([(sx*.106,-.142,.012),(sx*.128,-.10,.013),(sx*.143,-.04,.010),(sx*.147,.01,.008),(sx*.146,.025,-.004)],20),.0034,g,s.head,8)
        tube_obj('bridge',spline([(-.0075,-.1535,.010),(-.004,-.157,.016),(.004,-.157,.016),(.0075,-.1535,.010)],12),.0036,g,s.head,8)
    def hair(s):
        rng=np.random.default_rng(5);hm=hair_mat('theo_hair',rough=.42)
        hl=lambda x: .066+.018*np.cos(x*9)     # hairline height
        def cf(p):
            k=ell(p,(0,.012,.026),(.146,.139,.147))+.0025*np.sin(60*p[...,0])*np.sin(60*p[...,2])
            lim=np.where(p[...,1]<-.03,.097-p[...,2],np.where(p[...,1]<.03,.020+(-p[...,1]+.03)*1.0-p[...,2],-.070-p[...,2]))
            return np.maximum(k,lim*.7)
        v,f=sdf_mesh(cf,(-.17,-.16,-.13),(.17,.17,.19),.006);mesh_obj('cap',v,f,mat('capm',tuple(s.hairc*.55),rough=.8),s.head)
        # curls: helical bundles
        P0=surf_sample(v,f,2600,rng,lambda p:(np.linalg.norm((p-np.array((0,.012,.026)))/np.array((.146,.139,.147)),axis=-1)>.97).astype(float))
        keep=[]
        for p in P0:
            if all(np.linalg.norm(p-q)>.0195 for q in keep): keep.append(p)
        S_=[];C=[]
        for p in keep:
            n=(p-np.array((0,.012,.0)))/np.array((.146,.139,.15));n/=np.linalg.norm(n);t=np.cross(n,rng.normal(size=3));t/=np.linalg.norm(t);b=np.cross(n,t)
            R=rng.uniform(.0095,.0135);turns=rng.uniform(1.5,2.1);h=rng.uniform(.016,.026);ph0=rng.uniform(0,6.28);sg=rng.choice((-1,1));c0=s.hairc*rng.uniform(.8,1.45)
            for j in range(22):
                o=rng.normal(0,.0021,3);u=np.linspace(0,1,20);an=ph0+sg*u*turns*2*np.pi;r=R*(.75+.45*u)*(1-.35*u*u)
                S_.append(p+n*(-.004+h*u)[:,None]+(r*np.cos(an))[:,None]*t+(r*np.sin(an))[:,None]*b+o*(.6+.5*u)[:,None]);C.append(c0*rng.uniform(.85,1.2))
        # signature springy curl
        for j in range(60):
            o=rng.normal(0,.0026,3);u=np.linspace(0,1,20);an=.4+u*2.3*2*np.pi;r=.014*(1-.45*u);x=.004+.012*u;S_.append(np.stack([x+r*np.cos(an),-.030-.012*u+r*np.sin(an),.158+.066*u],-1)+o);C.append(s.hairc*rng.uniform(1,1.5))
        strands('curls',np.array(S_),.00135,np.array(C),hm,s.head,taper=.6)
    def dress(s,swing,crouch):
        for i in(0,1):
            sx=(-1,1)[i];a,e,w,P=s.ap[i];q=spline([a+(a-e)*.12+np.array((-sx*.012,0,.002)),a,a*.55+e*.45,a*.22+e*.78],16)
            r=np.interp(np.linspace(0,1,16),[0,.3,.7,1],[.030,.0355,.039,.043])+.0009*np.sin(np.arange(16)*1.7);V=tube_verts(q,r,20);V[-1]=q[-3];set_co(s.slv[i],V)
            h,k,an,P=s.lp[i];q=spline([h+(h-k)*.10,h,h*.5+k*.5,k+(k-h)*.02],18)
            r=np.interp(np.linspace(0,1,18),[0,.3,.7,1],[.046,.050,.050,.053]);r=np.tile(r[:,None],(1,24))+.0014*np.sin(np.arange(24)*2*np.pi/24*5+1)[None]*np.linspace(0,1,18)[:,None]
            V=tube_verts(q,r,24);V[-1]=q[-3];set_co(s.sh[i],V)
            q=np.linspace(an+(k-an)*.24,an-np.array((0,0,.012)),8);set_co(s.sock[i],tube_verts(q,np.array([.0262,.0285,.0265,.0255,.025,.0245,.024,.024]),14))

class Mira(Kid):
    def __init__(s):
        super().__init__('Mira','#DDB592','#3A2417','#5a3018','#1c0d06','#c4525a',8)
        fr=mat('freck','#B07F5C',rough=.7);rng=np.random.default_rng(2)
        for i in range(17):
            x=rng.uniform(-.078,.078);z=-.034+rng.uniform(-.012,.012)+.006*abs(x)/.07
            if abs(x)<.014: z=-.022+rng.uniform(-.008,.004)
            r=rng.uniform(.0013,.0021);o=uv_sphere('fr',1,fr,s.head,(x,front([x],[z])[0]-.0001,z),10,6,(r,.0007,r));o['fx']=1
        wt=mat('wtee','#ffffff',rough=.85,sheen=.3,bump=('weave',200,.3));pk=mat('pink','#F29DB2',rough=.88,sheen=.4,bump=('weave',150,.45),noise=(10,.05));s.pk=pk
        def tf(p):
            q=p+off;k=torso_f(q)-.0055+fold(q,.6);k=np.maximum(k,.40-q[...,2]);return np.maximum(k,-sph(q,(0,.004,.664),.044))
        sdf_obj('wt',tf,(-.13,-.11,.02),(.13,.11,.30),.0045,wt,s.chest)
        a=np.linspace(0,2*np.pi,40);tube_obj('collar',np.stack([.0405*np.sin(a),.004-.0405*np.cos(a),.281+.004*np.cos(a)],-1),.0065,wt,s.chest,10,caps=False)
        def bib(p):
            q=p+off;k=torso_f(q)-.0100+fold(q,.5);fz=.545-q[...,2];side_=np.abs(q[...,0])-(.052+.25*np.clip(.50-q[...,2],0,.1))
            fr_=np.where(q[...,1]<0,np.maximum(q[...,2]-.572,np.where(q[...,2]>.49,side_,-1)),q[...,2]-.50)
            return np.maximum(np.maximum(k,fr_),.395-q[...,2])
        s.bibf=bib;sdf_obj('bib',bib,(-.12,-.11,.02),(.12,.11,.25),.0036,pk,s.chest)
        def surf(x,z,sg,f=lambda p:torso_f(p+off)-.0065):
            y=np.full(len(x),sg*.2)
            for _ in range(50): y=y-sg*f(np.stack([x,y,z],-1))*.8
            return np.stack([x,y,z],-1)
        for sx in(-1,1):
            u=np.linspace(0,1,8);F=surf(sx*(.036+.012*u),.200+.065*u,-1);F[:,1]-=.004;B=surf(sx*(.048-.085*u),.262-.14*u,1);B[:,1]+=.003
            P=spline(np.vstack([F,[(sx*.050,-.010,.278),(sx*.050,.014,.278)],B]),44);tube_obj('strap',P,.0105,pk,s.chest,10,flat=.28)
            b=uv_sphere('btn',1,mat('btn','#fffdf8',rough=.3),s.chest,seg=20,rings=10,scale=(.0072,.0032,.0072));b.location=surf(np.array([sx*.037]),np.array([.197]),-1,bib)[0]+np.array((0,-.004,0))
        # pocket + waistband
        pw=mat('pinkd','#E88BA3',rough=.88,sheen=.4,bump=('weave',150,.45))
        X,Z=np.meshgrid(np.linspace(-.024,.024,12),np.linspace(.125,.165,10));V=surf(X.ravel(),Z.ravel(),-1,bib);V[:,1]-=.0028;f=[(r*12+c,r*12+c+1,r*12+c+13,r*12+c+12) for r in range(9) for c in range(11)];o=mesh_obj('pocket',V,f,pw,s.chest);md=o.modifiers.new('s','SOLIDIFY');md.thickness=-.003
        a=np.linspace(0,2*np.pi,50);q=surf(.0*a,np.full(50,.09),-1)
        s.sk=(24,72);s.skirt=mesh_obj('skirt',np.zeros((24*72,3)),[(i*72+j,i*72+(j+1)%72,(i+1)*72+(j+1)%72,(i+1)*72+j) for i in range(23) for j in range(72)],pk,s.root);md=s.skirt.modifiers.new('s','SOLIDIFY');md.thickness=.004
        tube_obj('band',np.stack([.0855*np.sin(a),.0-.0715*np.cos(a),.073+0*a],-1),.0075,pw,s.chest,10,flat=None,caps=False)
        s.slv=[mesh_obj('sleeve',np.zeros((16*20+2,3)),tube_faces(16,20),wt,s.root) for _ in(0,1)]
        s.sock=[mesh_obj('sock',np.zeros((8*14+2,3)),tube_faces(8,14),mat('sock','#ffffff',rough=.9,bump=('weave',260,.3)),s.root) for _ in(0,1)]
        s.shoes('#ffffff','#f4f0ea','#ffffff')
        s.book=empty('book',s.root);bk=mat('bk','#7A4E2D',rough=.6,bump=('noise',80,.3));sdf_obj('cov',lambda p:box(p,(0,0,0),(.0075,.045,.058),.003),(-.02,-.06,-.07),(.02,.06,.07),.0035,bk,s.book);sdf_obj('pg',lambda p:box(p,(0,-.002,0),(.0050,.046,.055),.001),(-.02,-.06,-.07),(.02,.06,.07),.0035,mat('pg','#f6efe0'),s.book)
        s.hair()
    def hair(s):
        rng=np.random.default_rng(4);hm=hair_mat('mira_hair',rough=.33,spec=.55)
        c=np.array((0,.012,.022));R=np.array((.1465,.141,.146))
        def cf(p):
            k=ell(p,c,R-.002);x=np.abs(p[...,0]);hz=.112-.055*(x/.12)**1.5-.35*np.clip(x-.105,0,1)
            lim=np.where(p[...,1]<-.025,hz-p[...,2],np.where(p[...,1]<.035,-.0-p[...,2]-(p[...,1]+.025)*.6,-.085-p[...,2]))
            return np.maximum(k,lim*.7)
        v,f=sdf_mesh(cf,(-.17,-.16,-.13),(.17,.17,.19),.006);mesh_obj('cap',v,f,mat('capm2',tuple(s.hairc*.6),rough=.6),s.head)
        S_=[];C=[];root={}
        for sx in(-1,1):
            B=np.array((sx*.130,.030,-.062));root[sx]=B
            for i in range(4200):
                t=rng.random()            # along the part line, front hairline -> nape
                ang=-.98+t*3.35;pass
                ph=math.radians(-54)+t*math.radians(182);d0=np.array((sx*.03,math.sin(ph),math.cos(ph)));d0/=np.linalg.norm(d0)
                d1=(B-c)/R;d1/=np.linalg.norm(d1);om=math.acos(np.clip(d0@d1,-1,1));u=np.linspace(0,1,14)
                D=(np.sin((1-u)*om)[:,None]*d0+np.sin(u*om)[:,None]*d1)/math.sin(om)
                D[:,2]+=.20*np.sin(np.pi*u)*(1 if ph<0 else .2);D/=np.linalg.norm(D,axis=1,keepdims=True)
                lock=int(t*34);w=rng.normal(0,.010);lift=1.012+.018*abs(math.sin(t*34*np.pi))+rng.uniform(-.006,.010)
                p=c+D*R*lift*np.interp(u,[0,.12,.8,1],[.985,1,1.01,1.0])[:,None]
                p+=rng.normal(0,.0011,3);p[-1]=B+rng.normal(0,.008,3);S_.append(p);C.append(s.hairc*(1.0+.35*math.sin(lock*2.4))*rng.uniform(.85,1.25))
        strands('hair',np.array(S_),.00105,np.array(C),hm,s.head,taper=.8)
        # wispy fringe hairs at the temples
        s.braid=[]
        L=.245;wh=mat('petal','#ffffff',rough=.6);yc=mat('dc','#F6E3A0',rough=.7)
        for sx in(-1,1):
            e=empty('braid',s.head,root[sx]);S_=[];C=[];u=np.linspace(0,1,64)
            path=np.stack([sx*(.012*np.sin(u*2.0)+.004),-.070*sm(u*1.7)-.006*u,-L*u],-1)
            env=np.interp(u,[0,.08,.5,.88,1],[.55,1,.92,.62,.40]);w=.0165*env
            for k in range(3):
                ph=k*2*np.pi/3;th=u*2*np.pi*4.3+ph;cx=w*np.sin(th);cy=w*.62*np.sin(2*th);r=.0118*env
                for j in range(150):
                    a=rng.random()*6.28;q=math.sqrt(rng.random());o=r*q
                    tw=a+u*5
                    S_.append(path+np.stack([cx+o*np.cos(tw),cy+o*np.sin(tw),0*u],-1));C.append(s.hairc*rng.uniform(.8,1.5)*(.75+.35*q))
            for j in range(160):     # tassel
                a=rng.random()*6.28;q=math.sqrt(rng.random());v_=np.linspace(0,1,64);r=.0075+.010*np.sin(np.pi*np.clip(v_*.85,0,1))
                S_.append(path[-1]+np.stack([q*r*np.cos(a)*(1-.6*v_**3),q*r*np.sin(a)*(1-.6*v_**3),-.046*v_*rng.uniform(.85,1.1)],-1));C.append(s.hairc*rng.uniform(.9,1.5))
            strands('braid',np.array(S_),.00115,np.array(C),hm,e,taper=.8)
            an=np.linspace(0,2*np.pi,20);tube_obj('tie',path[-1]+np.stack([.0085*np.cos(an),.0085*np.sin(an),0*an],-1),.0040,mat('tie','#F4A6B8'),e,8,caps=False)
            dz=empty('daisy',s.head,np.array((sx*.141,-.030,.030)));dz.rotation_euler=(0,0,sx*1.18)
            for k in range(8):
                g=k*np.pi/4;o=uv_sphere('pt',1,wh,dz,(math.cos(g)*.0125,-.004,math.sin(g)*.0125),14,8,(.0088,.0032,.0055));o.rotation_euler=(0,-g,0)
            uv_sphere('dcn',1,yc,dz,(0,-.007,0),14,8,(.0066,.0042,.0066));s.braid.append(e)
        # pencil behind right ear
        p=empty('pencil',s.head,(-.150,-.012,.026));p.rotation_euler=(1.25,0,.10);wd=mat('pw','#d9a566',rough=.6)
        tube_obj('pb',np.linspace((0,0,-.05),(0,0,.05),4),.0044,wd,p,6);tube_obj('pt',np.linspace((0,0,.05),(0,0,.064),4),np.array([.0044,.003,.0016,.0004]),mat('ptip','#3a2a20'),p,6);tube_obj('er',np.linspace((0,0,-.062),(0,0,-.049),3),.0047,mat('er','#F08BA0'),p,8)
    def dress(s,swing,crouch):
        Mc=s.Mc;n,m=s.sk;th=np.arange(m)*2*np.pi/m;V=np.zeros((n,m,3));sw=np.array((swing,0,0)) if np.ndim(swing)==0 else np.array((swing[0],swing[1],0))
        k=[(np.array(p[1])*.55+np.array(p[2])*.45*0+np.array(p[1])*.45) for p in s.lp]
        for i in range(n):
            u=i/(n-1);rx=.084+.062*u**.8;ry=.070+.058*u**.8;z=.434-.225*u-.36
            pl=1+(.045*u**.7)*np.sin(9*th+.6*np.sin(2*th))
            p=np.stack([rx*pl*np.sin(th),-ry*pl*np.cos(th),np.full(m,z)],-1)
            Mb=np.array(Mc.to_3x3());P=np.array(Mc.translation)
            rot=np.eye(3)*(u)+Mb*(1-u);q=p@rot.T+P;q[:,2]+=0*u
            q+=sw*u*u*.05;q[:,2]+=np.abs(sw).sum()*0
            for kk in k:   # knees push the cloth out
                d=q[:,:2]-kk[:2];w=np.exp(-((q-kk)**2).sum(1)/.055**2);dr=kk[1]*-1
                q[:,1]-=w*max(dr-.045,0)*1.0
            V[i]=q
        # cloth collision: push every skirt vertex outside both legs, then relax the dent over its neighbours
        from scipy.ndimage import gaussian_filter
        if crouch>.02:
            o=np.stack([np.sin(th),-np.cos(th),0*th],-1);push=np.zeros((n,m));lr=np.interp(np.linspace(0,1,22),[0,.3,.5,.75,1],[.042,.036,.030,.029,.0205])+.015
            for p_ in s.lp:
                L=np.asarray(p_[3])[:16];d=L[None,None]-V[:,:,None];al=(d*o[None,:,None]).sum(-1);pe=((d*d).sum(-1)-al*al).clip(0);R=lr[None,None,:16]
                push=np.maximum(push,np.where((pe<R*R)&(al>-R),al+np.sqrt((R*R-pe).clip(0)),0).max(-1))
            push*=np.linspace(0,1,n)[:,None]**.3;gs=gaussian_filter(push,(1.6,2.6),mode=('nearest','wrap'));gs*=push.max()/max(gs.max(),1e-6) if push.max()>0 else 1
            V+=np.maximum(np.maximum(gs,push),0)[...,None]*o[None];V[...,2]=np.maximum(V[...,2],.012)
        set_co(s.skirt,V)
        for i in(0,1):
            sx=(-1,1)[i];a,e,w,P=s.ap[i];q=spline([a+(a-e)*.12+np.array((-sx*.012,0,.002)),a,a*.6+e*.4,a*.35+e*.65],16)
            r=np.interp(np.linspace(0,1,16),[0,.3,.7,1],[.029,.0350,.0395,.040]);T=tube_verts(q,r,20);T[-1]=q[-3];set_co(s.slv[i],T)
            h,k_,an,P=s.lp[i];q=np.linspace(an+(k_-an)*.24,an-np.array((0,0,.012)),8);set_co(s.sock[i],tube_verts(q,np.array([.0262,.0285,.0265,.0255,.025,.0245,.024,.024]),14))
        s.book.matrix_basis=Matrix.Translation(Vector(s.ap[1][2]))@s.lastR@Matrix.Translation((.0,.019,-.050))@Matrix.Rotation(math.pi/2,4,'Z');
        for o in s.book.children: o.hide_render=not s.book_on
        # braids hang under gravity: counter head rotation + swing
        hx=s.head.rotation_euler;nx=s.neck.rotation_euler
        for i,b in enumerate(s.braid):
            b.rotation_euler=(-(hx.x+nx.x)*.6+sw[1]*.25,-(hx.y+nx.y)*.6+sw[0]*.25,-(hx.z)*.25)
