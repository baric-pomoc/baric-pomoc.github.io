"""Dialogue, subtitles, marimba score, underwater ambience and effects for the octopus Short. usage: octopus_audio.py <work dir>
Writes octo/voice.json (lip sync + subtitles), octo/mix.wav and octo/voiceover.wav, all exactly 15 s."""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import resample, resample_poly, butter, sosfilt, fftconvolve
from script import VOICES
W = sys.argv[1]; O = W+'/octo'; os.makedirs(O, exist_ok=True); SR = 48000; D = 15; N = D*SR; FPS = 24; R = np.random.default_rng(3)
# (start, room, speaker, spoken text, on-screen chunks: lines of words, * = highlighted)
L = [(.42, 1.5, 'theo', 'Wait! Three hearts?!', [[['Wait!']], [['Three', '*hearts?!']]]),
     (2.2, 2.7, 'narrator', 'An octopus has three hearts!', [[['An', '*octopus', 'has']], [['*three', '*hearts!']]]),
     (5.1, 1.95, 'narrator', 'Two pump blood to the gills...', [[['*Two', 'pump', 'blood']], [['to', 'the', '*gills...']]]),
     (7.1, 1.9, 'narrator', '...and one pumps it to the body!', [[['...and', '*one', 'pumps', 'it']], [['to', 'the', '*body!']]]),
     (9.2, 1.35, 'theo', "That's amazing!", [[["That's", '*amazing!']]]),
     (10.6, 1.3, 'mira', 'Three hearts!', [[['*Three', '*hearts!']]]),
     (12.2, 2.0, 'narrator', 'Nature is AMAZING!', [[['Nature', 'is', '*AMAZING!']]])]
B = {k: np.zeros((N+SR*4, 2)) for k in ('vo', 'mus', 'fx', 'amb')}
def put(b, x, t, g=1, pan=0): i = int(t*SR); x = x[:max(0, len(B[b])-i)]; B[b][i:i+len(x), 0] += x*g*np.sqrt(1-pan); B[b][i:i+len(x), 1] += x*g*np.sqrt(1+pan)
T = lambda d: np.arange(int(d*SR))/SR; mf = lambda m: 440*2**((m-69)/12); filt = lambda x, f, k='low', o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
from kokoro_onnx import Kokoro
K = Kokoro(W+'/tts/kokoro-v1.0.onnx', W+'/tts/voices-v1.0.bin'); env = {}; subs = []
for t, room, who, txt, ch in L:
    v, p, sp = VOICES[who]; sp = max(sp, .84) if who == 'narrator' else sp
    for _ in range(6):
        a, sr = K.create(txt.replace('AMAZING', 'amazing').strip('.'), voice=v, speed=max(.45, sp/p), lang='en-us'); a = resample(a, int(len(a)/p)); i = np.where(np.abs(a) > .015)[0]; a = a[max(0, i[0]-400):i[-1]+1500]
        if len(a)/sr <= room: break
        sp *= len(a)/sr/room*1.01
    a = a*np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1])/300); a *= .13/np.sqrt(np.mean(a[np.abs(a) > .01]**2)); x = resample_poly(np.tanh(a), SR, sr); d = len(x)/SR; put('vo', x, t); print(f'{t:.2f}-{t+d:.2f} {who} speed {sp:.2f} {txt}')
    h = SR//FPS; e = np.array([np.sqrt(np.mean(x[j*h:(j+1)*h]**2)+1e-9) for j in range(len(x)//h+1)]); e = np.clip((e/(np.percentile(e, 92)+1e-6)-.12)/.8, 0, 1)**.8; V = env.setdefault(who, [0]*(D*FPS))
    for j, y in enumerate(e): V[min(D*FPS-1, round(t*FPS)+j)] = round(float(y), 3)
    ln = [sum(len(w.strip('*')) for l in c for w in l)+2 for c in ch]; u = t
    if who == 'theo' and len(ch) == 2: ln = [1, 1.6]
    for i, c in enumerate(ch): z = u+d*ln[i]/sum(ln); subs.append(dict(a=round(u-.04, 3), b=round(z+(.3 if i == len(ch)-1 else -.04), 3), l=c)); u = z
for a, b in zip(subs, subs[1:]): a['b'] = min(a['b'], b['a'])
json.dump(dict(env=env, subs=subs), open(O+'/voice.json', 'w'))
# ---- score: 128 bpm = exactly 8 bars in 15 s, so it loops
b = 60/128
def mar(m, d=.9): t = T(d); f = mf(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*16)+.1*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))*np.minimum(1, t*700)
def bell(m, d=1.6): t = T(d); f = mf(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.minimum(1, t*500)
CH = [('C', 48, (60, 64, 67)), ('Am', 45, (60, 64, 69)), ('F', 41, (60, 65, 69)), ('G', 43, (59, 62, 67))]*2
MEL = [[(0, 76), (.75, 79), (1.5, 84), (2.5, 79), (3, 81)], [(0, 81), (.75, 79), (1.5, 76), (3, 72), (3.5, 74)], [(0, 77), (.5, 81), (1, 84), (2, 81), (2.75, 77)], [(0, 79), (.75, 83), (1.5, 86), (2.5, 83), (3, 79)]]
for bar in range(8):
    n, bs, c = CH[bar]; t0 = bar*4*b
    for q in range(8): put('mus', mar(c[(0, 1, 2, 1, 0, 2, 1, 2)[q]]+(12 if q in (3, 6) else 0)), t0+q*b/2, .1 if q % 2 else .13, .35 if q % 2 else -.35)
    for q, m in MEL[bar % 4]: put('mus', mar(m), t0+q*b, .15, .1); (bar % 2 == 0) and put('mus', bell(m+12, 1.1), t0+q*b, .025, .3)
    for q, m in ((0, bs), (1.5, bs), (2, bs+7), (3.5, bs+7)): t = T(.5); put('mus', np.sin(2*np.pi*mf(m)*t+.6*np.sin(2*np.pi*mf(m)*2*t)*np.exp(-t*14))*np.exp(-t*7)*np.minimum(1, t*300), t0+q*b, .24)
    for q in range(16): x = filt(R.normal(0, 1, int(.05*SR)), 6000, 'high')*np.exp(-T(.05)*80); put('mus', x, t0+q*b/4, .045 if q % 4 == 2 else .016, -.3)
    for q in (1, 3): t = T(.12); put('mus', np.sin(2*np.pi*(900+500*np.exp(-t*60))*t)*np.exp(-t*45), t0+q*b, .07, .25)
    t = T(4*b+.6); put('mus', sum(np.sin(2*np.pi*mf(m)*t+np.sin(2*np.pi*4*t)*.05) for m in c)*np.minimum(1, t/.4)*np.minimum(1, (t[-1]-t)/.6), t0, .02)
# ---- underwater ambience
x = filt(R.normal(0, 1, N+SR*4), 380); put('amb', x*(1+.4*np.sin(2*np.pi*np.arange(len(x))/SR/5)), 0, .05)
def blub(t, f=500, g=.08, pan=0): u = T(.09); put('fx', np.sin(2*np.pi*np.cumsum(f*(1+1.1*u/.09))/SR)*np.sin(np.pi*u/.09)**.7, t, g, pan)
for t in np.sort(R.uniform(.1, 14.8, 26)): [blub(t+j*.07, R.uniform(350, 900), .025, R.uniform(-.7, .7)) for j in range(R.integers(1, 4))]
# ---- effects, each placed on its animation
def whoosh(t, g=.16, d=.6): u = T(d); n = R.normal(0, 1, len(u)); k = np.sin(np.pi*u/d); put('fx', (filt(n, [300, 1200], 'band')*(1-u/d)+filt(n, [1200, 5000], 'band')*u/d)*k**2, t-d/2, g)
def popp(t, g=.3): u = T(.13); put('fx', np.sin(2*np.pi*np.cumsum(380+1700*u/.13)/SR)*np.exp(-u*26), t, g)
def tw(t, g=.05, n=9): [put('fx', bell(m, .8), t+i*.045, g, np.sin(i*2)*.6) for i, m in enumerate((84, 88, 91, 93, 96, 100, 103, 105, 108)[:n])]
def heart(t, g=.5):
    for dt, k, f in ((0, 1, 95), (.17, .7, 78)): u = T(.22); s = 2*np.pi*np.cumsum(f*(1+.9*np.exp(-u*45)))/SR; put('fx', (np.sin(s)+.35*np.sin(2*s)+.12*np.sin(3*s))*np.exp(-u*17)*np.minimum(1, u*250), t+dt, g*k)
def boing(t, g=.14, f0=230): u = T(.36); f = f0*(1+.9*u/.36)*(1+.14*np.sin(2*np.pi*18*u)*np.exp(-u*4)); put('fx', np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*7), t, g)
def fan(t, g=.12): [put('fx', bell(m, 1.3), t+i*.06, g) for i, m in enumerate((72, 76, 79, 84))]
u = T(.28); put('fx', filt(R.normal(0, 1, len(u)), [600, 4000], 'band')*(u/.28)**2, .02, .12); popp(.29, .42); boing(.31, .16); tw(.34); whoosh(.65, .13); popp(.5, .16)
whoosh(2.05, .14); [popp(2.37+i*.12, .15) for i in range(3)]; [(heart(t), put('fx', bell(m, .9), t, .045)) for t, m in ((2.75, 84), (3.3, 88), (3.85, 91))]
whoosh(5.12); tw(5.15, .045); [heart(t, .28) for t in (5.7, 6.35, 7.45, 8.15)]; [blub(5.5+i*.22, 600+i*60, .05, .4*(-1)**i) for i in range(6)]; whoosh(7.1, .09); tw(7.3, .05, 9); [put('fx', bell(79+i*2, .5), 7.6+i*.15, .03) for i in range(8)]
whoosh(9.12); fan(9.15); [(put('fx', mar(76+3*i, .4), 9.7+i*.42, .3, -.1), popp(9.7+i*.42, .1)) for i in range(3)]; [boing(t, .07, f) for t, f in ((10.0, 330), (10.45, 260), (11.3, 380), (11.6, 240))]
whoosh(12.12); fan(12.3, .1); tw(12.4, .04); [blub(13.4+i*.09, 420+70*i, .11, .3*(-1)**i) for i in range(9)]
u = T(.72); put('fx', filt(R.normal(0, 1, len(u)), [300, 2200], 'band')*(u/.72)**3, 14.26, .11); put('fx', np.sin(2*np.pi*np.cumsum(180*2**(u/.72*1.6))/SR)*(u/.72)**2*np.minimum(1, (.72-u)*30), 14.26, .07)
ir = R.normal(0, 1, (SR, 2))*np.exp(-np.arange(SR)/SR*6)[:, None]; ir = np.stack([filt(ir[:, i], 4200) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0)); rev = lambda x, g: x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
def loop(x): y = x[:N].copy(); y[:SR*4] += x[N:N+SR*4]; return y    # tails wrap round to the start
xf = SR//2; am = B['amb'][:N].copy(); k = np.linspace(0, 1, xf)[:, None]; am[:xf] = am[:xf]*np.sqrt(k)+B['amb'][N:N+xf]*np.sqrt(1-k)
v = np.abs(B['vo'][:N]).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, N, h)]); e = np.convolve((e > .02)*1., np.ones(14)/14, 'same'); duck = (1-.55*np.interp(np.arange(N), np.arange(len(e))*h, np.clip(e*1.6, 0, 1)))[:, None]
vo = loop(rev(B['vo'], .06))*1.2; bed = loop(rev(B['mus'], .2))*.55*duck+loop(rev(B['fx'], .22))*.85*(.35+.65*duck)+am*.5; m = np.tanh((vo+bed)*1.4)/1.05; m *= .89/np.abs(m).max(); sf.write(O+'/mix.wav', m, SR, subtype='PCM_16'); sf.write(O+'/voiceover.wav', B['vo'][:N]*.89/v.max(), SR, subtype='PCM_16')
s = v > .02; r = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); print('seconds', len(m)/SR, 'voice dB', round(r(vo[s]), 1), 'bed under voice dB', round(r(bed[s]), 1))
