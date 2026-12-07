// Props: flat, thick-outlined icons. Each draws with its base (bottom-centre) at (0,0) unless noted.
'use strict';
(() => {
const { ink, rrect, box, circ, ell, poly, line, shade, INK, E, FPS, redX } = window.CORE;
const F = (w, s) => `${w} ${s}px Montserrat`;
function txt(ctx, s, x, y, size, col = INK, w = 800) { ctx.font = F(w, size); ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y); }

const P = {};
P.tent = (c, o) => {
  const col = o.color || '#E0763A';
  poly(c, [[-170, 0], [0, -230], [170, 0]], col);
  poly(c, [[-170, 0], [0, -230], [-40, 0]], shade(col, -0.15));
  poly(c, [[-25, 0], [0, -120], [25, 0]], '#3A2A22', 5);
  line(c, 0, -230, 0, -262, 6);
};
P.sleepingbag = (c) => { rrect(c, -150, -46, 300, 46, 22); ink(c, '#5A7FB8'); line(c, -60, -44, -60, -2, 4); };
P.boxes = (c) => { box(c, -120, -110, 130, 110, '#C99B64'); box(c, 0, -80, 110, 80, '#D8AC74'); box(c, -80, -190, 100, 80, '#C99B64'); line(c, -120, -80, 10, -80, 4); };
P.mattress = (c) => { box(c, -160, -40, 320, 40, '#D9D3C4', 14); line(c, -60, -36, -60, -4, 3); line(c, 60, -36, 60, -4, 3); };
P.car = (c, o) => {
  const col = o.color || '#8A8F98';
  c.beginPath(); c.moveTo(-190, -40); c.lineTo(-190, -95); c.quadraticCurveTo(-185, -110, -160, -112); c.lineTo(-110, -118); c.lineTo(-70, -175);
  c.lineTo(80, -175); c.lineTo(130, -118); c.lineTo(180, -110); c.quadraticCurveTo(195, -105, 195, -80); c.lineTo(195, -40); c.closePath(); ink(c, col);
  poly(c, [[-55, -122], [-28, -160], [20, -160], [20, -122]], '#BFE0F2', 5);
  poly(c, [[34, -122], [34, -160], [74, -160], [102, -122]], '#BFE0F2', 5);
  for (const x of [-110, 115]) { circ(c, x, -38, 38, '#2A2A30'); circ(c, x, -38, 15, '#BDBDC4', 4); }
  if (o.sleeping) { rrect(c, -50, -150, 70, 28, 12); ink(c, '#5A7FB8', 4); }
};
P.bridge = (c) => {
  box(c, -560, -620, 1120, 120, '#9A9AA6', 0);
  for (let x = -520; x < 560; x += 80) line(c, x, -620, x, -500, 3, shade('#9A9AA6', -0.3));
  for (const x of [-420, 420]) box(c, x - 60, -500, 120, 500, '#8C8C98', 0);
  c.beginPath(); c.moveTo(-360, 0); c.lineTo(-360, -360); c.quadraticCurveTo(0, -560, 360, -360); c.lineTo(360, 0); ink(c, null, 6);
};
P.building = (c, o) => {
  const w = o.w || 380, h = o.h || 520, col = o.color || '#C9B9A6';
  box(c, -w / 2, -h, w, h, col, 4);
  const cols = Math.floor((w - 40) / 90), rows = Math.floor((h - 170) / 110);
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const x = -w / 2 + 30 + i * ((w - 60) / cols) + 10, y = -h + 40 + j * 110;
    box(c, x, y, (w - 60) / cols - 20, 70, o.lit && ((i + j) % 2) ? '#F7D77A' : '#9FC4DE', 3, 4);
  }
  box(c, -45, -120, 90, 120, '#6B4A2E', 4, 5);
  if (o.sign) {
    c.font = F(900, 40); const tw = c.measureText(o.sign).width + 40;
    box(c, -tw / 2, -175, tw, 56, o.signColor || '#2F5DA8', 6, 5); txt(c, o.sign, 0, -146, 40, '#fff', 900);
  }
};
P.sofa = (c, o) => {
  const col = o.color || '#B5574B';
  box(c, -190, -150, 380, 90, shade(col, -0.1), 20); box(c, -200, -80, 400, 70, col, 16);
  box(c, -225, -130, 50, 120, col, 18); box(c, 175, -130, 50, 120, col, 18);
  line(c, -180, -10, -180, 0, 8); line(c, 180, -10, 180, 0, 8);
};
P.phone = (c, o) => {
  const s = o.big ? 1 : 0.4;
  c.save(); c.scale(s, s);
  box(c, -150, -560, 300, 560, '#26262E', 40, 8);
  box(c, -125, -520, 250, 470, o.screen || '#7FB4E6', 14, 4);
  if (o.cracked) { line(c, -90, -500, 10, -330, 4, '#fff'); line(c, 10, -330, -40, -180, 4, '#fff'); line(c, 10, -330, 90, -260, 4, '#fff'); }
  (o.icons || []).forEach((ic, i) => { box(c, -100, -490 + i * 135, 200, 105, ic.color || '#fff', 14, 4); txt(c, ic.text, 0, -437 + i * 135, ic.size || 50, ic.textColor || INK, 900); });
  circ(c, 0, -28, 12, '#3A3A44', 4);
  c.restore();
};
P.clock = (c, o) => {
  const r = o.r || 90, t = o.time || [9, 0];
  circ(c, 0, -r, r, '#F7F4EC'); circ(c, 0, -r, r - 14, null, 0);
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; line(c, Math.cos(a) * (r - 18), -r + Math.sin(a) * (r - 18), Math.cos(a) * (r - 28), -r + Math.sin(a) * (r - 28), 4); }
  const spin = o.spin ? o._t * o.spin : 0;
  const ha = ((t[0] % 12) + t[1] / 60) / 12 * Math.PI * 2 - Math.PI / 2 + spin / 12, ma = t[1] / 60 * Math.PI * 2 - Math.PI / 2 + spin;
  line(c, 0, -r, Math.cos(ha) * r * 0.5, -r + Math.sin(ha) * r * 0.5, 8);
  line(c, 0, -r, Math.cos(ma) * r * 0.75, -r + Math.sin(ma) * r * 0.75, 6);
  circ(c, 0, -r, 7, INK, 0);
};
P.digital = (c, o) => { box(c, -130, -90, 260, 90, '#1F1F24', 12); txt(c, o.text || '23:40', 0, -44, 58, '#FF4B3E', 900); };
P.fridge = (c, o) => {
  box(c, -85, -380, 170, 380, '#ECECEC', 12); line(c, -85, -250, 85, -250, 5);
  line(c, 60, -330, 60, -280, 7); line(c, 60, -220, 60, -140, 7);
};
P.stove = (c) => { box(c, -90, -200, 180, 200, '#ECECEC', 8); box(c, -65, -150, 130, 100, '#3A3A40', 6, 4); for (const x of [-45, 45]) ell(c, x, -205, 30, 8, '#555', 4); };
P.washer = (c) => { box(c, -90, -200, 180, 200, '#F2F2F2', 10); circ(c, 0, -95, 58, '#BFE0F2', 6); circ(c, 0, -95, 36, null, 4); line(c, -70, -178, -30, -178, 5); };
P.coin = (c, o) => { circ(c, 0, -o.r || -50, o.r || 50, '#F2C542'); circ(c, 0, -(o.r || 50), (o.r || 50) * 0.7, null, 4); txt(c, o.text || '€', 0, -(o.r || 50) + 2, (o.r || 50) * 0.75, '#9A6B10', 900); };
P.calendar = (c, o) => {
  box(c, -95, -210, 190, 210, '#fff', 12); box(c, -95, -210, 190, 60, '#E0453A', 12, 5);
  txt(c, (o.head || 'MOIS').toUpperCase(), 0, -180, 28, '#fff', 900); txt(c, o.text || '30', 0, -82, 84, INK, 900);
  for (const x of [-50, 50]) { line(c, x, -228, x, -196, 9); }
};
P.stand = (c, o) => {
  box(c, -230, -170, 460, 170, o.color || '#F2C542', 6); box(c, -250, -200, 500, 40, '#E9E1D0', 6, 5);
  box(c, -190, -140, 380, 60, '#fff', 8, 4); txt(c, (o.text || '').toUpperCase(), 0, -110, o.size || 34, '#C8372D', 900);
  line(c, -220, -200, -220, -360, 7); line(c, 220, -200, 220, -360, 7);
  poly(c, [[-260, -360], [260, -360], [230, -420], [-230, -420]], '#E0453A', 5);
  for (let x = -200; x <= 200; x += 100) line(c, x, -360, x + 10, -420, 3);
};
P.foodbag = (c) => { poly(c, [[-60, 0], [-70, -150], [70, -150], [60, 0]], '#E2C99A'); ell(c, -30, -160, 20, 16, '#E36B3B', 4); circ(c, 18, -168, 18, '#7DBB4F', 4); rrect(c, -10, -195, 22, 45, 4); ink(c, '#F2E6C8', 4); };
P.battery = (c, o) => {
  const lv = o.level ?? (o._t !== undefined ? E.clamp(0.1 + o._t * 0.35) : 0.5);
  box(c, -110, -120, 220, 120, '#fff', 16); box(c, 110, -80, 20, 40, INK, 4, 0);
  const col = lv < 0.25 ? '#E0453A' : lv < 0.6 ? '#F2C542' : '#4FB35A';
  box(c, -95, -105, 190 * lv, 90, col, 8, 0);
  if (o.charging) { poly(c, [[10, -112], [-24, -55], [4, -55], [-8, -8], [30, -70], [0, -70]], '#FFE14D', 4); }
};
P.outlet = (c) => { box(c, -60, -120, 120, 120, '#F4F4F4', 14); for (const x of [-20, 20]) circ(c, x, -60, 9, INK, 0); };
P.house = (c, o) => {
  const col = o.color || '#E9D9B8';
  box(c, -170, -240, 340, 240, col, 4); poly(c, [[-200, -230], [0, -380], [200, -230]], o.roof || '#C8473A');
  box(c, -40, -130, 80, 130, '#7A5233', 4, 5); for (const x of [-120, 70]) box(c, x, -190, 60, 60, '#9FC4DE', 3, 5);
};
P.hlm = (c, o) => P.building(c, Object.assign({ w: 420, h: 760, color: '#D8CFC2' }, o));
P.briefcase = (c) => { box(c, -90, -130, 180, 130, '#7A5233', 12); box(c, -35, -155, 70, 28, null, 8, 6); line(c, -90, -80, 90, -80, 5); };
P.card = (c) => { box(c, -120, -150, 240, 150, '#2F5DA8', 16); box(c, -90, -110, 50, 36, '#F2C542', 6, 4); line(c, -90, -40, 60, -40, 6, '#fff'); };
P.envelope = (c, o) => {
  box(c, -150, -200, 300, 200, '#F4E9D2', 6); poly(c, [[-150, -200], [0, -90], [150, -200]], '#EADCC0', 5, false);
  if (o.text) txt(c, o.text.toUpperCase(), 0, -40, 34, INK, 900);
};
P.shower = (c) => { line(c, 0, 0, 0, -330, 10); line(c, 0, -330, 70, -330, 10); poly(c, [[50, -330], [120, -300], [20, -300]], '#BDBDC4', 5); for (const x of [40, 70, 100]) line(c, x, -280, x - 6, -240, 5, '#6FB0E0'); };
P.bed = (c) => { box(c, -180, -80, 360, 60, '#5A7FB8', 10); box(c, -180, -30, 360, 30, '#8B5E3C', 4); box(c, -170, -120, 110, 44, '#fff', 16, 5); line(c, -180, 0, -180, 20, 8); line(c, 180, 0, 180, 20, 8); };
P.domino = (c, o) => {
  const ang = o.fall !== undefined ? E.clamp((o._t - o.fall) / 0.35) * 72 : 0;
  c.save(); c.rotate(ang * Math.PI / 180);
  box(c, -45, -210, 90, 210, '#F7F4EC', 10); line(c, -40, -105, 40, -105, 5); circ(c, 0, -160, 10, INK, 0); circ(c, 0, -55, 10, INK, 0);
  c.restore();
  if (o.text) { c.save(); c.font = F(800, 26); c.fillStyle = '#fff'; c.textAlign = 'center'; c.lineWidth = 6; c.strokeStyle = INK; c.strokeText(o.text, 0, 40); c.fillText(o.text, 0, 40); c.restore(); }
};
P.chalkboard = (c, o) => {
  box(c, -300, -380, 600, 380, '#2F6B4A', 6, 10); box(c, -300, -380, 600, 380, null, 6, 6);
  if (o.title) txt(c, o.title.toUpperCase(), 0, -320, 52, '#F4F4EC', 800);
  if (o.bars) {
    o.bars.forEach((v, i) => { const g = o._t !== undefined ? E.clamp((o._t - 0.3 - i * 0.12) / 0.4) : 1; const bh = v * 220 * g; const x = -220 + i * 95; box(c, x, -40 - bh, 60, bh, ['#E0453A', '#F2C542', '#4FB35A', '#5EA0E0', '#B07CD8'][i % 5], 3, 4); });
  }
  if (o.magnifier) { c.save(); c.translate(-120, -170); circ(c, 0, 0, 60, 'rgba(220,240,255,0.35)', 8); line(c, 42, 42, 95, 95, 14); c.restore(); }
};
P.plate = (c, o) => { ell(c, 0, -30, 150, 40, '#F7F7F7'); ell(c, 0, -32, 100, 24, null, 4); line(c, -200, -60, -200, 10, 7); line(c, 200, -60, 200, 10, 7); };
P.ladder = (c, o) => { const h = o.h || 600; line(c, -70, 0, -70, -h, 12); line(c, 70, 0, 70, -h, 12); line(c, -70, 0, -70, -h, 6, '#C99B64'); line(c, 70, 0, 70, -h, 6, '#C99B64'); for (let y = -60; y > -h; y -= 90) { line(c, -70, y, 70, y, 10); line(c, -70, y, 70, y, 4, '#C99B64'); } };
P.key = (c) => { circ(c, -70, -60, 46, '#F2C542'); circ(c, -70, -60, 18, '#fff', 5); box(c, -26, -72, 150, 24, '#F2C542', 6); box(c, 90, -48, 18, 36, '#F2C542', 3, 5); box(c, 60, -48, 18, 28, '#F2C542', 3, 5); };
P.lamp = (c) => { line(c, 0, 0, 0, -520, 12); line(c, 0, -520, 60, -540, 10); poly(c, [[30, -545], [100, -545], [85, -515], [45, -515]], '#3A3A44', 5); ell(c, 65, -505, 26, 10, '#FFE69A', 0); };
P.glow = (c, o) => { const g = c.createRadialGradient(0, 0, 10, 0, 0, o.r || 260); g.addColorStop(0, 'rgba(255,230,150,0.55)'); g.addColorStop(1, 'rgba(255,230,150,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, o.r || 260, 0, Math.PI * 2); c.fill(); };
P.fire = (c, o) => { const w = Math.sin((o._t || 0) * 14) * 6; for (const x of [-50, 0, 50]) line(c, x - 30, -10, x + 30, -30, 14, '#7A5233'); poly(c, [[-50, -20], [-20 + w, -140], [0, -80], [20 - w, -170], [50, -20]], '#F28C28', 5); poly(c, [[-25, -20], [0 + w, -90], [25, -20]], '#FFD23F', 4); };
P.bin = (c) => { poly(c, [[-80, 0], [-95, -220], [95, -220], [80, 0]], '#4F8B5A'); box(c, -105, -245, 210, 30, '#3E7449', 8, 5); };
P.arrow = (c, o) => {
  const L = o.len || 200, col = o.color || '#E0453A';
  c.save(); c.rotate((o.rot || 0) * Math.PI / 180);
  poly(c, [[0, -22], [L - 60, -22], [L - 60, -55], [L, 0], [L - 60, 55], [L - 60, 22], [0, 22]], col, 6);
  c.restore();
};
P.cycle = (c, o) => {
  // circular arrows (closed loop)
  const r = o.r || 260, col = o.color || '#E0453A', spin = (o._t || 0) * 0.6;
  for (let k = 0; k < 2; k++) {
    const a0 = spin + k * Math.PI + 0.35, a1 = a0 + Math.PI - 0.7;
    c.beginPath(); c.arc(0, 0, r, a0, a1); c.lineWidth = 46; c.strokeStyle = INK; c.lineCap = 'butt'; c.stroke();
    c.beginPath(); c.arc(0, 0, r, a0, a1); c.lineWidth = 32; c.strokeStyle = col; c.stroke();
    const hx = Math.cos(a1) * r, hy = Math.sin(a1) * r, tx = -Math.sin(a1), ty = Math.cos(a1);
    poly(c, [[hx + Math.cos(a1) * 50, hy + Math.sin(a1) * 50], [hx - Math.cos(a1) * 50, hy - Math.sin(a1) * 50], [hx + tx * 70, hy + ty * 70]], col, 6);
  }
};
P.bars = (c, o) => {
  // vertical bar chart with labels, grows in
  const vals = o.values || [1, 2], labels = o.labels || [], max = Math.max(...vals), H = o.h || 520, bw = o.bw || 170, gap = o.gap || 90;
  const total = vals.length * bw + (vals.length - 1) * gap;
  vals.forEach((v, i) => {
    const g = E.clamp(((o._t || 0) - (o.stagger || 0.5) * i) / 0.6);
    const h = H * v / max * E.out(g), x = -total / 2 + i * (bw + gap);
    if (h > 2) box(c, x, -h, bw, h, (o.colors || ['#9FB0C8', '#E0453A'])[i % 2], 4);
    if (labels[i]) { c.font = F(900, 46); c.textAlign = 'center'; c.lineWidth = 10; c.strokeStyle = INK; c.strokeText(labels[i], x + bw / 2, 50); c.fillStyle = '#fff'; c.fillText(labels[i], x + bw / 2, 50); }
  });
  line(c, -total / 2 - 40, 0, total / 2 + 40, 0, 8);
};
P.mailbox = (c) => { line(c, 0, 0, 0, -200, 12); box(c, -80, -330, 160, 130, '#3F6FB8', 40); box(c, -50, -280, 100, 16, INK, 6, 0); };
P.hands = (c) => { for (const s of [-1, 1]) { c.save(); c.scale(s, 1); rrect(c, 40, -40, 170, 50, 22); ink(c, '#C68E5E'); rrect(c, 160, -52, 80, 74, 26); ink(c, '#4AA69F', 5); c.restore(); } };
P.question = (c, o) => { c.font = F(900, o.size || 200); c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.lineWidth = 22; c.strokeStyle = INK; c.lineJoin = 'round'; c.strokeText('?', 0, 0); c.fillStyle = o.color || '#F2C542'; c.fillText('?', 0, 0); };
P.redx = (c, o) => redX(c, 0, -60 * (o.s || 1), o.s || 1);
P.check = (c, o) => { circ(c, 0, -50, 50, '#4FB35A'); line(c, -24, -50, -6, -30, 12, '#fff'); line(c, -6, -30, 26, -72, 12, '#fff'); };
P.pin = (c) => { c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(-50, -70, -50, -100); c.arc(0, -100, 50, Math.PI, 0); c.quadraticCurveTo(50, -70, 0, 0); ink(c, '#E0453A'); circ(c, 0, -100, 18, '#fff', 4); };
P.franceMap = (c, o) => {
  const pts = [[-40, -400], [60, -380], [130, -330], [230, -300], [250, -230], [200, -150], [230, -60], [210, 20], [120, 40], [80, 120], [-20, 130], [-120, 110], [-150, 40], [-180, -60], [-160, -140], [-250, -200], [-260, -240], [-150, -260], [-110, -330]];
  poly(c, pts.map(([x, y]) => [x * (o.s || 1), y * (o.s || 1)]), o.color || '#9FC8E8', 7);
};
P.shadowFig = (c, o) => { // looming dark silhouette with yellow eyes
  c.save(); c.globalAlpha = o.alpha ?? 0.9;
  c.fillStyle = '#1E1E26'; c.beginPath(); c.arc(0, -280, 80, 0, Math.PI * 2); c.fill(); rrect(c, -70, -205, 140, 205, 30); c.fill();
  c.restore(); for (const s of [-1, 1]) ell(c, s * 28, -285, 12, 7, '#FFD23F', 0);
};


P.hourglass = (c, o) => {
  const lv = o.level ?? 0;
  box(c, -110, -40, 220, 40, '#7A5233', 8); box(c, -110, -400, 220, 40, '#7A5233', 8);
  c.beginPath(); c.moveTo(-80, -360); c.lineTo(80, -360); c.quadraticCurveTo(80, -260, 12, -205); c.quadraticCurveTo(80, -150, 80, -40);
  c.lineTo(-80, -40); c.quadraticCurveTo(-80, -150, -12, -205); c.quadraticCurveTo(-80, -260, -80, -360); c.closePath(); ink(c, 'rgba(215,236,250,0.9)', 6);
  if (lv > 0) { const h = 150 * lv; c.save(); c.beginPath(); c.moveTo(-75, -45); c.lineTo(75, -45); c.lineTo(75, -45 - h); c.lineTo(-75, -45 - h); c.closePath(); c.fillStyle = '#F2C542'; c.fill(); c.restore(); }
  line(c, -110, -360, -110, -40, 8); line(c, 110, -360, 110, -40, 8);
};
P.piggy = (c, o) => {
  ell(c, 0, -110, 130, 95, '#F5A6B8'); circ(c, 118, -120, 30, '#F5A6B8', 5); circ(c, 110, -124, 5, INK, 0); circ(c, 126, -124, 5, INK, 0);
  circ(c, 60, -165, 7, INK, 0); poly(c, [[20, -200], [40, -240], [60, -195]], '#F5A6B8', 5);
  for (const x of [-70, 60]) box(c, x - 18, -40, 36, 40, '#F5A6B8', 6, 5);
  box(c, -40, -208, 80, 12, INK, 5, 0);
  if (o.text) { c.font = '900 50px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 10; c.strokeStyle = INK; c.strokeText(o.text, -10, -110); c.fillStyle = o.textColor || '#fff'; c.fillText(o.text, -10, -110); }
};
P.bolt = (c) => { poly(c, [[20, -230], [-70, -100], [-5, -100], [-30, 0], [70, -140], [5, -140]], '#F2C542'); };
P.fridgeOpen = (c, o) => {
  box(c, -110, -400, 220, 400, '#ECECEC', 12); box(c, -92, -380, 184, 360, '#F8FBFF', 6, 4);
  for (const y of [-280, -170, -70]) line(c, -92, y, 92, y, 4);
  const full = o.empty === undefined || o._t < o.empty;
  if (full) {
    box(c, -80, -350, 60, 70, '#E36B3B', 6, 4); box(c, -10, -340, 40, 60, '#F4F1EA', 6, 4); circ(c, 60, -305, 24, '#7DBB4F', 4);
    box(c, -80, -245, 90, 70, '#F2C542', 6, 4); box(c, 25, -255, 55, 80, '#5EA0E0', 6, 4);
    circ(c, -50, -110, 30, '#E0453A', 4); box(c, 0, -150, 75, 75, '#F4F1EA', 6, 4);
  } else { box(c, 20, -120, 40, 45, '#F4F1EA', 6, 4); }
  box(c, 110, -400, 46, 400, '#DCDCDC', 10);
};
P.parasol = (c) => { line(c, 0, 0, 20, -330, 9); c.beginPath(); c.moveTo(-190, -300); c.quadraticCurveTo(20, -470, 230, -300); c.closePath(); ink(c, '#E0453A'); for (const x of [-120, -40, 40, 120]) line(c, 20, -400, x + 30, -300, 4); };
P.cake = (c) => { box(c, -120, -130, 240, 130, '#F5A6B8', 14); box(c, -120, -150, 240, 40, '#FFF6E6', 14, 5); for (const x of [-60, 0, 60]) { box(c, x - 7, -210, 14, 60, '#5EA0E0', 3, 4); ell(c, x, -222, 8, 13, '#FFD23F', 3); } };
P.rope = (c, o) => { const w = o.w || 1200; line(c, -w / 2, 0, w / 2, 0, 10); line(c, -w / 2, 0, w / 2, 0, 5, '#C99B64'); for (const s of [-1, 1]) box(c, s * w / 2 - 20, 0, 40, 900, '#7A5233', 4); };
P.pie = (c, o) => {
  const r = o.r || 230, frac = o.frac ?? 0.9, g = E.clamp((o._t || 0) / 0.8), cy = -r;
  circ(c, 0, cy, r, o.rest || '#F4F1EA');
  c.beginPath(); c.moveTo(0, cy); c.arc(0, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * frac * E.out(g)); c.closePath(); ink(c, o.color || '#F28C28');
  circ(c, 0, cy, r, null);
};
P.thermo = (c) => { box(c, -22, -260, 44, 220, '#fff', 22); circ(c, 0, -40, 40, '#E0453A'); box(c, -10, -230, 20, 190, '#E0453A', 8, 0); };
P.bill = (c, o) => { box(c, -130, -190, 260, 190, '#F7F4EC', 6); c.font = '900 34px Montserrat'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = o.color || '#C8372D'; c.fillText((o.text || 'FACTURE').toUpperCase(), 0, -150); for (const y of [-105, -75, -45]) line(c, -95, y, 95, y, 4, '#B8B0A0'); };

window.PROPS = P;
})();
