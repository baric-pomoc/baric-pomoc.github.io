// The two vertical Shorts: which episode moment plays when, re-staged for 9:16, plus their titles. Virtual canvas is 720 x 1280.
// cut: a/b = time in the Short, ep = episode time at a, cam = [from, lookFrom, to, lookTo], cast = [x, z, acts, yaw] per character (null = off screen)
import { V, ss, pop, lerp } from './lib.js';
const F = 40, st = (x, z, act, yaw = 0) => ({ pos: [[-99, x, z]], act: typeof act === 'string' ? [[-99, act]] : act, yaw: [[-99, yaw]] });
const PARTY = { mira: st(-1.02, .5, 'cheer', .1), nib: st(0, 1.15, 'cheer'), pogo: st(.95, .5, 'cheer', -.1), theo: st(-.42, -.5, 'wave2', .05), mallow: st(.55, -.5, 'wave', -.05) };
const PCAM = [[0, 2.35, 8.7], [0, 1.97, 0], [0, 2.3, 8.0], [0, 1.97, 0]];
export function makeShort(n, h) {
  const { prop, hal, burst, text, word, logo, wipe, HEX, SH, X } = h, star = V(.2, 2.08, .1), ex = V(.25, 2.1, .1);
  const raise = (name, p, sc, u, col = 0xfff6dc) => { const o = prop(name); o.position.set(p.x, p.y + Math.sin(u * 2.1) * .05, p.z); o.scale.setScalar(sc); hal(V(p.x, p.y, p.z - .7), col, 3.4, .8); };
  const party = (u, k0, objs) => { prop('box').visible = false; hal(V(0, 1.4, -1.8), 0xfff0b8, 5.5, .8); burst(V(0, 1.9, .2), (u - k0) / 1.7, 2.2); SH.forEach(([c], i) => { const g = prop('r_' + c); const k = pop((u - k0 - .15 - i * .12) / .5); g.visible = objs && k > .01; const a = (i - 2); g.position.set(a * .58, 2.44 - Math.abs(a) * .1 + Math.sin(u * 2 + i) * .04 - (i === 2 ? .36 : 0), -.2); g.scale.setScalar(Math.max(.001, k * (i === 2 ? .42 : i === 1 ? .36 : .44))); g.rotation.y = Math.sin(u * 1.6 + i) * .35; }); };
  const end = (t, a, l1, l2, big) => { const y = 318; [[l1, 0, 58, HEX.purple], [big, .12, 84, i => ['#f0141e', '#1263f5', '#ffb300', '#17b530', '#8a2be2'][i % 5]], [l2, .5, 54, '#ff7a1a']].forEach(([s, d, z, c], i) => { const k = pop((t - a - d) / .45); if (k > .01) i === 1 ? word(s, 360, y + 78, z, c, t - a - d, t) : text(s, 360, y + [0, 0, 156][i], z, c, { sc: k }); }); if (t > a + 1) logo(360, 170, .76, t - a - 1, t); };
  const E = [];
  if (n === 1) {
    E.push({ a: 0, b: 3, ep: 60.9, cam: [[.1, 1.4, 6.2], [.0, 1.2, 0], [.1, 1.5, 5.6], [.02, 1.35, 0]], eyes: [[0, V(.35, .7, -.6)], [6.6, V(.35, 1.6, 0)]], cast: { mira: st(-.62, .3, [[0, 'peek'], [6.7, 'wow']], .75), nib: st(.85, .75, [[0, 'idle'], [6.8, 'cheer']], -.8), theo: null, pogo: null, mallow: null },
      tweak(u) { const k = ss(6.15, 7.2, u), o = prop('star'); o.position.set(.35, 1.0 + k * 1.05, -.95 + k * 1.05); o.scale.setScalar(.95 + k * .3); hal(V(.35, .85 + k * 1.2, -.5 + k * .2), 0xff5a4a, 2 + k * 1.4 + .2 * Math.sin(u * 5), .85); burst(o.position, (u - 6.4) / 1.4, 1.7); } });
    const L = { theo: null, nib: st(.8, .7, 'listen', -.2), pogo: null, mallow: null };
    E.push({ a: 3, b: 6, ep: 65.45, cam: [[.05, 1.6, 6.8], [.02, 1.6, 0], [.05, 1.6, 6.3], [.02, 1.62, 0]], eyes: [[0, 'cam']], cast: { ...L, mira: st(-.4, .3, 'presentR', .1) }, tweak(u) { raise('star', star, 1.12, u); } });
    E.push({ a: 6, b: 7.5, ep: 71.2, cam: [[.05, 1.6, 6.3], [.02, 1.62, 0], [.05, 1.6, 6.0], [.02, 1.64, 0]], eyes: [[0, 'cam']], cast: { ...L, mira: st(-.4, .3, 'listen', .1) }, tweak(u) { raise('star', star, 1.12 + .06 * Math.sin((u - 16) * Math.PI * 4), u); } });
    E.push({ a: 7.5, b: 9, ep: 74.92, cam: [[.0, 1.6, 7.0], [.0, 1.65, 0], [.0, 1.6, 6.5], [.0, 1.65, 0]], eyes: [[0, 'cam']], cast: { theo: st(-.45, .35, 'cheer', .1), mira: null, pogo: st(.75, .1, 'cheer', -.15), nib: null, mallow: null }, tweak(u) { raise('star', V(.3, 2.22, .1), .95 * (1 + .2 * pop((u - 19.9) / .5)), u, 0xffd0c0); burst(V(.3, 2.22, .5), (u - 19.95) / 1.4, 2); } });
    E.push({ a: 9, b: 10.5, ep: 80.8, cam: [[.05, 1.5, 6.0], [.05, 1.4, 0], [.05, 1.5, 5.4], [.05, 1.42, 0]], eyes: [[0, ex], [26.9, 'cam']], cast: { theo: st(-.4, .3, 'presentR', .05), pogo: null, mira: null, nib: st(.75, .7, 'cheer', -.3), mallow: null }, tweak(u) { raise('ex_apple', ex, 1.18 * pop((u - 25.8) / .4), u); burst(ex, (u - 25.8) / .9, 1.4); } });
    E.push({ a: 10.5, b: 12, ep: 83.5, cam: [[.05, 1.5, 6.0], [.05, 1.4, 0], [.05, 1.5, 5.4], [.05, 1.42, 0]], eyes: [[0, ex], [29.6, 'cam']], cast: { pogo: st(-.4, .3, 'presentR', .05), theo: null, mira: null, nib: st(.75, .7, 'cheer', -.3), mallow: null }, tweak(u) { raise('ex_truck', ex, .86 * pop((u - 28.5) / .4), u); burst(ex, (u - 28.5) / .9, 1.4); } });
    E.push({ a: 12, b: 15, ep: 228.1, cam: PCAM, eyes: [[0, 'cam']], cast: PARTY, tweak(u) { party(u, 13.1, false); } });
  } else {
    E.push({ a: 0, b: 3, ep: 43.7, cam: [[.2, 1.7, 7.0], [.2, 1.3, 0], [.2, 1.6, 6.0], [.2, 1.35, 0]], eyes: [[0, V(.2, .9, -.55)]], cast: { mira: st(-.75, .35, 'wow', .6), nib: st(1.1, .55, 'wow', -.8), theo: st(-.55, -1.45, 'wow', .25), pogo: st(1.0, -1.35, 'wow', -.3), mallow: null },
      tweak(u) { const k = ss(8.6, 9.6, u); prop('box').userData.glow(.45 + .3 * k * (1 + .25 * Math.sin(u * 5))); hal(V(.2, 1.1, -1.2), 0xfff0b8, 3.2 + 2.2 * k + .25 * Math.sin(u * 5), .9); burst(V(.2, 1.1, -.2), ((u - 8.7) / 1.4) % 1.15, 1.9); } });
    const M = 1.4, c4 = (y, z, x = .1) => [[x, 1.6, z + 1.35], [x, y + .3, 0], [x, 1.55, z + .8], [x, y + .3, 0]];
    E.push({ a: 3, b: 3 + M, ep: 61.3, cam: c4(1.3, 5.2, .05), eyes: [[0, V(.35, 1.7, 0)]], cast: { mira: st(-.75, .35, 'wow', .75), nib: st(.95, .85, 'cheer', -.8), theo: null, pogo: null, mallow: null }, tweak(u) { const k = ss(6.1, 6.9, u), o = prop('star'), p = V(.2, 1.0 + k * 1.05, -.2 + k * .2); o.position.copy(p); o.scale.setScalar(.9 + k * .2); hal(V(p.x, p.y, -.5), 0xff5a4a, 3.2, .85); burst(p, (u - 6.3) / 1.2, 1.7); } });
    E.push({ a: 3 + M, b: 3 + 2 * M, ep: 90.75, cam: c4(1.4, 5.6), eyes: [[0, V(.35, 2.4, .2)]], cast: { pogo: st(.05, .35, 'jumpcatch'), nib: st(-.75, .9, 'up', .2), mira: st(.85, -.2, 'up', -.2), theo: null, mallow: null }, tweak(u) { const o = prop('balloon'); o.position.set(.3, 2.3 + Math.sin(u * 3) * .1, -.1); o.scale.setScalar(.85); hal(V(.25, 2.4, -.6), 0xfff6dc, 3, .7); burst(V(.25, 2.4, .3), (u - 3.95) / 1.1, 1.5); } });
    E.push({ a: 3 + 2 * M, b: 3 + 3 * M, ep: 126.45, cam: c4(1.2, 5.2, .15), eyes: [[0, V(.3, 1.3, 0)]], cast: { theo: st(-.65, .0, 'wow', .6), mira: null, nib: st(1.05, .75, 'cheer', -.7), pogo: null, mallow: null }, tweak(u) { const o = prop('flower'), k = ss(7.4, 8.2, u); o.userData.open(k); o.scale.setScalar(1.3); hal(V(.3, 1.5, -.5), 0xffeaa0, 1.6 + 1.8 * k, .85); burst(V(.3, 1.6, .2), (u - 7.7) / 1.1, 1.6); } });
    E.push({ a: 3 + 3 * M, b: 3 + 4 * M, ep: 157.35, cam: c4(1.2, 4.9), eyes: [[0, 'cam']], cast: { nib: st(-.35, .75, 'cheer', .1), theo: null, mira: null, pogo: st(.95, -.3, 'cheer', -.3), mallow: null }, tweak(u) { const k = ss(6.3, 7.1, u), p = V(.1, lerp(1.0, 1.95, k), .1), o = prop('leaf'); o.position.copy(p); o.scale.setScalar(lerp(.7, 1.12, k)); hal(V(p.x, p.y, -.3), 0xf6ffc0, 2.8, .8); burst(p, (u - 6.5) / 1.1, 1.6); } });
    E.push({ a: 3 + 4 * M, b: 10, ep: 188.9, cam: c4(1.35, 5.3), eyes: [[0, V(.15, 2, .3)]], cast: { mira: st(-.6, .3, 'upPoint', .4), mallow: st(.75, -.3, 'up', -.3), theo: null, pogo: null, nib: null }, tweak(u) { prop('perch').visible = false; const k = ss(5.9, 6.8, u), o = prop('butterfly'); o.position.set(lerp(-.7, .15, k), 2.1 + Math.sin(u * 4) * .1, .1); o.rotation.set(-.1, .25 * Math.sin(u), Math.sin(u * 3) * .12); o.scale.setScalar(.95); hal(V(.15, 2.15, -.5), 0xfff6dc, 3, .7); burst(V(.15, 2.15, .3), (u - 6.4) / 1.1, 1.7); } });
    E.push({ a: 10, b: 15, ep: 228.1, cam: PCAM, eyes: [[0, 'cam']], cast: PARTY, tweak(u) { party(u, 13.1, true); } });
  }
  // covers: frame(-1) stages one still picture per Short
  const RB = ['#f0141e', '#1263f5', '#ffb300', '#17b530', '#8a2be2'];
  const COVER = n === 1 ? { a: -1, b: 0, ep: 75.6, cam: [[0, 1.6, 6.9], [0, 1.38, 0], [0, 1.6, 6.9], [0, 1.38, 0]], eyes: [[0, 'cam']], cast: { mira: st(-.5, .6, 'wow', .12), nib: st(.62, .9, 'wow', -.15), theo: null, pogo: null, mallow: null },
      tweak(u) { const o = prop('star'); o.position.set(.3, 2.0, -.1); o.rotation.set(0, -.12, -.1); o.scale.setScalar(1.3); hal(V(.3, 2.0, -.9), 0xfff0c0, 5, 1); burst(V(.3, 2.0, .3), .45, 2); } }
    : { a: -1, b: 0, ep: 228.1, cam: [[0, 2.3, 8.0], [0, 1.62, 0], [0, 2.3, 8.0], [0, 1.62, 0]], eyes: [[0, 'cam']], cast: PARTY,
      tweak(u) { prop('box').visible = false; hal(V(0, 1.9, -1.8), 0xfff0b8, 6.5, 1); burst(V(0, 2.1, .2), .45, 2.2); [[-1.13, 2.05, .62, .15], [-.6, 2.33, .56, .08], [0, 1.72, .68, 0], [.58, 2.3, .62, -.1], [1.13, 2.08, .62, -.15]].forEach(([x, y, k, z], i) => { const g = prop('r_' + SH[i][0]); g.visible = true; g.position.set(x, y, -.2); g.scale.setScalar(k); g.rotation.set(0, 0, z); }); } };
  const cover = () => { if (n === 1) { word('GUESS', 360, 165, 186, HEX.red, 9, 0); word('THE COLOR!', 360, 312, 106, i => RB[i % 5], 9, 0); text('?', 600, 700, 200, '#ff8a3c', { rot: .12 }); } else { word('FIND ALL', 360, 170, 142, '#ff7a1a', 9, 0); word('5 COLORS!', 360, 310, 120, i => RB[i % 5], 9, 0); } logo(360, 1185, .6, 9, 0); X.save(); X.globalCompositeOperation = 'copy'; X.filter = 'saturate(1.2) contrast(1.05)'; X.drawImage(X.canvas, 0, 0); X.restore(); };
  const W1 = [[3, 0, 'red'], [4.4, 1, 'blue'], [5.8, 2, 'yellow'], [7.2, 3, 'green'], [8.6, 4, 'purple'], [10, 0, null]];
  return { fov: F, cuts: E, at(t) { return t < 0 ? COVER : E.findLast(c => t >= c.a - 1e-6); }, overlay(t) {
    if (t < 0) return cover();
    if (n === 1) {
      if (t >= 3.1 && t < 7.45) { const k = pop((t - 3.1) / .45), z = 1 - ss(7.3, 7.45, t); X.save(); X.globalAlpha = z; text('What color', 360, 145, 98, '#ff8a3c', { sc: k }); text('is this?', 360, 245, 98, '#ff8a3c', { sc: pop((t - 3.35) / .45) }); X.restore(); }
      if (t >= 6 && t < 7.5) for (let i = 0; i < 3; i++) { const x = 360 + (i - 1) * 84, y = 345; X.fillStyle = 'rgba(255,255,255,.85)'; h.dot(x, y, 27); X.fillStyle = '#ff8a3c'; h.dot(x, y, 21 * pop((t - 6 - i * .45) / .3)); }
      if (t >= 7.55 && t < 9) word('RED!', 360, 215, 200, HEX.red, t - 7.55, t);
      if (t >= 12) end(t, 12.05, 'Discover all', 'Watch the full adventure!', 'FIVE colors!');
      wipe(3, HEX.red, 0, t, .22); wipe(9, HEX.red, 0, t, .2); wipe(12, '#ffb56b', 0, t, .24);
    } else {
      if (t < 2.95) { text('Can you find all', 360, 165, 78, HEX.purple, { sc: pop((t + .35) / .45) }); word('FIVE colors?', 360, 262, 98, i => ['#f0141e', '#1263f5', '#ffb300', '#17b530', '#8a2be2'][i % 5], t + .6, t); }
      for (const [a, i, c] of W1) if (c && t >= a && t < a + 1.4) word(c.toUpperCase() + '!', 360, 215, { red: 200, blue: 185, yellow: 145, green: 160, purple: 145 }[c], HEX[c], t - a - .12, t);
      if (t >= 10) end(t, 10.4, 'Can you learn all', 'Watch the full episode!', 'FIVE colors?');
      for (const [a, i, c] of W1) wipe(a, c ? HEX[c] : '#ff8fb0', i, t, .22);
    } } };
}
