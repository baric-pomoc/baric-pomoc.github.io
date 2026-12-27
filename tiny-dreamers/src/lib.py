"""Core helpers: SDF sculpting, meshes, strands (hair/fur), materials."""
import bpy, numpy as np, math
from mathutils import Matrix, Vector, Euler, Quaternion
from skimage.measure import marching_cubes

# ------------------------------------------------------------------ SDF
def ell(p,c,r):
    r=np.asarray(r,float); q=(p-np.asarray(c))/r
    k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/r,axis=-1)
    return k0*(k0-1)/np.maximum(k1,1e-6)
def sph(p,c,r): return np.linalg.norm(p-np.asarray(c),axis=-1)-r
def cap(p,a,b,ra,rb=None):
    rb=ra if rb is None else rb
    a=np.asarray(a,float);b=np.asarray(b,float);ab=b-a
    h=np.clip(((p-a)@ab)/(ab@ab),0,1)
    return np.linalg.norm(p-a-h[...,None]*ab,axis=-1)-(ra+(rb-ra)*h)
def box(p,c,h,r=0):
    q=np.abs(p-np.asarray(c))-(np.asarray(h)-r)
    return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def U(k,*d):
    a=d[0]
    for b in d[1:]:
        h=np.maximum(k-np.abs(a-b),0)/k; a=np.minimum(a,b)-h*h*h*k/6
    return a
def S(k,a,b): return -U(k,-a,b)          # smooth subtract b from a
def I(k,a,b): return -U(k,-a,-b)

def sdf_mesh(f,lo,hi,step):
    lo=np.array(lo,float);hi=np.array(hi,float)
    n=np.ceil((hi-lo)/step).astype(int)+1
    ax=[lo[i]+np.arange(n[i])*step for i in range(3)]
    g=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    v,fc,_,_=marching_cubes(f(g).astype(np.float32),0.0,spacing=(step,)*3)
    v=v+lo
    for _ in range(3):
        N=grad(f,v); v=v-f(v)[:,None]*N*0.9
    return v,fc[:,::-1]
def grad(f,v,e=5e-4):
    N=np.stack([f(v+np.eye(3)[i]*e)-f(v-np.eye(3)[i]*e) for i in range(3)],-1)
    return N/np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9)

# ------------------------------------------------------------------ objects
def link(o,parent=None,mat=None,loc=None):
    bpy.context.scene.collection.objects.link(o)
    if parent is not None: o.parent=parent
    if mat is not None: o.data.materials.append(mat)
    if loc is not None: o.location=loc
    return o
def empty(name,parent=None,loc=(0,0,0)):
    return link(bpy.data.objects.new(name,None),parent,loc=loc)
def mesh_obj(name,v,f,mat=None,parent=None,col=None,smooth=True,loc=None):
    me=bpy.data.meshes.new(name)
    f=np.asarray(f) if not isinstance(f,list) else f
    me.from_pydata([tuple(x) for x in np.asarray(v,float)],[],[tuple(int(i) for i in x) for x in f]); me.update()
    if smooth: me.shade_smooth()
    if col is not None:
        a=me.attributes.new('Col','FLOAT_COLOR','POINT')
        c=np.ones((len(v),4),np.float32);c[:,:3]=col;a.data.foreach_set('color',c.ravel())
    return link(bpy.data.objects.new(name,me),parent,mat,loc)
def set_co(o,v):
    o.data.vertices.foreach_set('co',np.asarray(v,np.float32).ravel()); o.data.update()
def sdf_obj(name,f,lo,hi,step,mat,parent=None,colf=None,loc=None):
    v,fc=sdf_mesh(f,lo,hi,step)
    return mesh_obj(name,v,fc,mat,parent,colf(v) if colf else None,loc=loc)
def uv_sphere(name,r=1,mat=None,parent=None,loc=None,seg=32,rings=20,scale=None):
    th=np.linspace(0,np.pi,rings+1);v=[];f=[]
    for a in th:
        for b in np.arange(seg)*2*np.pi/seg: v.append((r*math.sin(a)*math.cos(b),r*math.sin(a)*math.sin(b),r*math.cos(a)))
    for i in range(rings):
        for j in range(seg): k=(j+1)%seg; f.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+k,i*seg+k))
    v=np.array(v)
    if scale is not None: v=v*np.asarray(scale)
    return mesh_obj(name,v,f,mat,parent,loc=loc)

# swept tubes -------------------------------------------------------------
def spline(P,n):
    """Catmull-Rom (centripetal-ish) through points P."""
    P=np.asarray(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    t=np.linspace(0,len(P)-1-1e-9,n);i=t.astype(int);u=(t-i)[:,None]
    a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]
    return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3)
def tube_verts(path,rad,seg=16,flat=None,up=(0,-1,0.01)):
    path=np.asarray(path,float);n=len(path)
    T=np.gradient(path,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9)
    u=np.asarray(up,float);u=u-T[0]*(u@T[0]);u/=np.linalg.norm(u)
    fr=[]
    for i in range(n):
        u=u-T[i]*(u@T[i]);u=u/max(np.linalg.norm(u),1e-9);fr.append(u)
    A=np.array(fr);B=np.cross(T,A)
    th=np.arange(seg)*2*np.pi/seg
    rad=np.broadcast_to(np.asarray(rad,float),(n,)) if np.ndim(rad)<2 else rad
    fl=1 if flat is None else flat
    r=rad[:,None] if np.ndim(rad)==1 else rad
    ring=path[:,None]+ (r*np.cos(th))[...,None]*A[:,None]*fl+(r*np.sin(th))[...,None]*B[:,None]
    return np.vstack([ring.reshape(-1,3),path[:1],path[-1:]])
def tube_faces(n,seg=16,caps=True):
    f=[]
    for i in range(n-1):
        for j in range(seg):
            k=(j+1)%seg;f.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    if caps:
        for j in range(seg):
            k=(j+1)%seg;f.append((n*seg,k,j));f.append((n*seg+1,(n-1)*seg+j,(n-1)*seg+k))
    return f
def tube_obj(name,path,rad,mat,parent=None,seg=16,flat=None,caps=True,up=(0,-1,.01)):
    return mesh_obj(name,tube_verts(path,rad,seg,flat,up),tube_faces(len(path),seg,caps),mat,parent)

# strands -----------------------------------------------------------------
def strands(name,P,rad,col,mat,parent=None,taper=.25):
    """P: (m,n,3) strand points; col (m,3)."""
    m,n,_=P.shape
    c=bpy.data.hair_curves.new(name);c.add_curves([n]*m)
    c.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel())
    ra=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT')
    pr=np.interp(np.linspace(0,1,n),[0,.5,1],[1,.85,taper])
    rad=np.broadcast_to(np.asarray(rad,float),(m,))
    ra.data.foreach_set('value',(rad[:,None]*pr).astype(np.float32).ravel())
    a=c.attributes.new('Col','FLOAT_COLOR','POINT')
    k=np.ones((m,n,4),np.float32);k[...,:3]=np.asarray(col)[:,None]*np.linspace(.72,1.12,n)[None,:,None]
    a.data.foreach_set('color',k.ravel())
    return link(bpy.data.objects.new(name,c),parent,mat)
def surf_sample(v,f,n,rng,dens=None):
    v=np.asarray(v);f=np.asarray(f);a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
    A=np.linalg.norm(np.cross(b-a,c-a),axis=1)
    if dens is not None: A=A*np.clip(dens((a+b+c)/3),0,None)
    i=rng.choice(len(f),n,p=A/A.sum());r=rng.random((n,2));s=np.sqrt(r[:,:1]);t=r[:,1:]
    return a[i]*(1-s)+b[i]*s*(1-t)+c[i]*s*t
def fur(name,f,v,fc,n,length,flow,colf,mat,parent,rad=.0016,clump=.6,nclump=None,seed=0,dens=None,lift=.45,pts=5,gravity=.25):
    """Clumped stylised fur grown from an SDF surface. flow(p)->direction field."""
    rng=np.random.default_rng(seed);p=surf_sample(v,fc,n,rng,dens)
    from scipy.spatial import cKDTree
    N=grad(f,p);L=(length(p) if callable(length) else np.full(n,length))*rng.uniform(.75,1.15,n)
    def tips(p,N,L):
        F=flow(p);F=F-N*(F*N).sum(1,keepdims=True);F/=np.maximum(np.linalg.norm(F,axis=1,keepdims=True),1e-6)
        D=N*lift+F*(1-lift);D/=np.linalg.norm(D,axis=1,keepdims=True);return D
    D=tips(p,N,L);nc=nclump or max(n//28,1);ci=rng.choice(n,nc,replace=False)
    _,k=cKDTree(p[ci]).query(p);k=ci[k]
    jit=rng.normal(0,.12,(n,3));tip=p+(D+jit)*L[:,None];tip[:,2]-=gravity*L
    ctip=(p[k]+D[k]*L[:,None]*1.08);ctip[:,2]-=gravity*L
    s=np.linspace(0,1,pts)[None,:,None]
    mid=p+N*L[:,None]*.45
    a=(1-s)**2*p[:,None]+2*s*(1-s)*mid[:,None]+s*s*tip[:,None]
    P=a+(ctip-tip)[:,None]*(s**1.6)*clump
    P-=N[:,None]*.001
    c=colf(p)*rng.uniform(.86,1.1,(n,1))*(rng.uniform(.92,1.08,n)[k])[:,None]
    return strands(name,P,rad,c,mat,parent)

# ------------------------------------------------------------------ materials
def lin(h):
    if not isinstance(h,str): return tuple(h)
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def nl(mat): return mat.node_tree.nodes,mat.node_tree.links
def mat(name,col='#ffffff',rough=.6,attr=False,sss=0,sheen=0,bump=None,metal=0,emit=0,spec=.35,noise=0,coat=0,trans=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;N,L=nl(m);b=N['Principled BSDF'];c=lin(col)
    I_=b.inputs;I_['Base Color'].default_value=(*c,1);I_['Roughness'].default_value=rough;I_['Metallic'].default_value=metal
    I_['Specular IOR Level'].default_value=spec
    src=None
    if attr:
        a=N.new('ShaderNodeAttribute');a.attribute_name='Col';src=a.outputs['Color']
    if noise:
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=noise[0];t.inputs['Detail'].default_value=3
        co=N.new('ShaderNodeTexCoord');L.new(co.outputs['Object'],t.inputs['Vector'])
        h=N.new('ShaderNodeHueSaturation');mr=N.new('ShaderNodeMapRange')
        mr.inputs['To Min'].default_value=1-noise[1];mr.inputs['To Max'].default_value=1+noise[1]
        mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7
        L.new(t.outputs['Fac'],mr.inputs['Value']);L.new(mr.outputs[0],h.inputs['Value'])
        if src: L.new(src,h.inputs['Color'])
        else: h.inputs['Color'].default_value=(*c,1)
        src=h.outputs[0]
    if src: L.new(src,I_['Base Color'])
    if sss:
        I_['Subsurface Weight'].default_value=sss;I_['Subsurface Radius'].default_value=(1,.35,.2);I_['Subsurface Scale'].default_value=.012
    if sheen: I_['Sheen Weight'].default_value=sheen;I_['Sheen Roughness'].default_value=.4
    if coat: I_['Coat Weight'].default_value=coat;I_['Coat Roughness'].default_value=.1
    if trans: I_['Transmission Weight'].default_value=trans
    if emit:
        I_['Emission Strength'].default_value=emit
        if src: L.new(src,I_['Emission Color'])
        else: I_['Emission Color'].default_value=(*c,1)
    if bump:   # (kind,scale,strength)
        co=N.new('ShaderNodeTexCoord');bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[2];bp.inputs['Distance'].default_value=.002
        if bump[0]=='weave':
            x=N.new('ShaderNodeTexWave');y=N.new('ShaderNodeTexWave');y.bands_direction='Z'
            ad=N.new('ShaderNodeMath')
            for w in (x,y): w.inputs['Scale'].default_value=bump[1];L.new(co.outputs['Object'],w.inputs['Vector'])
            L.new(x.outputs['Fac'],ad.inputs[0]);L.new(y.outputs['Fac'],ad.inputs[1]);h=ad.outputs[0]
        elif bump[0]=='wood':
            x=N.new('ShaderNodeTexWave');x.inputs['Scale'].default_value=bump[1];x.inputs['Distortion'].default_value=6;x.inputs['Detail'].default_value=3
            mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.18);L.new(co.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],x.inputs['Vector']);h=x.outputs['Fac']
        else:
            x=N.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=bump[1];L.new(co.outputs['Object'],x.inputs['Vector']);h=x.outputs['Fac']
        L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],I_['Normal'])
    return m
def hair_mat(name,rough=.5,spec=.4):
    m=mat(name,rough=rough,attr=True,spec=spec);return m
def eye_mat(name,iris,dark,R=.72,P=.37):
    m=mat(name,rough=.06,spec=.5);N,L=nl(m);b=N['Principled BSDF']
    co=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(co.outputs['Object'],sx.inputs[0])
    vm=N.new('ShaderNodeVectorMath');vm.operation='MULTIPLY';vm.inputs[1].default_value=(1,0,1);L.new(co.outputs['Object'],vm.inputs[0])
    ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(vm.outputs[0],ln.inputs[0])
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;i=np.array(lin(iris));d=np.array(lin(dark))
    e[0].position=0;e[0].color=(.004,.003,.003,1);e[1].position=P;e[1].color=(.004,.003,.003,1)
    for pos,c in((P+.03,d*.9),(P+.09,i*.85),(R-.10,i*1.35),(R-.035,d*1.0),(R+.01,d*.5),(R+.045,np.array((.86,.86,.87)))):
        x=e.new(pos);x.color=(*np.clip(c,0,1),1)
    L.new(ln.outputs['Value'],cr.inputs[0])
    # brighter lower iris for depth
    mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=-.5
    mr.inputs['To Min'].default_value=.8;mr.inputs['To Max'].default_value=2.0;L.new(sx.outputs['Z'],mr.inputs['Value'])
    lt=N.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=R;L.new(ln.outputs['Value'],lt.inputs[0])
    mx=N.new('ShaderNodeMix');mx.inputs[2].default_value=1.0;L.new(lt.outputs[0],mx.inputs[0]);L.new(mr.outputs[0],mx.inputs[3])
    h=N.new('ShaderNodeHueSaturation');L.new(cr.outputs[0],h.inputs['Color']);L.new(mx.outputs[0],h.inputs['Value'])
    # fine radial fibres in the iris
    at=N.new('ShaderNodeMath');at.operation='ARCTAN2';L.new(sx.outputs['X'],at.inputs[0]);L.new(sx.outputs['Z'],at.inputs[1]);cx=N.new('ShaderNodeCombineXYZ');L.new(at.outputs[0],cx.inputs[0]);L.new(ln.outputs['Value'],cx.inputs[1])
    ms_=N.new('ShaderNodeMapping');ms_.inputs['Scale'].default_value=(9,1.6,1);L.new(cx.outputs[0],ms_.inputs[0]);tn=N.new('ShaderNodeTexNoise');tn.inputs['Scale'].default_value=1.6;L.new(ms_.outputs[0],tn.inputs['Vector'])
    fr=N.new('ShaderNodeMapRange');fr.inputs['From Min'].default_value=.3;fr.inputs['From Max'].default_value=.7;fr.inputs['To Min'].default_value=.72;fr.inputs['To Max'].default_value=1.30;L.new(tn.outputs['Fac'],fr.inputs['Value'])
    ml_=N.new('ShaderNodeMath');ml_.operation='MULTIPLY';L.new(mr.outputs[0],ml_.inputs[0]);L.new(fr.outputs[0],ml_.inputs[1]);L.new(ml_.outputs[0],mx.inputs[3])
    # back half is white
    L.new(h.outputs[0],b.inputs['Base Color'])
    return m

# ------------------------------------------------------------------ animation curves
def sm(x): x=np.clip(x,0,1);return x*x*(3-2*x)
def K(t,*keys):
    """Smooth keyframes: K(t,(t0,v0),(t1,v1),...) scalars or vectors."""
    if t<=keys[0][0]: return np.array(keys[0][1],float) if np.ndim(keys[0][1]) else keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<b:
            u=sm((t-a)/(b-a));return np.asarray(x,float)*(1-u)+np.asarray(y,float)*u if np.ndim(x) else x*(1-u)+y*u
    v=keys[-1][1];return np.array(v,float) if np.ndim(v) else v
def pop(t,t0,d=.45):
    """0->1 with springy overshoot."""
    x=(t-t0)/d
    if x<=0: return 0.
    if x>=2.2: return 1.
    return 1-math.exp(-5*x)*math.cos(9*x)
def bump_(t,a,b):
    """single hop arc between a and b (0..1..0)."""
    if t<=a or t>=b: return 0.
    u=(t-a)/(b-a);return 4*u*(1-u)
