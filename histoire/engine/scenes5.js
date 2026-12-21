// Extra sets & props: Romania 1965–1989 (Bucharest blocks, cold flat, empty shop, Securitate listening room,
// People's House construction, Timișoara, Central Committee balcony, helicopter, trial room).
'use strict';

const ROMANIA = ['#002b7f', '#fcd116', '#ce1126']; ROMANIA.vertical = true; ROMANIA.arms = true;
const ROMANIA_HOLE = ['#002b7f', '#fcd116', '#ce1126']; ROMANIA_HOLE.vertical = true; ROMANIA_HOLE.hole = true;
FLAGS.romania = ROMANIA; FLAGS.romania_hole = ROMANIA_HOLE;
const _flagTri5 = flagTri;
flagTri = function (ctx, x, y, w, cols, t, pole = true) {
  if (!cols || !cols.vertical) return _flagTri5(ctx, x, y, w, cols, t, pole);
  const h = w * 0.66;
  if (pole) limb(ctx, [[x, y + h + 260], [x, y - 20]], 10, '#6b5a48', 4);
  const wav = i => Math.sin(t * 4 + i * 0.8) * 7 * i / 10;
  ctx.save(); ctx.translate(x, y);
  ctx.beginPath(); ctx.moveTo(0, 0); for (let i = 0; i <= 10; i++) ctx.lineTo(i * w / 10, wav(i)); for (let i = 10; i >= 0; i--) ctx.lineTo(i * w / 10, h + wav(i)); ctx.closePath();
  ctx.save(); ctx.clip(); cols.forEach((c, k) => { ctx.fillStyle = c; ctx.fillRect(k * w / 3 - 2, -20, w / 3 + 4, h + 40); });
  const cx = w / 2, cy = h / 2 + wav(5);
  if (cols.arms) { // simplified socialist coat of arms: wheat wreath, blue sky, red star
    ellipse(ctx, cx, cy, w * 0.11, w * 0.13, '#3f7a4a', 2); ellipse(ctx, cx, cy - 2, w * 0.07, w * 0.08, '#6aa0d8', 2); star(ctx, cx, cy - w * 0.13, w * 0.03, '#d0262b', '#d0262b', 1);
    ctx.strokeStyle = '#d9a53a'; ctx.lineWidth = Math.max(2, w * 0.015); for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(cx, cy, w * 0.12, Math.PI / 2 + s * 0.3, Math.PI / 2 + s * 2.2, s < 0); ctx.stroke(); }
  }
  if (cols.hole) { ctx.globalCompositeOperation = 'destination-out'; ellipse(ctx, cx, cy, w * 0.11, w * 0.13, '#000', 0); ctx.globalCompositeOperation = 'source-over'; ctx.beginPath(); ctx.ellipse(cx, cy, w * 0.11, w * 0.13, 0, 0, Math.PI * 2); ctx.lineWidth = 3; ctx.strokeStyle = INK; ctx.stroke(); }
  ctx.restore(); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore();
};

function panelBlock(ctx, x, y, w, h, o = {}) { // grey prefab apartment block with balconies
  const c = o.col || '#b9b6ae';
  rr(ctx, x, y - h, w, h, 2); fillStroke(ctx, c, 5);
  const cols = Math.max(2, Math.floor(w / 64)), rows = Math.max(3, Math.floor((h - 40) / 64)), R = rng(o.seed || 3);
  for (let j = 0; j < rows; j++) { ctx.strokeStyle = shade(c, -0.12); ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y - h + 20 + j * 64); ctx.lineTo(x + w, y - h + 20 + j * 64); ctx.stroke();
    for (let i = 0; i < cols; i++) { const wx = x + 12 + i * (w - 24) / cols, ww = (w - 24) / cols - 14; const lit = o.night && R() < (o.lit ?? 0.15); rr(ctx, wx, y - h + 30 + j * 64, ww, 36, 2); fillStroke(ctx, lit ? '#e8c46a' : (o.night ? '#262a38' : '#7d8c99'), 3); if (i % 2 === 0 && !o.night) { rr(ctx, wx - 4, y - h + 58 + j * 64, ww + 8, 12, 2); fillStroke(ctx, shade(c, -0.18), 3); } } }
}
function palace(ctx, x, y, s, prog1 = 1, o = {}) { // Palace of the Parliament: stepped colossal façade, growing with prog1
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const c = o.col || '#e9e2cf', tiers = [[1400, 260], [1100, 200], [800, 160], [460, 130]];
  let yy = 0; tiers.forEach(([w, h], k) => {
    const k1 = clamp(prog1 * 4 - k, 0, 1); if (k1 <= 0) return; const hh = h * k1;
    rr(ctx, -w / 2, yy - hh, w, hh, 2); fillStroke(ctx, k1 < 1 ? '#bdb5a2' : c, 5);
    if (k1 >= 1) { ctx.fillStyle = shade(c, -0.25); for (let i = 0; i < w / 40; i++) ctx.fillRect(-w / 2 + 16 + i * 40, yy - h + 24, 18, h - 48); }
    else { ctx.strokeStyle = '#6b5a48'; ctx.lineWidth = 4; for (let i = 0; i <= w / 60; i++) { ctx.beginPath(); ctx.moveTo(-w / 2 + i * 60, yy); ctx.lineTo(-w / 2 + i * 60, yy - hh); ctx.stroke(); } for (let j = 0; j < hh / 40; j++) { ctx.beginPath(); ctx.moveTo(-w / 2, yy - j * 40); ctx.lineTo(w / 2, yy - j * 40); ctx.stroke(); } }
    yy -= hh;
  });
  if (prog1 >= 1 && o.flag) flagTri(ctx, -40, yy - 200, 110, FLAGS[o.flag], o.t || 0);
  ctx.restore();
}
function crane(ctx, x, y, s, t, seed = 0) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = '#d9a53a'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -900); ctx.stroke(); ctx.lineWidth = 4; for (let k = 0; k < 18; k++) { ctx.beginPath(); ctx.moveTo(-14, -k * 50); ctx.lineTo(14, -k * 50 - 50); ctx.stroke(); } const a = Math.sin(t * 0.4 + seed) * 0.25; ctx.save(); ctx.translate(0, -900); ctx.rotate(a); ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(-200, 0); ctx.lineTo(560, 0); ctx.stroke(); ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(420, 0); ctx.lineTo(420, 300 + Math.sin(t + seed) * 30); ctx.stroke(); rr(ctx, 390, 300 + Math.sin(t + seed) * 30, 60, 40, 4); fillStroke(ctx, '#8a8278', 3); rr(ctx, -230, -10, 70, 60, 4); fillStroke(ctx, '#6b6560', 3); ctx.restore(); ctx.restore(); }
function bulb(ctx, x, y, on, t) { limb(ctx, [[x, -200], [x, y - 30]], 3, '#222', 0); const fl = on > 0 ? (0.75 + 0.25 * Math.sin(t * 40) * Math.sin(t * 7)) * on : 0; if (fl > 0.05) { const g = ctx.createRadialGradient(x, y, 10, x, y, 520); g.addColorStop(0, `rgba(255,220,140,${0.4 * fl})`); g.addColorStop(1, 'rgba(255,220,140,0)'); ctx.fillStyle = g; ctx.fillRect(x - 520, y - 520, 1040, 1040); } ctx.beginPath(); ctx.ellipse(x, y, 30, 38, 0, 0, Math.PI * 2); fillStroke(ctx, fl > 0.05 ? `rgba(255,236,170,${0.6 + 0.4 * fl})` : '#cfcac0', 4); rr(ctx, x - 16, y - 54, 32, 22, 4); fillStroke(ctx, '#8a8278', 3); }
function radiator(ctx, x, y, frost = 0) { rr(ctx, x - 160, y - 160, 320, 160, 10); fillStroke(ctx, '#d9d4c7', 5); ctx.strokeStyle = INK; ctx.lineWidth = 4; for (let i = 1; i < 8; i++) { ctx.beginPath(); ctx.moveTo(x - 160 + i * 40, y - 150); ctx.lineTo(x - 160 + i * 40, y - 10); ctx.stroke(); } if (frost > 0) { ctx.save(); ctx.globalAlpha *= frost; ctx.strokeStyle = '#bfe3f7'; ctx.lineWidth = 5; for (let k = 0; k < 6; k++) { const fx = x - 120 + k * 48, fy = y - 190; for (let a = 0; a < 3; a++) { ctx.beginPath(); ctx.moveTo(fx - Math.cos(a * 1.05) * 16, fy - Math.sin(a * 1.05) * 16); ctx.lineTo(fx + Math.cos(a * 1.05) * 16, fy + Math.sin(a * 1.05) * 16); ctx.stroke(); } } ctx.restore(); } }
function breath(ctx, pts, t) { for (const [x, y, ph0] of pts) { const ph = ((t * 0.7 + (ph0 || 0)) % 1); ctx.fillStyle = `rgba(240,245,250,${(0.65 * (1 - ph)).toFixed(2)})`; ctx.beginPath(); ctx.arc(x + ph * 60, y - ph * 40, 14 + ph * 30, 0, Math.PI * 2); ctx.fill(); } }
function heli(ctx, x, y, s, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ellipse(ctx, 0, 0, 120, 60, '#e9e4d8', 5); limb(ctx, [[100, -10], [300, -30]], 22, '#e9e4d8', 5); poly(ctx, [[280, -40], [330, -100], [340, -30]], '#c8262b', 4); ellipse(ctx, -40, -6, 60, 40, '#8fb6c8', 4); limb(ctx, [[0, -60], [0, -84]], 10, '#555', 3); const r = 260 * Math.abs(Math.cos(t * 30)); limb(ctx, [[-r, -86], [r, -86]], 8, '#333', 2); limb(ctx, [[-60, 70], [80, 70]], 8, '#555', 3); limb(ctx, [[-30, 50], [-40, 70]], 6, '#555', 2); limb(ctx, [[40, 50], [50, 70]], 6, '#555', 2); ctx.restore(); }
function reel(ctx, x, y, r, t, on) { circle(ctx, x, y, r, '#2a2828', 4); for (let k = 0; k < 3; k++) { const a = (on ? t * 4 : 0) + k * 2.09; ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, r * 0.75, a, a + 0.7); ctx.closePath(); ctx.fillStyle = '#9a948a'; ctx.fill(); } circle(ctx, x, y, r * 0.18, '#d9d4c7', 3); }

Object.assign(SCENES, {
  bucharest(ctx, o, t, layer) {
    const n = o.night, sk = n ? ['#0f1426', '#2d3350'] : o.grey ? ['#8e9298', '#d2cdc2'] : ['#9ab8cc', '#e9e2d0'];
    layer(0, () => { sky(ctx, sk[0], sk[1]); if (n) stars(ctx, 30, 6, t); else if (!o.grey) clouds(ctx, t, 8, 'rgba(255,255,255,0.7)'); });
    layer(0.12, () => { if (o.palace) palace(ctx, 540, 1000, 0.55, 1, { flag: 'romania', t }); else { panelBlock(ctx, -120, 1000, 380, 520, { seed: 2, night: n }); panelBlock(ctx, 820, 1000, 380, 560, { seed: 4, night: n }); } if (o.flag) flagTri(ctx, 820, 460, 150, FLAGS[o.flag], t); });
    layer(0.35, () => {
      if (o.cc) { // Central Committee building with balcony
        rr(ctx, 60, 560, 960, 620, 2); fillStroke(ctx, '#d9d0bc', 5); for (let i = 0; i < 10; i++) { rr(ctx, 100 + i * 92, 600, 50, 120, 3); fillStroke(ctx, n ? '#2a3045' : '#7d8c99', 3); rr(ctx, 100 + i * 92, 800, 50, 120, 3); fillStroke(ctx, n ? '#2a3045' : '#7d8c99', 3); }
        rr(ctx, 300, 940, 480, 40, 4); fillStroke(ctx, '#bdb3a0', 5); ctx.strokeStyle = INK; ctx.lineWidth = 3; for (let k = 0; k < 16; k++) { ctx.beginPath(); ctx.moveTo(310 + k * 30, 980); ctx.lineTo(310 + k * 30, 1040); ctx.stroke(); } rr(ctx, 300, 1040, 480, 20, 4); fillStroke(ctx, '#bdb3a0', 4);
        for (let i = 0; i < 6; i++) { rr(ctx, 90 + i * 170, 1060, 30, 120, 2); fillStroke(ctx, '#c9bfa8', 4); }
      } else {
        for (let i = -2; i < 8; i++) { if (o.mural && i >= 2 && i <= 3) continue; panelBlock(ctx, i * 200 - 60, 1180, 186, 320 + hash(i + 7) * 200, { seed: i + 9, night: n, col: n ? '#4a4c58' : ['#b9b6ae', '#c9c4b8', '#aeb1b4', '#c2bcae'][(i + 4) % 4] }); }
        if (o.mural) { rr(ctx, 330, 500, 420, 680, 2); fillStroke(ctx, '#bdb6a8', 5); portraitFrame(ctx, 540, 720, 300, 370, CAST[o.mural], { t, face: 'smug', frame: '#c9a043', bg: '#8e1418' }); rr(ctx, 360, 950, 360, 70, 4); fillStroke(ctx, '#c8262b', 4); text(ctx, 'PCR', 540, 986, { size: 40, color: '#f2c94c' }); }
      }
    });
    layer(0.6, () => { ground(ctx, 1170, n ? '#2b2d36' : (o.snow ? '#7f878f' : '#8e8a82')); ctx.fillStyle = n ? '#363846' : (o.snow ? '#e6ecf0' : '#a09b92'); ctx.fillRect(-700, 1170, W + 1400, 40); if (n || o.lamps) { lampPost(ctx, 110, 1230, !o.dark, t); lampPost(ctx, 990, 1230, !o.dark, t); } });
    if (o.snow) layer(0.9, () => snowfall(ctx, t, 70, 3, 30));
    if (n) layer(0, () => { ctx.fillStyle = 'rgba(8,10,30,0.2)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  flat_ro(ctx, o, t, layer) { // 1980s flat: dim, cold, frost on the window
    const cold = o.cold ? clamp((t - (o.t0 || 0) - (o.cold === true ? 0 : o.cold)) / 1.5 + (o.cold === true ? 1 : 0), 0, 1) : 0;
    layer(0.3, () => {
      wallpaper(ctx, o.wall || '#c9c2a8', 'rgba(90,80,60,0.12)', 1180); ctx.fillStyle = '#8a8270'; ctx.fillRect(-600, 1000, W + 1200, 180);
      windowFrame(ctx, 640, 380, 300, 380, { t, night: o.night !== false, frame: '#e9e2d0' });
      if (cold > 0) { ctx.save(); ctx.globalAlpha *= cold * 0.75; const g = ctx.createRadialGradient(790, 570, 40, 790, 570, 240); g.addColorStop(0, 'rgba(230,240,250,0)'); g.addColorStop(1, 'rgba(230,240,250,0.95)'); ctx.fillStyle = g; ctx.fillRect(640, 380, 300, 380); ctx.restore(); }
      if (o.portrait) portraitFrame(ctx, 250, 520, 170, 210, CAST[o.portrait], { t, face: 'smug', frame: '#c9a043', bg: '#8e1418' });
      if (o.tv) { rr(ctx, 60, 1000, 320, 26, 4); fillStroke(ctx, '#6b4325'); tvSet(ctx, 220, 1000, 0.9, t, { id: o.tv, action: 'wave' }); }
      radiator(ctx, 820, 1160, cold);
      const on = o.bulb === undefined ? 1 : (typeof o.bulb === 'number' ? 1 - prog(t - (o.t0 || 0), o.bulb, 0.25, 'lin') : 0);
      bulb(ctx, 420, 300, on, t);
      if (o.candle) candle(ctx, 140, 1000, t, 0.8, 2);
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#7a6248'); rr(ctx, 160, 1330, 760, 220, 14); fillStroke(ctx, '#5a3a3a', 0); });
    layer(0, () => { const dark = o.night !== false ? 0.22 : 0.08; ctx.fillStyle = `rgba(10,14,30,${dark})`; ctx.fillRect(-600, -600, W + 1200, H + 1200); if (cold > 0) { ctx.fillStyle = `rgba(150,190,230,${0.12 * cold})`; ctx.fillRect(-600, -600, W + 1200, H + 1200); } if (o.breath && cold > 0) breath(ctx, o.breath, t); });
  },
  shop_ro(ctx, o, t, layer) { // state food shop (Alimentară) with nearly empty shelves
    layer(0.3, () => {
      wallpaper(ctx, '#b8c0b0', null, 1180); rr(ctx, 140, 200, 800, 90, 6); fillStroke(ctx, '#2f4f6f', 5); text(ctx, 'ALIMENTARĂ', 540, 248, { size: 54, color: '#f4ead2' });
      for (let r = 0; r < 4; r++) { rr(ctx, 80, 400 + r * 150, 920, 18, 3); fillStroke(ctx, '#7a6248', 4); const R = rng(r + 3); for (let k = 0; k < 14; k++) if (R() < (o.full ? 0.9 : 0.12)) { const cx = 110 + k * 64; rr(ctx, cx, 400 + r * 150 - 70, 46, 70, 6); fillStroke(ctx, ['#c8573a', '#e0b43c', '#9ab0c0', '#efe6d2'][k % 4], 3); } }
      rr(ctx, -100, 1000, 1280, 180, 4); fillStroke(ctx, '#8a7a62', 5);
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#6b6258'); });
  },
  listening(ctx, o, t, layer) { // Securitate listening room: reel-to-reel recorder, headphones, files
    layer(0.3, () => {
      wallpaper(ctx, '#4a4e48', null, 1180); ctx.fillStyle = '#3a3e38'; ctx.fillRect(-600, 1000, W + 1200, 180);
      for (let i = 0; i < 4; i++) { rr(ctx, 60 + i * 250, 380, 200, 520, 4); fillStroke(ctx, '#6b6a5e'); for (let k = 0; k < 4; k++) { rr(ctx, 76 + i * 250, 400 + k * 125, 168, 100, 3); fillStroke(ctx, '#5a594f', 4); circle(ctx, 160 + i * 250, 450 + k * 125, 8, '#d9d4c7', 3); } }
      const g = ctx.createRadialGradient(540, 840, 10, 540, 900, 600); g.addColorStop(0, 'rgba(255,230,160,0.35)'); g.addColorStop(1, 'rgba(255,230,160,0)'); ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, H + 1200);
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#3a3430'); });
  },
  timisoara(ctx, o, t, layer) { // night square, Orthodox cathedral, crowd with candles and holed flags
    layer(0, () => { sky(ctx, '#0d1226', '#2a2d48'); stars(ctx, 30, 4, t); });
    layer(0.15, () => {
      rr(ctx, 300, 640, 480, 420, 4); fillStroke(ctx, '#c9b48a'); for (let i = 0; i < 5; i++) { const dx = [540, 380, 700, 300, 780][i], dy = [520, 640, 640, 560, 560][i], r = [90, 55, 55, 40, 40][i]; rr(ctx, dx - r * 0.7, dy, r * 1.4, 120, 3); fillStroke(ctx, '#c9b48a', 4); ctx.beginPath(); ctx.moveTo(dx - r * 0.75, dy); ctx.bezierCurveTo(dx - r, dy - r * 1.2, dx - r * 0.2, dy - r * 1.4, dx, dy - r * 1.8); ctx.bezierCurveTo(dx + r * 0.2, dy - r * 1.4, dx + r, dy - r * 1.2, dx + r * 0.75, dy); ctx.closePath(); fillStroke(ctx, i % 2 ? '#3f7a5a' : '#a8553a', 4); limb(ctx, [[dx, dy - r * 1.8], [dx, dy - r * 2.1]], 5, '#c9a043', 2); }
      for (let i = 0; i < 6; i++) { rr(ctx, 340 + i * 74, 760, 34, 120, 14); fillStroke(ctx, '#ffd27a', 3); }
    });
    layer(0.35, () => { ground(ctx, 1080, '#2a2b36'); for (let i = 0; i < 4; i++) { const x = 100 + i * 290; limb(ctx, [[x, 1100], [x, 820]], 6, '#6b5a48', 3); flagTri(ctx, x, 780 + Math.sin(t * 2 + i) * 6, 120, FLAGS.romania_hole, t + i, false); } });
    layer(0.55, () => { const R = rng(12); for (let i = 0; i < 26; i++) { const x = -40 + (i % 13) * 90 + (R() - 0.5) * 20, y = 1120 + Math.floor(i / 13) * 60; ellipse(ctx, x, y, 36, 44, ['#2a2422', '#3a3432', '#4a3a36'][i % 3], 3); if (o.candles !== false && R() < 0.5) { const fx = x + 24, fy = y - 50 + Math.sin(t * 3 + i) * 3; circle(ctx, fx, fy, 6, '#ffcf5a', 0); const g = ctx.createRadialGradient(fx, fy, 2, fx, fy, 60); g.addColorStop(0, 'rgba(255,210,120,0.4)'); g.addColorStop(1, 'rgba(255,210,120,0)'); ctx.fillStyle = g; ctx.fillRect(fx - 60, fy - 60, 120, 120); } } });
  },
  trial(ctx, o, t, layer) { // bare improvised courtroom (sober, nothing violent shown)
    layer(0.3, () => { wallpaper(ctx, '#7a7a70', null, 1180); ctx.fillStyle = '#5a5a52'; ctx.fillRect(-600, 1000, W + 1200, 180); rr(ctx, 120, 860, 840, 40, 4); fillStroke(ctx, '#6b4a30'); rr(ctx, 160, 900, 760, 120, 4); fillStroke(ctx, '#5a3c26'); for (const cx of [300, 540, 780]) { rr(ctx, cx - 40, 760, 80, 100, 6); fillStroke(ctx, '#4a3a2a', 4); } bulb(ctx, 540, 320, 0.7, t); });
    layer(0.6, () => { floorBoards(ctx, 1180, '#4a4038'); });
    layer(0, () => { ctx.fillStyle = 'rgba(10,10,10,0.25)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
});

Object.assign(EXTRA_PROPS, {
  scinteia(ctx, p, t) { // party newspaper with the leader's portrait on the front page
    const t0 = p.t0 || 0; if (t < t0) return; const k = prog(t, t0, 0.45, 'out3'), spin = (1 - k) * 4;
    ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(spin + (p.rot || -4) * Math.PI / 180); ctx.scale(0.2 + 0.8 * k, 0.2 + 0.8 * k);
    const w = p.w || 620, h = p.h || 800; rr(ctx, -w / 2, -h / 2, w, h, 4); fillStroke(ctx, '#ece6d6', 6);
    text(ctx, p.name || 'SCÎNTEIA', 0, -h / 2 + 64, { size: 64, color: '#b3262b' }); ctx.beginPath(); ctx.moveTo(-w / 2 + 30, -h / 2 + 110); ctx.lineTo(w / 2 - 30, -h / 2 + 110); fillStroke(ctx, null, 4);
    portraitFrame(ctx, -w * 0.18, -h / 2 + 330, w * 0.46, 300, CAST[p.id], { t, face: 'smug', frame: '#3a3836', bg: '#9a948a', gray: true });
    ctx.strokeStyle = '#9a917f'; ctx.lineWidth = 4; for (let i = 0; i < 14; i++) { const yy = -h / 2 + 170 + i * 40; const x0 = i < 8 ? w * 0.1 : -w / 2 + 30; ctx.beginPath(); ctx.moveTo(x0, yy); ctx.lineTo(w / 2 - 30, yy); ctx.stroke(); }
    ctx.restore();
  },
  recorder(ctx, p, t) { const on = p.on === undefined || t > p.on; ctx.save(); ctx.translate(p.x, p.y); const s = p.s || 1; ctx.scale(s, s); rr(ctx, -200, -230, 400, 230, 14); fillStroke(ctx, '#8a8278'); reel(ctx, -90, -140, 70, t, on); reel(ctx, 90, -140, 70, t, on); ctx.strokeStyle = '#5a4a3a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-90, -70); ctx.lineTo(90, -70); ctx.stroke(); circle(ctx, 160, -40, 10, on ? '#d8262b' : '#5a2222', 3); if (on) for (let k = 0; k < 3; k++) { const ph = (t * 1.4 + k / 3) % 1; ctx.strokeStyle = `rgba(255,255,255,${0.7 * (1 - ph)})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, -240, 40 + ph * 120, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke(); } ctx.restore(); },
  heli(ctx, p, t) { const k = p.dur ? clamp((t - (p.t0 || 0)) / p.dur, 0, 1) : 0; heli(ctx, lerp(p.x0 ?? p.x, p.x1 ?? p.x, k * k), lerp(p.y0 ?? p.y, p.y1 ?? p.y, k * k) + Math.sin(t * 3) * 6, p.s || 0.6, t); },
  palace(ctx, p, t) { const k = p.grow !== undefined ? prog(t, p.grow, p.dur || 3, 'out') : 1; palace(ctx, p.x, p.y, p.s || 0.6, k, { flag: k >= 1 ? 'romania' : null, t }); if (p.cranes) { crane(ctx, p.x - 380 * (p.s || 0.6), p.y, (p.s || 0.6) * 0.9, t, 1); crane(ctx, p.x + 420 * (p.s || 0.6), p.y, (p.s || 0.6) * 0.8, t, 3); } },
  queueBoard(ctx, p, t) { const t0 = p.t0 || 0; if (t < t0) return; const a = prog(t, t0, 0.3, 'back'); ctx.save(); popScale(ctx, p.x, p.y, a); rr(ctx, p.x - 170, p.y - 60, 340, 120, 10); fillStroke(ctx, '#f4efe2', 5); text(ctx, p.text || 'NU MAI ESTE', p.x, p.y - 12, { size: 34, color: RED }); if (p.sub) text(ctx, p.sub, p.x, p.y + 34, { size: 22, font: F_UI, weight: 800, color: '#5a4a3a' }); ctx.restore(); },
});
