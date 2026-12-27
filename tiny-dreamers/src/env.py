"""The Tiny Dreamers garden."""
from scene import *
rng=np.random.default_rng(11)
def ground_h(x,y): 
    d=np.sqrt(x*x+(y*.8)**2);return .55*sm((y-3.2)/9)*(1+.5*np.sin(x*.35+1))+.012*np.sin(x*2.1)*np.sin(y*1.7)*sm((d-.9)/1.5)
def dup(o,loc,rz=0,sc=1,rx=0,ry=0,parent=None):
    q=bpy.data.objects.new(o.name,o.data);bpy.context.scene.collection.objects.link(q);q.location=loc;q.rotation_euler=(rx,ry,rz);q.scale=(sc,)*3 if np.ndim(sc)==0 else sc
    if parent: q.parent=parent
    return q
def grass_patch(name,size,n,h,mat_,seed):
    r=np.random.default_rng(seed);V=[];F=[];C=[]
    a=np.array(lin('#6fb53c'));b=np.array(lin('#b8e069'))
    p=r.uniform(-size/2,size/2,(n,2));an=r.uniform(0,6.28,n);H=h*r.uniform(.55,1.25,n);w=.0042*r.uniform(.8,1.4,n);bend=r.uniform(.1,.7,n);ba=r.uniform(0,6.28,n)
    for i in range(n):
        s_=np.array((math.cos(an[i]),math.sin(an[i]),0))*w[i];q=np.array((p[i,0],p[i,1],0));B=np.array((math.cos(ba[i]),math.sin(ba[i]),0))*H[i]*bend[i];k=len(V);t=r.random();c=a*(1-t)+b*t
        m=q+np.array((0,0,H[i]*.55))+B*.3;e=q+np.array((0,0,H[i]*(1-.25*bend[i])))+B
        V+=[q-s_,q+s_,m+s_*.8,m-s_*.8,e];F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)];C+=[c*.45,c*.45,c*.9,c*.9,c*1.15]
    return mesh_obj(name,np.array(V),F,mat_,None,np.array(C))
def flower(kind,mats,h=.2,seed=0):
    """returns one joined mesh object origin at the ground"""
    r=np.random.default_rng(seed);V=[];F=[];M=[];C=[]
    def add(v,f,m): k=len(V);V.extend(np.asarray(v).tolist());F.extend([tuple(int(i)+k for i in x) for x in f]);M.extend([m]*len(f))
    path=spline([(0,0,0),(.006,0,h*.5),(0,-.004,h)],8);add(tube_verts(path,.0045,6),tube_faces(8,6),0)
    def petal(a,L,w,cup,z0=0,m=1,tilt=0):
        u=np.linspace(0,1,7);v=[];f=[]
        for i,x in enumerate(u):
            ww=w*np.sin(np.pi*(.12+.80*x))**.8
            for j,y in enumerate((-1,-.5,0,.5,1)):
                rr=.006+L*x;zz=cup*x*x+.010*y*y*w/.02;v.append((rr*math.cos(a)-ww*y*math.sin(a),rr*math.sin(a)+ww*y*math.cos(a),h+z0+zz))
        for i in range(6):
            for j in range(4): f.append((i*5+j,i*5+j+1,i*5+j+6,i*5+j+5))
        v=np.array(v);c,s_=math.cos(tilt),math.sin(tilt);q=v-np.array((0,0,h));q=np.stack([q[:,0],c*q[:,1]-s_*q[:,2],s_*q[:,1]+c*q[:,2]],-1)+np.array((0,0,h));add(q,f,m)
    tilt=.75
    if kind=='daisy':
        for k in range(12): petal(k*np.pi/6,.042,.0115,.006,tilt=tilt)
        R=.017
    elif kind=='cosmos':
        for k in range(8): petal(k*np.pi/4,.055,.026,.014,tilt=tilt)
        R=.014
    elif kind=='big':
        for k in range(9): petal(k*2*np.pi/9,.105,.042,.022,tilt=1.15)
        for k in range(8): petal(k*np.pi/4+.2,.072,.032,.034,.006,tilt=1.15)
        R=.032
    if kind=='tulip':
        th=np.arange(18)*2*np.pi/18;v=[];f=[]
        for i,(z,rr) in enumerate(((0,.006),(.010,.024),(.030,.031),(.052,.027),(.068,.024))):
            for t in th: q=1+.10*np.cos(3*t);v.append((rr*q*math.cos(t),rr*q*math.sin(t),h+z+(.012*np.cos(3*t) if i==4 else 0)))
        for i in range(4):
            for j in range(18): f.append((i*18+j,i*18+(j+1)%18,(i+1)*18+(j+1)%18,(i+1)*18+j))
        add(v,f,1)
    else:
        v=[];f=[];n=14
        for i in range(6):
            a=i/5*np.pi/2
            for j in range(n): v.append((R*math.cos(a)*math.cos(j*2*np.pi/n),R*math.cos(a)*math.sin(j*2*np.pi/n),R*.7*math.sin(a)))
        for i in range(5):
            for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        v=np.array(v);v[:,2]+=.004;T=1.15 if kind=='big' else tilt;c,s_=math.cos(T),math.sin(T);v=np.stack([v[:,0],c*v[:,1]-s_*v[:,2],s_*v[:,1]+c*v[:,2]],-1)+np.array((0,0,h));add(v,f,2)
    for k in range(3 if kind!='big' else 4):
        a=k*2.1+r.uniform(0,1);L=h*(.55 if kind!='big' else .42);u=np.linspace(0,1,7);v=[];f=[]
        for x in u:
            ww=(.011 if kind!='big' else .026)*math.sin(np.pi*(.08+.9*x))
            for y in(-1,0,1): v.append((L*x*.62*math.cos(a)-ww*y*math.sin(a),L*x*.62*math.sin(a)+ww*y*math.cos(a),h*.12+L*(x-.42*x*x)*1.1+.004*abs(y)))
        for i in range(6):
            for j in range(2): f.append((i*3+j,i*3+j+1,i*3+j+4,i*3+j+3))
        add(v,f,0)
    o=mesh_obj('fl_'+kind,np.array(V),F,mats[0]);[o.data.materials.append(m) for m in mats[1:]];o.data.polygons.foreach_set('material_index',np.array(M,np.int32));return o
def leafball(name,n,R,size,m,seed,cols):
    r=np.random.default_rng(seed);V=[];F=[];C=[]
    d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);p=d*R*r.uniform(.80,1.06,(n,1))*np.array((1,1,.82))
    for i in range(n):
        nn=d[i]+r.normal(0,.45,3);nn/=np.linalg.norm(nn);t=np.cross(nn,(0,0,1.));t/=np.linalg.norm(t);b=np.cross(nn,t);an=r.uniform(-.9,.9);u=t*math.cos(an)+b*math.sin(an);w=np.cross(nn,u);L=size*r.uniform(.7,1.25);k=len(V)
        V+=[p[i]-u*L,p[i]-u*L*.45-w*L*.44-nn*.08*L,p[i]+u*L*.35-w*L*.46-nn*.12*L,p[i]+u*L*1.12-nn*.24*L,p[i]+u*L*.35+w*L*.46-nn*.12*L,p[i]-u*L*.45+w*L*.44-nn*.08*L,p[i]+nn*.06*L];F+=[(k+j,k+(j+1)%6,k+6) for j in range(6)]
        q=r.random();c=(np.array(lin(cols[0]))*(1-q)+np.array(lin(cols[1]))*q)*(.72+.38*(d[i,2]*.5+.5));C+=[c*.92]*6+[c*1.12]
    return mesh_obj(name,np.array(V),F,m,None,np.array(C),smooth=True)
def leaf_material(name):
    m=mat(name,rough=.55,attr=True,spec=.25);N,L=nl(m);b=N['Principled BSDF'];t=N.new('ShaderNodeBsdfTranslucent');a=N.new('ShaderNodeAttribute');a.attribute_name='Col';ms=N.new('ShaderNodeMixShader');ms.inputs[0].default_value=.30
    L.new(a.outputs['Color'],t.inputs['Color']);L.new(b.outputs[0],ms.inputs[1]);L.new(t.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],N['Material Output'].inputs['Surface']);return m
def star_mesh(name,R,m,parent=None):
    """chubby rounded 3D star, faces -Y"""
    a=np.pi/2+np.arange(10)*np.pi/5;rr=np.where(np.arange(10)%2==0,R,R*.56);P=np.stack([rr*np.cos(a),rr*np.sin(a)],-1)
    def f(p):
        q=np.stack([p[...,0],p[...,2]],-1);d=np.full(q.shape[:-1],1e9);s_=np.ones(q.shape[:-1])
        for i in range(10):
            A=P[i];B=P[(i+1)%10];e=B-A;w=q-A;b=w-e*np.clip((w@e)/(e@e),0,1)[...,None];d=np.minimum(d,(b**2).sum(-1))
            c1=q[...,1]>=A[1];c2=q[...,1]<B[1];c3=e[0]*w[...,1]>e[1]*w[...,0];fl=(c1&c2&c3)|(~c1&~c2&~c3);s_=np.where(fl,-s_,s_)
        d=s_*np.sqrt(d);th=R*.30*np.sqrt(np.clip(-d/(R*.42)+.12,0,1))+1e-4
        return np.maximum(d-R*.05,np.abs(p[...,1])-th)*.6
    v,fc=sdf_mesh(f,(-R*1.15,-R*.5,-R*1.15),(R*1.15,R*.5,R*1.15),R/22)
    from scipy.sparse import coo_matrix
    n=len(v);e=np.vstack([fc[:,[0,1]],fc[:,[1,2]],fc[:,[2,0]]]);A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();dg=np.asarray(A.sum(1)).ravel()[:,None]
    for _ in range(14): v=v*.4+.6*(A@v)/dg
    return mesh_obj(name,v,fc,m,parent)
def butterfly(col,parent=None):
    e=empty('bfly',parent);m=mat('bf',col,rough=.6,emit=.12);d=mat('bb','#4a3428');w=[]
    for sx in(-1,1):
        h=empty('w',e);
        for (cx,cy,rx,ry) in((.026,-.014,.026,.021),(.020,.018,.019,.017)):
            t=np.arange(20)*2*np.pi/20;v=[(sx*(cx+rx*np.cos(q)),cy+ry*np.sin(q)+.25*rx*np.cos(q)*np.sign(cy)*-1,0) for q in t];mesh_obj('wg',v,[tuple(range(20))],m,h,smooth=False)
        w.append(h)
    tube_obj('bd',np.array([(0,-.022,0),(0,0,.001),(0,.026,0)]),np.array([.003,.0042,.002]),d,e,8)
    e['w']=0;return e,w
def flap(b,t,loc,yaw,sc=1.,f=5.):
    e,w=b;e.location=loc;e.rotation_euler=(.5,0,yaw);e.scale=(sc,)*3;a=.25+.95*abs(math.sin(t*f*math.pi*.5+sc*7));w[0].rotation_euler=(0,a,0);w[1].rotation_euler=(0,-a,0)

class Garden:
    def __init__(s,tree=(-.95,1.15),density=1.0,fence=True,bed=True,bushes=True,skip=None,sun=(.45,.85,-.85)):
        skip=skip or (lambda x,y:False)
        sc=bpy.context.scene;W=sc.world;W.use_nodes=True;N=W.node_tree.nodes;L=W.node_tree.links;bg=N['Background']
        co=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(co.outputs['Generated'],sp.inputs[0]);cr=N.new('ShaderNodeValToRGB');E=cr.color_ramp.elements
        E[0].position=0;E[0].color=(*lin('#dff1f7'),1);E[1].position=.65;E[1].color=(*lin('#5fb0ea'),1);x=E.new(.16);x.color=(*lin('#b9e2f6'),1);L.new(sp.outputs['Z'],cr.inputs[0])
        nz=N.new('ShaderNodeTexNoise');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,1.6,4.2);L.new(co.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],nz.inputs['Vector']);nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=5
        r=N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=.52;r.inputs['From Max'].default_value=.68;L.new(nz.outputs['Fac'],r.inputs['Value']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(r.outputs[0],mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1,1,1,1);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=1.25
        s.sun=light('SUN',(0,0,5),5.2,(1,.92,.78),.12,tgt=None);s.sun.rotation_euler=Vector(sun).to_track_quat('-Z','Y').to_euler()
        # ground
        X,Y=np.meshgrid(np.linspace(-16,16,110),np.linspace(-6,26,110),indexing='ij');V=np.stack([X.ravel(),Y.ravel(),ground_h(X,Y).ravel()-.002],-1);n=110
        F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)];mesh_obj('ground',V,F,mat('gnd','#5f9e35',rough=1,noise=(1.2,.25)))
        lm=leaf_material('leafm');gm=leaf_material('grassm')
        P=[grass_patch('gp%d'%i,.62,int(2300*density),.060,gm,i) for i in range(4)];Q=[grass_patch('gq%d'%i,1.3,int(2600*density),.085,gm,9+i) for i in range(2)]
        for a in np.arange(-2.4,2.41,.6):
            for b in np.arange(-1.8,2.5,.6):
                if not skip(a,b): dup(P[rng.integers(4)],(a,b,ground_h(np.array(a),np.array(b))-.003),rng.integers(4)*np.pi/2)
        for a in np.arange(-6.5,6.6,1.25):
            for b in np.arange(3.0,9.5,1.25):
                if not skip(a,b): dup(Q[rng.integers(2)],(a,b,float(ground_h(np.array(a),np.array(b)))-.005),rng.integers(4)*np.pi/2)
        for o in P+Q: o.hide_render=True
        # flowers
        st=mat('stem','#4f9a3a',rough=.7);yc=mat('yc','#f7c53b',rough=.8,bump=('noise',300,.6))
        pc=lambda c:mat('pt',c,rough=.6,sheen=.2,sss=.05);s.F={}
        s.F['daisy']=flower('daisy',[st,pc('#ffffff'),yc],.15);s.F['cosmos']=flower('cosmos',[st,pc('#f07fb4'),yc],.20,1);s.F['lav']=flower('cosmos',[st,pc('#a98be8'),yc],.17,2);s.F['tulip']=flower('tulip',[st,pc('#f0564f'),yc],.17,3);s.F['tulip2']=flower('tulip',[st,pc('#ffb23e'),yc],.19,4)
        ks=list(s.F);[setattr(s.F[k],'hide_render',True) for k in ks];s.sway=[]
        def put(x,y,k=None,sc_=1.,rz=None):
            o=dup(s.F[k or ks[rng.integers(5)]],(x,y,float(ground_h(np.array(x),np.array(y)))-.005),rng.uniform(-.5,.5) if rz is None else rz,sc_*rng.uniform(.85,1.2));s.sway.append((o,rng.uniform(0,6.28)));return o
        s.put=put
        for i in range(105 if bed else 0):      # bed in front of the fence
            put(rng.uniform(-3.,3.),rng.uniform(1.80,2.30),sc_=1.25)
        for i in range(60):
            x_,y_=rng.uniform(-6,6),rng.uniform(3.2,6)
            if not skip(x_,y_): put(x_,y_,sc_=1.3)
        for i in range(16):
            sx=rng.choice((-1,1));x_,y_=sx*rng.uniform(.95,2.0),rng.uniform(-.2,1.5);k_=rng.choice(['daisy','daisy','lav','cosmos'])
            if not skip(x_,y_): put(x_,y_,k_,.8)
        # fence
        wd=mat('fence','#fbf3e6',rough=.7,bump=('wood',14,.35),noise=(6,.05));pf=lambda p:np.maximum(box(p,(0,0,.25),(.045,.013,.32),.008),(p[...,2]+np.abs(p[...,0])*.9)-.545)
        pk=sdf_obj('picket',pf,(-.06,-.03,-.09),(.06,.03,.6),.012,wd);pk.hide_render=True
        for i in range(-24,25) if fence else (): dup(pk,(i*.145,2.45+.0*i,.0),0,1,ry=rng.uniform(-.015,.015))
        for z in(.17,.40) if fence else (): sdf_obj('rail',lambda p:box(p,(0,0,0),(3.6,.012,.030),.006),(-3.65,-.03,-.05),(3.65,.03,.05),.02,wd,loc=(0,2.475,z)) if False else tube_obj('rail',np.linspace((-3.6,2.475,z),(3.6,2.475,z),8),.026,wd,None,8,flat=.5)
        # tree
        s.can=[]
        if tree: s.tree(tree,lm)
        # bushes + distant trees
        s.lm=lm;s.core=mat('core','#2f6f28',rough=1);LB=leafball('lb2',420,.42,.050,lm,5,('#3f8f33','#8fca4a'));LB.hide_render=True;core=s.core;s.LB=LB
        for (x,y,z,q) in((1.55,2.75,.18,1.0),(2.05,2.7,.25,1.2),(1.1,2.85,.10,.8),(-2.0,2.8,.15,1.1),(-1.45,2.9,.1,.85),(2.7,2.6,.2,1.2),(-2.8,2.7,.25,1.3)) if bushes else ():
            dup(LB,(x,y,z),rng.uniform(0,6),q);uv_sphere('c',.33*q,core,None,(x,y,z),16,10)
        LD=leafball('ld',900,1.0,.085,lm,6,('#4c9c3c','#9bd158'));LD.hide_render=True;tb=mat('tb','#7a5638',rough=.9)
        for i in range(15):
            x=-9+i*1.35+rng.uniform(-.4,.4);y=rng.uniform(9.5,14);g=float(ground_h(np.array(x),np.array(y)));q=rng.uniform(.8,1.25);dup(LD,(x,y,g+1.7*q),rng.uniform(0,6),(q,q,q*1.15));uv_sphere('c',.8*q,core,None,(x,y,g+1.7*q),16,10);tube_obj('t',np.linspace((x,y,g-.1),(x,y,g+1.3),4),.12*q,tb,None,8)
        s.bf=[butterfly(c) for c in('#ffffff','#ffb8d8','#ffd27a')]
    def tree(s,c,lm):
        bk=mat('bark','#8a6444',rough=.95,bump=('wood',5,1.0),noise=(14,.18));b=[]
        def f(p):
            k=U(.12,cap(p,(0,0,-.1),(0,0,.45),.185,.135),cap(p,(0,0,.45),(.03,0,1.35),.135,.115),cap(p,(.02,0,1.1),(-.38,.05,1.65),.085,.05),cap(p,(.03,0,1.2),(.42,.0,1.7),.08,.05))
            for a in np.arange(6)*1.05+.3: k=U(.09,k,cap(p,(math.cos(a)*.13,math.sin(a)*.13,.07),(math.cos(a)*.30,math.sin(a)*.30,-.03),.055,.025))
            th=np.arctan2(p[...,1],p[...,0]);return k+.006*np.sin(th*11+3*np.sin(p[...,2]*5))
        s.treee=empty('tree',None,(c[0],c[1],0));sdf_obj('trunk',f,(-.55,-.4,-.1),(.6,.4,1.8),.021,bk,s.treee)
        LB=[leafball('lb%d'%i,520,.46,.055,lm,20+i,('#3e9434','#a3d957')) for i in range(3)];core=mat('core2','#2f6f28',rough=1);s.can=[]
        for o in LB:o.hide_render=True
        for i,(x,y,z,q) in enumerate(((0,-.1,2.05,1.25),(-.50,-.1,1.88,1.0),(.52,-.12,1.90,1.0),(-.30,.2,2.35,1.1),(.32,.15,2.38,1.1),(0,.05,2.65,1.05),(-.80,.1,2.10,.85),(.82,.05,2.12,.85),(.18,-.42,1.86,.75),(-.25,-.40,1.93,.8))):
            e=empty('can',s.treee,(x,y,z));dup(LB[i%3],(0,0,0),i*1.3,q,parent=e);uv_sphere('c',.35*q,core,e,None,16,10,);s.can.append(e)
    def animate(s,t):
        w=math.sin(t*1.1)*.5+math.sin(t*2.3+1)*.25
        for o,ph in s.sway: o.rotation_euler=(.045*math.sin(t*1.9+ph)+.02*w,.05*math.sin(t*1.6+ph*1.3)+.03*w,o.rotation_euler[2])
        for i,e in enumerate(s.can): e.rotation_euler=(.020*math.sin(t*1.2+i),.022*math.sin(t*1.0+i*1.7),0)
        flap(s.bf[0],t,(1.05+.35*math.sin(t*.55),1.5+.2*math.cos(t*.7),.95+.10*math.sin(t*1.9)),1.2+t*.5,1.2)
        flap(s.bf[1],t+.4,(-.75+.40*math.sin(t*.48+2),1.7,1.0+.12*math.sin(t*1.6+1)),-1+t*.4,1.1)
        flap(s.bf[2],t+.9,(.35+.5*math.sin(t*.4+4),2.0,.85+.12*math.sin(t*2.1+2)),.4+t*.6,1.1)
