"""python post.py EP [--still t] : grade, glow, kinetic type, 1080x1920 encode + audio mux."""
import sys,os,json,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
OUT=os.environ.get('TD_OUT','out');FONT=os.environ.get('TD_FONT','models/Baloo2.ttf');W,H=1080,1920
def pop(t,t0,d=.45):
    x=(t-t0)/d
    return 0. if x<=0 else 1. if x>2.4 else 1-math.exp(-5*x)*math.cos(9*x)
_c={}
def font(sz):
    f=ImageFont.truetype(FONT,sz);f.set_variation_by_axes([800]);return f
def glyph(ch,sz,fill,edge):
    k=(ch,sz,fill,edge)
    if k not in _c:
        f=font(sz);sw=max(int(sz*.085),6);w=int(f.getlength(ch))+sw*4+8;h=int(sz*1.7);I=Image.new('RGBA',(w,h));sh=Image.new('RGBA',(w,h));y=int(sz*.12)
        ImageDraw.Draw(sh).text((sw*2+4,y+int(sz*.07)),ch,font=f,fill=(30,20,60,150),stroke_width=sw,stroke_fill=(30,20,60,150));I.alpha_composite(sh.filter(ImageFilter.GaussianBlur(sz*.035)))
        d=ImageDraw.Draw(I);d.text((sw*2+4,y),ch,font=f,fill=edge,stroke_width=sw,stroke_fill=edge)
        g=Image.new('L',(w,h));ImageDraw.Draw(g).text((sw*2+4,y),ch,font=f,fill=255);yy=np.linspace(0,1,h)[:,None,None];a=np.array(fill)/255.;gr=np.clip((a*(1-.0*yy)+(1-a)*np.clip(.55-yy*1.2,0,1))*255,0,255).astype(np.uint8);G=Image.fromarray(np.broadcast_to(gr,(h,w,3)).copy()).convert('RGBA');G.putalpha(g);I.alpha_composite(G);_c[k]=(I,f.getlength(ch))
    return _c[k]
PAL=[(255,214,64),(255,140,180),(120,220,255),(170,235,110),(255,170,80),(200,165,255)];EDGE=(74,38,120)
def text(im,s,cx,cy,sz,t,t0,t1,fill=None,edge=EDGE,stag=.035,maxw=930,wob=1):
    if t<t0 or t>t1: return
    while font(sz).getlength(s)>maxw: sz-=4
    x=cx-font(sz).getlength(s)/2;out=min(max((t1-t)/.15,0),1)
    for i,ch in enumerate(s):
        gw=font(sz).getlength(ch)
        if ch!=' ':
            k=pop(t,t0+i*stag)*out
            if k>.03:
                I,_=glyph(ch,sz,fill or PAL[i%len(PAL)],edge);q=I.resize((max(int(I.width*k),1),max(int(I.height*k),1)),Image.LANCZOS)
                r=3.5*math.sin(t*3+i*.9)*wob;q=q.rotate(r,Image.BICUBIC,expand=True);yy=cy+7*math.sin(t*3.4+i*.7)*wob;im.alpha_composite(q,(max(int(x+gw/2-q.width/2),0),max(int(yy-q.height*.5),0)))
        x+=gw
def paste(im,I,cx,cy): im.alpha_composite(I,(int(cx-I.width/2),int(cy-I.height/2))) if cx-I.width/2>=0 and cy-I.height/2>=0 else None
_p={}
def portrait(n,f):
    k=(n,f%60)
    if k not in _p:
        a=Image.open(f'{OUT}/portrait/{n}_{f%60:03d}.png').convert('RGBA');_p[k]=a.resize((330,330),Image.LANCZOS)
    return _p[k]
def disc(n,f,col,D=300):
    S=D+40;I=Image.new('RGBA',(S,S));sh=Image.new('RGBA',(S,S));ImageDraw.Draw(sh).ellipse((20,28,S-20,S-12),fill=(30,20,60,120));I.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    q=Image.new('RGBA',(S*2,S*2));d=ImageDraw.Draw(q);d.ellipse((40,40,2*S-40,2*S-40),fill=(255,255,255,255));d.ellipse((62,62,2*S-62,2*S-62),fill=col+(255,));q=q.resize((S,S),Image.LANCZOS);I.alpha_composite(q)
    m=Image.new('L',(S*2,S*2));ImageDraw.Draw(m).ellipse((62,62,2*S-62,2*S-62),fill=255);m=m.resize((S,S),Image.LANCZOS);P=Image.new('RGBA',(S,S));p=portrait(n,f);P.alpha_composite(p,((S-330)//2,(S-330)//2+4));P.putalpha(Image.fromarray(np.minimum(np.array(P)[...,3],np.array(m))));I.alpha_composite(P);return I
def overlay(ep,im,t,f):
    if ep==1:
        text(im,"WHO'S INSIDE?",540,330,128,t,.95,2.98)
        text(im,"MOOO!",540,330,190,t,3.4,4.95,(255,255,255))
        for i,(n,w,col,c,t0) in enumerate((('Duck','DUCK?',(120,205,250),(255,214,64),7.55),('Cow','COW?',(140,215,120),(255,255,255),8.65),('Lion','LION?',(255,150,175),(255,170,80),9.75))):
            if t0<=t<15.0:
                k=pop(t,t0)*min((15.0-t)/.15,1);y=262+i*284;hl=1+.07*max(math.sin((t-t0)*math.pi/.9),0) if t<t0+.9 else 1
                if k>.03: D=disc(n,f+i*20,col,292);z=int(D.width*k*hl);paste(im,D.resize((z,z),Image.LANCZOS),300,y)
                text(im,w,640,y+6,128,t,t0+.12,14.98,c,maxw=460,wob=.4)
        text(im,"IT'S A COW!",540,300,140,t,17.2,18.40)
        text(im,"MOO! MOO!",540,300,150,t,18.65,20.0,(255,255,255))
        text(im,"GREAT GUESSING!",540,300,124,t,23.55,99)
    else:
        text(im,"FIND ALL",540,235,130,t,.5,2.98);text(im,"3 STARS!",540,385,150,t,.75,2.98,(255,214,64))
        text(im,"1!",540,300,300,t,7.5,8.98,(255,214,64));text(im,"2!",540,300,300,t,13.0,14.98,(255,214,64));text(im,"3!",540,300,300,t,18.0,19.98,(255,214,64))
        for i,(s,t0) in enumerate((("1",20.2),("2",20.68),("3",21.1))): text(im,s,290+i*250,300,250,t,t0,23.3,PAL[(0,1,2)[i]])
        for i,t0 in((0,20.68),(1,21.1)): text(im,"–",415+i*250,300,150,t,t0,23.3,(255,255,255))
        text(im,"YOU DID IT!",540,300,160,t,23.5,99)
CUTS={1:[90,180,450,600],2:[90,270,450,600]}
SHARP=(1.6,55,2);STEP=2
def plate(ep,f,D):
    if 'draft' in D: f-=f%STEP
    im=Image.open(f'{D}/f{f:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(*SHARP));a=np.asarray(im,np.float32)/255
    g=a@np.array((.3,.59,.11),np.float32);a=g[...,None]+(a-g[...,None])*1.04
    m=json.load(open(f'{D}/f{f:04d}.json'))
    sm=Image.fromarray((np.clip(a-.86,0,1)/.14*255).astype(np.uint8)).resize((W//8,H//8),Image.BOX).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC);a=1-(1-a)*(1-.10*np.asarray(sm,np.float32)/255)
    for x,y,r,b in m.get('halo',[]):
        R=max(r*H/2,8)*3.0;cx,cy=x*W,y*H;x0,x1,y0,y1=max(int(cx-R),0),min(int(cx+R),W),max(int(cy-R),0),min(int(cy+R),H)
        if x1<=x0 or y1<=y0: continue
        Y,X=np.mgrid[y0:y1,x0:x1];q=np.clip(1-np.hypot(X-cx,Y-cy)/R,0,1)**2.2*.62*min(b,1.5);s=a[y0:y1,x0:x1];a[y0:y1,x0:x1]=1-(1-s)*(1-q[...,None]*np.array((1,.84,.38)))
    Y,X=np.mgrid[-1:1:H*1j,-1:1:W*1j];v=1-.10*np.clip(np.hypot(X*.8,Y)-.75,0,1)**1.5;return np.clip(a*v[...,None],0,1).astype(np.float32)
def compose(ep,f,D):
    a=plate(ep,f,D)
    for c in CUTS[ep]:          # gentle 6-frame dissolve at scene changes
        if c<=f<c+6 and (os.path.exists(f'{D}/f{c-1:04d}.png') or 'draft' in D): k=(f-c+1)/7;k=k*k*(3-2*k);a=a*k+plate(ep,c-1,D)*(1-k)
    im=Image.fromarray((a*255+.5).astype(np.uint8)).convert('RGBA');overlay(ep,im,f/30,f);return im.convert('RGB')
if __name__=='__main__':
    ep=int(sys.argv[1])
    if len(sys.argv)>3:
        D=sys.argv[4]; [compose(ep,int(f),D).resize((360,640)).save(f'{OUT}/still{ep}_{int(f):04d}.png') for f in sys.argv[3].split(',')];sys.exit()
    from multiprocessing import Pool
    dr='draft' in sys.argv;D=f'{OUT}/draft{ep}' if dr else f'{OUT}/frames{ep}';o=f'{OUT}/'+{1:'Tiny_Dreamers_1_Pogos_Mystery_Box.mp4',2:'Tiny_Dreamers_2_Pogos_Hidden_Star_Adventure.mp4'}[ep]
    if dr: o=o.replace('.mp4','_DRAFT.mp4')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'{OUT}/ep{ep}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-maxrate','16M','-bufsize','32M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','256k','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-t','25','-movflags','+faststart',o],stdin=subprocess.PIPE)
    import functools
    with Pool(3) as P:
        for im in P.imap(functools.partial(compose,ep,D=D),range(750),chunksize=4): p.stdin.write(im.tobytes())
    p.stdin.close();print(p.wait(),o)
