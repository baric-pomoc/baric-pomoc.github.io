"""Edit, grade, titles, subtitles; 1920x1080. usage: edit.py <frames dir> <audio dir> <font dir> <out> still t1 t2 ... | dense (lists the in-between moments of fast shots still to render) | part k n (encodes the k-th of n parts) | join n"""
import sys, os, re, json, glob, math, subprocess, numpy as np, cv2; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE+'/../four-shorts']
from PIL import Image, ImageDraw, ImageFont; import graphics as g; from cuts import CUTS as C, N, D, FPS
FR, AU, FT, OUT, MODE, *A = sys.argv[1:]; W, H = 1920, 1080; V = 0; g.X.FT[0] = FT; cv2.setNumThreads(1); CUTS = [(round(t*FPS), *r) for t, *r in C]; five = None
parts = lambda n: [q.split(':')[0].rstrip('+') for q in n.split('|')]
s = open(HERE+'/../four-shorts/edit.py').read(); cut = lambda a, b: s[s.index(a):s.index(b)]
clamp, ss, out = g.clamp, g.ss, g.out; have = {n: sorted(int(re.search(r'_(\d{4})\.png$', p)[1]) for p in glob.glob(f'{FR}/{n}_????.png')) for c in CUTS for n in parts(c[1]) if n[:2] != 'g_'}; raw, flows = {}, {}
exec(cut('def src(n, f):', 'yy, xx = np.mgrid').replace('len(raw) > 7', 'len(raw) > 9').replace('len(flows) > 2', 'len(flows) > 4')); exec(cut('f_ = lambda n, s:', 'def shade(x').replace('[240, 246, 250.]', '[240, 246, 250.]'))
flowed = footage; WANT = {}
def footage(n, f):
    """Fast action is filmed at every moment the edit shows ('dense' lists what is still missing); slow shots are interpolated."""
    L = have[n]; f = round(max(L[0], min(f, L[-1])), 3); a = max(x for x in L if x <= f); b = min([x for x in L if x > a] or [a])
    if b-a != 1 or min(f-a, b-f) < .04: return flowed(n, f)
    p = f'{FR}/{n}_{f:08.3f}.png'
    if MODE == 'dense': WANT.setdefault(n, {})[f'{f:.3f}'] = os.path.exists(p); return src(n, a)
    return cv2.imread(p).astype(np.float32) if os.path.exists(p) else flowed(n, f)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = (1-.40*np.clip((((xx-W/2)/(W*.64))**2+((yy-H*.5)/(H*.80))**2)-.38, 0, 1))[..., None]; rg = np.random.default_rng(1); GR = [cv2.GaussianBlur(rg.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .7)[..., None]*2.4 for _ in range(6)]
SOFT = {'q_buy', 'w_keep', 'm_screen', 'm_work', 'm_read', 'n_ask', 'n_build', 'k_review', 'd_work', 'p_calm', 's_present', 'b_bills', 'n_folio'}; WARM = {'l_pent', 'b_raise', 'b_home', 'p_scroll', 'c_scroll', 'i_look', 'i_pull', 'q_office', 'w_sky', 'b_sun', 'c_home', 'c_free', 'w_free', 'n_final', 'p_box', 'i_phone'}; GAIN = {'d_night': 1.12, 'q_face': 1.08, 'q_shock': 1.08, 'n_modest': 1.05}
def black_paint(x): m = x.mean(2, keepdims=True); k = np.clip((x[..., :1]-x[..., 2:])*9, 0, 1)*np.clip((yy[..., None]-470)/50, 0, 1); return x*(1-k)+(m*np.array([1.03, .99, .97], np.float32))**1.15*.9*k      # the car stays black under a blue sky
def grade(im, n):
    x = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); x += (x-cv2.GaussianBlur(x, (0, 0), 1.7))*.6; q = cv2.resize(np.clip(im-172, 0, None), (W//6, H//6), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(q, (0, 0), 7)+.6*cv2.GaussianBlur(q, (0, 0), 24); x += cv2.resize(b, (W, H))*(.24 if n in SOFT else .32 if n in WARM else .65); x = np.clip(x*GAIN.get(n, 1), 0, 255)/255; x = black_paint(x) if n == 'l_coast' else x; x = np.clip(x*np.array([.945, .99, 1.025], np.float32), 0, 1); x = x*.84+.16*(x*x*(3-2*x)); return x*255
START = {'p_prod+': .45, 'l_desk+': 0}      # a second visit to a set picks up where the first one left off
ZOOM = {'p_prod+': 1.32}
def clip(n, i, ln):
    """Frame i of a shot that stays ln frames on screen; slow shots stretch a little so nothing ever freezes."""
    m = n.rstrip('+')
    if m[:2] == 'g_': return g.G[m](i)
    L = have[m]; a = START.get(n, 0)*L[-1]; last = L[-1]; k = min(1, (last-a)/max(1, ln-1)); x = grade(footage(m, a+i*k), m); z = ZOOM.get(n)
    if z: x = cv2.warpAffine(x, np.float32([[z, 0, W/2*(1-z)], [0, z, H*.45*(1-z)]]), (W, H), flags=cv2.INTER_CUBIC)
    return x
LAB = {1: None}
def shot(j, i):
    c = CUTS[j]; n = c[1]; nx = CUTS[j+1] if j+1 < len(CUTS) else None; ln = (nx[0] if nx else N)-c[0]+((nx[2] if len(nx) > 2 else 0) if nx else 0); f = i-c[0]
    if '|' not in n: return clip(n, f, ln)
    x = np.zeros((H, W, 3), np.float32); o = out((f+3)/12); hw = W//2
    for s_, q in enumerate(n.split('|')): m, u = q.split(':'); im = clip(m, f, ln); a = int(clamp(float(u)*W-hw/2, 0, W-hw)); dy = int((1-o)*H*.5)*(1 if s_ else -1); x[:, s_*hw:(s_+1)*hw] = np.roll(im[:, a:a+hw], dy, 0)*(.35+.65*o)
    x[:, hw-3:hw+3] = np.array([110, 184, 226.]); return x
SUBS = json.load(open(f'{AU}/timeline.json'))['subs']; F = f_('interb', 50)
def subtitle(x, t):
    c = next((c for c in SUBS if c['a'] <= t < c['b']), None)
    if not c: return
    P = [(p, i % 2 == 1) for i, p in enumerate(c['s'].split('*')) if p]; w = sum(F.getlength(p) for p, _ in P)/2+34; al = clamp((t-c['a'])/.1+.3); y = 985; y0, y1, xa, xb = y-42, y+42, int(W/2-w), int(W/2+w); m = Image.new('L', (xb-xa, y1-y0)); ImageDraw.Draw(m).rounded_rectangle((0, 0, xb-xa-1, y1-y0-1), 18, 255); x[y0:y1, xa:xb] *= 1-(np.asarray(m, np.float32)/255*.62*al)[..., None]; u = W/2-w+34
    for p, gd in P: l = F.getlength(p); draw(x, layer(p, 'interb', 50, gd), u+int(l)/2, y, al); u += l
TITLES = [(4.55, 6.95, 470, [('YOUR MINDSET', 0, 0, 132), ('IS KEEPING YOU POOR.', 1, .35, 148)]), (68.9, 72.75, 128, [('MORE INCOME ≠ MORE WEALTH.', 1, 0, 104)]), (53.95, 56.9, 800, [('LIFESTYLE INFLATION', 1, 0, 92)])]
def titles(x, t):
    for a, b, y, L in TITLES:
        if a <= t < b:
            o = (1-ss(b-.25, b, t)); k = clamp((t-a)/.3)*o; h = 190 if len(L) > 1 else 90; x *= (1-.58*k*np.exp(-((yy[:, :1]-y)/h)**4))[..., None] if len(L) > 1 or y > 600 else 1
            for j, (s_, gd, d, z) in enumerate(L): q = out((t-a-d)/.55); draw(x, layer(s_, 'dm', z, bool(gd)), W/2, y+(j-(len(L)-1)/2)*168+(1-q)*20, q*o, 1.03-.03*q)
def rule(x, y, w, k, a=1):
    if k > 0: q = np.clip(1-np.abs(np.arange(W)-W/2)/(w/2*k+1), 0, 1)**.6*a; x[y:y+3] += (np.array([138, 203, 233])-x[y:y+3])*q[None, :, None]
def final(x, t):
    """Last card over the sunset city."""
    t0 = 155.5
    if t < t0: return
    k = ss(t0, t0+1, t); x *= (1-k*(.44+.16*np.exp(-((yy[:, :1]-430)/300)**2)))[..., None]; q = out((t-t0-.1)/.7); draw(x, layer('BUILD WEALTH.', 'dm', 176, True), W/2, 330+(1-q)*24, q, .97+.004*(t-t0)); q = out((t-t0-.8)/.7); draw(x, layer('NOT APPEARANCES.', 'dm', 132), W/2, 512+(1-q)*24, q, .97+.004*(t-t0)); rule(x, 628, 900, out((t-t0-1.3)/.9))
    q = g.spring((t-t0-2.3)/.5)
    if t > t0+2.3: g.put(x, g.card('sub', 380, 96, lambda p: p.t(190, 48, 'SUBSCRIBE', 44, OFFW, a='mm'), 48, (176, 30, 22), (220, 60, 46), 255), W/2, 728, .8+.2*q, clamp((t-t0-2.3)/.15))
    draw(x, layer('for more insights on money, wealth and financial freedom', 'inter', 44), W/2, 832, ss(t0+2.7, t0+3.3, t)); draw(x, layer('WEALTH & PRESTIGE', 'cinzel', 54, True, 6), W/2, 972, ss(t0+3.3, t0+4, t))
OFFW = (250, 248, 244)
def over(x, n, f, t):
    if n == 'b_home': g.tag(x, f, 'Bigger apartment', '+$1,150 / mo', t=22, cx=1420, cy=820, w=800)
    if n == 'b_buy': g.tag(x, f, 'Newer car', '+$740 / mo', t=8, cx=1440, cy=820, w=700)
    if n == 'b_shop': g.tag(x, f, 'Better clothes', '+$320 / mo', t=6, cx=1420, cy=820, w=740)
    if n == 'p_prod+': g.tag(x, f, 'New lifestyle', '+$2,210 / mo', t=16, cx=1400, cy=820, w=800)
    if n == 'n_wallet': g.tag(x, f, 'Left this month', '$38', t=34, cx=1440, cy=170, w=640)
    if n == 'q_buy': g.tag(x, f, 'Order placed', '−$24.50', t=26, cx=560, cy=190, w=660)
    if n == 'l_coast': g.tag(x, f, 'Car loan left to pay', '$86,400', t=20, cx=520, cy=190, w=780)
    if n == 'n_folio': pass
    if n == 'c_home': g.income(x, f)
    if '|' in n:
        for q, (s_, c) in enumerate((('SPENDING', g.RED), ('INVESTING', g.GREEN))): a = clamp((f-8)/8); g.put(x, g.card('lb'+s_, 330, 76, lambda p: p.t(165, 38, s_, 38, c, a='mm'), 38, edge=c), W/4+q*W/2, 90, 1, a)
def frame(i):
    t = i/FPS; j = max(q for q in range(len(CUTS)) if CUTS[q][0] <= i); c = CUTS[j]; d = c[2] if len(c) > 2 else 0; f = i-c[0]; x = shot(j, i).copy()
    if f < d: k = ss(-1, d, f); y = shot(j-1, i).copy(); over(y, CUTS[j-1][1], i-CUTS[j-1][0], t); over(x, c[1], f, t); x = x*k+y*(1-k)
    else: over(x, c[1], f, t)
    x *= VIG; titles(x, t); final(x, t); subtitle(x, t); x *= ss(-3, 9, i)*(1-ss(N-16, N, i)*.97); x += GR[i % 6]*(1-.5*(x/255)); return np.clip(x, 0, 255).astype(np.uint8)
if MODE == 'still':
    for t in A: cv2.imwrite(f'{OUT}_{float(t):06.2f}.jpg', frame(round(float(t)*FPS)))
elif MODE == 'dense':      # shots and in-between moments to render with scenes.py
    grade = lambda im, n: im; src = lambda n, f: None; flow = None; flowed = lambda n, f: None
    for j, c in enumerate(CUTS):
        nx = CUTS[j+1] if j+1 < len(CUTS) else (N, '', 0); ln = nx[0]-c[0]+(nx[2] if len(nx) > 2 else 0)
        for q in c[1].split('|'):
            if q[:2] != 'g_' and q.split(':')[0] not in ZOOM: [clip(q.split(':')[0], i, ln) for i in range(ln)]
    for n, v in WANT.items(): print(n, *[f for f, ok in v.items() if not ok])
elif MODE == 'part':
    k, n = map(int, A); a, b = N*k//n//30*30, N if k == n-1 else N*(k+1)//n//30*30
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-threads', '1', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{OUT}.part{k}.mp4'], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
else:
    n = int(A[0]); open(OUT+'.txt', 'w').write(''.join(f"file '{OUT}.part{k}.mp4'\n" for k in range(n))); sys.exit(subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', OUT+'.txt', '-i', f'{AU}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '320k', '-t', str(D), '-movflags', '+faststart', OUT]).returncode)
