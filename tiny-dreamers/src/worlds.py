"""Farm, picnic, pond, playroom + props for the interactive series."""
from env import *
import env
def rbox(name,h,r,m,parent=None,loc=None,step=None): return sdf_obj(name,lambda p:box(p,(0,0,0),h,r),tuple(-x-.02 for x in h),tuple(x+.02 for x in h),step or max(max(h)/16,.004),m,parent,loc=loc)
def plank(w,h,d,m,parent=None,loc=(0,0,0),rot=(0,0,0),bev=.008):
    """bevelled box mesh (cheap: 24 verts, flat faces + chamfers)"""
    b=min(bev,w*.3,h*.3,d*.3);X,Y,Z=w/2,d/2,h/2;V=[];F=[]
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1): V+=[(sx*X,sy*(Y-b),sz*(Z-b)),(sx*(X-b),sy*Y,sz*(Z-b)),(sx*(X-b),sy*(Y-b),sz*Z)]
    from scipy.spatial import ConvexHull
    V=np.array(V);H=ConvexHull(V);F=[t if np.dot(np.cross(V[t[1]]-V[t[0]],V[t[2]]-V[t[0]]),n[:3])>0 else t[::-1] for t,n in zip(H.simplices,H.equations)]
    o=mesh_obj(name_(m),V*rng.uniform(.988,.9995,3)+rng.uniform(-.0012,.0012,3),F,m,parent,smooth=False,loc=loc);o.rotation_euler=rot;return o
def name_(m): return 'pl_'+m.name
def text3d(s,size,m,parent=None,loc=(0,0,0),rot=(math.pi/2,0,0),ext=.012):
    cu=bpy.data.curves.new('t','FONT');cu.body=s;cu.size=size;cu.extrude=ext;cu.bevel_depth=size*.02;cu.bevel_resolution=2;cu.align_x='CENTER';cu.align_y='CENTER';cu.font=bpy.data.fonts.load(os.environ.get('TD_FONT','models/Baloo2.ttf'));cu.materials.append(m);o=link(bpy.data.objects.new('t',cu),parent,loc=loc);o.rotation_euler=rot;return o
import os
WOOD=dict(bump=('wood',9,.6),noise=(9,.14),rough=.8)
# ------------------------------------------------------------------ FARM
class Farm(Garden):
    GX0,GX1,GY=-.06,.70,.78        # gate span and depth
    def __init__(s):
        super().__init__(tree=None,fence=False,bed=False,bushes=False,sun=(.55,.85,-.80));wd=mat('fw','#b98552',**WOOD);wd2=mat('fw2','#a87446',**WOOD)
        # rail fence with a solid board gate
        def post(x,y,h=.74): o=plank(.075,h,.075,wd2,None,(x,y,h/2-.02),(0,0,rng.uniform(-.1,.1)),.014);return o
        for x in(-2.35,-1.6,-.85,s.GX0-.04,s.GX1+.04,1.5,2.3): post(x,s.GY)
        for a,b in((-2.35,-1.6),(-1.6,-.85),(-.85,s.GX0-.04),(s.GX1+.04,1.5),(1.5,2.3)):
            for z in(.18,.38,.58): plank(b-a+.05,.085,.030,wd,None,((a+b)/2,s.GY-.04,z+rng.uniform(-.012,.012)),(0,rng.uniform(-.025,.025),0))
        s.gate=empty('gate',None,(s.GX1,s.GY-.03,0));W=s.GX1-s.GX0
        for i in range(7): plank(W/7-.008,.68+.02*math.sin(i*2.1),.030,(wd,wd2)[i%2],s.gate,(-W/7*(i+.5),0,.38))
        for z in(.20,.56): plank(W-.02,.075,.028,wd2,s.gate,(-W/2,-.030,z))
        L=math.hypot(W-.1,.36);plank(L,.070,.024,wd2,s.gate,(-W/2,-.028,.38),(0,-math.atan2(.36,W-.1),0));br=mat('hinge','#4d4a4a',rough=.45,metal=.6)
        for z in(.20,.56): plank(.16,.030,.012,br,s.gate,(-.09,-.050,z))
        # red barn
        rd=mat('barn','#c8402f',rough=.75,bump=('wood',7,.5),noise=(3,.10));wh=mat('btrim','#fdf6ea',rough=.7);rf=mat('broof','#6d4a3c',rough=.85,noise=(5,.12));dk=mat('bdark','#4a201a',rough=.9)
        bx,by=-1.05,5.0;B=empty('barn',None,(bx,by,float(ground_h(np.array(bx),np.array(by)))-.05));w,h1,h2,h3,dp=1.25,1.35,2.05,2.40,2.2
        pr=[(-w,0),(w,0),(w,h1),(w*.62,h2),(0,h3),(-w*.62,h2),(-w,h1)];V=[(x,0,z) for x,z in pr]+[(x,dp,z) for x,z in pr];n=7;mesh_obj('bw',V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],rd,B,smooth=False)
        for i in range(-8,9): plank(.012,h1,.008,dk,B,(i*.145,-.004,h1/2))
        for (x0,z0),(x1,z1) in zip(pr[2:6],pr[3:7]):
            L=math.hypot(x1-x0,z1-z0);a=math.atan2(z1-z0,x1-x0);plank(L+.10,.07,dp+.35,rf,B,((x0+x1)/2+.03*math.sin(a)*-1,dp/2-.05,(z0+z1)/2+.04),(0,-a,0));plank(L+.10,.10,.05,wh,B,((x0+x1)/2,-.10,(z0+z1)/2-.0),(0,-a,0))
        for x in(-w,w): plank(.09,h1,.05,wh,B,(x*.965,-.02,h1/2))
        for sx in(-1,1):
            D=empty('door',B,(sx*.31,-.03,.52));plank(.56,1.0,.04,rd,D)
            for z in(-.47,.47): plank(.58,.07,.03,wh,D,(0,-.03,z))
            for x in(-.26,.26): plank(.07,1.0,.03,wh,D,(x,-.03,0))
            for q in(-1,1): plank(1.03,.055,.02,wh,D,(0,-.03,0),(0,q*1.07,0))
        plank(.50,.50,.05,wh,B,(0,-.02,1.62));plank(.38,.38,.04,dk,B,(0,-.05,1.62));plank(.05,.40,.05,wh,B,(0,-.06,1.62));plank(.40,.05,.05,wh,B,(0,-.06,1.62))
        # silo
        si=mat('silo','#dfe5e8',rough=.45,noise=(2,.06),metal=.15);sx_,sy_=1.15,6.9;g=float(ground_h(np.array(sx_),np.array(sy_)));tube_obj('silo',np.linspace((sx_,sy_,g-.1),(sx_,sy_,g+1.75),10),.42,si,None,32);uv_sphere('dome',1,mat('dome','#d24a38',rough=.5),None,(sx_,sy_,g+1.75),32,16,(.45,.45,.32))
        for z in np.arange(.3,1.7,.32): a=np.linspace(0,2*np.pi,40);tube_obj('hoop',np.stack([sx_+.427*np.cos(a),sy_+.427*np.sin(a),g+z+0*a],-1),.018,mat('hoop','#b9c2c7',rough=.4,metal=.3),None,8,caps=False)
        # straw: round bale, square bales, loose strands
        st=mat('straw','#e6bd55',rough=.9,noise=(30,.18));sm_=hair_mat('strawh',rough=.7)
        def strawfur(f,lo,hi,loc,rz=0,n=5200,L=.045,sc=.02):
            e=empty('bale',None,loc);e.rotation_euler=(0,0,rz);v,fc=sdf_mesh(f,lo,hi,sc);mesh_obj('bl',v,fc,st,e);Y=np.array(lin('#efc75f'));r2=np.random.default_rng(4)
            fur('bf',f,v,fc,n,L,lambda p:r2.normal(size=p.shape),lambda p:np.tile(Y,(len(p),1))*r2.uniform(.7,1.2,(len(p),1)),sm_,e,rad=.0026,clump=.1,lift=.25,gravity=0);return e
        strawfur(lambda p:np.maximum(np.hypot(p[...,0],p[...,2]-.36)-.36,np.abs(p[...,1])-.26)-.02,(-.42,-.32,-.05),(.42,.32,.80),(-1.05,1.75,.0),.35,7000)
        sq=lambda p:box(p,(0,0,.14),(.25,.15,.14),.03);S=strawfur(sq,(-.3,-.2,-.03),(.3,.2,.32),(-.62,1.25,0),.12,4200,sc=.016)
        tw=mat('twine','#c9543f',rough=.8)
        for q in(-.12,.12): a=np.linspace(0,2*np.pi,30);tube_obj('tw',np.stack([q+0*a,.158*np.sign(np.cos(a))*np.abs(np.cos(a))**.25,.14+.146*np.sign(np.sin(a))*np.abs(np.sin(a))**.25],-1),.006,tw,S,6,caps=False)
        r2=np.random.default_rng(8);P=[];C=[]
        for i in range(900): x,y=r2.uniform(-1.6,1.6),r2.uniform(-.9,1.7);a=r2.uniform(0,6.28);L=r2.uniform(.03,.08);u=np.linspace(-.5,.5,4)[:,None];P.append(np.array((x,y,.035+r2.uniform(0,.02)))+u*L*np.array((math.cos(a),math.sin(a),r2.uniform(-.3,.3))));C.append(np.array(lin('#f0cb68'))*r2.uniform(.8,1.2))
        strands('loose',np.array(P),.0022,np.array(C),sm_,None,taper=.9)
        # sunflowers + daisies by the fence, bushes, milk can
        sf=flower('big',[mat('sst','#4f9a3a',rough=.7),mat('spt','#ffc21f',rough=.55,sheen=.2),mat('sct','#6b4220',rough=.9,bump=('noise',260,.8))],.95,5);sf.hide_render=True;s.sf=[]
        for x,y,q in((-1.15,.98,1.0),(-.72,1.0,.90),(1.12,.98,1.05),(1.42,1.05,.9),(1.75,.98,1.1),(-1.5,1.05,1.1)): o=dup(sf,(x,y,0),rng.uniform(-.25,.25),q);s.sway.append((o,rng.uniform(0,6)))
        for i in range(26): s.put(rng.uniform(-1.9,1.9),rng.uniform(.86,1.05),['daisy','lav','daisy','cosmos'][i%4],1.05)
        for x in(-.62,-.80,.92,.80,-1.0,1.1): s.put(x,rng.uniform(.25,.62),'daisy',.9)
        for (x,y,q) in((2.3,3.6,1.2),(1.7,3.9,1.0),(-2.7,3.7,1.3),(-2.2,4.4,1.1),(.55,4.6,.8)): dup(s.LB,(x,y,.22),rng.uniform(0,6),q);uv_sphere('c',.33*q,s.core,None,(x,y,.22),16,10)
        mt=mat('milk','#cfd6da',rough=.25,metal=.85);tube_obj('mc',np.array([(-.80,.55,.0),(-.80,.55,.02),(-.80,.55,.20),(-.80,.55,.245),(-.80,.55,.27),(-.80,.55,.31),(-.80,.55,.325)]),np.array([.078,.085,.085,.060,.050,.050,.062]),mt,None,28)
    def swing(s,a): s.gate.rotation_euler=(0,0,a)
# ------------------------------------------------------------------ FRUIT + PICNIC
def fruit(k):
    """returns an empty whose origin is the fruit's centre; radius about .085"""
    e=empty(k);gs=mat('fst','#6b4a24',rough=.8);lf=mat('flf','#5aa83a',rough=.55,sss=.05)
    def leaf(L,loc,rz=0,tilt=.5):
        u=np.linspace(0,1,9);v=[];f=[]
        for x in u:
            w=.32*L*math.sin(math.pi*(.06+.92*x))**.8
            for y in(-1,-.5,0,.5,1): v.append((L*x,w*y,.22*L*math.sin(x*2.4)+.10*L*abs(y)))
        for i in range(8):
            for j in range(4): f.append((i*5+j,i*5+j+1,i*5+j+6,i*5+j+5))
        o=mesh_obj('leaf',v,f,lf,e,loc=loc);o.rotation_euler=(0,-tilt,rz);o.modifiers.new('s','SOLIDIFY').thickness=.002
    if k=='apple':
        def f(p): r=np.hypot(p[...,0],p[...,1]);a=np.arctan2(p[...,1],p[...,0]);q=np.stack([p[...,0],p[...,1],p[...,2]*1.05],-1);d=sph(q,(0,0,0),.086*(1+.05*np.clip(p[...,2]/.08,-1,1))+.0022*np.cos(5*a)*np.clip(-p[...,2]/.06,0,1));return S(.03,S(.022,d,ell(p,(0,0,.094),(.026,.026,.032))),ell(p,(0,0,-.092),(.016,.016,.018)))
        def c(v): n=np.sin(v[:,0]*190+np.sin(v[:,2]*70)*2)*.5+.5;t=np.clip(n*.22*sm((v[:,2]-.0)/.08)+.55*np.exp(-((np.hypot(v[:,0],v[:,1])/.026)**2))*(v[:,2]>.03),0,1)[:,None];return np.array(lin('#d81f26'))*(1-t)+np.array(lin('#f2c24a'))*t
        sdf_obj('ap',f,(-.11,-.11,-.11),(.11,.11,.11),.005,mat('apm',rough=.22,attr=True,spec=.55,coat=.4),e,c);tube_obj('st',spline([(0,0,.055),(.003,0,.085),(.014,0,.118)],8),np.linspace(.0035,.005,8),gs,e,8);leaf(.062,(.006,0,.092),-.4)
    if k=='orange':
        sdf_obj('or',lambda p:S(.012,ell(p,(0,0,0),(.086,.086,.081)),ell(p,(0,0,.086),(.012,.012,.010))),(-.1,-.1,-.1),(.1,.1,.1),.005,mat('orm','#ff8a12',rough=.42,spec=.5,sss=.08,bump=('noise',190,.55)),e);uv_sphere('nb',1,mat('nbm','#5f8f32',rough=.7),e,(0,0,.078),12,8,(.009,.009,.004));leaf(.055,(.004,0,.078),2.6,.35)
    if k=='pear':
        f=lambda p:S(.012,U(.055,ell(p,(0,0,-.028),(.078,.078,.070)),ell(p,(.004,0,.062),(.040,.040,.050))),ell(p,(0,0,-.100),(.014,.014,.012)))
        def c(v): r2=np.random.default_rng(1);sp=(np.sin(v[:,0]*420)*np.sin(v[:,1]*380+1)*np.sin(v[:,2]*400)>.55)*.35;t=np.clip(sp+.35*sm((v[:,0]-.02)/.05),0,1)[:,None];return np.array(lin('#8fc93a'))*(1-t)+np.array(lin('#c9d85a'))*t
        sdf_obj('pe',f,(-.1,-.1,-.12),(.1,.1,.13),.005,mat('pem',rough=.34,attr=True,spec=.45,sss=.05),e,c);tube_obj('st',spline([(.004,0,.100),(.008,0,.125),(.022,0,.150)],8),np.linspace(.0035,.0052,8),gs,e,8);leaf(.062,(.010,0,.125),.5,.3)
    if k=='grapes':
        g=uv_sphere('gr',1,mat('grm','#7a2fa8',rough=.24,spec=.55,sss=.18,noise=(4,.16),coat=.3),e,seg=20,rings=12,scale=(.0315,)*3);r2=np.random.default_rng(3);g.hide_render=True
        for z,n,R in((.050,6,.052),(.018,8,.062),(-.018,7,.052),(-.052,5,.036),(-.084,2,.016),(.066,1,.0)):
            for i in range(n): a=i*2*np.pi/n+z*30;dup(g,(R*math.cos(a)+r2.normal(0,.002),R*math.sin(a)*.8,z+r2.normal(0,.003)),0,r2.uniform(.92,1.06),parent=e)
        uv_sphere('cr',.045,mat('grc','#4a1b68',rough=.6),e,(0,0,.005),16,10);tube_obj('st',spline([(0,0,.07),(.002,0,.105),(.026,0,.128)],8),.0052,mat('gst','#7f9a3a',rough=.7),e,8);leaf(.085,(0,0,.092),2.7,.25);leaf(.070,(0,0,.092),.4,.35)
    if k=='banana':
        P=spline([(-.105,0,.050),(-.085,0,.012),(-.040,0,-.022),(.015,0,-.028),(.068,0,-.004),(.100,0,.040),(.108,0,.062)],30);r=np.interp(np.linspace(0,1,30),[0,.05,.15,.5,.82,.93,1],[.009,.014,.026,.031,.024,.0105,.0095]);a=np.arange(20)*2*np.pi/20;rr=r[:,None]*(1+.055*np.cos(5*a))[None]
        V=tube_verts(P,rr,20,up=(0,-1,.01));t=np.repeat(np.linspace(0,1,30),20);t=np.r_[t,0,1];Yl=np.array(lin('#ffd21f'));Gn=np.array(lin('#b9b83a'));Bk=np.array(lin('#4a3216'));wg=np.clip(np.maximum((t-.88)/.07,0),0,1)[:,None]*.7;c=Yl*(1-wg)+Gn*wg;wk=((t<.03)|(t>.985)).astype(float)[:,None];c=c*(1-wk)+Bk*wk
        mesh_obj('bn',V,tube_faces(30,20),mat('bnm',rough=.40,attr=True,spec=.4,sss=.06,noise=(16,.05)),e,c)
    return e
FRUITS=('apple','banana','orange','grapes','pear')
class Picnic(Garden):
    TH=.40;TY=.12;BK=np.array((0,.10,.40))      # table height, table centre, basket base
    def __init__(s):
        super().__init__(tree=(-1.02,1.55),fence=True,sun=(.50,.85,-.90));wd=mat('tw1','#c8925a',**WOOD);w2=mat('tw2','#a8733f',**WOOD)
        for i in range(5): plank(1.30,.036,.092,(wd,wd,mat('tw3','#d29c63',**WOOD))[i%3],None,(0,s.TY-.19+i*.096,s.TH-.018))
        for x in(-.52,.52):
            plank(.055,.034,.44,w2,None,(x,s.TY,s.TH-.054))
            for q in(-1,1): plank(.062,.42,.045,w2,None,(x,s.TY+q*.13,.17),(q*.30,0,0))
        plank(1.05,.05,.035,w2,None,(0,s.TY,.16))
        # gingham runner with scalloped drop at the front
        N=64;M=30;X=np.linspace(-.40,.40,N);u=np.linspace(0,1,M);V=[];C=[];A=np.array(lin('#ffffff'));R_=np.array(lin('#e2473f'))
        for j,q in enumerate(u):
            L=q*.60
            for x in X:
                if L<.445: y=s.TY+.225-L;z=s.TH+.006
                else: d=L-.445;y=s.TY-.222-.012*math.sin(x*34)*d/.15-.008;z=s.TH+.004-d
                V.append((x,y,z));a=(int((x+4)/.044)%2)+(int((L+4)/.044)%2);C.append(A*(1-a/2)+R_*(a/2))
        mesh_obj('cloth',V,[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(M-1) for i in range(N-1)],mat('clothm',rough=.9,attr=True,sheen=.3,bump=('weave',120,.4)),None,np.array(C))
        # woven basket: shallow bowl of ropes
        wk=[mat('wk%d'%i,c,rough=.75,noise=(26,.15)) for i,c in enumerate(('#d9a25c','#c0843f'))];s.bk=empty('basket',None,s.BK);n=132;a=np.linspace(0,2*np.pi,n)
        for l in range(6):
            z=.014+l*.0195;R=.185+.016*l;w=.0055*np.sin(a*16+l*np.pi);tube_obj('wv',np.stack([(R*1.24+w)*np.cos(a),(R*.80+w)*np.sin(a),z+0*a],-1),.0118,wk[l%2],s.bk,8,caps=False)
        for ph in(0,np.pi): tube_obj('rm',np.stack([(.274+.006*np.cos(a*18+ph))*1.18*np.cos(a),(.274+.006*np.cos(a*18+ph))*.77*np.sin(a),.134+.008*np.sin(a*18+ph)],-1),.0125,wk[0],s.bk,8,caps=False)
        for x in(-1,1): q=np.linspace(-1,1,16);tube_obj('hd',np.stack([x*(.315+.060*np.cos(q*np.pi/2)),.085*np.sin(q*np.pi/2),.140+.030*np.cos(q*np.pi/2)],-1),.012,wk[1],s.bk,8)
        uv_sphere('fl',1,mat('lin','#fbf0dc',rough=.95,sheen=.3,noise=(12,.06)),s.bk,(0,0,.070),40,16,(.295,.192,.052))
        s.fr={k:fruit(k) for k in FRUITS}
        # home slots (world position, euler, scale): back row raised, front row low; all faces clear
        b=s.BK;s.home={'grapes':(b+(-.150,.055,.250),(.10,.05,.3),1.22),'banana':(b+(.040,.075,.265),(.35,-.10,.05),1.32),'pear':(b+(.205,.020,.215),(.0,.18,.2),1.10),'apple':(b+(-.105,-.085,.172),(.12,-.08,.5),1.0),'orange':(b+(.085,-.090,.168),(.25,.1,.1),1.02)}
        # crate behind the table for Pogo, bunting between poles
        cr=empty('crate',None,(0,.575,0));[plank(.44,.055,.022,(wd,w2)[i%2],cr,(0,-.20,.035+i*.064)) for i in range(4)];plank(.46,.024,.44,wd,cr,(0,0,.262));[plank(.024,.26,.42,w2,cr,(x,0,.13)) for x in(-.21,.21)]
        s.fl=[];cols=['#ff6f91','#ffc93a','#54b8e8','#86cf5a','#b48be8'];X=np.linspace(-1.5,1.5,60);Z=1.62-.16*np.cos(X*np.pi/1.5*1.0)*1;Z=1.60-.17*(1-(np.mod(X+1.5,1.5)/.75-1)**2);tube_obj('strg',np.stack([X,1.9+0*X,Z],-1),.006,mat('strg','#fff7e6'),None,6)
        for i,x in enumerate(np.linspace(-1.42,1.42,17)):
            z=float(np.interp(x,X,Z));o=mesh_obj('pen',[(-.060,0,0),(.060,0,0),(0,0,-.135)],[(0,1,2)],mat('pn%d'%i,cols[i%5],rough=.8,emit=.10),None,smooth=False,loc=(x,1.9,z));s.fl.append((o,i))
        for x in(-1.5,1.5,0): tube_obj('pole',np.linspace((x,1.93,0),(x,1.93,1.62),4),.018,mat('polem','#fff7e6',rough=.6),None,10) if x else None
        s.place()
    def place(s,**over):
        for k,o in s.fr.items():
            p,r,q=over.get(k,s.home[k]);o.location=p;o.rotation_euler=r;o.scale=(q,)*3
    def animate(s,t):
        super().animate(t)
        for o,i in s.fl: o.rotation_euler=(.22*math.sin(t*2.1+i*.8),0,.10*math.sin(t*1.7+i))
# ------------------------------------------------------------------ POND
class Pond(Garden):
    def __init__(s):
        c=(.10,2.30);rx,ry=2.1,1.45;s.c=c;s.q=lambda x,y:np.sqrt(((x-c[0])/rx)**2+((y-c[1])/ry)**2)+.05*np.sin(3*np.arctan2(y-c[1],x-c[0])+1)
        g0=env.ground_h;gh=lambda x,y:g0(x,y)-.30*sm((1.06-s.q(x,y))/.22)
        env.ground_h=gh;globals()['ground_h']=gh
        super().__init__(tree=(-1.15,3.95),fence=False,bed=False,bushes=False,skip=lambda x,y:bool(s.q(x,y)<1.12),sun=(.45,.75,-.95))
        # fine bank mesh: earth ring, water surface
        A=np.linspace(0,2*np.pi,90);rr=np.linspace(.70,1.22,12);V=[];C=[];mud=np.array(lin('#8a6a42'));gr=np.array(lin('#6aa63a'))
        def pt(a,r): 
            r=r-.05*np.sin(3*a+1);return c[0]+rx*r*math.cos(a),c[1]+ry*r*math.sin(a)
        for r in rr:
            for a in A: a0=math.atan2(ry*math.sin(a),rx*math.cos(a));x,y=pt(a,r);V.append((x,y,float(gh(np.array(x),np.array(y)))+.006));w=sm((r-1.0)/.10);C.append(mud*(1-w)+gr*w)
        n=90;mesh_obj('bank',V,[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(11) for j in range(n-1)],mat('bankm',rough=.95,attr=True,noise=(8,.2)),None,np.array(C))
        wa=mat('water','#3fa7c9',rough=.06,spec=.7);N,L=nl(wa);b=N['Principled BSDF'];co=N.new('ShaderNodeTexCoord');s.wm=N.new('ShaderNodeMapping');s.wm.inputs['Scale'].default_value=(1,1.9,1);L.new(co.outputs['Object'],s.wm.inputs[0]);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=5.5;nz.inputs['Detail'].default_value=2;nz.inputs['Distortion'].default_value=.6;L.new(s.wm.outputs[0],nz.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.03;L.new(nz.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
        cr=N.new('ShaderNodeValToRGB');E=cr.color_ramp.elements;E[0].position=.36;E[0].color=(*lin('#2b8fb8'),1);E[1].position=.68;E[1].color=(*lin('#7fd3e0'),1);L.new(nz.outputs['Fac'],cr.inputs[0]);L.new(cr.outputs[0],b.inputs['Base Color'])
        R=[pt(a,1.02) for a in A[:-1]];mesh_obj('water',[(x,y,-.085) for x,y in R],[tuple(range(len(R)))],wa,None,smooth=False)
        # stones, reeds + cattails, lily pads
        stn=[sdf_obj('stone',lambda p,k=k:ell(p+.012*np.sin(p[...,[1,2,0]]*(17+k*3)),(0,0,0),(.115,.085,.065)),(-.15,-.13,-.1),(.15,.13,.1),.012,mat('stm%d'%k,c_,rough=.8,noise=(9,.15),bump=('noise',30,.4))) for k,c_ in enumerate(('#b9b4aa','#a39c92','#cbc4b6'))]
        for o in stn:o.hide_render=True
        r=np.random.default_rng(5)
        for a in np.r_[np.linspace(3.35,4.25,7),np.linspace(5.25,6.1,7),np.linspace(.4,2.8,16)]: x,y=pt(a+r.uniform(-.05,.05),1.04);dup(stn[r.integers(3)],(x,y,-.02),r.uniform(0,6),r.uniform(.7,1.35))
        rd=mat('reed','#6fae45',rough=.6,sss=.05);ct=mat('cat','#7a4a28',rough=.95,bump=('noise',200,.6));s.reeds=[]
        for x0,y0,n_ in((-1.35,1.35,9),(1.55,1.45,10),(-1.75,2.6,9),(1.95,2.9,9),(.3,3.75,8),(-.7,3.6,7)):
            for i in range(n_):
                e=empty('reed',None,(x0+r.normal(0,.13),y0+r.normal(0,.08),-.10));h=r.uniform(.55,1.05);b_=r.uniform(-.14,.14)
                if i%3==0: tube_obj('s',spline([(0,0,0),(b_*.3,0,h*.6),(b_*.6,0,h*1.1)],8),.008,rd,e,6);tube_obj('ct',np.linspace((b_*.6,0,h*1.02),(b_*.68,0,h*1.02+.17),6),np.array([.012,.026,.027,.027,.025,.010]),ct,e,12)
                else: tube_obj('l',spline([(0,0,0),(b_*.5,0,h*.55),(b_*1.7,-.02,h)],10),np.linspace(.017,.002,10),rd,e,6,flat=.25)
                s.reeds.append((e,r.uniform(0,6)))
        lp=mat('lily','#4fa04a',rough=.45,spec=.4,noise=(6,.12));pk=mat('lilyf','#ff9cc6',rough=.5,sss=.1);yc=mat('lyc','#ffd23a');s.pads=[]
        for i,(x,y,q) in enumerate(((-.75,1.75,.17),(-.42,2.15,.13),(.95,1.85,.18),(1.30,2.25,.14),(.45,2.75,.15),(-1.1,2.45,.16),(.15,2.05,.10))):
            e=empty('pad',None,(x,y,-.078));a=np.linspace(.22,2*np.pi-.22,28);mesh_obj('pd',[(0,0,0)]+[(q*math.cos(k),q*math.sin(k),.010) for k in a],[(0,j,j+1) for j in range(1,28)],lp,e).rotation_euler=(0,0,i*1.7);s.pads.append((e,i))
            if i in(0,2,4):
                for ring,(nn,L_,up) in enumerate(((8,.075,.35),(7,.060,.85))):
                    for j in range(nn): o=uv_sphere('pt',1,pk,e,seg=12,rings=8,scale=(L_*.5,.020,.008));g=j*2*np.pi/nn+ring*.4;o.location=(math.cos(g)*L_*.45*math.cos(up),math.sin(g)*L_*.45*math.cos(up),.022+L_*.45*math.sin(up));o.rotation_euler=(0,-up,g)
                uv_sphere('yc',.016,yc,e,(0,0,.040),12,8)
        for (x,y,q) in((2.6,3.4,1.2),(-2.6,3.2,1.2),(2.2,4.3,1.3),(-.2,4.5,1.0),(.9,4.4,1.1),(-2.1,4.4,1.2)): dup(s.LB,(x,y,.18),rng.uniform(0,6),q);uv_sphere('c',.33*q,s.core,None,(x,y,.18),16,10)
        for x,y,k,q in((-.92,.55,'cosmos',1.2),(-1.05,.35,'daisy',1.2),(.98,.62,'lav',1.3),(1.12,.40,'daisy',1.2),(.88,.30,'tulip2',1.0),(-.80,.72,'lav',1.1),(-1.2,.7,'tulip',1.3),(1.25,.7,'cosmos',1.3)): s.put(x,y,k,q)
        s.big=flower('big',[mat('stem2','#4f9a3a',rough=.7),mat('pp','#ff6fae',rough=.55,sheen=.3,noise=(30,.08)),mat('pc','#ffd04a',rough=.8,bump=('noise',300,.6))],.42,3);s.big.location=(.60,-.10,0);s.put(.70,-.02,'daisy',1.3);s.put(.52,.02,'lav',1.2);s.put(.74,-.16,'daisy',1.1)
    def animate(s,t):
        super().animate(t);s.wm.inputs['Location'].default_value=(.05*t,.09*t,.25*t);s.big.rotation_euler=(.02*math.sin(t*1.7),.03*math.sin(t*1.3),0)
        for e,p in s.reeds: e.rotation_euler=(.02*math.sin(t*1.5+p),.045*math.sin(t*1.2+p),0)
        for e,i in s.pads: e.location.z=-.078+.004*math.sin(t*1.6+i);e.rotation_euler=(0,0,.06*math.sin(t*.5+i))
# ------------------------------------------------------------------ PLAYROOM
BC=dict(red='#e8403a',blue='#2f7fe0',yellow='#ffc928',green='#58b947',purple='#9a5fd8',orange='#ff8a2a')
class Block:
    A=.150
    def __init__(s,col,sym='star',scale=1.):
        a=s.A*scale/2;s.a=2*a;s.o=empty('blk_'+col);m=mat('b_'+col,BC[col],rough=.32,spec=.5,coat=.3);w=mat('bw','#fff6e4',rough=.45)
        sdf_obj('b',lambda p:box(p,(0,0,0),(a,a,a),.018),(-a-.01,)*3,(a+.01,)*3,.0065,m,s.o)
        fr=lambda p:np.maximum(box(p,(0,0,0),(a*.80,.004,a*.80),.004),-box(p,(0,0,0),(a*.66,.02,a*.66),.010))
        for i,(r,l) in enumerate((((0,0,0),(0,-a,0)),((0,0,math.pi),(0,a,0)),((0,0,math.pi/2),(a,0,0)),((0,0,-math.pi/2),(-a,0,0)),((-math.pi/2,0,0),(0,0,a)),((math.pi/2,0,0),(0,0,-a)))):
            e=empty('f',s.o,l);e.rotation_euler=r;sdf_obj('fr',fr,(-a,-.02,-a),(a,.02,a),.005,w,e)
            if sym=='star': q=star_mesh('st',a*.50,w,e);q.scale=(1,.35,1)
            elif sym=='heart': sdf_obj('h',lambda p:np.maximum(U(.006,*[ell(p,(k*a*.20,0,a*.13),(a*.27,.02,a*.27)) for k in(-1,1)],cap(p*np.array((1,1,1)),(0,0,-a*.02),(0,0,-a*.34),a*.34,a*.05)),np.abs(p[...,1])-.005),(-a*.7,-.02,-a*.6),(a*.7,.02,a*.6),.004,w,e)
            else: sdf_obj('c',lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-a*.42,-(np.hypot(p[...,0],p[...,2])-a*.20)),np.abs(p[...,1])-.005),(-a*.6,-.02,-a*.6),(a*.6,.02,a*.6),.004,w,e)
    def put(s,p,r=(0,0,0)): s.o.location=p;s.o.rotation_euler=r
class Playroom:
    RUG=.030
    def __init__(s):
        sc=bpy.context.scene;W=sc.world;W.use_nodes=True;b=W.node_tree.nodes['Background'].inputs;b[0].default_value=(*lin('#ffeedd'),1);b[1].default_value=.72;sc.world.light_settings.distance=.9
        s.sun=light('SUN',(0,0,5),3.6,(1,.90,.74),.10);s.sun.rotation_euler=Vector((.62,.62,-.80)).to_track_quat('-Z','Y').to_euler();light('AREA',(-1.4,-2.4,2.5),42,(1,.95,.88),1.6,tgt=(0,.2,.5));light('AREA',(1.6,.9,1.9),14,(.80,.90,1),.9,tgt=(0,0,.6))
        fl=mat('floor','#d9a469',rough=.45,spec=.4,bump=('wood',3,.25),noise=(3,.08));f2=mat('floor2','#cc955a',rough=.45,spec=.4,bump=('wood',3,.25),noise=(4,.08))
        for i in range(-9,10): plank(.236,.03,7.0,(fl,f2)[i%2],None,(i*.24,.4,-.016),bev=.004)
        yb=1.75;wl=mat('wall','#bfe3ee',rough=.9,noise=(1.5,.02));plank(6.0,3.4,.1,wl,None,(0,yb+.05,1.7),bev=.001);wh=mat('trimw','#fffaf0',rough=.6);plank(6.0,.16,.04,wh,None,(0,yb-.02,.08))
        wc=mat('wains','#fdf3df',rough=.75);plank(6.0,.52,.03,wc,None,(0,yb-.012,.34));plank(6.0,.045,.05,wh,None,(0,yb-.03,.61));[plank(.016,.42,.012,mat('gv','#e9dcc2'),None,(x,yb-.030,.36),bev=.002) for x in np.arange(-1.9,1.95,.19)]
        # polka dots + painted hills
        dm=mat('dotw','#a9d5e4',rough=.9);[mesh_obj('dt',[(x+.03*math.cos(a),yb-.004,z+.03*math.sin(a)) for a in np.linspace(0,6.28,17)[:-1]],[tuple(range(16))],dm,None,smooth=False) for i,x in enumerate(np.arange(-1.7,1.75,.28)) for z in np.arange(.80+.14*(i%2),2.7,.28)]
        # window with sky, hills and curtains
        wx,wz=-.52,1.40;sky=mat('wsky','#aee0f7',rough=1,emit=1.15);plank(.62,.74,.02,sky,None,(wx,yb-.006,wz),bev=.001);gm=mat('whill','#8fce5e',rough=1,emit=.55);[mesh_obj('hl',[(x,yb-.018-.002*i,wz-.38) for x in(X[0],X[-1])][:1]+[(x,yb-.018-.002*i,wz-.38+h*math.sin((x-X[0])/(X[-1]-X[0])*w_+o_)) for x in X]+[(X[-1],yb-.018-.002*i,wz-.38)],[tuple(range(22))],m_,None,smooth=False) for i,(X,h,w_,o_,m_) in enumerate(((np.linspace(wx-.31,wx+.31,20),.20,2.0,.75,gm),(np.linspace(wx-.31,wx+.31,20),.17,1.5,.15,mat('whill2','#6fb84a',rough=1,emit=.5))))];uv_sphere('sn',1,mat('wsun','#fff3a8',emit=2.2),None,(wx+.16,yb-.012,wz+.18),24,12,(.065,.006,.065))
        for i,(x,z) in enumerate(((-.13,.13),(-.07,.16),(-.02,.12))): uv_sphere('cl',1,mat('wcl','#ffffff',emit=1.1),None,(wx+x,yb-.016,wz+z),18,10,(.055,.006,.036))
        for x in(-.33,.33): plank(.055,.86,.06,wh,None,(wx+x,yb-.03,wz))
        for z in(-.40,.40): plank(.72,.055,.06,wh,None,(wx,yb-.03,wz+z))
        plank(.030,.76,.04,wh,None,(wx,yb-.03,wz));plank(.62,.030,.04,wh,None,(wx,yb-.03,wz));plank(.86,.035,.14,wh,None,(wx,yb-.07,wz-.43))
        cu=mat('curt','#ffb35c',rough=.9,sheen=.3);tube_obj('rod',np.linspace((wx-.56,yb-.10,wz+.50),(wx+.56,yb-.10,wz+.50),4),.012,mat('rod','#c98f4e',rough=.5),None,10);s.cur=[]
        for sx in(-1,1):
            N_,M_=40,14;V=[]
            for j in range(M_):
                q=j/(M_-1);w_=.21*(1-.42*math.sin(math.pi*min(q*1.25,1)))
                for i in range(N_): u=i/(N_-1);V.append((wx+sx*(.52-w_*u),yb-.095-.018*math.sin(u*28),wz+.50-1.02*q))
            mesh_obj('cur',V,[(j*N_+i,j*N_+i+1,(j+1)*N_+i+1,(j+1)*N_+i) for j in range(M_-1) for i in range(N_-1)],cu,None)
        # shelf with toys
        sh=mat('shelf','#f7e3bd',rough=.6);x0,x1,y0=.18,1.55,yb-.20
        for z in(.03,.36,.69,1.02): plank(x1-x0,.032,.32,sh,None,((x0+x1)/2,y0,z))
        for x in(x0,.86,x1): plank(.034,1.02,.32,sh,None,(x,y0,.52))
        r=np.random.default_rng(12);cs=['#ff6f91','#ffc93a','#54b8e8','#86cf5a','#b48be8','#ff9a4a']
        x=x0+.06
        for i in range(9): h=r.uniform(.17,.25);w_=r.uniform(.034,.056);plank(w_,h,.19,mat('bk%d'%i,cs[i%6],rough=.6),None,(x+w_/2,y0-.03,.376+h/2),(0,0 if i<7 else .16,0),.004);x+=w_+.004+(.02 if i>=7 else 0)
        tube_obj('ball',np.zeros((2,3))+np.array([(0,0,0),(0,0,.001)]),.001,sh) if False else None
        bl=uv_sphere('ball',1,mat('bal','#ff5f5f',rough=.3,spec=.5),None,(.38,y0-.05,.83),32,20,(.115,)*3);[tube_obj('bs',np.stack([.1165*np.cos(np.linspace(0,6.28,40))*math.cos(g),.1165*np.cos(np.linspace(0,6.28,40))*math.sin(g),.1165*np.sin(np.linspace(0,6.28,40))],-1),.010,mat('bsm','#fff6e4',rough=.4),bl,8,caps=False) for g in(.4,1.5,2.6)]
        for i,c_ in enumerate(('#ffc93a','#54b8e8','#ff6f91','#86cf5a')): a=np.linspace(0,2*np.pi,30);R=.092-.016*i;tube_obj('rng',np.stack([.66+R*np.cos(a),y0-.05+R*np.sin(a),.738+.040*i+0*a],-1),.024,mat('rg%d'%i,c_,rough=.3,spec=.5),None,12,caps=False)
        tube_obj('rp',np.linspace((.66,y0-.05,.70),(.66,y0-.05,.93),4),.014,sh,None,10);uv_sphere('rk',.028,mat('rk','#e8403a',rough=.3),None,(.66,y0-.05,.93),16,10)
        for i,(xx,c_) in enumerate(((.95,'#54b8e8'),(1.20,'#ffc93a'))):
            plank(.20,.17,.24,mat('bin%d'%i,c_,rough=.6,bump=('weave',60,.5)),None,(xx+.05,y0-.03,.13),bev=.02)
        for i,(xx,h,c_) in enumerate(((.27,.10,'#86cf5a'),(.40,.10,'#ff9a4a'),(.335,.10,'#b48be8'))): plank(.10,.10,.10,mat('mb%d'%i,c_,rough=.4),None,(xx,y0-.06,.10+(.103 if i==2 else 0)),(0,0,i*.2),.012)
        # toy train on the top shelf, globe, plant
        for i,c_ in enumerate(('#e8403a','#2f7fe0','#58b947')):
            xx=.36+i*.20;m_=mat('tr%d'%i,c_,rough=.35,spec=.5);plank(.165,.075,.10,m_,None,(xx,y0-.03,1.115),bev=.012);[tube_obj('wh',np.array([(xx+q,y0-.092,1.062),(xx+q,y0-.074,1.062)]),.028,mat('whl','#ffc93a',rough=.4),None,16) for q in(-.045,.045)]
        tube_obj('chm',np.linspace((.315,y0-.03,1.15),(.315,y0-.03,1.225),4),np.array([.016,.016,.026,.026]),mat('chm','#ffc93a',rough=.4),None,14);plank(.06,.08,.09,mat('trc','#ffd8a0',rough=.5),None,(.405,y0-.03,1.19),bev=.01)
        pt_=mat('pot','#f2784b',rough=.7);tube_obj('pot',np.array([(1.22,y0-.03,1.036),(1.22,y0-.03,1.05),(1.22,y0-.03,1.16),(1.22,y0-.03,1.17)]),np.array([.055,.062,.085,.080]),pt_,None,24);lm=leaf_material('plm');lb=leafball('pl',240,.17,.055,lm,3,('#3f8f33','#8fca4a'));lb.location=(1.22,y0-.03,1.32)
        # alphabet frame
        plank(.52,.34,.03,mat('frm','#ffd98a',rough=.5),None,(.62,yb-.02,1.72),bev=.01);plank(.46,.28,.03,mat('frp','#fffdf6',rough=.9),None,(.62,yb-.028,1.72),bev=.002)
        for i,(ch,c_) in enumerate((('A','#ff5f7a'),('B','#3f9be8'),('C','#58b947'))): text3d(ch,.20,mat('ab%d'%i,c_,rough=.6),None,(.47+i*.15,yb-.050,1.715),ext=.003)
        # round shaggy rug: concentric rainbow rings
        rc=[np.array(lin(c)) for c in('#fff2d8','#ffb3c7','#ffd985','#a9dcf2','#bfe39a','#cfb6f2')];R=1.02;n=90;A=np.linspace(0,2*np.pi,n+1)[:-1];rm=mat('rugb',rough=.95,attr=True)
        col=lambda q:rc[min(int(q/R*6),5)]
        V=[(0,0,s.RUG*.4)];C=[rc[0]]
        for q in np.linspace(.05,1,20): V+=[(R*q*math.cos(a),.05+R*q*math.sin(a)*.95,s.RUG*.4*(1 if q<.99 else 0)) for a in A];C+=[col(q*R*.999)*.8]*n
        F=[(0,j+1,(j+1)%n+1) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(19) for j in range(n)];mesh_obj('rug',V,F,rm,None,np.array(C))
        m=52000;q=np.sqrt(r.random(m));a=r.uniform(0,6.28,m);p=np.stack([R*q*np.cos(a),.05+R*q*np.sin(a)*.95,np.full(m,s.RUG*.2)],-1);d=r.normal(0,.009,(m,3));d[:,2]=s.RUG*r.uniform(.65,1.05,m);u=np.linspace(0,1,4)[None,:,None];P=p[:,None]+d[:,None]*u;strands('pile',P,.0036,np.array([col(x*R*.999) for x in q])*r.uniform(.86,1.12,(m,1)),hair_mat('pile',rough=.9,spec=.1),None,taper=.7)
        s.dust=[uv_sphere('du',.0032,mat('dum','#fff6d8',emit=1.3),None,seg=6,rings=4) for _ in range(16)];s.dr=r.random((16,4))
    def animate(s,t):
        for o,(a,b,c,d) in zip(s.dust,s.dr): o.location=(-.9+1.6*a+.10*math.sin(t*.5+d*6),-.2+1.3*b,.5+(c*1.4+t*.018*(d+.4))%1.4)
