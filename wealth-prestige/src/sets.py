"""Every 3D shot of the film. Each builder returns animate(u,t): u 0..1 over the shot, t seconds."""
from w3 import *
from w3 import _m
import json
SCR=os.environ.get('WP_OUT','out')+'/screens/'
def ease(u): return u*u*(3-2*u)
def L(a,b,u): return np.asarray(a,float)*(1-u)+np.asarray(b,float)*u
NIGHT=('#0e1420',[(0,'#4a3322'),(.10,'#252a38')],.75);DAWN=('#33415c',[(0,'#f0b06a'),(.08,'#d99a66'),(.25,'#74738a')],1.0);DAY=('#8f9aa6',[(0,'#e9dcc4'),(.2,'#c4c3bd')],1.15)
def scr(n,e=1.5): return screen_mat('sc'+n,SCR+n+'.png',e)
def lights(mode='night',f=(0,.4,1.2)):
    f=np.array(f)
    if mode=='night': area(f+(-2.4,-2.4,1.9),f,125,1.3,(1,.90,.78));area(f+(2.2,1.6,1.3),f,75,.6,(1,.74,.48));area(f+(.3,-3.4,.6),f,40,2.2,(.74,.83,1))
    if mode=='day': area(f+(-3.0,1.4,1.6),f,190,2.2,(1,.90,.76));area(f+(2.4,-2.6,1.6),f,70,1.8,(1,.86,.70));area(f+(.3,-3.4,.8),f,26,2.2,(.8,.88,1))
    if mode=='cold': area(f+(-2.4,-1.8,1.9),f,60,1.4,(.52,.66,1));area(f+(2.0,1.6,1.5),f,55,.7,(.5,.62,1));area(f+(.3,-3.4,.6),f,22,2.2,(.55,.68,1))
def office(mode='night',seed=1,shelfs=True,back=False):
    world(*dict(night=NIGHT,day=DAY,dawn=DAWN,cold=NIGHT)[mode]);room(9,7,3.2,-4,back=False);window_wall(3,9,3.2,6);n=mode in('night','cold');city(night=n,seed=seed,lit=.13 if n else .035,haze=dict(night='#33271d',day='#d8cdb8',dawn='#d9a06a',cold='#1a2130')[mode],hz=dict(night=.45,day=1.,dawn=.9,cold=.4)[mode])
    bx((0,-4.05,1.6),(9,.1,3.2),M('wall'),None,0);[bx((x,-3.97,1.6),(.03,.03,3.2),M('gold'),None,0) for x in(-3.3,-1.1,1.1,3.3)]
    if back: shelf((0,-3.78,0),2.1,2.8,5,9,rz=math.pi);area((1.8,-2.2,2.9),(.6,-3.8,1.4),60,.8,(1,.80,.56))
    if shelfs: shelf((-3.7,.8,0),2.0,2.7,5,rz=1.35);plant((2.9,2.2,0),1.7)
    for x in(-2.4,0,2.4): bx((x,-.4,3.17),(1.6,.05,.03),glow('strip','#ffd9a0',4 if n else 2.5),None,0)
def typing(f,t,loc=(0,.58,0),yaw=0,sit=.46,lean=.16,head=(0,.30,0),y=-.50,z=.80,hold=False,**k):
    a=.006*math.sin(t*9)*(math.sin(t*1.3)>-.4);b=.006*math.sin(t*10.3+1)*(math.sin(t*1.1+1)>-.5);h=(head[0]+.05*math.sin(t*.7),head[1]+.03*math.sin(t*.9+1),head[2]+.02*math.sin(t*.6))
    f.pose(loc=loc,yaw=yaw,sit=sit,lean=lean+.012*math.sin(t*1.1),head=h,hands=((-.10+a,y,z+abs(a)),(.10+b,y,z+abs(b))),hk=('type','type'),palm=((0,.1,-1),(0,.1,-1)),breath=math.sin(t*1.6),**k)
def talk(f,t,loc,yaw,sit=None,g=1.,ph=0,head=(0,.03,0),base=(-.20,-.36),z=None,**k):
    z=(1.12 if sit is None else .92) if z is None else z;s=lambda a,b:math.sin(t*a+b+ph);hr=(base[0]-.05*g*s(1.7,0),base[1]-.05*g*s(1.3,1),z+.07*g*s(1.9,.5));hl=(-base[0]+.05*g*s(1.5,2),base[1]-.05*g*s(1.2,.3),z+.06*g*s(1.6,2.4))
    f.pose(loc=loc,yaw=yaw,sit=sit,lean=.05+.015*s(.9,0),head=(head[0]+.07*s(.8,1)*g,head[1]+.05*s(1.4,0)*g,head[2]+.03*s(1.1,2)),hands=(hr,hl),hk=('open','open'),palm=((.35,.3,1),(-.35,.3,1)),breath=s(1.6,0),twist=.04*s(.7,0),mouth=max(0,.55*s(11,0)*s(3.1,1)+.35*abs(s(6.3,2)))*g,**k)
def listen(f,t,loc,yaw,sit=.46,ph=0,head=(0,.05,0),nod=.05,table=.78,rest=True,**k):
    s=lambda a,b:math.sin(t*a+b+ph);n=nod*max(math.sin(t*2.2+ph),0)*(math.sin(t*.55+ph)>0)
    H=((-.10,-.40,table),(.12,-.38,table)) if rest and sit is not None else (None,None)
    f.pose(loc=loc,yaw=yaw,sit=sit,lean=.10+.01*s(.8,0),head=(head[0]+.05*s(.5,0),head[1]+n,head[2]+.03*s(.6,1)),hands=H,hk=('relax','relax'),palm=((.2,.2,-1),(-.2,.2,-1)) if rest and sit is not None else (None,None),breath=s(1.5,0),**k)
def table(loc,w=3.2,d=1.2): bx((loc[0],loc[1],.735),(w,d,.045),M('wal'),None,.012);[bx((loc[0]+x*w*.32,loc[1],.36),(.10,d*.6,.72),M('char'),None,.006) for x in(-1,1)];bx((loc[0],loc[1],.710),(w+.004,d+.004,.008),M('gold'),None,.002)
def cup(loc): cyl((loc[0],loc[1],loc[2]+.045),.036,.09,M('cupm','#e9e2d3',rough=.3),None,.041)
def papers(c,n=6,seed=0,z=.754,sp=.4):
    r=np.random.default_rng(seed)
    for i in range(n): bx((c[0]+r.uniform(-sp,sp),c[1]+r.uniform(-.16,.16),z+.0015*i),(.21,.297,.0012),M('paper'),None,0,rz=r.uniform(-.5,.5))
R={}
def shot(f): R[f.__name__]=f;return f
# ---------------- hook / value
@shot
def h_office(s,cam):
    office('night');desk((0,0,0));laptop((0,-.05,.753),math.pi,scr('dash'));lamp((.62,.12,.753),14);chair((0,.64,0),0);cup((-.50,-.05,.753));d=Fig('daniel');lights('night');area((0,-.30,.98),(0,.5,1.35),5,.3,(.95,.86,.72))
    def a(u,t): typing(d,t);aim(cam,L((-1.15,-2.65,1.42),(-.62,-1.85,1.36),ease(u)),L((.10,.4,1.10),(.02,.45,1.20),u),38,(0,.42,1.35),2.8)
    return a
@shot
def h_meeting(s,cam):
    office('night',3);table((0,.8));lights('night',(0,.8,1.1));P=[Fig(n) for n in('maya','elena','leo','anna')];[chair((x,y,0),rz) for x,y,rz in((-.75,1.72,0),(.75,1.72,0),(-1.95,.8,math.pi/2),(1.95,.8,-math.pi/2))];papers((0,.8),5);laptop((.8,1.12,.76),math.pi);area((0,.8,3.0),(0,.8,.7),60,1.6,(1,.82,.6))
    for x in np.linspace(-3,3,4): bx((x,-1.0,1.6),(.04,.06,3.2),M('char'),None,.003)
    def a(u,t):
        talk(P[0],t,(-.75,1.66,0),.25,.46,.8,z=.98);listen(P[1],t,(.75,1.66,0),-.45);listen(P[2],t,(-1.90,.8,0),math.pi/2,ph=2);listen(P[3],t,(1.90,.8,0),-math.pi/2,ph=4)
        aim(cam,L((-1.9,-3.3,1.62),(-.7,-3.1,1.55),u),L((-.15,1.0,1.02),(.05,1.0,1.02),u),34,(0,1.2,1.1),3.5)
    return a
@shot
def h_apartment(s,cam):
    office('dawn',5);sofa((-2.1,1.9,0),.0);desk((.6,.2,0),1.5,.7);laptop((.6,.12,.753),math.pi,scr('flow'));lamp((1.15,.3,.753),10);chair((.6,.84,0));bx((-.6,.6,.005),(5,3.4,.012),M('rug'),None,.004);d=Fig('daniel');lights('night',(.6,.5,1.2));sun((-.6,-1,-.35),2.0,(1,.66,.36),.03)
    def a(u,t): typing(d,t,(.6,.80,0),y=-.52);aim(cam,L((-1.5,-2.6,1.5),(-.5,-2.75,1.45),u),L((.2,.8,1.05),(.45,.8,1.08),u),32,(.6,.6,1.3),3.2)
    return a
def _hand_scene(s,cam,who='daniel'):
    world(*NIGHT);room(7,6,3,-3);desk((0,0,0),2.0,.95);area((-1.1,.5,1.7),(0,-.05,.75),20,.5,(1,.88,.74));area((1.0,-1.2,1.5),(0,0,.75),10,.8,(.8,.88,1));return Fig(who)
@shot
def h_notebook(s,cam):
    d=_hand_scene(s,cam);bx((.02,-.05,.763),(.30,.215,.018),M('lea'),None,.006);[bx((x,-.05,.775),(.142,.205,.008),M('paper'),None,.003) for x in(-.053,.093)];lamp((-.62,.25,.753),7);ink=M('ink','#17130f',rough=.5);pen=empty('pen');tube_obj('pb',np.array([(0,0,.012),(0,0,.03),(0,0,.14),(0,0,.145)]),np.array([.0012,.0052,.0058,.003]),M('blk'),pen,14,up=(1,0,0));tube_obj('pg',np.array([(0,0,.052),(0,0,.060)]),.0064,M('gold'),pen,14,up=(1,0,0))
    LN=[]
    for k in range(6):
        n=200;x=np.linspace(-.115,-.115+.118*(.95,.7,.9,.55,.85,.6)[k],n);yy=.022-.024*k-.028+.0032*np.sin(x*900+3*np.sin(x*260+k))+.0022*np.sin(x*390+2*k);LN.append(np.stack([x+.0022*np.cos(x*900+3*np.sin(x*260+k)),yy,np.full(n,.7796)],-1))
    O=[mesh_obj('ln',np.zeros((200*6+2,3)),tube_faces(200,6),ink) for _ in LN]
    def a(u,t):
        K_=1.4+u*2.2
        for i,o in enumerate(O): q=float(np.clip(K_-i,0,1));P=LN[i][np.clip((np.linspace(0,q,200)*199),0,199).astype(int)];set_co(o,tube_verts(P+np.arange(200)[:,None]*1e-7,np.where(np.sin(np.linspace(0,q,200)*(17+3*i)+i)>-.86,.00055,1e-5) if q>0 else 1e-6,6,up=(0,0,1)))
        i=min(int(K_),5);q=K_-i;tip=LN[i][int(np.clip(q,0,1)*199)];pen.location=tip;pen.rotation_euler=(.62,.45,0)
        w=tip+np.array((.056,-.122,.078));d.pose(loc=(-.02,-.70,-.02),yaw=math.pi,sit=.46,lean=.20,head=(0,.45,0),hands=(w,(-.20,-.12,.785)),hk=('pen','relax'),palm=((-.75,.1,-.6),(0,.0,-1)),world_hands=True)
        aim(cam,L((-.34,.42,1.10),(-.20,.36,1.05),ease(u)),L((-.02,-.03,.785),(-.045,-.045,.78),u),55,tip,2.4)
    return a
@shot
def h_doors(s,cam):
    world('#0c0d10','#1b1712',.5);bx((0,6,-.03),(6,22,.06),M('floor'),None,0);[bx((q*1.75,6,1.7),(.2,22,3.4),M('wall'),None,0) for q in(-1,1)];bx((0,6,3.4),(4,22,.1),M('ceil','#1d1c1c',rough=.9),None,0);D=[]
    for i in range(6):
        for q in(-1,1):
            y=-1+2.3*i;bx((q*1.66,y,1.12),(.06,1.12,2.26),M('gold'),None,.004);bx((q*1.64,y,1.10),(.05,1.0,2.16),glow('dl','#ffce85',1.5),None,0);h=empty('hg',None,(q*1.60,y+.5,0));bx((0,-.5,1.10),(.045,.99,2.14),M('wal'),h,.006);D.append((h,q,i))
    p=bx((0,16.4,1.5),(2.2,.05,3),glow('end','#ffd894',2.2),None,0);area((0,-2,2.8),(0,3,1),30,1.5);d=Fig('daniel')
    def a(u,t):
        for h,q,i in D: h.rotation_euler=(0,0,-q*1.25*ease(float(np.clip((u*2.0-.18*i),0,1))))
        walkf(d,t,(0,1.6+t*.75,0),math.pi);aim(cam,L((0,-2.6,1.45),(0,-1.0,1.5),u),(0,5.5,1.25),30,(0,3,1.3),3.5)
    return a
def walkf(f,t,loc,yaw,sp=.95,look=(0,0,0),**k):
    ph=t*sp;F=[]
    for i in(0,1):
        q=(ph+.5*i)%1;x=(-1,1)[i]*.085
        if q<.58: y=-.31+.62*q/.58;z=0;p=0. if q<.45 else .35*(q-.45)/.13
        else: v=(q-.58)/.42;y=.31-.62*(v*v*(3-2*v));z=.10*math.sin(math.pi*v);p=.45*math.sin(math.pi*v)*(1-v)*2-.22*v*math.sin(math.pi*v)*2
        F.append((x,y,z,p))
    c=math.cos(2*math.pi*ph);H=[(-.20,-.02+.17*c,.93),(.20,-.02-.17*c,.93)];f.pose(loc=(loc[0],loc[1],loc[2]+.012*math.cos(4*math.pi*ph)-.012),yaw=yaw,crouch=.018,lean=.05,twist=.06*c,head=look,hands=k.pop('hands',H),feet=F,**k)
@shot
def h_window(s,cam):
    office('dawn',7);d=Fig('daniel');lights('night',(0,1.8,1.2));sun((-.35,-1,-.20),2.8,(1,.64,.34),.03);desk((-1.6,.6,0));laptop((-1.6,.5,.753),math.pi)
    def a(u,t): d.pose(loc=(.35,2.1,0),yaw=math.pi+.12,head=(.10*math.sin(t*.4),-.03,0),breath=math.sin(t*1.4),side=.02*math.sin(t*.5));aim(cam,L((-.6,-2.2,1.55),(-.1,-.7,1.6),ease(u)),L((.2,2.5,1.35),(.3,2.5,1.5),u),32,(.35,2.1,1.5),3.5)
    return a
@shot
def v_scroll(s,cam):
    office('cold',9,False,True);sofa((0,1.0,0));bx((0,.2,.005),(4,3,.012),M('rug'),None,.004);l=Fig('leo');lights('cold',(0,1.0,1.0));ph=empty('ph');bx((0,0,0),(.075,.009,.155),M('blk'),ph,.004);q=quad(.068,.146,scr('feed',2.6),ph,(0,-.0052,0));gl=point((0,.35,1.02),3.2,(.62,.76,1),.05)
    def a(u,t):
        h=np.array((-.05,.62,.93));l.pose(loc=(0,1.12,0),sit=.42,lean=-.10,side=.05,head=(.10,.58,.06),hands=((-.12,-.36,1.00),(.22,-.30,.60)),hk=('hold','relax'),palm=((.2,1,.3),(0,0,-1)),feet=((-.20,-.62,0,0),(.24,-.52,0,0)),breath=math.sin(t*1.1));ph.location=(-.115,.665,1.085);ph.rotation_euler=(-.60,0,math.pi);ph.rotation_euler=(.60,0,math.pi);q.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.3+.5*math.sin(t*5)*math.sin(t*2.3);gl.data.energy=3+1.2*math.sin(t*5)*math.sin(t*2.3)
        aim(cam,L((-.98,1.62,1.52),(-.80,1.52,1.48),ease(u)),L((-.02,.66,1.08),(-.06,.64,1.08),u),36,(-.1,.66,1.08),2.8)
    return a
@shot
def v_build(s,cam):
    office('day',2);desk((0,0,0));laptop((0,-.05,.753),math.pi,scr('flow'));chair((0,.64,0));papers((-.5,.0),3,2,sp=.12);plant((-1.6,1.9,0),1.3,3);d=Fig('daniel');lights('day')
    def a(u,t): typing(d,t,head=(.0,.26,0));aim(cam,L((1.3,-2.3,1.45),(.85,-1.75,1.40),ease(u)),(0,.4,1.12),38,(0,.42,1.35),3.2)
    return a
# ---------------- 1 communication
@shot
def s1_present(s,cam):
    office('day',4,False);table((0,.4),3.4,1.25);m=Fig('maya');P=[Fig(n) for n in('elena','leo','anna','tom')];lights('day',(0,.8,1.1));mo=bx((0,2.55,1.72),(2.0,.05,1.15),M('blk'),None,.01);q=quad(1.92,1.08,scr('pitch',1.5));q.location=(0,2.518,1.72)
    for x,y,r_ in((-.95,-.52,math.pi),(.95,-.52,math.pi),(-2.05,.4,math.pi/2),(2.05,.4,-math.pi/2)): chair((x,y,0),r_)
    def a(u,t):
        talk(m,t,(-.55,1.75,0),.22,None,1.25);listen(P[0],t,(-.95,-.46,0),math.pi+.25,head=(.0,.0,0));listen(P[1],t,(.95,-.46,0),math.pi-.45,ph=1);listen(P[2],t,(-2.0,.4,0),math.pi/2+.4,ph=2);listen(P[3],t,(2.0,.4,0),-math.pi/2-.4,ph=3);aim(cam,L((1.7,-2.7,1.75),(.6,-2.95,1.68),u),(-.15,1.2,1.15),33,(-.5,1.7,1.4),3.5)
    return a
@shot
def s1_negotiate(s,cam):
    office('night',6);desk((0,.4,0),1.3,1.0,math.pi/2);e=Fig('elena');l=Fig('leo');chair((-.98,.4,0),math.pi/2);chair((.98,.4,0),-math.pi/2);papers((0,.4),3,1,sp=.1);lamp((0,.95,.753),9);lights('night',(0,.4,1.1));area((0,.4,2.9),(0,.4,.7),40,1.2,(1,.8,.55))
    def a(u,t): listen(e,t,(-.92,.4,0),math.pi/2,nod=.09);talk(l,t,(.92,.4,0),-math.pi/2,.46,.8,z=.95);aim(cam,L((-.3,-2.7,1.35),(.25,-2.35,1.32),ease(u)),(0,.4,1.08),36,(0,.4,1.2),3.2)
    return a
@shot
def s1_freelance(s,cam):
    office('day',8);desk((0,0,0),1.6,.75);monitor((0,-.16,.753),math.pi,scr('call',1.4),.62,.36);chair((0,.64,0));cup((.5,0,.753));plant((1.8,1.6,0),1.4,2);d=Fig('daniel');lights('day')
    def a(u,t): talk(d,t,(0,.60,0),0,.46,.7,z=.98,base=(-.20,-.26));aim(cam,L((1.55,-.95,1.42),(1.35,-.70,1.40),u),(0,.42,1.20),36,(0,.5,1.35),2.6)
    return a
def shop(mode='day'):
    world(*(DAY if mode=='day' else NIGHT));room(7,6,3.1,-3);[shelf((x,2.78,0),1.9,2.5,5,i,True,fill=.93) for i,x in enumerate((-2.1,0,2.1))];bx((0,.7,.52),(2.6,.62,1.04),M('wal'),None,.01);bx((0,.68,1.055),(2.72,.74,.035),M('stone'),None,.006);[cyl((x,.6,2.35),.13,.16,M('shd','#1b1a19',rough=.4),None,.05) for x in(-.8,.8)];[(uv_sphere('b',.045,glow('bulb','#ffd9a0',14),None,(x,.6,2.27),12,8),point((x,.6,2.2),22 if mode=='day' else 14)) for x in(-.8,.8)]
    area((-2.6,-2.2,2.6),(0,1,1.1),170 if mode=='day' else 34,1.6,(1,.88,.72));area((2.6,-1.4,2.2),(0,1,1.2),85 if mode=='day' else 26,1.0,(1,.72,.45))
@shot
def s1_shop(s,cam):
    shop();o=Fig('tom');c=Fig('anna');bx((.25,.62,1.14),(.26,.2,.14),M('bxx9','#a9875c',rough=.9),None,.004)
    def a(u,t): talk(o,t,(.1,1.30,0),-.25,None,.7,z=1.20);listen(c,t,(-.35,-.05,0),math.pi-.35,None);aim(cam,L((1.9,-1.75,1.55),(1.45,-1.95,1.52),u),(-.05,.8,1.25),36,(.1,1.2,1.45),3.2)
    return a
@shot
def s1_employee(s,cam):
    office('dawn',11);a_=Fig('anna');e=Fig('elena');lights('night',(0,1.5,1.3));sun((-.5,-1,-.25),2.4,(1,.66,.36),.03)
    def a(u,t): talk(a_,t,(-.48,1.5,0),.95,None,1.);listen(e,t,(.48,1.55,0),-.95,None,nod=.10);aim(cam,L((-.7,-1.5,1.50),(-.1,-1.45,1.48),u),(0,1.6,1.28),36,(0,1.45,1.5),3)
    return a
@shot
def s1_shake(s,cam):
    office('dawn',12);m=Fig('maya');l=Fig('leo');lights('night',(0,1.2,1.2));sun((-.3,-1,-.22),3.0,(1,.66,.36),.03)
    def a(u,t):
        z=1.02+.022*math.sin(t*5)*math.exp(-t*.7);m.pose(loc=(-.52,1.2,0),yaw=math.pi/2-.12,lean=.08,head=(0,.02,.03),hands=((.02,1.17,z),None),hk=('hold','relax'),palm=((0,-1,.0),None),breath=math.sin(t),world_hands=False) if False else None
        def P(f,x,y,s_): 
            f.pose(loc=(x,1.2,0),yaw=y,lean=.07,head=(0,.02+.02*math.sin(t*2),0),hands=((-.05,-.475,z),None),hk=('hold','relax'),palm=((.95,.1,.1),None),breath=math.sin(t*1.5+s_))
        P(m,-.50,math.pi/2,0);P(l,.50,-math.pi/2,1);aim(cam,L((-.5,-1.35,1.32),(.1,-1.05,1.28),ease(u)),(0,1.2,1.20),38,(0,1.2,1.2),2.8)
    return a
# ---------------- 2 AI
@shot
def s2_ai(s,cam):
    office('night',13,back=True);desk((0,0,0));monitor((-.12,-.12,.753),math.pi-.12,scr('chat',1.5));lamp((.62,.1,.753),10);chair((0,.70,0));e=Fig('daniel');lights('night');area((-.1,-.05,1.2),(0,.6,1.35),4,.4,(1,.86,.66))
    def a(u,t): typing(e,t,(0,.68,0),y=-.50,z=.80,head=(-.02,.12,0));aim(cam,L((-.55,1.75,1.62),(-.40,1.45,1.55),u),L((-.05,-.1,1.12),(-.08,-.1,1.13),u),34,(-.1,-.1,1.15),3)
    return a
@shot
def s2_late(s,cam):
    shop('night');o=Fig('tom');r=np.random.default_rng(2);[bx((r.uniform(-1.0,1.0),.66+r.uniform(-.2,.2),1.074+.0016*i),(.21,.297,.0012),M('paper'),None,0,rz=r.uniform(-1,1)) for i in range(26)];[bx((x,.72,1.075+h/2),(.23,.31,h),M('paper'),None,.002,rz=.1) for x,h in((-.75,.16),(-.48,.09),(.80,.20))];lamp((.45,.80,1.072),7)
    def a(u,t): k=.5+.5*math.sin(t*1.2);o.pose(loc=(0,1.24,0),lean=.20,head=(.05*math.sin(t*.6),.42,.08),hands=((-.055,-.17,1.50+.008*k),(.20,-.42,1.12)),hk=('relax','relax'),palm=((.3,1,0),(0,0,-1)),pole=((-.9,-.3,-.8),None),breath=math.sin(t*1.2));aim(cam,L((-1.25,-1.65,1.62),(-.95,-1.30,1.58),ease(u)),(.05,1.0,1.28),38,(0,1.1,1.5),2.8)
    return a
@shot
def s2_review(s,cam):
    d=_hand_scene(s,cam,'elena');lamp((-.65,.22,.753),7);bx((0,-.04,.7560),(.25,.34,.002),M('paper'),None,.0005);g=M('txt','#8d8576',rough=.9);LX=[]
    for i in range(12): w=(.19,.17,.185,.12)[i%4];bx((-.098+w/2,.105-.024*i,.7576),(w,.0045,.0004),g,None,0)
    red=mat('red','#b98a2e',rough=.5);o=mesh_obj('st',np.zeros((40*6+2,3)),tube_faces(40,6),red);pen=empty('pen');tube_obj('pb',np.array([(0,0,.0),(0,0,.018),(0,0,.17),(0,0,.172)]),np.array([.0006,.004,.0042,.003]),M('gold'),pen,10,up=(1,0,0))
    def a(u,t):
        q=float(np.clip((u-.18)/.38,0,1));x0,x1=-.10,.07;y=.105-.024*4;P=np.stack([np.linspace(x0,x0+(x1-x0)*max(q,.001),40),y+.0022*np.sin(np.linspace(0,14*q,40)),np.full(40,.7584)],-1);set_co(o,tube_verts(P,.0011 if q>0 else 1e-6,6,up=(0,0,1)));tip=P[-1]+np.array((0,0,.03*(1-q)*(u<.18)+.02*(q>=1)*min((u-.56)*6,1)));pen.location=tip;pen.rotation_euler=(.62,.45,0)
        d.pose(loc=(-.02,-.70,-.02),yaw=math.pi,sit=.46,lean=.20,head=(0,.45,0),hands=(tip+(.050,-.092,.052),(-.22,-.10,.785)),hk=('pen','relax'),palm=((-.75,.1,-.6),(0,0,-1)),world_hands=True);aim(cam,L((-.32,.46,1.16),(-.20,.40,1.12),ease(u)),(-.01,.0,.77),52,(tip[0],tip[1],.77),2.6)
    return a
@shot
def s2_solve(s,cam):
    shop();o=Fig('tom');d=Fig('daniel');laptop((0,.62,1.073),math.pi*.0+math.pi,scr('table',1.4))
    def a(u,t): listen(o,t,(-.33,1.25,0),.18,None,nod=.11,head=(.15,.30,0));d.pose(loc=(.34,1.25,0),yaw=-.25,lean=.13,head=(-.1,.30,0),hands=((-.20,-.50+.01*math.sin(t*2),1.22+.012*math.sin(t*3)),(.18,-.42,1.12)),hk=('point','relax'),palm=((.2,.2,-1),(0,0,-1)),breath=math.sin(t*1.4));aim(cam,L((-1.5,-1.55,1.62),(-.9,-1.75,1.58),u),(0,1.0,1.25),36,(0,1.1,1.4),3)
    return a
# ---------------- 3 data
@shot
def s3_charts(s,cam):
    office('night',14,back=True);desk((0,0,0),1.9,.8);monitor((-.38,-.10,.753),math.pi-.2,scr('dash',1.5));monitor((.42,-.10,.753),math.pi+.2,scr('bars',1.5));chair((0,.74,0));e=Fig('elena');lights('night');area((0,.0,1.25),(0,.7,1.35),5,.5,(1,.86,.66))
    def a(u,t): listen(e,t,(0,.70,0),0,.46,head=(.22*math.sin(t*.7),.10,0),table=.80);aim(cam,L((1.5,1.7,1.66),(.75,1.75,1.62),u),(0,-.05,1.12),33,(0,.0,1.15),3.2)
    return a
@shot
def s3_ware(s,cam):
    world('#101114','#221d17',.6);bx((0,6,-.03),(8,24,.06),M('floor'),None,0);[shelf((q*1.55,1.0+2.45*i,0),2.4,2.9,5,i+7*(q>0),True,rz=-q*math.pi/2+math.pi*0,fill=(.95 if (i+q)%3 else .5)) for i in range(5) for q in(-1,1)];[(bx((0,y,3.3),(.10,1.7,.04),glow('strip','#ffdcaa',9),None,0),area((0,y,3.2),(0,y,0),95,.5,(1,.88,.70),1.7)) for y in(0,3.2,6.4,9.6)];area((-.5,-2.5,2.0),(0,5,1.3),260,.9,(1,.90,.76));o=Fig('tom');tb=empty('tb');bx((0,0,0),(.26,.012,.18),M('blk'),tb,.004)
    def a(u,t): walkf(o,t,(.1,6.6-t*.62,0),0,.78,(.45*math.sin(t*.8),.12,0));aim(cam,L((-.35,-3.4,1.55),(-.10,-2.4,1.5),u),(0,5,1.25),32,(.1,5.2-t*.5,1.3),3.5)
    return a
@shot
def s3_team(s,cam):
    office('dawn',15,False);table((0,.8),3.0,1.2);P=[Fig(n) for n in('elena','daniel','maya','leo')];lights('night',(0,.8,1.1));[chair((x,1.72,0)) for x in(-.7,.7)];chair((-1.85,.8,0),math.pi/2);chair((1.85,.8,0),-math.pi/2);area((0,.8,3.0),(0,.8,.7),55,1.6,(1,.82,.6));sh=quad(.56,.40,scr('bars',.35));sh.location=(0,.62,.764);sh.rotation_euler=(-math.pi/2,0,0);sun((-.4,-1,-.25),2.0,(1,.66,.36),.03)
    def a(u,t): P[0].pose(loc=(-.45,1.45,0),yaw=.2,lean=.36,head=(.1*math.sin(t*.9),.0,0),hands=((.18+.05*math.sin(t*.9),-.62,.84),(.26,-.33,.80)),hk=('point','relax'),palm=((0,0,-1),(0,0,-1)),breath=math.sin(t));listen(P[1],t,(.7,1.66,0),-.35,ph=1,head=(-.2,.15,0));listen(P[2],t,(-1.80,.8,0),math.pi/2-.1,ph=2,head=(0,.15,0));listen(P[3],t,(1.80,.8,0),-math.pi/2+.1,ph=3,head=(0,.15,0));aim(cam,L((-1.3,-2.3,1.75),(-.2,-2.45,1.68),u),(0,1.0,1.02),34,(0,1.2,1.2),3.5)
    return a
# ---------------- 4 content
def studio():
    world('#0b0c0f','#1a1613',.4);room(8,7,3.2,-3.5);[bx((x,3.42,1.6),(.28,.05,2.9),M('wal'),None,.004) for x in np.arange(-3.6,3.7,.36)];bx((0,3.35,2.5),(5,.02,.02),glow('led2','#ffc477',7),None,0);area((-2.4,-1.6,2.6),(0,.6,1.2),120,.9,(1,.89,.76));area((2.4,1.8,2.3),(0,.6,1.3),70,.6,(1,.72,.45));area((0,-3,1.4),(0,.6,1.2),30,2,(.65,.76,1))
def mic(loc,rz=0): e=empty('mic',None,loc);e.rotation_euler=(0,0,rz);cyl((0,0,.01),.07,.02,M('char'),e);tube_obj('ar',spline([(0,0,.02),(0,0,.22),(0,.05,.30),(0,.12,.30)],14),.006,M('gold'),e,8);o=tube_obj('mc',np.array([(0,.10,.30),(0,.11,.30),(0,.24,.30),(0,.25,.30)]),np.array([.022,.028,.028,.018]),M('blk'),e,20,up=(1,0,0));return e
@shot
def s4_edit(s,cam):
    studio();desk((0,0,0),1.9,.8);monitor((-.05,-.1,.753),math.pi,scr('nle',1.7),.95,.53);chair((0,.74,0));m=Fig('maya');[bx((x,-.18,.88),(.15,.18,.25),M('blk'),None,.01) for x in(-.75,.70)];area((0,-.05,1.2),(0,.7,1.4),5,.5,(1,.84,.62))
    def a(u,t): typing(m,t,(0,.72,0),y=-.52,head=(.05,.10,0));aim(cam,L((-1.1,1.85,1.70),(-.55,1.75,1.62),u),(0,-.1,1.12),33,(0,.0,1.2),3.2)
    return a
@shot
def s4_lens(s,cam):
    studio();c=empty('cam3',None,(0,0,1.2));b=M('blk');bx((0,.13,0),(.15,.22,.16),M('coal'),c,.012);bx((0,.10,.11),(.05,.16,.02),M('char'),c,.004);tube_obj('ln',np.array([(0,.02,0),(0,-.0,0),(0,-.10,0),(0,-.16,0),(0,-.165,0)]),np.array([.052,.058,.060,.066,.066]),b,c,64,caps=False,up=(1,0,0));[tube_obj('rg',np.array([(0,y,0),(0,y-.012,0)]),.0615,M('gold') if i==1 else M('coal'),c,64,caps=False,up=(1,0,0)) for i,y in enumerate((-.03,-.075,-.11))]
    g=mat('len','#080a12',rough=.03,spec=1.,coat=1.);uv_sphere('gl',1,g,c,(0,-.128,0),48,32,(.055,.022,.055));[tube_obj('in',np.stack([r_*np.sin(q:=np.linspace(0,2*np.pi,48)),-.150+0*q,r_*np.cos(q)],-1),.0018,M('gold'),c,6,caps=False) for r_ in(.058,)];bx((0,.05,.62),(.5,.5,1.0),M('char'),None,.02);A=area((-.6,-1.0,1.7),(0,-.1,1.2),7,.22,(1,.74,.42));area((.8,-.8,1.3),(0,0,1.2),4,.12,(.7,.82,1),.9)
    def a(u,t): A.location=(-.9+1.6*u,-1.0,1.75);A.rotation_euler=(Vector((0,-.1,1.2))-A.location).to_track_quat('-Z','Y').to_euler();aim(cam,L((-.42,-.62,1.30),(.10,-.58,1.24),ease(u)),(0,-.06,1.2),55,(0,-.14,1.2),2.8)
    return a
@shot
def s4_pod(s,cam):
    studio();table((0,.6),1.5,.9);[mic((x,.42,.758),q) for x,q in((-.42,.9),(.42,-.9))];chair((-.95,.8,0),math.pi/2-.5);chair((.95,.8,0),-math.pi/2+.5);a_=Fig('anna');d=Fig('daniel');cup((0,.5,.758))
    def a(u,t): talk(a_,t,(-.92,.8,0),math.pi/2-.55,.46,.8,z=.98);listen(d,t,(.92,.8,0),-math.pi/2+.55,nod=.09);aim(cam,L((-.6,-2.15,1.35),(.15,-2.05,1.32),u),(0,.7,1.10),37,(0,.7,1.3),2.8)
    return a
@shot
def s4_film(s,cam):
    shop();o=Fig('tom');m=Fig('maya');c=empty('rig',None,(-.85,-.75,1.42));c.rotation_euler=(0,0,math.pi-.32);bx((0,.05,0),(.12,.22,.13),M('blk'),c,.01);tube_obj('l',np.array([(0,-.06,0),(0,-.17,0)]),.045,M('coal'),c,32,up=(1,0,0));q=quad(.20,.12,scr('call',1.6),c,(.0,.17,.13));q.rotation_euler=(0,0,math.pi);[tube_obj('tr',np.linspace((-.85,-.75,1.36),(-.85+.38*math.sin(k),-.75+.38*math.cos(k),0),4),.014,M('char'),None,8) for k in(.3,2.4,4.5)]
    def a(u,t): talk(o,t,(.25,1.3,0),-.25,None,1.,z=1.22);m.pose(loc=(-1.25,-1.15,0),yaw=math.pi-.35,lean=.08,head=(.1,.10,0),hands=((.03,-.36,1.36),None),hk=('hold','relax'),breath=math.sin(t));aim(cam,L((.55,-2.95,1.62),(.15,-3.05,1.60),u),(-.25,.6,1.25),33,(.25,1.2,1.4),3.2)
    return a
@shot
def s4_write(s,cam):
    office('day',16);desk((0,0,0));bx((0,-.08,.757),(.24,.32,.006),M('paper'),None,.001);papers((-.5,.02),4,3,sp=.1);cup((.45,0,.753));chair((0,.66,0));d=Fig('maya');lights('day');pn=empty('pen');tube_obj('pb',np.array([(0,0,.0),(0,0,.018),(0,0,.15)]),np.array([.0008,.005,.005]),M('gold'),pn,10,up=(1,0,0))
    def a(u,t):
        tip=np.array((-.06+.05*((t*.35)%1)+.004*math.sin(t*11),-.06-.02*int(t*.35),.762));pn.location=tip;pn.rotation_euler=(-.62,-.45,0);d.pose(loc=(0,.62,0),sit=.46,lean=.26,head=(-.05,.42,.05),hands=(tip+(-.050,.092,.052),(.20,.12,.785)),hk=('pen','relax'),palm=((.75,-.1,-.6),(0,0,-1)),world_hands=True,breath=math.sin(t*1.4));aim(cam,L((-1.05,-1.75,1.45),(-.7,-1.45,1.42),ease(u)),(0,.35,1.08),40,(0,.4,1.3),2.8)
    return a
# ---------------- 5 finance
@shot
def s5_budget(s,cam):
    office('dawn',17);desk((0,0,0));laptop((.34,-.02,.753),math.pi+.25,scr('budget'));papers((-.35,-.02),5,4,sp=.16);bx((-.02,-.12,.762),(.09,.15,.014),M('char'),None,.004);[bx((-.02+(i%4-1.5)*.018,-.148+(i//4)*.018,.771),(.013,.013,.005),M('cream') if i%5 else M('gold'),None,.001) for i in range(16)];lamp((-.68,.14,.753),9);chair((0,.66,0));d=Fig('daniel');lights('night');sun((-.5,-1,-.3),1.8,(1,.66,.36),.03)
    def a(u,t): p=.02*abs(math.sin(t*3.2))*(math.sin(t*.8)>-.3);d.pose(loc=(0,.62,0),sit=.46,lean=.24,head=(.04+.12*math.sin(t*.5),.42,0),hands=((-.035,-.68,.875+p),(.24,-.52,.80)),hk=('point','relax'),palm=((0,.3,-1),(0,0,-1)),breath=math.sin(t*1.3));aim(cam,L((-1.1,-2.0,1.50),(-.72,-1.62,1.44),ease(u)),(.02,.3,1.05),40,(0,.4,1.3),2.8)
    return a
@shot
def s5_book(s,cam):
    office('night',18);shelf((1.6,2.6,0),1.9,2.7,5,4);bx((0,.6,.005),(3.6,2.8,.012),M('rug'),None,.004);sofa((0,1.15,0));lamp((1.35,1.25,.60),16);bx((1.35,1.25,.30),(.42,.42,.58),M('wal'),None,.01);e=Fig('elena');lights('night',(0,1.1,1.1));b=empty('book');cv=M('cov','#5b2f24',rough=.6)
    for q in(-1,1): o=bx((q*.075,0,0),(.15,.012,.215),cv,b,.002,);o.rotation_euler=(0,0,q*.28);o=bx((q*.072,-.012,0),(.138,.014,.202),M('paper'),b,.002);o.rotation_euler=(0,0,q*.28)
    def a(u,t): e.pose(loc=(0,1.22,0),sit=.43,lean=-.02,head=(.02+.06*math.sin(t*.8),.44,0),hands=((-.135,-.33,.93),(.135,-.33,.93)),hk=('hold','hold'),palm=((.9,.1,.5),(-.9,.1,.5)),breath=math.sin(t*1.2));b.location=(0,1.22-.40,.99);b.rotation_euler=(-.75,0,math.pi);aim(cam,L((-1.5,-1.55,1.28),(-1.05,-1.35,1.25),u),(.1,1.0,.98),38,(0,1.0,1.2),2.8)
    return a
@shot
def s5_jar(s,cam):
    world(*DAWN);city(night=False,seed=20,lit=.05,haze='#d9a06a',hz=.9);bx((0,0,.98),(3,.5,.05),M('wal'),None,.01);window_wall(.28,3.4,2.2,2,z0=.95);g=_m['glass'];gl=mat('jar','#ffffff',rough=.03,trans=1,spec=.5);tube_obj('jar',np.array([(0,0,1.008),(0,0,1.012),(0,0,1.02),(0,0,1.15),(0,0,1.17),(0,0,1.19)]),np.array([.045,.058,.062,.062,.052,.054]),g,None,48,caps=False,up=(1,0,.001));cyl((0,0,1.010),.056,.006,g);sun((-.45,-1,-.38),4.,(1,.70,.40),.03);area((-1.2,-1.4,1.8),(0,0,1.1),22,.6,(1,.8,.55));area((1.2,-1.2,1.4),(0,0,1.1),8,.8,(.8,.88,1));r=np.random.default_rng(3);cn=[]
    def coin(): o=cyl((0,0,0),.0165,.0028,M('gold'),None,seg=36);return o
    for i in range(34): o=coin();q=r.uniform(0,.040);k=r.uniform(0,6.28);o.location=(q*math.cos(k),q*math.sin(k),1.017+.0019*i);o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),0)
    F=[(coin(),t0,r.uniform(-.02,.02),r.uniform(-.02,.02)) for t0 in(.6,1.7,2.8,3.9,5.0)]
    def a(u,t):
        for i,(o,t0,x,y) in enumerate(F): d=t-t0;z=1.42-2.2*max(d,0)**2;zz=1.084+.004*i;o.location=(x,y,max(z,zz) if d>0 else 3);o.rotation_euler=((d*9 if z>zz else .2),.15*i,0)
        aim(cam,L((-.34,-.72,1.24),(-.16,-.66,1.20),ease(u)),(0,0,1.10),52,(0,-.03,1.1),3.2)
    return a
@shot
def s5_home(s,cam):
    office('night',21);desk((.9,.6,0),1.5,.7);laptop((.9,.5,.753),math.pi);chair((.9,1.22,0),.4);sofa((-1.6,1.6,0),.35);bx((-.5,.6,.005),(4.6,3,.012),M('rug'),None,.004);l=lamp((1.45,.7,.753),0.1);lights('night',(0,1,1));sm_=_m['shade'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];pt=[c for c in l.children if c.type=='LIGHT'][0];area((-.4,-1.6,2.5),(1.8,1,1.3),130,1.2,(1,.90,.78));e=Fig('elena')
    def a(u,t): k=float(np.clip((t-1.0)/.5,0,1));sm_.default_value=.05+1.9*k;pt.data.energy=.1+22*k;e.pose(loc=(1.98,1.02,0),yaw=-1.05,lean=.12,head=(.1,.3*(1-.5*k),0),hands=(None,L((.12,-.40,1.16),(.20,-.12,.95),ease(float(np.clip((t-1.3)/.9,0,1))))),hk=('relax','relax'),breath=math.sin(t*1.2));aim(cam,L((-.7,-2.3,1.52),(-.2,-2.15,1.50),u),(1.05,1.0,1.08),34,(1.6,1,1.1),3.2)
    return a
# ---------------- combine / final
@shot
def c_interview(s,cam):
    shop();o=Fig('tom');d=Fig('daniel');nb=empty('nb');bx((0,0,0),(.15,.012,.21),M('lea'),nb,.003);bx((0,.009,0),(.138,.006,.196),M('paper'),nb,.001)
    def a(u,t): talk(o,t,(.30,1.28,0),-.35,None,.9,z=1.2);d.pose(loc=(-.42,.02,0),yaw=math.pi-.55,lean=.06,head=(.05,.16+.1*max(math.sin(t*1.1),0),0),hands=((-.10+.01*math.sin(t*8),-.30,1.14),(.09,-.30,1.10)),hk=('pen','hold'),palm=((.5,.2,-1),(-.3,.3,1)),breath=math.sin(t*1.3));aim(cam,L((2.15,-1.05,1.58),(1.80,-1.35,1.55),u),(-.05,.72,1.25),36,(.2,1.2,1.4),3.2)
    return a
@shot
def c_client(s,cam):
    office('day',22,False);table((0,.4),2.6,1.1);d=Fig('daniel');P=[Fig('tom'),Fig('maya')];lights('day',(0,.8,1.1));bx((0,2.55,1.72),(2.0,.05,1.15),M('blk'),None,.01);q=quad(1.92,1.08,scr('flow',1.4));q.location=(0,2.518,1.72);[chair((x,-.45,0),math.pi) for x in(-.62,.62)]
    def a(u,t): talk(d,t,(.62,1.7,0),-.25,None,1.2);listen(P[0],t,(-.62,-.40,0),math.pi-.25,ph=1,nod=.1);listen(P[1],t,(.62,-.40,0),math.pi+.1,ph=3,nod=.1);aim(cam,L((-1.6,-2.45,1.70),(-.8,-2.7,1.65),u),(.15,1.2,1.18),34,(.6,1.7,1.45),3.5)
    return a
@shot
def c_analyse(s,cam):
    office('night',23);desk((0,0,0));monitor((0,-.12,.753),math.pi,scr('bars',1.6),.85,.48);chair((0,.72,0));d=Fig('daniel');lamp((-.70,.1,.753),9);lights('night');area((0,-.05,1.2),(0,.7,1.4),6,.5,(1,.86,.66))
    def a(u,t): k=ease(float(np.clip((u-.35)/.2,0,1)));typing(d,t,(0,.70-.02*k,0),lean=.12+.10*k,y=-.5,head=(0,.10-.06*k,0));aim(cam,L((1.45,-.62,1.36),(1.15,-.50,1.36),ease(u)),(0,.45,1.22),38,(0,.55,1.38),2.6)
    return a
@shot
def c_record(s,cam):
    studio();d=Fig('daniel');desk((0,.5,0),1.4,.7);chair((0,1.2,0));c=empty('rig',None,(0,-.95,1.34));c.rotation_euler=(0,0,math.pi);bx((0,.05,0),(.11,.2,.12),M('blk'),c,.01);tube_obj('l',np.array([(0,-.05,0),(0,-.15,0)]),.042,M('coal'),c,32,up=(1,0,0));q=quad(.17,.10,scr('call',1.6),c,(0,.155,.0));q.rotation_euler=(0,0,math.pi);[tube_obj('tr',np.linspace((0,-.95,1.28),(.36*math.sin(k),-.95+.36*math.cos(k),0),4),.013,M('char'),None,8) for k in(.5,2.6,4.7)];mic((.35,.45,.753),2.6);uv_sphere('rec',.006,glow('rec','#ff5a3a',9),c,(.04,.152,.05),8,6)
    def a(u,t): talk(d,t,(0,1.16,0),0,.46,1.,z=.98);aim(cam,L((-.75,-2.05,1.55),(-.35,-1.95,1.50),u),(.05,.8,1.18),38,(0,1.0,1.35),2.8)
    return a
@shot
def c_walk(s,cam):
    street();d=Fig('daniel')
    def a(u,t): walkf(d,t,(.4,3.2-t*1.05,0),.0,.92,(.12*math.sin(t*.6),.0,0));y=3.2-t*1.05;aim(cam,(-.45+.3*u,y-4.0,1.35),(.35,y,1.22),46,(.4,y,1.4),2.8)
    return a
def street():
    world(*DAWN);bx((0,20,-.05),(9,90,.1),mat('road','#2a2725',rough=.35,noise=(2,.2)),None,0);[bx((q*5.6,20,.02),(3.2,90,.2),M('stone'),None,.01) for q in(-1,1)];r=np.random.default_rng(4)
    city(cy=60,n=90,seed=31,night=False,spread=60,depth=140,z0=-2,lit=.10,haze='#e0a468',hz=1.)
    for q in(-1,1):
        for i in range(9): h=r.uniform(12,34);y=-12+i*8.2;bx((q*11.0,y,h/2),(7.5,7.8,h),M('fc%d'%(i%3),['#3b332c','#4b4036','#2b2826'][i%3],rough=.6),None,.02);[bx((q*7.2,y+dy,1.7),(.08,3.0,2.8),glow('shopw','#ffc67a',.7),None,0) for dy in(-1.9,1.9)];[bx((q*7.22,y,z),(.06,7.2,1.3),M('gls','#20242b',rough=.08,spec=.8),None,0) for z in np.arange(5,h-1,2.6)]
        for i in range(6): y=-4+i*8;tube_obj('po',np.array([(q*4.3,y,0),(q*4.3,y,4.2)]),.045,M('char'),None,10,up=(1,0,0));uv_sphere('gl',.16,glow('stl','#ffdca0',6),None,(q*4.3,y,4.3),12,8)
    sun((.10,-1,-.20),4.2,(1,.66,.36),.03);area((-3,-6,4),(0,2,1.2),330,3,(1,.93,.84))
@shot
def c_project(s,cam):
    shop();o=Fig('tom');laptop((-.05,.66,1.073),0,scr('table',1.5));bx((.62,.66,1.14),(.26,.2,.14),M('bxx9','#a9875c',rough=.9),None,.004)
    def a(u,t): typing(o,t,(-.05,1.26,0),sit=None,lean=.12,y=-.50,z=1.13,head=(0,.30,0)) if False else o.pose(loc=(-.05,-.02,0),yaw=math.pi,lean=.12,head=(.05*math.sin(t),.30,0),hands=((-.10,-.50+.005*math.sin(t*9),1.125),(.10,-.50,1.125+.005*math.sin(t*8))),hk=('type','type'),palm=((0,.1,-1),(0,.1,-1)),breath=math.sin(t*1.2));aim(cam,L((1.05,-.95,1.98),(.80,-.72,1.92),ease(u)),(-.06,.62,1.15),36,(0,.6,1.2),3)
    return a
@shot
def f_sunrise(s,cam):
    world(*DAWN);city(cy=100,n=420,night=False,spread=230,depth=330,lit=.08,z0=-55,haze='#e3a566',hz=1.05);sun((-.42,-1,-.17),4.6,(1,.62,.30),.04);uv_sphere('sun',14,glow('sunb','#ffd08a',9),None,(150,560,46),24,16)
    def a(u,t): aim(cam,L((-26,-20,30),(8,20,34),u),L((30,220,14),(50,240,18),u),30)
    return a
@shot
def f_street(s,cam):
    street();d=Fig('maya')
    def a(u,t): y=5.0-t*1.0;walkf(d,t,(-.3,y,0),0,.95,(.1*math.sin(t*.5),0,0));aim(cam,(1.1-.4*u,y-5.2,1.15),(-.2,y,1.20),50,(-.3,y,1.4),3)
    return a
@shot
def f_desk(s,cam):
    office('dawn',24);desk((0,0,0));laptop((0,-.05,.753),math.pi,scr('flow'));chair((0,.64,0));cup((.45,.0,.753));lamp((-.62,.12,.753),9);d=Fig('daniel');lights('night');sun((-.5,-1,-.28),2.4,(1,.66,.36),.03);area((0,-.30,.98),(0,.5,1.35),4,.3,(1,.86,.7))
    def a(u,t): typing(d,t);aim(cam,L((.95,-1.55,1.42),(.62,-1.20,1.40),ease(u)),(0,.42,1.25),46,(0,.42,1.36),2.4)
    return a
@shot
def f_sky(s,cam):
    world('#3a4560',[(0,'#f3b56c'),(.10,'#d9a077'),(.3,'#7c7c90')],1.05);city(cy=150,n=430,night=False,spread=280,depth=340,lit=.06,z0=-75,haze='#e8ad6c',hz=1.05,seed=5);sun((.5,-1,-.18),4.4,(1,.64,.32),.04);uv_sphere('sun',15,glow('sunb','#ffd89a',9),None,(-190,600,40),24,16)
    def a(u,t): aim(cam,L((0,30,22),(0,-55,34),u),L((-10,260,30),(-6,260,44),u),30)
    return a
