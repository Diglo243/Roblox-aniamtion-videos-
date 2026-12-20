// Extra sets & props: Uganda 1971–1979 (Kampala, home, Asian shop street, airport, campus, church, savanna front, East-Africa map).
'use strict';

const UGANDA = ['#1d1d1d', '#f2c335', '#d0262b', '#1d1d1d', '#f2c335', '#d0262b']; UGANDA.disc = true;
FLAGS.uganda = UGANDA;
FLAGS.tanzania = null;
const _flagTri4 = flagTri;
flagTri = function (ctx, x, y, w, cols, t, pole = true) {
  _flagTri4(ctx, x, y, w, cols, t, pole);
  if (cols && cols.disc) { // white disc with a stylised grey crowned crane
    const h = w * 0.6, cx = x + w / 2, cy = y + h / 2 + Math.sin(t * 4 + 4) * 3.5, r = h * 0.24;
    circle(ctx, cx, cy, r, '#f4f1ea', 3);
    ctx.save(); ctx.translate(cx, cy); ctx.scale(r / 40, r / 40);
    ellipse(ctx, 4, 8, 14, 10, '#8a8a8a', 2); limb(ctx, [[-2, 2], [-6, -18]], 4, '#8a8a8a', 1); circle(ctx, -6, -20, 5, '#8a8a8a', 1); circle(ctx, -9, -20, 2, '#d0262b', 0);
    for (let i = 0; i < 4; i++) circle(ctx, -10 + i * 3, -28 - (i % 2) * 2, 2, '#e0b43c', 0);
    limb(ctx, [[2, 16], [0, 30]], 2, '#555', 0); limb(ctx, [[8, 16], [10, 30]], 2, '#555', 0);
    ctx.restore();
  }
};

function banana(ctx, x, y, s = 1, t = 0, seed = 0) { // banana plant (matooke)
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rr(ctx, -16, -300, 32, 300, 12); fillStroke(ctx, '#7a8a3a', 5);
  for (let i = 0; i < 7; i++) {
    const a = -Math.PI / 2 + (i - 3) * 0.42 + Math.sin(t * 1.4 + i + seed) * 0.05, L = 230;
    ctx.save(); ctx.translate(0, -290); ctx.rotate(a + Math.PI / 2);
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(46, -L * 0.5, 10, -L); ctx.quadraticCurveTo(-40, -L * 0.5, 0, 0); fillStroke(ctx, i % 2 ? '#4f8a3a' : '#5f9a45', 4);
    ctx.strokeStyle = 'rgba(30,60,20,0.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(8, -L * 0.95); ctx.stroke();
    ctx.restore();
  }
  ctx.restore();
}
function acacia(ctx, x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); limb(ctx, [[0, 0], [10, -200], [-60, -300]], 22, '#5a4632', 4); limb(ctx, [[10, -200], [90, -290]], 16, '#5a4632', 4); ctx.beginPath(); ctx.ellipse(10, -320, 220, 50, 0, 0, Math.PI * 2); fillStroke(ctx, '#5f7a3a', 5); ctx.beginPath(); ctx.ellipse(-30, -350, 140, 34, 0, 0, Math.PI * 2); fillStroke(ctx, '#6b8a42', 4); ctx.restore(); }
function arcadeShop(ctx, x, y, w, o = {}) { // single-storey East-African duka with veranda arcade and sign
  const c = o.col || '#e7d7b0';
  rr(ctx, x, y - 470, w, 470, 2); fillStroke(ctx, c, 5); rr(ctx, x - 6, y - 490, w + 12, 26, 2); fillStroke(ctx, shade(c, -0.15), 4);
  rr(ctx, x + 18, y - 450, w - 36, 70, 4); fillStroke(ctx, o.signC || '#2f4f6f', 4);
  text(ctx, o.sign || 'GENERAL STORE', x + w / 2, y - 414, { size: fitSize(ctx, o.sign || 'GENERAL STORE', w - 60, 32), color: '#f4ead2', font: F_UI, weight: 800, spacing: 2 });
  for (let i = 0; i < 3; i++) { const ax = x + 20 + i * (w - 40) / 3, aw = (w - 40) / 3 - 16; ctx.beginPath(); ctx.moveTo(ax, y); ctx.lineTo(ax, y - 240); ctx.arc(ax + aw / 2, y - 240, aw / 2, Math.PI, 0); ctx.lineTo(ax + aw, y); ctx.closePath(); fillStroke(ctx, o.closed ? '#7d7466' : '#3a2e24', 5);
    if (o.closed) { ctx.strokeStyle = 'rgba(0,0,0,0.35)'; ctx.lineWidth = 4; for (let k = 0; k < 10; k++) { ctx.beginPath(); ctx.moveTo(ax, y - 230 + k * 24); ctx.lineTo(ax + aw, y - 230 + k * 24); ctx.stroke(); } }
    else if (!o.empty) { const R = rng(i + (o.seed || 1)); for (let k = 0; k < 6; k++) rr(ctx, ax + 8 + (k % 3) * (aw - 16) / 3, y - 220 + Math.floor(k / 3) * 90, (aw - 16) / 3 - 6, 70, 4), fillStroke(ctx, ['#c8573a', '#e0b43c', '#3f7a9a', '#5f9a45', '#efe6d2'][Math.floor(R() * 5)], 3); }
  }
  if (o.closed && o.tag) { ctx.save(); ctx.translate(x + w / 2, y - 140); ctx.rotate(-0.08); rr(ctx, -90, -30, 180, 60, 6); fillStroke(ctx, '#f4efe2', 4); text(ctx, o.tag, 0, 2, { size: 30, color: RED }); ctx.restore(); }
}
function colonialBlock(ctx, x, y, w, h, o = {}) { // white 2–3 storey building with balconies / louvres
  const c = o.col || '#efe8d8';
  rr(ctx, x, y - h, w, h, 2); fillStroke(ctx, c, 5); rr(ctx, x - 8, y - h - 18, w + 16, 20, 2); fillStroke(ctx, shade(c, -0.15), 4);
  const R = rng(o.seed || 2), cols = Math.max(1, Math.floor(w / 70)), rows = Math.max(1, Math.floor((h - 40) / 100));
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { const wx = x + 16 + i * (w - 32) / cols, wy = y - h + 30 + j * 100, ww = (w - 32) / cols - 16; const lit = o.night && R() < 0.4; rr(ctx, wx, wy, ww, 60, 3); fillStroke(ctx, lit ? '#ffd27a' : (o.night ? '#28304a' : '#6f8fa0'), 4); if (!o.night) { ctx.strokeStyle = 'rgba(255,255,255,0.4)'; ctx.lineWidth = 3; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(wx + 4, wy + k * 15); ctx.lineTo(wx + ww - 4, wy + k * 15); ctx.stroke(); } } }
}
function propPlane(ctx, x, y, s = 1, col = '#e9e6de', o = {}) { // 1970s airliner side view, stairs at the door
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.beginPath(); ctx.moveTo(-460, -40); ctx.quadraticCurveTo(-470, -120, -380, -130); ctx.lineTo(380, -130); ctx.quadraticCurveTo(470, -120, 470, -70); ctx.quadraticCurveTo(460, -10, 380, -10); ctx.lineTo(-380, -10); ctx.closePath(); fillStroke(ctx, col, 6);
  ctx.fillStyle = o.stripe || '#2f4f6f'; ctx.fillRect(-440, -80, 880, 14);
  for (let i = 0; i < 14; i++) circle(ctx, -320 + i * 48, -100, 8, '#3a4a5a', 3);
  poly(ctx, [[-380, -120], [-460, -300], [-410, -300], [-320, -130]], col, 5); poly(ctx, [[-40, -40], [-180, 70], [-120, 70], [60, -40]], shade(col, -0.1), 5);
  rr(ctx, 290, -118, 46, 80, 6); fillStroke(ctx, '#3a4a5a', 4);
  if (o.stairs !== false) { poly(ctx, [[300, -40], [300, 120], [470, 120]], '#bdb3a0', 5); ctx.strokeStyle = INK; ctx.lineWidth = 3; for (let k = 1; k < 7; k++) { ctx.beginPath(); ctx.moveTo(300, -40 + k * 23); ctx.lineTo(300 + k * 24, -40 + k * 23); ctx.stroke(); } }
  for (const wx of [-260, 120]) { circle(ctx, wx, 60, 22, '#2a2828', 4); limb(ctx, [[wx, -10], [wx, 40]], 8, '#555', 3); }
  ctx.restore();
}
function suitcase(ctx, x, y, s = 1, col = '#8a5a32') { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rr(ctx, -70, -100, 140, 100, 10); fillStroke(ctx, col, 5); rr(ctx, -28, -122, 56, 26, 10); fillStroke(ctx, null, 5); ctx.strokeStyle = shade(col, -0.3); ctx.lineWidth = 6; for (const sx of [-40, 40]) { ctx.beginPath(); ctx.moveTo(sx, -100); ctx.lineTo(sx, 0); ctx.stroke(); } ctx.restore(); }

Object.assign(SCENES, {
  kampala(ctx, o, t, layer) {
    const n = o.night, sk = n ? ['#0f1630', '#33305a'] : o.grey ? ['#a49e94', '#dad2c2'] : ['#86c0e0', '#f2e6c4'];
    layer(0, () => { sky(ctx, sk[0], sk[1]); if (n) { stars(ctx, 50, 8, t); circle(ctx, 860, 360, 38, '#efe9d2', 0); } else if (!o.grey) { sun(ctx, 820, 420, 60); clouds(ctx, t, 7); } });
    layer(0.1, () => { hills(ctx, 860, 120, n ? '#2a3a3a' : '#7fa86a', 4, 4); hills(ctx, 940, 90, n ? '#253232' : '#6b9a58', 11, 4); if (o.smoke) { smoke(ctx, 300, 780, t, 6, 'rgba(50,45,45,0.5)', 60); smoke(ctx, 820, 760, t + 2, 6, 'rgba(50,45,45,0.5)', 60); } if (o.flag) flagTri(ctx, 820, 470, 160, FLAGS[o.flag], t); });
    layer(0.35, () => { for (let i = -2; i < 8; i++) colonialBlock(ctx, i * 200 - 60, 1180, 186, 260 + hash(i + 5) * 220, { seed: i + 3, night: n, col: n ? '#4a4a60' : ['#efe8d8', '#e7d7b0', '#f2eee4', '#dccba4'][(i + 4) % 4] }); if (o.portrait) { limb(ctx, [[660, 1180], [660, 900]], 12, '#4a4440', 4); portraitFrame(ctx, 660, 780, 220, 270, CAST[o.portrait], { t, face: 'happy', frame: '#c9a043', bg: '#2f6f4f' }); } });
    layer(0.6, () => { ground(ctx, 1170, n ? '#3a2a24' : '#b5643a'); ctx.fillStyle = n ? '#4a3a32' : '#c47448'; ctx.fillRect(-700, 1170, W + 1400, 40); if (o.palms !== false) { banana(ctx, 60, 1230, 0.9, t, 1); banana(ctx, 1030, 1230, 0.95, t, 3); } if (o.checkpoint) { limb(ctx, [[160, 1250], [920, 1250]], 22, '#e9e4d8', 5); ctx.fillStyle = RED; for (let k = 0; k < 6; k++) ctx.fillRect(190 + k * 130, 1240, 60, 20); for (const px of [160, 920]) limb(ctx, [[px, 1250], [px, 1330]], 14, '#4a4440', 4); } });
    if (n) layer(0, () => { ctx.fillStyle = 'rgba(8,10,30,0.2)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  home_uganda(ctx, o, t, layer) {
    layer(0.3, () => {
      wallpaper(ctx, o.wall || '#e4c7a0', null, 1180); ctx.fillStyle = '#b97a4a'; ctx.fillRect(-600, 980, W + 1200, 200);
      windowFrame(ctx, 640, 380, 300, 380, { t, night: o.night, frame: '#5a3e28' });
      ctx.save(); ctx.beginPath(); ctx.rect(640, 380, 300, 380); ctx.clip(); if (!o.night) banana(ctx, 860, 860, 0.8, t, 2); ctx.restore();
      if (o.portrait) portraitFrame(ctx, 250, 520, 170, 210, CAST[o.portrait], { t, face: o.portraitFace || 'happy', frame: '#c9a043', bg: '#2f6f4f' });
      if (o.radio) { rr(ctx, 90, 980, 300, 26, 4); fillStroke(ctx, '#6b4325'); EXTRA_PROPS.radio(ctx, { x: 240, y: 980, s: 0.75, on: o.radio !== 'off' }, t); }
    });
    layer(0.6, () => { floorBoards(ctx, 1180, '#9a6a42'); rr(ctx, 140, 1320, 800, 240, 16); fillStroke(ctx, '#7a3a26', 0); ctx.strokeStyle = '#5a2a1a'; ctx.lineWidth = 6; for (let k = 0; k < 6; k++) { ctx.beginPath(); ctx.moveTo(160, 1340 + k * 38); ctx.lineTo(920, 1340 + k * 38); ctx.stroke(); } });
    if (o.night) layer(0, () => { ctx.fillStyle = 'rgba(10,14,40,0.3)'; ctx.fillRect(-600, -600, W + 1200, H + 1200); });
  },
  duka(ctx, o, t, layer) { // shop street
    layer(0, () => { sky(ctx, o.grey ? '#a49e94' : '#86c0e0', o.grey ? '#dad2c2' : '#f2e6c4'); if (!o.grey) clouds(ctx, t, 3); });
    layer(0.15, () => { hills(ctx, 820, 100, o.grey ? '#8a9a7a' : '#7fa86a', 5, 4); });
    layer(0.35, () => {
      const signs = o.signs || ['PATEL & SONS', 'SHAH STORES', 'MEHTA TAILORS']; const cols = ['#e7d7b0', '#efe8d8', '#dccba4'], sc = ['#2f4f6f', '#8e2a2a', '#2f6f4f'];
      for (let i = 0; i < 3; i++) arcadeShop(ctx, -40 + i * 390, 1180, 380, { sign: signs[i], col: cols[i], signC: sc[i], seed: i + 2, closed: o.closed && (o.closed === true || o.closed.includes(i)), tag: o.tag, empty: o.empty });
      if (o.newSign) { const k = prog(t - (o.t0 || 0), o.newSign, 0.4, 'back'); if (k > 0) { ctx.save(); popScale(ctx, 540, 770, k); rr(ctx, 370, 740, 340, 70, 4); fillStroke(ctx, '#5a5f3c', 4); text(ctx, 'NOUVEAU PROPRIÉTAIRE', 540, 776, { size: 26, color: '#f4ead2', font: F_UI, weight: 800 }); ctx.restore(); } }
    });
    layer(0.6, () => { ground(ctx, 1170, '#b5643a'); ctx.fillStyle = '#c47448'; ctx.fillRect(-700, 1170, W + 1400, 40); });
  },
  airport(ctx, o, t, layer) { // Entebbe-style apron, departures
    layer(0, () => { sky(ctx, '#8fc1de', '#f4e8cc'); clouds(ctx, t, 9); });
    layer(0.12, () => { ctx.fillStyle = '#5a8aa8'; ctx.fillRect(-700, 860, W + 1400, 60); hills(ctx, 880, 50, '#7fa86a', 3, 4); rr(ctx, -200, 760, 520, 160, 4); fillStroke(ctx, '#efe8d8', 5); rr(ctx, 120, 620, 70, 150, 4); fillStroke(ctx, '#efe8d8', 5); rr(ctx, 100, 600, 110, 40, 6); fillStroke(ctx, '#5f7f8f', 4); text(ctx, 'ENTEBBE', 60, 800, { size: 34, color: '#2f4f6f', font: F_UI, weight: 800, spacing: 3 }); });
    layer(0.35, () => { ground(ctx, 1000, '#9a9890'); const px = o.depart !== undefined ? 620 + Math.max(0, t - (o.t0 || 0) - o.depart) ** 2 * 120 : 620; propPlane(ctx, px, 1040, 0.85, '#efece4', { stairs: o.depart === undefined }); });
    layer(0.6, () => { ground(ctx, 1170, '#8a8880'); ctx.fillStyle = '#e9e4d8'; for (let i = 0; i < 8; i++) ctx.fillRect(-100 + i * 180, 1300, 90, 12); if (o.luggage) { suitcase(ctx, 760, 1240, 0.9, '#8a5a32'); suitcase(ctx, 880, 1250, 0.8, '#3f6b8a'); suitcase(ctx, 990, 1240, 0.95, '#6b2a2a'); } });
  },
  campus(ctx, o, t, layer) { // white university building with central clock tower
    layer(0, () => { sky(ctx, o.grey ? '#9aa0a8' : '#8fc1de', o.grey ? '#d8d4ca' : '#f4e8cc'); if (!o.grey) clouds(ctx, t, 4); });
    layer(0.2, () => { hills(ctx, 900, 80, '#7fa86a', 6, 4); rr(ctx, 120, 700, 840, 360, 4); fillStroke(ctx, '#f2eee4'); rr(ctx, 460, 420, 160, 300, 4); fillStroke(ctx, '#f2eee4'); circle(ctx, 540, 500, 50, '#fff', 5); ctx.beginPath(); ctx.moveTo(540, 500); ctx.lineTo(540, 465); ctx.moveTo(540, 500); ctx.lineTo(565, 510); fillStroke(ctx, null, 5); poly(ctx, [[450, 420], [540, 330], [630, 420]], '#b5643a'); for (let i = 0; i < 8; i++) { if (i === 3 || i === 4) continue; ctx.beginPath(); ctx.moveTo(150 + i * 100, 1040); ctx.lineTo(150 + i * 100, 790); ctx.arc(190 + i * 100, 790, 40, Math.PI, 0); ctx.lineTo(230 + i * 100, 1040); ctx.closePath(); fillStroke(ctx, '#6f8fa0', 4); } rr(ctx, 480, 880, 120, 180, 4); fillStroke(ctx, '#6b4a30', 4); });
    layer(0.6, () => { ground(ctx, 1170, '#7fa05a'); ctx.fillStyle = '#c47448'; ctx.fillRect(-700, 1170, W + 1400, 60); });
  },
  church(ctx, o, t, layer) { // brick cathedral on a hill
    layer(0, () => { sky(ctx, o.grey ? '#8a8e96' : '#8fc1de', o.grey ? '#cfc9bd' : '#f4e8cc'); });
    layer(0.2, () => { hills(ctx, 1000, 60, '#6b9a58', 8, 4); rr(ctx, 260, 640, 560, 420, 4); fillStroke(ctx, '#a8553a'); poly(ctx, [[240, 640], [540, 470], [840, 640]], '#7a3a2a'); for (const tx of [210, 870]) { rr(ctx, tx - 60, 420, 120, 640, 4); fillStroke(ctx, '#a8553a'); poly(ctx, [[tx - 70, 420], [tx, 300], [tx + 70, 420]], '#5a6a5a'); limb(ctx, [[tx, 300], [tx, 250]], 6, '#c9a043', 2); limb(ctx, [[tx - 16, 268], [tx + 16, 268]], 6, '#c9a043', 2); }
      ctx.beginPath(); ctx.arc(540, 640, 70, 0, Math.PI * 2); fillStroke(ctx, '#d9b44a', 5); ctx.beginPath(); ctx.moveTo(470, 1060); ctx.lineTo(470, 860); ctx.arc(540, 860, 70, Math.PI, 0); ctx.lineTo(610, 1060); ctx.closePath(); fillStroke(ctx, '#4a2e1e', 5); });
    layer(0.6, () => { ground(ctx, 1170, '#7fa05a'); ctx.fillStyle = '#c47448'; ctx.fillRect(-700, 1170, W + 1400, 60); });
  },
  savanna(ctx, o, t, layer) { // Uganda–Tanzania war, 1978–79
    layer(0, () => { sky(ctx, o.dusk ? '#c0623a' : '#a9c8de', o.dusk ? '#f2c48a' : '#f4e2b8'); sun(ctx, 820, 500, 50, '#ffe3b0', 'rgba(255,200,140,0.3)'); });
    layer(0.15, () => { hills(ctx, 980, 80, '#a89a62', 2, 4); acacia(ctx, 200, 980, 0.8); acacia(ctx, 880, 990, 0.7); if (o.explode) for (let i = 0; i < 2; i++) { const ph = (t * 0.55 + i * 0.5) % 1, x = 320 + i * 460, r = 80 + ph * 200, a = 0.6 * Math.sin(ph * Math.PI); const g = ctx.createRadialGradient(x, 960, 5, x, 960, r); g.addColorStop(0, `rgba(255,200,120,${a})`); g.addColorStop(1, 'rgba(255,140,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, 960 - r, r * 2, r * 2); } smoke(ctx, 300, 900, t, 5, 'rgba(70,60,50,0.45)', 60); });
    layer(0.35, () => { ground(ctx, 1050, '#c9b278'); if (o.tanks) { const dir = o.tanks === 'left' ? -1 : 1; for (let i = 0; i < 2; i++) { const x = dir > 0 ? ((t * 60 + i * 560) % 1600) - 300 : 1300 - ((t * 60 + i * 560) % 1600); tank(ctx, x, 1110, 0.55, '#5a6a48', t, { flip: dir < 0 }); } } });
    layer(0.65, () => { ground(ctx, 1180, '#b89f66'); ctx.fillStyle = '#9a8a4e'; for (let i = 0; i < 50; i++) { const x = (i * 97) % 1300 - 100, y = 1200 + (i * 53) % 300; ctx.fillRect(x, y, 6, 18); } });
  },
});

const EABOX = { lon0: 28, lon1: 42, lat0: -12, lat1: 5 };
const GEO_EA = {
  uganda: [[29.6, -1.4], [30.4, -1.0], [31.7, -1.0], [33.9, -1.0], [34.0, 1.2], [34.8, 1.8], [35.0, 3.5], [34.0, 4.2], [33.0, 3.9], [31.8, 3.8], [30.8, 3.5], [30.9, 2.4], [30.0, 1.2], [29.6, -0.2]],
  tanzania: [[29.3, -4.5], [30.5, -2.4], [30.4, -1.0], [31.7, -1.0], [33.9, -1.0], [37.7, -3.1], [39.2, -4.7], [39.0, -6.4], [39.5, -8.0], [40.4, -10.4], [38.0, -11.3], [35.0, -11.5], [34.4, -9.5], [32.9, -9.4], [31.0, -8.6], [30.4, -7.0], [29.5, -6.0]],
  kenya: [[33.9, -1.0], [37.7, -3.1], [39.2, -4.7], [41.6, -1.7], [41.0, 2.8], [40.0, 4.0], [36.0, 4.5], [35.0, 3.5], [34.8, 1.8], [34.0, 1.2]],
  lake: [[31.7, -1.0], [31.8, -2.3], [32.6, -2.6], [33.4, -2.5], [34.0, -2.2], [34.6, -1.6], [34.0, -0.5], [34.1, 0.1], [33.6, 0.3], [33.0, 0.4], [32.3, 0.2], [31.8, -0.5]],
  kagera: [[30.5, -1.0], [31.7, -1.0], [31.8, -1.9], [31.0, -2.2], [30.5, -1.8]],
};
Object.assign(EXTRA_PROPS, {
  mapEA(ctx, p, t) { // East-Africa map: arrows list [{from:[lon,lat], to:[lon,lat], t0, color}], highlight country
    const t0 = p.t0 || 0; if (t < t0) return; const a = prog(t, t0, 0.35, 'back');
    const w = p.w || 760, h = w * (EABOX.lat1 - EABOX.lat0) / (EABOX.lon1 - EABOX.lon0) * 0.9;
    const X = lo => p.x - w / 2 + (lo - EABOX.lon0) / (EABOX.lon1 - EABOX.lon0) * w, Y = la => p.y + h / 2 - (la - EABOX.lat0) / (EABOX.lat1 - EABOX.lat0) * h;
    ctx.save(); popScale(ctx, p.x, p.y, a);
    rr(ctx, p.x - w / 2 - 20, p.y - h / 2 - 20, w + 40, h + 40, 14); fillStroke(ctx, '#e9dcbc', 6);
    ctx.save(); rr(ctx, p.x - w / 2, p.y - h / 2, w, h, 6); ctx.clip(); ctx.fillStyle = '#d6c49a'; ctx.fillRect(p.x - w / 2, p.y - h / 2, w, h); ctx.fillStyle = '#8fb6c8'; ctx.fillRect(X(40), p.y - h / 2, w, h);
    const hl = p.hl !== undefined ? prog(t, p.hl, 0.5, 'out') : 0;
    for (const [k, col] of [['kenya', '#cbb48a'], ['tanzania', '#d9c49a'], ['uganda', '#e7d3a6'], ['lake', '#8fb6c8']]) {
      ctx.beginPath(); GEO_EA[k].forEach(([lo, la], i) => i ? ctx.lineTo(X(lo), Y(la)) : ctx.moveTo(X(lo), Y(la))); ctx.closePath();
      fillStroke(ctx, k === p.target && hl > 0 ? mix(col, '#d8262b', hl * 0.7) : col, k === 'lake' ? 3 : 5);
    }
    if (p.kagera !== undefined && t > p.kagera) { ctx.beginPath(); GEO_EA.kagera.forEach(([lo, la], i) => i ? ctx.lineTo(X(lo), Y(la)) : ctx.moveTo(X(lo), Y(la))); ctx.closePath(); fillStroke(ctx, `rgba(216,38,43,${0.4 + 0.3 * Math.sin(t * 5)})`, 4); }
    const lab = (s, lo, la, size = 30, col = INK) => text(ctx, s, X(lo), Y(la), { size, color: col, font: F_UI, weight: 800, spacing: 2 });
    lab('OUGANDA', 32.3, 2.2); lab('TANZANIE', 34.6, -6.0); lab('KENYA', 37.8, 0.6, 26); lab('LAC VICTORIA', 33.1, -1.3, 16, '#2f4f6f');
    circle(ctx, X(32.6), Y(0.3), 10, RED, 4); lab('KAMPALA', 31.9, 0.85, 20);
    ctx.restore();
    for (const ar of (p.arrows || [])) if (t > ar.t0) EXTRA_PROPS.arrow(ctx, { x0: X(ar.from[0]), y0: Y(ar.from[1]), x1: X(ar.to[0]), y1: Y(ar.to[1]), t0: ar.t0, color: ar.color || RED }, t);
    ctx.restore();
  },
  suitcases(ctx, p, t) { const n = p.n || 3; for (let i = 0; i < n; i++) { const k = p.t0 !== undefined ? prog(t, p.t0 + i * 0.25, 0.35, 'back') : 1; if (k <= 0) continue; ctx.save(); popScale(ctx, p.x + i * (p.dx || 130), p.y, k); suitcase(ctx, p.x + i * (p.dx || 130), p.y, p.s || 1, ['#8a5a32', '#3f6b8a', '#6b2a2a', '#5f7a3a'][i % 4]); ctx.restore(); } },
  plane(ctx, p, t) { const k = p.dur ? clamp((t - (p.t0 || 0)) / p.dur, 0, 1) : 0; propPlane(ctx, lerp(p.x0 ?? p.x, p.x1 ?? p.x, k * k), lerp(p.y0 ?? p.y, p.y1 ?? p.y, k * k), p.s || 0.6, p.col || '#efece4', { stairs: p.stairs }); },
});
