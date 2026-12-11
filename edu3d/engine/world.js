// Low-poly natural environments ("biomes"): terrain, sky, water, vegetation, lighting, ambient particles.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { M, mesh, SG, CG, CoG, IG, STYLE, jitter, faceColors, shade, mix, vary, rng, fbm, noise2, smooth, clamp, lerp, canvasTex } from './lib.js';

const TAU = Math.PI * 2;

// ------------------------------------------------------------- palettes ----
export const BIOMES = {
  savanna: { ground: ['#4f9a22', '#4a9420', '#56a226', '#46901e'], sky: ['#6fa8e0', '#dfe9ee'], fog: '#d9e6ea', amp: 2.5, hills: 0.012, trees: ['acacia'], density: 0.25, rocks: 0.3, grass: ['#ffffff', '#f2f7e8', '#e6eedb'], props: ['termite'], far: '#8fb08a', blades: true, sun: 1.0 },
  plains: { ground: ['#4f9a22', '#4a9420', '#56a226', '#46901e'], sky: ['#6fa8e0', '#dfe9ee'], fog: '#d9e6ea', amp: 4, hills: 0.015, trees: ['round', 'pine'], density: 0.35, rocks: 0.3, grass: ['#ffffff', '#f2f7e8', '#e6eedb'], props: ['flowers'], far: '#8fb08a', blades: true, sun: 1.0 },
  forest: { ground: ['#5e9a3c', '#548f35', '#6aa645', '#4c8530'], sky: ['#4b98d8', '#cfe5ee'], fog: '#bcd6cf', amp: 3, hills: 0.02, trees: ['pine', 'round', 'pine2'], density: 1.6, rocks: 0.5, grass: ['#e8f0e0', '#d8e4cf'], blades: true, props: ['bush', 'log', 'mushroom'], far: '#6e9488', sun: 0.95 },
  jungle: { ground: ['#4c8a30', '#3f7d29', '#5a9838', '#376f23'], sky: ['#58a6d8', '#d6ecec'], fog: '#b4d4c0', amp: 3, hills: 0.02, trees: ['jungle', 'palm', 'round'], density: 1.9, rocks: 0.3, grass: ['#e0ecd8', '#cfe0c4'], blades: true, props: ['fern', 'bush'], far: '#5f8f78', sun: 0.95 },
  mountain: { ground: ['#7a9a52', '#6c8a48', '#8a8a7e', '#9a968a'], sky: ['#3a8ad6', '#cfe4f2'], fog: '#d6e6f0', amp: 7, hills: 0.03, trees: ['pine', 'pine2'], density: 0.6, rocks: 1.2, grass: ['#83a85a', '#6a8f45'], props: [], far: '#8ea4b8', sun: 1.05, peaks: true },
  desert: { ground: ['#e7c47c', '#ddb86c', '#efd08e', '#d4ab62'], sky: ['#4f9ee0', '#f3e1bf'], fog: '#f0dcb8', amp: 3, hills: 0.012, dunes: true, trees: ['cactus'], density: 0.18, rocks: 0.35, grass: ['#c9b26a'], props: ['mesa'], far: '#d39a6a', sun: 1.15 },
  arctic: { ground: ['#eef4f8', '#e2ebf2', '#f7fbfd', '#d6e3ee'], sky: ['#5c9fd6', '#e4f0f8'], fog: '#e4eef5', amp: 2, hills: 0.015, trees: [], density: 0, rocks: 0.2, grass: [], props: ['ice'], far: '#c9dbe8', sun: 1.0, water: { level: -0.6, color: '#2f7fb4' } },
  ocean: { ground: ['#e3cf98', '#d8c288'], sky: ['#3d8fdc', '#cfe6f4'], fog: '#cfe4f0', amp: 0, hills: 0, trees: [], density: 0, rocks: 0, grass: [], props: ['island'], far: '#9cc0c8', sun: 1.05, ocean: true, water: { level: 0, color: '#1f86c2' } },
  underwater: { ground: ['#d9c58e', '#cdb67c', '#e2d09c', '#bfa870'], sky: ['#0d5d8f', '#2aa0c8'], fog: '#1f7fa8', amp: 2, hills: 0.03, trees: [], density: 0, rocks: 0.8, grass: [], props: ['coral', 'kelp'], far: '#1f7fa8', sun: 0.8, underwater: true },
  river: { ground: ['#7cbb4a', '#6aab40', '#87c457', '#5f9d38'], sky: ['#4a9be0', '#cbe6f5'], fog: '#d4e9f2', amp: 3, hills: 0.015, trees: ['round', 'pine'], density: 0.5, rocks: 0.6, grass: ['#ffffff', '#eef5e6'], blades: true, props: STYLE.smooth ? ['bush', 'flowers'] : ['bush', 'reeds'], far: '#8fb3a3', sun: 1.0, pond: true, water: { level: -0.35, color: '#3a92b8' } },
};
BIOMES.meadow = BIOMES.plains; BIOMES.prairie = BIOMES.plains; BIOMES.lake = BIOMES.river; BIOMES.ice = BIOMES.arctic;
BIOMES.coast = { ...BIOMES.ocean, props: ['island'], beach: true };

const TIMES = {
  day: { sunEl: 0.95, sunAz: 0.7, sunCol: '#fff4e2', sunI: 2.7, hemiI: 1.15, exp: 1.0 },
  golden: { sunEl: 0.28, sunAz: 0.9, sunCol: '#ffb36b', sunI: 2.4, hemiI: 0.85, exp: 1.0, skyTint: ['#5a86c8', '#ffc58a'], fogTint: '#f2c9a0' },
  night: { sunEl: 0.8, sunAz: -0.6, sunCol: '#9ab8ff', sunI: 0.9, hemiI: 0.45, exp: 1.05, skyTint: ['#0b1834', '#2c3f6b'], fogTint: '#22345a' },
};

// ------------------------------------------------------------- terrain -----
function heightFn(b, seed) {
  const r = rng(seed); const ox = r.range(-500, 500), oz = r.range(-500, 500);
  const flatR = 16;
  return (x, z) => {
    const d = Math.hypot(x, z);
    let h = fbm((x + ox) * b.hills, (z + oz) * b.hills, 4) * b.amp * 2.2;
    if (b.dunes) h = (Math.sin((x + ox) * 0.09 + fbm(x * 0.01, z * 0.01, 2) * 4) * 0.5 + 0.5) * b.amp * 1.4 + fbm((x + ox) * 0.03, (z + oz) * 0.03, 3) * b.amp;
    const fine = fbm(x * 0.15 + ox, z * 0.15 + oz, 2) * 0.18;
    const w = smooth((d - flatR * 0.5) / flatR);
    let out = lerp(fine, h + fine, w);
    if (b.peaks) out += smooth((d - 60) / 90) * (fbm((x + ox) * 0.012, (z + oz) * 0.012, 4) * 0.5 + 0.55) * 75;
    else out += smooth((d - 90) / 80) * Math.max(0, fbm((x + ox) * 0.01, (z + oz) * 0.01, 3) + 0.25) * 30 * (b.ocean ? 0 : 1);
    if (b.pond) { const pd = Math.hypot(x - 7, z + 9); out -= smooth(1 - pd / 9) * 1.6; }
    if (b.underwater) out += Math.sin(x * 0.3) * 0.1;
    return out;
  };
}

function buildTerrain(scene, b, H, seed, size = 420, seg = 150) {
  const g = new THREE.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2);
  const p = g.attributes.position; const r = rng(seed + 't');
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i);
    const d = Math.hypot(x, z);
    const jit = d > 12 ? 0.6 : 0.15; // keep the action area clean, facet the rest
    const nx = x + (d > 3 ? (noise2(x * 0.7, z * 0.7) * jit) : 0), nz = z + (d > 3 ? (noise2(z * 0.7 + 9, x * 0.7) * jit) : 0);
    p.setXYZ(i, nx, H(nx, nz), nz);
  }
  const geo = faceColors(g, (v, rr) => {
    let c = b.ground[Math.floor((noise2(v.x * 0.08, v.z * 0.08) * 0.5 + 0.5) * b.ground.length * 0.999 + rr() * 0.6) % b.ground.length];
    if (b.peaks) { if (v.y > 38 + noise2(v.x * 0.05, v.z * 0.05) * 8) c = '#f4f7fa'; else if (v.y > 14) c = mix('#8c8a80', '#a29e92', rr()); }
    if (b.pond && v.y < -0.5) c = '#b9a777';
    return vary(c, rr, 0.03);
  }, seed + 'tc');
  const m = mesh(geo, M('#ffffff', { vc: true, rough: 0.95 }), scene, { cast: false });
  return m;
}

// ------------------------------------------------------------- vegetation --
function lumpy(R, seed) {
  const g = IG(R, 1); const p = g.attributes.position; const o = (seed.length * 7.3) % 50;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const k = 1 + 0.16 * noise2(x * 1.6 + o, z * 1.6 + y) + 0.07 * noise2(y * 3 + o, x * 3); p.setXYZ(i, x * k, y * k, z * k); }
  return g;
}
// clump of curved, tapered grass blades (vertex colour dark base -> bright tip, normals up so blades light like the ground)
function bladeClump(n = 9, seed = 'gb') {
  const r = rng(seed); const pos = [], col = [], nor = [], idx = []; const base = new THREE.Color('#215f10'), tip = new THREE.Color('#72bd36'), c = new THREE.Color();
  for (let b = 0; b < n; b++) {
    const h = r.range(0.11, 0.24), w = r.range(0.022, 0.034), ry = r() * TAU, lean = r.range(0.1, 0.5), ox = r.range(-0.09, 0.09), oz = r.range(-0.09, 0.09);
    const s = Math.sin(ry), co = Math.cos(ry); const v0 = pos.length / 3; const S = 4;
    for (let k = 0; k <= S; k++) {
      const t = k / S, ww = w * (1 - t * 0.92), y = h * t, f = lean * h * t * t;
      for (const sx of [-1, 1]) { const lx = sx * ww; pos.push(ox + co * lx + s * f, y, oz - s * lx + co * f); c.copy(base).lerp(tip, Math.pow(t, 0.8)); col.push(c.r, c.g, c.b); nor.push(0, 1, 0); }
      if (k < S) { const a = v0 + k * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx);
  g.userData.smoothed = true; return g;
}
function vc(geo, col, r, amt = 0.05) { return faceColors(geo, (v, rr) => vary(col, rr, amt), 'vc' + col + r); }
const TREE_GEOS = {};
function treeGeo(kind) {
  if (TREE_GEOS[kind]) return TREE_GEOS[kind];
  if (kind === 'blades') return (TREE_GEOS[kind] = bladeClump(9, 'blades'));
  const parts = [];
  const add = (geo, col, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1, amt = 0.05, jit = 0) => { geo = geo.index ? geo.toNonIndexed() : geo; if (jit) jitter(geo, jit, kind + parts.length); geo.scale(sx, sy, sz); geo.translate(x, y, z); parts.push(vc(geo, col, kind + parts.length, amt)); };
  switch (kind) {
    case 'pine': add(CG(0.18, 0.28, 1.6, 6), '#7a5232', 0, 0.8); for (let i = 0; i < 3; i++) add(CoG(1.9 - i * 0.5, 2.2, 7), ['#2f7a3c', '#35863f', '#3f9447'][i], 0, 2.2 + i * 1.35, 0, 1, 1, 1, 0.06, 0.08); break;
    case 'pine2': add(CG(0.15, 0.25, 2.0, 6), '#6e4a2c', 0, 1.0); add(CoG(1.5, 5.2, 7), '#2b6e38', 0, 4.4, 0, 1, 1, 1, 0.07, 0.1); break;
    case 'round': add(CG(0.22, 0.32, 2.4, 6), '#7a5232', 0, 1.2); add(IG(1.9, 0), '#4f9e3a', 0, 3.6, 0, 1, 0.9, 1, 0.07, 0.15); add(IG(1.2, 0), '#5aac42', 0.9, 4.4, 0.4, 1, 1, 1, 0.07, 0.1); add(IG(1.1, 0), '#468f34', -0.9, 3.2, -0.3, 1, 1, 1, 0.07, 0.1); break;
    case 'acacia': add(CG(0.12, 0.2, 4.4, 6), '#6b4a2e', 0, 2.2, 0, 1, 1, 1, 0.03); add(CG(2.9, 2.2, 0.35, 10), '#5fbf2a', 0, 4.5, 0, 1, 1, 1, 0.05, 0.1); add(CG(1.7, 1.3, 0.3, 9), '#69c830', 1.0, 4.75, 0.4, 1, 1, 1, 0.05, 0.08); break;
    case 'jungle': add(CG(0.3, 0.55, 7, 6), '#6b4a2e', 0, 3.5); for (let i = 0; i < 4; i++) add(IG(2.0, 0), ['#2f7d2a', '#3a8c30', '#26701f', '#448f34'][i], Math.cos(i * 1.6) * 1.6, 7.2 + (i % 2) * 0.8, Math.sin(i * 1.6) * 1.6, 1.2, 0.6, 1.2, 0.07, 0.2); break;
    case 'palm': add(CG(0.16, 0.24, 5.5, 6), '#9a7a4a', 0, 2.75); for (let i = 0; i < 7; i++) { const leaf = new THREE.BoxGeometry(0.5, 0.08, 3.2); leaf.translate(0, 0, 1.6); leaf.rotateX(0.45); leaf.rotateY(i / 7 * TAU); add(leaf, '#3f9a36', 0, 5.6, 0, 1, 1, 1, 0.06); } break;
    case 'cactus': add(CG(0.32, 0.36, 3.2, 7), '#4f8f3e', 0, 1.6, 0, 1, 1, 1, 0.05); add(CG(0.2, 0.22, 1.2, 6), '#4f8f3e', 0.55, 1.6, 0, 1, 1, 1, 0.05); add(CG(0.2, 0.22, 1.0, 6), '#4f8f3e', 0.75, 2.3, 0); add(CG(0.18, 0.2, 0.9, 6), '#4f8f3e', -0.5, 2.1, 0); break;
    case 'bush': add(IG(0.9, 0), '#4f9a3a', 0, 0.5, 0, 1.3, 0.8, 1.1, 0.08, 0.1); add(IG(0.6, 0), '#5aaa42', 0.6, 0.6, 0.2, 1, 1, 1, 0.08, 0.06); break;
    case 'fern': for (let i = 0; i < 6; i++) { const l = CoG(0.25, 1.6, 3); l.rotateX(Math.PI / 2 - 0.5); l.translate(0, 0.35, 0.8); l.rotateY(i / 6 * TAU); add(l, '#3f9a36', 0, 0, 0, 1, 1, 1, 0.08); } break;
    case 'rock': add(lumpy(1, 'rk'), '#a3a4a6', 0, 0.3, 0, 1.3, 0.7, 1.0, 0.04); break;
    case 'rock_red': add(IG(1, 0), '#b8693e', 0, 0.35, 0, 1.3, 0.8, 1.0, 0.06, 0.18); break;
    case 'grass': for (let i = 0; i < 5; i++) { const bh = 0.2 + (i % 3) * 0.07; const bl = CoG(0.035, bh, 3); bl.translate(0, bh / 2, 0); bl.rotateZ((i - 2) * 0.22); bl.rotateY(i * 1.3); add(bl, '#ffffff', (i - 2) * 0.05, 0, (i % 2) * 0.06, 1, 1, 1, 0.12); } break;
    case 'flowers': for (let i = 0; i < 3; i++) { add(CG(0.015, 0.015, 0.35, 3), '#4f9a3a', i * 0.12, 0.17, (i % 2) * 0.1); add(IG(0.07, 0), ['#ff6f91', '#ffd23f', '#ffffff'][i], i * 0.12, 0.36, (i % 2) * 0.1, 1, 0.6, 1, 0.02); } break;
    case 'termite': add(CoG(0.9, 2.6, 7), '#b5703e', 0, 1.3, 0, 1, 1, 1, 0.06, 0.1); add(CoG(0.4, 1.4, 6), '#a8653a', 0.5, 1.0, 0.2, 1, 1, 1, 0.06); break;
    case 'log': { const l = CG(0.35, 0.4, 4, 7); l.rotateZ(Math.PI / 2); add(l, '#7a5232', 0, 0.35, 0); break; }
    case 'mushroom': add(CG(0.06, 0.08, 0.25, 5), '#f2ead8', 0, 0.12); add(SG(0.18, 6, 3, 0, TAU, 0, Math.PI / 2), '#d8402e', 0, 0.22); break;
    case 'reeds': for (let i = 0; i < 6; i++) { add(CG(0.03, 0.04, 1.6, 3), '#6f8f3a', (i % 3) * 0.15, 0.8, Math.floor(i / 3) * 0.15); add(CG(0.06, 0.06, 0.3, 4), '#6b4a2e', (i % 3) * 0.15, 1.6, Math.floor(i / 3) * 0.15); } break;
    case 'coral': { const cols = ['#ff7a8a', '#ffb347', '#b77cff', '#5ad1c8']; for (let i = 0; i < 5; i++) { add(CG(0.08, 0.14, 0.9 + i * 0.15, 5), cols[i % 4], Math.cos(i * 1.3) * 0.3, 0.45, Math.sin(i * 1.3) * 0.3); add(IG(0.2, 0), cols[i % 4], Math.cos(i * 1.3) * 0.3, 0.95 + i * 0.07, Math.sin(i * 1.3) * 0.3); } add(IG(0.6, 0), '#ff9a6a', 1.0, 0.3, 0.2, 1.2, 0.6, 1, 0.08, 0.08); break; }
    case 'kelp': for (let i = 0; i < 6; i++) add(new THREE.BoxGeometry(0.25, 1.2, 0.05), '#3f8a3a', Math.sin(i) * 0.12, 0.6 + i * 1.15, 0, 1, 1, 1, 0.07); break;
    case 'iceberg': add(IG(4, 0), '#e9f5fb', 0, 1.0, 0, 1.4, 0.9, 1.1, 0.04, 0.8); add(IG(2.5, 0), '#dcefff', 2, 3.0, 0, 1, 1.3, 1, 0.04, 0.5); break;
    case 'floe': add(CG(3, 3.2, 0.6, 7), '#f3f9fc', 0, 0, 0, 1, 1, 0.8, 0.03, 0.4); break;
    case 'mesa': add(CG(9, 12, 14, 8), '#c9703f', 0, 7, 0, 1, 1, 1, 0.06, 1.2); add(CG(9.2, 9.2, 1.2, 8), '#b55f34', 0, 13.5, 0); break;
    case 'island': add(CG(14, 22, 5, 9), '#e3cf98', 0, 0, 0, 1, 1, 1, 0.05, 1.0); add(IG(9, 0), '#4f9a3a', 0, 4, 0, 1.2, 0.5, 1.2, 0.07, 1.0); break;
    default: add(new THREE.BoxGeometry(1, 1, 1), '#ff00ff');
  }
  TREE_GEOS[kind] = mergeGeometries(parts.map(p => { for (const k of Object.keys(p.attributes)) if (!['position', 'normal', 'color'].includes(k)) p.deleteAttribute(k); return p; }));
  return TREE_GEOS[kind];
}

// grass blades: lit like the ground on both faces, and shrunk away near the camera so blades never fill the lens
export const grassUniforms = { grassNear: { value: 1.0 } };
let GRASS_MAT = null;
function grassMaterial() {
  if (GRASS_MAT) return GRASS_MAT;
  const m = new THREE.MeshStandardMaterial({ color: '#ffffff', vertexColors: true, roughness: 0.85, side: THREE.DoubleSide });
  m.onBeforeCompile = (sh) => {
    sh.uniforms.grassNear = grassUniforms.grassNear;
    sh.vertexShader = 'uniform float grassNear;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      vec4 gIp = modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0);
      float gD = distance(gIp.xz, cameraPosition.xz);
      transformed *= mix(0.28, 1.0, smoothstep(grassNear * 0.6, grassNear * 1.6, gD));`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('normal *= faceDirection;', '').replace('normal = normal * faceDirection;', ''));
  };
  return (GRASS_MAT = m);
}

// trees / bushes / rocks: instances right next to the lens shrink away (the camera never ends up inside a bush)
let PROP_MAT = null;
function propMaterial() {
  if (PROP_MAT) return PROP_MAT;
  const m = new THREE.MeshStandardMaterial({ color: '#ffffff', vertexColors: true, roughness: 0.9, flatShading: !STYLE.smooth });
  m.onBeforeCompile = (sh) => {
    sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      vec4 pIp = modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0);
      float pS = length(instanceMatrix[0].xyz);
      transformed *= smoothstep(1.2 + pS * 1.6, 2.4 + pS * 3.2, distance(pIp.xz, cameraPosition.xz));`);
  };
  m.customProgramCacheKey = () => 'propNearCull';
  return (PROP_MAT = m);
}

function scatter(scene, kind, items, o = {}) {
  if (!items.length) return null;
  const geo = treeGeo(kind);
  const im = new THREE.InstancedMesh(geo, kind === 'blades' ? grassMaterial() : propMaterial(), items.length);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), col = new THREE.Color();
  items.forEach((it, i) => {
    q.setFromEuler(new THREE.Euler(it.tilt || 0, it.ry, 0));
    m4.compose(new THREE.Vector3(it.x, it.y, it.z), q, new THREE.Vector3(it.s, it.s * (it.sy || 1), it.s));
    im.setMatrixAt(i, m4);
    col.set(it.col || '#ffffff'); im.setColorAt(i, col);
  });
  im.castShadow = o.cast ?? true; im.receiveShadow = true;
  scene.add(im);
  return im;
}

// --------------------------------------------------------------- sky -------
function skyDome(scene, top, hor, bottom, sunDir, sunCol, night) {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: new THREE.Color(top) }, hor: { value: new THREE.Color(hor) }, bot: { value: new THREE.Color(bottom) }, sunDir: { value: sunDir.clone().normalize() }, sunCol: { value: new THREE.Color(sunCol) }, night: { value: night ? 1 : 0 } },
    vertexShader: 'varying vec3 vDir; void main(){ vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); gl_Position.z = gl_Position.w; }',
    fragmentShader: `varying vec3 vDir; uniform vec3 top, hor, bot, sunCol, sunDir; uniform float night;
      float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,45.164))) * 43758.5453); }
      void main(){ float y = vDir.y; vec3 c = y > 0.0 ? mix(hor, top, pow(clamp(y,0.0,1.0), 0.55)) : mix(hor, bot, clamp(-y*4.0,0.0,1.0));
        float s = max(dot(normalize(vDir), normalize(sunDir)), 0.0);
        c += sunCol * (pow(s, 900.0) * (1.0 - night * 0.4) * 2.0 + pow(s, 12.0) * 0.25 + pow(s, 3.0) * 0.08);
        if (night > 0.5 && y > 0.05) { vec3 q = floor(vDir * 220.0); float st = step(0.9975, h(q)); c += vec3(st) * 0.9 * smoothstep(0.05, 0.3, y); }
        gl_FragColor = vec4(c, 1.0); }`,
  });
  const m = new THREE.Mesh(SG(900, 32, 16), mat); m.frustumCulled = false; m.renderOrder = -10;
  scene.add(m); return m;
}

function clouds(scene, seed, col = '#ffffff', n = 14) {
  const r = rng(seed + 'clouds'); const group = new THREE.Group(); scene.add(group);
  for (let i = 0; i < n; i++) {
    const c = new THREE.Group(); const a = r() * TAU, d = r.range(180, 420);
    c.position.set(Math.cos(a) * d, r.range(70, 140), Math.sin(a) * d);
    for (let k = 0; k < 5; k++) { const m = mesh(jitter(IG(r.range(10, 18), 0), 1.5, 'cl' + i + k), M(col, { rough: 1, fog: false }), c, { cast: false, receive: false }); m.position.set((k - 2) * 12 + r.range(-4, 4), r.range(-3, 4), r.range(-6, 6)); m.scale.y = 0.6; }
    c.userData.v = r.range(0.6, 1.4); group.add(c);
  }
  return group;
}

// --------------------------------------------------------------- water -----
function waterSurface(scene, level, color, size, seg, ocean) {
  const g = new THREE.PlaneGeometry(size, size, seg, seg).toNonIndexed(); g.rotateX(-Math.PI / 2);
  const base = g.attributes.position.array.slice();
  const n = g.attributes.position.count; g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3).fill(1), 3));
  const deep = new THREE.Color(color), crest = new THREE.Color(shade(color, 0.14)), foam = new THREE.Color('#eef8ff'), tmp = new THREE.Color();
  const m = mesh(g, M('#ffffff', { vc: true, rough: 0.14, metal: 0.05, transparent: true, opacity: ocean ? 0.96 : 0.82, flat: true }), scene, { cast: false, receive: true });
  m.position.y = level;
  return {
    mesh: m, level,
    update(t) {
      const p = g.attributes.position.array;
      for (let i = 0; i < p.length; i += 3) {
        const x = base[i], z = base[i + 2];
        p[i + 1] = (Math.sin(x * 0.35 + t * 1.3) * 0.3 + Math.sin(z * 0.28 - t * 1.1) * 0.26 + Math.sin((x + z) * 0.9 + t * 2.0) * 0.12) * (ocean ? 1 : 0.25) * (ocean ? Math.max(0, 1 - Math.hypot(x, z) / 130) : 1);
      }
      g.attributes.position.needsUpdate = true; g.computeVertexNormals();
      if (ocean) { const c = g.attributes.color.array; for (let i = 0; i < p.length; i += 9) { const hy = (p[i + 1] + p[i + 4] + p[i + 7]) / 3; const k = clamp(hy / 0.55 + 0.5, 0, 1); tmp.copy(deep).lerp(crest, k); if (hy > 0.42) tmp.lerp(foam, 0.55); for (let v = 0; v < 3; v++) { c[i + v * 3] = tmp.r; c[i + v * 3 + 1] = tmp.g; c[i + v * 3 + 2] = tmp.b; } } g.attributes.color.needsUpdate = true; }
    },
    heightAt(x, z, t) { return level + (Math.sin(x * 0.35 + t * 1.3) * 0.3 + Math.sin(z * 0.28 - t * 1.1) * 0.26) * (ocean ? 1 : 0.25); },
  };
}

// ------------------------------------------------------------- particles ---
function dotTex() {
  return canvasTex('dot', 64, 64, (g) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.5, 'rgba(255,255,255,0.6)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
}
export class Particles {
  // deterministic particle field: positions are pure functions of time
  constructor(scene, kind, center, seed, o = {}) {
    this.kind = kind; this.center = center.clone(); const r = rng(seed + kind);
    const cfg = {
      snow: { n: 900, col: '#ffffff', size: 0.16, box: [30, 16, 30], opacity: 0.95 },
      rain: { n: 1200, col: '#cfe0ff', size: 0.07, box: [30, 16, 30], opacity: 0.7 },
      dust: { n: 160, col: '#e0c58e', size: 0.2, box: [2.4, 0.8, 2.4], opacity: 0.35 },
      sand: { n: 500, col: '#f3d9a0', size: 0.12, box: [30, 6, 30], opacity: 0.55 },
      leaves: { n: 140, col: '#d9a23a', size: 0.22, box: [24, 12, 24], opacity: 0.95 },
      bubbles: { n: 260, col: '#d8f4ff', size: 0.18, box: [16, 12, 16], opacity: 0.7 },
      fireflies: { n: 90, col: '#fff27a', size: 0.22, box: [20, 4, 20], opacity: 1 },
      pollen: { n: 220, col: '#fffbe0', size: 0.09, box: [24, 8, 24], opacity: 0.8 },
      splash: { n: 320, col: '#e9f8ff', size: 0.28, box: [2, 1, 2], opacity: 0.9 },
      motes: { n: 300, col: '#bfe7ff', size: 0.07, box: [20, 12, 20], opacity: 0.6 },
    }[kind] || { n: 100, col: '#fff', size: 0.1, box: [10, 5, 10], opacity: 0.8 };
    this.cfg = { ...cfg, ...o }; const n = this.cfg.n;
    this.seeds = Array.from({ length: n }, () => [r(), r(), r(), r()]);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    const additive = kind === 'fireflies' || kind === 'motes';
    this.points = new THREE.Points(geo, new THREE.PointsMaterial({ color: this.cfg.col, size: this.cfg.size * (o.scale || 1), map: dotTex(), transparent: true, opacity: this.cfg.opacity, depthWrite: false, sizeAttenuation: true, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending }));
    this.points.frustumCulled = false; scene.add(this.points);
  }
  update(t, follow) {
    const c = follow || this.center; const [bx, by, bz] = this.cfg.box; const p = this.points.geometry.attributes.position.array;
    const k = this.kind;
    this.seeds.forEach(([a, b, d, e], i) => {
      let x = (a - 0.5) * bx, y = b * by, z = (d - 0.5) * bz;
      if (k === 'snow') { y = by - ((b * by + t * (0.8 + e)) % by); x += Math.sin(t * 0.7 + e * 9) * 0.6; }
      else if (k === 'rain') { y = by - ((b * by + t * 14) % by); }
      else if (k === 'leaves') { y = by - ((b * by + t * (0.6 + e * 0.5)) % by); x += Math.sin(t * 1.3 + e * 9) * 1.2; z += Math.cos(t + e * 7) * 0.8; }
      else if (k === 'bubbles') { y = (b * by + t * (0.6 + e)) % by; x += Math.sin(t * 2 + e * 9) * 0.15; }
      else if (k === 'fireflies' || k === 'pollen' || k === 'motes') { x += Math.sin(t * (0.3 + e) + a * 20) * 1.2; y += Math.sin(t * 0.7 + d * 30) * 0.4; z += Math.cos(t * (0.4 + e) + b * 20) * 1.2; }
      else if (k === 'sand') { x = ((a * bx + t * (6 + e * 4)) % bx) - bx / 2; y = b * by * 0.4 + Math.sin(t * 3 + e * 10) * 0.2; }
      else if (k === 'dust') { const life = (t * (0.6 + e * 0.5) + a) % 1; x = (a - 0.5) * bx * (0.4 + life); y = life * by * (0.5 + d); z = (d - 0.5) * bz * (0.4 + life) - life * 2.5; }
      else if (k === 'splash') { const t0 = this.cfg.t0 || 0; const tt = Math.max(0, t - t0); const ang = a * TAU, sp = 2 + e * 5; x = Math.cos(ang) * sp * tt * (0.4 + b); z = Math.sin(ang) * sp * tt * (0.4 + b); y = (4 + d * 6) * tt - 9.8 * tt * tt * 0.5; if (y < -0.2 || tt === 0) y = -50; }
      p[i * 3] = c.x + x; p[i * 3 + 1] = c.y + y; p[i * 3 + 2] = c.z + z;
    });
    this.points.geometry.attributes.position.needsUpdate = true;
  }
}

// ------------------------------------------------------------- the world ---
export function buildWorld(scene, env) {
  const biomeKey = BIOMES[env.biome] ? env.biome : 'savanna';
  const b = BIOMES[biomeKey]; const tod = TIMES[env.time] || TIMES.day;
  const seed = String(env.seed ?? biomeKey);
  const r = rng(seed);
  const H = b.ocean ? (() => -12) : heightFn(b, seed);
  const world = { biome: biomeKey, cfg: b, height: H, updaters: [], particles: [], water: null, underwater: !!b.underwater };
  // colours for this time of day
  let skyTop = b.sky[0], skyHor = b.sky[1], fogCol = b.fog;
  if (tod.skyTint) { skyTop = mix(skyTop, tod.skyTint[0], 0.85); skyHor = mix(skyHor, tod.skyTint[1], 0.8); fogCol = mix(fogCol, tod.fogTint, 0.8); }
  const sunDir = new THREE.Vector3(Math.cos(tod.sunAz) * Math.cos(tod.sunEl), Math.sin(tod.sunEl), Math.sin(tod.sunAz) * Math.cos(tod.sunEl));
  if (env.sunAz !== undefined) sunDir.set(Math.cos(env.sunAz) * Math.cos(tod.sunEl), Math.sin(tod.sunEl), Math.sin(env.sunAz) * Math.cos(tod.sunEl));
  world.sunDir = sunDir;
  if (b.underwater) {
    scene.background = new THREE.Color(b.fog);
    scene.fog = new THREE.FogExp2(b.fog, 0.028);
    skyDome(scene, '#0a4f7e', '#2b9cc4', '#0a3d5e', new THREE.Vector3(0, 1, 0), '#bfefff', false);
  } else {
    scene.fog = STYLE.smooth ? new THREE.Fog(fogCol, 18, b.peaks ? 420 : 230) : new THREE.Fog(fogCol, 60, b.peaks ? 520 : 380);
    skyDome(scene, skyTop, skyHor, shade(fogCol, -0.05), sunDir, tod.sunCol, env.time === 'night');
    if (env.time !== 'night') world.clouds = clouds(scene, seed, env.time === 'golden' ? '#ffe2c4' : '#ffffff', b.ocean ? 18 : 12);
  }
  // lights
  const hemi = new THREE.HemisphereLight(b.underwater ? '#9fe6ff' : mix(skyHor, '#ffffff', 0.3), b.underwater ? '#2b5f6e' : shade(b.ground[0], -0.15), tod.hemiI * (b.underwater ? 1.3 : 1) * (STYLE.smooth ? 0.75 : 1));
  scene.add(hemi);
  const sun = new THREE.DirectionalLight(b.underwater ? '#cfefff' : tod.sunCol, tod.sunI * b.sun);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = STYLE.smooth ? 4 : 1; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
  scene.add(sun); scene.add(sun.target);
  world.sun = sun; world.hemi = hemi;
  world.setShadowFocus = (p, radius) => {
    sun.position.copy(p).addScaledVector(sunDir, 80); sun.target.position.copy(p);
    const c = sun.shadow.camera; c.left = -radius; c.right = radius; c.top = radius; c.bottom = -radius; c.near = 1; c.far = 200; c.updateProjectionMatrix();
  };
  world.setShadowFocus(new THREE.Vector3(), 14);
  // ground
  if (!b.ocean) world.terrain = buildTerrain(scene, b, H, seed);
  else { // ocean floor far below + optional island
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(2000, 2000), M('#0d4f7a', { rough: 1 })); fl.rotation.x = -Math.PI / 2; fl.position.y = -30; scene.add(fl);
  }
  // water
  if (b.water) { world.water = waterSurface(scene, b.water.level, env.time === 'night' ? '#1a3f6a' : b.water.color, b.ocean ? 260 : 420, b.ocean ? 120 : 60, b.ocean);
    if (b.ocean) { const far = mesh(new THREE.PlaneGeometry(3000, 3000), M(shade(b.water.color, -0.04), { rough: 0.25 }), scene, { cast: false }); far.rotation.x = -Math.PI / 2; far.position.y = b.water.level - 0.25; } world.updaters.push((t) => world.water.update(t)); }
  if (b.underwater) { // surface seen from below + caustic shimmer on the floor + god rays
    const surf = new THREE.Mesh(new THREE.PlaneGeometry(600, 600, 40, 40), M('#7fd3f0', { basic: true, transparent: true, opacity: 0.55, side: THREE.DoubleSide, fog: false })); surf.rotation.x = Math.PI / 2; surf.position.y = 16; scene.add(surf);
    const caus = canvasTex('caustics', 256, 256, (g, w, h) => { const rr = rng('caus'); g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = 3; for (let i = 0; i < 40; i++) { g.beginPath(); const x = rr() * w, y = rr() * h; for (let k = 0; k < 6; k++) g.lineTo(x + Math.cos(k) * rr.range(10, 30), y + Math.sin(k * 1.3) * rr.range(10, 30)); g.closePath(); g.stroke(); } }, { repeat: [40, 40] });
    caus.wrapS = caus.wrapT = THREE.RepeatWrapping; caus.repeat.set(60, 60);
    const cm = new THREE.Mesh(new THREE.PlaneGeometry(420, 420), new THREE.MeshBasicMaterial({ map: caus, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending, depthWrite: false, color: '#bff4ff' }));
    cm.rotation.x = -Math.PI / 2; cm.position.y = 0.08; scene.add(cm);
    world.updaters.push((t) => { caus.offset.set(Math.sin(t * 0.3) * 0.15, t * 0.05); });
    const rayMat = new THREE.MeshBasicMaterial({ color: '#cff3ff', transparent: true, opacity: 0.07, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false });
    for (let i = 0; i < 9; i++) { const ray = new THREE.Mesh(CG(0.6, 3.5, 30, 6, 1, true), rayMat); ray.position.set(r.range(-25, 25), 6, r.range(-30, 5)); ray.rotation.z = 0.25; scene.add(ray); }
    world.particles.push(new Particles(scene, 'bubbles', new THREE.Vector3(0, 0, 0), seed));
    world.particles.push(new Particles(scene, 'motes', new THREE.Vector3(0, 0, 0), seed));
  }
  // vegetation & props
  const clear = env.clearing ?? 9;
  const items = {};
  const push = (k, it) => (items[k] = items[k] || []).push(it);
  const trees = b.trees || [];
  const nTrees = Math.floor((b.density || 0) * 260);
  for (let i = 0; i < nTrees; i++) {
    const a = r() * TAU, d = clear + 4 + Math.pow(r(), 0.7) * 150;
    const x = Math.cos(a) * d, z = Math.sin(a) * d; const y = H(x, z);
    if (world.water && y < world.water.level + 0.2) continue;
    if (b.peaks && y > 30) continue;
    const k = r.pick(trees); const s = r.range(0.75, 1.35) * (k === 'mesa' ? 1 : 1);
    push(k, { x, y: y - 0.1, z, ry: r() * TAU, s, col: shade('#ffffff', -r() * 0.12) });
  }
  const nRocks = Math.floor((b.rocks || 0) * 70);
  for (let i = 0; i < nRocks; i++) { const a = r() * TAU, d = clear * 0.8 + Math.pow(r(), 0.8) * 90; const x = Math.cos(a) * d, z = Math.sin(a) * d; const s = r.range(0.4, 2.2) * (d > 40 ? 2 : 1); push(biomeKey === 'desert' ? 'rock_red' : 'rock', { x, y: H(x, z) - 0.2 * s, z, ry: r() * TAU, s, col: shade('#ffffff', -r() * 0.1) }); }
  if (b.grass && b.grass.length && b.blades && STYLE.smooth) {
    // dense field: most clumps near the action, thinning out with distance (fog hides the rest)
    const n = env.grassDensity ?? 42000;
    const gs = env.grassScale ?? 1; // low subjects (crocodile, small dogs) get a shorter lawn so they are not buried
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = 0.6 + Math.pow(r(), 1.6) * 70; const x = Math.cos(a) * d, z = Math.sin(a) * d; const y = H(x, z); if (world.water && y < world.water.level + 0.05) continue; push('blades', { x, y: y - 0.02, z, ry: r() * TAU, s: r.range(0.8, 1.25) * (1 + d / 40) * Math.sqrt(gs), sy: r.range(0.8, 1.3) * gs, col: r.pick(b.grass) }); }
  } else if (b.grass && b.grass.length) {
    const n = biomeKey === 'desert' ? 120 : 1300;
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = 1.5 + Math.pow(r(), 1.1) * 45; const x = Math.cos(a) * d, z = Math.sin(a) * d; const y = H(x, z); if (world.water && y < world.water.level + 0.05) continue; push('grass', { x, y, z, ry: r() * TAU, s: r.range(0.7, 1.4) * (biomeKey === 'savanna' ? 1.5 : 1) * (d < 6 ? 0.7 : 1), col: r.pick(b.grass) }); }
  }
  for (const pk of b.props || []) {
    const cnt = { flowers: 220, termite: 6, bush: 60, log: 6, mushroom: 30, fern: 90, mesa: 7, ice: 0, island: 1, coral: 70, kelp: 60, reeds: 14 }[pk] ?? 10;
    for (let i = 0; i < cnt; i++) {
      const a = r() * TAU; let d = pk === 'mesa' ? r.range(120, 260) : pk === 'island' ? 230 : (pk === 'flowers' || pk === 'mushroom' ? 2 : clear) + Math.pow(r(), 0.9) * (pk === 'coral' || pk === 'kelp' ? 40 : 60);
      let x = Math.cos(a) * d, z = Math.sin(a) * d;
      if (pk === 'reeds') { const aa = r() * TAU; x = 7 + Math.cos(aa) * r.range(6, 9); z = -9 + Math.sin(aa) * r.range(6, 9); }
      if (pk === 'island') { x = -120; z = -200; }
      const y = b.ocean ? -1.5 : H(x, z);
      push(pk, { x, y, z, ry: r() * TAU, s: pk === 'mesa' ? r.range(0.8, 1.6) : pk === 'kelp' ? r.range(0.8, 1.5) : r.range(0.7, 1.3), col: '#ffffff' });
    }
  }
  if (biomeKey === 'arctic') { for (let i = 0; i < 26; i++) { const a = r() * TAU, d = r.range(30, 200); push(i < 8 ? 'iceberg' : 'floe', { x: Math.cos(a) * d, y: -0.5, z: Math.sin(a) * d, ry: r() * TAU, s: i < 8 ? r.range(1, 3) : r.range(0.8, 2.5) }); } }
  if (b.ocean) { for (let i = 0; i < 3; i++) push('island', { x: -150 + i * 160, y: -1.5, z: -260 - i * 40, ry: i, s: r.range(0.8, 1.4) }); }
  world.instanced = {};
  for (const [k, list] of Object.entries(items)) {
    const tooSmall = ['grass', 'blades', 'flowers', 'mushroom'].includes(k);
    world.instanced[k] = scatter(scene, k, list, { cast: !tooSmall });
  }
  // distant ring of hills / mountains for depth
  if (!b.underwater && !b.peaks && !b.ocean) {
    for (let i = 0; i < 26; i++) { const a = i / 26 * TAU + r() * 0.2, d = r.range(300, 420); const fg = STYLE.smooth ? SG(r.range(50, 110), 16, 8, 0, TAU, 0, Math.PI / 2) : jitter(CoG(r.range(50, 110), r.range(25, b.amp > 3 ? 90 : 45), 7, 2), 4, 'far' + i); if (STYLE.smooth) fg.scale(1, r.range(0.25, b.amp > 3 ? 0.8 : 0.4), 1); const m = mesh(fg, M(mix(b.far, fogCol, 0.25), { rough: 1 }), scene, { cast: false, receive: false }); m.position.set(Math.cos(a) * d, -5, Math.sin(a) * d); }
  }
  // ambient particles per biome / weather
  const amb = env.weather || ({ forest: 'leaves', jungle: 'pollen', arctic: 'snow', desert: 'sand', plains: 'pollen', meadow: 'pollen', river: 'pollen' }[biomeKey]);
  if (amb && !b.underwater) world.particles.push(new Particles(scene, amb, new THREE.Vector3(0, 0, 0), seed));
  if (env.time === 'night' && (biomeKey === 'forest' || biomeKey === 'plains' || biomeKey === 'jungle' || biomeKey === 'river')) world.particles.push(new Particles(scene, 'fireflies', new THREE.Vector3(0, 0.5, 0), seed));
  world.update = (t, focus) => {
    for (const u of world.updaters) u(t);
    if (world.clouds) world.clouds.children.forEach(c => { c.position.x += 0; c.rotation.y = 0; c.position.x = c.position.x; });
    if (world.clouds) world.clouds.rotation.y = t * 0.004;
    for (const p of world.particles) p.update(t, p.kind === 'dust' || p.kind === 'splash' ? null : new THREE.Vector3(focus.x, world.underwater ? 0 : H(focus.x, focus.z), focus.z));
  };
  world.exposure = tod.exp;
  return world;
}
