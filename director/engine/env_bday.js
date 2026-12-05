// « Anniversaires » toolkit (series « Pourquoi c'est horrible de naître en … ») :
// frontal pastel sets (maternity, living room party, grandma's pool, school gate, classroom with chalkboard,
// kitchen, checkout, front door, fête de la musique street, concert stage, bar, town-hall desk, kebab, canteen),
// night skies with animated shooting stars, close-up inserts (phone screens, cards, calendar) and their props.
import * as THREE from 'three';
import { M, box, cyl, sphere, plane, canvasTex, textTex, repeatTex, rng, shade, clamp, lerp, smooth } from './core.js';
import { car, tree, ground } from './environments.js';

const FONT = '"Poppins", sans-serif';
const PASTEL = ['#ff8a80', '#ffd23f', '#7bd389', '#64b5f6', '#b39ddb', '#ffab76', '#f48fb1'];

// ------------------------------------------------------------------ textures --
const T = {
  wood: (c = '#c8955c') => canvasTex('bd_wood' + c, 256, 256, (g, w, h) => { const r = rng('bdw' + c); g.fillStyle = c; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { g.fillStyle = shade(c, r.range(-0.08, 0.06)); g.fillRect(0, i * 32, w, 30); g.fillStyle = shade(c, -0.25); g.fillRect(0, i * 32 + 30, w, 2); g.fillRect(((i * 97) % 200) + 20, i * 32, 2, 30); } }),
  check: (a = '#f2f2f2', b = '#d9d4cc', n = 4) => canvasTex('bd_check' + a + b + n, 256, 256, (g, w, h) => { const s = w / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = (i + j) % 2 ? b : a; g.fillRect(i * s, j * s, s, s); } }),
  stripes: (a, b, n = 8, horiz = false) => canvasTex('bd_str' + a + b + n + horiz, 256, 256, (g, w, h) => { g.fillStyle = a; g.fillRect(0, 0, w, h); g.fillStyle = b; const s = w / n; for (let i = 0; i < n; i += 2) horiz ? g.fillRect(0, i * s, w, s) : g.fillRect(i * s, 0, s, h); }),
  dots: (a, b) => canvasTex('bd_dots' + a + b, 256, 256, (g, w, h) => { g.fillStyle = a; g.fillRect(0, 0, w, h); g.fillStyle = b; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.beginPath(); g.arc(32 + i * 64 + (j % 2) * 32, 32 + j * 64, 9, 0, 7); g.fill(); } }),
  brick: (c = '#a0523a') => canvasTex('bd_brick' + c, 256, 256, (g, w, h) => { g.fillStyle = '#d9c4b0'; g.fillRect(0, 0, w, h); for (let j = 0; j < 8; j++) for (let i = -1; i < 4; i++) { g.fillStyle = shade(c, ((i * 7 + j * 3) % 5) * 0.03 - 0.06); g.fillRect(i * 64 + (j % 2) * 32 + 3, j * 32 + 3, 58, 26); } }),
  tiles: (c = '#e8f0f2') => canvasTex('bd_tiles' + c, 256, 256, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); g.strokeStyle = shade(c, -0.12); g.lineWidth = 3; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, h); g.stroke(); g.beginPath(); g.moveTo(0, i * 64); g.lineTo(w, i * 64); g.stroke(); } }),
  rug: () => canvasTex('bd_rug', 512, 512, (g, w, h) => { g.fillStyle = '#26365e'; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { g.fillStyle = ['#e2553a', '#f2c14e', '#f6efe2', '#3d8f6a'][(i + j * 3) % 4]; g.save(); g.translate(32 + i * 64, 32 + j * 64); g.rotate(Math.PI / 4); g.fillRect(-14, -14, 28, 28); g.restore(); } g.strokeStyle = '#f6efe2'; g.lineWidth = 14; g.strokeRect(10, 10, w - 20, h - 20); }),
  gravel: () => canvasTex('bd_gravel', 256, 256, (g, w, h) => { const r = rng('grv'); g.fillStyle = '#d8cdb8'; g.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { g.fillStyle = r.pick(['#c4b79e', '#e6dcc8', '#b8aa90', '#efe6d6']); g.fillRect(r() * w, r() * h, 4, 3); } }),
  grass: () => canvasTex('bd_grass', 128, 128, (g, w, h) => { const r = rng('bdg'); g.fillStyle = '#8fd16a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 300; i++) { g.fillStyle = r() < 0.5 ? 'rgba(40,110,20,0.15)' : 'rgba(255,255,170,0.15)'; g.fillRect(r() * w, r() * h, 2, 5); } }),
  pave: (c = '#7d7f86') => canvasTex('bd_pave' + c, 256, 256, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); g.strokeStyle = shade(c, -0.15); g.lineWidth = 3; for (let j = 0; j < 8; j++) for (let i = -1; i < 5; i++) g.strokeRect(i * 64 + (j % 2) * 32, j * 32, 64, 32); }),
};
export const signTex = (text, bg, color, size = 120, w = 1000, h = 160) => canvasTex('bd_sign' + text + bg + color + size + w + h, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = color; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 ${size}px ${FONT}`; g.fillText(text, w / 2, h / 2 + 6); });
const repM = (tex, rx, ry, o = {}) => M('#ffffff', { map: repeatTex(tex, rx, ry), ...o });

function skyTex(o = {}) {
  return canvasTex('bd_sky' + JSON.stringify(o), 1024, 1024, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, o.top || '#0b1640'); gr.addColorStop(0.7, o.mid || '#1d2c6b'); gr.addColorStop(1, o.bottom || '#3b4a8f');
    g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rng('stars' + (o.seed || 0));
    for (let i = 0; i < (o.n || 500); i++) { const a = r.range(0.3, 1); g.fillStyle = `rgba(255,255,240,${a})`; const s = r() < 0.08 ? 3 : 1.6; g.fillRect(r() * w, r() * h * 0.92, s, s); }
    if (o.moon !== false) { const mx = (o.moonX ?? 0.28) * w, my = (o.moonY ?? 0.18) * h; g.fillStyle = 'rgba(255,250,220,0.12)'; g.beginPath(); g.arc(mx, my, 90, 0, 7); g.fill(); g.fillStyle = '#fff6cf'; g.beginPath(); g.arc(mx, my, 52, 0, 7); g.fill(); g.fillStyle = 'rgba(200,190,150,0.5)'; for (const [dx, dy, rr] of [[-14, -10, 10], [16, 8, 7], [-4, 20, 6]]) { g.beginPath(); g.arc(mx + dx, my + dy, rr, 0, 7); g.fill(); } }
  });
}

// animated shooting stars (streaks) in front of a sky plane; update(t)
function shootingStars(p, o) {
  const grp = new THREE.Group(); p.add(grp);
  const tex = canvasTex('bd_streak', 256, 32, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(0.85, 'rgba(255,250,220,0.9)'); gr.addColorStop(1, 'rgba(255,255,255,1)'); g.fillStyle = gr; g.beginPath(); g.moveTo(0, 16); g.lineTo(w - 10, 9); g.arc(w - 10, 16, 7, -Math.PI / 2, Math.PI / 2); g.lineTo(0, 16); g.fill(); });
  const r = rng('ss' + (o.seed || 0)); const items = [];
  for (let i = 0; i < (o.n || 8); i++) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(o.len || 14, (o.len || 14) * 0.09), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending }));
    m.userData = { x: r.range(o.x0 ?? -40, o.x1 ?? 40), y: r.range(o.y0 ?? 30, o.y1 ?? 70), ph: r(), sp: r.range(0.5, 0.9), ang: r.range(-0.75, -0.45) };
    m.rotation.z = m.userData.ang + Math.PI; grp.add(m); items.push(m);
  }
  grp.position.z = o.z ?? -60;
  return (t) => { for (const m of items) { const d = m.userData; const k = (t * d.sp * (o.rate || 0.5) + d.ph) % 1; const L = (o.travel || 40) * k; m.position.set(d.x - Math.cos(d.ang) * L, d.y + Math.sin(d.ang) * L, 0); m.material.opacity = Math.sin(Math.min(1, k * 1.4) * Math.PI); } };
}

function windowFrame(p, x, y, z, w, h, inside, o = {}) {
  const fm = o.frame || '#ffffff';
  box(p, w + 1, 0.5, 0.6, fm, x, y - h / 2 - 0.5, z); box(p, w + 1, 0.5, 0.6, fm, x, y + h / 2, z);
  box(p, 0.5, h + 1, 0.6, fm, x - w / 2 - 0.25, y - h / 2 - 0.5, z); box(p, 0.5, h + 1, 0.6, fm, x + w / 2 + 0.25, y - h / 2 - 0.5, z);
  if (o.cross !== false) { box(p, 0.25, h, 0.4, fm, x, y - h / 2, z); box(p, w, 0.25, 0.4, fm, x, y, z); }
  if (inside) { const pl = plane(p, w, h, inside, x, y, z - 0.3); pl.receiveShadow = false; }
}
const skyMat = (o) => new THREE.MeshBasicMaterial({ map: skyTex(o), fog: false });
const dayView = () => new THREE.MeshBasicMaterial({ fog: false, map: canvasTex('bd_dayview', 512, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#8fd3ff'); gr.addColorStop(1, '#d8f1ff'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#7cc46a'; g.beginPath(); g.ellipse(120, 470, 200, 90, 0, 0, 7); g.ellipse(400, 480, 220, 100, 0, 0, 7); g.fill(); g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(150, 120, 60, 24, 0, 0, 7); g.ellipse(360, 90, 70, 26, 0, 0, 7); g.fill(); }) });

// a frontal room: floor, back wall (with optional wainscot), side walls, ceiling. Stage at (0,0), back wall at z = -D.
function room(p, o) {
  const W = o.W || 34, D = o.D || 9, Fz = o.Fz || 22, H = o.H || 15;
  plane(p, W, D + Fz, o.floor || repM(T.wood(), 6, 6), 0, 0.01, (Fz - D) / 2, { rx: -Math.PI / 2 });
  const wall = o.wall || M(o.wallColor || '#f3e1c8');
  box(p, W, H, 0.6, wall, 0, 0, -D - 0.3, { cast: false });
  for (const sx of [-1, 1]) box(p, 0.6, H, D + Fz, o.side || wall, sx * (W / 2 + 0.3), 0, (Fz - D) / 2, { cast: false });
  box(p, W, 0.5, D + Fz, o.ceil || '#fbf6ee', 0, H, (Fz - D) / 2, { cast: false });
  if (o.wainscot) { box(p, W, o.wainscotH || 4, 0.3, o.wainscot, 0, 0, -D + 0.05, { cast: false }); box(p, W, 0.25, 0.5, shade(o.wainscot, -0.12), 0, o.wainscotH || 4, -D + 0.1, { cast: false }); }
  box(p, W, 0.5, 0.4, o.skirting || '#ffffff', 0, 0, -D + 0.25, { cast: false });
  return { stage: { x: 0, z: 0 }, interior: true, seats: [], beds: [], lampPoints: [], hemi: o.hemi ?? 1.5, sun: o.sun || [12, 30, 28], bounds: { minX: -W / 2 + 0.8, maxX: W / 2 - 0.8, minZ: -D + 0.8, maxZ: Fz + 30, maxY: H - 0.5 } };
}

// ------------------------------------------------------------------ furniture --
export function table(p, x, z, w, d, o = {}) {
  const g = new THREE.Group(); g.position.set(x, 0, z); p.add(g); const h = o.h ?? 3.2;
  const top = o.cloth === 'check' ? repM(T.check('#ffffff', '#e8433a', 2), w / 2, d / 2) : o.cloth === 'stripe' ? repM(T.stripes('#ffffff', '#6aa9e8', 8), w / 4, 1) : o.cloth === 'green' ? repM(T.check('#f4f1e8', '#9fc9a8', 2), w / 1.5, d / 1.5) : M(o.color || '#a5713f');
  box(g, w, 0.35, d, top, 0, h - 0.35, 0);
  if (o.cloth) box(g, w + 0.1, h * 0.55, d + 0.1, top, 0, h * 0.45 - 0.05, 0);
  else for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) box(g, 0.35, h - 0.35, 0.35, shade(o.color || '#a5713f', -0.2), sx * (w / 2 - 0.4), 0, sz * (d / 2 - 0.4));
  return g;
}
function chair(p, x, z, ry = 0, c = '#d9b27c') { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); box(g, 2, 0.3, 2, c, 0, 2, 0); box(g, 2, 2.6, 0.3, c, 0, 2.2, -0.9); for (const [sx, sz] of [[-0.8, -0.8], [0.8, -0.8], [-0.8, 0.8], [0.8, 0.8]]) box(g, 0.25, 2, 0.25, shade(c, -0.2), sx, 0, sz); return g; }
function shelf(p, x, y, z, w, r, n = 10) { box(p, w, 0.25, 1, '#9b6a3c', x, y, z); for (let i = 0; i < n; i++) { const bw = r.range(0.35, 0.6); box(p, bw, r.range(1, 1.5), 0.8, r.pick(['#e2553a', '#3d8f6a', '#f2c14e', '#5b7fc7', '#b07cc6', '#f08a5d']), x - w / 2 + 0.4 + i * (w - 0.8) / n, y + 0.25, z); } }
function frame(p, x, y, z, w, h, draw, key) { box(p, w + 0.4, h + 0.4, 0.2, '#c89b5a', x, y - 0.2, z); box(p, w, h, 0.25, M('#ffffff', { map: canvasTex('bd_frame' + key, 256, Math.round(256 * h / w), draw) }), x, y, z + 0.02, { cast: false }); }
function clockWall(p, x, y, z) { cyl(p, 0.9, 0.9, 0.2, '#ffffff', x, y, z, { rx: Math.PI / 2 }); const c = cyl(p, 1.0, 1.0, 0.15, '#333', x, y, z - 0.05, { rx: Math.PI / 2 }); box(p, 0.08, 0.6, 0.05, '#222', x, y, z + 0.15, { cast: false }); box(p, 0.45, 0.08, 0.05, '#222', x + 0.2, y, z + 0.15, { cast: false }); }
function plant(p, x, z, s = 1, y = 0) { const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); p.add(g); cyl(g, 0.7, 0.55, 1.2, '#d9774a', 0, 0, 0); for (let i = 0; i < 5; i++) box(g, 0.35, 1.8, 0.1, '#4caf50', Math.cos(i * 1.3) * 0.3, 1.1, Math.sin(i * 1.3) * 0.3, { rz: (i - 2) * 0.3, round: 0.08 }); return g; }
function sofa(p, x, z, ry = 0, c = '#3b5fb0', w = 8) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); box(g, w, 1.6, 3, c, 0, 0.4, 0, { round: 0.3 }); box(g, w, 3, 0.9, c, 0, 0.4, -1.3, { round: 0.3 }); for (const sx of [-1, 1]) box(g, 0.9, 2.4, 3, shade(c, -0.08), sx * (w / 2 - 0.45), 0.4, 0, { round: 0.3 }); return g; }
export function stringLights(p, x0, x1, y, z, n = 16, sag = 1.2) {
  for (let i = 0; i <= n; i++) { const t = i / n; const yy = y - Math.sin(t * Math.PI) * sag; sphere(p, 0.28, M('#fff2b8', { emissive: '#ffd77a', ei: 2.2 }), lerp(x0, x1, t), yy, z, { cast: false, seg: 8 }); }
  box(p, Math.abs(x1 - x0), 0.05, 0.05, '#333', (x0 + x1) / 2, y - sag * 0.6, z, { cast: false });
}
function buntingRow(p, x0, x1, y, z, n = 14, sag = 1.2) { for (let i = 0; i <= n; i++) { const t = i / n; const f = new THREE.Mesh(new THREE.ConeGeometry(0.55, 1.2, 3), M(PASTEL[i % PASTEL.length])); f.rotation.x = Math.PI; f.position.set(lerp(x0, x1, t), y - Math.sin(t * Math.PI) * sag - 0.6, z); p.add(f); } }

export function cake(p, x, y, z, o = {}) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(o.s || 1); p.add(g);
  const c = o.color || '#6b3e26';
  cyl(g, 1.7, 1.75, 0.15, '#ffffff', 0, 0, 0, { seg: 24 });
  cyl(g, 1.45, 1.45, 1.1, c, 0, 0.15, 0, { seg: 24 });
  cyl(g, 1.5, 1.5, 0.22, o.icing || shade(c, 0.25), 0, 1.15, 0, { seg: 24 });
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; sphere(g, 0.16, o.dots || '#ffffff', Math.cos(a) * 1.45, 1.3, Math.sin(a) * 1.45, { seg: 6, cast: false }); }
  const n = o.candles ?? 6;
  for (let i = 0; i < n; i++) {
    const a = i / Math.max(1, n) * Math.PI * 2 + 0.3, rr = n > 1 ? 0.85 : 0;
    cyl(g, 0.07, 0.07, 0.7, PASTEL[i % PASTEL.length], Math.cos(a) * rr, 1.37, Math.sin(a) * rr, { seg: 6 });
    const lit = o.lit === undefined ? true : (Array.isArray(o.lit) ? o.lit.includes(i) : o.lit);
    if (lit) { const f = sphere(g, 0.13, M('#ffcc33', { emissive: '#ffb020', ei: 3 }), Math.cos(a) * rr, 2.17, Math.sin(a) * rr, { cast: false, seg: 6 }); f.scale.y = 1.6; }
  }
  if (o.text) { const tx = canvasTex('bd_caketxt' + o.text, 512, 256, (g2, w, h) => { g2.clearRect(0, 0, w, h); g2.fillStyle = '#c2185b'; g2.font = `700 66px ${FONT}`; g2.textAlign = 'center'; const ls = o.text.split('|'); g2.fillText(ls[0], w / 2, 100); if (ls[1]) { g2.font = `500 30px ${FONT}`; g2.fillText(ls[1], w / 2, 160); } }); const m = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.2), new THREE.MeshBasicMaterial({ map: tx, transparent: true })); m.rotation.x = -Math.PI / 2; m.position.y = 1.39; g.add(m); }
  return g;
}

export function crib(p, x, z, o = {}) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g);
  const mt = M('#d8d8d8', { metal: 0.6, rough: 0.3 });
  for (const sx of [-1.5, 1.5]) for (const sz of [-0.9, 0.9]) cyl(g, 0.08, 0.08, 2.6, mt, sx, 0.3, sz, { seg: 6 });
  for (const sx of [-1.5, 1.5]) for (const sz of [-0.9, 0.9]) sphere(g, 0.25, '#444', sx, 0.25, sz, { seg: 8 });
  box(g, 3.4, 0.2, 2.2, mt, 0, 1.0, 0);
  box(g, 3.6, 1.6, 2.4, M('#eef7ff', { transparent: true, opacity: 0.55, rough: 0.1 }), 0, 2.9, 0, { cast: false });
  box(g, 3.6, 0.2, 2.4, '#ffffff', 0, 4.5, 0);
  if (o.text) { const tx = canvasTex('bd_date' + o.text, 256, 200, (c) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, 256, 200); c.fillStyle = '#e8433a'; c.fillRect(0, 0, 256, 46); c.fillStyle = '#222'; c.textAlign = 'center'; const [a, b] = o.text.split(' '); c.font = `800 92px ${FONT}`; c.fillText(a, 128, 140); c.font = `700 34px ${FONT}`; c.fillText((b || '').toUpperCase(), 128, 184); }); box(g, 1.7, 1.35, 0.08, M('#ffffff', { map: tx }), 0, 1.45, 1.25, { cast: false }); }
  return g;
}

function suitcase(p, x, z, o = {}) { const g = new THREE.Group(); g.position.set(x, o.y || 0, z); g.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0); g.scale.setScalar(o.s || 1); p.add(g); const c = o.color || '#3fbf5f'; box(g, 2.6, 3.6, 1.2, c, 0, 0.4, 0, { round: 0.25 }); for (let i = 0; i < 4; i++) box(g, 0.12, 3.4, 1.25, shade(c, -0.15), -0.9 + i * 0.6, 0.5, 0, { cast: false }); box(g, 0.15, 1.6, 0.15, '#333', -0.6, 4, -0.3); box(g, 0.15, 1.6, 0.15, '#333', 0.6, 4, -0.3); box(g, 1.35, 0.2, 0.2, '#333', 0, 5.5, -0.3); for (const sx of [-1, 1]) sphere(g, 0.25, '#222', sx, 0.25, 0, { seg: 8 }); if (o.ring) ring(g, 0, 2.2, 0.75, 1.1, o.ring); return g; }
function ring(p, x, y, z, R = 1.1, c = '#ffd23f') { const m = new THREE.Mesh(new THREE.TorusGeometry(R, R * 0.38, 10, 20), M(c)); m.position.set(x, y, z); p.add(m); for (let i = 0; i < 4; i++) { const s = new THREE.Mesh(new THREE.TorusGeometry(R, R * 0.39, 6, 3, 0.35), M('#ffffff')); s.rotation.z = i * Math.PI / 2; s.position.copy(m.position); p.add(s); } return m; }
function bbq(p, x, z, lit) { const g = new THREE.Group(); g.position.set(x, 0, z); p.add(g); for (const a of [0, 2.1, 4.2]) box(g, 0.15, 3, 0.15, '#333', Math.cos(a) * 0.8, 0, Math.sin(a) * 0.8, { rz: Math.cos(a) * 0.15 }); const b = sphere(g, 1.3, '#1f1f1f', 0, 3.4, 0, { seg: 14 }); b.scale.y = 0.6; box(g, 2.4, 0.08, 2.4, '#888', 0, 3.6, 0, { cast: false }); if (lit) for (let i = 0; i < 4; i++) box(g, 0.6, 0.3, 0.3, '#7a3b1a', -0.7 + i * 0.45, 3.7, -0.2 + (i % 2) * 0.4); return g; }
function cooler(p, x, z, c = '#e8433a') { box(p, 2, 1.4, 1.3, c, x, 0, z, { round: 0.15 }); box(p, 2.05, 0.4, 1.35, '#ffffff', x, 1.4, z, { round: 0.1 }); }
function beachBag(p, x, z) { box(p, 1.8, 1.6, 0.9, M('#ffffff', { map: repeatTex(T.stripes('#ffffff', '#3d7bd9', 6, true), 1, 1) }), x, 0, z, { round: 0.2 }); }
function ball(p, x, y, z, R = 0.6) { const b = sphere(p, R, M('#ffffff', { map: canvasTex('bd_ball', 128, 64, (g) => { const c = ['#e8433a', '#ffffff', '#3d7bd9', '#ffffff', '#ffd23f', '#ffffff']; c.forEach((col, i) => { g.fillStyle = col; g.fillRect(i * 22, 0, 22, 64); }); }) }), x, y + R, z, { seg: 16 }); return b; }

function bike(p, x, y, z, ry = 0, c = '#2b5fd0') { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; p.add(g); for (const sx of [-1.3, 1.3]) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.85, 0.1, 6, 16), M('#222')); w.position.set(sx, 0.85, 0); g.add(w); } box(g, 2.6, 0.15, 0.15, c, 0, 1.4, 0, { rz: 0.1 }); box(g, 0.15, 1.2, 0.15, c, 0.3, 0.9, 0, { rz: -0.4 }); box(g, 0.8, 0.15, 0.4, '#222', -0.3, 2.0, 0); box(g, 0.15, 0.15, 1.2, '#222', 1.2, 2.2, 0); return g; }
function familyCar(p, x, z, ry, r, o = {}) {
  const c = car(p, x, z, ry, r, o.color || '#2e5da8');
  if (o.roof !== false) { box(c, 3.6, 1.2, 5.5, '#2b2b2b', 0, 3.9, -0.6, { round: 0.4 }); bike(c, 0, 5.2, 0.5, Math.PI / 2, '#e8433a'); }
  if (o.open) { box(c, 4.2, 0.2, 3.2, o.color || '#2e5da8', 0, 4.4, -5.6, { rx: -1.0 }); suitcase(c, -0.9, -3.8, { s: 0.45, y: 1.6, color: '#3fbf5f' }); suitcase(c, 0.9, -3.8, { s: 0.45, y: 1.6, color: '#f0a03c' }); }
  return c;
}
function facade(p, x, z, o = {}) {
  const g = new THREE.Group(); g.position.set(x, 0, z); p.add(g); const w = o.w || 16, h = o.h || 12;
  box(g, w, h, 8, o.color || '#f3e6c6', 0, 0, 0);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(w * 0.74, 5, 4), M(o.roof || '#c9553d')); roof.rotation.y = Math.PI / 4; roof.position.set(0, h + 2.5, 0); roof.scale.z = 0.55; g.add(roof);
  for (const [wx, wy] of [[-w / 4, h * 0.66], [w / 4, h * 0.66], [w / 4, h * 0.2]]) { box(g, 2.6, 3, 0.3, o.night ? M('#ffd27a', { emissive: '#ffb84a', ei: 1.2 }) : M('#a9d8f5', { rough: 0.1 }), wx, wy, 4.05, { cast: false }); box(g, 3.6, 0.3, 0.6, '#ffffff', wx, wy - 0.3, 4.1); for (const sx of [-1, 1]) box(g, 1.1, 3.2, 0.2, o.shutter || '#4a9bd9', wx + sx * 1.9, wy, 4.1); }
  box(g, 2.6, 5.2, 0.4, o.door || '#7a4b2a', -w / 4, 0, 4.05);
  return g;
}

// ===================================================================== SETS ==

// maternity room: bassinet with date card, bed corner, window (night/day), fan, lavender.
function maternite(p, r, night, o = {}) {
  const info = room(p, { W: 30, D: 6, H: 15, wallColor: o.wall || '#f6c9a6', wainscot: '#8fa3b8', wainscotH: 4.2, floor: repM(T.check('#b98a64', '#a87a56', 2), 8, 8) });
  windowFrame(p, -3, 10.5, -5.85, 8, 6.5, o.day ? dayView() : skyMat({ seed: 1, moonX: 0.35, moonY: 0.3 }));
  if (!o.day) info.extraLights = [{ color: '#ffe6c0', intensity: 120, pos: [0, 11, 4], dist: 30 }];
  box(p, 1.6, 0.25, 1.2, '#ffffff', -6.4, 7.0, -5.3); cyl(p, 0.5, 0.4, 0.9, '#9aa7b6', -6.4, 7.25, -5.3); for (let i = 0; i < 7; i++) box(p, 0.08, 1.6, 0.08, '#9b7fd6', -6.6 + i * 0.07, 8.1, -5.3, { rz: (i - 3) * 0.12, cast: false });
  // hospital bed edge (left)
  box(p, 8, 2.6, 6, '#e9e9ee', -13, 0.8, -1); box(p, 8, 1, 6, '#ffffff', -13, 3.4, -1, { round: 0.3 }); box(p, 0.4, 2, 6, '#c9c9d1', -9, 2.2, -1);
  // fan (right)
  const f = new THREE.Group(); f.position.set(7.5, 0, -3.5); p.add(f); cyl(f, 1.2, 1.4, 0.3, '#e0e0e0', 0, 0, 0); cyl(f, 0.15, 0.15, 5.2, '#e0e0e0', 0, 0.3, 0); const fan = new THREE.Mesh(new THREE.TorusGeometry(1.6, 0.12, 6, 24), M('#e0e0e0')); fan.position.set(0, 6.4, 0); f.add(fan); for (let i = 0; i < 3; i++) box(f, 0.5, 1.3, 0.1, '#bfe3ff', 0, 6.4, 0.05, { rz: i * 2.1 });
  // door on the right
  box(p, 4.6, 9.5, 0.4, '#f2e6d2', 11.5, 0, -5.7); box(p, 4, 9, 0.3, '#e7d6bc', 11.5, 0, -5.55); cyl(p, 0.5, 0.5, 0.2, '#bde0ff', 11.5, 6.3, -5.35, { rx: Math.PI / 2 });
  if (o.crib !== false) crib(p, o.cribX ?? -1.5, o.cribZ ?? 1.4, { text: o.date || '12 août' });
  if (o.calendar) wallDate(p, -11, 11.5, -5.6, o.calendar);
  return info;
}
function wallDate(p, x, y, z, text) { const tx = canvasTex('bd_wdate' + text, 256, 220, (c) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, 256, 220); c.fillStyle = '#5aa0d8'; c.fillRect(0, 0, 256, 40); c.fillStyle = '#333'; c.textAlign = 'center'; const [a, b] = text.split(' '); c.font = `800 100px ${FONT}`; c.fillText(a, 128, 150); c.font = `700 36px ${FONT}`; c.fillText((b || '').toUpperCase(), 128, 200); }); box(p, 3, 2.6, 0.12, M('#ffffff', { map: tx }), x, y - 1.3, z, { cast: false }); }

// night sky seen through a window (radiator + towel below) or full sky over rooftops
function fenetreNuit(p, r, night, o = {}) {
  const info = room(p, { W: 30, D: 6, H: 26, wallColor: '#eadfcd', floor: M('#cbb89e') });
  const sky = plane(p, 40, 34, skyMat({ seed: 3, moonX: 0.3, moonY: 0.18, n: 700 }), 0, 15, -40); sky.receiveShadow = false;
  // town silhouettes with lit windows
  for (let i = 0; i < 9; i++) { const x = -18 + i * 4.6, h = 4 + (i * 37 % 5); box(p, 4.2, h, 2, '#18224f', x, 2, -30, { cast: false }); for (let k = 0; k < 3; k++) if ((i + k) % 2) box(p, 0.6, 0.6, 0.1, M('#ffd27a', { emissive: '#ffb84a', ei: 1.5 }), x - 1 + k, 2 + h * 0.5, -28.95, { cast: false }); }
  info.update = shootingStars(p, { z: -36, x0: -10, x1: 25, y0: 18, y1: 30, len: 6, travel: 18, n: o.stars ?? 5, rate: 0.9 });
  // wall with a big window hole: four wall slabs
  const wm = M('#eadfcd'); box(p, 30, 6, 0.6, wm, 0, 0, -6.3, { cast: false }); box(p, 30, 6, 0.6, wm, 0, 20, -6.3, { cast: false }); box(p, 7, 14, 0.6, wm, -11.5, 6, -6.3, { cast: false }); box(p, 7, 14, 0.6, wm, 11.5, 6, -6.3, { cast: false });
  const back = p.children.find(m => m.isMesh && Math.abs(m.position.z + 6.3) < 0.01 && m.geometry.parameters?.height === 26); if (back) back.visible = false;
  windowFrame(p, 0, 13, -6.1, 16, 14, null, { frame: '#f6f2ea' });
  // radiator + striped towel
  for (let i = 0; i < 10; i++) box(p, 0.6, 3, 0.6, '#f2f2f2', -4.5 + i * 1, 1.4, -5.4, { round: 0.15 });
  box(p, 4, 2.2, 0.1, repM(T.stripes('#ffffff', '#3d7bd9', 8, true), 1, 1), 2, 2.4, -4.95, { cast: false });
  box(p, 4, 0.5, 0.2, '#ffd23f', 2, 3.2, -4.9, { cast: false });
  info.hemi = 1.1;
  return info;
}

function cielEtoiles(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: '#0d1a48', sun: [10, 40, 30], hemi: 0.9, sunIntensity: 0.6 };
  const sky = plane(p, 260, 160, skyMat({ seed: 5, moonX: o.moonX ?? 0.75, moonY: 0.14, n: 900, moon: o.moon }), 0, 50, -90); sky.receiveShadow = false;
  info.update = shootingStars(p, { z: -80, x0: -60, x1: 90, y0: 40, y1: 110, len: 16, travel: 60, n: o.stars ?? 12, rate: 0.7 });
  // rooftops + string lights
  const cols = ['#e9c9a0', '#d9a77c', '#f1dcbb', '#c98e68'];
  for (let i = 0; i < 9; i++) { const x = -40 + i * 10, h = 8 + (i * 31 % 5); const g = new THREE.Group(); g.position.set(x, 0, -24 - (i % 2) * 6); p.add(g); box(g, 9, h, 8, cols[i % 4]); const rf = new THREE.Mesh(new THREE.ConeGeometry(6.6, 3, 4), M('#3a3f5c')); rf.rotation.y = Math.PI / 4; rf.position.y = h + 1.5; rf.scale.z = 0.7; g.add(rf); for (const wx of [-2.2, 2.2]) box(g, 1.8, 2.2, 0.2, (i + wx > 0) ? M('#ffd27a', { emissive: '#ffb84a', ei: 1.6 }) : M('#2b3560'), wx, h * 0.45, 4.05, { cast: false }); }
  for (let k = 0; k < 3; k++) stringLights(p, -40, 40, 12 - k, -12 - k * 6, 26, 1.6);
  plane(p, 300, 200, M('#2a2f4a'), 0, 0, 0, { rx: -Math.PI / 2 });
  if (o.terrace) { plane(p, 40, 30, repM(T.wood('#a57a50'), 6, 6), 0, 0.03, 4, { rx: -Math.PI / 2 }); bbq(p, o.bbqX ?? 0, -3, true); info.extraLights = [{ color: '#ffcf8a', intensity: 380, pos: [0, 10, 6], dist: 40 }]; info.hemi = 1.2; }
  return info;
}

// top-down terrace: planks, striped beach towels, plates (camera from above)
function terrasseTop(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: '#1a2148', sun: [5, 60, 10], hemi: 1.5, sunIntensity: 0.4, extraLights: [{ color: '#ffe0b0', intensity: 500, pos: [0, 16, 4], dist: 40 }] };
  plane(p, 60, 60, repM(T.wood('#a8784c'), 8, 8), 0, 0, 0, { rx: -Math.PI / 2 });
  for (const [x, c] of (o.towels || [[0, '#3d7bd9']])) box(p, 4.2, 0.08, 9, repM(T.stripes('#ffffff', c, 8), 1, 1), x, 0.02, 0.6, { cast: false });
  for (let i = 0; i < 4; i++) { cyl(p, 0.9, 0.9, 0.12, '#ffffff', -5 + i * 3.2, 0.03, -6.8, { seg: 18 }); cyl(p, 0.6, 0.6, 0.15, '#f2c14e', -5 + i * 3.2, 0.1, -6.8, { seg: 18 }); }
  return info;
}

// house front with the packed family car (holiday departure)
function maisonDepart(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], sun: [25, 50, 35], hemi: 1.45 };
  ground(p, repM(T.gravel(), 80, 80));
  facade(p, 6, -16, { w: 18, h: 13, color: '#f1e2bd', roof: '#cf5a3c', shutter: '#5aa0d8', night });
  facade(p, -18, -20, { w: 14, h: 10, color: '#efc9a7', roof: '#b84c33', shutter: '#e0a33a', night });
  for (let i = -30; i < 30; i += 2) box(p, 0.25, 2.6, 0.25, '#ffffff', i, 0, -9, { cast: false }); box(p, 60, 0.3, 0.2, '#ffffff', 0, 2.2, -9, { cast: false });
  for (const [x, z, s] of [[-28, -14, 1.2], [20, -14, 1.1], [-10, -30, 1.4]]) tree(p, x, z, r, s, 'round');
  familyCar(p, o.carX ?? -9, o.carZ ?? -3, o.carRy ?? 0.25, r, { color: '#3f6fb5', open: o.open !== false });
  if (o.gear !== false) { cooler(p, -4, 3.5); beachBag(p, -1.5, 4.5); ball(p, 4, 0, 5); ring(p, 2, 0.4, 6, 0.9, '#ffd23f').rotation.x = -Math.PI / 2; suitcase(p, 6.5, 3, { s: 0.6, color: '#3fbf5f' }); bike(p, 9, 0, 1, 0.2, '#e8433a'); for (let i = 0; i < 6; i++) box(p, 0.5, 0.3, 0.3, r.pick(PASTEL), -6 + i * 0.6, 0, 7.5); }
  if (o.bbq) bbq(p, 8, 2, false);
  return info;
}

// pastel living room for parties; opts: table (cake), sofa, rug, balloons, bunting, night window, winter
function salonFete(p, r, night, o = {}) {
  const info = room(p, { W: 34, D: 7, H: 15, wallColor: o.wall || '#d9efe3', wainscot: o.wainscot || '#e9dcc4', wainscotH: 4.5, floor: repM(T.wood('#d6b384'), 6, 6) });
  windowFrame(p, o.winX ?? 2, 10.5, -6.85, 8, 6, (night || o.nightWin) ? skyMat({ seed: 8, moon: false }) : dayView());
  shelf(p, -9, 12.5, -6.4, 7, r, 10); shelf(p, 10.5, 12.5, -6.4, 6, r, 8);
  clockWall(p, -3.5, 12.3, -6.65);
  frame(p, -10, 8, -6.75, 2.6, 3.2, (g, w, h) => { g.fillStyle = '#f6a24a'; g.fillRect(0, 0, w, h); g.fillStyle = '#7b3fe4'; g.fillRect(w * 0.3, h * 0.55, w * 0.4, h * 0.45); g.fillStyle = '#f2c9a0'; g.fillRect(w * 0.32, h * 0.25, w * 0.36, h * 0.3); }, 'portrait');
  { const m = new THREE.Mesh(new THREE.TorusGeometry(1.6, 0.25, 8, 24), M('#c89b5a')); m.position.set(11, 8.6, -6.7); m.scale.y = 1.25; p.add(m); const gl = new THREE.Mesh(new THREE.CircleGeometry(1.6, 24), M('#dff3ff', { rough: 0.05, metal: 0.3 })); gl.position.set(11, 8.6, -6.75); gl.scale.y = 1.25; p.add(gl); }
  for (let i = 0; i < 6; i++) box(p, 0.9, 1.1, 0.05, PASTEL[i], -13 + i * 1.1, 13.2, -6.6, { cast: false });
  if (o.bunting !== false) buntingRow(p, -15, 15, 14.5, -6.3, 20, 1.4);
  if (o.balloons) for (let i = 0; i < 3; i++) { sphere(p, 0.9, PASTEL[(i * 2) % 7], 13 + i * 0.9, 10 + (i % 2), -5.5, { seg: 14 }); }
  if (o.rug) plane(p, 22, 10, M('#ffffff', { map: T.rug() }), 0, 0.03, 4, { rx: -Math.PI / 2 });
  if (o.sofa) sofa(p, o.sofaX ?? 0, -3.8, 0, o.sofaColor || '#3b5fb0', o.sofaW || 10);
  if (o.table) { table(p, o.tableX ?? 0, o.tableZ ?? 2.5, o.tableW ?? 9, 4, { cloth: o.cloth || 'stripe' }); if (o.cake !== false) cake(p, o.tableX ?? 0, 3.2, o.tableZ ?? 2.5, { candles: o.candles ?? 6, color: o.cakeColor || '#5a3020', icing: '#7a4028' }); }
  if (o.plant !== false) plant(p, -15, -4.5, 1.3);
  return info;
}

// grandma's pool: checkered table, pergola with wisteria, pool with floats
function piscine(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], sun: [15, 50, 30], hemi: 1.5 };
  ground(p, repM(T.tiles('#f4efe6'), 60, 60));
  box(p, 60, 16, 1, '#fbfaf5', 0, 0, -12); for (const x of [-12, 12]) { box(p, 7, 7, 0.4, M('#b9e0ff', { rough: 0.1 }), x, 5, -11.45, { cast: false }); box(p, 7.6, 0.4, 0.8, '#ffffff', x, 4.8, -11.4); }
  box(p, 40, 0.5, 6, '#a5713f', 0, 15, -9); for (const x of [-18, -6, 6, 18]) box(p, 0.5, 15, 0.5, '#a5713f', x, 0, -6.5);
  for (let i = 0; i < 26; i++) { const x = -19 + i * 1.5; const g = box(p, 0.9, r.range(1.5, 3), 0.9, r.pick(['#b49be0', '#9c7fd6', '#c7b2ec']), x, 12.8 - (i % 3) * 0.4, -8 + (i % 2), { round: 0.35, cast: false }); }
  // pool in front (z > 4)
  box(p, 60, 0.3, 14, '#bfe6f5', 0, -0.25, 15, { cast: false }); const water = plane(p, 58, 12, M('#3ab0e8', { rough: 0.05, metal: 0.1, emissive: '#1a7fc0', ei: 0.15 }), 0, -0.05, 15, { rx: -Math.PI / 2 });
  ring(p, -6, 0.3, 13, 1.2, '#ff5a4a').rotation.x = -Math.PI / 2; ring(p, 9, 0.3, 17, 1.0, '#ffd23f').rotation.x = -Math.PI / 2; ball(p, 3, -0.2, 18);
  box(p, 9, 0.6, 1.2, '#ff5ab0', -14, 0, 20, { round: 0.3, ry: 0.3 });
  if (o.table !== false) { table(p, 0, 3, 14, 4, { cloth: 'check' }); cake(p, o.cakeX ?? 0, 3.2, 3, { candles: o.candles ?? 9, color: '#fff3e6', icing: '#ffffff', dots: '#f48fb1', s: 1.1 }); for (let i = 0; i < 5; i++) cyl(p, 0.28, 0.25, 0.9, M('#dff3ff', { transparent: true, opacity: 0.6 }), -6 + i * 3, 3.2, 4.2); }
  if (o.lounger) { const g = new THREE.Group(); g.position.set(0, 0, -2); p.add(g); box(g, 4.4, 1.2, 9, '#ffffff', 0, 0.8, 0); box(g, 4.2, 0.3, 8.6, repM(T.stripes('#ffffff', '#3d7bd9', 8), 1, 1), 0, 2.0, 0); const bk = box(g, 4.2, 6, 0.4, repM(T.stripes('#ffffff', '#3d7bd9', 8), 1, 1), 0, 1.8, -4.2); bk.rotation.x = -0.35; }
  return info;
}

// school gate: building with clock, green fence, autumn leaves
function ecole(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], sun: [20, 50, 35], hemi: 1.5 };
  ground(p, repM(T.tiles('#d9d4cc'), 50, 50));
  const g = new THREE.Group(); g.position.set(0, 0, -32); p.add(g);
  box(g, 60, 18, 12, '#f3ead6'); box(g, 62, 1, 13, '#e5d9bf', 0, 18, 0); box(g, 14, 7, 10, '#f3ead6', 0, 18, 0); const rf = new THREE.Mesh(new THREE.ConeGeometry(10, 5, 4), M('#b84c33')); rf.rotation.y = Math.PI / 4; rf.scale.z = 0.7; rf.position.y = 27.5; g.add(rf);
  cyl(g, 2, 2, 0.4, '#ffffff', 0, 21.5, 5.2, { rx: Math.PI / 2 }); box(g, 0.15, 1.4, 0.1, '#222', 0, 21.5, 5.5); box(g, 1, 0.15, 0.1, '#222', 0.4, 21.5, 5.5);
  for (let i = 0; i < 8; i++) for (let k = 0; k < 2; k++) box(g, 3.4, 4, 0.3, M('#a9d8f5', { rough: 0.1 }), -26 + i * 7.4, 3 + k * 7.5, 6.05, { cast: false });
  box(g, 18, 1.8, 0.3, M('#ffffff', { map: signTex(o.sign || 'ÉCOLE', '#2f6d4a', '#ffffff', 110, 1000, 140) }), 0, 14.5, 6.1, { cast: false });
  // fence + gate
  for (let x = -30; x <= 30; x += 1.2) if (Math.abs(x) > 5 || o.gateClosed) box(p, 0.22, 6, 0.22, '#2f6d4a', x, 0, -10, { cast: false });
  box(p, 60, 0.35, 0.3, '#2f6d4a', 0, 5.6, -10); box(p, 60, 0.35, 0.3, '#2f6d4a', 0, 1, -10);
  for (const x of [-5.5, 5.5]) box(p, 1, 7.5, 1, '#e5d9bf', x, 0, -10);
  for (const [x, z, s] of [[-14, -16, 1.1], [14, -16, 1.2], [-24, -20, 1.0], [24, -20, 1.0]]) tree(p, x, z, r, s, 'round');
  for (let i = 0; i < 120; i++) { const l = box(p, 0.35, 0.04, 0.25, r.pick(['#e2a13a', '#d4762c', '#f2c14e', '#b85a2a']), r.range(-25, 25), 0.02, r.range(-9, 14), { cast: false }); l.rotation.y = r() * 6; }
  return info;
}

// classroom with green chalkboard (text), teacher desk, pupils' desks
function classe(p, r, night, o = {}) {
  const info = room(p, { W: 34, D: 7, H: 16, wallColor: o.wall || '#f6e7b8', wainscot: '#c99a64', wainscotH: 3.5, floor: repM(T.wood('#b8865a'), 6, 6) });
  const bt = canvasTex('bd_board' + (o.board || ''), 1024, 560, (g, w, h) => { g.fillStyle = '#2e5b46'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.75)'; g.lineWidth = 6; if (!o.board) for (let j = 0; j < 6; j++) { g.beginPath(); for (let i = 0; i <= 40; i++) g.lineTo(40 + i * 22, 70 + j * 75 + (i % 2 ? 10 : -10)); g.stroke(); } else { g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.font = `800 ${Math.min(200, 1600 / Math.max(4, o.board.length))}px ${FONT}`; g.fillText(o.board, w / 2, h / 2 + 50); g.beginPath(); for (let i = 0; i <= 40; i++) g.lineTo(40 + i * 24, 60 + (i % 2 ? 12 : -12)); g.stroke(); } });
  box(p, 20, 9.4, 0.5, '#7a5230', o.boardX ?? 0, 5.3, -6.7); box(p, 19, 8.6, 0.3, M('#ffffff', { map: bt }), o.boardX ?? 0, 5.7, -6.4, { cast: false });
  box(p, 20, 0.4, 0.9, '#7a5230', o.boardX ?? 0, 5.2, -6.2); for (let i = 0; i < 3; i++) box(p, 0.6, 0.2, 0.2, '#ffffff', -4 + i * 1.2, 5.6, -6.0);
  shelf(p, 14, 9, -6.4, 5, r, 7); shelf(p, 14, 6, -6.4, 5, r, 7);
  if (o.desk !== false) { const d = new THREE.Group(); d.position.set(o.deskX ?? 0, 0, o.deskZ ?? -1.5); p.add(d); box(d, 9, 3.6, 3.6, '#8a5a30'); box(d, 9.4, 0.3, 4, '#a5713f', 0, 3.6, 0); for (const x of [-2.8, 1.5]) box(d, 2.4, 0.2, 0.1, '#d9d9d9', x, 2.2, 1.85); for (let i = 0; i < 4; i++) box(d, 1.8, 0.12, 2.4, '#ffffff', -3 + i * 0.05, 3.9 + i * 0.12, 0); plant(d, 2.8, 0.5, 0.6, 3.9); cyl(d, 0.35, 0.3, 1, '#e8433a', 3.8, 3.9, 0.6); }
  { const bw = plane(p, 40, 16, M(o.wall || '#f6e7b8'), 0, 8, 19, { ry: Math.PI }); bw.receiveShadow = false; const wb = plane(p, 40, 3.5, M('#c99a64'), 0, 1.75, 18.95, { ry: Math.PI }); wb.receiveShadow = false;
    for (let i = 0; i < 4; i++) { const pp = plane(p, 3, 4, M(PASTEL[i % 7]), -12 + i * 8, 9, 18.9, { ry: Math.PI }); pp.receiveShadow = false; } }
  if (o.pupils) for (let row = 0; row < 2; row++) for (let i = -1; i <= 1; i++) { const x = i * 7, z = 5 + row * 6; table(p, x, z, 5, 2.6, { color: '#c9a06a', h: 3.0 }); chair(p, x, z + 2.4, Math.PI, '#e8433a'); }
  return info;
}

// kitchen: fridge with magnets, wall calendar, window, pendant lamp, table
function cuisine(p, r, night, o = {}) {
  const info = room(p, { W: 34, D: 7, H: 16, wallColor: o.wall || '#f2ecdf', floor: repM(T.check('#efe4d0', '#c9a98a', 2), 10, 10) });
  box(p, 34, 5, 0.3, repM(T.tiles('#dff0ee'), 8, 1.2), 0, 3.6, -6.8, { cast: false });
  box(p, 12, 3.6, 3, '#d7c6a4', -10, 0, -5.2); box(p, 12.2, 0.3, 3.2, '#efe9dc', -10, 3.6, -5.2); box(p, 12, 3, 1.8, '#d7c6a4', -10, 10, -6, { cast: false });
  const fr = new THREE.Group(); fr.position.set(10, 0, -5); p.add(fr); box(fr, 4.6, 11, 3.4, '#f7f7f7', 0, 0, 0, { round: 0.3 }); box(fr, 0.2, 2.6, 0.3, '#b0b0b0', -1.8, 6.5, 1.75); for (let i = 0; i < 6; i++) box(fr, 0.8, 0.8, 0.1, PASTEL[i], -1 + (i % 3) * 0.9, 8 + Math.floor(i / 3) * 1.2, 1.72, { cast: false }); box(fr, 2.2, 2.6, 0.08, '#ffffff', 0.6, 4.6, 1.72, { cast: false });
  windowFrame(p, -1, 11, -6.6, 7, 5, night ? skyMat({ seed: 9, moon: false }) : dayView(), { frame: '#9cc7a8' });
  cyl(p, 0.05, 0.05, 3, '#333', 0, 12.5, 2); const sh = new THREE.Mesh(new THREE.ConeGeometry(1.6, 1.3, 16, 1, true), M('#4a8a6a', { side: THREE.DoubleSide })); sh.position.set(0, 12.1, 2); p.add(sh); sphere(p, 0.4, M('#fff3c8', { emissive: '#ffe9a0', ei: 2 }), 0, 11.5, 2, { cast: false });
  if (o.calendar !== false) wallCalendar(p, -6, 12.6, -6.6, o.calendar || '2');
  if (o.table !== false) { const tz = o.tableZ ?? 2.2, th = o.tableH ?? 2.7; table(p, 0, tz, o.tableW ?? 10, o.tableD ?? 3.4, { cloth: 'green', h: th }); chair(p, -6.5, tz, Math.PI / 2, '#a5713f'); chair(p, 6.5, tz, -Math.PI / 2, '#a5713f'); if (o.cake) cake(p, o.cakeX ?? 0, th, tz - 0.2, { candles: o.candles ?? 1, color: '#d9a35a', icing: '#ffffff', s: o.cakeS ?? 0.75 }); }
  return info;
}
function wallCalendar(p, x, y, z, day) { const tx = canvasTex('bd_cal' + day, 256, 320, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 256, 320); c.fillStyle = '#9fd0e8'; c.fillRect(0, 0, 256, 90); c.fillStyle = '#e3a66a'; c.fillRect(60, 30, 140, 50); c.fillStyle = '#555'; c.font = `600 22px ${FONT}`; for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) { const d = j * 7 + i - 1; if (d < 1 || d > 30) continue; c.fillText(String(d), 14 + i * 34, 130 + j * 40); if (String(d) === String(day)) { c.strokeStyle = '#2e9e4f'; c.lineWidth = 4; c.beginPath(); c.arc(24 + i * 34, 122 + j * 40, 17, 0, 7); c.stroke(); } } }); box(p, 3.2, 4, 0.12, M('#ffffff', { map: tx }), x, y - 4, z, { cast: false }); }

// checkout of the supermarket: conveyor, register, shelves
function caisse(p, r, night, o = {}) {
  const info = room(p, { W: 36, D: 9, H: 15, wallColor: '#f4f1ea', floor: repM(T.tiles('#eef0f2'), 8, 8) });
  for (let k = 0; k < 2; k++) { const x = k ? 9 : -9; box(p, 12, 10, 2.4, '#e8e2d6', x, 0, -7.2); for (let s = 0; s < 4; s++) { box(p, 12, 0.25, 2.4, '#c9c1b2', x, 1.6 + s * 2.4, -7); for (let i = 0; i < 9; i++) box(p, 1, r.range(1.2, 1.9), 1, r.pick(['#e8433a', '#f2c14e', '#5aa0d8', '#7bd389', '#ff9f5a', '#b39ddb', '#ffffff']), x - 5 + i * 1.25, 1.85 + s * 2.4, -6.6); } }
  const c = new THREE.Group(); c.position.set(0, 0, 2.4); p.add(c); box(c, 16, 2.8, 3, '#2f2f38'); box(c, 15, 0.15, 2.4, '#1b1b1b', -1, 2.8, 0); box(c, 2.4, 1.6, 1.6, '#d9d9d9', 6.4, 2.8, 0); box(c, 1.8, 1.2, 0.1, M('#5ad1ff', { emissive: '#4ab0ff', ei: 0.6 }), 6.4, 4.6, 0.3, { cast: false });
  for (let i = 0; i < (o.items ?? 8); i++) box(c, 1.1, r.range(0.6, 1.6), 1, PASTEL[i % 7], -6 + i * 1.3, 2.95, r.range(-0.4, 0.4));
  for (let i = 0; i < 8; i++) box(p, 1.4, 0.6, 0.6, PASTEL[i % 7], -8 + i * 2.2, 13, -6.5, { cast: false });
  return info;
}
function caddie(p, x, z, ry = 0, items = 6, r = rng('cad')) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); const m = M('#c7cdd4', { metal: 0.6, rough: 0.35 }); box(g, 3.2, 2.4, 4.4, M('#c7cdd4', { metal: 0.5, rough: 0.4, transparent: true, opacity: 0.55 }), 0, 1.8, 0); for (const sx of [-1.4, 1.4]) for (const sz of [-1.9, 1.9]) { box(g, 0.15, 1.8, 0.15, m, sx, 0.3, sz); sphere(g, 0.3, '#333', sx, 0.3, sz, { seg: 8 }); } box(g, 3.4, 0.25, 0.25, '#e8433a', 0, 4.4, -2.6); for (let i = 0; i < items; i++) box(g, r.range(0.8, 1.2), r.range(0.8, 1.6), r.range(0.8, 1.2), PASTEL[i % 7], r.range(-0.9, 0.9), 2.1, r.range(-1.4, 1.4)); return g; }

// entrance: front door open to the bright outside
function entree(p, r, night, o = {}) {
  const info = room(p, { W: 30, D: 6, H: 15, wallColor: o.wall || '#efe2cf', floor: repM(T.check('#efe4d0', '#c9a98a', 2), 8, 8) });
  const out = plane(p, 60, 30, dayView(), 0, 12, -40); out.receiveShadow = false; plane(p, 40, 34, repM(T.gravel(), 8, 8), 0, 0.005, -23, { rx: -Math.PI / 2 }); box(p, 2, 6, 2, '#7cc46a', -6, 0, -26, { round: 0.8 }); box(p, 2.4, 5, 2.4, '#6ab85a', 7, 0, -30, { round: 0.9 });
  const back = p.children.find(m => m.isMesh && Math.abs(m.position.z + 6.3) < 0.01); if (back) back.visible = false;
  const wm = M(o.wall || '#efe2cf'); box(p, 11, 15, 0.6, wm, -9.5, 0, -6.3, { cast: false }); box(p, 11, 15, 0.6, wm, 9.5, 0, -6.3, { cast: false }); box(p, 8, 5, 0.6, wm, 0, 10, -6.3, { cast: false });
  box(p, 0.4, 10, 0.8, '#ffffff', -4.2, 0, -6.1); box(p, 0.4, 10, 0.8, '#ffffff', 4.2, 0, -6.1); box(p, 8.8, 0.4, 0.8, '#ffffff', 0, 10, -6.1);
  const door = box(p, 0.3, 9.6, 3.8, o.door || '#4a7fc0', -4, 0, -4.2);
  box(p, 1.6, 0.2, 4, '#7a4b2a', -11, 6, -5.6); for (let i = 0; i < 4; i++) box(p, 0.3, 2.2, 0.3, '#555', -12.2 + i * 0.8, 3.6, -5.3);
  plant(p, 9, -4.5, 1.2);
  return info;
}

// fête de la musique street at night (or day): facades with balconies, bunting, string lights; opt maternity building / stage
function rueMusique(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: night ? '#16214f' : '#bfe3ff', sun: [20, 50, 30], hemi: night ? 1.7 : 1.4, sunIntensity: night ? 1.0 : undefined,
    extraLights: night ? [{ color: '#ffd9a0', intensity: 700, pos: [0, 15, 10], dist: 60 }, { color: '#ff9ad5', intensity: 250, pos: [-12, 12, 4], dist: 40 }] : undefined };
  ground(p, repM(T.pave(night ? '#6a6d80' : '#9a9ca6'), 60, 60));
  if (night) { const sky = plane(p, 300, 160, skyMat({ seed: 11, moonX: 0.8, moonY: 0.12, top: '#140c3c', mid: '#2c1d6b', bottom: '#5a3a8f' }), 0, 60, -80); sky.receiveShadow = false; }
  const cols = ['#f3ead6', '#efd9c0', '#e9e1f0', '#f6e3c8', '#e3ecdf'];
  for (let i = -3; i <= 3; i++) {
    const x = i * 13, h = 26 + (i * 17 % 3) * 2; const g = new THREE.Group(); g.position.set(x, 0, -14); p.add(g);
    box(g, 12.6, h, 8, cols[(i + 10) % 5]); box(g, 13, 1, 8.6, '#d8cdb8', 0, h, 0);
    for (let fl = 0; fl < 4; fl++) for (const wx of [-3.4, 0, 3.4]) { const lit = night && ((i + fl + wx) % 2 !== 0); box(g, 2.2, 3.6, 0.3, lit ? M('#ffd27a', { emissive: '#ffb84a', ei: 1.4 }) : M('#3c4a7a', { rough: 0.2 }), wx, 6 + fl * 5, 4.05, { cast: false }); if (fl > 0) { box(g, 2.8, 0.25, 1, '#f4f1ea', wx, 6 + fl * 5 - 0.3, 4.5); box(g, 2.8, 1, 0.1, '#2b2b2b', wx, 6 + fl * 5 - 0.1, 5); } }
    box(g, 12.6, 4.8, 0.3, (i % 2) ? '#7a2a3a' : '#2f5d4a', 0, 0, 4.05, { cast: false });
  }
  if (o.sign) box(p, 16, 2.4, 0.4, M('#ffffff', { map: signTex(o.sign, '#2f6d4a', '#ffffff', 100, 1100, 170) }), o.signX ?? 0, 12.5, -9.7, { cast: false });
  for (let k = 0; k < 3; k++) { stringLights(p, -26, 26, 17 - k, -6 + k * 7, 26, 1.5); buntingRow(p, -26, 26, 19 - k, -4 + k * 7, 26, 1.4); }
  if (o.banner) box(p, 6, 2.2, 0.2, M('#ffffff', { map: textTex(o.banner, { bg: '#ffffff', color: '#7b3fe4', size: 70, w: 700, h: 260, font: 'Poppins' }) }), 8, 4, -9.6, { cast: false });
  if (o.speaker) speaker(p, o.speaker[0], o.speaker[1], 1.4);
  for (let i = 0; i < 6; i++) { const n = sphereNote(p, -10 + i * 4, 20 + (i % 2) * 3, -8); }
  return info;
}
function sphereNote(p, x, y, z) { const tx = canvasTex('bd_note', 128, 128, (g) => { g.clearRect(0, 0, 128, 128); g.fillStyle = '#ffd23f'; g.font = '110px serif'; g.textAlign = 'center'; g.fillText('♪', 64, 110); }); const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); m.position.set(x, y, z); p.add(m); return m; }
export function speaker(p, x, z, s = 1, ry = 0) { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); g.rotation.y = ry; p.add(g); box(g, 2.2, 3.6, 1.8, '#1f1f1f', 0, 0, 0, { round: 0.15 }); for (const [y, rr] of [[2.4, 0.75], [0.9, 0.45]]) { cyl(g, rr, rr, 0.1, '#444', 0, y, 0.92, { rx: Math.PI / 2 }); cyl(g, rr * 0.4, rr * 0.4, 0.12, '#888', 0, y, 0.95, { rx: Math.PI / 2 }); } return g; }

// maternity building facade at night with the street party below
function materniteExt(p, r, night, o = {}) {
  const info = rueMusique(p, r, true, {});
  box(p, 40, 30, 10, '#f1ede4', 0, 0, -10.5); box(p, 20, 2.6, 0.4, M('#ffffff', { map: signTex('MATERNITÉ', '#2f6d4a', '#ffffff', 120, 1100, 170) }), 0, 22, -5.3, { cast: false });
  for (let fl = 0; fl < 3; fl++) for (let i = -3; i <= 3; i++) box(p, 3, 3.6, 0.3, (fl === 2 && i === 1) ? M('#ffe3a8', { emissive: '#ffcf7a', ei: 1.8 }) : M('#3c4a7a', { rough: 0.2 }), i * 5, 6 + fl * 6, -5.4, { cast: false });
  return info;
}

// concert stage on the square: lights, banner, singer spot; crowd placed by the director
function sceneConcert(p, r, night, o = {}) {
  const info = rueMusique(p, r, true, {});
  const g = new THREE.Group(); g.position.set(0, 0, o.stageZ ?? -3); p.add(g);
  box(g, 22, 3, 10, '#2b2b33'); box(g, 22.4, 0.3, 10.4, '#4a4a55', 0, 3, 0);
  for (const x of [-11, 11]) box(g, 0.6, 16, 0.6, '#333', x, 3, -4.5); box(g, 23, 0.6, 0.6, '#333', 0, 18.8, -4.5);
  for (let i = 0; i < 6; i++) { const c = ['#ff4fd8', '#26c6da', '#ffd23f'][i % 3]; cyl(g, 0.5, 0.7, 1, M(c, { emissive: c, ei: 2 }), -8 + i * 3.2, 17.6, -4.2); }
  if (o.banner !== false) box(g, 16, 2.6, 0.3, M('#ffffff', { map: signTex(o.banner || 'FÊTE DE LA MUSIQUE', '#7b3fe4', '#ffd23f', 100, 1200, 190) }), 0, 14.5, -4.6, { cast: false });
  speaker(g, -9, 0, 1.3); speaker(g, 9, 0, 1.3); g.children.slice(-2).forEach(s => s.position.y = 3);
  info.extraLights = [{ color: '#ff9ad5', intensity: 500, pos: [-6, 14, 6], dist: 40 }, { color: '#8fd3ff', intensity: 500, pos: [6, 14, 6], dist: 40 }];
  info.stageY = 3;
  return info;
}

// bar: brick wall, bottle shelves, counter, string lights
function bar(p, r, night, o = {}) {
  const info = room(p, { W: 34, D: 8, H: 15, wall: repM(T.brick('#a0523a'), 6, 3), floor: repM(T.check('#3a2a22', '#5a4030', 2), 8, 8), hemi: 1.1 });
  info.extraLights = [{ color: '#ffcf8a', intensity: 320, pos: [0, 12, 2], dist: 40 }];
  for (let s = 0; s < 3; s++) { box(p, 24, 0.3, 1.4, '#6d4325', 0, 7 + s * 2.6, -7.3); for (let i = 0; i < 22; i++) { const c = r.pick(['#3e7a3a', '#a8432a', '#d9b44a', '#5a3a8f', '#2f6db0', '#e8e2d6']); cyl(p, 0.3, 0.3, r.range(1.2, 1.8), M(c, { rough: 0.15, transparent: true, opacity: 0.9 }), -11 + i * 1.05, 7.3 + s * 2.6, -7.2, { seg: 8 }); } }
  stringLights(p, -16, 16, 14, -6.5, 22, 0.8);
  const c = new THREE.Group(); c.position.set(0, 0, o.counterZ ?? 0.5); p.add(c); box(c, 28, 3.0, 2.6, '#4a2c18'); box(c, 28.4, 0.35, 3, '#7a4b2a', 0, 3.0, 0); for (let i = 0; i < 3; i++) { box(c, 0.3, 1.6, 0.3, '#c9c9c9', 8 + i * 1, 3.35, -0.5, { metal: 0.7 }); }
  if (o.shots) for (let i = 0; i < o.shots; i++) cyl(c, 0.25, 0.2, 0.6, M('#ffd27a', { transparent: true, opacity: 0.8, emissive: '#c08020', ei: 0.3 }), -3 + i * 0.8, 3.35, 0.6, { seg: 8 });
  return info;
}

// town-hall desk: counter with a form, MAIRIE sign
function mairie(p, r, night, o = {}) {
  const info = room(p, { W: 30, D: 7, H: 15, wallColor: '#e6e9ef', wainscot: '#9aa5b8', wainscotH: 4, floor: repM(T.check('#e8e8e8', '#bfc4cc', 2), 8, 8) });
  box(p, 12, 2, 0.3, M('#ffffff', { map: textTex('MAIRIE', { bg: '#1e3a8a', color: '#ffffff', size: 140, w: 900, h: 150 }) }), 0, 11.5, -6.6, { cast: false });
  for (const [x, c] of [[-9, '#1e3a8a'], [-8.2, '#ffffff'], [-7.4, '#e8433a']]) box(p, 0.8, 4, 0.1, c, x, 8, -6.6, { cast: false });
  box(p, 4, 3, 0.2, M('#ffffff', { map: signTex('FÊTE DE LA MUSIQUE', '#ffd23f', '#7b3fe4', 52, 700, 200) }), 8, 7, -6.6, { cast: false });
  const c = new THREE.Group(); c.position.set(0, 0, o.counterZ ?? 0); p.add(c); box(c, 18, 3.2, 2.4, '#d8d0c0'); box(c, 18.4, 0.3, 2.8, '#b8a888', 0, 3.2, 0);
  if (o.form !== false) { box(c, 2.2, 0.06, 3, M('#ffffff', { map: canvasTex('bd_form' + (o.formText || ''), 256, 340, (g) => { g.fillStyle = '#fff'; g.fillRect(0, 0, 256, 340); g.fillStyle = '#333'; g.font = `700 20px ${FONT}`; g.fillText('INSCRIPTION', 60, 36); g.font = `500 16px ${FONT}`; g.fillText('Nom du groupe :', 20, 90); g.fillStyle = '#1e3a8a'; g.font = `700 22px ${FONT}`; g.fillText(o.formText || '', 20, 124); g.fillStyle = '#bbb'; for (let i = 0; i < 6; i++) g.fillRect(20, 160 + i * 28, 216, 3); }) }), 0, 3.52, 0.2, { cast: false }); box(c, 0.15, 0.15, 1.6, '#1e3a8a', 1.4, 3.55, 0.3, { ry: 0.5 }); }
  return info;
}

// kebab shopfront at night
function kebab(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: '#16214f', sun: [20, 50, 30], hemi: 1.1, sunIntensity: 0.7, extraLights: [{ color: '#ffe0a0', intensity: 600, pos: [0, 10, 6], dist: 40 }] };
  ground(p, repM(T.pave('#5a5d6e'), 60, 60));
  const sky = plane(p, 300, 160, skyMat({ seed: 12, moon: false, top: '#140c3c', mid: '#2c1d6b', bottom: '#5a3a8f' }), 0, 60, -80); sky.receiveShadow = false;
  const g = new THREE.Group(); g.position.set(0, 0, -7); p.add(g);
  box(g, 26, 20, 6, '#f1e4cc'); box(g, 24, 3, 0.6, M('#ffffff', { map: textTex('KEBAB', { bg: '#c62828', color: '#ffd23f', size: 170, w: 1100, h: 220 }) }), 0, 12, 3.2, { cast: false });
  for (let i = 0; i < 12; i++) box(g, 2, 1.2, 1.2, i % 2 ? '#c62828' : '#ffffff', -11 + i * 2, 10.4, 3.6, { rx: 0.5, cast: false });
  box(g, 18, 9, 0.3, M('#fff1c8', { emissive: '#ffd890', ei: 0.7 }), 0, 0.8, 3.05, { cast: false });
  const spit = cyl(g, 1.1, 0.7, 5, '#b5652e', -5, 1.6, 2.2, { seg: 10 }); cyl(g, 0.1, 0.1, 6.4, '#999', -5, 1, 2.2);
  box(g, 3, 4, 0.2, '#2e5d3a', 6, 3.5, 3.25, { cast: false }); box(g, 2.6, 0.6, 0.1, '#ffffff', 6, 6.6, 3.4, { cast: false });
  box(g, 4, 1, 0.2, M('#ffffff', { map: textTex('OUVERT', { bg: '#2f8a3a', color: '#ffffff', size: 90, w: 500, h: 130 }) }), 9, 7.5, 3.3, { cast: false });
  for (let k = 0; k < 2; k++) stringLights(p, -18, 18, 17 - k, -2 + k * 6, 20, 1.2);
  for (let i = 0; i < 5; i++) sphereNote(p, -8 + i * 4, 16 + (i % 2) * 2, -3);
  if (o.speaker !== false) speaker(p, o.speakerX ?? -6, 0.5, 1.3, 0.2);
  return info;
}

// canteen: long tables with trays, tiled walls, serving counter
function cantine(p, r, night, o = {}) {
  const info = room(p, { W: 36, D: 9, H: 15, wallColor: '#f3efe6', wainscot: '#b9dcd6', wainscotH: 5, floor: repM(T.tiles('#d9dde2'), 10, 10) });
  box(p, 30, 3.6, 2.6, '#c9cfd6', 0, 0, -7.4); box(p, 30, 0.3, 2.8, '#e6e9ee', 0, 3.6, -7.4); for (let i = 0; i < 6; i++) box(p, 3.4, 0.6, 2, '#a7b4c2', -12 + i * 4.8, 3.9, -7.4);
  for (let row = 0; row < (o.rows ?? 2); row++) { const z = (o.z0 ?? -1) + row * 7; box(p, 26, 0.3, 3.4, '#e8d6b8', 0, 3, z); for (const x of [-11, 11]) box(p, 0.4, 3, 0.4, '#999', x, 0, z); for (const sz of [-2.4, 2.4]) box(p, 26, 0.3, 1.2, '#7bb3d9', 0, 2, z + sz); for (let i = 0; i < 6; i++) { box(p, 2.2, 0.1, 1.6, '#f2a65a', -10 + i * 4, 3.32, z - 0.6, { cast: false }); cyl(p, 0.5, 0.5, 0.1, '#ffffff', -10 + i * 4, 3.42, z - 0.6); } }
  return info;
}

// exam room: rows of single desks, BAC board
function examen(p, r, night, o = {}) {
  const info = classe(p, r, night, { board: o.board || 'BAC', desk: false, boardX: 0 });
  for (let row = 0; row < 3; row++) for (let i = -2; i <= 2; i++) { if (i === 0 && row === 0) continue; table(p, i * 6, 2 + row * 6, 3.6, 2.4, { color: '#c9a06a', h: 3.0 }); box(p, 1.6, 0.05, 2, '#ffffff', i * 6, 3.02, 2 + row * 6, { cast: false }); }
  table(p, 0, 2, 3.6, 2.4, { color: '#c9a06a', h: 3.0 }); box(p, 1.6, 0.05, 2, '#ffffff', 0, 3.02, 2, { cast: false });
  return info;
}

// ------------------------------------------------------------- inserts (close-ups) --
// phone held in a hand: modes chat | vocal | photo_sky | video | call | blank ; o.buzz shakes it
function phone2(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: true, background: o.bg || '#cfe6f5', seats: [], beds: [], lampPoints: [], sun: [10, 30, 40], hemi: 1.5, bounds: { minX: -50, maxX: 50, minZ: -50, maxZ: 50, maxY: 50 } };
  if (o.backdrop) { const b = plane(p, 60, 80, o.backdrop === 'orange' ? repM(T.stripes('#ff8a2a', '#f57a1a', 24), 1, 1) : o.backdrop === 'room' ? M('#e9d6bd') : M(o.backdrop), 0, 5, -4); }
  const g = new THREE.Group(); g.position.set(0, 7, 0); g.rotation.x = -0.08; p.add(g);
  box(g, 6.4, 12.4, 0.6, o.dark ? '#111' : '#2a2a2a', 0, -6.2, 0, { round: 0.5 });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(5.8, 11.6), new THREE.MeshBasicMaterial({ color: '#ffffff' })); scr.position.set(0, 0, 0.31); g.add(scr);
  if (o.hand !== false) { const hand = new THREE.Group(); hand.position.set(o.handX ?? 1.2, -5.2, -0.9); g.add(hand); box(hand, 4.6, 4.2, 1.4, '#f2c9a0', 0, -2.4, 0, { round: 0.6 }); box(hand, 1.1, 3.2, 1.1, '#f2c9a0', 2.7, -1.6, 1.0, { round: 0.5, rz: 0.35 }); for (let i = 0; i < 3; i++) box(hand, 1.6, 0.95, 1.0, '#f2c9a0', -3.0, -1.2 + i * 1.1, 1.0, { round: 0.42 }); box(hand, 4.4, 5, 2.0, o.sleeve || '#ff7a1a', 0, -7.2, 0, { round: 0.4 }); }
  const mode = o.mode || 'chat';
  const draw = (t) => canvasTex('bd_ph|' + mode + '|' + (o.text || '') + '|' + (o.caption || '') + '|' + (mode === 'call' ? Math.floor(t * 2) % 2 : 0), 360, 720, (c) => {
    if (o.dark) { c.fillStyle = '#0c0c14'; c.fillRect(0, 0, 360, 720); return; }
    c.fillStyle = '#ffffff'; c.fillRect(0, 0, 360, 720); c.fillStyle = '#f0f0f0'; c.fillRect(0, 0, 360, 76); c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(40, 40, 20, 0, 7); c.fill(); c.fillStyle = '#333'; c.font = `600 22px ${FONT}`; c.fillText(o.name || 'Mamie', 72, 48);
    if (mode === 'vocal') { c.fillStyle = '#e6f0ff'; c.beginPath(); c.roundRect(24, 300, 300, 80, 40); c.fill(); c.fillStyle = '#3a6ee8'; c.beginPath(); c.arc(66, 340, 24, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(58, 326); c.lineTo(80, 340); c.lineTo(58, 354); c.fill(); c.fillStyle = '#3a6ee8'; for (let i = 0; i < 18; i++) { const hh = 8 + Math.abs(Math.sin(i * 1.7)) * 26; c.fillRect(104 + i * 11, 340 - hh / 2, 6, hh); } c.fillStyle = '#888'; c.font = `500 18px ${FONT}`; c.fillText('0:12', 270, 410); c.fillText('vocal', 40, 420); }
    else if (mode === 'photo_sky') { const sk = c.createLinearGradient(0, 180, 0, 480); sk.addColorStop(0, '#0d1640'); sk.addColorStop(1, '#3b4a8f'); c.fillStyle = sk; c.fillRect(30, 160, 300, 320); c.filter = 'blur(3px)'; c.fillStyle = '#fff'; for (let i = 0; i < 40; i++) c.fillRect(30 + (i * 73 % 300), 160 + (i * 131 % 300), 3, 3); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.moveTo(250, 200); c.lineTo(150, 290); c.stroke(); c.filter = 'none'; c.fillStyle = '#333'; c.font = `500 20px ${FONT}`; c.fillText(o.text || 'Ici aussi il en tombe', 34, 520); }
    else if (mode === 'video') { c.fillStyle = '#2b1b4a'; c.fillRect(0, 76, 360, 560); const sp = c.createRadialGradient(180, 300, 10, 180, 300, 220); sp.addColorStop(0, '#ffb0e0'); sp.addColorStop(1, '#2b1b4a'); c.fillStyle = sp; c.fillRect(0, 76, 360, 400); c.fillStyle = '#ff7a1a'; c.fillRect(160, 300, 40, 90); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(150, 220); c.lineTo(230, 270); c.lineTo(150, 320); c.fill(); c.fillStyle = '#fff'; c.font = `700 26px ${FONT}`; c.textAlign = 'center'; (o.caption || '').split('|').forEach((l, i) => c.fillText(l, 180, 520 + i * 34)); c.textAlign = 'left'; }
    else if (mode === 'call') { c.fillStyle = '#1b2a3a'; c.fillRect(0, 0, 360, 720); c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(180, 220, 70, 0, 7); c.fill(); c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = `700 32px ${FONT}`; c.fillText(o.name || 'Maman', 180, 340); c.font = `500 20px ${FONT}`; c.fillText('appel en cours…', 180, 380); c.fillStyle = '#e8433a'; c.beginPath(); c.arc(180, 600, 36, 0, 7); c.fill(); c.textAlign = 'left'; }
    else { c.fillStyle = '#e9e9ee'; c.beginPath(); c.roundRect(20, 300, 300, 80, 30); c.fill(); c.fillStyle = '#222'; c.font = `500 22px ${FONT}`; (o.text || '').split('|').forEach((l, i) => c.fillText(l, 38, 336 + i * 28)); }
  });
  info.update = (t, u) => { scr.material.map = draw(t); scr.material.needsUpdate = true; if (o.buzz) { g.position.x = Math.sin(t * 60) * 0.12 * (Math.sin(t * 5) > 0 ? 1 : 0); g.rotation.z = Math.sin(t * 55) * 0.02; } };
  return info;
}

// flat inserts: card (cake top text), calendar with finger, flyers grid, slate
function insert(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: true, background: o.bg || '#f6d7e6', seats: [], beds: [], lampPoints: [], sun: [5, 30, 40], hemi: 1.6, bounds: { minX: -50, maxX: 50, minZ: -50, maxZ: 50, maxY: 50 } };
  const kind = o.kind || 'card';
  if (kind === 'card') {
    const tx = canvasTex('bd_card' + o.title + o.sub, 720, 1280, (g, w, h) => { g.fillStyle = o.paper || '#f8d4e4'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,0.35)'; for (let i = 0; i < 12; i++) for (let j = 0; j < 20; j++) { g.beginPath(); g.arc(30 + i * 60 + (j % 2) * 30, 30 + j * 64, 9, 0, 7); g.fill(); } g.fillStyle = o.ink || '#a8234e'; g.textAlign = 'center'; g.font = `800 ${o.size || 110}px ${FONT}`; (o.title || '').split('|').forEach((l, i) => g.fillText(l, w / 2, 520 + i * 130)); g.font = `600 ${o.subSize || 40}px ${FONT}`; g.fillText(o.sub || '', w / 2, 820); });
    plane(p, 18, 32, M('#ffffff', { map: tx }), 0, 7, 0).receiveShadow = false;
  } else if (kind === 'calendar') {
    const tx = canvasTex('bd_calcu' + o.day + o.month, 720, 900, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#e3eef5'; g.fillRect(0, 0, w, 240); g.fillStyle = '#d9a35a'; g.fillRect(160, 50, 400, 150); g.fillStyle = '#7bd389'; g.beginPath(); g.arc(520, 110, 60, 0, 7); g.fill(); g.fillStyle = '#333'; g.font = `700 54px ${FONT}`; g.textAlign = 'center'; for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) { const d = j * 7 + i - (o.offset ?? 0) + 1; if (d < 1 || d > 30) continue; g.fillStyle = i >= 5 ? '#e3a66a' : '#333'; g.fillText(String(d), 60 + i * 100, 330 + j * 120); if (d === (o.day || 2)) { g.strokeStyle = '#2e9e4f'; g.lineWidth = 10; g.beginPath(); g.arc(60 + i * 100, 312 + j * 120, 46, 0, 7); g.stroke(); } } });
    box(p, 16, 20, 0.3, M('#ffffff', { map: tx }), 0, -3, -0.2); box(p, 16.4, 0.8, 0.6, '#555', 0, 17, -0.2);
    if (o.finger !== false) { const h = new THREE.Group(); h.position.set(o.fx ?? 5, o.fy ?? 6, 1.2); p.add(h); box(h, 1.2, 1.2, 1.2, '#f2c9a0', -1.2, -0.6, 0, { round: 0.5 }); box(h, 9, 2.4, 2.4, o.sleeve || '#2e9e4f', 4, -1.2, 0, { round: 0.5 }); box(h, 2.6, 2.2, 2, '#f2c9a0', 0.4, -1.1, 0, { round: 0.6 }); }
  } else if (kind === 'flyers') {
    const tx = canvasTex('bd_fly', 320, 220, (g, w, h) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, w, h); g.strokeStyle = '#333'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); g.fillStyle = '#333'; g.textAlign = 'center'; g.font = `700 40px ${FONT}`; g.fillText('Viens à', w / 2, 90); g.fillText('ma fête !', w / 2, 150); });
    for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) box(p, 3.6, 2.5, 0.1, M('#ffffff', { map: tx }), -6 + i * 4, 3 + j * 3, 0.1 * ((i + j) % 2), { rz: ((i * 7 + j) % 5 - 2) * 0.03, cast: true });
    box(p, 30, 30, 0.2, '#e9dcc4', 0, -5, -0.5);
  }
  return info;
}

export const BDAY_ENVIRONMENTS = {
  maternite, fenetre_nuit: fenetreNuit, ciel_etoiles: cielEtoiles, terrasse_top: terrasseTop, maison_depart: maisonDepart, salon_fete: salonFete,
  piscine, ecole, classe, cuisine, caisse, entree, rue_musique: rueMusique, maternite_ext: materniteExt, scene_concert: sceneConcert, bar, mairie,
  kebab, cantine, examen, phone2, insert,
};

// ------------------------------------------------------------------ world props --
export function bdayProp(world, wp, st, r) {
  const P = (dx = 0, dz = 0) => [st.x + (wp.pos?.[0] ?? dx), st.z + (wp.pos?.[1] ?? dz)];
  const [x, z] = P();
  switch (wp.kind) {
    case 'cake': cake(world, x, wp.y ?? 3.2, z, wp); return true;
    case 'crib': crib(world, x, z, wp); return true;
    case 'table': table(world, x, z, wp.w || 8, wp.d || 4, wp); return true;
    case 'chair': chair(world, x, z, wp.facing || 0, wp.color); return true;
    case 'sofa': sofa(world, x, z, wp.facing || 0, wp.color, wp.w || 8); return true;
    case 'suitcase': suitcase(world, x, z, { s: wp.scale || 1, color: wp.color, ring: wp.ring, ry: wp.facing, y: wp.y }); return true;
    case 'ring': { const m = ring(world, x, wp.y ?? 0.4, z, wp.r || 1.1, wp.color); if (wp.flat !== false) m.rotation.x = -Math.PI / 2; return true; }
    case 'bbq': bbq(world, x, z, wp.lit !== false); return true;
    case 'lights': stringLights(world, x - (wp.w || 20) / 2, x + (wp.w || 20) / 2, wp.y ?? 12, z, wp.n || 16, wp.sag ?? 1.2); return true;
    case 'garland': buntingRow(world, x - (wp.w || 20) / 2, x + (wp.w || 20) / 2, wp.y ?? 12, z, wp.n || 14, wp.sag ?? 1.2); return true;
    case 'balloons': for (let i = 0; i < (wp.n || 3); i++) { sphere(world, 0.9, PASTEL[(i * 3) % 7], x + i * 0.9, (wp.y ?? 9) + (i % 2), z, { seg: 14 }); box(world, 0.04, 4, 0.04, '#999', x + i * 0.9, (wp.y ?? 9) - 4, z, { cast: false }); } return true;
    case 'caddie': caddie(world, x, z, wp.facing || 0, wp.items ?? 6, r); return true;
    case 'speaker': speaker(world, x, z, wp.scale || 1.3, wp.facing || 0); return true;
    case 'mic_stand': { box(world, 0.12, 5, 0.12, '#222', x, 0, z); cyl(world, 0.8, 0.8, 0.1, '#222', x, 0, z); sphere(world, 0.3, '#555', x, 5.3, z + 0.2); return true; }
    case 'gear': cooler(world, x, z); beachBag(world, x + 2.6, z + 0.6); ball(world, x + 5, 0, z + 1); return true;
    case 'car_family': familyCar(world, x, z, wp.facing ?? 0, r, wp); return true;
    case 'plant': plant(world, x, z, wp.scale || 1); return true;
    case 'board_text': box(world, wp.w || 8, wp.h || 3, 0.3, M('#ffffff', { map: textTex(wp.text || '', { bg: wp.bg || '#2e5b46', color: wp.color || '#ffffff', size: wp.size || 120, w: 900, h: Math.round(900 * (wp.h || 3) / (wp.w || 8)), font: 'Poppins' }) }), x, wp.y ?? 8, z, { cast: false }); return true;
    case 'confetti_floor': for (let i = 0; i < (wp.n || 60); i++) { const c = box(world, 0.3, 0.03, 0.2, PASTEL[i % 7], x + r.range(-8, 8), 0.02, z + r.range(-5, 5), { cast: false }); c.rotation.y = r() * 6; } return true;
    case 'crowd_wall': { // dense crowd of heads/shoulders (instanced) facing the camera
      const n = wp.n || 120; const [x0, z0, x1, z1] = wp.area || [-16, 6, 16, 14];
      const body = new THREE.InstancedMesh(new THREE.BoxGeometry(2, 2.4, 1), new THREE.MeshStandardMaterial({ roughness: 0.7 }), n);
      const head = new THREE.InstancedMesh(new THREE.BoxGeometry(1.35, 1.35, 1.35), new THREE.MeshStandardMaterial({ roughness: 0.6 }), n);
      const hair = new THREE.InstancedMesh(new THREE.BoxGeometry(1.45, 0.5, 1.45), new THREE.MeshStandardMaterial({ roughness: 0.6 }), n);
      const m4 = new THREE.Matrix4(), c = new THREE.Color();
      for (let i = 0; i < n; i++) { const px = r.range(x0, x1), pz = r.range(z0, z1), y0 = (wp.y || 0) + r.range(-0.3, 0.4) + (wp.jump ? 0 : 0);
        m4.makeTranslation(px, y0 + 3.2, pz); body.setMatrixAt(i, m4); body.setColorAt(i, c.set(r.pick(['#e8433a', '#3d7bd9', '#ffd23f', '#7bd389', '#b39ddb', '#ff9f5a', '#ffffff', '#2b2b2b', '#f48fb1'])));
        m4.makeTranslation(px, y0 + 5.2, pz); head.setMatrixAt(i, m4); head.setColorAt(i, c.set(r.pick(['#f5cfa9', '#eab98f', '#d6995f', '#a86b3f', '#7a4a2a'])));
        m4.makeTranslation(px, y0 + 6.0, pz); hair.setMatrixAt(i, m4); hair.setColorAt(i, c.set(r.pick(['#2b1b10', '#4a2c17', '#111111', '#d8a54a', '#7a4a20']))); }
      body.castShadow = head.castShadow = true; world.add(body); world.add(head); world.add(hair); return true; }
  }
  return false;
}

// hand props (actor.prop)
export function bdayHandProp(kind) {
  const g = new THREE.Group();
  switch (kind) {
    case 'mic': cyl(g, 0.16, 0.12, 1.2, '#222', 0, -0.6, 0.5, { seg: 8 }); sphere(g, 0.32, '#777', 0, 0.75, 0.5, { seg: 10 }); break;
    case 'trombone': cyl(g, 0.08, 0.08, 4, M('#ffd54f', { metal: 0.8, rough: 0.2 }), 0, -0.4, 1.2, { rx: Math.PI / 2 }); { const b = cyl(g, 0.9, 0.15, 1.2, M('#ffd54f', { metal: 0.8, rough: 0.2 }), 0, -0.6, 3.6, { rx: Math.PI / 2 }); } break;
    case 'accordion': box(g, 1.4, 1.8, 2.8, '#c62828', 0, -1.4, 0.8); for (let i = 0; i < 5; i++) box(g, 1.45, 1.6, 0.12, '#f4f1ea', 0, -1.3, -0.2 + i * 0.4); break;
    case 'slate': box(g, 3.4, 2.2, 0.2, M('#ffffff', { map: canvasTex('bd_slate', 340, 220, (c) => { c.fillStyle = '#1e2e2a'; c.fillRect(0, 0, 340, 220); c.strokeStyle = '#c89b5a'; c.lineWidth = 16; c.strokeRect(0, 0, 340, 220); c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = `700 28px ${FONT}`; c.fillText('MA', 170, 60); c.font = `900 66px ${FONT}`; c.fillText('RENTRÉE', 170, 130); c.font = `700 26px ${FONT}`; c.fillText('EN CP', 170, 180); }) }), -1.5, -0.2, 0.9); break;
    case 'cahier': box(g, 1.4, 1.9, 0.12, '#e8433a', 0, -0.9, 0.6); box(g, 1.1, 0.5, 0.13, '#ffffff', 0, -0.4, 0.61, { cast: false }); break;
    case 'sharpener': box(g, 0.5, 0.35, 0.35, '#7b3fe4', 0, -0.2, 0.55, { round: 0.08 }); break;
    case 'headphones': { const m = new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.12, 6, 16, Math.PI), M('#7b3fe4')); m.position.set(0, 0.2, 0.6); g.add(m); for (const sx of [-0.7, 0.7]) box(g, 0.35, 0.6, 0.5, '#5a2fc0', sx, -0.2, 0.6, { round: 0.1 }); break; }
    case 'card': box(g, 1.1, 0.7, 0.05, '#2f6db0', 0, -0.3, 0.6); box(g, 0.25, 0.2, 0.06, '#ffd54f', -0.3, -0.25, 0.62, { cast: false }); break;
    case 'idcard': box(g, 1.2, 0.8, 0.05, M('#ffffff', { map: canvasTex('bd_id', 240, 160, (c) => { c.fillStyle = '#e3eef8'; c.fillRect(0, 0, 240, 160); c.fillStyle = '#1e3a8a'; c.fillRect(0, 0, 240, 30); c.fillStyle = '#c7a77a'; c.fillRect(14, 44, 70, 90); c.fillStyle = '#888'; for (let i = 0; i < 4; i++) c.fillRect(100, 50 + i * 22, 120, 8); }) }), 0, -0.2, 0.6); break;
    case 'receipt': box(g, 0.9, 2.2, 0.03, M('#ffffff', { map: canvasTex('bd_rcpt', 120, 300, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 120, 300); c.fillStyle = '#555'; c.font = `600 13px ${FONT}`; ['CAHIERS', 'COLLE', 'CASQUE AUDIO', '', 'TOTAL'].forEach((l, i) => { c.fillText(l, 10, 60 + i * 34); c.fillRect(90, 50 + i * 34, 20, 8); }); }) }), 0, -0.4, 0.6); break;
    case 'shot': cyl(g, 0.25, 0.2, 0.6, M('#ffd27a', { transparent: true, opacity: 0.85 }), 0, -0.2, 0.6, { seg: 8 }); break;
    case 'guitar': box(g, 1.6, 2, 0.5, '#c26a2a', 0, -1.8, 0.8, { round: 0.4 }); box(g, 0.3, 2.6, 0.2, '#5a3a20', 0, 0, 0.8); break;
    case 'beer': cyl(g, 0.32, 0.28, 1, M('#f2b632', { transparent: true, opacity: 0.85 }), 0, -0.5, 0.6, { seg: 8 }); cyl(g, 0.33, 0.33, 0.25, '#ffffff', 0, 0.5, 0.6, { seg: 8 }); break;
    case 'suitcase_hand': suitcase(g, 0, -5.6, { s: 0.8, color: '#3fbf5f', ring: '#ffd23f' }); break;
    case 'flyer': box(g, 1.2, 0.85, 0.04, '#ffd23f', 0, -0.3, 0.6); break;
    case 'gateau': cake(g, 0, -0.5, 1.4, { s: 0.6, candles: 6 }); break;
    case 'bouquet': for (let i = 0; i < 5; i++) sphere(g, 0.32, PASTEL[i], Math.cos(i) * 0.4, 0.6 + (i % 2) * 0.2, 0.8 + Math.sin(i) * 0.3, { seg: 8 }); box(g, 0.3, 1.2, 0.3, '#4caf50', 0, -0.6, 0.8); break;
    default: return null;
  }
  return g;
}
