"""Voices, music and effects for the two 15 s vertical Shorts, built from the episode's own voices, score and sound effects.
usage: shorts_audio.py <work dir>   (needs the episode's <work dir>/vo and tts models)"""
import sys, os, re, json, glob, numpy as np
W = sys.argv[1]; O = W+'/shorts'; os.makedirs(O+'/vo', exist_ok=True)
from script import VOICES, L as EPL
import soundfile as sf
NEW = dict(wow=('mira', 'Wow! A star!', 2), ask=('mira', 'What color is this?', 2.4), out1=('narrator', 'Discover all five colors! Watch the full adventure!', 2.95),
           find=('mira', 'Can you find all five colors?', 2.7), out2=('narrator', 'Can you learn all five colors? Watch the full episode!', 3.9))
def synth():
    from kokoro_onnx import Kokoro; from scipy.signal import resample
    K = Kokoro(W+'/tts/kokoro-v1.0.onnx', W+'/tts/voices-v1.0.bin')
    for k, (who, txt, room) in NEW.items():
        f = f'{O}/vo/{k}.wav'
        if os.path.exists(f): continue
        v, p, sp = VOICES[who]
        for _ in range(5):
            a, sr = K.create(txt, voice=v, speed=max(.45, sp/p), lang='en-us'); a = resample(a, int(len(a)/p)); i = np.where(np.abs(a) > .015)[0]; a = a[max(0, i[0]-400):i[-1]+1500]
            if len(a)/sr < room: break
            sp *= len(a)/sr/(room-.05)
        a = a*np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1])/300); a *= .13/np.sqrt(np.mean(a[np.abs(a) > .01]**2)); sf.write(f, np.tanh(a), sr); print(k, round(len(a)/sr, 2), 'speed', round(sp, 2))
synth()
# run the episode's score/effects code (everything before its final mix) in a scratch folder
argv = sys.argv; sys.argv = ['audio.py', W+'/vo', O]; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio.py')).read(); G = {}; exec(src.split('# ---- mix')[0], G); sys.argv = argv; os.remove(O+'/voice.json')
SR, FPS, put, bell, T, bus, PAN, resample_poly = (G[k] for k in ('SR', 'FPS', 'put', 'bell', 'T', 'bus', 'PAN', 'resample_poly')); D = 15; N = D*SR
MUS, AMB = bus['mus'].copy(), bus['amb'].copy()
ep = {txt+'|'+f.split('_')[-1][:-4]: f for i, (t, w, txt) in enumerate(EPL) for f in glob.glob(f'{W}/vo/{i:03d}_*.wav')}
ALLC = ['theo', 'mira', 'pogo', 'nib', 'mallow']
SH = {1: dict(mus=81, vo=[(.9, 'mira', 'wow'), (3.15, 'mira', 'ask'), (7.55, 'theo', 'Red!'), (9.05, 'theo', 'Red, like an apple!'), (10.42, 'pogo', 'And a red fire truck!'), (12.03, 'narrator', 'out1')]),
      2: dict(mus=177, vo=[(.15, 'mira', 'find')]+[(3.12+i*1.4, 'all', c+'!') for i, c in enumerate(('Red', 'Blue', 'Yellow', 'Green', 'Purple'))]+[(10.05, 'all', 'Hooray!'), (11.0, 'narrator', 'out2')])}
def fx1():
    G['twinkle'](.1, n=11, g=.08); G['fanfare'](.95, .12); G['whoosh'](3); [put('sfx', bell(79, .5, .4), 6+i*.45, .12) for i in range(3)]; put('sfx', bell(84, .5, .4), 7.4, .12); G['fanfare'](7.5); G['twinkle'](7.7)
    for t in (9.05, 10.55): G['popp'](t); G['twinkle'](t+.1, g=.05)
    G['whoosh'](12); G['fanfare'](12.05); G['twinkle'](13.2, n=11, g=.08)
def fx2():
    G['twinkle'](.05, n=11, g=.08); G['fanfare'](.3, .1); G['twinkle'](1.6, n=11)
    for i in range(5): G['whoosh'](3+i*1.4); G['popp'](3.1+i*1.4, .2); put('sfx', bell([72, 74, 76, 79, 84][i], 1.4), 3.1+i*1.4, .16)
    G['whoosh'](10); G['fanfare'](10.1); G['twinkle'](10.4, n=11, g=.08); G['twinkle'](12.8, n=11, g=.08)
R = np.random.default_rng(7); filt = G['filt']; fc = G['fftconvolve']
ir = R.normal(0, 1, (int(1.3*SR), 2))*np.exp(-np.arange(int(1.3*SR))/SR*5)[:, None]; ir = np.stack([filt(ir[:, i], 4200) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0))
rev = lambda x, g: x+g*np.stack([fc(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
for k, s in SH.items():
    a = s['mus']*SR
    for b in bus: bus[b] = np.zeros((N+SR*4, 2))
    bus['mus'][:N] = MUS[a:a+N]; bus['amb'][:N] = AMB[a:a+N]; (fx1 if k == 1 else fx2)(); env = {}
    for t, who, key in s['vo']:
        for w in ALLC if who == 'all' else [who]:
            f = f'{O}/vo/{key}.wav' if key in NEW else ep[f'{key}|{w}']; x, sr = sf.read(f); x = resample_poly(x, SR, sr); many = who == 'all'
            put('vo', x, t, .5 if many else 1, PAN[w]*(2.2 if many else 1)); h = SR//FPS; n = len(x)//h+1; e = np.array([np.sqrt(np.mean(x[j*h:(j+1)*h]**2)+1e-9) for j in range(n)]); e = np.clip((e/(np.percentile(e, 92)+1e-6)-.12)/.8, 0, 1)**.8
            v = env.setdefault(w, [0]*(D*FPS))
            for j, y in enumerate(e):
                if round(t*FPS)+j < len(v): v[round(t*FPS)+j] = max(v[round(t*FPS)+j], round(float(y), 3))
        print(k, f'{t:.2f}-{t+len(x)/SR:.2f}', who, key)
    json.dump(dict(env=env), open(f'{O}/{k}.json', 'w'))
    v = np.abs(bus['vo']).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, len(v), h)]); e = np.convolve((e > .02)*1., np.ones(18)/18, 'same'); duck = 1-.5*np.interp(np.arange(len(v)), np.arange(len(e))*h, np.clip(e*1.6, 0, 1))
    m = (rev(bus['vo'], .07)*1.15+(rev(bus['mus'], .22)*.62+rev(bus['sfx'], .25)*.9)*duck[:, None]+bus['amb']*.9)[:N]
    c = np.ones(N); c[:480] = np.linspace(0, 1, 480); c[-SR//4:] = np.linspace(1, 0, SR//4); m = np.tanh(m*c[:, None]*1.5)/1.05; m *= .89/np.abs(m).max(); sf.write(f'{O}/{k}.wav', m, SR, subtype='PCM_16'); print(k, 'seconds', len(m)/SR)
