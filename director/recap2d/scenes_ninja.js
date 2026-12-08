// Recap 2D — ninja-village backgrounds and props (flat vector, same DA).
'use strict';

function stoneFace(c, x, y, r, k, paint, t) {
  ell(c, x, y, r, r * 1.15); c.fillStyle = shade('#B99A78', -0.04 * k); c.fill(); c.lineWidth = 6; c.strokeStyle = 'rgba(70,50,30,0.5)'; c.stroke();
  c.fillStyle = 'rgba(70,50,30,0.55)';
  for (const sg of [-1, 1]) { ell(c, x + sg * r * 0.36, y - r * 0.05, r * 0.13, r * 0.09); c.fill(); c.fillRect(x + sg * r * 0.36 - r * 0.2, y - r * 0.3, r * 0.4, r * 0.07); }
  c.fillRect(x - r * 0.25, y + r * 0.5, r * 0.5, r * 0.07);
  if (k % 2) { c.beginPath(); c.moveTo(x - r * 0.9, y - r * 0.2); for (let i = 0; i <= 6; i++) c.lineTo(x - r * 0.9 + i * r * 0.3, y - r * (0.95 + (i % 2) * 0.3)); c.lineTo(x + r * 0.9, y - r * 0.2); c.quadraticCurveTo(x, y - r * 0.8, x - r * 0.9, y - r * 0.2); c.fillStyle = 'rgba(110,80,55,0.6)'; c.fill(); }
  if (paint > 0) { // graffiti strokes appearing
    const cols = ['#E8436A', '#2F7BE0', '#F2C230', '#3DB85A'];
    c.lineCap = 'round'; c.lineWidth = r * 0.12;
    for (let j = 0; j < 3; j++) { const pk = clamp(paint * 3 - j, 0, 1); if (pk <= 0) continue; c.strokeStyle = cols[(k + j) % 4]; c.beginPath();
      const x0 = x - r * 0.7, y0 = y - r * 0.5 + j * r * 0.45; c.moveTo(x0, y0); for (let i = 1; i <= 8 * pk; i++) c.lineTo(x0 + i * r * 0.18, y0 + Math.sin(i * 1.7 + k) * r * 0.18); c.stroke(); }
  }
}

function roofs(c, y, night, seed) {
  for (let i = 0; i < 9; i++) {
    const x = -40 + i * 135 + hash(seed + i) * 30, w = 150 + hash(i * 3 + seed) * 40, h = 120 + hash(i * 7 + seed) * 120;
    c.fillStyle = night ? '#3A3550' : ['#F2E2C2', '#E8D2AE', '#F4E8D0'][i % 3]; c.fillRect(x, y - h, w, h + 400);
    poly(c, [[x - 18, y - h + 6], [x + w / 2, y - h - 60], [x + w + 18, y - h + 6]]); c.fillStyle = night ? '#4A2A3A' : ['#D8542E', '#C8402A', '#E06A3A'][i % 3]; c.fill();
    c.fillStyle = night ? '#F2C75C' : '#5A7A9A'; c.fillRect(x + w * 0.3, y - h * 0.6, w * 0.2, h * 0.25); c.fillRect(x + w * 0.6, y - h * 0.6, w * 0.15, h * 0.25);
  }
}

Object.assign(BG, {
  konoha(c, t, o) {
    const tod = o.tod || 'day', night = tod === 'night';
    const sky = night ? [[0, '#0B1029'], [1, '#2A3566']] : tod === 'sunset' ? [[0, '#3B2A6E'], [0.55, '#E2607E'], [1, '#FBB45C']] : [[0, '#5FB6E8'], [1, '#CDEBFA']];
    c.fillStyle = vgrad(c, 0, 1200, sky); c.fillRect(0, 0, W, H);
    if (night) { stars(c, 60, 6, 700, t); if (o.redmoon) { ell(c, 760, 300, 260, 260); c.fillStyle = 'rgba(220,40,40,0.15)'; c.fill(); ell(c, 760, 300, 170, 170); c.fillStyle = '#D8343C'; c.fill(); } else { ell(c, 820, 260, 90, 90); c.fillStyle = '#F7F1D6'; c.fill(); } }
    else if (tod === 'day') { cloud(c, 100, 200, 0.9, 'rgba(255,255,255,0.9)'); cloud(c, 760, 150, 0.7, 'rgba(255,255,255,0.85)'); }
    if (o.red) { c.fillStyle = 'rgba(200,40,20,0.35)'; c.fillRect(0, 0, W, H); }
    // carved cliff
    c.fillStyle = night ? '#4A3E4A' : '#A8865E'; c.beginPath(); c.moveTo(-50, 1000); c.lineTo(-50, 430); c.quadraticCurveTo(540, 300, 1130, 430); c.lineTo(1130, 1000); c.closePath(); c.fill();
    const n = o.faces || 4, paint = o.paint ? clamp(t / 1.6, 0, 1) : 0;
    for (let i = 0; i < n; i++) { const x = (i + 0.5) * W / n, r = Math.min(105, 440 / n); c.save(); if (night) c.globalAlpha = 0.6; stoneFace(c, x, 640, r, i, paint, t); c.restore(); }
    if (o.newFace) { const k = easeOut(t / 0.8); c.save(); c.globalAlpha = k; stoneFace(c, W - 70, 640, 70, 1, 0, t); c.restore(); }
    for (const [x, h] of [[60, 260], [1020, 300]]) { c.fillStyle = night ? '#1E3A2A' : '#3E7A3A'; ell(c, x, 1020 - h, 120, 140); c.fill(); }
    roofs(c, 1200, night, 3);
    c.fillStyle = night ? '#2A2A3A' : '#C9A574'; c.fillRect(0, 1380, W, H); c.fillStyle = night ? '#22222E' : '#B8935F'; c.fillRect(0, 1380, W, 16);
  },
  konoha_ruin(c, t, o) {
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#4A3A3A'], [1, '#C8946A']]); c.fillRect(0, 0, W, H);
    for (let i = 0; i < 5; i++) cloud(c, (i * 260 + t * 15) % (W + 300) - 200, 300 + (i % 2) * 160, 1.5, 'rgba(90,70,60,0.5)');
    c.fillStyle = '#8A6A4E'; c.fillRect(0, 1150, W, H);
    ell(c, 540, 1480, 640, 230); c.fillStyle = '#6E5038'; c.fill(); ell(c, 540, 1500, 520, 170); c.fillStyle = '#5A3E2A'; c.fill();
    for (let i = 0; i < 7; i++) { const x = 40 + i * 160 + hash(i) * 40, h = 60 + hash(i * 3) * 160; c.fillStyle = '#7A6A5A'; poly(c, [[x, 1180], [x, 1180 - h], [x + 40, 1180 - h + 30], [x + 70, 1180 - h - 20], [x + 110, 1180]]); c.fill(); }
    c.fillStyle = '#4A3A2A'; for (let i = 0; i < 16; i++) { rr(c, hash(i * 5) * W, 1250 + hash(i * 7) * 600, 30 + hash(i) * 50, 20 + hash(i * 2) * 30, 6); c.fill(); }
    if (o.dust !== false) for (let i = 0; i < 6; i++) { ell(c, 120 + i * 170, 1200 - (t * 40) % 200, 140, 60); c.fillStyle = 'rgba(200,180,150,0.18)'; c.fill(); }
  },
});

Object.assign(PROPS, {
  fox(c, p, t) { // giant nine-tailed fox
    const s = p.s || 1, sil = p.shadow, o = sil ? '#0A0608' : '#E8762A', d = sil ? '#0A0608' : '#B8501A';
    const rise = p.rise ? 300 * (1 - easeOut(t / 0.8)) : 0; c.save(); c.translate(p.x, p.y + rise); c.scale(s, s); if (p.alpha != null) c.globalAlpha = p.alpha;
    for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * 0.32 + Math.sin(t * 2 + i) * 0.08; c.beginPath(); c.moveTo(0, 300); c.bezierCurveTo(Math.cos(a) * 300, 300 + Math.sin(a) * 300, Math.cos(a) * 640, 260 + Math.sin(a) * 700, Math.cos(a + 0.2) * 760, 300 + Math.sin(a + 0.2) * 860);
      c.lineWidth = 150; c.lineCap = 'round'; c.strokeStyle = sil ? o : OUT; c.stroke(); c.lineWidth = 132; c.strokeStyle = i % 2 ? o : d; c.stroke(); }
    ell(c, 0, 420, 330, 300); fillStroke(c, o, 12);
    for (const sg of [-1, 1]) { poly(c, [[sg * 120, -120], [sg * 300, -420], [sg * 260, -40]]); fillStroke(c, o, 12); if (!sil) { poly(c, [[sg * 150, -130], [sg * 270, -330], [sg * 245, -70]]); c.fillStyle = '#3A1A10'; c.fill(); } }
    ell(c, 0, 20, 300, 240); fillStroke(c, o, 12);
    ell(c, 0, 150, 150, 100); c.fillStyle = sil ? o : '#F2C49A'; c.fill();
    for (const sg of [-1, 1]) { poly(c, [[sg * 60, -20], [sg * 210, -80], [sg * 180, 20]]); c.fillStyle = '#FF2B2B'; c.shadowColor = '#FF2B2B'; c.shadowBlur = 30; c.fill(); c.shadowBlur = 0; if (!sil) { poly(c, [[sg * 130, -60], [sg * 140, -60], [sg * 140, 10], [sg * 130, 10]]); c.fillStyle = '#111'; c.fill(); } }
    ell(c, 0, 100, 34, 24); c.fillStyle = '#111'; c.fill();
    c.fillStyle = '#F4F0E6'; for (let i = 0; i < 6; i++) { poly(c, [[-120 + i * 48, 190], [-96 + i * 48, 250], [-72 + i * 48, 190]]); c.fill(); }
    c.restore();
  },
  seal(c, p, t) { // glowing spiral seal
    const k = easeBack(t / 0.4), s = (p.s || 1) * k; c.save(); c.translate(p.x, p.y); c.scale(s, s); c.rotate(t * 1.5);
    ell(c, 0, 0, 220, 220); c.fillStyle = rgba(p.col || '#7FD0FF', 0.18); c.fill();
    c.shadowColor = p.col || '#7FD0FF'; c.shadowBlur = 30; c.strokeStyle = p.col || '#7FD0FF'; c.lineWidth = 10;
    c.beginPath(); for (let a = 0; a < Math.PI * 6; a += 0.15) { const r = 8 + a * 9; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.stroke();
    c.beginPath(); c.arc(0, 0, 200, 0, Math.PI * 2); c.stroke();
    for (let i = 0; i < 8; i++) { c.save(); c.rotate(i * Math.PI / 4); c.fillStyle = p.col || '#7FD0FF'; c.fillRect(160, -8, 30, 16); c.restore(); }
    c.restore();
  },
  ramen(c, p, t) {
    const s = p.s || 1; c.save(); c.translate(p.x, p.y); c.scale(s, s);
    for (let i = 0; i < 3; i++) { c.beginPath(); const x = -60 + i * 60; c.moveTo(x, -90); c.bezierCurveTo(x + 30, -140 - (t * 60 + i * 30) % 60, x - 30, -190, x + 10, -240); c.lineWidth = 10; c.strokeStyle = 'rgba(255,255,255,0.5)'; c.stroke(); }
    ell(c, 0, -60, 190, 46); fillStroke(c, '#F2D28E', 8);
    c.strokeStyle = '#E8C060'; c.lineWidth = 6; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-150 + i * 50, -70); c.quadraticCurveTo(-130 + i * 50, -40, -110 + i * 50, -70); c.stroke(); }
    ell(c, 60, -66, 38, 16); c.fillStyle = '#F4F0E6'; c.fill(); ell(c, 60, -66, 14, 8); c.fillStyle = '#E8436A'; c.fill();
    c.beginPath(); c.moveTo(-195, -60); c.quadraticCurveTo(-170, 60, 0, 70); c.quadraticCurveTo(170, 60, 195, -60); c.closePath(); fillStroke(c, '#D8342C', 8);
    c.beginPath(); c.moveTo(-120, -10); c.lineTo(120, -10); c.lineWidth = 6; c.strokeStyle = '#F4F0E6'; c.stroke();
    c.beginPath(); c.moveTo(120, -200); c.lineTo(20, -60); c.moveTo(150, -190); c.lineTo(50, -55); c.lineWidth = 9; c.strokeStyle = '#8A5A2E'; c.stroke();
    c.restore();
  },
  rasengan(c, p, t) { // swirling energy sphere
    const k = easeBack(t / 0.35), r = (p.r || 90) * k; if (r <= 0) return; c.save(); c.translate(p.x + Math.sin(t * 30) * 2, p.y);
    ell(c, 0, 0, r * 1.6, r * 1.6); c.fillStyle = 'rgba(120,200,255,0.18)'; c.fill();
    ell(c, 0, 0, r, r); c.fillStyle = rgrad(c, 0, 0, 0, r, [[0, '#FFFFFF'], [0.5, '#9ADCFF'], [1, '#3A8CE0']]); c.fill();
    c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 6; for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(0, 0, r * (0.4 + i * 0.12), t * 12 + i, t * 12 + i + 2.2); c.stroke(); }
    c.restore();
  },
  swing(c, p, t) { // tree + swing seat (actors can ride it: on=<id>)
    const m = PROP_MOTION.swing(p, t), L = p.len || 420; c.fillStyle = '#6A4A2E';
    rr(c, p.x + 230, p.y - L - 120, 90, L + 260, 30); c.fill(); c.fillRect(p.x - 140, p.y - L - 40, 420, 46);
    ell(c, p.x + 220, p.y - L - 200, 260, 170); c.fillStyle = '#3E7A3A'; c.fill(); ell(c, p.x + 40, p.y - L - 150, 200, 120); c.fill();
    const sx = p.x + m.dx, sy = p.y + m.dy; c.lineWidth = 7; c.strokeStyle = '#3A2A1E';
    c.beginPath(); c.moveTo(p.x - 135, p.y - L); c.lineTo(sx - 135, sy); c.moveTo(p.x + 135, p.y - L); c.lineTo(sx + 135, sy); c.stroke();
    c.save(); c.translate(sx, sy); c.rotate(m.rot); rr(c, -160, -6, 320, 30, 8); fillStroke(c, '#9C6A3A', 7); c.restore();
  },
  counter(c, p, t) { // wooden ramen-bar counter (front)
    const y = p.y; c.fillStyle = '#8A5A32'; c.fillRect(0, y, W, H - y); c.fillStyle = '#A8703E'; c.fillRect(0, y - 30, W, 40); c.fillStyle = 'rgba(0,0,0,0.2)'; c.fillRect(0, y + 10, W, 14);
    c.lineWidth = 6; c.strokeStyle = OUT; c.beginPath(); c.moveTo(0, y - 30); c.lineTo(W, y - 30); c.stroke();
  },
  crows(c, p, t) { // flock of black crows flying across
    const n = p.n || 9;
    for (let i = 0; i < n; i++) {
      const sp = 260 + hash(i) * 200, x = ((p.dir || 1) > 0 ? -150 + ((t * sp + hash(i * 3) * W) % (W + 300)) : W + 150 - ((t * sp + hash(i * 3) * W) % (W + 300))), y = (p.y || 500) + (hash(i * 7) - 0.5) * (p.h || 700) + Math.sin(t * 3 + i) * 20;
      const s = 0.6 + hash(i * 5) * 0.7, f = Math.sin(t * 14 + i * 2) * 0.9; c.save(); c.translate(x, y); c.scale(s * (p.dir || 1), s);
      c.fillStyle = '#141218'; ell(c, 0, 0, 46, 20); c.fill(); ell(c, 42, -8, 18, 16); c.fill(); poly(c, [[58, -10], [80, -4], [58, 0]]); c.fill(); poly(c, [[-40, -6], [-80, -20], [-80, 10]]); c.fill();
      poly(c, [[-14, -6], [20, -6], [0, -6 - 70 * f]]); c.fill(); ell(c, 46, -12, 4, 4); c.fillStyle = '#E02424'; c.fill(); c.restore();
    }
  },
  dotlines(c, p, t) { // anime speed lines from the edges
    c.strokeStyle = rgba(p.col || '#FFFFFF', 0.5); c.lineWidth = 6;
    for (let i = 0; i < 40; i++) { const a = hash(i) * Math.PI * 2 + Math.floor(t * 12) * 0.3, r0 = 520 + hash(i * 3) * 200; c.beginPath(); c.moveTo(540 + Math.cos(a) * r0, 900 + Math.sin(a) * r0); c.lineTo(540 + Math.cos(a) * 1500, 900 + Math.sin(a) * 1500); c.stroke(); }
  },
});

Object.assign(PROP_MOTION, {
  swing: (p, t) => { const a = Math.sin(t * 2.4) * (p.amp != null ? p.amp : 0.22), L = p.len || 420; return { dx: Math.sin(a) * L, dy: L * (1 - Math.cos(a)), rot: a }; },
});
