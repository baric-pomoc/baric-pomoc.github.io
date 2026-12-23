"""Synthesise the dialogue. usage: voices.py <models dir> <out dir> <shard> <shards>"""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import resample
from kokoro_onnx import Kokoro
from script import L, VOICES, ALL
m, out, k, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
os.makedirs(out, exist_ok=True)
import onnxruntime as ort
o = ort.SessionOptions(); o.intra_op_num_threads = 1
K = Kokoro.from_session(ort.InferenceSession(m+'/kokoro-v1.0.onnx', o), m+'/voices-v1.0.bin')
jobs = []
for i, (t, who, txt) in enumerate(L):
    nxt = L[i+1][0] if i+1 < len(L) else 240
    for w in ([c for c in VOICES if c not in ('narrator','box')] if who == ALL else [who]):
        jobs.append((i, t, w, txt, nxt - t))
for i, t, w, txt, room in jobs[k::n]:
    v, p, sp = VOICES[w]
    for tryno in range(4):
        a, sr = K.create(txt, voice=v, speed=max(.45, sp/p), lang='en-us')
        a = resample(a, int(len(a)/p))
        idx = np.where(np.abs(a) > .015)[0]; a = a[max(0, idx[0]-400):idx[-1]+1500]
        if len(a)/sr < room - .1: break
        sp *= len(a)/sr/(room-.15)
    a = a*np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1])/300)
    a *= .13/np.sqrt(np.mean(a[np.abs(a) > .01]**2))
    sf.write(f'{out}/{i:03d}_{w}.wav', np.tanh(a), sr)
    print(i, t, w, f'{len(a)/sr:.2f}/{room:.1f}', txt, '' if len(a)/sr < room else 'OVERLAP', flush=True)
