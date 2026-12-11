// Procedural low-poly animals (and a simple human for scale), fully rigged and animated.
// Every creature faces +Z, stands on y=0 and exposes:
//   group            THREE.Group to place in the world
//   update(t, ctx)   pose for animation time t (seconds, already slow-motion warped)
//   anchor(name)     world position of 'head' | 'eye' | 'mouth' | 'body' | 'feet' | 'tail' | 'top'
//   dims             {height, length, width}
import * as THREE from 'three';
import { M, mesh, SG, CG, CoG, IG, STYLE, lathe, jitter, faceColors, shade, mix, vary, canvasTex, rng, clamp, lerp, smooth, easeInOut, noise1 } from './lib.js';

const TAU = Math.PI * 2;

// ------------------------------------------------------------------ species --
// len: body length, R: body radius, sy: body vertical squash, leg: leg length (ground -> body axis),
// neck: [length, forward tilt rad], head: [radius, snout length, snout radius ratio], colours, extras.
export const SPECIES = {
  lion: { kind: 'quad', fam: 'cat', len: 1.75, R: 0.36, sy: 1.08, leg: 0.78, neck: [0.32, 0.95], head: [0.27, 0.17, 0.78], coat: '#d6a04f', belly: '#f0d49c', mane: '#874a1c', ears: 'round', tail: [0.95, '#5c3412'], eyes: [0.056, 0.15], iris: '#d39a1c', sound: 'roar' },
  lioness: { kind: 'quad', fam: 'cat', len: 1.55, R: 0.31, sy: 1.05, leg: 0.72, neck: [0.32, 0.9], head: [0.24, 0.16, 0.75], coat: '#d8a95e', belly: '#f2dcaa', ears: 'round', tail: [0.85, '#6b3e17'], eyes: [0.052, 0.15], iris: '#c98d1a', sound: 'roar' },
  tiger: { kind: 'quad', fam: 'cat', len: 1.85, R: 0.36, sy: 1.05, leg: 0.76, neck: [0.3, 0.95], head: [0.28, 0.17, 0.78], coat: '#ec8a2c', belly: '#fbf3e4', pattern: ['stripes', '#1b1410', 16], ears: 'round', tail: [0.95, '#1b1410'], eyes: [0.054, 0.15], iris: '#e0b31c', sound: 'roar' },
  cheetah: { kind: 'quad', fam: 'cat', len: 1.45, R: 0.25, sy: 1.12, leg: 0.82, neck: [0.32, 0.9], head: [0.2, 0.12, 0.75], coat: '#e3b462', belly: '#f8ecd0', pattern: ['spots', '#2a1d12', 70], ears: 'round', tail: [0.85, '#2a1d12'], eyes: [0.046, 0.15], iris: '#c58b1e', tearMarks: true, sound: 'growl' },
  leopard: { kind: 'quad', fam: 'cat', len: 1.5, R: 0.29, sy: 1.05, leg: 0.66, neck: [0.3, 0.95], head: [0.23, 0.14, 0.78], coat: '#ddae5a', belly: '#f6e8c8', pattern: ['rosettes', '#2b1d10', 55], ears: 'round', tail: [0.95, '#2b1d10'], eyes: [0.048, 0.15], iris: '#cfae2a', sound: 'growl' },
  wolf: { kind: 'quad', fam: 'dog', len: 1.35, R: 0.26, sy: 1.15, leg: 0.72, neck: [0.32, 0.95], head: [0.21, 0.22, 0.6], coat: '#7d8088', belly: '#dcdcd8', ears: 'pointy', tail: [0.7, '#4b4d53', 'bushy'], eyes: [0.045, 0.2], iris: '#e0b21e', sound: 'howl' },
  fox: { kind: 'quad', fam: 'dog', len: 0.85, R: 0.16, sy: 1.1, leg: 0.38, neck: [0.2, 0.95], head: [0.14, 0.16, 0.55], coat: '#e3672a', belly: '#fbf3ea', socks: '#2a1f1c', ears: 'pointy', tail: [0.6, '#ffffff', 'bushy'], eyes: [0.045, 0.2], iris: '#d99a1c', sound: 'yip' },
  bear: { kind: 'quad', fam: 'bear', len: 1.9, R: 0.52, sy: 1.08, leg: 0.72, neck: [0.25, 1.05], head: [0.32, 0.2, 0.62], coat: '#6e4527', belly: '#8a5a36', ears: 'round', tail: [0.12, '#5e3a20'], eyes: [0.06, 0.18], iris: '#3a2412', sound: 'growl', heavy: true },
  polar_bear: { kind: 'quad', fam: 'bear', len: 2.1, R: 0.55, sy: 1.08, leg: 0.75, neck: [0.4, 0.9], head: [0.3, 0.24, 0.6], coat: '#f1eee4', belly: '#e2ddcc', ears: 'round', tail: [0.12, '#e8e3d4'], eyes: [0.055, 0.18], iris: '#1d1612', nose: '#141414', sound: 'growl', heavy: true },
  elephant: { kind: 'quad', fam: 'elephant', len: 2.9, R: 0.95, sy: 1.0, leg: 1.55, neck: [0.25, 0.7], head: [0.62, 0.15, 0.7], coat: '#8d8b90', belly: '#7b7a80', ears: 'elephant', tail: [0.9, '#5e5d62'], eyes: [0.075, 0.35], iris: '#3a2a20', trunk: 1.6, tusks: 0.75, sound: 'trumpet', heavy: true },
  giraffe: { kind: 'quad', fam: 'hoof', len: 1.9, R: 0.42, sy: 1.0, leg: 1.75, neck: [2.0, 0.42], head: [0.22, 0.3, 0.62], coat: '#f0c56a', belly: '#f6e2b4', pattern: ['patches', '#8a4b1f', 0], ears: 'leaf', tail: [0.9, '#3a2212'], eyes: [0.065, 0.32], iris: '#2a1a10', ossicones: true, maneStrip: '#7a4a22', sound: 'snort' },
  zebra: { kind: 'quad', fam: 'hoof', len: 1.85, R: 0.42, sy: 1.08, leg: 1.0, neck: [0.62, 0.62], head: [0.22, 0.36, 0.62], coat: '#f7f7f2', belly: '#f7f7f2', pattern: ['stripes', '#151515', 22], ears: 'leaf', tail: [0.7, '#151515'], eyes: [0.06, 0.32], iris: '#1d1410', maneStrip: '#151515', sound: 'neigh' },
  horse: { kind: 'quad', fam: 'hoof', len: 2.0, R: 0.45, sy: 1.08, leg: 1.1, neck: [0.7, 0.62], head: [0.23, 0.4, 0.6], coat: '#8a5430', belly: '#9a6440', ears: 'leaf', tail: [0.85, '#2a1a10'], eyes: [0.062, 0.32], iris: '#1d1410', maneStrip: '#2a1a10', socks: '#f2efe8', sound: 'neigh' },
  deer: { kind: 'quad', fam: 'hoof', len: 1.4, R: 0.3, sy: 1.1, leg: 0.95, neck: [0.55, 0.55], head: [0.17, 0.24, 0.6], coat: '#a8693a', belly: '#efe1cc', ears: 'leaf', tail: [0.18, '#f5efe4'], eyes: [0.058, 0.3], iris: '#1d1410', antlers: true, sound: 'snort' },
  rabbit: { kind: 'quad', fam: 'rabbit', len: 0.42, R: 0.14, sy: 1.15, leg: 0.12, neck: [0.06, 1.0], head: [0.11, 0.05, 0.8], coat: '#b49a7f', belly: '#efe6da', ears: 'rabbit', tail: [0.06, '#ffffff', 'puff'], eyes: [0.038, 0.3], iris: '#1d1410', sound: 'none' },
  rhino: { kind: 'quad', fam: 'heavy', len: 2.6, R: 0.72, sy: 1.0, leg: 0.85, neck: [0.22, 1.0], head: [0.42, 0.35, 0.7], coat: '#8b8682', belly: '#7d7874', ears: 'leaf', tail: [0.4, '#5f5a56'], eyes: [0.05, 0.35], iris: '#2a1a10', horn: true, sound: 'snort', heavy: true },
  hippo: { kind: 'quad', fam: 'heavy', len: 2.6, R: 0.78, sy: 0.95, leg: 0.55, neck: [0.15, 1.1], head: [0.5, 0.35, 0.92], coat: '#8d7884', belly: '#c69aa0', ears: 'round', tail: [0.3, '#6d5864'], eyes: [0.065, 0.15], iris: '#2a1a10', sound: 'grunt', heavy: true },
  camel: { kind: 'quad', fam: 'hoof', len: 2.0, R: 0.45, sy: 1.0, leg: 1.4, neck: [1.0, 0.95], head: [0.2, 0.32, 0.6], coat: '#c9995c', belly: '#d9ae76', ears: 'round', tail: [0.5, '#8e6230'], eyes: [0.058, 0.3], iris: '#2a1a10', humps: 2, sound: 'grunt' },
  crocodile: { kind: 'quad', fam: 'reptile', len: 2.2, R: 0.3, sy: 0.62, leg: 0.26, neck: [0.15, 1.45], head: [0.22, 0.75, 0.55], coat: '#4f6b34', belly: '#b9b77a', ears: 'none', tail: [2.0, '#465f2e', 'croc'], eyes: [0.05, 0.05], iris: '#d6c21e', sound: 'hiss' },
  shark: { kind: 'fish', len: 3.2, R: 0.42, sy: 1.15, coat: '#6f8798', belly: '#eef2f4', dorsal: 0.55, eyes: [0.04, 0.5], iris: '#101010', tailV: true, teeth: true, sound: 'none' },
  whale: { kind: 'fish', len: 11, R: 1.6, sy: 0.92, coat: '#41566b', belly: '#c9d2d8', dorsal: 0.25, eyes: [0.09, 0.55], iris: '#101010', flukes: true, grooves: true, sound: 'whale' },
  dolphin: { kind: 'fish', len: 2.4, R: 0.32, sy: 1.0, coat: '#7f93a6', belly: '#e8eef2', dorsal: 0.35, eyes: [0.04, 0.5], iris: '#101010', flukes: true, beak: true, sound: 'dolphin' },
  fish: { kind: 'fish', len: 0.35, R: 0.09, sy: 1.5, coat: '#ff8a1e', belly: '#ffd2a0', pattern: ['bands', '#ffffff', 3], dorsal: 0.08, eyes: [0.022, 0.5], iris: '#101010', tailV: true, sound: 'none' },
  turtle: { kind: 'turtle', len: 1.0, R: 0.45, coat: '#6f8f4a', shell: '#6a5232', belly: '#d7c98a', eyes: [0.035, 0.4], iris: '#101010', sound: 'none' },
  eagle: { kind: 'bird', len: 0.9, R: 0.16, span: 2.1, coat: '#5a3b22', head: '#f5f3ee', beak: '#f2b81c', legs: '#f2b81c', eyes: [0.03, 0.3], iris: '#e2b21c', sound: 'screech' },
  penguin: { kind: 'penguin', len: 0.9, R: 0.24, coat: '#1e2229', belly: '#f6f6f2', beak: '#f29a1c', eyes: [0.028, 0.3], iris: '#101010', sound: 'squawk' },
  snake: { kind: 'snake', len: 3.0, R: 0.07, coat: '#7a8a2e', belly: '#d8cf86', pattern: ['diamonds', '#3a3a14', 0], eyes: [0.022, 0.4], iris: '#d6c21e', sound: 'hiss' },
  human: { kind: 'human', len: 0.5, R: 0.2, coat: '#c9a46b', skin: '#e2b48c', pants: '#5d4a32', hat: '#a88350', eyes: [0.03, 0.2], iris: '#3a2412', sound: 'none' },
};
// aliases
SPECIES.panther = { ...SPECIES.leopard, coat: '#1d1b20', belly: '#2a272e', pattern: null, iris: '#d6c21e', tail: [0.95, '#141216'] };
SPECIES.jaguar = { ...SPECIES.leopard, R: 0.33, coat: '#d9a248' };
SPECIES.grizzly = SPECIES.bear;
// fallbacks for species normally drawn from GLB models (assets/library/models): closest procedural body
SPECIES.dog = { ...SPECIES.wolf, len: 1.0, R: 0.2, leg: 0.5, coat: '#9a7a5a' }; SPECIES.dog_small = { ...SPECIES.dog, len: 0.7, R: 0.15, leg: 0.32, coat: '#d88a3a' };
SPECIES.cow = { ...SPECIES.horse, R: 0.55, coat: '#f2efe8', belly: '#f2efe8', pattern: ['patches', '#2a2a2a', 0], sound: 'grunt', maneStrip: null, socks: null };
SPECIES.bull = { ...SPECIES.cow, coat: '#5a3a26', belly: '#6a4a32', pattern: null, horn: true }; SPECIES.donkey = { ...SPECIES.horse, len: 1.6, leg: 0.9, coat: '#8f8a86', belly: '#d8d4cf' };
SPECIES.llama = { ...SPECIES.camel, humps: 0, coat: '#efe4d2', belly: '#efe4d2' }; SPECIES.stag = { ...SPECIES.deer, len: 1.8, R: 0.38, leg: 1.15 }; SPECIES.horse_white = { ...SPECIES.horse, coat: '#f4f1ea', belly: '#f4f1ea' };
SPECIES.trex = { ...SPECIES.crocodile, len: 6, R: 0.9, sy: 1.0, leg: 2.2, coat: '#5b6b3a', sound: 'roar', heavy: true }; SPECIES.velociraptor = { ...SPECIES.crocodile, len: 1.8, R: 0.25, sy: 1, leg: 0.6, coat: '#8a6a3a', sound: 'hiss' };
SPECIES.triceratops = { ...SPECIES.rhino, len: 5, R: 1.1, coat: '#7a8a5a' }; SPECIES.stegosaurus = { ...SPECIES.rhino, len: 5.5, R: 1.1, coat: '#6f7a4a' };
SPECIES.apatosaurus = { ...SPECIES.giraffe, len: 9, R: 1.6, leg: 3, neck: [5, 0.5], coat: '#7c8a6a', pattern: null, belly: '#9aa58a', heavy: true }; SPECIES.parasaurolophus = { ...SPECIES.camel, humps: 0, coat: '#5f8a6a' };
SPECIES.frog = { ...SPECIES.rabbit, coat: '#4fa23a', belly: '#d8e08a', ears: 'none' }; SPECIES.rat = { ...SPECIES.rabbit, coat: '#8a8078', ears: 'round' }; SPECIES.spider = { ...SPECIES.rabbit, coat: '#2a2a2a', belly: '#2a2a2a', ears: 'none' };
SPECIES.manta = { ...SPECIES.fish, len: 2.5, R: 0.5, sy: 0.4, coat: '#2f3f52', belly: '#eef2f4', pattern: null }; SPECIES.fish_2 = SPECIES.fish; SPECIES.fish_3 = SPECIES.fish; SPECIES.snake_angry = SPECIES.snake;
SPECIES.orca = { ...SPECIES.dolphin, len: 7, R: 0.95, coat: '#16181c', belly: '#f4f4f2', dorsal: 1.2, beak: false, eyePatch: true, sound: 'whale' };

// ------------------------------------------------------------ coat textures --
function patternTex(spec) {
  const [kind, col, n] = spec.pattern;
  return canvasTex('pat|' + kind + col + n, 512, 512, (g, w, h) => {
    const r = rng('pat' + kind);
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h);
    g.fillStyle = col; g.strokeStyle = col;
    if (kind === 'stripes') {
      // rings around the body (v axis) with organic wobble, thinner on the belly (u≈0.5 is the underside)
      for (let i = 0; i < n; i++) {
        const y0 = (i + 0.5) / n * h, th = r.range(0.22, 0.42) * h / n;
        if (y0 / h < 0.1 || y0 / h > 0.86) continue;
        g.beginPath();
        for (let x = 0; x <= w; x += 8) {
          const belly = Math.abs(x / w - 0.5) < 0.16 ? 0.35 : 1;
          g.lineTo(x, y0 + Math.sin(x / w * TAU * 2 + i) * h / n * 0.25 - th * belly);
        }
        for (let x = w; x >= 0; x -= 8) {
          const belly = Math.abs(x / w - 0.5) < 0.16 ? 0.35 : 1;
          g.lineTo(x, y0 + Math.sin(x / w * TAU * 2 + i) * h / n * 0.25 + th * belly);
        }
        g.fill();
      }
    } else if (kind === 'bands') {
      for (let i = 0; i < n; i++) { const y0 = (0.2 + i * 0.3) * h; g.fillStyle = '#111'; g.fillRect(0, y0 - 18, w, 52); g.fillStyle = col; g.fillRect(0, y0 - 10, w, 36); }
    } else if (kind === 'spots' || kind === 'rosettes') {
      for (let i = 0; i < n * 3; i++) {
        const x = r() * w, y = r() * h, rad = r.range(7, 13);
        if (Math.abs(x / w - 0.5) < 0.12) continue;
        if (kind === 'spots') { g.beginPath(); g.arc(x, y, rad, 0, TAU); g.fill(); }
        else { g.lineWidth = 6; g.beginPath(); for (let k = 0; k < 4; k++) { g.arc(x + Math.cos(k * 1.6) * 6, y + Math.sin(k * 1.6) * 6, rad * 0.65, k * 1.6, k * 1.6 + 1.2); } g.stroke(); }
      }
    } else if (kind === 'patches') {
      g.fillStyle = '#f6e2b4'; g.fillRect(0, 0, w, h); // light net lines between patches
      const cells = 7;
      for (let yy = 0; yy < cells; yy++) for (let xx = 0; xx < cells; xx++) {
        const cx = (xx + 0.5 + r.range(-0.15, 0.15)) * w / cells, cy = (yy + 0.5 + r.range(-0.15, 0.15)) * h / cells;
        g.fillStyle = col; g.beginPath();
        for (let k = 0; k < 6; k++) { const a = k / 6 * TAU + r() * 0.4; const rr = r.range(0.36, 0.46) * w / cells; g.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); }
        g.fill();
      }
    } else if (kind === 'diamonds') {
      for (let i = 0; i < 18; i++) { const y = (i + 0.5) / 18 * h; g.beginPath(); g.moveTo(w * 0.25, y - 12); g.lineTo(w * 0.32, y); g.lineTo(w * 0.25, y + 12); g.lineTo(w * 0.18, y); g.fill(); g.beginPath(); g.moveTo(w * 0.75, y - 12); g.lineTo(w * 0.82, y); g.lineTo(w * 0.75, y + 12); g.lineTo(w * 0.68, y); g.fill(); }
    }
  });
}

// coat material: vertex colours (coat -> belly countershading per face) x optional pattern map
function coatGeo(geo, sp, seed, yMid = 0, yRange = 1) {
  return faceColors(geo, (v, r) => {
    const b = smooth((yMid - v.y) / yRange * 1.4 + 0.25);
    return vary(mix(sp.coat, sp.belly || sp.coat, b * 0.9), r, 0.025);
  }, seed);
}
function coatMat(sp) {
  return M('#ffffff', { vc: true, map: sp.pattern ? patternTex(sp) : null, rough: 0.92 });
}

function cyl(rt, rb, h, seg = 6) { const g = CG(rt, rb, h, seg, 1); g.translate(0, -h / 2, 0); return g; }
function ico(r, d = 0) { return IG(r, d); }

// ------------------------------------------------------------------- eyes ----
function makeEye(parent, r, iris, x, y, z, yaw, seed, o = {}) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = yaw; parent.add(g);
  const lid = new THREE.Group(); g.add(lid);
  if (STYLE.smooth && !o.realistic) {
    // cartoon look of the references: big glossy black bead with a small specular dot
    const ball = mesh(SG(r * 1.05, 16, 12), M('#060607', { rough: 0.12, metal: 0.0, flat: false }), lid, { cast: false }); ball.scale.z = 0.8; ball.position.z = r * 0.25;
    const gl = mesh(SG(r * 0.2, 8, 6), M('#ffffff', { basic: true }), lid, { cast: false }); gl.position.set(r * 0.32, r * 0.38, r * 1.02);
    if (o.brow) { const bw = mesh(SG(r * 1.2, 7, 4, 0, Math.PI * 2, 0, Math.PI * 0.36), M(o.brow), g, { cast: false }); bw.rotation.x = -0.75; bw.position.z = r * 0.05; g.userData.brow = bw; }
    return { group: g, lid, pupil: [ball, gl] };
  }
  mesh(ico(r, 1), M('#f4efe6', { rough: 0.4, flat: false }), lid, { cast: false });
  const ir = mesh(ico(r * 0.8, 1), M(iris, { rough: 0.3, flat: false }), lid, { cast: false }); ir.position.z = r * 0.48; ir.scale.z = 0.7;
  const pu = mesh(ico(r * 0.46, 1), M('#0b0b0d', { rough: 0.25, flat: false }), lid, { cast: false }); pu.position.z = r * 0.84; pu.scale.z = 0.5;
  const gl = mesh(ico(r * 0.16, 0), M('#ffffff', { basic: true }), lid, { cast: false }); gl.position.set(r * 0.26, r * 0.3, r * 1.08);
  // brow ridge (coat-coloured lid above the eye) gives expression and sinks the eye into the head
  if (o.brow) { const b = mesh(SG(r * 1.12, 7, 4, 0, Math.PI * 2, 0, Math.PI * 0.42), M(o.brow), g, { cast: false }); b.rotation.x = -0.62; b.position.z = r * 0.02; g.userData.brow = b; }
  return { group: g, lid, pupil: [ir, pu, gl] };
}

// ================================================================ QUADRUPED ===
class Quadruped {
  constructor(sp, seed) {
    this.sp = sp; this.seed = seed;
    const g = this.group = new THREE.Group();
    const { len: L, R, sy, leg } = sp;
    const mat = coatMat(sp);
    this.mat = mat;
    const reptile = sp.fam === 'reptile';
    // ---- body
    const body = this.body = new THREE.Group(); body.position.y = leg; g.add(body);
    const prof = sp.fam === 'elephant'
      ? [[0.25, -0.5], [0.8, -0.44], [0.98, -0.25], [1.0, 0.0], [1.0, 0.25], [0.88, 0.42], [0.45, 0.52]]
      : sp.fam === 'cat' || sp.fam === 'dog'
        ? [[0.22, -0.52], [0.78, -0.44], [0.92, -0.25], [0.82, -0.02], [0.94, 0.22], [1.0, 0.36], [0.78, 0.48], [0.35, 0.54]]
        : reptile ? [[0.4, -0.52], [0.85, -0.4], [1.0, -0.1], [1.0, 0.2], [0.8, 0.45], [0.5, 0.55]]
          : [[0.22, -0.52], [0.82, -0.44], [0.98, -0.22], [0.95, 0.05], [1.0, 0.28], [0.82, 0.46], [0.36, 0.53]];
    let bg = lathe(prof.map(([r, z]) => [r * R, z * L]), 8, sp.fam === 'cat' ? 0.92 : 1.0, sy);
    jitter(bg, R * 0.025, seed + 'b');
    bg = coatGeo(bg, sp, seed + 'bc', 0, R * sy);
    this.torso = mesh(bg, mat, body);
    if (sp.humps) for (let i = 0; i < sp.humps; i++) {
      const hg = coatGeo(jitter(SG(R * 0.55, 7, 5), 0.02, 'hump' + i), sp, 'hc' + i, -1, 1);
      const hm = mesh(hg, mat, body); hm.position.set(0, R * sy * 0.78, (sp.humps === 1 ? 0 : (i ? -0.17 : 0.17)) * L); hm.scale.set(0.9, 0.9, 1.1);
    }
    // ---- legs
    const lw = R * (sp.fam === 'elephant' ? 0.55 : reptile ? 1.0 : 0.62);
    const lr = R * (sp.heavy ? 0.36 : sp.fam === 'hoof' ? 0.17 : sp.fam === 'rabbit' ? 0.3 : 0.24);
    const legLen = leg * (reptile ? 1.0 : 0.98);
    const zf = L * (sp.fam === 'elephant' ? 0.3 : 0.34), zh = -L * 0.33;
    this.legs = [];
    const legCol = sp.socks || shade(sp.coat, sp.fam === 'cat' ? 0.0 : -0.04);
    for (const [x, z, front] of [[-lw, zf, 1], [lw, zf, 1], [-lw, zh, 0], [lw, zh, 0]]) {
      const hip = new THREE.Group(); hip.position.set(x, 0, z); body.add(hip);
      const up = legLen * (front ? 0.5 : 0.52), lo = legLen - up - lr * 0.4;
      const ug = coatGeo(cyl(lr * (front ? 1.05 : 1.35), lr * 0.85, up + R * 0.25, 6), sp, 'lg' + x + z, 0, 0.4);
      ug.translate(0, R * 0.25, 0);
      const um = mesh(ug, mat, hip);
      const knee = new THREE.Group(); knee.position.y = -up; hip.add(knee);
      mesh(faceColors(cyl(lr * 0.82, lr * 0.7, lo, 6), (v, r) => vary(sp.socks && v.y < -lo * 0.3 ? sp.socks : legCol, r, 0.02), 'll' + x), M('#ffffff', { vc: true }), knee);
      const foot = new THREE.Group(); foot.position.y = -lo; knee.add(foot);
      if (sp.fam === 'hoof') mesh(cyl(lr * 0.72, lr * 0.85, lr * 0.55, 6), M(shade(sp.socks || sp.coat, -0.35)), foot);
      else {
        const pg = SG(lr * (sp.heavy ? 1.05 : 0.95), 7, 4, 0, TAU, 0, Math.PI / 2); pg.scale(1, 0.55, sp.heavy ? 1.1 : 1.35);
        const pm = mesh(pg, M(sp.fam === 'reptile' ? sp.coat : (sp.socks || shade(sp.coat, -0.02))), foot); pm.position.set(0, -lr * 0.4, lr * 0.25);
        if (sp.fam === 'elephant') for (let k = -1; k <= 1; k++) { const n = mesh(ico(lr * 0.18, 0), M('#d9d2c2'), foot); n.position.set(k * lr * 0.4, -lr * 0.3, lr * 0.85); }
      }
      if (reptile) { hip.rotation.z = x < 0 ? -0.9 : 0.9; knee.rotation.z = x < 0 ? 1.2 : -1.2; }
      this.legs.push({ hip, knee, foot, front, side: x < 0 ? -1 : 1, up, lo });
    }
    // ---- neck & head
    const [nLen, nTilt] = sp.neck, [H, S, sr] = sp.head;
    const neck = this.neck = new THREE.Group(); neck.position.set(0, R * sy * (sp.fam === 'hoof' ? 0.45 : 0.25), L * 0.4); neck.rotation.x = nTilt; body.add(neck);
    this.neckTilt = nTilt;
    const nr = Math.max(H * 0.62, R * (sp.fam === 'hoof' ? 0.42 : 0.62));
    const ng = coatGeo(CG(H * 0.62, nr, nLen + R * 0.5, 7, 3).translate(0, (nLen + R * 0.5) / 2 - R * 0.5, 0), sp, seed + 'n', -1, 1);
    jitter(ng, 0.01, seed + 'nj');
    const nm = mesh(ng, mat, neck); nm.scale.z = 1.08;
    if (sp.maneStrip) { const ms = mesh(new THREE.BoxGeometry(0.06, nLen + R * 0.3, H * 0.5).translate(0, (nLen + R * 0.3) / 2 - R * 0.2, -nr * 0.75), M(sp.maneStrip), neck); }
    const head = this.head = new THREE.Group(); head.position.y = nLen; neck.add(head);
    this.headRest = -nTilt + (sp.fam === 'reptile' ? 0.05 : sp.fam === 'hoof' ? 0.35 : 0.1);
    head.rotation.x = this.headRest;
    const hp = [[0.15, -0.9], [0.82, -0.62], [1.0, -0.15], [0.92, 0.3], [0.68 * sr, 0.62], [0.6 * sr, 0.62 + S / H * 0.6], [0.48 * sr, 0.62 + S / H], [0.08, 0.66 + S / H]].map(([r, z]) => [r * H, z * H]);
    let hg = lathe(hp, 8, sp.fam === 'reptile' ? 1.3 : 1.0, sp.fam === 'reptile' ? 0.55 : 0.92);
    jitter(hg, H * 0.02, seed + 'h');
    hg = coatGeo(hg, sp, seed + 'hc', -H * 0.2, H);
    this.skull = mesh(hg, sp.pattern && (sp.pattern[0] === 'spots' || sp.pattern[0] === 'rosettes') ? mat : M('#ffffff', { vc: true }), head);
    const snoutZ = (0.62 + S / H) * H;
    this.snoutZ = snoutZ;
    // nose
    const noseCol = sp.nose || (sp.fam === 'cat' ? '#c97a6a' : sp.fam === 'hoof' || sp.fam === 'heavy' || sp.fam === 'elephant' ? shade(sp.coat, -0.25) : '#1c1a1a');
    if (sp.fam !== 'elephant') { const nose = mesh(ico(H * 0.17 * sr, 0), M(noseCol, { rough: 0.5 }), head); nose.position.set(0, H * 0.18 * (sp.fam === 'reptile' ? 0.2 : 1), snoutZ - H * 0.02); nose.scale.set(1.3, 0.8, 0.7); }
    // jaw (opens for roar / eat / yawn)
    const jaw = this.jaw = new THREE.Group(); jaw.position.set(0, -H * 0.35, H * 0.1); head.add(jaw);
    const jl = snoutZ - H * 0.12;
    let jg = lathe([[0.3 * H, -0.1 * H], [0.48 * H * sr, 0.25 * jl], [0.42 * H * sr, 0.8 * jl], [0.05, jl]], 7, sp.fam === 'reptile' ? 1.25 : 0.95, 0.42);
    jg = coatGeo(jg, sp, seed + 'jw', 0.05, 0.1);
    mesh(jg, M('#ffffff', { vc: true }), jaw);
    const mouth = mesh(new THREE.BoxGeometry(H * 0.5 * sr, H * 0.04, jl * 0.7).translate(0, H * 0.06, jl * 0.38), M('#7a2430', { rough: 0.6 }), jaw, { cast: false });
    mesh(new THREE.BoxGeometry(H * 0.36 * sr, H * 0.05, jl * 0.5).translate(0, H * 0.08, jl * 0.36), M('#d06070', { rough: 0.5 }), jaw, { cast: false }); // tongue
    if (sp.fam === 'cat' || sp.fam === 'dog' || sp.fam === 'bear' || sp.fam === 'reptile' || sp.sound === 'roar') {
      const teeth = sp.fam === 'reptile' ? 9 : 1;
      for (const sx of [-1, 1]) for (let k = 0; k < teeth; k++) {
        const fz = sp.fam === 'reptile' ? jl * (0.2 + k * 0.085) : jl * 0.82;
        const fl = sp.fam === 'reptile' ? H * 0.08 : H * 0.2;
        const ft = mesh(CoG(H * 0.045, fl, 4), M('#fbf7ec', { rough: 0.4 }), jaw, { cast: false }); ft.position.set(sx * H * 0.24 * sr * (sp.fam === 'reptile' ? 1.15 : 1), H * 0.1 + fl / 2, fz);
        const ft2 = mesh(CoG(H * 0.045, fl, 4), M('#fbf7ec', { rough: 0.4 }), head, { cast: false }); ft2.position.set(sx * H * 0.22 * sr * (sp.fam === 'reptile' ? 1.15 : 1), -H * 0.3 - fl / 2 + H * 0.02, fz + H * 0.1 - (sp.fam === 'reptile' ? jl * 0.04 : 0)); ft2.rotation.x = Math.PI;
      }
    }
    // eyes
    const [er, side] = sp.eyes;
    const ex = H * (0.36 + side * 0.42), ey = H * (sp.fam === 'reptile' ? 0.42 : 0.3), ez = H * (0.5 - side * 0.35);
    this.eyes = [makeEye(head, er, sp.iris, -ex, ey, ez, -0.25 - side * 1.0, seed + 'el', { brow: shade(sp.coat, -0.06) }), makeEye(head, er, sp.iris, ex, ey, ez, 0.25 + side * 1.0, seed + 'er', { brow: shade(sp.coat, -0.06) })];
    if (sp.fam === 'reptile') for (const e of this.eyes) { const bump = mesh(ico(er * 1.5, 0), M(sp.coat), e.group); bump.position.set(0, -er * 0.4, -er * 0.5); bump.scale.set(1, 0.8, 1); }
    if (sp.tearMarks) for (const sx of [-1, 1]) { const tm = mesh(new THREE.BoxGeometry(0.018, H * 0.5, 0.02), M('#1a120c'), head, { cast: false }); tm.position.set(sx * H * 0.36, -H * 0.02, snoutZ * 0.62); tm.rotation.set(0.45, sx * 0.4, sx * 0.25); }
    // ears
    this.ears = [];
    for (const sx of [-1, 1]) {
      const ear = new THREE.Group(); head.add(ear);
      let em;
      if (sp.ears === 'round') { em = mesh(SG(H * 0.22, 6, 4, 0, TAU, 0, Math.PI / 2), M(shade(sp.coat, -0.05)), ear); em.scale.set(1, 1, 0.45); ear.position.set(sx * H * 0.55, H * 0.68, -H * 0.25); }
      else if (sp.ears === 'pointy') { em = mesh(CoG(H * 0.2, H * 0.48, 4), M(shade(sp.coat, -0.04)), ear); em.position.y = H * 0.2; em.scale.z = 0.45; ear.position.set(sx * H * 0.45, H * 0.65, -H * 0.2); ear.rotation.z = -sx * 0.18; }
      else if (sp.ears === 'leaf') { em = mesh(CoG(H * 0.18, H * 0.6, 5), M(shade(sp.coat, -0.04)), ear); em.position.y = H * 0.26; em.scale.z = 0.4; ear.position.set(sx * H * 0.55, H * 0.5, -H * 0.35); ear.rotation.z = -sx * 0.7; }
      else if (sp.ears === 'rabbit') { em = mesh(CG(H * 0.12, H * 0.16, H * 1.6, 6).translate(0, H * 0.8, 0), M(sp.coat), ear); em.scale.z = 0.45; const inner = mesh(CG(H * 0.07, H * 0.1, H * 1.3, 5).translate(0, H * 0.8, H * 0.04), M('#f2b5b5'), ear, { cast: false }); inner.scale.z = 0.3; ear.position.set(sx * H * 0.35, H * 0.7, -H * 0.3); ear.rotation.z = -sx * 0.18; ear.rotation.x = -0.25; }
      else if (sp.ears === 'elephant') { const eg = new THREE.CircleGeometry(H * 1.05, 9); eg.scale(0.75, 1, 1); em = mesh(jitter(eg, 0.03, 'ear' + sx), M(shade(sp.coat, -0.03), { side: THREE.DoubleSide }), ear); em.position.set(sx * H * 0.62, -H * 0.25, 0); ear.position.set(sx * H * 0.72, H * 0.2, -H * 0.35); ear.rotation.y = sx * (Math.PI / 2 - 0.35); }
      if (em) this.ears.push({ g: ear, sx, base: ear.rotation.clone() });
    }
    if (sp.mane) {
      const mm = M(sp.mane); const mane = this.mane = new THREE.Group(); head.add(mane);
      const r0 = rng(seed + 'mane');
      for (let i = 0; i < 16; i++) {
        const a = i / 16 * TAU; const rad = H * 1.02;
        const b = mesh(jitter(ico(H * r0.range(0.42, 0.55), 0), 0.03, 'm' + i), mm, mane); b.position.set(Math.cos(a) * rad, Math.sin(a) * rad * 1.05 + H * 0.05, -H * 0.42 + r0.range(-0.05, 0.05));
      }
      for (let i = 0; i < 7; i++) { const b = mesh(jitter(ico(H * 0.62, 0), 0.04, 'mb' + i), mm, mane); b.position.set(r0.range(-0.5, 0.5) * H, r0.range(-0.6, 0.7) * H, -H * 0.95 - r0.range(0, 0.4) * H); }
      // mane continues down the neck
      for (let i = 0; i < 5; i++) { const b = mesh(jitter(ico(H * 0.7, 0), 0.04, 'mn' + i), mm, neck); b.position.set(0, nLen * (0.1 + i * 0.22), -H * 0.2); b.scale.set(1.25, 0.9, 1.1); }
    }
    if (sp.ossicones) for (const sx of [-1, 1]) { const o = mesh(cyl(H * 0.06, H * 0.08, H * 0.6), M(shade(sp.coat, -0.1)), head); o.position.set(sx * H * 0.25, H * 1.25, -H * 0.4); o.rotation.x = -0.25; const k = mesh(ico(H * 0.1, 0), M('#3a2212'), o); k.position.y = 0; }
    if (sp.antlers) for (const sx of [-1, 1]) {
      const a = new THREE.Group(); a.position.set(sx * H * 0.3, H * 0.7, -H * 0.3); a.rotation.z = -sx * 0.5; head.add(a);
      const am = M('#d9c4a0');
      mesh(cyl(0.025, 0.035, 0.55, 5), am, a).position.y = 0.55;
      for (let k = 0; k < 3; k++) { const t = mesh(cyl(0.015, 0.025, 0.25, 4), am, a); t.position.set(0, 0.2 + k * 0.15, 0); t.rotation.x = -0.9; t.position.y += 0.25; }
      for (const sgn of [-1, 1]) { const t = mesh(cyl(0.015, 0.025, 0.3, 4), am, a); t.position.set(0, 0.85, 0); t.rotation.z = sgn * 0.6; t.position.y += 0.28; }
    }
    if (sp.horn) { const h1 = mesh(CoG(H * 0.2, H * 0.9, 6), M('#b4aa9c'), head); h1.position.set(0, H * 0.55, snoutZ - H * 0.35); h1.rotation.x = -0.35; const h2 = mesh(CoG(H * 0.13, H * 0.4, 6), M('#b4aa9c'), head); h2.position.set(0, H * 0.75, snoutZ - H * 0.9); }
    if (sp.trunk) {
      this.trunk = [];
      let parent = new THREE.Group(); parent.position.set(0, -H * 0.05, snoutZ - H * 0.1); head.add(parent);
      const n = 8, segL = sp.trunk / n;
      for (let i = 0; i < n; i++) {
        const seg = new THREE.Group(); if (i) seg.position.y = -segL; parent.add(seg);
        const r0 = H * 0.28 * (1 - i / n * 0.6);
        mesh(coatGeo(cyl(r0, r0 * 0.88, segL * 1.06, 7), sp, 'tr' + i, 0, 1), M('#ffffff', { vc: true }), seg);
        this.trunk.push(seg); parent = seg;
      }
      this.trunk[0].rotation.x = 0.35;
    }
    if (sp.tusks) for (const sx of [-1, 1]) { const t = mesh(CoG(H * 0.09, sp.tusks, 6).translate(0, -sp.tusks / 2, 0), M('#f4ecd8', { rough: 0.4 }), head); t.position.set(sx * H * 0.3, -H * 0.35, snoutZ - H * 0.3); t.rotation.set(-1.0, 0, sx * 0.12); }
    // ---- tail
    const [tl, tcol, tkind] = sp.tail;
    this.tail = [];
    let tp = new THREE.Group(); tp.position.set(0, R * sy * 0.45, -L * 0.5); body.add(tp);
    const tn = tkind === 'croc' ? 7 : 5, tsl = tl / tn;
    for (let i = 0; i < tn; i++) {
      const seg = new THREE.Group(); if (i) seg.position.y = -tsl; tp.add(seg);
      let r0 = tkind === 'bushy' ? R * (0.26 + Math.sin(i / tn * Math.PI) * 0.4) : tkind === 'croc' ? R * 0.85 * (1 - i / tn * 0.85) : R * 0.09;
      if (sp.heavy && tkind !== 'croc') r0 = R * 0.06;
      const col = tkind === 'bushy' && i === tn - 1 ? tcol : (i === tn - 1 && tkind !== 'croc' ? tcol : sp.coat);
      const sg = tkind === 'croc' ? coatGeo(cyl(r0, r0 * 0.85, tsl * 1.08, 6), sp, 'tl' + i, 0, 1) : null;
      const m = mesh(sg || cyl(r0, r0 * 0.9, tsl * 1.08, 6), sg ? M('#ffffff', { vc: true }) : M(col), seg);
      if (tkind === 'croc') { m.scale.z = 0.55; for (const sx of [-1, 1]) { const sc = mesh(CoG(r0 * 0.25, r0 * 0.6, 3), M(shade(sp.coat, -0.08)), seg); sc.position.set(sx * r0 * 0.2, -tsl / 2, -r0 * 0.5); sc.rotation.x = -Math.PI / 2; } }
      this.tail.push(seg); tp = seg;
    }
    if (tkind !== 'bushy' && tkind !== 'croc' && tkind !== 'puff' && sp.fam === 'cat' || sp.fam === 'hoof' && tkind !== 'puff') { const tuft = mesh(jitter(ico(R * (sp.fam === 'hoof' ? 0.2 : 0.16), 0), 0.01, 'tuft'), M(tcol), this.tail[this.tail.length - 1]); tuft.position.y = -tsl; tuft.scale.y = sp.fam === 'hoof' ? 2.6 : 1.4; }
    if (tkind === 'puff') { mesh(ico(R * 0.45, 1), M('#ffffff'), this.tail[0]).position.y = -tsl; }
    this.tail[0].rotation.x = tkind === 'croc' ? -Math.PI / 2 + 0.08 : -2.2 + (sp.fam === 'hoof' ? 0.5 : 0);
    this.tailKind = tkind;
    // dims
    this.dims = { height: leg + R * sy + (nLen * Math.cos(nTilt)) + H, length: L + S + H, width: R * 2 };
    this.bodyY = leg;
    this.gaitPhase = rng(seed + 'phase')() ;
  }

  // ---------------------------------------------------------------- animate --
  update(t, ctx) {
    const sp = this.sp, act = ctx.action || 'idle', a = ctx.actionT ?? t;
    const L = sp.len, legLen = sp.leg;
    const heavy = !!sp.heavy;
    let gait = null, freq = 0, swing = 0, bob = 0, lower = 0, pitch = 0, roll = 0;
    let headPitch = 0, headYaw = 0, neckAdd = 0, jaw = 0, earUp = 0, eyelid = 1, tailAmp = 0.25, tailLift = 0, breath = 0.012, crouch = 0;
    const blink = (Math.sin(t * 1.7 + this.gaitPhase * 9) > 0.985 || (t + this.gaitPhase * 3) % 3.3 < 0.11) ? 0.08 : 1;
    const look = noise1(t * 0.35, this.gaitPhase * 50) * 0.5;
    switch (act) {
      case 'walk': gait = 'walk'; freq = heavy ? 0.55 : 0.9; swing = 0.38; bob = 0.02; headYaw = look * 0.5; break;
      case 'stalk': gait = 'walk'; freq = 0.55; swing = 0.32; bob = 0.01; crouch = 0.22; headPitch = 0.15; neckAdd = 0.3; tailAmp = 0.12; earUp = 0.6; break;
      case 'trot': gait = 'trot'; freq = 1.5; swing = 0.45; bob = 0.04; break;
      case 'run': case 'charge': case 'chase': case 'flee': gait = sp.fam === 'rabbit' ? 'hop' : (heavy ? 'trot' : 'gallop'); freq = heavy ? 1.7 : sp.fam === 'rabbit' ? 2.6 : 2.4; swing = heavy ? 0.5 : 0.85; bob = 0.06; pitch = 0.0; tailAmp = 0.15; tailLift = 0.6; neckAdd = 0.25; earUp = -0.4; break;
      case 'jump': case 'pounce': case 'attack': {
        const p = (a % 2.2) / 2.2; // crouch -> leap -> land
        crouch = p < 0.35 ? smooth(p / 0.35) * 0.35 : p < 0.7 ? -0.15 : smooth(1 - (p - 0.7) / 0.3) * 0.15;
        lower = 0; jaw = p > 0.35 && p < 0.75 ? 0.8 : 0.1; tailLift = 0.6; earUp = -0.6;
        this._leap = p > 0.35 && p < 0.72 ? Math.sin((p - 0.35) / 0.37 * Math.PI) : 0;
        pitch = p < 0.35 ? 0.05 : p < 0.55 ? -0.35 : p < 0.72 ? 0.3 : 0;
        swing = 0; break; }
      case 'roar': case 'howl': case 'trumpet': case 'call': {
        const r = smooth((a - 0.25) / 0.35) * (1 - smooth((a - 2.6) / 0.5));
        jaw = r * (act === 'howl' ? 0.45 : 1.0); headPitch = -r * (act === 'howl' ? 1.1 : sp.fam === 'elephant' ? 0.5 : 0.35); neckAdd = -r * (act === 'howl' ? 0.5 : 0.15);
        eyelid = 1 - r * 0.55; earUp = -r * 0.8; crouch = -r * 0.02; pitch = -r * 0.04; tailAmp = 0.4 + r * 0.6; tailLift = r * 0.4;
        this._roarShake = r; break; }
      case 'eat': case 'graze': case 'drink': {
        const d = smooth(a / 0.8); neckAdd = d * (sp.fam === 'hoof' ? 1.0 : 0.65) * (sp.fam === 'giraffe' ? 0.5 : 1); headPitch = d * 0.6; crouch = d * (sp.ossicones ? 0.25 : 0.05);
        jaw = (act === 'drink' ? 0.15 : 0.25) * Math.max(0, Math.sin(a * 9)) * d; tailAmp = 0.35; break; }
      case 'sleep': case 'rest': case 'lie': {
        lower = 1; eyelid = act === 'sleep' ? 0.06 : 0.85; breath = 0.03; headPitch = act === 'sleep' ? 0.5 : 0.1; neckAdd = act === 'sleep' ? 0.6 : 0.2; tailAmp = 0.05; break; }
      case 'sit': lower = 0.5; headYaw = look * 0.6; break;
      case 'look': case 'alert': headYaw = Math.sin(a * 0.9) * 0.5 * smooth(a / 0.4); headPitch = -0.12; earUp = 0.8; tailAmp = 0.1; break;
      case 'fight': { const p = (a * 1.3) % 1; jaw = 0.8; headPitch = -0.2; pitch = -0.25 * Math.sin(p * TAU); crouch = 0.1 + 0.08 * Math.sin(p * TAU * 2); headYaw = 0.3 * Math.sin(p * TAU); earUp = -0.8; this._roarShake = 0.5; break; }
      case 'swim': gait = 'walk'; freq = 0.9; swing = 0.5; lower = 0.0; break;
      default: headYaw = look; break; // idle
    }
    if (ctx.lookYaw !== undefined) headYaw = ctx.lookYaw;
    // --- legs
    const off = gait === 'walk' ? [0.25, 0.75, 0.0, 0.5] : gait === 'trot' ? [0.0, 0.5, 0.5, 0.0] : gait === 'hop' ? [0.08, 0.0, 0.5, 0.5] : [0.1, 0.0, 0.62, 0.52];
    const ph = t * freq + this.gaitPhase;
    this.legs.forEach((lg, i) => {
      let hip = 0, knee = 0;
      if (gait) {
        const s = Math.sin(TAU * (ph + off[i])), c = Math.cos(TAU * (ph + off[i]));
        hip = -swing * s * (lg.front ? 0.9 : 1.0);
        knee = (lg.front ? 1 : -1) * Math.max(0, c) * swing * (gait === 'gallop' ? 1.4 : 1.1) * (sp.fam === 'hoof' ? 1.2 : 1);
        if (!lg.front && sp.fam !== 'hoof') knee *= -0.8;
      }
      if (lower > 0) { // lie down: fold legs under the body
        hip = lerp(hip, lg.front ? -1.25 : 1.15, lower); knee = lerp(knee, lg.front ? 2.1 : -2.0, lower);
        if (act === 'sit' && !lg.front) { hip = 1.0; knee = -1.8; } else if (act === 'sit') { hip = 0.1; knee = 0; }
      }
      if (crouch > 0 && lower === 0) { hip += (lg.front ? -1 : 1) * crouch * 0.9; knee += (lg.front ? 1 : -1) * crouch * 1.7; }
      if (sp.fam === 'reptile') { lg.hip.rotation.x = hip * 0.6; lg.hip.rotation.y = hip * 0.6 * lg.side; }
      else { lg.hip.rotation.x = hip; lg.knee.rotation.x = knee; }
    });
    // --- body
    const legH = sp.fam === 'reptile' ? legLen * 0.55 : legLen;
    let y = legH - crouch * legLen * 0.55;
    if (lower > 0) y = lerp(y, act === 'sit' ? legH * 0.7 : sp.R * sp.sy * 0.95, lower);
    if (gait) y += Math.abs(Math.sin(TAU * ph * (gait === 'walk' ? 2 : 1))) * bob * legLen * (gait === 'gallop' ? 2.2 : 1);
    if (this._leap) y += this._leap * legLen * 0.9;
    y *= 1;
    this.body.position.y = y;
    this.body.rotation.x = pitch + (gait === 'gallop' ? Math.sin(TAU * ph) * 0.06 : 0) + (act === 'sit' ? -0.42 * lower : 0);
    this.body.rotation.z = roll + (sp.fam === 'reptile' && gait ? Math.sin(TAU * ph) * 0.05 : 0);
    this.body.rotation.y = sp.fam === 'reptile' && gait ? Math.sin(TAU * ph) * 0.12 : 0;
    const br = 1 + Math.sin(t * (act === 'sleep' ? 1.6 : 2.6)) * breath;
    this.torso.scale.set(br, br, 1);
    // --- neck / head
    this.neck.rotation.x = this.neckTilt + neckAdd + (gait ? Math.sin(TAU * ph * 2) * 0.04 : 0) + (act === 'sit' ? 0.4 * lower : 0);
    this.head.rotation.x = this.headRest - neckAdd * 0.6 + headPitch + (gait === 'gallop' ? -0.1 : 0) - (act === 'sit' ? 0.4 * lower : 0);
    this.head.rotation.y = headYaw;
    this.head.rotation.z = headYaw * 0.15;
    this.jaw.rotation.x = jaw * (sp.fam === 'reptile' ? 0.75 : 0.55);
    // eyes
    const lid = Math.min(eyelid, blink);
    for (const e of this.eyes) { e.lid.scale.y = lid; e.lid.rotation.y = clamp(-headYaw * 0.5 + (ctx.eyeYaw || 0), -0.4, 0.4); }
    // ears
    for (const e of this.ears) {
      const flick = Math.max(0, Math.sin(t * 2.1 + e.sx * 1.7 + this.gaitPhase * 5) - 0.93) * 6;
      if (sp.ears === 'elephant') e.g.rotation.y = e.sx * (Math.PI / 2 - 0.35 - 0.28 * (0.5 + 0.5 * Math.sin(t * 1.4 + e.sx)) - earUp * 0.3);
      else { e.g.rotation.x = e.base.x - earUp * 0.35 + flick * 0.25; e.g.rotation.z = e.base.z + e.sx * (earUp < 0 ? -earUp * 0.5 : 0); }
    }
    // trunk curls
    if (this.trunk) this.trunk.forEach((s, i) => { s.rotation.x = (i === 0 ? 0.3 : 0) + (act === 'trumpet' || act === 'roar' ? -0.45 * (this._roarShake || 0) : 0.06) + Math.sin(t * 1.3 - i * 0.5) * 0.08 + (act === 'eat' || act === 'drink' ? 0.12 : 0); s.rotation.z = Math.sin(t * 0.9 - i * 0.4) * 0.05; });
    // tail
    this.tail.forEach((s, i) => {
      if (this.tailKind === 'croc') { s.rotation.z = Math.sin(t * (gait ? TAU * freq : 1.2) - i * 0.7) * (gait ? 0.16 : 0.05); if (i === 0) s.rotation.x = -Math.PI / 2 + 0.1; return; }
      if (i === 0) s.rotation.x = -2.2 + (sp.fam === 'hoof' ? 0.5 : 0) + tailLift * 0.9 + (gait === 'gallop' ? 0.5 : 0);
      else s.rotation.x = 0.18 + tailLift * -0.1;
      s.rotation.z = Math.sin(t * 2.2 - i * 0.6) * tailAmp * (i ? 0.5 : 0.8);
    });
    this._shake = this._roarShake || 0; this._roarShake = 0; this._leap = 0;
  }
  locomotion(act) { // ground speed (m/s) for an action
    const s = this.sp, k = s.leg;
    return { walk: 1.1 * k + 0.4, stalk: 0.5 * k + 0.2, trot: 2.4 * k + 0.6, run: (s.heavy ? 4.5 : 7.5) * k + 1.5, charge: (s.heavy ? 5 : 8) * k + 1.5, chase: 8 * k + 1.5, flee: 7.5 * k + 1.5, swim: 0.8, pounce: 1.6 * k }[act] || 0;
  }
}

// ==================================================================== FISH ====
class Fish {
  constructor(sp, seed) {
    this.sp = sp; const g = this.group = new THREE.Group();
    const L = sp.len, R = sp.R; const mat = coatMat(sp);
    // body split in 4 hinged segments for undulation
    const prof = sp.flukes ? [[0.12, 0.62], [0.55, 0.52], [0.9, 0.32], [1.0, 0.1], [0.88, -0.15], [0.55, -0.35], [0.22, -0.5]] : [[0.1, 0.55], [0.6, 0.45], [0.95, 0.22], [1.0, 0.02], [0.75, -0.25], [0.35, -0.45], [0.12, -0.52]];
    const cuts = [0.62, 0.15, -0.12, -0.34, -0.52]; const HZ = cuts[0] * L;
    this.segs = [];
    const root = new THREE.Group(); g.add(root); this.root = root;
    let parent = root, prevZ = 0;
    for (let s = 0; s < 4; s++) {
      const z0 = cuts[s] * L, z1 = cuts[s + 1] * L;
      const pts = []; // sample profile between z1..z0
      for (let k = 0; k <= 4; k++) { const z = lerp(z1, z0, k / 4) / L; let r = 0; for (let i = 0; i < prof.length - 1; i++) { const [ra, za] = prof[i], [rb, zb] = prof[i + 1]; if (z <= za && z >= zb) r = lerp(rb, ra, (z - zb) / (za - zb)); } pts.push([Math.max(0.02, r) * R, z * L - z0]); }
      const pivot = new THREE.Group(); pivot.position.z = s === 0 ? z0 : (z0 - prevZ); parent.add(pivot);
      let geo = lathe(pts, 9, 1, sp.sy); geo = coatGeo(geo, sp, seed + 's' + s, 0, R * sp.sy * 0.8);
      mesh(geo, mat, pivot); this.segs.push(pivot); parent = pivot; prevZ = z0;
      if (s === 0) this.headSeg = pivot;
    }
    // caudal fin / flukes
    const tailP = new THREE.Group(); tailP.position.z = (cuts[4] - cuts[3]) * L; parent.add(tailP); this.tailP = tailP;
    const fs = new THREE.Shape(); const fw = R * (sp.flukes ? 2.2 : 1.6), fl = R * 1.4;
    fs.moveTo(0, 0); fs.quadraticCurveTo(fw * 0.4, -fl * 0.3, fw, -fl); fs.lineTo(fw * 0.35, -fl * 0.62); fs.lineTo(0, -fl * 0.5); fs.lineTo(-fw * 0.35, -fl * 0.62); fs.lineTo(-fw, -fl); fs.quadraticCurveTo(-fw * 0.4, -fl * 0.3, 0, 0);
    const fg = new THREE.ShapeGeometry(fs, 3); fg.rotateX(Math.PI / 2); // lies in XZ plane, pointing -Z
    const fin = mesh(fg, M(shade(sp.coat, -0.05), { side: THREE.DoubleSide }), tailP);
    if (!sp.flukes) fin.rotation.z = Math.PI / 2; // vertical tail for fish/shark
    // dorsal fin
    if (sp.dorsal) { const ds = new THREE.Shape(); const dh = sp.dorsal * (L > 3 ? 1 : 1); ds.moveTo(-dh * 0.6, 0); ds.quadraticCurveTo(-dh * 0.1, dh * 0.6, dh * 0.15, dh); ds.quadraticCurveTo(dh * 0.15, dh * 0.4, dh * 0.6, 0); const dg = new THREE.ShapeGeometry(ds, 3); dg.rotateY(-Math.PI / 2); const d = mesh(dg, M(shade(sp.coat, -0.04), { side: THREE.DoubleSide }), this.segs[1]); d.position.set(0, R * sp.sy * 0.85, -L * 0.1); }
    // pectoral fins
    this.pecs = [];
    for (const sx of [-1, 1]) { const pg = CoG(R * 0.35, R * (sp.flukes ? 1.3 : 1.1), 3); pg.translate(0, -R * 0.5, 0); const p = new THREE.Group(); p.position.set(sx * R * 0.75, -R * sp.sy * 0.45, L * 0.2 - HZ); this.segs[0].add(p); const pm = mesh(pg, M(shade(sp.coat, -0.06)), p); pm.scale.z = 0.25; p.rotation.set(0.9, 0, sx * 1.1); this.pecs.push(p); }
    // eyes
    const [er, side] = sp.eyes;
    this.eyes = [-1, 1].map(sx => makeEye(this.segs[0], er * (L > 5 ? 1.6 : 1), sp.iris, sx * R * 0.72, R * sp.sy * 0.15, L * 0.42 - HZ, sx * 1.25, seed + sx));
    if (sp.eyePatch) for (const sx of [-1, 1]) { const p = mesh(SG(R * 0.28, 6, 4), M('#f4f4f2'), this.segs[0]); p.position.set(sx * R * 0.8, R * 0.28, L * 0.34 - HZ); p.scale.set(0.3, 0.6, 1.3); }
    if (sp.beak) { const b = mesh(lathe([[R * 0.32, 0], [R * 0.22, R * 0.6], [0.02, R * 0.9]], 7, 1, 0.8), M(sp.coat), this.segs[0]); b.position.set(0, -R * 0.2, L * 0.6 - HZ); }
    if (sp.teeth) { const jaw = mesh(new THREE.BoxGeometry(R * 0.9, R * 0.06, R * 0.2), M('#4a1d22'), this.segs[0], { cast: false }); jaw.position.set(0, -R * 0.55, L * 0.42 - HZ); for (let k = -3; k <= 3; k++) { const tt = mesh(CoG(R * 0.05, R * 0.14, 3), M('#ffffff'), this.segs[0], { cast: false }); tt.position.set(k * R * 0.11, -R * 0.48, L * 0.43 - HZ + R * 0.02 - Math.abs(k) * R * 0.03); tt.rotation.x = Math.PI; } }
    if (sp.grooves) { const gr = mesh(new THREE.BoxGeometry(R * 1.3, 0.05, L * 0.3), M(shade(sp.belly, -0.1)), this.segs[0], { cast: false }); gr.position.set(0, -R * sp.sy * 0.9, L * 0.32 - HZ); }
    this.dims = { height: R * 2 * sp.sy, length: L, width: R * 2 };
    this.phase = rng(seed)() * 10;
  }
  update(t, ctx) {
    const sp = this.sp, act = ctx.action || 'swim';
    const fast = act === 'run' || act === 'charge' || act === 'chase' || act === 'attack';
    const f = (sp.len > 5 ? 0.35 : sp.len > 1.5 ? 0.8 : 2.2) * (fast ? 1.9 : 1), amp = fast ? 0.28 : 0.17;
    const axis = sp.flukes ? 'x' : 'y';
    this.segs.forEach((s, i) => { if (i) s.rotation[axis] = Math.sin(TAU * f * t + this.phase - i * 0.9) * amp * (i / 3); });
    this.tailP.rotation[axis] = Math.sin(TAU * f * t + this.phase - 3.6) * amp * 1.4;
    this.root.rotation[axis] = Math.sin(TAU * f * t + this.phase + 0.8) * amp * 0.2;
    if (act === 'breach' || act === 'jump') { const p = ((ctx.actionT ?? t) % 3) / 3; this.root.rotation.x = lerp(-0.9, 0.9, smooth(p)); }
    this.pecs.forEach((p, i) => { p.rotation.x = 0.9 + Math.sin(TAU * f * 0.5 * t + i) * 0.15; });
    for (const e of this.eyes) e.lid.scale.y = (t + this.phase) % 4 < 0.1 ? 0.15 : 1;
    if (act === 'attack' || act === 'bite') { const r = smooth(((ctx.actionT ?? t) % 1.6) / 0.4); this.root.rotation.x = -0.15 * r; }
  }
  locomotion(act) { const k = this.sp.len; return (act === 'run' || act === 'charge' || act === 'chase' || act === 'attack' ? 2.2 : 0.8) * Math.sqrt(k) + 0.3; }
}

// ================================================================== TURTLE ====
class Turtle {
  constructor(sp, seed) {
    this.sp = sp; const g = this.group = new THREE.Group(); const R = sp.R;
    const body = this.body = new THREE.Group(); body.position.y = R * 0.6; g.add(body);
    const sg = faceColors(jitter(SG(R, 8, 5, 0, TAU, 0, Math.PI / 2), R * 0.03, seed), (v, r) => vary(sp.shell, r, 0.08), seed);
    const sh = mesh(sg, M('#ffffff', { vc: true }), body); sh.scale.set(1, 0.5, 1.25);
    const pl = mesh(CG(R * 0.98, R * 0.9, R * 0.12, 9), M(sp.belly), body); pl.scale.z = 1.25;
    const head = this.head = new THREE.Group(); head.position.set(0, R * 0.05, R * 1.25); body.add(head);
    mesh(CG(R * 0.2, R * 0.24, R * 0.5, 6).rotateX(Math.PI / 2).translate(0, 0, R * 0.15), M(sp.coat), head);
    const hm = mesh(ico(R * 0.28, 1), M(sp.coat), head); hm.position.z = R * 0.5; hm.scale.set(1, 0.85, 1.25);
    this.eyes = [-1, 1].map(sx => makeEye(head, sp.eyes[0] * R * 2.2, sp.iris, sx * R * 0.18, R * 0.1, R * 0.62, sx * 0.9, seed + sx));
    this.flip = [];
    for (const [x, z, fr] of [[-1, 0.7, 1], [1, 0.7, 1], [-1, -0.8, 0], [1, -0.8, 0]]) {
      const p = new THREE.Group(); p.position.set(x * R * 0.85, 0, z * R); body.add(p);
      const fg = new THREE.BoxGeometry(R * (fr ? 1.1 : 0.55), R * 0.07, R * (fr ? 0.38 : 0.3)).translate(x * R * (fr ? 0.5 : 0.25), 0, 0);
      mesh(fg, M(sp.coat), p); this.flip.push({ p, x, fr });
    }
    this.dims = { height: R * 0.9, length: R * 2.8, width: R * 2 };
  }
  update(t, ctx) { const f = ctx.action === 'walk' ? 0.8 : 0.5; this.flip.forEach(({ p, x, fr }) => { p.rotation.z = Math.sin(TAU * f * t + (fr ? 0 : 1)) * (fr ? 0.6 : 0.3) * x; p.rotation.y = Math.cos(TAU * f * t) * 0.3 * x; }); this.head.rotation.y = Math.sin(t * 0.5) * 0.25; for (const e of this.eyes) e.lid.scale.y = t % 3.7 < 0.12 ? 0.15 : 1; }
  locomotion(act) { return act === 'walk' ? 0.25 : 0.7; }
}

// ==================================================================== BIRD ====
class Bird {
  constructor(sp, seed) {
    this.sp = sp; const g = this.group = new THREE.Group(); const L = sp.len, R = sp.R;
    const body = this.body = new THREE.Group(); body.position.y = L * 0.45; g.add(body);
    const bg = faceColors(lathe([[0.25, -0.5], [0.8, -0.3], [1.0, 0.0], [0.9, 0.25], [0.55, 0.45]].map(([r, z]) => [r * R, z * L]), 8, 1, 1.05), (v, r) => vary(sp.coat, r, 0.04), seed);
    mesh(bg, M('#ffffff', { vc: true }), body);
    const head = this.head = new THREE.Group(); head.position.set(0, R * 0.55, L * 0.42); body.add(head);
    const hg = faceColors(jitter(ico(R * 0.62, 1), R * 0.03, seed + 'h'), (v, r) => vary(sp.head, r, 0.02), seed + 'hc');
    mesh(hg, M('#ffffff', { vc: true }), head).scale.set(0.9, 0.95, 1.15);
    const bk = CoG(R * 0.2, R * 0.6, 5); bk.rotateX(Math.PI / 2); bk.translate(0, -R * 0.05, R * 0.82);
    mesh(bk, M(sp.beak), head); const hook = mesh(ico(R * 0.1, 0), M(sp.beak), head); hook.position.set(0, -R * 0.15, R * 1.08);
    this.eyes = [-1, 1].map(sx => makeEye(head, sp.eyes[0], sp.iris, sx * R * 0.38, R * 0.15, R * 0.35, sx * 0.75, seed + sx));
    for (const e of this.eyes) { const brow = mesh(new THREE.BoxGeometry(sp.eyes[0] * 2.6, sp.eyes[0] * 0.6, sp.eyes[0] * 1.4), M(sp.head), e.group, { cast: false }); brow.position.set(0, sp.eyes[0] * 0.85, sp.eyes[0] * 0.2); brow.rotation.z = 0.2; }
    // wings: inner + outer hinged panels with primary feathers
    this.wings = [];
    for (const sx of [-1, 1]) {
      const sh = new THREE.Group(); sh.position.set(sx * R * 0.7, R * 0.35, L * 0.1); body.add(sh);
      const span = sp.span / 2;
      const ig = new THREE.BoxGeometry(span * 0.48, R * 0.08, L * 0.42).translate(sx * span * 0.24, 0, -L * 0.05);
      mesh(faceColors(ig, (v, r) => vary(sp.coat, r, 0.05), 'wi' + sx), M('#ffffff', { vc: true }), sh);
      const el = new THREE.Group(); el.position.x = sx * span * 0.48; sh.add(el);
      const og = new THREE.BoxGeometry(span * 0.52, R * 0.06, L * 0.32).translate(sx * span * 0.26, 0, -L * 0.04);
      mesh(faceColors(og, (v, r) => vary(shade(sp.coat, -0.06), r, 0.05), 'wo' + sx), M('#ffffff', { vc: true }), el);
      for (let k = 0; k < 5; k++) { const f = mesh(new THREE.BoxGeometry(span * 0.06, R * 0.04, L * 0.22), M(shade(sp.coat, -0.12)), el); f.position.set(sx * span * (0.32 + k * 0.05), 0, -L * 0.2 - k * 0.01); f.rotation.y = -sx * (0.2 + k * 0.1); }
      this.wings.push({ sh, el, sx });
    }
    const tail = this.tailG = new THREE.Group(); tail.position.set(0, 0, -L * 0.45); body.add(tail);
    const tg = new THREE.BoxGeometry(R * 1.1, R * 0.05, L * 0.4).translate(0, 0, -L * 0.18); mesh(tg, M(sp.head), tail);
    this.legsG = [];
    for (const sx of [-1, 1]) { const lg = new THREE.Group(); lg.position.set(sx * R * 0.35, -R * 0.6, -L * 0.05); body.add(lg); mesh(cyl(R * 0.1, R * 0.08, L * 0.32, 5), M(sp.legs), lg); for (let k = -1; k <= 1; k++) { const c = mesh(CoG(R * 0.05, R * 0.3, 3), M('#222'), lg); c.position.set(k * R * 0.1, -L * 0.32, R * 0.15); c.rotation.x = 1.6; } this.legsG.push(lg); }
    this.dims = { height: L * 0.9, length: L, width: sp.span };
    this.phase = rng(seed)();
  }
  update(t, ctx) {
    const act = ctx.action || 'fly'; const flying = !['perch', 'idle', 'sit', 'look', 'call', 'eat'].includes(act);
    const dive = act === 'dive' || act === 'attack';
    const f = act === 'glide' || act === 'soar' ? 0 : 1.6;
    this.wings.forEach(({ sh, el, sx }) => {
      if (!flying) { sh.rotation.set(0, sx * -1.35, sx * 0.2); el.rotation.set(0, sx * -2.4, 0); return; }
      if (dive) { sh.rotation.set(0, sx * -0.9, sx * 0.25); el.rotation.set(0, sx * -1.2, 0); return; }
      const s = Math.sin(TAU * f * t + this.phase * 6);
      const glide = f === 0 ? Math.sin(t * 0.8) * 0.06 : 0;
      sh.rotation.set(0, 0, sx * (s * 0.75 + glide - 0.05));
      el.rotation.set(0, 0, sx * (Math.sin(TAU * f * t + this.phase * 6 - 0.8) * 0.5));
    });
    this.body.rotation.x = flying ? (dive ? 0.7 : -0.05) : 0;
    this.body.position.y = flying ? this.sp.len * 0.45 + (f ? Math.sin(TAU * f * t) * -0.04 : 0) : this.sp.len * 0.45;
    this.legsG.forEach(l => { l.rotation.x = flying ? -1.2 : 0; });
    this.head.rotation.y = flying ? Math.sin(t * 0.6) * 0.15 : Math.sin(t * 0.9) * 0.6;
    this.head.rotation.x = act === 'call' ? -0.5 * smooth(((ctx.actionT ?? t) % 2) / 0.3) : 0;
    for (const e of this.eyes) e.lid.scale.y = (t + this.phase * 3) % 3.1 < 0.1 ? 0.1 : 1;
  }
  locomotion(act) { return act === 'dive' ? 16 : ['perch', 'idle', 'sit', 'look', 'call', 'eat'].includes(act) ? 0 : 7; }
}

// ================================================================= PENGUIN ====
class Penguin {
  constructor(sp, seed) {
    this.sp = sp; const g = this.group = new THREE.Group(); const L = sp.len, R = sp.R;
    const body = this.body = new THREE.Group(); body.position.y = L * 0.1; g.add(body);
    const pg = lathe([[0.3, 0], [0.85, 0.15], [1.0, 0.4], [0.85, 0.7], [0.55, 0.88], [0.1, 1.0]].map(([r, z]) => [r * R * 1.2, z * L]), 9, 1, 1);
    pg.rotateX(-Math.PI / 2);
    const bg = faceColors(pg, (v, r) => vary(v.z > R * 0.45 && v.y < L * 0.72 ? sp.belly : sp.coat, r, 0.02), seed);
    mesh(bg, M('#ffffff', { vc: true }), body);
    const head = this.head = new THREE.Group(); head.position.y = L * 0.8; body.add(head);
    const bk = CoG(R * 0.16, R * 0.55, 5); bk.rotateX(Math.PI / 2); mesh(bk, M(sp.beak), head).position.set(0, 0, R * 0.95);
    this.eyes = [-1, 1].map(sx => makeEye(head, sp.eyes[0], sp.iris, sx * R * 0.42, R * 0.12, R * 0.72, sx * 0.5, seed + sx));
    this.flippers = [-1, 1].map(sx => { const f = new THREE.Group(); f.position.set(sx * R * 1.1, L * 0.62, 0); body.add(f); mesh(new THREE.BoxGeometry(R * 0.12, L * 0.42, R * 0.45).translate(0, -L * 0.2, 0), M(sp.coat), f); f.rotation.z = sx * 0.2; return f; });
    this.feet = [-1, 1].map(sx => { const f = mesh(new THREE.BoxGeometry(R * 0.4, R * 0.1, R * 0.6), M(sp.beak), g); f.position.set(sx * R * 0.4, R * 0.05, R * 0.3); return f; });
    this.dims = { height: L, length: R * 2.4, width: R * 2.4 };
  }
  update(t, ctx) {
    const walk = ['walk', 'run', 'waddle'].includes(ctx.action);
    const f = ctx.action === 'run' ? 3 : 1.8;
    this.body.rotation.z = walk ? Math.sin(TAU * f * t) * 0.14 : Math.sin(t * 0.8) * 0.02;
    this.body.position.y = this.sp.len * 0.1 + (walk ? Math.abs(Math.sin(TAU * f * t)) * 0.03 : 0);
    this.flippers.forEach((fl, i) => { fl.rotation.z = (i ? -1 : 1) * -(0.2 + (walk ? 0.35 + Math.sin(TAU * f * t * 2) * 0.15 : 0.05)); });
    this.feet.forEach((ft, i) => { ft.position.z = this.sp.R * 0.3 + (walk ? Math.sin(TAU * f * t + i * Math.PI) * 0.08 : 0); });
    this.head.rotation.y = Math.sin(t * 0.7) * 0.4;
    for (const e of this.eyes) e.lid.scale.y = t % 2.9 < 0.1 ? 0.1 : 1;
  }
  locomotion(act) { return act === 'run' ? 1.2 : act === 'walk' ? 0.45 : 0; }
}

// =================================================================== SNAKE ====
class Snake {
  constructor(sp, seed) {
    this.sp = sp; const g = this.group = new THREE.Group(); const n = 26; this.n = n; this.segs = [];
    const mat = coatMat(sp);
    for (let i = 0; i < n; i++) {
      const r = sp.R * (i < 2 ? 0.95 : 1 - Math.pow(i / n, 2) * 0.85);
      const geo = coatGeo(SG(r, 7, 5), sp, seed + (i % 3), 0, r);
      const m = mesh(geo, mat, g); m.scale.set(1, 0.8, 1.6); this.segs.push(m);
    }
    const head = this.head = new THREE.Group(); g.add(head);
    const hg = coatGeo(lathe([[0.02, -0.1], [0.11, -0.04], [0.12, 0.06], [0.08, 0.16], [0.02, 0.2]], 7, 1.15, 0.6), sp, seed + 'h', 0, 0.1);
    mesh(hg, mat, head);
    this.eyes = [-1, 1].map(sx => makeEye(head, sp.eyes[0], sp.iris, sx * 0.09, 0.04, 0.05, sx * 1.0, seed + sx));
    this.tongue = mesh(new THREE.BoxGeometry(0.015, 0.008, 0.16).translate(0, 0, 0.08), M('#c2283a'), head, { cast: false }); this.tongue.position.set(0, -0.02, 0.18);
    this.dims = { height: 0.25, length: sp.len * 0.6, width: 0.6 };
  }
  update(t, ctx) {
    const sp = this.sp, step = sp.len / this.n; const moving = ctx.action !== 'idle' && ctx.action !== 'coil';
    const pt = (s) => { const k = s / sp.len; return new THREE.Vector3(Math.sin(k * 9 - t * (moving ? 3.2 : 0.6)) * 0.28 * (0.4 + k), sp.R * 0.8, -s * 0.72); };
    for (let i = 0; i < this.n; i++) { const p = pt(i * step + 0.25); this.segs[i].position.copy(p); const q = pt(i * step + 0.25 + 0.01); this.segs[i].lookAt(q.multiplyScalar(-1).add(p.clone().multiplyScalar(2))); }
    const h = pt(0.02); this.head.position.copy(h); this.head.position.y += ctx.action === 'attack' ? 0.25 : 0.05; this.head.lookAt(pt(-0.3).setY(this.head.position.y));
    this.tongue.scale.z = (t * 2.3) % 1 < 0.25 ? 1 : 0.01;
  }
  locomotion(act) { return act === 'idle' ? 0 : 0.6; }
}

// =================================================================== HUMAN ====
class Human {
  constructor(sp, seed) {
    this.sp = sp; const g = this.group = new THREE.Group();
    const r = rng(seed); const shirt = sp.coat;
    const hips = this.hips = new THREE.Group(); hips.position.y = 0.92; g.add(hips);
    const torso = this.torso = new THREE.Group(); hips.add(torso); this.body = new THREE.Group(); this.body.position.y = 0.1; torso.add(this.body);
    mesh(new THREE.BoxGeometry(0.42, 0.6, 0.24).translate(0, 0.32, 0), M(shirt), torso);
    mesh(new THREE.BoxGeometry(0.44, 0.08, 0.26).translate(0, 0.02, 0), M('#4a3a26'), torso);
    const head = this.head = new THREE.Group(); head.position.y = 0.72; torso.add(head);
    mesh(jitter(ico(0.16, 1), 0.006, seed), M(sp.skin), head).position.y = 0.14;
    const hat = mesh(CG(0.15, 0.17, 0.1, 8), M(sp.hat), head); hat.position.y = 0.3; mesh(CG(0.3, 0.3, 0.02, 10), M(sp.hat), head).position.y = 0.25;
    this.eyes = [-1, 1].map(sx => makeEye(head, 0.032, sp.iris, sx * 0.06, 0.16, 0.13, sx * 0.2, seed + sx));
    this.arms = [-1, 1].map(sx => { const a = new THREE.Group(); a.position.set(sx * 0.27, 0.58, 0); torso.add(a); mesh(cyl(0.06, 0.055, 0.32), M(shirt), a); const f = new THREE.Group(); f.position.y = -0.32; a.add(f); mesh(cyl(0.05, 0.045, 0.28), M(sp.skin), f); return { a, f }; });
    this.legsH = [-1, 1].map(sx => { const l = new THREE.Group(); l.position.set(sx * 0.11, 0, 0); hips.add(l); mesh(cyl(0.085, 0.075, 0.46), M(sp.pants), l); const k = new THREE.Group(); k.position.y = -0.46; l.add(k); mesh(cyl(0.07, 0.065, 0.4), M(sp.pants), k); mesh(new THREE.BoxGeometry(0.12, 0.08, 0.24).translate(0, -0.42, 0.05), M('#3a2a1a'), k); return { l, k }; });
    this.dims = { height: 1.8, length: 0.4, width: 0.5 };
  }
  update(t, ctx) {
    const walk = ctx.action === 'walk' || ctx.action === 'run'; const f = ctx.action === 'run' ? 2.6 : 1.6; const s = Math.sin(TAU * f * t);
    this.legsH.forEach(({ l, k }, i) => { const si = i ? -s : s; l.rotation.x = walk ? si * 0.5 : 0; k.rotation.x = walk ? Math.max(0, -Math.cos(TAU * f * t + i * Math.PI)) * 0.7 : 0; });
    this.arms.forEach(({ a, f: fa }, i) => { a.rotation.x = walk ? (i ? s : -s) * 0.45 : 0.05; fa.rotation.x = -0.3; if (ctx.action === 'point' && i === 1) { a.rotation.x = -1.4 * smooth((ctx.actionT ?? t) / 0.4); } });
    this.hips.position.y = 0.92 + (walk ? Math.abs(s) * 0.03 : Math.sin(t * 2) * 0.004);
    this.head.rotation.y = ctx.action === 'look' ? Math.sin(t * 0.8) * 0.6 : Math.sin(t * 0.4) * 0.15;
    for (const e of this.eyes) e.lid.scale.y = t % 3.4 < 0.1 ? 0.1 : 1;
  }
  locomotion(act) { return act === 'run' ? 4 : act === 'walk' ? 1.3 : 0; }
}

// ------------------------------------------------------------------ factory --
export function createAnimal(species, seed = 'a', overrides = {}) {
  const base = SPECIES[species] || SPECIES.lion;
  const sp = { ...base, ...overrides };
  const C = { quad: Quadruped, fish: Fish, turtle: Turtle, bird: Bird, penguin: Penguin, snake: Snake, human: Human }[sp.kind];
  const a = new C(sp, seed + species);
  a.species = species; a.kind = sp.kind;
  a.group.traverse(o => { if (o.isMesh) { o.castShadow = o.castShadow !== false; } });
  return a;
}

// world-space anchors used by the camera
export function anchors(animal) {
  const g = animal.group; g.updateWorldMatrix(true, true);
  const out = {};
  const wp = (obj, x = 0, y = 0, z = 0) => obj.localToWorld(new THREE.Vector3(x, y, z));
  const d = animal.dims, s = g.scale.x;
  if (animal.head) {
    const H = animal.sp.head ? animal.sp.head[0] : 0.15;
    out.head = wp(animal.head, 0, H * 0.2, animal.snoutZ ? animal.snoutZ * 0.35 : 0.1);
    out.eye = animal.eyes ? animal.eyes[0].group.localToWorld(new THREE.Vector3()).lerp(animal.eyes[1].group.localToWorld(new THREE.Vector3()), 0.5) : out.head;
    out.mouth = animal.jaw ? wp(animal.jaw, 0, 0, (animal.snoutZ || 0.2) * 0.6) : out.head;
  } else if (animal.headSeg) { out.head = wp(animal.headSeg, 0, 0, -animal.sp.len * 0.25); out.eye = out.head; out.mouth = out.head; }
  else if (animal.segs && animal.segs.length) { out.head = animal.head ? wp(animal.head) : g.localToWorld(new THREE.Vector3()); }
  const body = animal.body || animal.root || g;
  out.body = wp(body);
  if (animal.kind === 'fish') out.body = wp(animal.root, 0, 0, 0);
  out.feet = g.localToWorld(new THREE.Vector3(0, 0, 0));
  out.top = g.localToWorld(new THREE.Vector3(0, d.height / s, 0));
  out.tail = g.localToWorld(new THREE.Vector3(0, d.height * 0.4 / s, -d.length * 0.5 / s));
  if (!out.head) out.head = out.body.clone();
  if (!out.eye) out.eye = out.head.clone();
  if (!out.mouth) out.mouth = out.head.clone();
  return out;
}
