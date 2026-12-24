// Two vertical 15 s Shorts cut from the film's own shots. cut: [start, shot index, shot time at start, speed, camera(k)]. Virtual canvas 1080 x 1920.
import { lerp, ss, out, clamp, text, rule, money, FD, FC } from './kit.js';
const C = (p, l, f) => ({ p, l, f }), CX = 540;
export function makeShort(n, T, caps) {
  const tower = (a0, a1, d0, d1) => k => { const a = lerp(a0, a1, k), d = lerp(d0, d1, k); return C([Math.sin(a) * d, lerp(5, 10, k), Math.cos(a) * d], [0, lerp(6.6, 8.6, k), 0], 46); };
  const logo = k => C([0, 0, lerp(11.6, 10.8, k)], [0, -.75, 0], 42), key = k => C([0, .9, lerp(8.2, 9.2, k)], [0, .75, 0], 42);
  const cuts = n === 1 ? [
    [0, 0, 1.2, 1.6, k => C([lerp(-1.4, .6, k), lerp(9, 7, k), lerp(44, 22, k)], [0, lerp(12, 14, k), -30], 62)],
    [3, 3, .15, 1.9, tower(-.5, .1, 25, 24)],
    [5.1, 17, 6.5, 1, k => { const x = lerp(9.3, 12.2, k); return C([x - 1.6, 1.7, 5.4], [x, 1.75, -.8], 46); }],
    [7, 6, T('s4') - T('s3') + 2.55, 1, k => C([lerp(3.2, -1, k), lerp(3.2, 4, k), 15.4], [0, 2.45, 0], 40)],
    [9, 7, 1.7, 1.75, k => { const a = lerp(-.55, .25, k); return C([Math.sin(a) * 13, lerp(4.4, 6.4, k), Math.cos(a) * 13], [0, 2.3, 0], 42); }],
    [11, 29, 1.0, 1.2, k => C([lerp(-6, 1, k), lerp(2.4, 3.4, k), lerp(23, 25, k)], [0, lerp(3.4, 4.2, k), 0], 46)],
    [13, 30, .25, 1.5, logo]]
  : [
    [0, 1, 1.0, 1, k => C([lerp(3.0, 1.6, k), 1.6, lerp(17, 15.4, k)], [1.7, .7, 0], 46)],
    [3, 8, 2.0, .72, (k, u) => { const h = .1 + .135 * (1 + 99 * ss(2.2, 5, u)), d = lerp(9, 13, ss(.1, .9, k)); return C([1.6 + Math.sin(k * 1.6 - .8) * d, h + 2.2, Math.cos(k * 1.6 - .8) * d], [1.6, h + .1, 0], 44); }],
    [8, 4, .3, 1, key],
    [11, 3, 3.4, .9, k => { const a = lerp(-.35, .15, k); return C([Math.sin(a) * 30, lerp(9, 12, k), Math.cos(a) * 30], [0, 12.4, 0], 46); }],
    [13, 30, .25, 1.5, logo]];
  const L = (X, s, y, z, t, o = {}) => { const a = out(t / .45); if (t > 0) text(X, s, CX, y + (1 - a) * 26, z, { a, font: FD, col: '#f8f3e8', sh: .95, ...o }); };
  const shade = (X, y0, y1, a) => { const g = X.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, 'rgba(3,6,14,0)'); g.addColorStop(.5, `rgba(3,6,14,${a})`); g.addColorStop(1, 'rgba(3,6,14,0)'); X.fillStyle = g; X.fillRect(0, y0, 1080, y1 - y0); };
  const upto = (X, t, a, b, f) => { if (t < a || t > b) return; X.save(); X.globalAlpha *= 1 - ss(b - .25, b, t); f(t - a); X.restore(); };
  const label = (X, s, y, t) => { text(X, s, CX, y, 34, { a: out(t / .5), col: '#e4c687', w: 600, ls: 8 }); };
  const end = (X, t) => upto(X, t, 13, 99, u => { L(X, 'Watch the full video on', 1080, 78, u + .1); text(X, 'WEALTH & PRESTIGE', CX, 1195, 82, { font: FC, w: 700, col: 'gold', a: out((u - .15) / .5), ls: 4 }); rule(X, CX, 1268, 820, out((u - .2) / .8)); });
  function ui(X, t) {
    if (n === 1) {
      upto(X, t, 0, 3, u => { shade(X, 380, 1180, .5); L(X, 'How do billionaires', 600, 104, u + .4); L(X, 'REALLY', 770, 216, u - .25, { col: 'gold' }); L(X, 'get rich?', 945, 150, u - .6); });
      upto(X, t, 7.1, 11, u => { shade(X, 190, 640, .55); label(X, 'BUILT THROUGH', 330, u); text(X, 'OWNERSHIP', CX, 440, 124, { font: FC, w: 700, col: 'gold', a: out((u - .1) / .6), ls: 8 }); rule(X, CX, 530, 760, out((u - .3) / 1)); });
      upto(X, t, 11.1, 13, u => { shade(X, 220, 860, .8); L(X, 'Discover how', 400, 112, u + .1); L(X, 'billionaire wealth', 535, 122, u - .1, { col: 'gold' }); L(X, 'works.', 670, 122, u - .25, { col: 'gold' }); });
    } else {
      upto(X, t, 0, 3, u => { shade(X, 220, 960, .72); L(X, 'What if you made', 380, 112, u + .4); L(X, '$100,000', 555, 226, u - .1, { col: 'gold' }); L(X, 'EVERY DAY?', 745, 146, u - .6); });
      upto(X, t, 3.1, 8, u => { shade(X, 170, 900, .7); const k = ss(.2, 3.7, u); label(X, 'TO REACH $1 BILLION', 290, u); text(X, (27.4 * k).toFixed(1) + ' years', CX, 440, 200, { font: FD, col: 'gold', a: out(u / .4), sh: .95 }); text(X, money(1e9 * k), CX, 600, 76, { a: out((u - .2) / .5), w: 600, col: '#f8f3e8' }); text(X, `Day ${Math.round(1e4 * k).toLocaleString('en-US')}`, CX, 690, 46, { a: out((u - .2) / .5), w: 500, col: '#cfd6e6' }); text(X, 'Saving every dollar. No taxes, no spending.', CX, 780, 34, { a: out((u - .8) / .5) * .85, w: 500, col: '#cfd6e6' }); });
      upto(X, t, 8.15, 11, u => { shade(X, 200, 620, .6); label(X, 'THE REAL ADVANTAGE', 320, u); text(X, 'OWNERSHIP', CX, 430, 124, { font: FC, w: 700, col: 'gold', a: out((u - .15) / .6), ls: 8 }); rule(X, CX, 520, 760, out((u - .3) / 1)); });
      upto(X, t, 11.1, 13, u => { shade(X, 220, 860, .85); L(X, 'See how billionaires', 400, 104, u + .1); L(X, 'actually make', 535, 128, u - .1, { col: 'gold' }); L(X, 'money.', 675, 128, u - .25, { col: 'gold' }); });
    }
    end(X, t);
    const c = caps.find(c => t >= c.a && t < c.b); if (c) { X.save(); X.font = '600 60px Inter'; X.textAlign = 'center'; X.textBaseline = 'middle'; const w = Math.max(...c.s.map(s => X.measureText(s).width)), h = c.s.length * 80; X.globalAlpha = clamp((t - c.a) / .12 + .2); X.fillStyle = 'rgba(4,7,15,.72)'; X.beginPath(); X.roundRect(CX - w / 2 - 38, 1440 - h / 2 - 18, w + 76, h + 36, 18); X.fill(); X.fillStyle = '#fbf8f0'; c.s.forEach((s, i) => X.fillText(s, CX, 1442 + (i - (c.s.length - 1) / 2) * 80)); X.restore(); }
  }
  return { cuts: cuts.map(([a, i, u0, r, cam], j) => ({ a, b: cuts[j + 1]?.[0] ?? 15, i, u0, r, cam })), ui };
}
