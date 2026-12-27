"""1280x720 thumbnail: rendered 3D scene + type."""
from sets import *
import mg,skia,cv2;from mg import *
O=os.environ['WP_OUT'];s,cam=reset(1280,720,40);base_mats();office('dawn',7);desk((0,0,0),2.2,.8);laptop((.10,-.06,.753),math.pi,scr('flow'));monitor((.86,.14,.753),-.38,scr('bars',1.9),.62,.36);chair((0,.64,0));d=Fig('daniel');lights('night',(0,.45,1.25));area((-1.2,-1.7,1.9),(0,.5,1.35),62,1.8,(1,.93,.84));sun((.35,-1,-.25),1.5,(1,.66,.36),.12);Fig.T=1
d.pose(loc=(0,.60,0),sit=.46,lean=.10,head=(-.10,.02,.03),hands=((-.19,-.44,.80),(.17,-.44,.80)),hk=('relax','relax'),palm=((.2,.2,-1),(-.2,.2,-1)));aim(cam,(-.42,-1.62,1.34),(-.36,.45,1.22),38,(0,.45,1.38),2.4)
s.render.filepath=O+'/th.png';bpy.ops.render.render(write_still=True);a=cv2.resize(cv2.imread(O+'/th.png'),(1920,1080),interpolation=cv2.INTER_CUBIC)
S_=skia.Surface(W,H);c=S_.getCanvas();c.writePixels(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kOpaque_AlphaType),np.dstack([a,np.full((H,W),255,np.uint8)]).tobytes(),W*4,0,0)
p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(1150,0)],[0xF60A0A0B,0xE00A0A0B,0x00000000],[0,.55,1]));c.drawPaint(p);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,760),skia.Point(0,1080)],[0,0xA0000000]));c.drawPaint(p)
T(c,'LEARN THESE',90,330,150,0xFFFFFFFF,'b',1,'l');T(c,'5',80,790,500,0xFFE9BC55,'b',1,'l');T(c,'SKILLS',420,610,186,0xFFFFFFFF,'b',1,'l');R(c,424,668,560,12,0xFFE9BC55,1,6);T(c,'for 2027',424,782,92,0xFFF4D68A,'b',1,'l');T(c,'WEALTH & PRESTIGE',94,985,40,0xFFE8DFCC,'P',1,'l',4)
b=S_.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite(O+'/thumbnail.png',cv2.resize(b,(1280,720),interpolation=cv2.INTER_AREA))
