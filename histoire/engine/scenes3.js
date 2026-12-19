// Extra sets & props: Iraq 1979–2003 (Baghdad, home, tea-house, Iran–Iraq front, desert, Kurdish mountains, souk, Firdos square).
'use strict';

const IRAQ = ['#ce1126', '#f4f1ea', '#1d1d1d']; IRAQ.stars = '#007a3d';
FLAGS.iraq = IRAQ;
FLAGS.iran = ['#239f40', '#f4f1ea', '#da0000'];
// stars on the white band of the Iraqi flag (drawn after flagTri, same geometry)
const _flagTri = flagTri;
flagTri = function (ctx, x, y, w, cols, t, pole = true) {
  _flagTri(ctx, x, y, w, cols, t, pole);
  if (cols && cols.stars) { const h = w * 0.6; for (let i = 0; i < 3; i++) { const sx = x + w * (0.3 + i * 0.2); const wv = Math.sin(t * 4 + (sx - x) / w * 8) * 7 * (sx - x) / w; star(ctx, sx, y + h / 2 + wv, w * 0.06, cols.stars, cols.stars, 1); } }
};

function palm(ctx, x, y, s = 1, t = 0, seed = 0) { // date palm
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const lean = Math.sin(seed) * 0.08; ctx.rotate(lean);
  ctx.beginPath(); ctx.moveTo(-16, 0); ctx.quadraticCurveTo(-10, -260, 0, -520); ctx.lineTo(16, -520); ctx.quadraticCurveTo(10, -260, 18, 0); ctx.closePath(); fillStroke(ctx, '#8a6a42', 5);
  ctx.strokeStyle = '#6b4f2e'; ctx.lineWidth = 3; for (let k = 1; k < 12; k++) { ctx.beginPath(); ctx.moveTo(-12, -k * 44); ctx.lineTo(14, -k * 44 - 8); ctx.stroke(); }
  for (let i = 0; i < 9; i++) {
    const a = -Math.PI + (i / 8) * Math.PI + Math.sin(t * 1.5 + i + seed) * 0.05, L = 190 + (i % 2) * 40;
    const ex = Math.cos(a) * L, ey = -520 + Math.sin(a) * L * 0.55 + 70;
    ctx.beginPath(); ctx.moveTo(0, -520); ctx.quadraticCurveTo(ex * 0.5, -520 - 70 + (ey + 520) * 0.2, ex, ey); ctx.quadraticCurveTo(ex * 0.55, -520 - 30 + (ey + 520) * 0.4, 0, -508); ctx.closePath(); fillStroke(ctx, i % 2 ? '#4f7a3a' : '#5d8a45', 4);
  }
  for (let i = -1; i <= 1; i++) circle(ctx, i * 18, -496, 12, '#a0522d', 3);
  ctx.restore();
}
function dome(ctx, x, y, r, col = '#2f7f8a', o = {}) { // mosque dome on a drum, with crescent finial
  rr(ctx, x - r * 0.9, y - r * 0.5, r * 1.8, r * 0.5, 2); fillStroke(ctx, o.drum || '#d9c9a3', 4);
  ctx.beginPath(); ctx.moveTo(x - r * 0.95, y - r * 0.5); ctx.bezierCurveTo(x - r * 1.05, y - r * 1.5, x - r * 0.2, y - r * 1.7, x, y - r * 1.95); ctx.bezierCurveTo(x + r * 0.2, y - r * 1.7, x + r * 1.05, y - r * 1.5, x + r * 0.95, y - r * 0.5); ctx.closePath(); fillStroke(ctx, col, 5);
  if (o.gold) { ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(255,240,180,0.25)'; ctx.fillRect(x - r * 0.6, y - r * 2, r * 0.3, r * 1.6); ctx.restore(); }
  limb(ctx, [[x, y - r * 1.95], [x, y - r * 2.2]], 5, '#c9a043', 2); ctx.beginPath(); ctx.arc(x, y - r * 2.3, 12, 0.6, Math.PI * 2 - 0.6); fillStroke(ctx, null, 4, '#c9a043');
}
function minaret(ctx, x, y, h, col = '#d9c9a3', top = '#2f7f8a') {
  rr(ctx, x - 26, y - h, 52, h, 3); fillStroke(ctx, col, 4);
  rr(ctx, x - 40, y - h * 0.72, 80, 22, 4); fillStroke(ctx, shade(col, -0.1), 4); rr(ctx, x - 40, y - h * 0.98, 80, 18, 4); fillStroke(ctx, shade(col, -0.1), 4);
  ctx.beginPath(); ctx.moveTo(x - 28, y - h); ctx.quadraticCurveTo(x - 24, y - h - 70, x, y - h - 110); ctx.quadraticCurveTo(x + 24, y - h - 70, x + 28, y - h); ctx.closePath(); fillStroke(ctx, top, 4);
  ctx.fillStyle = 'rgba(47,127,138,0.6)'; for (let k = 0; k < 4; k++) ctx.fillRect(x - 14, y - h * 0.6 + k * 70, 28, 8);
}
function flatHouse(ctx, x, y, w, h, o = {}) { // Iraqi flat-roofed house with arched windows / balcony
  const c = o.col || '#d8c09a';
  rr(ctx, x, y - h, w, h, 2); fillStroke(ctx, c, 5); rr(ctx, x - 6, y - h - 16, w + 12, 18, 2); fillStroke(ctx, shade(c, -0.12), 4);
  const R = rng(o.seed || 1), cols = Math.max(1, Math.floor(w / 80)), rows = Math.max(1, Math.floor((h - 60) / 110));
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const wx = x + 22 + i * (w - 44) / cols, wy = y - h + 40 + j * 110, ww = (w - 44) / cols - 22;
    const lit = o.night && R() < (o.litRatio ?? 0.5);
    ctx.beginPath(); ctx.moveTo(wx, wy + 70); ctx.lineTo(wx, wy + 20); ctx.arc(wx + ww / 2, wy + 20, ww / 2, Math.PI, 0); ctx.lineTo(wx + ww, wy + 70); ctx.closePath(); fillStroke(ctx, lit ? '#ffd27a' : (o.night ? '#2a3045' : '#5f7f8f'), 4);
  }
  if (o.balcony) { rr(ctx, x + 10, y - h * 0.5, w - 20, 50, 3); fillStroke(ctx, '#8a5a32', 4); ctx.strokeStyle = INK; ctx.lineWidth = 3; for (let k = 0; k < 8; k++) { ctx.beginPath(); ctx.moveTo(x + 20 + k * (w - 40) / 8, y - h * 0.5); ctx.lineTo(x + 20 + k * (w - 40) / 8, y - h * 0.5 + 50); ctx.stroke(); } }
}
function mural(ctx, x, y, w, h, id, t, o = {}) { // giant leader portrait on a billboard
  limb(ctx, [[x - w * 0.3, y + h / 2], [x - w * 0.3, y + h / 2 + 200]], 14, '#4a4440', 4); limb(ctx, [[x + w * 0.3, y + h / 2], [x + w * 0.3, y + h / 2 + 200]], 14, '#4a4440', 4);
  portraitFrame(ctx, x, y, w, h, CAST[id], { t, face: o.face || 'smug', frame: o.frame || '#c9a043', bg: o.bg || '#2f6f4f', gray: o.gray });
  if (o.torn) { const k = o.torn; ctx.save(); ctx.fillStyle = '#d9cdb4'; ctx.beginPath(); ctx.moveTo(x - w / 2, y - h / 2); ctx.lineTo(x - w / 2 + w * k, y - h / 2); for (let i = 0; i <= 8; i++) ctx.lineTo(x - w / 2 + w * k * (0.6 + 0.4 * hash(i)), y - h / 2 + i * h / 8); ctx.lineTo(x - w / 2, y + h / 2); ctx.closePath(); fillStroke(ctx, '#bfb2a0', 4); ctx.restore(); }
}
function tank(ctx, x, y, s = 1, col = '#7a7350', t = 0, o = {}) { // side-view tank, facing right (o.flip faces left)
  ctx.save(); ctx.translate(x, y); ctx.scale(s * (o.flip ? -1 : 1), s);
  rr(ctx, -200, -80, 400, 80, 40); fillStroke(ctx, '#3a3833', 5);
  for (let i = 0; i < 6; i++) { circle(ctx, -160 + i * 64, -40, 26, '#6b6a62', 4); circle(ctx, -160 + i * 64, -40, 8, '#3a3833', 3); }
  ctx.save(); ctx.translate(Math.sin(t * 30) * 1.2, 0);
  poly(ctx, [[-210, -80], [210, -80], [180, -150], [-190, -150]], col, 5);
  rr(ctx, -90, -220, 190, 80, 24); fillStroke(ctx, shade(col, 0.06), 5);
  limb(ctx, [[90, -185], [330, -190]], 18, shade(col, -0.1), 4);
  if (o.star) star(ctx, -10, -112, 20, '#f4f1ea', '#f4f1ea', 1);
  ctx.restore(); ctx.restore();
}
function jet(ctx, x, y, s = 1, col = '#6b7480') { // modern jet, facing right
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  poly(ctx, [[-120, -6], [90, -10], [140, 0], [90, 10], [-120, 8]], col, 4);
  poly(ctx, [[-20, -4], [-70, -70], [-40, -70], [30, -4]], shade(col, -0.12), 4); poly(ctx, [[-20, 6], [-70, 60], [-40, 60], [30, 6]], shade(col, -0.18), 4);
  poly(ctx, [[-110, -4], [-140, -50], [-118, -50], [-90, -4]], shade(col, -0.12), 4);
  ellipse(ctx, 70, -8, 22, 7, '#9fc3d6', 3);
  const g = ctx.createLinearGradient(-200, 0, -120, 0); g.addColorStop(0, 'rgba(255,200,120,0)'); g.addColorStop(1, 'rgba(255,200,120,0.9)'); ctx.fillStyle = g; ctx.fillRect(-200, -6, 80, 12);
  ctx.restore();
}
function oilFire(ctx, x, y, s, t, seed = 1) { // burning oil well: flames + black smoke column
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (let i = 0; i < 9; i++) { const ph = ((t * 0.18 + i / 9 + seed * 0.13) % 1); ctx.fillStyle = `rgba(20,18,18,${(0.85 * (1 - ph)).toFixed(2)})`; ctx.beginPath(); ctx.arc(Math.sin(i * 2 + t * 0.5) * 30 + ph * 220, -160 - ph * 900, 70 + ph * 220, 0, Math.PI * 2); ctx.fill(); }
  flames(ctx, 0, 0, 180, 240, t, seed);
  ctx.restore();
}
function sandbags(ctx, x, y, w, rows = 3) { for (let r = 0; r < rows; r++) for (let i = 0; i < Math.ceil(w / 90); i++) { const bx = x - w / 2 + i * 90 + (r % 2) * 45; if (bx > x + w / 2 - 40) continue; rr(ctx, bx, y - (r + 1) * 40, 86, 42, 18); fillStroke(ctx, '#bfa878', 4); } }
function mountains(ctx, y, col, seed, amp = 360, lw = 5) { ctx.beginPath(); ctx.moveTo(-700, H + 600); ctx.lineTo(-700, y); const R = rng(seed); let x = -700; while (x < W + 700) { const pw = 220 + R() * 260; ctx.lineTo(x + pw * 0.5, y - amp * (0.5 + R() * 0.5)); ctx.lineTo(x + pw, y - amp * 0.1 * R()); x += pw; } ctx.lineTo(W + 700, H + 600); ctx.closePath(); fillStroke(ctx, col, lw); }
function cubeHouse(ctx, x, y, s, col = '#c9b48a', o = {}) { // Kurdish mountain village house
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -90, -120, 180, 120, 2); fillStroke(ctx, col, 4); rr(ctx, -96, -132, 192, 16, 2); fillStroke(ctx, shade(col, -0.2), 4);
  rr(ctx, -60, -90, 40, 40, 3); fillStroke(ctx, o.lit ? '#ffd27a' : '#4a5a6a', 3); rr(ctx, 20, -80, 44, 80, 3); fillStroke(ctx, '#6b4a30', 3);
  ctx.restore();
}
function teaGlass(ctx, x, y, s = 1, t = 0, steam = true) { // Iraqi istikan on a saucer
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ellipse(ctx, 0, 0, 40, 10, '#e9e4d8', 4);
  ctx.beginPath(); ctx.moveTo(-20, -4); ctx.quadraticCurveTo(-28, -40, -18, -70); ctx.lineTo(18, -70); ctx.quadraticCurveTo(28, -40, 20, -4); ctx.closePath(); fillStroke(ctx, 'rgba(200,230,240,0.55)', 4);
  ctx.beginPath(); ctx.moveTo(-19, -10); ctx.quadraticCurveTo(-25, -36, -17, -56); ctx.lineTo(17, -56); ctx.quadraticCurveTo(25, -36, 19, -10); ctx.closePath(); ctx.fillStyle = '#b5481f'; ctx.fill();
  if (steam) { ctx.strokeStyle = 'rgba(255,255,255,0.6)'; ctx.lineWidth = 4; for (let k = 0; k < 2; k++) { const ph = (t * 0.6 + k * 0.5) % 1; ctx.globalAlpha = 1 - ph; ctx.beginPath(); ctx.moveTo(-6 + k * 12, -80 - ph * 60); ctx.quadraticCurveTo(6 + k * 12, -100 - ph * 60, -6 + k * 12, -120 - ph * 60); ctx.stroke(); } ctx.globalAlpha = 1; }
  ctx.restore();
}
function tvSet(ctx, x, y, s, t, o = {}) { // 1980s TV with portrait / static
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -170, -250, 340, 250, 20); fillStroke(ctx, '#6b4a30'); rr(ctx, -150, -230, 250, 210, 30); fillStroke(ctx, '#1a1d22', 5);
  ctx.save(); rr(ctx, -150, -230, 250, 210, 30); ctx.clip();
  if (o.id) { ctx.fillStyle = '#2f6f4f'; ctx.fillRect(-150, -230, 250, 210); drawChar(ctx, CAST[o.id], { x: -25, y: 120, s: 0.6, face: o.face || 'smug', t, action: o.action || 'wave', talk: true, noShadow: true }); }
  ctx.fillStyle = 'rgba(255,255,255,0.06)'; for (let k = 0; k < 40; k++) ctx.fillRect(-150, -230 + k * 6, 250, 2);
  ctx.restore();
  circle(ctx, 135, -180, 12, '#c9b48a', 3); circle(ctx, 135, -130, 12, '#c9b48a', 3);
  limb(ctx, [[-60, -250], [-120, -340]], 4, '#333', 0); limb(ctx, [[-60, -250], [0, -350]], 4, '#333', 0);
  ctx.restore();
}
function rug(ctx, x, y, w, h, col = '#8e2a2a') { rr(ctx, x - w / 2, y - h / 2, w, h, 10); fillStroke(ctx, col, 5); rr(ctx, x - w / 2 + 24, y - h / 2 + 18, w - 48, h - 36, 6); fillStroke(ctx, '#d9b44a', 4); rr(ctx, x - w / 2 + 44, y - h / 2 + 32, w - 88, h - 64, 4); fillStroke(ctx, shade(col, 0.1), 4); }
function haze(ctx, t, t0, col = '200,190,110') { // slow-moving pale cloud (Halabja, never graphic)
  const k = clamp((t - t0) / 3, 0, 1); if (k <= 0) return;
  for (let i = 0; i < 9; i++) { const x = -300 + i * 190 + Math.sin(t * 0.3 + i) * 40 + k * 120, y = 900 + (i % 3) * 70; const g = ctx.createRadialGradient(x, y, 20, x, y, 300); g.addColorStop(0, `rgba(${col},${0.45 * k})`); g.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = g; ctx.fillRect(x - 300, y - 300, 600, 600); }
}

Object.assign(SCENES, {
  baghdad(ctx, o, t, layer) {
    const n = o.night, sk = o.dusk ? ['#e7915a', '#f6d39a'] : n ? ['#0f1630', '#33305a'] : o.grey ? ['#a49e94', '#dad2c2'] : ['#8fc1de', '#f4e2b8'];
    layer(0, () => { sky(ctx, sk[0], sk[1]); if (n) { stars(ctx, 50, 8, t); circle(ctx, 860, 360, 38, '#efe9d2', 0); } else if (!o.grey) sun(ctx, 820, 420, 60); if (o.jets) for (let i = 0; i < 3; i++) jet(ctx, ((t * 260 + i * 520) % 1900) - 400, 340 + i * 90, 0.7, '#4a525c'); });
    layer(0.12, () => { dome(ctx, 300, 980, 130, '#2f7f8a', { gold: true }); minaret(ctx, 120, 1000, 480); minaret(ctx, 480, 1000, 420); dome(ctx, 820, 1000, 90, '#c9a043', { gold: true }); minaret(ctx, 960, 1010, 380, '#d9c9a3', '#c9a043'); if (o.smoke) { smoke(ctx, 700, 820, t, 7, 'rgba(40,35,35,0.55)', 70); smoke(ctx, 250, 860, t + 2, 6, 'rgba(40,35,35,0.5)', 60); } });
    layer(0.35, () => { for (let i = -2; i < 8; i++) { if (o.mural && i >= 3 && i <= 4) continue; flatHouse(ctx, i * 190 - 60, 1180, 180, 300 + hash(i + 3) * 180, { seed: i + 4, night: n, col: n ? '#4a4660' : ['#d8c09a', '#cdb28a', '#e2cfa8', '#c4a57f'][(i + 4) % 4], balcony: i % 3 === 0 }); } if (o.mural) mural(ctx, 760, 760, 250, 300, o.mural, t, { torn: o.torn ? prog(t - (o.t0 || 0), o.torn, 1.2, 'out') : 0 }); if (o.flag) flagTri(ctx, 860, 520, 150, FLAGS[o.flag], t); });
    layer(0.6, () => { ground(ctx, 1170, n ? '#2f2c3a' : '#c2ac86'); ctx.fillStyle = n ? '#3a3748' : '#d3be98'; ctx.fillRect(-700, 1170, W + 1400, 40); if (o.palms !== false) { palm(ctx, 60, 1220, 0.9, t, 1); palm(ctx, 1030, 1220, 0.95, t, 3); } });
    if (n) layer(0, () => { ctx.fillStyle = 'rgba(8,10,30,0.2)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  home_iraq(ctx, o, t, layer) { // Baghdad living room
    layer(0.3, () => {
      wallpaper(ctx, o.wall || '#e3cfa6', 'rgba(150,110,60,0.12)', 1180);
      ctx.fillStyle = '#c9a874'; ctx.fillRect(-600, 1000, W + 1200, 180);
      const wx = 640, wy = 360, ww = 300, wh = 420; ctx.beginPath(); ctx.moveTo(wx, wy + wh); ctx.lineTo(wx, wy + 150); ctx.arc(wx + ww / 2, wy + 150, ww / 2, Math.PI, 0); ctx.lineTo(wx + ww, wy + wh); ctx.closePath(); fillStroke(ctx, o.night ? '#1d2540' : '#a9d3e8', 8);
      ctx.save(); ctx.clip(); if (!o.night) { palm(ctx, wx + 220, wy + wh + 60, 0.45, t, 2); } else { stars(ctx, 12, 3, t); } ctx.restore();
      ctx.strokeStyle = '#7a5a3a'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(wx + ww / 2, wy); ctx.lineTo(wx + ww / 2, wy + wh); ctx.moveTo(wx, wy + 230); ctx.lineTo(wx + ww, wy + 230); ctx.stroke();
      if (o.portrait) portraitFrame(ctx, 250, 520, 170, 210, CAST[o.portrait], { t, face: 'smug', frame: '#c9a043', bg: '#2f6f4f' });
      if (o.tv) { rr(ctx, 60, 1000, 320, 26, 4); fillStroke(ctx, '#6b4325'); tvSet(ctx, 220, 1000, 0.9, t, { id: o.tv }); }
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#a07850'); rug(ctx, 540, 1380, 900, 280, '#8e2a2a'); if (o.tea) { rr(ctx, 340, 1240, 400, 26, 6); fillStroke(ctx, '#6b4325'); for (let i = 0; i < 3; i++) teaGlass(ctx, 420 + i * 120, 1240, 0.9, t + i); } });
    if (o.night) layer(0, () => { ctx.fillStyle = 'rgba(10,14,40,0.28)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  teahouse(ctx, o, t, layer) { // chaikhana / café
    layer(0.3, () => {
      wallpaper(ctx, '#7a5a3a', null, 1180); ctx.strokeStyle = 'rgba(0,0,0,0.2)'; ctx.lineWidth = 4; for (let x = -600; x < W + 600; x += 140) { ctx.beginPath(); ctx.moveTo(x, -600); ctx.lineTo(x, 1180); ctx.stroke(); }
      for (const ax of [240, 840]) { ctx.beginPath(); ctx.moveTo(ax - 150, 1000); ctx.lineTo(ax - 150, 560); ctx.arc(ax, 560, 150, Math.PI, 0); ctx.lineTo(ax + 150, 1000); ctx.closePath(); fillStroke(ctx, '#3a2a1e', 6); }
      for (let i = 0; i < 5; i++) { const lx = 140 + i * 200, sw = Math.sin(t * 1.3 + i) * 6; limb(ctx, [[lx, -100], [lx + sw, 240]], 3, '#222', 0); circle(ctx, lx + sw, 260, 24, '#ffd27a', 4); const g = ctx.createRadialGradient(lx, 260, 5, lx, 260, 160); g.addColorStop(0, 'rgba(255,210,120,0.35)'); g.addColorStop(1, 'rgba(255,210,120,0)'); ctx.fillStyle = g; ctx.fillRect(lx - 160, 100, 320, 320); }
      if (o.portrait) portraitFrame(ctx, 540, 520, 160, 200, CAST[o.portrait], { t, face: 'smug', frame: '#c9a043', bg: '#2f6f4f' });
      // samovar
      rr(ctx, 860, 860, 120, 140, 30); fillStroke(ctx, '#c9a043'); rr(ctx, 880, 820, 80, 44, 10); fillStroke(ctx, '#b08a38'); rr(ctx, 800, 1000, 240, 22, 4); fillStroke(ctx, '#4a3020');
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#5a3e28'); if (o.table !== false) { rr(ctx, 320, 1150, 440, 30, 8); fillStroke(ctx, '#6b4325'); limb(ctx, [[540, 1180], [540, 1400]], 30, '#5a3820', 5); for (let i = 0; i < 2; i++) teaGlass(ctx, 470 + i * 140, 1150, 1, t + i); } });
  },
  front(ctx, o, t, layer) { // Iran–Iraq war front: flat land, trenches, smoke
    layer(0, () => { sky(ctx, o.dusk ? '#c0623a' : '#b9a98a', '#e9d3a2'); sun(ctx, 820, 520, 50, '#ffe3b0', 'rgba(255,200,140,0.3)'); });
    layer(0.15, () => { mountains(ctx, 980, '#a89474', 9, 180, 4); smoke(ctx, 260, 900, t, 6, 'rgba(60,55,50,0.5)', 60); smoke(ctx, 900, 920, t + 3, 6, 'rgba(60,55,50,0.5)', 60); if (o.explode) for (let i = 0; i < 2; i++) { const ph = (t * 0.55 + i * 0.5) % 1, x = 300 + i * 480, r = 80 + ph * 200, a = 0.6 * Math.sin(ph * Math.PI); const g = ctx.createRadialGradient(x, 960, 5, x, 960, r); g.addColorStop(0, `rgba(255,200,120,${a})`); g.addColorStop(1, 'rgba(255,140,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, 960 - r, r * 2, r * 2); } });
    layer(0.35, () => { ground(ctx, 1040, '#b49a6e'); ctx.strokeStyle = '#5a4a36'; ctx.lineWidth = 6; for (let i = 0; i < 12; i++) { const x = -200 + i * 130; ctx.beginPath(); ctx.moveTo(x, 1060); ctx.lineTo(x + 40, 1030); ctx.lineTo(x + 80, 1060); ctx.stroke(); } if (o.tanks) { tank(ctx, ((t * 40) % 1400) - 300, 1100, 0.6, '#6f6a48', t); } });
    layer(0.65, () => { ground(ctx, 1180, '#a68c60'); sandbags(ctx, 160, 1210, 420, 3); sandbags(ctx, 940, 1210, 380, 2); if (o.flag) flagTri(ctx, 980, 760, 130, FLAGS[o.flag], t); });
  },
  desert(ctx, o, t, layer) { // open desert; options: oil fires (1991), jets, tanks, night
    const n = o.night;
    layer(0, () => { sky(ctx, n ? '#0b1626' : (o.fires ? '#5a4c44' : '#9cc3da'), n ? '#2a3a4a' : (o.fires ? '#b08a60' : '#f3ddb0')); if (n) stars(ctx, 40, 5, t); else if (!o.fires) sun(ctx, 820, 420, 60); });
    layer(0.15, () => { if (o.fires) { oilFire(ctx, 180, 1000, 0.6, t, 1); oilFire(ctx, 600, 980, 0.5, t, 3); oilFire(ctx, 950, 1010, 0.7, t, 5); } if (o.jets) for (let i = 0; i < 4; i++) { const x = ((t * 340 + i * 430) % 2000) - 400; jet(ctx, x, 380 + (i % 2) * 140, 0.8, n ? '#3a4250' : '#6b7480'); } if (o.flak && n) { for (let i = 0; i < 30; i++) { const ph = (t * 0.9 + i * 0.137) % 1; ctx.fillStyle = `rgba(160,255,140,${(1 - ph) * 0.9})`; ctx.beginPath(); ctx.arc(100 + (i * 173) % 900, 1100 - ph * 800, 5, 0, Math.PI * 2); ctx.fill(); } } });
    layer(0.35, () => { hills(ctx, 1080, 60, n ? '#2e2c30' : '#d6b47a', 3, 4); if (o.tanks) { const dir = o.tanks === 'left' ? -1 : 1; for (let i = 0; i < 2; i++) { const x = dir > 0 ? ((t * 60 + i * 520) % 1600) - 300 : 1300 - ((t * 60 + i * 520) % 1600); tank(ctx, x, 1120, 0.55, o.tankC || '#c2a878', t, { flip: dir < 0 }); } } });
    layer(0.65, () => { ground(ctx, 1170, n ? '#2b2a30' : '#e0c48e'); ctx.strokeStyle = n ? 'rgba(0,0,0,0.25)' : 'rgba(160,120,70,0.35)'; ctx.lineWidth = 5; for (let i = 0; i < 8; i++) { ctx.beginPath(); ctx.moveTo(-200 + i * 200, 1260 + (i % 3) * 40); ctx.quadraticCurveTo(-100 + i * 200, 1240 + (i % 3) * 40, i * 200, 1260 + (i % 3) * 40); ctx.stroke(); } if (o.whiteflag) { limb(ctx, [[900, 1200], [900, 820]], 8, '#6b5a48', 4); const wv = Math.sin(t * 4) * 8; ctx.beginPath(); ctx.moveTo(900, 830); ctx.quadraticCurveTo(960, 820 + wv, 1030, 835); ctx.lineTo(1030, 920); ctx.quadraticCurveTo(960, 910 + wv, 900, 920); ctx.closePath(); fillStroke(ctx, '#f4f1ea', 5); } });
    if (o.fires) layer(0, () => { ctx.fillStyle = 'rgba(40,25,15,0.18)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  mountains(ctx, o, t, layer) { // Kurdish mountain village (Halabja region)
    layer(0, () => { sky(ctx, o.grey ? '#8e9296' : '#9cc6de', o.grey ? '#d0ccc0' : '#eef0e0'); if (!o.grey) clouds(ctx, t, 5); });
    layer(0.1, () => { mountains(ctx, 820, '#8fa0a8', 2, 420, 4); for (let i = 0; i < 4; i++) { ctx.fillStyle = '#f4f6f8'; const x = 80 + i * 300; poly(ctx, [[x, 520], [x + 50, 560], [x - 50, 560]], '#f4f6f8', 0); } });
    layer(0.3, () => { mountains(ctx, 1020, '#7d9462', 7, 260, 4); const R = rng(4); for (let i = 0; i < 9; i++) cubeHouse(ctx, 60 + i * 120 + (R() - 0.5) * 30, 1000 - (i % 3) * 70, 0.7, ['#c9b48a', '#d6c39a', '#bba57c'][i % 3]); if (o.haze !== undefined) haze(ctx, t, o.haze); });
    layer(0.6, () => { ground(ctx, 1180, '#8a9a5a'); ctx.fillStyle = '#7a8a4e'; for (let i = 0; i < 40; i++) { const x = (i * 97) % 1300 - 100, y = 1200 + (i * 53) % 300; ctx.fillRect(x, y, 8, 16); } if (o.haze !== undefined) haze(ctx, t + 3, o.haze); });
    if (o.grey) layer(0, () => { ctx.fillStyle = 'rgba(120,120,110,0.15)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  souk(ctx, o, t, layer) { // covered market; o.empty → shelves mostly bare (sanctions)
    layer(0.3, () => {
      wallpaper(ctx, '#b99a6e', null, 1180); ctx.fillStyle = '#8a6a44'; for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.arc(i * 200 - 60, 200, 120, Math.PI, 0); ctx.lineTo(i * 200 + 60, 140); ctx.lineTo(i * 200 - 180, 140); ctx.fill(); }
      for (let i = 0; i < 3; i++) { const sx = 40 + i * 360; rr(ctx, sx, 560, 300, 420, 6); fillStroke(ctx, '#5a3e28'); for (let r = 0; r < 3; r++) { rr(ctx, sx + 14, 640 + r * 120, 272, 14, 3); fillStroke(ctx, '#3a2818', 3); const R = rng(i * 10 + r); const full = o.empty ? 0.12 : 0.9; for (let k = 0; k < 6; k++) if (R() < full) { circle(ctx, sx + 40 + k * 44, 620 + r * 120, 18, ['#d9822b', '#c8262b', '#6b8a3a', '#e9c95a'][(k + r) % 4], 3); } } ctx.save(); ctx.translate(sx + 150, 560); ctx.rotate(Math.sin(t * 1.5 + i) * 0.03); rr(ctx, -120, -70, 240, 56, 6); fillStroke(ctx, ['#2f6f4f', '#8e2a2a', '#2f4f6f'][i], 4); ctx.restore(); }
      if (o.prices) { const k = prog(t - (o.t0 || 0), o.prices, 2.5, 'lin'); const n = 1 + Math.floor(k * 2.99); rr(ctx, 720, 860, 280, 110, 10); fillStroke(ctx, '#f4efe2', 5); text(ctx, 'PRIX ' + '▲'.repeat(n), 860, 918, { size: 40, color: RED }); }
    });
    layer(0.6, () => { ground(ctx, 1180, '#a68a62'); ctx.fillStyle = 'rgba(0,0,0,0.06)'; for (let i = 0; i < 12; i++) ctx.fillRect(i * 110 - 60, 1180, 50, 700); });
  },
  firdos(ctx, o, t, layer) { // public square with a leader statue that can be pulled down (9 April 2003)
    layer(0, () => { sky(ctx, '#9fc3d8', '#f1dfb8'); clouds(ctx, t, 6); });
    layer(0.15, () => { for (let i = -1; i < 7; i++) flatHouse(ctx, i * 180 - 40, 1000, 170, 380 + hash(i + 9) * 200, { seed: i + 9, col: ['#d8c09a', '#cdb28a', '#e2cfa8'][(i + 3) % 3] }); dome(ctx, 900, 820, 110, '#2f7f8a'); });
    layer(0.35, () => {
      rr(ctx, 420, 1000, 240, 180, 4); fillStroke(ctx, '#bdb3a0'); rr(ctx, 400, 980, 280, 36, 4); fillStroke(ctx, '#a89e8a'); rr(ctx, 380, 1150, 320, 40, 4); fillStroke(ctx, '#a89e8a');
      const f = o.fall !== undefined ? prog(t - (o.t0 || 0), o.fall, 1.6, 'in') : (o.fallen ? 1 : 0);
      if (!o.empty) { ctx.save(); ctx.translate(540, 980); ctx.rotate(f * 1.35); if (f > 0 && f < 1) ctx.translate(f * 40, 0); drawChar(ctx, CAST[o.statue || 'statue'], { x: 0, y: 0, s: 0.75, face: 'stern', t: 0, action: 'wave', at: 0.12, noShadow: true, blink: 0 }); if (o.rope) { ctx.strokeStyle = '#d9c9a3'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(0, -380); ctx.quadraticCurveTo(260, -200, 480 - f * 200, 200 - f * 120); ctx.stroke(); } ctx.restore(); }
      if (f >= 1) { smoke(ctx, 640, 1100, t, 5, 'rgba(180,170,150,0.5)', 40); }
    });
    layer(0.65, () => { ground(ctx, 1180, '#bca783'); palm(ctx, 90, 1220, 0.9, t, 2); palm(ctx, 1000, 1220, 0.85, t, 4); });
  },
});

// ---------- props ----------
const MAPBOX = { lon0: 37, lon1: 56, lat0: 25, lat1: 40 };
const GEO = {
  iraq: [[38.8, 33.4], [41.0, 34.4], [42.3, 37.1], [44.8, 37.2], [45.6, 35.9], [46.1, 35.1], [45.4, 34.0], [46.1, 33.0], [47.6, 32.3], [47.8, 31.0], [48.6, 29.9], [47.7, 30.1], [47.2, 30.0], [46.6, 29.1], [44.7, 29.2], [42.0, 31.1], [39.2, 32.2]],
  iran: [[44.8, 37.2], [44.0, 39.4], [48.0, 38.8], [53.9, 37.3], [56.5, 37.0], [56.5, 26.5], [54.0, 26.6], [51.5, 27.9], [50.1, 30.1], [48.6, 29.9], [47.8, 31.0], [47.6, 32.3], [46.1, 33.0], [45.4, 34.0], [46.1, 35.1], [45.6, 35.9]],
  kuwait: [[46.6, 29.1], [47.2, 30.0], [47.7, 30.1], [48.4, 28.6], [47.7, 28.5]],
  kurdistan: [[42.4, 37.1], [44.8, 37.2], [45.6, 35.9], [46.1, 35.1], [45.4, 34.4], [44.2, 34.9], [43.2, 36.0]],
};
Object.assign(EXTRA_PROPS, {
  map(ctx, p, t) { // stylised regional map with a growing arrow from Baghdad to a target, target country highlighted
    const t0 = p.t0 || 0; if (t < t0) return; const a = prog(t, t0, 0.35, 'back');
    const w = p.w || 860, h = w * (MAPBOX.lat1 - MAPBOX.lat0) / (MAPBOX.lon1 - MAPBOX.lon0) * 1.15;
    const X = lon => p.x - w / 2 + (lon - MAPBOX.lon0) / (MAPBOX.lon1 - MAPBOX.lon0) * w, Y = lat => p.y + h / 2 - (lat - MAPBOX.lat0) / (MAPBOX.lat1 - MAPBOX.lat0) * h;
    ctx.save(); popScale(ctx, p.x, p.y, a);
    rr(ctx, p.x - w / 2 - 20, p.y - h / 2 - 20, w + 40, h + 40, 14); fillStroke(ctx, '#e9dcbc', 6);
    ctx.save(); rr(ctx, p.x - w / 2, p.y - h / 2, w, h, 6); ctx.clip(); ctx.fillStyle = '#d6c49a'; ctx.fillRect(p.x - w / 2, p.y - h / 2, w, h);
    ctx.fillStyle = '#8fb6c8'; ctx.beginPath(); ctx.moveTo(X(47.7), Y(30.1)); ctx.lineTo(X(48.6), Y(29.9)); ctx.lineTo(X(50.1), Y(30.1)); ctx.lineTo(X(51.5), Y(27.9)); ctx.lineTo(X(54), Y(26.6)); ctx.lineTo(X(56.5), Y(26.5)); ctx.lineTo(X(56.5), Y(24)); ctx.lineTo(X(49), Y(24)); ctx.lineTo(X(48.4), Y(28.6)); ctx.closePath(); ctx.fill();
    const hl = p.hl !== undefined ? prog(t, p.hl, 0.5, 'out') : 0;
    for (const [k, col] of [['iran', '#cbb48a'], ['iraq', '#e7d3a6'], ['kuwait', '#cbb48a'], ['kurdistan', null]]) {
      if (k === 'kurdistan' && !p.kurds) continue; if (k === 'kuwait' && !p.kuwait && p.target !== 'kuwait') continue;
      ctx.beginPath(); GEO[k].forEach(([lo, la], i) => i ? ctx.lineTo(X(lo), Y(la)) : ctx.moveTo(X(lo), Y(la))); ctx.closePath();
      let fc = col; if (k === p.target && hl > 0) fc = mix(col, '#d8262b', hl * 0.75); if (k === 'kurdistan') fc = `rgba(216,38,43,${0.25 + 0.45 * (p.kurdsT !== undefined ? prog(t, p.kurdsT, 0.5, 'out') : 1) * (0.7 + 0.3 * Math.sin(t * 4))})`;
      fillStroke(ctx, fc, 5);
    }
    const lab = (s, lo, la, size = 34, col = INK) => text(ctx, s, X(lo), Y(la), { size, color: col, font: F_UI, weight: 800, spacing: 2 });
    lab('IRAK', 42.6, 33.0); lab('IRAN', 52.5, 33.5); if (p.kuwait || p.target === 'kuwait') { lab('KOWEÏT', 46.6, 27.9, 22); } if (p.kurds) lab('KURDES', 44.0, 37.9, 22, '#8e1418');
    circle(ctx, X(44.4), Y(33.3), 10, RED, 4); lab('BAGDAD', 43.2, 32.6, 20);
    ctx.restore();
    if (p.arrow !== undefined && t > p.arrow) { const k = prog(t, p.arrow, 0.8, 'out'); const [lo, la] = p.target === 'kuwait' ? [47.8, 29.3] : [49.5, 31.8]; EXTRA_PROPS.arrow(ctx, { x0: X(44.4), y0: Y(33.3), x1: lerp(X(44.4), X(lo), 1), y1: lerp(Y(33.3), Y(la), 1), t0: p.arrow, color: RED }, t); }
    ctx.restore();
  },
  tank(ctx, p, t) { const t0 = p.t0 || 0; const k = p.dur ? clamp((t - t0) / p.dur, 0, 1) : 0; const x = p.x1 !== undefined ? lerp(p.x0, p.x1, k) : p.x; tank(ctx, x, p.y, p.s || 0.7, p.col || '#c2a878', t, { flip: p.flip, star: p.star }); },
  tea(ctx, p, t) { for (let i = 0; i < (p.n || 2); i++) teaGlass(ctx, p.x + i * (p.dx || 120), p.y, p.s || 1, t + i); },
  tv(ctx, p, t) { tvSet(ctx, p.x, p.y, p.s || 1, t, p); },
  phone_old(ctx, p, t) { const ring = p.ring !== undefined && t > p.ring ? Math.sin(t * 40) * 4 : 0; ctx.save(); ctx.translate(p.x + ring, p.y); const s = p.s || 1; ctx.scale(s, s); rr(ctx, -90, -80, 180, 80, 20); fillStroke(ctx, '#2a2828'); rr(ctx, -110, -120, 220, 44, 22); fillStroke(ctx, '#2a2828'); circle(ctx, 0, -40, 26, '#d9d3c4', 4); ctx.restore(); },
});
