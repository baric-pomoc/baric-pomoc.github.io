"""Narration, captions, music and effects for the two 15 s Shorts, using the film's narrator, score and sound design. usage: shorts_audio.py <work dir>"""
import sys, os, json, numpy as np, soundfile as sf, onnxruntime as ort
from scipy.signal import resample, resample_poly, fftconvolve
W = sys.argv[1]; O = W+'/wp/shorts'; os.makedirs(O, exist_ok=True); D = 15; HERE = os.path.dirname(os.path.abspath(__file__))
G = {}; exec(open(HERE+'/audio.py').read().split('ir = R.normal')[0], G); SR, B, put = G['SR'], G['B'], G['put']; MUS = B['mus'].copy()
from kokoro_onnx import Kokoro
K = Kokoro(W+'/tts/kokoro-v1.0.onnx', W+'/tts/voices-v1.0.bin'); P = .93; voice = .75*K.get_voice_style('am_michael')+.25*K.get_voice_style('am_onyx')
def say(t, room):
    sp = .95
    for _ in range(6):
        a, sr = K.create(t, voice=voice, speed=sp/P, lang='en-us'); a = resample(a, int(len(a)/P)); i = np.where(np.abs(a) > .012)[0]; a = a[max(0, i[0]-500):i[-1]+2400]
        if len(a)/sr <= room: break
        sp *= len(a)/sr/room*1.01
    n = len(a); a = a*np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1])/500); a = resample_poly(a*.12/np.sqrt(np.mean(a[np.abs(a) > .01]**2)), SR, sr); print(f'{len(a)/SR:.2f}s speed {sp:.2f} {t}'); return a
# (start, room, text, caption chunks or None when the words are already the on-screen title)
S = {1: dict(mus=30, vo=[(.2, 2.7, 'How do billionaires really get rich?', None), (3.25, 3.5, "Most billionaires don't get rich from salaries.", [['Most billionaires'], ["don't get rich", 'from salaries.']]), (7.2, 3.5, 'They build wealth through ownership.', [['They build wealth'], ['through ownership.']]), (11.1, 3.65, 'Discover how billionaire wealth works. Watch the full video.', None)], hits=(0, 3, 7, 11, 13), cuts=(3, 5.1, 7, 9, 11, 13)),
     2: dict(mus=93, vo=[(.05, 2.9, 'What if you made a hundred thousand dollars, every day?', None), (3.2, 4.5, 'Reaching one billion dollars would still take more than twenty-seven years.', [['Reaching $1 billion'], ['would still take', 'more than 27 years.']]), (8.2, 2.7, "That's why the biggest fortunes come from ownership.", [["That's why the", 'biggest fortunes'], ['come from ownership.']]), (11.1, 3.65, 'See how billionaires actually make money. Watch the full video.', None)], hits=(0, 3, 8, 11, 13), cuts=(3, 8, 11, 13))}
R = G['R']; filt = G['filt']; ir = R.normal(0, 1, (int(2.6*SR), 2))*np.exp(-np.arange(int(2.6*SR))/SR*2.6)[:, None]; ir = np.stack([filt(ir[:, i], 3800) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0))
rev = lambda x, g: x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1); N = D*SR
f = lambda x: '%02d:%02d:%02d,%03d' % (x//3600, x//60 % 60, x % 60, round(x*1000) % 1000)
for n, s in S.items():
    for b in B: B[b] = np.zeros((N+SR*8, 2))
    a = s['mus']*SR; B['mus'][:N+SR] = MUS[a:a+N+SR]; caps = []; srt = []
    for t, room, txt, ch in s['vo']:
        x = say(txt, room); d = len(x)/SR; put('vo', x+.28*filt(x, 190), t); u = t; parts = ch or [[p.strip()] for p in txt.replace('. ', '.|').split('|')]; tot = sum(len(' '.join(p)) for p in parts)
        for i, p in enumerate(parts): v = u+d*len(' '.join(p))/tot; e = v+(.3 if i == len(parts)-1 else 0); srt.append((u, e, ' '.join(p))); ch and caps.append(dict(a=round(u-.05, 3), b=round(e if i == len(parts)-1 else v-.05, 3), s=p)); u = v
    json.dump(dict(caps=caps), open(f'{O}/{n}.json', 'w')); open(f'{HERE}/short-{n}.srt', 'w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{t}\n' for i, (a, b, t) in enumerate(srt)))
    for h in s['hits']: put('fx', G['sub'](2.6), h+.02, .5)
    for i, c in enumerate(s['cuts']): put('fx', G['whoosh'](.9), c-.4, .13, .3*(-1)**i)
    put('fx', G['riser'](2), 9.05, .05); put('fx', G['chime'](96), 13.05, .06); put('fx', G['chime'](88), 7.1 if n == 1 else 8.15, .05)
    for i in range(20): put('fx', G['tick'](), i*.75, .035, .2)
    if n == 2:
        for i in range(44): put('fx', G['tick'](), 3.25+3.5*(i/44)**.8, .05, .3*(-1)**i)
        put('fx', G['chime'](91), 6.85, .06); put('fx', G['sub'](2), 6.85, .4)
    v = np.abs(B['vo']).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, len(v), h)]); e = np.convolve((e > .02)*1., np.ones(20)/20, 'same'); duck = (1-.5*np.interp(np.arange(len(v)), np.arange(len(e))*h, np.clip(e*1.5, 0, 1)))[:, None]
    m = (rev(B['vo'], .035)*1.15+rev(B['mus'], .35)*duck*.85+rev(B['fx'], .3)*(.4+.6*duck)*.8)[:N]; k = np.ones(N); k[:480] = np.linspace(0, 1, 480); k[-SR*4//10:] = np.linspace(1, 0, SR*4//10); m = np.tanh(m*k[:, None]*1.3); m *= .89/np.abs(m).max(); sf.write(f'{O}/{n}.wav', m, SR, subtype='PCM_16'); print(n, 'seconds', len(m)/SR)
