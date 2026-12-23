// Materials, models and text helpers for the Wealth & Prestige look: black, navy, champagne gold.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
export const V = (x, y, z) => new THREE.Vector3(x, y, z), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }, out = x => 1 - Math.pow(1 - clamp(x), 3);
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const G = 0xd9b872, NAVY = 0x0c1730, U = { t: { value: 0 } };
export const M = {
  gold: new THREE.MeshStandardMaterial({ color: 0xe3bf78, metalness: 1, roughness: .27, envMapIntensity: 1.5 }),
  goldSoft: new THREE.MeshStandardMaterial({ color: 0xc9a765, metalness: 1, roughness: .45, envMapIntensity: 1.3 }),
  navy: new THREE.MeshStandardMaterial({ color: 0x13244a, metalness: .55, roughness: .35 }),
  dark: new THREE.MeshStandardMaterial({ color: 0x0b1224, metalness: .5, roughness: .4 }),
  black: new THREE.MeshStandardMaterial({ color: 0x05070d, metalness: .7, roughness: .22 }),
  glass: new THREE.MeshStandardMaterial({ color: 0x0a1428, metalness: .9, roughness: .06, envMapIntensity: 1.6 }),
  ivory: new THREE.MeshStandardMaterial({ color: 0xe9e3d6, metalness: .05, roughness: .45 }),
  steel: new THREE.MeshStandardMaterial({ color: 0xb8c0cf, metalness: .95, roughness: .3 }),
  wood: new THREE.MeshStandardMaterial({ color: 0x3d2416, metalness: .1, roughness: .5 }),
  leather: new THREE.MeshStandardMaterial({ color: 0x2a1610, metalness: .15, roughness: .42 }),
};
export const lit = (c, k = 1) => new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k) });
export const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .4, metalness: .3, ...o });
export const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = !m.isMeshBasicMaterial; return o; };
export const box = (w, h, d, m, x, y, z, r = 0) => mesh(r ? new RoundedBoxGeometry(w, h, d, 3, r) : new THREE.BoxGeometry(w, h, d), m, x, y, z);
export const cyl = (a, b, h, m, x, y, z, n = 40) => mesh(new THREE.CylinderGeometry(a, b, h, n), m, x, y, z);
export const sph = (r, m, x, y, z, n = 32) => mesh(new THREE.SphereGeometry(r, n, n * .7 | 0), m, x, y, z);
export const grp = (...c) => { const g = new THREE.Group(); if (c.length) g.add(...c); return g; };
export const lathe = (p, m, n = 48) => mesh(new THREE.LatheGeometry(p.map(q => new THREE.Vector2(...q)), n), m);
export const tube = (p, r, m, n = 80) => mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map(q => V(...q))), n, r, 8), m);
export function glowTex(a = 'rgba(255,226,160,1)', b = 'rgba(217,184,114,.28)') { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, a); g.addColorStop(.3, b); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); }
export const GT = glowTex(), BT = glowTex('rgba(150,185,255,.9)', 'rgba(70,110,210,.25)');
export const glow = (s, o = 1, blue) => { const q = new THREE.Sprite(new THREE.SpriteMaterial({ map: blue ? BT : GT, blending: THREE.AdditiveBlending, transparent: true, opacity: o, depthWrite: false, fog: false })); q.scale.setScalar(s); return q; };
// Night buildings: windows are computed in the shader so every building differs.
const CITY = new THREE.ShaderMaterial({ uniforms: { t: U.t, fogC: { value: new THREE.Color(0x0a1224) }, fd: { value: .012 }, lit: { value: .42 } }, vertexShader: `varying vec3 p,n,s;varying float id,dz;void main(){mat4 im=instanceMatrix;s=vec3(length(im[0].xyz),length(im[1].xyz),length(im[2].xyz));p=position*s;n=normal;id=fract(sin(dot(im[3].xz,vec2(12.98,78.2)))*43758.5);vec4 q=modelViewMatrix*im*vec4(position,1.);dz=-q.z;gl_Position=projectionMatrix*q;}`,
  fragmentShader: `varying vec3 p,n,s;varying float id,dz;uniform float t,fd,lit;uniform vec3 fogC;float h(vec3 q){return fract(sin(dot(q,vec3(127.1,311.7,74.7)))*43758.5453);}
  void main(){vec3 base=mix(vec3(.012,.018,.036),vec3(.03,.045,.085),id);vec3 c=base;float y=p.y+s.y*.5;
  if(abs(n.y)<.5){vec2 u=vec2(abs(n.x)>.5?p.z:p.x,y);vec2 sz=vec2(.2+.12*id,.26);vec2 g=u/sz,f=fract(g),i=floor(g);float aa=clamp(fwidth(g.y)*1.0,.02,.5);
  float w=smoothstep(.12-aa*.5,.12+aa*.5,f.x)*smoothstep(.88+aa*.5,.88-aa*.5,f.x)*smoothstep(.22-aa*.5,.22+aa*.5,f.y)*smoothstep(.8+aa*.5,.8-aa*.5,f.y);
  float r=h(vec3(i,id*91.+n.x*3.+n.z*7.)),fl=h(vec3(i.y,id*17.,2.));float on=step(1.-lit*(.55+.6*fl),r);vec3 wc=mix(vec3(1.,.74,.38),vec3(.72,.84,1.),step(.8,h(vec3(id,i.x*.0+id,5.))));float br=.35+.9*h(vec3(i.yx,id));
  float far=smoothstep(.45,1.1,fwidth(g.y));c+=wc*mix(on*w*br,lit*.24,far)*.85;c+=vec3(.05,.08,.15)*(1.-w)*.35*pow(max(0.,1.-y/s.y),2.);float ed=smoothstep(.985,1.,y/s.y);c+=vec3(1.,.78,.42)*ed*step(.55,id)*.9;}
  float fg=1.-exp(-dz*dz*fd*fd);c=mix(c,fogC,fg);gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
  }` });
export function city({ seed = 1, n = 700, R = 90, hole = 0, hmax = 16, inside = () => true, core = 30 } = {}) { const r = rng(seed), L = [], g = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), CITY, n), o = new THREE.Object3D(); let k = 0, tries = 0; while (k < n && tries++ < n * 30) { const x = Math.round((r() - .5) * 2 * R / 3) * 3, z = Math.round((r() - .5) * 2 * R / 3) * 3, d = Math.hypot(x, z); if (d < hole || !inside(x, z) || L.includes(x * 1000 + z)) continue; L.push(x * 1000 + z); const h = (1.6 + Math.pow(r(), 2.6) * hmax * Math.exp(-d * d / (core * core) * .5) * 1.4 + r() * 3), w = 1.5 + r() * 1, dd = 1.5 + r() * 1; o.position.set(x + r() * .4, h / 2, z + r() * .4); o.scale.set(w, h, dd); o.updateMatrix(); g.setMatrixAt(k++, o.matrix); if (h > 9 && r() > .3) { o.position.y = h + h * .06; o.scale.set(w * .6, h * .12, dd * .6); o.updateMatrix(); if (k < n) g.setMatrixAt(k++, o.matrix); } } g.count = k; g.frustumCulled = false; const gd = new THREE.Mesh(new THREE.PlaneGeometry(700, 700), new THREE.MeshBasicMaterial({ color: 0x060b18 })); gd.rotation.x = -Math.PI / 2; gd.position.y = -.02; const w = new THREE.Group(); w.add(g, gd); return w; }
export function sky(a = 0x03060f, b = 0x101d3d, c = 0x4a3a2c, stars = 1) { return new THREE.Mesh(new THREE.SphereGeometry(400, 48, 32), new THREE.ShaderMaterial({ side: 1, depthWrite: false, uniforms: { a: { value: new THREE.Color(a) }, b: { value: new THREE.Color(b) }, c: { value: new THREE.Color(c) }, s: { value: stars } }, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 p;uniform vec3 a,b,c;uniform float s;float h(vec3 q){return fract(sin(dot(q,vec3(127.1,311.7,74.7)))*43758.5453);}void main(){float y=p.y;vec3 k=mix(c,b,smoothstep(-.02,.14,y));k=mix(k,a,smoothstep(.1,.6,y));k=mix(k,a*.7,smoothstep(.0,-.07,y));vec3 g=p*130.,i=floor(g);float r=h(i),d=length(fract(g)-.5);k+=vec3(.8,.85,1.)*step(.9965,r)*smoothstep(.32,.0,d)*s*smoothstep(.05,.4,y);gl_FragColor=vec4(k,1.);\n#include <colorspace_fragment>\n}` })); }
// Mirror-polished floor: reflected clone of the set under a translucent dark plane.
export function reflect(g, op = .86, size = 240, col = 0x04070f) { const m = g.clone(true); const map = new Map(), src = [], dst = []; g.traverse(o => src.push(o)); m.traverse(o => { dst.push(o); o.castShadow = o.receiveShadow = false; }); const w = new THREE.Group(); w.add(m); w.scale.y = -1; const f = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ color: col, roughness: .8, metalness: .15, transparent: true, opacity: op })); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; const all = new THREE.Group(); all.add(g, w, f); all.userData.sync = () => src.forEach((s, i) => { const d = dst[i]; d.position.copy(s.position); d.quaternion.copy(s.quaternion); d.scale.copy(s.scale); d.visible = s.visible; }); return all; }
export const coin = (r = .5, h = .1) => { const g = grp(cyl(r, r, h, M.gold, 0, 0, 0, 56)), t = mesh(new THREE.TorusGeometry(r * .93, h * .22, 10, 56), M.gold, 0, h / 2, 0), t2 = t.clone(); t.rotation.x = t2.rotation.x = Math.PI / 2; t2.position.y = -h / 2; g.add(t, t2, box(r * .16, h * 1.25, r * .95, M.goldSoft, 0, 0, 0, .01)); return g; };
/* ---- 2D ---- */
export const FD = '"DM Serif Display"', FC = 'Cinzel', FI = 'Inter';
export function goldFill(X, y, s) { const g = X.createLinearGradient(0, y - s * .5, 0, y + s * .5); g.addColorStop(0, '#fbeecb'); g.addColorStop(.45, '#e2c07b'); g.addColorStop(.55, '#c79f58'); g.addColorStop(1, '#f1d9a0'); return g; }
export function text(X, s, x, y, size, o = {}) { const { font = FI, w = 500, col = '#f3efe6', a = 1, al = 'center', ls = 0, sh = .75, sc = 1 } = o; if (a <= .003) return; X.save(); X.globalAlpha *= a; X.translate(x, y); X.scale(sc, sc); X.font = `${font === FD ? 400 : w} ${size}px ${font}`; X.textAlign = al; X.textBaseline = 'middle'; X.letterSpacing = ls + 'px'; X.shadowColor = `rgba(2,4,10,${sh})`; X.shadowBlur = size * .35; X.shadowOffsetY = 2; X.fillStyle = col === 'gold' ? goldFill(X, 0, size) : col; X.fillText(s, ls / 2 * (al === 'center'), 0); X.restore(); }
export const rule = (X, x, y, w, k, a = 1) => { if (k <= 0) return; X.save(); X.globalAlpha *= a; const g = X.createLinearGradient(x - w / 2 * k, 0, x + w / 2 * k, 0); g.addColorStop(0, 'rgba(217,184,114,0)'); g.addColorStop(.5, '#e9cb8a'); g.addColorStop(1, 'rgba(217,184,114,0)'); X.fillStyle = g; X.fillRect(x - w / 2 * k, y - 1.5, w * k, 3); X.restore(); };
export const money = x => '$' + Math.round(x).toLocaleString('en-US');
