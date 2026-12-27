"""Acting layer: look-at, blinks, breathing, lip-sync, gestures, props, meta for post."""
from env import *
import kids,animals,json,os
from bpy_extras.object_utils import world_to_camera_view
OUT=os.environ.get('TD_OUT','out')
BL=dict(Theo=3.3,Mira=2.9,Pogo=2.6,Cow=2.7)
OFF=dict(Cow=.35)
def blinkf(name,t,extra=()):
    T=BL[name];o=OFF.get(name,sum(map(ord,name))%17/17*T);b=0
    for k in range(-1,12):
        c=o+k*T+.5*math.sin(k*5.1+o)
        b=max(b,1-abs(t-c)/.085)
    for c in extra: b=max(b,1-abs(t-c)/.085)
    return float(np.clip(b*1.5,0,1))
class Dir:
    """one per episode"""
    def __init__(s,ep,cam):
        s.ep=ep;s.cam=cam;p=f'{OUT}/lips{ep}.json';s.L=json.load(open(p)) if os.path.exists(p) else {};s.meta={}
    def lips(s,w,t):
        a=s.L.get(w);i=int(round(t*30));return a[min(max(i,0),len(a)-1)] if a else (0,0,0)
    @staticmethod
    def rel(loc,yaw,eye,tgt):
        d=np.asarray(tgt,float)-np.array((loc[0],loc[1],eye));y=math.atan2(d[0],-d[1])-yaw;y=(y+math.pi)%(2*math.pi)-math.pi
        return y,math.atan2(d[2],math.hypot(d[0],d[1]))
    def kid(s,k,t,loc,yaw,look,tilt=0,hold=.62,smile=.7,nod=0,sway=1,talk=1,laugh=0,**kw):
        nm=k.name;w=nm.lower();j,wi,ro=s.lips(w,t) if talk else(0,0,0);ph=hash_(nm)
        y,p=s.rel(loc,yaw,.8,look);y=np.clip(yaw+y,-.88,.88)-yaw;p=np.clip(p,-.6,.6)
        hy=y*hold+.025*math.sin(t*1.3+ph);hp=-p*hold+.020*math.sin(t*1.7+ph)+nod-.05*j;hr=tilt+.022*math.sin(t*1.1+ph*2)+.03*ro
        k_=int((t+ph)/.83);d_=.022*sway;gaze=(float(np.clip(y-y*hold+d_*math.sin(k_*12.9898),-.27,.27)),p-p*hold+.6*d_*math.sin(k_*78.233));br=.012*0;bre=math.sin(t*2.2+ph)
        f=dict(smile=smile,jaw=min(j,1),wide=wi,rnd=ro,blink=blinkf(nm,t),gaze=gaze,brow=.15+.35*j);
        if laugh: f.update(smile=1,squint=.8*laugh,blink=max(f['blink'],min(1.15*laugh,1)),jaw=max(j,.45*laugh*(.75+.25*math.sin(t*26))),brow=.6);hp+=-.12*laugh+.05*laugh*math.sin(t*26)
        side=kw.pop('side',0)+.10*sway*math.sin(t*.9+ph);z=kw.pop('z',0)
        for q in list(kw):
            if q in('jaw','brow') : f[q]=max(f[q],kw.pop(q))
        lean=kw.pop('lean',0)+.012*math.sin(t*1.5+ph);k.pose(loc=(loc[0],loc[1],(loc[2] if len(loc)>2 else 0)+z),yaw=yaw,head=(hy,hp,hr),side=side,lean=lean,breath=bre,**{**f,**kw})
    def pet(s,q,t,loc,yaw,look,hold=.7,wag=.5,wagf=9,smile=.5,nod=0,tilt=0,scale=1,**kw):
        nm=q.name;j,wi,ro=s.lips('duck' if nm[:4]=='Duck' else nm.lower(),t) if nm!='Duckling' else (0,0,0);ph=hash_(nm);eye=(.55 if nm=='Pogo' else .34/scale if nm[:4]=='Duck' else .6)*scale+kw.get('z',0)*(nm=='Pogo');y,p=s.rel(loc,yaw,eye,look);y=np.clip(yaw+y,-.80,.80)-yaw;p=np.clip(p,-.6,.6)
        a=dict(head=(y*hold+.03*math.sin(t*1.2+ph),-p*hold+.02*math.sin(t*1.9+ph)+nod-.16*j,tilt+.03*math.sin(t*1.0+ph)),gaze=(float(np.clip(y*(1-hold),-.24,.24)),p*(1-hold)),blink=blinkf(nm if nm in BL else 'Cow',t+ph*(nm not in BL)),jaw=min(j*1.1,1),smile=smile,tail=wag*math.sin(t*wagf),ears=.05*math.sin(t*2+ph),tongue=.3)
        a['jaw']=max(a['jaw'],kw.pop('jaw',0));a['ears']+=kw.pop('ears',0);a['squash']=kw.pop('squash',0)+.008*math.sin(t*2.6+ph)
        q.pose(loc=(loc[0],loc[1],0),yaw=yaw,scale=scale,**{**a,**kw})
    def star(s,nm,o,R,loc,spin,sc,glow,t):
        o.location=loc;o.rotation_euler=(0,.12*math.sin(t*2.1),.6*math.sin(spin));o.scale=(max(sc,1e-3),)*3;o.hide_render=bool(sc<.02)
        if sc>.02: s.halo(loc,R*sc,glow)
    def proj(s,p):
        bpy.context.view_layer.update();c=world_to_camera_view(bpy.context.scene,s.cam,Vector(p));return c.x,1-c.y,c.z
    def halo(s,p,R,g):
        x,y,z=s.proj(p)
        if z>0: s.meta.setdefault('halo',[]).append((x,y,float(R/z/(12/s.cam.data.lens)/1.0),float(g)))
def hash_(n): return (sum(map(ord,n))*1.37)%6.28
def walk(ph,step=.16,lift=.05):
    """feet targets for a walking child (root coords, forward = -Y)"""
    o=[]
    for i in(0,1):
        u=(ph+.5*i)%1;sx=(-1,1)[i]
        if u<.55: y=-step/2+step*u/.55;z=0;p=0
        else: q=(u-.55)/.45;y=step/2-step*sm(q);z=lift*math.sin(math.pi*q);p=.5*math.sin(math.pi*q)*(1-q)*2-.25*math.sin(math.pi*q)*q
        o.append((sx*.045,y,z,p))
    return o
def rt(loc,yaw,p):
    """world point -> root space of a character"""
    d=np.asarray(p,float)-np.array((loc[0],loc[1],loc[2] if len(loc)>2 else 0));c,s_=math.cos(yaw),math.sin(yaw);return np.array((c*d[0]+s_*d[1],-s_*d[0]+c*d[1],d[2]))
def stride(ph,w=1,step=.17):
    """full-body walk: feet, counter-swinging arms, bob, hip sway, twist (w fades to a standing pose)"""
    F=walk(ph,step,.055);st=[(-.052,0,0,0),(.052,0,0,0)];a=2*math.pi*ph
    return dict(feet=[tuple(mixv(s_,f,w)) for s_,f in zip(st,F)],hands=[mixv(rest(-1),(-.150,-.03-.095*math.sin(a+.3),.425+.02*abs(math.sin(a))),w),mixv(rest(1),(.150,-.03+.095*math.sin(a+.3),.425+.02*abs(math.sin(a))),w)],z=.016*w*abs(math.cos(a)),side=.35*w*math.sin(a),twist=.13*w*math.sin(a+.3),swing=(.35*w*math.sin(a),.25*w*math.sin(2*a)),lean=.05*w)
def clap(t,f=3.4,z=.595,y=-.155):
    c=abs(math.sin(math.pi*f*t))**.8;return dict(hands=[np.array((-.012-.062*c,y,z)),np.array((.012+.062*c,y,z))],hk=('open','open'),palm=((1,.15,0),(-1,.15,0)),pole=[(-.9,.3,-.7),(.9,.3,-.7)])
def waddle(ph,w=1): a=2*math.pi*ph;return dict(legs=(.55*w*math.sin(a),-.55*w*math.sin(a)),roll=.16*w*math.cos(a),z=.014*w*abs(math.sin(a)))
KNEEL=dict(crouch=.165,lean=.16,feet=[(-.050,-.075,0,0),(.055,.085,0,.45)])
def swing_arms(ph,a=.09): return [(-.150,-.02-a*math.sin(2*math.pi*ph+.3),.42),(.150,-.02+a*math.sin(2*math.pi*ph+.3),.42)]
def trot(ph,a=.5): s_=math.sin(2*math.pi*ph);return dict(legs=(a*s_,-a*s_,-a*s_,a*s_),z=.018*abs(math.cos(2*math.pi*ph)),roll=.04*s_)
def toward(loc,yaw,sx,tgt,r=.20,sh=(.078,.004,.605)):
    """hand target (root space) that points from a shoulder to a world-space target"""
    d=np.asarray(tgt,float)-np.asarray((loc[0],loc[1],0));c,s_=math.cos(-yaw),math.sin(-yaw);q=np.array((c*d[0]-s_*d[1],s_*d[0]+c*d[1],d[2]));a=np.array((sx*sh[0],sh[1],sh[2]));v=q-a;return a+v/np.linalg.norm(v)*r
def rest(sx): return np.array((sx*.150,-.022,.415))
def mixv(a,b,w): return np.asarray(a,float)*(1-w)+np.asarray(b,float)*w
class Sparks:
    """bright little 4-point twinkles"""
    def __init__(s,n,seed=1,cols=('#ffe27a','#fff6d0','#ffc64a')):
        r=np.random.default_rng(seed);s.o=[];s.n=n
        for i in range(n):
            a=np.arange(8)*np.pi/4;R=np.where(np.arange(8)%2==0,1,.26);v=[(x*math.cos(b),0,x*math.sin(b)) for x,b in zip(R,a)]+[(0,-.22,0),(0,.22,0)];f=[(j,(j+1)%8,8) for j in range(8)]+[((j+1)%8,j,9) for j in range(8)]
            s.o.append(mesh_obj('sp',v,f,mat('spm%d'%(i%3),cols[i%3],emit=2.2),smooth=False));s.o[-1].visible_shadow=False
        s.r=r.uniform(size=(n,6))
    def off(s):
        for o in s.o:o.hide_render=True
    def put(s,i,p,size):
        o=s.o[i];o.hide_render=bool(size<.0015);o.location=p;o.scale=(max(size,1e-4),)*3;o.rotation_euler=(0,s.r[i,5]*1.5,0)
    def burst(s,t,t0,c,L=1.1,R=.5,size=.022,i0=0,n=None,grav=.25):
        n=n or s.n
        for i in range(i0,min(i0+n,s.n)):
            u=(t-t0-s.r[i,3]*.18)/(L*(.65+.5*s.r[i,4]))
            if u<=0 or u>=1: s.o[i].hide_render=True;continue
            a=s.r[i,0]*6.28;el=(s.r[i,1]*1.5-.35);q=1-(1-u)**2.2;d=np.array((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el)*.7,math.sin(el)));s.put(i,np.asarray(c)+d*R*q*(.5+.6*s.r[i,2])-np.array((0,0,grav*u*u)),size*math.sin(math.pi*min(u*1.5,1) if u<.33 else math.pi*(.5+(u-.33)/.67*.5))*(.6+.7*s.r[i,5]))
    def twinkle(s,t,pts,size=.02,i0=0):
        for k,p in enumerate(pts): a=max(math.sin(t*3.2+k*2.1),0)**3;s.put(i0+k,p,size*a)
class MysteryBox:
    def __init__(s,loc,yaw=0,H=.27):
        s.loc=np.array(loc,float);s.H=H;s.r=empty('box',None,loc);s.r.rotation_euler=(0,0,yaw);s.yaw=yaw;T=.018
        pu=mat('bx1','#8a4fd0',rough=.45,noise=(6,.05));te=mat('bx2','#28b5c4',rough=.45,noise=(6,.05));pk=mat('bx3','#f2588f',rough=.45);ye=mat('bx4','#ffc93a',rough=.35);inn=mat('bxi','#5b3a86',rough=.8)
        def panel(par,mt,w,h,name,dots,seed):
            sdf_obj(name,lambda p:box(p,(0,0,h/2),(w/2,T/2,h/2),.006),(-w/2-.02,-.03,-.02),(w/2+.02,.03,h+.02),.012,mt,par)
            for z in(.013,h-.013): sdf_obj('tr',lambda p:box(p,(0,0,0),(w/2+.008,T/2+.007,.018),.006),(-w/2-.03,-.04,-.03),(w/2+.03,.04,.03),.0085,ye,par,loc=(0,0,z))
            for x in(-1,1): sdf_obj('tr',lambda p:box(p,(0,0,0),(.018,T/2+.007,h/2),.006),(-.03,-.04,-h/2-.01),(.03,.04,h/2+.01),.0085,ye,par,loc=(x*(w/2-.010),0,h/2))
            for (x,z) in dots: o=star_mesh('dst',.042,ye,par);o.location=(x,-T/2-.004,z);o.scale=(1,.35,1)
        W=2*H;D=((-.13,.13),(.13,.40),(-.13,.40),(.13,.14))
        s.front=empty('front',s.r,(0,-H,.0));panel(s.front,pu,W,W,'pf',D,1)
        # big question mark on the front
        cu=bpy.data.curves.new('q','FONT');cu.body='?';cu.size=.42;cu.extrude=.012;cu.bevel_depth=.008;cu.bevel_resolution=3;cu.align_x='CENTER';cu.align_y='CENTER'
        try: cu.font=bpy.data.fonts.load(os.environ.get('TD_FONT','models/Baloo2.ttf'))
        except Exception as e: print(e)
        cu.materials.append(mat('qm','#fff8e8',rough=.4));o=link(bpy.data.objects.new('q',cu),s.front,loc=(0,-T/2-.012,W*.5));o.rotation_euler=(math.pi/2,0,0)
        for e_,(x,y,rz,m) in enumerate(((0,H,math.pi,pu),(-H,0,-math.pi/2,te),(H,0,math.pi/2,te))): e=empty('side',s.r,(x,y,0));e.rotation_euler=(0,0,rz);panel(e,m,W,W,'ps',D,3)
        s.lid=empty('lid',s.r,(0,H,W+.005));sdf_obj('ld',lambda p:box(p,(0,-H,.03),(H+.028,H+.028,.032),.012),(-H-.05,-2*H-.05,-.02),(H+.05,.05,.08),.013,pk,s.lid)
        for a in(0,1): sdf_obj('rb',lambda p:box(p,(0,-H,.034),((.035,H+.034)[a],(H+.034,.035)[a],.034),.008),(-H-.06,-2*H-.06,-.02),(H+.06,.06,.09),.012,ye,s.lid)
        for (x,y) in((-.15,-.12),(.15,-.12),(-.15,-.42),(.15,-.42)): o=star_mesh('ls',.045,ye,s.lid);o.location=(x,y,-.004);o.rotation_euler=(math.pi/2,0,0);o.scale=(1,.3,1)
        for x in(-1,1): 
            a=np.linspace(0,2*np.pi,24);P=np.stack([x*(.062-.062*np.cos(a)),-H+0*a,.085+.045*np.sin(a)+.03*(1-np.cos(a))*.5],-1);tube_obj('bow',P,.026,ye,s.lid,12,flat=.45,caps=False,up=(0,1,.01))
        uv_sphere('kn',.030,ye,s.lid,(0,-H,.085))
        sdf_obj('fl',lambda p:box(p,(0,0,.012),(H,H,.010),.003),(-H-.02,-H-.02,-.01),(H+.02,H+.02,.04),.015,inn,s.r)
        # floating 3D question mark
        c2=cu.copy();c2.size=.34;c2.extrude=.022;c2.bevel_depth=.012;c2.materials.clear();c2.materials.append(mat('qm2','#ffcf33',rough=.3,emit=.35));s.q=link(bpy.data.objects.new('q2',c2));s.q.rotation_euler=(math.pi/2,0,0)
    def pose(s,t,shake=0,lid=0,front=0,q=0):
        w=shake*math.sin(t*38);h=shake*abs(math.sin(t*19));s.r.location=s.loc+np.array((.012*w,0,.020*h));s.r.rotation_euler=(0,.035*w,s.yaw+.02*shake*math.sin(t*31))
        s.lid.rotation_euler=(-lid-.05*shake*abs(math.sin(t*23)),0,0);s.front.rotation_euler=(front,0,0)
        s.q.location=s.loc+np.array((0,-.02,2*s.H+.33+.03*math.sin(t*3)));s.q.rotation_euler=(math.pi/2,0,.30*math.sin(t*2.4));s.q.scale=(max(q,1e-3),)*3;s.q.hide_render=bool(q<.02)
def watering_can(loc,yaw):
    r=empty('can',None,loc);r.rotation_euler=(0,0,yaw);b=mat('blue','#2f86e0',rough=.28,spec=.55,noise=(5,.04),coat=.3);d=mat('blue2','#1f66bd',rough=.3,spec=.5)
    a=np.arange(40)*2*np.pi/40;V=[];pr=[(.0,.0),(.125,.0),(.132,.012),(.120,.10),(.110,.20),(.114,.212),(.106,.214),(.100,.19),(.0,.19)]
    for R,z in pr: V+=[(R*math.cos(q),R*math.sin(q),z) for q in a]
    F=[(i*40+j,i*40+(j+1)%40,(i+1)*40+(j+1)%40,(i+1)*40+j) for i in range(len(pr)-1) for j in range(40)];mesh_obj('cb',np.array(V),F,b,r)
    for z,R in((.045,.128),(.165,.115)): tube_obj('bnd',np.stack([R*np.cos(np.linspace(0,2*np.pi,40)),R*np.sin(np.linspace(0,2*np.pi,40)),np.full(40,z)],-1),.007,d,r,8,caps=False)
    tube_obj('sp',spline([(-.09,0,.05),(-.17,0,.09),(-.235,0,.19),(-.275,0,.245)],16),np.linspace(.030,.017,16),b,r,14);tube_obj('rose',np.array([(-.268,0,.236),(-.300,0,.280),(-.306,0,.288)]),np.array([.018,.044,.040]),d,r,20)
    tube_obj('hn',spline([(.10,0,.18),(.185,0,.20),(.21,0,.12),(.17,0,.045),(.118,0,.04)],24),.0125,d,r,12)
    sdf_obj('lidt',lambda p:np.maximum(ell(p,(0,0,0),(.112,.112,.030)),-p[...,2]),(-.13,-.13,-.02),(.13,.13,.05),.008,d,r,loc=(0,0,.205));return r
