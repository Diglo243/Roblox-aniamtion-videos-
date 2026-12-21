// Extra sets & props: Chile 1973–1990 (Santiago and the Andes, La Moneda, closed Congress, curfew street,
// 1970s family home, población with pot-banging protest, container port, 1988 polling station, Valparaíso Congress).
'use strict';

const CHILE = ['#ffffff', '#d52b1e']; CHILE.chile = true;
FLAGS.chile = CHILE;
const _flagTri6 = flagTri;
flagTri = function (ctx, x, y, w, cols, t, pole = true) {
  if (!cols || !cols.chile) return _flagTri6(ctx, x, y, w, cols, t, pole);
  const h = w * 0.66;
  if (pole) limb(ctx, [[x, y + h + 260], [x, y - 20]], 10, '#6b5a48', 4);
  const wav = i => Math.sin(t * 4 + i * 0.8) * 7 * i / 10;
  ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); ctx.moveTo(0, 0); for (let i = 0; i <= 10; i++) ctx.lineTo(i * w / 10, wav(i)); for (let i = 10; i >= 0; i--) ctx.lineTo(i * w / 10, h + wav(i)); ctx.closePath();
  ctx.save(); ctx.clip();
  ctx.fillStyle = '#ffffff'; ctx.fillRect(-4, -20, w + 8, h / 2 + 20); ctx.fillStyle = '#d52b1e'; ctx.fillRect(-4, h / 2, w + 8, h / 2 + 20);
  ctx.fillStyle = '#0039a6'; ctx.fillRect(-4, -20, w / 3 + 4, h / 2 + 20 + wav(2)); star(ctx, w / 6, h / 4 + wav(1), w * 0.07, '#ffffff', '#ffffff', 1);
  ctx.restore(); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore();
};

function andes(ctx, y, o = {}) { // snow-capped cordillera behind Santiago
  const peaks = [[-300, 330], [-60, 420], [160, 360], [360, 470], [600, 400], [820, 500], [1040, 380], [1260, 440], [1460, 360]];
  ctx.beginPath(); ctx.moveTo(-700, y + 400); ctx.lineTo(-700, y);
  for (const [px, ph] of peaks) { ctx.lineTo(px - 130, y - ph * 0.35); ctx.lineTo(px, y - ph); ctx.lineTo(px + 120, y - ph * 0.4); }
  ctx.lineTo(W + 700, y); ctx.lineTo(W + 700, y + 400); ctx.closePath(); fillStroke(ctx, o.col || (o.night ? '#3a3f5a' : '#8d97b0'), 5);
  for (const [px, ph] of peaks) { const s = ph * 0.3; poly(ctx, [[px - s * 0.5, y - ph + s * 0.95], [px, y - ph], [px + s * 0.45, y - ph + s * 1.0], [px + s * 0.15, y - ph + s * 0.75], [px - s * 0.1, y - ph + s * 1.05]], o.night ? '#9aa3c0' : '#f4f6f8', 4); }
}
function colonialRow(ctx, y, o = {}) { // low Santiago buildings: stucco, iron balconies, tiled roofs
  const cols = o.night ? ['#4a4c58', '#525462', '#464858'] : ['#e8d6b0', '#d9b58a', '#efe4cc', '#c9a27a', '#e2c9a0'];
  for (let i = -2; i < 8; i++) {
    if (o.gap && i >= o.gap[0] && i <= o.gap[1]) continue;
    const x = i * 170 - 40, h = 240 + hash(i + 31) * 160, c = cols[(i + 5) % cols.length];
    rr(ctx, x, y - h, 164, h, 2); fillStroke(ctx, c, 5); poly(ctx, [[x - 8, y - h], [x + 172, y - h], [x + 160, y - h - 24], [x + 4, y - h - 24]], o.night ? '#3a2e2a' : '#a8553a', 4);
    for (let j = 0; j < Math.floor((h - 60) / 110); j++) for (let k = 0; k < 2; k++) { const wx = x + 22 + k * 74, wy = y - h + 40 + j * 110; rr(ctx, wx, wy, 46, 70, 3); fillStroke(ctx, o.night ? (hash(i * 7 + j + k) < 0.25 ? '#e8c46a' : '#262a38') : '#6d7f8c', 3); if (j > 0) { ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(wx - 6, wy + 60); ctx.lineTo(wx + 52, wy + 60); for (let q = 0; q < 6; q++) { ctx.moveTo(wx - 4 + q * 11, wy + 60); ctx.lineTo(wx - 4 + q * 11, wy + 76); } ctx.moveTo(wx - 6, wy + 76); ctx.lineTo(wx + 52, wy + 76); ctx.stroke(); } }
  }
}
function moneda(ctx, x, y, s = 1, o = {}) { // La Moneda: long low neoclassical façade, central portal, flag on the roof
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const c = o.night ? '#8a8a8e' : '#ebe6d8', w = 980, h = 320;
  rr(ctx, -w / 2, -h, w, h, 2); fillStroke(ctx, c, 5);
  rr(ctx, -w / 2 - 10, -h - 22, w + 20, 26, 2); fillStroke(ctx, shade(c, -0.08), 5);
  ctx.fillStyle = shade(c, -0.06); for (let k = 0; k < 6; k++) ctx.fillRect(-w / 2, -h + 30 + k * 48, w, 3);
  for (let i = 0; i < 12; i++) { if (i === 5 || i === 6) continue; const wx = -w / 2 + 34 + i * 78; for (const wy of [-h + 50, -h + 190]) { rr(ctx, wx, wy, 44, 84, 3); fillStroke(ctx, o.night ? '#2a3045' : '#5f6f7c', 3); rr(ctx, wx - 6, wy - 12, 56, 12, 2); fillStroke(ctx, shade(c, -0.1), 3); } }
  rr(ctx, -110, -h - 40, 220, h + 40, 2); fillStroke(ctx, shade(c, 0.04), 5);
  for (const cx of [-90, -40, 40, 90]) { rr(ctx, cx - 11, -h + 10, 22, h - 20, 4); fillStroke(ctx, shade(c, 0.12), 4); }
  rr(ctx, -36, -150, 72, 150, 30); fillStroke(ctx, '#4a3424', 5); rr(ctx, -80, -h + 120, 160, 18, 2); fillStroke(ctx, shade(c, -0.12), 4);
  if (o.flag !== false) flagTri(ctx, -6, -h - 210, 110, FLAGS.chile, o.t || 0);
  ctx.restore();
}
function falcon(ctx, x, y, s = 1, col = '#2a2b2e', t = 0, dir = 1) { // anonymous 1970s sedan, unmarked
  ctx.save(); ctx.translate(x, y); ctx.scale(s * dir, s);
  ctx.translate(0, Math.sin(t * 22) * 1.2);
  poly(ctx, [[-230, -40], [-220, -100], [-120, -110], [-70, -170], [90, -170], [140, -110], [230, -100], [240, -40]], col, 5);
  poly(ctx, [[-56, -160], [-6, -160], [-6, -112], [-100, -112]], '#8fa4b4', 4); poly(ctx, [[6, -160], [82, -160], [124, -112], [6, -112]], '#8fa4b4', 4);
  rr(ctx, -236, -54, 476, 20, 8); fillStroke(ctx, '#c9cdd2', 4); rr(ctx, 214, -96, 26, 18, 4); fillStroke(ctx, '#f4e8b0', 3);
  for (const wx of [-140, 150]) { circle(ctx, wx, -30, 38, '#1a1a1a', 5); circle(ctx, wx, -30, 16, '#9a9ea4', 3); }
  ctx.restore();
}
function armyTruck(ctx, x, y, s = 1, t = 0, dir = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s * dir, s); ctx.translate(0, Math.sin(t * 18) * 1.5);
  rr(ctx, -260, -230, 330, 190, 30); fillStroke(ctx, '#5f6448', 5); ctx.strokeStyle = shade('#5f6448', -0.25); ctx.lineWidth = 4; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-260 + k * 82, -228); ctx.lineTo(-260 + k * 82, -42); ctx.stroke(); }
  poly(ctx, [[80, -40], [80, -180], [180, -180], [240, -110], [250, -40]], '#4f5438', 5); poly(ctx, [[100, -165], [170, -165], [215, -112], [100, -112]], '#8fa4b4', 4);
  rr(ctx, -270, -50, 530, 26, 6); fillStroke(ctx, '#2f3226', 4);
  for (const wx of [-170, -60, 170]) { circle(ctx, wx, -20, 40, '#1a1a1a', 5); circle(ctx, wx, -20, 15, '#6b6e5e', 3); }
  ctx.restore();
}
function shack(ctx, x, y, s, col, seed = 0) { // población house: wood planks, corrugated roof
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -110, -170, 220, 170, 2); fillStroke(ctx, col, 5); ctx.strokeStyle = shade(col, -0.2); ctx.lineWidth = 3; for (let k = 1; k < 6; k++) { ctx.beginPath(); ctx.moveTo(-110 + k * 37, -168); ctx.lineTo(-110 + k * 37, -2); ctx.stroke(); }
  poly(ctx, [[-130, -166], [130, -180 + seed * 4], [124, -206], [-124, -196]], '#9aa0a4', 4); ctx.strokeStyle = '#6b7276'; for (let k = 0; k < 10; k++) { ctx.beginPath(); ctx.moveTo(-124 + k * 26, -198); ctx.lineTo(-128 + k * 26, -168); ctx.stroke(); }
  rr(ctx, -30, -110, 60, 110, 3); fillStroke(ctx, '#5a3c26', 4); rr(ctx, 50, -130, 46, 40, 3); fillStroke(ctx, '#3a4250', 3);
  ctx.restore();
}
function containerShip(ctx, x, y, s, t) {
  ctx.save(); ctx.translate(x, y + Math.sin(t * 1.4) * 4); ctx.scale(s, s);
  poly(ctx, [[-460, -60], [430, -60], [380, 40], [-420, 40]], '#2f3f5a', 5); rr(ctx, -460, -72, 890, 16, 4); fillStroke(ctx, '#c8262b', 4);
  const cc = ['#c8573a', '#3f6b8a', '#e0b43c', '#5a8a5a', '#9a4a6a', '#e9e4d8']; const R = rng(5);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) { if (R() < 0.15 && r === 2) continue; rr(ctx, -400 + i * 74, -72 - (r + 1) * 46, 72, 44, 2); fillStroke(ctx, cc[(i * 3 + r) % cc.length], 3); }
  rr(ctx, 290, -250, 110, 190, 4); fillStroke(ctx, '#efece4', 5); for (let k = 0; k < 3; k++) { rr(ctx, 304, -232 + k * 50, 82, 22, 3); fillStroke(ctx, '#5f6f7c', 3); }
  ctx.restore();
}
function rainbowNo(ctx, x, y, s = 1) { // generic campaign-style rainbow above a big « NO »
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -150, -150, 300, 230, 10); fillStroke(ctx, '#f8f5ec', 5);
  ['#d0262b', '#f08a24', '#f2c94c', '#4caf50', '#2e7dd1', '#6a3fa0'].forEach((c, k) => { ctx.beginPath(); ctx.arc(0, -10, 110 - k * 12, Math.PI, 0); ctx.lineWidth = 10; ctx.strokeStyle = c; ctx.stroke(); });
  text(ctx, 'NO', 0, 40, { size: 84, color: '#1d1a19' });
  ctx.restore();
}
function ballotBox(ctx, x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rr(ctx, -110, -170, 220, 170, 6); fillStroke(ctx, '#e9eef2', 5); ctx.fillStyle = 'rgba(160,190,210,0.35)'; ctx.fillRect(-100, -160, 200, 150); rr(ctx, -50, -178, 100, 14, 4); fillStroke(ctx, '#2a2828', 4); rr(ctx, -70, -110, 140, 40, 4); fillStroke(ctx, '#0039a6', 4); text(ctx, 'URNA', 0, -88, { size: 26, color: '#fff' }); ctx.restore(); }

Object.assign(SCENES, {
  santiago(ctx, o, t, layer) {
    const n = o.night, sk = n ? ['#0f1426', '#2d3350'] : o.grey ? ['#8e9298', '#d6d0c4'] : ['#7fb0d8', '#f2e6cc'];
    layer(0, () => { sky(ctx, sk[0], sk[1]); if (n) stars(ctx, 40, 7, t); else if (!o.grey) { sun(ctx, 860, 330, 40); clouds(ctx, t, 6, 'rgba(255,255,255,0.75)'); } });
    layer(0.06, () => andes(ctx, 900, { night: n }));
    layer(0.15, () => { if (o.jets !== undefined) { const k = clamp((t - (o.t0 || 0) - o.jets) / 2.6, 0, 1); if (k > 0 && k < 1) { jet(ctx, lerp(-300, 1400, k), 420 - k * 120, 0.9, '#7a8088'); jet(ctx, lerp(-520, 1180, k), 520 - k * 120, 0.8, '#7a8088'); } } });
    layer(0.3, () => {
      colonialRow(ctx, 1180, { night: n, gap: o.moneda || o.congreso ? [1, 4] : null });
      if (o.moneda) moneda(ctx, 540, 1180, 0.82, { night: n, t, flag: o.flag !== false });
      if (o.congreso) { columnsBuilding(ctx, 540, 1180, 640, 380, { cols: 6, col: n ? '#8a8a8e' : '#e2dccb', text: 'CONGRESO NACIONAL' }); if (o.closed) { const k = o.closed === true ? 1 : prog(t - (o.t0 || 0), o.closed, 0.5, 'back'); ctx.save(); popScale(ctx, 540, 1060, k); rr(ctx, 380, 980, 320, 170, 4); fillStroke(ctx, '#6b4a30', 5); for (const a of [-0.35, 0.35]) { ctx.save(); ctx.translate(540, 1065); ctx.rotate(a); rr(ctx, -200, -14, 400, 28, 4); fillStroke(ctx, '#8a6a42', 4); ctx.restore(); } rr(ctx, 440, 1040, 200, 50, 4); fillStroke(ctx, '#f4efe2', 4); text(ctx, 'CLAUSURADO', 540, 1066, { size: 26, color: RED }); ctx.restore(); } }
      if (o.smoke) { const k = typeof o.smoke === 'number' ? clamp((t - (o.t0 || 0) - o.smoke) / 1.2, 0, 1) : 1; if (k > 0) { ctx.save(); ctx.globalAlpha *= k; smoke(ctx, 420, 900, t, 8, 'rgba(50,48,50,0.55)', 70, 1.2); smoke(ctx, 680, 920, t + 1.3, 7, 'rgba(70,66,66,0.55)', 60, 1); ctx.restore(); } }
      if (o.flag && !o.moneda) flagTri(ctx, 860, 520, 150, FLAGS.chile, t);
      for (const px of o.palms || [60, 1020]) palm(ctx, px, 1200, 0.75, t, px);
    });
    layer(0.6, () => { ground(ctx, 1170, n ? '#2b2d36' : '#9a948a'); ctx.fillStyle = n ? '#363846' : '#b3ab9c'; ctx.fillRect(-700, 1170, W + 1400, 40); if (n || o.lamps) { lampPost(ctx, 110, 1230, true, t); lampPost(ctx, 990, 1230, true, t); } });
    if (n) layer(0, () => { ctx.fillStyle = 'rgba(8,10,30,0.22)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
    if (o.grey) layer(0, () => { ctx.fillStyle = 'rgba(40,40,46,0.12)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  home_cl(ctx, o, t, layer) { // 1970s Chilean family living room
    const n = o.night;
    layer(0.3, () => {
      wallpaper(ctx, o.wall || '#d9b779', 'rgba(140,80,30,0.16)', 1180); ctx.fillStyle = '#9a6a3a'; ctx.fillRect(-600, 1000, W + 1200, 180);
      windowFrame(ctx, 640, 380, 320, 400, { t, night: n, frame: '#efe6d2' });
      ctx.save(); rr(ctx, 650, 390, 300, 380, 2); ctx.clip(); if (!n) { sky(ctx, '#8fbfe0', '#e9e2d0'); } ctx.save(); ctx.translate(800, 760); ctx.scale(0.35, 0.35); ctx.translate(-540, -900); andes(ctx, 900, { night: n }); ctx.restore(); ctx.restore();
      rr(ctx, 640, 380, 320, 400, 4); fillStroke(ctx, null, 6); ctx.beginPath(); ctx.moveTo(800, 380); ctx.lineTo(800, 780); ctx.moveTo(640, 580); ctx.lineTo(960, 580); fillStroke(ctx, null, 6);
      if (o.portrait) portraitFrame(ctx, 260, 520, 170, 210, CAST[o.portrait], { t, face: o.portraitFace || 'smug', frame: '#c9a043', bg: '#3f5a7a' });
      if (o.tv) { rr(ctx, 60, 1000, 320, 26, 4); fillStroke(ctx, '#6b4325'); tvSet(ctx, 220, 1000, 0.9, t, { id: o.tv, action: o.tvAction || 'talk' }); }
      if (o.radio) { rr(ctx, 70, 960, 260, 30, 4); fillStroke(ctx, '#6b4325'); rr(ctx, 110, 850, 180, 110, 16); fillStroke(ctx, '#8a5a32', 5); rr(ctx, 126, 866, 90, 78, 8); fillStroke(ctx, '#d9c9a0', 4); circle(ctx, 250, 880, 14, '#e9e4d8', 3); circle(ctx, 250, 924, 10, '#e9e4d8', 3); for (let k = 0; k < 3; k++) { const ph = (t * 1.2 + k / 3) % 1; ctx.strokeStyle = `rgba(60,40,20,${0.6 * (1 - ph)})`; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(200, 900, 80 + ph * 90, -Math.PI * 0.85, -Math.PI * 0.15); ctx.stroke(); } }
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#7a5a3a'); rr(ctx, 160, 1330, 760, 220, 14); fillStroke(ctx, '#5a3a2a', 0); });
    layer(0, () => { ctx.fillStyle = `rgba(10,14,30,${n ? 0.22 : 0.05})`; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  poblacion(ctx, o, t, layer) { // working-class neighbourhood at dusk
    layer(0, () => { sky(ctx, '#3a3f66', '#e89a6a'); });
    layer(0.06, () => andes(ctx, 920, { col: '#5a5a7a' }));
    layer(0.3, () => { const cs = ['#c88a5a', '#7a9ab0', '#d9c07a', '#a86a5a', '#8aa07a']; for (let i = -1; i < 7; i++) shack(ctx, i * 180 + 40, 1180 - (i % 2) * 20, 0.95, cs[(i + 3) % 5], i); limb(ctx, [[-100, 760], [1200, 720]], 3, '#222', 0); if (o.banner) { rr(ctx, 200, 680, 680, 90, 6); fillStroke(ctx, '#f4efe2', 5); text(ctx, o.banner, 540, 728, { size: 40, color: RED }); } if (o.smoke) smoke(ctx, 900, 1040, t, 6, 'rgba(60,55,55,0.5)', 60, 0.8); });
    layer(0.6, () => { ground(ctx, 1170, '#8a7a66'); ctx.fillStyle = '#a08f78'; ctx.fillRect(-700, 1170, W + 1400, 40); });
    layer(0, () => { ctx.fillStyle = 'rgba(40,20,40,0.12)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  port_cl(ctx, o, t, layer) { // container port (opening to world trade)
    layer(0, () => { sky(ctx, '#7fb0d8', '#f2e6cc'); clouds(ctx, t, 3); });
    layer(0.08, () => { hills(ctx, 860, 120, '#9a9a7a', 4, 4); ctx.fillStyle = '#3f7fa8'; ctx.fillRect(-700, 860, W + 1400, 320); ctx.strokeStyle = 'rgba(255,255,255,0.4)'; ctx.lineWidth = 4; for (let k = 0; k < 6; k++) { ctx.beginPath(); ctx.moveTo(-600 + ((t * 30 + k * 260) % 2200), 920 + k * 38); ctx.lineTo(-500 + ((t * 30 + k * 260) % 2200), 920 + k * 38); ctx.stroke(); } });
    layer(0.25, () => { const sx = o.ship !== undefined ? lerp(1500, 520, prog(t - (o.t0 || 0), o.ship, 3.5, 'out3')) : 520; containerShip(ctx, sx, 1040, 0.8, t); crane(ctx, 960, 1180, 0.55, t, 2); crane(ctx, 120, 1180, 0.5, t, 5); });
    layer(0.6, () => { ground(ctx, 1170, '#8e8a82'); const cc = ['#c8573a', '#3f6b8a', '#e0b43c', '#5a8a5a']; for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) { rr(ctx, -60 + i * 110 + r * 30, 1170 - (r + 1) * 56, 106, 54, 2); fillStroke(ctx, cc[(i + r) % 4], 4); } });
  },
  vote(ctx, o, t, layer) { // 1988 polling station in a school classroom
    layer(0.3, () => {
      wallpaper(ctx, '#d8d2b8', null, 1180); ctx.fillStyle = '#8a9a7a'; ctx.fillRect(-600, 1000, W + 1200, 180);
      rr(ctx, 90, 620, 380, 240, 6); fillStroke(ctx, '#2f4a3a', 6); text(ctx, '5 · X · 1988', 280, 710, { size: 40, color: '#e9e4d8' }); text(ctx, 'PLEBISCITO', 280, 780, { size: 34, color: '#e9e4d8' });
      rr(ctx, 680, 340, 260, 680, 4); fillStroke(ctx, '#3f5a8a', 5); ctx.strokeStyle = shade('#3f5a8a', -0.25); ctx.lineWidth = 4; for (let k = 1; k < 6; k++) { ctx.beginPath(); ctx.moveTo(680 + k * 43, 344); ctx.lineTo(680 + k * 43 + Math.sin(t + k) * 4, 1016); ctx.stroke(); }
      if (o.posters !== false) rainbowNo(ctx, 575, 640, 0.5);
      if (o.flag) flagTri(ctx, 960, 520, 100, FLAGS.chile, t, false);
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#8a7250'); });
  },
  congreso_v(ctx, o, t, layer) { // Valparaíso: new Congress building, March 1990
    layer(0, () => { sky(ctx, '#7fb0d8', '#f2e6cc'); clouds(ctx, t, 2); });
    layer(0.08, () => { hills(ctx, 900, 220, '#b8a888', 7, 4); const R = rng(4); for (let i = 0; i < 26; i++) { const x = -200 + i * 60, y = 760 + R() * 140; rr(ctx, x, y, 46, 40, 2); fillStroke(ctx, ['#e0b43c', '#c8573a', '#7a9ab0', '#efe6d2', '#8aa07a'][i % 5], 3); } });
    layer(0.3, () => { for (const sx of [-1, 1]) { rr(ctx, 540 + sx * 250 - 170, 560, 340, 620, 4); fillStroke(ctx, '#d9d4c7', 5); for (let j = 0; j < 9; j++) { ctx.fillStyle = '#6d7f8c'; ctx.fillRect(540 + sx * 250 - 150, 590 + j * 64, 300, 24); } } poly(ctx, [[390, 1180], [390, 800], [540, 680], [690, 800], [690, 1180]], '#e9e4d8', 5); rr(ctx, 470, 940, 140, 240, 60); fillStroke(ctx, '#4a5a6a', 5); flagTri(ctx, 240, 380, 120, FLAGS.chile, t); flagTri(ctx, 780, 380, 120, FLAGS.chile, t + 1); });
    layer(0.6, () => { ground(ctx, 1170, '#a09888'); ctx.fillStyle = '#c0b6a2'; ctx.fillRect(-700, 1170, W + 1400, 40); });
  },
});

Object.assign(EXTRA_PROPS, {
  falcon(ctx, p, t) { const k = p.dur ? prog(t, p.t0 || 0, p.dur, p.ease || 'out3') : 1; const x = lerp(p.x0 ?? p.x, p.x1 ?? p.x, k); falcon(ctx, x, p.y, p.s || 1, p.col || '#2a2b2e', k > 0 && k < 1 ? t : 0, (p.x1 ?? p.x) < (p.x0 ?? p.x) ? -1 : 1); },
  armyTruck(ctx, p, t) { const k = p.dur ? prog(t, p.t0 || 0, p.dur, p.ease || 'out3') : 1; armyTruck(ctx, lerp(p.x0 ?? p.x, p.x1 ?? p.x, k), p.y, p.s || 1, t, p.dir || 1); },
  tankCl(ctx, p, t) { const k = p.dur ? prog(t, p.t0 || 0, p.dur, 'out3') : 1; tank(ctx, lerp(p.x0 ?? p.x, p.x1 ?? p.x, k), p.y, p.s || 0.8, '#5f6448', t, { flip: p.flip }); },
  ballotBox(ctx, p, t) { ballotBox(ctx, p.x, p.y, p.s || 1); if (p.drop !== undefined && t > p.drop) { const k = prog(t, p.drop, 0.6, 'in'); if (k < 1) { ctx.save(); ctx.translate(p.x, p.y - (p.s || 1) * 178 - (1 - k) * 160); ctx.rotate(-0.1); rr(ctx, -30, -60, 60, 70, 3); fillStroke(ctx, '#f6f1e6', 4); ctx.restore(); } } },
  rainbowNo(ctx, p, t) { const t0 = p.t0 || 0; if (t < t0) return; const a = prog(t, t0, 0.35, 'back'); ctx.save(); popScale(ctx, p.x, p.y, a); rainbowNo(ctx, p.x, p.y, p.s || 1); ctx.restore(); },
  missing(ctx, p, t) { // portraits of the disappeared held up by relatives: « ¿DÓNDE ESTÁN? »
    const ids = p.ids || [], n = ids.length, w = p.w || 230, h = p.h || 290, gap = p.gap || 30, x0 = p.x - ((n - 1) * (w + gap)) / 2;
    ids.forEach((id, i) => { const t0 = (p.t0 || 0) + i * (p.step ?? 0.25); if (t < t0) return; const a = prog(t, t0, 0.35, 'back'); const cx = x0 + i * (w + gap), cy = p.y + Math.sin(t * 1.6 + i) * 6; ctx.save(); popScale(ctx, cx, cy, a); limb(ctx, [[cx, cy + h / 2], [cx, cy + h / 2 + 160]], 10, '#8a6a42', 4); portraitFrame(ctx, cx, cy, w, h, CAST[id], { t, face: 'neutral', frame: '#f2ecdf', bg: '#9a948a', gray: true }); ctx.restore(); });
    if (p.text && t > (p.textT ?? p.t0 ?? 0)) { const a = prog(t, p.textT ?? p.t0 ?? 0, 0.3, 'back'); ctx.save(); popScale(ctx, p.x, p.y - h / 2 - 70, a); text(ctx, p.text, p.x, p.y - h / 2 - 70, { size: p.size || 52, color: '#f4efe6' }); ctx.restore(); }
  },
  chartUp(ctx, p, t) { // simple rising line chart (no invented figures)
    const t0 = p.t0 || 0; if (t < t0) return; const w = p.w || 600, h = p.h || 380, x = p.x - w / 2, y = p.y - h / 2;
    const a = prog(t, t0, 0.3, 'out3'); ctx.save(); ctx.globalAlpha *= a;
    rr(ctx, x - 30, y - 80, w + 60, h + 130, 16); fillStroke(ctx, '#f6f1e6', 5); text(ctx, p.title || '', p.x, y - 30, { size: 40, color: p.color || RED });
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + h); ctx.lineTo(x + w, y + h); fillStroke(ctx, null, 5);
    const pts = p.pts || [0.2, 0.25, 0.22, 0.3, 0.55, 0.85, 0.95], k = prog(t, t0 + 0.2, p.dur || 1.6, 'io'), m = (pts.length - 1) * k;
    ctx.beginPath(); for (let i = 0; i <= Math.floor(m); i++) { const px = x + i * w / (pts.length - 1), py = y + h - pts[i] * h; i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
    const f = m - Math.floor(m), i0 = Math.floor(m); if (i0 < pts.length - 1) ctx.lineTo(x + (i0 + f) * w / (pts.length - 1), y + h - lerp(pts[i0], pts[i0 + 1], f) * h);
    ctx.lineWidth = 12; ctx.strokeStyle = p.color || RED; ctx.stroke();
    (p.ticks || []).forEach((tk, i) => text(ctx, tk, x + i * w / ((p.ticks.length - 1) || 1), y + h + 30, { size: 22, font: F_UI, weight: 800, color: '#5a4f42' }));
    ctx.restore();
  },
  bars(ctx, p, t) { // two results bars (real 1988 results only)
    const t0 = p.t0 || 0; if (t < t0) return; const items = p.items || [], w = p.w || 640, bh = p.bh || 90;
    items.forEach((it, i) => { const y = p.y + i * (bh + 40), k = prog(t, t0 + i * 0.2, p.dur || 1.2, 'out3'); rr(ctx, p.x - w / 2, y, w, bh, 12); fillStroke(ctx, 'rgba(22,17,16,0.85)', 4); rr(ctx, p.x - w / 2, y, Math.max(1, w * it.v / 100 * k), bh, 12); fillStroke(ctx, it.c, 4); text(ctx, it.label, p.x - w / 2 + 90, y + bh / 2 + 2, { size: 44, color: '#fff' }); text(ctx, `${Math.round(it.v * k)} %`, p.x + w / 2 - 90, y + bh / 2 + 2, { size: 44, color: '#fff' }); });
  },
});
