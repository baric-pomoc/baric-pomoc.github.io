// Tiny Dreamers, Episode 1 - timeline, cameras and compositor. window.frame(t) draws the exact frame for time t.
import * as THREE from 'three';
import { V, clamp, lerp, ss, pop, rng, U, mat, flat, ball, group, radialTex, starShape } from './lib.js';
import { makeCast, poseChar, ACT } from './characters.js';
import * as P from './props.js';
const q = new URLSearchParams(location.search), H = +(q.get('h') || 720), W = H * 16 / 9 | 0, FPS = 24;
const VO = await (await fetch('/work/voice.json')).json();
await document.fonts.load('700 40px Fredoka'); await document.fonts.load('600 40px Fredoka');
const R3 = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R3.setPixelRatio(1); R3.setSize(W, H); R3.shadowMap.enabled = true; R3.shadowMap.type = THREE.PCFSoftShadowMap; R3.toneMapping = THREE.NeutralToneMapping; R3.toneMappingExposure = 1.0;
const out = document.getElementById('c'); out.width = W; out.height = H; const X = out.getContext('2d', { willReadFrequently: true });
const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const [farC, farX] = mk(W >> 1, H >> 1), [blC, blX] = mk(W >> 3, H >> 3);

/* ---- scenes ---- */
const near = new THREE.Scene(), far = new THREE.Scene(), lights = [];
for (const s of [near, far]) { const h = new THREE.HemisphereLight(0xdfe6ff, 0xd0b890, 1.7), d = new THREE.DirectionalLight(0xffe2b0, 2.5), r = new THREE.DirectionalLight(0xffc9dd, 1.0); d.position.set(-4, 8, 9); r.position.set(6, 5, -8); s.add(h, d, d.target, r); lights.push({ h, d, r }); s.fog = new THREE.Fog(0xffe9c8, 9, 75); }
const sun = lights[0].d; sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -6, near: 1, far: 30 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; sun.shadow.radius = 5;
const warm = [0x79b85a, 0x8cc46a, 0x5fa86a, 0xf3a9bd, 0xb7cf6a], DEF = { ground: [0x7cbc58, 0xa2cf66], leafCols: warm, hills: [0x9ccf8a, 0xb5d99a, 0x8cc4a0], sky: [0x6fb8f0, 0xbfe3f5, 0xffeccb], sun: [-26, 30, 70], shafts: 1 };
const SETS = {
  wood: { ...DEF, seed: 11, path: 1, trees: [[-4.6, -2.6, 1.05], [4.9, -3, 1.1], [-7.4, -5, 1.3], [7.8, -5.6, 1.3], [-2.4, -7.4, 1.2], [2.9, -8, 1.25], [-6.6, 1, 1.05], [7, .6, 1.05]], bushes: [[-3.3, -2.8, .9], [3.5, -3.4, 1.05], [5.6, -1.6, .8, 0xf3a9bd]], sky: [0x7aaef0, 0xf5cfd8, 0xffe6b8], leafCols: [0x6fb562, 0x86c06a, 0x58a57c, 0xf0a3bb, 0xf5b98a] },
  red: { ...DEF, seed: 23, path: 1, trees: [[-5, -3, 1.1], [4.4, -3.6, 1.15], [7.5, -4, 1.3], [-8, -4.5, 1.3], [0, -8, 1.3], [-7, 1, 1]], bushes: [[-3.4, -2.4, .85], [4, -1.8, .8]], leafCols: [0x6fb562, 0x86c06a, 0x58a57c, 0xa9c969] },
  blue: { ...DEF, seed: 37, trees: [[-6, -3.6, 1.1], [6.4, -3.6, 1.1], [-8.5, -6, 1.3], [8.6, -7, 1.3]], bushes: [[-4.2, -2.6, .9], [4.4, -2.9, .9, 0xf3a9bd]], gap: 14, sky: [0x8fb4f2, 0xffd9d2, 0xffeccb], shafts: 0, nf: 160 },
  yellow: { ...DEF, seed: 41, trees: [[-7.4, -5, 1.1], [7.8, -5.4, 1.2]], bushes: [[-5, -4, .8], [5.4, -4.2, .9]], gap: 18, nf: 300, flowers: [0xffffff, 0xffc2dd, 0xffd9c8], ground: [0x86c45a, 0xaed86c], farTrees: 18, shafts: 0, sky: [0x67b4f2, 0xaedcf7, 0xfff3d4], sun: [14, 34, 80] },
  green: { ...DEF, seed: 53, path: 1, trees: [[1.9, -1.7, 1.35], [-5.4, -3.6, 1.1], [6.6, -4, 1.2], [-8, -6, 1.3], [-2, -8, 1.3], [5.8, .6, 1]], bushes: [[-3.6, -2.7, .9, 0xf3a9bd], [4.6, -2.2, .8, 0xf5b98a]], leafCols: [0xf5b98a, 0xf0a3bb, 0xf3c987, 0xe8a07c], ground: [0xd9c58a, 0xe6d29a], grass: 1500, sky: [0x86b9ee, 0xffdcd0, 0xffeccb] },
  purple: { ...DEF, seed: 67, trees: [[-7.6, -5, 1.15], [7.6, -4.6, 1.2]], bushes: [[-5, -3.6, .9], [5.2, -3.4, .8]], gap: 16, nf: 340, flowers: [0xffffff, 0xffe08a, 0xffc2dd, 0xffb27a], farTrees: 20, shafts: 0, sky: [0x7ab4ee, 0xffd6c4, 0xffe9bf] } };
const built = {}; let cur; const D = (n, o) => (built[n] ||= (() => { const s = P.makeSet(o); near.add(s.near); far.add(s.far); return s; })());
function useSet(n) { D(n, SETS[n]); for (const k in built) built[k].near.visible = built[k].far.visible = k === n; cur = built[n]; }

/* ---- cast, props, sparkles ---- */
const C = makeCast(), NAMES = Object.keys(C), SZ = { theo: 1.08, mira: 1.06, pogo: 1.0, nib: .98, mallow: 1.0 }, HY = { theo: 1.3, mira: 1.22, pogo: 1.0, nib: .56, mallow: 1.12 };
NAMES.forEach((n, i) => { const c = C[n]; c.size = SZ[n]; c.ph = i * 1.37; c.cad = { theo: 8.5, mira: 9, pogo: 9, nib: 15, mallow: 7 }[n]; c.hopRate = 1 / .75; c.hopH = .38; c.gait = n === 'pogo' ? 'hop' : 'walk'; near.add(c.root); });
const PR = {}, prop = (n, f) => PR[n] ||= (() => { const o = group(f()); o.userData = o.children[0].userData; near.add(o); return o; })();
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: radialTex([[0, 'rgba(255,255,255,.95)'], [.35, 'rgba(255,255,255,.4)'], [1, 'rgba(255,255,255,0)']]), transparent: true, depthWrite: false, fog: false })); halo.visible = false; near.add(halo);
const spT = radialTex([[0, 'rgba(255,255,240,1)'], [.18, 'rgba(255,232,150,.95)'], [.45, 'rgba(255,205,90,.3)'], [1, 'rgba(255,200,80,0)']], 64), SP = []; { const r = rng(9); for (let i = 0; i < 80; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: spT, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false })); s.userData = { x: (r() - .5) * 13, y: r() * 4.2, z: 2.5 - r() * 7.5, p: r() * 6.28, v: .1 + r() * .16, s: .05 + r() * .1 }; near.add(s); SP.push(s); } }
const BU = []; for (let i = 0; i < 34; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: spT, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, depthTest: false, fog: false })); s.visible = false; near.add(s); BU.push(s); }
function burst(p, k, r = 1) { if (k <= 0 || k >= 1) return; BU.forEach((s, i) => { const a = i * 2.4, y = 1 - 2 * (i + .5) / 34, q = Math.sqrt(1 - y * y), d = r * (1 - Math.pow(1 - k, 3)) * (.6 + .4 * ((i * 7) % 5) / 4); s.visible = true; s.position.set(p.x + Math.cos(a) * q * d, p.y + y * d - k * k * .3, p.z + Math.sin(a) * q * d * .5 + .3); s.scale.setScalar(.22 * (1 - k)); }); }

/* ---- timeline ---- */
// tracks: pos [[t,x,z]], act [[t,name]], yaw [[t,rad]]. eyes: [[t, target]] ('cam' | prop point | character). shots: [t, camFrom, lookFrom, camTo, lookTo, fov]
const SEG = []; const seg = o => SEG.push(o);
const HOME = { theo: [-1.15, .0], mira: [-.35, .35], pogo: [1.25, .15], nib: [.5, .85], mallow: [2.15, -.35] };
seg({ t: 0, set: 'wood', cast: {}, eyes: [[0, 'cam']], shots: [[0, [-2.6, 3.4, 9.5], [1.4, 3.0, -4], [.9, 1.9, 8.4], [0, 1.9, -3], 38], [8.6, [.9, 1.9, 8.4], [0, 1.9, -3], [0, 1.8, 8.1], [0, 1.9, -3], 38]] });
seg({ t: 15, set: 'wood', cast: {
  theo: { pos: [[0, -4.8, .1], [1.5, -1.5, .3]], act: [[0, 'wave'], [4.2, 'idle'], [8, 'wow'], [10.5, 'idle'], [12, 'giggle'], [15, 'idle'], [18.2, 'wave2']] },
  mira: { pos: [[0, -4.9, .3], [3.6, -4.9, .3], [5.1, -.45, .5]], act: [[0, 'idle'], [4.4, 'wave'], [8.3, 'idle'], [12, 'giggle'], [14.6, 'idle'], [18.2, 'wave2']] },
  pogo: { pos: [[7.2, 5.2, .5], [9, 1.0, .5]], act: [[0, 'idle'], [8.4, 'hop'], [11.2, 'wave'], [13, 'idle'], [18.2, 'cheer']] },
  nib: { pos: [[10.9, 4.8, 1.2], [12.3, .35, 1.1]], act: [[0, 'idle'], [12, 'wave'], [15, 'idle'], [18.2, 'cheer']] },
  mallow: { pos: [[13.6, 5.6, -.2], [15.6, 2.0, .1]], act: [[0, 'idle'], [15.5, 'hug'], [18.2, 'wave']] } },
  eyes: [[0, 'cam']], shots: [[0, [-1.1, 1.5, 5.4], [-1.3, 1.02, 0], [-1.1, 1.35, 4.5], [-1.35, 1.05, 0]], [4.1, [-.9, 1.4, 5.2], [-.8, 1.0, 0], [-.7, 1.3, 4.4], [-.65, 1.0, 0]], [8, [.5, 1.3, 6.2], [.7, .95, 0], [.6, 1.2, 5.3], [.7, .95, 0]], [11.9, [.6, 1.0, 5.9], [.55, .82, 0], [.5, .95, 5.0], [.45, .8, 0]], [15.1, [1.3, 1.3, 5.8], [1.4, .95, 0], [.3, 1.6, 7.6], [.25, 1.0, 0]]] });
const boxP = V(.2, .9, -.55);
seg({ t: 35, set: 'wood', cast: {
  theo: { pos: [[0, -3.9, -.1], [1.5, -2.0, -.1]], act: [[0, 'point'], [3.2, 'wow'], [5, 'idle'], [14, 'cheer'], [16.4, 'idle']], yaw: [[0, .9], [14, .3]] },
  mira: { pos: [[0, -4.2, .5], [1.9, -1.0, .45]], act: [[0, 'idle'], [3, 'presentR'], [6, 'idle'], [9, 'wow'], [13.6, 'cheer'], [16, 'present'], [18.4, 'wave']], yaw: [[0, .8], [16, .15]] },
  pogo: { pos: [[.3, 5.2, .4], [2.1, 1.75, .35]], act: [[0, 'hop'], [3, 'idle'], [9, 'wow'], [13.4, 'hop'], [16.8, 'idle']], yaw: [[0, -.7], [13.4, -.2]] },
  nib: { pos: [[1, 4.6, .9], [4.4, .95, .75]], act: [[0, 'idle'], [5.8, 'pointL'], [9, 'wow'], [14, 'cheer'], [16.5, 'idle']], yaw: [[0, -1.0], [13.8, -.1]] },
  mallow: { pos: [[.6, 6, -.6], [3, 2.55, -.5]], act: [[0, 'idle'], [9, 'wow'], [14, 'cheer'], [16.5, 'idle']], yaw: [[0, -.75], [14, -.25]] } },
  eyes: [[0, boxP], [14, 'cam']], shots: [[0, [.2, 1.9, 7.6], [.2, .8, 0], [.2, 1.6, 6.4], [.25, .85, 0]], [5.7, [.7, 1.25, 4.3], [.35, .72, -.3], [.4, 1.2, 3.6], [.3, .75, -.3]], [8.8, [.2, 1.3, 3.9], [.2, .85, -.5], [.2, 1.2, 3.0], [.2, .9, -.5]], [13.4, [.3, 1.5, 6.2], [.3, .9, 0], [.2, 1.45, 5.8], [.3, .9, 0]], [16.2, [-.7, 1.35, 4.9], [-.7, .95, 0], [-.8, 1.3, 4.3], [-.85, .98, 0]]],
  fx(u) { const b = prop('box', P.wonderBox); b.visible = true; b.position.set(.2, 0, -.55); b.scale.setScalar(.92); const g = ss(7.8, 9.2, u) * (1 - ss(12.8, 14, u)); b.userData.fill([0, 0, 0, 0, 0]); b.userData.glow(.22 + g * .5 * (1 + .25 * Math.sin(u * 5))); hal(V(.2, .9, -1.3), 0xfff0b8, 1.3 + 3.4 * g, .35 + .55 * g); burst(boxP, (u - 8.4) / 1.6, 1.8); burst(boxP, (u - 1.8) / 1.3, 1.2); } });
function hal(p, col, s, o) { halo.visible = o > .01; halo.position.copy(p); halo.scale.setScalar(s); halo.material.color.set(col); halo.material.opacity = o; }

const exPos = (n, sp) => { if (n === sp) return [n === 'nib' ? -.55 : -.72, n === 'nib' ? .85 : .3]; const slots = [[-1.95, -.35], [1.95, -.35], [2.8, -.95], [-2.75, -.95]]; return slots[NAMES.filter(x => x !== sp).indexOf(n)]; };
// Shared 32 s colour-lesson structure. L = object's hero position.
function lesson(o) {
  const S = o.t, hero = o.hero || V(.75, 1.35, .3), hl = [hero.x * .5, 1.02, 0];
  const cast = {}, sp = o.speaker, e1 = o.ex[0], e2 = o.ex[1];
  const HM = { theo: [-1.75, -.25], mira: [-.45, .3], pogo: [1.95, -.05], nib: [1.6, .75], mallow: [2.9, -.6] };
  HM.pogo = [2.15, -.1];
  for (const n of NAMES) { const i = o.cast[n], [hx, hz] = HM[n]; const other = n === 'mira' ? null : 1;
    cast[n] = { pos: [...i.pos, [9.4, ...i.pos[i.pos.length - 1].slice(1)], [9.41, hx, hz], [25.69, hx, hz], [25.7, ...exPos(n, e1[0])], [28.29, ...exPos(n, e1[0])], [28.3, ...exPos(n, e2[0])]], yaw: [...(i.yaw || [[0, 0]]), [9.4, hx > 0 ? -.3 : .3], [25.2, 0]],
      act: [...i.act, ...(other ? [[9.4, 'idle'], [16, n === 'pogo' || n === 'theo' ? 'think' : 'listen']] : [[9.4, 'presentR'], [15.6, 'listen']]), [19.9, n === sp ? 'cheer' : 'wow'], [21.8, 'cheer'], [25.7, n === e1[0] ? 'presentR' : 'idle'], [28.3, n === e2[0] ? 'presentR' : 'idle'], [30.6, 'cheer']] }; }
  const ex = [[25.8, 28.35, ...e1], [28.45, 32.6, ...e2]].map(([a, b, who, name, sc = .8]) => { return { a, b, name, sc, p: V(.5, who === 'nib' ? 1.0 : 1.2, .35), who, x: 0 }; });
  const xs = ex.map((e, i) => [i ? 28.3 : 25.7, [0, 1.4, 4.9], [0, 1.0, 0], [0, 1.35, 4.35], [0, 1.0, 0]]);
  seg({ t: S, set: o.set, cast, color: o.color, word: o.color.toUpperCase(), eyes: [...o.eyes, [9.4, hero], [10.2, 'cam'], [15.9, 'cam'], [19.9, 'cam'], [25.7, ex[0].p], [28.3, ex[1].p], [30.2, 'cam']],
    shots: [...o.shots, [9.4, [hl[0], 1.35, 5.1], hl, [hl[0], 1.3, 4.5], hl], [15.8, [hl[0], 1.3, 4.3], hl, [hl[0], 1.28, 3.75], [hl[0] + .04, 1.08, 0]], [19.8, [.5, 1.5, 6.9], [.45, .98, 0], [.45, 1.4, 6.2], [.45, .98, 0]], ...xs],
    fx(u) { const ob = prop(o.name, o.make); ob.visible = u < 25.7; const lesson = u >= 9.4; ob.rotation.set(0, 0, 0); ob.scale.setScalar(1);
      if (lesson) { const b = u > 19.9 && u < 25.7 ? pop((u - 19.9) / .6) * .3 : 0; ob.position.set(hero.x, hero.y + (o.dy || 0) + Math.sin(u * 2.1) * .05 + b * .9, hero.z); ob.rotation.y = Math.sin(u * 1.3) * .3; ob.scale.setScalar((o.hs || 1) * (1 + b * .4 + (u > 16 && u < 20 ? .05 * Math.sin((u - 16) * Math.PI * 2) : 0))); hal(V(hero.x, hero.y + b, hero.z - .6), 0xfff6dc, 2.3, u < 25.7 ? .75 : 0); if (u > 19.9) burst(V(hero.x, hero.y + .3, .5), (u - 19.95) / 1.5, 1.9); }
      o.fx?.(u, ob);
      for (const e of ex) { const g = prop('ex_' + e.name, () => P.example(e.name)); const k = pop((u - e.a) / .5); g.visible = u > e.a && u < e.b; if (g.visible) { g.position.copy(e.p); g.position.y += Math.sin(u * 2.4) * .04; g.scale.setScalar(Math.max(.001, k * e.sc)); g.rotation.set(.12, Math.sin(u * 1.5) * .4 + (e.name === 'truck' ? -.35 : 0), 0); g.userData.anim?.(u); hal(V(e.p.x, e.p.y, e.p.z - .75), 0xfff6dc, 2.2 * k, .85); burst(e.p, (u - e.a) / .9, 1); } } } });
}
const L0 = (a, b) => [[0, ...a], [b[2] || 2.4, b[0], b[1]]];
lesson({ t: 55, set: 'red', color: 'red', name: 'star', make: P.star, hs: 1.05, speaker: 'theo', ex: [['theo', 'apple', .95], ['pogo', 'truck', .84]],
  cast: { theo: { pos: L0([-3.6, .2], [-1.05, .1, 1.8]), act: [[0, 'point'], [3.6, 'peek'], [7, 'wow']], yaw: [[0, .95]] }, mira: { pos: L0([-4.4, .5], [-1.75, .4, 2]), act: [[0, 'idle'], [3.8, 'idle'], [6.8, 'wow']], yaw: [[0, .8]] }, pogo: { pos: [[0, 4.6, .3], [2.4, 1.75, .25]], act: [[0, 'idle'], [4, 'peek'], [6.8, 'cheer']], yaw: [[0, -.95]] }, nib: { pos: [[0, 4, .8], [3.2, 1.0, .85]], act: [[0, 'idle'], [6.8, 'cheer']], yaw: [[0, -.9]] }, mallow: { pos: [[0, 5.4, -.5], [2.6, 2.6, -.4]], act: [[0, 'idle'], [6.9, 'wow']], yaw: [[0, -.8]] } },
  eyes: [[0, V(.35, .7, -.6)], [6.6, V(.35, 1.4, 0)]], shots: [[0, [.2, 1.8, 7.2], [.3, .9, 0], [.3, 1.5, 6.2], [.35, .85, 0]], [4, [.35, 1.2, 4.9], [.35, .8, -.3], [.35, 1.25, 4.1], [.35, .98, -.3]]],
  fx(u, ob) { const b = prop('bushR', () => P.bush(rng(4), 0x86c06a, 1.15, 420)); b.visible = u < 9.4; b.position.set(.35, 0, -.55); b.rotation.z = Math.sin(u * 14) * .025 * ss(4, 5, u) * (1 - ss(6.8, 7.3, u)); if (u < 9.4) { const k = ss(6.2, 7.3, u); ob.position.set(.35, .62 + k * .95, -.62 + k * .75); ob.rotation.set(0, (1 - k) * 2.5 + Math.sin(u * 1.5) * .2, 0); ob.scale.setScalar(.75 + k * .15); hal(V(.35, .75 + k * .85, -.5 + k * .3), 0xff5a4a, 1.7 + .25 * Math.sin(u * 4) + k * .5, .75); burst(ob.position, (u - 6.4) / 1.4, 1.5); } } });
lesson({ t: 87, set: 'blue', color: 'blue', name: 'balloon', make: P.balloon, hs: 1, dy: .15, speaker: 'pogo', ex: [['theo', 'sky', .95], ['mira', 'ocean', .95]],
  cast: { theo: { pos: L0([-3.8, -.2], [-1.75, -.2, 1.8]), act: [[0, 'idle'], [1.4, 'upPoint'], [4, 'up'], [8, 'giggle']], yaw: [[0, .4]] }, mira: { pos: L0([-3, .4], [-.95, .2, 1.9]), act: [[0, 'up'], [8, 'giggle']], yaw: [[0, .3]] }, pogo: { pos: [[0, 3.4, .4], [2, .55, .35], [3.4, .55, .35], [7.2, 1.0, .35]], act: [[0, 'idle'], [2.2, 'up'], [3.45, 'jumpcatch'], [7.6, 'think']], yaw: [[0, 0]] }, nib: { pos: [[0, -2, 1.1], [1.6, -.15, 1.0]], act: [[0, 'up'], [7.8, 'giggle']], yaw: [[0, .25]] }, mallow: { pos: [[0, 4.4, -.4], [2, 2.25, -.35]], act: [[0, 'upPoint'], [4, 'up'], [8, 'giggle']], yaw: [[0, -.4]] } },
  eyes: [[0, u => balP(u)], [8, 'pogo']], shots: [[0, [.2, 1.5, 7.8], [.2, 1.75, 0], [.2, 1.4, 7.2], [.2, 1.7, 0]], [3.3, [.5, 1.1, 7.0], [.5, 1.6, 0], [.5, 1.05, 6.6], [.55, 1.6, 0]], [7.7, [.2, 1.4, 7.0], [.3, 1.5, 0], [.2, 1.4, 6.6], [.3, 1.5, 0]]],
  fx(u, ob) { if (u < 9.4) { ob.position.copy(balP(u)); ob.rotation.z = Math.sin(u * 1.6) * .14; } } });
function balP(u) { const j = Math.max(0, Math.sin(clamp((u - 3.45) * .75 % 1.0) * Math.PI)) * (u > 3.45 && u < 7.4 ? .3 : 0); return V(lerp(-3.2, .55, ss(0, 3.2, u)) + ss(3.4, 7.2, u) * .45 + Math.sin(u) * .1, 2.15 + Math.sin(u * 1.5) * .1 + j + ss(7.6, 9.4, u) * .1, .2); }
lesson({ t: 119, set: 'yellow', color: 'yellow', name: 'flower', make: () => P.flower(), hs: 1.18, dy: -1.32, hero: V(.8, 1.2, .3), speaker: 'mallow', ex: [['nib', 'sun', .9], ['pogo', 'banana', 1]],
  cast: { theo: { pos: L0([-4.2, .2], [-1.0, .1, 2.6]), act: [[0, 'idle'], [3, 'point'], [6, 'idle'], [7.4, 'wow']], yaw: [[0, .8]] }, mira: { pos: L0([-3.4, .5], [-1.8, .35, 1.6]), act: [[0, 'wave2'], [2.8, 'idle'], [7.4, 'wow']], yaw: [[0, .5]] }, pogo: { pos: [[0, 3.6, .2], [2.6, 1.6, .1]], act: [[0, 'hop'], [2.8, 'idle'], [7.4, 'wow']], yaw: [[0, -.7]] }, nib: { pos: [[0, 3.2, .9], [3, 1.05, .8]], act: [[0, 'idle'], [7.4, 'cheer']], yaw: [[0, -.7]] }, mallow: { pos: [[0, 4.8, -.4], [2.8, 2.45, -.35]], act: [[0, 'idle'], [6, 'upPoint'], [8.2, 'idle']], yaw: [[0, -.7]] } },
  eyes: [[0, 'cam'], [2.6, V(.3, .8, 0)], [6, V(.3, 2.6, 0)], [7.3, V(.3, 1, 0)]], shots: [[0, [.2, 1.9, 7.8], [.2, 1.1, 0], [.2, 1.6, 6.8], [.25, 1, 0]], [3.2, [.2, 1.3, 5.2], [.25, .85, 0], [.25, 1.25, 4.7], [.3, .85, 0]], [6.2, [.3, 1.4, 4.3], [.3, .9, 0], [.3, 1.35, 3.7], [.3, .9, 0]]],
  fx(u, ob) { const k = ss(7.1, 8.9, u); ob.userData.open(k); if (u < 9.4) { ob.position.set(.3, 0, 0); ob.rotation.z = Math.sin(u * 1.3) * .05 * (1 + k); const b = ss(6.1, 7.4, u); hal(V(.3, 1.15, -.4), 0xffeaa0, 1 + b * 1.8, b * .85); burst(V(.3, 1.1, .1), (u - 7.6) / 1.5, 1.3); beam = b * (1 - ss(9.2, 9.4, u)); } } });
lesson({ t: 151, set: 'green', color: 'green', name: 'leaf', make: P.leaf, hs: 1.12, speaker: 'nib', ex: [['mallow', 'leaves', 1.05], ['mallow', 'grass', 1]],
  cast: { theo: { pos: [[0, -4.6, .1], [3.4, -4.6, .1], [5.2, -1.0, .1]], act: [[0, 'idle'], [5.2, 'think'], [7.4, 'wow']], yaw: [[0, .8]] }, mira: { pos: [[0, -5.2, .4], [3.5, -5.2, .4], [5.6, -1.75, .35]], act: [[0, 'idle'], [7.4, 'wow']], yaw: [[0, .8]] }, pogo: { pos: [[0, 5.4, .3], [3.6, 5.4, .3], [5.6, 1.75, .2]], act: [[0, 'idle'], [7.4, 'cheer']], yaw: [[0, -.8]] }, nib: { pos: [[0, 1.6, .5], [1, .35, .6]], act: [[0, 'wave2'], [2.2, 'pointL'], [6.6, 'cheer'], [8.6, 'presentR']], yaw: [[0, 0]] }, mallow: { pos: [[0, 6, -.5], [3.8, 6, -.5], [5.8, 2.6, -.4]], act: [[0, 'idle'], [7.4, 'wow']], yaw: [[0, -.7]] } },
  eyes: [[0, 'cam'], [4.4, 'nib'], [6.4, V(.35, 1.1, .3)]], shots: [[0, [.1, .95, 4.6], [.2, .7, 0], [.15, .85, 3.9], [.2, .65, 0]], [4.0, [.2, 1.6, 6.8], [.3, .9, 0], [.3, 1.4, 5.4], [.3, .9, 0]]],
  fx(u, ob) { if (u < 9.4) { const k = ss(6.2, 7.3, u), y = lerp(.36, 1.32, k); ob.position.set(-.18 + k * .53, y, .5 - k * .1); ob.rotation.set(0, Math.sin(u * 1.4) * .25, lerp(1.0, .15, k)); ob.scale.setScalar(lerp(.55, .9, k)); hal(V(ob.position.x, y, -.1), 0xf6ffc0, 1.2 + k * .8, .4 + .4 * k); burst(ob.position, (u - 6.4) / 1.4, 1.4); } } });
const flyP = u => { const a = ss(0, 6.6, u), b = ss(5.6, 7.6, u); return V(lerp(lerp(-3.4, 2.0, a), .3, b), lerp(2.12 + Math.sin(u * 1.9) * .2, 1.12, b), .2 + Math.sin(u * 1.1) * .2 * (1 - b)); };
lesson({ t: 183, set: 'purple', color: 'purple', name: 'butterfly', make: P.butterfly, hs: 1.1, speaker: 'mira', ex: [['mallow', 'grapes', 1], ['nib', 'violets', .85]],
  cast: { theo: { pos: [[0, -4.2, .1], [2.8, -3.2, .1], [6.2, -1.95, .1]], act: [[0, 'up'], [2.8, 'point'], [6.4, 'idle']], yaw: [[0, .5], [6, .8]] }, mira: { pos: [[0, -2.7, .4], [2.8, -1.9, .4], [6, -.95, .3]], act: [[0, 'upPoint'], [3, 'up'], [6.4, 'wow']], yaw: [[0, .3], [6, .7]] }, pogo: { pos: [[0, -1.2, .1], [3, -.6, .1], [6.2, 1.65, .1]], act: [[0, 'up'], [6.4, 'idle']], yaw: [[0, .2], [6, -.7]] }, nib: { pos: [[0, -.6, .9], [3, 0, .9], [6, 1.05, .85]], act: [[0, 'up'], [6.4, 'wow']], yaw: [[0, .2], [6, -.7]] }, mallow: { pos: [[0, 1.4, -.4], [3, 1.6, -.4], [6, 2.5, -.4]], act: [[0, 'up'], [5.9, 'hush'], [8.8, 'idle']], yaw: [[0, -.3], [6, -.5]] } },
  eyes: [[0, flyP]], shots: [[0, [-1.0, 1.7, 7.4], [-.9, 1.5, 0], [-.3, 1.6, 7.2], [-.2, 1.48, 0]], [3.1, [-.3, 1.6, 7.0], [-.2, 1.48, 0], [.5, 1.5, 6.4], [.4, 1.3, 0]], [6.2, [.35, 1.4, 4.8], [.35, .98, 0], [.33, 1.35, 4.1], [.33, .98, 0]]],
  fx(u, ob) { const f = prop('perch', () => P.flower(0xfff4e4, { h: .85, center: 0xffb43a })); f.visible = u < 9.4; f.position.set(.3, 0, .1); const land = ss(6.8, 7.8, u) * (u < 9.4 ? 1 : 0); ob.userData.flap(.25 + (.5 + .5 * Math.sin(u * land > .9 || u >= 9.4 ? 4 : 19)) * lerp(1.05, .5, u >= 9.4 ? 1 : land)); if (u < 9.4) { ob.position.copy(flyP(u)); ob.rotation.set(-.15, .3 * Math.sin(u), Math.sin(u * 2) * .15 * (1 - land)); ob.scale.setScalar(.85); burst(ob.position, (u - 7.6) / 1.3, 1); } } });
const LINE = { theo: [-2.3, .1], mira: [-1.2, .5], nib: [1.05, .85], pogo: [1.85, .2], mallow: [2.75, -.35] };
const rev = {}; for (const n of NAMES) rev[n] = { pos: [[0, ...LINE[n]]], act: [[0, 'wow'], [3, 'idle'], [5.2, 'dance'], [12.9, 'cheer'], [15.6, n === 'pogo' ? 'wave' : 'wave2'], [18, n === 'mira' ? 'presentR' : 'wave'], [21, 'wave2']], yaw: [[0, LINE[n][0] > 0 ? -.45 : .45], [2.8, LINE[n][0] > 0 ? -.18 : .18]] };
seg({ t: 215, set: 'wood', cast: rev, eyes: [[0, boxP], [2.8, 'cam']], shots: [[0, [.3, 1.5, 5.6], [.25, .85, -.3], [.25, 1.35, 4.6], [.25, .88, -.3]], [2.9, [.35, 1.6, 7.7], [.35, 1.35, 0], [.35, 1.5, 7.2], [.35, 1.32, 0]], [12.8, [.35, 1.7, 7.4], [.35, 1.4, 0], [.35, 1.6, 7.0], [.35, 1.35, 0]], [15.5, [-.8, 1.4, 5.2], [-.7, 1.05, 0], [-.2, 1.45, 5.9], [-.1, 1.1, 0]], [20.6, [.3, 1.7, 6.6], [.35, 1.2, 0], [.3, 2.1, 8.2], [.3, 1.75, 0]]],
  fx(u) { const b = prop('box', P.wonderBox); b.visible = true; b.position.set(.2, 0, -.55); b.scale.setScalar(.92 * (1 + .02 * Math.sin(u * 8.4))); b.userData.fill([1, 1, 1, 1, 1]); b.userData.glow(.3 + .18 * Math.sin(u * 4)); hal(V(.2, .95, -1.35), 0xfff0b8, 4.2 + .4 * Math.sin(u * 3), .85); burst(boxP, u / 1.6, 2); burst(V(.3, 1.8, 0), (u - 13) / 1.7, 2.6);
    P.SHAPES.forEach(([c], i) => { const o = [P.star, P.balloon, () => P.flower(), P.leaf, P.butterfly][i], g = prop('r_' + c, o), k = pop((u - 5.4 - i * 1.5) / .6), a = (i - 2) * 1.02, hot = Math.max(0, 1 - Math.abs(u - 5.9 - i * 1.5) / .7); g.visible = u > 5.4 + i * 1.5 && u < 15.5; g.position.set(.4 + a, 2.42 - Math.abs(i - 2) * .06 + Math.sin(u * 2 + i) * .05 + hot * .14 - (i === 2 ? .62 : 0), -.1); g.scale.setScalar(Math.max(.001, k * (i === 2 ? .72 : i === 1 ? .62 : .78) * (1 + hot * .35))); g.rotation.y = Math.sin(u * 1.6 + i) * .35; if (c === 'purple') g.userData.flap(.3 + .5 * Math.abs(Math.sin(u * 6))); }); } });
let beam = 0;
const beamM = new THREE.Mesh(new THREE.CylinderGeometry(.25, .95, 7, 32, 1, true), new THREE.MeshBasicMaterial({ color: 0xffe9a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false })); beamM.position.set(.3, 3.4, -.1); near.add(beamM);

/* ---- evaluation ---- */
const pick = (tr, u) => { let i = 0; while (i + 1 < tr.length && tr[i + 1][0] <= u) i++; return i; };
function posAt(tr, u) { if (u <= tr[0][0]) return [tr[0][1], tr[0][2]]; const i = pick(tr, u), a = tr[i], b = tr[i + 1]; if (!b) return [a[1], a[2]]; const k = clamp((u - a[0]) / (b[0] - a[0])), e = lerp(k, k * k * (3 - 2 * k), .6); return [lerp(a[1], b[1], e), lerp(a[2], b[2], e)]; }
const cam = new THREE.PerspectiveCamera(32, 16 / 9, .1, 300), camP = V(), camL = V();
function headOf(s, n, u) { const [x, z] = posAt(s.cast[n].pos, u); return V(x, HY[n], z); }
function target(s, n, u) { const e = s.eyes[pick(s.eyes, u)][1]; if (e === 'cam') return cam.position; if (typeof e === 'string') return e === n ? cam.position : headOf(s, e, u); return typeof e === 'function' ? e(u) : e; }
function castAt(s, t) { const u = t - s.t, f = Math.min(5759, Math.round(t * FPS));
  for (const n of NAMES) { const c = C[n], k = s.cast[n]; c.root.visible = !!k; if (!k) continue; const [x, z] = posAt(k.pos, u), d = .06, [x2, z2] = posAt(k.pos, u + d), [x1, z1] = posAt(k.pos, u - d); let vx = (x2 - x1) / (2 * d), vz = (z2 - z1) / (2 * d), sp = Math.hypot(vx, vz); if (sp > 7 || (s.color && [9.4, 25.7, 28.3].some(c => Math.abs(u - c) < .09))) sp = 0; const mv = ss(.12, .7, sp);
    const yi = k.yaw ? pick(k.yaw, u) : 0, y0 = k.yaw ? lerp(k.yaw[Math.max(0, yi - 1)][1], k.yaw[yi][1], ss(0, .5, u - k.yaw[yi][0])) : -x * .08; let yaw = lerp(y0, clamp(Math.atan2(vx, vz || .001), -1.35, 1.35), mv);
    const i = pick(k.act, u), st = { act: k.act[i][1], prev: k.act[Math.max(0, i - 1)][1], k: clamp((u - k.act[i][0]) / .35), x, z, yaw, move: mv };
    const E = VO.env[n] || [], hold = u >= 9.4 && u < 9.8 && s.color; if (hold) st.k = 1; st.talk = (E[f] || 0) * .85; st.talkOn = clamp(((E[f - 3] || 0) + (E[f + 3] || 0) + (E[f] || 0)) * 1.2);
    let lx = 0, ly = 0; for (let j = 0; j < 5; j++) { const g = target(s, n, Math.max(s.color && u >= 9.4 ? 9.4 : 0, u - j * .07)), hy = HY[n], dx = g.x - x, dz = g.z - z, a = Math.atan2(dx, dz) - yaw; lx += clamp(Math.atan2(Math.sin(a), Math.cos(a)), -.95, .95) / 5; ly += clamp(-Math.atan2(g.y - hy, Math.hypot(dx, dz) + .3), -.7, .5) / 5; } st.look = [lx, ly]; if (THUMB) st.talk = .62;
    poseChar(c, t, st); } }

/* ---- 2D overlay ---- */
const HEX = { red: '#f0141e', blue: '#1263f5', yellow: '#ffcc00', green: '#17b530', purple: '#8a2be2' }, PX = H / 720;
function text(s, x, y, size, fill, o = {}) { X.save(); X.translate(x * PX, y * PX); X.rotate(o.rot || 0); X.scale(o.sc ?? 1, o.sc ?? 1); X.font = `${o.w || 700} ${size * PX}px Fredoka`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.lineJoin = 'round'; X.shadowColor = 'rgba(60,30,70,.45)'; X.shadowBlur = 14 * PX; X.shadowOffsetY = 5 * PX; X.lineWidth = size * (o.sw ?? .24) * PX; X.strokeStyle = o.stroke || '#fff'; X.strokeText(s, 0, 0); X.shadowColor = 'transparent'; X.fillStyle = fill; X.fillText(s, 0, 0); X.save(); X.globalAlpha *= .28; X.fillStyle = '#fff'; X.beginPath(); X.rect(-size * 9 * PX, -size * PX, size * 18 * PX, size * .93 * PX); X.clip(); X.fillText(s, 0, 0); X.restore(); X.restore(); }
function word(s, cx, y, size, col, k, t) { X.font = `700 ${size * PX}px Fredoka`; const gap = size * .05, w = [...s].map(c => X.measureText(c).width / PX + gap); let x = cx - w.reduce((a, b) => a + b, 0) / 2; [...s].forEach((c, i) => { const q = pop((k - i * .07) / .45); if (q > .01 && c !== ' ') text(c, x + w[i] / 2, y + Math.sin(t * 5 + i * .8) * size * .035, size, typeof col === 'function' ? col(i) : col, { sc: q, rot: Math.sin(t * 3 + i) * .04 }); x += w[i]; }); }
function path(shape, x, y, s, k = 1) { const p = new Path2D(), pt = shape.getPoints(18); pt.forEach((q, i) => p[i ? 'lineTo' : 'moveTo']((x + q.x * s) * PX, (y - q.y * s) * PX)); p.closePath(); return p; }
const SH = P.SHAPES.map(([c, f]) => [c, f()]);
function logo(cx, cy, s, k, t) { const cols = ['#ff7a59', '#ffb52e', '#ff6fa3', '#35b8c9', '#a06be8']; const a = clamp(k * 1.6); X.save(); X.globalAlpha = a;
  // moon cradle behind the title
  X.save(); X.translate(cx * PX, (cy - 118 * s) * PX); X.rotate(-.35 + Math.sin(t * 1.5) * .05); X.scale(pop(k * 1.5), pop(k * 1.5)); X.shadowColor = 'rgba(255,220,120,.9)'; X.shadowBlur = 40 * PX; X.fillStyle = '#ffe38a'; X.beginPath(); X.arc(0, 0, 62 * s * PX, .5, Math.PI * 1.72); X.quadraticCurveTo(-34 * s * PX, 4 * s * PX, Math.cos(.5) * 62 * s * PX, Math.sin(.5) * 62 * s * PX); X.fill(); X.restore(); X.restore();
  const st = starShape(1, .5); [[-190, -96, 17], [178, -108, 21], [-262, 10, 12], [268, 0, 14], [66, -140, 13]].forEach(([x, y, r], i) => { const z = pop((k - .5 - i * .1) / .5) * (1 + .18 * Math.sin(t * 5 + i * 2)); if (z > .02) { X.save(); X.shadowColor = '#ffe9a0'; X.shadowBlur = 16 * PX; X.fillStyle = '#fff3b8'; X.fill(path(st, cx + x * s, cy + y * s, r * s * z)); X.restore(); } });
  word('Tiny', cx, cy - 34 * s, 104 * s, i => cols[i % 5], k, t); word('Dreamers', cx, cy + 66 * s, 112 * s, i => cols[(i + 2) % 5], k - .3, t + 1); }
function hud(t) { if (t < 49.5 || t > 215.3) return; const y0 = lerp(-70, 48, ss(49.6, 50.4, t) * (1 - ss(214.6, 215.2, t))), n = SH.length; X.save(); X.fillStyle = 'rgba(255,252,244,.82)'; X.shadowColor = 'rgba(80,50,70,.3)'; X.shadowBlur = 12 * PX; X.beginPath(); X.roundRect((640 - 152) * PX, (y0 - 30) * PX, 304 * PX, 60 * PX, 30 * PX); X.fill(); X.restore();
  SH.forEach(([c, s], i) => { const x = 640 + (i - 2) * 56, k = clamp((t - (55 + i * 32 + 30.6)) / .5); X.fillStyle = '#d5cfdb'; X.fill(path(s, x, y0, 17)); if (k > 0) { const z = 19 * pop(k) * (1 + .5 * Math.sin(k * Math.PI)); X.fillStyle = HEX[c]; X.fill(path(s, x, y0, z)); } }); }
function wipe(b, col, shape, t) { const k = (t - b) / .5; if (Math.abs(k) >= 1) return; const a = Math.abs(k), r = 900 * Math.pow(a, 1.7); X.save(); X.fillStyle = col; const p = new Path2D(); p.rect(0, 0, W, H); if (r > 2) p.addPath(path(shape, 640, 370, r)); X.fill(p, 'evenodd'); if (r > 2) { X.strokeStyle = 'rgba(255,255,255,.9)'; X.lineWidth = 14 * PX; X.lineJoin = 'round'; X.stroke(path(shape, 640, 370, r)); } if (a < .45) { X.fillStyle = `rgba(255,255,255,${1 - a / .45})`; X.fill(path(shape, 640, 370, 90 * (1 - a))); } X.restore(); }
const WP = [[35, '#ffb56b', 0], [55, HEX.red, 0], [87, HEX.blue, 1], [119, HEX.yellow, 2], [151, HEX.green, 3], [183, HEX.purple, 4], [215, '#ff8fb0', 0]];
function overlay(t, s) { const u = t - s.t; hud(t);
  if (t >= 8.9 && t < 15.2) { X.save(); X.globalAlpha = 1 - ss(14.5, 15.1, t); logo(640, 370, 1.15, t - 9.0, t); X.restore(); }
  if (t >= 44 && t < 49) { const a = ss(44, 44.6, t) * (1 - ss(48.2, 48.9, t)); X.save(); X.globalAlpha = a; X.shadowColor = '#ffe48a'; for (const [l, y] of [['Find my five colors,', 566], ['and I will shine again!', 632]]) { text(l, 640, y + Math.sin(t * 2) * 3, 52, '#ff9d2e', { stroke: '#fffbe8' }); } X.restore(); }
  if (s.color) { if (u >= 15.9 && u < 20) { const k = ss(15.9, 16.3, u) * (1 - ss(19.7, 20, u)), z = 1 + .08 * Math.sin((u - 16) * Math.PI * 2); text('?', 1165, 150, 150, '#ff8a3c', { sc: k * z, rot: Math.sin(u * 3) * .1 }); for (let i = 0; i < 4; i++) { const on = clamp((u - 16 - i) / .3); X.save(); X.globalAlpha = k; X.fillStyle = 'rgba(255,255,255,.75)'; X.beginPath(); X.arc((535 + i * 70) * PX, 655 * PX, 25 * PX, 0, 7); X.fill(); X.fillStyle = '#ff8a3c'; X.beginPath(); X.arc((535 + i * 70) * PX, 655 * PX, 20 * PX * pop(on), 0, 7); X.fill(); X.restore(); } }
    if (u >= 20.2 && u < 25.8) { X.save(); X.globalAlpha = 1 - ss(25.3, 25.65, u); word(s.word + '!', 640, 612, 138, HEX[s.color], u - 20.3, t); X.restore(); } }
  if (t >= 220.3 && t < 228) { const i = Math.min(4, Math.floor((t - 220.3) / 1.5)), k = t - 220.3 - i * 1.5; X.save(); X.globalAlpha = 1 - ss(1.38, 1.5, k) * (i < 4 ? 1 : 0); word(SH[i][0].toUpperCase() + '!', 640, 622, 128, HEX[SH[i][0]], k, t); X.restore(); }
  if (t > 235.9) { logo(640, 205, .78, t - 236, t); }
  for (const [b, c, i] of WP) wipe(b, c, SH[i][1], t);
  const fd = Math.max(1 - ss(0, .9, t), ss(239.3, 239.95, t)); if (fd > 0) { X.fillStyle = `rgba(255,248,232,${fd})`; X.fillRect(0, 0, W, H); } }

/* ---- frame ---- */
// Thumbnail: ?thumb=1 stages one hero picture instead of the timeline.
const TH = { theo: [-1.95, .1, 'cheer'], mira: [-.95, .5, 'wave2'], nib: [.02, 1.15, 'cheer'], pogo: [.95, .45, 'cheer'], mallow: [2.05, .05, 'idle'] };
const THUMB = q.get('thumb') && { t: 0, set: 'wood', eyes: [[0, 'cam']], shots: [[0, [0, 1.35, 5.85], [0, 1.43, 0], [0, 1.35, 5.85], [0, 1.43, 0]]], cast: Object.fromEntries(NAMES.map(n => [n, { pos: [[0, TH[n][0], TH[n][1]]], act: [[0, TH[n][2]]], yaw: [[0, -TH[n][0] * .1]] }])),
  fx() { hal(V(0, 1.5, -1.2), 0xfff3c0, 6.5, .8); [[-2.6, 2.0, .8, .25], [-1.42, 2.03, .6, 0], [0, 1.28, .8, 0], [1.5, 2.02, .72, -.2], [2.5, 2.0, .8, -.2]].forEach(([x, y, k, z], i) => { const g = prop('r_' + P.SHAPES[i][0], [P.star, P.balloon, () => P.flower(), P.leaf, P.butterfly][i]); g.visible = true; g.position.set(x, y, i === 2 ? -.2 : .1); g.scale.setScalar(k); g.rotation.set(0, 0, z); if (i === 4) g.userData.flap(.2); }); } };
window.frame = t => {
  let si = 0; while (si + 1 < SEG.length && SEG[si + 1].t <= t + 1e-6) si++; const s = THUMB || SEG[si], u = t - s.t; U.time.value = t; useSet(s.set);
  const sh = s.shots[pick(s.shots, u)], nx = s.shots[pick(s.shots, u) + 1], end = nx ? nx[0] : (SEG[si + 1] ? SEG[si + 1].t : 240) - s.t, k = clamp((u - sh[0]) / (end - sh[0])), e = lerp(k, k * k * (3 - 2 * k), .7);
  camP.set(...sh[1]).lerp(V(...sh[3]), e); camL.set(...sh[2]).lerp(V(...sh[4]), e); cam.position.copy(camP).add(V(Math.sin(t * .5) * .03, Math.sin(t * .7) * .02, 0)); cam.lookAt(camL); cam.fov = sh[5] || 32; cam.updateProjectionMatrix();
  for (const n in PR) PR[n].visible = false; halo.visible = false; BU.forEach(b => b.visible = false); beam = 0;
  s.fx?.(u); castAt(s, t); beamM.visible = beam > 0; beamM.material.opacity = beam * .15;
  const dens = s.set === 'wood' ? 1 : .55; SP.forEach((p, i) => { const d = p.userData; p.visible = i < 80 * dens; p.position.set(d.x + Math.sin(t * .5 + d.p) * .35, (d.y + t * d.v) % 4.4, d.z + Math.cos(t * .4 + d.p) * .25); const y = p.position.y; p.scale.setScalar(d.s * 1.6 * (.55 + .45 * Math.sin(t * 2.6 + d.p * 3)) * ss(0, .4, y) * (1 - ss(3.8, 4.4, y))); });
  cur.clouds.forEach((c, i) => { c.userData.x ??= c.position.x; c.position.x = c.userData.x + t * .12; }); cur.shafts?.forEach((q, i) => q.material.opacity = .13 + .05 * Math.sin(t * .6 + i * 1.7));
  // far layer at half size gives soft depth-of-field for free
  R3.setViewport(0, 0, W >> 1, H >> 1); R3.setScissor(0, 0, W >> 1, H >> 1); R3.setScissorTest(true); R3.setClearColor(0xffe9c8, 1); R3.shadowMap.autoUpdate = false; R3.render(far, cam);
  farX.filter = `blur(${1.6 * PX}px)`; farX.drawImage(R3.domElement, 0, H - (H >> 1), W >> 1, H >> 1, 0, 0, W >> 1, H >> 1); farX.filter = 'none';
  R3.setScissorTest(false); R3.setViewport(0, 0, W, H); R3.setClearColor(0, 0); R3.shadowMap.autoUpdate = true; R3.render(near, cam);
  X.globalCompositeOperation = 'source-over'; X.globalAlpha = 1; X.filter = 'none'; X.imageSmoothingQuality = 'high'; X.drawImage(farC, -6 * PX, -4 * PX, W + 12 * PX, H + 8 * PX); X.drawImage(R3.domElement, 0, 0);
  // bloom + gentle vignette
  blX.globalCompositeOperation = 'copy'; blX.filter = `brightness(.82) contrast(1.9) blur(${3 * PX}px)`; blX.drawImage(out, 0, 0, W >> 3, H >> 3); X.globalCompositeOperation = 'screen'; X.globalAlpha = .26; X.drawImage(blC, 0, 0, W, H); X.globalCompositeOperation = 'source-over'; X.globalAlpha = 1;
  const g = X.createRadialGradient(W / 2, H * .5, H * .55, W / 2, H * .5, H * 1.08); g.addColorStop(0, 'rgba(70,30,60,0)'); g.addColorStop(1, 'rgba(70,30,60,.3)'); X.fillStyle = g; X.fillRect(0, 0, W, H);
  if (THUMB) { const c = ['red', 'blue', 'yellow', 'green', 'purple']; word('LEARN COLORS!', 640, 92, 142, i => HEX[c[(i - (i > 5)) % 5]], 9, 0); X.globalCompositeOperation = 'copy'; X.filter = 'saturate(1.22) contrast(1.06)'; X.drawImage(out, 0, 0); X.filter = 'none'; X.globalCompositeOperation = 'source-over'; return true; }
  overlay(t, s); return true;
};
window.ready = true;
