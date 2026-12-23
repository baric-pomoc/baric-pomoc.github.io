// Shared helpers: maths, materials, simple modelling.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const pop = x => { x = clamp(x); return x === 0 ? 0 : 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2); };
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const U = { time: { value: 0 } };

// Soft "storybook" material: standard shading + fuzzy fresnel rim, optional wind sway.
export function mat(color, o = {}) {
  const { rim = .3, rimColor = 0xfff0d8, sway = 0, ...p } = o;
  const m = new THREE.MeshStandardMaterial({ color, roughness: .72, metalness: 0, ...p });
  const rc = new THREE.Color(rimColor);
  m.onBeforeCompile = s => {
    s.uniforms.uT = U.time;
    s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>',
      `float fr = pow(1.0 - clamp(dot(normalize(normal), normalize(vViewPosition)), 0.0, 1.0), 2.6);
       outgoingLight += (diffuseColor.rgb * .75 + vec3(${rc.r.toFixed(3)},${rc.g.toFixed(3)},${rc.b.toFixed(3)}) * .25) * fr * ${rim.toFixed(3)};
       #include <opaque_fragment>`);
    if (sway) s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uT;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
       #ifdef USE_INSTANCING
       vec3 ip = instanceMatrix[3].xyz;
       #else
       vec3 ip = vec3(0.0);
       #endif
       transformed.x += sin(uT * 1.7 + ip.x * 1.3 + ip.z) * position.y * ${sway.toFixed(3)};`);
  };
  m.customProgramCacheKey = () => `m${rim}_${rimColor}_${sway}`;
  return m;
}
export const glow = (color, k = 1, o = {}) => mat(color, { emissive: color, emissiveIntensity: k, roughness: .35, ...o });
export const flat = (color, o = {}) => new THREE.MeshBasicMaterial({ color, ...o });

export function mesh(g, m, x = 0, y = 0, z = 0, sx = 1, sy = sx, sz = sx) {
  const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.castShadow = o.receiveShadow = true; return o;
}
const S32 = new THREE.SphereGeometry(1, 32, 24), S16 = new THREE.SphereGeometry(1, 16, 12);
export const ball = (m, x, y, z, sx, sy, sz, lo) => mesh(lo ? S16 : S32, m, x, y, z, sx, sy, sz);
export const caps = (r, l, m) => mesh(new THREE.CapsuleGeometry(r, l, 8, 18), m);
export const lathe = (pts, m, seg = 36) => mesh(new THREE.LatheGeometry(new THREE.SplineCurve(pts.map(p => new THREE.Vector2(...p))).getPoints(40), seg), m);
export const tube = (pts, r, m, seg = 24) => mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(...p))), seg, r, 10), m);
export const group = (...c) => { const g = new THREE.Group(); if (c.length) g.add(...c); return g; };
export const at = (o, x, y, z, rx = 0, ry = 0, rz = 0, s) => { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); if (s) o.scale.setScalar(s); return o; };

// Merge many ellipsoids [x,y,z,rx,ry,rz,(tilt)] into one geometry.
export function blobs(list, detail = 14) {
  return mergeGeometries(list.map(b => {
    const g = new THREE.SphereGeometry(1, detail, Math.round(detail * .75));
    const m = new THREE.Matrix4().compose(V(b[0], b[1], b[2]), new THREE.Quaternion().setFromEuler(new THREE.Euler(b[7] || 0, 0, b[6] || 0)), V(b[3], b[4], b[5]));
    return g.applyMatrix4(m);
  }));
}
export function extrude(shape, depth, bevel, m) {
  const g = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 6, curveSegments: 28 });
  g.translate(0, 0, -depth / 2); return mesh(g, m);
}
export function starShape(R = 1, r = .52) {
  const s = new THREE.Shape(), P = []; for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r : R; P.push([Math.cos(a) * q, Math.sin(a) * q]); }
  // rounded corners
  for (let i = 0; i < 10; i++) { const p = P[i], a = P[(i + 9) % 10], b = P[(i + 1) % 10], k = .28;
    const p1 = [lerp(p[0], a[0], k), lerp(p[1], a[1], k)], p2 = [lerp(p[0], b[0], k), lerp(p[1], b[1], k)];
    i ? s.lineTo(...p1) : s.moveTo(...p1); s.quadraticCurveTo(...p, ...p2); }
  s.closePath(); return s;
}
export function leafShape() { const s = new THREE.Shape(); s.moveTo(0, -1); s.bezierCurveTo(.95, -.6, .75, .5, 0, 1.1); s.bezierCurveTo(-.75, .5, -.95, -.6, 0, -1); return s; }
export function wingShape(up) { const s = new THREE.Shape(); s.moveTo(0, 0);
  if (up) { s.bezierCurveTo(.2, .9, 1.1, 1.35, 1.35, .95); s.bezierCurveTo(1.5, .5, .9, 0, 0, 0); }
  else { s.bezierCurveTo(.7, .05, 1.15, -.3, .95, -.75); s.bezierCurveTo(.75, -1.1, .2, -.7, 0, 0); } return s; }
export function radialTex(stops, size = 128) {
  const c = document.createElement('canvas'); c.width = c.height = size; const x = c.getContext('2d'), g = x.createRadialGradient(size / 2, size / 2, 0, size / 2, size / 2, size / 2);
  stops.forEach(([p, col]) => g.addColorStop(p, col)); x.fillStyle = g; x.fillRect(0, 0, size, size); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
