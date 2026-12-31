"""Episodes 7-8: magic puzzle room, cozy rainy-day house, rainy garden, and their props."""
from act import *
import worlds,env
from worlds import plank,rbox,text3d,WOOD,name_
def glowmat(name,col,rough=.3,spec=.5,coat=.3,**k): m=mat(name,col,rough=rough,spec=spec,coat=coat,emit=.001,**k);return m
def setglow(m,v): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=float(v)
def setcol(m,c,emit=True):
    b=m.node_tree.nodes['Principled BSDF'].inputs;c=(*[float(x) for x in c],1);b['Base Color'].default_value=c
    if emit: b['Emission Color'].default_value=c
def disc_shape(R,m,parent=None):
    """smooth lathe-turned button, faces -Y"""
    n=56;d=.30*R;pr=[(0,-d)]+[(R-.42*d*1.3+.42*d*1.3*math.sin(a),-d+.62*d*(1-math.cos(a))) for a in np.linspace(0,math.pi/2,9)]+[(R,.3*d),(R*.96,.5*d)]
    pr=[(0,-d*1.12),(R*.4,-d*1.09),(R*.65,-d*1.04)]+pr[1:];V=[(r*math.cos(a),y,r*math.sin(a)) for r,y in pr for a in np.linspace(0,2*np.pi,n+1)[:-1]]
    return mesh_obj('disc',V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)],m,parent)
def tri_shape(R,m,parent=None):
    A=[np.array((math.cos(a),math.sin(a)))*R*.80 for a in(math.pi/2,math.pi/2+2.0944,math.pi/2+4.18879)]
    def f(p):
        q=np.stack([p[...,0],p[...,2]],-1);d=-1e9
        for i in range(3): e=A[(i+1)%3]-A[i];n=np.array((e[1],-e[0]))/np.linalg.norm(e);d=np.maximum(d,(q-A[i])@n)
        d=np.where(d>-.0,np.min([np.linalg.norm(q-A[i]-(A[(i+1)%3]-A[i])*np.clip(((q-A[i])@(A[(i+1)%3]-A[i]))/((A[(i+1)%3]-A[i])@(A[(i+1)%3]-A[i])),0,1)[...,None],axis=-1) for i in range(3)],0),d)-R*.20
        return np.maximum(d,np.abs(p[...,1])-.30*R*np.sqrt(np.clip(-d/(R*.40)+.10,0,1)))
    return sdf_obj('tri',f,(-R*1.15,-R*.4,-R*.85),(R*1.15,R*.4,R*1.15),R/20,m,parent)
BLUE,YEL_='#2486f5','#ffc814'
class Shape:
    """one puzzle piece with its own glow"""
    n_=0
    def __init__(s,kind,R=.094,parent=None):
        Shape.n_+=1;s.kind=kind;s.m=glowmat('shape%d'%Shape.n_,BLUE if kind=='circle' else YEL_);s.o=empty('shp',parent)
        dict(circle=lambda:disc_shape(R*.93,s.m,s.o),star=lambda:star_mesh('sts',R*1.10,s.m,s.o),triangle=lambda:tri_shape(R,s.m,s.o))[kind]()
    def put(s,p,sc=1,glow=0,rz=0,ry=0):
        s.o.location=p;s.o.scale=(max(sc,1e-3),)*3;s.o.rotation_euler=(0,ry,rz);setglow(s.m,glow)
        for c in s.o.children: c.hide_render=bool(sc<.02)
class Board:
    """circle - star - circle - star - ?  (the order is fixed here, once, for the whole film)"""
    ORDER=('circle','star','circle','star');Y=.85;Z=1.335;DX=.254
    def __init__(s):
        s.r=empty('board',None,(0,s.Y,s.Z));w,h=.690,.225
        fr=mat('bfr','#7a48cf',rough=.38,spec=.5,coat=.3,noise=(4,.05));gd=mat('bgd','#ffc64a',rough=.28,metal=.35,spec=.6);bk=mat('bbk','#2a2563',rough=.75,noise=(3,.10),sheen=.2)
        rb=lambda W,H,r,d:(lambda p:np.maximum(np.linalg.norm(np.maximum(np.abs(np.stack([p[...,0],p[...,2]],-1))-np.array((W-r,H-r)),0),axis=-1)-r,np.abs(p[...,1])-d))
        sdf_obj('bframe',lambda p:np.maximum(rb(w,h,.10,.045)(p),-np.maximum(rb(w-.040,h-.040,.075,1)(p),-(-p[...,1]-.0))),(-w-.02,-.06,-h-.02),(w+.02,.06,h+.02),.0095,fr,s.r)
        sdf_obj('bback',rb(w-.034,h-.034,.075,.010),(-w,-.03,-h),(w,.03,h),.010,bk,s.r)
        a=np.linspace(0,1,241)[:-1];per=[]
        W,H,r=w-.037,h-.037,.075
        segs=[((-W+r,-H),(W-r,-H)),('c',(W-r,-H+r),-math.pi/2),((W,-H+r),(W,H-r)),('c',(W-r,H-r),0),((W-r,H),(-W+r,H)),('c',(-W+r,H-r),math.pi/2),((-W,H-r),(-W,-H+r)),('c',(-W+r,-H+r),math.pi)]
        for g in segs:
            if g[0]=='c': per+=[(g[1][0]+r*math.cos(g[2]+x),g[1][1]+r*math.sin(g[2]+x)) for x in np.linspace(0,math.pi/2,9)[:-1]]
            else: per+=[tuple(np.array(g[0])*(1-x)+np.array(g[1])*x) for x in np.linspace(0,1,14)[:-1]]
        P=np.array([(x,-.046,z) for x,z in per+per[:1]]);tube_obj('gold',P,.010,gd,s.r,10,caps=False)
        # marquee bulbs in the frame, alternating two glow groups
        s.bm=[glowmat('bulb%d'%i,'#ffe9a8',coat=0) for i in(0,1)];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];W2,H2=(w-.018)/W,(h-.018)/H
        for i,q in enumerate(np.linspace(0,d[-1],45)[:-1]): x,z=np.interp(q,d,P[:,0]),np.interp(q,d,P[:,2]);uv_sphere('bu',.0098,s.bm[i%2],s.r,(x*W2,-.048,z*H2),12,8)
        # wells, arrows, dashed ring + question mark in the empty place
        wl=mat('well','#403a8c',rough=.6);s.x=[(i-2)*s.DX for i in range(5)];ar=mat('arw','#ffe6a0',rough=.4,emit=.5)
        for x in s.x: sdf_obj('well',lambda p:np.maximum(np.linalg.norm(np.maximum(np.abs(np.stack([p[...,0],p[...,2]],-1))-.080,0),axis=-1)-.034,np.abs(p[...,1])-.004),(-.13,-.02,-.13),(.13,.02,.13),.004,wl,s.r,loc=(x,-.010,0))
        s.qm=glowmat('qm','#fff3c4',coat=0);s.q=empty('q',s.r,(s.x[4],-.040,0));text3d('?',.215,s.qm,s.q,(0,0,-.012),ext=.012);s.ring=empty('ring',s.r,(s.x[4],-.022,0))
        for k in range(12): g=k*math.pi/6;tube_obj('ds',np.array([(.098*math.cos(g+u),0,.098*math.sin(g+u)) for u in np.linspace(-.13,.13,5)]),.0055,s.qm,s.ring,8)
        s.p=[Shape(k,parent=s.r) for k in s.ORDER]
        # star on top, easel legs
        cr=empty('crown',s.r,(0,-.01,h+.035));s.sm=glowmat('crownm','#ffd23a');star_mesh('cs',.085,s.sm,cr)
        for sx in(-1,1):
            tube_obj('leg',np.linspace((sx*.52,.05,-.12),(sx*.60,.10,-s.Z),6),.022,fr,s.r,12);uv_sphere('kn',.034,gd,s.r,(sx*.60,.10,-s.Z+.03),16,10)
        s.l=light('AREA',(0,s.Y-.45,s.Z+.02),1,(1,.86,.62),.9,tgt=(0,-.8,.5))
    def slot(s,i): return np.array((s.x[i],s.Y-.040,s.Z))
    def set(s,t,glow=(0,0,0,0),q=1,ring=1,lit=.5,pulse=0,scale=(1,1,1,1)):
        for i,(p,g) in enumerate(zip(s.p,glow)): p.put((s.x[i],-.040,0),scale[i]*(1+.10*g),.10+1.1*g,0,.04*math.sin(t*1.6+i))
        s.q.scale=(max(q*(1+.10*pulse*math.sin(t*5)),1e-3),)*3;s.ring.rotation_euler=(0,t*.35,0);s.ring.scale=(max(ring,1e-3),)*3
        for c in s.q.children: c.hide_render=bool(q<.02)
        for c in s.ring.children: c.hide_render=bool(ring<.02)
        setglow(s.qm,.55+.45*math.sin(t*5)*pulse+.2);setglow(s.sm,.25+.5*lit)
        for i,m in enumerate(s.bm): setglow(m,(.35+1.9*lit*(.5+.5*math.sin(t*5+i*math.pi))))
        s.l.data.energy=3+9*lit
class MagicRoom(worlds.Playroom):
    """the playroom at dusk-pink 'magic' time: lavender wall, fairy lights, paper stars"""
    def __init__(s):
        super().__init__()
        for o in list(bpy.context.scene.objects):
            n=o.name.split('.')[0]
            if n in('dt','hl','sn','cl','cur','rod','t','pl_wsky','pl_frm','pl_frp') or (n=='pl_trimw' and o.location.z>.7): bpy.data.objects.remove(o)
        for m in bpy.data.materials:
            if m.name=='wall': setwall(m,'#c9b6f0')
            if m.name=='wains': setwall(m,'#fbeaf4')
        yb=1.75;r=np.random.default_rng(4)
        # soft wall decor: big pale moon, clouds and little stars
        pal=mat('wd1','#dccdf8',rough=.9);[uv_sphere('cld',1,pal,None,(x+dx,yb-.003,z+dz),24,12,(q,.006,q*.72)) for x,z in((-.62,1.95),(.55,2.12),(-.15,2.35)) for dx,dz,q in((0,0,.10),(-.10,-.02,.075),(.10,-.025,.08))]
        ws=mat('wd2','#fff2b8',rough=.8,emit=.35)
        for i in range(26): x,z=r.uniform(-1.1,1.1),r.uniform(.78,2.6);o=star_mesh('ws',.026,ws);o.location=(x,yb-.006,z);o.scale=(r.uniform(.7,1.4),)*3;o.rotation_euler=(0,r.uniform(-.4,.4),0)
        # fairy lights in two swags, paper stars on threads
        s.fm=[glowmat('fl%d'%i,c,coat=0) for i,c in enumerate(('#ffd35a','#ff8fc0','#7fd8ff','#a6ec7a'))];wr=mat('wire','#6f5fa0',rough=.6);X=np.linspace(-1.25,1.25,90)
        for y,z0,am in((1.55,2.10,.20),(1.40,2.34,.16)):
            Z=z0-am*(1-(np.mod(X+1.25,1.25)/.625-1)**2);tube_obj('wr',np.stack([X,y+0*X,Z],-1),.0035,wr,None,6)
            for i,x in enumerate(np.linspace(-1.2,1.2,25)): uv_sphere('fb',1,s.fm[i%4],None,(x,y,float(np.interp(x,X,Z))-.022),14,10,(.013,.013,.020))
        s.hang=[]
        for i,(x,z,c) in enumerate(((-.62,1.78,'#ffcf4a'),(.66,1.84,'#ff9cc6'),(.30,2.02,'#8adcff'),(-.28,2.04,'#b7f08a'))):
            e=empty('hg',None,(x,1.15,z+.9));tube_obj('th',np.linspace((0,0,0),(0,0,-.86),3),.0018,wr,e,5);o=star_mesh('hs',.062,mat('hs%d'%i,c,rough=.5,emit=.25),e);o.location=(0,0,-.90);s.hang.append(e)
    def animate(s,t):
        super().animate(t)
        for i,m in enumerate(s.fm): setglow(m,1.0+.8*math.sin(t*2.4+i*1.57))
        for i,e in enumerate(s.hang): e.rotation_euler=(0,.035*math.sin(t*1.1+i),.5*math.sin(t*.7+i*2))
def setwall(m,col):
    c=(*lin(col),1)
    for n in m.node_tree.nodes:
        if n.type=='HUE_SAT': n.inputs['Color'].default_value=c
        if n.type=='BSDF_PRINCIPLED': n.inputs['Base Color'].default_value=c
# ------------------------------------------------------------------ rainy-day props
RB=['#ff5a5f','#ff9f1c','#ffd23f','#4cc96a','#3aa8f0','#9b6bf2','#ff7ab8','#35d0c4']
class Umbrella:
    """origin = grip; +z = towards the tip.  open(o): 0 furled .. 1 open"""
    L=.60;NR=8;NU=14;NS=10;R=.345
    def __init__(s):
        s.o=empty('umb');wd=mat('uh','#c98645',rough=.4,coat=.3);mt=mat('us','#eef2f6',rough=.25,metal=.5);C=[];n=s.NR*s.NS
        for u in range(s.NU):
            for j in range(n): c=np.array(lin(RB[j//s.NS]));C.append(c*(.93 if u<s.NU-2 else .80))
        F=[(u*n+j,u*n+(j+1)%n,(u+1)*n+(j+1)%n,(u+1)*n+j) for u in range(s.NU-1) for j in range(n)]
        s.c=mesh_obj('canopy',np.zeros((s.NU*n,3)),F,mat('canm',rough=.55,attr=True,sheen=.25,spec=.4,sss=.05,bump=('weave',160,.25)),s.o,np.array(C));s.c.modifiers.new('s','SOLIDIFY').thickness=.004
        tube_obj('sh',np.linspace((0,0,-.03),(0,0,s.L+.035),6),.0072,mt,s.o,10);uv_sphere('tp',1,wd,s.o,(0,0,s.L+.045),12,8,(.012,.012,.022))
        J=[(0,0,.055),(0,0,-.055)]+[(.034-.034*math.cos(a),0,-.055-.036*math.sin(a)) for a in np.linspace(.3,math.pi+.2,10)];tube_obj('hk',spline(J,26),.0145,wd,s.o,12)
        s.rib=[tube_obj('rb',np.linspace((0,0,0),(0,0,.1),8),.0030,mt,s.o,6) for _ in range(8)];s.open(1)
    def prof(s,u,o,k=0):
        """radius,z along a rib; k = 0 on rib .. 1 mid panel"""
        A=1.18;ro=s.R*np.sin(u*A)/math.sin(A)*(1-.045*k*u);zo=s.L-(.150)*(1-np.cos(u*A))/(1-math.cos(A))+.020*k*u**3
        rc=.012+.043*np.sin(np.pi*np.clip(u*.93,0,1))**.8*(1-.42*k);zc=s.L-u*(.42-.03*k);w=o*o*(3-2*o);r=rc*(1-w)+ro*w+.05*math.sin(math.pi*o)*u;return r,zc*(1-w)+zo*w
    def open(s,o):
        n=s.NR*s.NS;V=np.zeros((s.NU,n,3));j=np.arange(n);a=2*np.pi*j/n;k=np.sin(np.pi*(j%s.NS)/s.NS)
        for i,u in enumerate(np.linspace(0,1,s.NU)): r,z=s.prof(np.full(n,u),o,k);V[i]=np.stack([r*np.cos(a),r*np.sin(a),z],-1)
        set_co(s.c,V.reshape(-1,3));u=np.linspace(0,1,8)
        for i,b in enumerate(s.rib): r,z=s.prof(u,o,0);r=np.maximum(r-.006,.004);q=2*np.pi*i/8;set_co(b,tube_verts(np.stack([r*math.cos(q),r*math.sin(q),z-.004],-1),np.full(8,.0030),6))
    def put(s,p,axis=(0,0,1),tw=0,sc=1):
        s.o.location=p;s.o.rotation_mode='QUATERNION';s.o.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(axis).normalized())@Matrix.Rotation(tw,3,'Z').to_quaternion();s.o.scale=(sc,)*3;s.ax=np.array(Vector(axis).normalized());s.p=np.array(p,float)
def boot_mesh(parent,main='#ffd021',sole='#2f86e0',dot='#ff5a78',sx=1):
    """chunky rain boot; origin on the ground under the ankle, toe towards -Y"""
    mm=mat('boot',main,rough=.20,spec=.6,coat=.6);ms=mat('bsole',sole,rough=.45);md=mat('bdot',dot,rough=.25,coat=.5)
    def f(p):
        k=U(.030,ell(p,(0,-.034,.034),(.041,.060,.036)),cap(p,(0,.014,.030),(0,.014,.128),.037,.040));k=np.maximum(k,p[...,2]-.140);k=np.maximum(k,.010-p[...,2]);return S(.004,k,cap(p,(0,.014,.10),(0,.014,.20),.033,.034))
    e=empty('boot',parent);sdf_obj('bo',f,(-.06,-.11,-.01),(.06,.07,.16),.0048,mm,e)
    sdf_obj('bs',lambda p:np.maximum(U(.02,ell(p,(0,-.034,.008),(.045,.065,.04)),ell(p,(0,.016,.008),(.041,.043,.04))),np.abs(p[...,2]-.008)-.0095),(-.06,-.11,-.01),(.06,.07,.03),.0045,ms,e)
    a=np.linspace(0,2*np.pi,30);tube_obj('bt',np.stack([.0385*np.cos(a),.014+.0385*np.sin(a),.137+0*a],-1),.0075,ms,e,10,caps=False)
    for (ax,z) in((-1.57,.095),(-.4,.075),(-2.74,.075),(.5,.105),(2.6,.105)):
        o=uv_sphere('dt',1,md,e,(.0385*math.cos(ax),.014+.0385*math.sin(ax),z),14,8,(.0105,.0035,.0105));o.rotation_euler=(0,0,ax+math.pi/2)
    return e
class Boots:
    def __init__(s): s.o=empty('boots');[boot_mesh(s.o).__setattr__('location',(x,0,0)) for x in(-.050,.050)]
    def put(s,p,r=(0,0,0),sc=1): s.o.location=p;s.o.rotation_euler=r;s.o.scale=(sc,)*3
class Shades:
    """big red sunglasses sized for Pogo; origin = bridge, lenses face -Y"""
    def __init__(s,d=.066):
        s.o=empty('shades');fr=mat('sgf','#ff3f6c',rough=.22,coat=.6,spec=.6);ln=mat('sgl','#1d2440',rough=.05,spec=.9,coat=1)
        for x in(-1,1):
            a=np.linspace(0,2*np.pi,40);R=.052;sq=lambda q:np.sign(q)*np.abs(q)**.82;X=x*d+R*1.12*sq(np.cos(a));Z=R*.98*sq(np.sin(a))+.010*(np.cos(a)*x)*(np.sin(a)>0);tube_obj('fr',np.stack([X,0*a+.25*np.abs(X)**2*4,Z],-1),.0105,fr,s.o,10,caps=False)
            uv_sphere('ln',1,ln,s.o,(x*d,.010,0),30,16,(R*1.14,.010,R*.98));gl=uv_sphere('gl',1,mat('sgg','#9fd0ff',rough=.3,emit=.5),s.o,(x*d-.018,-.0005,.020),12,8,(.012,.0015,.0055));gl.rotation_euler=(0,-.7,0)
            tube_obj('arm',spline([(x*(d+.058),.010,.012),(x*(d+.066),.05,.012),(x*(d+.060),.150,.004)],12),.0062,fr,s.o,8)
        tube_obj('br',spline([(-.022,.002,.012),(0,-.004,.022),(.022,.002,.012)],8),.0085,fr,s.o,8)
class Rain:
    """falling streaks inside a box (looping, deterministic)"""
    def __init__(s,n,lo,hi,seed=1,L=.10,r=.0026,v=3.4,col='#dff1ff'):
        q=np.random.default_rng(seed);m=mat('rainm%d'%seed,col,rough=.2,emit=.75);a=tube_obj('rs',np.array([(0,0,0),(-.010*L/.1,0,L*.5),(-.02*L/.1,0,L)]),np.array([r,r*.8,r*.2]),m,None,5);a.hide_render=True;a.visible_shadow=False;s.a=a
        s.o=[dup(a,(0,0,-9)) for _ in range(n)];s.lo,s.hi=np.array(lo,float),np.array(hi,float);s.q=q.random((n,4));s.v=v
        for o in s.o:o.visible_shadow=False
    def at(s,t,amt=1,avoid=None):
        H=s.hi[2]-s.lo[2]
        for o,q in zip(s.o,s.q):
            z=s.hi[2]-((q[2]*H+s.v*(.85+.3*q[3])*t)%H);p=np.array((s.lo[0]+q[0]*(s.hi[0]-s.lo[0])-.12*(s.hi[2]-z)*-1*0,s.lo[1]+q[1]*(s.hi[1]-s.lo[1]),z));h=q[3]>amt or (avoid is not None and avoid(p));o.hide_render=bool(h);o.location=p
class Drops:
    """pool of water droplets for bounces and splashes"""
    def __init__(s,n=150): m=mat('dropm','#bfe6ff',rough=.05,spec=.9,emit=.42);s.o=[uv_sphere('dp',1,m,None,(0,0,-9),10,7) for _ in range(n)];s.i=0
    def begin(s):
        s.i=0
        for o in s.o:o.hide_render=True
    def put(s,p,r,st=1):
        if s.i<len(s.o) and r>.0006: o=s.o[s.i];s.i+=1;o.hide_render=False;o.location=p;o.scale=(r,r,r*st)
    def bounce(s,t,t0,t1,surf,n=26,seed=3,size=.0085,fall=.75):
        """raindrops hitting a surface: surf(a,b)->(point,normal); each one falls, splats and hops off"""
        q=np.random.default_rng(seed).random((n,6))
        for k in q:
            T=.95;u=(t-t0-k[0]*T)
            if u<0 or t>t1+.4: continue
            c=int(u/T);w=(u%T)/T;p,nm=surf((k[1]+c*.37)%1,(k[2]+c*.61)%1)
            if t0+k[0]*T+c*T>t1: continue
            if w<.35: s.put(p+np.array((0,0,(.35-w)/.35*fall)),size*.8,2.4)
            else:
                v=(w-.35)/.65
                for sg in(-1,1): d=np.array((nm[0]*.17+sg*.05*(k[3]-.2),nm[1]*.17+sg*.05*(k[4]-.5),0));s.put(p+d*v*1.6+np.array((0,0,.012+.34*v*(.55+.4*k[5])-.62*v*v)),size*(1-v)**.5)
    def splash(s,t,t0,c,n=34,R=.36,H=.40,seed=5,L=.62):
        q=np.random.default_rng(seed).random((n,5));u=(t-t0)/L
        if 0<u<1.3:
            for k in q:
                v=u/(.75+.45*k[4]);a=k[0]*6.283
                if v<1: s.put(np.asarray(c)+np.array((math.cos(a)*(.07+R*v*(.45+.6*k[1])),math.sin(a)*(.05+R*.6*v*(.45+.6*k[1])),4*H*(.35+.65*k[2])*v*(1-v))),.018*(.5+.8*k[3])*(1-.6*v),1.25)
class Cozy:
    """warm living room; weather(w): 0 sunny .. 1 rainy"""
    WX,WZ0,WZ1,WW=-.12,.70,1.84,.60
    def __init__(s):
        sc=bpy.context.scene;W=sc.world;W.use_nodes=True;s.bg=W.node_tree.nodes['Background'].inputs;s.bg[0].default_value=(*lin('#ffeedd'),1);sc.world.light_settings.distance=.9
        s.sun=light('SUN',(0,0,5),3.6,(1,.90,.74),.10);s.sun.rotation_euler=Vector((.62,.62,-.80)).to_track_quat('-Z','Y').to_euler();s.a1=light('AREA',(-1.4,-2.4,2.5),42,(1,.93,.84),1.6,tgt=(0,.2,.5));light('AREA',(1.6,.9,1.9),14,(1,.86,.66),.9,tgt=(0,0,.6))
        fl=mat('floor','#b97c48',rough=.42,spec=.4,bump=('wood',3,.25),noise=(3,.08));f2=mat('floor2','#ad7140',rough=.42,spec=.4,bump=('wood',3,.25),noise=(4,.08))
        for i in range(-9,10): plank(.236,.03,7.0,(fl,f2)[i%2],None,(i*.24,.4,-.016),bev=.004)
        mesh_obj('under',[(-4,-4,-.012),(4,-4,-.012),(4,1.9,-.012),(-4,1.9,-.012)],[(0,1,2,3)],mat('undm','#6e4526',rough=.9),None,smooth=False)
        s.a3=light('AREA',(1.1,-2.3,1.25),1,(1,.84,.66),1.0,tgt=(.35,.1,.7));yb=1.75;s.yb=yb;x,a,b,h=s.WX,s.WZ0,s.WZ1,s.WW;wl=mat('wall','#f7dcae',rough=.9,noise=(1.5,.02));wh=mat('trimw','#fffaf0',rough=.55);wc=mat('wains','#e9f1e4',rough=.75)
        for x0,x1,z0,z1 in((-3,x-h,0,3.4),(x+h,3,0,3.4),(x-h,x+h,0,a),(x-h,x+h,b,3.4)): mesh_obj('wl',[(x0,yb,z0),(x1,yb,z0),(x1,yb,z1),(x0,yb,z1)],[(0,1,2,3)],wl,None,smooth=False)
        lf=mat('wpl','#efc98e',rough=.9)           # little leaf print
        for i,X in enumerate(np.arange(-1.7,1.75,.24)):
            for z in np.arange(.80+.12*(i%2),2.8,.24):
                if x-h-.12<X<x+h+.12 and a-.1<z<b+.1: continue
                for q in(-1,1): o=uv_sphere('lp',1,lf,None,(X+q*.016,yb-.003,z),10,6,(.022,.003,.009));o.rotation_euler=(0,-q*.8,0)
        plank(6,.16,.04,wh,None,(0,yb-.02,.08));plank(6,.50,.03,wc,None,(0,yb-.012,.33));plank(6,.045,.05,wh,None,(0,yb-.03,.60));gv=mat('gv','#d3dfcb',rough=.7);[plank(.016,.40,.012,gv,None,(X,yb-.030,.35),bev=.002) for X in np.arange(-1.9,1.95,.19)]
        for q in(-1,1): plank(.07,b-a+.14,.12,wh,None,(x+q*(h+.02),yb-.03,(a+b)/2))
        for z in(a-.02,b+.02): plank(2*h+.11,.07,.12,wh,None,(x,yb-.03,z))
        plank(.034,b-a,.05,wh,None,(x,yb+.01,(a+b)/2));plank(2*h,.034,.05,wh,None,(x,yb+.01,a+.62*(b-a)));plank(2*h+.30,.04,.22,wh,None,(x,yb-.09,a-.065))
        # curtains
        cu=mat('curt','#4f9fb8',rough=.9,sheen=.3,bump=('weave',90,.3));tube_obj('rod',np.linspace((x-h-.24,yb-.13,b+.15),(x+h+.24,yb-.13,b+.15),4),.014,mat('rod','#b98a4a',rough=.35,metal=.4),None,10)
        for q in(-1,1): uv_sphere('rk',.028,mat('rk','#b98a4a',rough=.35,metal=.4),None,(x+q*(h+.25),yb-.13,b+.15),16,10)
        for sx in(-1,1):
            N_,M_=44,18;V=[]
            for j in range(M_):
                q=j/(M_-1);w_=.27*(1-.45*math.exp(-((q-.62)/.16)**2))
                for i in range(N_): u=i/(N_-1);V.append((x+sx*(h+.20-w_*u),yb-.125-.020*math.sin(u*30),b+.14-(b-a+.30)*q))
            mesh_obj('cur',V,[(j*N_+i,j*N_+i+1,(j+1)*N_+i+1,(j+1)*N_+i) for j in range(M_-1) for i in range(N_-1)],cu,None);z=b+.14-(b-a+.30)*.62;tube_obj('tie',np.array([(x+sx*(h+.20-.150*u),yb-.150-.010*math.sin(u*3.1),z) for u in np.linspace(0,1,8)]),.016,mat('tieb','#ffcf6b',rough=.7),None,8)
        # sill: flower pot + books
        pt=mat('pot','#e8694a',rough=.6);X0=x+h-.17;tube_obj('pot',np.array([(X0,yb-.10,a-.045),(X0,yb-.10,a-.03),(X0,yb-.10,a+.055),(X0,yb-.10,a+.062)]),np.array([.040,.045,.062,.058]),pt,None,24);lb=leafball('pl',120,.10,.045,leaf_material('plm'),3,('#3f8f33','#8fca4a'));lb.location=(X0,yb-.10,a+.13)
        for i,(dx,dz) in enumerate(((-.05,.20),(.045,.215),(0,.25))): f=flower('daisy',[mat('fs','#4f9a3a'),mat('fp','#ff8fb4',rough=.6),mat('fc','#ffd23a')],.12,i);f.location=(X0+dx,yb-.12,a+dz-.10);f.scale=(.8,)*3
        # lamp + side stool + framed picture + round rug
        lx,ly=.80,1.42;wd=mat('st1','#a86b3a',**WOOD);tube_obj('lp',np.array([(lx,ly,0),(lx,ly,.02),(lx,ly,.03),(lx,ly,1.12)]),np.array([.10,.10,.014,.012]),mat('lpm','#b98a4a',rough=.35,metal=.4),None,20);s.lm=glowmat('shade','#ffd88a',rough=.8,coat=0,spec=.1);tube_obj('lsh',np.array([(lx,ly,1.08),(lx,ly,1.085),(lx,ly,1.31),(lx,ly,1.315)]),np.array([.15,.155,.10,.095]),s.lm,None,32);s.lamp=light('POINT',(lx,ly-.25,1.16),3,(1,.72,.38),.15)
        plank(.30,.38,.03,mat('pfr','#b98a4a',rough=.4,metal=.3),None,(.78,yb-.02,1.78),bev=.01);plank(.24,.32,.03,mat('ppp','#fffdf4'),None,(.78,yb-.027,1.78),bev=.002);uv_sphere('hh',1,mat('hrt','#ff6f86',rough=.7),None,(.755,yb-.046,1.80),16,10,(.045,.004,.045));uv_sphere('hh',1,mat('hrt2','#ff6f86',rough=.7),None,(.805,yb-.046,1.80),16,10,(.045,.004,.045));o=mesh_obj('hv',[(.713,yb-.049,1.785),(.847,yb-.049,1.785),(.78,yb-.049,1.69)],[(0,2,1)],mat('hrt3','#ff6f86',rough=.7),None,smooth=False)
        n=90;A=np.linspace(0,2*np.pi,n+1)[:-1];rc=[np.array(lin(c)) for c in('#fff0d6','#f2a65a','#fff0d6','#5fb0c4','#fff0d6','#e87f6a')];R=.98;col=lambda q:rc[min(int(q/R*6),5)];r=np.random.default_rng(2)
        V=[(0,.05,.012)]+[(R*q*math.cos(a_),.05+R*q*math.sin(a_)*.95,.012) for q in np.linspace(.05,1,20) for a_ in A];C=[rc[0]]+[col(q*R*.999)*.8 for q in np.linspace(.05,1,20) for a_ in A]
        mesh_obj('rug',V,[(0,j+1,(j+1)%n+1) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(19) for j in range(n)],mat('rugb',rough=.95,attr=True),None,np.array(C))
        m=46000;q=np.sqrt(r.random(m));a_=r.uniform(0,6.28,m);p=np.stack([R*q*np.cos(a_),.05+R*q*np.sin(a_)*.95,np.full(m,.006)],-1);d=r.normal(0,.008,(m,3));d[:,2]=.024*r.uniform(.65,1.05,m);u=np.linspace(0,1,4)[None,:,None];strands('pile',p[:,None]+d[:,None]*u,.0038,np.array([col(x_*R*.999) for x_ in q])*r.uniform(.86,1.12,(m,1)),hair_mat('pile',rough=.9,spec=.1),None,taper=.7)
        # stool where the bag waits
        s.stool=(.50,.80);tube_obj('stt',np.array([(.50,.80,.255),(.50,.80,.26),(.50,.80,.295),(.50,.80,.30)]),np.array([.125,.135,.135,.125]),wd,None,28);[tube_obj('stl',np.linspace((.50+math.cos(g)*.085,.80+math.sin(g)*.085,.26),(.50+math.cos(g)*.115,.80+math.sin(g)*.115,0),4),.016,wd,None,10) for g in(.6,2.7,4.8)]
        # outdoors behind the glass
        s.sky=mat('osky','#8fd2f7',rough=1,emit=1);mesh_obj('os',[(-6,9,-3),(6,9,-3),(6,9,6),(-6,9,6)],[(0,1,2,3)],s.sky,None,smooth=False);s.hill=[mat('oh%d'%i,c,rough=1,emit=.5) for i,c in enumerate(('#8fce5e','#6fb84a'))]
        for i,(X,z,q) in enumerate(((-1.1,.10,1.7),(1.2,.02,1.5))): uv_sphere('ohl',1,s.hill[i],None,(X,7.5-i*.5,z-.45),40,20,(q,.3,1.05))
        lm=leaf_material('olm');LB=leafball('ol',620,.55,.07,lm,5,('#3e9434','#a3d957'));LB.location=(-.95,5.4,1.35);tube_obj('otr',np.linspace((-.95,5.4,-.5),(-.95,5.4,1.2),5),.09,mat('otk','#8a6444',rough=.9),None,12);uv_sphere('oc',.42,mat('oco','#2f6f28',rough=1),None,(-.95,5.4,1.35),16,10)
        s.sunm=mat('osun','#fff2a0',emit=2.4);s.so=uv_sphere('osn',.30,s.sunm,None,(.62,8.4,2.05),28,16,);s.cm=mat('ocl','#ffffff',rough=1,emit=.9);s.cl=[]
        for i,(X,z,q) in enumerate(((-.7,2.15,1.),(.55,2.25,1.15),(-.05,1.95,.8),(1.2,1.95,.9),(-1.3,1.85,.9))):
            e=empty('ocloud',None,(X,7.2+.12*i,z));[uv_sphere('cp',1,s.cm,e,(a_*q,0,b_*q),20,12,(c*q,.10,c*.78*q)) for a_,b_,c in((0,0,.30),(-.28,-.05,.21),(.29,-.06,.23),(.12,.12,.22),(-.14,.10,.2))];s.cl.append((e,X,z))
        s.rain=Rain(120,(x-1.1,2.1,.3),(x+1.1,4.2,2.5),3,.15,.0045,4.0)
        # beads that run down the pane
        gm=mat('bead','#cfeaff',rough=.05,spec=.9,emit=.35);q=np.random.default_rng(8);s.bd=[(uv_sphere('bd',1,gm,None,(0,0,-9),12,8),q.random(5)) for _ in range(54)]
    def weather(s,t,w,rain=None):
        rain=w if rain is None else rain;mixc=lambda a,b:np.array(lin(a))*(1-w)+np.array(lin(b))*w
        setcol(s.sky,mixc('#8fd2f7','#8397ab'));setcol(s.hill[0],mixc('#8fce5e','#6f9a62'));setcol(s.hill[1],mixc('#6fb84a','#56814f'));setcol(s.cm,mixc('#ffffff','#7f8c9c'));setglow(s.sky,1-.22*w);setglow(s.cm,.9-.35*w);setglow(s.sunm,2.4-1.6*w);s.so.location.z=2.05+.22*w;s.so.scale=(1-.25*w,)*3;setcol(s.sunm,mixc('#fff2a0','#8397ab'));s.so.hide_render=bool(w>.80)
        for i,(e,X,z) in enumerate(s.cl): e.location.x=X+(1-w)*(2.3 if X>=0 else -2.3)*(.75 if i else .55)+.05*math.sin(t*.5+i);e.location.z=z
        s.sun.data.energy=3.6-2.2*w;s.a1.data.energy=42+10*w;s.a3.data.energy=.5+15*w;s.sun.data.color=(1,.90+.03*w,.74+.16*w);s.bg[1].default_value=.74-.10*w;s.lamp.data.energy=2+7*w;setglow(s.lm,.35+1.0*w)
        s.rain.at(t,rain)
        for o,k in s.bd:
            on=rain>k[3];x=s.WX+(k[0]-.5)*2*(s.WW-.03);H=s.WZ1-s.WZ0-.04;run=k[4]>.55;z=s.WZ1-.02-((k[1]*H+(t*(.10+.22*k[2]) if run else 0)+.012*math.sin(t*3+k[0]*9)*run)%H);o.hide_render=bool(not on);r=.0065+.007*k[2];o.location=(x+.004*math.sin(z*40+k[0]*20)*run,s.yb-.004,z);o.scale=(r,r*.45,r*(1.7 if run else 1.1))
class RainyGarden(Garden):
    PX,PY=(.0,-.46)
    def __init__(s):
        super().__init__(tree=None,fence=True,sun=(.45,.80,-.90),skip=lambda x,y:abs(x)<.3 and y<2.3)
        s.sun.data.energy=3.4;light('AREA',(-.7,-3.2,1.9),46,(1,.96,.90),1.8,tgt=(0,.1,.6));light('AREA',(1.15,-2.2,1.05),22,(1,.82,.64),.9,tgt=(.42,.1,.75));[setattr(o,'location',(0,-80,0)) for o in list(bpy.context.scene.objects) if o.location.y>9.2 and abs(o.location.x)<3.6 and o.name.split('.')[0] in('ld','c')];[setattr(o,'location',(0,-80,0)) for o in list(bpy.context.scene.objects) if o.name.split('.')[0]=='t' and o.type=='MESH' and len(o.data.vertices) and o.data.vertices[0].co.y>9.2 and abs(o.data.vertices[0].co.x)<3.6];s.sun.data.color=(1,.95,.88);s.sun.data.angle=.5
        for n in bpy.context.scene.world.node_tree.nodes:
            if n.type=='VALTORGB':
                for e,c in zip(n.color_ramp.elements,('#e6eef2','#c3d9e6','#8fb4cf')): e.color=(*lin(c),1)
        r=np.random.default_rng(6);sd=mat('path','#c9a878',rough=.5,spec=.5,noise=(7,.12),bump=('noise',60,.5));N=40;V=[];ys=np.linspace(-2.4,2.42,N)
        for y in ys:
            for k in(-1,-.5,0,.5,1): V.append((k*(.40+.025*math.sin(y*5+k)),y,.004+.004*(1-k*k)))
        mesh_obj('pth',V,[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(N-1) for j in range(4)],sd,None)
        stn=[sdf_obj('cob',lambda p,k=k:ell(p+.010*np.sin(p[...,[1,2,0]]*(17+k*3)),(0,0,0),(.095,.075,.022)),(-.13,-.11,-.05),(.13,.11,.05),.010,mat('cobm%d'%k,c,rough=.32,spec=.6,noise=(9,.12))) for k,c in enumerate(('#b9b0a4','#a9a39c','#c9bda9'))]
        for o in stn:o.hide_render=True
        s.q=lambda x,y:math.sqrt(((x-s.PX)/.31)**2+((y-s.PY)/.225)**2)
        for y in np.arange(-1.6,2.3,.17):
            for x in(-.24,-.03,.19):
                X,Y=x+r.uniform(-.03,.03)+.08*(int(y*10)%2),y+r.uniform(-.02,.02)
                if s.q(X,Y)>1.25: dup(stn[r.integers(3)],(X,Y,.004),r.uniform(0,6),r.uniform(.8,1.1))
        # puddle: rippling water sheet + expanding rings
        wa=mat('pud','#4fb2e6',rough=.05,spec=.9);Nn,Ll=nl(wa);co=Nn.new('ShaderNodeTexCoord');s.wm=Nn.new('ShaderNodeMapping');Ll.new(co.outputs['Object'],s.wm.inputs[0]);nz=Nn.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=11;Ll.new(s.wm.outputs[0],nz.inputs['Vector']);bp=Nn.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.02;Ll.new(nz.outputs['Fac'],bp.inputs['Height']);Ll.new(bp.outputs[0],Nn['Principled BSDF'].inputs['Normal'])
        A=np.linspace(0,2*np.pi,70)[:-1];rr=1+.06*np.sin(3*A+1)+.04*np.sin(5*A);ov=lambda k,z:[(s.PX+.31*k*q*math.cos(a),s.PY+.225*k*q*math.sin(a),z) for a,q in zip(A,rr)]
        mesh_obj('rim',ov(1.10,.0135),[tuple(range(69))],mat('rimm','#9a7a52',rough=.35,spec=.6),None,smooth=False);mesh_obj('pw',ov(1,.0165),[tuple(range(69))],wa,None,smooth=False)
        rm=mat('ringm','#bfe6ff',rough=.1,spec=.8,emit=.12);an=np.linspace(0,2*np.pi,36);s.rg=[]
        for i in range(12): s.rg.append((tube_obj('rg',np.stack([np.cos(an),np.sin(an),0*an],-1),.035,rm,None,6,caps=False,up=(0,0,1)),r.random(4)))
        s.big=[tube_obj('rgb',np.stack([np.cos(an),np.sin(an),0*an],-1),.030,rm,None,6,caps=False,up=(0,0,1)) for _ in range(3)]
        # a soft rainbow: cheerful even in the rain
        cs=[np.array(lin(c)) for c in('#ff6b6b','#ffab4a','#ffe45e','#7ddf7a','#63bdf5','#a98bf0')];a=np.linspace(.02,np.pi-.02,121);q=np.linspace(0,1,49);V=[];C=[];F=[]
        for i_,u in enumerate(q):
            c=np.array([np.interp(u*5,range(6),[k[j_] for k in cs]) for j_ in range(3)]);R=5.2-1.15*u;V+=[(.9+R*math.cos(x),15.5,.1+R*math.sin(x)) for x in a];C+=[c]*121
        F=[(i_*121+k,i_*121+k+1,(i_+1)*121+k+1,(i_+1)*121+k) for i_ in range(48) for k in range(120)];bm_=mat('bowm',rough=1,attr=True,emit=.62);N_,L_=nl(bm_);sh=N_.new('ShaderNodeBsdfTransparent');mx_=N_.new('ShaderNodeMixShader');mx_.inputs[0].default_value=.72;L_.new(sh.outputs[0],mx_.inputs[1]);L_.new(N_['Principled BSDF'].outputs[0],mx_.inputs[2]);L_.new(mx_.outputs[0],N_['Material Output'].inputs['Surface']);o=mesh_obj('bow',np.array(V),F,bm_,None,np.array(C));o.visible_shadow=False
        s.rain=Rain(230,(-1.15,-1.2,0),(1.15,2.6,2.6),4,.085,.0022,3.6)
        for x,y,k,q in((-.72,.30,'daisy',1.2),(.66,.66,'cosmos',1.4),(.76,.35,'lav',1.2),(-.58,.95,'lav',1.3),(.60,1.0,'daisy',1.4)): s.put(x,y,k,q)
    def animate(s,t,jump=()):
        super().animate(t);s.wm.inputs['Location'].default_value=(.10*t,.14*t,.5*t)
        for o,k in s.rg:
            u=(t*.95+k[0])%1;c=int(t*.95+k[0]);x,y=(k[1]+c*.37)%1-.5,(k[2]+c*.61)%1-.5;R=.004+.055*u;o.location=(s.PX+x*.42,s.PY+y*.30,.0175);o.scale=(R,R*.75,.05*(1-u)+.002);o.hide_render=bool(u>.96)
        for i,o in enumerate(s.big):
            h=1
            for t0 in jump:
                u=(t-t0-.12*i)/.9
                if 0<u<1: R=.08+.21*u;o.location=(s.PX,s.PY,.018);o.scale=(R,R*.66,.14*(1-u)+.004);h=0
            o.hide_render=bool(h)

class Bag:
    """Mira's little day bag; origin = top of the handle"""
    def __init__(s):
        s.o=empty('mbag');b=mat('mb1','#ff8fb4',rough=.8,sheen=.3,bump=('weave',170,.35));f=mat('mb2','#fff1d8',rough=.8);h=mat('mb3','#ff4f7d',rough=.6)
        sdf_obj('b',lambda p:box(p,(0,0,0),(.066,.034,.056),.022),(-.1,-.06,-.08),(.1,.06,.08),.005,b,s.o,loc=(0,0,-.115));sdf_obj('fl',lambda p:np.maximum(box(p,(0,0,.006),(.070,.038,.054),.022),-(p[...,2]-.004-.25*np.abs(p[...,0])**1.0*.3)),(-.1,-.06,-.08),(.1,.06,.08),.005,f,s.o,loc=(0,0,-.115))
        for x in(-.009,.009): uv_sphere('h',1,h,s.o,(x,-.040,-.108),12,8,(.0125,.006,.0125))
        uv_sphere('h',1,h,s.o,(0,-.040,-.117),12,8,(.012,.006,.012));tube_obj('hd',spline([(-.042,0,-.062),(-.034,0,-.018),(0,0,0),(.034,0,-.018),(.042,0,-.062)],20),.0075,h,s.o,10)
class Table:
    TOP=.27
    def __init__(s,x=0,y=-.30,w=.58,d=.19):
        s.r=empty('tab',None,(x,y,0));wd=mat('tbw','#f7efe2',rough=.45,coat=.2);lg=mat('tbl','#d99a5b',**WOOD)
        sdf_obj('tp',lambda p:np.maximum(np.linalg.norm(np.maximum(np.abs(p[...,:2])-np.array((w-.10,d-.10)),0),axis=-1)-.10,np.abs(p[...,2])-.014)-.004,(-w-.02,-d-.02,-.03),(w+.02,d+.02,.03),.008,wd,s.r,loc=(0,0,s.TOP-.018))
        [tube_obj('tl',np.linspace((sx*(w-.10),sy*(d-.06),s.TOP-.03),(sx*(w-.07),sy*(d-.05),.015),4),.018,lg,s.r,12) for sx in(-1,1) for sy in(-1,1)]
