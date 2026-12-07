// FLAT style ("Pourquoi c'est horrible de naître…" series): clean vector, no pencil texture,
// chibi characters, pastel rooms with perspective tiles, flags, 2-word captions.
// World = 1080 x 1920. Wall/floor line at HZ, characters' feet around 1300, captions at ~1430.
'use strict';
(() => {
const { W, H, E, FPS, rng } = window.CORE;
const OL = '#2E2422';          // outline colour
const LW = 5;
const HZ = 1040;               // wall / floor line

function ink(c, fill, lw = LW) { if (fill) { c.fillStyle = fill; c.fill(); } if (lw > 0) { c.lineWidth = lw; c.strokeStyle = OL; c.lineJoin = 'round'; c.lineCap = 'round'; c.stroke(); } }
function rr(c, x, y, w, h, r) { r = Math.max(0, Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2)); c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function box(c, x, y, w, h, fill, r = 10, lw = LW) { rr(c, x, y, w, h, r); ink(c, fill, lw); }
function circ(c, x, y, r, fill, lw = LW) { c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); ink(c, fill, lw); }
function ell(c, x, y, rx, ry, fill, lw = LW) { c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); ink(c, fill, lw); }
function poly(c, pts, fill, lw = LW) { c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) c.lineTo(p[0], p[1]); c.closePath(); ink(c, fill, lw); }
function seg(c, x1, y1, x2, y2, lw = LW, col = OL) { c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.lineWidth = lw; c.strokeStyle = col; c.lineCap = 'round'; c.stroke(); }
function txt(c, s, x, y, size, col = OL, w = 900) { c.font = `${w} ${size}px Montserrat`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, x, y); }
function shadow(c, x, y, rx, ry = 16) { c.fillStyle = 'rgba(60,40,30,0.13)'; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); c.fill(); }
const dark = (hex, f = 0.25) => { const n = parseInt(hex.slice(1), 16); const r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255; return '#' + [r, g, b].map(v => Math.round(v * (1 - f)).toString(16).padStart(2, '0')).join(''); };

// ---- flags ------------------------------------------------------------------------------------
function flagDZ(c, w, h) {
  c.fillStyle = '#1E9A4E'; c.fillRect(-w / 2, -h / 2, w / 2, h);
  c.fillStyle = '#FFFFFF'; c.fillRect(0, -h / 2, w / 2, h);
  // red crescent + star, centred
  const r = h * 0.25;
  c.save(); c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.arc(r * 0.25, 0, r * 0.8, 0, Math.PI * 2, true); c.fillStyle = '#D21034'; c.fill('evenodd'); c.restore();
  star(c, r * 0.45, 0, r * 0.38, '#D21034', -Math.PI / 2 + 0.3);
}
function flagFR(c, w, h) { const cs = ['#1D3F94', '#FFFFFF', '#E1262D']; cs.forEach((col, i) => { c.fillStyle = col; c.fillRect(-w / 2 + i * w / 3, -h / 2, w / 3 + 1, h); }); }
function star(c, x, y, r, col, rot = -Math.PI / 2) { c.beginPath(); for (let k = 0; k < 10; k++) { const a = rot + k * Math.PI / 5, rr2 = k % 2 ? r * 0.42 : r; c.lineTo(x + Math.cos(a) * rr2, y + Math.sin(a) * rr2); } c.closePath(); c.fillStyle = col; c.fill(); }
const FLAGS = { dz: flagDZ, fr: flagFR };
const FLAG_COLS = { dz: ['#1E9A4E', '#FFFFFF', '#D21034'], fr: ['#1D3F94', '#FFFFFF', '#E1262D'] };
function flag(c, o = {}) {
  const w = o.w || 400, h = o.h || w * 0.66, f = FLAGS[o.country || 'dz'];
  const wave = o.wave ? Math.sin((o._t || 0) * 5) * 0.03 : 0;
  c.save(); c.transform(1, wave, 0, 1, 0, 0);
  c.save(); rr(c, -w / 2, -h / 2, w, h, 6); c.clip(); f(c, w, h);
  c.fillStyle = 'rgba(0,0,0,0.06)'; c.fillRect(-w / 2, -h / 2, w * 0.12, h); c.restore();
  rr(c, -w / 2, -h / 2, w, h, 6); ink(c, null, LW);
  if (o.pins !== false) for (const s of [-1, 1]) circ(c, s * (w / 2 - 16), -h / 2 + 16, 7, '#D9D9D9', 3);
  if (o.pole) { seg(c, -w / 2, -h / 2 - 20, -w / 2, h * 1.6, 10, OL); }
  c.restore();
}

// ---- chibi characters ------------------------------------------------------------------------
const SKIN = { a: '#5B3524', b: '#7A4A2E', c: '#A06A43', d: '#D8A57A', e: '#F1C9A5' };
const POSE = { idle: [0, 0], cheer: [150, 150], wave: [0, 140], point: [0, 80], pointL: [80, 0], shrug: [55, 55], hips: [-25, -25], hold: [30, 30], sad: [0, 0] };
// feet at (0,0); adult ≈ 480 px, kid ≈ 360 px at scale 1
function chibi(c, o, t) {
  const p = Object.assign({ skin: 'b', shirt: '#2FA35A', pants: '#2B2F4A', shoes: '#FFFFFF', hair: 'short', hairColor: '#20140F' }, o.look || {});
  const kid = !!p.kid;
  const sk = SKIN[p.skin] || p.skin, skD = dark(sk, 0.18);
  const expr = o.expr || 'happy';
  const pose = Array.isArray(o.pose) ? o.pose : (POSE[o.pose || 'idle'] || POSE.idle);
  const bounce = o.bounce ? Math.abs(Math.sin((t || 0) * 7)) * 14 : 0;
  const legH = kid ? 55 : 85, torsoH = kid ? 120 : 160, tw = kid ? 130 : 160;
  const hip = -26 - legH, sh = hip - torsoH, hy = sh - (kid ? 92 : 98), hr = kid ? 96 : 100;
  shadow(c, 0, 0, kid ? 80 : 105, 16);
  c.save(); c.translate(0, -bounce);
  // back hair
  if (p.hair === 'long' || p.hair === 'braids') { rr(c, -hr - 6, hy - 20, 2 * hr + 12, hr + 70, 40); ink(c, p.hairColor); }
  if (p.hair === 'hijab') { rr(c, -hr - 22, hy - hr - 18, 2 * hr + 44, 2 * hr + 70, 90); ink(c, p.hijab || '#E8508A'); }
  // legs + shoes
  for (const s of [-1, 1]) { box(c, s * 24 - 18, hip - 4, 36, legH + 10, p.pants, 8); }
  for (const s of [-1, 1]) { rr(c, s * 30 - 30, -30, 60, 30, 14); ink(c, p.shoes); }
  // arms (behind torso when hanging, drawn after when raised)
  const arm = (s, ang) => {
    c.save(); c.translate(s * (tw / 2 - 6), sh + 22); c.rotate(-s * ang * Math.PI / 180);
    rr(c, -13, -6, 26, (kid ? 88 : 115), 13); ink(c, p.sleeve || p.shirt);
    circ(c, 0, (kid ? 92 : 120), 17, skD, 4.5);
    c.restore();
  };
  const raised = pose[0] > 60 || pose[1] > 60;
  if (!raised) { arm(-1, pose[0] + 6); arm(1, pose[1] + 6); }
  // torso
  if (p.dress) { poly(c, [[-tw / 2, sh + 10], [tw / 2, sh + 10], [tw / 2 + 24, hip + 18], [-tw / 2 - 24, hip + 18]], p.shirt); }
  else { box(c, -tw / 2, sh, tw, torsoH + 6, p.shirt, 26); }
  if (p.stripes) for (let k = 0; k < 3; k++) { c.fillStyle = p.stripes; c.fillRect(-tw / 2 + 4, sh + 40 + k * 34, tw - 8, 12); }
  if (p.emblem !== false && !p.dress) { circ(c, 0, sh + torsoH * 0.42, kid ? 24 : 28, '#FFFFFF', 4); star(c, 0, sh + torsoH * 0.42 + 2, kid ? 15 : 18, '#F6C544'); }
  if (p.tie) { poly(c, [[-10, sh + 4], [10, sh + 4], [16, sh + 80], [0, sh + 96], [-16, sh + 80]], p.tie, 4); }
  if (raised) { arm(-1, pose[0]); arm(1, pose[1]); }
  if (o.hold) { c.save(); c.translate(tw / 2 + 10, hip - 10); HELD[o.hold] && HELD[o.hold](c); c.restore(); }
  // head
  if (p.hair !== 'hijab') for (const s of [-1, 1]) circ(c, s * (hr - 2), hy + 6, 18, sk, 4.5);
  ell(c, 0, hy, hr, hr * 0.95, sk);
  // hair front
  const hc = p.hairColor;
  if (p.hair === 'short' || p.hair === 'long' || p.hair === 'braids' || p.hair === 'bun') {
    c.beginPath(); c.ellipse(0, hy, hr, hr * 0.95, 0, Math.PI * 1.02, Math.PI * 1.98);
    c.quadraticCurveTo(hr * 0.7, hy - hr * 0.35, 0, hy - hr * 0.42); c.quadraticCurveTo(-hr * 0.7, hy - hr * 0.35, -hr * 0.98, hy - hr * 0.1); c.closePath(); ink(c, hc);
    if (p.hair === 'bun') circ(c, 0, hy - hr - 18, 30, hc);
    if (p.hair === 'braids') for (const s of [-1, 1]) for (let k = 0; k < 3; k++) circ(c, s * (hr + 4), hy + 20 + k * 30, 14, hc, 4);
  } else if (p.hair === 'afro') {
    c.beginPath(); c.ellipse(0, hy - 20, hr + 14, hr * 0.8, 0, Math.PI, 0); c.closePath(); ink(c, hc);
  } else if (p.hair === 'hijab') {
    c.beginPath(); c.ellipse(0, hy + 6, hr + 4, hr + 6, 0, Math.PI * 1.0, Math.PI * 2.0); c.closePath(); ink(c, p.hijab || '#E8508A');
  } else if (p.hair === 'cap') {
    c.beginPath(); c.ellipse(0, hy - 10, hr + 2, hr * 0.8, 0, Math.PI, 0); c.closePath(); ink(c, p.capColor || '#E0453A');
    rr(c, -10, hy - 22, hr + 30, 22, 10); ink(c, dark(p.capColor || '#E0453A', 0.2));
  }
  if (p.beard) { c.beginPath(); c.ellipse(0, hy + hr * 0.45, hr * 0.62, hr * 0.42, 0, 0, Math.PI); ink(c, hc, 4); }
  face(c, hy, hr, expr, t, o.seed || 1);
  if (o.symbol === 'sweat') { const x = hr * 0.7, y = hy - hr * 0.6; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 16, y + 30, x, y + 38); c.quadraticCurveTo(x - 16, y + 30, x, y); ink(c, '#8FD0F5', 3.5); }
  if (o.symbol === 'tears') for (const s of [-1, 1]) { c.fillStyle = '#7CC8F2'; rr(c, s * 40 - 8, hy + 8, 16, 60, 8); c.fill(); }
  if (o.symbol === 'hearts') for (const s of [-1, 1]) heart(c, s * 40, hy - 4, 16, '#F2668B');
  c.restore();
}
function heart(c, x, y, r, col) { c.beginPath(); c.moveTo(x, y + r * 0.9); c.bezierCurveTo(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.3, x, y - r * 0.35); c.bezierCurveTo(x + r * 0.6, y - r * 1.3, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); c.fillStyle = col; c.fill(); c.lineWidth = 3; c.strokeStyle = OL; c.stroke(); }
function face(c, hy, hr, expr, t, seed) {
  const ey = hy + 2, ex = hr * 0.38;
  // blush
  c.fillStyle = 'rgba(240,110,120,0.45)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * hr * 0.6, hy + hr * 0.3, 20, 13, 0, 0, Math.PI * 2); c.fill(); }
  const blink = ((t || 0) + seed * 0.7) % 3.2 < 0.12;
  c.lineWidth = 6; c.strokeStyle = OL; c.lineCap = 'round';
  if (expr === 'happy' || expr === 'laugh' || blink) {
    for (const s of [-1, 1]) { c.beginPath(); c.arc(s * ex, ey + 8, 16, Math.PI * 1.15, Math.PI * 1.85); c.stroke(); }
  } else {
    for (const s of [-1, 1]) {
      const r = expr === 'shock' ? 15 : 13;
      c.fillStyle = OL; c.beginPath(); c.ellipse(s * ex, ey, r, r * 1.15, 0, 0, Math.PI * 2); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(s * ex + 4, ey - 5, 4.5, 0, Math.PI * 2); c.fill();
      if (expr === 'sad' || expr === 'worried') { c.beginPath(); c.moveTo(s * ex - 16 * s, ey - 30); c.lineTo(s * ex + 14 * s, ey - 22 - 10); c.lineWidth = 5; c.stroke(); }
      if (expr === 'angry') { c.beginPath(); c.moveTo(s * ex - 16 * s, ey - 34); c.lineTo(s * ex + 14 * s, ey - 22); c.lineWidth = 5; c.stroke(); }
    }
  }
  const my = hy + hr * 0.42;
  if (expr === 'happy' || expr === 'laugh') {
    c.beginPath(); c.moveTo(-26, my - 6); c.quadraticCurveTo(0, my + 44, 26, my - 6); c.closePath(); ink(c, '#7A1F2B', 4);
    c.fillStyle = '#F2788C'; c.beginPath(); c.ellipse(0, my + 14, 12, 8, 0, 0, Math.PI * 2); c.fill();
  } else if (expr === 'shock') { ell(c, 0, my + 8, 13, 17, '#7A1F2B', 4); }
  else if (expr === 'sad' || expr === 'worried') { c.beginPath(); c.arc(0, my + 20, 16, Math.PI * 1.2, Math.PI * 1.8); c.lineWidth = 5; c.stroke(); }
  else if (expr === 'angry') { seg(c, -16, my + 6, 16, my + 2, 5); }
  else { c.beginPath(); c.arc(0, my - 6, 16, Math.PI * 0.2, Math.PI * 0.8); c.lineWidth = 5; c.stroke(); }
}
const HELD = {
  passport: (c) => { box(c, -6, -70, 64, 88, '#1E7A45', 8, 4); star(c, 26, -38, 12, '#F6C544'); },
  phone: (c) => { box(c, -4, -80, 44, 80, '#2B2B33', 8, 4); box(c, 2, -72, 32, 60, '#8ED0F2', 4, 0); },
  suitcase: (c) => { box(c, -10, -20, 110, 90, '#F2994A', 10, 4); box(c, 30, -40, 30, 24, null, 6, 4); },
  paper: (c) => { box(c, -6, -90, 80, 104, '#FFFFFF', 4, 4); for (let k = 0; k < 4; k++) seg(c, 6, -70 + k * 20, 60, -70 + k * 20, 3, '#B9B2AA'); },
  bill: (c) => { box(c, -10, -60, 110, 60, '#8CC79A', 6, 4); circ(c, 45, -30, 16, '#CFE8D4', 3); },
};

// ---- flat scenes -----------------------------------------------------------------------------
function tiles(c, col, top = HZ) {
  c.fillStyle = col; c.fillRect(-400, top, W + 800, H - top + 500);
  c.strokeStyle = dark(col, 0.1); c.lineWidth = 3;
  for (let k = -12; k <= 12; k++) { c.beginPath(); c.moveTo(W / 2 + k * 60, top); c.lineTo(W / 2 + k * 260, H + 300); c.stroke(); }
  for (let y = top + 70, d = 70; y < H + 300; d *= 1.18, y += d) { c.beginPath(); c.moveTo(-400, y); c.lineTo(W + 400, y); c.stroke(); }
  seg(c, -400, top, W + 400, top, 5);
}
function wall(c, col) { c.fillStyle = col; c.fillRect(-400, -400, W + 800, HZ + 400); }
function frames(c, y = 300) {
  box(c, 120, y, 170, 140, '#F9C9D3', 6); heart(c, 205, y + 70, 30, '#F2668B');
  box(c, 330, y - 30, 160, 170, '#CFEFE6', 6);
  box(c, 530, y + 10, 200, 130, '#FBE3A6', 6);
}
function bunting(c, cols, t = 0, y = 120) {
  c.lineWidth = 3; c.strokeStyle = OL;
  for (let row = 0; row < 1; row++) {
    c.beginPath(); for (let x = -40; x <= W + 40; x += 20) c.lineTo(x, y + Math.sin(x / W * Math.PI * 3) * 18); c.stroke();
    let i = 0; for (let x = -10; x < W + 40; x += 76) { const yy = y + Math.sin(x / W * Math.PI * 3) * 18; poly(c, [[x - 26, yy], [x + 26, yy], [x, yy + 56]], cols[i++ % cols.length], 3); }
  }
}
function confetti(c, t, seed = 3, n = 70) {
  const R = rng(seed), cols = ['#F2668B', '#F6C544', '#4FB3E8', '#6BCB77', '#B07CF2', '#F2994A'];
  for (let i = 0; i < n; i++) {
    const x0 = R() * W, sp = 120 + R() * 160, ph = R() * 2400, col = cols[i % cols.length];
    const y = ((ph + t * sp) % 2100) - 100, x = x0 + Math.sin(t * 2 + i) * 30;
    c.save(); c.translate(x, y); c.rotate(t * 3 + i); c.fillStyle = col; c.fillRect(-6, -10, 12, 20); c.restore();
  }
}
const S = {};
S.f_party = (c, o = {}) => {
  const cols = FLAG_COLS[o.country || 'dz'];
  wall(c, '#FCEBD3'); frames(c, 330);
  c.save(); c.translate(W / 2, 560); flag(c, { country: o.country || 'dz', w: 560, h: 370, _t: o._t, wave: false }); c.restore();
  bunting(c, cols, o._t, 140);
  // sofa
  box(c, 60, 820, W - 120, 300, o.sofa || '#2FA35A', 50); box(c, 20, 900, 120, 230, dark(o.sofa || '#2FA35A', 0.12), 40); box(c, W - 140, 900, 120, 230, dark(o.sofa || '#2FA35A', 0.12), 40);
  tiles(c, '#EBDCC6', 1120);
};
S.f_room = (c, o = {}) => {
  wall(c, o.wall || '#DFF1F3'); c.fillStyle = o.wall2 || '#E9E2F2'; c.fillRect(-400, HZ - 140, W + 800, 140); seg(c, -400, HZ - 140, W + 400, HZ - 140, 4);
  if (o.window !== false) { const x = o.wx ?? 360; box(c, x - 170, 260, 340, 380, '#BFE3F7', 4); for (const [bx, bh] of [[-120, 200], [-50, 280], [30, 230], [100, 300]]) box(c, x + bx, 640 - bh, 60, bh, '#A7B6DA', 2, 4); seg(c, x, 260, x, 640, 5); box(c, x - 190, 640, 380, 26, '#FFFFFF', 6, 4);
    for (const s of [-1, 1]) { poly(c, [[x + s * 150, 240], [x + s * 230, 240], [x + s * 220, 700], [x + s * 160, 700]], '#F6D3E1', 4); } box(c, x - 250, 226, 500, 22, '#C9A57E', 8, 4); }
  if (o.frame !== false) { box(c, 760, 330, 150, 130, '#FBE3A6', 6); heart(c, 835, 395, 30, '#F2668B'); }
  tiles(c, o.floor || '#E8E1EE');
};
S.f_kitchen = (c, o = {}) => {
  wall(c, '#F3E3CA');
  for (const x of [-60, 260, 580, 900]) box(c, x, 120, 300, 330, '#E7B87F', 8);
  for (const x of [-60, 260, 580, 900]) circ(c, x + (x % 2 ? 40 : 260), 300, 10, OL, 0);
  box(c, 400, 60, 280, 380, o.night ? '#26306E' : '#BFE3F7', 4); seg(c, 540, 60, 540, 440, 5); box(c, 380, 430, 320, 26, '#FFFFFF', 6, 4);
  if (o.night) for (const [x, y] of [[450, 120], [620, 160], [500, 300], [640, 360]]) circ(c, x, y, 5, '#FFFFFF', 0);
  box(c, -60, HZ - 30, W + 120, 34, '#C79A6A', 4);
  tiles(c, '#EEDCC4');
};
S.f_street = (c, o = {}) => {
  wall(c, o.sky || '#FCE9D6');
  const R = rng(5); let x = -40;
  while (x < W + 40) { const w = 150 + R() * 40, h = 380 + R() * 300; box(c, x, 760 - h, w, h + 200, '#F1D3A6', 2, 4);
    for (let yy = 760 - h + 40; yy < 860; yy += 80) for (let xx = x + 24; xx < x + w - 40; xx += 56) box(c, xx, yy, 34, 52, '#8FB6E0', 2, 3); x += w + 16; }
  for (let bx = -60; bx < W + 100; bx += 170) { c.beginPath(); c.arc(bx, 900, 100, Math.PI, 0); ink(c, '#76C58A'); }
  c.fillStyle = '#76C58A'; c.fillRect(-400, 900, W + 800, 40); seg(c, -400, 940, W + 400, 940, 5);
  c.fillStyle = '#E6CFA6'; c.fillRect(-400, 940, W + 800, H);
  poly(c, [[W / 2 - 120, 940], [W / 2 + 120, 940], [W + 300, H + 200], [-300, H + 200]], '#D8BE95', 5);
};
S.f_office = (c, o = {}) => { // consulate / bank counter
  wall(c, o.wall || '#E6EEF5');
  box(c, 140, 170, 800, 120, o.signCol || '#2B4C8C', 14); txt(c, o.sign || 'VISA', 540, 232, 70, '#FFFFFF');
  for (const x of [170, 450, 730]) { box(c, x, 360, 180, 260, '#CFE7F5', 6); seg(c, x, 450, x + 180, 450, 4); }
  box(c, -60, 620, W + 120, 200, '#B98B5E', 6); box(c, -60, 600, W + 120, 40, '#D7A877', 6);
  tiles(c, '#E1E4EA');
};
S.f_dark = (c, o = {}) => { c.fillStyle = o.col || '#2B2140'; c.fillRect(-400, -400, W + 800, H + 800); };
S.f_sea = (c, o = {}) => {
  const night = o.night !== false;
  wall(c, night ? '#1E2752' : '#BFE6FA');
  if (night) { const R = rng(9); for (let i = 0; i < 60; i++) circ(c, R() * W, R() * 800, 2 + R() * 3, '#FFFFFF', 0); circ(c, 860, 260, 60, '#FFF3C4', 4); }
  c.fillStyle = night ? '#24406F' : '#4FA8DE'; c.fillRect(-400, 900, W + 800, H);
  seg(c, -400, 900, W + 400, 900, 5);
  const t = o._t || 0;
  for (let row = 0; row < 7; row++) { c.beginPath(); const y = 980 + row * 140; for (let x = -60; x <= W + 60; x += 20) c.lineTo(x, y + Math.sin(x / 60 + t * 2 + row) * 10); c.lineWidth = 4; c.strokeStyle = night ? '#3E5E93' : '#7CC4EC'; c.stroke(); }
  if (o.ground) { // beach (sand) or quay (concrete) in the foreground
    const sand = o.ground === 'sand', y0 = o.groundY || 1230;
    c.beginPath(); c.moveTo(-400, H + 400); c.lineTo(-400, y0 + (sand ? 40 : 0));
    if (sand) for (let x = -400; x <= W + 400; x += 40) c.lineTo(x, y0 + Math.sin(x / 180) * 22); else c.lineTo(W + 400, y0);
    c.lineTo(W + 400, H + 400); c.closePath(); ink(c, sand ? '#F1DDAE' : '#C9CED6', 5);
    if (!sand) { box(c, -400, y0, W + 800, 40, '#AEB4BE', 0, 5); for (let x = 80; x < W; x += 240) { box(c, x - 18, y0 - 50, 36, 60, '#4A4F5A', 8, 4); } }
  }
};
S.f_port = (c, o = {}) => { o = Object.assign({ night: false, ground: 'quay' }, o); S.f_sea(c, o); };
S.f_map = (c, o = {}) => { // Africa with Algeria highlighted
  wall(c, '#BFE6FA');
  const k = 1.25, ox = 70, oy = 300;
  const af = [[150, 120], [330, 40], [520, 60], [600, 140], [640, 120], [700, 210], [740, 380], [820, 420], [760, 560], [640, 700], [620, 860], [560, 1000], [470, 1080], [400, 1000], [360, 820], [330, 640], [250, 560], [120, 520], [60, 420], [80, 260]];
  const dz = [[300, 60], [470, 70], [500, 160], [540, 300], [430, 380], [330, 330], [250, 240], [260, 140]];
  const tr = (p) => [ox + p[0] * k, oy + p[1] * k];
  poly(c, af.map(tr), '#F2DDB0', 6);
  poly(c, dz.map(tr), o.hl || '#1E9A4E', 6);
};

// ---- flat props --------------------------------------------------------------------------------
const P = {};
P.flag = (c, o) => flag(c, o);
P.pill = (c, o) => { const s = o.size || 40; c.font = `900 ${s}px Montserrat`; const w = c.measureText(o.text).width + s * 1.1, h = s * 1.6; box(c, -w / 2, -h / 2, w, h, o.bg || '#F6C544', h / 2, 4); txt(c, o.text, 0, 2, s, o.color || OL); };
P.fbubble = (c, o) => { const s = o.size || 46; c.font = `900 ${s}px Montserrat`; const w = c.measureText(o.text).width + s * 1.4, h = s * 1.9;
  rr(c, -w / 2, -h / 2, w, h, h / 2); ink(c, '#FFFFFF', 5);
  const tx = (o.tail ?? -1) * w * 0.2; poly(c, [[tx - 16, h / 2 - 4], [tx + 18, h / 2 - 4], [tx - 30 * (o.tail ?? -1), h / 2 + 46]], '#FFFFFF', 5); c.fillStyle = '#FFFFFF'; c.fillRect(tx - 14, h / 2 - 10, 30, 10);
  txt(c, o.text, 0, 3, s, OL); };
P.card = (c, o) => { const w = o.w || 640, h = o.h || 300; box(c, -w / 2, -h / 2, w, h, o.bg || '#FFFFFF', 30); if (o.title) txt(c, o.title, 0, -h / 2 + 70, o.tsize || 44, o.tcol || '#7A8390', 800); txt(c, o.text, 0, o.title ? 30 : 0, o.size || 100, o.color || OL, 900); };
P.banknote = (c, o) => { const w = 300, h = 160; box(c, -w / 2, -h, w, h, o.col || '#9BCB9E', 14); box(c, -w / 2 + 16, -h + 16, w - 32, h - 32, null, 10, 3); circ(c, 0, -h / 2, 40, dark(o.col || '#9BCB9E', -0.3), 4); txt(c, o.text || 'DA', 0, -h / 2 + 2, 40, OL); };
P.coin = (c, o) => { circ(c, 0, -60, 60, '#F6C544'); circ(c, 0, -60, 42, null, 4); txt(c, o.text || '€', 0, -58, 52, '#8A6410'); };
P.bank = (c, o) => { poly(c, [[-230, -330], [0, -440], [230, -330]], '#E9EEF3'); box(c, -210, -330, 420, 40, '#DDE3EA', 4); for (let k = -2; k <= 2; k++) box(c, k * 80 - 18, -290, 36, 250, '#F4F7FA', 6, 4); box(c, -240, -40, 480, 40, '#DDE3EA', 4); txt(c, o.text || 'BANQUE', 0, -370, 40, OL); };
P.passport = (c, o) => { box(c, -130, -360, 260, 360, o.col || '#1E7A45', 22); txt(c, o.title || 'PASSEPORT', 0, -300, 34, '#F6C544'); circ(c, 0, -190, 60, null, 5); star(c, 0, -190, 40, '#F6C544'); txt(c, o.country || 'ALGÉRIE', 0, -70, 34, '#F6C544'); c.strokeStyle = '#F6C544'; };
P.stamp = (c, o) => { const s = o.size || 64; c.save(); c.rotate((o.rot ?? -12) * Math.PI / 180); c.font = `900 ${s}px Montserrat`; const w = c.measureText(o.text).width + 50, h = s * 1.5; rr(c, -w / 2, -h / 2, w, h, 12); c.lineWidth = 9; c.strokeStyle = o.color || '#E0313D'; c.stroke(); txt(c, o.text, 0, 3, s, o.color || '#E0313D'); c.restore(); };
P.calendar = (c, o) => { box(c, -110, -250, 220, 250, '#FFFFFF', 16); box(c, -110, -250, 220, 70, '#E0453A', 16); txt(c, o.head || 'SEMAINES', 0, -214, 30, '#FFFFFF'); txt(c, o.text || '6', 0, -100, 100, OL); for (const x of [-60, 60]) seg(c, x, -270, x, -230, 10); };
P.clock = (c, o) => { const t = o._t || 0; circ(c, 0, -110, 110, '#FFFFFF', 6); for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; seg(c, Math.cos(a) * 90, -110 + Math.sin(a) * 90, Math.cos(a) * 100, -110 + Math.sin(a) * 100, 4); } const a1 = t * 6, a2 = t * 0.5; seg(c, 0, -110, Math.sin(a1) * 80, -110 - Math.cos(a1) * 80, 6); seg(c, 0, -110, Math.sin(a2) * 55, -110 - Math.cos(a2) * 55, 8); };
P.derrick = (c) => { poly(c, [[-90, 0], [-20, -420], [20, -420], [90, 0]], null, 8); for (let k = 1; k < 5; k++) { const y = -k * 84, w = 90 - k * 17; seg(c, -w, y, w, y, 6); } seg(c, -90, 0, 20, -420, 5); seg(c, 90, 0, -20, -420, 5); box(c, -130, -20, 260, 30, '#5D5D6B', 4); };
P.gas = (c) => { box(c, -110, -330, 220, 330, '#E7EEF3', 50); box(c, -110, -240, 220, 50, '#4FB3E8', 0, 4); txt(c, 'GAZ', 0, -215, 40, '#FFFFFF'); box(c, -30, -370, 60, 46, '#9AA5B1', 8); };
P.palm = (c) => { poly(c, [[-14, 0], [14, 0], [8, -380], [-8, -380]], '#B9875A', 5); for (const a of [-2.6, -2.0, -1.2, -0.5, 0.1]) { c.save(); c.translate(0, -380); c.rotate(a); ell(c, 90, 0, 100, 30, '#5DBB63', 5); c.restore(); } };
P.diploma = (c) => { box(c, -150, -60, 300, 60, '#FFFFFF', 30); box(c, -20, -64, 40, 68, '#E0453A', 4, 4); };
P.boat = (c, o) => { const tilt = Math.sin((o._t || 0) * 2.2) * 0.05; c.save(); c.rotate(tilt); poly(c, [[-200, -80], [200, -80], [150, 0], [-150, 0]], o.col || '#E8E8E8'); seg(c, -200, -60, 200, -60, 4); c.restore(); };
P.ferry = (c, o) => { const t = o._t || 0, bob = Math.sin(t * 2) * 6; c.save(); c.translate(0, bob); poly(c, [[-420, -140], [420, -140], [360, 0], [-380, 0]], '#FFFFFF'); box(c, -300, -260, 520, 120, '#F4F7FA', 8); for (let k = 0; k < 8; k++) circ(c, -260 + k * 62, -200, 20, '#8FB6E0', 4); box(c, 120, -360, 70, 100, '#E0453A', 6); c.fillStyle = '#2B4C8C'; c.fillRect(-380, -60, 740, 22); c.restore(); };
P.suitcase = (c) => { box(c, -100, -220, 200, 220, '#F2994A', 18); box(c, -40, -260, 80, 44, null, 12, 6); seg(c, -100, -110, 100, -110, 4); };
P.arrowDown = (c, o) => { poly(c, [[-40, -200], [40, -200], [40, -80], [90, -80], [0, 0], [-90, -80], [-40, -80]], o.col || '#E0453A'); };
P.queue = (c, o) => { for (let k = 0; k < (o.n || 5); k++) { c.save(); c.translate(k * 120, 0); c.scale(0.5, 0.5); chibi(c, { look: { skin: 'abcd'[k % 4], shirt: ['#4FB3E8', '#F2994A', '#B07CF2', '#6BCB77', '#F2668B'][k % 5], hair: ['short', 'hijab', 'short', 'afro', 'cap'][k % 5] }, expr: 'neutral', seed: k }, (o._t || 0)); c.restore(); } };
P.heartBig = (c) => heart(c, 0, -90, 80, '#F2668B');
P.globe = (c) => { circ(c, 0, -130, 130, '#7CC4EC'); poly(c, [[-80, -200], [-20, -230], [30, -190], [0, -140], [-60, -130]], '#6BCB77', 4); poly(c, [[20, -100], [90, -120], [100, -60], [40, -40]], '#6BCB77', 4); };

// ---- 2-word captions -------------------------------------------------------------------------
function caption2(c, cap, T) {
  if (!cap) return;
  const f = (T - cap.t0) * FPS, s = f < 4 ? E.lerp(0.7, 1, E.backOut(f / 4, 1.8)) : 1;
  const size0 = 92; c.font = `900 ${size0}px Montserrat`;
  const words = cap.words, gap = size0 * 0.28;
  const ws = words.map(w => c.measureText(w.text).width);
  let tot = ws.reduce((a, b) => a + b, 0) + gap * (words.length - 1);
  const k = Math.min(1, (W * 0.9) / tot); const size = size0 * k; tot *= k;
  c.save(); c.translate(W / 2, cap.y); c.scale(s, s);
  c.font = `900 ${size}px Montserrat`; c.textBaseline = 'middle'; c.textAlign = 'left'; c.lineJoin = 'round';
  let x = -tot / 2;
  words.forEach((w, i) => {
    const ww = ws[i] * k;
    c.fillStyle = 'rgba(40,25,20,0.55)'; c.lineWidth = size * 0.2; c.strokeStyle = 'rgba(40,25,20,0.55)'; c.strokeText(w.text, x + size * 0.04, size * 0.08); c.fillText(w.text, x + size * 0.04, size * 0.08);
    c.lineWidth = size * 0.17; c.strokeStyle = '#2B1D18'; c.strokeText(w.text, x, 0);
    c.fillStyle = w.key ? '#F7CF45' : '#FFFFFF'; c.fillText(w.text, x, 0);
    x += ww + gap * k;
  });
  c.restore();
}
// big screen title (hook / key numbers): white or yellow with brown outline
function ftitle(c, o) {
  const lines = String(o.text).split('\n'), size0 = o.size || 110;
  lines.forEach((ln, i) => {
    let size = size0; c.font = `900 ${size}px Montserrat`; const w = c.measureText(ln).width; if (w > W * 0.9) size *= W * 0.9 / w;
    c.font = `900 ${size}px Montserrat`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    const y = (o.y || 0) + i * size0 * 1.08, x = o.x ?? 0;
    c.lineWidth = size * 0.2; c.strokeStyle = 'rgba(40,25,20,0.5)'; c.strokeText(ln, x + 5, y + 8);
    c.lineWidth = size * 0.17; c.strokeStyle = '#2B1D18'; c.strokeText(ln, x, y);
    c.fillStyle = o.color || '#FFFFFF'; c.fillText(ln, x, y);
  });
}

window.FLAT = { chibi, caption2, ftitle, confetti, flag, HZ };
Object.assign(window.SCENES, S);
Object.assign(window.PROPS, P);
})();
