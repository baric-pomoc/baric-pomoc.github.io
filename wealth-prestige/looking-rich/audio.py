"""Narration (exact script), subtitles, score and sound design for the 15 s Short. usage: audio.py <work dir> <out dir>
Music runs at 80 bpm, so its five 3-second bars land on the picture cuts and the last bar resolves into the first (loop)."""
import sys, os, json, numpy as np, soundfile as sf, onnxruntime as ort
from scipy.signal import resample, resample_poly, fftconvolve, butter, sosfilt
W, O = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__)); D = 15; SR = 48000; N = D*SR; R = np.random.default_rng(5); os.makedirs(O, exist_ok=True)
src = open(HERE+'/../audio.py').read(); G = dict(np=np, butter=butter, sosfilt=sosfilt, SR=SR, R=R); a = src.index('tt = lambda'); b = src.index("for l in TL['lines']:"); c = src.index('def piano'); d = src.index('# A minor'); exec(src[a:b]+src[c:d], G); tt, mf, filt, piano, strings, sub, tick, whoosh, riser, chime = (G[k] for k in 'tt mf filt piano strings sub tick whoosh riser chime'.split())
B = {k: np.zeros((N+SR*6, 2)) for k in ('vo', 'mus', 'fx')}
def put(k, x, t, g=1, pan=0): i = max(0, int(t*SR)); x = x[:len(B[k])-i]; B[k][i:i+len(x), 0] += x*g*np.sqrt(1-pan); B[k][i:i+len(x), 1] += x*g*np.sqrt(1+pan)
from kokoro_onnx import Kokoro
o = ort.SessionOptions(); o.intra_op_num_threads = 2; K = Kokoro.from_session(ort.InferenceSession(W+'/tts/kokoro-v1.0.onnx', o), W+'/tts/voices-v1.0.bin'); P = .91; voice = .65*K.get_voice_style('am_michael')+.35*K.get_voice_style('am_onyx')
def say(t, sp):
    a, sr = K.create(t, voice=voice, speed=sp/P, lang='en-us'); a = resample(a, int(len(a)/P)); i = np.where(np.abs(a) > .012)[0]; a = a[max(0, i[0]-400):i[-1]+2200]; n = len(a); a = a*np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1])/400); return resample_poly(a*.12/np.sqrt(np.mean(a[np.abs(a) > .01]**2)), SR, sr)
def pauses(x, k=2):
    """The k longest quiet spots inside a line (its commas), as (start, end) seconds."""
    h = SR//100; e = np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0, len(x)-h, h)]); q = e < .012; r = []; s = None
    for i, v in enumerate(q):
        if v and s is None: s = i
        if not v and s is not None: r.append((s, i)); s = None
    r = [p for p in r if p[0] > 15 and p[1] < len(q)-15]; return sorted(sorted(r, key=lambda p: p[0]-p[1])[:k])
subs, srt, marks = [], [], {}
def place(x, t, chunks):
    x = filt(x, 60, 'high'); put('vo', x+.32*filt(x, 180), t); d = len(x)/SR; tot = sum(len(' '.join(c))+3 for c in chunks); u = t
    for i, c in enumerate(chunks): v = u+d*(len(' '.join(c))+3)/tot; subs.append(dict(a=round(u-.04, 3), b=round(v+(.28 if i == len(chunks)-1 else -.04), 3), s=c)); srt.append((u, v, ' '.join(c))); u = v
    print(f'{t:.2f}-{t+d:.2f}', chunks); return t+d
place(say('Looking wealthy, and becoming wealthy, are two different games.', .84), .2, [['Looking wealthy'], ['and becoming wealthy'], ['are two different games.']])
place(say('One spends to impress.', .98), 4.46, [['One spends to impress.']])
x = say('The other saves, learns, and invests with a plan.', .92); p = pauses(x, 9); print('quiet spots', p, 'length', len(x)/SR); p = [q for q in p if q[1]-q[0] >= 5][:2]; c1, c2 = [int((a+b)/2*SR/100) for a, b in p]
for seg, t, ch in ((x[:c1], 6.12, [['The other saves,']]), (x[c1:c2], 7.28, [['learns,']]), (x[c2:], 8.12, [['and invests'], ['with a plan.']])): i = np.where(np.abs(seg) > .012)[0]; seg = seg[max(0, i[0]-300):i[-1]+1500]; place(seg, t, ch)
place(say('Build freedom first.', .86), 11.2, [['Build freedom first.']]); place(say('Let the lifestyle come later.', .92), 12.95, [['Let the lifestyle', 'come later.']])
for a, b in zip(subs, subs[1:]): a['b'] = min(a['b'], b['a'])
json.dump(dict(subs=subs), open(O+'/subs.json', 'w')); f = lambda x: '%02d:%02d:%02d,%03d' % (x//3600, x//60 % 60, x % 60, round(x*1000) % 1000); open(HERE+'/looking-rich.srt', 'w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{t}\n' for i, (a, b, t) in enumerate(srt)))
# ---- score
CH = [(33, [57, 60, 64]), (29, [53, 57, 60]), (36, [55, 60, 64]), (31, [55, 59, 62]), (29, [53, 57, 60])]; EN = [.55, .7, .82, .95, 1.0]; mel = [[(0, 2), (1.5, 1), (2.5, 0)], [(0, 2), (1.5, 0), (3, 1)], [(0, 2), (1, 1), (2, 2), (3, 0)], [(0, 2), (1, 0), (2, 1), (3, 2)], [(0, 1), (1.5, 2), (2.5, 1)]]
for b, ((bs, c), e) in enumerate(zip(CH, EN)):
    t0 = b*3; put('mus', strings([x-12 for x in c]+c[:2], 3, 600+650*e), max(0, t0-.2), .062*e); t = tt(3.2); put('mus', (np.sin(2*np.pi*mf(bs+12)*t)+.35*np.sin(4*np.pi*mf(bs+12)*t))*np.minimum(1, t*8)*np.exp(-t*.45)*np.minimum(1, (3.2-t)*5), t0, .11*e)
    for q, i in mel[b]: put('mus', piano(c[i]+12, 3.6, e), t0+q*.75, .10*e, .15)
    if b >= 2:
        for q in range(8): put('mus', piano(c[[0, 1, 2, 1][q % 4]], .5, .4), t0+q*.375, .038*e, -.3 if q % 2 else .3)
    if b >= 1:
        for q in (0, 2): put('mus', sub(.7, 50), t0+q*.75, .15*e)
# ---- sound design, on picture
for i in range(9): put('fx', tick(), .06+i*.2, .12, .15); put('fx', filt(tick(), 7000, 'high'), .11+i*.2, .07, .1)       # mechanical watch
put('fx', sub(3, 44), .02, .5); put('fx', sub(2.6, 48), 3.12, .5); put('fx', sub(2.6, 46), 6.05, .3); put('fx', sub(3.2, 42), 11.05, .5); put('fx', sub(2.4, 38), 14.35, .38)
for i, c in enumerate((1.5, 3, 4, 5, 6, 7, 8, 9, 11)): put('fx', whoosh(.8), c-.42, .12 if c in (3, 6, 11) else .07, .3*(-1)**i)
n = tt(3.3); put('fx', filt(R.normal(0, 1, len(n)), [220, 900], 'band')*(1+.5*np.sin(2*np.pi*3.1*n)*np.sin(2*np.pi*.9*n))*np.minimum(1, n*4)*np.minimum(1, (3.3-n)*3), 2.95, .022)    # boutique room
for i, t in enumerate((3.08, 3.6)): x = tt(.09); put('fx', filt(R.normal(0, 1, len(x)), 1400)*np.exp(-x*60), t, .22, .1*(-1)**i)                                                   # footsteps
put('fx', chime(88)[:SR], 3.28, .022, .3)
for k, f in enumerate((1480, 1976)): x = tt(.11); put('fx', np.sin(2*np.pi*f*x)*np.minimum(1, x*200)*np.minimum(1, (.11-x)*60), 4.57+k*.12, .045)                                   # card approved
x = tt(.3); put('fx', filt(R.normal(0, 1, len(x)), 2500, 'high')*np.exp(-x*14)*(1+np.sin(2*np.pi*34*x)), 5.08, .035)                                                             # paper bag
for i in range(6): x = tt(.12); put('fx', filt(R.normal(0, 1, len(x)), [2500, 7000], 'band')*np.sin(np.pi*x/.12), 6.1+i*.15, .035, .2)                                                # pen
x = tt(.45); put('fx', filt(R.normal(0, 1, len(x)), [1500, 6000], 'band')*np.sin(np.pi*x/.45)**2, 7.02, .05, -.2)                                                                  # page
for t in (8.12, 8.3, 8.41, 8.66, 8.8): x = tt(.03); put('fx', filt(R.normal(0, 1, len(x)), [900, 5000], 'band')*np.exp(-x*180), t, .10, .1)                                          # keys
n = tt(6); put('fx', filt(R.normal(0, 1, len(n)), 420)*np.minimum(1, n/1.5)*np.minimum(1, (6-n)/1.5), 9, .05); put('fx', riser(1.9), 9.15, .05); put('fx', chime(96), 13.05, .05); put('fx', chime(91), 13.2, .03)
ir = R.normal(0, 1, (int(2.4*SR), 2))*np.exp(-np.arange(int(2.4*SR))/SR*2.8)[:, None]; ir = np.stack([filt(ir[:, i], 3800) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0)); rev = lambda x, g: x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
def wrap(x): y = x[:N].copy(); y[:SR*2] += x[N:N+SR*2]*np.linspace(1, 0, SR*2)[:, None]; return y      # tails ring on into the replay
v = np.abs(B['vo'][:N]).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, N, h)]); e = np.convolve((e > .02)*1., np.ones(18)/18, 'same'); duck = (1-.64*np.interp(np.arange(N), np.arange(len(e))*h, np.clip(e*1.5, 0, 1)))[:, None]
vo = rev(B['vo'], .03)[:N]*1.2; mus = wrap(rev(B['mus'], .35))*duck*.8; fx = wrap(rev(B['fx'], .22))*(.45+.55*duck)*.8; m = np.tanh((vo+mus+fx)*1.3); m[:240] *= np.linspace(0, 1, 240)[:, None]; m[-240:] *= np.linspace(1, 0, 240)[:, None]; m *= .89/np.abs(m).max(); sf.write(O+'/mix.wav', m, SR, subtype='PCM_24')
s = v > .02; r = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); print('seconds', len(m)/SR, 'voice dB', round(r(vo[s]), 1), 'music+fx under voice dB', round(r((mus+fx)[s]), 1))
