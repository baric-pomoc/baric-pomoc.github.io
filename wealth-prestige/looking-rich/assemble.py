"""Edit, grade, titles, subtitles and logo; pipes 450 finished frames to ffmpeg. usage: assemble.py <frames dir> <audio dir> <font dir> <out.mp4> [still t1 t2 ...]"""
import sys, os, re, json, glob, subprocess, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont, ImageFilter
FR, AU, FT, OUT = sys.argv[1:5]; ST = sys.argv[6:] if len(sys.argv) > 5 and sys.argv[5] == 'still' else None; W, H, FPS, N = 1080, 1920, 30, 450; cv2.setNumThreads(2)
CUTS = [(0, 'watch'), (45, 'car'), (90, 'enter'), (120, 'card'), (150, 'bags'), (180, 'notes'), (210, 'book'), (240, 'charts'), (270, 'office'), (330, 'window')]
clamp = lambda x, a=0, b=1: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k*k*(3-2*k))(clamp((x-a)/(b-a))); out = lambda x: 1-(1-clamp(x))**3
# ---- footage: rendered frames plus motion-compensated in-betweens
have = {n: sorted(int(re.search(r'_(\d{4})\.png$', p)[1]) for p in glob.glob(f'{FR}/{n}_????.png')) for _, n in CUTS}; raw, flows = {}, {}
def src(n, f):
    if (n, f) not in raw:
        for k in [k for k in raw if k[0] != n and k != ('watch', 0)] + ([sorted(k for k in raw if k[0] == n)[0]] if sum(k[0] == n for k in raw) > 3 else []): raw.pop(k, None)
        raw[n, f] = cv2.imread(f'{FR}/{n}_{f:04d}.png').astype(np.float32)
    return raw[n, f]
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def flow(n, a, b):
    if (n, a, b) not in flows:
        flows.clear(); A, B = (cv2.cvtColor(cv2.resize(src(n, f), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).astype(np.uint8), cv2.COLOR_BGR2GRAY) for f in (a, b)); h, w = src(n, a).shape[:2]; up = lambda F: cv2.resize(cv2.GaussianBlur(F, (0, 0), 1.5), (w, h))*2; flows[n, a, b] = up(dis.calc(A, B, None)), up(dis.calc(B, A, None))
    return flows[n, a, b]
def footage(n, f):
    L = have[n]; f = min(f, L[-1]); a = max(x for x in L if x <= f)
    if a == f: return src(n, f)
    b = min(x for x in L if x > f); k = (f-a)/(b-a); A, B = src(n, a), src(n, b); F, Bk = flow(n, a, b); h, w = A.shape[:2]; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); wa = cv2.remap(A, gx-F[..., 0]*k, gy-F[..., 1]*k, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); wb = cv2.remap(B, gx-Bk[..., 0]*(1-k), gy-Bk[..., 1]*(1-k), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return wa*(1-k)+wb*k
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = (1-.42*np.clip((((xx-W/2)/(W*.75))**2+((yy-H*.5)/(H*.66))**2)-.35, 0, 1))[..., None]; rg = np.random.default_rng(1); GR = [cv2.GaussianBlur(rg.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .7)[..., None]*2.6 for _ in range(6)]
def grade(im, n):
    """Upscale, crisp edges, soft highlight bloom, brand warmth."""
    x = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); x += (x-cv2.GaussianBlur(x, (0, 0), 1.6))*.55; s = cv2.resize(np.clip(im-168, 0, None), (W//6, H//6), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(s, (0, 0), 7)+.6*cv2.GaussianBlur(s, (0, 0), 24); x += cv2.resize(b, (W, H))*(.85 if n in ('watch', 'car', 'enter', 'card', 'bags', 'window') else .35)
    x = np.clip(x, 0, 255)/255; x = x*np.array([.965, .995, 1.02], np.float32); x = np.clip(x, 0, 1); x = x*.88+.12*(x*x*(3-2*x)); return x*255
# ---- lettering
f_ = lambda n, s: ImageFont.truetype(f'{FT}/{n}.ttf', s); cache = {}
def layer(s, font, size, gold=False, ls=0, neq=False):
    k = (s, font, size, gold, ls, neq)
    if k in cache: return cache[k]
    ft = f_(font, size); pad = int(size*.7); ws = [ft.getlength(c) for c in s]; w = int(size*.82 if neq else sum(ws)+ls*(len(s)-1)); m = Image.new('L', (w+2*pad, int(size*1.4)+2*pad)); d = ImageDraw.Draw(m); cy = m.height//2
    if neq: t = max(6, size//13); [d.rounded_rectangle((pad, cy+q-t//2, pad+w, cy+q+t//2), t//2, 255) for q in (-size*.15, size*.15)]; d.line((pad+w*.28, cy+size*.42, pad+w*.72, cy-size*.42), 255, t)
    elif ls: x = pad; [(d.text((x+sum(ws[:i])+ls*i, cy), c, 255, ft, anchor='lm')) for i, c in enumerate(s)]
    else: d.text((pad, cy), s, 255, ft, anchor='lm')
    a = np.asarray(m, np.float32)/255; h = a.shape[0]
    if gold: q = np.linspace(-1, 1, h)*h/(size*1.05); C = np.stack([np.interp(q, (-.5, -.05, .05, .5), v) for v in ((203, 123, 88, 160), (238, 192, 159, 217), (251, 226, 199, 241))], 1)[:, None]*np.ones((1, a.shape[1], 1))
    else: C = np.ones((*a.shape, 3))*np.array([240, 246, 250.])
    sh = cv2.GaussianBlur(a, (0, 0), size*.16)*.75+cv2.GaussianBlur(a, (0, 0), size*.05)*.35; cache[k] = a, C.astype(np.float32), np.clip(sh, 0, .92); return cache[k]
def draw(x, L, cx, cy, al):
    if al <= .004: return
    a, C, sh = L; h, w = a.shape; M = np.float32([[1, 0, cx-w/2], [0, 1, cy-h/2]]); y0, y1, x0, x1 = max(0, int(cy-h/2)-1), min(H, int(cy+h/2)+2), max(0, int(cx-w/2)-1), min(W, int(cx+w/2)+2); M[0, 2] -= x0; M[1, 2] -= y0; sz = (x1-x0, y1-y0); wp = lambda q: cv2.warpAffine(q, M, sz); R = x[y0:y1, x0:x1]; R *= 1-(wp(sh)*al)[..., None]; A = (wp(a)*al)[..., None]; R += (wp(C)-R)*A
def rise(x, L, y, t, d=.55, cx=W/2, dy=22, o=1): draw(x, L, cx, y+(1-out(t/d))*dy, out(t/d)*o)
def shade(x, y0, y1, a): k = np.clip((yy[:, 0]-y0)/(y1-y0), 0, 1); x *= (1-a*np.clip(np.sin(np.pi*k), 0, 1)**.8)[:, None, None]
def rule(x, y, w, k, a=1):
    if k > 0: g = np.clip(1-np.abs(np.arange(W)-W/2)/(w/2*k+1), 0, 1)**.6*a; x[y:y+3] += (np.array([138, 203, 233])-x[y:y+3])*g[None, :, None]
SUBS = json.load(open(AU+'/subs.json'))['subs']
def titles(x, t):
    if t < 3: shade(x, 60, 760, .5); o = 1; draw(x, layer('LOOKING RICH', 'dm', 132), W/2, 225, 1); draw(x, layer('=', 'dm', 118, True, 0, True), W/2, 358, 1); draw(x, layer('BEING RICH', 'dm', 150, True), W/2, 492, 1)
    elif t < 6: q = t-3.08; shade(x, 40, 620, .55); rise(x, layer('SPENDING TO', 'dm', 118), 232, q); rise(x, layer('IMPRESS', 'dm', 176, True), 372, q-.1)
    elif t < 11:
        shade(x, 60, 640, .55); ws = ('SAVE.', 'LEARN.', 'INVEST.'); wd = [f_('dm', 96).getlength(w) for w in ws]; g = 26; x0 = (W-sum(wd)-2*g)/2
        for w, d, t0 in zip(ws, wd, (6.55, 7.24, 8.28)): rise(x, layer(w, 'dm', 96, True), 320, t-t0, .4, x0+d/2); x0 += d+g
        rule(x, 402, 820, out((t-8.6)/.9), .9)
    else:
        a = ss(11.05, 11.4, t); shade(x, -120, 760, .5*a); o = 1-ss(12.72, 12.92, t); rise(x, layer('BUILD FREEDOM', 'dm', 124), 250, t-11.12, o=o); rise(x, layer('FIRST.', 'dm', 176, True), 392, t-11.3, o=o); rise(x, layer('THE LIFESTYLE', 'dm', 124), 220, t-12.92); rise(x, layer('COMES LATER.', 'dm', 134, True), 354, t-13.1)
        rule(x, 462, 820, out((t-13)/1.2)); draw(x, layer('WEALTH & PRESTIGE', 'cinzel', 64, True, 5), W/2, 532, ss(13, 14.1, t))
    c = next((c for c in SUBS if c['a'] <= t < c['b']), None)
    if c:
        L = [layer(s, 'interb', 62) for s in c['s']]; w = max(f_('interb', 62).getlength(s) for s in c['s'])/2+36; h = len(L)*80/2+16; al = clamp((t-c['a'])/.1+.3); y0, y1, xa, xb = int(1440-h), int(1440+h), int(W/2-w), int(W/2+w); m = Image.new('L', (xb-xa, y1-y0)); ImageDraw.Draw(m).rounded_rectangle((0, 0, xb-xa-1, y1-y0-1), 18, 255); x[y0:y1, xa:xb] *= 1-(np.asarray(m, np.float32)/255*.66*al)[..., None]
        for i, l in enumerate(L): draw(x, l, W/2, 1440+(i-(len(L)-1)/2)*80, al)
def frame(i):
    t = i/FPS; c, n = [q for q in CUTS if q[0] <= i][-1]; x = grade(footage(n, i-c), n)
    if t > 14.3: k = ss(14.3, 14.97, t); x = (x*(1-k)+grade(src('watch', 0), 'watch')*k)*(1-.22*np.sin(np.pi*k))      # soft fade that arrives on the opening shot
    x *= VIG; titles(x, t); x += GR[i % 6]*(1-.5*(x/255)); return np.clip(x, 0, 255).astype(np.uint8)
if ST:
    for t in ST: cv2.imwrite(f'{OUT}_{float(t):05.2f}.jpg', frame(round(float(t)*FPS)))
else:
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', AU+'/mix.wav', '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-t', '15', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
