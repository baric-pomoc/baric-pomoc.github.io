"""Cinematic score, sound design and narration mix, exactly 225 s. usage: audio.py <work dir>"""
import sys, re, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
W = sys.argv[1]; SR = 48000; D = 225; N = D*SR; R = np.random.default_rng(4)
TL = json.load(open(W+'/wp/timeline.json')); T = {l['id']: l['t'] for l in TL['lines']}
B = {k: np.zeros((N+SR*8, 2)) for k in ('vo', 'mus', 'fx')}
def put(b, x, t, g=1, pan=0):
    i = max(0, int(t*SR)); x = x[:len(B[b])-i]; B[b][i:i+len(x), 0] += x*g*np.sqrt(1-pan); B[b][i:i+len(x), 1] += x*g*np.sqrt(1+pan)
tt = lambda d: np.arange(int(d*SR))/SR; mf = lambda m: 440*2**((m-69)/12)
filt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
for l in TL['lines']:
    x, sr = sf.read(f"{W}/wp/vo/{l['id']}.wav"); x = resample_poly(x, SR, sr); x = filt(x, 65, 'high'); put('vo', x+.28*filt(x, 190), l['t'])
def piano(m, d=4, v=1):
    t = tt(d); f = mf(m); y = sum(a*np.sin(2*np.pi*f*n*np.sqrt(1+.0004*n*n)*t)*np.exp(-t*(.9+.55*n)) for n, a in ((1, 1), (2, .45*v), (3, .22*v), (4, .1*v), (5, .05*v))); return y*np.minimum(1, t*250)*np.minimum(1, (d-t)*4)
def strings(ms, d, c=900):
    t = tt(d+1.6); y = 0
    for m in ms:
        for det in (-.07, .0, .08): y = y+np.mod(mf(m+det)*t+R.random(), 1)*2-1
    return filt(y, c, o=3)/len(ms)*np.minimum(1, t/1.4)*np.minimum(1, (d+1.6-t)/1.6)
def sub(d=2.6, f=48): t = tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-t*22)))/SR)*np.exp(-t*1.9)*np.minimum(1, t*300)
def tick(): t = tt(.05); return filt(R.normal(0, 1, len(t)), 4500, 'high')*np.exp(-t*120)
def whoosh(d=1.1): t = tt(d); n = R.normal(0, 1, len(t)); k = np.sin(np.pi*(t/d))**2; return (filt(n, [150, 700], 'band')*(1-t/d)+filt(n, [600, 3000], 'band')*(t/d)*.6)*k
def riser(d): t = tt(d); return filt(R.normal(0, 1, len(t)), [400, 2600], 'band')*(t/d)**3+.25*np.sin(2*np.pi*np.cumsum(110*2**(t/d))/SR)*(t/d)**3
def chime(m): t = tt(2.6); return (np.sin(2*np.pi*mf(m)*t)+.4*np.sin(2*np.pi*mf(m)*2.76*t)*np.exp(-t*4))*np.exp(-t*2.4)*np.minimum(1, t*400)
# A minor / C major, 80 bpm: beat .75 s, bar 3 s, 75 bars
CH = dict(Am=[57, 60, 64], F=[53, 57, 60], C=[55, 60, 64], G=[55, 59, 62], Dm=[57, 62, 65], Em=[55, 59, 64], E=[56, 59, 64]); BS = dict(Am=33, F=29, C=36, G=31, Dm=38, Em=28, E=28)
PR = {0: 'Am F C G'.split(), 25: 'F C G Am'.split(), 60: 'Am Em F G'.split(), 92: 'C G Am F'.split(), 123.5: 'F G Em Am'.split(), 155: 'C G F Am'.split(), 182: 'Am Dm E Am'.split(), 195: 'F G Am C'.split()}
en = lambda t: .55 if t < 6 else .8 if t < 25 else 1.0 if t < 123 else .8 if t < 155 else 1.05 if t < 180 else .7 if t < 195 else .95
mel = [(0, 0), (1, 2), (1.5, 1), (2.5, 2)]
for b in range(75):
    t0 = b*3; k = max(x for x in PR if x <= t0+.1); c = PR[k][int((t0-k)//3) % 4]; e = en(t0)
    if b >= 73: c = 'C'
    put('mus', strings([x-12 for x in CH[c]]+CH[c][:2], 3, 700+500*e), t0-.2 if b else 0, .06*e)
    t = tt(3); put('mus', (np.sin(2*np.pi*mf(BS[c]+12)*t)+.3*np.sin(4*np.pi*mf(BS[c]+12)*t))*np.minimum(1, t*8)*np.exp(-t*.5), t0, .1*e)
    if b < 73:
        for q, i in mel if b % 2 == 0 else [(0, 2), (2, 0)]: put('mus', piano(CH[c][i]+12, 3.5, e), t0+q*.75, .085*e, .15)
    if 25 <= t0 < 122 or 155 <= t0 < 182 or 201 <= t0 < 216:
        for q in range(8): put('mus', piano(CH[c][[0, 1, 2, 1][q % 4]], .5, .4)*.8, t0+q*.375, .045*e, -.3 if q % 2 else .3); put('fx', tick(), t0+q*.375, .018 if q % 2 else .034, .2)
        for q in (0, 2): put('mus', sub(.7, 52), t0+q*.75, .16*e)
for b in (0, 25, 60, 92, 123.5, 155, 195): put('fx', sub(3), b+.15, .5); b and put('fx', riser(2.2), b-2.1, .05)
src = open('shots.js').read(); 
for m in re.finditer(r"^\['([a-z]\d)([+-][\d.]+)?', \(\)", src, re.M): put('fx', whoosh(), T[m[1]]+float(m[2] or -.22)-.35, .11, .3*(-1)**m.start())
for i, m in (('s5', 88), ('s7', 91), ('b3', 86), ('w4', 93), ('g5', 88), ('c4', 84), ('c5', 91), ('c6', 96)): put('fx', chime(m), T[i], .05)
for i in range(9): put('fx', chime(98+i % 3)[:SR//3]*np.linspace(1, 0, SR//3), T['s2']-.2+i*.3+.35, .02, .4)
put('fx', filt(R.normal(0, 1, 6*SR), 260)*np.minimum(1, tt(6)/.8)*np.exp(-tt(6)*.35), T['m1']+1.5, .5)     # rocket rumble
for k in range(7): x = tt(2.4); put('fx', sum(a*np.sin(2*np.pi*f*x) for f, a in ((880, 1), (1320, .5), (2090, .35), (2950, .2)))*np.exp(-x*2.6), T['b3']+k*.68, .028*np.exp(-k*.22), .2)  # opening bell
for i in range(15): put('fx', sub(.35, 90), T['g6']+1.6+i*.17, .11, -.5+i/15)
put('fx', sub(4, 40), T['c4']-.05, .6); put('fx', sub(4, 44), T['c5']-.1, .5)
ir = R.normal(0, 1, (int(2.6*SR), 2))*np.exp(-np.arange(int(2.6*SR))/SR*2.6)[:, None]; ir = np.stack([filt(ir[:, i], 3800) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0))
rev = lambda x, g: x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
v = np.abs(B['vo']).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, len(v), h)]); e = np.convolve((e > .02)*1., np.ones(26)/26, 'same'); duck = 1-.5*np.interp(np.arange(len(v)), np.arange(len(e))*h, np.clip(e*1.5, 0, 1))
m = (rev(B['vo'], .035)*1.15+rev(B['mus'], .35)*duck[:, None]*.8+rev(B['fx'], .3)*(.4+.6*duck[:, None])*.8)[:N]
k = np.ones(N); k[-int(1.6*SR):] = np.linspace(1, 0, int(1.6*SR)); m *= k[:, None]; m = np.tanh(m*1.3); m *= .89/np.abs(m).max(); sf.write(W+'/wp/mix.wav', m, SR, subtype='PCM_16')
r = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); s = v[:N] > .02
print('seconds', len(m)/SR, '| voice dB', round(r(B['vo'][:N][s]*1.15), 1), '| bed under voice dB', round(r((B['mus']*duck[:, None]*.8+B['fx']*.6)[:N][s]), 1))
