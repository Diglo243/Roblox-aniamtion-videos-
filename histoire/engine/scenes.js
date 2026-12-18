// Illustrated 2D backgrounds, drawn in parallax layers.  layer(depth, fn): depth 0 = sky (barely moves), 1 = ground plane.
'use strict';

function sky(ctx, top, bot, extra = 0) { ctx.fillStyle = vgrad(ctx, -200, 1300 + extra, [[0, top], [1, bot]]); ctx.fillRect(-600, -600, W + 1200, H + 1200); }
function sun(ctx, x, y, r, c = '#fff6d8', glow = 'rgba(255,240,200,0.35)') { const g = ctx.createRadialGradient(x, y, r * 0.5, x, y, r * 4); g.addColorStop(0, glow); g.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = g; ctx.fillRect(x - r * 4, y - r * 4, r * 8, r * 8); circle(ctx, x, y, r, c, 0); }
function stars(ctx, n, seed, t) { const R = rng(seed); for (let i = 0; i < n; i++) { const x = R() * (W + 400) - 200, y = R() * 900 - 200, a = 0.4 + 0.6 * Math.abs(Math.sin(t * (0.5 + R()) + i)); ctx.fillStyle = `rgba(255,255,240,${a})`; ctx.fillRect(x, y, 3, 3); } }
function hills(ctx, y, amp, col, seed, lw = 5) { ctx.beginPath(); ctx.moveTo(-600, H + 600); ctx.lineTo(-600, y); for (let x = -600; x <= W + 600; x += 40) ctx.lineTo(x, y - amp * (0.5 + 0.5 * noise1(x / 260, seed))); ctx.lineTo(W + 600, H + 600); ctx.closePath(); fillStroke(ctx, col, lw); }
function clouds(ctx, t, seed, col = 'rgba(255,255,255,0.85)', y0 = 260) { const R = rng(seed); for (let i = 0; i < 5; i++) { const x = ((R() * 1800 + t * (8 + R() * 10)) % 1900) - 400, y = y0 + R() * 300, s = 0.7 + R() * 0.8; ctx.fillStyle = col; for (const [dx, dy, r] of [[0, 0, 50], [50, -20, 60], [110, 0, 48], [55, 18, 55]]) { ctx.beginPath(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, Math.PI * 2); ctx.fill(); } } }
function ground(ctx, y, col, lw = 5) { ctx.beginPath(); ctx.rect(-700, y, W + 1400, H + 800); fillStroke(ctx, col, 0); ctx.beginPath(); ctx.moveTo(-700, y); ctx.lineTo(W + 700, y); fillStroke(ctx, null, lw); }

// ---- buildings ----
function khata(ctx, x, y, s = 1, o = {}) { // Ukrainian whitewashed hut with thatched roof
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -170, -190, 340, 190, 6); fillStroke(ctx, o.wall || '#f1ece0');
  ctx.fillStyle = 'rgba(120,100,80,0.12)'; ctx.fillRect(-170, -40, 340, 40);
  poly(ctx, [[-215, -170], [0, -330], [215, -170]], o.roof || '#c79a4a');
  ctx.strokeStyle = shade(o.roof || '#c79a4a', -0.25); ctx.lineWidth = 3; for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(i * 15, -318 + Math.abs(i) * 2); ctx.lineTo(i * 34, -176); ctx.stroke(); }
  rr(ctx, -120, -140, 70, 70, 4); fillStroke(ctx, o.lit ? '#ffd76a' : '#7fa7c8'); ctx.beginPath(); ctx.moveTo(-85, -140); ctx.lineTo(-85, -70); ctx.moveTo(-120, -105); ctx.lineTo(-50, -105); fillStroke(ctx, null, 4);
  rr(ctx, 40, -150, 80, 150, 4); fillStroke(ctx, o.door || '#6b4b2b'); circle(ctx, 104, -74, 5, '#d9b44a', 3);
  ctx.restore();
}
function izba(ctx, x, y, s = 1, o = {}) { // log house
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -160, -200, 320, 200, 4); fillStroke(ctx, o.wall || '#8a5f3a');
  ctx.strokeStyle = shade(o.wall || '#8a5f3a', -0.3); ctx.lineWidth = 3; for (let yy = -180; yy < 0; yy += 22) { ctx.beginPath(); ctx.moveTo(-160, yy); ctx.lineTo(160, yy); ctx.stroke(); }
  poly(ctx, [[-190, -190], [0, -320], [190, -190]], o.roof || '#5d4a3a');
  rr(ctx, -50, -150, 100, 80, 4); fillStroke(ctx, o.lit ? '#ffd76a' : '#87a9c4'); ctx.restore();
}
function facade(ctx, x, y, w, h, o = {}) { // Moscow 1930s apartment block
  const c = o.col || '#c9a27a';
  rr(ctx, x, y - h, w, h, 2); fillStroke(ctx, c);
  ctx.fillStyle = shade(c, -0.12); ctx.fillRect(x + 3, y - h + 3, w - 6, 26);
  const cols = Math.max(2, Math.floor(w / 70)), rows = Math.max(2, Math.floor((h - 60) / 90));
  const R = rng(o.seed || 1);
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const wx = x + 18 + i * (w - 36) / cols + 8, wy = y - h + 50 + j * 90, ww = (w - 36) / cols - 16, wh = 56;
    const lit = o.night ? R() < (o.litRatio || 0.35) : false;
    rr(ctx, wx, wy, ww, wh, 3); fillStroke(ctx, o.night ? (lit ? '#ffd56b' : '#2b3550') : '#8fb1cc', 4);
    if (!o.night) { ctx.beginPath(); ctx.moveTo(wx + ww / 2, wy); ctx.lineTo(wx + ww / 2, wy + wh); fillStroke(ctx, null, 3); }
    if (lit && o.flicker !== undefined && i * rows + j === o.flicker) { /* reserved */ }
  }
}
function kremlinTower(ctx, x, y, s = 1, o = {}) { // Spasskaya-style tower silhouette with red star
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const c = o.col || '#b6473a';
  rr(ctx, -90, -380, 180, 380, 2); fillStroke(ctx, c);
  rr(ctx, -70, -520, 140, 150, 2); fillStroke(ctx, shade(c, 0.05));
  rr(ctx, -54, -610, 108, 100, 2); fillStroke(ctx, shade(c, 0.1));
  circle(ctx, 0, -560, 36, '#f4efe2', 5); ctx.beginPath(); ctx.moveTo(0, -560); ctx.lineTo(0, -586); ctx.moveTo(0, -560); ctx.lineTo(18, -556); fillStroke(ctx, null, 4);
  poly(ctx, [[-54, -610], [0, -800], [54, -610]], '#3f6b4c');
  star(ctx, 0, -840, 40, '#e0262b', INK, 5);
  ctx.fillStyle = shade(c, -0.25); for (let i = -2; i <= 2; i++) ctx.fillRect(i * 34 - 8, -380, 16, -22);
  ctx.restore();
}
function kremlinWall(ctx, y, h = 160, col = '#b6473a') {
  ctx.beginPath(); ctx.rect(-600, y - h, W + 1200, h); fillStroke(ctx, col, 5);
  for (let x = -600; x < W + 600; x += 60) poly(ctx, [[x + 8, y - h], [x + 8, y - h - 40], [x + 20, y - h - 30], [x + 32, y - h - 40], [x + 32, y - h]], col, 4);
}
function lampPost(ctx, x, y, on = true, t = 0) {
  limb(ctx, [[x, y], [x, y - 520]], 14, '#2d2b2a', 4); limb(ctx, [[x, y - 520], [x + 60, y - 540]], 10, '#2d2b2a', 4);
  if (on) { const g = ctx.createRadialGradient(x + 66, y - 520, 10, x + 66, y - 400, 420); g.addColorStop(0, 'rgba(255,214,120,0.55)'); g.addColorStop(1, 'rgba(255,214,120,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x + 50, y - 520); ctx.lineTo(x - 160, y); ctx.lineTo(x + 300, y); ctx.lineTo(x + 82, y - 520); ctx.fill(); }
  rr(ctx, x + 46, y - 532, 40, 28, 6); fillStroke(ctx, on ? '#ffe39a' : '#6b6b6b', 4);
}

// ---- interiors ----
function wallpaper(ctx, col, pat, y1 = 1500) { ctx.fillStyle = col; ctx.fillRect(-600, -600, W + 1200, y1 + 600); if (pat) { ctx.fillStyle = pat; for (let x = -600; x < W + 600; x += 90) for (let y = -600; y < y1; y += 90) { ctx.beginPath(); ctx.arc(x + ((y / 90) % 2) * 45, y, 7, 0, Math.PI * 2); ctx.fill(); } } }
function floorBoards(ctx, y, col = '#8a5d3b') { ctx.beginPath(); ctx.rect(-700, y, W + 1400, H + 800); fillStroke(ctx, col, 0); ctx.strokeStyle = shade(col, -0.25); ctx.lineWidth = 4; for (let k = 0; k < 14; k++) { const yy = y + Math.pow(k / 13, 1.6) * 700; ctx.beginPath(); ctx.moveTo(-700, yy); ctx.lineTo(W + 700, yy); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(-700, y); ctx.lineTo(W + 700, y); fillStroke(ctx, null, 6); }
function windowFrame(ctx, x, y, w, h, o = {}) {
  rr(ctx, x - 14, y - 14, w + 28, h + 28, 6); fillStroke(ctx, o.frame || '#e9e2d0');
  ctx.save(); rr(ctx, x, y, w, h, 2); ctx.clip();
  if (o.night) { ctx.fillStyle = vgrad(ctx, y, y + h, [[0, '#121a33'], [1, '#2a3558']]); ctx.fillRect(x, y, w, h); circle(ctx, x + w * 0.72, y + h * 0.28, 26, '#f4f0dd', 0); stars(ctx, 30, 9, o.t || 0); if (o.city) { ctx.fillStyle = '#0c1226'; for (let i = 0; i < 6; i++) ctx.fillRect(x + i * w / 6, y + h * (0.55 + 0.2 * hash(i)), w / 6 - 4, h); } }
  else { ctx.fillStyle = vgrad(ctx, y, y + h, [[0, '#a9d1ec'], [1, '#e8f2f6']]); ctx.fillRect(x, y, w, h); }
  if (o.lightSweep !== undefined) { const lx = x + w * o.lightSweep; const g = ctx.createRadialGradient(lx, y + h * 0.7, 5, lx, y + h * 0.7, w * 0.5); g.addColorStop(0, 'rgba(255,240,180,0.95)'); g.addColorStop(1, 'rgba(255,240,180,0)'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h); }
  ctx.restore();
  rr(ctx, x, y, w, h, 2); fillStroke(ctx, null, 6); ctx.beginPath(); ctx.moveTo(x + w / 2, y); ctx.lineTo(x + w / 2, y + h); ctx.moveTo(x, y + h * 0.45); ctx.lineTo(x + w, y + h * 0.45); fillStroke(ctx, o.frame || '#e9e2d0', 12); ctx.beginPath(); ctx.moveTo(x + w / 2, y); ctx.lineTo(x + w / 2, y + h); fillStroke(ctx, null, 3);
}
function door(ctx, x, y, w = 220, h = 460, o = {}) {
  rr(ctx, x - 16, y - h - 16, w + 32, h + 16, 4); fillStroke(ctx, o.frame || '#5b3d25');
  const open = o.open || 0;
  if (open > 0) { ctx.fillStyle = o.inside || '#1a1412'; ctx.fillRect(x, y - h, w, h); }
  ctx.save(); ctx.translate(x, y - h); ctx.scale(1 - open * 0.85, 1);
  rr(ctx, 0, 0, w, h, 4); fillStroke(ctx, o.col || '#7a5230'); rr(ctx, 24, 30, w - 48, h * 0.38, 4); fillStroke(ctx, shade(o.col || '#7a5230', -0.12), 4); rr(ctx, 24, h * 0.5, w - 48, h * 0.42, 4); fillStroke(ctx, shade(o.col || '#7a5230', -0.12), 4);
  circle(ctx, w - 30, h * 0.52, 11, '#d9b44a', 4); ctx.restore();
}
function portraitFrame(ctx, x, y, w, h, look, o = {}) {
  rr(ctx, x - w / 2 - 18, y - h / 2 - 18, w + 36, h + 36, 6); fillStroke(ctx, o.frame || '#c9a043');
  ctx.save(); rr(ctx, x - w / 2, y - h / 2, w, h, 2); ctx.clip(); ctx.fillStyle = o.bg || '#6b2a26'; ctx.fillRect(x - w / 2, y - h / 2, w, h);
  if (o.gray) ctx.filter = 'grayscale(1)';
  if (look) drawChar(ctx, look, { x, y: y + h * 1.06, s: w / 300, face: o.face || 'stern', t: o.t || 0, action: 'idle', noShadow: true, blink: 0 });
  ctx.filter = 'none'; ctx.restore(); rr(ctx, x - w / 2, y - h / 2, w, h, 2); fillStroke(ctx, null, 6);
  if (o.ribbon) { ctx.beginPath(); ctx.moveTo(x + w / 2 - 70, y - h / 2 - 18); ctx.lineTo(x + w / 2 + 18, y - h / 2 + 70); ctx.lineWidth = 34; ctx.strokeStyle = '#111'; ctx.stroke(); }
}
function desk(ctx, x, y, w, o = {}) { rr(ctx, x - w / 2, y, w, 34, 4); fillStroke(ctx, o.col || '#6b4325'); rr(ctx, x - w / 2 + 20, y + 34, w - 40, 340, 4); fillStroke(ctx, shade(o.col || '#6b4325', -0.15)); for (let i = 0; i < 3; i++) { rr(ctx, x + w / 2 - 200, y + 60 + i * 96, 150, 80, 4); fillStroke(ctx, shade(o.col || '#6b4325', -0.05), 4); circle(ctx, x + w / 2 - 125, y + 100 + i * 96, 7, '#d9b44a', 3); } }
function deskLamp(ctx, x, y, on = true) {
  if (on) { const g = ctx.createRadialGradient(x + 60, y - 120, 10, x + 60, y + 50, 380); g.addColorStop(0, 'rgba(255,230,150,0.55)'); g.addColorStop(1, 'rgba(255,230,150,0)'); ctx.fillStyle = g; ctx.fillRect(x - 400, y - 300, 900, 500); }
  ellipse(ctx, x, y, 50, 14, '#2c4a35', 5); limb(ctx, [[x, y], [x + 10, y - 160], [x + 60, y - 190]], 10, '#2c4a35', 4); poly(ctx, [[x + 20, y - 210], [x + 120, y - 170], [x + 80, y - 120], [x + 10, y - 170]], '#2f6b45');
}
function fileStack(ctx, x, y, n, o = {}) { for (let i = 0; i < n; i++) { rr(ctx, x - 90 + Math.sin(i * 3.1) * 8, y - (i + 1) * 22, 180, 24, 3); fillStroke(ctx, i % 2 ? '#d9c79c' : '#cbb78a', 4); } }
function stove(ctx, x, y) { rr(ctx, x - 80, y - 170, 160, 170, 6); fillStroke(ctx, '#e8e6df'); for (const dx of [-36, 36]) circle(ctx, x + dx, y - 170, 0.1, null, 0); for (const dx of [-36, 36]) ellipse(ctx, x + dx, y - 172, 28, 8, '#333', 4); rr(ctx, x - 60, y - 130, 120, 80, 6); fillStroke(ctx, '#d6d2c6', 4); }
function pot(ctx, x, y, col = '#8a8f96', steam = 0, t = 0) { rr(ctx, x - 40, y - 56, 80, 56, 10); fillStroke(ctx, col); rr(ctx, x - 48, y - 62, 96, 12, 6); fillStroke(ctx, shade(col, -0.15), 4); if (steam) for (let i = 0; i < 3; i++) { const ph = (t * 0.6 + i / 3) % 1; ctx.strokeStyle = `rgba(255,255,255,${0.6 * (1 - ph)})`; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(x - 20 + i * 20, y - 70 - ph * 80); ctx.quadraticCurveTo(x - 6 + i * 20 + Math.sin(t * 3 + i) * 12, y - 100 - ph * 80, x - 20 + i * 20, y - 130 - ph * 80); ctx.stroke(); } }
function laundry(ctx, y, t) { ctx.beginPath(); ctx.moveTo(-100, y); ctx.quadraticCurveTo(540, y + 60, 1180, y); fillStroke(ctx, null, 4); const cols = ['#e8e2d2', '#9fb7d1', '#d98c7f', '#efe3b3', '#b7c4a2']; for (let i = 0; i < 6; i++) { const x = 60 + i * 170, yy = y + 30 * Math.sin(Math.PI * (x + 100) / 1280) * 1.9 - 8; ctx.save(); ctx.translate(x, yy); ctx.rotate(Math.sin(t * 2 + i) * 0.05); rr(ctx, -50, 0, 100, 110 + (i % 3) * 20, 4); fillStroke(ctx, cols[i % 5], 4); ctx.restore(); } }
function bed(ctx, x, y, o = {}) { rr(ctx, x - 230, y - 130, 460, 130, 10); fillStroke(ctx, '#8a5d3b'); rr(ctx, x - 230, y - 260, 40, 260, 8); fillStroke(ctx, '#7a4f30'); rr(ctx, x - 200, y - 170, 420, 60, 20); fillStroke(ctx, o.sheet || '#e6e0d2'); ellipse(ctx, x - 140, y - 178, 60, 26, '#f4f0e6'); }

function barbedFence(ctx, y, h, t) {
  for (let x = -600; x < W + 600; x += 220) limb(ctx, [[x, y], [x, y - h]], 16, '#5a4632', 4);
  for (let k = 0; k < 5; k++) { const yy = y - h + 20 + k * (h - 40) / 4; ctx.beginPath(); ctx.moveTo(-600, yy); for (let x = -600; x < W + 600; x += 110) ctx.quadraticCurveTo(x + 55, yy + 10, x + 110, yy); fillStroke(ctx, null, 4, '#3a3a3a'); for (let x = -580; x < W + 600; x += 55) { ctx.beginPath(); ctx.moveTo(x - 8, yy - 8); ctx.lineTo(x + 8, yy + 8); ctx.moveTo(x + 8, yy - 8); ctx.lineTo(x - 8, yy + 8); fillStroke(ctx, null, 3, '#3a3a3a'); } }
}
function watchtower(ctx, x, y, s = 1, t = 0, beam = true) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (const dx of [-70, 70]) limb(ctx, [[dx, 0], [dx * 0.6, -520]], 16, '#4b3a2a', 4);
  limb(ctx, [[-62, -60], [56, -300]], 8, '#4b3a2a', 3); limb(ctx, [[62, -60], [-56, -300]], 8, '#4b3a2a', 3);
  rr(ctx, -90, -640, 180, 130, 4); fillStroke(ctx, '#5a4632'); rr(ctx, -60, -620, 120, 60, 4); fillStroke(ctx, '#ffe08a', 4);
  poly(ctx, [[-120, -640], [0, -720], [120, -640]], '#3d3027');
  ctx.restore();
  if (beam) { const a = Math.sin(t * 0.8) * 0.5 + 0.35; ctx.save(); ctx.translate(x, y - 590 * s); ctx.rotate(a); const g = ctx.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, 'rgba(255,250,200,0.5)'); g.addColorStop(1, 'rgba(255,250,200,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-20, 0); ctx.lineTo(-260, 1400); ctx.lineTo(260, 1400); ctx.lineTo(20, 0); ctx.fill(); ctx.restore(); }
}
function barrack(ctx, x, y, w, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rr(ctx, -w / 2, -170, w, 170, 4); fillStroke(ctx, '#5c4a3a'); poly(ctx, [[-w / 2 - 30, -160], [-w / 2 + 40, -250], [w / 2 - 40, -250], [w / 2 + 30, -160]], '#e9eef2'); for (let i = 0; i < Math.floor(w / 140); i++) { rr(ctx, -w / 2 + 50 + i * 140, -130, 60, 50, 3); fillStroke(ctx, '#ffd56b', 4); } ctx.restore(); }
function snowfall(ctx, t, n = 90, seed = 4, wind = 40) { const R = rng(seed); ctx.fillStyle = 'rgba(255,255,255,0.9)'; for (let i = 0; i < n; i++) { const sp = 60 + R() * 120, x0 = R() * (W + 400) - 200, y0 = R() * (H + 200); const y = (y0 + t * sp) % (H + 200) - 100, x = x0 + Math.sin(t + i) * 20 + t * wind % (W + 400); ctx.beginPath(); ctx.arc(((x + 200) % (W + 400)) - 200, y, 3 + R() * 5, 0, Math.PI * 2); ctx.fill(); } }
function rays(ctx, cx, cy, c1, c2, t, n = 18) { ctx.fillStyle = c1; ctx.fillRect(-600, -600, W + 1200, H + 1200); ctx.fillStyle = c2; for (let i = 0; i < n; i++) { const a = i * Math.PI * 2 / n + t * 0.08; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a) * 3000, cy + Math.sin(a) * 3000); ctx.lineTo(cx + Math.cos(a + Math.PI / n) * 3000, cy + Math.sin(a + Math.PI / n) * 3000); ctx.fill(); } const g = ctx.createRadialGradient(cx, cy, 50, cx, cy, 1300); g.addColorStop(0, 'rgba(255,200,150,0.25)'); g.addColorStop(1, 'rgba(0,0,0,0.45)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); }
function wheatRow(ctx, y, s, t, o = {}) { const R = rng(o.seed || 5); for (let x = -650; x < W + 650; x += 26 * s) { const h = (90 + R() * 40) * s, sway = Math.sin(t * 1.6 + x * 0.01) * 6 * s; ctx.strokeStyle = o.stub ? '#9b8452' : '#b8892f'; ctx.lineWidth = 4 * s; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + sway, y - (o.stub ? h * 0.25 : h)); ctx.stroke(); if (!o.stub) ellipse(ctx, x + sway, y - h, 6 * s, 16 * s, o.col || '#e2b041', 2.5 * s); } }
function stageLights(ctx, t) { for (let i = 0; i < 5; i++) { const x = 100 + i * 220, a = Math.sin(t * 0.9 + i) * 0.18; ctx.save(); ctx.translate(x, -60); ctx.rotate(a + (i - 2) * 0.12); const g = ctx.createLinearGradient(0, 0, 0, 1500); g.addColorStop(0, 'rgba(255,80,80,0.32)'); g.addColorStop(1, 'rgba(255,40,40,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-26, 0); ctx.lineTo(-200, 1500); ctx.lineTo(200, 1500); ctx.lineTo(26, 0); ctx.fill(); ctx.restore(); } }
function curtains(ctx, t) { const g = vgrad(ctx, 0, H, [[0, '#2a0507'], [0.5, '#4a0a0d'], [1, '#160203']]); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); ctx.strokeStyle = 'rgba(0,0,0,0.35)'; ctx.lineWidth = 26; for (let x = -560; x < W + 600; x += 70) { ctx.beginPath(); ctx.moveTo(x + Math.sin(t + x) * 6, -600); ctx.lineTo(x + Math.sin(t * 1.3 + x) * 10, H + 600); ctx.stroke(); } }
function ussrFlag(ctx, x, y, w, t = 0) { const h = w * 0.5; ctx.save(); ctx.translate(x, y); ctx.beginPath(); ctx.moveTo(0, 0); for (let i = 0; i <= 10; i++) ctx.lineTo(i * w / 10, Math.sin(t * 5 + i * 0.7) * 6 * i / 10); for (let i = 10; i >= 0; i--) ctx.lineTo(i * w / 10, h + Math.sin(t * 5 + i * 0.7) * 6 * i / 10); ctx.closePath(); fillStroke(ctx, '#cc2229', 5); const s = w / 300; ctx.translate(w * 0.17, h * 0.3); ctx.scale(s, s); star(ctx, 0, -32, 14, null, '#f2c94c', 3.5); ctx.strokeStyle = '#f2c94c'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(2, 18, 30, -0.9 * Math.PI, 0.45 * Math.PI); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-24, 46); ctx.lineTo(18, 4); ctx.stroke(); ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(8, -4); ctx.lineTo(28, 16); ctx.stroke(); ctx.restore(); }
function banner(ctx, x, y, w, h, txt, o = {}) { rr(ctx, x - w / 2, y - h / 2, w, h, 4); fillStroke(ctx, o.col || '#c8262b', 6); text(ctx, txt, x, y + 2, { size: fitSize(ctx, txt, w - 40, o.size || h * 0.55), color: o.txt || '#f6e7c1', font: o.font || F_CAP }); }

// ------------- scenes -------------
const SCENES = {
  roulette(ctx, o, t, layer) { layer(0, () => { curtains(ctx, t); stageLights(ctx, t); }); },
  red(ctx, o, t, layer) { layer(0.2, () => rays(ctx, 540, o.cy || 900, o.c1 || '#8e1418', o.c2 || '#a51c20', t)); },
  dark(ctx, o, t, layer) { layer(0, () => { const g = ctx.createRadialGradient(540, 900, 100, 540, 900, 1300); g.addColorStop(0, o.c1 || '#3a3433'); g.addColorStop(1, o.c2 || '#0e0c0c'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); }); },
  paper(ctx, o, t, layer) { layer(0.3, () => { const g = ctx.createRadialGradient(540, 900, 100, 540, 900, 1400); g.addColorStop(0, o.c1 || '#6b4a30'); g.addColorStop(1, o.c2 || '#2a1b12'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); ctx.strokeStyle = 'rgba(0,0,0,0.12)'; ctx.lineWidth = 3; for (let y = -600; y < H + 600; y += 46) { ctx.beginPath(); ctx.moveTo(-600, y + Math.sin(y) * 6); ctx.lineTo(W + 600, y + Math.cos(y) * 6); ctx.stroke(); } }); },
  village(ctx, o, t, layer) {
    const dusk = o.dusk;
    layer(0, () => { sky(ctx, dusk ? '#e9a46b' : '#9fcbe6', dusk ? '#f6dfb0' : '#f3ead2'); sun(ctx, 820, 420, 70, dusk ? '#ffd9a0' : '#fff8e0'); clouds(ctx, t, 3); });
    layer(0.15, () => { hills(ctx, 1040, 120, '#9db07a', 2); });
    layer(0.3, () => { hills(ctx, 1120, 70, '#b6bf7e', 5); for (const [x, s] of [[120, 0.5], [420, 0.42], [760, 0.5], [1010, 0.45]]) khata(ctx, x, 1130, s, { roof: '#b98d42' }); });
    layer(0.6, () => { ground(ctx, 1220, o.ground || '#cdb27c'); if (!o.noHouses) { khata(ctx, 210, 1330, 0.95); khata(ctx, 900, 1300, 0.85, { roof: '#b7893e' }); } ctx.fillStyle = '#b89a62'; ctx.beginPath(); ctx.moveTo(360, H + 100); ctx.lineTo(500, 1240); ctx.lineTo(600, 1240); ctx.lineTo(820, H + 100); ctx.fill(); for (let x = -100; x < 1200; x += 70) limb(ctx, [[x, 1420], [x, 1340]], 10, '#8a6a42', 3); limb(ctx, [[-100, 1360], [1200, 1360]], 8, '#8a6a42', 3); });
  },
  fields(ctx, o, t, layer) {
    layer(0, () => { sky(ctx, o.grey ? '#b9bcb6' : '#a8d0e8', o.grey ? '#e2ddcf' : '#f6edd2'); if (!o.grey) sun(ctx, 300, 380, 60); clouds(ctx, t, 8, o.grey ? 'rgba(220,220,220,0.9)' : undefined); });
    layer(0.2, () => { hills(ctx, 1000, 60, '#a8b27c', 9); for (const x of [100, 330, 900]) izba(ctx, x, 1010, 0.32); if (o.barn) { rr(ctx, 600, 880, 260, 130, 4); fillStroke(ctx, '#8a3a2a'); banner(ctx, 730, 905, 220, 40, o.barn, { size: 26 }); } });
    layer(0.5, () => { ground(ctx, 1050, o.stub ? '#bba36b' : '#d8ab45'); for (let r = 0; r < 7; r++) wheatRow(ctx, 1080 + r * 60, 0.6 + r * 0.25, t, { seed: r + 1, stub: o.stub }); });
  },
  kolkhoz(ctx, o, t, layer) {
    layer(0, () => { sky(ctx, '#9fc4dd', '#efe6cc'); clouds(ctx, t, 6); });
    layer(0.3, () => { hills(ctx, 1080, 60, '#a3ad77', 3); rr(ctx, 120, 760, 840, 360, 6); fillStroke(ctx, '#9a4a35'); poly(ctx, [[90, 770], [540, 560], [990, 770]], '#6a3a2a'); rr(ctx, 440, 860, 200, 260, 4); fillStroke(ctx, '#5a2c20'); banner(ctx, 540, 800, 620, 76, o.banner || 'КОЛХОЗ', { size: 52 }); });
    layer(0.6, () => { ground(ctx, 1120, '#c9ad73'); for (const x of [130, 950]) { ctx.save(); ctx.translate(x, 1250); rr(ctx, -90, -70, 180, 70, 6); fillStroke(ctx, '#8a6a42'); circle(ctx, -50, 0, 36, '#6b4b2b'); circle(ctx, 50, 0, 36, '#6b4b2b'); ctx.restore(); } });
  },
  moscow(ctx, o, t, layer) {
    const n = o.night;
    layer(0, () => { sky(ctx, n ? '#0f1730' : '#a6c9e2', n ? '#2c3a63' : '#f1e6cc'); if (n) { stars(ctx, 60, 3, t); circle(ctx, 860, 360, 46, '#f3eed6', 0); } else clouds(ctx, t, 2); });
    layer(0.12, () => { if (o.kremlin !== false) { kremlinWall(ctx, 1060, 120, n ? '#5a2a2e' : '#b24a3c'); kremlinTower(ctx, 540, 1000, 0.62, { col: n ? '#6a2e30' : '#b24a3c' }); } });
    layer(0.35, () => { const R = rng(11); for (let i = -2; i < 8; i++) facade(ctx, i * 200 - 60, 1260, 190, 340 + R() * 160, { night: n, seed: i + 5, col: n ? '#4a4566' : ['#cfa47c', '#d9c296', '#b9876a', '#e0c9a0'][(i + 4) % 4] }); });
    layer(0.7, () => { ground(ctx, 1250, n ? '#2d2f3d' : '#8f8a80'); ctx.fillStyle = n ? '#3a3c4c' : '#a29d92'; ctx.fillRect(-700, 1250, W + 1400, 60); if (n) { lampPost(ctx, 120, 1300, true, t); lampPost(ctx, 980, 1300, true, t); } ctx.strokeStyle = n ? '#555a70' : '#dcd6c6'; ctx.lineWidth = 10; ctx.setLineDash([60, 50]); ctx.beginPath(); ctx.moveTo(-700, 1560); ctx.lineTo(W + 700, 1560); ctx.stroke(); ctx.setLineDash([]); });
  },
  kommunalka(ctx, o, t, layer) {
    layer(0.25, () => { wallpaper(ctx, '#c9b98f', 'rgba(120,90,50,0.18)', 1240); for (const x of [-40, 340, 720]) door(ctx, x + 60, 1240, 200, 430, { col: '#7a5a3a' }); for (let i = 0; i < 3; i++) { ctx.fillStyle = INK; text(ctx, String(i + 3), 160 + i * 380, 840, { size: 30, color: '#d9b44a' }); } });
    layer(0.55, () => { floorBoards(ctx, 1240, '#8b6542'); laundry(ctx, 520, t); for (const [x, s] of [[150, 0], [470, 1], [800, 0]]) { stove(ctx, x, 1330); pot(ctx, x - 36, 1158, ['#8a8f96', '#b5483a', '#5d7d9a'][(x / 300 | 0) % 3], s, t); } });
  },
  room(ctx, o, t, layer) {
    const n = o.night !== false;
    layer(0.3, () => { wallpaper(ctx, n ? '#3a3f5a' : '#cdbf9b', n ? 'rgba(255,255,255,0.05)' : 'rgba(120,90,50,0.15)', 1250); windowFrame(ctx, 600, 420, 330, 420, { night: n, t, city: true, lightSweep: o.headlights !== undefined ? prog(t - (o.t0 || 0), o.headlights, 1.6, 'io') : undefined, frame: n ? '#8a8faa' : '#e9e2d0' }); if (o.portrait) portraitFrame(ctx, 220, 560, 170, 210, CAST[o.portrait], { t, gray: n }); });
    layer(0.6, () => { floorBoards(ctx, 1250, n ? '#3d3244' : '#8b6542'); if (o.bed !== false) bed(ctx, 340, 1420, { sheet: n ? '#9fa3bf' : '#e6e0d2' }); });
    if (n) layer(0, () => { ctx.fillStyle = 'rgba(10,14,40,0.28)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  office(ctx, o, t, layer) {
    layer(0.3, () => { wallpaper(ctx, o.wall || '#38503f', 'rgba(0,0,0,0.12)', 1250); ctx.fillStyle = shade(o.wall || '#38503f', -0.25); ctx.fillRect(-600, 1000, W + 1200, 250); if (o.portrait !== false) portraitFrame(ctx, 540, 560, 230, 290, CAST[o.portrait || 'staline'], { t, face: 'stern' }); if (o.flag !== false) { ussrFlag(ctx, 60, 420, 230, t); ussrFlag(ctx, 790, 420, 230, t + 1); } });
    layer(0.6, () => { floorBoards(ctx, 1250, '#5a3c28'); });
  },
  desk(ctx, o, t, layer) { layer(0.4, () => { ctx.fillStyle = vgrad(ctx, -600, H + 600, [[0, '#7a5434'], [1, '#4a321f']]); ctx.fillRect(-600, -600, W + 1200, H + 1200); ctx.strokeStyle = 'rgba(40,20,10,0.25)'; ctx.lineWidth = 5; for (let y = -600; y < H + 600; y += 38) { ctx.beginPath(); ctx.moveTo(-600, y); for (let x = -600; x < W + 600; x += 120) ctx.lineTo(x, y + Math.sin(x * 0.01 + y) * 8); ctx.stroke(); } if (o.lamp !== false) { const g = ctx.createRadialGradient(540, 700, 60, 540, 900, 1100); g.addColorStop(0, 'rgba(255,225,160,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0.5)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); } }); },
  gulag(ctx, o, t, layer) {
    layer(0, () => { sky(ctx, '#2a3346', '#8a94a6'); });
    layer(0.15, () => { hills(ctx, 980, 140, '#dfe6ee', 7); });
    layer(0.35, () => { ground(ctx, 1080, '#eef2f6'); barrack(ctx, 260, 1110, 420, 0.8); barrack(ctx, 820, 1090, 420, 0.7); watchtower(ctx, 990, 1120, 0.85, t, o.beam !== false); });
    layer(0.6, () => { ground(ctx, 1180, '#f3f6f9', 0); barbedFence(ctx, 1260, 260, t); });
    layer(0.9, () => { snowfall(ctx, t, 110); });
  },
  corridor(ctx, o, t, layer) {
    layer(0.3, () => { wallpaper(ctx, '#6e5236', null, 1260); ctx.strokeStyle = 'rgba(0,0,0,0.25)'; ctx.lineWidth = 6; for (let x = -600; x < W + 600; x += 120) { ctx.beginPath(); ctx.moveTo(x, -600); ctx.lineTo(x, 1260); ctx.stroke(); } ctx.fillStyle = '#5a412a'; ctx.fillRect(-600, 1000, W + 1200, 260); door(ctx, o.doorX || 430, 1260, 240, 520, { col: '#4e3320', open: o.open || 0, frame: '#3a2516' }); if (o.lamp !== false) { const g = ctx.createRadialGradient(540, 300, 40, 540, 300, 700); g.addColorStop(0, 'rgba(255,220,150,0.35)'); g.addColorStop(1, 'rgba(255,220,150,0)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, 1600); } });
    layer(0.6, () => { floorBoards(ctx, 1260, '#4a3020'); rr(ctx, 160, 1300, 760, 700, 0); fillStroke(ctx, '#7a1f22', 0); });
    layer(0, () => { ctx.fillStyle = 'rgba(20,10,0,0.18)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  square(ctx, o, t, layer) { // Red Square style public place (funeral / parade)
    layer(0, () => { sky(ctx, o.grey ? '#7d8291' : '#a9c6dd', o.grey ? '#c9c6c0' : '#efe3c6'); });
    layer(0.15, () => { kremlinWall(ctx, 1040, 140, o.grey ? '#7a3a36' : '#b24a3c'); kremlinTower(ctx, 820, 1000, 0.55, { col: o.grey ? '#7a3a36' : '#b24a3c' }); });
    layer(0.35, () => { if (o.portrait) { portraitFrame(ctx, 360, 640, 300, 380, CAST[o.portrait], { t, ribbon: o.ribbon, face: 'stern', frame: '#b08a38' }); } for (const x of [-20, 760]) { rr(ctx, x, 500, 60, 560, 2); fillStroke(ctx, o.mourning ? '#1d1b1b' : '#c8262b'); } });
    layer(0.6, () => { ground(ctx, 1100, '#7f7a72'); });
  },
  white(ctx, o, t, layer) { layer(0, () => { ctx.fillStyle = o.c || '#efe7d6'; ctx.fillRect(-600, -600, W + 1200, H + 1200); }); },
};
