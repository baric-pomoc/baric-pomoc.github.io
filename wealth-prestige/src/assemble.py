"""Final picture: motion graphics + interpolated 3D shots + titles + burned-in subtitles. assemble.py PART NPARTS | join"""
import sys,os,subprocess,json,re,numpy as np,cv2,skia,mg,plan,r3steps
from mg import *
O=os.environ['WP_OUT'];FPS=30;C=plan.cuts();NF=round(plan.TOTAL*FPS)
KEY=set("skill skills value problems problem communication sales artificial intelligence automation AI data analytical analysis content storytelling trust attention financial literacy income expenses assets liabilities emergency fund interest inflation debt risk money practice build learn insight decisions patterns spreadsheets SQL Python customers solve learning improving useful thirty fundamentals project demonstrate combine combining listening understanding explaining judgment experimenting".split())
def subs():
    o=[]
    for s in plan.TM.values():
        for x in s['sent']:
            w=x['text'].split();n=len(x['text']);k=max(1,-(-n//62));L=[[] for _ in range(k)];tot=0;j=0
            for i,q in enumerate(w):
                L[j].append(q);tot+=len(q)+1
                if j<k-1 and (tot>=n*(j+1)/k or (q[-1]==',' and tot>=n*(j+1)/k-14)): j+=1
            L=[l for l in L if l];t=x['t0'];d=x['t1']-x['t0']
            for l in L: z=len(' '.join(l))+1;e=t+d*z/(n+1);o.append([t,e,' '.join(l)]);t=e
            o[-1][1]+=.30
    for a,b in zip(o,o[1:]): a[1]=min(a[1],b[0])
    return o
SUB=subs()
def srt():
    h=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000);open(O+'/subtitles.srt','w').write('\n'.join(f'{i+1}\n{h(a)} --> {h(b)}\n{s}\n' for i,(a,b,s) in enumerate(SUB)))
def caption(c,t):
    for a,b,s in SUB:
        if a<=t<b:
            al_=min(clamp((t-a)/.12+.25),clamp((b-t)/.10+.2));W_=s.split(' ');z=44;sp=tw(' ','s',z);ws=[tw(q,'s',z) for q in W_];n=sum(ws)+sp*(len(W_)-1);x=W/2-n/2;y=992
            c.drawRoundRect(skia.Rect.MakeLTRB(x-34,y-54,x+n+34,y+24),16,16,P(0xFF08080A,.62*al_))
            for q,l in zip(W_,ws): k=re.sub(r"[^A-Za-z]","",q);T(c,q,x,y,z,0xFFF2CB72 if k in KEY or k.lower() in KEY else 0xFFFFFFFF,'s',al_,'l');x+=l+sp
            return
TITLE={'v_scroll':('VALUE CREATES OPPORTUNITY',None,'value'),'s1_shake':('UNDERSTAND. EXPLAIN. PERSUADE.',None,''),'f_sky':('YOUR NEXT SKILL COULD','CHANGE YOUR FUTURE.','')}
def overlay(c,n,t,D):
    if n not in TITLE: return
    a,b,_=TITLE[n];k=E(t,.35)*(1-S(t,D-.45,.4)*(n!='f_sky'));p=skia.Paint();y0=560 if not b else 60
    if n=='f_sky': p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,760)],[al(0xF0080605,k),al(0xC8080605,k),0],[0,.5,1]));c.drawPaint(p);TR(c,a,W/2,250,96,IVO,'P',t,.35);TR(c,b,W/2,370,96,0xFFFFDF9A,'P',t,.7)
    else: p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,600),skia.Point(0,1080)],[0,al(0xE0000000,k)]));c.drawPaint(p);TR(c,a,W/2,870,76,GL,'P',t,.3);LN(c,W/2-140,896,W/2+140,896,GOLD,.8*k,2.5,S(t,.7,.7))
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
class Shot:
    def __init__(s,n): s.n=n;s.st=r3steps.step(n);s.k={};s.f={}
    def key(s,k):
        if k not in s.k:
            p=f'{O}/k/{s.n}/{k:04d}.png'
            while not os.path.exists(p): k-=s.st;p=f'{O}/k/{s.n}/{k:04d}.png';assert k>=0,s.n
            a=cv2.imread(p);s.k[k]=a
            if len(s.k)>3: del s.k[min(s.k)]
            return a
        return s.k[k]
    def frame(s,i):
        a=i//s.st*s.st;u=(i-a)/s.st;A=s.key(a);up=lambda q:cv2.resize(q,(W,H),interpolation=cv2.INTER_LANCZOS4)
        if u==0: return s.post(up(A))
        B=s.key(a+s.st)
        if a not in s.f: g=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(A,B)];s.f={a:[cv2.resize(cv2.GaussianBlur(DIS.calc(*z,None),(0,0),1.5),(W,H))*np.float32(W/A.shape[1]) for z in(g,g[::-1])]+[up(A),up(B)]}
        fw,bw,A,B=s.f[a];x=cv2.remap(A,xx-fw[...,0]*u,yy-fw[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);y=cv2.remap(B,xx-bw[...,0]*(1-u),yy-bw[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return s.post(cv2.addWeighted(x,1-u,y,u,0))
    def post(s,a): a=lift(a,s.n);b=cv2.GaussianBlur(a,(0,0),1.6);a=cv2.addWeighted(a,1.45,b,-.45,0);h=cv2.resize(np.maximum(cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA).astype(np.float32)-150,0),(480,270));h=cv2.resize(cv2.GaussianBlur(h,(0,0),9),(W,H));return np.clip(a.astype(np.float32)*VIG+h*.55,0,255).astype(np.uint8)
LIFT={'f_street':(.47,.31,.62),'c_walk':(.52,.28,.8),'s4_write':(.48,.38,.76)};_l={}
def lift(a,n):
    """soft fill light on the face"""
    if n in('f_sky','f_sunrise'): m=np.clip((a[...,:1].astype(np.float32)-212)/25,0,1);return (a*(1-m*np.array([.34,.20,.02],np.float32))).astype(np.uint8) # warm sun
    if n not in LIFT: return a
    if n not in _l: x,y,g=LIFT[n];_l[n]=(np.exp(-(((xx/W-x)/.10)**2+((yy/H-y)/.20)**2))[...,None],np.array([255*(i/255)**g for i in range(256)],np.uint8))
    m,q=_l[n];return (a*(1-m)+cv2.LUT(a,q)*m).astype(np.uint8)
VIG=(1.06-.30*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.45,0,1)**1.5)[...,None]
SURF=skia.Surface(W,H);_s={};GRN=[np.random.default_rng(i).normal(0,1.3,(H//2,W//2)).astype(np.float32) for i in range(6)];GRN=[cv2.resize(g,(W,H))[...,None] for g in GRN]
def pic(i,f):
    c=C[i];l=max(f-round(c['t0']*FPS),0);t=l/FPS;D=c['t1']-c['t0']
    if c['kind']=='m': mg.frame(c['name'],t,D,plan.when(c),SURF);return SURF.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
    s=_s.setdefault(c['name'],Shot(c['name']));[_s.pop(k) for k in list(_s) if k!=c['name'] and len(_s)>2];return s.frame(l)
def closing(b,f,c0):
    """keep the closing title on the outgoing picture during the dissolve"""
    if c0['name']!='f_sky': return b
    c=SURF.getCanvas();c.resetMatrix();c.writePixels(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kOpaque_AlphaType),np.dstack([b,np.full((H,W),255,np.uint8)]).tobytes(),W*4,0,0)
    overlay(c,'f_sky',f/FPS-c0['t0'],c0['t1']-c0['t0']);return SURF.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def full(f,cap=True):
    t=f/FPS;i=max(k for k,c in enumerate(C) if round(c['t0']*FPS)<=f);X=8;a=pic(i,f);l=f-round(C[i]['t0']*FPS)
    if i and l<X: u=(l+1)/(X+1);u=u*u*(3-2*u);b=closing(pic(i-1,f),f,C[i-1]);a=cv2.addWeighted(a,u,b,1-u,0)
    a=np.clip(a.astype(np.float32)+GRN[f%6],0,255).astype(np.uint8);c=SURF.getCanvas();c.resetMatrix();c.writePixels(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kOpaque_AlphaType),np.dstack([a,np.full((H,W),255,np.uint8)]).tobytes(),W*4,0,0)
    if C[i]['kind']=='3': overlay(c,C[i]['name'],l/FPS,C[i]['t1']-C[i]['t0'])
    if cap: caption(c,t)
    return SURF.toarray(colorType=skia.kBGRA_8888_ColorType)
if __name__=='__main__':
    if sys.argv[1]=='srt': srt()
    elif sys.argv[1]=='still': [cv2.imwrite(f'{sys.argv[3]}/s{x}.png',full(int(float(x)*30))[...,:3]) for x in sys.argv[2].split(',')]
    else:
        p,n=int(sys.argv[1]),int(sys.argv[2]);M_=int(sys.argv[3]) if len(sys.argv)>3 else NF;a,b=M_*p//n,M_*(p+1)//n;OUT=O+('/pv' if M_<NF else '/part');cv2.setNumThreads(1)
        ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r 30 -i - -c:v libx264 -preset medium -crf 19 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -g 60 -threads 2 {OUT}{p:02d}.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): ff.stdin.write(full(f).tobytes())
        ff.stdin.close();ff.wait();print('PART',p,'ok',flush=True)
