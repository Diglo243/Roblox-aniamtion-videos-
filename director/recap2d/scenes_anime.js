// Recap 2D — anime/manga backgrounds and props (flat vector, same DA as scenes.js).
'use strict';

function mountains(c, base, cols, seed) {
  cols.forEach((col, k) => {
    c.fillStyle = col; c.beginPath(); c.moveTo(-50, base + k * 60);
    for (let x = -50; x <= W + 100; x += 180) { const h = 260 + hash(seed + k * 9 + x) * 360 - k * 90; c.lineTo(x + 90, base + k * 60 - h); c.lineTo(x + 180, base + k * 60); }
    c.lineTo(W + 100, H); c.lineTo(-50, H); c.closePath(); c.fill();
  });
}
function pine(c, x, base, h, col) { c.fillStyle = col; for (let k = 0; k < 3; k++) poly(c, [[x - h * 0.28 + k * h * 0.05, base - k * h * 0.28], [x, base - h - k * h * 0.1 + k * h * 0.15], [x + h * 0.28 - k * h * 0.05, base - k * h * 0.28]]), c.fill(); c.fillRect(x - 8, base, 16, 30); }
function cloud(c, x, y, s, col) { c.fillStyle = col; for (const [dx, dy, r] of [[0, 0, 60], [60, -20, 70], [130, 0, 55], [65, 20, 60]]) { ell(c, x + dx * s, y + dy * s, r * s, r * s * 0.8); c.fill(); } }

Object.assign(BG, {
  space(c, t, o) {
    c.fillStyle = vgrad(c, 0, H, [[0, '#05060F'], [1, '#141A3A']]); c.fillRect(0, 0, W, H);
    stars(c, 140, 21, H, t);
    ell(c, 760, 500, 380, 200, -0.4); c.fillStyle = 'rgba(120,70,200,0.10)'; c.fill();
    if (o.earth !== false) PROPS.earth(c, { x: o.ex || 540, y: o.ey || 1250, s: o.es || 1, target: o.target, red: o.red }, t);
  },
  mountain(c, t, o) {
    const tod = o.tod || 'day';
    const sky = tod === 'night' ? [[0, '#0B1029'], [1, '#2A3566']] : tod === 'sunset' ? [[0, '#3B2A6E'], [0.55, '#E2607E'], [1, '#FBB45C']] : [[0, '#5FB6E8'], [1, '#CDEBFA']];
    c.fillStyle = vgrad(c, 0, 1300, sky); c.fillRect(0, 0, W, H);
    if (tod === 'night') { stars(c, 70, 4, 900, t); if (o.moon) { ell(c, 540, 420, 330, 330); c.fillStyle = 'rgba(255,250,220,0.10)'; c.fill(); ell(c, 540, 420, 200, 200); c.fillStyle = '#F7F1D6'; c.fill(); ell(c, 470, 380, 26, 26); c.fillStyle = 'rgba(0,0,0,0.06)'; c.fill(); ell(c, 600, 470, 34, 34); c.fill(); } }
    if (tod === 'day') { cloud(c, 140, 300, 1, 'rgba(255,255,255,0.9)'); cloud(c, 700, 200, 0.8, 'rgba(255,255,255,0.85)'); }
    const night = tod === 'night';
    mountains(c, 1180, night ? ['#1E2A4E', '#17213E', '#101830'] : tod === 'sunset' ? ['#7C4A8E', '#5E3A78', '#432A5E'] : ['#7FAE8A', '#5E9370', '#467A5A'], 5);
    c.fillStyle = night ? '#16301F' : '#4E8A4A'; c.fillRect(0, 1380, W, H);
    for (const [x, h] of [[60, 380], [180, 300], [920, 420], [1030, 320]]) pine(c, x, 1400, h, night ? '#0E2016' : '#2E5E36');
    if (o.hut) { c.fillStyle = night ? '#4A3A2A' : '#C9A574'; c.fillRect(660, 1230, 280, 190); poly(c, [[630, 1240], [800, 1110], [970, 1240]]); c.fillStyle = night ? '#3A2A1E' : '#9C4A2E'; c.fill(); c.fillStyle = night ? '#F2C75C' : '#6B4A2E'; c.fillRect(760, 1300, 70, 120); }
    if (o.crater) { ell(c, 540, 1470, 330, 70); c.fillStyle = '#3A2A1E'; c.fill(); ell(c, 540, 1460, 270, 50); c.fillStyle = '#26190F'; c.fill(); PROPS.pod(c, { x: 540, y: 1430, s: 0.8, open: true }, t); for (let i = 0; i < 6; i++) { const y = 1380 - ((t * 120 + i * 60) % 360); ell(c, 520 + Math.sin(t * 2 + i) * 30, y, 40 + i * 8, 30 + i * 6); c.fillStyle = `rgba(200,200,200,${0.25 - i * 0.03})`; c.fill(); } }
  },
  kame(c, t) {
    c.fillStyle = vgrad(c, 0, 1100, [[0, '#4FB0E8'], [1, '#BDE6FA']]); c.fillRect(0, 0, W, H);
    cloud(c, 120, 300, 1, 'rgba(255,255,255,0.9)'); cloud(c, 760, 220, 0.8, 'rgba(255,255,255,0.85)');
    c.fillStyle = vgrad(c, 1100, H, [[0, '#2E8FD0'], [1, '#1B5E9C']]); c.fillRect(0, 1100, W, H);
    c.fillStyle = 'rgba(255,255,255,0.35)'; for (let i = 0; i < 10; i++) c.fillRect((i * 230 + t * 40) % (W + 200) - 100, 1150 + i * 70, 120, 6);
    ell(c, 540, 1500, 520, 150); c.fillStyle = '#F2D28E'; c.fill();
    c.fillStyle = '#F29AB5'; c.fillRect(560, 1060, 380, 330); poly(c, [[530, 1070], [750, 930], [970, 1070]]); c.fillStyle = '#D9534F'; c.fill();
    c.font = '900 50px Poppins'; c.fillStyle = '#B03A3A'; c.textAlign = 'center'; c.fillText('KAME', 750, 1160);
    c.fillStyle = '#7FC6E8'; c.fillRect(610, 1210, 90, 90); c.fillRect(800, 1210, 90, 90); c.fillStyle = '#7A4B2E'; c.fillRect(710, 1260, 80, 130);
    palm(c, 110, 1440, 520, '#2E6B3A', Math.sin(t) * 8);
  },
  namek(c, t) {
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#3FAE6A'], [1, '#B6E8A8']]); c.fillRect(0, 0, W, H);
    ell(c, 820, 300, 90, 90); c.fillStyle = 'rgba(255,255,230,0.6)'; c.fill(); ell(c, 220, 220, 50, 50); c.fill();
    c.fillStyle = '#5BB0C8'; c.fillRect(0, 1200, W, 200);
    for (const [x, y, h] of [[120, 1220, 380], [880, 1210, 460], [640, 1230, 260]]) { c.fillStyle = '#6E8A4A'; c.fillRect(x - 40, y - h, 80, h); ell(c, x, y - h, 120, 120); c.fillStyle = '#4FA0B8'; c.fill(); for (const [dx, dy] of [[-160, -60], [160, -40]]) { c.fillStyle = '#6E8A4A'; c.fillRect(x + dx * 0.5 - 12, y - h + 40, 24, 160); ell(c, x + dx, y - h + dy, 60, 60); c.fillStyle = '#4FA0B8'; c.fill(); } }
    c.fillStyle = '#7FC7A8'; c.fillRect(0, 1380, W, H); c.fillStyle = '#69B392'; for (let i = 0; i < 12; i++) { ell(c, hash(i) * W, 1450 + hash(i * 3) * 400, 80, 20); c.fill(); }
  },
  afterlife(c, t) {
    c.fillStyle = vgrad(c, 0, H, [[0, '#F7C65C'], [0.6, '#F8E3A8'], [1, '#FFF4D6']]); c.fillRect(0, 0, W, H);
    c.save(); c.translate(540, 600); c.rotate(t * 0.1); c.fillStyle = 'rgba(255,255,255,0.18)'; for (let k = 0; k < 12; k++) { c.rotate(Math.PI / 6); poly(c, [[0, 0], [-80, -1500], [80, -1500]]); c.fill(); } c.restore();
    for (let i = 0; i < 7; i++) cloud(c, (i * 210 + t * 30) % (W + 300) - 200, 1250 + (i % 3) * 130, 1.4, 'rgba(255,255,255,0.92)');
    cloud(c, -60, 1600, 2.4, '#FFFFFF'); cloud(c, 560, 1640, 2.6, '#FFFFFF');
  },
  wasteland(c, t, o) {
    c.fillStyle = vgrad(c, 0, 1250, [[0, '#C98A4A'], [1, '#F1CE8E']]); c.fillRect(0, 0, W, H);
    mountains(c, 1180, ['#B4744A', '#9A5E3A'], 17);
    c.fillStyle = '#D9A66A'; c.fillRect(0, 1300, W, H);
    for (const [x, h, w] of [[90, 460, 120], [960, 520, 140]]) { c.fillStyle = '#A8683E'; c.fillRect(x - w / 2, 1320 - h, w, h); ell(c, x, 1320 - h, w * 0.9, 40); c.fill(); }
    if (o.arena) { c.fillStyle = '#E6E1D6'; poly(c, [[60, 1400], [1020, 1400], [1080, 1700], [0, 1700]]); c.fill(); c.strokeStyle = 'rgba(0,0,0,0.18)'; c.lineWidth = 4; for (let x = 0; x <= W; x += 120) { c.beginPath(); c.moveTo(60 + x * 0.89, 1400); c.lineTo(x, 1700); c.stroke(); } for (let y = 1460; y < 1700; y += 70) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); } }
    if (o.crater) { ell(c, 540, 1520, 380, 80); c.fillStyle = '#8E5A32'; c.fill(); PROPS.pod(c, { x: 540, y: 1490, s: 0.9, open: true }, t); }
    c.strokeStyle = 'rgba(90,50,20,0.4)'; c.lineWidth = 5; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(hash(i) * W, 1350 + hash(i * 2) * 400); c.lineTo(hash(i) * W + 120, 1400 + hash(i * 3) * 400); c.stroke(); }
  },
});

Object.assign(PROPS, {
  pod(c, p, t) {
    const x = p.x + (p.vx || 0) * t, y = p.y + (p.vy || 0) * t; c.save(); c.translate(x, y); c.scale(p.s || 1, p.s || 1);
    if (p.trail) { c.save(); c.rotate(Math.atan2(-(p.vy || 0), -(p.vx || 1))); c.fillStyle = vgrad(c, 0, 0, [[0, 'rgba(255,190,90,0.9)'], [1, 'rgba(255,90,40,0)']]); const g = c.createLinearGradient(0, 0, 600, 0); g.addColorStop(0, 'rgba(255,200,110,0.9)'); g.addColorStop(1, 'rgba(255,80,40,0)'); c.fillStyle = g; poly(c, [[0, -90], [600, -20], [600, 20], [0, 90]]); c.fill(); c.restore(); }
    ell(c, 0, 0, 150, 150); fillStroke(c, '#F2F2F4', 10); ell(c, 50, -40, 40, 40); c.fillStyle = 'rgba(255,255,255,0.6)'; c.fill();
    if (p.open) { c.beginPath(); c.arc(0, 0, 150, Math.PI * 1.05, Math.PI * 1.75); c.lineTo(0, 0); c.closePath(); c.fillStyle = '#2A2A30'; c.fill(); }
    else { ell(c, 0, -10, 80, 70); fillStroke(c, '#C0272D', 8); ell(c, -20, -30, 24, 16); c.fillStyle = 'rgba(255,255,255,0.4)'; c.fill(); if (p.baby) { ell(c, 0, 0, 34, 34); c.fillStyle = '#F1C08F'; c.fill(); c.fillStyle = '#151217'; poly(c, [[-34, -14], [-20, -52], [0, -30], [18, -56], [34, -12]]); c.fill(); } }
    c.restore();
  },
  earth(c, p, t) {
    c.save(); c.translate(p.x, p.y); c.scale(p.s || 1, p.s || 1);
    ell(c, 0, 0, 380, 380); c.fillStyle = 'rgba(110,180,255,0.12)'; c.fill();
    ell(c, 0, 0, 330, 330); c.fillStyle = '#2E7FD0'; c.fill();
    c.save(); ell(c, 0, 0, 330, 330); c.clip(); c.fillStyle = '#58B05A';
    const r = t * 12;
    for (const [x, y, rx, ry] of [[-120, -110, 140, 90], [90, 40, 120, 160], [-160, 160, 90, 70], [180, -170, 70, 50]]) { ell(c, ((x + r + 400) % 800) - 400, y, rx, ry, 0.4); c.fill(); }
    ell(c, 140, 120, 330, 330); c.fillStyle = 'rgba(0,0,30,0.35)'; c.fill(); c.restore();
    ell(c, 0, 0, 330, 330); c.lineWidth = 8; c.strokeStyle = 'rgba(255,255,255,0.35)'; c.stroke();
    if (p.target) { const k = easeOut(t / 0.4); c.strokeStyle = '#E02424'; c.lineWidth = 14; c.globalAlpha = k; c.beginPath(); c.arc(0, 0, 420 - 60 * k, 0, Math.PI * 2); c.stroke(); for (const [a, b] of [[0, -1], [0, 1], [-1, 0], [1, 0]]) { c.beginPath(); c.moveTo(a * 300, b * 300); c.lineTo(a * 470, b * 470); c.stroke(); } c.globalAlpha = 1; }
    if (p.red) { ell(c, 0, 0, 330, 330); c.fillStyle = `rgba(220,30,30,${0.25 + 0.1 * Math.sin(t * 8)})`; c.fill(); }
    c.restore();
  },
  dragon_balls(c, p, t) {
    const pts = [[540, 620], [300, 800], [780, 800], [220, 1080], [860, 1080], [400, 1300], [680, 1300]];
    pts.forEach(([x, y], i) => {
      const k = easeBack((t - i * 0.08) / 0.3); if (k <= 0) return; const b = Math.sin(t * 3 + i) * 10; c.save(); c.translate(x, y + b); c.scale(k, k);
      ell(c, 0, 0, 120, 120); c.fillStyle = 'rgba(255,170,40,0.25)'; c.fill(); ell(c, 0, 0, 95, 95); fillStroke(c, '#F59A1E', 8, '#8A4A0A');
      ell(c, -30, -34, 30, 18, -0.6); c.fillStyle = 'rgba(255,255,255,0.6)'; c.fill();
      const n = i + 1; for (let s = 0; s < n; s++) { const a = s / n * Math.PI * 2, rr2 = n > 1 ? 34 : 0; star5(c, Math.cos(a) * rr2, Math.sin(a) * rr2 + 6, n > 4 ? 13 : 17, '#D62828'); }
      c.restore();
    });
  },
  ape(c, p, t) { // giant ape silhouette with glowing red eyes
    const s = p.s || 1, y = p.y + Math.sin(t * 2) * 8; c.save(); c.translate(p.x, y); c.scale(s, s); c.fillStyle = p.col || '#1A0F12';
    ell(c, 0, -900, 330, 300); c.fill(); for (const sg of [-1, 1]) { ell(c, sg * 300, -1080, 70, 90); c.fill(); }
    c.beginPath(); c.moveTo(-480, -700); c.quadraticCurveTo(-560, 0, -380, 400); c.lineTo(380, 400); c.quadraticCurveTo(560, 0, 480, -700); c.closePath(); c.fill();
    for (const sg of [-1, 1]) { capsule(c, sg * 420, -620, sg * 600, 200, 200); c.fill(); }
    ell(c, 0, -800, 200, 130); c.fillStyle = '#3A2228'; c.fill();
    for (const sg of [-1, 1]) { ell(c, sg * 110, -960, 50, 30); c.fillStyle = '#FF2B2B'; c.shadowColor = '#FF2B2B'; c.shadowBlur = 40; c.fill(); c.shadowBlur = 0; }
    c.beginPath(); c.moveTo(-120, -760); c.lineTo(-60, -700); c.lineTo(0, -760); c.lineTo(60, -700); c.lineTo(120, -760); c.lineTo(120, -690); c.lineTo(-120, -690); c.closePath(); c.fillStyle = '#F2EEE4'; c.fill();
    c.restore();
  },
  grave(c, p, t) {
    c.save(); c.translate(p.x, p.y); c.scale(p.s || 1, p.s || 1);
    c.beginPath(); c.moveTo(-150, 0); c.lineTo(-150, -260); c.arc(0, -260, 150, Math.PI, 0); c.lineTo(150, 0); c.closePath(); fillStroke(c, '#8E949E', 10);
    c.font = '900 44px Poppins'; c.fillStyle = '#4A4E56'; c.textAlign = 'center'; c.fillText('R.I.P.', 0, -250);
    c.restore();
    if (p.ball) { c.save(); c.translate(p.x, p.y - 90 * (p.s || 1)); ell(c, 0, 0, 52, 52); fillStroke(c, '#F59A1E', 6, '#8A4A0A'); for (let s = 0; s < 4; s++) { const a = s / 4 * Math.PI * 2; star5(c, Math.cos(a) * 18, Math.sin(a) * 18 + 3, 9, '#D62828'); } c.restore(); }
    for (const dx of [-210, 210]) { const x = p.x + dx, y = p.y; c.fillStyle = '#2E7A3A'; c.fillRect(x - 4, y - 90, 8, 90); for (let k = 0; k < 5; k++) { ell(c, x + Math.cos(k * 1.26) * 18, y - 100 + Math.sin(k * 1.26) * 18, 14, 14); c.fillStyle = dx < 0 ? '#F2C94C' : '#E8436A'; c.fill(); } }
  },
  beam(c, p, t) { // energy wave
    const k = clamp((t - (p.at0 || 0)) / 0.25, 0, 1); if (k <= 0) return; const x2 = lerp(p.x, p.x2, k), w = p.w || 90, wob = Math.sin(t * 40) * 6;
    const g = c.createLinearGradient(0, p.y - w, 0, p.y + w); g.addColorStop(0, 'rgba(90,190,255,0)'); g.addColorStop(0.3, 'rgba(120,210,255,0.9)'); g.addColorStop(0.5, '#FFFFFF'); g.addColorStop(0.7, 'rgba(120,210,255,0.9)'); g.addColorStop(1, 'rgba(90,190,255,0)');
    c.fillStyle = g; c.fillRect(Math.min(p.x, x2), p.y - w - wob, Math.abs(x2 - p.x), 2 * (w + wob));
    ell(c, x2, p.y, w * 1.4, w * 1.4); c.fillStyle = 'rgba(200,240,255,0.9)'; c.fill();
  },
  baby(c, p, t) { c.save(); c.translate(p.x, p.y); ell(c, 0, 0, 80, 60); fillStroke(c, '#F5F1E6', 7); ell(c, 0, -60, 52, 50); fillStroke(c, '#F1C08F', 7); c.fillStyle = p.hair || '#151217'; poly(c, [[-52, -78], [-36, -130], [-8, -100], [14, -140], [40, -104], [54, -76], [30, -96], [0, -92], [-26, -96]]); c.fill();
    ell(c, -18, -60, 6, 7); c.fill(); ell(c, 18, -60, 6, 7); c.fill(); c.beginPath(); c.arc(0, -46, 12, 0.2, Math.PI - 0.2); c.lineWidth = 4; c.strokeStyle = OUT; c.stroke(); c.restore(); },
  villains_ring(c, p, t) { const L = [['raditz', 150, 900], ['freezer', 920, 820], ['cell', 170, 1700], ['raditz', 930, 1700]]; L.forEach(([n, x, y], i) => drawPerson(c, n, { x, y, scale: 0.5, shadow: true, eyes: '#FF2B2B', t: t + i, pose: 'cross', flip: x > 540 })); },
});

function star5(c, x, y, r, col) { c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr2 = i % 2 ? r * 0.45 : r; c.lineTo(x + Math.cos(a) * rr2, y + Math.sin(a) * rr2); } c.closePath(); c.fillStyle = col; c.fill(); }

Object.assign(PROP_MOTION, { pod: (p, t) => ({ dx: (p.vx || 0) * t, dy: (p.vy || 0) * t }) });
