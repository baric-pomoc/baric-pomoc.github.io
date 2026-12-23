"""Mix voices + synthesised music, forest ambience and sound effects -> exactly 240 s; also writes lip-sync data.
usage: audio.py <voice dir> <out dir>"""
import sys, json, glob, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from script import L
vd, out = sys.argv[1], sys.argv[2]; SR = 48000; N = 240*SR; FPS = 24
R = np.random.default_rng(7)
bus = {k: np.zeros((N+SR*4, 2)) for k in ('vo', 'mus', 'sfx', 'amb')}
def put(b, x, t, g=1, pan=0):
    i = int(t*SR); x = x[:max(0, len(bus[b])-i)]
    bus[b][i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.41; bus[b][i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.41
def T(d): return np.arange(int(d*SR))/SR
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
# ---- voices + lip sync
env = {}; lines = []; PAN = dict(theo=-.18, mira=0, pogo=.22, nib=.12, mallow=-.1, narrator=0, box=0)
for f in sorted(glob.glob(vd+'/*.wav')):
    i, who = os.path.basename(f)[:-4].split('_'); t, w, txt = L[int(i)]
    x, sr = sf.read(f); x = resample_poly(x, SR, sr); many = w == 'all'
    if who == 'box':
        y = x.copy()
        for k, g in ((.09, .4), (.19, .28), (.31, .18)): y = np.concatenate([y, np.zeros(SR//3)])[:len(x)+SR//3]; d = int(k*SR); y[d:d+len(x)] += (x*g)[:len(y)-d]
        put('vo', y, t, .95)
    else: put('vo', x, t, .5 if many else 1.0, PAN[who]*(2.2 if many else 1))
    h = SR//FPS; n = len(x)//h+1; e = np.array([np.sqrt(np.mean(x[j*h:(j+1)*h]**2)+1e-9) for j in range(n)]); e = np.clip((e/(np.percentile(e, 92)+1e-6)-.12)/.8, 0, 1)**.8
    a = env.setdefault(who, [0]*(240*FPS)); s = round(t*FPS)
    for j, v in enumerate(e):
        if s+j < len(a): a[s+j] = max(a[s+j], round(float(v), 3))
    lines.append(dict(who=who, all=many, t=t, d=len(x)/SR, txt=txt))
json.dump(dict(env=env, lines=lines), open(out+'/voice.json', 'w'))
# ---- instruments
mf = lambda m: 440*2**((m-69)/12)
def bell(m, d=1.6, b=1):
    t = T(d); f = mf(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.35*b*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8)+.15*b*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*15))*np.minimum(1, t*400)
_p = {}
def pluck(m, d=1.3):
    if m in _p: return _p[m]
    p = int(SR/mf(m)); b = filt(R.uniform(-1, 1, p*3), 3800)[p*2:]; n = int(d*SR); y = np.zeros(n); y[:p] = b
    for s in range(p, n, p):  # block Karplus-Strong
        q = y[s-p:s]; r = .994*(.5*q+.5*np.roll(q, 1)); y[s:s+p] = r[:min(p, n-s)]
    _p[m] = y*np.linspace(1, 0, n)**.7/np.max(np.abs(y)); return _p[m]
def pad(ms, d):
    t = T(d+.8); y = sum(np.sin(2*np.pi*mf(m)*t+.8*np.sin(2*np.pi*4.5*t+m)*.05)+.25*np.sin(4*np.pi*mf(m)*t*1.002) for m in ms); return y*np.minimum(1, t/.7)*np.minimum(1, (d+.8-t)/.8)
B = .75; CH = dict(C=[60, 64, 67], F=[60, 65, 69], G=[59, 62, 67], Am=[60, 64, 69], Dm=[62, 65, 69], Em=[59, 64, 67]); BASS = dict(C=48, F=41, G=43, Am=45, Dm=50, Em=52)
PR = [['C', 'Am', 'F', 'G'], ['C', 'Em', 'F', 'G'], ['F', 'G', 'C', 'Am'], ['Dm', 'G', 'C', 'C']]
MEL = [[(0, 76), (1, 79), (2, 84), (3, 79)], [(0, 81), (1.5, 79), (2, 76)], [(0, 77), (.5, 79), (1, 81), (2, 84), (3, 81)], [(0, 79), (2, 74), (3, 76)],
       [(0, 72), (1, 76), (2, 79), (2.5, 81), (3, 79)], [(0, 83), (1, 79), (2, 76)], [(0, 81), (1, 77), (2, 72), (3, 77)], [(0, 74), (.5, 76), (1, 74), (2, 79)]]
for bar in range(80):
    t0 = bar*4*B; c = PR[(bar//4) % 4][bar % 4]
    if bar == 79: c = 'C'
    full = 5 <= bar; put('mus', pad([m-12 for m in CH[c]]+[CH[c][0]], 4*B), t0, .035)
    S = next((s for s in (55, 87, 119, 151, 183) if s <= t0 < s+32), None); quiet = S is not None and 9 <= t0-S < 19.5
    if full and bar < 78:
        b = T(.9); put('mus', np.sin(2*np.pi*mf(BASS[c])*b)*np.exp(-b*3)*np.minimum(1, b*200), t0, .2); put('mus', np.sin(2*np.pi*mf(BASS[c]+7)*b)*np.exp(-b*4)*np.minimum(1, b*200), t0+2*B, .13)
        for k in range(8):
            if quiet and k % 2: continue
            for q, m in enumerate(CH[c] if k % 2 else CH[c][::2]): put('mus', pluck(m), t0+k*B/2+q*.012, .1 if k % 2 else .075, .25)
        if not quiet:
            for k in range(8): n = filt(R.normal(0, 1, int(.06*SR)), 6500, 'high')*np.exp(-T(.06)*70); put('mus', n, t0+k*B/2, .035 if k % 2 else .016, -.35)
    if not quiet:
        for b, m in MEL[(bar*3+bar//8) % 8 if bar < 74 else bar % 4]:
            near = min((abs(m-(x+12*o)), x+12*o) for x in CH[c] for o in range(0, 3))[1] if b in (0, 2) else m
            put('mus', bell(near), t0+b*B, .075, -.15)
# ---- ambience: breeze + birds
n = R.normal(0, 1, (N, 2)); w = np.stack([filt(n[:, i], [180, 900], 'band') for i in (0, 1)], 1); lfo = .55+.3*np.sin(2*np.pi*np.arange(N)/SR/11)+.15*np.sin(2*np.pi*np.arange(N)/SR/4.3); bus['amb'][:N] += w*lfo[:, None]*.022
t = 1.0
while t < 236:
    f = R.uniform(2600, 4300); p = R.uniform(-.8, .8); g = R.uniform(.012, .035)
    for k in range(R.integers(2, 6)):
        d = R.uniform(.05, .12); x = T(d); fr = f*(1+R.uniform(-.2, .25)*x/d); put('amb', np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*x/d)**2, t+k*R.uniform(.11, .16), g, p)
    t += R.uniform(1.2, 4)
# ---- effects
def sweep(f0, f1, d, c=1): x = T(d); return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**((x/d)**c))/SR)*np.sin(np.pi*np.minimum(1, x/d))**.6
def boing(t, g=.2): x = T(.42); f = 210*(1+.9*x/.42)*(1+.12*np.sin(2*np.pi*17*x)*np.exp(-x*4)); put('sfx', np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*6.5), t, g, .15)
def popp(t, g=.3): x = T(.12); put('sfx', np.sin(2*np.pi*np.cumsum(420+1500*x/.12)/SR)*np.exp(-x*28), t, g)
def twinkle(t, up=True, g=.07, n=9):
    P = [84, 86, 88, 91, 93, 96, 98, 100, 103, 105, 108]; P = P[:n] if up else P[:n][::-1]
    for i, m in enumerate(P): put('sfx', bell(m, .9), t+i*.055, g, np.sin(i*2)*.6)
def whoosh(t, g=.16):
    x = T(.95); n = R.normal(0, 1, len(x)); a, b = filt(n, [300, 1200], 'band'), filt(n, [1200, 5000], 'band'); k = np.sin(np.pi*x/.95); put('sfx', (a*(1-k)+b*k)*k**2, t-.48, g)
def fanfare(t, g=.15):
    for i, m in enumerate((72, 76, 79, 84)): put('sfx', bell(m, 1.4), t+i*.07, g)
def flut(t, d, g=.05):
    x = T(d); n = filt(R.normal(0, 1, len(x)), [500, 2500], 'band'); put('sfx', n*np.maximum(0, np.sin(2*np.pi*9*x))**2*np.sin(np.pi*x/d), t, g)
twinkle(1.0, g=.05, n=11); twinkle(9.0, n=11); fanfare(9.8)
for t in (22.6, 23.35, 24.1, 24.85, 25.6): boing(t, .15)
for t in (15.4, 19.3, 27.0, 30.1): popp(t, .12)
twinkle(36.8, g=.05); twinkle(43.4, n=11); twinkle(46.6, False, .05)
for b in (35, 55, 87, 119, 151, 183, 215): whoosh(b)
for S in (55, 87, 119, 151, 183):
    for i in range(4): put('sfx', bell(79 if i < 3 else 84, .5, .4), S+16+i, .1)
    fanfare(S+20); twinkle(S+20.3, g=.05)
    for i in range(3): boing(S+21.9+i*.6, .09)
    popp(S+25.9); popp(S+28.5); twinkle(S+30.0, g=.06)
twinkle(61.4, g=.07)
for t in (90.6, 91.93, 93.27, 94.6): boing(t, .18)
put('sfx', sweep(300, 900, 1.2), 125.6+1.2, .05); twinkle(126.6, g=.06, n=11); twinkle(157.4)
flut(183.5, 3.2); flut(187, 2.5); twinkle(189.3, g=.05)
twinkle(215.4, n=11)
for i in range(5): put('sfx', bell([72, 74, 76, 79, 84][i], 1.4), 220.4+i*1.5, .15); popp(220.4+i*1.5, .15)
fanfare(228); twinkle(228.2, n=11, g=.08); twinkle(236.1, n=11); fanfare(236.3, .1)
# ---- mix
ir = R.normal(0, 1, (int(1.3*SR), 2))*np.exp(-np.arange(int(1.3*SR))/SR*5)[:, None]; ir = np.stack([filt(ir[:, i], 4200) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0))
def rev(x, g): return x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
v = np.abs(bus['vo']).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, len(v), h)]); e = np.convolve((e > .02)*1., np.ones(18)/18, 'same'); duck = 1-.5*np.interp(np.arange(len(v)), np.arange(len(e))*h, np.clip(e*1.6, 0, 1))
m = rev(bus['vo'], .07)*1.15+(rev(bus['mus'], .22)*.62+rev(bus['sfx'], .25)*.9)*duck[:, None]+bus['amb']*.9
m = m[:N]; k = np.ones(N); k[:SR//2] = np.linspace(0, 1, SR//2); k[-int(1.2*SR):] = np.linspace(1, 0, int(1.2*SR)); m *= k[:, None]
m = np.tanh(m*1.5)/1.05; m *= .89/np.abs(m).max(); sf.write(out+'/mix.wav', m, SR, subtype='PCM_16')
print('samples', len(m), 'sec', len(m)/SR, 'peak', np.abs(m).max(), 'rms vo', np.sqrt(np.mean(bus['vo']**2)), 'rms mus', np.sqrt(np.mean(bus['mus']**2)))
