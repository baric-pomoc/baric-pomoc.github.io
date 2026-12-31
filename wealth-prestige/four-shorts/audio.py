"""Score, sound design and (videos 3, 4) narration for the Shorts (1-4: 15 s, 5-11: 18 s, 12: 22 s). usage: audio.py <work dir> <out dir> <1-12>
Everything is synthesised here, so there is nothing to license. Each chord lasts one storyboard section, so the harmony turns on the picture cuts."""
import sys, os, json, numpy as np, soundfile as sf, five
from scipy.signal import resample, resample_poly, fftconvolve, butter, sosfilt
W, O, V = sys.argv[1], sys.argv[2], int(sys.argv[3]); HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; D = 22 if V == 12 else 18 if V > 4 else 15; N = D*SR; R = np.random.default_rng(40+V); os.makedirs(O, exist_ok=True)
src = open(HERE+'/../audio.py').read(); G = dict(np=np, butter=butter, sosfilt=sosfilt, SR=SR, R=R); a = src.index('tt = lambda'); b = src.index("for l in TL['lines']:"); c = src.index('def piano'); d = src.index('# A minor'); exec(src[a:b]+src[c:d], G); tt, mf, filt, piano, strings, sub, tick, whoosh, riser, chime = (G[k] for k in 'tt mf filt piano strings sub tick whoosh riser chime'.split())
B = {k: np.zeros((N+SR*6, 2)) for k in ('vo', 'mus', 'fx')}
def put(k, x, t, g=1, pan=0): i = max(0, int(t*SR)); x = x[:len(B[k])-i]; B[k][i:i+len(x), 0] += x*g*np.sqrt(1-pan); B[k][i:i+len(x), 1] += x*g*np.sqrt(1+pan)
noise = lambda d: R.normal(0, 1, int(d*SR))
# ---------- narration: exact scripts; commas are split so each phrase lands on its picture. (text, speed, [(start, [subtitle lines; *gold*])...])
VO = {3: [('Before buying something expensive, give yourself 24 hours.', .88, [(.30, [['Before buying'], ['something *expensive*,']]), (3.25, [['give yourself *24 hours*.']])]),
          (['Step away,', 'check your budget,', 'and ask:'], .92, [(6.10, [['Step away,']]), (7.12, [['check your *budget*,']]), (8.65, [['and ask:']])]),
          ('Do I need it, or do I just want the feeling?', .92, [(9.95, [['do I *need it*,']]), (11.05, [['or do I just', '*want the feeling*?']])]),
          ('A pause can protect your money.', .92, [(13.0, [['A *pause* can', '*protect your money*.']])])],
      4: [('Motivation is unreliable.', .82, [(.40, [['Motivation', 'is *unreliable*.']])]),
          ('Build a routine so small you can repeat it on difficult days.', .97, [(3.05, [['Build a *routine*'], ['so small you can', 'repeat it'], ['on *difficult days*.']])]),
          ('Show up, do the work, and let consistency compound.', .92, [(7.0, [['*Show up*,']]), (7.80, [['*do the work*,']]), (9.05, [['and let *consistency*', '*compound*.']])]),
          ("Progress is rarely one big moment; it's what you repeat.", .98, [(11.42, [['*Progress* is rarely'], ['one big moment;']]), (13.76, [["it's what", 'you *repeat*.']])])],
      5: [('That luxury car might make you look rich,', .92, [(.12, [['That *luxury car*'], ['might make you', '*look rich*,']])]),
          ("but the monthly payment doesn't make you wealthy.", .92, [(3.05, [['but the', '*monthly payment*'], ["doesn't make you", '*wealthy*.']])]),
          ('Real wealth is what remains after the bills,', .90, [(7.05, [['*Real wealth* is'], ['*what remains*', 'after the bills,']])]),
          ('what you save for tomorrow,', .90, [(10.45, [['what you *save*', 'for *tomorrow*,']])]),
          ('and the freedom your money creates.', .92, [(12.95, [['and the *freedom*', 'your money creates.']])]),
          ('Image is visible.', .90, [(15.16, [['Image is visible.']])]), ("Wealth isn't.", .86, [(16.78, [["*Wealth isn't.*"]])])],
      6: [("A raise doesn't automatically make you wealthier.", .97, [(.06, [["A *raise* doesn't", '*automatically*'], ['make you', '*wealthier*.']])]),
          ('If your spending rises', .86, [(3.05, [['If your *spending*', '*rises*']])]), ('every time your income does,', .86, [(5.00, [['every time', 'your *income* does,']])]),
          ('your savings may never grow.', .84, [(8.05, [['your *savings*'], ['may *never grow*.']])]),
          ('Decide where the extra money goes', .88, [(12.05, [['*Decide* where', 'the *extra money* goes']])]), ('before you upgrade your lifestyle.', .86, [(14.45, [['before you *upgrade*', '*your lifestyle*.']])])]}.get(V, []) or five.VO.get(V, [])
subs, srt = [], []
if VO:
    import onnxruntime as ort; from kokoro_onnx import Kokoro
    o = ort.SessionOptions(); o.intra_op_num_threads = 1; K = Kokoro.from_session(ort.InferenceSession(W+'/tts/kokoro-v1.0.onnx', o), W+'/tts/voices-v1.0.bin'); P = .91; g_ = K.get_voice_style; voice = .65*g_('am_michael')+.35*g_('am_onyx')
    if V == 12: P = .935; voice = .58*g_('af_bella')+.42*g_('af_heart'); HUSH = .72*voice+.28*g_('af_nicole')      # warm, mature woman; a little breath in the opening question
    def say(t, sp): a, sr = K.create(t, voice=HUSH if V == 12 and t.startswith('Where') else voice, speed=sp/P, lang='en-us'); a = resample(a, int(len(a)/P)); return resample_poly(a*.12/np.sqrt(np.mean(a[np.abs(a) > .01]**2)), SR, sr)
    def trim(x): i = np.where(np.abs(x) > .012)[0]; x = x[max(0, i[0]-400):i[-1]+1900]; n = len(x); return x*np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1])/350)
    def split(x, k):
        """Cut at the k longest quiet spots (the commas)."""
        if not k: return [x]
        h = SR//100; e = np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0, len(x)-h, h)]); q = e < .010; r = []; s = None
        for i, v in enumerate(q):
            if v and s is None: s = i
            if not v and s is not None: r.append((s, i)); s = None
        r = sorted(sorted([p for p in r if p[0] > 22 and p[1] < len(q)-22], key=lambda p: p[0]-p[1])[:k]); c = [0]+[int((a+b)/2*h) for a, b in r]+[len(x)]; print('   pauses', r); return [x[a:b] for a, b in zip(c, c[1:])]
    end = 0
    for text, sp, parts in VO:
        for x, (t, ch) in zip([say(q, sp) for q in text] if isinstance(text, list) else split(trim(say(text, sp)), len(parts)-1), parts):
            x = trim(x); x = filt(x, 60, 'high'); put('vo', x+.32*filt(x, 180), t); n = len(x)/SR; print(f'{t:.2f}-{t+n:.2f}', 'OVERLAP' if t < end else '', ch); end = t+n; L = [len(' '.join(c))+3 for c in ch]; u = t
            for i, (c, l) in enumerate(zip(ch, L)): v = u+n*l/sum(L); subs.append(dict(a=round(u-.04, 3), b=round(v+(.35 if i == len(ch)-1 else -.04), 3), s=c)); srt.append((u, v, ' '.join(c).replace('*', ''))); u = v
    for a, b in zip(subs, subs[1:]): a['b'] = min(a['b'], b['a']) if b['a']-a['b'] < .12 else a['b']
    f = lambda x: '%02d:%02d:%02d,%03d' % (x//3600, x//60 % 60, x % 60, round(x*1000) % 1000); open(f'{HERE}/video-{V}.srt', 'w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{t}\n' for i, (a, b, t) in enumerate(srt)))
json.dump(dict(subs=subs), open(f'{O}/subs{V}.json', 'w'))
# ---------- score: (start, end, bass, chord, energy, arpeggio, pulse)
SEC = {1: [(0, 2, 38, [57, 62, 65], .55, 0, 0), (2, 5, 34, [58, 62, 65], .75, .5, 0), (5, 8, 41, [57, 60, 65], .9, .5, 1), (8, 11, 36, [55, 60, 64], 1.0, .25, 1), (11, 13, 34, [58, 62, 69], 1.1, .25, 1), (13, 15, 38, [57, 62, 66], .85, 0, 0)],
       2: [(0, 2, 33, [57, 60, 64], .5, 0, 0), (2, 5, 41, [57, 60, 65], .7, .5, 0), (5, 8, 36, [55, 60, 64], .85, .25, 1), (8, 11, 43, [55, 59, 62], 1.0, .25, 1), (11, 13, 41, [57, 60, 65], 1.12, .25, 1), (13, 15, 36, [55, 60, 64], .9, 0, 0)],
       3: [(0, 3, 40, [55, 59, 64], .5, 0, 0), (3, 6, 36, [55, 60, 64], .62, .5, 0), (6, 10, 43, [55, 59, 62], .72, .5, 0), (10, 13, 38, [57, 62, 66], .82, .5, .6), (13, 15, 43, [55, 59, 67], .8, 0, 0)],
       4: [(0, 3, 33, [57, 60, 64], .45, 0, 0), (3, 6, 29, [57, 60, 65], .62, .5, 0), (6, 9, 36, [55, 60, 64], .82, .25, .8), (9, 12, 31, [55, 59, 62], 1.0, .25, 1), (12, 15, 29, [57, 60, 65], 1.1, .5, 1)],
       5: [(0, 3, 38, [57, 62, 65], .6, 0, 0), (3, 7, 34, [58, 62, 65], .62, .5, 0), (7, 10, 41, [57, 60, 65], .78, .5, .6), (10, 13, 36, [55, 60, 64], .92, .25, 1), (13, 16, 34, [58, 62, 69], 1.08, .5, 1), (16, 18, 38, [57, 62, 66], .9, 0, 0)],
       6: [(0, 3, 38, [57, 62, 65], .6, 0, 0), (3, 5, 34, [58, 62, 65], .62, .5, 0), (5, 8, 41, [57, 60, 65], .74, .5, .5), (8, 12, 36, [55, 60, 63], .74, .5, 0), (12, 14.6, 41, [57, 60, 65], .95, .25, 1), (14.6, 16.2, 34, [58, 62, 69], 1.08, .5, 1), (16.2, 18, 38, [57, 62, 66], .95, 0, 0)], **five.SEC}[V]
MEL = {1: [2, 1, 2, 0], 2: [0, 2, 1, 2], 3: [2, 0, 1, 0], 4: [0, 1, 2, 1], 5: [2, 1, 0, 1], 6: [1, 2, 0, 1], **five.MEL}[V]
for j, (t0, t1, bs, ch, e, arp, pulse) in enumerate(SEC):
    d = t1-t0; put('mus', strings([x-12 for x in ch]+ch[:2]+([ch[2]+12] if e > .95 else []), d, 560+680*e), max(0, t0-.2), .062*e); t = tt(d+.3); put('mus', (np.sin(2*np.pi*mf(bs)*t)*.9+np.sin(2*np.pi*mf(bs+12)*t)*.6)*np.minimum(1, t*8)*np.exp(-t*.4)*np.minimum(1, (d+.3-t)*5), t0, .10*e)
    step = .5 if e < .8 else .5
    for i in range(int(d/1.0)): put('mus', piano(ch[MEL[(i+j) % 4]]+12, 3.6, .8), t0+i*1.0, .11*(.6+.4*e), .15); i % 2 == 1 and put('mus', piano(ch[(MEL[i % 4]+1) % 3]+12, 2.6, .5), t0+i*1.0+.5, .06*e, -.15)
    if arp:
        for q in range(int(d/arp)): put('mus', piano(ch[[0, 1, 2, 1][q % 4]], .6, .4), t0+q*arp, .036*e, -.35 if q % 2 else .35)
    if pulse:
        for q in range(int(d/.5)): put('mus', sub(.55, 48), t0+q*.5, (.17 if q % 2 == 0 else .09)*pulse); V in (2, 4) and put('mus', tick(), t0+q*.5+.25, .03*pulse, .3)
# ---------- sound design on picture
def step(t, g, pan=0): x = tt(.13); put('fx', filt(noise(.13), 900)*np.exp(-x*48)+.5*filt(noise(.13), [1800, 5200], 'band')*np.exp(-x*150), t, g, pan)
def keys(t0, t1, g=.055, seed=1):
    r = np.random.default_rng(seed); t = t0
    while t < t1: x = tt(.035); put('fx', filt(noise(.035), [900, 5200], 'band')*np.exp(-x*170), t, g*r.uniform(.6, 1.1), r.uniform(-.2, .2)); t += r.choice((.09, .12, .15, .24))
def pen(t0, t1, g=.035, n=.16):
    t = t0
    while t < t1: x = tt(.12); put('fx', filt(noise(.12), [2500, 7000], 'band')*np.sin(np.pi*x/.12), t, g, .2); t += n
def page(t, g=.05): x = tt(.45); put('fx', filt(noise(.45), [1500, 6000], 'band')*np.sin(np.pi*x/.45)**2, t, g, -.2)
def room(t0, t1, g, f=500): n = tt(t1-t0); put('fx', filt(noise(t1-t0)[:len(n)], f)*np.minimum(1, n*3)*np.minimum(1, (t1-t0-n)*3), t0, g)
def click(t, g=.2): x = tt(.08); put('fx', filt(noise(.08), [700, 3500], 'band')*np.exp(-x*90)+.5*np.sin(2*np.pi*150*x)*np.exp(-x*60), t, g)
def boom(t, g=.5, f=44): put('fx', sub(3, f), t, g)
def sw(t, g=.08, pan=0): put('fx', whoosh(.8), t-.42, g, pan)
def blip(t, f, g=.04): x = tt(.12); put('fx', np.sin(2*np.pi*f*x)*np.minimum(1, x*200)*np.minimum(1, (.12-x)*50), t, g)
if V == 1:
    boom(.02, .75, 42); [put('fx', tick(), .1+i*.2, .10, .15) for i in range(9)]
    x = tt(3.5); f0 = 62+34*np.clip((x-.1)/2.6, 0, 1)**.7; ph = 2*np.pi*np.cumsum(f0)/SR; eng = sum(np.sin(ph*h+h*h)/h**.8 for h in range(1, 10))*(1+.25*np.sin(ph*.5)); put('fx', filt(eng, 620)*np.minimum(1, x*1.8)*np.clip((3.5-x)/.7, 0, 1)*(1+.25*np.sin(np.pi*x/3.5)), 1.72, .042, -.05); put('fx', filt(noise(3.4), [300, 2600], 'band')*np.sin(np.pi*tt(3.4)/3.4)**.7, 1.8, .028)     # car and wind
    x = tt(3.2); put('fx', filt(noise(3.2), 900)*(.4+.6*np.sin(2*np.pi*.33*x)**2)*np.minimum(1, (3.2-x)*2), 2, .03, .3); boom(2.0, .45, 46); boom(5.02, .35, 46); boom(8.02, .4, 44); boom(11, .45, 42); boom(13.02, .6, 40)
    [step(8.12+i*.533, .17, .08*(-1)**i) for i in range(6)]; room(8, 11, .012, 700); room(10.9, 13, .03, 350); put('fx', riser(1.9), 11.08, .06); [sw(t, .10, .3*(-1)**i) for i, t in enumerate((2, 5, 8, 11, 13))]; put('fx', chime(93), 13.35, .05); put('fx', chime(86), 13.5, .03)
elif V == 2:
    click(.18, .10); x = tt(.7); put('fx', filt(noise(.7), [500, 2200], 'band')*np.sin(np.pi*x/.7)**2, .25, .02); click(1.22, .16); boom(1.95, .45, 44); room(0, 11, .012, 420); pen(2.35, 4.1, .040, .22); boom(5.02, .3); page(5.15); pen(6.1, 6.9, .03, .3); [blip(7.05+k*.1, f, .018) for k, f in enumerate((880, 1320))]; keys(8.1, 10.9, .075); keys(7.2, 7.9, .04, 4); boom(8.02, .35); boom(11.02, .45, 42); boom(13.02, .7, 38); put('fx', riser(1.9), 11.08, .06); [sw(t, .09, .3*(-1)**i) for i, t in enumerate((2, 5, 6, 7, 8, 11, 13))]; put('fx', chime(91), 13.3, .05); put('fx', chime(84), 13.9, .04)
elif V == 3:
    boom(.02, .6, 42); room(0, 3, .016, 700); boom(3.05, .4, 46); click(4.28, .22); [put('fx', tick(), 4.6+i*.2, .14, .2*(-1)**i) for i in range(7)]; boom(4.62, .4, 40); [step(6.08+i*.45, .13, .1*(-1)**i) for i in range(3)]; pen(7.05, 7.8, .035); [blip(8.2+k*.09, f, .015) for k, f in enumerate((1200, 900))]; x = tt(.35); put('fx', filt(noise(.35), [800, 3500], 'band')*np.sin(np.pi*x/.35)**2, 10.15, .05); click(11.0, .16); boom(10.02, .3, 46); boom(13.02, .5, 40); [sw(t, .07, .3*(-1)**i) for i, t in enumerate((3, 4.6, 6, 7, 8, 10, 11.35, 13))]; put('fx', chime(91), 13.15, .035)
elif V > 6: exec(five.SFX.get(V, ''))
elif V == 6:
    boom(.0, .80, 38); boom(.02, .32, 58); [blip(.06+k*.09, f, .05) for k, f in enumerate((880, 1174, 1568))]; put('fx', chime(81), .30, .04); boom(1.68, .5, 42); [(boom(t, .18, 62), page(t-.08)) for t in (1.76, 2.07, 2.43)]
    boom(3.02, .55, 44); x = tt(1.5); ph = 2*np.pi*np.cumsum(44+22*np.exp(-x*2.2))/SR; put('fx', filt(sum(np.sin(ph*h+h*h)/h**.8 for h in range(1, 10)), 480)*np.minimum(1, x*10)*np.exp(-x*1.7), 3.1, .045); boom(5.02, .4, 46); [step(t, .10) for t in (5.15, 5.62)]; boom(6.02, .4, 41)
    boom(8.02, .5, 38); [blip(8.55+i*.10, 520+34*i, .016) for i in range(18)]; [blip(10.68+k*.12, f, .035) for k, f in enumerate((520, 392))]; boom(10.68, .45, 36); boom(12.02, .5, 46); pen(13.45, 14.35, .035, .2); [put('fx', chime(n), t, .035) for n, t in ((74, 14.72), (78, 14.86), (81, 15.0), (86, 15.14))]; put('fx', riser(1.4), 14.8, .06); boom(16.22, .75, 40); put('fx', chime(88), 16.95, .05); put('fx', chime(81), 17.1, .035); [sw(t, .09, .3*(-1)**i) for i, t in enumerate((1.67, 3, 5, 6, 8, 12, 13.4, 14.67, 16.2))]
elif V == 5:
    boom(.0, .95, 38); boom(.02, .45, 58); x = tt(1.6); ph = 2*np.pi*np.cumsum(46+30*np.exp(-x*2.2))/SR; put('fx', filt(sum(np.sin(ph*h+h*h)/h**.8 for h in range(1, 10)), 520)*np.minimum(1, x*14)*np.exp(-x*1.7), 0, .07)     # engine note under the first word
    boom(1.6, .55, 48); [blip(1.62+k*.11, f, .05) for k, f in enumerate((1320, 1760))]; boom(3.02, .4, 44); click(3.12, .12); [blip(3.72+k*.10, f, .045) for k, f in enumerate((1320, 1760))]; x = tt(.5); put('fx', filt(noise(.5), [120, 420], 'band')*np.sin(np.pi*x/.5)*(np.sin(2*np.pi*31*x) > 0), 3.72, .05)
    [blip(5.86+i*.052, 1500-32*i, .020) for i in range(17)]; boom(6.72, .4, 40); boom(7.02, .45, 46); pen(8.75, 9.55, .035, .2); boom(10.02, .4, 44); boom(10.75, .3, 50); [put('fx', chime(n), t, .035) for n, t in ((81, 11.35), (86, 11.6), (90, 11.85))]; put('fx', riser(1.8), 11.2, .06); boom(13.02, .7, 40); boom(16.76, .55, 38); put('fx', chime(88), 17.0, .05); put('fx', chime(81), 17.15, .035); [sw(t, .09, .3*(-1)**i) for i, t in enumerate((1.6, 3, 4.4, 5.73, 7, 8.6, 10, 13, 14.4))]
else:
    boom(.0, .85, 38); boom(.02, .4, 60); keys(.3, 2.9, .06, 7); room(0, 3, .02, 260); boom(3.02, .35); pen(3.08, 3.95, .04); pen(4.35, 4.7, .06, .18); click(5.55, .14); boom(6.02, .4, 46); [step(6.02+i*.383, .20, .12*(-1)**i) for i in range(3)]; page(7.05); keys(8.05, 8.95, .08); boom(9.02, .4); [put('fx', tick(), 9.15+i*.105, .11, .1) for i in range(12)]; put('fx', riser(1.8), 10.2, .06); boom(12.02, .7, 40); [sw(t, .08, .3*(-1)**i) for i, t in enumerate((3, 4, 5, 6, 7, 8, 9, 10.4, 12))]; put('fx', chime(88), 13.6, .035)
# ---------- mix; voice always on top; the tail rings on into the replay
ir = R.normal(0, 1, (int(2.4*SR), 2))*np.exp(-np.arange(int(2.4*SR))/SR*2.8)[:, None]; ir = np.stack([filt(ir[:, i], 3800) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0)); rev = lambda x, g: x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
def wrap(x): y = x[:N].copy(); y[:int(SR*1.5)] += .6*x[N:N+int(SR*1.5)]*np.linspace(1, 0, int(SR*1.5))[:, None]; return y
v = np.abs(B['vo'][:N]).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, N, h)]); e = np.convolve((e > .02)*1., np.ones(18)/18, 'same'); duck = (1-.64*np.interp(np.arange(N), np.arange(len(e))*h, np.clip(e*1.5, 0, 1)))[:, None]
vo = rev(B['vo'], .03)[:N]*1.2; mus = wrap(rev(B['mus'], .38))*duck*(.8 if VO else 1.25); fx = wrap(rev(B['fx'], .22))*(.45+.55*duck)*.8; m = np.tanh((vo+mus+fx)*1.3); m[:240] *= np.linspace(0, 1, 240)[:, None]; m[-4800:] *= np.linspace(1, 0, 4800)[:, None]**.5; m *= .89/np.abs(m).max(); sf.write(f'{O}/mix{V}.wav', m, SR, subtype='PCM_24')
r = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); s = v > .02; print('video', V, 'seconds', len(m)/SR, '| voice dB', round(r(vo[s]), 1) if VO else '-', '| bed dB', round(r((mus+fx)[s] if VO else mus+fx), 1), '| level per 3 s', [round(r(m[i*3*SR:(i+1)*3*SR]), 1) for i in range(D//3)])
