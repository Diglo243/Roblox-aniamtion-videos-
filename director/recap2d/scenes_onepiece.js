// Recap 2D — pirate-manga backgrounds and props (flat vector, same DA).
'use strict';

function seaWater(c, t, y0, cols) {
  c.fillStyle = vgrad(c, y0, H, cols); c.fillRect(0, y0, W, H - y0);
  c.fillStyle = 'rgba(255,255,255,0.35)';
  for (let i = 0; i < 14; i++) { const y = y0 + 30 + i * 60, w = 90 + (i % 3) * 40; c.fillRect(((i * 263 + t * (30 + i * 4)) % (W + 300)) - 150, y, w, 6); }
}
function flame(c, x, y, h, t, i) { const f = Math.sin(t * 18 + i) * 0.15 + 1; c.beginPath(); c.moveTo(x - h * 0.3, y); c.quadraticCurveTo(x - h * 0.35, y - h * 0.5 * f, x, y - h * f); c.quadraticCurveTo(x + h * 0.35, y - h * 0.5 * f, x + h * 0.3, y); c.closePath(); }

Object.assign(BG, {
  sea(c, t, o) {
    const tod = o.tod || 'day';
    const sky = tod === 'night' ? [[0, '#0B1029'], [1, '#2A3566']] : tod === 'sunset' ? [[0, '#3B2A6E'], [0.55, '#E2607E'], [1, '#FBB45C']] : tod === 'storm' ? [[0, '#1E2330'], [1, '#56607A']] : [[0, '#4FB0E8'], [1, '#CDEBFA']];
    c.fillStyle = vgrad(c, 0, 1100, sky); c.fillRect(0, 0, W, H);
    if (tod === 'day') { cloud(c, 120, 300, 1, 'rgba(255,255,255,0.9)'); cloud(c, 720, 210, 0.8, 'rgba(255,255,255,0.85)'); }
    if (tod === 'sunset') { ell(c, 540, 1080, 170, 170); c.fillStyle = '#FFD27A'; c.fill(); }
    if (tod === 'night') stars(c, 70, 4, 900, t);
    if (o.island) { ell(c, 860, 1100, 220, 70); c.fillStyle = tod === 'sunset' ? '#5A3A6E' : '#5E9370'; c.fill(); palm(c, 860, 1060, 260, tod === 'sunset' ? '#2A1840' : '#2E6B3A', Math.sin(t) * 6); }
    seaWater(c, t, 1080, tod === 'sunset' ? [[0, '#7B4A8C'], [1, '#274D7E']] : tod === 'night' || tod === 'storm' ? [[0, '#1B2A4E'], [1, '#0B1430']] : [[0, '#2E8FD0'], [1, '#1B5E9C']]);
  },
  auction(c, t, o) { // red hall, stage, curtains, crowd rows
    c.fillStyle = vgrad(c, 0, H, [[0, '#2A080D'], [1, '#4A0F18']]); c.fillRect(0, 0, W, H);
    ell(c, 540, 1100, 520, 700); c.fillStyle = 'rgba(255,220,150,0.10)'; c.fill();
    for (const sg of [0, 1]) { const x0 = sg ? W - 200 : 0; c.fillStyle = '#9C1420'; c.fillRect(x0, 0, 200, 1500); c.fillStyle = 'rgba(0,0,0,0.25)'; for (let k = 0; k < 4; k++) c.fillRect(x0 + 20 + k * 50, 0, 14, 1500); }
    c.fillStyle = '#B01E28'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(W, 120); for (let x = W; x >= 0; x -= 90) c.quadraticCurveTo(x - 45, 200, x - 90, 120); c.closePath(); c.fill();
    c.fillStyle = '#6B3A22'; c.fillRect(0, 1400, W, H); c.fillStyle = '#7E4A2C'; c.fillRect(0, 1400, W, 24);
    if (o.crowd !== false) { c.fillStyle = '#12060A'; for (let r = 0; r < 2; r++) for (let i = 0; i < 9; i++) { const x = 60 + i * 120 + r * 60, y = 1700 + r * 150; ell(c, x, y - 90, 46, 52); c.fill(); rr(c, x - 70, y - 40, 140, 200, 50); c.fill(); } }
  },
  war(c, t, o) { // burning battlefield on ice, fortress behind
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#2A0A0A'], [0.6, '#A8321E'], [1, '#F2873A']]); c.fillRect(0, 0, W, H);
    for (let i = 0; i < 6; i++) { cloud(c, (i * 230 + t * 20) % (W + 300) - 200, 260 + (i % 3) * 140, 1.6, 'rgba(30,12,12,0.55)'); }
    c.fillStyle = '#1A0E10'; c.fillRect(260, 760, 560, 520); c.fillRect(480, 560, 120, 220); poly(c, [[460, 570], [540, 470], [620, 570]]); c.fill();
    for (let x = 270; x < 820; x += 60) c.fillRect(x, 730, 34, 40);
    c.fillStyle = 'rgba(255,170,80,0.6)'; for (let k = 0; k < 6; k++) c.fillRect(310 + k * 85, 900 + (k % 2) * 120, 26, 40);
    c.fillStyle = vgrad(c, 1280, H, [[0, '#BFDDEB'], [1, '#7FA8C2']]); c.fillRect(0, 1280, W, H);
    c.strokeStyle = 'rgba(40,70,100,0.45)'; c.lineWidth = 5; for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(hash(i) * W, 1300 + hash(i * 2) * 500); c.lineTo(hash(i) * W + 140, 1340 + hash(i * 3) * 500); c.lineTo(hash(i) * W + 60, 1420 + hash(i * 5) * 400); c.stroke(); }
    for (let i = 0; i < 5; i++) { flame(c, 80 + i * 230, 1300, 120 + hash(i) * 80, t, i); c.fillStyle = 'rgba(255,140,40,0.85)'; c.fill(); }
  },
  oni(c, t, o) { // demon island in a purple storm
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#0E0718'], [1, '#4A1E5E']]); c.fillRect(0, 0, W, H);
    const fl = (t % 1.7) < 0.08; if (fl) { c.fillStyle = 'rgba(230,210,255,0.35)'; c.fillRect(0, 0, W, H); }
    c.strokeStyle = fl ? '#FFFFFF' : 'rgba(200,170,255,0.0)'; c.lineWidth = 8; c.beginPath(); c.moveTo(820, 0); c.lineTo(760, 220); c.lineTo(830, 260); c.lineTo(740, 520); c.stroke();
    c.fillStyle = '#1A0E22'; c.beginPath(); c.moveTo(80, 1300); c.quadraticCurveTo(140, 700, 540, 640); c.quadraticCurveTo(940, 700, 1000, 1300); c.closePath(); c.fill();
    for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(540 + sg * 260, 760); c.quadraticCurveTo(540 + sg * 420, 600, 540 + sg * 470, 380); c.quadraticCurveTo(540 + sg * 360, 560, 540 + sg * 170, 690); c.closePath(); c.fill(); }
    for (const sg of [-1, 1]) { ell(c, 540 + sg * 120, 880, 70, 55); c.fillStyle = `rgba(255,60,60,${0.5 + 0.3 * Math.sin(t * 3)})`; c.fill(); }
    c.fillStyle = '#1A0E22';
    seaWater(c, t, 1300, [[0, '#2A1440'], [1, '#100818']]);
  },
  arlong(c, t, o) { // fish-man fortress by the sea
    BG.sea(c, t, { tod: 'day' });
    c.save(); const k = o.ruin ? easeOut(t / 0.8) : 0; c.translate(540, 1160); c.rotate(k * 0.12);
    c.fillStyle = '#7C93A8'; c.fillRect(-330, -520, 660, 520); c.fillStyle = '#5E7488'; c.fillRect(-380, -680, 170, 680); c.fillRect(210, -680, 170, 680);
    poly(c, [[-80, -520], [40, -900], [120, -520]]); c.fillStyle = '#3E5468'; c.fill();
    c.fillStyle = '#2A3A4A'; for (let i = 0; i < 4; i++) c.fillRect(-250 + i * 140, -400, 70, 90); c.fillRect(-60, -170, 120, 170);
    if (o.ruin) { c.strokeStyle = '#1A222C'; c.lineWidth = 10; c.beginPath(); c.moveTo(-200, -520); c.lineTo(-120, -300); c.lineTo(-180, -120); c.moveTo(150, -680); c.lineTo(90, -420); c.lineTo(170, -200); c.stroke(); }
    c.restore();
    if (o.ruin) { for (let i = 0; i < 14; i++) { const tt = t - hash(i) * 0.6; if (tt < 0) continue; const x = 220 + hash(i * 3) * 640, y = 500 + hash(i * 5) * 300 + tt * tt * 900; rr(c, x, y, 40 + hash(i) * 40, 30 + hash(i * 2) * 30, 6); fillStroke(c, '#6A7E92', 5); }
      for (let i = 0; i < 6; i++) { ell(c, 200 + i * 140, 1180 - t * 60, 120 + t * 80, 70 + t * 40); c.fillStyle = `rgba(220,210,200,${Math.max(0, 0.5 - t * 0.2)})`; c.fill(); } }
  },
  tower(c, t, o) { // justice tower at sunset
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#3B2A6E'], [0.55, '#E2607E'], [1, '#FBB45C']]); c.fillRect(0, 0, W, H);
    c.fillStyle = '#2A1A3A'; c.fillRect(420, 380, 240, 1000); poly(c, [[400, 390], [540, 220], [680, 390]]); c.fill(); c.fillRect(300, 900, 480, 480);
    c.fillStyle = 'rgba(255,210,140,0.6)'; for (let i = 0; i < 6; i++) c.fillRect(470 + (i % 2) * 100, 480 + Math.floor(i / 2) * 150, 40, 70);
    c.fillStyle = '#4A2E3E'; c.fillRect(0, 1380, W, H); c.fillStyle = '#3A2232'; c.fillRect(0, 1380, W, 20);
  },
});

Object.assign(PROPS, {
  wanted(c, p, t) {
    const s = p.s || 1, k = easeBack(t / 0.3); c.save(); c.translate(p.x, p.y); c.rotate(-0.03); c.scale(s * k, s * k);
    c.shadowColor = 'rgba(0,0,0,0.5)'; c.shadowBlur = 30; c.shadowOffsetY = 14; rr(c, -320, -460, 640, 900, 8); c.fillStyle = '#EAD7A8'; c.fill(); c.shadowColor = 'transparent';
    c.lineWidth = 8; c.strokeStyle = '#8A6A3A'; c.stroke();
    c.fillStyle = 'rgba(140,100,40,0.15)'; for (let i = 0; i < 20; i++) { ell(c, -300 + hash(i) * 600, -440 + hash(i * 3) * 860, 20 + hash(i * 2) * 40, 12 + hash(i * 5) * 20); c.fill(); }
    c.fillStyle = '#3A2A1A'; c.textAlign = 'center'; c.font = '900 120px Poppins'; c.fillText('WANTED', 0, -330);
    rr(c, -250, -290, 500, 380, 6); c.fillStyle = '#F4E6C4'; c.fill(); c.lineWidth = 6; c.stroke();
    c.save(); rr(c, -250, -290, 500, 380, 6); c.clip(); drawPerson(c, p.who || 'luffy', { x: 0, y: 420, scale: 0.6, expr: p.expr || 'joy', noGround: true, t, noPop: true }); c.restore();
    c.font = '900 34px Poppins'; c.fillStyle = '#3A2A1A'; c.fillText('DEAD OR ALIVE', 0, 150);
    c.font = '900 52px Poppins'; c.fillText(p.name || 'MONKEY D. LUFFY', 0, 220);
    if (p.text) { c.font = '900 76px Poppins'; c.fillStyle = '#B0261E'; c.fillText(p.text, 0, 330); } else {
    const v = Math.round((p.value || 3e9) * easeOut((t - 0.3) / 1.2));
    c.font = '900 76px Poppins'; c.fillStyle = '#B0261E'; c.fillText(v.toLocaleString('de-DE'), 0, 320);
    c.font = '800 34px Poppins'; c.fillStyle = '#3A2A1A'; c.fillText('BERRYS', 0, 375); }
    c.restore();
  },
  strawhat(c, p, t) {
    const s = p.s || 1; c.save(); c.translate(p.x, p.y + Math.sin(t * 2) * 14); c.rotate(Math.sin(t * 1.3) * 0.06); c.scale(s, s);
    ell(c, 0, 0, 400, 300); c.fillStyle = 'rgba(255,230,140,0.18)'; c.fill(); c.translate(0, 1050); strawHat(c, OUT, 9, p.kind || 'straw'); c.restore();
  },
  seaking(c, p, t) {
    const s = p.s || 1, rise = 380 * (1 - easeOut(t / 0.7)); c.save(); c.translate(p.x, p.y + rise); c.scale(s * (p.flip ? -1 : 1), s);
    capsule(c, 120, 200, 260, 1400, 330); fillStroke(c, '#3E8E7A', 12);
    capsule(c, 60, 260, 200, 1400, 120); c.fillStyle = '#E8D8A8'; c.fill();
    const jaw = 0.25 + 0.12 * Math.sin(t * 5);
    c.save(); c.rotate(jaw); ell(c, -170, 70, 280, 90); fillStroke(c, '#3E8E7A', 12); c.restore();
    ell(c, -120, -60, 330, 170); fillStroke(c, '#3E8E7A', 12);
    c.fillStyle = '#F2EEE4'; for (let i = 0; i < 7; i++) { poly(c, [[-420 + i * 55, 40], [-395 + i * 55, 100], [-370 + i * 55, 40]]); c.fill(); }
    ell(c, 30, -130, 60, 46); fillStroke(c, '#F7D23A', 8); ell(c, 40, -126, 16, 34); c.fillStyle = '#111'; c.fill();
    c.beginPath(); c.moveTo(-40, -190); c.lineTo(110, -160); c.lineWidth = 12; c.strokeStyle = OUT; c.stroke();
    for (let i = 0; i < 4; i++) { poly(c, [[60 + i * 70, -200], [100 + i * 70, -300], [130 + i * 70, -190]]); fillStroke(c, '#2E6E5E', 8); }
    c.restore();
  },
  rowboat(c, p, t) {
    const m = PROP_MOTION.rowboat(p, t), s = p.s || 1; c.save(); c.translate(p.x + m.dx, p.y + m.dy); c.rotate(m.rot); c.scale(s, s);
    c.beginPath(); c.moveTo(-260, -70); c.lineTo(260, -70); c.quadraticCurveTo(230, 60, 140, 70); c.lineTo(-140, 70); c.quadraticCurveTo(-230, 60, -260, -70); c.closePath(); fillStroke(c, '#9C6A3A', 10);
    c.strokeStyle = 'rgba(0,0,0,0.25)'; c.lineWidth = 5; for (const y2 of [-20, 25]) { c.beginPath(); c.moveTo(-235, y2); c.lineTo(235, y2); c.stroke(); }
    c.restore();
    // water line in front of the hull, full width, so the boat sits IN the sea
    const wy = p.y + m.dy + 40 * s; c.fillStyle = 'rgba(30,120,200,0.92)'; c.beginPath(); c.moveTo(0, H); c.lineTo(0, wy);
    for (let x = 0; x <= W; x += 30) c.lineTo(x, wy + Math.sin(t * 3 + x * 0.015) * 9); c.lineTo(W, H); c.closePath(); c.fill();
    c.fillStyle = 'rgba(255,255,255,0.5)'; for (let i = 0; i < 5; i++) c.fillRect(((i * 251 + t * 50) % (W + 200)) - 100, wy + 30 + i * 40, 110, 6);
  },
  jolly(c, p, t) { // waving pirate flag with a straw-hat skull
    const s = p.s || 1; c.save(); c.translate(p.x, p.y); c.scale(s, s);
    c.fillStyle = '#5A3A22'; c.fillRect(-14, -40, 28, 900);
    c.beginPath(); c.moveTo(14, 0); for (let x = 0; x <= 520; x += 20) c.lineTo(14 + x, Math.sin(t * 5 - x * 0.012) * 26 * (x / 520)); for (let x = 520; x >= 0; x -= 20) c.lineTo(14 + x, 380 + Math.sin(t * 5 - x * 0.012) * 26 * (x / 520)); c.closePath(); fillStroke(c, '#141218', 8);
    c.save(); c.translate(280, 190 + Math.sin(t * 5 - 3.2) * 14);
    for (const a of [0.7, -0.7]) { c.save(); c.rotate(a); rr(c, -170, -20, 340, 40, 20); fillStroke(c, '#F4F0E6', 6); c.restore(); }
    ell(c, 0, -10, 100, 92); fillStroke(c, '#F4F0E6', 6); rr(c, -50, 60, 100, 50, 14); fillStroke(c, '#F4F0E6', 6);
    for (const sg of [-1, 1]) { ell(c, sg * 38, -4, 24, 28); c.fillStyle = '#141218'; c.fill(); }
    c.scale(0.42, 0.42); c.translate(0, 780); strawHat(c, OUT, 12, 'straw'); c.restore();
    c.restore();
  },
  govflag(c, p, t) { // generic world-government-style banner (optionally burning)
    const s = p.s || 1; c.save(); c.translate(p.x, p.y); c.scale(s, s);
    c.fillStyle = '#5A3A22'; c.fillRect(-14, -60, 28, 1000);
    c.beginPath(); c.moveTo(14, 0); for (let x = 0; x <= 500; x += 20) c.lineTo(14 + x, Math.sin(t * 4 - x * 0.012) * 20 * (x / 500)); for (let x = 500; x >= 0; x -= 20) c.lineTo(14 + x, 360 + Math.sin(t * 4 - x * 0.012) * 20 * (x / 500)); c.closePath();
    fillStroke(c, '#F2EEE4', 8); c.save(); c.clip();
    ell(c, 264, 180, 110, 110); c.lineWidth = 14; c.strokeStyle = '#2C4E9A'; c.stroke(); c.beginPath(); c.moveTo(154, 180); c.lineTo(374, 180); c.moveTo(264, 70); c.lineTo(264, 290); c.stroke();
    ell(c, 264, 180, 60, 110); c.stroke();
    if (p.burn) { const k = clamp((t - 0.3) / 1.4, 0, 1); c.fillStyle = 'rgba(20,10,10,0.92)'; c.beginPath(); c.moveTo(0, 400); for (let x = 0; x <= 540; x += 30) c.lineTo(x, 400 - k * 420 - Math.sin(x * 0.05 + t * 6) * 30); c.lineTo(540, 400); c.closePath(); c.fill(); }
    c.restore();
    if (p.burn) { const k = clamp((t - 0.3) / 1.4, 0, 1); for (let i = 0; i < 9; i++) { flame(c, 40 + i * 60, 380 - k * 420 + 40, 120 + hash(i) * 70, t, i); c.fillStyle = i % 2 ? 'rgba(255,190,60,0.9)' : 'rgba(255,100,30,0.9)'; c.fill(); } }
    c.restore();
  },
  fruit(c, p, t) { // swirly devil-fruit, optional red cross
    const s = (p.s || 1) * easeBack(t / 0.3); c.save(); c.translate(p.x, p.y + Math.sin(t * 2) * 10); c.scale(s, s);
    ell(c, 0, 0, 260, 240); c.fillStyle = 'rgba(180,90,255,0.18)'; c.fill();
    ell(c, 0, 20, 190, 180); fillStroke(c, '#7B3FB8', 10);
    c.strokeStyle = '#4E1E86'; c.lineWidth = 9; for (const [x, y] of [[-80, -40], [60, -60], [-40, 70], [90, 60], [0, 0]]) { c.beginPath(); for (let a = 0; a < Math.PI * 3.2; a += 0.2) { const r = a * 9; c.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); } c.stroke(); }
    c.beginPath(); c.moveTo(0, -150); c.quadraticCurveTo(20, -230, -10, -260); c.lineWidth = 16; c.strokeStyle = '#3E7A2A'; c.stroke();
    ell(c, 50, -220, 60, 26, -0.4); fillStroke(c, '#5DB04A', 7);
    if (p.cross && t > (p.crossAt || 0.5)) { const k = easeOut((t - (p.crossAt || 0.5)) / 0.15); c.lineCap = 'round'; c.lineWidth = 40; c.strokeStyle = '#E02424'; c.beginPath(); c.moveTo(-220, -220); c.lineTo(-220 + 440 * k, -220 + 440 * k); c.stroke(); if (k >= 1) { const k2 = easeOut((t - (p.crossAt || 0.5) - 0.15) / 0.15); c.beginPath(); c.moveTo(220, -220); c.lineTo(220 - 440 * k2, -220 + 440 * k2); c.stroke(); } }
    c.restore();
  },
  comments(c, p, t) { // hater comment bubbles popping in
    (p.items || []).forEach((it, i) => {
      const at = it.at || 0; if (t < at) return; const k = easeBack((t - at) / 0.25), y = (p.y || 330) + i * 170;
      c.save(); c.translate(540 + (i % 2 ? 40 : -40), y); c.scale(k, k);
      c.font = '800 44px Poppins'; const w = Math.max(520, c.measureText(it.text).width + 220);
      rr(c, -w / 2, -60, w, 120, 30); c.fillStyle = '#FFFFFF'; c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 18; c.fill(); c.shadowColor = 'transparent';
      ell(c, -w / 2 + 62, 0, 38, 38); c.fillStyle = it.col || '#8E8E9A'; c.fill();
      c.fillStyle = '#1A1A22'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText(it.text, -w / 2 + 120, 2);
      c.font = '900 42px Poppins'; c.fillStyle = '#E02424'; c.textAlign = 'right'; c.fillText(it.icon || '👎', w / 2 - 26, 2);
      c.restore(); c.textBaseline = 'alphabetic';
    });
  },
  rubber_fist(c, p, t) { // stretching arm punch
    const k = easeOut((t - (p.at0 || 0)) / 0.18); if (k <= 0) return; const x2 = lerp(p.x, p.x2, k), y2 = lerp(p.y, p.y2, k);
    capsule(c, p.x, p.y, x2, y2, 62); fillStroke(c, p.skin || '#F1C08F', 9);
    ell(c, x2, y2, 78, 70); fillStroke(c, p.skin || '#F1C08F', 9);
    c.strokeStyle = OUT; c.lineWidth = 6; c.beginPath(); for (let i = -1; i <= 1; i++) { c.moveTo(x2 + 20, y2 + i * 24 - 10); c.lineTo(x2 + 60, y2 + i * 24 - 10); } c.stroke();
    if (k >= 1) { c.save(); c.translate(x2 + 40, y2); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, r1 = 90, r2 = 150 + (i % 2) * 60; c.beginPath(); c.moveTo(Math.cos(a) * r1, Math.sin(a) * r1); c.lineTo(Math.cos(a) * r2, Math.sin(a) * r2); c.lineWidth = 10; c.strokeStyle = '#FFE36B'; c.stroke(); } c.restore(); }
  },
  lava_fist(c, p, t) { // molten fist crashing down
    const k = easeOut((t - (p.at0 || 0)) / 0.25); if (k <= 0) return; const x2 = lerp(p.x, p.x2, k), y2 = lerp(p.y, p.y2, k);
    c.save(); c.shadowColor = '#FF5A1E'; c.shadowBlur = 50; capsule(c, p.x, p.y, x2, y2, 150); c.fillStyle = '#C8341A'; c.fill(); ell(c, x2, y2, 160, 140); c.fillStyle = '#E8541E'; c.fill(); c.restore();
    c.fillStyle = 'rgba(255,220,90,0.8)'; for (let i = 0; i < 8; i++) { ell(c, lerp(p.x, x2, hash(i)) + (hash(i * 3) - 0.5) * 80, lerp(p.y, y2, hash(i)) + (hash(i * 5) - 0.5) * 80, 16, 10); c.fill(); }
  },
  crowd(c, p, t) { // silhouette crowd of given characters
    const n = p.n || 6, L = p.chars || ['marine'];
    for (let i = 0; i < n; i++) { const x = (i + 0.5) * W / n + (hash(i) - 0.5) * 60; drawPerson(c, L[i % L.length], { x, y: p.y + (i % 2) * 40, scale: p.s || 0.55, shadow: !p.color, eyes: p.eyes || null, t: t + i * 0.37, seed: i * 1.7, flip: i % 2, pose: Array.isArray(p.pose) ? p.pose[i % p.pose.length] : (p.pose || 'stand'), expr: p.expr || 'neutral', noPop: true, acts: p.jump ? [{ type: 'jump', at: (i * 0.23) % 0.7, dur: 0.45, h: 90 }, { type: 'jump', at: 0.9 + (i * 0.19) % 0.6, dur: 0.45, h: 90 }] : null }); }
  },
  water(c, p, t) { // front water surface (for sinking)
    const y = p.y; c.fillStyle = 'rgba(30,110,190,0.78)'; c.beginPath(); c.moveTo(0, H); c.lineTo(0, y); for (let x = 0; x <= W; x += 40) c.lineTo(x, y + Math.sin(t * 4 + x * 0.02) * 14); c.lineTo(W, H); c.closePath(); c.fill();
    for (let i = 0; i < 10; i++) { const by = y - 40 - ((t * 260 + i * 90) % 500); if (by < y - 520) continue; ell(c, 480 + Math.sin(i * 2 + t * 3) * 120, by + 600, 12 + (i % 3) * 6, 12 + (i % 3) * 6); c.lineWidth = 4; c.strokeStyle = 'rgba(255,255,255,0.7)'; c.stroke(); }
  },
  vs(c, p, t) { const k = easeBack(t / 0.3); c.save(); c.translate(p.x || 540, p.y || 900); c.scale(k, k); c.rotate(-0.08); c.font = '900 150px Poppins'; c.textAlign = 'center'; c.lineWidth = 18; c.strokeStyle = OUT; c.strokeText(p.text || 'VS', 0, 0); c.fillStyle = p.col || '#FFD21F'; c.fillText(p.text || 'VS', 0, 0); c.restore(); },
});

Object.assign(PROP_MOTION, {
  rowboat: (p, t) => ({ dx: (p.vx || 0) * t, dy: Math.sin(t * 2.2) * 10, rot: Math.sin(t * 2.2) * 0.03 }),
  seaking: (p, t) => ({ dy: 380 * (p.s || 1) * (1 - easeOut(t / 0.7)) }),
});
