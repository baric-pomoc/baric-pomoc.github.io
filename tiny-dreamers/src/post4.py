"""python post4.py EP [draft] | EP --still f,f,.. DIR : titles, number tags, subtitles, grade and encode for episodes 3-6."""
import post;from post import *;from story import DURS,CUTX
post.SHARP=(1.3,38,2);WH=(255,255,255);YE=(255,214,64)
CUTS.update({e:[round(c*30) for c in v] for e,v in CUTX.items()})
KEY={3:('duck','cow','cat','moo','guess','guessing'),4:('fruits','fruit','missing','remember','banana','memory','one'),5:('little','duck','one','two','three','four','five','did'),7:('missing','circle','star','next','help','thinking','did'),8:('raining','need','rain','one','help','umbrella','boots','splish','splash','ready'),6:('play','mine','two','blocks','together','okay','sharing','fun')}
SUBY={3:1610,4:1600,5:1655,6:1690,7:1700,8:1690}
def subs(ep):
    L=json.load(open(f'{OUT}/subs{ep}.json'));O=[]
    for i,(a,b,w,tx) in enumerate(L):
        if tx in("It's a cow!","Sharing is fun!"): continue          # already the big title at that moment
        nx=L[i+1][0] if i+1<len(L) else 99;O.append([a-.05,min(b+.45,nx-.04),[(tx,a)]])
    if ep==5:                                                         # counting aloud is one growing line
        O=[o for o in O if not(4.<o[0]<7 or 8<o[0]<12 or 16<o[0]<20)]
        O+=[[4.4,6.9,[("One...",4.45),("two!",5.75)]],[8.55,11.8,[("Three...",8.6),("four!",10.45)]],[16.55,19.95,[(x,t) for x,t in zip(("One,","two,","three,","four,","five!"),(16.6,17.25,17.9,18.55,19.2))]]]
    if ep==7:
        O=[o for o in O if not 4.5<o[0]<7.5];O+=[[4.7,7.55,[(x,l) for x,l in zip(("Circle,","star,","circle,","star..."),(4.75,5.45,6.10,6.80))]]]
    return O
_s={}
def subline(ep,seg,t):
    """rounded, outlined sentence with coloured key words; words of a counted line switch on one by one"""
    words=[(w,t0) for tx,t0 in seg for w in tx.split()];st=tuple((w,t>=t0-.03) for w,t0 in words)
    if (ep,st) in _s: return _s[ep,st]
    sz=88;f=font(sz);sp=f.getlength(' ')
    while sum(f.getlength(w) for w,_ in words)+sp*(len(words)-1)>940: sz-=3;f=font(sz);sp=f.getlength(' ')
    TW=sum(f.getlength(w) for w,_ in words)+sp*(len(words)-1);w_=int(TW)+80;h=int(sz*1.75);I=Image.new('RGBA',(w_,h));sh=Image.new('RGBA',(w_,h));sw=int(sz*.13);x=40;y=int(sz*.16)
    ds,d=ImageDraw.Draw(sh),ImageDraw.Draw(I);xs=[]
    for w,on in st: xs.append(x);x+=f.getlength(w)+sp
    for (w,on),X in zip(st,xs):
        if on: ds.text((X,y+6),w,font=f,fill=(20,12,45,170),stroke_width=sw,stroke_fill=(20,12,45,170))
    I.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    for (w,on),X in zip(st,xs):
        if on: d.text((X,y),w,font=f,fill=EDGE,stroke_width=sw,stroke_fill=EDGE)
    for (w,on),X in zip(st,xs):
        if on: d.text((X,y),w,font=f,fill=YE if w.strip('.,!?').lower() in KEY[ep] else WH)
    _s[ep,st]=I;return I
def subtitle(ep,im,t):
    for a,b,seg in SUB[ep]:
        if a<=t<=b:
            k=min(.80+.20*pop(t,a,.3),1.06)*(1 if t<b-.10 else 1-.15*(1-(b-t)/.10));al=min((t-a)/.08,(b-t)/.10,1);I=subline(ep,seg,t);q=I.resize((int(I.width*k),int(I.height*k)),Image.LANCZOS)
            if al<1: A=np.array(q);A[...,3]=(A[...,3]*max(al,0)).astype(np.uint8);q=Image.fromarray(A)
            im.alpha_composite(q,(max(int(540-q.width/2),0),int((1785 if ep==8 and t>19 else SUBY[ep])-q.height/2)))
TAG=[(255,214,64),(120,220,255),(255,140,180),(170,235,110),(255,206,40)]
def overlay4(ep,im,t,f):
    D=DURS[ep]
    if ep==3:
        text(im,"WHO SAID MOO?",540,330,132,t,.12,2.96)
        for i,(n,w,col,c,t0) in enumerate((('Duck','DUCK?',(120,205,250),YE,3.38),('Cow','COW?',(140,215,120),WH,4.70),('Cat','CAT?',(255,170,195),(255,176,92),5.88))):
            if t0<=t<10.98:
                still=1-min(max((t-7.4)/.5,0),1)*(1-min(max((t-10.5)/.4,0),1));k=pop(t,t0)*min((10.98-t)/.15,1);x=198+i*342;y=330;hl=1+.09*max(math.sin((t-t0-.1)*math.pi/.5),0)*(t<t0+1.1)
                if k>.03: d=disc(n,f+i*20,col,310);z=int(d.width*k*hl);paste(im,d.resize((z,z),Image.LANCZOS),x,y+4*math.sin(t*2.2+i)*still)
                text(im,w,x,565,104,t,t0+.10,10.96,c,maxw=330,wob=.4*still)
        text(im,"IT'S A COW!",540,330,150,t,13.86,15.55);text(im,"MOO! MOO!",540,330,160,t,15.72,17.05,WH);text(im,"YOU DID IT!",540,330,158,t,20.55,99)
    if ep==4:
        text(im,"REMEMBER",540,235,146,t,1.05,3.96);text(im,"THE FRUITS!",540,395,146,t,1.35,3.96,YE)
        text(im,"WHAT'S",540,235,150,t,9.9,12.98);text(im,"MISSING?",540,400,164,t,10.1,12.98,YE)
        text(im,"BANANA!",540,320,190,t,19.1,21.9,YE);text(im,"YOU",540,235,150,t,22.95,99);text(im,"FOUND IT!",540,400,164,t,23.1,99,YE)
    if ep==5:
        text(im,"LET'S COUNT!",540,330,150,t,.35,2.96);text(im,"5!",540,300,430,t,13.45,15.94,(255,206,40))
        for n,x,y,a,b,big in json.load(open(f"{DIR}/f{f-f%post.STEP if 'draft' in DIR else f:04d}.json")).get('tag',[]): text(im,n,x*W,(y*H if big==1 else max(y*H,1208))-(26 if big==1 else 0),{0:146,1:236,2:146}[big],t,a-(1.2 if big==2 else .05),b,TAG[int(n)-1],wob=.35)
        text(im,"AWESOME",540,235,158,t,20.3,99);text(im,"COUNTING!",540,400,158,t,20.5,99,YE)
    if ep==6:
        text(im,"TEAMWORK!",540,300,170,t,20.12,21.96);text(im,"SHARING",540,235,158,t,22.95,99);text(im,"IS FUN!",540,400,170,t,23.25,99,YE)
    if ep==7:
        text(im,"WHAT COMES",540,170,138,t,1.75,3.97);text(im,"NEXT?",540,318,150,t,1.95,3.97,YE)
        for x,y,i,t0 in json.load(open(f"{DIR}/f{f-f%post.STEP if 'draft' in DIR else f:04d}.json")).get('lab',[]): text(im,("CIRCLE","STAR","CIRCLE","STAR","?")[i],x*W,y*H+4,(58,62,58,62,96)[i],t,t0,8.97,((130,205,255),YE,(130,205,255),YE,WH)[i],maxw=190,wob=.2)
        text(im,"CIRCLE!",540,235,200,t,17.45,18.97,(120,205,255));text(im,"YOU",540,170,150,t,20.9,99);text(im,"SOLVED IT!",540,322,158,t,21.05,99,YE)
    if ep==8:
        text(im,"RAINY DAY!",540,300,170,t,2.3,3.97,(135,210,255))
        text(im,"WHICH ONE",540,190,140,t,6.0,8.97);text(im,"DO WE NEED?",540,340,140,t,6.2,8.97,YE)
        text(im,"UMBRELLA +",540,190,136,t,14.35,18.97,(255,150,190));text(im,"RAIN BOOTS!",540,335,136,t,15.2,18.97,YE)
        text(im,"RAINY DAY",540,165,146,t,20.0,99,(135,210,255));text(im,"ADVENTURE!",540,312,150,t,20.2,99,YE)
    subtitle(ep,im,t)
post.overlay=overlay4;SUB={};DIR=''
def init(ep,D,step=2):
    global DIR;DIR=D;SUB[ep]=subs(ep);post.STEP=step
def one(a): return compose(*a)
FILE={3:'CAN_YOU_GUESS_WHO_SAYS_MOO',4:'WHICH_FRUIT_DISAPPEARED',5:'CAN_YOU_COUNT_TO_FIVE',6:'SHARING_IS_FUN',7:'CAN_YOU_SOLVE_POGOS_PUZZLE',8:'WHAT_DO_WE_NEED_ON_A_RAINY_DAY'}
if __name__=='__main__':
    ep=int(sys.argv[1])
    if '--still' in sys.argv:
        D=sys.argv[4];init(ep,D);[compose(ep,int(f),D).save(f'{OUT}/still{ep}_{int(f):04d}.png') for f in sys.argv[3].split(',')];sys.exit()
    from multiprocessing import Pool
    dr='draft' in sys.argv;D=f'{OUT}/draft{ep}' if dr else f'{OUT}/frames{ep}';T=DURS[ep];N=round(T*30);init(ep,D,3 if dr else 1);o=f'{OUT}/{FILE[ep]}'+('_DRAFT' if dr else '')+'.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'{OUT}/ep{ep}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast' if dr else 'medium','-crf','26' if dr else '17','-maxrate','18M','-bufsize','36M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','256k','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-t',str(T),'-movflags','+faststart',o],stdin=subprocess.PIPE)
    with Pool(4,init,(ep,D,3 if dr else 1)) as P:
        for im in P.imap(one,((ep,f,D) for f in range(N)),chunksize=4): p.stdin.write(im.tobytes())
    p.stdin.close();print(p.wait(),o)
