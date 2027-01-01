"""Motion graphics of the long film, 1920x1080. Every g_* takes the frame since its cut. Built on ../four-shorts/gfx.py. All figures are examples; growth figures are plain compound interest."""
import sys, os, math, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../four-shorts'); import gfx as X
W, H = X.W, X.H = 1920, 1080; X.yy, X.xx = np.mgrid[0:H, 0:W].astype(np.float32); yy, xx = X.yy, X.xx; r_ = np.random.default_rng(5); DOTS = [(r_.uniform(-60, W+60), r_.uniform(300, H+80), r_.uniform(4, 20), r_.uniform(.2, 1), r_.uniform(-1, 1), r_.uniform(.3, 1)) for _ in range(54)]
OFF, GY, GOLD, RED, GREEN = X.OFF, X.GY, X.GOLD, X.RED, X.GREEN; clamp, ss, out, spring, card, put, txt, bar, usd, icon12 = X.clamp, X.ss, X.out, X.spring, X.card, X.put, X.txt, X.bar, X.usd, X.icon12; mix = lambda a, b, k: tuple(int(p+(q-p)*k) for p, q in zip(a, b))
def bg(f, tint=GOLD, glow=1.0):
    s = 6; Yq, Xq = yy[::s, ::s], xx[::s, ::s]; cx = W/2+190*math.sin(f/80); b = np.array(tint[::-1], np.float32)/255; a = (np.exp(-(((Xq-cx)/820)**2+((Yq-470)/430)**2))*27*glow)[..., None]*b+np.array([13, 11.5, 11], np.float32); L = np.zeros_like(a)
    for x, y, r, k, v, z in DOTS: cv2.circle(L, (int((x+v*f*1.1)/s*16), int((y-f*z*.9)/s*16)), int(r/s*16), tuple(float(q)*k*.40 for q in tint[::-1]), -1, cv2.LINE_AA, 4)
    a = cv2.resize(a+cv2.GaussianBlur(L, (0, 0), 1.1), (W, H), interpolation=cv2.INTER_CUBIC); G = np.zeros((H, W), np.uint8); vy = 800; o = (f*.8) % 40
    for i in range(-22, 23): cv2.line(G, (int(W/2+i*52), vy), (int(W/2+i*250), H), 255, 1, cv2.LINE_AA)
    for i in range(12): q = (i*40+o)/480; y = int(vy+(H-vy)*q**2); cv2.line(G, (0, y), (W, y), 255, 1, cv2.LINE_AA)
    a += (G.astype(np.float32)/255*np.clip((yy-vy)/260, 0, 1)*.18)[..., None]*np.array(tint[::-1], np.float32); return a
def line(x, P, col, w=7, glow=.8, al=1, fill=None, base=None):
    """Glowing line; fill = opacity of the area below it, down to y = base."""
    if len(P) < 2: return x
    Q = np.round(np.float32(P)*16).astype(np.int32); c = np.array(col[::-1], np.float32)
    if fill: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.vstack([Q, [[Q[-1][0], int(base*16)], [Q[0][0], int(base*16)]]])], 255, cv2.LINE_AA, 4); top = min(p[1] for p in P); x += (m.astype(np.float32)/255*np.clip((base-yy)/(base-top+1), 0, 1)*fill*al)[..., None]*c
    m = np.zeros((H, W), np.uint8); cv2.polylines(m, [Q], False, 255, w, cv2.LINE_AA, 4); m = m.astype(np.float32)/255; g = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 6), (W, H)); x += (g*glow*al)[..., None]*c; x += (c*1.05-x)*(m*al)[..., None]; return x
def dot(x, p, col, r=12, al=1): L = np.zeros((H, W), np.uint8); cv2.circle(L, (int(p[0]*16), int(p[1]*16)), r*16, 255, -1, cv2.LINE_AA, 4); m = L.astype(np.float32)/255*al; x += (np.array(col[::-1], np.float32)-x)*m[..., None]; return x
def rulers(x, x0, x1, ys, al=1):
    for y in ys: x[int(y):int(y)+2, x0:x1] += 26*al
    return x
def g_bal(f):
    """Payday: the money comes in."""
    x = bg(f, GREEN, .8); k = spring((f+3)/14); v = 126+8000*ss(8, 30, f)
    put(x, card('acc', 1040, 470, lambda p: (p.t(70, 92, 'My account', 50, GY, 'inter'), p.ln((70, 150, 970, 150), (74, 70, 64), 2), p.t(70, 410, 'Available balance', 40, GY, 'inter')), 44), W/2, 500, .86+.14*k, 1, 0, -7+.14*f); txt(x, usd(v), 190, W/2, 505, mix(OFF, GREEN, ss(8, 20, f)*(1-.5*ss(36, 52, f))), 'interb', 1, .86+.14*k)
    q = spring((f-3)/12)
    if f >= 3: put(x, card('sal', 620, 130, lambda p: (p.el(74, 65, 36, GREEN), p.ln((74, 46, 74, 84), (14, 40, 22), 8), p.ln((58, 68, 74, 84, 90, 68), (14, 40, 22), 8), p.t(136, 65, 'Salary', 50), p.t(576, 65, '+$8,000', 54, GREEN, a='rm')), 40, edge=GREEN), W/2+230, 196+60*(1-q), .8+.2*q, clamp((f-2)/3), 0, -7+.14*f)
    return x
MON = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
def g_cycle(f):
    """A year of paydays: up, and back down to nothing, twelve times."""
    x = bg(f+30, GOLD, .9); x0, x1, yb, yt = 190, 1730, 770, 250; n = 12; q = clamp((f+4)/84)*n; rulers(x, x0, x1, [yb]); P = []; w = (x1-x0)/n
    for i in range(int(min(q, n-.001)*40)+1): u = i/40; a = u % 1; h = ss(0, .10, a) if a < .10 else (1-(a-.10)/.90)**1.6*.94+.06*(1-a); P.append((x0+u*w, yb-12-(yb-yt)*h))
    line(x, P, GOLD, 7, .9, 1, .30, yb); i = int(min(q, n-.01)); dot(x, P[-1], OFF, 12)
    for m in range(n): on = m <= i; txt(x, MON[m], 34, x0+(m+.5)*w, yb+44, GOLD if m == i else (200, 196, 190) if on else (84, 80, 76), 'interb')
    for m in range(i+1): a = ss(m+.08, m+.3, q); txt(x, 'PAYDAY', 24, x0+m*w+w*.12, yt-34, GREEN, 'interb', a*(1-.55*ss(m+1, m+1.6, q)))
    return x
INC = lambda u: 300+190*ss(.10, .24, u)+90*ss(.42, .54, u)+120*ss(.70, .84, u); SPN = lambda u: 258+190*ss(.15, .30, u)+92*ss(.47, .60, u)+121*ss(.75, .90, u)
def g_infl(f):
    """Every raise is followed by the spending; what is left stays the same."""
    x = bg(f+60); x0, x1, yb = 210, 1500, 810; rulers(x, x0, x1, [yb-i*150 for i in range(4)]); q = clamp((f+6)/92); U = [i/150*q for i in range(151)]; A = [(x0+(x1-x0)*u, yb-INC(u)*.86) for u in U]; B = [(x0+(x1-x0)*u, yb-SPN(u)*.86) for u in U]
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(A+B[::-1])], 255); g = m.astype(np.float32)/255*.30*ss(88, 100, f); x += g[..., None]*np.array(GREEN[::-1], np.float32); line(x, B, RED, 8, .8, 1, .20, yb); line(x, A, GOLD, 8, .9); dot(x, A[-1], OFF, 11); dot(x, B[-1], OFF, 11)
    txt(x, 'INCOME', 42, A[-1][0]+34, A[-1][1]-26, GOLD, 'interb', 1, 1, 'lm'); txt(x, 'SPENDING', 42, B[-1][0]+34, B[-1][1]+30, RED, 'interb', 1, 1, 'lm')
    for t, u in ((8, .24), (41, .54), (70, .84)):
        k = spring((f-t)/11)
        if f >= t: put(x, card('rs', 250, 84, lambda p: (p.ln((36, 54, 56, 30, 76, 54), GREEN, 9), p.t(96, 42, 'RAISE', 42)), 26, edge=GREEN), x0+(x1-x0)*u-60, yb-INC(u)*.86-92-20*(1-k), .7+.3*k, clamp((f-t+1)/3))
    return x
def g_free(f):
    """Income climbs; freedom does not move."""
    x = bg(f+10, GOLD, .9)
    for cx, n, h, c, s in ((700, 'INCOME', 90+360*out((f-4)/46), GOLD, 1), (1220, 'FINANCIAL FREEDOM', 90, GY, 0)):
        w, yb = 230, 800; z = [(cx-w/2, yb-h), (cx+w/2, yb-h), (cx+w/2, yb), (cx-w/2, yb)]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(z)], 255); m = m.astype(np.float32)/255; c_ = np.array(c[::-1], np.float32); sh = .62+.5*np.clip((xx-cx+w/2)/w, 0, 1)*(1-np.clip((xx-cx)/w*2, 0, 1)); x += (cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W//4, H//4)), (0, 0), 14), (W, H))*.35*(1 if s else .3))[..., None]*c_; x += (c_*sh[..., None]-x)*m[..., None]; x[int(yb-h):int(yb-h)+5, int(cx-w/2):int(cx+w/2)] = np.clip(c_*1.25, 0, 255)
        txt(x, n, 38, cx, yb+46, OFF, 'interb')
    x[800:803, 420:1500] += 50; return x
FV = lambda y, r=.07: 10000*(1+r)**y
def g_grow(f):
    """$10,000 left alone at 7 % a year for 40 years: 149,745."""
    x = bg(f+80, GOLD, 1.1); x0, x1, yb, yt = 240, 1680, 800, 250; q = clamp((f+2)/66); q = q*q*(3-2*q)*40; P = [(x0+(x1-x0)*i/160*q/40, yb-14-(yb-yt)*(FV(q*i/160)-10000)/140000) for i in range(161)]; rulers(x, x0, x1, [yb-i*137 for i in range(5)]); line(x, P, GOLD, 9, 1.0, 1, .42, yb); dot(x, P[-1], OFF, 14)
    for y in (0, 10, 20, 30, 40): txt(x, f'{y} years' if y else 'Today', 34, x0+(x1-x0)*y/40, yb+42, OFF if q >= y-.01 else (96, 92, 88), 'interb')
    txt(x, usd(FV(q)), 150, 560, 330, OFF, 'interb', 1, 1+.0006*f); txt(x, '$10,000 invested once, 7% a year', 38, 560, 440, GOLD, 'interb'); txt(x, 'Example. Real returns vary and are not guaranteed.', 27, 560, 492, GY, 'inter'); return x
WT = [('Investments', 1240000, 'app', (96, 110, 186)), ('Business', 860000, 'box', (206, 138, 52)), ('Property', 420000, 'bag', (62, 146, 108))]
def g_worth(f):
    """Quiet wealth, added up: 2,520,000."""
    x = bg(f+40, GOLD, 1.2); v = sum(a*ss(6+j*9, 20+j*9, f) for j, (_, a, _, _) in enumerate(WT)); txt(x, 'TOTAL ASSETS', 40, W/2, 250, GOLD, 'interb'); txt(x, usd(v), 190, W/2, 380, OFF, 'interb', 1, 1+.0008*f)
    for j, (n, a, ic, c) in enumerate(WT):
        k = spring((f-2-j*8)/13)
        if f >= 2+j*8: put(x, card('w'+n, 480, 230, lambda p, n=n, a=a, ic=ic, c=c: (icon12(p, ic, 86, 84, 44, c), p.t(156, 84, n, 44), p.t(44, 178, usd(a), 64, GOLD)), 36), W/2+(j-1)*520, 660+60*(1-k), .8+.2*k, clamp((f-1-j*8)/3), 0, (j-1)*-6)
    return x
def g_port(f):
    """A portfolio grows, with dips on the way."""
    x = bg(f+20, GREEN, .7); r = np.random.default_rng(12); n = 70; s = np.cumsum(r.normal(.012, .028, n)); s = s-np.linspace(0, s[-1]-1, n); x0, x1, yb = 240, 1680, 800; q = clamp((f+10)/66)*(n-1); k = int(q); P = [(x0+(x1-x0)*i/(n-1), yb-90-420*s[i]) for i in range(k+1)]
    if k < n-1: e = q-k; P.append((x0+(x1-x0)*q/(n-1), yb-90-420*(s[k]*(1-e)+s[k+1]*e)))
    h = (yb-90-P[-1][1])/420; rulers(x, x0, x1, [yb-i*130 for i in range(5)]); line(x, P, GREEN, 8, .9, 1, .34, yb); dot(x, P[-1], OFF, 13); txt(x, 'My portfolio', 46, 300, 236, GY, 'inter', 1, 1, 'lm'); txt(x, usd(50000+82000*max(0, h)), 130, 300, 340, OFF, 'interb', 1, 1, 'lm'); return x
def g_dollar(f):
    """One dollar, two futures: spent, or 30 years at 7 % = 7.61."""
    x = bg(f+5); k = spring((f+4)/14); o = out((f-14)/16)
    def coin(cx, cy, r, a, c=GOLD):
        if a <= .01 or r < 4: return
        m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(cx), int(cy)), int(r), 255, -1, cv2.LINE_AA); m = m.astype(np.float32)/255*a; d = np.clip(((xx-cx)*-.6+(yy-cy)*-.8)/r, -1, 1); q = np.hypot(xx-cx, yy-cy)/r; sh = (.80+.34*d)*np.where(np.abs(q-.84) < .025, .62, 1); col = np.array(c[::-1], np.float32); x[:] += (cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W//4, H//4)), (0, 0), 12), (W, H))*.3)[..., None]*col; x[:] += (np.clip(sh[..., None]*col, 0, 255)-x)*m[..., None]; txt(x, '$1', int(r*.95), cx, cy, (70, 44, 14), 'dm', a)
    L, R = W/2-430*o, W/2+430*o; fade = 1-ss(38, 54, f); coin(L, 480, 130*(.7+.3*k), fade if o > .02 else 0)
    g = 1.07**(30*ss(30, 74, f)); coin(R, 480, 130*(.7+.3*k)*(1+.42*ss(30, 74, f)), 1)
    a = clamp((f-20)/8); txt(x, 'SPENT', 54, L, 236, RED, 'interb', a); txt(x, 'INVESTED', 54, R, 236, GREEN, 'interb', a); txt(x, 'Gone.', 64, L, 480, GY, 'interb', ss(48, 58, f)); txt(x, f'${g:.2f}', 110, R, 750, OFF, 'interb', a); txt(x, 'after 30 years at 7% (example)', 32, R, 830, GY, 'inter', a); txt(x, '$0.00', 110, L, 750, mix(OFF, GY, .5), 'interb', ss(48, 58, f)); x[200:850, W//2-1:W//2+2] += 60*o; return x
def income(x, f):
    """Small notes arriving while nobody is working."""
    for j, (n, v, ic, c) in enumerate((('Dividends', '+$212', 'app', (96, 110, 186)), ('Rental income', '+$950', 'bag', (62, 146, 108)), ('Business profit', '+$1,340', 'box', (206, 138, 52)))):
        t = 10+j*24; k = spring((f-t)/12)
        if f >= t: put(x, card('in'+n, 760, 130, lambda p, n=n, v=v, ic=ic, c=c: (icon12(p, ic, 76, 65, 38, c), p.t(138, 65, n, 42), p.t(716, 65, v, 50, GREEN, a='rm')), 36, edge=(120, 116, 110)), 1440+160*(1-k), 250+j*160, .8+.2*k, clamp((f-t+1)/3), 0, -8)
    return x
def tag(x, f, n, v, col=RED, t=6, end=1e9, cx=1480, cy=800, w=640):
    """Price plate."""
    if t <= f < end: k = spring((f-t)/11); put(x, card('tg'+n+v, w, 130, lambda p: (p.rr(0, 0, 12, 130, 6, col), p.t(50, 65, n, 42, fit=w-120-X.ft('interb', 58).getlength(v)), p.t(w-40, 65, v, 58, col, a='rm')), 30, edge=col, ea=120), cx, cy+70*(1-k), .8+.2*k, clamp((f-t+1)/3)*(1-ss(end-4, end, f)))
    return x
G = {k: v for k, v in globals().items() if k[:2] == 'g_'}
if __name__ == '__main__':
    X.FT[0] = sys.argv[1]
    for a in sys.argv[3:]:
        n, fs = a.split(':'); [cv2.imwrite(f'{sys.argv[2]}/{n}_{int(f):04d}.jpg', np.clip(G[n](int(f)), 0, 255)) for f in fs.split(',')]
