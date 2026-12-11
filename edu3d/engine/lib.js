// Shared helpers: deterministic random, smooth noise, easing, low-poly materials and geometry utils.
import * as THREE from 'three';

export function hash(s) {
  let h = 2166136261;
  for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); }
  return h >>> 0;
}
export function rng(seed) {
  let a = (typeof seed === 'string' ? hash(seed) : seed) >>> 0;
  const f = () => {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  f.range = (a0, b0) => a0 + (b0 - a0) * f();
  f.pick = (arr) => arr[Math.floor(f() * arr.length) % arr.length];
  f.int = (a0, b0) => Math.floor(a0 + (b0 - a0 + 1) * f());
  return f;
}

export const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
export const smoother = (t) => { t = clamp(t, 0, 1); return t * t * t * (t * (t * 6 - 15) + 10); };
export const easeInOut = (t) => { t = clamp(t, 0, 1); return -(Math.cos(Math.PI * t) - 1) / 2; };
export const easeOut = (t) => { t = clamp(t, 0, 1); return 1 - Math.pow(1 - t, 3); };
export const easeIn = (t) => { t = clamp(t, 0, 1); return t * t * t; };
export const easeOutExpo = (t) => { t = clamp(t, 0, 1); return t === 1 ? 1 : 1 - Math.pow(2, -10 * t); };
export const easeOutBack = (t) => { t = clamp(t, 0, 1); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };

// --- value noise (2D / 1D), deterministic ----------------------------------
const PERM = new Uint8Array(512);
{ const r = rng('perm'); const p = Array.from({ length: 256 }, (_, i) => i); for (let i = 255; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; } for (let i = 0; i < 512; i++) PERM[i] = p[i & 255]; }
const grad = (h, x, y) => { const a = (h & 7) * Math.PI / 4; return Math.cos(a) * x + Math.sin(a) * y; };
const fade = (t) => t * t * t * (t * (t * 6 - 15) + 10);
export function noise2(x, y) {
  const X = Math.floor(x) & 255, Y = Math.floor(y) & 255; x -= Math.floor(x); y -= Math.floor(y);
  const u = fade(x), v = fade(y);
  const a = PERM[X] + Y, b = PERM[X + 1] + Y;
  return lerp(lerp(grad(PERM[a], x, y), grad(PERM[b], x - 1, y), u), lerp(grad(PERM[a + 1], x, y - 1), grad(PERM[b + 1], x - 1, y - 1), u), v);
}
export function fbm(x, y, oct = 4, lac = 2.0, gain = 0.5) {
  let s = 0, a = 1, f = 1, n = 0;
  for (let i = 0; i < oct; i++) { s += a * noise2(x * f, y * f); n += a; a *= gain; f *= lac; }
  return s / n;
}
export const noise1 = (t, seed = 0) => noise2(t, seed * 17.31 + 0.5);

// --- materials ---------------------------------------------------------------
const matCache = new Map();
export function M(color, o = {}) {
  const key = JSON.stringify([color, o.rough, o.metal, o.emissive, o.ei, o.map && o.map.uuid, o.transparent, o.opacity, o.side, o.flat, o.vc, o.basic, o.fog]);
  let m = matCache.get(key);
  if (m) return m;
  const common = { color, map: o.map || null, transparent: !!o.transparent, opacity: o.opacity ?? 1, side: o.side ?? THREE.FrontSide, vertexColors: !!o.vc, fog: o.fog ?? true };
  if (o.basic) m = new THREE.MeshBasicMaterial(common);
  else m = new THREE.MeshStandardMaterial({
    ...common, roughness: o.rough ?? 0.88, metalness: o.metal ?? 0, flatShading: o.flat ?? true,
    emissive: o.emissive ? new THREE.Color(o.emissive) : new THREE.Color(0), emissiveIntensity: o.ei ?? 1,
  });
  if (o.transparent) m.depthWrite = o.depthWrite ?? false;
  matCache.set(key, m);
  return m;
}

export function mesh(geo, mat, parent, o = {}) {
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = o.cast ?? true; m.receiveShadow = o.receive ?? true;
  if (parent) parent.add(m);
  return m;
}

// jitter vertices of a geometry (faceted "hand-made" low-poly look); keeps shared vertices welded
export function jitter(geo, amt, seed = 'j') {
  const r = rng(seed); const p = geo.attributes.position; const map = new Map();
  for (let i = 0; i < p.count; i++) {
    const k = `${p.getX(i).toFixed(3)},${p.getY(i).toFixed(3)},${p.getZ(i).toFixed(3)}`;
    let d = map.get(k); if (!d) { d = [r.range(-amt, amt), r.range(-amt, amt), r.range(-amt, amt)]; map.set(k, d); }
    p.setXYZ(i, p.getX(i) + d[0], p.getY(i) + d[1], p.getZ(i) + d[2]);
  }
  p.needsUpdate = true; geo.computeVertexNormals();
  return geo;
}

// colour every face of a (non-indexed) geometry with slight random variation of base colour(s)
export function faceColors(geo, colorFn, seed = 'fc') {
  if (geo.index) geo = geo.toNonIndexed();
  const r = rng(seed); const p = geo.attributes.position; const n = p.count;
  const col = new Float32Array(n * 3); const c = new THREE.Color(); const v = new THREE.Vector3();
  for (let i = 0; i < n; i += 3) {
    v.set((p.getX(i) + p.getX(i + 1) + p.getX(i + 2)) / 3, (p.getY(i) + p.getY(i + 1) + p.getY(i + 2)) / 3, (p.getZ(i) + p.getZ(i + 1) + p.getZ(i + 2)) / 3);
    c.set(colorFn(v, r));
    for (let k = 0; k < 3; k++) { col[(i + k) * 3] = c.r; col[(i + k) * 3 + 1] = c.g; col[(i + k) * 3 + 2] = c.b; }
  }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.computeVertexNormals();
  return geo;
}

export function shade(hex, amt) {
  const c = new THREE.Color(hex); const hsl = {}; c.getHSL(hsl);
  c.setHSL(hsl.h, hsl.s, clamp(hsl.l + amt, 0, 1));
  return '#' + c.getHexString();
}
export function mix(a, b, t) { return '#' + new THREE.Color(a).lerp(new THREE.Color(b), t).getHexString(); }
export function vary(hex, r, amt = 0.04) { return shade(hex, (r() - 0.5) * 2 * amt); }

const texCache = new Map();
export function canvasTex(key, w, h, draw, o = {}) {
  let t = texCache.get(key);
  if (t) return t;
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  if (o.repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(o.repeat[0], o.repeat[1]); }
  if (o.nearest) { t.magFilter = THREE.NearestFilter; }
  texCache.set(key, t);
  return t;
}

// Lathe body helper: profile = [[radius, z], ...] along +Z, `seg` radial segments, squash (sx, sy).
export function lathe(profile, seg = 7, sx = 1, sy = 1) {
  const pts = profile.map(([r, z]) => new THREE.Vector2(Math.max(0.001, r), z));
  const g = new THREE.LatheGeometry(pts, seg);
  g.rotateX(Math.PI / 2); // lathe axis Y -> Z
  g.scale(sx, sy, 1);
  g.computeVertexNormals();
  return g;
}
