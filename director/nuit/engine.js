// « Nuit » 2D engine — white stick figures under a hanging lamp, night city, mirror floor, motion-design UI.
// Deterministic: renderAt(t) draws the frame at time t (seconds) of the timeline given to setup().
'use strict';
const W = 1080, H = 1920, GROUND = 1290;
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
const RED = '#ff3d5a', WHITE = '#f4f5f8', INK = '#141724', SHADE = '#d6d8e3';
const TINTS = { warm: [238, 198, 134], pink: [236, 158, 176], cold: [170, 190, 235] };

// ---------- utils ----------
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = (k) => (k = clamp(k), k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2);
const easeOut = (k) => 1 - Math.pow(1 - clamp(k), 3);
const backOut = (k) => { k = clamp(k); const c = 1.9; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
function rng(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function font(w, s) { return `${w} ${s}px Poppins`; }
function txt(c, s, x, y, f, col, align = 'center', ls = 0) {
  c.font = f; c.fillStyle = col; c.textAlign = align; c.textBaseline = 'middle';
  c.letterSpacing = ls + 'px'; c.fillText(s, x, y); c.letterSpacing = '0px';
}
// appearance envelope: 0 before t0, rises over fin, holds, falls over fout before t1
function env(t, t0, t1, fin = 0.3, fout = 0.25) {
  if (t < t0 || t > t1) return 0;
  return Math.min(clamp((t - t0) / fin), clamp((t1 - t) / fout));
}
function layer() { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; }

// ---------- state ----------
let TL = null, scenes = [], actorsLayer = layer(), aCtx = actorsLayer.getContext('2d');

// ---------- backgrounds ----------
function drawSkyline(c, r, tint) {
  // far and near building silhouettes with lots of tiny warm windows
  for (const [y0, col, dens, alpha] of [[620, '#0a0c14', 0.20, 0.55], [760, '#0c0e18', 0.28, 0.9]]) {
    let x = -20;
    while (x < W + 20) {
      const bw = 60 + r() * 130, top = y0 + r() * 220;
      c.fillStyle = col; c.fillRect(x, top, bw, GROUND - top);
      for (let wy = top + 14; wy < GROUND - 20; wy += 22) for (let wx = x + 8; wx < x + bw - 10; wx += 16) {
        if (r() < dens) {
          const a = alpha * (0.35 + r() * 0.65);
          c.fillStyle = `rgba(${225 + r() * 25 | 0},${170 + r() * 40 | 0},${95 + r() * 40 | 0},${a})`;
          c.fillRect(wx, wy, 6, 8);
        }
      }
      x += bw + 4 + r() * 10;
    }
  }
}
function drawWindow(c, x, y, w, h, r) {
  // big night window with cross frame and city
  c.save();
  rr(c, x - 10, y - 10, w + 20, h + 20, 8); c.fillStyle = '#2f3450'; c.fill();
  rr(c, x, y, w, h, 4); c.fillStyle = '#0b1230'; c.fill(); c.clip();
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#0d1638'); g.addColorStop(1, '#141c44');
  c.fillStyle = g; c.fillRect(x, y, w, h);
  let bx = x - 10;
  while (bx < x + w) {
    const bw = 40 + r() * 70, top = y + h * (0.25 + r() * 0.45);
    c.fillStyle = '#0a0e22'; c.fillRect(bx, top, bw, h);
    for (let wy = top + 10; wy < y + h; wy += 17) for (let wx = bx + 6; wx < bx + bw - 6; wx += 13)
      if (r() < 0.22) { c.fillStyle = `rgba(236,${180 + r() * 40 | 0},110,${0.5 + r() * 0.5})`; c.fillRect(wx, wy, 6, 8); }
    bx += bw + 3;
  }
  c.restore();
  c.fillStyle = '#2f3450'; c.fillRect(x + w / 2 - 6, y, 12, h); c.fillRect(x, y + h * 0.42 - 5, w, 10);
}
function drawLockers(c) {
  const top = 560, lw = 120;
  for (let x = -30; x < W + 30; x += lw) {
    const g = c.createLinearGradient(x, 0, x + lw, 0); g.addColorStop(0, '#1a1c27'); g.addColorStop(1, '#151722');
    c.fillStyle = g; c.fillRect(x + 3, top, lw - 6, GROUND - top);
    c.fillStyle = '#0c0d14'; c.fillRect(x, top, 3, GROUND - top);
    c.strokeStyle = '#2a2d3c'; c.lineWidth = 4;
    for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(x + 28, top + 40 + i * 16); c.lineTo(x + lw - 28, top + 40 + i * 16); c.stroke(); }
    rr(c, x + lw - 26, top + 330, 9, 46, 4); c.fillStyle = '#2b2e3e'; c.fill();
  }
  c.fillStyle = '#0d0e15'; c.fillRect(0, top - 18, W, 18);
}
function buildBackground(sc) {
  const L = layer(), c = L.getContext('2d'), r = rng(sc.seed || 7);
  const tint = TINTS[sc.tint || 'warm'];
  const g = c.createLinearGradient(0, 0, 0, GROUND);
  if (sc.env === 'room' && sc.tint === 'pink') { g.addColorStop(0, '#0d0a10'); g.addColorStop(1, '#2a1922'); }
  else if (sc.env === 'room') { g.addColorStop(0, '#08090f'); g.addColorStop(1, '#191b27'); }
  else { g.addColorStop(0, '#030409'); g.addColorStop(0.55, '#090b13'); g.addColorStop(1, '#10131e'); }
  c.fillStyle = g; c.fillRect(0, 0, W, GROUND);
  if (sc.env === 'street') drawSkyline(c, r, tint);
  if (sc.env === 'lockers') drawLockers(c);
  if (sc.env === 'room') {
    const wx = sc.windowX ?? 600;
    drawWindow(c, wx, 300, 400, 640, r);
  }
  // floor
  const f = c.createLinearGradient(0, GROUND, 0, H);
  f.addColorStop(0, '#1b2135'); f.addColorStop(0.35, '#0f1322'); f.addColorStop(1, '#05060a');
  c.fillStyle = f; c.fillRect(0, GROUND, W, H - GROUND);
  return L;
}
function buildLight(sc) {
  // cone + halo + floor pool, pre-rendered (static)
  const L = layer(), c = L.getContext('2d'), tint = TINTS[sc.tint || 'warm'];
  const lx = sc.lampX ?? 540, ly = sc.lampY ?? 420, spread = sc.spread ?? 470;
  c.save(); c.filter = 'blur(18px)';
  const cg = c.createLinearGradient(0, ly, 0, GROUND);
  cg.addColorStop(0, rgba(tint, 0.34)); cg.addColorStop(0.6, rgba(tint, 0.16)); cg.addColorStop(1, rgba(tint, 0.10));
  c.fillStyle = cg; c.beginPath();
  c.moveTo(lx - 50, ly); c.lineTo(lx + 50, ly); c.lineTo(lx + spread, GROUND + 30); c.lineTo(lx - spread, GROUND + 30); c.closePath(); c.fill();
  c.restore();
  // inner brighter core
  c.save(); c.filter = 'blur(40px)';
  const cg2 = c.createLinearGradient(0, ly, 0, GROUND);
  cg2.addColorStop(0, rgba(tint, 0.18)); cg2.addColorStop(1, rgba(tint, 0.03));
  c.fillStyle = cg2; c.beginPath();
  c.moveTo(lx - 30, ly); c.lineTo(lx + 30, ly); c.lineTo(lx + spread * 0.55, GROUND); c.lineTo(lx - spread * 0.55, GROUND); c.closePath(); c.fill();
  c.restore();
  // floor pool
  c.save(); c.translate(lx, GROUND + 10); c.scale(1, 0.13);
  const pg = c.createRadialGradient(0, 0, 0, 0, 0, spread * 1.15);
  pg.addColorStop(0, rgba(tint, 0.55)); pg.addColorStop(0.5, rgba(tint, 0.22)); pg.addColorStop(1, rgba(tint, 0));
  c.fillStyle = pg; c.beginPath(); c.arc(0, 0, spread * 1.15, 0, Math.PI * 2); c.fill(); c.restore();
  // halo around shade
  const hg = c.createRadialGradient(lx, ly, 0, lx, ly, 260);
  hg.addColorStop(0, rgba(tint, 0.45)); hg.addColorStop(0.3, rgba(tint, 0.12)); hg.addColorStop(1, rgba(tint, 0));
  c.fillStyle = hg; c.fillRect(lx - 270, ly - 270, 540, 540);
  return L;
}
function drawLampFixture(c, sc, on) {
  const lx = sc.lampX ?? 540, ly = sc.lampY ?? 420, tint = TINTS[sc.tint || 'warm'];
  c.strokeStyle = '#3a3d4c'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(lx, 0); c.lineTo(lx, ly - 14); c.stroke();
  // shade
  c.fillStyle = '#1d1f29'; c.beginPath(); c.moveTo(lx - 22, ly - 22); c.lineTo(lx + 22, ly - 22); c.lineTo(lx + 64, ly); c.lineTo(lx - 64, ly); c.closePath(); c.fill();
  c.save(); c.shadowColor = rgba(tint, on); c.shadowBlur = 40 * on;
  c.fillStyle = on > 0.05 ? `rgba(255,248,232,${0.25 + 0.75 * on})` : '#3a3a44';
  c.beginPath(); c.ellipse(lx, ly + 2, 64, 13, 0, 0, Math.PI * 2); c.fill(); c.restore();
}
function drawStringLights(c, t, sc) {
  const y0 = sc.lightsY ?? 560, sag = 46, seg = 3;
  c.strokeStyle = 'rgba(120,110,95,0.45)'; c.lineWidth = 1.6; c.beginPath();
  const pts = [];
  for (let i = 0; i <= 120; i++) {
    const u = i / 120, x = -20 + u * (W + 40), k = (u * seg) % 1;
    const y = y0 + Math.sin(u * 7) * 6 + sag * 4 * k * (1 - k) - 20;
    pts.push([x, y]); i ? c.lineTo(x, y) : c.moveTo(x, y);
  }
  c.stroke();
  for (let i = 1; i < pts.length; i += 2) {
    const [x, y] = pts[i], tw = 0.65 + 0.35 * Math.sin(t * 2.3 + i * 1.7);
    c.save(); c.shadowColor = 'rgba(255,214,140,0.9)'; c.shadowBlur = 10;
    c.fillStyle = `rgba(255,${222 + (i % 3) * 8},${160 + (i % 5) * 10},${tw})`;
    c.beginPath(); c.arc(x, y + 3, 3.6, 0, Math.PI * 2); c.fill(); c.restore();
  }
}
function drawClock(c, x, y, t, start) {
  c.save(); c.shadowColor = 'rgba(0,0,0,0.6)'; c.shadowBlur = 14;
  c.fillStyle = '#e8e9ef'; c.beginPath(); c.arc(x, y, 88, 0, Math.PI * 2); c.fill(); c.restore();
  c.strokeStyle = '#1a1c28'; c.lineWidth = 7; c.beginPath(); c.arc(x, y, 88, 0, Math.PI * 2); c.stroke();
  c.lineCap = 'round';
  for (let i = 0; i < 12; i++) {
    const a = i / 12 * Math.PI * 2, r1 = i % 3 ? 70 : 62;
    c.lineWidth = i % 3 ? 4 : 6; c.strokeStyle = '#2a2c38';
    c.beginPath(); c.moveTo(x + Math.sin(a) * r1, y - Math.cos(a) * r1); c.lineTo(x + Math.sin(a) * 78, y - Math.cos(a) * 78); c.stroke();
  }
  const mins = (start ?? 600) + t * 6; // clock runs fast (1 s = 6 min)
  const am = mins / 60 * Math.PI * 2, ah = mins / 720 * Math.PI * 2;
  c.strokeStyle = '#151722'; c.lineWidth = 8; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(ah) * 40, y - Math.cos(ah) * 40); c.stroke();
  c.lineWidth = 5; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(am) * 62, y - Math.cos(am) * 62); c.stroke();
  c.fillStyle = '#151722'; c.beginPath(); c.arc(x, y, 7, 0, Math.PI * 2); c.fill();
}
function drawSofa(c, x, w, tint) {
  const seat = GROUND - 140, back = GROUND - 300;
  c.save();
  c.fillStyle = '#2b2e3f'; rr(c, x - w / 2, back, w, seat - back + 30, 26); c.fill();           // backrest
  c.fillStyle = '#3a3d52'; rr(c, x - w / 2 - 34, seat - 60, 70, 150, 22); c.fill();          // arms
  rr(c, x + w / 2 - 36, seat - 60, 70, 150, 22); c.fill();
  const sg = c.createLinearGradient(0, seat - 10, 0, seat + 70); sg.addColorStop(0, '#4a4e66'); sg.addColorStop(1, '#2c2f40');
  c.fillStyle = sg; rr(c, x - w / 2 + 20, seat - 12, w - 40, 84, 18); c.fill();               // cushion
  c.fillStyle = '#1b1d29'; c.fillRect(x - w / 2 - 20, seat + 72, w + 40, 46);                  // base
  c.fillStyle = '#121320'; c.fillRect(x - w / 2 - 10, GROUND - 22, 22, 22); c.fillRect(x + w / 2 - 12, GROUND - 22, 22, 22);
  c.restore();
}

// ---------- characters ----------
const POSES = {
  stand:     { lean: 0, head: 0, aF: [8, 4], aB: [-8, -4], lF: [3, -2], lB: [-3, 2] },
  relax:     { lean: -2, head: 3, aF: [12, 10], aB: [-14, -18], lF: [8, -6], lB: [-4, 3] },
  wave:      { lean: -2, head: -4, aF: [150, 25], aB: [-8, -4], lF: [3, -2], lB: [-3, 2], waveArm: 1 },
  phone:     { lean: 2, head: 10, aF: [22, 125], aB: [-8, -4], lF: [3, -2], lB: [-3, 2], phone: 1 },
  phoneUp:   { lean: 0, head: 2, aF: [40, 110], aB: [-8, -4], lF: [3, -2], lB: [-3, 2], phone: 1 },
  give:      { lean: 4, head: 4, aF: [72, 8], aB: [-8, -4], lF: [6, -2], lB: [-5, 2], phone: 1 },
  chin:      { lean: 0, head: -8, aF: [28, 150], aB: [-12, 60], lF: [3, -2], lB: [-3, 2] },
  hip:       { lean: -3, head: 6, aF: [10, 6], aB: [-38, 95], lF: [10, -4], lB: [-4, 2] },
  shrug:     { lean: 0, head: 10, aF: [48, 85], aB: [-48, -85], lF: [4, -2], lB: [-4, 2] },
  point:     { lean: 2, head: 0, aF: [88, 0], aB: [-8, -4], lF: [4, -2], lB: [-4, 2] },
  excited:   { lean: -4, head: -8, aF: [155, 15], aB: [-155, -15], lF: [6, -2], lB: [-6, 2] },
  sad:       { lean: 8, head: 18, aF: [3, 2], aB: [-3, -2], lF: [2, -1], lB: [-2, 1] },
  chest:     { lean: -2, head: 5, aF: [18, 135], aB: [-8, -4], lF: [3, -2], lB: [-3, 2] },
  facepalm:  { lean: 6, head: 16, aF: [22, 168], aB: [-6, -3], lF: [3, -2], lB: [-3, 2] },
  shy:       { lean: 4, head: 14, aF: [-16, 40], aB: [16, -40], lF: [6, -10], lB: [-6, 10] },
  sit:       { sit: 1, lean: -6, head: 4, aF: [40, 50], aB: [30, 45], lF: [94, -94], lB: [86, -86] },
  sitPhone:  { sit: 1, lean: 2, head: 14, aF: [26, 128], aB: [34, 48], lF: [94, -94], lB: [86, -86], phone: 1 },
  sitSlump:  { sit: 1, lean: 14, head: 22, aF: [32, 58], aB: [26, 52], lF: [94, -94], lB: [86, -86] },
  sitBack:   { sit: 1, lean: -14, head: -6, aF: [150, 165], aB: [-30, -30], lF: [92, -60], lB: [84, -84] },
};
const LEN = { thigh: 132, shin: 132, torso: 150, upper: 104, lower: 100, head: 78 };
function poseAt(ch, t) {
  // interpolate between keyed poses (0.35 s blend)
  let cur = POSES[ch.pose || 'stand'], prev = cur, k = 1;
  let px = ch.x, x = ch.x, mv = null, face = ch.face ?? 1, expr = ch.expr || 'neutral';
  for (const key of ch.keys || []) {
    if (key.t > t) break;
    if (key.pose) { prev = blend(prev, cur, k); cur = POSES[key.pose]; k = clamp((t - key.t) / 0.35); }
    if (key.expr) expr = key.expr;
    if (key.face !== undefined) face = key.face;
    if (key.x !== undefined) { mv = { x0: x, x1: key.x, t0: key.t, t1: key.t + (key.dur ?? Math.abs(key.x - x) / 260) }; x = key.x; }
  }
  if (k < 1) k = ease(k);
  const p = blend(prev, cur, k);
  let walking = 0, cx = x;
  if (mv && t < mv.t1) { const u = clamp((t - mv.t0) / (mv.t1 - mv.t0)); cx = lerp(mv.x0, mv.x1, ease(u)); walking = Math.sin(u * Math.PI); }
  return { p, x: cx, face, expr, walking };
}
function blend(a, b, k) {
  if (k >= 1) return b;
  const o = {};
  for (const key of new Set([...Object.keys(a), ...Object.keys(b)])) {
    const va = a[key] ?? (Array.isArray(b[key]) ? [0, 0] : 0), vb = b[key] ?? (Array.isArray(a[key]) ? [0, 0] : 0);
    o[key] = Array.isArray(va) ? [lerp(va[0], vb[0], k), lerp(va[1], vb[1], k)] : lerp(va, vb, k);
  }
  return o;
}
function seg(x, y, ang, len, face) { const a = ang * Math.PI / 180; return [x + Math.sin(a) * len * face, y + Math.cos(a) * len]; }
function skeleton(ch, t, st) {
  const { p, face, walking } = st;
  const ph = (ch.phase || 0), breath = Math.sin(t * 2.1 + ph) * 3, sway = Math.sin(t * 1.1 + ph) * 1.6;
  const s = ch.scale || 1;
  const wl = walking ? Math.sin(t * 11 + ph) * 26 * walking : 0;
  const sitDrop = (p.sit || 0) * (2 * LEN.thigh + 0 - 140 + 12);
  const hip = [0, -(LEN.thigh + LEN.shin) + sitDrop - Math.abs(wl) * 0.15];
  const lean = p.lean + sway;
  const neck = seg(hip[0], hip[1], 180 - lean, LEN.torso + breath * 0.5, face);
  const shoulder = seg(hip[0], hip[1], 180 - lean, LEN.torso - 16 + breath * 0.5, face);
  const limb = (base, ang, l1, l2, add = [0, 0]) => {
    const j = seg(base[0], base[1], ang[0] + add[0], l1, face);
    const e = seg(j[0], j[1], ang[0] + ang[1] + add[0] + add[1], l2, face);
    return [base, j, e];
  };
  const waveOsc = p.waveArm ? Math.sin(t * 9 + ph) * 22 * p.waveArm : 0;
  const armSw = walking ? -wl * 0.8 : 0;
  const aF = limb(shoulder, p.aF, LEN.upper, LEN.lower, [armSw, waveOsc]);
  const aB = limb(shoulder, p.aB, LEN.upper, LEN.lower, [-armSw, 0]);
  const lF = limb(hip, p.lF, LEN.thigh, LEN.shin, [wl, wl < 0 ? -wl * 1.2 : 0]);
  const lB = limb(hip, p.lB, LEN.thigh, LEN.shin, [-wl, wl > 0 ? wl * 1.2 : 0]);
  const hd = seg(neck[0], neck[1], 180 - lean - p.head * 0.3, LEN.head - 6, face);
  return { s, hip, neck, shoulder, aF, aB, lF, lB, head: hd, headTilt: p.head * face, p };
}
function strokePath(c, pts, w, col) {
  c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); c.stroke();
}
function drawCharacter(c, ch, t, st, opts = {}) {
  const sk = skeleton(ch, t, st), face = st.face, girl = ch.type === 'girl';
  c.save(); c.translate(st.x, opts.groundY ?? GROUND); c.scale(sk.s, sk.s);
  const LW = 20, OW = LW + 7;
  const torso = [sk.hip, sk.neck];
  // outline pass
  for (const pth of [sk.lB, sk.lF, torso, sk.aB]) strokePath(c, pth, OW, INK);
  strokePath(c, sk.lB, LW, SHADE); strokePath(c, sk.aB, LW, SHADE);
  strokePath(c, sk.lF, LW, WHITE); strokePath(c, torso, LW - 1, WHITE);
  if (girl) drawDress(c, sk, face);
  // head
  drawHead(c, ch, t, st, sk);
  strokePath(c, sk.aF, OW, INK); strokePath(c, sk.aF, LW, WHITE);
  if (sk.p.phone > 0.5 || ch.phoneAlways) drawPhoneProp(c, sk.aF[2], face, t, ch);
  if (st.heart) drawChestHeart(c, sk, t);
  c.restore();
}
function drawDress(c, sk, face) {
  const [nx, ny] = sk.neck, [hx, hy] = sk.hip;
  const top = [lerp(nx, hx, 0.18), lerp(ny, hy, 0.18)];
  c.fillStyle = WHITE; c.strokeStyle = INK; c.lineWidth = 6; c.lineJoin = 'round';
  c.beginPath();
  c.moveTo(top[0] - 24, top[1]); c.lineTo(top[0] + 24, top[1]);
  c.lineTo(hx + 78, hy + 62); c.quadraticCurveTo(hx, hy + 74, hx - 78, hy + 62); c.closePath();
  c.fill(); c.stroke();
}
function drawHead(c, ch, t, st, sk) {
  const [hx, hy] = sk.head, R = 78, face = st.face, girl = ch.type === 'girl';
  c.save(); c.translate(hx, hy); c.rotate(sk.headTilt * Math.PI / 180 * 0.6);
  if (girl) { // ponytail behind
    c.fillStyle = WHITE; c.strokeStyle = INK; c.lineWidth = 6;
    c.beginPath(); c.moveTo(-face * 52, -50);
    c.bezierCurveTo(-face * 120, -40, -face * 118, 40, -face * 92, 86 + Math.sin(t * 3 + (ch.phase || 0)) * 4);
    c.bezierCurveTo(-face * 96, 30, -face * 80, -10, -face * 62, -12); c.closePath(); c.fill(); c.stroke();
  }
  c.fillStyle = WHITE; c.strokeStyle = INK; c.lineWidth = 7;
  c.beginPath(); c.arc(0, 0, R, 0, Math.PI * 2); c.fill(); c.stroke();
  // subtle shading
  const sg = c.createRadialGradient(face * 22, -26, 10, 0, 0, R);
  sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(1, 'rgba(160,165,190,0.22)');
  c.fillStyle = sg; c.beginPath(); c.arc(0, 0, R - 3, 0, Math.PI * 2); c.fill();
  if (girl) { // red bow
    c.fillStyle = RED; c.beginPath(); c.arc(-face * 40, -64, 12, 0, Math.PI * 2); c.fill();
    c.beginPath(); c.arc(-face * 58, -60, 9, 0, Math.PI * 2); c.fill();
  }
  if (ch.cap) {
    c.fillStyle = ch.cap; c.strokeStyle = INK; c.lineWidth = 6;
    c.beginPath(); c.arc(0, -8, R + 2, Math.PI * 1.05, Math.PI * 1.95); c.closePath(); c.fill(); c.stroke();
    rr(c, face > 0 ? 10 : -98, -30, 88, 18, 9); c.fill(); c.stroke();
  }
  drawFace(c, st.expr, t, ch, face);
  if (ch.glasses) {
    c.strokeStyle = INK; c.lineWidth = 5;
    for (const ex of [-22, 26]) { c.beginPath(); c.arc(ex + face * 10, 0, 19, 0, Math.PI * 2); c.stroke(); }
    c.beginPath(); c.moveTo(-3 + face * 10, 0); c.lineTo(7 + face * 10, 0); c.stroke();
  }
  c.restore();
}
function drawFace(c, expr, t, ch, face) {
  const ox = face * 12, ph = ch.phase || 0;
  const bl = ((t + ph * 1.3) % 3.4) < 0.12 ? 0.12 : 1;
  c.fillStyle = INK; c.strokeStyle = INK; c.lineCap = 'round'; c.lineWidth = 5;
  const eyes = (sy = 1, sz = 1) => { for (const ex of [-22, 26]) { c.beginPath(); c.ellipse(ex + ox, 0, 6.5 * sz, 9 * sy * sz * bl, 0, 0, Math.PI * 2); c.fill(); } };
  const arcEyes = () => { for (const ex of [-22, 26]) { c.beginPath(); c.arc(ex + ox, 4, 10, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); } };
  const brows = (inner, outer, y = -24) => { for (const [ex, sd] of [[-22, -1], [26, 1]]) { c.beginPath(); c.moveTo(ex + ox + sd * 13, y + outer); c.lineTo(ex + ox - sd * 7, y + inner); c.stroke(); } };
  const blush = (a = 0.55) => { c.fillStyle = `rgba(255,120,150,${a})`; for (const ex of [-40, 44]) { c.beginPath(); c.ellipse(ex + ox, 24, 13, 7, 0, 0, Math.PI * 2); c.fill(); } c.fillStyle = INK; };
  const mouth = (kind) => {
    c.beginPath();
    if (kind === 'smile') c.arc(ox + 2, 22, 15, Math.PI * 0.15, Math.PI * 0.85);
    else if (kind === 'big') { c.arc(ox + 2, 20, 20, 0, Math.PI); c.closePath(); c.fill(); c.fillStyle = '#ff7f98'; c.beginPath(); c.arc(ox + 2, 33, 9, Math.PI, 0); c.fill(); c.fillStyle = INK; return; }
    else if (kind === 'frown') c.arc(ox + 2, 44, 15, Math.PI * 1.2, Math.PI * 1.8);
    else if (kind === 'o') { c.ellipse(ox + 2, 32, 8, 11, 0, 0, Math.PI * 2); c.fill(); return; }
    else if (kind === 'flat') { c.moveTo(ox - 10, 32); c.lineTo(ox + 14, 32); }
    else if (kind === 'wavy') { c.moveTo(ox - 14, 33); c.quadraticCurveTo(ox - 7, 26, ox, 33); c.quadraticCurveTo(ox + 7, 40, ox + 14, 33); }
    else if (kind === 'smirk') { c.moveTo(ox - 10, 30); c.quadraticCurveTo(ox + 6, 34, ox + 18, 22); }
    c.stroke();
  };
  const heartEye = (x, y, s) => { c.fillStyle = RED; c.beginPath(); c.moveTo(x, y + 8 * s); c.bezierCurveTo(x - 16 * s, y - 4 * s, x - 8 * s, y - 16 * s, x, y - 6 * s); c.bezierCurveTo(x + 8 * s, y - 16 * s, x + 16 * s, y - 4 * s, x, y + 8 * s); c.fill(); c.fillStyle = INK; };
  switch (expr) {
    case 'happy': arcEyes(); mouth('smile'); blush(0.5); break;
    case 'laugh': arcEyes(); mouth('big'); blush(0.6); break;
    case 'love': { const s = 1.1 + Math.sin(t * 8) * 0.1; heartEye(-22 + ox, 2, s); heartEye(26 + ox, 2, s); mouth('smile'); blush(0.7); break; }
    case 'sad': eyes(0.9); brows(-6, 4); mouth('frown'); break;
    case 'worried': eyes(1); brows(-7, 3); mouth('wavy'); drawSweat(c, ox, t); break;
    case 'shock': eyes(1.25, 1.1); brows(-10, -8, -30); mouth('o'); break;
    case 'smug': c.lineWidth = 5; for (const ex of [-22, 26]) { c.beginPath(); c.moveTo(ex + ox - 9, 2); c.lineTo(ex + ox + 9, 2); c.stroke(); } brows(-2, -6); mouth('smirk'); break;
    case 'annoyed': for (const ex of [-22, 26]) { c.beginPath(); c.ellipse(ex + ox, 3, 6.5, 6 * bl, 0, 0, Math.PI * 2); c.fill(); } brows(4, -4); mouth('flat'); break;
    case 'shy': c.lineWidth = 5; for (const ex of [-22, 26]) { c.beginPath(); c.moveTo(ex + ox - 8, 4); c.lineTo(ex + ox + 8, 4); c.stroke(); } mouth('smile'); blush(0.8); break;
    case 'think': for (const ex of [-22, 26]) { c.beginPath(); c.ellipse(ex + ox + face * 4, -5, 6.5, 9 * bl, 0, 0, Math.PI * 2); c.fill(); } mouth('flat'); break;
    default: eyes(); mouth('smile');
  }
}
function drawSweat(c, ox, t) {
  const y = -30 + ((t * 30) % 20);
  c.save(); c.fillStyle = '#7cc6ff'; c.beginPath(); c.moveTo(66 + ox * 0.2, y - 18); c.quadraticCurveTo(80, y + 4, 66, y + 6); c.quadraticCurveTo(52, y + 4, 66, y - 18); c.fill(); c.restore();
  c.fillStyle = INK;
}
function drawPhoneProp(c, hand, face, t, ch) {
  const [x, y] = hand;
  c.save(); c.translate(x + face * 4, y - 12); c.rotate(face * 0.18);
  const g = c.createRadialGradient(0, 0, 0, 0, 0, 120); g.addColorStop(0, 'rgba(90,170,255,0.30)'); g.addColorStop(1, 'rgba(90,170,255,0)');
  c.fillStyle = g; c.fillRect(-120, -120, 240, 240);
  c.shadowColor = 'rgba(90,180,255,0.9)'; c.shadowBlur = 24;
  rr(c, -15, -30, 30, 56, 7); c.fillStyle = '#7fd0ff'; c.fill(); c.shadowBlur = 0;
  c.strokeStyle = '#1b5d9a'; c.lineWidth = 3; c.stroke();
  c.restore();
}
function drawChestHeart(c, sk, t) {
  const [x, y] = [lerp(sk.hip[0], sk.neck[0], 0.75), lerp(sk.hip[1], sk.neck[1], 0.75)];
  const s = 1 + Math.max(0, Math.sin(t * 7)) * 0.25;
  c.save(); c.translate(x, y); c.scale(s, s); c.shadowColor = 'rgba(255,80,120,0.9)'; c.shadowBlur = 22;
  heartPath(c, 0, 0, 19); c.fillStyle = '#ff5c82'; c.fill(); c.restore();
}
function heartPath(c, x, y, r) {
  c.beginPath(); c.moveTo(x, y + r * 0.9);
  c.bezierCurveTo(x - r * 1.5, y - r * 0.1, x - r * 0.75, y - r * 1.25, x, y - r * 0.45);
  c.bezierCurveTo(x + r * 0.75, y - r * 1.25, x + r * 1.5, y - r * 0.1, x, y + r * 0.9); c.closePath();
}
function headPos(sc, id, t) {
  const ch = sc.chars.find(c => c.id === id); if (!ch) return [540, 700];
  const st = poseAt(ch, t), sk = skeleton(ch, t, st), s = sk.s;
  return [st.x + sk.head[0] * s, GROUND + sk.head[1] * s];
}

// ---------- UI ----------
function panel(c, x, y, w, h, r = 24, dot = true) {
  c.save(); c.shadowColor = 'rgba(0,0,0,0.65)'; c.shadowBlur = 40; c.shadowOffsetY = 12;
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#222838'); g.addColorStop(1, '#171b28');
  rr(c, x, y, w, h, r); c.fillStyle = g; c.fill(); c.restore();
  rr(c, x + 1, y + 1, w - 2, h - 2, r); c.strokeStyle = 'rgba(255,255,255,0.09)'; c.lineWidth = 2; c.stroke();
  if (dot) { c.fillStyle = RED; c.beginPath(); c.arc(x + w - 26, y + 24, 6.5, 0, Math.PI * 2); c.fill(); }
}
function popXf(c, a, x, y, t, t0) {
  const k = backOut(clamp((t - t0) / 0.38));
  const s = 0.82 + 0.18 * k; c.globalAlpha *= a; c.translate(x, y); c.scale(s, s); c.translate(-x, -y);
}
const UI = {
  title(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.45, 0.35), rise = (1 - easeOut((t - e.t0) / 0.5)) * 26;
    c.globalAlpha *= a; c.translate(0, rise);
    const y = e.y ?? 230;
    txt(c, e.cat.toUpperCase(), 540, y, font(700, 22), '#b9bccb', 'center', 5);
    txt(c, e.l1, 540, y + 78, font(800, 60), '#ffffff');
    txt(c, e.l2, 540, y + 152, font(800, 60), RED);
    c.fillStyle = RED; rr(c, 504, y + 206, 72, 8, 4); c.fill();
  },
  card(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.25, 0.25); if (!a) return;
    let { value, sub } = e;
    for (const s of e.steps || []) if (t >= s.t) { value = s.value ?? value; sub = s.sub ?? sub; }
    const x = e.x ?? 540, y = e.y ?? 330, w = e.w ?? 520, h = sub ? 214 : 180;
    popXf(c, a, x, y, t, e.t0);
    panel(c, x - w / 2, y - h / 2, w, h);
    txt(c, e.label.toUpperCase(), x, y - h / 2 + 44, font(700, 19), '#9da3b8', 'center', 4);
    txt(c, value, x, y - h / 2 + (sub ? 108 : 112), font(800, 72), '#ffffff', 'center', 1);
    if (sub) txt(c, sub.toUpperCase(), x, y + h / 2 - 34, font(700, 22), RED, 'center', 2);
  },
  tag(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.22, 0.22); if (!a) return;
    const [x, y] = anchor(e, t), w = e.w ?? 330, h = e.label ? 98 : 70;
    popXf(c, a, x, y, t, e.t0);
    c.save(); c.shadowColor = 'rgba(255,61,90,0.45)'; c.shadowBlur = 24;
    rr(c, x - w / 2, y - h / 2, w, h, 12); c.fillStyle = 'rgba(40,12,20,0.88)'; c.fill(); c.restore();
    rr(c, x - w / 2, y - h / 2, w, h, 12); c.strokeStyle = RED; c.lineWidth = 3.5; c.stroke();
    c.fillStyle = RED; c.beginPath(); c.arc(x - w / 2 + 22, y - h / 2 + 20, 5, 0, Math.PI * 2); c.fill();
    if (e.label) txt(c, e.label.toUpperCase(), x, y - 22, font(700, 16), '#ff8a9c', 'center', 3);
    txt(c, e.value.toUpperCase(), x, y + (e.label ? 16 : 2), font(800, 38), RED, 'center', 1);
  },
  bubble(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.2, 0.2); if (!a) return;
    const [x, y] = anchor(e, t), dark = e.style === 'dark';
    c.font = font(dark ? 500 : 700, dark ? 44 : 34); const tw = c.measureText(e.text).width;
    const w = tw + (dark ? 80 : 60), h = dark ? 104 : 80;
    popXf(c, a, x, y + h / 2, t, e.t0);
    c.save(); c.shadowColor = 'rgba(0,0,0,0.5)'; c.shadowBlur = 24;
    rr(c, x - w / 2, y - h / 2, w, h, dark ? 30 : 22); c.fillStyle = dark ? '#2a2f40' : '#ffffff'; c.fill();
    c.beginPath(); c.moveTo(x - 18, y + h / 2 - 2); c.lineTo(x - 30 * (e.tail ?? 1), y + h / 2 + 28); c.lineTo(x + 14, y + h / 2 - 2); c.fill(); c.restore();
    txt(c, e.text, x, y + 2, font(dark ? 500 : 700, dark ? 44 : 34), dark ? '#ffffff' : '#141724');
  },
  icon(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.18, 0.2); if (!a) return;
    let [x, y] = anchor(e, t); y += Math.sin(t * 4) * 6;
    const k = backOut(clamp((t - e.t0) / 0.3)); c.globalAlpha *= a; c.translate(x, y); c.scale(k, k);
    if (e.kind === 'heart') { c.shadowColor = 'rgba(255,60,100,0.8)'; c.shadowBlur = 18; heartPath(c, 0, 0, 22); c.fillStyle = '#ff4d6d'; c.fill(); }
    else txt(c, e.kind, 0, 0, font(800, 64), e.kind === '?' ? '#ff5c7a' : '#ffffff');
  },
  xmark(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.05, 0.2); if (!a) return;
    const [x, y] = anchor(e, t), s = e.size ?? 95, k1 = easeOut((t - e.t0) / 0.15), k2 = easeOut((t - e.t0 - 0.12) / 0.15);
    c.globalAlpha *= a; c.strokeStyle = RED; c.lineWidth = 26; c.lineCap = 'round';
    c.shadowColor = 'rgba(0,0,0,0.5)'; c.shadowBlur = 10;
    c.beginPath(); c.moveTo(x - s, y - s); c.lineTo(x - s + 2 * s * k1, y - s + 2 * s * k1); c.stroke();
    if (k2 > 0) { c.beginPath(); c.moveTo(x + s, y - s); c.lineTo(x + s - 2 * s * k2, y - s + 2 * s * k2); c.stroke(); }
  },
  stamp(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.06, 0.2); if (!a) return;
    const [x, y] = anchor(e, t), k = easeOut((t - e.t0) / 0.18), s = lerp(1.7, 1, k);
    c.globalAlpha *= a * clamp(k * 1.5); c.translate(x, y); c.rotate((e.rot ?? -9) * Math.PI / 180); c.scale(s, s);
    c.font = font(800, e.size ?? 60); const w = c.measureText(e.text).width + 50, h = (e.size ?? 60) * 1.35;
    rr(c, -w / 2, -h / 2, w, h, 12); c.fillStyle = 'rgba(255,61,90,0.14)'; c.fill(); c.strokeStyle = RED; c.lineWidth = 7; c.stroke();
    txt(c, e.text, 0, 3, font(800, e.size ?? 60), RED, 'center', 2);
  },
  heart(c, e, t) {
    // big numbered heart that then flies to the corner and stays small until tEnd
    if (t < e.t0 || t > (e.tEnd ?? e.t1)) return;
    const [x0, y0] = anchor(e, t), fly = clamp((t - e.t1) / 0.5), f = ease(fly);
    const x = lerp(x0, 80, f), y = lerp(y0, 150, f), s = lerp(backOut(clamp((t - e.t0) / 0.4)), 0.36, f);
    c.globalAlpha *= env(t, e.t0, e.tEnd ?? e.t1 + 99, 0.15, 0.25);
    c.save(); c.translate(x, y); c.scale(s, s);
    c.shadowColor = 'rgba(255,50,90,0.7)'; c.shadowBlur = 40; heartPath(c, 0, 0, 92);
    const g = c.createLinearGradient(0, -90, 0, 90); g.addColorStop(0, '#ff5a78'); g.addColorStop(1, '#e41f45'); c.fillStyle = g; c.fill();
    c.shadowBlur = 0; c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 6; c.stroke();
    txt(c, String(e.num), 0, -14, font(800, 110), '#ffffff');
    c.restore();
    if (fly < 0.3 && e.label) txt(c, e.label.toUpperCase(), x0, y0 + 120, font(800, 30), '#ffffff', 'center', 3);
  },
  signs(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.25, 0.25); if (!a) return;
    const x = 540, y = e.y ?? 300, w = 660, h = 170, n = e.n ?? 5;
    popXf(c, a, x, y, t, e.t0); panel(c, x - w / 2, y - h / 2, w, h);
    txt(c, `${n} ${e.label || 'SIGNES'}`, x, y - 42, font(700, 21), '#a9aec2', 'center', 4);
    let act = -1; for (const s of e.active || []) if (t >= s.t) act = s.k;
    for (let i = 0; i < n; i++) {
      const cx = x - (n - 1) * 60 + i * 120, cy = y + 24, on = i + 1 === act;
      c.save(); if (on) { c.shadowColor = 'rgba(255,61,90,0.8)'; c.shadowBlur = 24; }
      c.fillStyle = on ? RED : '#363c52'; c.beginPath(); c.arc(cx, cy, on ? 40 : 36, 0, Math.PI * 2); c.fill(); c.restore();
      if (on) { c.strokeStyle = '#ffffff'; c.lineWidth = 4; c.beginPath(); c.arc(cx, cy, 40, 0, Math.PI * 2); c.stroke(); }
      txt(c, String(i + 1), cx, cy + 2, font(700, 32), '#ffffff');
    }
  },
  chart(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.25, 0.25); if (!a) return;
    const x = 540, y = e.y ?? 300, w = 640, h = 300;
    popXf(c, a, x, y, t, e.t0); panel(c, x - w / 2, y - h / 2, w, h);
    txt(c, (e.label || 'SON INTÉRÊT POUR TOI').toUpperCase(), x, y - h / 2 + 40, font(700, 19), '#a9aec2', 'center', 4);
    const px = (u) => x - w / 2 + 50 + u * (w - 100), py = (v) => y + h / 2 - 40 - v * (h - 120);
    const curve = (u) => Math.pow(u, 1.8) * 0.9;
    const k = clamp((t - e.t0 - 0.2) / 1.2), um = e.peak ?? 0.62;
    c.strokeStyle = '#3fe08a'; c.lineWidth = 7; c.lineCap = 'round'; c.shadowColor = 'rgba(63,224,138,0.6)'; c.shadowBlur = 14;
    c.beginPath(); for (let i = 0; i <= 60; i++) { const u = i / 60 * um * k; i ? c.lineTo(px(u), py(curve(u / um) * 0.9)) : c.moveTo(px(u), py(0)); } c.stroke();
    c.shadowBlur = 0;
    if (k >= 1) {
      txt(c, e.nowLabel || 'MAINTENANT', px(um), py(0.9) - 46, font(700, 20), '#3fe08a', 'center', 2);
      c.fillStyle = '#3fe08a'; c.beginPath(); c.arc(px(um), py(0.9), 12, 0, Math.PI * 2); c.fill();
      c.strokeStyle = 'rgba(63,224,138,0.4)'; c.lineWidth = 8; c.beginPath(); c.arc(px(um), py(0.9), 22 + Math.sin(t * 6) * 3, 0, Math.PI * 2); c.stroke();
    }
    if (e.drop !== undefined && t > e.drop) {
      const d = clamp((t - e.drop) / 0.8);
      c.strokeStyle = RED; c.lineWidth = 6; c.setLineDash([14, 12]);
      c.beginPath(); c.moveTo(px(um), py(0.9)); c.lineTo(lerp(px(um), px(1), d), lerp(py(0.9), py(0.25), d)); c.stroke(); c.setLineDash([]);
    }
  },
  thought(c, e, t, sc) {
    const a = env(t, e.t0, e.t1, 0.3, 0.25); if (!a) return;
    const [x, y] = anchor(e, t), r = e.r ?? 120;
    c.globalAlpha *= a;
    for (const [dx, dy, rr2] of [[60, 150, 12], [35, 112, 20]]) { c.fillStyle = '#20253a'; c.beginPath(); c.arc(x + dx * (e.side ?? 1), y + dy + 20, rr2, 0, Math.PI * 2); c.fill(); }
    c.save(); c.shadowColor = 'rgba(0,0,0,0.6)'; c.shadowBlur = 30;
    const g = c.createRadialGradient(x, y - 20, 10, x, y, r); g.addColorStop(0, '#2c3350'); g.addColorStop(1, '#171b2c');
    c.fillStyle = g; c.beginPath(); c.arc(x, y - 20, r, 0, Math.PI * 2); c.fill(); c.restore();
    c.save(); c.beginPath(); c.arc(x, y - 20, r - 4, 0, Math.PI * 2); c.clip();
    const mini = Object.assign({ id: 'mini', x: 0, phase: 2 }, e.mini || {});
    const st = poseAt(mini, t); st.x = x; drawCharacter(c, Object.assign({}, mini, { scale: 0.3 }), t, st, { groundY: y + r * 0.72 });
    c.restore();
  },
  phone(c, e, t) {
    const a = env(t, e.t0, e.t1, 0.3, 0.3); if (!a) return;
    const slide = (1 - easeOut((t - e.t0) / 0.45)) * 220;
    const w = 560, h = 880, x = (e.x ?? 540) - w / 2, y = (e.y ?? 380) + slide;
    c.globalAlpha *= a;
    c.save(); c.shadowColor = 'rgba(0,0,0,0.8)'; c.shadowBlur = 60; c.shadowOffsetY = 20;
    rr(c, x, y, w, h, 58); c.fillStyle = '#0b0b0f'; c.fill(); c.restore();
    rr(c, x, y, w, h, 58); c.strokeStyle = '#3a3d4a'; c.lineWidth = 5; c.stroke();
    rr(c, x + w / 2 - 66, y + 18, 132, 32, 16); c.fillStyle = '#000'; c.fill();
    // header
    const hx = x + 66, hy = y + 100;
    const rg = c.createLinearGradient(hx - 26, hy - 26, hx + 26, hy + 26); rg.addColorStop(0, '#feda75'); rg.addColorStop(0.5, '#d62976'); rg.addColorStop(1, '#962fbf');
    c.strokeStyle = rg; c.lineWidth = 5; c.beginPath(); c.arc(hx, hy, 26, 0, Math.PI * 2); c.stroke();
    c.fillStyle = '#d8dae3'; c.beginPath(); c.arc(hx, hy, 19, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#5a5e70'; c.beginPath(); c.arc(hx, hy - 4, 7, 0, Math.PI * 2); c.fill(); c.beginPath(); c.arc(hx, hy + 15, 11, Math.PI, 0); c.fill();
    txt(c, e.name || 'léa', hx + 44, hy - 11, font(700, 25), '#ffffff', 'left');
    txt(c, 'Instagram', hx + 44, hy + 16, font(500, 18), '#8b8fa0', 'left');
    c.fillStyle = 'rgba(255,255,255,0.07)'; c.fillRect(x + 4, y + 150, w - 8, 2);
    // messages
    let my = y + 200;
    for (const m of e.msgs || []) {
      if (t < m.t) continue;
      const k = easeOut((t - m.t) / 0.25), mine = m.from !== 'them';
      c.font = font(600, 24); const lines = wrap(c, m.text, 300);
      const bw = Math.max(...lines.map(l => c.measureText(l).width)) + 40, bh = lines.length * 34 + 26;
      const bx = mine ? x + w - 36 - bw : x + 36;
      c.save(); c.globalAlpha *= k; c.translate(0, (1 - k) * 20);
      rr(c, bx, my, bw, bh, 22); c.fillStyle = mine ? '#7b5cff' : '#26262e'; c.fill();
      lines.forEach((l, i) => txt(c, l, bx + 20, my + 30 + i * 34, font(600, 24), '#ffffff', 'left'));
      c.restore();
      if (m.seen !== undefined && t >= m.seen) {
        const sx = bx + bw - 30, sy = my + bh + 26;
        rr(c, sx - 28, sy - 16, 56, 32, 16); c.strokeStyle = RED; c.lineWidth = 3; c.stroke();
        txt(c, 'Vu', sx, sy + 1, font(700, 18), '#ffffff');
      }
      my += bh + (m.seen !== undefined ? 64 : 22);
    }
    // input bar
    const iy = y + h - 104;
    rr(c, x + 26, iy, w - 52, 74, 37); c.fillStyle = '#1e1e26'; c.fill();
    let typed = ''; if (e.typing && t >= e.typing.t0 && t < (e.typing.sent ?? 1e9)) {
      const n = Math.floor(clamp((t - e.typing.t0) / (e.typing.t1 - e.typing.t0)) * e.typing.text.length); typed = e.typing.text.slice(0, n);
    }
    if (typed) txt(c, typed, x + 56, iy + 38, font(500, 23), '#ffffff', 'left');
    else txt(c, 'Message...', x + 56, iy + 38, font(500, 23), '#6c7080', 'left');
    if (Math.floor(t * 2.2) % 2 === 0) { c.font = font(500, 23); const cw = typed ? c.measureText(typed).width : 0; c.fillStyle = '#7b5cff'; c.fillRect(x + 58 + cw, iy + 22, 3, 32); }
    c.fillStyle = '#5b3fd8'; c.beginPath(); c.arc(x + w - 66, iy + 37, 24, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(x + w - 73, iy + 25); c.lineTo(x + w - 55, iy + 37); c.lineTo(x + w - 73, iy + 49); c.closePath(); c.fill();
    if (e.stamp && t >= e.stamp.t) { c.save(); UI.stamp(c, { text: e.stamp.text, x: x + w / 2, y: y + h / 2, t0: e.stamp.t, t1: e.t1, size: e.stamp.size ?? 64 }, t); c.restore(); }
  },
  endcard(c, e, t) {
    const a = env(t, e.t0, e.t1 + 10, 0.35, 0.3); if (!a) return;
    const x = 540, y = e.y ?? 540, w = 560, h = 210;
    popXf(c, a, x, y, t, e.t0); panel(c, x - w / 2, y - h / 2, w, h);
    txt(c, (e.kicker || 'À SUIVRE').toUpperCase(), x, y - 62, font(700, 19), '#a9aec2', 'center', 4);
    txt(c, e.l1, x, y + 2, font(800, 40), '#ffffff');
    txt(c, e.l2, x, y + 52, font(800, 40), RED);
  },
};
function wrap(c, s, maxW) {
  const words = s.split(' '), lines = []; let cur = '';
  for (const w of words) { const n = cur ? cur + ' ' + w : w; if (c.measureText(n).width > maxW && cur) { lines.push(cur); cur = w; } else cur = n; }
  if (cur) lines.push(cur); return lines;
}
let curScene = null;
function anchor(e, t) {
  if (e.at && curScene) { const [hx, hy] = headPos(curScene, e.at, t); return [hx + (e.dx ?? 0), hy + (e.dy ?? -150)]; }
  return [e.x ?? 540, e.y ?? 600];
}

// ---------- frame ----------
function drawDust(c, sc, t) {
  const r = rng(sc.seed * 13 + 5), lx = sc.lampX ?? 540, ly = sc.lampY ?? 420, tint = TINTS[sc.tint || 'warm'];
  for (let i = 0; i < 46; i++) {
    const u = r(), v0 = r(), sp = 0.015 + r() * 0.03;
    const v = (v0 + t * sp) % 1, y = lerp(ly + 40, GROUND, v), half = lerp(40, sc.spread ?? 470, (y - ly) / (GROUND - ly)) * 0.85;
    const x = lx + (u * 2 - 1) * half + Math.sin(t * 0.7 + i) * 14;
    const a = (0.25 + 0.6 * r()) * (0.5 + 0.5 * Math.sin(t * 1.7 + i * 2.1));
    c.fillStyle = rgba([255, 240, 215].map((v2, j) => lerp(v2, tint[j], 0.3) | 0), a);
    c.beginPath(); c.arc(x, y, 1.4 + r() * 2.2, 0, Math.PI * 2); c.fill();
  }
}
function sceneAt(t) { let s = scenes[0]; for (const x of scenes) if (t >= x.t0) s = x; return s; }
function renderAt(t) {
  const sc = sceneAt(t), lt = t; curScene = sc;
  if (!sc._bg) { sc._bg = buildBackground(sc); sc._light = buildLight(sc); }
  // lamp level (off events)
  let lamp = 1; for (const d of sc.lampOff || []) lamp = Math.min(lamp, 1 - env(t, d.t0, d.t1, 0.12, 0.25) * 0.95);
  ctx.save();
  const zoom = 1 + 0.025 * clamp((t - sc.t0) / Math.max(1, sc.t1 - sc.t0));
  ctx.translate(540, 1100); ctx.scale(zoom, zoom); ctx.translate(-540, -1100);
  ctx.drawImage(sc._bg, 0, 0);
  if (sc.env === 'street' || sc.lights) drawStringLights(ctx, t, sc);
  if (sc.clock) drawClock(ctx, sc.clock.x ?? 150, sc.clock.y ?? 370, t - sc.t0, sc.clock.start);
  ctx.globalAlpha = lamp; ctx.globalCompositeOperation = 'screen'; ctx.drawImage(sc._light, 0, 0); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  drawLampFixture(ctx, sc, lamp);
  // actors layer (sofa + characters) -> reflection + normal
  aCtx.clearRect(0, 0, W, H);
  if (sc.sofa) drawSofa(aCtx, sc.sofa.x ?? 540, sc.sofa.w ?? 560);
  for (const ch of sc.chars || []) {
    if ((ch.from ?? -1) > t || (ch.until ?? 1e9) < t) continue;
    const st = poseAt(ch, t); st.heart = (ch.heart || []).some(h => t >= h.t0 && t <= h.t1);
    let a = env(t, ch.from ?? -1, ch.until ?? 1e9, 0.3, 0.3);
    aCtx.globalAlpha = a; drawCharacter(aCtx, ch, t, st); aCtx.globalAlpha = 1;
  }
  ctx.save(); ctx.beginPath(); ctx.rect(0, GROUND, W, H - GROUND); ctx.clip();
  ctx.globalAlpha = 0.26; ctx.filter = 'blur(3px)'; ctx.translate(0, 2 * GROUND); ctx.scale(1, -1); ctx.drawImage(actorsLayer, 0, 0); ctx.filter = 'none'; ctx.restore();
  const fg = ctx.createLinearGradient(0, GROUND, 0, H); fg.addColorStop(0, 'rgba(10,12,20,0)'); fg.addColorStop(0.45, 'rgba(8,10,16,0.55)'); fg.addColorStop(1, 'rgba(4,5,9,0.95)');
  ctx.fillStyle = fg; ctx.fillRect(0, GROUND, W, H - GROUND);
  // light pool over reflection
  ctx.globalAlpha = lamp * 0.5; ctx.globalCompositeOperation = 'screen';
  ctx.drawImage(sc._light, 0, GROUND - 60, W, H - GROUND + 60, 0, GROUND - 60, W, H - GROUND + 60);
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  ctx.drawImage(actorsLayer, 0, 0);
  // light wash on actors (lamp tint)
  ctx.globalAlpha = lamp * 0.05; ctx.globalCompositeOperation = 'multiply';
  ctx.fillStyle = rgba(TINTS[sc.tint || 'warm'], 1); ctx.fillRect(0, 0, W, GROUND); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  if (lamp > 0.05) { ctx.globalAlpha = lamp; drawDust(ctx, sc, t); ctx.globalAlpha = 1; }
  // darkness when lamp is off
  if (lamp < 1) { ctx.fillStyle = `rgba(0,0,3,${(1 - lamp) * 0.72})`; ctx.fillRect(0, 0, W, H); }
  ctx.restore();
  // vignette
  const vg = ctx.createRadialGradient(540, 900, 380, 540, 960, 1250);
  vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.78)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  // UI
  for (const e of sc.ui || []) { ctx.save(); UI[e.type](ctx, e, t, sc); ctx.restore(); }
  for (const d of TL.dims || []) { const a = env(t, d.t0, d.t1, 0.4, 0.4) * (d.level ?? 0.6); if (a) { ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); } }
  for (const e of TL.overlay || []) { ctx.save(); UI[e.type](ctx, e, t, sc); ctx.restore(); }
  // caption: one word
  const w = TL.words.find(w => t >= w.t0 && t < w.t1);
  if (w) {
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 3;
    txt(ctx, w.w, 540, 1570, font(600, 54), '#ffffff'); ctx.restore();
  }
  // scene transitions: dip to dark
  let dip = 0;
  for (const s of scenes.slice(1)) { dip = Math.max(dip, clamp(1 - (s.t0 - t) / 0.2) * (t < s.t0 ? 1 : 0), t >= s.t0 ? clamp(1 - (t - s.t0) / 0.3) : 0); }
  dip = Math.max(dip, clamp(1 - t / 0.35), clamp((t - (TL.duration - 0.5)) / 0.5));
  if (dip > 0) { ctx.fillStyle = `rgba(0,0,0,${dip * 0.92})`; ctx.fillRect(0, 0, W, H); }
}

window.setup = (tl) => { TL = tl; scenes = tl.scenes; for (const s of scenes) { s._bg = null; s.seed = s.seed || (s.t0 * 100 | 0) + 3; } };
window.renderAt = renderAt;
window.grab = (q) => cv.toDataURL('image/jpeg', q);
Promise.all([500, 600, 700, 800].map(w => document.fonts.load(`${w} 40px Poppins`, 'ÀÉéèêçàùôî?!'))).then(() => { window.engineReady = true; });
