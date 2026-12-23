"""usage: voice.py <work dir>  -> vo/*.wav, timeline.json, captions (.srt)"""
import sys, os, re, json, numpy as np, soundfile as sf, onnxruntime as ort
from scipy.signal import resample
from kokoro_onnx import Kokoro
from script import SCENES
W = sys.argv[1]; os.makedirs(W+'/wp/vo', exist_ok=True)
o = ort.SessionOptions(); o.intra_op_num_threads = 2
K = Kokoro.from_session(ort.InferenceSession(W+'/tts/kokoro-v1.0.onnx', o), W+'/tts/voices-v1.0.bin')
P = .93; SPEED = float(sys.argv[2]) if len(sys.argv) > 2 else .95
voice = .75*K.get_voice_style('am_michael')+.25*K.get_voice_style('am_onyx')
def say(t, sp):
    a, sr = K.create(t, voice=voice, speed=sp/P, lang='en-us'); a = resample(a, int(len(a)/P))
    i = np.where(np.abs(a) > .012)[0]; a = a[max(0, i[0]-500):i[-1]+2400]; n = len(a); f = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1])/500); a = a*f
    return a*.12/np.sqrt(np.mean(a[np.abs(a) > .01]**2)), sr
lines, caps = [], []
for s, e, L in SCENES:
    lead, tail = (1.0 if s == 0 else .55), (.45 if e < 225 else 2.6); sp = SPEED
    for _ in range(4):
        A = [say(t, sp) for _, t, _, _ in L]; D = [len(a)/sr for a, sr in A]; free = e-s-lead-tail-sum(D)-sum(x[3] for x in L)
        if free >= 0: break
        sp *= 1-free/sum(D)*1.05
    gaps = sum(x[3]+.1 for x in L[:-1]); t = s+lead
    for (i, txt, cap, g), (a, sr), d in zip(L, A, D):
        sf.write(f'{W}/wp/vo/{i}.wav', a, sr); lines.append(dict(id=i, t=round(t, 3), d=round(d, 3)))
        c = cap or txt; parts = [c]
        if len(c) > 62:  # break long captions at punctuation nearest the middle, else at a space
            m = [x.end() for x in re.finditer(r'[.,:] ', c) if 14 < x.end() < len(c)-10] or [x.end() for x in re.finditer(' ', c)]; k = min(m, key=lambda q: abs(q-len(c)/2)); parts = [c[:k].strip(), c[k:].strip()]
        tot = sum(map(len, parts)); u = t
        for p in parts: v = u+d*len(p)/tot; caps.append(dict(a=round(u, 3), b=round(v, 3), s=p)); u = v
        t += d+g+free*(g+.1)/gaps if gaps else d
    print(f'scene {s}-{e} speed {sp:.2f} speech {sum(D):.1f}s slack {free:.1f}s', flush=True)
for a, b in zip(caps, caps[1:]): a['b'] = min(a['b']+.25, b['a'])
json.dump(dict(lines=lines, caps=caps), open(W+'/wp/timeline.json', 'w'), indent=0)
f = lambda x: '%02d:%02d:%02d,%03d' % (x//3600, x//60 % 60, x % 60, round(x*1000) % 1000)
open(W+'/wp/captions.srt', 'w').write('\n'.join(f"{i+1}\n{f(c['a'])} --> {f(c['b'])}\n{c['s']}\n" for i, c in enumerate(caps)))
