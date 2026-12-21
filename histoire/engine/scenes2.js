// Extra sets & props: Germany 1933–1945 (Berlin, Reichstag, school, library, street at night, cellar, ruins, memorial).
'use strict';
window.EXTRA_PROPS = window.EXTRA_PROPS || {};

function flagTri(ctx, x, y, w, cols, t, pole = true) { // waving tricolour flag on a pole
  const h = w * 0.6;
  if (pole) limb(ctx, [[x, y + h + 260], [x, y - 20]], 10, '#6b5a48', 4);
  ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); ctx.moveTo(0, 0);
  const wav = i => Math.sin(t * 4 + i * 0.8) * 7 * i / 10;
  for (let i = 0; i <= 10; i++) ctx.lineTo(i * w / 10, wav(i));
  for (let i = 10; i >= 0; i--) ctx.lineTo(i * w / 10, h + wav(i));
  ctx.closePath(); ctx.save(); ctx.clip();
  const nb = cols.length; cols.forEach((c, k) => { ctx.fillStyle = c; ctx.fillRect(-10, k * h / nb - 12, w + 20, h / nb + 24); });
  ctx.restore(); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore();
}
const FLAGS = { weimar: ['#1d1d1d', '#d0262b', '#f2c335'], empire: ['#1d1d1d', '#f4f1ea', '#d0262b'], france: null };

function columnsBuilding(ctx, x, y, w, h, o = {}) { // neoclassical facade
  const c = o.col || '#d8cdb3';
  rr(ctx, x - w / 2, y - h, w, h, 2); fillStroke(ctx, c);
  poly(ctx, [[x - w / 2 - 20, y - h], [x, y - h - h * 0.28], [x + w / 2 + 20, y - h]], shade(c, -0.06));
  const n = o.cols || 6;
  for (let i = 0; i < n; i++) { const cx = x - w / 2 + 40 + i * (w - 80) / (n - 1); rr(ctx, cx - 16, y - h + 30, 32, h - 60, 4); fillStroke(ctx, shade(c, 0.12), 4); }
  rr(ctx, x - w / 2 - 10, y - 30, w + 20, 30, 2); fillStroke(ctx, shade(c, -0.1), 4);
  if (o.dome) { ctx.beginPath(); ctx.ellipse(x, y - h - h * 0.28, w * 0.2, w * 0.17, 0, Math.PI, Math.PI * 2); ctx.closePath(); fillStroke(ctx, o.domeC || '#7f9a8e'); ctx.strokeStyle = INK; ctx.lineWidth = 3; for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(x + i * w * 0.05, y - h - h * 0.28); ctx.lineTo(x + i * w * 0.02, y - h - h * 0.28 - w * 0.16); ctx.stroke(); } }
  if (o.text) text(ctx, o.text, x, y - h + 18, { size: 22, font: F_UI, weight: 800, color: '#5a4f42', spacing: 2 });
}
function brandenburg(ctx, x, y, s = 1, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); const c = o.col || '#d9ccad';
  rr(ctx, -330, -420, 660, 70, 2); fillStroke(ctx, c); rr(ctx, -300, -470, 600, 50, 2); fillStroke(ctx, shade(c, 0.06));
  for (let i = 0; i < 6; i++) { const cx = -290 + i * 116; rr(ctx, cx - 18, -350, 36, 350, 3); fillStroke(ctx, shade(c, 0.1), 4); }
  if (!o.broken) { rr(ctx, -80, -540, 160, 70, 6); fillStroke(ctx, '#6f8f7f'); for (let i = -1; i <= 2; i++) { ellipse(ctx, -60 + i * 40, -560, 16, 26, '#6f8f7f', 4); } }
  ctx.restore();
}
function flames(ctx, x, y, w, h, t, seed = 1) { // stylised animated fire
  for (let i = 0; i < 9; i++) {
    const fx = x - w / 2 + (i + 0.5) * w / 9, ph = t * (6 + hash(i + seed) * 4) + i;
    const fh = h * (0.55 + 0.45 * Math.abs(Math.sin(ph))) * (0.6 + 0.4 * hash(i * 3 + seed));
    for (const [col, k] of [['#e8431f', 1], ['#f59a23', 0.7], ['#ffe066', 0.4]]) {
      ctx.beginPath(); ctx.moveTo(fx - w / 18 * k * 1.6, y); ctx.quadraticCurveTo(fx - w / 18 * k, y - fh * k * 0.6, fx + Math.sin(ph * 1.3) * 10, y - fh * k); ctx.quadraticCurveTo(fx + w / 18 * k, y - fh * k * 0.6, fx + w / 18 * k * 1.6, y); ctx.closePath(); ctx.fillStyle = col; ctx.fill();
    }
  }
}
function smoke(ctx, x, y, t, n = 7, col = 'rgba(60,55,55,0.55)', rise = 90, spread = 1) {
  for (let i = 0; i < n; i++) { const ph = ((t * 0.25 + i / n) % 1); ctx.fillStyle = col.replace(/[\d.]+\)$/, `${(0.55 * (1 - ph)).toFixed(2)})`); ctx.beginPath(); ctx.arc(x + Math.sin(i * 2 + t) * 40 * spread + ph * 60 * spread, y - ph * rise * 9, 50 + ph * 140, 0, Math.PI * 2); ctx.fill(); }
}
function searchlights(ctx, t, n = 4, y = 1300) { for (let i = 0; i < n; i++) { const x = 100 + i * 300, a = Math.sin(t * (0.5 + i * 0.13) + i * 2) * 0.45; ctx.save(); ctx.translate(x, y); ctx.rotate(a); const g = ctx.createLinearGradient(0, 0, 0, -1600); g.addColorStop(0, 'rgba(230,235,255,0.45)'); g.addColorStop(1, 'rgba(230,235,255,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-14, 0); ctx.lineTo(-110, -1600); ctx.lineTo(110, -1600); ctx.lineTo(14, 0); ctx.fill(); ctx.restore(); } }
function plane(ctx, x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#15171f'; ctx.beginPath(); ctx.ellipse(0, 0, 90, 14, 0, 0, Math.PI * 2); ctx.fill(); ctx.beginPath(); ctx.moveTo(-10, 0); ctx.lineTo(-40, -70); ctx.lineTo(-10, -70); ctx.lineTo(30, 0); ctx.lineTo(-10, 70); ctx.lineTo(-40, 70); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(-80, 0); ctx.lineTo(-100, -26); ctx.lineTo(-88, 0); ctx.lineTo(-100, 26); ctx.closePath(); ctx.fill(); ctx.restore(); }
function ruinBlock(ctx, x, y, w, h, seed, col = '#8b8478') { // jagged broken building
  const R = rng(seed); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - h * (0.6 + R() * 0.4));
  for (let i = 1; i <= 6; i++) ctx.lineTo(x + i * w / 6, y - h * (0.3 + R() * 0.7)); ctx.lineTo(x + w, y); ctx.closePath(); fillStroke(ctx, col);
  ctx.save(); ctx.clip(); for (let i = 0; i < 4; i++) for (let j = 0; j < 6; j++) { rr(ctx, x + 18 + i * (w - 36) / 4, y - h + 30 + j * 80, (w - 36) / 4 - 16, 50, 2); fillStroke(ctx, '#2b2626', 3); } ctx.restore();
}
function rubble(ctx, y, seed, col = '#7a7268') { const R = rng(seed); for (let i = 0; i < 40; i++) { const x = R() * (W + 600) - 300, r = 20 + R() * 50; poly(ctx, [[x - r, y + 40], [x - r * 0.4, y - r * 0.7], [x + r * 0.6, y - r * 0.4], [x + r, y + 40]], shade(col, (R() - 0.5) * 0.3), 4); } }
function bookshelf(ctx, x, y, w, h, o = {}) {
  rr(ctx, x - w / 2, y - h, w, h, 4); fillStroke(ctx, '#6b4325');
  const rows = 5, R = rng(o.seed || 3), cols = ['#8e2a2a', '#2f4f6f', '#3f6b45', '#b08a38', '#5a3a6a', '#c8b48a', '#7a3d22'];
  for (let r = 0; r < rows; r++) {
    const yy = y - h + 20 + r * (h - 30) / rows, sh = (h - 30) / rows;
    rr(ctx, x - w / 2 + 10, yy + sh - 10, w - 20, 12, 2); fillStroke(ctx, '#4a2e18', 3);
    let bx = x - w / 2 + 18;
    while (bx < x + w / 2 - 40) { const bw = 18 + R() * 16, bh = sh - 26 - R() * 20, gone = o.gaps && R() < o.gaps; if (!gone) { rr(ctx, bx, yy + sh - 10 - bh, bw, bh, 2); fillStroke(ctx, cols[Math.floor(R() * cols.length)], 3); } bx += bw + 3; }
  }
}
function blackboard(ctx, x, y, w, h, txt) { rr(ctx, x - w / 2 - 16, y - 16, w + 32, h + 32, 6); fillStroke(ctx, '#8a5d3b'); rr(ctx, x - w / 2, y, w, h, 4); fillStroke(ctx, '#2f4a3a'); (txt || []).forEach((l, i) => text(ctx, l, x, y + 70 + i * 66, { size: 44, color: '#e9efe8', font: F_UI, weight: 800 })); }
function shopFront(ctx, x, y, w, o = {}) {
  rr(ctx, x - w / 2, y - 520, w, 520, 2); fillStroke(ctx, o.col || '#b9a27e');
  rr(ctx, x - w / 2 + 20, y - 500, w - 40, 70, 4); fillStroke(ctx, '#2f3a4a'); text(ctx, o.sign || 'GESCHÄFT', x, y - 464, { size: 34, color: '#e9dfc5', font: F_UI, weight: 800, spacing: 3 });
  rr(ctx, x - w / 2 + 30, y - 400, w * 0.55, 300, 4); fillStroke(ctx, o.broken ? '#1b1f2a' : '#9fc0d6');
  if (o.broken) { ctx.strokeStyle = '#c9d6e2'; ctx.lineWidth = 4; const cx = x - w / 2 + 30 + w * 0.27, cy = y - 260; for (let i = 0; i < 9; i++) { const a = i * 0.7; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(a) * 160, cy + Math.sin(a) * 140); ctx.stroke(); } poly(ctx, [[x - w / 2 + 30, y - 400], [x - w / 2 + 120, y - 400], [x - w / 2 + 30, y - 300]], '#9fc0d6', 3); }
  rr(ctx, x + w * 0.2, y - 400, w * 0.22, 400, 4); fillStroke(ctx, '#5a3a22');
}
function candle(ctx, x, y, t, s = 1, seed = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const g = ctx.createRadialGradient(0, -130, 4, 0, -130, 150); g.addColorStop(0, 'rgba(255,210,120,0.45)'); g.addColorStop(1, 'rgba(255,210,120,0)'); ctx.fillStyle = g; ctx.fillRect(-150, -280, 300, 300);
  rr(ctx, -24, -100, 48, 100, 6); fillStroke(ctx, '#efe7d6', 4); limb(ctx, [[0, -100], [0, -112]], 3, '#222', 0);
  const fl = 1 + Math.sin(t * 13 + seed) * 0.08 + Math.sin(t * 7.3 + seed * 2) * 0.06;
  ctx.save(); ctx.translate(0, -114); ctx.scale(1, fl); ctx.beginPath(); ctx.moveTo(0, -42); ctx.quadraticCurveTo(16, -10, 0, 4); ctx.quadraticCurveTo(-16, -10, 0, -42); ctx.fillStyle = '#ffcf5a'; ctx.fill(); ctx.beginPath(); ctx.moveTo(0, -24); ctx.quadraticCurveTo(7, -6, 0, 2); ctx.quadraticCurveTo(-7, -6, 0, -24); ctx.fillStyle = '#fff4c4'; ctx.fill(); ctx.restore();
  ctx.restore();
}

Object.assign(SCENES, {
  berlin(ctx, o, t, layer) {
    const n = o.night;
    layer(0, () => { sky(ctx, n ? '#101628' : (o.grey ? '#9aa0a8' : '#a9c8de'), n ? '#2b3350' : (o.grey ? '#d8d4ca' : '#efe6cf')); if (n) { stars(ctx, 50, 5, t); circle(ctx, 850, 380, 40, '#efe9d2', 0); } else clouds(ctx, t, 4); });
    layer(0.12, () => { if (o.gate !== false) brandenburg(ctx, 540, 1030, 0.75, { col: n ? '#6a6658' : '#d9ccad' }); if (o.flag) flagTri(ctx, 470, 450, 140, FLAGS[o.flag], t); });
    layer(0.35, () => { for (let i = -2; i < 8; i++) { if (o.gate !== false && i >= 1 && i <= 3) continue; facade(ctx, i * 200 - 80, 1180, 190, 360 + hash(i + 7) * 160, { night: n, seed: i + 2, col: n ? '#4a4a60' : ['#d8c3a0', '#c9b08a', '#e2d2b0', '#bfa486'][(i + 4) % 4] }); } });
    layer(0.7, () => { ground(ctx, 1170, n ? '#2b2d3a' : '#9a958a'); ctx.fillStyle = n ? '#363849' : '#aaa596'; ctx.fillRect(-700, 1170, W + 1400, 50); if (n) { lampPost(ctx, 110, 1230, true, t); lampPost(ctx, 990, 1230, true, t); } });
  },
  reichstag(ctx, o, t, layer) {
    const n = o.night !== false;
    layer(0, () => { sky(ctx, n ? '#1a1220' : '#a9c8de', n ? (o.fire ? '#6b2a1a' : '#2b3350') : '#efe6cf'); if (n) stars(ctx, 40, 2, t); });
    layer(0.2, () => {
      columnsBuilding(ctx, 540, 1100, 820, 420, { dome: true, cols: 6, text: 'DEM DEUTSCHEN VOLKE', col: n ? '#8f846c' : '#d8cdb3', domeC: n ? '#55665e' : '#8fa89b' });
      if (o.flag) flagTri(ctx, 860, 380, 130, FLAGS[o.flag], t);
      if (o.fire) { const k = typeof o.fire === 'number' ? prog(t - (o.t0 || 0), o.fire, 1.2, 'out') : 1; ctx.save(); ctx.globalAlpha = k; smoke(ctx, 540, 520, t, 8, 'rgba(40,35,35,0.55)', 80, 1.4); flames(ctx, 540, 560, 360 * k, 330 * k, t, 2); flames(ctx, 540, 1010, 700 * k, 220 * k, t, 5); ctx.restore(); }
    });
    layer(0.65, () => { ground(ctx, 1100, n ? '#2e2a2c' : '#9a958a'); if (o.fire) { const g = ctx.createRadialGradient(540, 900, 50, 540, 900, 900); g.addColorStop(0, 'rgba(255,120,40,0.35)'); g.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); } });
  },
  apartment(ctx, o, t, layer) { // ordinary 1930s Berlin flat
    layer(0.3, () => { wallpaper(ctx, o.wall || '#d9c7a0', 'rgba(140,100,60,0.18)', 1180); windowFrame(ctx, 640, 380, 300, 400, { t, night: o.night }); if (o.radio !== false) { rr(ctx, 90, 820, 300, 26, 4); fillStroke(ctx, '#6b4325'); EXTRA_PROPS.radio(ctx, { x: 240, y: 820, s: 0.8, on: o.radioOn }, t); } if (o.photo) portraitFrame(ctx, 250, 520, 150, 180, CAST[o.photo], { t, face: 'happy', frame: '#8a6a42', bg: '#cdbf9b' }); });
    layer(0.6, () => { floorBoards(ctx, 1180, '#8b6542'); rr(ctx, 120, 1320, 840, 260, 20); fillStroke(ctx, '#9a3a32', 0); });
    if (o.night) layer(0, () => { ctx.fillStyle = 'rgba(10,14,40,0.3)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  classroom(ctx, o, t, layer) {
    layer(0.3, () => { wallpaper(ctx, '#d6cfae', null, 1180); ctx.fillStyle = '#9c8f6a'; ctx.fillRect(-600, 980, W + 1200, 200); blackboard(ctx, 540, 420, 640, 340, o.board || ['DEUTSCH', 'RECHNEN', 'GESCHICHTE']); if (o.portrait) portraitFrame(ctx, 940, 520, 120, 150, CAST[o.portrait], { t, face: 'stern', frame: '#7a5a3a', bg: '#6b5a48' }); });
    layer(0.6, () => { floorBoards(ctx, 1180, '#8b6542'); });
  },
  library(ctx, o, t, layer) {
    layer(0.3, () => { wallpaper(ctx, '#5a4632', null, 1180); bookshelf(ctx, 230, 1180, 380, 820, { seed: 2, gaps: o.gaps }); bookshelf(ctx, 850, 1180, 380, 820, { seed: 5, gaps: o.gaps }); });
    layer(0.6, () => { floorBoards(ctx, 1180, '#6b4a30'); });
  },
  street_night(ctx, o, t, layer) { // shop street, November 1938
    layer(0, () => { sky(ctx, '#0f1324', '#2b2440'); stars(ctx, 40, 7, t); });
    layer(0.25, () => { if (o.smoke) { smoke(ctx, 820, 700, t, 8, 'rgba(70,60,60,0.5)', 60); const g = ctx.createRadialGradient(820, 900, 30, 820, 900, 500); g.addColorStop(0, 'rgba(255,120,50,0.35)'); g.addColorStop(1, 'rgba(255,120,50,0)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); } for (let i = -1; i < 7; i++) facade(ctx, i * 200 - 40, 1000, 190, 380 + hash(i) * 160, { night: true, seed: i + 30, col: '#3d3a52', litRatio: 0.2 }); });
    layer(0.55, () => { ground(ctx, 1180, '#2b2a33'); shopFront(ctx, 300, 1180, 520, { broken: o.broken, sign: o.sign1 || 'BUCHHANDLUNG', col: '#6a5a4a' }); shopFront(ctx, 860, 1180, 520, { broken: o.broken, sign: o.sign2 || 'SCHNEIDEREI', col: '#5a4f45' }); lampPost(ctx, 590, 1200, true, t); if (o.broken) { const R = rng(4); for (let i = 0; i < 26; i++) { const x = R() * 1080, y = 1200 + R() * 140, r = 10 + R() * 22; poly(ctx, [[x, y], [x + r, y + r * 0.3], [x + r * 0.2, y + r * 0.8]], 'rgba(200,220,240,0.8)', 2); } } });
  },
  cellar(ctx, o, t, layer) {
    const flash = o.bombs ? Math.max(0, Math.sin(t * 2.3) ** 30) : 0;
    layer(0.3, () => { wallpaper(ctx, '#5a5048', null, 1180); ctx.strokeStyle = 'rgba(0,0,0,0.25)'; ctx.lineWidth = 4; for (let y = -600; y < 1180; y += 60) for (let x = -600 + (y / 60 % 2) * 60; x < W + 600; x += 120) ctx.strokeRect(x, y, 120, 60); limb(ctx, [[540, -100], [540, 360]], 4, '#222', 0); circle(ctx, 540, 380, 26, '#ffe39a', 4); const g = ctx.createRadialGradient(540, 380, 10, 540, 500, 700); g.addColorStop(0, 'rgba(255,220,140,0.35)'); g.addColorStop(1, 'rgba(255,220,140,0)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
    layer(0.6, () => { floorBoards(ctx, 1180, '#4a423a'); rr(ctx, 120, 1000, 840, 40, 4); fillStroke(ctx, '#6b4a30'); });
    layer(0, () => { ctx.fillStyle = `rgba(0,0,0,${0.25 - flash * 0.2})`; ctx.fillRect(-600, -600, W + 1200, H + 1200); if (flash > 0.05) { ctx.fillStyle = `rgba(255,200,140,${flash * 0.25})`; ctx.fillRect(-600, -600, W + 1200, H + 1200); } });
  },
  bombing(ctx, o, t, layer) {
    layer(0, () => { sky(ctx, '#0b0e1a', '#3a2230'); searchlights(ctx, t, 4, 1250); });
    layer(0.2, () => { for (let i = 0; i < 6; i++) { const x = ((t * 70 + i * 260) % 1700) - 300; plane(ctx, x, 360 + (i % 3) * 120, 0.55 + (i % 2) * 0.2); } });
    layer(0.4, () => { const R = rng(9); ctx.fillStyle = '#121320'; for (let i = -2; i < 10; i++) { const h = 300 + R() * 300; ctx.fillRect(i * 140 - 100, 1180 - h, 130, h); } for (let i = 0; i < 3; i++) { const ph = (t * 0.7 + i / 3) % 1, x = 200 + i * 340, a = 0.55 * Math.sin(ph * Math.PI), r = 160 + ph * 260; const g = ctx.createRadialGradient(x, 1150, 10, x, 1150, r); g.addColorStop(0, `rgba(255,190,110,${a})`); g.addColorStop(1, 'rgba(255,120,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, 1150 - r, r * 2, r * 2); smoke(ctx, x, 1100, t + i * 3, 4, 'rgba(40,35,40,0.5)', 50); } });
    layer(0.7, () => { ground(ctx, 1180, '#1a1a22'); });
  },
  tracks(ctx, o, t, layer) { // grey railway into the fog (deportations)
    layer(0, () => { sky(ctx, '#5c5f66', '#b9b8b2'); });
    layer(0.3, () => { ctx.fillStyle = 'rgba(80,80,80,0.5)'; for (let i = 0; i < 9; i++) ctx.fillRect(i * 140 - 40, 820 + (i % 3) * 20, 18, 260); });
    layer(0.6, () => { ground(ctx, 1080, '#7c7a72'); ctx.fillStyle = '#5c5a54'; ctx.beginPath(); ctx.moveTo(380, H + 200); ctx.lineTo(520, 1080); ctx.lineTo(560, 1080); ctx.lineTo(700, H + 200); ctx.fill(); for (let k = 0; k < 18; k++) { const yy = 1080 + Math.pow(k / 17, 2) * 900, ww = 40 + Math.pow(k / 17, 2) * 400; ctx.fillStyle = '#4a3a2c'; ctx.fillRect(540 - ww / 2, yy, ww, 6 + k); } ctx.strokeStyle = '#2d2d2d'; ctx.lineWidth = 8; for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(540 + s * 12, 1080); ctx.lineTo(540 + s * 220, H + 200); ctx.stroke(); } });
    layer(0, () => { const g = vgrad(ctx, 600, 1300, [[0, 'rgba(200,200,195,0.0)'], [0.5, 'rgba(200,200,195,0.55)'], [1, 'rgba(200,200,195,0)']]); ctx.fillStyle = g; ctx.fillRect(-600, 600, W + 1200, 700); });
  },
  memorial(ctx, o, t, layer) {
    layer(0, () => { const g = ctx.createRadialGradient(540, 1000, 80, 540, 1000, 1300); g.addColorStop(0, '#2b2420'); g.addColorStop(1, '#070606'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
    layer(0.6, () => { const R = rng(3); const n = o.candles ?? 14; for (let i = 0; i < n; i++) { const row = i % 3, x = 120 + ((i * 197) % 860) + (R() - 0.5) * 40, y = (o.candleY ?? 1240) + row * 90; candle(ctx, x, y + 120, t, 0.75 + row * 0.15, i); } });
  },
  ruins(ctx, o, t, layer) {
    layer(0, () => { sky(ctx, '#6f6b68', '#c9b9a0'); });
    layer(0.15, () => { if (o.gate) brandenburg(ctx, 540, 1000, 0.7, { col: '#8a826f', broken: true }); smoke(ctx, 250, 800, t, 6, 'rgba(70,65,60,0.5)', 60); smoke(ctx, 860, 760, t + 2, 6, 'rgba(70,65,60,0.5)', 60); });
    layer(0.35, () => { for (let i = -1; i < 6; i++) { if (o.gate && (i === 2)) continue; ruinBlock(ctx, i * 220 - 60, 1120, 200, 420 + hash(i + 3) * 200, i + 10, ['#8b8478', '#7d766a', '#958b7b'][(i + 3) % 3]); } });
    layer(0.65, () => { ground(ctx, 1140, '#7e776c'); rubble(ctx, 1160, 4); if (o.whiteflag) { limb(ctx, [[880, 1150], [880, 760]], 8, '#6b5a48', 4); const wv = Math.sin(t * 4) * 8; ctx.beginPath(); ctx.moveTo(880, 770); ctx.quadraticCurveTo(940, 760 + wv, 1010, 775); ctx.lineTo(1010, 860); ctx.quadraticCurveTo(940, 850 + wv, 880, 860); ctx.closePath(); fillStroke(ctx, '#f4f1ea', 5); } });
  },
});

Object.assign(EXTRA_PROPS, {
  radio(ctx, p, t) { // Volksempfänger-style radio with sound waves
    ctx.save(); ctx.translate(p.x, p.y); const s = p.s || 1; ctx.scale(s, s);
    rr(ctx, -120, -230, 240, 230, 18); fillStroke(ctx, '#3a2a20'); ctx.beginPath(); ctx.arc(0, -140, 70, 0, Math.PI * 2); fillStroke(ctx, '#c9b48a', 5);
    ctx.strokeStyle = '#8a7350'; ctx.lineWidth = 3; for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(-60, -140 + i * 16); ctx.lineTo(60, -140 + i * 16); ctx.stroke(); }
    circle(ctx, -50, -36, 14, '#c9b48a', 4); circle(ctx, 50, -36, 14, '#c9b48a', 4);
    if (p.on !== false) for (let k = 0; k < 3; k++) { const ph = (t * 1.6 + k / 3) % 1; ctx.strokeStyle = `rgba(255,255,255,${0.8 * (1 - ph)})`; ctx.lineWidth = 7; for (const sd of [-1, 1]) { ctx.beginPath(); ctx.arc(0, -140, 110 + ph * 160, sd > 0 ? -0.6 : Math.PI - 0.6, sd > 0 ? 0.6 : Math.PI + 0.6); ctx.stroke(); } }
    ctx.restore();
  },
  fire(ctx, p, t) { const k = p.t0 !== undefined ? prog(t, p.t0, 0.8, 'out') : 1; if (k <= 0) return; ctx.save(); ctx.globalAlpha *= k; smoke(ctx, p.x, p.y - p.h * 0.6, t, 6, 'rgba(40,35,35,0.5)', 70); flames(ctx, p.x, p.y, p.w * k, p.h * k, t, p.seed || 1); ctx.restore(); },
  candles(ctx, p, t) { for (let i = 0; i < (p.n || 5); i++) { const k = p.t0 !== undefined ? prog(t, p.t0 + i * (p.step || 0.25), 0.4, 'out') : 1; if (k <= 0) continue; ctx.save(); ctx.globalAlpha *= k; candle(ctx, p.x + (i - ((p.n || 5) - 1) / 2) * (p.dx || 150), p.y + (i % 2) * 40, t, p.s || 1, i); ctx.restore(); } },
  crate(ctx, p, t) { rr(ctx, p.x - 130, p.y - 150, 260, 150, 6); fillStroke(ctx, '#a07a4a'); ctx.strokeStyle = INK; ctx.lineWidth = 4; for (let i = 1; i < 3; i++) { ctx.beginPath(); ctx.moveTo(p.x - 130, p.y - i * 50); ctx.lineTo(p.x + 130, p.y - i * 50); ctx.stroke(); } const n = Math.floor((p.fill ? prog(t, p.fill[0], p.fill[1], 'lin') : 1) * 6); for (let i = 0; i < n; i++) { rr(ctx, p.x - 110 + i * 36, p.y - 210 + (i % 2) * 10, 30, 70, 3); fillStroke(ctx, ['#8e2a2a', '#2f4f6f', '#3f6b45', '#b08a38'][i % 4], 3); } if (p.text) text(ctx, p.text, p.x, p.y - 75, { size: 30, color: INK }); },
  shelf(ctx, p, t) { bookshelf(ctx, p.x, p.y, p.w || 380, p.h || 700, p); },
  newspaper(ctx, p, t) {
    const t0 = p.t0 || 0; if (t < t0) return; const k = prog(t, t0, 0.45, 'out3'), spin = (1 - k) * 4;
    ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(spin + (p.rot || -4) * Math.PI / 180); ctx.scale(0.2 + 0.8 * k, 0.2 + 0.8 * k);
    const w = p.w || 620, h = p.h || 800; rr(ctx, -w / 2, -h / 2, w, h, 4); fillStroke(ctx, '#ece6d6', 6);
    text(ctx, p.name || 'BERLINER ZEITUNG', 0, -h / 2 + 60, { size: 44, color: INK, font: F_UI, weight: 800 }); ctx.beginPath(); ctx.moveTo(-w / 2 + 30, -h / 2 + 100); ctx.lineTo(w / 2 - 30, -h / 2 + 100); fillStroke(ctx, null, 4);
    text(ctx, p.head || '', 0, -h / 2 + 170, { size: fitSize(ctx, p.head || '', w - 60, 70), color: INK });
    rr(ctx, -w / 2 + 30, -h / 2 + 230, w * 0.45, 260, 3); fillStroke(ctx, '#bdb6a6', 4);
    ctx.strokeStyle = '#9a917f'; ctx.lineWidth = 4; for (let i = 0; i < 12; i++) { const yy = -h / 2 + 240 + i * 40; const x0 = i < 7 ? w * 0.05 : -w / 2 + 30; ctx.beginPath(); ctx.moveTo(x0, yy); ctx.lineTo(w / 2 - 30, yy); ctx.stroke(); }
    if (p.censor !== undefined && t > p.censor) { const c = prog(t, p.censor, 0.5, 'out'); ctx.fillStyle = INK; for (let i = 0; i < 6; i++) ctx.fillRect(w * 0.05, -h / 2 + 228 + i * 40, (w * 0.45 - 30) * clamp(c * 6 - i, 0, 1), 26); }
    ctx.restore();
  },
  card(ctx, p, t) { // timeline card (title + year), optional cross-out
    const t0 = p.t0 || 0; if (t < t0) return; const a = prog(t, t0, 0.3, 'back'); const w = p.w || 300, h = p.h || 180;
    ctx.save(); popScale(ctx, p.x, p.y, a); rr(ctx, p.x - w / 2, p.y - h / 2, w, h, 16); ctx.fillStyle = p.bg || 'rgba(22,17,16,0.92)'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = p.border || '#6b5a48'; ctx.stroke();
    text(ctx, p.title, p.x, p.y - 18, { size: fitSize(ctx, p.title, w - 30, p.size || 44), color: p.color || '#fff' });
    if (p.sub) text(ctx, p.sub, p.x, p.y + 42, { size: 24, font: F_UI, weight: 800, color: '#bfb3a3', spacing: 2 });
    if (p.cross !== undefined && t > p.cross) { const c = prog(t, p.cross, 0.25, 'out'); ctx.strokeStyle = RED; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(p.x - w / 2 + 20, p.y + h / 2 - 20); ctx.lineTo(p.x - w / 2 + 20 + (w - 40) * c, p.y + h / 2 - 20 - (h - 40) * c); ctx.stroke(); }
    ctx.restore();
  },
  arrow(ctx, p, t) { const t0 = p.t0 || 0; if (t < t0) return; const k = prog(t, t0, 0.3, 'out'); const x1 = lerp(p.x0, p.x1, k), y1 = lerp(p.y0, p.y1, k); limb(ctx, [[p.x0, p.y0], [x1, y1]], 10, p.color || '#e9dfc5', 4); const a = Math.atan2(p.y1 - p.y0, p.x1 - p.x0); poly(ctx, [[x1 + Math.cos(a) * 20, y1 + Math.sin(a) * 20], [x1 + Math.cos(a + 2.4) * 30, y1 + Math.sin(a + 2.4) * 30], [x1 + Math.cos(a - 2.4) * 30, y1 + Math.sin(a - 2.4) * 30]], p.color || '#e9dfc5', 4); },
  tricolor(ctx, p, t) { const k = p.t0 !== undefined ? prog(t, p.t0, 0.3, 'back') : 1; ctx.save(); popScale(ctx, p.x, p.y, k); flagTri(ctx, p.x, p.y, p.w || 200, FLAGS[p.flag] || p.cols, t); ctx.restore(); },
  queue(ctx, p, t) { /* handled via actors */ },
  bombflash(ctx, p, t) { const ph = (t * 0.8) % 1; ctx.fillStyle = `rgba(255,170,80,${0.4 * Math.max(0, Math.sin(ph * Math.PI)) ** 4})`; ctx.fillRect(-600, -600, W + 1200, H + 1200); },
});
