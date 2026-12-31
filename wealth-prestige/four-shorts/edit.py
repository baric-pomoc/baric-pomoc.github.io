"""Edit, grade, titles, subtitles and logo of the four Shorts; pipes the finished frames to ffmpeg. usage: edit.py <1-12> <frames dir> <audio dir> <font dir> <out.mp4> [still t1 t2 ...]"""
import sys, os, re, json, glob, math, subprocess, numpy as np, cv2, five, gfx; from PIL import Image, ImageDraw, ImageFont
V = int(sys.argv[1]); FR, AU, FT, OUT = sys.argv[2:6]; ST = sys.argv[7:] if len(sys.argv) > 6 else None; W, H, FPS = 1080, 1920, 30; N = 660 if V == 12 else 540 if V > 4 else 450; LT = N/30-1.25; cv2.setNumThreads(2)
os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)
# first frame of each shot; a third value is a dissolve length in frames
CUTS = {1: [(0, 'l_watch'), (60, 'l_coast', 5), (150, 'l_pent', 7), (240, 'l_lobby', 7), (330, 'l_aerial', 6), (390, 'l_desk', 7)],
        2: [(0, 'm_laptop'), (60, 'm_goals', 6), (150, 'm_read', 6), (180, 'm_high'), (210, 'm_screen'), (240, 'm_work', 6), (330, 'm_aerial', 6), (390, 'black', 9)],
        3: [(0, 'r_watch'), (90, 'r_close', 5), (138, 'r_away', 6), (180, 'r_window', 5), (210, 'r_budget'), (240, 'r_phone', 5), (300, 'r_app'), (320, 'r_down'), (340, 'r_calm', 4), (390, 'r_desk', 7)],
        4: [(0, 'd_night'), (90, 'd_goals', 5), (120, 'd_check'), (150, 'd_open'), (180, 'd_run', 5), (210, 'd_read'), (240, 'd_work'), (270, 'd_cal', 5), (312, 'd_board', 6), (360, 'd_window', 8)],
        5: [(0, 'w_car'), (48, 'w_pay'), (90, 'w_key', 5), (132, 'w_bill', 4), (172, 'w_balance', 4), (210, 'w_office', 6), (258, 'w_keep', 5), (300, 'w_split', 6), (390, 'w_sky', 7), (432, 'w_free', 8)],
        6: [(0, 'b_raise'), (90, 'b_buy'), (150, 'b_shop', 5), (180, 'b_home', 6), (240, 'b_bars', 6), (360, 'b_plan', 6), (402, 'b_write', 5), (440, 'b_ring', 6), (486, 'b_sun', 7)], **five.CUTS}[V]; gfx.FT[0] = FT; gfx.FR[0] = FR
# (start, end, [(text, gold, delay)]) — sizes fit the frame automatically
TITLES = {1: [(0, 2, [('DREAM BIG.', 1, -1)]), (2, 5, [('THINK BEYOND', 0, .12), ('LIMITS.', 1, .32)]), (5, 8, [('CREATE YOUR', 0, .12), ('OWN PATH.', 1, .32)]), (8, 11, [('STAY', 0, .12), ('FOCUSED.', 1, .32)]), (11, 13, [('BUILD YOUR', 0, .10), ('FUTURE.', 1, .28)])],
          2: [(0, 2, [("SUCCESS ISN'T", 0, -1), ('AN ACCIDENT.', 1, -1)]), (2, 5, [('IT STARTS WITH', 0, .12), ('DISCIPLINE.', 1, .34)]), (5, 8, [('LEARN SOMETHING', 0, .12), ('EVERY DAY.', 1, .34)]), (8, 11, [('STAY', 0, .12), ('CONSISTENT.', 1, .32)]), (11, 13, [('THINK', 0, .10), ('LONG TERM.', 1, .28)])],
          3: [(0, 3, [('THINK BEFORE', 0, -1), ('YOU SPEND.', 1, -1)]), (3, 6, [('THE', 0, .12), ('24-HOUR RULE', 1, .3)]), (6, 10, [('NEED IT', 0, .15), ('OR WANT IT?', 1, .4)]), (10, 13, [('MAKE CONSCIOUS', 0, .12), ('DECISIONS.', 1, .34)]), (13, 15, [('CONTROL', 0, .10), ('YOUR MONEY.', 1, .28)])],
          4: [(0, 3, [('MOTIVATION', 0, -1), ('IS UNRELIABLE.', 1, -1)]), (3, 6, [('BUILD YOUR', 0, .10), ('ROUTINE.', 1, .3)]), (6, 9, [('SHOW UP.', 0, .10), ('EVERY DAY.', 1, .45)]), (9, 12, [('SMALL ACTIONS.', 0, .10), ('BIGGER PROGRESS.', 1, .7)]), (12, 15, [('CONSISTENCY', 0, .12), ('BUILDS SUCCESS.', 1, .38)])],
          5: [(0, 3, [('LOOKING RICH', 0, -1), ('≠ BEING WEALTHY', 1, -1)]), (3, 7, [('THE COST OF', 0, .10), ('LOOKING RICH', 1, .3)]), (7, 13, [('REAL WEALTH =', 0, .10), ('WHAT YOU KEEP', 1, .4)]), (13, 18, [('BUILD WEALTH.', 1, .15), ('NOT JUST AN IMAGE.', 0, 1.2)])],
          6: [(0, 3, [('MORE MONEY', 0, -1), ('≠ MORE WEALTH', 1, -1)]), (3, 8, [('MORE INCOME.', 0, .10), ('MORE SPENDING.', 1, 1.75)]), (8, 12, [('WHERE DOES', 0, .10), ('YOUR MONEY GO?', 1, .35)]), (12, 18, [('BUILD WEALTH.', 1, .15), ('NOT JUST EXPENSES.', 0, 1.0)])], **five.TITLES}[V]
clamp = lambda x, a=0, b=1: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k*k*(3-2*k))(clamp((x-a)/(b-a))); out = lambda x: 1-(1-clamp(x))**3
# ---- footage: rendered frames plus motion-compensated in-betweens
have = {c[1]: sorted(int(re.search(r'_(\d{4})\.png$', p)[1]) for p in glob.glob(f'{FR}/{c[1]}_????.png')) for c in CUTS+([(0, "b_bills")] if V == 6 else []) if c[1][:2] != 'g_'}; raw, flows = {}, {}
def src(n, f):
    if (n, f) not in raw:
        while len(raw) > 7: raw.pop(next(iter(raw)))
        raw[n, f] = cv2.imread(f'{FR}/{n}_{f:04d}.png').astype(np.float32)
    return raw[n, f]
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0); Z = .5
def flow(n, a, b):
    """Both flow directions at half size, with how far each can be trusted (they must agree, and the colours must match)."""
    if (n, a, b) not in flows:
        while len(flows) > 2: flows.pop(next(iter(flows)))
        A, B = (cv2.resize(np.clip(src(n, f), 0, 255), None, fx=Z, fy=Z, interpolation=cv2.INTER_AREA) for f in (a, b)); g = [cv2.cvtColor(np.clip((q/255)**.6*255, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY) for q in (A, B)]; F, G = dis.calc(g[0], g[1], None), dis.calc(g[1], g[0], None); h, w = g[0].shape; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        def err(P, Q, I, J): m = lambda q: cv2.remap(q, gx+P[..., 0], gy+P[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return cv2.blur(np.linalg.norm(P+m(Q), axis=2)*1.5+np.abs(I-m(J)).mean(2)/7, (3, 3))
        flows[n, a, b] = F, G, err(F, G, A, B), err(G, F, B, A)
    return flows[n, a, b]
def splat(F, E, k):
    """Carry the flow itself forward to the in-between moment, so object outlines move with the object; best-trusted pixels win."""
    h, w = E.shape; o = np.argsort(-E, axis=None); y, x = np.divmod(o, w); f = F[y, x]; T = np.zeros((h, w, 3), np.float32); er = np.full((h, w), 1e3, np.float32)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)): u = np.clip(np.floor(x+f[:, 0]*k).astype(int)+dx, 0, w-1); v = np.clip(np.floor(y+f[:, 1]*k).astype(int)+dy, 0, h-1); better = E[y, x] <= er[v, u]+.3; u, v, q, e = u[better], v[better], f[better], E[y, x][better]; T[v, u, :2] = q; T[v, u, 2] = 1; er[v, u] = e
    hole = T[..., 2] < 1; bl = cv2.blur(T, (15, 15)); fill = bl[..., :2]/np.maximum(bl[..., 2:], 1e-4); T[hole, :2] = fill[hole]; er[hole] = 40; return T[..., :2], er
def footage(n, f):
    L = have[n]; f = max(L[0], min(f, L[-1])); a = max(x for x in L if x <= f)
    if f-a < .02: return src(n, a)
    b = min(x for x in L if x > a); k = (f-a)/(b-a)
    if k > .98 or (b-a == 1 and k >= .5): return src(n, b)
    if b-a == 1: return src(n, a)      # fast action: real frames only
    A, B = src(n, a), src(n, b); F, G, eA, eB = flow(n, a, b); h, w = A.shape[:2]; Ft, ea = splat(F, eA, k); Gt, eb = splat(G, eB, 1-k); up = lambda q: cv2.resize(cv2.medianBlur(q, 3), (w, h), interpolation=cv2.INTER_LINEAR); Ft = np.dstack([up(Ft[..., 0]), up(Ft[..., 1])])/Z; Gt = np.dstack([up(Gt[..., 0]), up(Gt[..., 1])])/Z; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    wa = cv2.remap(A, gx-Ft[..., 0]*k, gy-Ft[..., 1]*k, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); wb = cv2.remap(B, gx-Gt[..., 0]*(1-k), gy-Gt[..., 1]*(1-k), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); p, q = (1-k)*np.exp(-np.minimum(up(ea), 12)), k*np.exp(-np.minimum(up(eb), 12)); q = cv2.GaussianBlur(q/(p+q+1e-9), (0, 0), 1)[..., None]; return wa*(1-q)+wb*q
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = (1-.42*np.clip((((xx-W/2)/(W*.75))**2+((yy-H*.5)/(H*.66))**2)-.35, 0, 1))[..., None]; rg = np.random.default_rng(1); GR = [cv2.GaussianBlur(rg.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .7)[..., None]*2.6 for _ in range(6)]
SOFT = {'m_goals', 'm_high', 'm_read', 'm_screen', 'm_work', 'd_goals', 'd_check', 'd_read', 'd_work', 'd_board', 'd_cal', 'r_budget', 'r_desk', 'm_laptop', 'd_open', 'w_office', 'w_keep', 'b_plan', 'b_write', 'b_bills', *five.SOFT}; WARM = {*five.WARM, 'l_pent', 'r_close', 'r_away', 'r_phone', 'r_app', 'r_down', 'r_calm', 'd_run', 'd_window', 'm_aerial', 'w_free', 'w_office', 'b_raise', 'b_home'}; LOWER = {'m_read': .15, 'm_work': .075, 'd_read': .20, 'd_work': .06, 'w_bill': .06, 'w_balance': .05}; GAIN = {'m_work': 1.12, 'm_laptop': 1.12, 'd_read': 1.05, 'd_work': 1.05, 'm_screen': 1.08}
def grade(im, n):
    """Upscale, crisp edges, soft highlight bloom, one warm black-and-gold look for all four films."""
    if n in LOWER: h = im.shape[0]; p = int(h*LOWER[n]); q = int(h*.03); im = np.vstack([cv2.resize(im[:q], (im.shape[1], p+q), interpolation=cv2.INTER_CUBIC), im[q:h-p]])      # headroom for the title
    x = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); x += (x-cv2.GaussianBlur(x, (0, 0), 1.7))*.6; s = cv2.resize(np.clip(im-172, 0, None), (W//6, H//6), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(s, (0, 0), 7)+.6*cv2.GaussianBlur(s, (0, 0), 24); x += cv2.resize(b, (W, H))*(.30 if n in SOFT else .38 if n in WARM else .75)
    x = np.clip(x*GAIN.get(n, 1), 0, 255)/255; 
    if n == 'l_coast': g = x.mean(2, keepdims=True); k = np.clip((x[..., :1]-x[..., 2:])*9, 0, 1)*np.clip((yy[..., None]-780)/60, 0, 1); x = x*(1-k)+(g*np.array([1.03, .99, .97], np.float32))**1.18*.86*k      # black paint stays black under a blue sky
    x = x*np.array([.945, .99, 1.025], np.float32); x = np.clip(x, 0, 1); x = x*.84+.16*(x*x*(3-2*x)); return x*255
def black(t):
    """Brand card: near-black with a slow warm glow, never a flat black frame."""
    g = np.exp(-(((xx-W/2)/520)**2+((yy-880)/420)**2))*(.75+.25*ss(13, 14.6, t)); sw = np.exp(-((xx*.8+yy*.35-(-600+2600*ss(13, 15, t)))/260)**2)*.25*g; k = (12+(g+sw)*26)[..., None]; return (k*np.array([.55, .78, 1.0], np.float32)).astype(np.float32)
# ---- lettering
f_ = lambda n, s: ImageFont.truetype(f'{FT}/{n}.ttf', s); cache = {}
def layer(s, font, size, gold=False, ls=0):
    k = (s, font, size, gold, ls)
    if k in cache: return cache[k]
    ft = f_(font, size); pad = int(size*.7); ws = [ft.getlength(c) for c in s]; w = int((sum(ws)+ls*(len(s)-1)) if ls else ft.getlength(s)); m = Image.new('L', (w+2*pad, int(size*1.4)+2*pad)); d = ImageDraw.Draw(m); cy = m.height//2
    if ls: [(d.text((pad+sum(ws[:i])+ls*i, cy), c, 255, ft, anchor='lm')) for i, c in enumerate(s)]
    else: d.text((pad, cy), s, 255, ft, anchor='lm')
    for ch in '≠=':      # no font here has a 'not equal' sign and the plain equals is hair-thin, so both are drawn
        if ch not in s: continue
        x0 = pad+ft.getlength(s[:s.index(ch)]); wc = ft.getlength(ch); d.rectangle((x0-3, 0, x0+wc+3, m.height), 0); c0 = x0+wc/2; b = size*.075; hw = size*.26; [d.rectangle((c0-hw, cy+o-b/2, c0+hw, cy+o+b/2), 255) for o in (-size*.10, size*.13)]
        if ch == '≠': d.line((c0-hw*.5, cy+size*.37, c0+hw*.5, cy-size*.34), 255, int(b*1.15))
    a = np.asarray(m, np.float32)/255; h = a.shape[0]
    if gold: q = np.linspace(-1, 1, h)*h/(size*1.05); C = np.stack([np.interp(q, (-.5, -.05, .05, .5), v) for v in ((203, 123, 88, 160), (238, 192, 159, 217), (251, 226, 199, 241))], 1)[:, None]*np.ones((1, a.shape[1], 1))
    else: C = np.ones((*a.shape, 3))*np.array([240, 246, 250.])
    sh = cv2.GaussianBlur(a, (0, 0), size*.16)*.75+cv2.GaussianBlur(a, (0, 0), size*.05)*.35; cache[k] = a, C.astype(np.float32), np.clip(sh, 0, .92); return cache[k]
def draw(x, L, cx, cy, al, z=1.0):
    if al <= .004: return
    a, C, sh = L; h, w = a.shape; x0, x1, y0, y1 = max(0, int(cx-w*z/2)-2), min(W, int(cx+w*z/2)+3), max(0, int(cy-h*z/2)-2), min(H, int(cy+h*z/2)+3); M = np.float32([[z, 0, cx-w*z/2-x0], [0, z, cy-h*z/2-y0]]); wp = lambda q: cv2.warpAffine(q, M, (x1-x0, y1-y0)); R = x[y0:y1, x0:x1]; R *= 1-(wp(sh)*al)[..., None]; A = (wp(a)*al)[..., None]; R += (wp(C)-R)*A
def shade(x, y0, y1, a): k = np.clip((yy[:, 0]-y0)/(y1-y0), 0, 1); x *= (1-a*np.clip(np.sin(np.pi*k), 0, 1)**.8)[:, None, None]
def rule(x, y, w, k, a=1):
    if k > 0: g = np.clip(1-np.abs(np.arange(W)-W/2)/(w/2*k+1), 0, 1)**.6*a; x[y:y+3] += (np.array([138, 203, 233])-x[y:y+3])*g[None, :, None]
def fit(s, big): f = f_('dm', 200).getlength(s)/200; return int(min(178 if big else 122, 930/f))
def clock(x, t):
    """Minimalist gold clock whose hand sweeps a full day while the 24 settles in."""
    q = t-4.66
    if q < 0: return
    a = out(q/.35)*(1-ss(5.86, 6.02, t)); R, cx, cy, S = 205, W//2, 800, 2; m = Image.new('L', (R*2*S+80, R*2*S+80)); d = ImageDraw.Draw(m); c = m.width/2; k = ss(0, 1.15, q); d.ellipse((c-R*S, c-R*S, c+R*S, c+R*S), None, 90, 5); d.arc((c-R*S, c-R*S, c+R*S, c+R*S), -90, -90+360*k, 255, 13)
    for i in range(24): an = 2*math.pi*i/24; r0 = R*S-(34 if i % 6 == 0 else 20); d.line((c+r0*math.sin(an), c-r0*math.cos(an), c+(R*S-10)*math.sin(an), c-(R*S-10)*math.cos(an)), 235 if i/24 <= k else 110, 6)
    an = 2*math.pi*k; d.ellipse((c+R*S*math.sin(an)-15, c-R*S*math.cos(an)-15, c+R*S*math.sin(an)+15, c-R*S*math.cos(an)+15), 255); g = cv2.resize(np.asarray(m, np.float32)/255, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); h = g.shape[0]; disc = np.clip(1.12-np.hypot(xx-cx, yy-cy)/(R*1.05), 0, 1)**.5; x *= 1-(disc*.62*a)[..., None]; y0, x0 = cy-h//2, cx-h//2; Rg = x[y0:y0+h, x0:x0+h]; Rg += (np.array([138, 203, 233])-Rg)*(g*a)[..., None]
    draw(x, layer('24', 'dm', 210, True), cx, cy-14, out(q/.3)*(1-ss(5.86, 6.02, t)), 1.28-.28*out(q/.55)); draw(x, layer('HOURS', 'interb', 36, False, 10), cx, cy+104, out((q-.25)/.3)*a)
SUBS = json.load(open(f'{AU}/subs{V}.json'))['subs']; SY = {4: 1300, 5: 1480, 6: 1500, **five.SY}.get(V, 1420)
def titles(x, t):
    for t0, t1, L in TITLES:
        if t0 <= t < t1:
            z = [fit(s, g) for s, g, _ in L]; y = 300 if len(L) == 1 else 232; o = 1-(ss(t1-.12, t1, t) if t1 < N/FPS else 0); shade(x, 20, 720, .52)
            for (s, g, d), k in zip(L, z): q = 1 if d < 0 else out((t-t0-d)/.5); draw(x, layer(s, 'dm', k, bool(g)), W/2, y+k*.1+(1-q)*22, q*o); y += k*.62+66+k*.12
            rule(x, int(y-40), 620, out((t-t0-.3)/.9) if L[0][2] >= 0 else 1, .85*o)
    if V == 1 and t > 13.05: shade(x, 420, 1130, .55*ss(13.05, 13.6, t)); q = ss(13.1, 13.9, t); draw(x, layer('WEALTH', 'cinzel', 138, True, 12), W/2, 668, q, .96+.04*out((t-13.1)/1.8)); draw(x, layer('& PRESTIGE', 'cinzel', 118, True, 8), W/2, 812, ss(13.3, 14.1, t), .96+.04*out((t-13.3)/1.7)); rule(x, 908, 700, out((t-13.6)/1))
    if V == 2 and t > 13.05: draw(x, layer('WEALTH', 'cinzel', 150, True, 14), W/2, 800, ss(13.15, 13.85, t), .95+.05*out((t-13.15)/1.8)); draw(x, layer('& PRESTIGE', 'cinzel', 124, True, 8), W/2, 952, ss(13.3, 14.0, t), .95+.05*out((t-13.3)/1.7)); rule(x, 1054, 760, out((t-13.6)/.9)); draw(x, layer('BUILD YOUR LEGACY.', 'inter', 50, False, 9), W/2, 1122, ss(13.8, 14.4, t))
    if V == 3: clock(x, t)
    if V == 3 and t > 13.2: rule(x, 1548, 420, out((t-13.2)/.9), .8); draw(x, layer('WEALTH & PRESTIGE', 'cinzel', 46, True, 4), W/2, 1594, ss(13.2, 13.9, t))
    if V > 4 and t > LT: shade(x, 1500, 1740, .55*ss(LT, LT+.45, t)); rule(x, 1548, 660, out((t-LT)/.6)); draw(x, layer('WEALTH & PRESTIGE', 'cinzel', 76, True, 5), W/2, 1618, ss(LT, LT+.4, t), .95+.05*out((t-LT)/1.1))
    if V == 4 and t > 13.4: rule(x, 1548, 620, out((t-13.4)/.9)); draw(x, layer('WEALTH & PRESTIGE', 'cinzel', 68, True, 5), W/2, 1612, ss(13.4, 14.2, t))
    c = next((c for c in SUBS if c['a'] <= t < (min(c['b'], 3) if V == 6 and c['a'] < 2.9 else c['b'])), None)
    if c:
        SY = 975+65*ss(50, 57, round(t*FPS)) if V == 6 and round(t*FPS) < 90 else next((y for a, b, y in five.SUBY.get(V, []) if a <= round(t*FPS) < b), globals()['SY'])      # in the split screen the words sit on the dividing line
        F = f_('interb', 62); P = []; g = False
        for ln in c['s']:
            r = []
            for i, p in enumerate(ln.split('*')): (p and r.append((p, g))); g = g != (i < ln.count('*'))
            P.append(r)
        ws = [sum(F.getlength(p) for p, _ in r) for r in P]; w = max(ws)/2+36; h = len(P)*80/2+16; al = clamp((t-c['a'])/.1+.3); y0, y1, xa, xb = int(SY-h), int(SY+h), int(W/2-w), int(W/2+w); m = Image.new('L', (xb-xa, y1-y0)); ImageDraw.Draw(m).rounded_rectangle((0, 0, xb-xa-1, y1-y0-1), 18, 255); x[y0:y1, xa:xb] *= 1-(np.asarray(m, np.float32)/255*.66*al)[..., None]
        for i, (r, wl) in enumerate(zip(P, ws)):
            u = W/2-wl/2
            for p, gd in r: l = F.getlength(p); draw(x, layer(p, 'interb', 62, gd), u+int(l)/2, SY+(i-(len(P)-1)/2)*80, al); u += l
def shot(i, j, t):
    c = CUTS[j]; n = c[1]
    if n == 'black': return black(t)
    if n == 'b_raise' and i > 50: i = 50+(i-50)*.4      # hold his smile while the split screen opens
    if n[:2] == 'g_': return gfx.G[n](i-c[0])
    ln = (CUTS[j+1][0] if j+1 < len(CUTS) else N)-c[0]; tail = CUTS[j+1][2] if j+1 < len(CUTS) and len(CUTS[j+1]) > 2 else 0; last = have[n][-1]; k = min(1, last/(ln+tail-1)); x = grade(footage(n, (i-c[0])*k), n); x = x*(.12+.88*np.clip((yy[..., None]-490)/80, 0, 1)) if n in ('b_bars', 'b_ring') else x; return x      # clean black behind the title; stretch slightly so a dissolve never freezes
def tag(x, cx, cy, big, small, col, al, z=1.0):
    """Small dark plate with a figure and a caption."""
    if al <= .01: return
    B, S = layer(big, 'interb', 104, False), layer(small, 'interb', 44, False, 3); w = int(max(f_('interb', 104).getlength(big), sum(f_('interb', 44).getlength(c)+3 for c in small))/2+48); y0, y1, x0, x1 = int(cy-112), int(cy+106), int(cx-w), int(cx+w); m = Image.new('L', (x1-x0, y1-y0)); ImageDraw.Draw(m).rounded_rectangle((0, 0, x1-x0-1, y1-y0-1), 26, 255); m = np.asarray(m, np.float32)[..., None]/255; R = x[y0:y1, x0:x1]; R += (np.array([14, 12, 12.])-R)*(m*.80*al); R[:5] += (np.array(col[::-1], np.float32)-R[:5])*(m[:5]*al); draw(x, S, cx, cy-58, al, z); A, C, sh = B; draw(x, (A, np.ones_like(C)*np.array(col[::-1], np.float32), sh), cx, cy+30, al, z)
GREEN, REDC, GOLDC = (112, 220, 150), (255, 96, 74), (236, 192, 120)
def extras(x, i, t):
    """Video 6: the split screen of the hook, and what each purchase adds per month."""
    if 50 <= i < 90:
        z = 1+.17*ss(50, 88, i); x[:] = cv2.warpAffine(x, np.float32([[z, 0, W*(1-z)], [0, z, 580*(1-z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)      # push in, making room for the figure
        k = out((i-50)/9); y = int(H-(H-1010)*k); b = grade(footage('b_bills', min(44, i-46)), 'b_bills'); src0 = 465; h = H-y; x[y:H] = b[src0:src0+h]; x[y:H][:40] *= np.linspace(.55, 1, 40)[:min(40, h), None, None]; x[max(0, y-4):y+4] = np.array([120, 190, 232.]); tag(x, 806, 800, '+ $1,500', 'HIGHER INCOME', GREEN, ss(54, 60, i)); tag(x, 300, 1250, '+ $1,480', 'RISING EXPENSES', REDC, ss(76, 82, i))
    for a, b, v, n in ((104, 150, '+ $640', 'NEW CAR'), (158, 180, '+ $260', 'SHOPPING'), (192, 240, '+ $580', 'NEW APARTMENT')):
        if a <= i < b: q = out((i-a)/7); tag(x, 540, 1270, v, n, GOLDC, q*(1-ss(b-4, b, i)), 1.12-.12*q)
def frame(i):
    t = i/FPS; j = max(q for q in range(len(CUTS)) if CUTS[q][0] <= i); x = shot(i, j, t).copy(); d = CUTS[j][2] if len(CUTS[j]) > 2 else 0
    if V == 6: extras(x, i, t)
    if V > 6 and V in five.OVER: x = five.OVER[V](gfx, x, i)
    if j and i-CUTS[j][0] < d: k = ss(-1, d, i-CUTS[j][0]); x = x*k+shot(i, j-1, t)*(1-k)
    x *= VIG; titles(x, t); x += GR[i % 6]*(1-.5*(x/255)); return np.clip(x, 0, 255).astype(np.uint8)
if ST:
    for t in ST: cv2.imwrite(f'{OUT}_{float(t):05.2f}.jpg', frame(round(float(t)*FPS)))
else:
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', f'{AU}/mix{V}.wav', '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-t', str(N/FPS), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
