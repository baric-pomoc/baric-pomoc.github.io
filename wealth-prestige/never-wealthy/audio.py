"""Dark-luxury score, sound design and mix, exactly 165 s, all synthesised here. usage: audio.py <out dir with vo/ and timeline.json>"""
import sys, os, json, numpy as np, soundfile as sf; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from cuts import CUTS, D
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
O = sys.argv[1]; SR = 48000; N = D*SR; R = np.random.default_rng(21); TL = json.load(open(O+'/timeline.json')); T = {l['id']: l['t'] for l in TL['lines']}; SC = TL['scenes']+[TL['end']]
B = {k: np.zeros((N+SR*8, 2)) for k in ('vo', 'mus', 'fx')}; s = open(HERE+'/../audio.py').read(); exec(s[s.index('tt = lambda'):s.index("for l in TL['lines']:")]+s[s.index('def piano'):s.index('# A minor')])
def put(b, x, t, g=1, pan=0): i = max(0, int(t*SR)); x = x[:len(B[b])-i]; B[b][i:i+len(x), 0] += x*g*np.sqrt(1-pan); B[b][i:i+len(x), 1] += x*g*np.sqrt(1+pan)
for l in TL['lines']: x, sr = sf.read(f"{O}/vo/{l['id']}.wav"); x = filt(resample_poly(x, SR, sr), 62, 'high'); put('vo', x+.30*filt(x, 185), l['t'])
noise = lambda d: R.normal(0, 1, int(d*SR))
s = open(HERE+'/../four-shorts/audio.py').read(); exec(s[s.index('def step(t, g'):s.index('if V == 1:')])
# ---------- harmony: 72 bpm, one chord = 4 beats = 3.333 s; D minor turning to D major at the end
BT = 60/72; BAR = 4*BT; CH = dict(Dm=(38, [57, 62, 65]), Bb=(34, [58, 62, 65]), F=(41, [57, 60, 65]), C=(36, [55, 60, 64]), Gm=(31, [58, 62, 67]), A=(33, [57, 61, 64]), D=(38, [57, 62, 66]), G=(31, [59, 62, 67]), Bm=(35, [59, 62, 66]), Am=(33, [57, 60, 64]))
PR = ['Dm Dm Bb A', 'Dm Gm Bb A', 'Dm F C Gm', 'Gm Bb Dm A', 'Dm Bb F C', 'Bb C Dm F', 'Gm Bb F A', 'D G Bm A']; EN = [.55, .55, .8, .72, .9, 1.0, .85, 1.08]; PU = [0, .0, .8, .35, .7, 1, .55, .8]
t0 = 0; n = 0
while t0 < D-2:
    k = max(i for i in range(8) if SC[i] <= t0+BAR*.5); first = next(j for j in range(200) if j*BAR+BAR*.5 >= SC[k]); c = PR[k].split()[(n-first) % 4]; c = 'D' if t0 > D-9 else c; bs, ch = CH[c]; e = EN[k]*(.75 if t0 > D-5 else 1)
    put('mus', strings([x-12 for x in ch]+ch[:2]+([ch[2]+12] if e > .95 else []), BAR, 480+620*e), max(0, t0-.25), .058*e); q = tt(BAR+.3); put('mus', (np.sin(2*np.pi*mf(bs)*q)*.9+.55*np.sin(2*np.pi*mf(bs+12)*q))*np.minimum(1, q*6)*np.exp(-q*.35)*np.minimum(1, (BAR+.3-q)*4), t0, .10*e)
    for b, i in ((0, 2), (1.5, 1), (2, 0), (3, 1)) if n % 2 == 0 else ((0, 1), (2, 2), (3.5, 0)): put('mus', piano(ch[i]+12, 3.6, .7), t0+b*BT, .085*(.6+.4*e), .15*(-1)**i)
    if PU[k]:
        for b in range(8): put('mus', piano(ch[(0, 1, 2, 1)[b % 4]], .6, .4), t0+b*BT/2, .030*e*PU[k], -.35 if b % 2 else .35)
        for b in range(4): put('mus', sub(.6, 47), t0+b*BT, (.16 if b % 2 == 0 else .08)*PU[k]); put('mus', tick(), t0+(b+.5)*BT, .020*PU[k], .3)
    t0 += BAR; n += 1
# ---------- sound on picture
C = {c[1]+('' if [q[1] for q in CUTS[:i]].count(c[1]) == 0 else '2'): c[0] for i, c in enumerate(CUTS)}
for i, c in enumerate(CUTS[1:]): sw(c[0], .055, .3*(-1)**i)
for i, t in enumerate(SC[1:8]): boom(t+.1, .55, 42); put('fx', riser(1.8), t-1.75, .035)
boom(.05, .8, 38); room(0, 9.5, .03, 300)
def engine(t, d, f0, f1, g): x = tt(d); ph = 2*np.pi*np.cumsum(np.linspace(f0, f1, len(x)))/SR; put('fx', filt(sum(np.sin(ph*h+h*h)/h**.8 for h in range(1, 10))*(1+.2*np.sin(ph*.5)), 560)*np.minimum(1, x*1.6)*np.clip((d-x)/.7, 0, 1), t, g); put('fx', filt(noise(d), [300, 2400], 'band')[:len(x)]*np.sin(np.pi*x/d)**.8, t, g*.55)
engine(C['c_drive'], 5.3, 58, 84, .045); engine(C['l_coast'], 2.4, 70, 92, .045); engine(C['w_car'], 2.2, 46, 50, .03); boom(4.55, .7, 36); boom(5.0, .4, 44)
[blip(C['b_raise']+.2+k*.09, f, .035) for k, f in enumerate((880, 1174, 1568))]; [blip(C['i_phone']+.35+k*.10, f, .04) for k, f in enumerate((1320, 1760))]; keys(C['d_night']+.1, C['d_night']+1.8, .05); [blip(C['g_bal']+.25+i*.06, 600+30*i, .018) for i in range(14)]; put('fx', chime(86), C['g_bal']+1, .035)
[(page(C['b_bills']+t, .05), boom(C['b_bills']+t+.05, .14, 64)) for t in (.15, .5, .85)]; click(C['q_buy']+.5, .24); put('fx', chime(88), C['q_buy']+.9, .025); [blip(C['n_wallet']+t, f, g) for t, f, g in ((.32, 3100, .03), (.33, 4700, .02), (.50, 3300, .02), (.60, 3500, .012))]; boom(C['n_wallet']+1.15, .45, 38); [blip(C['g_cycle']+.05+i*.233, 980, .022) for i in range(12)]; [boom(C['g_cycle']+.2+i*.233, .10, 66) for i in range(12)]
[put('fx', tick(), C['l_watch']+.1+i*.2, .08, .15) for i in range(11)]; [(boom(t, .28, 54), blip(t, 420, .03)) for t in (C['b_home']+.75, C['b_buy']+.3, C['b_shop']+.25, C['p_prod+']+.55)]; [step(C['b_shop']+.1+i*.5, .09) for i in range(3)]
boom(C['p_scroll:.50|m_work:.60']+.35, .6, 38); [blip(C['g_infl']+t, f, .03) for t, f in ((.3, 700), (1.4, 800), (2.35, 900))]; boom(C['c_scroll:.50|m_screen:.40'], .35, 44); boom(C['p_unused']+.6, .45, 42); page(C['p_unused']+.4, .05); [blip(C['g_free']+.2+i*.085, 480+28*i, .018) for i in range(18)]; boom(69.0, .6, 38); boom(T['d5']+1.6, .35, 36)
pen(C['w_keep']+.2, C['w_keep']+1.6, .03, .2); page(C['m_read']+.4); put('fx', riser(2.4), C['g_grow'], .05); [put('fx', chime(m), C['g_grow']+.5+i*.5, .022) for i, m in enumerate((74, 78, 81, 86))]; [step(C['l_lobby']+.1+i*.53, .15, .1*(-1)**i) for i in range(5)]; blip(C['l_coast']+.75, 420, .035); boom(C['l_coast']+.7, .3, 46); [blip(C['w_bill']+.45+k*.10, f, .04) for k, f in enumerate((1320, 1760))]; boom(C['w_bill']+1.2, .4, 36); keys(C['n_modest']+.3, C['n_modest']+2.6, .035, 5); [put('fx', chime(m), C['g_worth']+.25+i*.3, .035) for i, m in enumerate((81, 85, 88))]; boom(C['g_worth']+1.1, .5, 40)
[step(C['r_window']+.1+i*.55, .13) for i in range(3)]; keys(C['k_review']+.2, C['k_review']+2.6, .045, 8); [put('fx', tick(), C['l_desk+']+.1+i*.25, .07) for i in range(12)]; keys(C['d_work']+.1, C['d_work']+2.1, .05, 9); [blip(C['g_port']+.1+i*.12, 560+24*i, .016) for i in range(18)]; put('fx', chime(86), C['g_port']+2.1, .035)
pen(C['n_ask']+.25, C['n_ask']+2.4, .036, .2); pen(C['n_build']+.25, C['n_build']+2.5, .036, .2); boom(T['g5']+.9, .45, 42); put('fx', chime(86), T['g5']+1.5, .03); blip(C['g_dollar']+.1, 2900, .03); boom(C['g_dollar']+1.5, .35, 40); [put('fx', chime(74+3*i), C['g_dollar']+1.1+i*.25, .018) for i in range(6)]
[put('fx', chime(m), C['c_home']+.4+i*.8, .04) for i, m in enumerate((81, 85, 88))]; put('fx', riser(2.2), 153.3, .05); boom(155.55, .9, 38); boom(156.3, .5, 44); put('fx', chime(86), 156.4, .04); click(157.85, .12); put('fx', chime(90), 158.9, .035); put('fx', chime(93), 159.1, .02)
# ---------- mix
ir = R.normal(0, 1, (int(2.8*SR), 2))*np.exp(-np.arange(int(2.8*SR))/SR*2.4)[:, None]; ir = np.stack([filt(ir[:, i], 3600) for i in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0)); rev = lambda x, g: x+g*np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
v = np.abs(B['vo'][:N]).max(1); h = SR//50; e = np.array([v[i:i+h].max() for i in range(0, N, h)]); e = np.convolve((e > .02)*1., np.ones(24)/24, 'same'); duck = (1-.56*np.interp(np.arange(N), np.arange(len(e))*h, np.clip(e*1.5, 0, 1)))[:, None]; cutN = lambda x: x[:N]
vo = cutN(rev(B['vo'], .032))*1.2; mus = cutN(rev(B['mus'], .40))*duck*.82; fx = cutN(rev(B['fx'], .25))*(.45+.55*duck)*.78; m = (vo+mus+fx)*1.25; k = np.ones(N); k[-int(1.8*SR):] = np.linspace(1, 0, int(1.8*SR))**1.3; k[:480] = np.linspace(0, 1, 480); m = np.tanh(m*k[:, None]); m *= .89/np.abs(m).max(); sf.write(O+'/mix.wav', m, SR, subtype='PCM_24')
r = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); q = v > .02; print('seconds', len(m)/SR, 'voice', round(r(vo[q]), 1), 'bed under voice', round(r((mus+fx)[q]), 1), 'level/10s', [round(float(r(m[i*10*SR:(i+1)*10*SR])), 1) for i in range(17)])
