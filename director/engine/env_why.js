// « Pourquoi c'est horrible de naître en… » toolkit: soft pastel sets framed head-on like a flat
// cartoon — maternity room with a clear bassinet and a big date card, a night window with a meteor
// shower, a packed holiday van in front of the house, a party room, grandma's pool garden, a night
// terrace with string lights, rows of roofs under a starry sky, a school gate, and phone close-ups
// (contacts grid, chat, voice message, photo of the sky, calendar).
import * as THREE from 'three';
import { M, box, cyl, sphere, plane, canvasTex, textTex, repeatTex, rng, shade, clamp, lerp, smooth, TEX } from './core.js';
import { car, tree } from './environments.js';
import { gabled } from './env_town.js';

const OUT = '#2a2230';
const PASTEL_WALLS = { peach: '#f7d6b8', mint: '#e3efe6', sky: '#dcecf2', pink: '#f6d9d9', cream: '#f4ead8' };

// ------------------------------------------------------------------ textures ---
const dateCardTex = (num, month, col) => canvasTex('date|' + num + month + col, 320, 280, (g, w, h) => {
  g.fillStyle = col; g.beginPath(); g.roundRect(0, 0, w, h, 34); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(18, 18, w - 36, h - 36, 22); g.fill();
  g.fillStyle = OUT; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = '700 150px "Poppins"'; g.fillText(num, w / 2 - (month.length > 4 ? 0 : 20), 118);
  g.font = '700 54px "Poppins"'; g.fillText(month, w / 2, 222);
  g.strokeStyle = col; g.lineWidth = 7; for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(236, 80 + i * 18); g.quadraticCurveTo(252, 72 + i * 18, 268, 80 + i * 18); g.stroke(); }
});
const stripeTex = (a, b, n = 8, vertical = true) => canvasTex('stripe|' + a + b + n + vertical, 256, 256, (g, w, h) => {
  for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? b : a; if (vertical) g.fillRect(i * w / n, 0, w / n + 1, h); else g.fillRect(0, i * h / n, w, h / n + 1); }
});
const checkTex = (a, b, n = 8) => canvasTex('check|' + a + b + n, 256, 256, (g, w, h) => {
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * w / n, y * h / n, w / n + 1, h / n + 1); }
});
const diamondCarpet = () => canvasTex('diamond_carpet', 256, 256, (g, w, h) => {
  g.fillStyle = '#26345e'; g.fillRect(0, 0, w, h); const cols = ['#e8e1d2', '#c94a3a', '#e8e1d2', '#f2c14e'];
  for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.fillStyle = cols[(x + y * 3) % 4]; const cx = x * 32 + (y % 2) * 16 + 8, cy = y * 32 + 16; g.beginPath(); g.moveTo(cx, cy - 7); g.lineTo(cx + 7, cy); g.lineTo(cx, cy + 7); g.lineTo(cx - 7, cy); g.fill(); }
});
const deckTex = () => canvasTex('deck', 256, 256, (g, w, h) => {
  const r = rng('deck'); for (let i = 0; i < 8; i++) { g.fillStyle = ['#b89a7a', '#ad8f70', '#c0a283', '#a8896a'][i % 4]; g.fillRect(i * 32, 0, 32, h); g.fillStyle = 'rgba(60,30,10,0.35)'; g.fillRect(i * 32 + 30, 0, 2, h); const k = r() * h; g.fillRect(i * 32, k, 32, 2); }
});
const waterTex = () => canvasTex('pool_water', 256, 256, (g, w, h) => {
  g.fillStyle = '#3d8fe0'; g.fillRect(0, 0, w, h); const r = rng('water');
  g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = 4; g.lineCap = 'round';
  for (let i = 0; i < 26; i++) { const x = r() * w, y = r() * h, l = 20 + r() * 40; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + l / 2, y - 6, x + l, y); g.stroke(); }
});
const skyTex = (seed = 'sky', dense = 1) => canvasTex('nightsky|' + seed + dense, 1024, 1024, (g, w, h) => {
  const grd = g.createLinearGradient(0, 0, 0, h); grd.addColorStop(0, '#0e1638'); grd.addColorStop(0.65, '#22306a'); grd.addColorStop(1, '#3a4a86');
  g.fillStyle = grd; g.fillRect(0, 0, w, h); const r = rng(seed);
  for (let i = 0; i < 900 * dense; i++) { const s = r() < 0.06 ? 3 : (r() < 0.3 ? 2 : 1); g.fillStyle = `rgba(255,255,${200 + Math.floor(r() * 55)},${0.45 + r() * 0.55})`; g.fillRect(r() * w, r() * h * 0.92, s, s); }
});
const shelfBooks = (p, x, y, z, w, r) => { box(p, w, 0.3, 1.2, '#8d6e63', x, y, z); let bx = x - w / 2 + 0.3; while (bx < x + w / 2 - 0.4) { const bw = r.range(0.25, 0.5), bh = r.range(1.0, 1.6); box(p, bw, bh, 0.9, r.pick(['#e57373', '#64b5f6', '#ffd54f', '#81c784', '#ba68c8', '#ff8a65', '#4db6ac']), bx + bw / 2, y + 0.3, z, { cast: false }); bx += bw + 0.05; } };

// ------------------------------------------------------------------- pieces ---
function room(p, W, D, H, wallCol, floorMat, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: true, seats: [], beds: [], lampPoints: [], bounds: { minX: -W / 2 + 1.2, maxX: W / 2 - 1.2, minZ: -D / 2 + 1.2, maxZ: D / 2 + 30, maxY: H - 0.6 }, hemi: 1.55, sunIntensity: 1.3 };
  plane(p, W, D + 40, floorMat, 0, 0.01, 20, { rx: -Math.PI / 2 });
  const wm = M('#ffffff', { map: repeatTex(TEX.plaster(wallCol), W / 10, H / 10) });
  box(p, W, H, 0.6, wm, 0, 0, -D / 2 - 0.3, { cast: false });
  box(p, 0.6, H, D + 40, wm, -W / 2 - 0.3, 0, 20, { cast: false });
  box(p, 0.6, H, D + 40, wm, W / 2 + 0.3, 0, 20, { cast: false });
  box(p, W, 0.5, D + 40, o.ceiling || '#f7f3ec', 0, H, 20, { cast: false });
  box(p, W, 0.9, 0.25, o.skirting || '#ffffff', 0, 0, -D / 2 + 0.05, { cast: false });
  return info;
}
function windowPane(p, x, y, z, w, h, o = {}) {
  const g = new THREE.Group(); g.position.set(x, y, z); p.add(g);
  box(g, w + 0.9, h + 0.9, 0.3, '#ffffff', 0, -(h + 0.9) / 2, 0, { cast: false });
  box(g, w, h, 0.35, o.night ? M('#1d2a5a', { emissive: '#1a2756', ei: 0.7 }) : M('#cdeaf7', { emissive: '#cdeaf7', ei: 0.55 }), 0, -h / 2, 0.03, { cast: false });
  if (o.night) for (let i = 0; i < 14; i++) box(g, 0.12, 0.12, 0.1, M('#fff6c0', { emissive: '#fff6c0', ei: 1.2 }), (Math.sin(i * 12.9) * 0.45) * w, -h * (0.15 + 0.4 * Math.abs(Math.sin(i * 7.3))), 0.25, { cast: false });
  box(g, 0.22, h, 0.42, '#ffffff', 0, -h / 2, 0.03, { cast: false }); box(g, w, 0.22, 0.42, '#ffffff', 0, -h * 0.4, 0.03, { cast: false });
  box(g, w + 1.6, 0.35, 1.2, '#ffffff', 0, -h - 0.9, 0.4);
  return g;
}
function lavender(p, x, y, z) { cyl(p, 0.7, 0.55, 1.3, '#d9cbb8', x, y, z); for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2; const s = box(p, 0.08, 2.6, 0.08, '#6f8f5a', x + Math.cos(a) * 0.3, y + 1.2, z + Math.sin(a) * 0.3, { cast: false, rz: Math.cos(a) * 0.25, rx: Math.sin(a) * 0.25 }); box(p, 0.22, 0.8, 0.22, '#9a7fd1', x + Math.cos(a) * 0.62, y + 3.3, z + Math.sin(a) * 0.62, { cast: false, round: 0.08 }); } }
function doorPanel(p, x, z, ry = 0, col = '#e9d7b8') { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); box(g, 4.6, 8.6, 0.3, '#ffffff', 0, 0, 0, { cast: false }); box(g, 4.0, 8.2, 0.4, col, 0, 0, 0.05); box(g, 1.3, 1.3, 0.1, '#bfe4f2', 0, 5.6, 0.3, { cast: false }); sphere(g, 0.22, '#b0b0b0', 1.5, 4, 0.4); return g; }
function clockWall(p, x, y, z, s = 1.3) { const t = canvasTex('wclock', 128, 128, (g) => { g.fillStyle = '#fff'; g.beginPath(); g.arc(64, 64, 60, 0, 7); g.fill(); g.lineWidth = 8; g.strokeStyle = OUT; g.stroke(); g.lineWidth = 6; g.beginPath(); g.moveTo(64, 64); g.lineTo(64, 26); g.moveTo(64, 64); g.lineTo(90, 70); g.stroke(); }); box(p, s * 2, s * 2, 0.15, M('#ffffff', { map: t }), x, y, z, { cast: false }); }
function mirrorOval(p, x, y, z) { const m = new THREE.Mesh(new THREE.CircleGeometry(1, 32), M('#c9b28c')); m.scale.set(2.2, 3, 1); m.position.set(x, y, z); p.add(m); const g = new THREE.Mesh(new THREE.CircleGeometry(1, 32), M('#e8f4f8', { emissive: '#e8f4f8', ei: 0.3 })); g.scale.set(1.8, 2.6, 1); g.position.set(x, y, z + 0.05); p.add(g); }
function bunting(p, x0, x1, y, z, sag = 1.2) { const n = Math.round((x1 - x0) / 1.4); for (let i = 0; i <= n; i++) { const k = i / n, x = lerp(x0, x1, k), yy = y - Math.sin(k * Math.PI) * sag; const tri = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.0, 3), M(['#e85d75', '#f2c14e', '#5fa8e0', '#8fd18a', '#b58ae0'][i % 5])); tri.rotation.set(Math.PI, 0, 0); tri.position.set(x, yy - 0.5, z); tri.scale.z = 0.15; p.add(tri); } }
export function cakeMesh(p, x, y, z, o = {}) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(o.scale || 1); p.add(g);
  const choc = o.kind === 'choc';
  cyl(g, 1.7, 1.7, 0.12, '#f4f4f4', 0, 0, 0, { seg: 32 });
  cyl(g, 1.35, 1.35, 1.1, choc ? '#5b3524' : '#fbf3e6', 0, 0.12, 0, { seg: 32 });
  cyl(g, 1.4, 1.4, 0.18, choc ? '#3e2418' : '#ffffff', 0, 1.15, 0, { seg: 32 });
  if (!choc) for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; sphere(g, 0.1, '#e8454f', Math.cos(a) * 1.36, 0.55 + (i % 2) * 0.3, Math.sin(a) * 1.36, { cast: false }); }
  const n = o.candles ?? 6; const flames = [];
  for (let i = 0; i < n; i++) { const a = i / Math.max(1, n) * Math.PI * 2, rr = n > 1 ? 0.75 : 0; cyl(g, 0.06, 0.06, 0.6, ['#7ec8f2', '#f2a6c9', '#f2d36b', '#9be08f'][i % 4], Math.cos(a) * rr, 1.3, Math.sin(a) * rr, { cast: false }); const f = sphere(g, 0.1, M('#ffd36b', { emissive: '#ffb02e', ei: 2.4 }), Math.cos(a) * rr, 2.0, Math.sin(a) * rr, { cast: false }); f.scale.y = 1.6; flames.push(f); }
  g.userData.flames = flames; return g;
}
function balloons(p, x, z, r) { for (let i = 0; i < 3; i++) { const c = ['#e53935', '#fdd835', '#1e88e5'][i]; sphere(p, 0.9, M(c, { rough: 0.25 }), x + (i - 1) * 1.9, 0.85, z + r.range(-0.4, 0.4)); } }
function giftBags(p, x, z) { [['#f2c14e', 0], ['#5b6ee1', 1.6], ['#b58ae0', 3.2]].forEach(([c, dx]) => { box(p, 1.4, 1.6, 0.9, c, x + dx, 0, z, { round: 0.1 }); box(p, 0.9, 0.5, 0.06, '#ffffff', x + dx, 1.6, z, { cast: false }); }); }
export function van(p, x, z, ry, o = {}) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g);
  const col = o.color || '#4f78b8';
  box(g, 5.2, 4.6, 11, col, 0, 1.0, 0, { round: 0.5 });
  box(g, 5.25, 1.6, 8.4, M('#22324a', { rough: 0.15 }), 0, 3.4, -0.9, { cast: false });
  box(g, 4.6, 1.5, 0.2, M('#22324a', { rough: 0.15 }), 0, 3.4, 5.52, { cast: false });
  for (const [wx, wz] of [[-2.5, 3.6], [2.5, 3.6], [-2.5, -3.6], [2.5, -3.6]]) { const w = cyl(g, 1.15, 1.15, 0.8, '#1b1b1b', wx, 0, wz, { rz: Math.PI / 2, seg: 18 }); w.position.y = 1.15; const hub = cyl(g, 0.5, 0.5, 0.85, '#bdbdbd', wx, 0, wz, { rz: Math.PI / 2, seg: 12 }); hub.position.y = 1.15; }
  if (o.rack !== false) {
    box(g, 4.6, 0.25, 8, '#2b2b2b', 0, 5.65, -0.5);
    for (let i = 0; i < 3; i++) { const bx = -1.4 + i * 1.4, c = ['#e0b100', '#3a6fd8', '#2b2b2b'][i]; for (const bz of [-2.2, 1.4]) { const t = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.12, 8, 20), M('#1b1b1b')); t.position.set(bx, 6.9, bz - 0.5); t.rotation.y = Math.PI / 2; g.add(t); } box(g, 0.15, 0.15, 3.4, c, bx, 7.2, -0.9); box(g, 0.15, 1.4, 0.15, c, bx, 6.6, -0.2, { cast: false }); }
  }
  if (o.open) { const lid = box(g, 4.8, 0.3, 3.8, col, 0, 6.6, -7.3, { rx: -0.5 }); box(g, 4.4, 2.6, 0.4, '#3b2c22', 0, 2.2, -5.4, { cast: false }); for (let i = 0; i < 4; i++) box(g, 1.3, 1.1, 1.2, ['#e74c3c', '#2e86de', '#f1c40f', '#27ae60'][i], -1.6 + i * 1.05, 3.4 + (i % 2) * 0.9, -5.9); }
  return g;
}
export function buoy(p, x, y, z, c = '#ffd23f', rx = Math.PI / 2) { const t = new THREE.Mesh(new THREE.TorusGeometry(1.1, 0.42, 10, 24), M(c)); t.position.set(x, y, z); t.rotation.x = rx; t.castShadow = true; p.add(t); for (let i = 0; i < 4; i++) { const s = new THREE.Mesh(new THREE.TorusGeometry(1.1, 0.44, 6, 4, 0.3), M('#ffffff')); s.position.copy(t.position); s.rotation.copy(t.rotation); s.rotateZ(i * Math.PI / 2); p.add(s); } return t; }
function beachGear(p, x, z, r) {
  buoy(p, x, 0.45, z, '#ffd23f');
  box(p, 2.2, 1.5, 1.4, '#e95a5a', x + 4, 0, z + 1, { round: 0.2 }); box(p, 2.3, 0.3, 1.5, '#ffffff', x + 4, 1.5, z + 1);
  box(p, 1.9, 1.5, 1.0, M('#ffffff', { map: stripeTex('#2e5fb8', '#ffffff', 8) }), x + 7, 0, z + 2.2, { round: 0.15 });
  for (let i = 0; i < 6; i++) box(p, 0.8, 0.5, 0.5, r.pick(['#e74c3c', '#f1c40f', '#3498db', '#ffffff']), x - 4 + i * 0.9, 0, z + 3, { round: 0.1 });
  sphere(p, 0.6, M('#ffffff', { map: stripeTex('#e53935', '#ffffff', 6) }), x + 9.5, 0.6, z + 3.5);
}
export function deckchair(p, x, z, ry = 0, col = '#5b8fd8') {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g);
  const st = M('#ffffff', { map: stripeTex(col, '#ffffff', 8) });
  box(g, 4.2, 0.3, 4.4, st, 0, 1.6, 1.0); const back = box(g, 4.2, 5.8, 0.3, st, 0, 1.6, -1.2, { rx: -0.35 });
  for (const sx of [-2.1, 2.1]) { box(g, 0.2, 1.7, 0.2, '#e8e8e8', sx, 0, 3.0); box(g, 0.2, 1.7, 0.2, '#e8e8e8', sx, 0, -0.9); box(g, 0.2, 0.2, 4.6, '#e8e8e8', sx, 2.6, 0.6); }
  return { x, z: z + 0.3, y: 2.0, ry };
}
function bbq(p, x, z, lit) { sphere(p, 1.3, '#2b2b2b', x, 3.2, z, { seg: 18 }); box(p, 2.8, 0.15, 2.8, '#555', x, 3.1, z, { cast: false }); for (const [dx, dz] of [[-0.8, -0.6], [0.8, -0.6], [0, 0.9]]) box(p, 0.15, 3.0, 0.15, '#2b2b2b', x + dx, 0, z + dz, { rz: dx * 0.1 }); if (lit) { const l = new THREE.PointLight('#ff8a3a', 90, 14, 1.6); l.position.set(x, 4.6, z); p.add(l); for (let i = 0; i < 6; i++) box(p, 0.6, 0.6, 0.6, M(['#ff5a1a', '#ffb21a'][i % 2], { emissive: ['#ff5a1a', '#ffb21a'][i % 2], ei: 2 }), x + Math.sin(i * 2) * 0.6, 3.4 + (i % 3) * 0.3, z + Math.cos(i * 2) * 0.6, { cast: false }); } }
function stringLights(p, x0, x1, y, z, sag = 1.0, n = 14) { for (let i = 0; i <= n; i++) { const k = i / n; const b = sphere(p, 0.28, M('#fff1b8', { emissive: '#ffd36b', ei: 2.6 }), lerp(x0, x1, k), y - Math.sin(k * Math.PI) * sag, z, { cast: false, seg: 10 }); } }
function shrub(p, x, z, s = 1) { box(p, 3 * s, 2.6 * s, 2.4 * s, '#5d9b47', x, 0, z, { round: 0.9 * s }); }

// meteors / shooting stars: thin bright streaks crossing the sky, animated by info.update
function meteorRig(p, r, o) {
  const items = [];
  const n = o.n ?? 3;
  for (let i = 0; i < n; i++) {
    const g = new THREE.Group(); p.add(g);
    const len = r.range(o.len?.[0] ?? 10, o.len?.[1] ?? 22);
    const tail = new THREE.Mesh(new THREE.PlaneGeometry(len, 0.35), new THREE.MeshBasicMaterial({ map: canvasTex('meteor_tail', 256, 16, (c, w, h) => { const gr = c.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(255,255,255,1)'); c.fillStyle = gr; c.fillRect(0, 0, w, h); }), transparent: true, depthWrite: false, fog: false, toneMapped: false }));
    tail.position.x = -len / 2; g.add(tail);
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.35, 10, 8), new THREE.MeshBasicMaterial({ color: '#ffffff', fog: false, toneMapped: false })); g.add(head);
    g.userData.m = { t0: (o.stagger ?? 1) * r() * (o.period ?? 2.2), period: o.period ?? 2.2, x0: r.range(o.area[0], o.area[1]), y0: r.range(o.area[2], o.area[3]), z: o.z, ang: o.ang ?? -0.55 + r.range(-0.12, 0.12), dist: r.range(o.dist?.[0] ?? 25, o.dist?.[1] ?? 45), s: r.range(0.7, 1.2) };
    g.rotation.z = g.userData.m.ang; g.scale.setScalar(g.userData.m.s * (o.scale || 1));
    items.push(g);
  }
  return (t) => { for (const g of items) { const m = g.userData.m; const k = ((t + m.t0) % m.period) / m.period; const life = clamp(k / 0.45, 0, 1); g.visible = k < 0.45; const d = life * m.dist; g.position.set(m.x0 + Math.cos(m.ang) * d, m.y0 + Math.sin(m.ang) * d, m.z); g.children[0].material.opacity = Math.sin(life * Math.PI); } };
}
function skyBackdrop(p, z, w, h, y0, seed, dense = 1) { const m = plane(p, w, h, M('#ffffff', { map: skyTex(seed, dense), basic: true, fog: false }), 0, y0 + h / 2, z, {}); return m; }
function moon(p, x, y, z, s = 4) { const m = sphere(p, s, M('#fff3c4', { emissive: '#fff0b0', ei: 1.4 }), x, y, z, { cast: false, seg: 24 }); const glow = new THREE.Mesh(new THREE.CircleGeometry(s * 2.2, 32), new THREE.MeshBasicMaterial({ color: '#fff4cc', transparent: true, opacity: 0.12, fog: false, depthWrite: false })); glow.position.set(x, y, z - s); p.add(glow); return m; }

// ------------------------------------------------------------- environments ---
function maternity(p, r, night, o = {}) {
  const wall = o.wall || PASTEL_WALLS.peach;
  const info = room(p, 30, 24, 13, wall, M('#ffffff', { map: repeatTex(TEX.tiles(o.floorA || '#d8cbb7', o.floorB || '#cbbca5'), 6, 12) }));
  info.stage = { x: 0, z: 0 };
  windowPane(p, -6.5, 10.8, -11.8, 6.5, 6.2, { night: o.windowNight });
  lavender(p, -9, 4.4, -11.4);
  if (o.sunflowers) for (let i = 0; i < 3; i++) { cyl(p, 0.06, 0.06, 2.6, '#5a8a3a', 7 + i * 0.7, 4.4, -11.3); cyl(p, 0.6, 0.6, 0.15, '#f2b705', 7 + i * 0.7, 7.1, -11.1, { rx: Math.PI / 2 }); }
  doorPanel(p, 9, -11.8, 0, o.door || '#ead9bf');
  if (o.calendar) box(p, 3, 2.6, 0.12, M('#ffffff', { map: dateCardTex(o.date?.[0] || '2', o.date?.[1] || 'SEPT.', o.dateColor || '#7b3fe4') }), -12, 9.5, -11.8, { cast: false });
  // mother's bed on the left
  const bed = new THREE.Group(); bed.position.set(-10.5, 0, -4); p.add(bed);
  box(bed, 6, 2.6, 10, '#cfd8dc'); box(bed, 5.8, 0.9, 9.6, '#ffffff', 0, 2.6, 0); box(bed, 5.9, 0.45, 6, o.sheet || '#8fc9c0', 0, 3.4, 1.4); box(bed, 6.2, 4.4, 0.4, '#b0bec5', 0, 0, -5);
  info.beds.push({ x: -10.5, z: -6, y: 3.8, ry: 0 });
  // clear bassinet with the big date card
  const bx = o.bx ?? -2.6, bz = o.bz ?? 0;
  const b = new THREE.Group(); b.position.set(bx, 0, bz); p.add(b);
  for (const sx of [-2.1, 2.1]) for (const sz of [-1.2, 1.2]) box(b, 0.22, 2.7, 0.22, '#9aa3ad', sx, 0.3, sz);
  for (const sx of [-2.1, 2.1]) for (const sz of [-1.2, 1.2]) sphere(b, 0.28, '#3b3b3b', sx, 0.28, sz);
  box(b, 4.5, 0.2, 2.8, '#c9d0d6', 0, 1.0, 0); box(b, 3.6, 0.5, 2.2, '#ffffff', 0, 1.2, 0, { round: 0.1 });
  box(b, 4.6, 0.2, 2.9, '#9aa3ad', 0, 2.9, 0);
  const glass = M('#e9f6ff', { transparent: true, opacity: 0.32, rough: 0.05 });
  box(b, 4.4, 2.0, 0.12, glass, 0, 3.0, 1.4, { cast: false }); box(b, 4.4, 2.0, 0.12, glass, 0, 3.0, -1.4, { cast: false }); box(b, 0.12, 2.0, 2.8, glass, -2.2, 3.0, 0, { cast: false }); box(b, 0.12, 2.0, 2.8, glass, 2.2, 3.0, 0, { cast: false });
  box(b, 4.2, 0.35, 2.6, o.mattress || '#ffffff', 0, 3.05, 0, { cast: false });
  if (o.blanket) box(b, 4.0, 0.5, 1.6, o.blanket, 0, 3.3, 0.4, { cast: false, round: 0.2 });
  const card = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.48), new THREE.MeshStandardMaterial({ map: dateCardTex(o.date?.[0] || '12', o.date?.[1] || 'AOÛT', o.dateColor || '#ff7a1a'), roughness: 0.6 }));
  card.position.set(0, 3.7, 1.5); b.add(card);
  info.seats.push({ x: bx, z: bz - 0.2, y: o.babySeat ?? 4.9, ry: 0 });
  info.bassinet = [bx, bz];
  // pedestal fan + side cabinet
  if (o.fan !== false) { const fx = 7.5, fz = -6; cyl(p, 1, 1.1, 0.3, '#cfd3d6', fx, 0, fz); cyl(p, 0.12, 0.12, 5.2, '#cfd3d6', fx, 0.3, fz); const f = cyl(p, 1.6, 1.6, 0.5, '#e8ebed', fx, 5.6, fz, { rx: Math.PI / 2 }); f.position.y = 5.6; }
  box(p, 3, 3.4, 2.4, '#e9e2d4', 11, 0, -9.5);
  info.update = () => {};
  return info;
}

function nightWindow(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: true, seats: [], beds: [], lampPoints: [], background: '#0d1636', hemi: 1.1, sunIntensity: 0.6, sun: [5, 20, 40], bounds: { minX: -60, maxX: 60, minZ: -60, maxZ: 60, maxY: 60 } };
  const wc = o.wall || '#9fb3c8';
  // wall with a big opening
  const W = 40, H = 30, ww = 13, wh = 17, wy = 5.5;
  const wm = M('#ffffff', { map: repeatTex(TEX.plaster(wc), 3, 3) });
  box(p, (W - ww) / 2, H, 0.8, wm, -(ww / 2 + (W - ww) / 4), -4, 0, { cast: false }); box(p, (W - ww) / 2, H, 0.8, wm, ww / 2 + (W - ww) / 4, -4, 0, { cast: false });
  box(p, ww, wy + 4, 0.8, wm, 0, -4, 0, { cast: false }); box(p, ww, H - wy - wh, 0.8, wm, 0, wy + wh, 0, { cast: false });
  box(p, ww + 1.2, 0.6, 0.6, '#ffffff', 0, wy + wh, 0.4, { cast: false }); box(p, ww + 1.2, 0.6, 2, '#ffffff', 0, wy - 0.6, 0.6);
  for (const sx of [-1, 1]) box(p, 0.6, wh, 0.6, '#ffffff', sx * (ww / 2 + 0.3), wy, 0.4, { cast: false });
  if (o.panes !== false) { box(p, 0.35, wh, 0.35, '#ffffff', 0, wy, 0.2, { cast: false }); box(p, ww, 0.3, 0.35, '#ffffff', 0, wy + wh * 0.62, 0.2, { cast: false }); }
  // curtains
  for (const sx of [-1, 1]) box(p, 2.8, wh + 2, 0.5, o.curtain || '#f4f1ea', sx * (ww / 2 + 1.6), wy - 1, 1.0, { round: 0.3 });
  // radiator with a striped towel
  const rg = new THREE.Group(); rg.position.set(0, 0.2, 1.0); p.add(rg);
  for (let i = 0; i < 12; i++) box(rg, 0.55, 3.2, 0.5, '#f3f3f3', -3.3 + i * 0.6, 0.4, 0, { round: 0.15 });
  box(rg, 2.2, 3.6, 0.15, M('#ffffff', { map: stripeTex('#2e86de', '#ffd23f', 10, false) }), 1.2, 0.2, 0.45, { cast: false });
  // outside: town at night, moon, starry sky, meteors
  const out = new THREE.Group(); p.add(out);
  skyBackdrop(out, -260, 520, 330, -20, 'win' + (o.seed || 0), o.dense || 1);
  if (o.moon !== false) moon(out, o.moonX ?? -22, o.moonY ?? 62, -200, 9);
  if (o.town !== false) {
    for (let i = 0; i < 9; i++) gabled(out, -80 + i * 20, -120, 0, r, { night: true, w: r.pick([14, 16, 18]), h: r.pick([16, 20, 24, 28]), color: r.pick(['#2b3354', '#323b60', '#262d4a', '#3a4270']) });
    for (let i = 0; i < 8; i++) tree(out, -70 + i * 20, -100, r, 1.4, 'round');
  }
  if (o.street) { plane(out, 400, 30, M('#2a2f3e'), 0, -3.8, -70, { rx: -Math.PI / 2 }); for (const [cx, col, dir] of [[-20, '#c9cdd6', 1], [8, '#9aa1b0', -1], [30, '#e0e3ea', 1]]) { const c = car(out, cx, -70, Math.PI / 2 * dir, r, col); c.position.y = -3.8; c.userData.drive = [cx, dir]; info.cars = (info.cars || []).concat([c]); } }
  const upd = meteorRig(out, r, { n: o.meteors ?? 0, area: [-60, 40, 50, 120], z: -230, period: o.period ?? 2.4, len: [14, 30], dist: [40, 80], scale: 1.4 });
  info.update = (t) => { upd(t); for (const c of info.cars || []) c.position.x = c.userData.drive[0] + c.userData.drive[1] * t * 14; };
  return info;
}

function starTown(p, r, night, o = {}) {
  // rows of rooftops under a starry sky (camera looks up across the town) — the meteor shower
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: '#0f1838', hemi: 1.0, sunIntensity: 0.8, sun: [-20, 30, 40], sunCast: false };
  plane(p, 600, 600, M('#2c2a35'), 0, 0, 0, { rx: -Math.PI / 2 });
  skyBackdrop(p, -320, 760, 460, -10, 'town' + (o.seed || 0), 1.4);
  if (o.moon) moon(p, o.moon[0], o.moon[1], -300, 12);
  const roofCols = ['#6b4a3f', '#5a4a52', '#7a5244', '#4f4558', '#6d5a4a'];
  for (let row = 0; row < 5; row++) for (let i = -6; i <= 6; i++) {
    const x = i * 13 + (row % 2) * 6, z = -10 - row * 22, h = 8 + (row * 3 + (i * 7) % 5);
    const g = new THREE.Group(); g.position.set(x, 0, z); p.add(g);
    box(g, 11, h, 10, r.pick(['#8a7a86', '#9a8a7e', '#7f7488', '#a08a78']), 0, 0, 0);
    const sh = new THREE.Shape(); sh.moveTo(-6, 0); sh.lineTo(0, 4.5); sh.lineTo(6, 0); sh.lineTo(-6, 0);
    const roof = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 11, bevelEnabled: false }), M(r.pick(roofCols))); roof.position.set(0, h, -5.5); g.add(roof);
    for (let k = 0; k < 2; k++) { const lit = r() < 0.65; box(g, 2.2, 2.6, 0.2, lit ? M('#ffd98a', { emissive: '#ffcf6b', ei: 1.0 }) : M('#2a3150'), -2.5 + k * 5, h - 5, 5.05, { cast: false }); }
    if (r() < 0.3) box(g, 1.2, 2.6, 1.2, '#5a4a52', 3, h + 1.2, -1);
    if (row === 0 && r() < 0.5) stringLights(p, x - 5, x + 5, h - 1, z + 5.4, 0.8, 8);
  }
  const upd = meteorRig(p, r, { n: o.meteors ?? 8, area: [-140, 60, 50, 200], z: -300, period: o.period ?? 1.6, len: [18, 40], dist: [50, 110], scale: 1.8 });
  info.update = (t) => upd(t);
  return info;
}

function driveway(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], sun: [20, 60, 40], hemi: 1.45 };
  plane(p, 400, 400, M('#ffffff', { map: repeatTex(canvasTex('gravel', 128, 128, (g, w, h) => { const rr = rng('gravel'); g.fillStyle = '#e6dccb'; g.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { g.fillStyle = rr() < 0.5 ? 'rgba(120,100,80,0.25)' : 'rgba(255,255,255,0.4)'; g.fillRect(rr() * w, rr() * h, 2, 2); } }), 60, 60) }), 0, 0, 0, { rx: -Math.PI / 2 });
  // house facade
  const hw = 26, hh = 20, hz = -14;
  box(p, hw, hh, 12, o.house || '#f2dc9e', 4, 0, hz - 6);
  const sh = new THREE.Shape(); sh.moveTo(-hw / 2 - 1.5, 0); sh.lineTo(-hw / 2 + 6, 7); sh.lineTo(hw / 2 - 6, 7); sh.lineTo(hw / 2 + 1.5, 0); sh.lineTo(-hw / 2 - 1.5, 0);
  const roof = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 14, bevelEnabled: false }), M('#d9604a')); roof.position.set(4, hh, hz - 13); roof.castShadow = true; p.add(roof);
  for (const [wx, wy] of [[-3, 12], [11, 12], [11, 4]]) { box(p, 4, 5, 0.3, '#ffffff', wx, wy, hz + 0.05, { cast: false }); box(p, 3.4, 4.4, 0.35, M('#bfe4f2', { emissive: '#bfe4f2', ei: 0.3 }), wx, wy + 0.3, hz + 0.1, { cast: false }); for (const sx of [-1, 1]) box(p, 1.4, 5, 0.3, '#4f8fc0', wx + sx * 2.8, wy, hz + 0.1, { cast: false }); }
  box(p, 4, 8, 0.4, '#6f8fb0', -3, 0, hz + 0.1);
  for (let i = 0; i < 5; i++) tree(p, -30 + i * 15, hz - 22, r, 1.5, 'round');
  // fence + gate on the right
  for (let x = 12; x < 40; x += 1.2) box(p, 0.4, 4, 0.4, '#f5f5f5', x, 0, -3);
  box(p, 28, 0.4, 0.3, '#f5f5f5', 26, 3.2, -3); box(p, 28, 0.4, 0.3, '#f5f5f5', 26, 1.4, -3);
  // the packed van on the left
  if (o.van !== false) van(p, o.vanX ?? -12, o.vanZ ?? 0, o.vanRy ?? Math.PI / 2, { open: o.open ?? true, color: o.vanColor });
  if (o.gear !== false) beachGear(p, o.gearX ?? 1, o.gearZ ?? 6, r);
  if (o.bbq) bbq(p, 14, 2, false);
  if (o.bike) { for (const dz of [-1.2, 1.2]) { const t = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.12, 8, 20), M('#c62828')); t.position.set(9 + dz * 1.4, 0.15, 6); t.rotation.x = Math.PI / 2; p.add(t); } }
  // overhead wires
  box(p, 120, 0.08, 0.08, '#333', 0, 24, -2, { cast: false });
  return info;
}

function partyRoom(p, r, night, o = {}) {
  const info = room(p, 34, 26, 14, o.wall || '#dff0ea', M('#ffffff', { map: o.carpet ? repeatTex(diamondCarpet(), 6, 8) : repeatTex(TEX.wood(), 6, 8) }));
  info.stage = { x: 0, z: 0 };
  // back wall: window, shelves, clock, mirror, frames, bunting
  windowPane(p, 0, 12.4, -12.6, 9, 6.6, { night });
  if (o.panel !== false) box(p, 34, 5.6, 0.2, M('#ffffff', { map: repeatTex(stripeTex('#f4f0e6', '#ebe4d6', 16), 6, 1) }), 0, 0, -12.9, { cast: false });
  shelfBooks(p, -10, 10.5, -12.4, 6, r); shelfBooks(p, 10, 11, -12.4, 5, r);
  clockWall(p, -4.5, 11.5, -12.7); mirrorOval(p, 7.5, 8.6, -12.8);
  box(p, 2.8, 3.4, 0.2, '#c79a5b', -9, 6.5, -12.8, { cast: false }); box(p, 2.2, 2.8, 0.25, '#ffa24a', -9, 6.8, -12.75, { cast: false });
  if (o.date) box(p, 2.4, 2.1, 0.15, M('#ffffff', { map: dateCardTex(o.date[0], o.date[1], o.dateColor || '#ff7a1a') }), -13.5, 8, -12.7, { cast: false });
  if (o.bunting !== false) { bunting(p, -16, 0, 13, -12.4, 1.2); bunting(p, 0, 16, 13, -12.4, 1.2); }
  if (o.lamp) { cyl(p, 0.1, 0.1, 7, '#333', 13, 0, -9); cyl(p, 1.2, 0.7, 1.4, M('#ffe7b0', { emissive: '#ffd88a', ei: night ? 1.2 : 0.2 }), 13, 7, -9); }
  // table with a cloth, cake
  if (o.table !== false) {
    const tz = o.tableZ ?? -2.5, tw = o.tableW ?? 12;
    box(p, tw, 3.6, 4.4, M('#ffffff', { map: repeatTex(o.cloth === 'white' ? TEX.plaster('#f7f7f2') : stripeTex('#a9c8e8', '#ffffff', 10), tw / 6, 1) }), 0, 0, tz);
    box(p, tw + 0.2, 0.2, 4.6, '#ffffff', 0, 3.6, tz, { cast: false });
    if (o.cake !== false) info.cake = cakeMesh(p, o.cakeX ?? 0, 3.8, tz + 0.6, { candles: o.candles ?? 6, kind: o.cakeKind, scale: o.cakeScale || 0.9 });
    if (o.plates) for (const x of [-4, 4]) cyl(p, 0.9, 0.9, 0.1, '#ffffff', x, 3.8, tz + 1.2);
  }
  if (o.balloons) balloons(p, o.balloons[0], o.balloons[1], r);
  if (o.gifts) giftBags(p, o.gifts[0], o.gifts[1]);
  if (o.couch) { const s = new THREE.Group(); s.position.set(o.couch[0], 0, o.couch[1]); p.add(s); box(s, 12, 2, 4, '#6f8fc0', 0, 0, 0, { round: 0.3 }); box(s, 12, 3.4, 1.2, '#6f8fc0', 0, 1.8, -1.6, { round: 0.3 }); info.seats.push({ x: o.couch[0] - 3.5, z: o.couch[1] + 0.4, y: 2.6, ry: 0 }, { x: o.couch[0], z: o.couch[1] + 0.4, y: 2.6, ry: 0 }, { x: o.couch[0] + 3.5, z: o.couch[1] + 0.4, y: 2.6, ry: 0 }); box(p, 7, 1.4, 3, '#8d6e63', o.couch[0], 0, o.couch[1] + 5); for (const x of [-2, 0, 2]) cyl(p, 0.7, 0.7, 0.1, '#ffffff', o.couch[0] + x, 1.4, o.couch[1] + 5); }
  if (o.plant) { cyl(p, 0.9, 0.7, 1.6, '#b0603a', 14, 0, -6); box(p, 2.4, 3, 2.4, '#5d9b47', 14, 1.6, -6, { round: 0.8 }); }
  info.update = (t) => { if (info.cake) info.cake.userData.flames.forEach((f, i) => { f.scale.y = 1.4 + Math.sin(t * 14 + i) * 0.3; f.visible = !(o.blowAt !== undefined && t > o.blowAt); }); };
  return info;
}

function poolGarden(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], sun: [10, 60, 40], hemi: 1.5, background: '#bfe3f2' };
  plane(p, 400, 400, M('#ffffff', { map: repeatTex(TEX.tiles('#e9e4da', '#dcd6ca'), 60, 60) }), 0, 0, 0, { rx: -Math.PI / 2 });
  // pink house with a wisteria pergola
  box(p, 70, 22, 4, M('#ffffff', { map: repeatTex(TEX.plaster('#f2c9c4'), 6, 2) }), 0, 0, -16);
  box(p, 70, 2, 5, '#d9604a', 0, 22, -16);
  for (const wx of [-22, -8, 8, 22]) { box(p, 6, 7, 0.3, '#ffffff', wx, 11, -13.9, { cast: false }); box(p, 5.2, 6.2, 0.35, M('#bfe4f2', { emissive: '#bfe4f2', ei: 0.3 }), wx, 11.4, -13.85, { cast: false }); }
  box(p, 60, 0.6, 0.6, '#f2f2f2', 0, 15.5, -7); for (const x of [-28, -14, 0, 14, 28]) box(p, 0.6, 15.5, 0.6, '#f2f2f2', x, 0, -7);
  for (let i = 0; i < 60; i++) { const x = -29 + i; box(p, 0.9, r.range(1.4, 3.2), 0.9, r.pick(['#9b7fd4', '#b69be6', '#8a6cc6']), x, 13 - r.range(0, 1.5), -7 + r.range(-0.5, 0.5), { cast: false, round: 0.3 }); if (i % 3 === 0) box(p, 1.6, 0.8, 1.4, '#6f9a4a', x, 15.6, -7, { cast: false, round: 0.3 }); }
  // long table with a red/white chequered cloth
  if (o.table !== false) {
    const tz = o.tableZ ?? -2;
    box(p, 26, 3.4, 4.4, M('#ffffff', { map: repeatTex(checkTex('#e8604c', '#ffffff', 8), 6, 1) }), 0, 0, tz);
    box(p, 26.4, 0.2, 4.6, M('#ffffff', { map: repeatTex(checkTex('#e8604c', '#ffffff', 8), 6, 1) }), 0, 3.4, tz, { cast: false });
    if (o.cake !== false) info.cake = cakeMesh(p, o.cakeX ?? 0, 3.6, tz + 0.6, { candles: o.candles ?? 8, scale: 1.0 });
    for (const x of [-9, -5, 5, 9]) { cyl(p, 0.25, 0.2, 1, M('#fff3c4', { transparent: true, opacity: 0.7 }), x, 3.6, tz + 1.0); }
  }
  // pool in front
  const pz = o.poolZ ?? 9;
  box(p, 60, 0.6, 12, '#e9e4da', 0, -0.3, pz);
  plane(p, 56, 10, M('#ffffff', { map: repeatTex(waterTex(), 6, 1.2), rough: 0.15 }), 0, 0.1, pz, { rx: -Math.PI / 2 });
  box(p, 56, 0.5, 0.7, '#ffffff', 0, 0, pz - 5.3, { cast: false });
  info.floaters = [buoy(p, -8, 0.4, pz + 1, '#e53935'), buoy(p, 10, 0.4, pz - 1, '#e53935')];
  sphere(p, 0.8, M('#ffffff', { map: stripeTex('#e53935', '#2e86de', 6) }), 3, 0.7, pz + 2.5);
  box(p, 4, 0.5, 0.6, '#ff5fa2', -16, 0.2, pz + 3, { round: 0.25, ry: 0.4 });
  if (o.deckchair) info.seats.push(deckchair(p, o.deckchair[0], o.deckchair[1], 0, '#5b8fd8'));
  info.update = (t) => { info.floaters.forEach((b, i) => { b.position.y = 0.4 + Math.sin(t * 2 + i * 2) * 0.12; b.rotation.z = t * 0.2 * (i ? 1 : -1); }); if (info.cake) info.cake.userData.flames.forEach((f, i) => { f.scale.y = 1.4 + Math.sin(t * 14 + i) * 0.3; }); };
  return info;
}

function terraceNight(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: '#101a40', hemi: 1.1, sunIntensity: 0.7, sun: [-10, 40, 30], sunCast: true };
  plane(p, 200, 200, M('#ffffff', { map: repeatTex(deckTex(), 20, 20) }), 0, 0.02, 0, { rx: -Math.PI / 2 });
  skyBackdrop(p, -160, 520, 300, -30, 'terrace', 1.2);
  // house wall with lit windows + fence
  box(p, 60, 16, 2, '#55505c', 0, 0, -22);
  for (const wx of [-18, -6, 6, 18]) box(p, 5, 6, 0.3, M('#ffd98a', { emissive: '#ffcf6b', ei: 1.0 }), wx, 5, -20.9, { cast: false });
  for (let x = -40; x < 40; x += 1.4) box(p, 0.9, 7, 0.4, '#7a5a42', x, 0, -14, { cast: false });
  stringLights(p, -30, 0, 12, -10, 1.5, 12); stringLights(p, 0, 30, 12, -10, 1.5, 12);
  for (const lx of [-20, 0, 20]) { const l = new THREE.PointLight('#ffd27a', 120, 40, 1.6); l.position.set(lx, 10, -8); p.add(l); }
  if (o.bbq !== false) bbq(p, o.bbqX ?? 4, o.bbqZ ?? -4, o.lit ?? true);
  for (let i = 0; i < 4; i++) box(p, 2.2, 0.5, 1.2, ['#f2c14e', '#5fa8e0', '#e85d75', '#ffffff'][i], -12 + i * 7, 0, 6 + (i % 2) * 2, { round: 0.2 });
  if (o.towels) for (const [x, z, ry, c] of o.towels) { const t = box(p, 4.2, 0.12, 8.4, M('#ffffff', { map: stripeTex(c || '#2e5fb8', '#ffffff', 10, false) }), x, 0.03, z, { cast: false, ry: ry || 0 }); info.beds.push({ x, z: z - 2.4, y: 0.6, ry: ry || 0 }); }
  if (o.plates) for (let i = 0; i < 5; i++) { cyl(p, 1.2, 1.2, 0.12, '#ffffff', o.plates[0] + Math.cos(i * 1.3) * 3.5, 0.05, o.plates[1] + Math.sin(i * 1.3) * 2.5); cyl(p, 0.8, 0.8, 0.2, '#f2c14e', o.plates[0] + Math.cos(i * 1.3) * 3.5, 0.12, o.plates[1] + Math.sin(i * 1.3) * 2.5); }
  const upd = meteorRig(p, r, { n: o.meteors ?? 5, area: [-100, 40, 60, 160], z: -150, period: o.period ?? 1.8, len: [14, 30], dist: [40, 80], scale: 1.4 });
  info.update = (t) => upd(t);
  return info;
}

function schoolGate(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], sun: [20, 60, 40], hemi: 1.45 };
  plane(p, 400, 400, M('#ffffff', { map: repeatTex(TEX.tiles('#e2ddd2', '#d6d0c3'), 80, 80) }), 0, 0, 0, { rx: -Math.PI / 2 });
  // school building behind
  const bz = -40;
  box(p, 70, 22, 12, '#e8c9a4', 0, 0, bz); box(p, 72, 1.4, 13, '#c0574a', 0, 22, bz);
  for (let fy = 4; fy < 19; fy += 7) for (let fx = -30; fx <= 30; fx += 7.5) { if (Math.abs(fx) < 5 && fy < 8) continue; box(p, 4, 5, 0.3, '#ffffff', fx, fy, bz + 6.05, { cast: false }); box(p, 3.4, 4.4, 0.35, M('#bfe4f2', { emissive: '#bfe4f2', ei: 0.25 }), fx, fy + 0.3, bz + 6.1, { cast: false }); }
  box(p, 26, 3, 0.4, M('#ffffff', { map: textTex(o.label || 'ÉCOLE', { bg: '#ffffff', color: '#c0574a', size: 160, w: 1000, h: 170 }) }), 0, 18, bz + 6.3, { cast: false });
  clockWall(p, 0, 23, bz + 6.4, 1.8);
  // green railings + open gate
  for (const sx of [-1, 1]) { for (let x = 4; x < 40; x += 0.9) box(p, 0.22, 7, 0.22, '#2f5d3a', sx * x, 0, -6, { cast: false }); box(p, 36, 0.3, 0.3, '#2f5d3a', sx * 22, 6.8, -6); box(p, 36, 0.3, 0.3, '#2f5d3a', sx * 22, 1, -6); box(p, 1, 9, 1, '#2f5d3a', sx * 3.6, 0, -6); }
  for (let i = 0; i < 6; i++) tree(p, -40 + i * 16, -24, r, 1.1, 'round');
  if (o.leaves !== false) for (let i = 0; i < 40; i++) box(p, 0.4, 0.05, 0.3, r.pick(['#e2a93b', '#d98a2b', '#c9a24b']), r.range(-20, 20), 0.04, r.range(-4, 14), { cast: false, ry: r() * 3 });
  if (o.bench) { box(p, 7, 0.4, 1.8, '#8d5a34', o.bench[0], 2, o.bench[1]); box(p, 7, 2, 0.3, '#8d5a34', o.bench[0], 2.4, o.bench[1] - 0.9); for (const dx of [-3, 3]) box(p, 0.3, 2, 1.6, '#333', o.bench[0] + dx, 0, o.bench[1]); }
  return info;
}

function phoneHand(p, r, night, o = {}) {
  // a phone held by one or two hands, screen content driven by envOpts.mode
  const info = { stage: { x: 0, z: 0 }, interior: true, background: o.bg || '#dfe9e4', seats: [], beds: [], lampPoints: [], sun: [10, 30, 40], hemi: 1.5, bounds: { minX: -50, maxX: 50, minZ: -50, maxZ: 50, maxY: 50 } };
  if (o.room) { // soft blurred room behind: a wall with shelves
    const wall = plane(p, 60, 60, M('#ffffff', { map: repeatTex(TEX.plaster(o.room), 4, 4) }), 0, -10, -10, {});
    shelfBooks(p, -6, 14, -9, 8, r); box(p, 4, 3, 0.2, '#7fb0d8', 7, 13, -9.5, { cast: false });
    if (o.floor) plane(p, 60, 20, M(o.floor), 0, -2, -2, { rx: -Math.PI / 2 });
  }
  if (o.starry) { plane(p, 80, 80, M('#ffffff', { map: skyTex('phone', 1.3), basic: true, fog: false }), 0, 0, -12, {}); info.background = '#0f1838'; }
  const g = new THREE.Group(); g.position.set(0, 7.2, 0); g.rotation.x = -0.06; p.add(g);
  const frameCol = o.frame || '#ff8a1f';
  box(g, 6.6, 12.8, 0.6, frameCol, 0, -6.4, -0.05, { round: 0.7 });
  box(g, 6.2, 12.4, 0.62, '#1b1b1b', 0, -6.2, 0, { round: 0.6 });
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(5.7, 11.4), new THREE.MeshBasicMaterial({ color: '#ffffff', toneMapped: false })); scr.position.set(0, 0, 0.33); g.add(scr);
  const skin = o.skin || '#f0c49a';
  const hands = [];
  const mk = (sx) => { // a hand coming from the bottom, palm behind the phone, thumb on the edge
    const h = new THREE.Group(); h.position.set(o.hands === 2 ? sx * 1.8 : 0, -6.2, -0.75); g.add(h);
    const pw = o.hands === 2 ? 3.2 : 5.4;
    box(h, pw, 3.4, 1.1, skin, 0, -2.4, 0, { round: 0.5 });
    const thx = o.hands === 2 ? -sx * 1.2 : -sx * 3.35, fx = o.hands === 2 ? sx * 1.5 : sx * 3.4;
    const th = box(h, 0.9, 2.8, 0.9, skin, thx, -0.6, 1.05, { round: 0.4 }); th.rotation.z = -sx * 0.25;
    for (let i = 0; i < 3; i++) box(h, 0.85, 0.85, 1.5, skin, fx, 0.6 + i * 1.25, 0.55, { round: 0.32 });
    box(h, pw - 0.4, 6, 1.6, o.sleeve || '#ff8a1f', 0, -8.2, -0.2, { round: 0.4 });
    hands.push({ h, th }); };
  if (o.hands === 2) { mk(-1); mk(1); } else mk(1);
  const W0 = 360, H0 = 720;
  info.update = (t, u) => {
    const mode = o.mode || 'contacts';
    let key = 'ph|' + mode + '|' + JSON.stringify(o);
    let k = 0;
    if (mode === 'contacts') { k = Math.floor(clamp((u - (o.at?.[0] ?? 0.1)) / Math.max(0.01, (o.at?.[1] ?? 0.8) - (o.at?.[0] ?? 0.1)), 0, 1) * (o.count ?? 14)); key += k; }
    if (mode === 'vocal' || mode === 'chat') { k = clamp(u, 0, 1); key += Math.floor(k * 20); }
    scr.material.map = canvasTex(key, W0, H0, (c) => {
      const W = W0, H = H0;
      if (mode === 'photo') { const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#141d44'); gr.addColorStop(1, '#2a3a78'); c.fillStyle = gr; c.fillRect(0, 0, W, H); c.filter = 'blur(3px)'; c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 12; c.lineCap = 'round'; for (const [x, y, l] of [[90, 210, 150], [200, 330, 110], [60, 420, 80]]) { c.beginPath(); c.moveTo(x, y); c.lineTo(x + l, y + l * 0.9); c.stroke(); } c.filter = 'none'; for (let i = 0; i < 60; i++) { c.fillStyle = 'rgba(255,255,255,0.7)'; c.fillRect((i * 97) % W, (i * 53) % H, 3, 3); } c.fillStyle = '#5ab4f0'; c.fillRect(W - 90, H - 70, 70, 40); return; }
      c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, H);
      c.fillStyle = '#f2f2f2'; c.fillRect(0, 0, W, 70); c.fillStyle = '#e0c6a0'; c.beginPath(); c.arc(40, 36, 18, 0, 7); c.fill(); c.fillStyle = '#9e9e9e'; c.fillRect(70, 26, 140, 10); c.fillRect(70, 44, 90, 8);
      if (mode === 'contacts') {
        const cols = ['#f2a6c9', '#7ec8f2', '#9be08f', '#f2d36b', '#b58ae0', '#ff9f6b'];
        for (let i = 0; i < 16; i++) { const x = 62 + (i % 4) * 78, y = 230 + Math.floor(i / 4) * 80; c.fillStyle = cols[i % 6]; c.beginPath(); c.arc(x, y, 30, 0, 7); c.fill(); c.fillStyle = '#f0c49a'; c.beginPath(); c.arc(x, y - 4, 13, 0, 7); c.fill(); if (i < k) { c.strokeStyle = '#ff8a1f'; c.lineWidth = 6; c.beginPath(); c.arc(x, y, 34, 0, 7); c.stroke(); } }
        if (k > 0) { c.fillStyle = OUT; c.font = '700 120px "Poppins"'; c.textAlign = 'center'; c.fillText(String(k), W / 2, 170); c.textAlign = 'left'; }
        c.fillStyle = '#ff8a1f'; c.beginPath(); c.roundRect(110, 580, 140, 50, 25); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(170, 592); c.lineTo(194, 605); c.lineTo(170, 618); c.fill();
      } else if (mode === 'chat') {
        const lines = o.lines || ['Joyeux anniv !', 'Bon anniv ma belle 🎉', 'JOYEUX ANNIVERSAIRE', 'Désolé pour hier', 'Bon anniv !'];
        c.font = '22px "Poppins"'; const n = Math.max(1, Math.ceil(k * lines.length));
        lines.slice(0, n).forEach((l, i) => { const y = 100 + i * 92; c.fillStyle = ['#f2a6c9', '#7ec8f2', '#9be08f', '#f2d36b', '#b58ae0'][i % 5]; c.beginPath(); c.arc(36, y + 26, 16, 0, 7); c.fill(); c.fillStyle = '#eef0f3'; c.beginPath(); c.roundRect(62, y, 270, 60, 18); c.fill(); c.fillStyle = '#222'; c.fillText(l, 78, y + 38); });
      } else if (mode === 'vocal') {
        c.fillStyle = '#e0c6a0'; c.beginPath(); c.arc(40, 130, 22, 0, 7); c.fill(); c.fillStyle = '#eef0f3'; c.beginPath(); c.roundRect(20, 180, 320, 120, 26); c.fill();
        c.fillStyle = '#2e6fd8'; c.beginPath(); c.arc(80, 240, 34, 0, 7); c.fill(); c.fillStyle = '#fff'; if (k > 0.15) { c.fillRect(68, 224, 8, 32); c.fillRect(84, 224, 8, 32); } else { c.beginPath(); c.moveTo(70, 222); c.lineTo(96, 240); c.lineTo(70, 258); c.fill(); }
        for (let i = 0; i < 26; i++) { const hh = 8 + Math.abs(Math.sin(i * 1.7)) * 40; c.fillStyle = i / 26 < k ? '#2e6fd8' : '#9fb4d8'; c.fillRect(130 + i * 7.5, 240 - hh / 2, 5, hh); }
        c.fillStyle = '#555'; c.font = '20px "Poppins"'; c.fillText('vocal', 120, 290); c.fillText('0:12', 290, 290);
        if (o.notes && k > 0.2) { c.font = '64px "Poppins"'; c.fillStyle = '#e8604c'; c.fillText('♪', 220, 400 + Math.sin(t * 6) * 10); c.fillStyle = '#7b3fe4'; c.fillText('♫', 280, 450 + Math.cos(t * 5) * 10); }
      } else if (mode === 'notif') {
        c.fillStyle = '#20263a'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,0.92)'; c.beginPath(); c.roundRect(24, 120, 312, 90, 22); c.fill(); c.fillStyle = '#e0c6a0'; c.beginPath(); c.arc(64, 165, 22, 0, 7); c.fill(); c.fillStyle = '#333'; c.font = '700 22px "Poppins"'; c.fillText(o.title || 'Papa & Maman', 100, 158); c.font = '20px "Poppins"'; c.fillText(o.text || '📷 Photo', 100, 188);
      } else if (mode === 'calendar') {
        c.fillStyle = OUT; c.font = '700 34px "Poppins"'; c.textAlign = 'center'; c.fillText(o.month || 'SEPTEMBRE', W / 2, 130);
        c.font = '26px "Poppins"'; const startDow = o.startDow ?? 5; for (let d = 1; d <= 30; d++) { const cell = d - 1 + startDow, x = 40 + (cell % 7) * 47, y = 200 + Math.floor(cell / 7) * 60; if (d === (o.day ?? 2)) { c.fillStyle = '#e8604c'; c.beginPath(); c.arc(x, y - 9, 24, 0, 7); c.fill(); c.fillStyle = '#fff'; } else c.fillStyle = OUT; c.fillText(String(d), x, y); }
        c.textAlign = 'left';
      }
    });
    scr.material.needsUpdate = true;
    for (const { th } of hands) th.position.y = 0.2 + (mode === 'contacts' && u < 0.85 ? Math.abs(Math.sin(t * 9)) * 0.4 : 0);
    g.position.y = 7.2 + (o.buzz ? Math.sin(t * 60) * 0.06 : 0);
  };
  return info;
}


function classWhy(p, r, night, o = {}) {
  // classroom: blackboard on the back wall (-z), teacher desk in front of it, pupils face the board,
  // a back wall (+z) with a cork board so the pupils can be filmed from the board side. No auto-seats.
  const W = 36, D = 30, H = 14;
  const info = room(p, W, D, H, o.wall || '#f2e6c4', M('#ffffff', { map: repeatTex(TEX.wood(), 7, 7) }));
  info.stage = { x: 0, z: 0 };
  const bb = canvasTex('wbboard' + (o.white ? 'w' : 'g'), 1024, 400, (g, w, h) => {
    g.fillStyle = o.white ? '#f7f7f4' : '#2f5d46'; g.fillRect(0, 0, w, h); g.strokeStyle = o.white ? '#e8604c' : '#ffffffcc'; g.lineWidth = 5;
    for (let i = 0; i < 5; i++) { g.beginPath(); for (let x = 60; x < 960; x += 20) g.lineTo(x, 80 + i * 60 + Math.sin(x * 0.05 + i) * 8); g.stroke(); }
  });
  box(p, 24, 9, 0.4, '#8d5a34', 0, 3.2, -D / 2 + 0.25, { cast: false }); box(p, 23, 8.2, 0.5, M('#ffffff', { map: bb }), 0, 3.6, -D / 2 + 0.3, { cast: false });
  clockWall(p, 14, 11.5, -D / 2 + 0.3, 1.1);
  for (let i = 0; i < 3; i++) box(p, 2.2, 1.8, 0.15, ['#e85d75', '#5fa8e0', '#8fd18a'][i], -12 + i * 3, 12, -D / 2 + 0.3, { cast: false });
  for (const z of [-6, 4]) windowPane(p, -W / 2 + 0.4, 10.5, z, 7, 5.5, { night });
  // back wall (+z) with cork board, shelves and coat hooks
  const bw = M('#ffffff', { map: repeatTex(TEX.plaster(o.wall || '#f2e6c4'), 3.6, 1.4) });
  box(p, W, H, 0.6, bw, 0, 0, D / 2 + 0.3, { cast: false });
  box(p, 10, 6, 0.3, '#c99a5b', -6, 6, D / 2 - 0.1, { cast: false }); for (let i = 0; i < 6; i++) box(p, 2.2, 2.6, 0.12, ['#ffffff', '#fdd835', '#f8bbd0', '#b3e5fc', '#c8e6c9', '#ffffff'][i], -9.6 + (i % 3) * 3.4, 7.6 - Math.floor(i / 3) * 3, D / 2 - 0.3, { cast: false });
  for (let i = 0; i < 4; i++) for (let k = 0; k < 3; k++) box(p, 1.6, 1.6, 1.2, ['#e85d75', '#5fa8e0', '#f2c14e', '#8fd18a'][(i + k) % 4], 6 + i * 2, 1 + k * 2, D / 2 - 0.9);
  // teacher desk
  if (o.desk !== false) { const tx = o.deskX ?? 0, tz = o.deskZ ?? -9; box(p, 9, 2.8, 4, '#a1887f', tx, 0, tz); box(p, 9.4, 0.4, 4.4, '#8d6e63', tx, 2.8, tz); for (let i = 0; i < 4; i++) box(p, 1.8, 0.2, 2.4, '#ffffff', tx - 2.5, 3.2 + i * 0.2, tz, { cast: false }); box(p, 1.2, 1.4, 1.2, '#7cb342', tx + 3, 3.2, tz, { round: 0.4 }); }
  // pupil desks (rows facing the board)
  for (const z of (o.rows || [-1, 6])) for (const x of (o.cols || [-10, -3.5, 3.5, 10])) {
    box(p, 5.4, 0.35, 2.8, '#c8a27a', x, 3.4, z - 2.3); for (const sx of [-2.4, 2.4]) box(p, 0.3, 3.4, 2.4, '#8d6e63', x + sx, 0, z - 2.3);
    box(p, 1.4, 0.25, 1.0, r.pick(['#ffffff', '#fdd835', '#ef5350', '#90caf9']), x + r.range(-1.5, 1.5), 3.75, z - 2.3, { cast: false });
  }
  return info;
}

function kitchenWhy(p, r, night, o = {}) {
  // family kitchen: low table in the middle with two chairs behind it (people face the camera, +z),
  // counter + green cabinets + window on the back wall, fridge on the left, wall calendar spot at x -7.
  const W = 30, D = 24, H = 13;
  const info = room(p, W, D, H, o.wall || '#eef0e2', M('#ffffff', { map: repeatTex(TEX.tiles(o.floorA || '#c79a82', o.floorB || '#b38670'), 6, 10) }));
  info.stage = { x: 0, z: 0 };
  const bz = -D / 2;
  box(p, 18, 3.8, 3.2, '#9cc49a', 4, 0, bz + 1.6); box(p, 18.4, 0.4, 3.6, '#f4f1ea', 4, 3.8, bz + 1.6);
  for (let i = 0; i < 4; i++) box(p, 4.2, 3.4, 1.6, '#a9cfa6', -2 + i * 4.4, 8.8, bz + 0.8);
  windowPane(p, 4, 7.6, bz + 0.2, 6, 3.4, { night });
  box(p, 1.6, 0.25, 1.2, '#9e9e9e', 6, 4.1, bz + 1.6, { cast: false });
  box(p, 4.6, 10.5, 4, '#f7f7f4', -10.8, 0, bz + 2.2, { round: 0.3 }); box(p, 0.3, 3, 0.3, '#9e9e9e', -9, 5.5, bz + 4.25);
  box(p, 1.6, 1.2, 0.1, '#ffd54f', -11.5, 8.2, bz + 4.25, { cast: false }); box(p, 1.2, 1.4, 0.1, '#81d4fa', -10, 6.6, bz + 4.25, { cast: false });
  // pendant lamp
  cyl(p, 0.05, 0.05, 3, '#555', 0, H - 3, 0); cyl(p, 1.4, 0.5, 1.0, M('#fff3c4', { emissive: '#ffe7a0', ei: night ? 1.4 : 0.3 }), 0, H - 4, 0);
  if (night) { const l = new THREE.PointLight('#ffd9a0', 160, 30, 1.6); l.position.set(0, 8.5, 1); p.add(l); }
  // table + chairs behind it
  const ty = o.tableY ?? 3.0;
  if (o.table !== false) {
    box(p, 10, 0.4, 5, M('#ffffff', { map: repeatTex(checkTex('#cfe3f2', '#ffffff', 10), 2, 1) }), 0, ty - 0.4, 0);
    box(p, 10.2, 1.4, 5.2, '#a87c5a', 0, ty - 1.8, 0, { cast: false });
    for (const [x, z] of [[-4.6, -2.2], [4.6, -2.2], [-4.6, 2.2], [4.6, 2.2]]) box(p, 0.4, ty - 1.8, 0.4, '#8d6e63', x, 0, z);
    for (const x of (o.chairs || [-2.5, 2.5])) { box(p, 2.6, 0.4, 2.6, '#8d6e63', x, 2.0, -3.8); box(p, 2.6, 2.2, 0.4, '#8d6e63', x, 2.0, -5.1); for (const [dx, dz] of [[-1.1, -1.1], [1.1, -1.1], [-1.1, 1.1], [1.1, 1.1]]) box(p, 0.3, 2.0, 0.3, '#6d4c41', x + dx, 0, -3.8 + dz); info.seats.push({ x, z: -3.8, y: 2.4, ry: 0 }); }
  }
  return info;
}

export const WHY_ENVIRONMENTS = {
  kitchen_why: kitchenWhy,
  class_why: classWhy,
  maternity, night_window: nightWindow, star_town: starTown, driveway, party_room: partyRoom,
  pool_garden: poolGarden, terrace_night: terraceNight, school_gate: schoolGate, phone_hand: phoneHand,
};

// world props usable in any environment
export function whyProp(world, wp, st, r, movers) {
  const X = st.x + (wp.pos?.[0] ?? 0), Z = st.z + (wp.pos?.[1] ?? 0);
  switch (wp.kind) {
    case 'van': van(world, X, Z, wp.facing ?? 0, { open: wp.open, color: wp.color, rack: wp.rack }); return true;
    case 'buoy': buoy(world, X, wp.y ?? 0.45, Z, wp.color || '#ffd23f', wp.rx ?? Math.PI / 2); return true;
    case 'cake_big': { const c = cakeMesh(world, X, wp.y ?? 3.8, Z, { candles: wp.candles ?? 6, kind: wp.cakeKind, scale: wp.scale || 1 }); c.userData.flick = true; c.userData.blowAt = wp.blowAt; movers.push(c); return true; }
    case 'deckchair': deckchair(world, X, Z, wp.facing ?? 0, wp.color || '#5b8fd8'); return true;
    case 'bbq': bbq(world, X, Z, wp.lit); return true;
    case 'balloons': balloons(world, X, Z, r); return true;
    case 'gift_bags': giftBags(world, X, Z); return true;
    case 'trolley': { const g = new THREE.Group(); g.position.set(X, 0, Z); g.rotation.y = wp.facing ?? 0; world.add(g); box(g, 3.4, 4.6, 1.8, wp.color || '#3fbf5f', 0, 0.6, 0, { round: 0.3 }); for (const dx of [-1.1, 1.1]) { box(g, 0.25, 2.6, 0.25, '#333', dx, 5.2, -0.6); sphere(g, 0.3, '#222', dx, 0.3, 0.6); } box(g, 2.5, 0.3, 0.3, '#333', 0, 7.7, -0.6); for (let i = 0; i < 3; i++) box(g, 3.45, 0.3, 1.85, ['#f2c14e', '#ffffff', '#f2c14e'][i], 0, 2 + i * 0.6, 0, { cast: false }); return true; }
    case 'cart': { // supermarket trolley with school supplies + a birthday cake
      const g = new THREE.Group(); g.position.set(X, 0, Z); g.rotation.y = wp.facing ?? 0; world.add(g);
      const wire = M('#c9d0d6', { metal: 0.6, rough: 0.3 });
      for (let i = 0; i < 6; i++) box(g, 0.08, 2.6, 0.08, wire, -1.6 + i * 0.64, 2.2, 2.2, { cast: false });
      for (let i = 0; i < 6; i++) box(g, 0.08, 2.6, 0.08, wire, -1.6 + i * 0.64, 2.2, -2.4, { cast: false });
      for (let i = 0; i < 8; i++) box(g, 0.08, 2.6, 0.08, wire, -1.7, 2.2, -2.4 + i * 0.66, { cast: false }), box(g, 0.08, 2.6, 0.08, wire, 1.7, 2.2, -2.4 + i * 0.66, { cast: false });
      box(g, 3.5, 0.1, 4.8, wire, 0, 2.2, -0.1); box(g, 3.5, 0.15, 0.15, wire, 0, 4.8, 2.2); box(g, 3.5, 0.15, 0.15, wire, 0, 4.8, -2.4);
      box(g, 3.4, 0.3, 0.3, '#e8604c', 0, 5.4, -3.2); for (const dx of [-1.5, 1.5]) { box(g, 0.12, 3.2, 0.12, wire, dx, 2.2, -2.6); sphere(g, 0.35, '#333', dx, 0.35, 2); sphere(g, 0.35, '#333', dx, 0.35, -2.2); box(g, 0.12, 2.0, 0.12, wire, dx, 0.3, 0); }
      const items = wp.items || ['notebook', 'notebook', 'pencils', 'cake'];
      items.forEach((it, i) => { const ix = -0.8 + (i % 2) * 1.5, iz = -1.4 + Math.floor(i / 2) * 1.8; if (it === 'cake') cakeMesh(g, ix, 2.3, iz, { candles: 0, kind: 'choc', scale: 0.55 }); else if (it === 'pencils') { for (let k = 0; k < 6; k++) box(g, 0.15, 1.6, 0.15, ['#e53935', '#fdd835', '#1e88e5', '#43a047', '#8e24aa', '#ff7a1a'][k], ix - 0.4 + k * 0.16, 2.3, iz, { cast: false }); } else box(g, 1.2, 0.3, 1.6, r.pick(['#e53935', '#1e88e5', '#fdd835', '#43a047']), ix, 2.3 + (i % 3) * 0.3, iz, { ry: r.range(-0.4, 0.4) }); });
      return true; }
    case 'calendar': { const tx = canvasTex('cal|' + (wp.day ?? 2) + (wp.month || 'SEPTEMBRE'), 400, 480, (c, W, H) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, W, H); c.fillStyle = '#e8604c'; c.fillRect(0, 0, W, 80); c.fillStyle = '#fff'; c.font = '700 40px "Poppins"'; c.textAlign = 'center'; c.fillText(wp.month || 'SEPTEMBRE', W / 2, 55); c.fillStyle = OUT; c.font = '30px "Poppins"'; for (let d = 1; d <= 30; d++) { const cell = d - 1 + (wp.startDow ?? 5), x = 34 + (cell % 7) * 55, y = 140 + Math.floor(cell / 7) * 62; if (d === (wp.day ?? 2)) { c.strokeStyle = '#e8604c'; c.lineWidth = 6; c.beginPath(); c.arc(x, y - 10, 26, 0, 7); c.stroke(); } c.fillStyle = OUT; c.fillText(String(d), x, y); } });
      box(world, wp.w || 4, (wp.w || 4) * 1.2, 0.15, M('#ffffff', { map: tx }), X, wp.y ?? 6, Z, { cast: false, ry: wp.facing ?? 0 }); return true; }
    case 'date_card': box(world, 2.4, 2.1, 0.12, M('#ffffff', { map: dateCardTex(wp.num || '2', wp.month || 'SEPT.', wp.color || '#7b3fe4') }), X, wp.y ?? 6, Z, { cast: false, ry: wp.facing ?? 0 }); return true;
    case 'big_text': box(world, wp.w || 8, (wp.w || 8) * 0.3, 0.12, M('#ffffff', { map: textTex(wp.text, { bg: wp.bg || '#1b1b1b', color: wp.color || '#ffffff', size: 120, w: 1000, h: 300, font: 'Poppins' }) }), X, wp.y ?? 5, Z, { cast: false, ry: wp.facing ?? 0 }); return true;
    case 'shrub': shrub(world, X, Z, wp.scale || 1); return true;
    case 'desk_row': { for (let i = 0; i < (wp.n || 4); i++) { const dx = X + (i - ((wp.n || 4) - 1) / 2) * 6; box(world, 5, 0.35, 3, '#c8a27a', dx, 3.4, Z); for (const sx of [-2.2, 2.2]) box(world, 0.3, 3.4, 2.6, '#8d6e63', dx + sx, 0, Z); if (wp.books) box(world, 1.6, 0.25, 1.2, r.pick(['#ffffff', '#fdd835', '#ef5350']), dx + 0.8, 3.75, Z, { cast: false }); } return true; }
    case 'teacher_desk': { box(world, 9, 3.8, 4, '#a1887f', X, 0, Z); box(world, 9.4, 0.4, 4.4, '#8d6e63', X, 3.8, Z); for (let i = 0; i < 4; i++) box(world, 1.6, 0.25, 2.2, '#ffffff', X - 2.5, 4.2 + i * 0.25, Z, { cast: false }); box(world, 1.2, 0.3, 1.6, '#1e88e5', X + 2, 4.2, Z, { cast: false }); return true; }
    case 'front_door': { const g = doorPanel(world, X, Z, wp.facing ?? 0, wp.color || '#6f8fb0'); if (wp.open) g.children[1].rotation.y = -1.2; return true; }
    default: return false;
  }
}
export function updateWhyMovers(movers, t) { for (const g of movers) if (g.userData.flick) g.userData.flames.forEach((f, i) => { f.scale.y = 1.4 + Math.sin(t * 14 + i) * 0.3; f.visible = !(g.userData.blowAt !== undefined && t > g.userData.blowAt); }); }
