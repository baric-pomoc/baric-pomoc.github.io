"""Motion graphics for Shorts 7-11: glass cards, counters and charts drawn at full resolution (1080x1920, BGR float). Every g_* function takes the frame since its cut."""
import math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; FT = [None]; _c = {}
OFF, GY, GOLD, RED, GREEN, INK = (244, 242, 236), (158, 154, 148), (226, 184, 110), (236, 78, 56), (92, 208, 130), (16, 16, 18)
ft = lambda n, s: _c.setdefault((n, s), ImageFont.truetype(f'{FT[0]}/{n}.ttf', s))
clamp = lambda x, a=0, b=1: max(a, min(b, x)); ss = lambda a, b, x: (lambda k: k*k*(3-2*k))(clamp((x-a)/(b-a))); out = lambda x: 1-(1-clamp(x))**3
def spring(x): x = clamp(x, 0, 1.6); return 1-math.exp(-5.2*x)*math.cos(8.2*x) if x > 0 else 0
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); _r = np.random.default_rng(5); DOTS = [(_r.uniform(-60, W+60), _r.uniform(620, H), _r.uniform(5, 26), _r.uniform(.2, 1), _r.uniform(-1, 1), _r.uniform(.3, 1)) for _ in range(46)]
def bg(f, tint=GOLD, glow=1.0, cy=1000, grid=True):
    """Charcoal space with a drifting warm glow, a fine floor grid and out-of-focus gold lights."""
    s = 6; Y, X = yy[::s, ::s], xx[::s, ::s]; cx = W/2+130*math.sin(f/70); g = np.exp(-(((X-cx)/560)**2+((Y-cy)/620)**2))*30*glow; b = np.array(tint[::-1], np.float32)/255; a = g[..., None]*b+np.array([13, 11.5, 11], np.float32); L = np.zeros_like(a)
    for x, y, r, k, v, z in DOTS: cv2.circle(L, (int((x+v*f*1.3)/s*16), int((y-f*z*1.1)/s*16)), int(r/s*16), tuple(float(q)*k*.42 for q in tint[::-1]), -1, cv2.LINE_AA, 4)
    a = cv2.resize(a+cv2.GaussianBlur(L, (0, 0), 1.1), (W, H), interpolation=cv2.INTER_CUBIC)
    if grid:
        G = np.zeros((H, W), np.uint8); vy = 1180; o = (f*.9) % 60
        for i in range(-16, 17): cv2.line(G, (int(W/2+i*34), vy+110), (int(W/2+i*230), H), 255, 1, cv2.LINE_AA)
        for i in range(14): q = (i*60+o)/840; y = int(vy+110+(H-vy-110)*q**2); cv2.line(G, (0, y), (W, y), 255, 1, cv2.LINE_AA)
        a += (G.astype(np.float32)/255*np.clip((yy-vy-110)/500, 0, 1)*.20)[..., None]*np.array(tint[::-1], np.float32)
    return a
def card(key, w, h, paint, r=44, fill=(27, 27, 31), edge=GOLD, ea=150, S=2):
    """Rounded glass plate with a gold hairline; paint(d, S) adds the content at S times size. Returns premultiplied BGRA."""
    if key in _c: return _c[key]
    P = 30; im = Image.new('RGBA', ((w+2*P)*S, (h+2*P)*S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); b = (P*S, P*S, (P+w)*S, (P+h)*S); m = Image.new('L', im.size); ImageDraw.Draw(m).rounded_rectangle(b, r*S, 255); g = np.linspace(1.35, .72, im.size[1])[:, None, None]*np.array(fill, np.float32); F = Image.fromarray(np.dstack([np.clip(np.broadcast_to(g, (*im.size[::-1], 3)), 0, 255), np.full(im.size[::-1], 244)]).astype(np.uint8)); im.paste(F, (0, 0), m); d = ImageDraw.Draw(im); d.rounded_rectangle(b, r*S, None, (*edge, ea), 2*S)
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); paint(Pen(ImageDraw.Draw(L), S, P, L)); im = Image.alpha_composite(im, L); a = np.asarray(im, np.float32); al = a[..., 3:]/255; a = np.dstack([a[..., 2::-1]*al, al]); _c[key] = (a, S); return _c[key]
class Pen:
    """Small drawing helper in card units."""
    def __init__(s, d, S, P, L): s.d, s.S, s.P, s.L = d, S, P, L
    def q(s, *v): return tuple((x+s.P)*s.S for x in v)
    def t(s, x, y, txt, size, col=OFF, font='interb', a='lm', fit=None):
        while fit and ft(font, int(size*s.S)).getlength(txt) > fit*s.S: size -= 1
        s.d.text(s.q(x, y), txt, (*col, 255), ft(font, int(size*s.S)), anchor=a)
    def rr(s, x0, y0, x1, y1, r, c, al=255, o=None, w=2): s.d.rounded_rectangle(s.q(x0, y0, x1, y1), r*s.S, None if c is None else (*c, al), None if o is None else (*o, 255), w*s.S)
    def el(s, x, y, r, c, al=255, o=None, w=2): s.d.ellipse(s.q(x-r, y-r, x+r, y+r), None if c is None else (*c, al), None if o is None else (*o, 255), w*s.S)
    def ln(s, p, c, w=3, al=255): s.d.line(s.q(*p), (*c, al), int(w*s.S), 'curve')
    def pg(s, p, c, al=255): s.d.polygon(s.q(*p), (*c, al))
    def arc(s, x, y, r, a, b, c, w): s.d.arc(s.q(x-r, y-r, x+r, y+r), a, b, (*c, 255), int(w*s.S))
def put(x, C, cx, cy, k=1, al=1, rz=0, ry=0, rx=0, sh=.75, blur=0):
    """Composite a card with perspective tilt (degrees) and a soft contact shadow."""
    if al <= .01 or k <= .02: return x
    a, S = C; h, w = a.shape[:2]; hw, hh = w/2/S, h/2/S; z, y1, x1 = (math.radians(v) for v in (rz, ry, rx)); q = []
    for u, v in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)):
        u, v = u*math.cos(z)-v*math.sin(z), u*math.sin(z)+v*math.cos(z); X, Z = u*math.cos(y1), u*math.sin(y1); Y, Z = v*math.cos(x1)-Z*math.sin(x1), v*math.sin(x1)+Z*math.cos(x1); p = 1700/(1700+Z*k); q.append((cx+X*k*p, cy+Y*k*p))
    q = np.float32(q); x0, y0 = np.floor(q.min(0)-70).astype(int); X1, Y1 = np.ceil(q.max(0)+110).astype(int); x0, y0, X1, Y1 = max(0, x0), max(0, y0), min(W, X1), min(H, Y1)
    if X1-x0 < 4 or Y1-y0 < 4: return x
    f = max(1, S/k/1.4); src = a if f < 1.25 else cv2.resize(a, None, fx=1/f, fy=1/f, interpolation=cv2.INTER_AREA); hs, ws = src.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([(0, 0), (ws, 0), (ws, hs), (0, hs)]), q-np.float32([x0, y0])); g = cv2.warpPerspective(src, M, (X1-x0, Y1-y0), flags=cv2.INTER_LINEAR)
    if blur: g = cv2.GaussianBlur(g, (0, 0), blur)
    R = x[y0:Y1, x0:X1]
    if sh: s = cv2.GaussianBlur(cv2.resize(g[..., 3], None, fx=.25, fy=.25), (0, 0), 7); s = cv2.resize(s, (X1-x0, Y1-y0)); R *= 1-(np.roll(s, 22, 0)*sh*al*.8)[..., None]
    R *= 1-g[..., 3:]*al; R += g[..., :3]*al; return x
def txt(x, s, size, cx, cy, col=OFF, font='interb', al=1, k=1, a='mm'):
    """Free-standing text with a soft shadow (cached per string)."""
    if al <= .01: return x
    key = ('t', s, size, col, font)
    if key not in _c:
        F = ft(font, size); w = int(F.getlength(s))+80; h = int(size*1.5)+60; m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((w/2, h/2), s, 255, F, anchor='mm'); m = np.asarray(m, np.float32)/255; _c[key] = m, cv2.GaussianBlur(m, (0, 0), size*.13)*.8
    m, sd = _c[key]; h, w = m.shape; cx = cx+(w-80)/2*k if a == 'lm' else cx-(w-80)/2*k if a == 'rm' else cx; M = np.float32([[k, 0, 0], [0, k, 0]]); W2, H2 = int(w*k)+2, int(h*k)+2; x0, y0 = int(cx-w*k/2), int(cy-h*k/2); m, sd = (cv2.warpAffine(q, M, (W2, H2), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR) for q in (m, sd)); a0, b0 = max(0, -x0), max(0, -y0); a1, b1 = min(W2, W-x0), min(H2, H-y0)
    if a1 <= a0 or b1 <= b0: return x
    R = x[y0+b0:y0+b1, x0+a0:x0+a1]; m, sd = m[b0:b1, a0:a1, None]*al, sd[b0:b1, a0:a1, None]*al; R *= 1-sd; R += (np.array(col[::-1], np.float32)-R)*m; return x
def bar(x, x0, y0, x1, y1, col, glow=.5, al=1):
    """Rounded bar with a metallic sheen and glow."""
    if x1-x0 < 3: return x
    r = int(min(y1-y0, x1-x0)/2); m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (int(x0+r), int(y0)), (int(x1-r), int(y1)), 255, -1); cv2.rectangle(m, (int(x0), int(y0+r)), (int(x1), int(y1-r)), 255, -1); [cv2.circle(m, (int(a), int(b)), r, 255, -1, cv2.LINE_AA) for a in (x0+r, x1-r) for b in (y0+r, y1-r)]
    Y0, Y1, X0, X1 = max(0, int(y0)-60), min(H, int(y1)+60), max(0, int(x0)-60), min(W, int(x1)+60); q = m[Y0:Y1, X0:X1].astype(np.float32)/255; R = x[Y0:Y1, X0:X1]; c = np.array(col[::-1], np.float32); R += (cv2.GaussianBlur(q, (0, 0), 20)*glow*.45*al)[..., None]*c; k = (yy[Y0:Y1, X0:X1]-y0)/(y1-y0); sh = 1.18-.45*k+.35*np.exp(-((k-.22)/.12)**2); R += (np.clip(sh[..., None]*c, 0, 255)-R)*(q*al)[..., None]; return x
def flash(x, k): return x+(255-x)*k if k > 0 else x
def finger(x, cx, cy, r, al=1):
    """Tap ripple."""
    L = np.zeros((H, W), np.float32); cv2.circle(L, (int(cx), int(cy)), int(r), 1, 5, cv2.LINE_AA); x += (cv2.GaussianBlur(L, (0, 0), 1.5)*al*220)[..., None]; return x
usd = lambda v: f'${v:,.0f}'
# ---------- 7: Your Income Isn't Your Wealth. 8,000 in; 2,600 + 1,150 + 1,350 + 950 + 1,500 = 7,550 out; 450 stays
def g_dash(f):
    x = bg(f+40); k = spring((f+2)/16); C = card('dash', 900, 1010, lambda p: (p.t(60, 90, 'Monthly overview', 54, OFF, 'dm'), p.ln((60, 160, 840, 160), (74, 68, 60), 2), [(p.t(60, 250+i*265, n, 44, GY), p.rr(60, 330+i*265, 840, 394+i*265, 32, (46, 45, 49))) for i, n in enumerate(('INCOME', 'EXPENSES', 'SAVINGS'))]))
    cy = 1010; put(x, C, W/2, cy, .55+.45*k, clamp((f+3)/5), 0, 34*(1-k))
    for i, (v, c) in enumerate(((8000, GOLD), (7550, RED), (450, OFF))):
        q = out((f-6-i*5)/14); y = cy-505+330+i*265
        if q > 0: bar(x, 150, y, 150+max(56, 780*v/8000)*q, y+64, c, .8); txt(x, usd(round(v*q/50)*50), 76, 930, y-78, c, 'interb', clamp(q*3), 1, 'rm')
    return x
def g_bank(f):
    x = bg(f); E = [('Rent', 2600), ('Shopping', 1350), ('Travel', 1500), ('Car', 1150), ('Dining', 950)]; T = [34+i*13 for i in range(5)]; bal = 8000*ss(6, 24, f)-sum(v*ss(t, t+9, f) for (_, v), t in zip(E, T)); k = spring((f+4)/18); red = ss(70, 96, f); col = tuple(int(a+(b-a)*red) for a, b in zip(OFF, RED)); z = 1+.035*f/120
    put(x, card('acct', 880, 440, lambda p: (p.t(60, 72, 'Bank account', 46, GOLD), p.el(790, 72, 22, GOLD, 70), p.el(764, 72, 22, GOLD, 150), p.t(60, 380, 'What you keep', 40, GY, 'inter'))), W/2, 790, z*(.8+.2*k), 1, 0, 10*math.sin(f/45)); txt(x, usd(round(bal/10)*10), 176, W/2, 790, col, 'interb', 1, z*(1+.07*math.exp(-((f-100)/5)**2)))
    if f < 36: q = spring((f-1)/14); put(x, card('sal', 760, 170, lambda p: (p.el(88, 85, 44, GREEN), p.ln((88, 108, 88, 64), OFF, 8), p.ln((68, 82, 88, 62, 108, 82), OFF, 8), p.t(160, 85, 'Salary', 54), p.t(716, 85, '+$8,000', 66, GREEN, a='rm')), 40, edge=GREEN), W/2, 1110+420*(1-q)-250*ss(26, 35, f), 1-.5*ss(26, 35, f), 1-ss(28, 35, f), 0, 12*(1-q))
    for i, ((n, v), t) in enumerate(zip(E, T)):
        q = spring((f-t)/12); j = sum(clamp((f-u)/6) for u in T[i+1:])
        if f >= t: put(x, card(n, 760, 138, lambda p, n=n, v=v: (p.rr(0, 0, 16, 138, 8, RED), p.t(64, 69, n, 52), p.t(712, 69, '−'+usd(v), 60, RED, a='rm')), 30, edge=RED, ea=90), W/2+520*(1-q)*(-1)**i, 1100+j*104, 1-.05*j, 1-.24*j, 0, (-16)**1*(1-q)*(-1)**i)
    return x
# ---------- 8: The Silent Money Leak
PAY = [('Streaming plan', '14.99', 'play', (206, 62, 48)), ('App subscription', '9.99', 'app', (96, 110, 186)), ('Delivery fee', '5.99', 'box', (206, 138, 52)), ('Monthly service', '12.99', 'loop', (62, 146, 108)), ('Cloud storage', '2.99', 'app', (110, 110, 118)), ('Music plan', '10.99', 'play', (160, 72, 140)), ('Bank fee', '4.50', 'loop', (150, 112, 60)), ('Coffee', '5.75', 'box', (140, 92, 60)), ('Fitness app', '12.99', 'app', (62, 132, 150))]
def icon(p, k, x, y, r, c):
    p.rr(x-r, y-r, x+r, y+r, r*.46, c)
    if k == 'play': p.pg((x-r*.30, y-r*.46, x-r*.30, y+r*.46, x+r*.50, y), OFF)
    if k == 'app': [p.rr(x+a*r*.52-r*.20, y+b*r*.52-r*.20, x+a*r*.52+r*.20, y+b*r*.52+r*.20, r*.08, OFF) for a in (-.6, .6) for b in (-.6, .6)]
    if k == 'box': p.rr(x-r*.5, y-r*.32, x+r*.5, y+r*.5, r*.08, OFF); p.ln((x-r*.5, y-r*.05, x+r*.5, y-r*.05), c, r*.10); p.ln((x, y-r*.32, x, y-r*.05), c, r*.10)
    if k == 'loop': p.arc(x, y, r*.5, -60, 220, OFF, r*.18); a = math.radians(-60); X, Y = x+r*.42*math.cos(a), y+r*.42*math.sin(a); p.pg((X-r*.30, Y-r*.10, X+r*.12, Y-r*.36, X+r*.16, Y+r*.20), OFF)
def note(i, big=False):
    n, v, k, c = PAY[i % len(PAY)]; h = 330 if big else 150; return card(f'n{i % len(PAY)}{big}', 860, h, (lambda p: (icon(p, k, 120, 120, 62, c), p.t(214, 92, n, 58), p.t(214, 152, 'Charged automatically', 38, GY, 'inter'), p.t(810, 262, '−$'+v, 92, RED, a='rm'), p.t(60, 268, 'Every month' if k != 'box' else 'Every order', 42, GOLD))) if big else (lambda p: (icon(p, k, 86, 75, 42, c), p.t(156, 75, n, 50), p.t(816, 75, '−$'+v, 54, RED, a='rm'))), 40, edge=(120, 116, 110))
def g_notes(f):
    x = bg(f, RED if False else GOLD, .9); k = spring((f+3)/16); put(x, card('phone', 640, 1240, lambda p: (p.rr(14, 14, 626, 1226, 74, (9, 9, 11)), p.rr(240, 40, 400, 72, 16, (30, 30, 33)), p.t(320, 190, '8:42', 130, OFF, 'inter', 'mm')), 88, (44, 44, 48)), W/2, 1140, .86+.14*k+.0006*f, 1, 0, -14+.16*f)
    T = [3+int(66*(1-(1-i/13)**.75)) for i in range(13)]; n = sum(f >= t for t in T)
    for i in range(max(0, n-9), n):
        q = spring((f-T[i])/11); j = sum(clamp((f-u)/5) for u in T[i+1:]); put(x, note(i), W/2+14*math.sin(i*2.1), 960+j*134-170*(1-q), .72+.28*q, clamp((f-T[i]+1)/3)*(1 if j < 3.6 else clamp(5.0-j)), 1.6*math.sin(i*1.7), 0, 0, .8)
    if f > 20: c = 3*n; al = clamp((f-20)/6); put(x, card(f'cnt{c}', 330, 118, lambda p: p.t(165, 59, f'{c} payments', 44, OFF, a='mm'), 59, (150, 34, 24), RED, 0), 830, 640, .9+.1*spring((f-20)/10), al, 4)
    return x
def over8(g, x, i):
    if 30 <= i < 44:      # the scene freezes: colour drains, the frame tightens
        k = out((i-30)/7); z = 1+.05*k+.004*(i-30); x = cv2.warpAffine(x, np.float32([[z, 0, W/2*(1-z)], [0, z, 1000*(1-z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); q = x.mean(2, keepdims=True); x = x*(1-.88*k)+q*.88*k*np.array([1.05, 1, .97], np.float32); x = flash(x, .75*(1-(i-30)/4)) if i < 34 else x
    if 126 <= i < 218:
        s = cv2.resize(cv2.GaussianBlur(cv2.resize(x, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 2.2), (W, H)); x = x*.35+s*.33
        for j in range(4):
            t = 126+j*22; q = spring((i-t)/12); o = ss(t+21, t+29, i) if j < 3 else 0
            if i >= t: put(x, note(j, True), W/2+620*(1-q)-90*o, 1220+(-265)*o, 1.02-.14*o, clamp((i-t+1)/3)*(1-.72*o)*(1-ss(t+43, t+50, i)), 0, -26*(1-q))
    return x
def g_total(f):
    x = bg(f+30, GOLD, 1.1); C = [('Subscriptions', 148, 4, GOLD), ('Fees', 62, 46, (214, 128, 70)), ('Daily habits', 207, 72, RED)]; tot = sum(v*ss(t, t+22, f) for _, v, t, _ in C); k = spring((f+3)/16); z = 1+.0005*f
    put(x, card('tot', 900, 1000, lambda p: (p.t(60, 84, 'Small payments', 54, OFF, 'dm'), p.t(840, 84, 'per month', 42, GY, 'inter', 'rm'), p.ln((60, 150, 840, 150), (74, 68, 60), 2), [(p.t(60, 455+i*178, n, 46, GY), p.rr(60, 500+i*178, 840, 550+i*178, 25, (46, 45, 49))) for i, (n, _, _, _) in enumerate(C)]), 48), W/2, 1000, (.7+.3*k)*z, 1, 0, 22*(1-k)); red = ss(30, 95, f); txt(x, usd(tot), 210, W/2, 1000-500+290, tuple(int(a+(b-a)*red) for a, b in zip(OFF, RED)), 'interb', 1, z*(1+.05*math.exp(-((f-94)/4)**2)))
    for i, (n, v, t, c) in enumerate(C):
        q = ss(t, t+22, f); y = 1000-500+500+i*178
        if q > 0: bar(x, W/2-390*z, y, W/2+(-390+max(52, 780*v/230*q))*z, y+50, c, .8); txt(x, usd(v*q), 60, W/2+388, y-44, c, 'interb', clamp((f-t)/5), 1, 'rm')
        for m in range(5):
            u = (f-t+4-m*4)/13
            if 0 < u < 1: a = ss(0, 1, u); X = (W+100)*(1-a)+(W/2+100)*a if i % 2 else (-100)*(1-a)+(W/2-60)*a; Y = (1500-m*160)*(1-a)+(y+25)*a-90*math.sin(math.pi*a); put(x, note(i*3+m), X, Y, .42*(1-.45*a), 1-ss(.8, 1, u), 10*(1-a)*(-1)**m, 0, 0, .5)
    return x
def g_cancel(f):
    x = bg(f+60, GOLD, 1.2); L = [('Streaming plan', '14.99', 1, 0), ('App subscription', '9.99', 0, 1), ('Monthly service', '12.99', 0, 3), ('Music plan', '10.99', 1, 5), ('Fitness app', '12.99', 0, 8)]; T = {1: 10, 2: 22, 4: 34}; k = spring((f+3)/16); z = 1+.0006*f
    put(x, card('lst', 920, 960, lambda p: (p.t(60, 88, 'Recurring payments', 54, OFF, 'dm'), p.ln((60, 156, 860, 156), (74, 68, 60), 2)), 48), W/2, 1000, (.75+.25*k), 1, 0, -20*(1-k))
    for i, (n, v, keep, pi) in enumerate(L):
        y = 740+i*124; o = ss(T[i], T[i]+7, f) if i in T else 0; a = clamp((f+6-i*2)/5)*(1-.55*o); txt(x, n, 48, 150, y, OFF, 'inter', a, 1, 'lm'); txt(x, '$'+v, 48, 790, y, OFF if keep else tuple(int(p+(q-p)*o) for p, q in zip(OFF, GY)), 'interb', a, 1, 'rm')
        c = tuple(int(p+(q-p)*o) for p, q in zip(GOLD, (74, 74, 80))); put(x, card(f'tg{int(o*10)}', 104, 58, lambda p, o=o: p.el(75-46*o, 29, 23, OFF), 29, c, c, 0), 872, y, 1, clamp((f+6-i*2)/5), sh=.3)
        if o > 0: w = int(640*o); x[y-2:y+3, 150:150+w] += (np.array(RED[::-1], np.float32)-x[y-2:y+3, 150:150+w])*.9
        if i in T: q = (f-T[i])/12; 0 < q < 1 and finger(x, 872, y, 30+60*out(q), 1-q)
    s = sum(v*ss(T[i], T[i]+8, f) for i, v in ((1, 9.99), (2, 12.99), (4, 12.99))); x = txt(x, 'Back in your pocket', 40, 150, 1398, GY, 'inter', clamp((f-10)/6), 1, 'lm'); return txt(x, f'+${s:.0f}/mo', 76, 922, 1398, GREEN, 'interb', clamp((f-10)/6), 1+.10*math.exp(-((f-42)/4)**2), 'rm')
# ---------- 9: Your Brain Wants You to Spend
def bag(p, x, y, s, c): p.rr(x-s*.42, y-s*.28, x+s*.42, y+s*.48, s*.1, c); p.arc(x, y-s*.26, s*.22, 180, 360, c, s*.09)
def ping(x, f, y, al=1):
    q = spring((f+1)/13); return put(x, card('arr', 800, 190, lambda p: (p.rr(36, 38, 150, 152, 34, GOLD), bag(p, 93, 98, 74, INK), p.t(186, 72, 'NEW ARRIVAL', 54, OFF), p.t(186, 132, 'Picked just for you', 42, GY, 'inter'), p.t(764, 72, 'now', 36, GY, 'inter', 'rm')), 48), W/2, y+190*(1-q), .8+.2*q, clamp((f+1)/3)*al, 0, 0, 14*(1-q)) if f >= 0 else x
def over9(g, x, i):
    if 34 <= i < 95:
        f = i-34; q = spring((f+2)/15); pr = math.exp(-((f-32)/3.2)**2); done = f >= 35; y = 1290+260*(1-q)
        put(x, card('prod', 880, 400, lambda p: (p.t(56, 84, 'Gold Chronograph', 60, OFF, 'dm', fit=440), p.t(56, 150, 'Limited edition', 40, GY, 'inter'), p.t(824, 112, '$2,400', 78, GOLD, a='rm')), 48), W/2, y, .9+.1*q)
        C = card('buy', 768, 150, lambda p: p.t(384, 77, 'BUY NOW', 68, INK, a='mm'), 75, (232, 190, 112), (255, 226, 170), 255) if not done else card('ok', 768, 150, lambda p: (p.t(420, 77, 'ORDER PLACED', 60, OFF, a='mm'), p.ln((104, 78, 126, 100, 166, 54), OFF, 10)), 75, (30, 140, 76), GREEN, 255)
        put(x, C, W/2, y+86, (1+.025*math.sin(f*.55)*(f < 28))*(1-.09*pr)*(1+.05*math.exp(-((f-39)/3)**2) if done else 1)); 30 <= f < 46 and finger(x, W/2+120, y+90, 24+14*(f-30), 1-(f-30)/16)
    if 104 <= i < 165: ping(x, i-108, 1300, 1-ss(154, 163, i))
    if 440 <= i < 512:
        f = i-446; q = spring(f/15); sel = ss(26, 33, f)
        if f >= 0: put(x, card(f'cart{int(sel*8)}', 880, 380, lambda p: (p.t(56, 72, 'In your cart', 44, GY, 'inter'), p.t(56, 142, 'Gold Chronograph', 54, OFF, 'dm'), p.t(824, 142, '$2,400', 60, GOLD, a='rm'), p.rr(56, 222, 356, 334, 56, (52-14*sel, 52-14*sel, 57-14*sel) and tuple(int(56-18*sel) for _ in '123')), p.t(206, 279, 'Buy now', 46, tuple(int(a+(b-a)*sel) for a, b in zip(OFF, (112, 110, 108))), a='mm'), p.rr(384, 222, 824, 334, 56, tuple(int(a+(b-a)*sel) for a, b in zip((56, 56, 56), GOLD))), p.t(604, 279, 'Wait 24 hours', 48, tuple(int(a+(b-a)*sel) for a, b in zip(OFF, INK)), a='mm')), 48), W/2, 1300+200*(1-q), .85+.15*q, clamp((f+1)/4)*(1-ss(56, 65, f)))
        24 <= f < 42 and finger(x, 640, 1390, 24+13*(f-24), 1-(f-24)/18)
    return x
# ---------- 10: One Skill Can Change Your Earning Potential
def g_jobs(f):
    x = bg(f+20); k = spring((f+3)/15); J = [('Freelance project', '+$3,000', 'app', (96, 110, 186)), ('Senior position', '+30% pay', 'up', (62, 146, 108)), ('New client', 'Inquiry', 'play', (206, 138, 52))]; put(x, card('jobs', 940, 900, lambda p: (p.t(60, 90, 'Opportunities', 62, OFF, 'dm'), p.ln((60, 160, 880, 160), (74, 68, 60), 2)), 48), W/2, 1010, .7+.3*k, 1, 0, 26*(1-k))
    for i, (a, b, ic, c) in enumerate(J):
        q = spring((f-3-i*6)/13)
        if f >= 3+i*6: put(x, card('j'+a, 840, 196, lambda p, a=a, b=b, ic=ic, c=c: ((icon(p, ic, 104, 98, 54, c) if ic != 'up' else (p.rr(50, 44, 158, 152, 25, c), p.ln((104, 126, 104, 76), OFF, 9), p.ln((80, 98, 104, 72, 128, 98), OFF, 9))), p.t(190, 98, a, 48, fit=370), p.t(800, 98, b, 50, GOLD, a='rm')), 36, (42, 42, 48), GOLD, 90), W/2+500*(1-q), 830+i*222, .9+.1*q, 1, 0, -18*(1-q))
    return x
AD = [('GET RICH IN 7 DAYS', (206, 62, 48)), ('SECRET METHOD', (150, 90, 190)), ('10X OVERNIGHT', (206, 138, 52)), ('NO WORK NEEDED', (62, 120, 190)), ('COPY MY TRICK', (190, 60, 120)), ('EASY MONEY', (52, 150, 100)), ('LAST CHANCE', (206, 62, 48))]
def ad(i, big=False): n, c = AD[i]; return card(f'ad{i}{big}', 820 if big else 500, 300 if big else 190, (lambda p: (p.rr(0, 0, 820, 74, 40, c), p.rr(0, 38, 820, 74, 0, c), p.t(410, 178, n, 74, OFF, a='mm', fit=730), p.t(410, 256, 'Tap now', 40, GY, 'inter', 'mm'), p.ln((756, 24, 782, 50), OFF, 6), p.ln((782, 24, 756, 50), OFF, 6))) if big else (lambda p: (p.rr(0, 0, 500, 52, 34, c), p.rr(0, 30, 500, 52, 0, c), p.t(250, 122, n, 46, OFF, a='mm', fit=440), p.ln((452, 18, 470, 36), OFF, 5), p.ln((470, 18, 452, 36), OFF, 5))), 40 if big else 34, (40, 38, 42), c, 220)
def over10(g, x, i):
    if 94 <= i < 158:
        for j, (cx, cy, rz) in enumerate(((250, 660, -7), (840, 790, 6), (240, 1010, 5), (850, 1130, -6), (300, 1285, -4), (790, 1320, 5), (560, 925, 3))):
            t = 96+j*7; q = spring((i-t)/11)
            if i >= t: put(x, ad(j), cx+7*math.sin(i*.21+j), cy+6*math.cos(i*.17+j*2), (.4+.6*q)*1.0, clamp((i-t+1)/3), rz, 0, 0, .8)
    if i >= 450: k = ss(478, 508, i); y = np.arange(H, dtype=np.float32); x *= (1-.72*k*np.clip((y-1180)/330, 0, 1))[:, None, None]      # calm, dark ground for the logo over the city lights
    return x
def g_close(f):
    x = bg(f+50); T = [7, 15, 22, 28, 34]; k = spring((f-6)/22)
    S = card('one', 860, 420, lambda p: (p.rr(0, 0, 860, 84, 44, GOLD), p.rr(0, 44, 860, 84, 0, GOLD), p.t(430, 238, 'ONE SKILL', 116, GOLD, 'dm', 'mm'), p.t(430, 352, 'Learn it well', 48, OFF, 'inter', 'mm')), 44, (34, 32, 32), GOLD, 255); a = ss(26, 38, f); put(x, S, W/2, 1000, .82+.18*spring((f-34)/14), .25+.75*a)
    for n, j in enumerate((4, 3, 2, 1, 0)):
        t = T[4-n]; q = ss(t, t+6, f); o = 4-n
        if q < 1: cx, cy = W/2+(-1)**j*70*(j > 0)+20*(j-2), 800+n*110; put(x, ad(j, True), cx, cy, 1-.3*q, 1-q, (-1)**j*3, 0, 0, .8); 0 <= f-t < 10 and finger(x, cx+362, cy-112, 14+9*(f-t), 1-(f-t)/10)
    return x
def g_build(f):
    x = bg(f+80, GOLD, 1.2); k = spring((f+3)/14); put(x, card('app', 720, 940, lambda p: (p.rr(16, 16, 704, 924, 58, (16, 16, 19)), p.t(360, 84, 'My first project', 50, OFF, 'dm', 'mm')), 74, (46, 46, 52)), W/2, 1000, .8+.2*k, 1, 0, 14*math.sin((f+10)/26))
    B = [((0, -250), (600, 210), GOLD, -1), ((-155, -30), (290, 190), (120, 122, 134), 1), ((155, -30), (290, 190), (120, 122, 134), -1), ((0, 160), (600, 150), (90, 92, 102), 1), ((0, 330), (600, 118), GREEN, -1)]; sw = 14*math.sin((f+10)/26)
    for i, ((dx, dy), (w, h), c, s) in enumerate(B):
        t = 1+i*5; q = spring((f-t)/12)
        if f >= t: put(x, card(f'b{i}', w, h, lambda p, i=i, w=w, h=h: (p.t(w/2, h/2, 'Launch', 60, OFF, a='mm') if i == 4 else p.rr(40, h/2-10, w-40-(i == 0)*180, h/2+10, 10, OFF, 120)), 30, tuple(int(v*.82) for v in c), c, 255), W/2+dx*math.cos(math.radians(sw))+s*700*(1-q), 1040+dy, .8+.2*q, 1, s*20*(1-q), sw)
    return x
# ---------- 11: Stop Comparing Your Financial Life
FR = [None]
def photo():
    """The car from the opening, as a post in the feed."""
    if 'photo' not in _c:
        im = cv2.imread(f'{FR[0]}/c_drive_0030.png'); im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC)[640:1330]; im = np.clip(im.astype(np.float32)*1.12, 0, 255).astype(np.uint8); pic = Image.fromarray(im[..., ::-1]).resize((1640, 1048))
        def paint(p): m = Image.new('L', pic.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *pic.size), 56, 255); p.L.paste(pic, (p.P*2+40, p.P*2+220), m); p.el(66, 64, 30, GOLD); p.t(114, 64, 'New car day', 44); p.t(800, 64, '12K', 44, (240, 96, 90), a='rm')
        card('photo', 860, 674, paint, 44)
    return _c['photo']
def g_story(f):
    x = bg(f+30, (190, 184, 176), .9); k = spring((f+3)/15); lift = ss(6, 18, f); put(x, photo(), W/2, 960-120*lift, .94*(.8+.2*k)-.10*lift, 1, 0, 9*math.sin((f+6)/24)); L = [('DEBT', 200, (214, 118, 92)), ('SAVINGS', 540, (150, 178, 196)), ('YEARS OF WORK', 880, (214, 184, 130))]
    for i, (n, cx, c) in enumerate(L):
        t = 14+i*9; q = out((f-t)/9); y0 = 1126
        if q <= 0: continue
        P = np.zeros((H, W), np.uint8); p0, p1 = (540, y0), (cx, 1238); pts = np.array([(p0[0]+(p1[0]-p0[0])*ss(0, 1, u), p0[1]+(p1[1]-p0[1])*u) for u in np.linspace(0, q, 24)]); cv2.polylines(P, [np.int32(pts*16)], False, 255, 5, cv2.LINE_AA, 4); R = x[1110:1250]; R += (np.array(c[::-1], np.float32)-R)*(P[1110:1250, :, None].astype(np.float32)/255)
        s = spring((f-t-5)/12)
        if f > t+5: put(x, card('st'+n, 316, 236, lambda p, n=n, c=c: (p.t(158, 88, '?', 118, c, 'dm', 'mm'), p.t(158, 186, n, 42, OFF, a='mm', fit=286)), 36, (36, 36, 40), c, 200), cx, 1352, (.5+.5*s)*1.02, clamp((f-t-4)/3))
    return x
def feed(f):
    """The luxury posts she is scrolling past: three pictures from these films."""
    if 'strip' not in _c:
        L = Image.new('RGB', (640, 2700), (24, 22, 24)); d = ImageDraw.Draw(L)
        for i, (n, t, k, a) in enumerate((('p_prod_0030', 'New watch day', '8.4K', 380), ('k_lux_0015', 'Treat yourself', '15K', 560), ('c_drive_0030', 'New car day', '12K', 640))):
            im = cv2.resize(cv2.imread(f'{FR[0]}/{n}.png'), (1080, 1920), interpolation=cv2.INTER_CUBIC)[a:a+1080]; im = np.clip(im.astype(np.float32)*1.3, 0, 255).astype(np.uint8); L.paste(Image.fromarray(im[..., ::-1]).resize((640, 640)), (0, i*840+110)); d.ellipse((26, i*840+26, 84, i*840+84), GOLD); d.text((106, i*840+55), t, OFF, ft('interb', 44), anchor='lm'); d.text((26, i*840+790), k+' likes', (240, 96, 90), ft('interb', 40), anchor='lm')
        _c['strip'] = L
    o = int(1680*(ss(4, 20, f)+ss(26, 42, f))/2); m = Image.new('L', (640, 840), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 639, 839), 56, 255)
    C = card(f'feed{o}', 332, 432, lambda p: p.L.paste(_c['strip'].crop((0, o, 640, o+840)), (p.P*2+12, p.P*2+12), m), 34, edge=GOLD, ea=230); return C
def over11(g, x, i):
    y = np.arange(H, dtype=np.float32)
    if i < 97: x *= (1-.62*(1-ss(92, 97, i))*np.clip((560-y)/160, 0, 1))[:, None, None]      # bright windows step back behind the title
    if 98 <= i < 156: k = spring((i-98)/14); put(x, feed(i-98), 190+(k-1)*300, 850, .82+.13*k, min(1, k)*(1-ss(150, 155, i)), -3, 14*math.sin(i/22)); [_c.pop(q) for q in [q for q in _c if str(q).startswith('feed')][:-1]]
    if i >= 452: x *= (1-.5*ss(478, 508, i)*np.clip((y-1420)/140, 0, 1))[:, None, None]
    return x
# ---------- 12: Where Does All Your Money Go? (22 s)
SUB12 = [('Streaming plan', '14.99', 'play', (206, 62, 48)), ('Music plan', '10.99', 'play', (160, 72, 140)), ('App plan', '9.99', 'app', (96, 110, 186)), ('Fitness app', '12.99', 'app', (62, 132, 150)), ('Cloud storage', '2.99', 'app', (110, 110, 118)), ('Delivery fee', '5.99', 'box', (206, 138, 52)), ('Coffee', '7.50', 'cup', (140, 92, 60)), ('Snacks', '3.50', 'box', (150, 112, 60)), ('Online buy', '24.50', 'bag', (62, 146, 108)), ('Ride', '11.80', 'loop', (70, 120, 170))]
def icon12(p, k, x, y, r, c):
    if k == 'cup': p.rr(x-r, y-r, x+r, y+r, r*.46, c); p.rr(x-r*.46, y-r*.30, x+r*.26, y+r*.46, r*.16, OFF); p.arc(x+r*.28, y+r*.04, r*.22, -90, 90, OFF, r*.11); [p.ln((x+a*r, y-r*.62, x+a*r, y-r*.40), OFF, r*.09) for a in (-.28, .06)]
    elif k == 'bag': p.rr(x-r, y-r, x+r, y+r, r*.46, c); bag(p, x, y, r*1.2, OFF)
    else: icon(p, k, x, y, r, c)
def n12(i): n, v, k, c = SUB12[i % 10]; return card(f'm{i % 10}', 860, 150, lambda p: (icon12(p, k, 86, 75, 42, c), p.t(156, 75, n, 50), p.t(816, 75, '−$'+v, 54, RED, a='rm')), 40, edge=(120, 116, 110))
def renew(j): n, v, k, c = SUB12[j]; return card(f'r{j}', 860, 330, lambda p: (icon12(p, k, 120, 120, 62, c), p.t(214, 92, n, 58), p.t(214, 152, ('Last used 7 months ago', 'Charged automatically', 'Charged automatically')[j], 40, GOLD if j == 0 else GY, 'inter'), p.t(810, 262, '−$'+v, 92, RED, a='rm'), p.rr(60, 232, 300, 296, 32, (120, 30, 22)), p.t(180, 264, 'RENEWED', 38, OFF, a='mm')), 40, edge=(120, 116, 110))
def pricetag(x, i, a, b, n, v, y=1335):
    """What this habit costs, on the picture."""
    if a <= i < b: q = spring((i-a)/11); put(x, card('pt'+n, 780, 140, lambda p: (p.rr(0, 0, 14, 140, 7, RED), p.t(56, 70, n, 52, fit=400), p.t(736, 70, '−$'+v, 66, RED, a='rm')), 34, edge=RED, ea=120), W/2, y+120*(1-q), .8+.2*q, clamp((i-a+1)/3)*(1-ss(b-4, b, i)))
def over12(g, x, i):
    if 8 <= i < 44:
        for j, (k, cy, rz) in enumerate(((0, 1010, -2), (5, 1150, 2), (6, 1290, -1.5))):
            t = 10+j*8; q = spring((i-t)/11)
            if i >= t: put(x, n12(k), W/2+(-1)**j*16+(1-q)*420, cy, .74+.10*q, clamp((i-t+1)/3)*(1-ss(39, 43, i)), rz, 0, 0, .8)
    if 90 <= i < 154:
        s = cv2.resize(cv2.GaussianBlur(cv2.resize(x, (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 1.6), (W, H)); k = ss(92, 100, i); x = x*(1-.55*k)+s*.30*k
        for j in range(3):
            t = 96+j*18; q = spring((i-t)/12); o = sum(ss(t+18*u, t+18*u+8, i) for u in range(1, 3-j))
            if i >= t: put(x, renew(j), W/2+560*(1-q), 1230-250*o, 1.02-.09*o, clamp((i-t+1)/3)*(1-.42*o), 0, -24*(1-q))
    pricetag(x, i, 226, 265, 'Streaming plan', '14.99'); pricetag(x, i, 272, 301, 'Delivery fee', '5.99'); pricetag(x, i, 312, 337, 'Extra coffee', '7.50')
    if 350 <= i < 370: q = spring((i-350)/10); put(x, card('op', 640, 140, lambda p: (p.ln((60, 72, 84, 96, 126, 46), OFF, 10), p.t(160, 70, 'ORDER PLACED', 54, OFF)), 70, (30, 140, 76), GREEN, 255), W/2, 1335, .8+.2*q, clamp((i-349)/3)); 350 <= i < 362 and finger(x, W/2, 1335, 40+14*(i-350), 1-(i-350)/12)
    return x
def g_month(f):
    """A month of quiet charges, dropping onto the calendar one by one."""
    x = bg(f+20); k = spring((f+3)/15); ry = 9*math.sin((f+4)/26); D = {1: 0, 3: 2, 6: 3, 9: 5, 12: 4, 14: 1, 17: 3, 20: 7, 22: 2, 25: 6, 28: 4}; n = sum(f >= 5+j*4 for j in range(11)); cw, y0 = 122, 226
    def paint(p):
        p.t(50, 82, 'This month', 58, OFF, 'dm'); p.t(870, 82, f'{n} payment'+'s'*(n != 1), 46, (255, 120, 96), a='rm'); p.ln((50, 146, 870, 146), (74, 68, 60), 2)
        for d in range(1, 31): c, r = (d-1) % 7, (d-1)//7; p.rr(34+c*cw, y0-50+r*132, 34+c*cw+cw-10, y0-50+r*132+122, 20, (44, 43, 48)); p.t(50+c*cw, y0-26+r*132, str(d), 27, GY, 'inter')
    put(x, card(f'cal{n}', 920, 860, paint, 48), W/2, 990, .8+.2*k, 1); [_c.pop(q) for q in [q for q in _c if str(q).startswith('cal')][:-1]]
    for j, (d, s) in enumerate(D.items()):
        t = 5+j*4; q = (f-t)/7
        if q < 0: continue
        nm, v, ic, col = SUB12[s]; c, r = (d-1) % 7, (d-1)//7; z = .8+.2*k; cx, cy = W/2+(34+c*cw+(cw-10)/2-460)*z, 990+(y0-50+r*132+61-430)*z; e = out(q); put(x, card(f'cc{s}', 112, 122, lambda p, ic=ic, col=col, v=v: (icon12(p, ic, 56, 44, 29, col), p.t(56, 98, '$'+v, 34, OFF, a='mm', fit=102)), 20, (74, 30, 26), RED, 255), cx, cy-150*(1-e), z*(1.9-.9*e), clamp(q*3), 14*(1-e), 0, 0, .7)
    return x
SUM12 = [(0, 1), (6, 18), (5, 8), (8, 6), (1, 1), (7, 14), (9, 5), (3, 1), (2, 1), (4, 1)]; TOT12 = sum(float(SUB12[s][1])*n for s, n in SUM12)      # 14.99 + 135 + 47.92 + 147 + 10.99 + 49 + 59 + 12.99 + 9.99 + 2.99 = 489.87
def g_sum(f):
    """Ten small numbers, then one big one that eats the budget."""
    x = bg(f+40, GOLD, 1.1); z = 1+.0009*f; T0 = 56; p = ss(T0, T0+44, f); k = spring((f-T0+4)/18)
    if f > T0-4:
        R = 250; L = np.zeros((H, W), np.uint8); cy = 890; cv2.ellipse(L, (W//2, cy), (int(R*z), int(R*z)), 0, 0, 360, 255, 30, cv2.LINE_AA); x += (np.array([54, 50, 50], np.float32)-x)*(L.astype(np.float32)/255*clamp((f-T0+4)/6))[..., None]; L[:] = 0; cv2.ellipse(L, (W//2, cy), (int(R*z), int(R*z)), -90, 0, 360*.92*p, 255, 30, cv2.LINE_AA); m = L.astype(np.float32)/255; col = np.array([a+(b-a)*p for a, b in zip(GOLD, RED)][::-1], np.float32); x += (cv2.GaussianBlur(cv2.resize(m, None, fx=.25, fy=.25), (0, 0), 9).repeat(4, 0).repeat(4, 1)*.6)[..., None]*col; x += (col-x)*m[..., None]
        v = sum(float(SUB12[s][1])*n*ss(T0+j*4, T0+j*4+9, f) for j, (s, n) in enumerate(SUM12)); txt(x, usd(v), 146, W/2, cy-10, tuple(int(a+(b-a)*p) for a, b in zip(OFF, RED)), 'interb', clamp((f-T0+2)/5), z*(1+.08*math.exp(-((f-T0-46)/4)**2))); txt(x, 'every month', 50, W/2, cy+104, GY, 'inter', clamp((f-T0)/6))
        a = ss(T0+26, T0+33, f); pb = ss(T0+30, T0+50, f); txt(x, 'Your budget', 50, 150, 1262, OFF, 'interb', a, 1, 'lm'); q = 1-.86*pb; bar(x, 150, 1306, 930, 1366, (46, 45, 49), 0, a); bar(x, 150, 1306, 150+780*q, 1366, tuple(int(m+(n-m)*pb) for m, n in zip(GREEN, RED)), .8, a)
    for j, (s, n) in enumerate(SUM12):
        nm, v, ic, c = SUB12[s]; col, row = (j % 2, j//2); X, Y = 304+col*472, 650+row*176; t = 1+j*3.4; q = spring((f-t)/12); u = ss(T0+j*4-9, T0+j*4+4, f)
        if f < t or u >= 1: continue
        put(x, card(f's{j}', 450, 166, lambda p, nm=nm, v=v, ic=ic, c=c, n=n: (icon12(p, ic, 68, 83, 42, c), p.t(128, 56, nm, 38, GY, 'inter', fit=300), p.t(128, 112, '$'+v, 58, OFF), n > 1 and p.t(422, 114, f'×{n}', 42, GOLD, a='rm')), 34, edge=(120, 112, 100), ea=130), X+(W/2-X)*u, Y+(890-Y)*u-60*math.sin(math.pi*u), (.6+.4*q)*(1-.75*u), clamp((f-t+1)/3)*(1-ss(.75, 1, u)), 8*u*(-1)**j)
    return x
def storm12(f):
    """The phone lights up with everything at once."""
    x = bg(f, GOLD, .9); put(x, card('phone', 640, 1240, lambda p: (p.rr(14, 14, 626, 1226, 74, (9, 9, 11)), p.rr(240, 40, 400, 72, 16, (30, 30, 33)), p.t(320, 190, '8:42', 130, OFF, 'inter', 'mm')), 88, (44, 44, 48)), W/2, 1140, .90+.0015*f, 1, 0, -10+.5*f); T = [-6+j*2.6 for j in range(12)]
    for j in range(12):
        q = spring((f-T[j])/9); d = sum(clamp((f-u)/4) for u in T[j+1:])
        if f >= T[j]: put(x, n12(j*3+5), W/2+14*math.sin(j*2.1), 860+d*128-170*(1-q), .72+.24*q, clamp((f-T[j]+1)/3)*(1 if d < 3.4 else clamp(4.6-d)), 1.8*math.sin(j*1.7), 0, 0, .8)
    return x
G = {k: v for k, v in globals().items() if k.startswith('g_')}
def snug(g, k, cy=1010): return lambda f: cv2.warpAffine(g(f), np.float32([[k, 0, W/2*(1-k)], [0, k, cy*(1-k)]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)      # tall cards: clear of the title above and the subtitle below
for _n, _k in (('g_dash', .89), ('g_total', .90), ('g_cancel', .92), ('g_build', .95)): G[_n] = snug(G[_n], _k)
G['g_notes'] = snug(G['g_notes'], .93, 1200)
G['g_storm'] = lambda f: storm12(f)
