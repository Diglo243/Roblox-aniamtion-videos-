// Gedankenraum drawing library: rooms, light, props, characters, overlays, captions.
// Everything is drawn on a 1080x1920 canvas as a pure function of time t (seconds).
'use strict';
const W = 1080, H = 1920;

// ---------- math / colour helpers ----------
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const smooth = (t0, t1, t) => { const k = clamp((t - t0) / (t1 - t0)); return k * k * (3 - 2 * k); };
const backOut = k => { const c = 1.9; k = clamp(k) - 1; return 1 + (c + 1) * k * k * k + c * k * k; };
const pop = (t0, t, d = 0.35) => backOut((t - t0) / d);
function hex(c) {
  const m = c.match(/rgb\((\d+),(\d+),(\d+)\)/);
  if (m) return [+m[1], +m[2], +m[3]];
  c = c.replace('#', ''); return [0, 2, 4].map(i => parseInt(c.substr(i, 2), 16));
}
function mix(a, b, k) { const A = hex(a), B = hex(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], k))).join(',')})`; }
const shade = (c, k) => k >= 0 ? mix(c, '#ffffff', k) : mix(c, '#000000', -k);
function rgba(c, a) { const [r, g, b] = hex(c); return `rgba(${r},${g},${b},${a})`; }
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

function rr(ctx, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function glow(ctx, x, y, r, color, a) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(color, a)); g.addColorStop(0.45, rgba(color, a * 0.35)); g.addColorStop(1, rgba(color, 0));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g;
  ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}

// ---------- palette ----------
const C = {
  wallTop: '#211A38', wallMid: '#2E2650', wallBot: '#272044', floor: '#1D1734', floorDark: '#120E22',
  lav: '#8E7CCB', warm: '#FFC46B', accent: '#6B5BB5', wood: '#B8946A', skin: '#EDB896',
  pants: '#24202E', white: '#F4F1FA', text: '#1D1A2A', red: '#E0475B',
};
const PEOPLE = {
  jonas: { top: '#4FA3A5', hair: '#231B2C', style: 'short', skin: '#EDB896' },
  lena: { top: '#E8806A', hair: '#5A3324', style: 'bun', skin: '#F0BE9C' },
};

// ---------- rooms & light ----------
function room(ctx, o = {}) {
  const fy = o.floorY ?? 1440;
  const g = ctx.createLinearGradient(0, 0, 0, fy);
  g.addColorStop(0, C.wallTop); g.addColorStop(0.55, C.wallMid); g.addColorStop(1, C.wallBot);
  ctx.fillStyle = g; ctx.fillRect(-400, -400, W + 800, fy + 400);
  // subtle vertical wallpaper stripes
  ctx.fillStyle = 'rgba(255,255,255,0.022)';
  for (let x = -400; x < W + 400; x += 34) ctx.fillRect(x, -400, 2, fy + 400);
  const f = ctx.createLinearGradient(0, fy, 0, H);
  f.addColorStop(0, C.floor); f.addColorStop(1, C.floorDark);
  ctx.fillStyle = f; ctx.fillRect(-400, fy, W + 800, H - fy + 400);
  ctx.fillStyle = 'rgba(150,130,220,0.18)'; ctx.fillRect(-400, fy - 2, W + 800, 3);
  // violet bounce light on the floor
  const fg = ctx.createRadialGradient(o.floorGlowX ?? W / 2, fy + 40, 0, o.floorGlowX ?? W / 2, fy + 40, 520);
  fg.addColorStop(0, 'rgba(120,100,210,0.30)'); fg.addColorStop(1, 'rgba(120,100,210,0)');
  ctx.save(); ctx.translate(0, fy + 40); ctx.scale(1, 0.25); ctx.translate(0, -(fy + 40));
  ctx.fillStyle = fg; ctx.fillRect(-400, fy - 600, W + 800, 1200); ctx.restore();
}

function dust(ctx, t, o = {}) {
  const r = rng(o.seed ?? 7), n = o.n ?? 46;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const x0 = r() * W, y0 = r() * H, sp = 6 + r() * 14, ph = r() * 6.28, sz = 1.5 + r() * 2.6;
    const x = (x0 + Math.sin(t * 0.3 + ph) * 18 + t * sp * 0.6) % W;
    const y = ((y0 - t * sp) % H + H) % H;
    const a = (0.10 + 0.22 * r()) * (0.6 + 0.4 * Math.sin(t * 1.3 + ph)) * (o.alpha ?? 1);
    ctx.fillStyle = `rgba(255,236,200,${a})`;
    ctx.beginPath(); ctx.arc(x, y, sz, 0, 6.283); ctx.fill();
  }
  ctx.restore();
}

function rays(ctx, x, y, o = {}) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const ang = o.angle ?? 0.5, len = 2400;
  for (const [off, wid, a] of [[-60, 120, 0.07], [60, 200, 0.05], [220, 150, 0.04]]) {
    const dx = Math.sin(ang), dy = Math.cos(ang);
    const px = x + off, py = y;
    const g = ctx.createLinearGradient(px, py, px + dx * len, py + dy * len);
    g.addColorStop(0, `rgba(255,225,170,${a * (o.alpha ?? 1)})`); g.addColorStop(1, 'rgba(255,225,170,0)');
    ctx.fillStyle = g; ctx.beginPath();
    ctx.moveTo(px - wid / 2, py); ctx.lineTo(px + wid / 2, py);
    ctx.lineTo(px + wid / 2 + dx * len + wid, py + dy * len); ctx.lineTo(px - wid / 2 + dx * len, py + dy * len);
    ctx.fill();
  }
  ctx.restore();
}

function vignette(ctx) {
  const g = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.22, W / 2, H * 0.5, H * 0.72);
  g.addColorStop(0, 'rgba(8,5,18,0)'); g.addColorStop(1, 'rgba(8,5,18,0.72)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

// ---------- props ----------
function frameMoon(ctx, x, y, w, h) {
  ctx.fillStyle = '#17122A'; rr(ctx, x - 8, y - 8, w + 16, h + 16, 6); ctx.fill();
  const g = ctx.createLinearGradient(x, y, x, y + h);
  g.addColorStop(0, '#5A4A92'); g.addColorStop(1, '#8676C2');
  ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  ctx.fillStyle = '#D9B26C'; ctx.beginPath(); ctx.arc(x + w * 0.66, y + h * 0.38, h * 0.16, 0, 6.283); ctx.fill();
  ctx.fillStyle = 'rgba(40,30,80,0.35)';
  ctx.beginPath(); ctx.moveTo(x, y + h); ctx.quadraticCurveTo(x + w * 0.35, y + h * 0.62, x + w * 0.7, y + h * 0.8);
  ctx.quadraticCurveTo(x + w * 0.85, y + h * 0.72, x + w, y + h * 0.78); ctx.lineTo(x + w, y + h); ctx.fill();
}

function floorLamp(ctx, x, fy, t, o = {}) {
  const on = o.on ?? 1, flick = 1 + 0.03 * Math.sin(t * 2.3) * on;
  glow(ctx, x, fy - 640, 520 * flick, C.warm, 0.42 * on);
  ctx.strokeStyle = '#1A1528'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x, fy - 600); ctx.lineTo(x, fy); ctx.stroke();
  ctx.fillStyle = '#1A1528'; ctx.beginPath(); ctx.ellipse(x, fy, 46, 9, 0, 0, 6.283); ctx.fill();
  const g = ctx.createLinearGradient(x, fy - 700, x, fy - 600);
  g.addColorStop(0, mix('#8A7650', '#FFE2A0', on)); g.addColorStop(1, mix('#6E5E40', '#F5C66A', on));
  ctx.fillStyle = g; ctx.beginPath();
  ctx.moveTo(x - 34, fy - 700); ctx.lineTo(x + 34, fy - 700); ctx.lineTo(x + 56, fy - 600); ctx.lineTo(x - 56, fy - 600); ctx.fill();
}

function pendant(ctx, x, y, t, o = {}) {
  const s = o.s ?? 1;
  ctx.strokeStyle = '#151021'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, -50); ctx.lineTo(x, y - 30 * s); ctx.stroke();
  // light cone
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createLinearGradient(0, y, 0, y + 900 * s);
  g.addColorStop(0, 'rgba(255,220,160,0.16)'); g.addColorStop(1, 'rgba(255,220,160,0)');
  ctx.fillStyle = g; ctx.beginPath();
  ctx.moveTo(x - 90 * s, y); ctx.lineTo(x + 90 * s, y); ctx.lineTo(x + 520 * s, y + 900 * s); ctx.lineTo(x - 520 * s, y + 900 * s); ctx.fill();
  ctx.restore();
  glow(ctx, x, y + 20, 300 * s, C.warm, 0.35);
  ctx.fillStyle = '#3A3356'; ctx.beginPath(); ctx.ellipse(x, y, 110 * s, 50 * s, 0, Math.PI, 0); ctx.fill();
  ctx.fillStyle = '#FFE9B8'; ctx.beginPath(); ctx.ellipse(x, y, 104 * s, 10 * s, 0, 0, 6.283); ctx.fill();
}

function windowBox(ctx, x, y, w, h, kind, t, o = {}) {
  ctx.fillStyle = '#16112A'; rr(ctx, x - 10, y - 10, w + 20, h + 20, 4); ctx.fill();
  if (kind === 'blinds') {
    const g = ctx.createLinearGradient(x, y, x, y + h);
    g.addColorStop(0, '#FFF0C4'); g.addColorStop(1, '#F2D894');
    ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
    ctx.fillStyle = 'rgba(160,120,60,0.25)';
    for (let yy = y + 8; yy < y + h; yy += 16) ctx.fillRect(x, yy, w, 2);
    glow(ctx, x + w / 2, y + h / 2, Math.max(w, h) * 1.1, C.warm, 0.25);
    return;
  }
  const night = o.night ?? (kind === 'night' ? 1 : 0);
  const g = ctx.createLinearGradient(x, y, x, y + h);
  g.addColorStop(0, mix('#4B3D7A', '#0F0C22', night)); g.addColorStop(1, mix('#F0A878', '#1E1840', night));
  ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  if (kind === 'city' || o.city) {
    const r = rng(3);
    for (let bx = x; bx < x + w; bx += 28 + r() * 20) {
      const bh = h * (0.25 + r() * 0.45), bw = 22 + r() * 18;
      ctx.fillStyle = mix('#3B2F63', '#141028', night); ctx.fillRect(bx, y + h - bh, bw, bh);
      ctx.fillStyle = 'rgba(255,214,150,0.55)';
      for (let wy = y + h - bh + 10; wy < y + h - 8; wy += 16) for (let wx = bx + 5; wx < bx + bw - 5; wx += 9) if (r() < 0.35) ctx.fillRect(wx, wy, 3, 4);
    }
  }
  if (night > 0.1) {
    const r = rng(11); ctx.fillStyle = `rgba(255,255,255,${0.8 * night})`;
    for (let i = 0; i < w * h / 6000; i++) { ctx.beginPath(); ctx.arc(x + r() * w, y + r() * h * 0.6, 1 + r() * 1.4, 0, 6.283); ctx.fill(); }
  }
  ctx.fillStyle = '#16112A'; ctx.fillRect(x + w / 2 - 4, y, 8, h);
}

function sofa(ctx, x, fy, w, o = {}) {
  const c = o.color ?? C.lav, h = 300;
  ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.beginPath(); ctx.ellipse(x, fy + 4, w / 2 + 30, 16, 0, 0, 6.283); ctx.fill();
  ctx.fillStyle = shade(c, -0.18); rr(ctx, x - w / 2 + 30, fy - h, w - 60, 170, 34); ctx.fill(); // back
  ctx.fillStyle = shade(c, -0.05); rr(ctx, x - w / 2 + 20, fy - 150, w - 40, 110, 22); ctx.fill(); // seat
  ctx.fillStyle = shade(c, -0.25); ctx.fillRect(x - w / 2 + 40, fy - 44, w - 80, 30); // base
  for (const s of [-1, 1]) { ctx.fillStyle = shade(c, -0.1); rr(ctx, x + s * (w / 2 - 34) - 40, fy - 210, 80, 200, 36); ctx.fill(); }
  ctx.fillStyle = '#1A1528'; ctx.fillRect(x - w / 2 + 50, fy - 16, 10, 16); ctx.fillRect(x + w / 2 - 60, fy - 16, 10, 16);
  return fy - 150; // seat height
}

function bed(ctx, x, fy, w) {
  ctx.fillStyle = 'rgba(0,0,0,0.25)'; ctx.beginPath(); ctx.ellipse(x, fy + 4, w / 2 + 20, 14, 0, 0, 6.283); ctx.fill();
  ctx.fillStyle = '#3A2F55'; ctx.fillRect(x - w / 2, fy - 380, 16, 380); // headboard post
  ctx.fillStyle = '#4A3E68'; ctx.fillRect(x - w / 2, fy - 150, w, 70);
  ctx.fillStyle = '#ECE8F4'; rr(ctx, x - w / 2 + 10, fy - 210, w - 20, 70, 26); ctx.fill();
  ctx.fillStyle = '#FFFFFF'; rr(ctx, x - w / 2 + 24, fy - 260, 170, 70, 32); ctx.fill();
  const g = ctx.createLinearGradient(0, fy - 260, 0, fy - 140);
  g.addColorStop(0, '#9C8AD8'); g.addColorStop(1, '#7A68BC');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x - w / 2 + 230, fy - 150);
  ctx.quadraticCurveTo(x - w / 2 + 250, fy - 255, x, fy - 250); ctx.quadraticCurveTo(x + w / 2, fy - 240, x + w / 2 - 6, fy - 150); ctx.fill();
  ctx.fillStyle = '#1A1528'; ctx.fillRect(x - w / 2 + 6, fy - 80, 14, 80); ctx.fillRect(x + w / 2 - 20, fy - 80, 14, 80);
  return fy - 210;
}

function shelf(ctx, x, y) {
  ctx.fillStyle = '#1A1528'; ctx.fillRect(x, y, 200, 8);
  [['#C79A78', 34, 46], ['#9AA6A0', 26, 34], ['#8C7CC8', 30, 56], ['#B8C2BA', 24, 40]].forEach(([c, w, h], i) => {
    ctx.fillStyle = c; rr(ctx, x + 12 + i * 48, y - h, w, h, 5); ctx.fill();
  });
}

function wallClock(ctx, x, y, r, t, speed) {
  ctx.fillStyle = '#F4F1FA'; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill();
  ctx.strokeStyle = '#3A3356'; ctx.lineWidth = 5; ctx.stroke();
  const m = t * speed, hr = m / 12;
  ctx.strokeStyle = '#1D1A2A'; ctx.lineCap = 'round';
  for (const [a, l, w] of [[hr, r * 0.5, 6], [m, r * 0.78, 4]]) {
    ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.sin(a) * l, y - Math.cos(a) * l); ctx.stroke();
  }
}

function cup(ctx, x, y, s, t, color = '#F4F1FA') {
  ctx.fillStyle = 'rgba(0,0,0,0.18)'; ctx.beginPath(); ctx.ellipse(x, y + 8 * s, 46 * s, 10 * s, 0, 0, 6.283); ctx.fill();
  ctx.fillStyle = '#EDEAF3'; ctx.beginPath(); ctx.ellipse(x, y, 44 * s, 11 * s, 0, 0, 6.283); ctx.fill();
  ctx.fillStyle = color; ctx.beginPath();
  ctx.moveTo(x - 28 * s, y - 34 * s); ctx.lineTo(x + 28 * s, y - 34 * s); ctx.quadraticCurveTo(x + 26 * s, y, x, y - 2 * s);
  ctx.quadraticCurveTo(x - 26 * s, y, x - 28 * s, y - 34 * s); ctx.fill();
  ctx.strokeStyle = color; ctx.lineWidth = 5 * s; ctx.beginPath(); ctx.arc(x + 30 * s, y - 22 * s, 9 * s, -1.4, 1.4); ctx.stroke();
  ctx.fillStyle = '#3A2418'; ctx.beginPath(); ctx.ellipse(x, y - 34 * s, 28 * s, 6 * s, 0, 0, 6.283); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 3 * s; ctx.lineCap = 'round';
  for (const dx of [-10, 6]) {
    ctx.beginPath();
    for (let k = 0; k <= 12; k++) {
      const yy = y - 44 * s - k * 6 * s, xx = x + dx * s + Math.sin(t * 2 + k * 0.6 + dx) * 6 * s;
      k ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy);
    }
    ctx.globalAlpha = 0.8; ctx.stroke(); ctx.globalAlpha = 1;
  }
}

function phone(ctx, x, y, s, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot ?? 0); ctx.scale(s, s);
  if (o.lit) glow(ctx, 0, 0, 120, '#B9A8FF', 0.45 * o.lit);
  ctx.fillStyle = '#1A1528'; rr(ctx, -22, -40, 44, 80, 8); ctx.fill();
  ctx.fillStyle = mix('#2A2440', '#C9BBFF', o.lit ?? 0); rr(ctx, -18, -35, 36, 70, 5); ctx.fill();
  ctx.restore();
}

function woodTable(ctx, ty) {
  // café table seen from the front, receding toward a vanishing point
  const vx = W / 2, top = ty, wTop = 820;
  const g = ctx.createLinearGradient(0, top, 0, H);
  g.addColorStop(0, '#A88660'); g.addColorStop(1, '#C9A578');
  ctx.fillStyle = g; ctx.beginPath();
  ctx.moveTo(vx - wTop / 2, top); ctx.lineTo(vx + wTop / 2, top); ctx.lineTo(W + 300, H); ctx.lineTo(-300, H); ctx.fill();
  ctx.fillStyle = '#7E6040'; ctx.fillRect(vx - wTop / 2, top - 6, wTop, 8);
  ctx.strokeStyle = 'rgba(90,60,30,0.22)'; ctx.lineWidth = 2;
  for (let i = -4; i <= 4; i++) {
    ctx.beginPath(); ctx.moveTo(vx + i * wTop / 9, top); ctx.lineTo(vx + i * (W + 600) / 9, H); ctx.stroke();
  }
  glow(ctx, vx, top + 160, 520, '#FFD9A0', 0.16);
}

// ---------- characters ----------
function hairBack(ctx, P, hx, hy, rx, ry, face) {
  ctx.fillStyle = P.hair;
  if (P.style === 'bun') {
    ctx.beginPath(); ctx.arc(hx - face * rx * 0.55, hy - ry * 0.85, rx * 0.42, 0, 6.283); ctx.fill();
  }
  if (P.style === 'long') { rr(ctx, hx - rx * 1.08, hy - ry * 0.6, rx * 2.16, ry * 2.1, rx); ctx.fill(); }
}
function hairFront(ctx, P, hx, hy, rx, ry, face) {
  ctx.fillStyle = P.hair; ctx.beginPath();
  if (P.style === 'short') {
    ctx.ellipse(hx - face * rx * 0.08, hy - ry * 0.42, rx * 1.03, ry * 0.62, 0, Math.PI, 0);
    ctx.lineTo(hx + rx * 1.0, hy - ry * 0.2);
    ctx.quadraticCurveTo(hx + face * rx * 0.2, hy - ry * 0.55, hx - rx * 1.02, hy - ry * 0.1);
    ctx.fill();
  } else {
    // swept parting toward the face direction
    ctx.ellipse(hx, hy - ry * 0.3, rx * 1.06, ry * 0.78, 0, Math.PI, 0);
    ctx.quadraticCurveTo(hx + face * rx * 0.1, hy - ry * 0.8, hx - face * rx * 1.0, hy + ry * 0.1);
    ctx.fill();
    if (P.style === 'bun') { ctx.fillRect(hx - face * rx * 1.06 - (face > 0 ? 0 : -rx * 0.0), hy - ry * 0.35, face * rx * 0.18, ry * 0.7); }
  }
}
function head(ctx, P, hx, hy, rx, ry, face, alpha = 1) {
  hairBack(ctx, P, hx, hy, rx, ry, face);
  const g = ctx.createLinearGradient(hx - rx, hy - ry, hx + rx, hy + ry);
  g.addColorStop(0, shade(P.skin, 0.08)); g.addColorStop(1, shade(P.skin, -0.1));
  ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(hx, hy, rx, ry, 0, 0, 6.283); ctx.fill();
  hairFront(ctx, P, hx, hy, rx, ry, face);
}
function topColor(P, o) { return o.tint ? mix(P.top, '#E2483E', o.tint) : P.top; }
function torsoGrad(ctx, P, o, x0, y0, x1, y1) {
  const c = topColor(P, o), g = ctx.createLinearGradient(x0, y0, x1, y1);
  g.addColorStop(0, shade(c, 0.14)); g.addColorStop(1, shade(c, -0.12)); return g;
}
function arm(ctx, P, o, sx, sy, ex, ey, wdt) {
  ctx.strokeStyle = shade(topColor(P, o), -0.06); ctx.lineWidth = wdt; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(ex, ey); ctx.stroke();
  ctx.fillStyle = P.skin; ctx.beginPath(); ctx.arc(ex, ey, wdt * 0.48, 0, 6.283); ctx.fill();
}

// Standing person. x = centre, fy = floor y, o.face = 1 (looks right) / -1, o.reach 0..1 (front arm)
function standing(ctx, P, x, fy, t, o = {}) {
  const s = o.s ?? 1, face = o.face ?? 1, br = Math.sin(t * 2.1 + (o.ph ?? 0)) * 3;
  ctx.save(); ctx.translate(x, fy); ctx.scale(s, s); ctx.globalAlpha *= o.alpha ?? 1;
  ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.beginPath(); ctx.ellipse(0, 0, 70, 12, 0, 0, 6.283); ctx.fill();
  ctx.fillStyle = C.pants;
  for (const dx of [-28, 28]) { rr(ctx, dx - 19, -440, 38, 432, 18); ctx.fill(); }
  ctx.fillStyle = '#16131D'; for (const dx of [-28, 28]) { ctx.beginPath(); ctx.ellipse(dx + face * 8, -6, 28, 10, 0, 0, 6.283); ctx.fill(); }
  const sh = o.shrug ? -14 * o.shrug : 0;
  ctx.translate(0, br);
  // back arm
  const wd = 44, shY = -690 + sh;
  arm(ctx, P, o, -face * 74, shY + 20, -face * 86, -380, wd);
  // torso
  ctx.fillStyle = torsoGrad(ctx, P, o, -90, -720, 90, -400);
  ctx.beginPath(); ctx.moveTo(-92, shY + 40); ctx.quadraticCurveTo(-92, shY - 10, -50, shY - 12);
  ctx.lineTo(50, shY - 12); ctx.quadraticCurveTo(92, shY - 10, 92, shY + 40); ctx.lineTo(80, -410); ctx.lineTo(-80, -410); ctx.closePath(); ctx.fill();
  ctx.fillStyle = shade(P.skin, -0.12); ctx.fillRect(-16, shY - 48, 32, 40);
  head(ctx, P, face * 4, shY - 110, 56, 70, face);
  // front arm: rotates from hanging to reaching forward
  const r = o.reach ?? 0, chest = o.chest ?? 0;
  let ex = face * (86 + 200 * r), ey = -380 - 250 * r;
  if (chest) { ex = lerp(ex, face * 10, chest); ey = lerp(ey, shY + 100, chest); }
  arm(ctx, P, o, face * 74, shY + 20, ex, ey, wd);
  ctx.restore();
  return { headX: x + face * 4 * s, headY: fy + (shY - 110 + br) * s, chestX: x, chestY: fy + (shY + 110) * s, handX: x + ex * s, handY: fy + (ey + br) * s };
}

// Seated person seen from the front (sofa / bed edge). seatY = top of the seat cushion.
function seated(ctx, P, x, seatY, fy, t, o = {}) {
  const s = o.s ?? 1, face = o.face ?? 1, br = Math.sin(t * (o.breathSpeed ?? 2.1) + (o.ph ?? 0)) * (o.breath ?? 3);
  ctx.save(); ctx.translate(x, seatY); ctx.scale(s, s); ctx.globalAlpha *= o.alpha ?? 1;
  const legH = (fy - seatY) / s;
  // legs in side view (thigh toward the face direction, shin down to the floor)
  for (const [off, col] of [[-22, '#1C1925'], [0, C.pants]]) {
    ctx.fillStyle = col;
    rr(ctx, Math.min(-50, face * 150) + face * off, -30 + off * 0.3, 200, 56, 26); ctx.fill();
    rr(ctx, face * 150 - 21 + face * off, -10 + off * 0.3, 42, legH + 4, 18); ctx.fill();
    ctx.fillStyle = '#16131D'; ctx.beginPath(); ctx.ellipse(face * 168 + face * off, legH - 6, 32, 10, 0, 0, 6.283); ctx.fill();
  }
  ctx.translate(0, br);
  const shY = -300, wd = 42;
  ctx.fillStyle = torsoGrad(ctx, P, o, -90, shY, 90, 0);
  ctx.beginPath(); ctx.moveTo(-88, shY + 40); ctx.quadraticCurveTo(-88, shY - 10, -48, shY - 12);
  ctx.lineTo(48, shY - 12); ctx.quadraticCurveTo(88, shY - 10, 88, shY + 40); ctx.lineTo(78, 6); ctx.lineTo(-78, 6); ctx.closePath(); ctx.fill();
  ctx.fillStyle = shade(P.skin, -0.12); ctx.fillRect(-16, shY - 48, 32, 40);
  head(ctx, P, face * 4, shY - 110, 54, 68, face);
  const chest = o.chest ?? 0, hold = o.hold ?? 0;
  // left/right arms resting on lap, optionally hand on chest or holding a phone
  for (const sd of [-1, 1]) {
    let ex = sd * 46 + face * 70, ey = -16;
    if (sd === face && chest) { ex = lerp(ex, -sd * 10, chest); ey = lerp(ey, shY + 110, chest); }
    if (hold) { ex = lerp(ex, sd * 26, hold); ey = lerp(ey, shY + 150, hold); }
    arm(ctx, P, o, sd * 72, shY + 24, ex, ey, wd);
  }
  if (hold) phone(ctx, 0, shY + 130, 1.1, { lit: o.phoneLit ?? 1 });
  ctx.restore();
  return { headX: x, headY: seatY + (shY - 110 + br) * s, chestX: x, chestY: seatY + (shY + 100) * s };
}

// Bust behind the café table, facing camera. ty = table top edge.
function bust(ctx, P, x, ty, t, o = {}) {
  const s = o.s ?? 1, br = Math.sin(t * 2 + (o.ph ?? 0)) * 3;
  ctx.save(); ctx.translate(x, ty + (o.dy ?? 0)); ctx.scale(s, s);
  ctx.translate(0, br);
  const shY = -330;
  ctx.fillStyle = torsoGrad(ctx, P, o, -150, shY, 150, 60);
  ctx.beginPath(); ctx.moveTo(-160, shY + 70); ctx.quadraticCurveTo(-160, shY - 10, -80, shY - 16);
  ctx.lineTo(80, shY - 16); ctx.quadraticCurveTo(160, shY - 10, 160, shY + 70); ctx.lineTo(150, 80); ctx.lineTo(-150, 80); ctx.closePath(); ctx.fill();
  // upper arms down the sides
  for (const sd of [-1, 1]) arm(ctx, P, o, sd * 150, shY + 60, sd * 162, -20, 58);
  ctx.fillStyle = shade(P.skin, -0.12); ctx.fillRect(-22, shY - 60, 44, 50);
  head(ctx, P, 0, shY - 150, 76, 94, o.face ?? 1);
  ctx.restore();
  return { chestX: x, chestY: ty + (shY + 130 + br) * s + (o.dy ?? 0), headY: ty + (shY - 150) * s + (o.dy ?? 0) };
}
function bustHands(ctx, P, x, ty, o = {}) {
  const s = o.s ?? 1;
  for (const sd of [-1, 1]) {
    const hx = x + sd * 150 * s, hy = ty + 46 * s + (o.dy ?? 0) * 0.3;
    ctx.fillStyle = shade(topColor(P, o), -0.06); rr(ctx, hx - 30 * s, ty - 4 * s + (o.dy ?? 0) * 0.3, 60 * s, 46 * s, 24 * s); ctx.fill();
    ctx.fillStyle = P.skin; ctx.beginPath(); ctx.arc(hx - sd * 20 * s, hy, 22 * s, 0, 6.283); ctx.fill();
  }
}

// ---------- overlays ----------
let FONT = 'Inter';
function bubble(ctx, x, y, text, k, o = {}) {
  if (k <= 0) return;
  const fs = o.fs ?? 34;
  ctx.save(); ctx.font = `700 ${fs}px ${FONT}`;
  const tw = ctx.measureText(text).width, w = tw + fs * 1.3, h = fs * 2;
  const sc = clamp(backOut(k), 0, 1.2) * (o.scale ?? 1);
  ctx.translate(x, y); ctx.scale(sc, sc); ctx.globalAlpha *= clamp(k * 2) * (o.alpha ?? 1);
  ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
  ctx.fillStyle = o.bg ?? '#FBFAFE'; rr(ctx, -w / 2, -h, w, h, 14); ctx.fill();
  ctx.beginPath(); const tx = o.tailX ?? 0; ctx.moveTo(tx - 14, -2); ctx.lineTo(tx + 14, -2); ctx.lineTo(tx, 20); ctx.fill();
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = o.color ?? C.text; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(text, 0, -h / 2 + 1);
  if (o.strike) {
    ctx.strokeStyle = C.red; ctx.lineWidth = 5; ctx.beginPath();
    ctx.moveTo(-tw / 2 - 6, -h / 2); ctx.lineTo(-tw / 2 - 6 + (tw + 12) * clamp(o.strike), -h / 2); ctx.stroke();
  }
  ctx.restore();
}

function label(ctx, text, tx, ty, ax, ay, k, o = {}) {
  if (k <= 0) return;
  ctx.save(); ctx.globalAlpha *= clamp(k * 1.6);
  ctx.font = `700 ${o.fs ?? 32}px ${FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 10;
  ctx.fillStyle = '#FFFFFF'; ctx.fillText(text, tx, ty);
  ctx.shadowColor = 'transparent';
  if (ax != null) {
    const sx = tx + (o.fromDx ?? 0), sy = ty + 26, kk = clamp((k - 0.2) / 0.8);
    const mx = lerp(sx, ax, 0.15) + (o.bend ?? 30), my = lerp(sy, ay, 0.5);
    ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx, sy);
    const steps = 24; for (let i = 1; i <= steps * kk; i++) {
      const u = i / steps, px = (1 - u) * (1 - u) * sx + 2 * (1 - u) * u * mx + u * u * ax, py = (1 - u) * (1 - u) * sy + 2 * (1 - u) * u * my + u * u * ay;
      ctx.lineTo(px, py);
    }
    ctx.stroke();
    if (kk >= 1) {
      const a = Math.atan2(ay - my, ax - mx);
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ax - 18 * Math.cos(a - 0.45), ay - 18 * Math.sin(a - 0.45));
      ctx.moveTo(ax, ay); ctx.lineTo(ax - 18 * Math.cos(a + 0.45), ay - 18 * Math.sin(a + 0.45)); ctx.stroke();
    }
  }
  ctx.restore();
}

function paperTag(ctx, x, y, text, rot, k) {
  if (k <= 0) return;
  ctx.save(); ctx.translate(x, y - (1 - clamp(k)) * 60); ctx.rotate(rot); ctx.globalAlpha *= clamp(k * 2);
  ctx.font = `700 34px ${FONT}`; const w = ctx.measureText(text).width + 44, h = 64;
  ctx.shadowColor = 'rgba(60,30,10,0.35)'; ctx.shadowBlur = 12; ctx.shadowOffsetY = 6;
  ctx.fillStyle = '#F6DCDC'; rr(ctx, -w / 2, -h / 2, w, h, 6); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.strokeStyle = '#E6B4B4'; ctx.lineWidth = 2; ctx.stroke();
  ctx.fillStyle = '#C23F4A'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(text, 0, 2);
  ctx.restore();
}

function link(ctx, x1, y1, x2, y2, t, k, tension = 0) {
  if (k <= 0) return;
  ctx.save(); ctx.globalAlpha *= clamp(k);
  const col = mix('#A794FF', '#FF5A6A', clamp(tension));
  ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.setLineDash([10, 9]); ctx.lineDashOffset = -t * 30;
  ctx.shadowColor = col; ctx.shadowBlur = 12;
  ctx.beginPath();
  const n = 30, amp = 4 + 10 * tension;
  for (let i = 0; i <= n * clamp(k); i++) {
    const u = i / n, x = lerp(x1, x2, u), y = lerp(y1, y2, u) + Math.sin(u * Math.PI) * Math.sin(t * 9 + u * 12) * amp * Math.sin(u * Math.PI);
    i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
  }
  ctx.stroke(); ctx.restore();
}

function bolts(ctx, x, y, t, k, s = 1) {
  if (k <= 0) return;
  ctx.save(); ctx.globalAlpha *= clamp(k) * (0.75 + 0.25 * Math.sin(t * 18));
  ctx.strokeStyle = C.red; ctx.lineWidth = 5 * s; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  for (const [dx, dy, r] of [[-60, -10, -0.5], [50, -30, 0.4], [70, 20, 0.9]]) {
    ctx.save(); ctx.translate(x + dx * s, y + dy * s + Math.sin(t * 7 + dx) * 3); ctx.rotate(r);
    ctx.beginPath(); ctx.moveTo(-12 * s, -18 * s); ctx.lineTo(8 * s, -6 * s); ctx.lineTo(-8 * s, 4 * s); ctx.lineTo(12 * s, 18 * s); ctx.stroke();
    ctx.restore();
  }
  ctx.restore();
}

function chestLight(ctx, x, y, t, k, labelText, ly) {
  if (k <= 0) return;
  const p = 0.85 + 0.15 * Math.sin(t * 3);
  glow(ctx, x, y, 140 * p, '#C9BBFF', 0.7 * clamp(k));
  glow(ctx, x, y, 40, '#FFFFFF', 0.9 * clamp(k));
  ctx.save(); ctx.globalAlpha *= clamp(k);
  const kk = clamp((k - 0.3) / 0.7);
  ctx.strokeStyle = 'rgba(255,255,255,0.85)'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(x, y + 20); ctx.lineTo(x, lerp(y + 20, ly - 40, kk)); ctx.stroke();
  if (kk > 0.9) {
    ctx.font = `700 30px ${FONT}`; ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'center';
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 8;
    labelText.split('\n').forEach((ln, i) => ctx.fillText(ln, x, ly + i * 38));
  }
  ctx.restore();
}

function problemBox(ctx, x, fy, k, t) {
  if (k <= 0) return;
  const s = clamp(backOut(k), 0, 1.1);
  ctx.save(); ctx.translate(x, fy); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(0,0,0,0.3)'; ctx.beginPath(); ctx.ellipse(0, 0, 130, 16, 0, 0, 6.283); ctx.fill();
  ctx.fillStyle = '#5B4D8A'; rr(ctx, -130, -210, 260, 210, 14); ctx.fill();
  ctx.fillStyle = '#4A3E74'; ctx.fillRect(-130, -210, 260, 40);
  ctx.fillStyle = '#F6DCDC'; rr(ctx, -112, -120, 224, 56, 6); ctx.fill();
  ctx.font = `800 28px ${FONT}`; ctx.fillStyle = '#C23F4A'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('Das Problem', 0, -91);
  ctx.restore();
}

// ---------- captions (word by word, keyword highlight) ----------
function captions(ctx, t, data) {
  const { words, chunks } = data;
  let ci = -1;
  for (let i = 0; i < chunks.length; i++) if (words[chunks[i][0]].s - 0.05 <= t) ci = i;
  if (ci < 0) return;
  const ch = chunks[ci];
  // hide the chunk shortly after the end of the voice-over
  const lastEnd = words[ch[ch.length - 1]].e;
  if (ci === chunks.length - 1 && t > lastEnd + 1.2) return;
  const fs = 64, lh = 80, maxW = 900, y0 = 250;
  ctx.save(); ctx.font = `800 ${fs}px ${FONT}`; ctx.textBaseline = 'middle';
  const space = ctx.measureText(' ').width;
  const lines = [[]]; let lw = 0;
  for (const k of ch) {
    const w = ctx.measureText(words[k].w).width;
    if (lw > 0 && lw + space + w > maxW) { lines.push([]); lw = 0; }
    lines[lines.length - 1].push({ k, w }); lw += (lw ? space : 0) + w;
  }
  lines.forEach((ln, li) => {
    const tot = ln.reduce((a, b) => a + b.w, 0) + space * (ln.length - 1);
    let x = W / 2 - tot / 2; const y = y0 + li * lh;
    for (const { k, w } of ln) {
      const wd = words[k], a = clamp((t - wd.s + 0.06) / 0.16);
      if (a > 0) {
        if (wd.key) {
          const hk = smooth(wd.s, wd.s + 0.22, t);
          ctx.fillStyle = rgba(C.accent, 0.95); rr(ctx, x - 12, y - fs * 0.62, (w + 24) * hk, fs * 1.24, 10); ctx.fill();
        }
        ctx.save(); ctx.globalAlpha = a;
        if (a < 1) ctx.filter = `blur(${(1 - a) * 6}px)`;
        ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 3;
        ctx.fillStyle = '#FFFFFF'; ctx.fillText(wd.w, x, y + (1 - a) * 8);
        ctx.restore();
      }
      x += w + space;
    }
  });
  ctx.restore();
}

if (typeof module !== 'undefined') module.exports = {};
