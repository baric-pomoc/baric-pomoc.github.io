"""Motion graphics (skia). Every scene: f(c,t,D,w) with t = seconds since cut, D = shot length, w(phrase) = when the narrator says it."""
import skia,math,os,numpy as np
MD=os.environ['TD_MODELS'];W,H=1920,1080
def _tf(p,wt):
    b=skia.Typeface.MakeFromFile(p);fa=skia.FontArguments();co=skia.FontArguments.VariationPosition.Coordinates([skia.FontArguments.VariationPosition.Coordinate(int.from_bytes(b'wght','big'),wt)]);fa.setVariationDesignPosition(skia.FontArguments.VariationPosition(co));return b.makeClone(fa)
I='/usr/share/fonts/opentype/inter/'
def _f(n): return skia.Typeface.MakeFromFile(I+n)
F=dict(r=_f('Inter-Regular.otf'),m=_f('Inter-Medium.otf'),s=_f('Inter-SemiBold.otf'),b=_f('InterDisplay-Bold.otf'),p=_tf(MD+'/PlayfairDisplay.ttf',500),P=_tf(MD+'/PlayfairDisplay.ttf',700),l=_f('Inter-ExtraLight.otf'))
GOLD,GL,IVO,GR,DG,BG,PAN,RED=0xFFD0A54A,0xFFF0D28A,0xFFF4EFE4,0xFF9A948A,0xFF4A4640,0xFF0E0E10,0xFF1A1A1D,0xFFB0604A
def clamp(x,a=0.,b=1.): return a if x<a else b if x>b else x
def E(t,t0,d=.6): u=clamp((t-t0)/d);return 1-(1-u)**4
def S(t,t0,d=.8): u=clamp((t-t0)/d);return u*u*u*(u*(6*u-15)+10)
def al(col,a): return (col&0xFFFFFF)|(int(((col>>24)&255)*clamp(a))<<24)
def P(col,a=1,w=0,blur=0,cap=True):
    p=skia.Paint(AntiAlias=True,Color=al(col,a))
    if w: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
_fc={}
def font(k,s):
    s=round(s*2)/2
    if (k,s) not in _fc: f=skia.Font(F[k],s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);f.setHinting(skia.FontHinting.kNone);_fc[k,s]=f
    return _fc[k,s]
def tw(s,k,z,ls=0): return font(k,z).measureText(s)+ls*max(len(s)-1,0)
def T(c,s,x,y,z=40,col=IVO,k='m',a=1,an='c',ls=0):
    if a<=0.003: return
    f=font(k,z);n=tw(s,k,z,ls);x-=dict(l=0,c=n/2,r=n)[an]
    if not ls: c.drawString(s,x,y,f,P(col,a));return
    for ch in s: c.drawString(ch,x,y,f,P(col,a));x+=f.measureText(ch)+ls
def TR(c,s,x,y,z,col=IVO,k='P',t=0,t0=0,an='c',ls=0,d=.7):
    """masked rise reveal"""
    u=E(t,t0,d)
    if u<=0: return
    c.save();c.clipRect(skia.Rect.MakeLTRB(-400,y-z*1.05,W+400,y+z*.32),True);T(c,s,x,y+(1-u)*z*1.25,z,col,k,1,an,ls);c.restore()
def R(c,x,y,w,h,col,a=1,r=10,sw=0): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(col,a,sw))
def panel(c,x,y,w,h,a=1,r=18,hi=False):
    if a<=.003: return
    c.drawRoundRect(skia.Rect.MakeXYWH(x,y+14,w,h),r,r,P(0xFF000000,.55*a,blur=26));p=P(PAN,a);p.setShader(skia.GradientShader.MakeLinear([skia.Point(x,y),skia.Point(x,y+h)],[al(0xFF26262A,a),al(0xFF17171A,a)]));p.setAlphaf(clamp(a));c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,p);R(c,x+.75,y+.75,w-1.5,h-1.5,GOLD if hi else 0xFF3A3732,a,r,2.2 if hi else 1.5)
def LN(c,x0,y0,x1,y1,col=GOLD,a=1,w=3,u=1):
    if u>0: c.drawLine(x0,y0,x0+(x1-x0)*u,y0+(y1-y0)*u,P(col,a,w))
def path(pts,close=False):
    p=skia.Path();p.moveTo(*map(float,pts[0]));[p.lineTo(*map(float,q)) for q in pts[1:]]
    if close: p.close()
    return p
def trim(c,p,u,pt):
    if u<=.001: return
    if u<.999: pt.setPathEffect(skia.TrimPathEffect.Make(0,u))
    c.drawPath(p,pt)
def smooth(pts):
    p=skia.Path();p.moveTo(*map(float,pts[0]))
    for i in range(len(pts)-1): x0,y0=pts[i];x1,y1=pts[i+1];m=(x0+x1)/2;p.cubicTo(m,y0,m,y1,x1,y1)
    return p
def glow(c,x,y,r,a=1,col=GOLD): p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r,[al(col,a),al(col,0)]));c.drawCircle(x,y,r,p)
def arrow(c,x0,y0,x1,y1,col=GOLD,a=1,w=4,u=1,h=16):
    LN(c,x0,y0,x1,y1,col,a,w,u)
    if u>.1: g=math.atan2(y1-y0,x1-x0);x=x0+(x1-x0)*u;y=y0+(y1-y0)*u;c.drawPath(path([(x-h*math.cos(g-.6),y-h*math.sin(g-.6)),(x,y),(x-h*math.cos(g+.6),y-h*math.sin(g+.6))]),P(col,a,w))
def check(c,x,y,s=1,u=1,col=GOLD): trim(c,path([(x-11*s,y),(x-3*s,y+9*s),(x+13*s,y-11*s)]),u,P(col,1,4.5*s))
def cross(c,x,y,s=1,u=1,col=RED): trim(c,path([(x-s,y-s),(x+s,y+s)]),clamp(u*2),P(col,1,s*.12+3));trim(c,path([(x+s,y-s),(x-s,y+s)]),clamp(u*2-1),P(col,1,s*.12+3))
_rng=np.random.default_rng(5);DUST=_rng.random((46,4))
def bg(c,T_=0,warm=1.):
    c.clear(BG);x=W*(.5+.22*math.sin(T_*.11));y=H*(.30+.08*math.cos(T_*.13));p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),1150,[al(0xFF4A3920,.60*warm),al(0xFF241D14,.45*warm),0x00000000],[0,.45,1]));c.drawPaint(p)
    for i in range(9): k=(i*240+T_*9)%2160-120;LN(c,k,0,k-190,H,0xFFFFFFFF,.018,1.2)
    for a,b,s,d in DUST: xx=((a+T_*.006*(d+.3))%1)*W;yy=((b-T_*.010*(s+.3))%1)*H;c.drawCircle(xx,yy,1+2.2*s,P(GL,.05+.13*d*(.5+.5*math.sin(T_*1.3+d*30))))
    p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(W/2,H/2),1250,[0,0,0xC0000000],[0,.55,1]));c.drawPaint(p)
def cam(c,t,D,z0=1.0,z1=1.05,x=0,y=0): u=t/D;z=z0+(z1-z0)*u;c.translate(W/2,480);c.scale(z,z);c.translate(-W/2-x*u,-480-y*u)
def note(c,a=1,s='Illustrative example'): T(c,s,W-70,70,22,GR,'r',a*.9,'r')
def icon(c,k,x,y,s=1,col=GOLD,a=1,w=4.5,u=1):
    c.save();c.translate(x,y);c.scale(s,s);p=lambda ww=w,cc=col,aa=a:P(cc,aa,ww);D=lambda q,ww=w:trim(c,q,u,p(ww))
    if k=='talk': q=skia.Path();q.addRoundRect(skia.Rect.MakeLTRB(-46,-40,30,16),14,14);D(q);D(path([(-26,16),(-30,34),(-8,16)]));D(path([(44,-14),(48,-14),(48,34),(30,34),(30,48),(12,34),(-2,34)]));[LN(c,-30,yy,xx,yy,col,a,w*.8,u) for yy,xx in((-22,14),(-4,0))]
    if k=='ai': q=skia.Path();q.addRoundRect(skia.Rect.MakeLTRB(-32,-32,32,32),9,9);D(q);[(LN(c,j,-32,j,-48,col,a,w,u),LN(c,j,32,j,48,col,a,w,u),LN(c,-32,j,-48,j,col,a,w,u),LN(c,32,j,48,j,col,a,w,u)) for j in(-16,0,16)];q=path([(0,-17),(5,-5),(17,0),(5,5),(0,17),(-5,5),(-17,0),(-5,-5)],True);D(q,3.5)
    if k=='data': LN(c,-46,42,46,42,col,a,w,u);[R(c,xx,42-h*u,16,h*u,col,a,3) for xx,h in((-36,26),(-10,48),(16,72))];D(path([(-40,-6),(-12,-22),(10,-14),(42,-46)]),3.5)
    if k=='play': q=skia.Path();q.addRoundRect(skia.Rect.MakeLTRB(-48,-36,48,36),12,12);D(q);D(path([(-11,-16),(17,0),(-11,16)],True))
    if k=='fin': q=skia.Path();q.addCircle(0,0,42);D(q);D(path([(0,-42),(0,0),(34,25)]));D(path([(0,0),(-36,20)]))
    if k=='clock': q=skia.Path();q.addCircle(0,0,42);D(q);D(path([(0,-24),(0,0),(18,10)]))
    if k=='puz': D(path([(-40,-30),(-10,-30),(-10,-40),(10,-40),(10,-30),(40,-30),(40,34),(-40,34)],True));D(path([(-14,4),(-3,15),(18,-9)]))
    if k=='up': D(path([(-44,30),(-14,2),(6,18),(44,-28)]));D(path([(18,-30),(45,-30),(45,-4)]))
    if k=='down': D(path([(-44,-30),(-14,-2),(6,-18),(44,28)]));D(path([(18,30),(45,30),(45,4)]))
    if k=='heart': q=skia.Path();q.moveTo(0,36);q.cubicTo(-62,-8,-38,-48,0,-18);q.cubicTo(38,-48,62,-8,0,36);D(q)
    if k=='user': q=skia.Path();q.addCircle(0,-18,17);D(q);q=skia.Path();q.moveTo(-34,40);q.cubicTo(-34,2,34,2,34,40);D(q)
    if k=='shop': D(path([(-42,-30),(42,-30),(48,-6),(-48,-6)],True));D(path([(-38,-6),(-38,40),(38,40),(38,-6)]));D(path([(-10,40),(-10,12),(12,12),(12,40)]))
    if k=='case': q=skia.Path();q.addRoundRect(skia.Rect.MakeLTRB(-46,-20,46,38),9,9);D(q);D(path([(-18,-20),(-18,-38),(18,-38),(18,-20)]));LN(c,-46,6,46,6,col,a,w,u)
    if k=='search': q=skia.Path();q.addCircle(-8,-8,28);D(q);LN(c,13,13,40,40,col,a,w*1.3,u)
    if k=='pen': D(path([(-38,38),(-32,14),(24,-42),(42,-24),(-14,32)],True));LN(c,12,-30,30,-12,col,a,w,u)
    if k=='list': [(LN(c,-18,yy,42,yy,col,a,w,u),c.drawCircle(-38,yy,5,P(col,a))) for yy in(-26,0,26)]
    if k=='shield': q=skia.Path();q.moveTo(0,-46);q.lineTo(38,-30);q.cubicTo(38,10,24,32,0,46);q.cubicTo(-24,32,-38,10,-38,-30);q.close();D(q);D(path([(-14,0),(-3,11),(17,-12)]))
    if k=='bulb': q=skia.Path();q.addArc(skia.Rect.MakeLTRB(-30,-46,30,14),125,290);D(q);D(path([(-17,8),(-14,26),(14,26),(17,8)]));LN(c,-10,38,10,38,col,a,w,u)
    c.restore()
SK=[('talk','Communication'),('ai','AI & Automation'),('data','Data'),('play','Storytelling'),('fin','Financial Literacy')]
def medal(c,x,y,r,k,a=1,on=1.,u=1): glow(c,x,y,r*2.1,.30*on*a);c.drawCircle(x,y,r,P(0xFF1B1A1A,a));c.drawCircle(x,y,r,P(GOLD if on>.5 else DG,a,2.5));icon(c,k,x,y,r/82,GOLD if on>.5 else GR,a*(.35+.65*on),4.5,u)
SC={}
def sc(f): SC[f.__name__]=f;return f
def card(c,t,D,n,l1,l2,k):
    bg(c,t+n*7,1.25);cam(c,t,D,1.0,1.06);u=S(t,.15,1.3);c.save();c.translate(1430,470);c.rotate(-10+8*t/D);[c.drawArc(skia.Rect.MakeLTRB(-r,-r,r,r),q*40+t*sp,200*u+30,False,P(GOLD,a,sw)) for r,q,sp,a,sw in((330,1,5,.20,1.5),(285,3,-7,.45,2.5),(240,5,9,.18,1.5))];c.restore();glow(c,1430,470,360,.28*u);icon(c,k,1430,470,3.0,GOLD,1,3.4,S(t,.4,1.5))
    TR(c,f'0{n}',190,360,120,GOLD,'p',t,.25,'l');LN(c,196,410,196+520,410,GOLD,.8,2,S(t,.5,1.));TR(c,l1,190,540,88 if len(l1)<17 else 74,IVO,'P',t,.7,'l');TR(c,l2,190,650,88 if len(l2)<17 else 74,IVO,'P',t,.95,'l');T(c,'SKILL %d OF 5'%n,194,760,24,GR,'s',E(t,1.4),'l',5)
for i,(a_,b_,k_) in enumerate((('COMMUNICATION','& SALES','talk'),('ARTIFICIAL INTELLIGENCE','& AUTOMATION','ai'),('DATA &','ANALYTICAL THINKING','data'),('CONTENT','& STORYTELLING','play'),('FINANCIAL','LITERACY','fin'))): SC[f'card{i+1}']=(lambda n,a,b,k:lambda c,t,D,w:card(c,t,D,n,a,b,k))(i+1,a_,b_,k_)
# ------------------------------------------------------------ data pieces
def axis(c,x0,x1,y,a=1): LN(c,x0,y,x1,y,DG,a,2)
def bars(c,x,y,w,h,v,hi,us,lab=None,gap=2,a=1):
    n=len(v);bw=w/n
    for i,q in enumerate(v):
        hh=h*q*us(i);b=bw-max(gap,bw*.22)
        if hh>1: rr=skia.RRect();rr.setRectRadii(skia.Rect.MakeXYWH(x+i*bw+(bw-b)/2,y-hh,b,hh),[skia.Point(4,4),skia.Point(4,4),skia.Point(0,0),skia.Point(0,0)]);c.drawRRect(rr,P(GOLD if hi(i) else 0xFF6A645A,a))
        if lab: T(c,lab[i],x+(i+.5)*bw,y+34,22,GR,'r',a*us(i))
    axis(c,x,x+w,y,a)
PROD=[('Desk lamp',412),('Notebook',368),('Backpack',331),('Mug',120),('Poster',74),('Key ring',52),('Vase',31),('Coaster',18)]
def sheet(c,x,y,rows,cols,cw,rh,t,t0,vis=None,hi=None,hcol=None):
    X=[x]; [X.append(X[-1]+q) for q in cw]
    for r,row in enumerate(rows):
        a=E(t,t0+.07*r,.4) if vis is None else vis(r)
        if a<=0: continue
        yy=y+r*rh
        if r==0: R(c,x,yy,X[-1]-x,rh,0xFF2C2923,a,0)
        elif hi and hi(r)>0: R(c,x,yy,X[-1]-x,rh,GOLD,.20*hi(r),0)
        for k,s in enumerate(row): num=k>0;T(c,str(s),X[k+1]-22 if num else X[k]+22,yy+rh*.64,rh*.42,(GL if hcol==k and r else GR if r==0 else IVO),'s' if r==0 else 'r',a,'r' if num else 'l')
        LN(c,x,yy+rh,X[-1],yy+rh,0xFF34322E,a,1.2)
    for q in X: LN(c,q,y,q,y+len(rows)*rh,0xFF2B2926,1,1.2)
# ------------------------------------------------------------ hook / value
@sc
def macro(c,t,D,w):
    bg(c,t+3);c.save();m=skia.M44();m.setRC(3,0,.00016);m.setRC(3,1,.00010);c.concat(m);c.rotate(-4);c.translate(-60-60*t/D,40-30*t/D);c.scale(1.62,1.62);M_=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct'];v=[2100,2140,2220,2310,2450,2600,2790,3010,3240,3520]
    sheet(c,60,100,[('Month','Income','Expenses','Saved')]+[(m_,f'{q:,}',f'{int(1850+8*i):,}',f'{q-1850-8*i:,}') for i,(m_,q) in enumerate(zip(M_[:8],v))],4,[130,150,170,150],56,t,-1,hi=lambda r:clamp(1-abs(r-1-t*2.6)*.8),hcol=3);c.restore();x0,y0=1050,760
    panel(c,1010,250,780,580,E(t,.2));T(c,'Monthly income',1056,322,30,IVO,'s',E(t,.3),'l');T(c,'Example household',1056,360,22,GR,'r',E(t,.3),'l');bars(c,1056,770,690,340,[q/3600 for q in v],lambda i:i>5,lambda i:E(t,.4+.16*i,.7));note(c)
@sc
def notluck(c,t,D,w):
    bg(c,t+11);cam(c,t,D,1,1.05);t2=w('Not because someone')
    for i,(x,t0,l) in enumerate(((560,.05,'Not the lottery'),(1360,t2,'Not a handout'))):
        u=E(t,t0,.8);
        if u<=0: continue
        c.save();c.translate(x,430+(1-u)*160);c.rotate((-6,5)[i]+2*math.sin(t+i));panel(c,-250,-165,500,330,u,22)
        if i==0:
            T(c,'LOTTERY',0,-95,38,GR,'b',u,ls=8);[(c.drawCircle(-168+84*j,10,34,P(0xFF34312B,u)),c.drawCircle(-168+84*j,10,34,P(GR,u*.7,2)),T(c,str(n),-168+84*j,21,30,IVO,'s',u)) for j,n in enumerate((7,12,23,31,44))];[LN(c,-180,80+j*24,180-60*j,80+j*24,DG,u,5) for j in(0,1)]
        else:
            icon(c,'user',-150,0,1.5,GR,u);icon(c,'user',150,0,1.5,GR,u);q=-80+110*S((t-t0)%2.2,.2,1.4);R(c,q-46,-30,92,52,0xFF4A4334,u,6);R(c,q-46,-30,92,52,GR,u,6,2);c.drawCircle(q,-4,14,P(GR,u,2))
        c.restore();cross(c,x,430,120,S(t,t0+.9,.7));T(c,l,x,740,46,IVO,'p',E(t,t0+.5))
@sc
def title(c,t,D,w):
    bg(c,t+20,1.5);cam(c,t,D,1.0,1.07);[medal(c,W/2+(i-2)*230,270,72,k,E(t,.05+.1*i),1,S(t,.1+.1*i,.8)) for i,(k,_) in enumerate(SK)];TR(c,'5 SKILLS THAT CAN CHANGE',W/2,540,104,IVO,'P',t,.35);TR(c,'YOUR FINANCIAL FUTURE',W/2,670,104,GOLD,'P',t,.6);LN(c,W/2,735,W/2-300,735,GOLD,.8,2.5,S(t,.9,.8));LN(c,W/2,735,W/2+300,735,GOLD,.8,2.5,S(t,.9,.8))
@sc
def valuemoney(c,t,D,w):
    bg(c,t+5,1.2);cam(c,t,D,1,1.06);TR(c,'VALUE',560,500,150,GOLD,'P',t,.05);arrow(c,850,455,1045,455,IVO,1,5,S(t,.6,.7),26);TR(c,'MONEY',1370,500,150,IVO,'P',t,w('follows')-.5);T(c,'comes first',560,580,32,GR,'r',E(t,.7));T(c,'follows',1370,580,32,GR,'r',E(t,w('follows')))
def ghost(c,x,y,w,h,k,ix,iy,s,ls,z,a):
    if a>.003: panel(c,x,y,w,h,.75*a);icon(c,k,ix,iy,s,GR,.5*a,4);[T(c,q,ix,yy,z,GR,'s',.6*a) for q,yy in ls]
@sc
def solve5(c,t,D,w):
    bg(c,t+31);cam(c,t,D,1,1.03);T(c,'BUSINESSES PAY PEOPLE TO',W/2,190,30,GR,'s',E(t,0),ls=6)
    for i,(k,l1,l2,ph) in enumerate((('puz','Solve','problems','solve problems'),('clock','Save','time','save time'),('up','Increase','revenue','increase revenue'),('down','Reduce','costs','reduce costs'),('heart','Create what','people want','create something'))):
        t0=w(ph)-.15;u=E(t,t0,.7);x=W/2+(i-2)*340
        ghost(c,x-145,280,290,420,k,x,430,1.55,[(l1,585),(l2,630)],34,E(t,.1+.12*i)*(1-u))
        if u<=0: continue
        nx=[w(p) for p in('save time','increase revenue','reduce costs','create something')]+[99];on=t<nx[i];panel(c,x-145,280+(1-u)*60,290,420,u,18,on);glow(c,x,430,150,.35*u*on);icon(c,k,x,430+(1-u)*60,1.55,GOLD,u,4,S(t,t0+.1,.8));T(c,l1,x,585,34,IVO,'s',u);T(c,l2,x,630,34,IVO,'s',u)
@sc
def harder(c,t,D,w):
    bg(c,t+8);cam(c,t,D,1,1.05);n=60
    for j,(x,l,f,col) in enumerate(((250,'Hours worked',lambda u:u**1.15*.95,GR),(1050,'Income',lambda u:.16+.05*u+.008*math.sin(u*14),GOLD))):
        t0=.1+w("doesn't")*j*.8;a=E(t,t0);panel(c,x,230,620,520,a);T(c,l,x+44,300,34,IVO,'s',a,'l');axis(c,x+50,x+570,690,a);p=path([(x+50+520*i/n,690-330*f(i/n)) for i in range(n+1)]);u=S(t,t0+.2,1.9);trim(c,p,u,P(col,a,6));c.drawCircle(x+50+520*u,690-330*f(u),11,P(BG,a));c.drawCircle(x+50+520*u,690-330*f(u),8,P(col,a))
    T(c,'≠',W/2,515,90,IVO,'l',E(t,w("doesn't")+.4));note(c)
@sc
def pick(c,t,D,w):
    bg(c,t+14);cam(c,t,D,1,1.05);ta=w("You don't need")
    for i,(k,l) in enumerate(SK): x=W/2+(i-2)*320;a=E(t,.1*i);medal(c,x,430,98,k,a,1);T(c,l,x,600,28,IVO,'m',a)
    u=S(t,ta+.35,.9)
    if u>0: TR(c,'You don’t need all five.',W/2,790,54,GL,'p',t,ta+.4)
@sc
def pick2(c,t,D,w):
    bg(c,t+17);cam(c,t,D,1,1.05);t1,t2,t3=w('start with one'),w('practice'),w('gradually');cx,cy=W/2,440
    for i,(k,l) in enumerate(SK[1:]):
        g=-math.pi*.80+i*math.pi*.2+(math.pi if i>1 else 0);g=(-2.55,2.55,-.6,.6)[i];u=S(t,t3+.35*i,.9);x=cx+500*math.cos(g);y=cy+300*math.sin(g);LN(c,cx+150*math.cos(g),cy+150*math.sin(g),x-90*math.cos(g),y-90*math.sin(g),GOLD,.8,3,u);medal(c,x,y,82,k,1,u)
    medal(c,cx,cy,132+5*math.sin(t*2),'talk',1,1);q=S(t,t2,2.0);c.drawArc(skia.Rect.MakeLTRB(cx-158,cy-158,cx+158,cy+158),-90,360*q,False,P(GL,.95,6));T(c,'Start with one',cx,790,44,IVO,'p',E(t,t1)*(1-E(t,t2,.3)));T(c,'Practice consistently',cx,790,44,IVO,'p',E(t,t2)*(1-E(t,t3,.3)));T(c,'Then combine',cx,790,44,GL,'p',E(t,t3))
# ------------------------------------------------------------ 1
def gem(c,x,y,s,a=1): 
    p=[(-70,-30),(-38,-70),(38,-70),(70,-30),(0,80)];q=[(x+s*i,y+s*j) for i,j in p];pt=P(GOLD,a);pt.setShader(skia.GradientShader.MakeLinear([skia.Point(x-70*s,y-70*s),skia.Point(x+60*s,y+80*s)],[al(GL,a),al(0xFF7A5A20,a)]));c.drawPath(path(q,True),pt);[c.drawPath(path([(x+s*i,y+s*j) for i,j in z]),P(0xFFFFF4D8,a*.6,2.2)) for z in([(-70,-30),(70,-30)],[(-38,-70),(-20,-30),(0,80)],[(38,-70),(20,-30),(0,80)],[(-20,-30),(0,-70),(20,-30)])]
@sc
def gems(c,t,D,w):
    bg(c,t+41);cam(c,t,D,1,1.05)
    for i,(l,ph,k) in enumerate((('An incredible product','incredible','case'),('A brilliant idea','brilliant','bulb'),('A technical ability','impressive','puz'))): u=E(t,w(ph)-.1,.8);x=W/2+(i-1)*500;panel(c,x-210,250+(1-u)*70,420,460,u,20,True);glow(c,x,430,190,.42*u);icon(c,k,x,430+(1-u)*70,2.1,GOLD,u,3.6,S(t,w(ph),.9));T(c,l,x,640,33,IVO,'s',u)
@sc
def unseen(c,t,D,w):
    bg(c,t+44,.7);cam(c,t,D,1,1.06);t1=w('people may never');gem(c,520,430,1.9,1);glow(c,520,430,300,.4);v=S(t,.1,1.2);p=P(0xFF141416,.93*v,blur=30);c.drawRoundRect(skia.Rect.MakeXYWH(300,210,440,450),40,40,p);T(c,'?',520,475,130,GR,'p',v)
    for i in range(6): x=1010+(i%3)*270;y=330+(i//3)*270;a=E(t,.2+.1*i);icon(c,'user',x,y,1.55,GR,a*.9);LN(c,x-60*0-60,y-26,x-60-120*S(t,.5,.9),y-26,DG,a*(1-S(t,t1,.8)),3)
    T(c,'Unexplained value goes unnoticed',W/2,800,46,IVO,'p',E(t,t1))
@sc
def bridge(c,t,D,w):
    bg(c,t+47);cam(c,t,D,1,1.04);panel(c,130,330,330,240,E(t,0));T(c,'A problem',295,465,40,IVO,'p',E(t,.1));tt=[w('understanding'),w('listening'),w('explaining')];panel(c,1460,330,330,240,E(t,tt[2]+.8),18,True);T(c,'A solution',1625,465,40,GL,'p',E(t,tt[2]+.9))
    for i,(k,l) in enumerate((('search','Understand'),('user','Listen'),('talk','Explain'))): x=670+i*290;u=E(t,tt[i]-.1,.7);LN(c,(460 if i==0 else x-202),450,x-88,450,GOLD,.9,4,S(t,tt[i]-.2,.5));medal(c,x,450,86,k,u,1,S(t,tt[i],.8)) if u>0 else None;T(c,l,x,610,36,IVO,'s',u)
    LN(c,1338,450,1460,450,GOLD,.9,4,S(t,tt[2]+.6,.5))
@sc
def jobs(c,t,D,w):
    bg(c,t+50);cam(c,t,D,1,1.07);J=['Designer','Engineer','Teacher','Founder','Nurse','Manager','Analyst','Consultant','Architect','Developer','Chef','Recruiter']
    for i,l in enumerate(J): g=i*math.pi/6+.13+t*.05;x=W/2+690*math.cos(g);y=450+300*math.sin(g);u=S(t,.1+.07*i,.7);LN(c,W/2+150*math.cos(g),450+110*math.sin(g),x-(W/2+690*math.cos(g)-W/2)*.12,y-300*math.sin(g)*.14,GOLD,.5*u,2,u);T(c,l,x,y+12,36,IVO,'m',u)
    medal(c,W/2,450,120,'talk',1,1)
@sc
def email(c,t,D,w):
    bg(c,t+53);cam(c,t,D,1,1.035,20);panel(c,140,170,960,640,1);T(c,'New message',190,236,28,GR,'m',1,'l');LN(c,190,262,1050,262,DG,1,1.5);T(c,'Subject:  A faster way to track your orders',190,318,30,IVO,'s',1,'l');LN(c,190,346,1050,346,DG,1,1.5);tr=w('explain complicated')
    A=['We leverage synergistic end-to-end paradigms','to operationalize order-lifecycle visibility.'];B=['You told me orders get lost between emails.','This puts them all on one page, so your team','always knows what ships today.','','Would a 15-minute demo on Thursday help?'];k=S(t,.8,1.0)
    for i,s in enumerate(A): T(c,s,190,420+i*52,33,GR,'r',1-S(t,2.0,.5),'l');LN(c,190,409+i*52,190+tw(s,'r',33),409+i*52,RED,1-S(t,2.0,.5),3,S(t,.9+.4*i,.5))
    n=int(max(t-2.3,0)*34);
    for i,s in enumerate(B): T(c,s[:max(n,0)],190,420+i*56,33,IVO,'r',1,'l');n-=len(s)
    for i,(l,ph) in enumerate((('Write clearly','write clearly'),('Speak confidently','speak confidently'),('Ask better questions','ask better'),('Use simple language','explain complicated'))): u=E(t,w(ph)-.1);y=260+i*140;panel(c,1180,y-60+0,600,110,u,16);T(c,l,1290,y+9,36,IVO,'s',u,'l');c.drawCircle(1236,y-4,24,P(GOLD,u,2.5));check(c,1235,y-4,.9,S(t,w(ph)+.2,.5))
# ------------------------------------------------------------ 2
def chatwin(c,x,y,W_,H_,a=1): panel(c,x,y,W_,H_,a);[c.drawCircle(x+34+22*i,y+32,6,P(DG,a)) for i in range(3)];LN(c,x,y+62,x+W_,y+62,0xFF34322E,a,1.4)
@sc
def opentool(c,t,D,w):
    bg(c,t+61);cam(c,t,D,1,1.05);chatwin(c,460,200,1000,480,E(t,0));T(c,'How can I help?',W/2,400,48,GR,'p',E(t,.3));R(c,560,560,800,74,0xFF242326,1,37);LN(c,600,582,600,612,GOLD,1 if t%1<.55 else 0,3);T(c,'Opening the tool',W/2-20,800,46,IVO,'p',E(t,.5),'r');T(c,'is not the skill.',W/2,800,46,GL,'p',E(t,w('is not a valuable')),'l')
@sc
def solveit(c,t,D,w):
    bg(c,t+64,1.4);cam(c,t,D,1,1.06);TR(c,'DON’T JUST USE AI.',W/2,400,112,IVO,'P',t,.2);TR(c,'SOLVE PROBLEMS WITH IT.',W/2,560,112,GOLD,'P',t,w('knowing how'));u=w('solve actual');[ (icon(c,k,W/2+(i-1)*260,740,1.05,GOLD,E(t,u-.5+.2*i),4,S(t,u-.5+.2*i,.7)), arrow(c,W/2+(i-1)*260+80,740,W/2+i*260-80,740,GR,1,3,S(t,u-.2+.2*i,.4),13) if i<2 else 0) for i,k in enumerate(('puz','ai','clock'))]
CU=[('Ana R.','Order','New'),('Ben K.','Repair','Open'),('Carla M.','Quote','Sent'),('Dev P.','Order','Paid'),('Ella S.','Return','Open'),('Finn O.','Quote','New')]
@sc
def automate(c,t,D,w):
    bg(c,t+67);cam(c,t,D,1,1.03);r=np.random.default_rng(3);tg=w('create a simple')
    for i in range(6):
        u=S(t,tg-.3+.42*i,1.5);sx,sy=130+r.uniform(0,330),220+r.uniform(0,430);tx,ty=1180,268+i*84;mid=(860,455);k=u;x=(1-k)**2*sx+2*k*(1-k)*mid[0]*1+k*k*tx;y=(1-k)**2*sy+2*k*(1-k)*mid[1]+k*k*ty;c.save();c.translate(x,y);c.rotate((1-u)*r.uniform(-22,22)+(1-u)*2*math.sin(t+i));q=1-.0*u;R(c,0,0,300+300*u,72,0xFF2A2926,1,8);R(c,0,0,300+300*u,72,GOLD if u>.98 else GR,.7,8,1.5);T(c,CU[i][0],22,46,27,IVO,'s',1,'l');T(c,CU[i][1],200+60*u,46,25,GR,'r',1,'l');T(c,CU[i][2],560,46,25,GL,'m',clamp(u*4-3),'r');c.restore()
    a=E(t,tg-.4);c.save();c.translate(860,455);c.rotate(t*24);[c.drawArc(skia.Rect.MakeLTRB(-96,-96,96,96),q*90,62,False,P(GOLD,a,6)) for q in range(4)];c.restore();icon(c,'ai',860,455,1.05,GOLD,a);T(c,'Automated sort',860,610,28,IVO,'m',a);T(c,'CUSTOMER LIST',1180,228,24,GR,'s',E(t,tg),'l',4);T(c,'Hours of sorting',300,850,42,IVO,'p',E(t,.2)*(1-.6*S(t,tg+1,1)));T(c,'One organized list',1480,850,42,GL,'p',E(t,w('save that business')))
@sc
def freelance(c,t,D,w):
    bg(c,t+70);cam(c,t,D,1,1.03);L_=(('search','Research','research topics',['Sources','Questions','Notes']),('list','Organize','organize ideas',['Outline','Order','Gaps']),('pen','Draft','prepare drafts',['Version 1','Edits','Version 2']),('up','Improve','improve their',['Review','Template','Repeat']))
    for i,(k,l,ph,it) in enumerate(L_):
        x=175+i*400;t0=w(ph)-.1;u=E(t,t0,.7);ghost(c,x,250,370,500,k,x+185,350,1.15,[(l,475)],38,E(t,.1+.15*i)*(1-u))
        if u<=0: continue
        nx=[w(q[2]) for q in L_]+[99];panel(c,x,250+(1-u)*50,370,500,u,18,t<nx[i+1]);icon(c,k,x+185,350,1.15,GOLD,u,4,S(t,t0,.8));T(c,l,x+185,475,38,IVO,'s',u);[(R(c,x+34,510+j*70,302,54,0xFF2B2A27,E(t,t0+.35+.22*j),8),T(c,s,x+58,545+j*70,25,GR,'r',E(t,t0+.35+.22*j),'l'),check(c,x+305,537+j*70,.6,S(t,t0+.8+.3*j,.4))) for j,s in enumerate(it)]
        if i<3: arrow(c,x+374,500,x+396,500,GOLD,1,3,S(t,t0+.7,.4),9)
@sc
def human(c,t,D,w):
    bg(c,t+73);cam(c,t,D,1,1.04);t0=w('how to build useful');B=[('AI organizes','ai'),('You decide','user'),('It runs','clock'),('You review','user')]
    for i,(l,k) in enumerate(B): x=W/2+(i-1.5)*400;u=E(t,.1+.32*i,.6);me=k=='user';panel(c,x-140,330,280,290,u,18,me);icon(c,k,x,440,1.25,GOLD if me else GR,u);T(c,l,x,570,33,IVO,'s',u);arrow(c,x+148,475,x+250,475,GOLD,u,4,S(t,.5+.32*i,.4)) if i<3 else None
    u=S(t,1.7,1.2);q=skia.Path();q.moveTo(W/2+600,630);q.cubicTo(W/2+600,780,W/2-600,780,W/2-600,640);trim(c,q,u,P(GOLD,.7,3.5));T(c,'A useful system keeps people in the loop',W/2,845,40,IVO,'p',E(t,t0+.9))
@sc
def build3(c,t,D,w):
    bg(c,t+76,1.3);cam(c,t,D,1,1.06)
    for i,(l,ph,k) in enumerate((('Experiment','experimenting','bulb'),('Build','Build small','case'),('Solve','Solve real','puz'))): u=E(t,w(ph)-.25,.7);x=W/2+(i-1)*520;LN(c,x-400,430,x-120,430,GOLD,.8,3.5,S(t,w(ph)-.4,.5)) if i else None;medal(c,x,430,112,k,u,1,S(t,w(ph),.7)) if u>0 else None;T(c,l,x,640,58,IVO if i<2 else GL,'P',u)
# ------------------------------------------------------------ 3
@sc
def stream(c,t,D,w):
    bg(c,t+81);c.save();r=np.random.default_rng(8);wd=['order 1042','refund','$38.20','visit','$14.99','cart','email','SKU-77','signup','$62.00','return','click','review ★★★★','qty 3','invoice','$120']
    for i in range(70): z=r.uniform(.4,1.5);x=(r.uniform(0,2300)+t*190*z)%2300-200;y=r.uniform(60,880);T(c,wd[i%16],x,y,18+17*z,IVO if z>1.1 else GR,'r',.16+.42*(z-.4))
    c.restore();T(c,'Information arrives every day',W/2,490,66,IVO,'P',E(t,.3))
@sc
def d2i(c,t,D,w):
    bg(c,t+84);cam(c,t,D,1,1.05);r=np.random.default_rng(4);t1,t2=w('not useful'),w('knows how');u1=S(t,t1,1.4);v=[.25,.42,.36,.6,.78]
    for i in range(60):
        x0,y0=170+r.uniform(0,380),290+r.uniform(0,300);j=i%5;n=i//5;tx=780+j*72;ty=600-n*25 if n<v[j]*12 else None;u=clamp(u1*1.5-r.uniform(0,.5));u=u*u*(3-2*u)
        if i%2 or 1: c.drawCircle(x0+6*math.sin(t*2+i),y0+6*math.cos(t*1.7+i),6,P(GR,.75))
        if ty and u>0: R(c,x0+(tx-x0)*u-22,y0+(ty-y0)*u-9,44,19,GOLD if j>2 else 0xFF6A645A,u,4)
    q=S(t,t2+.5,.9)
    if q>0: medal(c,1560,440,120,'bulb',q,1,q)
    [T(c,l,x,750,46,cc,'P',E(t,t0)) for l,x,t0,cc in(('DATA',360,.1,IVO),('INSIGHT',925,t1+.6,IVO),('DECISIONS',1560,t2+.6,GL))];arrow(c,600,735,700,735,GOLD,1,4,S(t,t1+.4,.5));arrow(c,1160,735,1290,735,GOLD,1,4,S(t,t2+.4,.5))
@sc
def products(c,t,D,w):
    bg(c,t+87);cam(c,t,D,1,1.03);T(c,'Units sold last month',240,190,38,IVO,'s',E(t,0),'l');note(c,1,'Illustrative data');t1=w('while others');n=len(PROD)
    for i,(l,v) in enumerate(PROD):
        y=250+i*72;u=E(t,.15+.09*i,.9);top=i<3;hi=top if t<t1 else not top;k=S(t,t1,.5);col=GOLD if top else 0xFF6A645A;T(c,l,430,y+31,29,IVO,'m',u*(1 if hi else .5),'r');rr=skia.RRect();rr.setRectRadii(skia.Rect.MakeXYWH(460,y,max(1130*v/412*u,1),44),[skia.Point(0,0),skia.Point(4,4),skia.Point(4,4),skia.Point(0,0)]);c.drawRRect(rr,P(col,1 if hi else .45));T(c,str(int(v*u)),476+1130*v/412*u,y+32,28,IVO,'s',u*(1 if hi else .5),'l')
    LN(c,460,238,460,250+n*72-10,DG,1,2);T(c,'Sell well',1700,330,34,GL,'p',E(t,.8)*(1-.5*S(t,t1,.4)));T(c,'Barely attract customers',1330,640,38,IVO,'p',E(t,t1+.1))
@sc
def pattern(c,t,D,w):
    bg(c,t+90);cam(c,t,D,1,1.04);T(c,'Weekly orders',230,190,38,IVO,'s',1,'l');note(c,1,'Illustrative data');n=28;v=[.30+.007*i+(.30 if i%7 in(5,6) else .05*math.sin(i*2.1)) for i in range(n)];X=lambda i:230+i*1460/(n-1);Y=lambda q:750-q*560
    [LN(c,230,Y(q),1690,Y(q),DG,.5,1) for q in(.2,.4,.6,.8)];axis(c,230,1690,750);t1=.9
    for k in range(4): R(c,X(5+7*k)-34,250,X(6+7*k)-X(5+7*k)+68,500,GOLD,.16*E(t,t1+.35*k),8);T(c,'Weekend',X(5.5+7*k),238,24,GL,'m',E(t,t1+.35*k))
    trim(c,path([(X(i),Y(q)) for i,q in enumerate(v)]),S(t,-.2,1.5),P(IVO,1,5));[(c.drawCircle(X(i),Y(v[i]),11,P(BG,E(t,t1))),c.drawCircle(X(i),Y(v[i]),8,P(GOLD,E(t,t1+.05*i)))) for i in range(n) if i%7 in(5,6)];T(c,'Orders jump every weekend. Stock up on Friday.',W/2,850,42,IVO,'p',E(t,w('make better')-.6))
@sc
def ladder(c,t,D,w,full=False):
    bg(c,t+93);cam(c,t,D,1,1.05);L_=[('Spreadsheets',0),('SQL',w('SQL')),('Python',w('Python')),('BI tools',w('business intelligence'))] if full else [('Spreadsheets',w('professional')),('',9e9),('',9e9),('',9e9)]
    for i,(l,t0) in enumerate(L_):
        x=230+i*375;y=690-i*120;u=E(t,t0 if full else t0+.3,.7);R(c,x,y,350,770-y,0xFF222124,1,8);R(c,x,y,350,770-y,DG,1,8,1.5)
        if u>0: R(c,x,y,350,770-y,GOLD,.16*u,8);R(c,x,y,350,770-y,GOLD,u,8,2.5);T(c,l,x+175,y-28,40,IVO if i else GL,'s',u)
    if not full: T(c,'Data scientist',1530,290,40,GR,'p',E(t,.3));LN(c,1390,278,1670,278,GR,.9,3,S(t,w('professional'),.6));T(c,'You start here',405,600,34,IVO,'p',E(t,w('professional')+.9))
    else: T(c,'Add tools one step at a time',W/2,850,40,IVO,'p',E(t,w('business intelligence')+.8))
SC['tools']=lambda c,t,D,w:ladder(c,t,D,w,True)
@sc
def sheetdemo(c,t,D,w):
    bg(c,t+96);cam(c,t,D,1.0,1.03);to,tm,tc,tp=w('organize information'),w('calculate'),w('create charts'),w('identify patterns');note(c,1,'Illustrative data');G=[('Lamp',31),('Vase',18),('Mug',12),('Bag',28),('Lamp',29),('Bag',35),('Mug',14),('Lamp',40)];O=sorted(range(8),key=lambda i:(G[i][0],i));u=S(t,to,1.0);x,y=150,200;R(c,x,y,640,62,0xFF2C2923,1,0);T(c,'Product',x+24,y+41,27,GR,'s',1,'l');T(c,'Sales ($)',x+610,y+41,27,GR,'s',1,'r');panel(c,x-1,y-1,642,560,.0)
    for i,(l,v) in enumerate(G): p=i+(O.index(i)-i)*u;yy=y+62+p*62;a=E(t,.06*i,.4);hi=l=='Lamp';R(c,x,yy,640,62,GOLD,.20*S(t,tp,.5)*hi,0);T(c,l,x+24,yy+41,28,IVO,'r',a,'l');T(c,str(v),x+610,yy+41,28,IVO,'r',a,'r');LN(c,x,yy+62,x+640,yy+62,0xFF34322E,a,1.2)
    R(c,x,y,640,558,DG,1,2,1.5);a=E(t,tm);[ (panel(c,870+i*305,200,285,150,a),T(c,l,870+i*305+24,245,23,GR,'r',a,'l'),T(c,v,870+i*305+24,315,46,IVO,'s',a,'l')) for i,(l,v) in enumerate((('Total','$207'),('Average','$25.88'),('Best','Lamp')))];a=E(t,tc);panel(c,870,380,895,440,a);T(c,'Sales by product',905,435,28,IVO,'s',a,'l');V=[('Lamp',100),('Bag',63),('Mug',26),('Vase',18)]
    if a>0:
        bars(c,930,755,780,250,[v/100 for _,v in V],lambda i:i==0,lambda i:E(t,tc+.15+.12*i,.8),[l for l,_ in V]);[T(c,f'${v}',930+(i+.5)*195,740-250*v/100,26,IVO,'s',E(t,tc+.6+.12*i)) for i,(l,v) in enumerate(V)]
# ------------------------------------------------------------ 4
@sc
def attention(c,t,D,w):
    bg(c,t+101);cam(c,t,D,1,1.03);t0=w('need attention');r=np.random.default_rng(6);tt=[w('understand their'),w('remember their'),w('trust what')];u=S(t,t0,1.0);[c.drawCircle(W/2,400,90+((t*150+k*180)%720),P(GOLD,.42*u*(1-((t*150+k*180)%720)/720),2.5)) for k in range(4)]
    for i in range(64):
        g=r.uniform(0,6.28);d=r.uniform(260,880);x=W/2+d*math.cos(g);y=400+.42*d*math.sin(g);k=clamp((t-t0-.0012*d)*2);h0=r.uniform(0,6.28);h=g+math.pi;s=.7+.5*(y/600)
        if y>690: continue
        c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,0,13,P(GOLD if k>.6 else GR,.35+.55*k));a=h0+(math.remainder(h-h0,2*math.pi))*k;c.drawCircle(15*math.cos(a),12*math.sin(a),4,P(IVO,.6*k+.3));c.restore()
    medal(c,W/2,400,84,'play',1,1);[T(c,l,W/2+(i-1)*470,780,54,(IVO,IVO,GL)[i],'P',E(t,tt[i]-.1)) for i,l in enumerate(('Understand','Remember','Trust'))]
@sc
def randomv(c,t,D,w):
    bg(c,t+104,.7);r=np.random.default_rng(12);t1=w('much more')
    for i in range(15): x=130+(i%5)*340;y=((i//5)*330+r.uniform(-60,60)-t*(60+r.uniform(0,80)))%1050-120;k=S(t,t1,.8);R(c,x,y,300,180,(0xFF2A2A2F,0xFF332B24,0xFF24282A)[i%3],1-.75*k,14);icon(c,'play',x+150,y+90,.75,GR,.8-.65*k)
    TR(c,'More than posting.',W/2,520,96,IVO,'P',t,t1)
@sc
def process(c,t,D,w):
    bg(c,t+107);cam(c,t,D,1,1.03);Q=(('user','Audience',0),('search','Topic',.14),('pen','Story',.28),('play','Visuals',max(.42,w('creating attractive'))),('talk','Message',w('communicating a message')));LN(c,300,430,1620,430,DG,1,4);LN(c,300,430,300+1320*S(t,0,D*.85),430,GOLD,1,5)
    for i,(k,l,t0) in enumerate(Q): x=300+i*330;u=E(t,t0,.7);medal(c,x,430,92,k,1,u);T(c,l,x,600,38,IVO,'s',.35+.65*u)
    T(c,'One clear message, built step by step',W/2,780,44,IVO,'p',E(t,w('communicating a message')))
@sc
def retention(c,t,D,w):
    bg(c,t+110);cam(c,t,D,1,1.04);note(c,1,'Illustrative curve');T(c,'Viewers still watching',230,190,38,IVO,'s',1,'l');axis(c,230,1690,750);n=80;A=lambda u:.18+.82*math.exp(-5.2*u);B=lambda u:.62+.38*math.exp(-3*u)-.06*u;X=lambda u:230+1460*u;Y=lambda q:750-470*q;u=S(t,.0,2.0)
    for f,col,l in((A,GR,'Weak opening'),(B,GOLD,'Strong opening')): trim(c,path([(X(i/n),Y(f(i/n))) for i in range(n+1)]),u,P(col,1,6));T(c,l,1690,Y(f(1))-26,32,IVO if col==GOLD else GR,'m',E(t,1.5),'r')
    R(c,X(0),250,130,500,GOLD,.14*E(t,.2),6);T(c,'Opening',X(0)+65,800,26,GL,'m',E(t,.2));T(c,'One clear idea',W/2,850,44,IVO,'p',E(t,w('communicate one')))
@sc
def trust(c,t,D,w):
    bg(c,t+113,1.4);cam(c,t,D,1,1.06);TR(c,'CAPTURE ATTENTION.',W/2,410,110,IVO,'P',t,.05);TR(c,'BUILD TRUST.',W/2,570,130,GOLD,'P',t,w('but trust')-.1);icon(c,'shield',W/2,730,1.3,GOLD,E(t,w('but trust')+.4),4,S(t,w('but trust')+.4,.8))
# ------------------------------------------------------------ 5
@sc
def leak(c,t,D,w):
    bg(c,t+121);cam(c,t,D,1,1.03);note(c);tq=w('without understanding');Q=[('Housing',.34,1),('Food',.18,1),('Transport',.12,1),('Unclear',.27,0),('Saved',.09,1)];y0=230;H_=560;R(c,250,y0,60,H_,GOLD,E(t,0),6);T(c,'Income',280,y0-26,36,IVO,'s',E(t,0));y=y0;yy=190
    for i,(l,v,k) in enumerate(Q):
        h=v*H_;u=S(t,.4+.3*i if k else tq-.4,1.3);p=skia.Path();p.moveTo(314,y+1);p.cubicTo(800,y+1,800,yy,1290,yy);p.lineTo(1290,yy+h);p.cubicTo(800,yy+h,800,y+h-1,314,y+h-1);p.close();c.save();c.clipRect(skia.Rect.MakeLTRB(300,0,314+980*u,1000));c.drawPath(p,P((0xFF6A645A if l!='Saved' else GOLD) if k else RED,.42 if k else .60));c.restore();a=E(t,(.4+.3*i if k else tq-.4)+1.0);R(c,1290,yy,14,h,(GR if l!='Saved' else GOLD) if k else RED,a,3);T(c,l if k else 'Where did this go?',1335,yy+h/2+12,36,IVO,'m' if k else 'P',a,'l');y+=h;yy+=h+26
@sc
def ledger(c,t,D,w):
    bg(c,t+124);cam(c,t,D,1,1.05);note(c)
    for j,(l,ph,rows,tot) in enumerate((('Income','Understand your income',[('Salary','2,800'),('Side work','400')],'3,200'),('Expenses','Track your',[('Rent','1,100'),('Food','520'),('Transport','240'),('Other','610')],'2,470'))):
        x=260+j*730;t0=w(ph)-.05;a=E(t,t0,.6);panel(c,x,190+(1-a)*50,670,580,a,20,True);T(c,l,x+48,275,48,IVO,'P',a,'l');[(T(c,p,x+48,370+i*66,32,IVO,'r',E(t,t0+.2+.13*i),'l'),T(c,q,x+622,370+i*66,32,IVO,'r',E(t,t0+.2+.13*i),'r'),LN(c,x+48,390+i*66,x+622,390+i*66,DG,.7*E(t,t0+.2+.13*i),1.2)) for i,(p,q) in enumerate(rows)];T(c,'Total',x+48,710,34,GR,'s',E(t,t0+.7),'l');T(c,'$'+tot,x+622,712,46,GL,'s',E(t,t0+.7),'r')
@sc
def assets(c,t,D,w):
    bg(c,t+127);cam(c,t,D,1,1.05);t1,t2=w('assets'),w('liabilities');g=-.09*E(t,t1,.9)+.17*E(t,t2,.9)-.08*S(t,t2+.8,.9)+.01*math.sin(t*2);cx,cy=W/2,300;LN(c,cx,cy,cx,720,GOLD,1,9);LN(c,cx-130,724,cx+130,724,GOLD,1,9);c.save();c.translate(cx,cy);c.rotate(math.degrees(g));LN(c,-470,0,470,0,GOLD,1,8);c.restore();c.drawCircle(cx,cy,15,P(GL))
    for q,l,s,t0,it in((-1,'Assets','can put money in your pocket',t1,('Savings','Investments')),(1,'Liabilities','take money out of it',t2,('Loans','Card debt'))): x=cx+q*470*math.cos(g);y=cy+q*470*math.sin(g);LN(c,x,y,x-120,y+190,GR,1,2.5);LN(c,x,y,x+120,y+190,GR,1,2.5);c.drawArc(skia.Rect.MakeLTRB(x-150,y+130,x+150,y+250),0,180,True,P(0xFF3A352B));c.drawArc(skia.Rect.MakeLTRB(x-150,y+130,x+150,y+250),0,180,False,P(GOLD,1,3));a=E(t,t0);[(R(c,x-105,y+138-54*i-(1-a)*70,210,48,(0xFF5A4720 if q<0 else 0xFF4A2E26),a,7),T(c,n,x,y+171-54*i-(1-a)*70,26,IVO,'m',a)) for i,n in enumerate(it)];T(c,l,cx+q*470,690,50,GL if q<0 else IVO,'P',a);T(c,s,cx+q*470,738,27,GR,'r',a)
@sc
def four(c,t,D,w):
    bg(c,t+130);cam(c,t,D,1,1.03);n=40;r=np.random.default_rng(9);rw=np.cumsum(r.normal(.012,.075,n+1));rw=(rw-rw.min())/(np.ptp(rw))
    Q=(('Interest','interest','Growth on growth',lambda u:.12*math.exp(2*u)),('Inflation','inflation','Money buys less',lambda u:.9*math.exp(-1.1*u)),('Debt','debt','Costs more over time',lambda u:.25+.6*u*u),('Risk','investment risk','Value can go up or down',lambda u:.1+.8*rw[int(u*n)]))
    for i,(l,ph,s,f) in enumerate(Q): x=105+i*435;t0=w(ph)-.15;a=E(t,t0,.6);panel(c,x,230,405,520,a,18,True);T(c,l,x+36,305,42,IVO,'P',a,'l');T(c,s,x+36,350,25,GR,'r',a,'l');axis(c,x+36,x+369,690,a);p=path([(x+36+333*k/n,690-280*f(k/n)) for k in range(n+1)]);trim(c,p,S(t,t0+.15,1.1) if a>0 else 0,P(GOLD,a,5))
    note(c,1,'Shapes only, not real data')
@sc
def choices(c,t,D,w):
    bg(c,t+133);cam(c,t,D,1,1.03,30);n=60;X=lambda u:260+1330*u;Y=lambda q:720-q*440;t1,t2=w('informed decisions'),w('long-term');T(c,'Today',260,790,28,GR,'m',1);T(c,'Years ahead',1590,790,28,GR,'m',E(t,t2));axis(c,260,1620,740);note(c,1,'Concept, not a forecast')
    for f,col,l in((lambda u:.40-.30*u*u,GR,'Unplanned choices'),(lambda u:.40+.10*u+.40*u*u,GOLD,'Informed choices')): u=S(t,t1-.4,D*.62);trim(c,path([(X(i/n),Y(f(i/n))) for i in range(n+1)]),u,P(col,1,6));x,y=X(u),Y(f(u));glow(c,x,y,40,.6,col);c.drawCircle(x,y,9,P(IVO));T(c,l,1590,Y(f(1))+(-40 if col==GOLD else 66),34,IVO,'p',E(t,t2+.6),'r')
    c.drawCircle(260,Y(.40),14,P(GL));T(c,'One decision',300,Y(.40)-40,34,GL,'p',E(t,.3),'l')
@sc
def earnsave(c,t,D,w):
    bg(c,t+136,1.4);cam(c,t,D,1,1.06);[TR(c,l,(450,880,1405)[i],500,96,(IVO,IVO,GOLD)[i],'P',t,.2+.75*i) for i,l in enumerate(('EARN.','SAVE.','UNDERSTAND.'))];LN(c,W/2,570,W/2-560,570,GOLD,.8,2.5,S(t,1.6,1));LN(c,W/2,570,W/2+560,570,GOLD,.8,2.5,S(t,1.6,1));T(c,'Earning more',W/2-60,680,40,GR,'p',E(t,.4),'r');T(c,'≠',W/2,680,44,GOLD,'m',E(t,w('building financial')-.2));T(c,'financial stability',W/2+60,680,40,IVO,'p',E(t,w('building financial')),'l')
# ------------------------------------------------------------ combine
@sc
def fuse(c,t,D,w):
    bg(c,t+141,1.3);cam(c,t,D,1,1.05);t1=w('combining');u=S(t,t1-.2,2.4);cx,cy=W/2,440
    for i in range(5):
        g=-math.pi/2+i*2*math.pi/5+.35*u+t*.05;r=620-330*u;q=lambda j:(cx+r*(1.15-.15*u)*math.cos(g+j*2*math.pi/5),cy+r*(.52+.48*u)*math.sin(g+j*2*math.pi/5));x,y=q(0);[LN(c,x,y,*q(j),GOLD,.35*clamp(u*2-1),2) for j in(1,2)]
    for i,(k,l) in enumerate(SK): g=-math.pi/2+i*2*math.pi/5+.35*u+t*.05;r=620-330*u;x=cx+r*(1.15-.15*u)*math.cos(g);y=cy+r*(.52+.48*u)*math.sin(g);medal(c,x,y,86,k,E(t,.1*i),1)
    glow(c,cx,cy,300,.6*clamp(u*2-1));T(c,'YOU',cx,cy+22,62,IVO,'P',clamp(u*3-2))
@sc
def ainotes(c,t,D,w):
    bg(c,t+144);cam(c,t,D,1,1.05);chatwin(c,190,180,1540,620);T(c,'Interview notes',250,300,30,GR,'s',1,'l');N=['“Orders arrive by email, text and phone.”','“We lose about one a week.”','“Fridays are chaos.”'];[(R(c,250,330+i*110,620,88,0xFF29282A,E(t,.05+.1*i),10),T(c,s,276,384+i*110,26,IVO,'r',E(t,.05+.1*i),'l')) for i,s in enumerate(N)];arrow(c,900,490,1000,490,GOLD,1,4,S(t,.6,.5));T(c,'Organized by AI, checked by you',1040,300,30,GL,'s',E(t,.8),'l')
    for i,(a_,b_) in enumerate((('Problem','Orders in three places'),('Cost','Missed orders'),('First fix','One shared order list'))): u=E(t,1.0+.35*i);R(c,1040,330+i*110,630,88,0xFF2C2820,u,10);R(c,1040,330+i*110,630,88,GOLD,u*.7,10,1.5);T(c,a_,1066,384+i*110,26,GR,'m',u,'l');T(c,b_,1640,384+i*110,27,IVO,'s',u,'r')
@sc
def smallbudget(c,t,D,w):
    bg(c,t+147);cam(c,t,D,1,1.05);note(c);panel(c,330,180,1260,600);T(c,'Project budget',390,262,44,IVO,'P',1,'l');Q=[('Client payment',900,'+'),('Software',-60,''),('Set aside for tax',-225,''),('Emergency fund',-200,'')];b=0
    for i,(l,v,_) in enumerate(Q): u=E(t,.25+.4*i);y=350+i*72;T(c,l,390,y,32,IVO,'r',u,'l');T(c,('+' if v>0 else '−')+f'${abs(v)}',1530,y,32,GL if v>0 else IVO,'m',u,'r');LN(c,390,y+22,1530,y+22,DG,u*.7,1.2)
    u=E(t,2.0);T(c,'Left to reinvest or spend',390,700,34,GR,'s',u,'l');T(c,'$%d'%(415*u),1530,704,56,GL,'s',u,'r')
@sc
def paths(c,t,D,w):
    bg(c,t+150);cam(c,t,D,1,1.03)
    for i,(k,l1,l2,ph) in enumerate((('shop','Start a small','business','small business'),('user','Work as a','freelancer','freelancer'),('case','Grow in your','current job','more effective'),('bulb','Build your own','projects','your own projects'))): x=W/2+(i-1.5)*415;t0=max(w(ph)-.2,.15*i);u=E(t,t0,.7);panel(c,x-185,250+(1-u)*60,370,440,u,20,True);icon(c,k,x,400,1.6,GOLD,u,4,S(t,t0+.1,.8));T(c,l1,x,560,33,IVO,'s',u);T(c,l2,x,606,33,IVO,'s',u)
@sc
def thirty(c,t,D,w):
    bg(c,t+153);cam(c,t,D,1,1.04);t1=w('Spend thirty');T(c,'CHOOSE ONE SKILL',510,300,30,GR,'s',E(t,0),ls=5);medal(c,510,470,130,'data',E(t,0),1,S(t,0,.8));T(c,'30 days on the fundamentals',510,690,38,IVO,'p',E(t,t1))
    for i in range(30): x=940+(i%6)*135;y=220+(i//6)*116;u=E(t,.1+.012*i);d=S(t,t1+.09*i,.35);R(c,x,y,118,100,0xFF232226,u,10);R(c,x,y,118,100,GOLD if d>.5 else DG,u,10,1.6);R(c,x,y,118,100,GOLD,.20*d,10);T(c,str(i+1),x+16,y+34,22,GR,'m',u,'l');check(c,x+68,y+60,1.0,d)
@sc
def onething(c,t,D,w):
    bg(c,t+156);cam(c,t,D,1,1.05);u=S(t,.7,.9);[medal(c,W/2+(i-2)*(320),430-20*(i==2)*u,92*(1+.45*u*(i==2)-.12*u*(i!=2)),k,1-.55*u*(i!=2),1 if i==2 else 1-u) for i,(k,l) in enumerate(SK)];T(c,'Not everything at once.',W/2,760,52,IVO,'p',E(t,.4))
@sc
def lpbi(c,t,D,w):
    bg(c,t+159,1.4);cam(c,t,D,1,1.05);Q=['LEARN','PRACTICE','BUILD','IMPROVE'];z=62;ws=[tw(q,'P',z) for q in Q];g=(1640-sum(ws))/3;xs=[];x=140
    for v in ws: xs.append(x+v/2);x+=v+g
    for i,l in enumerate(Q): TR(c,l,xs[i],500,z,IVO if i<3 else GOLD,'P',t,.15+.5*i);arrow(c,xs[i]+ws[i]/2+26,479,xs[i+1]-ws[i+1]/2-26,479,GOLD,1,4,S(t,.5+.5*i,.4)) if i<3 else None
    q=skia.Path();q.moveTo(xs[3],560);q.cubicTo(xs[3],720,xs[0],720,xs[0],570);trim(c,q,S(t,2.2,1.4),P(GOLD,.55,3))
@sc
def logo(c,t,D,w):
    c.clear(0xFF0A0A0B);glow(c,W/2,430,900,.12+.16*S(t,0,1.6));k=1-S(t,D-1.0,1.0);cam(c,t,D,1,1.04);emblem(c,W/2,330,1.25,S(t,-.35,1.5));TR(c,'WEALTH & PRESTIGE',W/2,660,112,IVO,'P',t,.3,d=1.1);LN(c,W/2,715,W/2-330,715,GOLD,.9,2.5,S(t,1.0,1.1));LN(c,W/2,715,W/2+330,715,GOLD,.9,2.5,S(t,1.0,1.1));T(c,'BUSINESS  ·  MONEY  ·  GROWTH',W/2,775,28,GR,'m',E(t,1.5,1),ls=6);c.resetMatrix();p=P(0xFF000000,1-k);c.drawPaint(p)
def emblem(c,x,y,s=1,u=1):
    c.save();c.translate(x,y);c.scale(s,s);q=skia.Path();q.addCircle(0,0,104);trim(c,q,u,P(GOLD,1,3.5));q=skia.Path();q.addCircle(0,0,94);trim(c,q,u,P(GOLD,.5,1.4));g=P(GOLD,1,7);trim(c,path([(-56,-26),(-34,38),(-6,-26),(22,38),(56,-52)]),u,g);trim(c,path([(34,-50),(57,-54),(62,-31)]),clamp(u*3-2),P(GOLD,1,7));c.restore()
def frame(name,t,D,w,surf=None):
    s=surf or skia.Surface(W,H);c=s.getCanvas();c.save();SC[name](c,t,D,w);c.restore();c.resetMatrix();return s
# ------------------------------------------------------------ screens shown on 3D monitors
def screens(out):
    os.makedirs(out,exist_ok=True)
    def S_(n,f,w=1280,h=720): s=skia.Surface(w,h);c=s.getCanvas();c.clear(0xFF121214);f(c);s.makeImageSnapshot().save(f'{out}/{n}.png',skia.kPNG)
    r=np.random.default_rng(1)
    def dash(c):
        T(c,'Overview',50,70,36,IVO,'s',1,'l');[(R(c,50+i*400,105,380,130,0xFF232327,1,12),T(c,l,75+i*400,150,24,GR,'r',1,'l'),T(c,v,75+i*400,210,44,IVO,'s',1,'l')) for i,(l,v) in enumerate((('Orders','1,284'),('Revenue','$38.6k'),('Returns','31')))];R(c,50,260,780,410,0xFF232327,1,12);R(c,850,260,380,410,0xFF232327,1,12);v=np.cumsum(r.normal(.35,1,30));v=(v-v.min())/np.ptp(v);p=[(85+i*24.5,620-300*q) for i,q in enumerate(v)];c.drawPath(path(p),P(GOLD,1,6));axis(c,80,800,630);bars(c,880,630,320,300,[.4,.55,.5,.8,.95],lambda i:i>2,lambda i:1)
    def barsS(c): T(c,'Sales by product',50,75,40,IVO,'s',1,'l');bars(c,60,620,1160,470,[1,.9,.8,.32,.2,.14,.1,.06],lambda i:i<3,lambda i:1,[q[0] for q in PROD])
    def flow(c):
        B=[(80,290,'New order'),(400,160,'Save'),(400,420,'Notify'),(720,290,'Check'),(1010,290,'Done')];[c.drawPath(smooth([(a,b),(d,e)]),P(GOLD,1,5)) for a,b,d,e in((290,350,400,220),(290,350,400,480),(610,220,720,350),(610,480,720,350),(930,350,1010,350))];[(R(c,x,y,210,120,0xFF26262B,1,14),R(c,x,y,210,120,GOLD if i in(0,4) else GR,1,14,3),T(c,l,x+105,y+72,30,IVO,'s')) for i,(x,y,l) in enumerate(B)]
    def feed(c): [(R(c,20,20+i*330,560,310,(0xFF34415A,0xFF4A3A55,0xFF2E4B52,0xFF55423A)[i%4],1,20),c.drawCircle(70,70+i*330,26,P(IVO,.7)),R(c,110,55+i*330,240,24,IVO,.6,8),R(c,40,270+i*330,380,20,IVO,.35,8)) for i in range(4)]
    def pitch(c): T(c,'The idea in one line',640,150,52,IVO,'P');[(c.drawCircle(290+350*i,380,100,P(0xFF2A2824)),icon(c,k,290+350*i,380,1.5),T(c,l,290+350*i,550,36,IVO,'s')) for i,(k,l) in enumerate((('puz','Problem'),('bulb','Idea'),('up','Result')))]
    def call(c):
        c.clear(0xFF2B241C);glow(c,900,200,600,.6,0xFFB98A4A);c.drawOval(skia.Rect.MakeLTRB(400,470,880,1000),P(0xFF25272C));R(c,590,400,100,120,0xFF9A6B4A,1,40);c.drawOval(skia.Rect.MakeLTRB(535,190,745,450),P(0xFFA97852));c.drawArc(skia.Rect.MakeLTRB(520,160,760,430),180,180,True,P(0xFF1C1512));[c.drawPath(path(q),P(IVO,.8,4)) for q in([(60,110),(60,60),(130,60)],[(1150,60),(1220,60),(1220,110)],[(60,610),(60,660),(130,660)],[(1150,660),(1220,660),(1220,610)])]
    def chat(c):
        T(c,'Assistant',50,65,32,GR,'s',1,'l');R(c,560,110,670,80,0xFF3A3222,1,20);T(c,'Group these notes by customer',590,161,30,IVO,'r',1,'l');R(c,50,225,860,330,0xFF232327,1,20);[(c.drawCircle(95,280+i*62,7,P(GOLD)),T(c,s,122,291+i*62,29,IVO,'r',1,'l')) for i,s in enumerate(('Ana R.: 2 orders, 1 question','Ben K.: repair, waiting for a part','Carla M.: quote sent Monday','Please check Ben’s delivery date'))];R(c,50,610,1180,72,0xFF26262A,1,36);T(c,'Write a message',90,656,26,GR,'r',1,'l')
    def table(c): sheet(c,60,70,[('Customer','Request','Status')]+CU,3,[460,360,340],82,9,0,hcol=2)
    def nle(c):
        c.clear(0xFF101012);R(c,40,30,560,330,0xFF1D1C1C,1,6);R(c,640,30,600,330,0xFF3A2C1C,1,6);glow(c,980,150,300,.7);c.drawOval(skia.Rect.MakeLTRB(830,240,1050,420),P(0xFF1E1F24));c.drawCircle(940,190,58,P(0xFFA97852));R(c,620,360,640,80,0xFF101012,1,0);[R(c,60+(i%4)*132,50+(i//4)*98,120,84,(0xFF4A3A28,0xFF2B3238,0xFF5A4630)[i%3],1,5) for i in range(12)]
        for k in range(4):
            x=40
            while x<1200: w=r.uniform(60,230);R(c,x,400+k*74,min(w,1240-x)-5,62,(0xFF8A6A30,0xFF4A5560,0xFF6A645A,0xFF3C4A40)[k],1,5);[LN(c,x+8+j*7,431+k*74-abs(18*math.sin(j*1.7+x)),x+8+j*7,431+k*74+abs(18*math.sin(j*1.7+x)),IVO,.35,2) for j in range(int((min(w,1240-x)-18)/7))] if k>1 else None;x+=w
        LN(c,700,385,700,700,GL,1,4)
    def budget(c): sheet(c,60,60,[('Budget','Plan','Actual'),('Rent','1,100','1,100'),('Food','480','520'),('Transport','250','240'),('Savings','400','400'),('Other','500','610')],3,[520,320,320],92,9,0,hcol=2)
    for n,f in dict(dash=dash,bars=barsS,flow=flow,pitch=pitch,call=call,chat=chat,table=table,nle=nle,budget=budget).items(): S_(n,f)
    S_('feed',feed,600,1290)
