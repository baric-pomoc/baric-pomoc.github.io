"""usage: voice.py <work dir> <out dir> : one wav per line, timeline.json (starts, lengths, subtitles), captions.srt. Same warm female voice as Short 12."""
import sys, os, json, numpy as np, soundfile as sf, onnxruntime as ort
from scipy.signal import resample
from kokoro_onnx import Kokoro; from script import SCENES
W, O = sys.argv[1:3]; os.makedirs(O+'/vo', exist_ok=True); o = ort.SessionOptions(); o.intra_op_num_threads = 2; K = Kokoro.from_session(ort.InferenceSession(W+'/tts/kokoro-v1.0.onnx', o), W+'/tts/voices-v1.0.bin'); g = K.get_voice_style; V = .58*g('af_bella')+.42*g('af_heart'); HUSH = .78*V+.22*g('af_nicole'); P = .935
def say(t, sp, v):
    a, sr = K.create(t, voice=v, speed=sp/P, lang='en-us'); a = resample(a, int(len(a)/P)); i = np.where(np.abs(a) > .012)[0]; a = a[max(0, i[0]-400):i[-1]+1800]; n = len(a); a = a*np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1])/400); return a*.12/np.sqrt(np.mean(a[np.abs(a) > .01]**2)), sr
t, L, C, S = 1.3, [], [], []
for s in SCENES:
    S.append(round(t-.45, 3) if S else 0)
    for i, x, gap, sp in s:
        sp *= .955; a, sr = say(x.replace('*', '').replace('|', ' '), sp, HUSH if i in ('b1', 'g3', 'g5', 'h1') else V); sf.write(f'{O}/vo/{i}.wav', a, sr); d = len(a)/sr; L.append(dict(id=i, t=round(t, 3), d=round(d, 3))); p = x.split('|'); tot = sum(len(q)+3 for q in p); u = t
        for q in p: v = u+d*(len(q)+3)/tot; C.append(dict(a=round(u-.04, 3), b=round(v+(.3 if q is p[-1] else -.04), 3), s=q)); u = v
        t += d+gap*1.62
end = t; f = lambda x: '%02d:%02d:%02d,%03d' % (x//3600, x//60 % 60, x % 60, round(x % 1*1000) % 1000)
for a, b in zip(C, C[1:]): a['b'] = min(a['b'], b['a'])
json.dump(dict(lines=L, subs=C, scenes=S, end=end), open(O+'/timeline.json', 'w'), indent=0); open(os.path.dirname(os.path.abspath(__file__))+'/captions.srt', 'w').write('\n'.join(f"{i+1}\n{f(max(0, c['a']))} --> {f(c['b'])}\n{c['s'].replace('*', '')}\n" for i, c in enumerate(C)))
print('speech ends', round(end, 2), 'scenes', S); print(' '.join(f"{l['id']}:{l['t']:.1f}" for l in L))
