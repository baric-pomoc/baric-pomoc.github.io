"""Wealth & Prestige 3D kit: sculpted adult figures, sets, city, lighting. Metres; figures face -Y."""
from lib import *
import addon_utils,os,sys
C=dict(char='#17181b',coal='#24262a',wal='#3a2618',gold='#c9a14a',cream='#e9dfcc',ivory='#f4efe4',stone='#5c5750',lea='#2a1c14')
def reset(w=1280,h=720,spp=8):
    bpy.ops.wm.read_factory_settings(use_empty=True);addon_utils.enable('cycles');s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=False
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=2;c.sample_clamp_direct=6;c.caustics_reflective=False;c.caustics_refractive=False
    c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=2;s.render.use_persistent_data=True;s.render.resolution_x=w;s.render.resolution_y=h;s.render.fps=30
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='PNG';s.world=s.world or bpy.data.worlds.new('W');s.world.light_settings.distance=2.5
    cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));s.collection.objects.link(cam);s.camera=cam;cam.data.sensor_width=36;return s,cam
def aim(cam,pos,tgt,lens=40,focus=None,f=None):
    cam.location=pos;cam.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens;cam.data.dof.use_dof=f is not None
    if f: cam.data.dof.focus_distance=(Vector(focus if focus is not None else tgt)-Vector(pos)).length;cam.data.dof.aperture_fstop=f;cam.data.dof.aperture_blades=7
def world(top,hor,st=1.):
    W=bpy.context.scene.world;W.use_nodes=True;N=W.node_tree.nodes;L=W.node_tree.links;co=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');L.new(co.outputs['Generated'],sp.inputs[0]);L.new(sp.outputs['Z'],cr.inputs[0]);e=cr.color_ramp.elements
    if isinstance(hor,str): hor=[(0.0,hor)]
    e[0].position=hor[0][0];e[0].color=(*lin(hor[0][1]),1);e[1].position=.6;e[1].color=(*lin(top),1)
    for p,c in hor[1:]: x=e.new(p);x.color=(*lin(c),1)
    L.new(cr.outputs[0],N['Background'].inputs[0]);N['Background'].inputs[1].default_value=st*1.25
def area(loc,tgt,E,size=1.,col=(1,.80,.56),sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=E;l.color=col;l.size=size
    if sy: l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.visible_glossy=size not in(.3,.4,.5);return o
def sun(d,E,col=(1,.8,.55),ang=.05): l=bpy.data.lights.new('s','SUN');l.energy=E;l.color=col;l.angle=ang;o=bpy.data.objects.new('s',l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();return o
def point(loc,E,col=(1,.72,.42),r=.04): l=bpy.data.lights.new('p','POINT');l.energy=E;l.color=col;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);bpy.context.scene.collection.objects.link(o);o.location=loc;return o
_m={}
def M(k,*a,**kw):
    if k not in _m: _m[k]=mat(k,*a,**kw)
    return _m[k]
def bx(c,s,m,parent=None,b=.006,rz=0):
    x,y,z=np.array(s)/2;v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=mesh_obj('bx',v,f,m,parent,smooth=False,loc=c);o.rotation_euler=(0,0,rz)
    if b: md=o.modifiers.new('b','BEVEL');md.width=min(b,min(s)*.45);md.segments=2
    return o
def cyl(c,r,h,m,parent=None,r2=None,seg=40): 
    r2=r if r2 is None else r2;return_=tube_obj('cy',np.array([(0,0,-h/2),(0,0,-h/2+1e-3),(0,0,h/2-1e-3),(0,0,h/2)]),np.array([r*.985,r,r2,r2*.985]),m,parent,seg,up=(1,0,.001));return_.location=c;return return_
def base_mats():
    _m.clear();M('wal',C['wal'],rough=.38,bump=('wood',3,.12),noise=(5,.22),spec=.4);M('coal',C['coal'],rough=.55);M('char',C['char'],rough=.45);M('gold',C['gold'],rough=.24,metal=1);M('cream',C['cream'],rough=.8);M('lea',C['lea'],rough=.42,bump=('noise',60,.2));M('stone',C['stone'],rough=.7,noise=(3,.15));M('floor','#1b1714',rough=.22,noise=(2,.2),spec=.5);M('wall','#2c2a29',rough=.9,noise=(1.2,.08));M('paper','#efe8da',rough=.9);M('white','#f1ede4',rough=.7);M('alu','#8f8f92',rough=.3,metal=1);M('blk','#0b0b0c',rough=.3);M('rug','#35302a',rough=1,noise=(60,.3))
    g=bpy.data.materials.new('glass');g.use_nodes=True;N,L=nl(g);N.remove(N['Principled BSDF']);t=N.new('ShaderNodeBsdfTransparent');q=N.new('ShaderNodeBsdfGlossy');q.inputs['Roughness'].default_value=.02;t.inputs[0].default_value=(.93,.94,.95,1);ms=N.new('ShaderNodeMixShader');fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.35;L.new(fr.outputs[0],ms.inputs[0]);L.new(t.outputs[0],ms.inputs[1]);L.new(q.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],N['Material Output'].inputs[0]);_m['glass']=g
def glow(k,col,e): return M(k,col,emit=e)
def screen_mat(k,path,e=1.6):
    m=mat(k,'#050505',rough=.18,spec=.4);N,L=nl(m);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(path);co=N.new('ShaderNodeTexCoord');L.new(co.outputs['UV'],t.inputs[0]);b=N['Principled BSDF'];L.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e;m['img']=t.image.name;return m
def quad(w,h,m,parent=None,loc=(0,0,0)):
    """upright quad facing -Y with UVs"""
    o=mesh_obj('q',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,parent,smooth=False,loc=loc);u=o.data.uv_layers.new();u.data.foreach_set('uv',np.array([0,0,1,0,1,1,0,1],np.float32));return o
# ------------------------------------------------------------------ props
def laptop(loc,rz=0,scr=None,open_=1.92,parent=None):
    e=empty('lap',parent,loc);e.rotation_euler=(0,0,rz);bx((0,0,.008),(.33,.23,.014),M('alu'),e,.005);bx((0,.018,.0155),(.29,.11,.002),M('blk'),e,.001);bx((0,-.075,.0155),(.10,.06,.0012),M('coal'),e,.001)
    l=empty('lid',e,(0,.112,.014));l.rotation_euler=(-(open_-math.pi/2),0,0);bx((0,.004,.108),(.33,.008,.215),M('alu'),l,.004);quad(.312,.196,scr or glow('scr','#d9c79a',1.2),l,(0,-.0012,.110));return e
def monitor(loc,rz=0,scr=None,w=.72,h=.41,parent=None):
    e=empty('mon',parent,loc);e.rotation_euler=(0,0,rz);cyl((0,.05,.008),.11,.012,M('char'),e);bx((0,.06,.17),(.04,.02,.32),M('char'),e);bx((0,.018,.40),(w+.02,.024,h+.02),M('blk'),e,.006);quad(w,h,scr or glow('scr','#d9c79a',1.2),e,(0,.0045,.40));return e
def lamp(loc,E=9,parent=None,h=.42):
    e=empty('lamp',parent,loc);cyl((0,0,.010),.075,.02,M('gold'),e);cyl((0,0,h/2),.006,h,M('gold'),e,seg=16);sh=tube_obj('sh',np.array([(0,0,h-.02),(0,0,h+.13)]),np.array([.115,.075]),M('shade','#e8c88c',rough=.8,emit=1.6),e,40,caps=False,up=(1,0,.001));p=point((0,0,h+.03),E);p.parent=e;return e
def desk(loc,w=1.7,d=.78,rz=0,parent=None):
    e=empty('desk',parent,loc);e.rotation_euler=(0,0,rz);bx((0,0,.735),(w,d,.035),M('wal'),e,.008)
    for x in(-1,1): bx((x*(w/2-.09),0,.36),(.035,d*.82,.72),M('char'),e,.004);bx((x*(w/2-.09),-d*.41,.36),(.040,.008,.72),M('gold'),e,.002)
    return e
def chair(loc,rz=0,m='lea',parent=None):
    e=empty('ch',parent,loc);e.rotation_euler=(0,0,rz);rb=lambda c,h,r:sdf_obj('cs',lambda p:box(p,(0,0,0),h,r),(-h[0]-.02,-h[1]-.02,-h[2]-.02),(h[0]+.02,h[1]+.02,h[2]+.02),.02,M(m),e,loc=c)
    rb((0,0,.44),(.25,.25,.05),.045);k=rb((0,.25,.76),(.235,.045,.29),.04);k.rotation_euler=(-.14,0,0);cyl((0,0,.24),.025,.32,M('gold'),e,seg=16)
    for i in range(5): a=i*2*np.pi/5+.3;tube_obj('l',np.linspace((0,0,.09),(.27*math.sin(a),.27*math.cos(a),.035),4),.014,M('char'),e,8)
    return e
def sofa(loc,rz=0):
    e=empty('sf',None,loc);e.rotation_euler=(0,0,rz);m=M('sofa','#3b3732',rough=.95,sheen=.3,bump=('noise',240,.25));rb=lambda c,h,r:sdf_obj('s',lambda p:box(p,(0,0,0),h,r),tuple(-np.array(h)-.03),tuple(np.array(h)+.03),.03,m,e,loc=c)
    rb((0,.05,.21),(1.05,.45,.17),.06)
    for x in(-.48,.48): rb((x,-.02,.43),(.46,.38,.09),.07);k=rb((x,.34,.70),(.45,.12,.28),.09);k.rotation_euler=(-.15,0,0)
    for x in(-1,1): rb((x*1.06,.03,.36),(.12,.46,.28),.08)
    return e
def shelf(loc,w=1.6,h=2.2,n=5,seed=0,boxes=False,rz=0,fill=.85):
    r=np.random.default_rng(seed);e=empty('shf',None,loc);e.rotation_euler=(0,0,rz)
    for x in(-w/2,w/2): bx((x,0,h/2),(.03,.32,h),M('char'),e,.003)
    bx((0,.15,h/2),(w,.012,h),M('coal'),e,0);cols=['#7a5a38','#2f2d2b','#b9a88c','#5b2f24','#c8b48e','#40382f','#8c7448']
    for i in range(n+1):
        z=.06+i*(h-.10)/n;bx((0,0,z),(w,.32,.025),M('wal'),e,.003);
        if i==n: break
        bx((0,-.14,z+(h-.10)/n-.020),(w-.06,.010,.006),glow('led','#ffcf87',3.0),e,0)
        x=-w/2+.06;gap=(h-.1)/n-.06
        while x<w/2-.10:
            if r.random()>fill: x+=r.uniform(.08,.25);continue
            if boxes: q=r.uniform(.16,.30);hh=gap*r.uniform(.45,.85);bx((x+q/2,-.02,z+.013+hh/2),(q-.015,.24,hh),M('bxx%d'%r.integers(3),['#a9875c','#8d6d47','#c2a57a'][r.integers(3)],rough=.9),e,.004);x+=q
            else: q=r.uniform(.022,.05);hh=gap*r.uniform(.6,.88);bx((x+q/2,-.03,z+.013+hh/2),(q-.003,r.uniform(.15,.21),hh),M('bk%d'%(kk:=r.integers(7)),cols[kk],rough=.75),e,.002);x+=q
    return e
def plant(loc,s=1.,seed=0):
    r=np.random.default_rng(seed);e=empty('pl',None,loc);e.scale=(s,)*3;cyl((0,0,.17),.15,.34,M('pot','#1c1c1e',rough=.4),e,.19);m=M('lf','#2c4030',rough=.45);V=[];F=[]
    for i in range(26):
        a=i*2.4;L=r.uniform(.5,.95);t=r.uniform(.25,.95);u=np.linspace(0,1,7);
        for x in u:
            w=.055*math.sin(np.pi*(.06+.92*x));R=L*.62*t*x**1.2;z=.32+L*(x-.42*t*x*x)
            for y in(-1,1): V.append((R*math.cos(a)-y*w*math.sin(a),R*math.sin(a)+y*w*math.cos(a),z))
        k=len(V)-14;F+=[(k+2*j,k+2*j+1,k+2*j+3,k+2*j+2) for j in range(6)]
    mesh_obj('lv',np.array(V),F,m,e);return e
def city(cy=95,n=150,seed=1,night=True,spread=130,z0=-45,depth=110,lit=.22,cx=0,haze='#2a2622',hz=.6):
    r=np.random.default_rng(seed);m=mat('bld','#15171c' if night else '#4a4038',rough=.85,spec=.15);N,L=nl(m);b=N['Principled BSDF'];g=N.new('ShaderNodeNewGeometry');vm=N.new('ShaderNodeVectorMath');vm.operation='DIVIDE';vm.inputs[1].default_value=(1.5,1.5,1.9);L.new(g.outputs['Position'],vm.inputs[0]);ad=N.new('ShaderNodeVectorMath');ad.inputs[1].default_value=(.013,.017,.011);L.new(vm.outputs[0],ad.inputs[0])
    fl=N.new('ShaderNodeVectorMath');fl.operation='FLOOR';L.new(ad.outputs[0],fl.inputs[0]);wn=N.new('ShaderNodeTexWhiteNoise');L.new(fl.outputs[0],wn.inputs[0]);fr=N.new('ShaderNodeVectorMath');fr.operation='FRACTION';L.new(ad.outputs[0],fr.inputs[0]);sp=N.new('ShaderNodeSeparateXYZ');L.new(fr.outputs[0],sp.inputs[0])
    def mm(op,a,bb): q=N.new('ShaderNodeMath');q.operation=op;[L.new(x,q.inputs[i]) if not isinstance(x,(int,float)) else setattr(q.inputs[i],'default_value',x) for i,x in enumerate((a,bb))];return q.outputs[0]
    wz=mm('MULTIPLY',mm('GREATER_THAN',sp.outputs[2],.28),mm('LESS_THAN',sp.outputs[2],.80));on=mm('LESS_THAN',wn.outputs['Value'],lit);nz=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],nz.inputs[0]);side=mm('LESS_THAN',nz.outputs[2],.5);k=mm('MULTIPLY',mm('MULTIPLY',wz,on),side)
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(1,.58,.28,1);e[1].color=(1,.82,.60,1);L.new(wn.outputs['Color'],cr.inputs[0]);L.new(cr.outputs[0],b.inputs['Emission Color']);L.new(mm('MULTIPLY',k,2.6 if night else .9),b.inputs['Emission Strength'])
    out=N['Material Output'];cd=N.new('ShaderNodeCameraData');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=cy*.6;mr.inputs['From Max'].default_value=cy+depth*1.15;mr.inputs['To Max'].default_value=.93;L.new(cd.outputs['View Distance'],mr.inputs['Value']);em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*lin(haze),1);em.inputs[1].default_value=hz;ms=N.new('ShaderNodeMixShader');L.new(mr.outputs[0],ms.inputs[0]);L.new(b.outputs[0],ms.inputs[1]);L.new(em.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],out.inputs[0])
    V=[];F=[]
    def bl(x,y,w,d,h):
        k=len(V);V.extend([(x+i*w/2,y+j*d/2,z0+q*h) for i in(-1,1) for j in(-1,1) for q in(0,1)]);F.extend([(k+a,k+b_,k+c,k+d_) for a,b_,c,d_ in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3))])
    for i in range(n):
        x=cx+r.uniform(-spread,spread);y=cy+r.uniform(0,1)**.8*depth;w=r.uniform(8,16);d=r.uniform(8,16);h=r.gamma(4,9)+18+25*math.exp(-((x-cx-15)/40)**2);bl(x,y,w,d,h)
        if r.random()<.45: bl(x,y,w*.62,d*.62,h*r.uniform(1.08,1.25))
        if r.random()<.2: bl(x,y,.5,.5,h*1.4)
    k=len(V);R=900;V.extend([(-R,-R,z0),(R,-R,z0),(R,R,z0),(-R,R,z0)]);F.append((k,k+1,k+2,k+3))
    return mesh_obj('city',np.array(V),F,m,smooth=False)
def window_wall(y,w=7,h=3.2,n=5,x0=0,z0=0):
    for i in range(n+1): bx((x0-w/2+i*w/n,y,z0+h/2),(.05,.09,h),M('char'),None,.004)
    for z in(.05,h-.04): bx((x0,y,z0+z),(w,.10,.09),M('char'),None,.004)
def room(w=8,d=7,h=3.2,y0=-3.5,back=True,left=True,right=True,ceil=True):
    bx((0,y0+d/2,-.03),(w,d,.06),M('floor'),None,0)
    if ceil: bx((0,y0+d/2,h+.03),(w,d,.06),M('ceil','#1d1c1c',rough=.9),None,0)
    if left: bx((-w/2-.05,y0+d/2,h/2),(.1,d,h),M('wall'),None,0)
    if right: bx((w/2+.05,y0+d/2,h/2),(.1,d,h),M('wall'),None,0)
    if back: bx((0,y0+d+.05,h/2),(w,.1,h),M('wall'),None,0)
# ------------------------------------------------------------------ figures
def ahead(p,fem):
    k=ell(p,(0,.012,.030),(.076,.096,.092));k=U(.045,k,ell(p,(0,-.022,-.040),(.058-.003*fem,.070,.082)));k=U(.03,k,ell(p,(0,-.062,-.102),(.027-.004*fem,.024,.018)))
    k=U(.022,k,cap(p,(-.036,-.074,.024),(.036,-.074,.024),.011-.003*fem))
    for s in(-1,1): k=U(.03,k,ell(p,(s*.043,-.055,-.030),(.020,.024,.018)));k=S(.016,k,ell(p,(s*.031,-.101,.004),(.019,.016,.012)));k=U(.004,k,ell(p,(s*.031,-.079,.003),(.0165,.0125,.0105)))
    k=U(.012,k,U(.010,cap(p,(0,-.086,.016),(0,-.108,-.026),.0065,.0105),ell(p,(0,-.099,-.030),(.0165,.012,.0085))))
    k=U(.008,k,ell(p,(0,-.0875,-.0565),(.022,.0085,.0055+.001*fem)));k=U(.007,k,ell(p,(0,-.0855,-.0670),(.0185,.0085,.0060+.0015*fem)))
    for s in(-1,1): e=ell(p,(s*.079,.012,-.004),(.010,.020,.031));k=U(.006,k,S(.005,e,ell(p,(s*.089,.006,-.002),(.006,.012,.020))))
    return k
_v={}
def cached(k,f,*a):
    if k not in _v: _v[k]=sdf_mesh(f,*a)
    return _v[k]
from importlib import util as _u
def hand_sdf(kind):
    curl={'relax':(.40,.48,.55,.62),'type':(.75,.80,.82,.85),'open':(.06,.05,.08,.12),'point':(.0,2.2,2.3,2.3),'pen':(1.05,1.15,1.7,1.9),'hold':(1.1,1.1,1.15,1.2)}[kind];sp={'open':.10}.get(kind,.03);seg=[]
    for i,c in enumerate(curl):
        x=-.029+i*.0195;a=np.array((x,0,-.085-.004*(1-abs(i-1.3)*.6)));L0=(.043,.048,.045,.035)[i];th=(i-1.5)*sp;ang=c*.45
        for j,q in enumerate((1.,.66,.52)):
            d=np.array((math.sin(th)*math.cos(ang),math.sin(ang),-math.cos(ang)*math.cos(th)));b=a+d*L0*q;seg.append((a,b,.0092-.0009*j,.0086-.0011*j));a=b;ang+=c*.62
    t0=np.array((-.026,.004,-.028));t1,t2=(np.array((-.050,.014,-.060)),np.array((-.055,.022,-.092))) if kind in('relax','open','type') else (np.array((-.040,.030,-.064)),np.array((-.022,.044,-.094)))
    def f(p):
        k=U(.02,ell(p,(0,0,-.048),(.041,.0165,.050)),cap(p,(0,0,.03),(0,0,-.02),.026,.026));g=None
        for a,b,ra,rb in seg: d=cap(p,a,b,ra,rb);g=d if g is None else U(.004,g,d)
        return U(.010,U(.011,k,g),U(.006,cap(p,t0,t1,.0135,.0115),cap(p,t1,t2,.0112,.0088)))
    return f
def ik(a,t,l1,l2,pole):
    a=np.asarray(a,float);t=np.asarray(t,float);d=t-a;D=np.linalg.norm(d);m=(l1+l2)*.998
    if D>m: d=d/D*m;t=a+d;D=m
    n=d/D;x=(l1*l1-l2*l2+D*D)/(2*D);h=math.sqrt(max(l1*l1-x*x,0));p=np.asarray(pole,float);p=p-n*(p@n);p/=max(np.linalg.norm(p),1e-6);return a+n*x+p*h,t
PPL=dict(daniel=dict(skin='#a67c5c',hair='#1d1512',top='#3a3c40',leg='#1d1e22',fem=0,style='wavy',wear='sweater'),maya=dict(skin='#6b4229',hair='#140d0b',top='#e6dac4',leg='#1b1b1e',fem=1,style='curls',wear='blazer',inner='#151517'),
 elena=dict(skin='#c79a78',hair='#7d5c3a',top='#121214',leg='#4a4138',fem=1,style='bun',wear='turtle'),tom=dict(skin='#b58263',hair='#55504b',top='#4b4a35',leg='#2a2420',fem=0,style='beard',wear='apron'),
 anna=dict(skin='#8d5c3d',hair='#241611',top='#7b6545',leg='#202024',fem=1,style='bob',wear='sweater'),leo=dict(skin='#c08f6d',hair='#3a2a1e',top='#22262e',leg='#1a1b1e',fem=0,style='short',wear='blazer',inner='#e8e2d6'))
class Fig:
    T=0.
    def __init__(s,who):
        P=PPL[who];s.P=P;fem=P['fem'];s.fem=fem;s.r=empty(who);s.hip=empty('hip',s.r);s.ch=empty('chest',s.hip);s.nk=empty('neck',s.ch,(0,.012,.575));s.hd=empty('head',s.nk,(0,-.018,.150));s.sh=.158-.020*fem
        s.sk=mat(who+'sk',P['skin'],rough=.50,spec=.3,noise=(8,.05));s.hr=mat(who+'hr',P['hair'],rough=.42,spec=.5,bump=('noise',90,.4));s.tp=mat(who+'tp',P['top'],rough=.85,sheen=.35,bump=('weave',120,.25),noise=(4,.06));s.lg=mat(who+'lg',P['leg'],rough=.85,sheen=.2);s.su=mat(who+'sh','#15110f',rough=.3)
        v,f=cached(('h',fem),lambda p:ahead(p,fem),(-.11,-.135,-.14),(.11,.13,.14),.0042);mesh_obj('face',v,f,s.sk,s.hd)
        s.eyes=[];s.blink=(sum(map(ord,who))%37)*.1;fr=lambda x,z:s._front(x,z);lash=mat(who+'la',tuple(np.array(lin(P['hair']))*.6),rough=.7)
        for q in(-1,1):
            u=np.linspace(-1,1,13);X=q*.031+.0160*u;Z=-.0010+.0062*(1-u*u)*(1-.12*u*q);tube_obj('la',fr(X,Z),.0016*(1.25-.6*u*u)*(1+.25*fem),lash,s.hd,8);p0=fr(np.array([q*.031]),np.array([.0006]))[0];eo=empty('eye',s.hd,p0);uv_sphere('ew',1,mat(who+'ew','#d9d0c2',rough=.25),eo,(0,.0022,0),20,12,(.0142,.0034,.0056));uv_sphere('ei',1,mat(who+'ei','#1c100a',rough=.12,spec=.7),eo,(0,-.0002,.0004),16,10,(.0056,.0022,.0054));s.eyes.append(eo);X=q*(.014+.036*np.linspace(0,1,13));Z=.0232+.0042*np.linspace(0,1,13)+.0052*np.sin(np.linspace(.2,2.9,13));tube_obj('br',fr(X,Z),(.0034-.0010*fem)*np.interp(np.linspace(0,1,13),[0,.3,1],[.7,1,.3]),lash,s.hd,8,flat=.5)
        X=np.linspace(-.021,.021,13);tube_obj('mo',fr(X,-.0620+4.5*X*X),.0010,mat(who+'mo',tuple(np.array(lin(P['skin']))*np.array((.42,.25,.24)))),s.hd,8)
        mp=fr(np.array([0.]),np.array([-.0615]))[0];s.mth=uv_sphere('mt',1,mat(who+'mt','#2a0f0c',rough=.5),s.hd,mp+(0,.0012,0),16,10,(.012,.0030,.0008));s.hair();s.torso()
        tube_obj('nk',np.linspace((0,.018,.47),(0,.002,.66),8),np.interp(np.linspace(0,1,8),[0,.35,1],[.066,.052-.006*fem,.050-.006*fem]),s.sk,s.ch,20)
        n=20;f=tube_faces(n,18);z=lambda m,seg=18:mesh_obj('t',np.zeros((n*seg+2,3)),tube_faces(n,seg),m,s.r);s.arm=[z(s.tp),z(s.tp)];s.leg=[z(s.lg),z(s.lg)];s.hn=[]
        for i in(0,1):
            d={}
            for k in('relax','type','open','point','pen','hold'):
                v,fc=cached(('hand',k),hand_sdf(k),(-.075,-.04,-.215),(.055,.12,.05),.0052);v=v.copy()*(1-.09*fem)
                if i==0: v[:,0]*=-1;fc=fc[:,::-1]
                d[k]=mesh_obj('hand',v,fc,s.sk,s.r)
            s.hn.append(d)
        s.ft=[]
        for i in(0,1): e=empty('ft',s.r);sdf_obj('sh',lambda p:np.maximum(U(.03,ell(p,(0,-.075,.032),(.044,.095,.036)),ell(p,(0,.035,.045),(.036,.048,.052))),-(p[...,2]-.004)),(-.06,-.19,-.01),(.06,.1,.11),.009,s.su,e);s.ft.append(e)
    def _front(s,x,z):
        x=np.asarray(x,float);z=np.asarray(z,float)+0*x;y=np.full(x.shape,-.14)
        for _ in range(50): y=y+ahead(np.stack([x,y,z],-1),s.fem)*.8
        return np.stack([x,y-.0004,z],-1)
    def hair(s):
        st=s.P['style'];A=lambda p:ahead(p,s.fem)
        def f(p):
            x,y,z=p[...,0],p[...,1],p[...,2];h=A(p);groove=.0022*np.sin(95*x+40*z+6*np.sin(22*y+14*z))
            if st in('wavy','short','beard'):
                th=.016+.010*np.clip((z-.03)/.08,0,1)*(st=='wavy');k=h-th+groove+(.004*np.sin(42*x+5)*np.sin(38*y) if st=='wavy' else 0)
                line=np.where(y<-.045,.072-.10*np.abs(x)*(st!='wavy')-.02*np.sin(16*x+.6)*(st=='wavy')-z,np.where(y<.012,.018+(-y)*.9-z,-.052-z));k=np.maximum(k,line*.75)
                if st=='wavy': k=U(.02,k,np.maximum(ell(p,(.018,-.058,.102),(.058,.045,.026))+groove*1.4,-1))
                if st=='beard':
                    top=-.053+6.5*x*x+.10*np.clip(y+.05,0,1);b=np.maximum(h-.0065+.0014*np.sin(130*x+90*z),np.maximum(z-top,y-.006));b=np.maximum(b,-(np.hypot(x/1.7,(z+.0615))-.0085)*np.where(y<-.05,1,-9));mu=np.maximum(h-.0055,np.maximum(np.abs(z+.0475-2.2*np.minimum(np.abs(x),.05)*-.10)-.0055,np.maximum(np.abs(x)-.030,y+.05)));b=np.minimum(b,mu)
                    k=np.minimum(k,b)
                return k
            if st=='curls':
                k=U(.05,ell(p,(0,.030,.045),(.122,.118,.112)),ell(p,(-.075,.030,-.055),(.056,.070,.085)),ell(p,(.075,.030,-.055),(.056,.070,.085)));k=k+.0075*np.sin(70*x+31*y+4*np.sin(31*z))*np.sin(66*z-28*x+4*np.sin(37*y+1))+.0045*np.sin(120*y+60*z+5*np.sin(50*x))*np.sin(110*x-40*z)
                face=ell(p,(0,-.110,-.032),(.064,.100,.108));return np.maximum(S(.012,k,face),-(z+.15))
            k=h-.014+groove;line=np.where(y<-.035,.078-.32*np.abs(x)-z,np.where(y<.02,.004+(-y)*1.3-z,-.075-z));k=np.maximum(k,line*.7)
            if st=='bun': return U(.012,k,ell(p,(0,.118,-.030),(.040,.036,.036))+groove)
            if st=='bob':
                b=U(.03,ell(p,(0,.024,.030),(.097,.108,.098)),ell(p,(0,.040,-.070),(.100,.078,.066)))+groove*1.2;return np.maximum(S(.008,b,ell(p,(.006,-.112,-.050),(.060,.082,.118))),-(z+.128))
            return k
        sdf_obj('hair',f,(-.16,-.15,-.17),(.16,.18,.19),.0056,s.hr,s.hd)
        if s.P is PPL['elena']:
            g=mat('gl',C['gold'],rough=.2,metal=1);a=np.linspace(0,2*np.pi,36)
            for q in(-1,1): tube_obj('g',np.stack([q*.032+.0215*np.cos(a),-.1085+.10*(.0215*np.cos(a)*q)**1+0*a,.001+.0185*np.sin(a)],-1),.0012,g,s.hd,8,caps=False);tube_obj('g',spline([(q*.053,-.105,.004),(q*.078,-.05,.005),(q*.084,.012,.004)],10),.0011,g,s.hd,6)
            tube_obj('g',spline([(-.011,-.1105,.004),(0,-.115,.007),(.011,-.1105,.004)],8),.0012,g,s.hd,6)
        if s.P is PPL['maya']: [uv_sphere('er',.0055,M('gold'),s.hd,(q*.083,.004,-.038),12,8) for q in(-1,1)]
    def torso(s):
        F=s.fem;w=s.P['wear'];sh=s.sh
        def b(p):
            k=U(.09,ell(p,(0,0,.360),(.140-.016*F,.100-.004*F,.170)),ell(p,(0,.002,.15),(.139-.031*F,.096-.012*F,.20)),ell(p,(0,.004,.0),(.138+.004*F,.104,.10)))
            for q in(-1,1): k=U(.05,k,cap(p,(q*.03,.008,.520),(q*(sh-.022),.006,.478),.040,.042-.004*F))
            if F: k=U(.05,k,ell(p,(-.055,-.070,.365),(.055,.042,.055)),ell(p,(.055,-.070,.365),(.055,.042,.055)))
            return U(.04,k,cap(p,(0,.012,.50),(0,.012,.555),.066-.006*F,.052-.004*F))
        fo=lambda p:.0028*np.sin(26*p[...,2]+14*p[...,0]+3*np.sin(12*p[...,0]))+.0022*np.sin(40*p[...,2]-22*np.abs(p[...,0]));hem=lambda k,p,z:np.maximum(k,z-p[...,2]);neck=lambda k,p,z=.572:np.maximum(k,p[...,2]-z)
        lo,hi,st=(-.24,-.18,-.14),(.24,.16,.66),.0095
        if w=='blazer':
            inn=mat('inn'+s.P['top'],s.P['inner'],rough=.7);sdf_obj('in',lambda p:neck(b(p)-.004,p,.555),lo,hi,st,inn,s.ch)
            V=lambda p:np.maximum(np.abs(p[...,0])-(p[...,2]-.235)*.235,p[...,1])
            sdf_obj('bz',lambda p:S(.004,hem(neck(b(p)-.017+fo(p)*.6,p,.560),p,-.10),np.maximum(V(p),-(p[...,2]-.235))),lo,hi,.0075,s.tp,s.ch)
            lp=mat('lap'+s.P['top'],tuple(np.array(lin(s.P['top']))*.82),rough=.8,sheen=.3)
            for q in(-1,1):
                def lf(p,q=q): x=p[...,0]*q;e=(p[...,2]-.235)*.235;return np.maximum(np.maximum(np.abs(b(p)-.021)-.0035,np.maximum(e-.002-x,x-e-.045*np.clip((p[...,2]-.22)/.12,0,1)-.004)),np.maximum(np.maximum(.232-p[...,2],p[...,2]-.525+(x-e)*.6),p[...,1]))
                sdf_obj('lp',lf,(-.17,-.17,.2),(.17,.02,.56),.006,lp,s.ch)
            uv_sphere('bt',1,M('gold'),s.ch,(0.004,-.128-.012*F,.205),12,8,(.008,.004,.008))
        else:
            t=.0115;sdf_obj('tp',lambda p:hem(neck(b(p)-t+fo(p),p,.605 if w=='turtle' else .560),p,-.09),lo,hi,st,s.tp,s.ch);a=np.linspace(0,2*np.pi,40)
            if w=='turtle': tube_obj('tn',np.linspace((0,.012,.545),(0,.004,.628),6),np.array([.074,.062,.056,.054,.0545,.053]),s.tp,s.ch,24)
            elif w=='sweater':
                col=mat('cl'+s.P['top'],'#ece6da',rough=.7)
                if not F: tube_obj('co',np.linspace((0,.014,.545),(0,.006,.596),5),np.array([.070,.063,.058,.057]+[.0565]),col,s.ch,24)
                tube_obj('cr',np.stack([.068*np.sin(a),.012-.064*np.cos(a),.558+.012*np.cos(a)*-1+0*a],-1),.0085,s.tp,s.ch,10,caps=False)
            elif w=='apron':
                ap=mat('ap','#2b2019',rough=.75,bump=('weave',90,.3));tube_obj('co',np.linspace((0,.014,.540),(0,.006,.588),5),np.array([.074,.068,.062,.060,.059]),s.tp,s.ch,24)
                sdf_obj('apr',lambda p:np.maximum(np.maximum(np.abs(b(p)-.018+fo(p)*.4)-.0035,p[...,1]+.02),np.maximum(p[...,2]-.40,np.abs(p[...,0])-np.where(p[...,2]>.2,.095,.15))),lo,hi,.0075,ap,s.ch)
                for q in(-1,1): z=np.linspace(.39,.53,8);X=q*(.075-.25*(z-.39));y=np.full(8,-.25);[y:=y+b(np.stack([X,y,z],-1))*.8 for _ in range(60)];tube_obj('st',np.stack([X,y-.013,z],-1),.012,ap,s.ch,8,flat=.3)
        sdf_obj('pv',lambda p:U(.05,ell(p,(0,.004,-.02),(.146,.110,.085)),ell(p,(0,.004,-.06),(.140,.104,.06))),(-.18,-.14,-.15),(.18,.14,.1),.012,s.lg,s.hip)
    def pose(s,loc=(0,0,0),yaw=0,sit=None,lean=0,side=0,twist=0,head=(0,0,0),hands=(None,None),hk=('relax','relax'),palm=(None,None),feet=None,pole=(None,None),breath=0,crouch=0,world_hands=False,t=None,mouth=0.,look=(0,0)):
        """sit: seat height or None. head=(yaw,pitch down,roll). hands in root space (or world)."""
        tt=(loc[0]*3+s.blink+(t if t is not None else s.T));bl=1-.92*max(0,1-abs((tt%3.7)-.12)/.10);s.mth.scale=(.0125-.004*mouth,.0030,.0008+.0052*mouth)
        for e in s.eyes: e.scale=(1,1,bl)
        s.r.location=loc;s.r.rotation_euler=(0,0,yaw);hz=.935 if sit is None else sit+.115;hz-=crouch;s.hip.location=(0,0,hz);s.hip.rotation_euler=(lean*.25 if sit is None else lean*.15,0,twist*.3);s.ch.rotation_euler=(lean*.8,side,twist*.7);s.ch.scale=(1,1+.010*breath,1+.002*breath)
        s.nk.rotation_euler=(head[1]*.4-lean*.35,head[2]*.4,head[0]*.4);s.hd.rotation_euler=(head[1]*.6-lean*.25,head[2]*.6,head[0]*.6)
        H=Matrix.Translation(s.hip.location)@s.hip.rotation_euler.to_matrix().to_4x4();Mc=H@s.ch.rotation_euler.to_matrix().to_4x4();R0=(Matrix.Translation(Vector(loc))@Matrix.Rotation(yaw,4,'Z')).inverted()
        for i in(0,1):
            q=(-1,1)[i];a=np.array(Mc@Vector((q*s.sh,.006,.492)));t=hands[i]
            if t is None: t=np.array(Mc@Vector((q*(s.sh+.055),-.03,-.03)))
            elif world_hands: t=np.array(R0@Vector(t))
            t=np.asarray(t,float);e,w=ik(a,t,.290,.262,pole[i] if pole[i] is not None else (q*.45,.75,-.6));a0=np.array(Mc@Vector((q*(s.sh-.045),.006,.500)));P_=spline([a0,a+(e-a)*.10,a*.5+e*.5,e,e*.5+w*.5,w],20);u=np.linspace(0,1,20);F=1-.12*s.fem
            set_co(s.arm[i],tube_verts(P_,F*np.interp(u,[0,.05,.14,.24,.50,.60,.93,1],[.024,.041,.050,.050,.045,.043,.036,.033])+.0012*np.sin(u*46),18));d=(w-e)/np.linalg.norm(w-e);pn=np.array((-q*.95,.2,0) if palm[i] is None else palm[i],float);pn-=d*(pn@d);pn/=np.linalg.norm(pn);Z=-d;X=np.cross(pn,Z);R=Matrix([[X[j],pn[j],Z[j],0] for j in range(3)]+[[0,0,0,1]])
            for k,o in s.hn[i].items():
                o.hide_render=k!=hk[i]
                if k==hk[i]: o.matrix_basis=Matrix.Translation(Vector(w+d*.012))@R
            h=np.array(H@Vector((q*.082,.0,-.025)));ft=(feet[i] if feet else None) or ((q*.095,0,0,0) if sit is None else (q*.13,-.44,0,0));an=np.array((ft[0],ft[1]+.035,ft[2]+.095));k,an=ik(h,an,.435,.425,(q*.10,-1,.15));P_=spline([h,h*.5+k*.5,k,k*.5+an*.5,an],20)
            set_co(s.leg[i],tube_verts(P_,(1-.05*s.fem)*np.interp(u,[0,.25,.5,.75,1],[.092,.084,.066,.060,.053]),18));s.ft[i].location=ft[:3];s.ft[i].rotation_euler=(ft[3],0,q*.10)
