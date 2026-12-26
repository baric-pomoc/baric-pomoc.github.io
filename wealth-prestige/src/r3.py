"""Render 3D keyframes: r3.py [shots...|all] [--step n]. Keyframes every STEP output frames (in-betweens come from optical flow in assemble.py)."""
import sys,json,argparse,time;from sets import *;import plan
A=argparse.ArgumentParser();A.add_argument('shots',nargs='*');A.add_argument('--w',type=int,default=1152);A.add_argument('--spp',type=int,default=5);A.add_argument('--max',type=int,default=0);a=A.parse_args()
O=os.environ['WP_OUT']+'/k/'
from r3steps import step
if __name__=='__main__':
    for c in plan.cuts():
        n=c['name']
        if c['kind']!='3' or (a.shots and a.shots!=['all'] and n not in a.shots): continue
        N=round((c['t1']-c['t0'])*30)+14;st=step(n);ks=list(range(0,N+st,st));d=O+n;os.makedirs(d,exist_ok=True)
        todo=[k for k in ks if not os.path.exists(f'{d}/{k:04d}.png')]
        if not todo: continue
        s,cam=reset(a.w,a.w*9//16,a.spp*(2 if n in('s5_jar','f_desk') else 1));base_mats();an=R[n](s,cam);t0=time.time()
        for j,k in enumerate(todo[:a.max or None]):
            lk=f'{d}/{k:04d}.lock'
            try: os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
            if not os.path.exists(f'{d}/{k:04d}.png'): Fig.T=k/30;an(k/N,k/30);s.render.filepath=f'{d}/{k:04d}.t.png';bpy.ops.render.render(write_still=True);os.replace(s.render.filepath,f'{d}/{k:04d}.png')
            os.remove(lk);print('K',n,k,round((time.time()-t0)/(j+1),2),flush=True)
