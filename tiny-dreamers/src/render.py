"""python render.py EP START END [STEP] [--w 720 --h 1280 --spp 5 --dir out/frames1]  (frame numbers, END exclusive)"""
import sys,time,argparse,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from act import *
import importlib
a=argparse.ArgumentParser();a.add_argument('ep',type=int);a.add_argument('a',type=int);a.add_argument('b',type=int);a.add_argument('step',type=int,nargs='?',default=1)
a.add_argument('--list');a.add_argument('--w',type=int,default=720);a.add_argument('--h',type=int,default=1280);a.add_argument('--spp',type=int,default=5);a.add_argument('--dir');a.add_argument('--threads',type=int,default=0);A=a.parse_args()
a_fixed=A.ep>2   # steady noise pattern: no shimmer in static areas
D=A.dir or f'{OUT}/frames{A.ep}';os.makedirs(D,exist_ok=True)
s,cam=reset(A.w,A.h,A.spp)
if A.threads: s.render.threads_mode='FIXED';s.render.threads=A.threads
E=importlib.import_module(f'ep{A.ep}').Ep(cam);print('built',flush=True)
for f in ([int(x) for x in A.list.split(',')] if A.list else range(A.a,A.b,A.step)):
    p=f'{D}/f{f:04d}.png'
    if os.path.exists(p): continue
    try: fd=os.open(p+'.lock',os.O_CREAT|os.O_EXCL);os.close(fd)
    except FileExistsError: continue
    t0=time.time();E.frame(f/30);s.cycles.seed=7 if a_fixed else f;s.render.filepath=p+'.tmp.png';bpy.ops.render.render(write_still=True)
    json.dump(E.meta,open(f'{D}/f{f:04d}.json','w'));os.replace(p+'.tmp.png',p);os.remove(p+'.lock');print('frame',f,round(time.time()-t0,2),flush=True)
