// « Noël » toolkit: Christmas living / dining room, maternity ward on Christmas night, ski slope,
// full-screen insert cards (calendar page, clock, gift tag, end question) + world props
// (Christmas tree, yule log with a candle, birthday cake, crib, wall calendar, garland, snowman).
import * as THREE from 'three';
import { M, box, cyl, sphere, plane, canvasTex, repeatTex, TEX, clamp, lerp, smooth, easeOutBack } from './core.js';
import { tree, ground } from './environments.js';

const XMAS_COLS = ['#e53935', '#fdd835', '#1e88e5', '#43a047', '#ff7a1a', '#ffffff'];

function xroom(p, W, D, H, wallCol, floorMat, night) {
  const info = { stage: { x: 0, z: 0 }, interior: true, seats: [], beds: [], lampPoints: [], bounds: { minX: -W / 2 + 1.2, maxX: W / 2 - 1.2, minZ: -D / 2 + 1.2, maxZ: D / 2 - 1.2, maxY: H - 0.6 } };
  plane(p, W, D, floorMat, 0, 0.01, 0, { rx: -Math.PI / 2 });
  const wm = M('#ffffff', { map: repeatTex(TEX.plaster(wallCol), W / 10, H / 10) });
  box(p, W, H, 0.6, wm, 0, 0, -D / 2 - 0.3, { cast: false });
  box(p, 0.6, H, D, wm, -W / 2 - 0.3, 0, 0, { cast: false });
  box(p, 0.6, H, D, wm, W / 2 + 0.3, 0, 0, { cast: false });
  box(p, W, H, 0.6, wm, 0, 0, D / 2 + 0.3, { cast: false });
  box(p, W, 0.5, D, '#f4f1ea', 0, H, 0, { cast: false });
  box(p, W, 0.8, 0.2, '#ffffff', 0, 0, -D / 2 + 0.05, { cast: false });
  return info;
}

// snowy night window: dark blue glass with snowflakes painted on it
function snowWindow(p, x, y, z, w, h, night, ry = 0) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; p.add(g);
  box(g, w + 0.8, h + 0.8, 0.3, '#ffffff', 0, -0.4, 0, { cast: false });
  const tx = canvasTex('snowwin' + night, 256, 256, (c) => {
    const gr = c.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, night ? '#0d1b4a' : '#8ec5ff'); gr.addColorStop(1, night ? '#27408b' : '#d6ecff'); c.fillStyle = gr; c.fillRect(0, 0, 256, 256);
    c.fillStyle = '#ffffff'; for (let i = 0; i < 60; i++) { c.globalAlpha = 0.5 + (i % 5) * 0.1; c.beginPath(); c.arc((i * 73) % 256, (i * 131) % 230, 2 + (i % 3), 0, 7); c.fill(); }
    c.globalAlpha = 1; c.fillRect(0, 226, 256, 30);
    if (night) { c.fillStyle = '#fff6c8'; c.beginPath(); c.arc(200, 50, 20, 0, 7); c.fill(); }
  });
  box(g, w, h, 0.35, M('#ffffff', { map: tx, emissive: '#ffffff', emissiveMap: tx, ei: 0.7 }), 0, 0, 0.02, { cast: false });
  box(g, 0.25, h, 0.4, '#ffffff', 0, 0, 0.02, { cast: false }); box(g, w, 0.25, 0.4, '#ffffff', 0, h / 2 - 0.1, 0.02, { cast: false });
  return g;
}

function garland(p, x0, x1, y, z, n = 18) {
  for (let i = 0; i <= n; i++) {
    const t = i / n, x = lerp(x0, x1, t), yy = y - Math.sin(t * Math.PI * 3) ** 2 * 0.8;
    sphere(p, 0.42, '#2e7d32', x, yy, z, { seg: 6, cast: false });
    sphere(p, 0.16, M(XMAS_COLS[i % 5], { emissive: XMAS_COLS[i % 5], ei: 1.8 }), x, yy - 0.35, z + 0.3, { seg: 6, cast: false });
  }
}

export function xmasTree(p, x, z, s = 1, night = true) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); p.add(g);
  cyl(g, 1.6, 1.3, 1.4, '#b71c1c', 0, 0, 0, { seg: 10 });
  cyl(g, 0.45, 0.45, 1.6, '#6d4c41', 0, 1.2, 0, { seg: 8 });
  const tiers = [[4.2, 3.6, 2.4], [3.4, 3.2, 4.6], [2.5, 2.8, 6.6], [1.6, 2.4, 8.4]];
  for (const [r, h, y] of tiers) { const c = new THREE.Mesh(new THREE.ConeGeometry(r, h, 10), M('#2e8b3a', { rough: 0.8 })); c.position.y = y + h / 2; c.castShadow = true; g.add(c); }
  for (let i = 0; i < 34; i++) {
    const t = i / 34, y = 2.8 + t * 7.2, r = lerp(3.9, 0.8, t) * 0.92, a = i * 2.4;
    sphere(g, i % 3 ? 0.28 : 0.4, M(XMAS_COLS[i % 5], { emissive: XMAS_COLS[i % 5], ei: night ? 1.6 : 0.5, rough: 0.3 }), Math.cos(a) * r, y, Math.sin(a) * r, { seg: 8, cast: false });
  }
  const star = new THREE.Mesh(new THREE.OctahedronGeometry(0.9), M('#ffd23f', { emissive: '#ffc107', ei: 2.2 })); star.position.y = 11.6; g.add(star);
  // presents
  [[2.6, 2.2, '#e53935'], [-2.4, 2.4, '#1e88e5'], [0.6, 3.4, '#7b3fe4'], [-1, -2.8, '#43a047']].forEach(([gx, gz, col], i) => {
    const sz = 1.4 + (i % 2) * 0.5; box(g, sz, sz, sz, col, gx, 0, gz, { round: 0.08 });
    box(g, sz + 0.04, sz + 0.04, 0.25, '#fdd835', gx, 0, gz, { cast: false }); box(g, 0.25, sz + 0.04, sz + 0.04, '#fdd835', gx, 0, gz, { cast: false });
  });
  if (night) { const l = new THREE.PointLight('#ffcf80', 60, 26, 1.6); l.position.set(0, 6, 3); g.add(l); }
  return g;
}

function fireplace(p, x, z, ry, night) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g);
  box(g, 9, 6.5, 2.2, '#b5654a', 0, 0, 0); box(g, 10, 0.6, 2.8, '#efe6d8', 0, 6.5, 0.2);
  box(g, 5, 3.6, 0.4, '#2b1a12', 0, 0.6, 1.0, { cast: false });
  for (let i = 0; i < 3; i++) box(g, 3, 0.5, 0.5, '#6d4c41', 0, 0.8 + i * 0.4, 0.9, { ry: (i - 1) * 0.3, cast: false });
  const fl = sphere(g, 0.9, M('#ff9800', { emissive: '#ff6d00', ei: 2.4 }), 0, 1.8, 1.0, { cast: false }); fl.scale.set(1.4, 1.2, 0.5);
  if (night) { const l = new THREE.PointLight('#ff8a3d', 50, 22, 1.5); l.position.set(0, 2.5, 3); g.add(l); }
  [-3, -1, 1, 3].forEach((sx, i) => { box(g, 1.0, 1.7, 0.4, i % 2 ? '#ffffff' : '#d32f2f', sx, 4.4, 1.3, { round: 0.1 }); box(g, 1.1, 0.5, 0.45, i % 2 ? '#d32f2f' : '#ffffff', sx, 6.0, 1.3, { cast: false }); box(g, 0.8, 0.6, 0.4, i % 2 ? '#ffffff' : '#d32f2f', sx + 0.35, 4.4, 1.3); });
  garland(g, -4.8, 4.8, 7.4, 0.6, 12);
  return g;
}

function dinnerTable(p, info, cx, cz, n = 3, o = {}) {
  // long table along x with n chairs on the back side (facing camera) and n on the front side
  const L = n * 4 + 2;
  box(p, L, 0.4, 6, '#8d5a34', cx, 2.6, cz); box(p, L + 0.4, 0.06, 6.4, M('#ffffff', { map: canvasTex('nappe', 128, 128, (c) => { c.fillStyle = '#c62828'; c.fillRect(0, 0, 128, 128); c.fillStyle = '#ffffff22'; for (let i = 0; i < 8; i++) { c.fillRect(i * 16, 0, 6, 128); c.fillRect(0, i * 16, 128, 6); } }, { repeat: [4, 2] }) }), cx, 3.0, cz, { cast: false });
  for (const [lx, lz] of [[-L / 2 + 0.6, -2.4], [L / 2 - 0.6, -2.4], [-L / 2 + 0.6, 2.4], [L / 2 - 0.6, 2.4]]) box(p, 0.5, 2.6, 0.5, '#6d4c41', cx + lx, 0, cz + lz);
  for (let i = 0; i < n; i++) {
    const x = cx - (n - 1) * 2 + i * 4;
    for (const side of o.front === false ? [-1] : [-1, 1]) {
      const z = cz + side * 4.2;
      box(p, 2.6, 0.4, 2.6, '#a1662f', x, 1.8, z); box(p, 2.6, 4.2, 0.4, '#a1662f', x, 1.8, z + side * 1.2); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) box(p, 0.3, 1.8, 0.3, '#6d4c41', x + a * 1.1, 0, z + b * 1.1);
      info.seats.push({ x, z: z - side * 0.2, y: 2.2, ry: side < 0 ? 0 : Math.PI });
      // plate + glass
      cyl(p, 0.9, 0.9, 0.08, '#ffffff', x, 3.05, cz + side * 1.9, { cast: false }); cyl(p, 0.22, 0.18, 0.7, M('#e1f5fe', { transparent: true, opacity: 0.6 }), x + 1.1, 3.05, cz + side * 1.6, { cast: false });
    }
  }
  return { top: 3.08, L };
}

// ---------------------------------------------------------------- environments --
function xmasRoom(p, r, night, o = {}) {
  const W = 38, D = 32, H = 13;
  const info = xroom(p, W, D, H, o.wall || '#f3e3c8', M('#ffffff', { map: repeatTex(TEX.wood(), 6, 6) }), night);
  info.stage = { x: 0, z: 0 };
  info.background = '#1a1a1a';
  box(p, 18, 0.08, 12, M('#ffffff', { map: TEX.carpet('#8e2b2b') }), 0, 0.02, 0, { cast: false });
  snowWindow(p, -9, 7.2, -15.7, 7, 5.4, night); snowWindow(p, 9, 7.2, -15.7, 7, 5.4, night);
  garland(p, -18, 18, 12.2, -15.6, 30);
  xmasTree(p, o.treeX ?? -12, o.treeZ ?? -10, 1.0, night);
  if (o.fire !== false) fireplace(p, o.fireX ?? 10, -14.6, 0, night);
  if (o.table) { const t = dinnerTable(p, info, o.tableX ?? 0, o.tableZ ?? -2, o.table, { front: o.front ?? false }); info.table = { x: o.tableX ?? 0, z: o.tableZ ?? -2, y: t.top }; }
  else {
    // armchair + coffee table
    box(p, 5, 2, 4, '#5c6bc0', 0, 0, -6, { round: 0.3 }); box(p, 5, 3.4, 1.2, '#5c6bc0', 0, 1.8, -7.6, { round: 0.3 });
    info.seats.push({ x: 0, z: -5.8, y: 2.6, ry: 0 });
  }
  // warm lamps
  for (const lx of [-17, 17]) { cyl(p, 0.15, 0.15, 7, '#333', lx, 0, 12); cyl(p, 1.4, 0.8, 1.6, M('#fff4d6', { emissive: '#fff0c0', ei: night ? 1.2 : 0.2 }), lx, 7, 12); }
  info.lampPoints.push([0, 10, 4]);
  return info;
}

function maternity(p, r, night, o = {}) {
  const W = 30, D = 28, H = 13;
  const info = xroom(p, W, D, H, '#e6f4f1', M('#ffffff', { map: repeatTex(TEX.tiles('#f1f8f7', '#d4e9e5'), 5, 5) }), night);
  info.stage = { x: 0, z: 0 };
  const bed = new THREE.Group(); bed.position.set(3, 0, -6); p.add(bed);
  box(bed, 7, 2.6, 12, '#cfd8dc'); box(bed, 6.8, 1, 11.6, '#ffffff', 0, 2.6, 0); box(bed, 6.9, 0.5, 7.5, '#80cbc4', 0, 3.5, 2); box(bed, 7.2, 4.6, 0.5, '#90a4ae', 0, 0, -6.1);
  box(bed, 3.4, 0.7, 1.8, '#ffffff', 0, 3.6, -4.6, { round: 0.3 });
  info.beds.push({ x: 3, z: -6.8, y: 3.8, ry: 0 });
  info.seats.push({ x: 3, z: -9.0, y: 4.4, ry: 0 });
  // crib
  const cr = new THREE.Group(); cr.position.set(-4.5, 0, -3); p.add(cr);
  for (const [a, b] of [[-1.5, -1], [1.5, -1], [-1.5, 1], [1.5, 1]]) box(cr, 0.2, 3.4, 0.2, '#b0bec5', a, 0, b);
  box(cr, 3.4, 1.5, 2.4, M('#e3f2fd', { transparent: true, opacity: 0.55 }), 0, 2.2, 0, { cast: false }); box(cr, 3.2, 0.3, 2.2, '#ffffff', 0, 2.2, 0);
  // monitor, window, wall calendar, garland, clock
  const mon = new THREE.Group(); mon.position.set(9, 0, -10); p.add(mon);
  cyl(mon, 0.2, 0.2, 7, '#90a4ae', 0, 0, 0); box(mon, 3, 2.4, 1, '#263238', 0, 7, 0);
  box(mon, 2.6, 2, 0.1, M('#000', { emissive: '#0b2', ei: 0.6 }), 0, 7.2, 0.52, { cast: false });
  snowWindow(p, 6, 7.5, -13.7, 6, 4.4, night);
  wallCalendar(p, -6, 8, -13.6, o.day || '25', o.month || 'DÉC.', 1.0);
  garland(p, -15, 15, 12.0, -13.6, 26);
  const ck = canvasTex('wallclock' + (o.clock || '00:00'), 256, 128, (c) => { c.fillStyle = '#111'; c.fillRect(0, 0, 256, 128); c.fillStyle = '#ff3b30'; c.font = '86px "Luckiest Guy"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(o.clock || '00:00', 128, 72); });
  box(p, 3.2, 1.6, 0.3, M('#ffffff', { map: ck, emissive: '#ffffff', emissiveMap: ck, ei: 0.8 }), 0, 10.6, -13.7, { cast: false });
  if (o.tree) xmasTree(p, -11, -10, 0.55, night);
  const dr = new THREE.Group(); dr.position.set(-14.6, 0, 6); dr.rotation.y = Math.PI / 2; p.add(dr); box(dr, 4.4, 8.4, 0.3, '#ffffff', 0, 0, 0, { cast: false }); box(dr, 3.8, 8, 0.4, '#8d5a34', 0, 0, 0.05); sphere(dr, 0.2, '#ffd54f', 1.4, 4, 0.35);
  return info;
}

function ski(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: false, seats: [], beds: [], lampPoints: [], background: '#9fd3ff', fogColor: '#dceefe', fogNear: 60, fogFar: 260, sun: [30, 50, 30], hemi: 1.3, bounds: { minX: -200, maxX: 200, minZ: -300, maxZ: 120, maxY: 200 } };
  const snow = M('#f7fbff', { rough: 0.9 });
  ground(p, snow);
  // the slope rising behind
  const sl = new THREE.Mesh(new THREE.PlaneGeometry(260, 220, 1, 1), snow); sl.rotation.x = -Math.PI / 2 + 0.32; sl.position.set(0, 34, -130); sl.receiveShadow = true; p.add(sl);
  for (const [mx, mz, mr, mh] of [[-90, -260, 70, 120], [10, -300, 90, 160], [110, -250, 70, 110]]) { const c = new THREE.Mesh(new THREE.ConeGeometry(mr, mh, 7), M('#e8f1fb')); c.position.set(mx, mh / 2, mz); p.add(c); const cap = new THREE.Mesh(new THREE.ConeGeometry(mr * 0.35, mh * 0.35, 7), M('#ffffff')); cap.position.set(mx, mh * 0.83, mz); p.add(cap); }
  for (let i = 0; i < 26; i++) { const x = (i % 2 ? 1 : -1) * r.range(18, 70), z = r.range(-110, 30); const g = new THREE.Group(); g.position.set(x, Math.max(0, -z * 0.33 - 3), z); p.add(g); cyl(g, 0.5, 0.6, 2, '#6d4c41'); for (const [rr, hh, yy] of [[3.4, 4, 2], [2.6, 3.4, 4.6], [1.6, 2.8, 6.8]]) { const c = new THREE.Mesh(new THREE.ConeGeometry(rr, hh, 8), M('#2e7d4f')); c.position.y = yy + hh / 2; c.castShadow = true; g.add(c); const sn = new THREE.Mesh(new THREE.ConeGeometry(rr * 0.55, hh * 0.4, 8), M('#ffffff')); sn.position.y = yy + hh * 0.85; g.add(sn); } }
  // ski lift pylons + chalet
  for (let k = 0; k < 6; k++) { const z = -10 - k * 30; box(p, 0.8, 16, 0.8, '#455a64', 28, -z * 0.33 - 3, z); box(p, 6, 0.6, 0.6, '#455a64', 28, -z * 0.33 + 12.6, z); }
  const ch = new THREE.Group(); ch.position.set(-26, 0, -8); p.add(ch);
  box(ch, 14, 7, 10, '#8d5a34'); const roof = box(ch, 16, 1.2, 12, '#ffffff', 0, 7.8, 0, { rx: 0 }); box(ch, 3, 4.5, 0.3, '#5d4037', 0, 0, 5.1);
  for (const x of [-4, 4]) box(ch, 2.4, 2, 0.3, M('#ffe082', { emissive: '#ffd54f', ei: 0.5 }), x, 3.4, 5.1, { cast: false });
  const sign = canvasTex('skisign', 512, 160, (c) => { c.fillStyle = '#d32f2f'; c.fillRect(0, 0, 512, 160); c.fillStyle = '#fff'; c.font = '96px "Luckiest Guy"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(o.label || 'SKI', 256, 88); });
  box(ch, 8, 2.4, 0.3, M('#ffffff', { map: sign }), 0, 9.4, 5.4, { cast: false });
  return info;
}

// full-screen insert card (camera at [0,0,40] looking at the origin, fov 50 → 18.6 × 33 units visible)
function card(p, r, night, o = {}) {
  const info = { stage: { x: 0, z: 0 }, interior: true, background: o.bg || '#f6d6d6', seats: [], beds: [], lampPoints: [], sun: [0, 20, 40], hemi: 1.6, envIntensity: 0, bounds: { minX: -99, maxX: 99, minZ: -99, maxZ: 99, maxY: 99 } };
  const bgT = canvasTex('cardbg' + (o.bg || '') + (o.pattern || 'dots'), 512, 912, (c) => {
    c.fillStyle = o.bg || '#f6d6d6'; c.fillRect(0, 0, 512, 912);
    c.fillStyle = 'rgba(255,255,255,0.5)';
    if (o.pattern === 'snow') { let sd = 7; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 140; i++) { c.beginPath(); c.arc(rr() * 512, rr() * 912, 3 + rr() * 6, 0, 7); c.fill(); } }
    else for (let y = 0; y < 912; y += 38) for (let x = (y / 38) % 2 ? 19 : 0; x < 512; x += 38) { c.beginPath(); c.arc(x, y, 5, 0, 7); c.fill(); }
  });
  plane(p, 30, 54, new THREE.MeshBasicMaterial({ map: bgT }), 0, 0, -1, { receive: false });
  const g = new THREE.Group(); p.add(g);
  const kind = o.kind || 'calendar';
  const tx = canvasTex('card|' + JSON.stringify(o), 720, 900, (c) => drawCard(c, kind, o));
  const m = new THREE.Mesh(new THREE.PlaneGeometry(14, 17.5), new THREE.MeshBasicMaterial({ map: tx, transparent: true }));
  g.add(m);
  // red cross drawn over the card (envOpts.cross = time u at which it appears)
  let cross = null;
  if (o.cross !== undefined) {
    cross = new THREE.Group(); g.add(cross);
    for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.PlaneGeometry(18, 1.6), new THREE.MeshBasicMaterial({ color: '#e53935' })); b.rotation.z = s * 0.78; b.position.z = 0.1; cross.add(b); }
  }
  info.update = (t, u) => {
    const k = easeOutBack(clamp(u / 0.18, 0, 1)); g.scale.setScalar(0.6 + 0.4 * k); g.rotation.z = Math.sin(t * 2.2) * 0.02 + (1 - k) * 0.12;
    if (cross) { const kc = clamp((u - o.cross) / 0.1, 0, 1); cross.visible = kc > 0; cross.scale.setScalar(0.4 + 0.6 * easeOutBack(kc)); }
  };
  return info;
}

function roundRect(c, x, y, w, h, rr, fill, stroke) { c.beginPath(); c.roundRect(x, y, w, h, rr); if (fill) { c.fillStyle = fill; c.fill(); } if (stroke) { c.lineWidth = 12; c.strokeStyle = stroke; c.stroke(); } }
function center(c, txt, y, size, col, font = 'Luckiest Guy', maxW = 640) {
  c.font = `${size}px "${font}"`; while (c.measureText(txt).width > maxW && size > 20) { size -= 4; c.font = `${size}px "${font}"`; }
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(txt, 360, y);
}

function drawCard(c, kind, o) {
  c.clearRect(0, 0, 720, 900);
  if (kind === 'calendar') {
    roundRect(c, 40, 60, 640, 780, 40, '#ffffff', '#1b1b1b');
    c.save(); c.beginPath(); c.roundRect(40, 60, 640, 210, [40, 40, 0, 0]); c.clip(); c.fillStyle = o.head || '#d32f2f'; c.fillRect(40, 60, 640, 210); c.restore();
    c.lineWidth = 12; c.strokeStyle = '#1b1b1b'; c.beginPath(); c.roundRect(40, 60, 640, 780, 40); c.stroke(); c.beginPath(); c.moveTo(40, 270); c.lineTo(680, 270); c.stroke();
    for (const x of [200, 520]) { roundRect(c, x - 16, 20, 32, 90, 14, '#9e9e9e', '#1b1b1b'); }
    center(c, o.top || 'NOËL', 170, 110, '#ffffff');
    center(c, o.day || '25', 520, 340, '#1b1b1b');
    center(c, o.month || 'DÉCEMBRE', 760, 92, o.head || '#d32f2f');
    if (o.holly) { for (const [x, y] of [[110, 330], [610, 330]]) { c.fillStyle = '#2e7d32'; c.beginPath(); c.ellipse(x - 22, y, 34, 16, -0.5, 0, 7); c.ellipse(x + 22, y, 34, 16, 0.5, 0, 7); c.fill(); c.fillStyle = '#e53935'; c.beginPath(); c.arc(x, y + 6, 13, 0, 7); c.fill(); } }
  } else if (kind === 'clock') {
    roundRect(c, 40, 230, 640, 380, 50, '#1b1b1b', '#000000');
    roundRect(c, 80, 270, 560, 300, 30, '#0b0b0b');
    c.shadowColor = '#ff3b30'; c.shadowBlur = 40; center(c, o.text || '00:00', 430, 230, '#ff3b30'); c.shadowBlur = 0;
    center(c, o.sub || '25 DÉCEMBRE', 700, 70, '#ffffff', 'Luckiest Guy');
    c.lineWidth = 8; c.strokeStyle = '#1b1b1b'; c.font = '70px "Luckiest Guy"'; c.strokeText(o.sub || '25 DÉCEMBRE', 360, 700); c.fillText(o.sub || '25 DÉCEMBRE', 360, 700);
  } else if (kind === 'tag') {
    // a big wrapped present with a paper tag
    roundRect(c, 110, 300, 500, 460, 30, o.box || '#e53935', '#1b1b1b');
    c.fillStyle = '#fdd835'; c.fillRect(320, 306, 80, 448); c.fillRect(116, 490, 488, 80);
    c.lineWidth = 12; c.strokeStyle = '#1b1b1b'; c.strokeRect(320, 306, 80, 448);
    c.fillStyle = '#fdd835'; c.strokeStyle = '#1b1b1b'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(360 + s * 70, 270, 80, 46, s * 0.4, 0, 7); c.fill(); c.stroke(); }
    c.save(); c.translate(360, 150); c.rotate(-0.08); roundRect(c, -270, -95, 540, 190, 24, '#fff8e7', '#1b1b1b');
    c.beginPath(); c.arc(-230, 0, 14, 0, 7); c.fillStyle = '#1b1b1b'; c.fill();
    c.translate(-360, -150); center(c, o.l1 || 'NOËL', 112, 76, '#2e7d32', 'Luckiest Guy', 440); center(c, o.l2 || '+ ANNIVERSAIRE', 190, 62, '#d32f2f', 'Luckiest Guy', 440); c.restore();
  } else if (kind === 'question') {
    roundRect(c, 40, 180, 640, 540, 50, '#ffffff', '#1b1b1b');
    center(c, o.l1 || 'ET TOI ?', 330, 130, '#d32f2f');
    center(c, o.l2 || "T'ES NÉ", 480, 96, '#1b1b1b'); center(c, o.l3 || 'QUEL JOUR ?', 590, 96, '#1b1b1b');
    c.font = '90px "Noto Color Emoji"'; c.textAlign = 'center'; c.fillText(o.emoji || '🎂', 360, 110);
  }
}

export function wallCalendar(p, x, y, z, day, month, s = 1, ry = 0) {
  const tx = canvasTex('wallcal' + day + month, 200, 240, (c) => {
    c.fillStyle = '#ffffff'; c.fillRect(0, 0, 200, 240); c.fillStyle = '#d32f2f'; c.fillRect(0, 0, 200, 70);
    c.fillStyle = '#fff'; c.font = '52px "Luckiest Guy"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(month, 100, 40);
    c.fillStyle = '#1b1b1b'; c.font = '130px "Luckiest Guy"'; c.fillText(day, 100, 160); c.lineWidth = 8; c.strokeStyle = '#1b1b1b'; c.strokeRect(4, 4, 192, 232);
  });
  const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; g.scale.setScalar(s); p.add(g);
  box(g, 3, 3.6, 0.2, M('#ffffff', { map: tx }), 0, 0, 0, { cast: false });
  return g;
}

export const XMAS_ENVIRONMENTS = { xmas_room: xmasRoom, maternity, ski, card };

// ---------------------------------------------------------------- world props --
export function xmasProp(world, wp, st, r, movers, info) {
  const P = (dx = 0, dz = 0) => [st.x + (wp.pos?.[0] ?? dx), st.z + (wp.pos?.[1] ?? dz)];
  const onTable = () => (info?.table ? info.table.y : 3.08);
  switch (wp.kind) {
    case 'xmas_tree': { const [x, z] = P(-8, -6); xmasTree(world, x, z, wp.scale || 1, wp.night ?? true); return true; }
    case 'buche': {
      // yule log on a plate, one birthday candle planted in it
      const [x, z] = P(0, 0); const g = new THREE.Group(); g.position.set(x, wp.y ?? onTable(), z); g.rotation.y = wp.facing ?? 0; g.scale.setScalar(wp.scale || 1); world.add(g);
      cyl(g, 2.2, 2.2, 0.12, '#ffffff', 0, 0, 0, { seg: 20 });
      const log = cyl(g, 0.9, 0.9, 3.6, '#5d3a1a', 0, 0, 0, { seg: 14 }); log.rotation.z = Math.PI / 2; log.position.set(0, 1.0, 0);
      for (const sx of [-1.8, 1.8]) { const e = cyl(g, 0.86, 0.86, 0.06, '#f3e0c0', sx, 1.0, 0, { seg: 14, cast: false }); e.rotation.z = Math.PI / 2; e.position.set(sx, 1.0, 0); }
      for (let i = 0; i < 5; i++) box(g, 3.2, 0.06, 0.1, '#3e2410', 0, 1.6 + (i % 2) * 0.12, -0.6 + i * 0.3, { cast: false });
      sphere(g, 0.22, '#ffffff', -1, 1.95, 0.3, { seg: 8 }); sphere(g, 0.16, '#e53935', 1.1, 1.9, -0.2, { seg: 8 });
      box(g, 0.5, 0.06, 0.3, '#2e7d32', 1.3, 1.9, 0.1, { rz: 0.3 });
      const n = wp.candles ?? 1; for (let i = 0; i < n; i++) { const cx = (i - (n - 1) / 2) * 0.5; cyl(g, 0.09, 0.09, 0.9, '#4fc3f7', cx, 1.8, 0, { seg: 8 }); if (!wp.out) { const f = sphere(g, 0.16, M('#ffd54f', { emissive: '#ffb300', ei: 3 }), cx, 2.85, 0, { seg: 8, cast: false }); f.scale.y = 1.6; f.userData.flame = true; movers.push(f); } }
      if (!wp.out) { const l = new THREE.PointLight('#ffb74d', 14, 9, 1.6); l.position.set(0, 3.4, 0.6); g.add(l); }
      return true; }
    case 'bday_cake': {
      const [x, z] = P(0, 0); const g = new THREE.Group(); g.position.set(x, wp.y ?? onTable(), z); g.scale.setScalar(wp.scale || 1); world.add(g);
      cyl(g, 2.0, 2.0, 0.12, '#ffffff', 0, 0, 0, { seg: 20 }); cyl(g, 1.6, 1.6, 1.3, '#f8bbd0', 0, 0.1, 0, { seg: 20 }); cyl(g, 1.64, 1.64, 0.25, '#ffffff', 0, 1.35, 0, { seg: 20 });
      for (let i = 0; i < 10; i++) sphere(g, 0.16, '#e53935', Math.cos(i * 0.63) * 1.3, 1.62, Math.sin(i * 0.63) * 1.3, { seg: 6 });
      const n = wp.candles ?? 5; for (let i = 0; i < n; i++) { const a = i / n * 6.28, cx = Math.cos(a) * 0.8, cz = Math.sin(a) * 0.8; cyl(g, 0.08, 0.08, 0.8, XMAS_COLS[i % 5], cx, 1.6, cz, { seg: 6 });
        const f = sphere(g, 0.14, M('#ffd54f', { emissive: '#ffb300', ei: 3 }), cx, 2.55, cz, { seg: 8, cast: false }); f.scale.y = 1.6; f.userData.flame = true; f.userData.outAt = wp.outAt; movers.push(f); }
      return true; }
    case 'wall_calendar': { const [x, z] = P(0, -10); wallCalendar(world, x, wp.y ?? 8, z, wp.day || '25', wp.month || 'DÉC.', wp.scale || 1, wp.facing ?? 0); return true; }
    case 'garland': { const [x, z] = P(0, -10); garland(world, x - (wp.w || 20) / 2, x + (wp.w || 20) / 2, wp.y ?? 11, z, wp.n || 20); return true; }
    case 'snowman': { const [x, z] = P(6, -4); sphere(world, 2.2, '#ffffff', x, 2.0, z); sphere(world, 1.5, '#ffffff', x, 5.2, z); sphere(world, 1.0, '#ffffff', x, 7.4, z); box(world, 0.25, 0.25, 1.0, '#ff7a1a', x, 7.3, z + 1.3, { cast: false }); box(world, 2.6, 0.5, 0.5, '#d32f2f', x, 6.3, z, { cast: false }); return true; }
    case 'puddle': { const [x, z] = P(0, 3); const m = new THREE.Mesh(new THREE.CircleGeometry(1, 24), new THREE.MeshStandardMaterial({ color: '#4fc3f7', transparent: true, opacity: 0.8, roughness: 0.05 })); m.rotation.x = -Math.PI / 2; m.position.set(x, 0.05, z); world.add(m); m.userData.puddle = wp.grow || [0.2, 2.6]; movers.push(m); return true; }
  }
  return false;
}

export function updateXmasMovers(movers, t, u) {
  for (const g of movers) {
    const d = g.userData;
    if (d.flame) { const out = d.outAt !== undefined && u > d.outAt; g.visible = !out; g.scale.set(1 + Math.sin(t * 23 + g.position.x * 9) * 0.12, 1.6 + Math.sin(t * 17) * 0.2, 1); }
    if (d.puddle) { const s = lerp(d.puddle[0], d.puddle[1], smooth(u)); g.scale.set(s, s, 1); }
  }
}
