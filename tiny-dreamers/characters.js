// The five friends. One shared rig; each design is built exactly once, so they never change look.
import * as THREE from 'three';
import { V, clamp, lerp, ss, mat, flat, mesh, ball, caps, lathe, tube, group, at, blobs } from './lib.js';

const eyeWhite = mat(0xffffff, { roughness: .25, rim: .05 }), black = mat(0x1a1014, { roughness: .2, rim: 0 }), shine = flat(0xffffff);
const mouthIn = flat(0x7a1f2c, { side: THREE.DoubleSide }), tongueM = flat(0xf07d86, { side: THREE.DoubleSide }), lipM = flat(0x6b2a2a, { side: THREE.DoubleSide });

// Point on the head ellipsoid (yaw, pitch in radians), lifted by k.
export const onHead = (h, yaw, pitch, k = 1) => V(Math.sin(yaw) * Math.cos(pitch) * h[0] * k, Math.sin(pitch) * h[1] * k, Math.cos(yaw) * Math.cos(pitch) * h[2] * k);

// Mouth point: sits on whichever is further out, the head or the muzzle ellipsoid {c:[y,z], r:[x,y,z]}.
const onMouth = (h, mz, yaw, pitch, k) => { const p = onHead(h, yaw, pitch, 1); if (mz) { const L = p.length(), d = p.clone().divideScalar(L), [rx, ry, rz] = mz.r, [cy, cz] = mz.c, A = (d.x / rx) ** 2 + (d.y / ry) ** 2 + (d.z / rz) ** 2, B = -(d.y * cy / ry ** 2 + d.z * cz / rz ** 2), C = (cy / ry) ** 2 + (cz / rz) ** 2 - 1, D = B * B - A * C; if (D > 0) p.setLength(Math.max(L, (-B + Math.sqrt(D)) / A)); } return p.multiplyScalar(k); };
function strip(m, n) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 6), 3));
  const ix = []; for (let i = 0; i < n - 1; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 2, i * 2 + 1, i * 2 + 3); g.setIndex(ix);
  const o = new THREE.Mesh(g, m); o.frustumCulled = false; return o; }

export function face(c, head, o) {
  const h = o.head, f = c.face = { eyes: [], brows: [], h, o };
  for (const s of [-1, 1]) {
    const e = group(), r = o.eyeR, p = onHead(h, s * o.eyeYaw, o.eyePitch, .93);
    e.position.copy(p); e.rotation.set(-o.eyePitch * .6, s * o.eyeYaw * .75, 0); e.scale.set(1, 1.18, .62);
    e.add(ball(eyeWhite, 0, 0, 0, r, r, r));
    const gaze = group(), cap = (th, k, m) => { const q = mesh(new THREE.SphereGeometry(r * k, 28, 10, 0, 7, 0, th), m); q.rotation.x = Math.PI / 2; q.castShadow = false; return q; };
    gaze.add(cap(.78, 1.015, o.irisM), cap(.5, 1.03, black));
    const hi = ball(shine, r * .27, r * .32, r * .97, r * .17, r * .17, r * .08, 1), h2 = ball(shine, -r * .24, -r * .26, r * .98, r * .08, r * .08, r * .05, 1); hi.castShadow = h2.castShadow = false;
    e.add(gaze, hi, h2); const hl = [hi, h2];
    const lid = mesh(new THREE.SphereGeometry(r * 1.07, 28, 14, 0, 7, 0, Math.PI / 2), o.lidM); e.add(lid);
    if (o.lashes) for (const a of [.55, .95, 1.3]) { const l = caps(r * .06, r * .32, black); l.position.set(s * Math.sin(a) * r * 1.03, Math.cos(a) * r * 1.0, r * .35); l.rotation.z = -s * a; e.add(l); }
    head.add(e); f.eyes.push({ gaze, lid, s, hl });
    const b = caps(r * .13 * (o.browW || 1), r * 1.0, o.browM); b.castShadow = false; head.add(b); f.brows.push({ b, s });
    const ck = ball(o.cheekM, 0, 0, 0, r * .72, r * .48, r * .16); ck.castShadow = false; ck.position.copy(onHead(h, s * o.cheekYaw, o.cheekPitch, 1.0)); ck.lookAt(ck.position.clone().multiplyScalar(2)); head.add(ck);
  }
  f.inn = strip(mouthIn, 21); f.ton = strip(tongueM, 21); f.lip = strip(lipM, 21); head.add(f.inn, f.ton, f.lip);
}
function setStrip(o, h, mu, fn, k, mz) {
  const a = o.geometry.attributes.position, n = a.count / 2;
  for (let i = 0; i < n; i++) { const u = i / (n - 1) * 2 - 1, [x, t, b] = fn(u);
    for (const [j, y] of [[0, t], [1, b]]) { const p = onMouth(h, mz, x, mu + y, k); a.setXYZ(i * 2 + j, p.x, p.y, p.z); } }
  a.needsUpdate = true;
}
export function poseFace(c, open, smile, blink, gx, gy, brow, t) {
  const f = c.face, { h, o } = f; smile *= 1.75; const w = o.mouthW * (1 - open * .2 + smile * .1), cv = .1 * smile * (o.mouthW / .42);
  const top = u => cv * (u * u - .55), E = u => Math.sqrt(Math.max(0, 1 - u * u));
  const D = (open * .3 + .004) * (o.mouthW / .42) * o.mouthH;
  setStrip(f.inn, h, o.mouthPitch, u => [u * w, top(u) + D * .12 * E(u), top(u) - D * E(u)], o.mk, o.mz);
  setStrip(f.ton, h, o.mouthPitch, u => [u * w * .6, top(u * .6) - D * (.95 - .35 * E(u)), top(u * .6) - D * E(u * .6) * .97], o.mk + .006, o.mz);
  f.ton.visible = open > .15;
  setStrip(f.lip, h, o.mouthPitch, u => { const q = .02 * E(u * .97) + .004; return [u * w * 1.03, top(u) + D * .12 * E(u) + q, top(u) + D * .12 * E(u) - q * .4]; }, o.mk + .008, o.mz);
  for (const e of f.eyes) { e.hl.forEach(q => q.visible = blink < .45); e.gaze.rotation.set(-gy, gx, 0); e.lid.rotation.x = lerp(-.95 + (o.sleepy || 0), 1.45, blink); }
  for (const { b, s } of f.brows) { const p = onHead(h, s * o.eyeYaw * 1.03, o.eyePitch + o.eyeR / h[1] * 1.55 + brow * .1, 1.015); b.position.copy(p); b.rotation.set(-.3, s * o.eyeYaw, Math.PI / 2 + s * (.03 - brow * .07)); }
}

// Generic rig: feet at y=0, faces +z.
function rig(name, o) {
  const c = { name, o, root: group(), body: group(), head: group(), arms: [], legs: [], ears: [], extra: [] };
  c.hip = group(); c.hip.position.y = o.hip; c.root.add(c.hip); c.hip.add(c.body); c.head.position.y = o.neck; c.body.add(c.head);
  for (const s of [-1, 1]) {
    const sh = group(), el = group(), [L1, L2] = o.arm; sh.position.set(s * o.shoulder[0], o.shoulder[1], o.shoulder[2] || 0);
    const u = caps(o.armR, L1, o.sleeveM); u.position.y = -L1 / 2; el.position.y = -L1; const fo = caps(o.armR * .92, L2, o.foreM || o.sleeveM); fo.position.y = -L2 / 2;
    const hand = ball(o.handM, 0, -L2 - o.armR * .9, 0, o.handR, o.handR * 1.05, o.handR * .85), th = ball(o.handM, -s * o.handR * .75, -L2 - o.armR * .55, o.handR * .35, o.handR * .36, o.handR * .5, o.handR * .36, 1);
    el.add(fo, hand, th); if (o.cuffM) { const q = mesh(new THREE.TorusGeometry(o.armR * .92, o.armR * .28, 10, 20), o.cuffM, 0, -L2 - o.armR * .1, 0); q.rotation.x = Math.PI / 2; el.add(q); }
    sh.add(u, el); c.body.add(sh); c.arms.push({ sh, el, s });
    const hp = group(), kn = group(), l = o.leg; hp.position.set(s * o.legX, o.hip, 0);
    const t1 = caps(o.legR * 1.08, l * .4, o.thighM); t1.position.y = -l * .25; kn.position.y = -l * .5; const t2 = caps(o.legR * .85, l * .35, o.shinM); t2.position.y = -l * .22;
    kn.add(t2); const ft = o.foot(s); ft.position.y = -(o.hip - l * .5); kn.add(ft); hp.add(t1, kn); c.root.add(hp); c.legs.push({ hp, kn, ft, s });
  }
  return c;
}
const shoe = (m, sole, k = 1) => () => group(ball(m, 0, .085 * k, .05 * k, .105 * k, .085 * k, .165 * k), ball(sole, 0, .03 * k, .05 * k, .115 * k, .035 * k, .178 * k), ball(sole, 0, .075 * k, .17 * k, .07 * k, .05 * k, .05 * k));

function theo() {
  const skin = mat(0xffcfa8), hood = mat(0xf58a3c), hood2 = mat(0xffe6c4), pants = mat(0x4a5a86), hair = mat(0x6b3a1e, { rim: .5, rimColor: 0xffb070 });
  const o = { hip: .44, leg: .4, legX: .115, legR: .085, neck: .66, shoulder: [.215, .4], arm: [.2, .19], armR: .072, handR: .078, sleeveM: hood, cuffM: hood2, handM: skin, thighM: pants, shinM: pants, foot: shoe(mat(0xfff3e0), mat(0xc96a3a)),
    head: [.375, .355, .345], eyeR: .088, eyeYaw: .37, eyePitch: .08, mouthW: .3, mouthH: 1, mouthPitch: -.4, mk: 1.012, cheekYaw: .72, cheekPitch: -.24, irisM: mat(0x7a4a22, { roughness: .2 }), lidM: skin, browM: hair, cheekM: mat(0xf79c86, { rim: 0 }), browW: 1.25 };
  const c = rig('theo', o), b = c.body, h = c.head;
  b.add(lathe([[0, -.09], [.2, -.07], [.24, .04], [.235, .2], [.2, .38], [.13, .47], [0, .5]], hood));
  const hem = mesh(new THREE.TorusGeometry(.222, .035, 12, 36), hood2, 0, -.045, 0); hem.rotation.x = Math.PI / 2; b.add(hem);
  b.add(ball(hood, 0, .44, -.08, .2, .1, .16), ball(mat(0xe07a30), 0, .12, .2, .13, .075, .05));
  for (const s of [-1, 1]) { const d = tube([[s * .05, .43, .15], [s * .06, .34, .2], [s * .055, .27, .225]], .011, hood2, 10); b.add(d); }
  const pk = mat(0xb98a5e), pk2 = mat(0x8a5f3c); b.add(ball(pk, 0, .22, -.25, .18, .21, .12), ball(pk2, 0, .3, -.33, .13, .09, .06)); for (const s of [-1, 1]) b.add(tube([[s * .15, .45, -.12], [s * .165, .47, .04], [s * .165, .32, .185], [s * .17, .12, .19], [s * .19, .05, -.1]], .024, pk2, 18));
  h.position.y = .5; const H = h.children.length; const sk = group(); sk.position.y = .3; h.add(sk); c.skull = sk;
  h.add(caps(.075, .08, skin)); sk.add(ball(skin, 0, 0, 0, ...o.head), ball(skin, 0, -.13, .05, .27, .2, .26), ball(skin, 0, -.05, .36, .036, .03, .035));
  for (const s of [-1, 1]) sk.add(ball(skin, s * .375, -.02, -.01, .05, .075, .045));
  const R = [], add = (yaw, p, l, w, tz, k = 1.0) => { const q = onHead(o.head, yaw, p, k); R.push([q.x, q.y, q.z, w, l, w * .85, tz]); };
  R.push([0, .1, -.09, .375, .33, .315]);
  for (let i = 0; i < 9; i++) { const y = -1.25 + i * .31; add(y, .78 + .1 * Math.sin(i * 2.3), .14, .085, -y * .7 + .35, 1.05); }
  for (let i = 0; i < 12; i++) { const y = i * .53; add(y, 1.15 + .1 * Math.sin(i * 4), .13, .095, Math.sin(i * 3) * .7, 1.06); }
  for (let i = 0; i < 12; i++) { const y = 1.5 + i * .3; add(y, .15 + .35 * (i % 3), .13, .1, Math.sin(i * 5) * .4, 1.04); }
  add(.2, 1.35, .16, .06, -.5, 1.18); add(-.25, 1.4, .13, .055, .5, 1.16);
  sk.add(mesh(blobs(R, 16), hair)); face(c, sk, o); return c;
}
function mira() {
  const skin = mat(0xb0734a, { rimColor: 0xffc890 }), dress = mat(0xff7fa3), cr = mat(0xfff1dc), hair = mat(0x2b1a1c, { rim: .55, rimColor: 0xc98a9a, roughness: .85 }), tie = mat(0x35c9c0);
  const o = { hip: .4, leg: .37, legX: .1, legR: .072, neck: .6, shoulder: [.18, .39], arm: [.19, .185], armR: .06, handR: .07, sleeveM: cr, foreM: skin, handM: skin, thighM: cr, shinM: cr, foot: shoe(tie, cr, .95),
    head: [.365, .345, .34], eyeR: .093, eyeYaw: .37, eyePitch: .06, mouthW: .29, mouthH: 1, mouthPitch: -.41, mk: 1.012, cheekYaw: .72, cheekPitch: -.24, irisM: mat(0x5a3015, { roughness: .2 }), lidM: skin, browM: hair, cheekM: mat(0xc86a58, { rim: 0 }), lashes: true };
  const c = rig('mira', o), b = c.body, h = c.head;
  b.add(lathe([[0, -.12], [.27, -.13], [.3, -.1], [.25, .06], [.175, .24], [.155, .36], [.11, .44], [0, .47]], dress));
  const hem = mesh(new THREE.TorusGeometry(.292, .026, 12, 40), cr, 0, -.115, 0); hem.rotation.x = Math.PI / 2; b.add(hem);
  const col = mesh(new THREE.TorusGeometry(.115, .042, 12, 32), cr, 0, .415, .01); col.rotation.x = Math.PI / 2; b.add(col);
  for (const y of [.31, .2]) b.add(ball(tie, 0, y, .165 + (.31 - y) * .22, .02, .02, .014, 1));
  for (const s of [-1, 1]) b.add(ball(dress, s * .17, .39, 0, .09, .085, .09));
  h.position.y = .46; const sk = group(); sk.position.y = .3; h.add(sk); c.skull = sk; h.add(caps(.065, .08, skin));
  sk.add(ball(skin, 0, 0, 0, ...o.head), ball(skin, 0, -.12, .05, .265, .2, .255), ball(skin, 0, -.055, .35, .036, .028, .03)); for (const s of [-1, 1]) sk.add(ball(skin, s * .362, -.03, 0, .045, .07, .04), ball(mat(0xffd45e, { roughness: .3 }), s * .385, -.12, .01, .02, .02, .02, 1));
  const R = [[0, .085, -.08, .37, .325, .315]];
  for (let i = 0; i < 11; i++) { const y = -1.3 + i * .26, q = onHead(o.head, y, .86 - .12 * Math.abs(y), 1.02); R.push([q.x, q.y, q.z, .085, .075, .07]); } sk.add(mesh(blobs(R, 16), hair));
  for (const s of [-1, 1]) { const P = [], g = group(); let q = 0; P.push([0, 0, 0, .165, .165, .165]); for (let i = 0; i < 26; i++) { const y = 1 - 2 * (i + .5) / 26, r = Math.sqrt(1 - y * y); q += 2.4; P.push([Math.cos(q) * r * .15, y * .15, Math.sin(q) * r * .15, .058, .058, .058]); }
    g.add(mesh(blobs(P, 10), hair)); g.position.set(s * .31, .33, -.06); const tt = mesh(new THREE.TorusGeometry(.085, .03, 10, 24), tie, s * .22, .245, -.05); tt.rotation.set(Math.PI / 2, s * .8, 0); sk.add(g, tt); c.extra.push({ o: g, s }); }
  face(c, sk, o); return c;
}
function muzzleFace(c, sk, o) { face(c, sk, o); }
function pogo() {
  const fur = mat(0xf2a65a, { rim: .5 }), cr = mat(0xfff0da, { rim: .4 }), pink = mat(0xffa9a4), vest = mat(0x3fb6b2);
  const o = { hip: .3, leg: .26, legX: .13, legR: .095, neck: .5, shoulder: [.19, .33], arm: [.15, .15], armR: .06, handR: .072, sleeveM: fur, handM: cr, thighM: fur, shinM: fur, foot: () => group(ball(cr, 0, .055, .1, .1, .058, .22), ball(pink, 0, .06, .3, .035, .025, .02, 1)),
    head: [.33, .3, .3], eyeR: .087, eyeYaw: .4, eyePitch: .14, mouthW: .3, mouthH: 1.05, mouthPitch: -.38, mk: 1.012, mz: { c: [-.1, .1], r: [.225, .165, .24] }, cheekYaw: .88, cheekPitch: -.2, irisM: mat(0x3c7a4a, { roughness: .2 }), lidM: fur, browM: mat(0xb86a2a), cheekM: mat(0xff9a86, { rim: 0 }) };
  const c = rig('pogo', o), b = c.body, h = c.head;
  b.add(ball(fur, 0, .14, 0, .225, .28, .205), ball(cr, 0, .12, .06, .165, .215, .165), ball(cr, 0, .02, -.22, .1, .1, .1));
  b.add(mesh(blobs([[-.19, .16, .03, .075, .2, .17, .12], [.19, .16, .03, .075, .2, .17, -.12], [0, .18, -.09, .215, .21, .15]], 20), vest));
  h.position.y = .36; const sk = group(); sk.position.y = .25; h.add(sk); c.skull = sk;
  sk.add(ball(fur, 0, 0, 0, ...o.head), ball(cr, 0, -.1, .1, .225, .165, .24), ball(pink, 0, -.005, .335, .042, .03, .028)); sk.add(mesh(blobs([[0, .3, .06, .045, .1, .04, .2], [.05, .29, .04, .04, .08, .04, -.5], [-.05, .28, .05, .035, .07, .04, .7]]), fur));
  const th = mesh(new THREE.BoxGeometry(.05, .05, .02), eyeWhite, 0, -.155, .325); c.teeth = th; sk.add(th); th.rotation.x = .25;
  for (const s of [-1, 1]) { const e1 = group(), e2 = group(); e1.position.set(s * .13, .24, -.03); e1.add(at(caps(.072, .2, fur), 0, .13, 0), at(caps(.043, .17, pink), 0, .13, .04)); e2.position.y = .25; e2.add(at(caps(.07, .2, fur), 0, .11, 0), at(caps(.042, .16, pink), 0, .1, .04)); e1.add(e2); sk.add(e1); c.ears.push({ e1, e2, s }); }
  muzzleFace(c, sk, o); return c;
}
function nib() {
  const fur = mat(0xb9b4c6, { rim: .5 }), cr = mat(0xf7f0f0, { rim: .4 }), pink = mat(0xffb3bd), sc = mat(0xff9d4d);
  const o = { hip: .17, leg: .14, legX: .08, legR: .05, neck: .3, shoulder: [.115, .2], arm: [.09, .09], armR: .035, handR: .043, sleeveM: fur, handM: pink, thighM: fur, shinM: fur, foot: () => ball(pink, 0, .03, .05, .055, .032, .1),
    head: [.235, .215, .215], eyeR: .069, eyeYaw: .4, eyePitch: .1, mouthW: .26, mouthH: 1.1, mouthPitch: -.42, mk: 1.012, mz: { c: [-.065, .085], r: [.145, .11, .165] }, cheekYaw: .85, cheekPitch: -.22, irisM: mat(0x4a3a6a, { roughness: .2 }), lidM: fur, browM: mat(0x7d7890), cheekM: mat(0xffa0a8, { rim: 0 }) };
  const c = rig('nib', o), b = c.body, h = c.head;
  b.add(ball(fur, 0, .08, 0, .145, .175, .13), ball(cr, 0, .07, .035, .105, .135, .11)); const s1 = mesh(new THREE.TorusGeometry(.09, .042, 12, 28), sc, 0, .215, .01); s1.rotation.x = Math.PI / 2; b.add(s1, at(caps(.034, .09, sc), .07, .14, .125, -.2, 0, .25));
  h.position.y = .22; const sk = group(); sk.position.y = .17; h.add(sk); c.skull = sk;
  sk.add(ball(fur, 0, 0, 0, ...o.head), ball(cr, 0, -.065, .085, .145, .11, .165), ball(pink, 0, -.015, .25, .032, .026, .026));
  for (const s of [-1, 1]) { const e = group(); e.position.set(s * .17, .15, -.03); e.add(ball(fur, s * .07, .09, 0, .155, .16, .035), ball(pink, s * .07, .09, .022, .115, .12, .03)); sk.add(e); c.ears.push({ e1: e, s, round: 1 });
    for (const a of [-.12, .1]) { const w = caps(.0035, .13, cr); w.position.set(s * .17, -.05 + a * .15, .2); w.rotation.z = Math.PI / 2 + a * s; w.castShadow = false; sk.add(w); } }
  sk.add(mesh(blobs([[0, .215, .05, .022, .06, .02, .3], [.03, .21, .04, .02, .05, .02, -.5]]), fur));
  const tl = tube([[0, .02, -.1], [.05, -.03, -.26], [.17, .05, -.38], [.2, .22, -.42], [.12, .32, -.4]], .017, pink); b.add(tl); c.tail = tl; face(c, sk, o); return c;
}
function mallow() {
  const wool = mat(0xfff6ea, { rim: .5, roughness: .95 }), skin = mat(0xf6cfae), hoof = mat(0xa9826a), horn = mat(0xe0b98a);
  const o = { hip: .3, leg: .24, legX: .21, legR: .115, neck: .7, shoulder: [.42, .46], arm: [.17, .13], armR: .1, handR: .1, sleeveM: wool, handM: hoof, thighM: wool, shinM: skin, foot: () => ball(hoof, 0, .06, .03, .135, .075, .16),
    head: [.36, .315, .31], eyeR: .078, eyeYaw: .4, eyePitch: .1, mouthW: .3, mouthH: 1, mouthPitch: -.42, mk: 1.012, mz: { c: [-.1, .12], r: [.235, .155, .215] }, cheekYaw: .82, cheekPitch: -.2, irisM: mat(0x4a5f8a, { roughness: .2 }), lidM: mat(0xeec2a0), browM: mat(0xe8d6c0), cheekM: mat(0xffa391, { rim: 0 }), sleepy: .3, browW: 1.4 };
  const c = rig('mallow', o), b = c.body, h = c.head, P = [[0, .26, 0, .43, .41, .38]]; let q = 0;
  for (let i = 0; i < 70; i++) { const y = 1 - 2 * (i + .5) / 70, r = Math.sqrt(1 - y * y); q += 2.39996; const s = .115 + .025 * Math.sin(i * 7); P.push([Math.cos(q) * r * .42, .26 + y * .4, Math.sin(q) * r * .37, s, s, s]); } b.add(mesh(blobs(P, 12), wool));
  h.position.y = .56; const sk = group(); sk.position.y = .27; h.add(sk); c.skull = sk; sk.add(ball(skin, 0, 0, .02, ...o.head), ball(mat(0xfadcc0), 0, -.1, .12, .235, .155, .215), ball(mat(0xe89a8a), 0, -.02, .335, .05, .032, .025));
  const W = [[0, .13, -.1, .37, .27, .29]]; q = 0; for (let i = 0; i < 44; i++) { const y = 1 - 1.25 * (i + .5) / 44, r = Math.sqrt(1 - y * y); q += 2.39996; const x = Math.cos(q) * r, z = Math.sin(q) * r; if (z > .35 && y < .75) continue; W.push([x * .37, .07 + y * .3, -.05 + z * .31, .1, .1, .1]); } for (const x of [-.13, 0, .13]) W.push([x, .29 - Math.abs(x) * .3, .22, .095, .085, .085]);
  sk.add(mesh(blobs(W, 12), wool));
  for (const s of [-1, 1]) { const e = group(ball(skin, s * .13, 0, 0, .15, .062, .04), ball(mat(0xffb3a5), s * .13, -.004, .02, .105, .038, .032)); e.position.set(s * .33, .02, .02); sk.add(e); c.ears.push({ e1: e, s, side: 1 }); const hn = tube([[s * .2, .28, .02], [s * .3, .37, .03], [s * .37, .35, .08], [s * .37, .27, .12]], .04, horn, 16); sk.add(hn); }
  face(c, sk, o); return c;
}
export const makeCast = () => ({ theo: theo(), mira: mira(), pogo: pogo(), nib: nib(), mallow: mallow() });

/* ---------- animation ---------- */
// Pose = {ax: shoulder swing fwd, az: shoulder spread, el: elbow, tilt/turn/nod head, lean, y hop, ...}; [L,R]
const base = () => ({ sx: [0, 0], sz: [.22, .22], el: [.25, .25], hz: [0, 0], turn: 0, nod: 0, tilt: 0, lean: 0, roll: 0, y: 0, sq: 0, lx: [0, 0], kn: [0, 0], smile: 1, brow: 0, open: 0, ear: 0 });
export const ACT = {
  idle(p, t, c) { const s = Math.sin(t * 1.9 + c.ph); p.sq = s * .012; p.tilt = Math.sin(t * .8 + c.ph) * .06; p.turn = Math.sin(t * .55 + c.ph * 2) * .1; p.sx = [s * .05, -s * .05]; p.roll = Math.sin(t * .95 + c.ph) * .025; },
  walk(p, t, c) { const w = t * c.cad, s = Math.sin(w), k = Math.cos(w); p.sx = [s * .6, -s * .6]; p.el = [.55, .55]; p.lx = [-s * .6, s * .6]; p.kn = [Math.max(0, -k) * .8, Math.max(0, k) * .8]; p.y = Math.abs(k) * .035; p.lean = .07; p.roll = s * .05; p.tilt = -s * .04; },
  hop(p, t, c) { const w = (t * c.hopRate) % 1, a = w < .22 ? 0 : (w - .22) / .78; p.y = 4 * a * (1 - a) * c.hopH; p.sq = w < .22 ? -.17 * Math.sin(w / .22 * Math.PI) : .07 * Math.sin(a * Math.PI); const u = 4 * a * (1 - a); p.sx = [-.4 - u * .9, -.4 - u * .9]; p.sz = [.4 + u * .5, .4 + u * .5]; p.lx = [-u * .4, -u * .4]; p.kn = [u * .9, u * .9]; p.ear = a > .5 ? .5 : -.35; p.open = u * .3; p.brow = .6; },
  wave(p, t, c) { ACT.idle(p, t, c); p.sz = [.25, 2.0]; p.sx = [0, -.35]; p.hz = [0, Math.sin(t * 9) * .5]; p.el = [.3, .25]; p.tilt = -.12 + Math.sin(t * 2) * .05; p.y = Math.abs(Math.sin(t * 4.5)) * .03; p.brow = .6; },
  wave2(p, t, c) { ACT.idle(p, t, c); const k = Math.sin(t * 8 + c.ph); p.sz = [1.95, 1.95]; p.hz = [-k * .45, k * .45]; p.el = [.2, .2]; p.y = Math.abs(Math.sin(t * 5 + c.ph)) * .07; p.brow = .7; },
  cheer(p, t, c) { const u = Math.abs(Math.sin(t * 5.2 + c.ph * .4)); p.y = u * .2; p.sq = u < .3 ? -.09 * (1 - u / .3) : .03; p.sz = [2.05 + .2 * Math.sin(t * 10), 2.05 - .2 * Math.sin(t * 10)]; p.el = [.35, .35]; p.lx = [-u * .2, -u * .2]; p.kn = [u * .5, u * .5]; p.nod = -.12; p.brow = .8; p.open = .35; p.ear = -.3 * u; },
  point(p, t, c) { ACT.idle(p, t, c); p.sx = [.05, -1.5]; p.sz = [.3, .5]; p.el = [.35, .08]; p.brow = .5; p.lean = .06; },
  pointL(p, t, c) { ACT.idle(p, t, c); p.sx = [-1.5, .05]; p.sz = [.5, .3]; p.el = [.08, .35]; p.brow = .5; p.lean = .06; },
  present(p, t, c) { ACT.idle(p, t, c); p.sx = [-.75, -.2]; p.sz = [1.15, .3]; p.el = [.35, .5]; p.tilt = .1; p.brow = .5; p.hz = [Math.sin(t * 2.4) * .08, 0]; },
  presentR(p, t, c) { ACT.present(p, t, c); for (const k of ['sx', 'sz', 'el', 'hz']) p[k].reverse(); p.tilt = -.1; },
  listen(p, t, c) { ACT.idle(p, t, c); p.sx = [-.15, -.5]; p.sz = [.3, 2.0]; p.el = [.35, 1.95]; p.tilt = -.24 + Math.sin(t * 2.5) * .03; p.turn = .22; p.brow = .9; p.lean = .1; },
  think(p, t, c) { ACT.idle(p, t, c); p.sx = [-.35, -1.0]; p.sz = [.1, .1]; p.el = [1.2, 1.85]; p.tilt = .16; p.nod = -.08; p.brow = .3; p.smile = .5; },
  wow(p, t, c) { ACT.idle(p, t, c); p.sx = [-.9, -.9]; p.sz = [.45, .45]; p.el = [1.5, 1.5]; p.brow = 1; p.open = .42; p.lean = -.04; p.smile = .7; p.y = .02 * Math.abs(Math.sin(t * 6)); },
  peek(p, t, c) { ACT.idle(p, t, c); p.lean = .38; p.nod = -.1; p.sx = [-.6, -.6]; p.el = [.9, .9]; p.brow = .8; p.kn = [.3, .3]; p.lx = [-.15, -.15]; },
  up(p, t, c) { ACT.idle(p, t, c); p.nod = -.42; p.lean = -.06; p.brow = .7; p.open = .16; },
  upPoint(p, t, c) { ACT.up(p, t, c); p.sx = [.05, -2.45]; p.sz = [.3, .35]; p.el = [.3, .08]; },
  jumpcatch(p, t, c) { const w = (t * .75) % 1, a = w < .25 ? 0 : (w - .25) / .75, u = 4 * a * (1 - a); p.y = u * .75; p.sq = w < .25 ? -.22 * Math.sin(w / .25 * Math.PI) : .08 * u; p.sx = [-1.2 - 1.6 * Math.min(1, u * 1.5), -1.2 - 1.6 * Math.min(1, u * 1.5)]; p.sz = [.2, .2]; p.nod = -.45; p.lx = [.4 * u, .1 * u]; p.kn = [.8 * u, .5 * u]; p.ear = a > .5 ? .7 : -.4; p.open = .4 * u; p.brow = .8; },
  giggle(p, t, c) { ACT.idle(p, t, c); p.sx = [-1.05, -1.05]; p.sz = [.12, .12]; p.el = [2.0, 2.0]; p.y = Math.abs(Math.sin(t * 13)) * .018; p.nod = .1; p.sq = Math.sin(t * 13) * .015; p.squint = .72; p.open = .2; },
  hug(p, t, c) { ACT.idle(p, t, c); const k = .5 + .5 * Math.sin(t * 2.6); p.sx = [-1.0, -1.0]; p.sz = [1.15 - k * .85, 1.15 - k * .85]; p.el = [.5 + k * .55, .5 + k * .55]; p.squint = k * .75; p.tilt = Math.sin(t * 1.3) * .14; },
  hush(p, t, c) { ACT.idle(p, t, c); p.sx = [0, -1.3]; p.sz = [.25, .02]; p.el = [.3, 1.75]; p.lean = .12; p.brow = .6; p.nod = .05; },
  dance(p, t, c) { const b = t / .75 * Math.PI, s = Math.sin(b), u = Math.abs(s); p.roll = s * .13; p.y = u * .07; p.tilt = -s * .16; p.sz = [1.0 + s * .7, 1.0 - s * .7]; p.sx = [-.5, -.5]; p.el = [.95, .95]; p.kn = [Math.max(0, s) * .5, Math.max(0, -s) * .5]; p.lx = [-Math.max(0, s) * .3, -Math.max(0, -s) * .3]; p.brow = .5; p.ear = s * .2; },
};
const ARR = ['sx', 'sz', 'el', 'hz', 'lx', 'kn'];
function mix(a, b, k) { const o = {}; for (const q in { ...a, ...b }) o[q] = ARR.includes(q) ? [lerp(a[q][0], b[q][0], k), lerp(a[q][1], b[q][1], k)] : lerp(a[q] || 0, b[q] || 0, k); return o; }
const evalAct = (n, t, c) => { const p = base(); ACT[n](p, t, c); return p; };

// st: {act, prev, k, x, y, z, yaw, talk, look:[yaw,pitch], scale}
export function poseChar(c, t, st) {
  let p = evalAct(st.act, t, c); if (st.k < 1) p = mix(evalAct(st.prev, t, c), p, st.k * st.k * (3 - 2 * st.k));
  if (st.move > 0) { const w = evalAct(c.gait, t, c); p = mix(p, w, st.move); }
  if (st.talk > 0) { p.nod += Math.sin(t * 7) * .04 * st.talkOn; p.sq += st.talk * .012; p.brow += st.talk * .3; }
  c.root.position.set(st.x, (st.y || 0) + p.y, st.z); c.root.rotation.y = st.yaw;
  const sy = 1 + p.sq, sx = 1 - p.sq * .5; c.root.scale.set(sx * c.size, sy * c.size, sx * c.size);
  c.body.rotation.set(p.lean, 0, p.roll);
  c.arms.forEach((a, i) => { a.sh.rotation.set(p.sx[i], 0, a.s * p.sz[i] + a.s * 0); a.el.rotation.set(-p.el[i], 0, p.hz[i]); });
  c.legs.forEach((l, i) => { l.hp.rotation.x = p.lx[i]; l.kn.rotation.x = p.kn[i]; l.ft.rotation.x = -(p.lx[i] + p.kn[i]) * .7; });
  c.head.rotation.set(p.nod - p.lean * .6 + st.look[1] * .6, p.turn + st.look[0] * .6, p.tilt - p.roll);
  const bt = (t + c.ph * 1.7) % 3.7, bl = bt < .16 ? Math.sin(bt / .16 * Math.PI) : 0;
  poseFace(c, clamp(Math.max(p.open, st.talk)), p.smile, Math.max(bl, p.squint || 0), clamp(st.look[0] * .5, -.4, .4), clamp(-st.look[1] * .5 - (p.nod < -.2 ? p.nod * .5 : 0), -.35, .35), p.brow, t);
  if (c.teeth) c.teeth.position.y = -.15;
  c.ears.forEach(e => { const w = Math.sin(t * 2.2 + c.ph + e.s) * .05; if (e.round) e.e1.rotation.set(p.ear * .4, 0, w); else if (e.side) e.e1.rotation.z = -e.s * (.2 + p.ear * .6) + w; else { e.e1.rotation.set(-p.ear * .5, 0, -e.s * (.18 + w)); e.e2.rotation.set(.25 + p.ear * .9 + Math.sin(t * 2.6 + e.s) * .06, 0, -e.s * .25); } });
  c.extra.forEach(e => e.o.rotation.z = Math.sin(t * 5 + e.s) * .03 + p.y * .8 * e.s);
  if (c.tail) c.tail.rotation.y = Math.sin(t * 3) * .25;
}
