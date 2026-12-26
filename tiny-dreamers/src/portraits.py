import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *;import animals
n=sys.argv[1];O=os.environ.get('TD_OUT','out')+'/portrait';os.makedirs(O,exist_ok=True)
s,cam=reset(380,380,10);s.world.use_nodes=True;b=s.world.node_tree.nodes['Background'].inputs;b[0].default_value=(.85,.93,1,1);b[1].default_value=1.0;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
light('SUN',(-2,-3,3),4.2,(1,.93,.82),.2,tgt=(0,0,0));q=getattr(animals,n)()
for f in range(0,60,int(sys.argv[2]) if len(sys.argv)>2 else 1):
    p=f/60*2*np.pi;bl=max(0,1-abs(f-40)/3.)
    q.pose(yaw=.10*math.sin(p),head=(.10*math.sin(p),.04*math.sin(2*p),.10*math.sin(p+1)),blink=min(bl*1.5,1),smile=.8,jaw=.25+.12*math.sin(2*p),wideeye=.3,ears=.12*math.sin(2*p))
    if n=='Cow': aim(cam,(0,-2.4,.60),(0,-.2,.56),17)
    else: aim(cam,(0,-2.4,.02),(0,0,-.03 if n=='Duck' else .0),14.5 if n=='Duck' else 16)
    s.cycles.seed=f;s.render.filepath=f'{O}/{n}_{f:03d}.png';bpy.ops.render.render(write_still=True)
