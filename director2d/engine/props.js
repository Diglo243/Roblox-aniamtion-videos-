// Props, inserts and effects for the 2D engine. All drawn around (0,0) = prop's anchor (bottom centre).
'use strict';

function flame(c, x, y, t, seed, s = 1) {
  const f = 1 + 0.12 * Math.sin(t * 22 + seed) + 0.08 * Math.sin(t * 37 + seed * 2);
  c.save(); c.translate(x, y); c.scale(s, s * f); c.rotate(Math.sin(t * 9 + seed) * 0.08);
  c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(14, -8, 0, 2); c.quadraticCurveTo(-14, -8, 0, -30); fillStroke(c, '#ffb23f', 3.5);
  c.beginPath(); c.moveTo(0, -18); c.quadraticCurveTo(6, -5, 0, 0); c.quadraticCurveTo(-6, -5, 0, -18); c.fillStyle = '#fff3a0'; c.fill();
  c.restore();
}
function smokePuff(c, x, y, k) { c.save(); c.globalAlpha = (1 - k) * 0.7; ell(c, x + k * 10, y - k * 60, 10 + k * 14, 10 + k * 14, '#e6e6ee', 3); c.restore(); }

// cake: {tiers, w, candles, text, number, out (local time candles get blown out), colors}
function drawCake(c, p, t, x = 0, y = 0) {
  const tiers = p.tiers || 1, w = p.w || 260;
  const th = p.tierH || w * 0.36;
  const cols = p.colors || ['#ffc4dc', '#fff0f6', '#c9b6ff', '#ffe0a3', '#b8f0d8'];
  c.save(); c.translate(x, y);
  // plate
  ell(c, 0, 0, w * 0.66, w * 0.09, '#ffffff', 5);
  let yy = -w * 0.04; let ww = w;
  for (let i = 0; i < tiers; i++) {
    const col = cols[i % cols.length];
    rect(c, -ww / 2, yy - th, ww, th, 18, col, 5);
    // drips
    c.beginPath(); c.moveTo(-ww / 2 + 4, yy - th + 16);
    const n = 6; for (let k = 0; k <= n; k++) { const xx = -ww / 2 + 4 + (ww - 8) * k / n; c.lineTo(xx, yy - th + 16 + (k % 2 ? 22 : 8)); }
    c.lineTo(ww / 2 - 4, yy - th + 12); c.lineTo(ww / 2 - 4, yy - th + 6); c.lineTo(-ww / 2 + 4, yy - th + 6); c.closePath();
    c.fillStyle = '#ffffff'; c.fill();
    // sprinkles
    for (let k = 0; k < 7; k++) { const sx = -ww / 2 + 20 + (ww - 40) * hash(k + i * 9); const sy = yy - th * 0.35 + 10 * hash(k * 3 + i); c.save(); c.translate(sx, sy); c.rotate(hash(k * 7) * 3); c.fillStyle = ['#ff5d8f', '#ffd23f', '#5ec8ff', '#7b3fe4'][k % 4]; c.fillRect(-6, -2, 12, 4); c.restore(); }
    rect(c, -ww / 2, yy - th, ww, th, 18, null, 5);
    yy -= th - 4; ww *= 0.78;
  }
  if (p.text) {
    const lines = Array.isArray(p.text) ? p.text : [p.text];
    const prog = p.textProgress === undefined ? 1 : p.textProgress;
    lines.forEach((s, i) => {
      const k = clamp01(prog * lines.length - i); if (k <= 0) return;
      const shown = s.slice(0, Math.ceil(s.length * k));
      text(c, shown, 0, -w * 0.04 - th * (0.62 - i * 0.3 / Math.max(1, lines.length - 1)) + (lines.length > 1 ? -th * 0.1 : 0), p.textSize || w * 0.085, p.textColor || '#d94680', { font: 'Poppins', weight: 800 });
    });
  }
  // candles
  const nC = p.candles || 0; const topY = yy + 4;
  for (let k = 0; k < nC; k++) {
    const cx = (nC === 1 ? 0 : -ww * 0.32 + ww * 0.64 * k / (nC - 1));
    rect(c, cx - 7, topY - 54, 14, 54, 5, ['#7fd0ff', '#ff8fb8', '#ffd23f', '#b6f09a'][k % 4], 4);
    const outT = p.out === undefined ? 1e9 : p.out;
    if (t < outT) flame(c, cx, topY - 58, t, k * 3.3);
    else if (t < outT + 0.8) smokePuff(c, cx, topY - 60, (t - outT) / 0.8);
  }
  if (p.number) { // big number candle on top
    const nx = 0, ny = topY - 4;
    text(c, String(p.number), nx, ny - 60, 120, p.numberColor || '#ffd23f', { outline: 12, weight: 900 });
    if (t < (p.out === undefined ? 1e9 : p.out)) flame(c, nx, ny - 128, t, 9, 1.2);
  }
  c.restore();
}

function drawCalendar(c, p, t) {
  const w = p.w || 300, h = w * 1.12;
  c.save();
  rect(c, -w / 2, -h, w, h, 18, '#ffffff', 6);
  c.beginPath(); rrPath(c, -w / 2, -h, w, h * 0.28, 18); c.save(); c.clip(); c.fillStyle = p.headColor || '#ff6b6b'; c.fillRect(-w / 2, -h, w, h * 0.28); c.restore();
  rect(c, -w / 2, -h, w, h, 18, null, 6);
  line(c, [[-w / 2, -h + h * 0.28], [w / 2, -h + h * 0.28]], 5);
  for (const sx of [-0.28, 0.28]) { rect(c, sx * w - 7, -h - 22, 14, 40, 7, '#cfd6e6', 4); }
  text(c, p.month || 'FÉVRIER', 0, -h + h * 0.14, w * 0.13, '#ffffff', { weight: 900 });
  if (p.grid) {
    // small grid of days
    const cols = 7, rows = 5, gx = -w * 0.42, gy = -h * 0.66, cw = w * 0.84 / cols, ch = h * 0.6 / rows;
    for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) {
      const d = r * cols + k + 1; if (d > (p.days || 28) && !(p.ghost && d === 29)) continue;
      const xx = gx + cw * (k + 0.5), yy = gy + ch * (r + 0.5);
      let col = '#5a4a44';
      if (d === 29 && p.ghost) { c.save(); c.globalAlpha = 0.35; text(c, '29', xx, yy, cw * 0.45, '#9a8a84', { weight: 700 }); c.restore(); continue; }
      if (p.highlight === d) col = '#ff4d4d';
      text(c, String(d), xx, yy, cw * 0.45, col, { weight: 700 });
      if (p.highlight === d && p.mark) drawMark(c, p.mark, xx, yy, cw * 0.55, t - (p.markAt || 0));
    }
  } else {
    const k = p.dayIn === undefined ? 1 : backOut(clamp01((t - p.dayIn) / 0.35));
    c.save(); c.translate(0, -h * 0.38); c.scale(k, k);
    text(c, String(p.day || 29), 0, 0, w * 0.42, p.dayColor || '#3a2c28', { weight: 900 });
    c.restore();
    if (p.mark) drawMark(c, p.mark, 0, -h * 0.38, w * 0.33, t - (p.markAt || 0));
  }
  c.restore();
}
function drawMark(c, mark, x, y, r, lt) {
  if (lt < 0) return;
  const k = clamp01(lt / 0.4);
  c.save(); c.lineCap = 'round'; c.lineWidth = r * 0.16; c.strokeStyle = mark === 'check' ? '#2eb872' : '#ff3b3b';
  if (mark === 'circle') { c.beginPath(); c.ellipse(x, y, r * 1.05, r * 0.9, -0.2, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2.1 * k); c.stroke(); }
  if (mark === 'x') { const a = clamp01(k * 2), b = clamp01(k * 2 - 1); c.beginPath(); c.moveTo(x - r, y - r); c.lineTo(x - r + 2 * r * a, y - r + 2 * r * a); c.stroke(); if (b > 0) { c.beginPath(); c.moveTo(x + r, y - r); c.lineTo(x + r - 2 * r * b, y - r + 2 * r * b); c.stroke(); } }
  if (mark === 'check') { c.beginPath(); c.moveTo(x - r * 0.8, y); c.lineTo(x - r * 0.8 + r * 0.6 * clamp01(k * 2), y + r * 0.6 * clamp01(k * 2)); if (k > 0.5) c.lineTo(x - r * 0.2 + r * 1.2 * clamp01(k * 2 - 1), y + r * 0.6 - r * 1.4 * clamp01(k * 2 - 1)); c.stroke(); }
  c.restore();
}

// speech bubble. p: {text, w, tail:'down'|'left'|'right', size}
function drawBubble(c, p, t) {
  const size = p.size || 56;
  c.save(); c.font = `800 ${size}px Poppins`;
  const lines = String(p.text).split('\n');
  const tw = Math.max(...lines.map(s => c.measureText(s).width));
  const w = Math.max(tw + size * 1.2, size * 2.4), h = lines.length * size * 1.2 + size * 0.8;
  const x = -w / 2, y = -h;
  c.beginPath(); rrPath(c, x, y, w, h, Math.min(40, h / 2));
  fillStroke(c, p.fill || '#ffffff', 6);
  // tail
  const tl = p.tail === undefined ? 'down' : p.tail;
  if (tl) {
    const tx = tl === 'left' ? -w * 0.28 : tl === 'right' ? w * 0.28 : 0;
    c.beginPath(); c.moveTo(tx - 22, -3); c.lineTo(tx + (tl === 'left' ? -30 : tl === 'right' ? 30 : 0), 40); c.lineTo(tx + 22, -3);
    c.fillStyle = p.fill || '#ffffff'; c.fill(); c.lineWidth = 6; c.strokeStyle = OL; c.lineJoin = 'round'; c.stroke();
    c.fillRect(tx - 18, -9, 36, 8);
  }
  lines.forEach((s, i) => text(c, s, 0, y + size * 0.4 + size * 1.2 * (i + 0.5), size, p.color || '#2b201d', { weight: 800 }));
  c.restore();
}

function drawSymbol(c, kind, t, size = 90, color) {
  c.save();
  const bob = Math.sin(t * 6) * 6; c.translate(0, bob);
  if (kind === '?' || kind === '!' || kind === '!?') text(c, kind, 0, 0, size, color || (kind === '?' ? '#7ee06a' : '#ff5252'), { outline: 10, weight: 900 });
  else if (kind === 'heart') { const s = size / 90; c.scale(s, s); c.beginPath(); c.moveTo(0, 30); c.bezierCurveTo(-60, -10, -28, -52, 0, -22); c.bezierCurveTo(28, -52, 60, -10, 0, 30); fillStroke(c, color || '#ff4f7a', 6); }
  else if (kind === 'note') { const s = size / 90; c.scale(s, s); line(c, [[10, 20], [10, -40], [34, -30]], 7, color || '#7b3fe4'); ell(c, 0, 22, 14, 11, color || '#7b3fe4', 0); }
  else if (kind === 'anger') { const s = size / 90; c.scale(s, s); c.strokeStyle = '#ff3b3b'; c.lineWidth = 9; c.lineCap = 'round'; for (const [a, b] of [[[-30, -8], [-8, -8]], [[-8, -30], [-8, -8]], [[30, 8], [8, 8]], [[8, 30], [8, 8]], [[30, -8], [8, -8]], [[8, -30], [8, -8]], [[-30, 8], [-8, 8]], [[-8, 30], [-8, 8]]]) { c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); } }
  else if (kind === 'sparkle') { const s = size / 90 * (1 + 0.15 * Math.sin(t * 9)); c.scale(s, s); c.rotate(t * 1.5); poly(c, [[0, -44], [10, -10], [44, 0], [10, 10], [0, 44], [-10, 10], [-44, 0], [-10, -10]], color || '#ffd23f', 5); }
  else if (kind === 'drop') { const s = size / 90; c.scale(s, s); c.beginPath(); c.moveTo(0, -48); c.quadraticCurveTo(38, 0, 30, 18); c.arc(0, 18, 30, 0, Math.PI); c.quadraticCurveTo(-38, 0, 0, -48); fillStroke(c, color || '#7fd0ff', 6); ell(c, -10, 14, 8, 12, 'rgba(255,255,255,0.7)', 0); }
  else if (kind === 'check') { const s = size / 90; c.scale(s, s); for (const [w, col] of [[26, OL], [14, color || '#3ccf6e']]) line(c, [[-34, 0], [-8, 26], [38, -30]], w, col); }
  else if (kind === 'cross') { const s = size / 90; c.scale(s, s); for (const [w, col] of [[26, OL], [14, color || '#ff4d4d']]) { line(c, [[-30, -30], [30, 30]], w, col); line(c, [[30, -30], [-30, 30]], w, col); } }
  else if (kind === 'bolt') { const s = size / 90; c.scale(s, s); c.rotate(Math.sin(t * 8) * 0.06); poly(c, [[-6, -50], [26, -50], [8, -10], [30, -10], [-18, 52], [-4, 6], [-26, 6]], color || '#ffd23f', 6); }
  else if (kind === 'cloud') { const s = size / 90; c.scale(s, s); c.translate(0, -Math.sin(t * 6) * 6);
    c.strokeStyle = '#7fd0ff'; c.lineWidth = 6; c.lineCap = 'round'; for (let i = 0; i < 4; i++) { const ph = (t * 2.2 + i * 0.27) % 1; c.beginPath(); c.moveTo(-36 + i * 24 - ph * 8, 28 + ph * 50); c.lineTo(-42 + i * 24 - ph * 8, 40 + ph * 50); c.stroke(); }
    blob(c, [[-60, 20], [-66, -6], [-40, -30], [-10, -46], [26, -40], [52, -22], [64, 4], [50, 22]], color || '#8f98b5', 6);
    poly(c, [[2, 6], [22, 6], [8, 30], [26, 30], [-6, 70], [2, 40], [-14, 40]], '#ffd23f', 4); }
  else if (kind === 'loop') { const s = size / 90; c.scale(s, s); c.rotate(t * 3); c.lineCap = 'round';
    for (const [w, col] of [[16, OL], [8, color || '#5ec8ff']]) { c.strokeStyle = col; c.lineWidth = w; c.beginPath(); c.arc(0, 0, 34, 0.3, Math.PI * 1.75); c.stroke(); }
    poly(c, [[34 * Math.cos(0.3) - 16, 34 * Math.sin(0.3) - 2], [34 * Math.cos(0.3) + 16, 34 * Math.sin(0.3) - 2], [34 * Math.cos(0.3), 34 * Math.sin(0.3) + 20]].map(([x, y]) => [x, y - 6]), color || '#5ec8ff', 5); }
  else if (kind === 'scribble') { const s = size / 90; c.scale(s, s); c.rotate(Math.sin(t * 2) * 0.3); c.lineCap = 'round'; c.lineJoin = 'round';
    const pts = []; for (let i = 0; i <= 60; i++) { const a = i * 0.55 + t * 4; const r = 30 + 14 * Math.sin(i * 1.3); pts.push([Math.cos(a) * r + Math.sin(i * 0.7) * 10, Math.sin(a) * r * 0.75]); }
    for (const [w, col] of [[11, OL], [5, color || '#5a5a7a']]) { c.strokeStyle = col; c.lineWidth = w; c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke(); } }
  c.restore();
}

// accent rays around a point (pride / shock / idea)
function drawRays(c, t, r0 = 170, r1 = 240, n = 12, color = '#ffd23f') {
  c.save(); c.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const a = i / n * Math.PI * 2 + 0.2;
    const k = 0.5 + 0.5 * Math.sin(t * 14 + i * 1.7);
    const a0 = r0 + 10 * k, a1 = r1 + 30 * k;
    c.strokeStyle = OL; c.lineWidth = 14; c.beginPath(); c.moveTo(Math.cos(a) * a0, Math.sin(a) * a0); c.lineTo(Math.cos(a) * a1, Math.sin(a) * a1); c.stroke();
    c.strokeStyle = color; c.lineWidth = 7; c.stroke();
  }
  c.restore();
}

function drawConfetti(c, t, seed = 1, area = [-600, -1200, 1200, 1500], n = 70) {
  const cols = ['#ff5d8f', '#ffd23f', '#5ec8ff', '#7b3fe4', '#7ee06a', '#ff7a1a'];
  for (let i = 0; i < n; i++) {
    const sp = 260 + 200 * hash(i + seed);
    const x = area[0] + area[2] * hash(i * 3.1 + seed) + Math.sin(t * 2 + i) * 30;
    let y = area[1] + ((t * sp + area[3] * hash(i * 7.7 + seed)) % area[3]);
    c.save(); c.translate(x, y); c.rotate(t * (2 + 3 * hash(i)) + i); c.scale(1, Math.abs(Math.sin(t * 5 + i)) + 0.2);
    c.fillStyle = cols[i % cols.length]; c.fillRect(-11, -6, 22, 12); c.restore();
  }
}

function drawGarland(c, x0, x1, y, sag = 60, t = 0) {
  c.beginPath(); c.moveTo(x0, y); c.quadraticCurveTo((x0 + x1) / 2, y + sag * 2, x1, y); c.lineWidth = 4; c.strokeStyle = OL; c.stroke();
  const cols = ['#ff5d8f', '#ffd23f', '#5ec8ff', '#7b3fe4', '#7ee06a', '#ff7a1a'];
  const n = Math.round((x1 - x0) / 70);
  for (let i = 0; i <= n; i++) {
    const u = i / n; const x = lerp(x0, x1, u); const yy = (1 - u) * (1 - u) * y + 2 * u * (1 - u) * (y + sag * 2) + u * u * y;
    c.save(); c.translate(x, yy); c.rotate(Math.sin(t * 1.5 + i) * 0.06);
    poly(c, [[-22, 0], [22, 0], [0, 46]], cols[i % cols.length], 4); c.restore();
  }
}
function drawBalloon(c, x, y, col, t, seed = 0) {
  const dy = Math.sin(t * 1.6 + seed) * 10, dx = Math.sin(t * 1.1 + seed) * 6;
  c.beginPath(); c.moveTo(x + dx, y + dy + 70); c.quadraticCurveTo(x + dx + 20, y + dy + 160, x, y + 260); c.lineWidth = 3; c.strokeStyle = OL; c.stroke();
  ell(c, x + dx, y + dy, 58, 70, col, 6); ell(c, x + dx - 20, y + dy - 26, 12, 18, 'rgba(255,255,255,0.6)', 0);
  poly(c, [[x + dx - 10, y + dy + 76], [x + dx + 10, y + dy + 76], [x + dx, y + dy + 66]], col, 4);
}

function drawPhoneInsert(c, p, t) {
  // big phone filling the frame, chat messages popping in
  const w = 760, h = 1450, x = -w / 2, y = -150 - h / 2;
  rect(c, x, y, w, h, 80, '#20202c', 8);
  rect(c, x + 26, y + 26, w - 52, h - 52, 58, p.screen || '#f4f1ff', 0);
  rect(c, -90, y + 40, 180, 34, 17, '#20202c', 0);
  // header
  c.save(); c.beginPath(); rrPath(c, x + 26, y + 26, w - 52, 200, 58); c.clip(); c.fillStyle = p.headColor || '#7b3fe4'; c.fillRect(x, y, w, 230); c.restore();
  text(c, p.title || 'Les potes', 0, y + 150, 50, '#fff', { weight: 800 });
  let yy = y + 320;
  for (const m of p.messages || []) {
    if (t < m.at) continue;
    const k = backOut(clamp01((t - m.at) / 0.28));
    c.save(); c.font = '700 54px Poppins';
    const lines = m.text.split('\n'); const tw = Math.max(...lines.map(s => c.measureText(s).width));
    const bw = Math.min(w - 120, tw + 70), bh = lines.length * 68 + 44;
    const me = m.me; const bx = me ? x + w - 60 - bw : x + 60;
    c.translate(bx + (me ? bw : 0), yy + bh / 2); c.scale(k, k); c.translate(-(bx + (me ? bw : 0)), -(yy + bh / 2));
    if (!me && m.from) text(c, m.from, bx + 14, yy - 30, 38, '#8a7f99', { align: 'left', weight: 700 });
    rect(c, bx, yy, bw, bh, 34, me ? (p.meColor || '#7b3fe4') : '#ffffff', 5);
    lines.forEach((s, i) => text(c, s, bx + 35, yy + 56 + i * 68, 54, me ? '#fff' : '#2b201d', { align: 'left', weight: 700 }));
    if (m.hl) { // highlight a word
      c.font = '700 54px Poppins'; const pre = lines[lines.length - 1].split(m.hl)[0]; const px = c.measureText(pre).width; const hw = c.measureText(m.hl).width;
      const hk = clamp01((t - m.at - 0.5) / 0.3); c.strokeStyle = '#ff3b3b'; c.lineWidth = 7; c.beginPath(); c.ellipse(bx + 35 + px + hw / 2, yy + 56 + (lines.length - 1) * 68, hw / 2 + 22, 44, -0.05, 0, Math.PI * 2 * hk); c.stroke();
    }
    c.restore();
    yy += bh + 90;
  }
  // typing dots
  if (p.typing && t > p.typing[0] && t < p.typing[1]) {
    rect(c, x + 60, yy, 150, 80, 34, '#ffffff', 5);
    for (let i = 0; i < 3; i++) ell(c, x + 100 + i * 35, yy + 40 - Math.max(0, Math.sin(t * 10 - i)) * 10, 10, 10, '#b0a8c0', 0);
  }
}

// generic furniture / decor used by sets and as props
function drawFurniture(c, type, p, t) {
  switch (type) {
    case 'table': {
      const w = p.w || 700, h = p.h || 200;
      rect(c, -w / 2 + 40, -h + 20, 30, h - 20, 8, '#b9804e', 5); rect(c, w / 2 - 70, -h + 20, 30, h - 20, 8, '#b9804e', 5);
      rect(c, -w / 2, -h - 10, w, 40, 12, p.top || '#d99a5e', 6);
      if (p.cloth) { c.beginPath(); c.moveTo(-w / 2 - 10, -h - 14); c.lineTo(w / 2 + 10, -h - 14); c.lineTo(w / 2 + 20, -h + 90); for (let i = 0; i <= 10; i++) c.lineTo(w / 2 + 20 - (w + 40) * i / 10, -h + 90 + (i % 2 ? 14 : 0)); c.closePath(); fillStroke(c, p.cloth, 6);
        c.save(); c.clip(); c.fillStyle = 'rgba(255,255,255,0.35)'; for (let x = -w / 2; x < w / 2 + 20; x += 50) c.fillRect(x, -h - 20, 22, 120); c.restore(); }
      break;
    }
    case 'hospitalBed': {
      const w = p.w || 520;
      rect(c, -w / 2, -330, 34, 330, 10, '#c9d6e6', 5); rect(c, w / 2 - 34, -260, 34, 260, 10, '#c9d6e6', 5);
      rect(c, -w / 2 + 10, -180, w - 20, 110, 20, '#e8eef6', 6);
      ell(c, -w / 2 + 110, -205, 90, 40, '#ffffff', 5); // pillow
      // blanket (drawn by 'bedBlanket' so the patient can sit between)
      break;
    }
    case 'bedBlanket': {
      const w = p.w || 520;
      c.beginPath(); c.moveTo(-w / 2 + 120, -200); c.quadraticCurveTo(0, -230, w / 2 - 10, -190); c.lineTo(w / 2 - 10, -80); c.lineTo(-w / 2 + 20, -80); c.quadraticCurveTo(-w / 2 + 40, -160, -w / 2 + 120, -200);
      fillStroke(c, p.color || '#9fd3f5', 6);
      c.save(); c.clip(); c.fillStyle = 'rgba(255,255,255,0.35)'; for (let x = -w / 2; x < w / 2; x += 60) { c.beginPath(); c.arc(x, -150, 10, 0, 7); c.fill(); } c.restore();
      rect(c, -w / 2 + 40, -80, w - 60, 26, 8, '#c9d6e6', 5);
      ell(c, -w / 2 + 70, -20, 20, 20, '#6b7a90', 4); ell(c, w / 2 - 60, -20, 20, 20, '#6b7a90', 4);
      break;
    }
    case 'bed': { // side view bed, headboard on the left; mattress top at y=-200
      const w = p.w || 640;
      rect(c, -w / 2 - 20, -430, 50, 430, 16, p.wood || '#b77d4e', 6); rect(c, w / 2 - 30, -270, 40, 270, 14, p.wood || '#b77d4e', 6);
      rect(c, -w / 2, -230, w, 90, 24, '#ffffff', 6); rect(c, -w / 2 + 10, -140, w - 20, 50, 10, p.wood || '#b77d4e', 6);
      ell(c, -w / 2 + 100, -250, 85, 42, p.pillow || '#f4f0ff', 6);
      break;
    }
    case 'duvet': {
      const w = p.w || 470, h = p.h || 230; const br = Math.sin(t * 2.2) * 4;
      c.beginPath(); c.moveTo(-w / 2, -h + 30 + br); c.quadraticCurveTo(-w / 2 + 20, -h - 10 + br, 40, -h + br); c.quadraticCurveTo(w / 2 + 10, -h + 10, w / 2 + 10, -h + 80); c.lineTo(w / 2 + 10, 0); c.lineTo(-w / 2 - 10, 0); c.closePath();
      fillStroke(c, p.color || '#8e6bd8', 6);
      c.save(); c.clip(); c.fillStyle = 'rgba(255,255,255,0.18)'; for (let x = -w / 2; x < w / 2; x += 70) { c.beginPath(); c.arc(x + 20, -h / 2, 12, 0, 7); c.fill(); c.beginPath(); c.arc(x + 55, -h / 2 + 60, 9, 0, 7); c.fill(); } c.restore();
      break;
    }
    case 'bassinet': {
      line(c, [[-70, 0], [-50, -120]], 8); line(c, [[70, 0], [50, -120]], 8);
      c.beginPath(); c.moveTo(-120, -210); c.lineTo(120, -210); c.quadraticCurveTo(110, -110, 0, -110); c.quadraticCurveTo(-110, -110, -120, -210); fillStroke(c, '#e9f6ff', 6);
      break;
    }
    case 'bassinetFront': {
      c.beginPath(); c.moveTo(-125, -190); c.lineTo(125, -190); c.quadraticCurveTo(115, -100, 0, -100); c.quadraticCurveTo(-115, -100, -125, -190); fillStroke(c, '#cfe9ff', 6);
      ell(c, 0, -150, 18, 18, '#ffd23f', 4);
      break;
    }
    case 'sofa': {
      const w = p.w || 600; const col = p.color || '#8fb8de';
      rect(c, -w / 2, -260, w, 170, 40, col, 6); rect(c, -w / 2 - 30, -170, 90, 170, 30, shade(col, -0.08), 6); rect(c, w / 2 - 60, -170, 90, 170, 30, shade(col, -0.08), 6);
      rect(c, -w / 2 + 50, -120, w - 100, 90, 24, shade(col, 0.1), 6);
      break;
    }
    case 'desk': {
      const w = p.w || 360;
      rect(c, -w / 2, -230, w, 34, 10, '#f2e2c6', 6); rect(c, -w / 2 + 14, -200, 30, 200, 6, '#e6d1ad', 5); rect(c, w / 2 - 130, -200, 116, 200, 10, '#e6d1ad', 5);
      for (let i = 0; i < 3; i++) { rect(c, w / 2 - 118, -186 + i * 62, 92, 50, 6, '#f2e2c6', 4); ell(c, w / 2 - 72, -161 + i * 62, 6, 6, '#b08a5a', 2); }
      break;
    }
    case 'chair': {
      rect(c, -60, -260, 120, 150, 20, p.color || '#e3a46a', 6); rect(c, -70, -120, 140, 30, 10, shade(p.color || '#e3a46a', -0.1), 6);
      line(c, [[-55, -90], [-55, 0]], 12); line(c, [[55, -90], [55, 0]], 12);
      break;
    }
    case 'plant': {
      rect(c, -50, -100, 100, 100, 16, p.pot || '#e9875f', 6);
      for (let i = 0; i < 5; i++) { c.save(); c.translate(0, -100); c.rotate(-1 + i * 0.5 + Math.sin(t * 1.2 + i) * 0.03); blob(c, [[0, 0], [24, -70], [0, -150], [-24, -70]], i % 2 ? '#5cbf7a' : '#4aa868', 5); c.restore(); }
      break;
    }
  }
}

// label sticker crossed out at xAt
function drawTag(c, p, t) {
  c.font = `900 ${p.size || 50}px Poppins`; const w = c.measureText(p.text).width + 60, h = (p.size || 50) * 1.6;
  c.save(); c.rotate(p.trot || 0);
  rect(c, -w / 2, -h / 2, w, h, 18, p.color || '#ffe36e', 6); text(c, p.text, 0, 2, p.size || 50, '#2b201d', { weight: 900 });
  if (p.xAt !== undefined && t >= p.xAt) drawMark(c, 'x', 0, 0, Math.min(w, h * 2) * 0.42, t - p.xAt);
  c.restore();
}
// social battery: level 0..1 (track), recharge flag adds a bolt
function drawBattery(c, p, t, lt) {
  const lv = clamp01(track(p.level, lt)); const w = 220, h = 110;
  const col = lv > 0.55 ? '#46c86a' : lv > 0.25 ? '#ffb23f' : '#ff4d4d';
  rect(c, -w / 2, -h / 2, w, h, 20, '#ffffff', 7); rect(c, w / 2 + 2, -22, 18, 44, 6, OL, 0);
  if (lv > 0.01) rect(c, -w / 2 + 12, -h / 2 + 12, (w - 24) * lv, h - 24, 10, col, 0);
  text(c, Math.round(lv * 100) + '%', 0, h * 0.9, 46, col, { outline: 8, weight: 900 });
  if (p.charging) poly(c, [[10, -44], [-22, 6], [0, 6], [-10, 44], [22, -8], [0, -8]], '#ffd23f', 5);
}
function drawBigClock(c, p, t) {
  const r = p.r || 260; ell(c, 0, 0, r, r, '#ffffff', 10); ell(c, 0, 0, r * 0.9, r * 0.9, null, 4);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(c, [[Math.cos(a) * r * 0.72, Math.sin(a) * r * 0.72], [Math.cos(a) * r * 0.84, Math.sin(a) * r * 0.84]], 9); }
  const sp = p.speed || 1; const a1 = -Math.PI / 2 + t * 0.55 * sp, a2 = -Math.PI / 2 + t * 6.6 * sp;
  line(c, [[0, 0], [Math.cos(a1) * r * 0.45, Math.sin(a1) * r * 0.45]], 16); line(c, [[0, 0], [Math.cos(a2) * r * 0.7, Math.sin(a2) * r * 0.7]], 10, '#e04848'); ell(c, 0, 0, 18, 18, OL, 0);
}
function drawThought(c, p, t) {
  const w = p.w || 260, h = p.h || 180;
  ell(c, -w * 0.32, h * 0.62, 18, 18, '#ffffff', 5); ell(c, -w * 0.18, h * 0.42, 28, 28, '#ffffff', 5);
  blob(c, [[-w / 2, 0], [-w * 0.3, -h / 2], [0, -h * 0.58], [w * 0.32, -h / 2], [w / 2, 0], [w * 0.3, h * 0.4], [0, h * 0.46], [-w * 0.3, h * 0.38]], '#ffffff');
  if (p.bulb) { ell(c, 0, -14, 44, 48, '#ffe36e', 6); rect(c, -20, 28, 40, 30, 6, '#b0b8c8', 5); }
  else if (p.text) { const ls = String(p.text).split('\n'), fs = p.size || 70; ls.forEach((l, i) => text(c, l, 0, (i - (ls.length - 1) / 2) * fs * 1.1, fs, p.color || '#2b201d', { weight: 900 })); }
}
function drawPhoneBuzz(c, p, t) {
  const sh = Math.sin(t * 60) * 5 * (Math.sin(t * 3) > 0 ? 1 : 0);
  c.save(); c.translate(sh, 0); c.rotate(-0.2);
  rect(c, -40, -150, 80, 150, 14, '#20202c', 5); rect(c, -32, -140, 64, 128, 8, '#8fd3ff', 0);
  ell(c, 26, -150, 20, 20, '#ff4d4d', 4); text(c, String(p.count || 9), 26, -150, 26, '#fff', { weight: 900 });
  c.restore();
}
function drawWhiteboard(c, p, t) {
  const w = p.w || 640, h = p.h || 400;
  rect(c, -w / 2 - 14, -h - 14, w + 28, h + 28, 14, '#b9c3cf', 6); rect(c, -w / 2, -h, w, h, 8, '#ffffff', 5);
  (p.lines || []).forEach((s, i) => { const wa = p.writeAts ? p.writeAts[i] : (p.writeAt === undefined ? undefined : p.writeAt + i * 0.4); const k = wa === undefined ? 1 : clamp01((t - wa) / 0.4); if (k > 0) text(c, s.slice(0, Math.ceil(s.length * k)), 0, -h + 90 + i * 100, p.size || 64, ['#3e6fb5', '#e04848', '#2eb872'][i % 3], { weight: 900 }); });
  if (p.strike !== undefined && t > p.strike) { const k = clamp01((t - p.strike) / 0.3); line(c, [[-w * 0.4, -h + 90], [-w * 0.4 + w * 0.8 * k, -h + 90]], 12, '#e04848'); }
  if (p.brain) { c.save(); c.translate(0, -h * 0.42); blob(c, [[-120, 0], [-100, -80], [-20, -110], [60, -100], [120, -50], [115, 30], [40, 60], [-60, 55]], '#ffb8c8'); line(c, [[0, -100], [-10, -40], [10, 0], [0, 50]], 5); line(c, [[-70, -50], [-30, -30]], 5); line(c, [[50, -60], [80, -20]], 5); c.restore(); }
}

// ---- DA v2 props ------------------------------------------------------------------------------
// vertical gauge (patience, stress...) whose level follows a track; green -> orange -> red
function drawGauge(c, p, t, lt) {
  const lv = clamp01(track(p.level, lt)); const w = 70, h = 300;
  const col = lv > 0.55 ? '#46c86a' : lv > 0.25 ? '#ffb23f' : '#ff4d4d';
  rect(c, -w / 2, -h, w, h, w / 2, '#2b3346', 7);
  if (lv > 0.02) { c.save(); c.beginPath(); rrPath(c, -w / 2 + 9, -h + 9, w - 18, h - 18, (w - 18) / 2); c.clip(); c.fillStyle = col; const hh = (h - 18) * lv; c.fillRect(-w / 2, -9 - hh, w, hh + 2); c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(-w / 2 + 16, -h, 10, h); c.restore(); }
  if (p.label) text(c, p.label, 0, 34, 30, '#ffffff', { outline: 7, weight: 900 });
}
// glass that fills with water; overflows (splash drops) once level > 1
function drawGlass(c, p, t, lt) {
  const lv = track(p.level, lt); const w = 220, h = 300;
  const shape = () => { c.beginPath(); c.moveTo(-w / 2, -h); c.lineTo(w / 2, -h); c.lineTo(w / 2 - 26, 0); c.lineTo(-w / 2 + 26, 0); c.closePath(); };
  shape(); fillStroke(c, 'rgba(220,240,255,0.55)', 0);
  c.save(); shape(); c.clip();
  const hl = h * Math.min(1, lv) - 6; const wob = Math.sin(lt * 5) * 6;
  c.fillStyle = '#5ec8ff'; c.beginPath(); c.moveTo(-w, -hl + wob); c.quadraticCurveTo(0, -hl - wob * 1.5, w, -hl + wob); c.lineTo(w, 10); c.lineTo(-w, 10); c.closePath(); c.fill();
  c.fillStyle = 'rgba(255,255,255,0.4)'; c.fillRect(-w / 2 + 30, -h, 18, h); c.restore();
  shape(); fillStroke(c, null, 7);
  if (lv > 1) { const k = clamp01((lv - 1) * 4); for (const sd of [-1, 1]) { c.fillStyle = '#5ec8ff'; c.beginPath(); c.moveTo(sd * w / 2, -h); c.quadraticCurveTo(sd * (w / 2 + 30), -h + 40, sd * (w / 2 + 14), -h + 40 + 220 * k); c.lineTo(sd * (w / 2 + 2), -h + 40 + 200 * k); c.quadraticCurveTo(sd * (w / 2 + 10), -h + 30, sd * (w / 2 - 20), -h); c.fill(); }
    for (let i = 0; i < 6; i++) { const a = -Math.PI / 2 + (i - 2.5) * 0.4; const r = 60 + 160 * k; ell(c, Math.cos(a) * r, -h + Math.sin(a) * r * 0.6, 12, 16, '#5ec8ff', 4); } }
  if (p.dropAt !== undefined) { const u = (lt - p.dropAt) / 0.45; if (u > 0 && u < 1) { c.save(); c.translate(0, -h - 380 + 380 * easeIn(u)); drawSymbol(c, 'drop', 0, 110, '#5ec8ff'); c.restore(); } }
}
// grid of tiny people icons (a big sample: "310 adolescents")
function drawCrowdGrid(c, p, t, lt) {
  const cols = p.cols || 12, rows = p.rows || 14, gap = p.gap || 70, n = cols * rows;
  const palette = ['#7b3fe4', '#2ec4a0', '#5ec8ff', '#ff7a1a', '#ff5d8f', '#ffd23f'];
  const show = p.revealDur ? clamp01(lt / p.revealDur) : 1;
  for (let i = 0; i < n * show; i++) {
    const x = (i % cols - (cols - 1) / 2) * gap, y = (Math.floor(i / cols) - (rows - 1) / 2) * gap;
    const col = palette[Math.floor(hash(i * 1.7) * palette.length)];
    ell(c, x, y - 14, 13, 13, '#f2c9a0', 3); c.beginPath(); c.moveTo(x - 20, y + 22); c.quadraticCurveTo(x, y - 12, x + 20, y + 22); c.closePath(); fillStroke(c, col, 3);
  }
}
// row of N day boxes ticked one after another
function drawDays(c, p, t, lt) {
  const n = p.n || 10, gap = p.gap || 92, t0 = p.tickFrom || 0, dt = p.tickEvery || 0.18;
  for (let i = 0; i < n; i++) {
    const x = (i - (n - 1) / 2) * gap; rect(c, x - 38, -38, 76, 76, 12, '#ffffff', 6);
    text(c, String(i + 1), x, -62, 26, '#ffffff', { outline: 6, weight: 900 });
    const u = (lt - t0 - i * dt) / 0.18; if (u > 0) { c.save(); c.translate(x, 0); c.scale(backOut(u) * 0.75, backOut(u) * 0.75); drawSymbol(c, 'check', 0, 90); c.restore(); }
  }
}
function drawBackpack(c, p) {
  const col = p.color || '#ff5d8f';
  rect(c, -90, -190, 180, 190, 40, col, 6); rect(c, -60, -100, 120, 80, 18, shade(col, -0.12), 5);
  c.beginPath(); c.arc(0, -190, 40, Math.PI, 0); c.lineWidth = 14; c.strokeStyle = OL; c.stroke(); c.lineWidth = 6; c.strokeStyle = shade(col, -0.2); c.stroke();
  line(c, [[-60, -70], [60, -70]], 4);
}
// bedroom door that slams at slamAt (BAM)
function drawDoor(c, p, t, lt) {
  const w = 300, h = 600; rect(c, -w / 2 - 22, -h - 22, w + 44, h + 22, 8, '#ffffff', 6);
  const u = p.slamAt === undefined ? 1 : clamp01((lt - p.slamAt + 0.18) / 0.18); let open = 1 - easeIn(u); if (p.openAt !== undefined) open = lt < p.openAt ? 0 : backOut(clamp01((lt - p.openAt) / 0.5));
  c.fillStyle = p.openAt !== undefined ? '#fff3b0' : '#1d1a2e'; c.fillRect(-w / 2, -h, w, h);
  c.save(); c.translate(-w / 2, 0); c.scale(1 - 0.75 * open, 1); rect(c, 0, -h, w, h, 6, p.color || '#c98a5a', 6); rect(c, 30, -h + 40, w - 60, 220, 8, null, 4); rect(c, 30, -h + 300, w - 60, 240, 8, null, 4); ell(c, w - 40, -h / 2, 16, 16, '#ffd23f', 4); c.restore();
}

// horizontal timeline: "past" on the left, "AUJOURD'HUI" on the right; an event marker slides along (pos track 0..1)
function drawTimeline(c, p, t, lt) {
  const w = p.w || 820, pos = clamp01(track(p.pos, lt));
  line(c, [[-w / 2, 0], [w / 2, 0]], 18, OL); line(c, [[-w / 2, 0], [w / 2, 0]], 8, '#ffffff');
  poly(c, [[w / 2 + 40, 0], [w / 2 - 10, -34], [w / 2 - 10, 34]], '#ffffff', 6);
  for (let i = 0; i <= 5; i++) line(c, [[-w / 2 + i * w / 6, -18], [-w / 2 + i * w / 6, 18]], 6);
  text(c, p.left || 'AVANT', -w / 2 + 40, 80, 40, '#ffffff', { outline: 8, weight: 900 });
  text(c, p.right || "AUJOURD'HUI", w / 2 - 90, 80, 40, '#ffd23f', { outline: 8, weight: 900 });
  const x = -w / 2 + 40 + (w - 120) * pos;
  c.save(); c.translate(x, -40 + Math.sin(lt * 4) * 5);
  poly(c, [[0, 40], [-28, 0], [28, 0]], p.color || '#ff5d8f', 5); ell(c, 0, -36, 56, 56, p.color || '#ff5d8f', 6);
  text(c, p.icon || '!', 0, -34, 60, '#ffffff', { outline: 6, weight: 900 }); c.restore();
}
// TV / monitor replaying a scene (laughing heads + replay arrow)
// big phone showing a DM conversation; msgs: [[t, 'L'|'R', text, (kind)]] where kind 'video' draws a play thumbnail
function drawChat(c, p, t, lt) {
  const w = p.w || 420, h = p.h || 760;
  rect(c, -w / 2 - 18, -h - 18, w + 36, h + 36, 56, '#2b2550', 7);
  c.save(); c.beginPath(); rrPath(c, -w / 2, -h, w, h, 42); c.clip();
  c.fillStyle = p.bg || '#f4efff'; c.fillRect(-w / 2, -h, w, h);
  c.fillStyle = '#7b3fe4'; c.fillRect(-w / 2, -h, w, 120);
  ell(c, -w / 2 + 70, -h + 64, 32, 32, p.avatar || '#2ec4a0', 4);
  text(c, p.name || 'Léa', -w / 2 + 120, -h + 64, 38, '#ffffff', { align: 'left', weight: 900 });
  if (p.typingFrom !== undefined && lt >= p.typingFrom && (p.typingTo === undefined || lt < p.typingTo)) text(c, 'écrit…', -w / 2 + 120, -h + 100, 24, '#ffd23f', { align: 'left', weight: 800 });
  let y = -h + 150;
  for (const m of (p.msgs || [])) {
    if (lt < m[0]) continue;
    const k = backOut(clamp01((lt - m[0]) / 0.3));
    const right = m[1] === 'R';
    c.font = '800 30px Poppins';
    const bw = m[3] === 'video' ? 250 : Math.min(w - 70, c.measureText(m[2]).width + 46), bh = m[3] === 'video' ? 170 : 64;
    const bx = right ? w / 2 - 24 - bw : -w / 2 + 24;
    c.save(); c.translate(bx + bw / 2, y + bh / 2); c.scale(k, k);
    rect(c, -bw / 2, -bh / 2, bw, bh, 26, right ? '#c7a6ff' : '#ffffff', 5);
    if (m[3] === 'video') { rect(c, -bw / 2 + 14, -bh / 2 + 14, bw - 28, bh - 28, 16, '#3a3f86', 4); c.beginPath(); c.moveTo(-18, -26); c.lineTo(28, 0); c.lineTo(-18, 26); c.closePath(); fillStroke(c, '#ffd23f', 5); }
    else text(c, m[2], 0, 2, 30, '#2b201d', { weight: 800 });
    c.restore();
    y += bh + 22;
  }
  c.restore();
}

// big numbered badge for list videos ("1", "2"...), with a little wobble
function drawNum(c, p, t) {
  const r = p.r || 120;
  c.rotate(Math.sin(t * 3) * 0.05);
  ell(c, 0, 10, r, r, '#23205a', 0);
  ell(c, 0, 0, r, r, p.color || '#7b3fe4', 9);
  ell(c, 0, 0, r * 0.82, r * 0.82, null, 0);
  c.beginPath(); c.arc(0, 0, r * 0.8, Math.PI * 1.1, Math.PI * 1.5); c.lineWidth = 10; c.strokeStyle = 'rgba(255,255,255,0.35)'; c.stroke();
  text(c, String(p.text), 0, 6, r * 1.25, '#ffd23f', { outline: 12, weight: 900 });
}

// ---- national flags (w x h, top-left at 0,0). country: 'cd' (RD Congo), 'cg' (Congo-Brazzaville), 'fr'
function drawFlagShape(c, country, w, h) {
  c.save(); c.beginPath(); c.rect(0, 0, w, h); c.clip();
  if (country === 'dz') { // Algérie: green | white, red crescent + star
    c.fillStyle = '#006233'; c.fillRect(0, 0, w / 2 + 1, h); c.fillStyle = '#ffffff'; c.fillRect(w / 2, 0, w / 2, h);
    const cx = w / 2, cy = h / 2, R = h * 0.25;
    c.fillStyle = '#d21034'; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill();
    c.fillStyle = 'rgba(0,0,0,0)'; c.save(); c.globalCompositeOperation = 'destination-out'; c.restore();
    // inner circle in the background colours to cut the crescent
    c.save(); c.beginPath(); c.arc(cx + R * 0.25, cy, R * 0.8, 0, 7); c.clip(); c.fillStyle = '#006233'; c.fillRect(0, 0, w / 2, h); c.fillStyle = '#ffffff'; c.fillRect(w / 2, 0, w / 2, h); c.restore();
    const sx = cx + R * 0.45, sy = cy, SR = R * 0.42; c.fillStyle = '#d21034'; c.beginPath();
    for (let i = 0; i < 10; i++) { const a = Math.PI + i * Math.PI / 5, r = i % 2 ? SR * 0.4 : SR; c.lineTo(sx + Math.cos(a) * r, sy + Math.sin(a) * r); }
    c.closePath(); c.fill();
  } else if (country === 'ma') { // Maroc: red, green pentagram outline
    c.fillStyle = '#c1272d'; c.fillRect(0, 0, w, h);
    const cx = w / 2, cy = h / 2, R = h * 0.3; c.strokeStyle = '#006233'; c.lineWidth = Math.max(2, h * 0.05); c.lineJoin = 'miter'; c.beginPath();
    for (let i = 0; i <= 5; i++) { const a = -Math.PI / 2 + i * 4 * Math.PI / 5; c.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); }
    c.closePath(); c.stroke();
  } else if (country === 'tn') { // Tunisie: red, white disc, red crescent + star
    c.fillStyle = '#e70013'; c.fillRect(0, 0, w, h);
    const cx = w / 2, cy = h / 2, R = h * 0.25; c.fillStyle = '#ffffff'; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill();
    c.fillStyle = '#e70013'; c.beginPath(); c.arc(cx - R * 0.08, cy, R * 0.75, 0, 7); c.fill();
    c.fillStyle = '#ffffff'; c.beginPath(); c.arc(cx + R * 0.12, cy, R * 0.6, 0, 7); c.fill();
    const sx = cx + R * 0.18, sy = cy, SR = R * 0.42; c.fillStyle = '#e70013'; c.beginPath();
    for (let i = 0; i < 10; i++) { const a = Math.PI + i * Math.PI / 5, r = i % 2 ? SR * 0.4 : SR; c.lineTo(sx + Math.cos(a) * r, sy + Math.sin(a) * r); }
    c.closePath(); c.fill();
  } else if (country === 'fr') {
    c.fillStyle = '#0055a4'; c.fillRect(0, 0, w / 3 + 1, h); c.fillStyle = '#ffffff'; c.fillRect(w / 3, 0, w / 3 + 1, h); c.fillStyle = '#ef4135'; c.fillRect(2 * w / 3, 0, w / 3, h);
  } else if (country === 'cg') {
    c.fillStyle = '#009543'; c.beginPath(); c.moveTo(0, 0); c.lineTo(w * 0.7, 0); c.lineTo(0, h); c.closePath(); c.fill();
    c.fillStyle = '#dc241f'; c.beginPath(); c.moveTo(w, 0); c.lineTo(w, h); c.lineTo(w * 0.3, h); c.closePath(); c.fill();
    c.strokeStyle = '#fbde4a'; c.lineWidth = h * 0.36; c.beginPath(); c.moveTo(w * 0.5 + h * 0.05, -h * 0.1); c.lineTo(w * 0.5 - h * 0.65, h * 1.1); c.stroke();
  } else { // RD Congo: sky blue, red diagonal edged in yellow, yellow star
    c.fillStyle = '#007fff'; c.fillRect(0, 0, w, h);
    c.lineCap = 'butt';
    c.strokeStyle = '#f7d618'; c.lineWidth = h * 0.34; c.beginPath(); c.moveTo(-w * 0.05, h * 1.05); c.lineTo(w * 1.05, -h * 0.05); c.stroke();
    c.strokeStyle = '#ce1021'; c.lineWidth = h * 0.24; c.beginPath(); c.moveTo(-w * 0.05, h * 1.05); c.lineTo(w * 1.05, -h * 0.05); c.stroke();
    const sx = w * 0.14, sy = h * 0.22, R = h * 0.15; c.fillStyle = '#f7d618'; c.beginPath();
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? R * 0.4 : R; c.lineTo(sx + Math.cos(a) * r, sy + Math.sin(a) * r); }
    c.closePath(); c.fill();
  }
  c.restore();
}
// waving flag: vertical strips shifted by a travelling sine wave, with shading
function drawWavingFlag(c, country, x, y, w, h, t, amp = 18, strips = 48) {
  const sw = w / strips;
  for (let i = 0; i < strips; i++) {
    const u = i / strips, ph = u * 7 - t * 3.2, dy = Math.sin(ph) * amp * (0.25 + u);
    c.save(); c.beginPath(); c.rect(x + i * sw - 0.6, y + dy - 2, sw + 1.2, h + 4); c.clip();
    c.translate(x, y + dy); drawFlagShape(c, country, w, h);
    c.fillStyle = `rgba(${Math.cos(ph) > 0 ? '255,255,255' : '0,0,0'},${Math.abs(Math.cos(ph)) * 0.12})`; c.fillRect(i * sw - 1, -2, sw + 2, h + 4);
    c.restore();
  }
}
// small flag on a pole (world prop): country, w
function drawFlagPole(c, p, t) {
  const w = p.w || 240, h = w * 0.66;
  rect(c, -8, -h - 300, 16, h + 300, 6, '#cfd6e6', 5);
  ell(c, 0, -h - 306, 14, 14, '#ffd23f', 4);
  drawWavingFlag(c, p.country || 'cd', 8, -h - 290, w, h, t, 8, 24);
  c.strokeStyle = OL; c.lineWidth = 5; c.strokeRect(8, -h - 290, w, h);
}

// flag hung on a wall with two pins, fabric gently waving (world prop; x,y = top centre)
function drawWallFlag(c, p, t) {
  const w = p.w || 520, h = w * 0.66;
  c.fillStyle = 'rgba(30,20,60,0.18)'; c.fillRect(-w / 2 + 14, 16, w, h);
  drawWavingFlag(c, p.country || 'cd', -w / 2, 0, w, h, t, p.amp || 7, 36);
  c.strokeStyle = OL; c.lineWidth = 5; c.strokeRect(-w / 2, 0, w, h);
  for (const sx of [-w / 2 + 18, w / 2 - 18]) { ell(c, sx, 14, 13, 13, '#e53950', 4); ell(c, sx - 4, 10, 4, 4, 'rgba(255,255,255,0.7)', 0); }
}

// illustrative icons (brand style, ~size px tall): plane, building, mall, tower, house, bus, bill, cap, coin, briefcase, stairs, cv
function p_coinDrop(t) { const k = (t % 1.6) / 0.6; return k < 1 ? k : 0; }
function p_flag(C) { return C === 'full'; }
function p_label(t) { return '€'; }
function drawIcon(c, kind, t, size = 160, color) {
  const s = size / 160; c.save(); c.scale(s, s);
  const C = color;
  if (kind === 'plane') {
    c.rotate(-0.12);
    rect(c, -95, -18, 190, 36, 18, C || '#ffffff', 6);
    poly(c, [[-10, -10], [40, -10], [-30, -75], [-55, -75]], '#7b3fe4', 6); poly(c, [[-10, 10], [40, 10], [-30, 75], [-55, 75]], '#7b3fe4', 6);
    poly(c, [[-95, -10], [-70, -10], [-90, -50], [-105, -50]], '#ffd23f', 5);
    for (let i = 0; i < 4; i++) ell(c, 10 + i * 20, -3, 6, 6, '#7fd0ff', 3);
  } else if (kind === 'building') {
    rect(c, -60, -150, 120, 150, 6, C || '#9aa6c4', 6);
    for (let r = 0; r < 5; r++) for (let q = 0; q < 3; q++) rect(c, -44 + q * 32, -136 + r * 26, 22, 16, 3, (r + q + Math.floor(t * 2)) % 4 ? '#ffe9a8' : '#5a6a99', 3);
    rect(c, -14, -26, 28, 26, 3, '#5b3b2a', 4);
  } else if (kind === 'tower') {
    rect(c, -50, -170, 100, 170, 6, C || '#7fb3ff', 6); for (let r = 0; r < 7; r++) line(c, [[-50, -150 + r * 22], [50, -150 + r * 22]], 4, '#cfe6ff');
    line(c, [[0, -170], [0, -200]], 6); ell(c, 0, -204, 7, 7, '#ff5252', 3);
  } else if (kind === 'mall') {
    rect(c, -95, -110, 190, 110, 8, C || '#ff9ec4', 6); poly(c, [[-105, -110], [105, -110], [85, -150], [-85, -150]], '#ffd23f', 6);
    text(c, 'SHOP', 0, -130, 30, '#2b201d', { weight: 900 });
    for (const x of [-60, 60]) rect(c, x - 26, -84, 52, 40, 4, '#cfe6ff', 4); rect(c, -24, -60, 48, 60, 4, '#7fd0ff', 4);
  } else if (kind === 'house') {
    poly(c, [[-80, -80], [0, -150], [80, -80]], '#e53950', 6); rect(c, -64, -84, 128, 84, 4, C || '#ffe3b3', 6);
    rect(c, -18, -50, 36, 50, 4, '#c98a5a', 4); rect(c, 26, -66, 26, 24, 3, '#7fd0ff', 3);
  } else if (kind === 'bus') {
    rect(c, -95, -100, 190, 90, 18, C || '#ffd23f', 6); for (let i = 0; i < 4; i++) rect(c, -80 + i * 42, -88, 32, 30, 4, '#cfe6ff', 3);
    ell(c, -55, -8, 18, 18, '#2b2b3a', 5); ell(c, 55, -8, 18, 18, '#2b2b3a', 5);
  } else if (kind === 'bill') {
    c.rotate(0.06); rect(c, -60, -150, 120, 150, 6, '#ffffff', 6); text(c, 'FACTURE', 0, -122, 22, '#e53950', { weight: 900 });
    for (let i = 0; i < 4; i++) line(c, [[-40, -94 + i * 20], [40, -94 + i * 20]], 4, '#cfd6e6'); text(c, '€€€', 10, -20, 30, '#2b201d', { weight: 900 });
  } else if (kind === 'cap') {
    poly(c, [[-100, -60], [0, -100], [100, -60], [0, -20]], C || '#2b2550', 6); rect(c, -50, -50, 100, 40, 10, C || '#2b2550', 6);
    line(c, [[70, -62], [78, 0]], 5, '#ffd23f'); ell(c, 78, 6, 10, 12, '#ffd23f', 4);
  } else if (kind === 'coin') {
    c.scale(Math.cos(t * 4), 1); ell(c, 0, -60, 60, 60, C || '#ffd23f', 6); ell(c, 0, -60, 44, 44, null, 4); text(c, '€', 0, -58, 56, '#b8860b', { weight: 900 });
  } else if (kind === 'briefcase') {
    rect(c, -80, -110, 160, 110, 12, C || '#8a5a3a', 6); rect(c, -30, -136, 60, 30, 10, null, 6); line(c, [[-80, -64], [80, -64]], 5); rect(c, -12, -74, 24, 20, 4, '#ffd23f', 4);
  } else if (kind === 'stairs') {
    for (let i = 0; i < 4; i++) rect(c, -100 + i * 50, -40 - i * 40, 50, 40 + i * 40, 4, C || '#9be7a8', 5);
    c.save(); c.translate(65, -205 + Math.sin(t * 5) * 4); poly(c, [[0, -30], [24, 0], [8, 0], [8, 26], [-8, 26], [-8, 0], [-24, 0]], '#ffd23f', 5); c.restore();
  } else if (kind === 'cv') {
    rect(c, -60, -150, 120, 150, 6, '#ffffff', 6); ell(c, -26, -118, 16, 16, '#c7a6ff', 4); text(c, 'CV', 24, -118, 30, '#7b3fe4', { weight: 900 });
    for (let i = 0; i < 4; i++) line(c, [[-40, -80 + i * 20], [40, -80 + i * 20]], 4, '#cfd6e6');
  } else if (kind === 'piggy') {
    ell(c, 0, -70, 90, 66, C || '#ff9ec4', 6); ell(c, 78, -78, 26, 22, shade(C || '#ff9ec4', -0.08), 5); ell(c, 72, -80, 5, 6, OL, 0); ell(c, 84, -80, 5, 6, OL, 0);
    poly(c, [[-40, -128], [-20, -150], [-10, -124]], C || '#ff9ec4', 5); ell(c, 30, -96, 7, 7, OL, 0);
    for (const x of [-50, -15, 25, 55]) rect(c, x - 11, -16, 22, 26, 6, C || '#ff9ec4', 5);
    rect(c, -26, -140, 52, 10, 4, OL, 0);
    if (p_coinDrop(t)) { const k = p_coinDrop(t); c.save(); c.translate(0, -230 + k * 90); ell(c, 0, 0, 22, 22, '#ffd23f', 4); c.restore(); }
  } else if (kind === 'wallet') {
    rect(c, -90, -120, 180, 120, 18, C || '#8a5a3a', 6); rect(c, 30, -86, 70, 50, 14, shade(C || '#8a5a3a', -0.15), 5); ell(c, 64, -61, 10, 10, '#ffd23f', 4);
    if (!p_flag(C)) { c.save(); c.globalAlpha = 0.85; for (let i = 0; i < 3; i++) { const k = (t * 0.7 + i / 3) % 1; ell(c, -30 + i * 14, -140 - k * 80, 6, 6, 'rgba(200,200,220,0.9)', 2); } c.restore(); }
  } else if (kind === 'card') {
    c.rotate(-0.1); rect(c, -100, -130, 200, 126, 16, C || '#7b3fe4', 6); rect(c, -76, -100, 44, 34, 6, '#ffd23f', 4); line(c, [[-76, -40], [70, -40]], 6, 'rgba(255,255,255,0.7)');
    text(c, '0,00 €', 30, -84, 26, '#ffffff', { weight: 900 });
  } else if (kind === 'bulb') {
    ell(c, 0, -100, 62, 62, C || '#ffd23f', 6); rect(c, -28, -46, 56, 40, 8, '#cfd6e6', 5); line(c, [[-20, -110], [-8, -84], [8, -112], [20, -86]], 5, '#ff8f2a');
    for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + t; line(c, [[Math.cos(a) * 80, -100 + Math.sin(a) * 80], [Math.cos(a) * 98, -100 + Math.sin(a) * 98]], 6, '#ffd23f'); }
  } else if (kind === 'shield') {
    c.beginPath(); c.moveTo(0, -160); c.lineTo(80, -130); c.quadraticCurveTo(80, -30, 0, 0); c.quadraticCurveTo(-80, -30, -80, -130); c.closePath(); fillStroke(c, C || '#5ec8ff', 6);
    line(c, [[-30, -84], [-8, -60], [34, -110]], 12, '#ffffff');
  } else if (kind === 'cart') {
    line(c, [[-100, -140], [-70, -140], [-46, -40], [70, -40], [90, -110], [-58, -110]], 8, OL); poly(c, [[-58, -110], [90, -110], [70, -40], [-46, -40]], C || '#9be7a8', 5);
    for (const [x, col] of [[-20, '#ff5d5d'], [20, '#ffd23f'], [52, '#7fd0ff']]) rect(c, x - 16, -150, 32, 46, 6, col, 4);
    ell(c, -36, -14, 14, 14, '#2b2b3a', 4); ell(c, 60, -14, 14, 14, '#2b2b3a', 4);
  } else if (kind === 'medkit') {
    rect(c, -80, -120, 160, 110, 14, C || '#ffffff', 6); rect(c, -26, -140, 52, 24, 8, null, 5); rect(c, -14, -96, 28, 64, 4, '#e53950', 0); rect(c, -32, -78, 64, 28, 4, '#e53950', 0);
  } else if (kind === 'school') {
    poly(c, [[-100, -100], [0, -160], [100, -100]], '#e53950', 6); rect(c, -86, -104, 172, 104, 4, C || '#ffe3b3', 6); rect(c, -16, -50, 32, 50, 4, '#c98a5a', 4);
    for (const x of [-56, 44]) rect(c, x, -84, 26, 26, 3, '#7fd0ff', 3); ell(c, 0, -112, 14, 14, '#ffffff', 4);
  } else if (kind === 'shirt') {
    poly(c, [[-40, -150], [-100, -120], [-80, -80], [-56, -92], [-56, 0], [56, 0], [56, -92], [80, -80], [100, -120], [40, -150], [0, -120]], C || '#7b3fe4', 6);
    poly(c, [[-14, -132], [14, -132], [6, -70], [-6, -70]], '#ffd23f', 4);
  } else if (kind === 'gift') {
    rect(c, -76, -120, 152, 120, 10, C || '#5ec8ff', 6); rect(c, -86, -140, 172, 34, 8, shade(C || '#5ec8ff', 0.1), 6); rect(c, -14, -140, 28, 140, 0, '#ffd23f', 5);
    ell(c, -30, -152, 30, 18, '#ffd23f', 5); ell(c, 30, -152, 30, 18, '#ffd23f', 5);
  } else if (kind === 'send') {
    rect(c, -56, -170, 112, 170, 18, '#2b2b3a', 6); rect(c, -44, -156, 88, 140, 8, '#9be7a8', 0);
    text(c, '€', 0, -100, 60, '#2e7d4f', { weight: 900 }); const k = (t * 1.2) % 1; c.save(); c.translate(60 + k * 60, -120 - k * 40); poly(c, [[0, -14], [30, 0], [0, 14]], '#ffd23f', 4); c.restore();
  } else if (kind === 'africa') {
    const P = [[-30, -170], [20, -168], [60, -150], [70, -120], [100, -110], [80, -80], [60, -60], [55, -20], [30, 10], [10, 30], [0, 10], [-5, -20], [-20, -60], [-40, -80], [-80, -90], [-95, -120], [-80, -150]];
    poly(c, P, C || '#7ee06a', 6); ell(c, 95, -40, 10, 18, C || '#7ee06a', 4);
  } else if (kind === 'weight') {
    c.beginPath(); c.arc(0, -150, 34, Math.PI, 0); c.lineWidth = 16; c.strokeStyle = OL; c.stroke(); c.lineWidth = 9; c.strokeStyle = '#5a5a70'; c.stroke();
    poly(c, [[-70, -126], [70, -126], [94, 0], [-94, 0]], C || '#3a3a50', 6); text(c, p_label(t), 0, -60, 34, '#ffd23f', { weight: 900 });
  } else if (kind === 'chartdown') {
    rect(c, -100, -150, 200, 150, 10, '#ffffff', 6); line(c, [[-80, -120], [-30, -90], [10, -100], [70, -30]], 10, '#e53950'); poly(c, [[70, -30], [44, -38], [66, -60]], '#e53950', 0);
  } else if (kind === 'plot') {
    poly(c, [[-110, -10], [110, -10], [80, -90], [-80, -90]], C || '#e7c58a', 6);
    for (const [x, y] of [[-110, -10], [110, -10], [80, -90], [-80, -90]]) { line(c, [[x, y], [x, y - 40]], 6); }
    line(c, [[-110, -40], [-80, -120]], 4, '#ffffff'); line(c, [[110, -40], [80, -120]], 4, '#ffffff');
    rect(c, -20, -150, 8, 100, 2, '#8a5a3a', 4); rect(c, -60, -170, 90, 44, 6, '#ffffff', 5); text(c, 'À VENDRE', -15, -148, 16, '#e53950', { weight: 900 });
  } else if (kind === 'shop') {
    rect(c, -90, -130, 180, 130, 8, C || '#ffe3b3', 6);
    for (let i = 0; i < 6; i++) { c.fillStyle = i % 2 ? '#ffffff' : '#e53950'; c.fillRect(-90 + i * 30, -150, 30, 34); } c.strokeStyle = OL; c.lineWidth = 6; c.strokeRect(-90, -150, 180, 34);
    rect(c, -70, -100, 70, 56, 4, '#7fd0ff', 4); rect(c, 18, -96, 52, 96, 4, '#c98a5a', 4);
  } else if (kind === 'crane') {
    line(c, [[-40, 0], [-40, -190]], 14, OL); line(c, [[-40, 0], [-40, -190]], 8, C || '#ffd23f');
    line(c, [[-80, -180], [110, -180]], 12, OL); line(c, [[-80, -180], [110, -180]], 7, C || '#ffd23f');
    const sw = Math.sin(t * 2) * 8; line(c, [[80, -180], [80 + sw, -100]], 3); rect(c, 64 + sw, -100, 32, 26, 4, '#9aa6c4', 4);
    rect(c, -80, -16, 80, 16, 3, '#7a7a8a', 4);
  } else if (kind === 'docs') {
    for (let i = 2; i >= 0; i--) { c.save(); c.translate(i * 14, -i * 10); c.rotate((i - 1) * 0.08); rect(c, -60, -150, 120, 150, 6, '#ffffff', 5); for (let k = 0; k < 4; k++) line(c, [[-40, -120 + k * 22], [40, -120 + k * 22]], 4, '#cfd6e6'); c.restore(); }
    c.save(); c.translate(30, -50); c.rotate(-0.3); ell(c, 0, 0, 34, 34, null, 0); c.strokeStyle = '#e53950'; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 32, 0, 7); c.stroke(); text(c, 'NON', 0, 2, 20, '#e53950', { weight: 900 }); c.restore();
  } else if (kind === 'warning') {
    poly(c, [[0, -170], [100, 0], [-100, 0]], C || '#ffd23f', 7); rect(c, -9, -120, 18, 66, 6, OL, 0); ell(c, 0, -32, 10, 10, OL, 0);
  } else if (kind === 'key') {
    c.rotate(-0.4 + Math.sin(t * 3) * 0.08); ell(c, -50, -70, 40, 40, C || '#ffd23f', 6); ell(c, -50, -70, 14, 14, '#ffffff', 4);
    rect(c, -12, -80, 110, 20, 6, C || '#ffd23f', 5); rect(c, 70, -64, 14, 26, 3, C || '#ffd23f', 4); rect(c, 46, -64, 14, 20, 3, C || '#ffd23f', 4);
  } else if (kind === 'pin') {
    c.translate(0, -Math.abs(Math.sin(t * 4)) * 10); c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-70, -80, -60, -170, 0, -170); c.bezierCurveTo(60, -170, 70, -80, 0, 0); fillStroke(c, C || '#e53950', 6); ell(c, 0, -115, 22, 22, '#ffffff', 4);
  } else if (kind === 'sunset') {
    c.save(); c.beginPath(); c.rect(-110, -170, 220, 170); c.clip();
    c.fillStyle = '#ffd6c9'; c.fillRect(-110, -170, 220, 170); ell(c, 0, -40, 60, 60, '#ff8f2a', 5);
    c.fillStyle = '#7fd0ff'; c.fillRect(-110, -40, 220, 40); line(c, [[-110, -40], [110, -40]], 5);
    line(c, [[60, -40], [70, -140]], 8, '#8a5a3a'); for (const a of [-2.6, -2.0, -1.0, -0.4]) line(c, [[70, -140], [70 + Math.cos(a) * 50, -140 + Math.sin(a) * 30 + 20]], 8, '#3ccf6e');
    c.restore(); c.strokeStyle = OL; c.lineWidth = 6; c.strokeRect(-110, -170, 220, 170);
  } else if (kind === 'handshake') {
    rect(c, -110, -90, 100, 44, 20, '#d9a273', 6); rect(c, 10, -90, 100, 44, 20, '#6b4128', 6); rect(c, -40, -100, 80, 54, 24, '#c98a5a', 6);
    for (let i = 0; i < 3; i++) line(c, [[-20 + i * 18, -96], [-20 + i * 18, -60]], 4, 'rgba(0,0,0,0.35)');
    rect(c, -130, -96, 30, 56, 8, '#2f6db5', 5); rect(c, 100, -96, 30, 56, 8, '#7b3fe4', 5);
  } else if (kind === 'post') {
    rect(c, -90, -190, 180, 190, 14, '#ffffff', 6); ell(c, -64, -166, 14, 14, '#ff9ec4', 4); rect(c, -42, -172, 70, 12, 6, '#cfd6e6', 0);
    c.save(); c.beginPath(); c.rect(-76, -146, 152, 100); c.clip(); c.fillStyle = C || '#7fd0ff'; c.fillRect(-76, -146, 152, 100);
    ell(c, 40, -120, 16, 16, '#ffd23f', 3); poly(c, [[-80, -46], [-30, -110], [10, -60], [40, -86], [80, -46]], '#3ccf6e', 4); c.restore();
    c.strokeStyle = OL; c.lineWidth = 4; c.strokeRect(-76, -146, 152, 100);
    c.save(); c.translate(-58, -24); const hb = 1 + Math.max(0, Math.sin(t * 6)) * 0.18; c.scale(hb, hb); drawSymbol(c, 'heart', t, 30); c.restore();
    text(c, String(120 + Math.floor(t * 37) % 900), 10, -24, 24, '#2b201d', { weight: 900 });
  } else if (kind === 'bag') {
    c.rotate(Math.sin(t * 2.5) * 0.05); c.beginPath(); c.arc(0, -130, 30, Math.PI, 0); c.lineWidth = 8; c.strokeStyle = OL; c.stroke();
    poly(c, [[-70, -130], [70, -130], [82, 0], [-82, 0]], C || '#ff9ec4', 6); ell(c, 0, -66, 30, 30, '#ffd23f', 5); text(c, 'B', 0, -64, 34, '#2b201d', { weight: 900 });
  } else if (kind === 'plate') {
    ell(c, 0, -60, 90, 40, '#ffffff', 6); ell(c, 0, -62, 60, 24, '#f2f4fa', 4);
    ell(c, -16, -70, 20, 12, '#e8823a', 4); ell(c, 18, -66, 18, 11, '#3ccf6e', 4); ell(c, 2, -80, 12, 8, '#e53950', 3);
    rect(c, -122, -120, 12, 100, 5, '#cfd6e6', 4); for (let i = 0; i < 3; i++) rect(c, -128 + i * 8, -140, 5, 24, 2, '#cfd6e6', 2);
    rect(c, 110, -140, 14, 120, 6, '#cfd6e6', 4);
  } else if (kind === 'camera') {
    rect(c, -95, -130, 190, 120, 18, C || '#2b2b3a', 6); rect(c, -40, -150, 60, 26, 6, C || '#2b2b3a', 5);
    ell(c, 0, -70, 44, 44, '#7fd0ff', 6); ell(c, 0, -70, 22, 22, '#2b2550', 4); ell(c, 10, -80, 7, 7, '#ffffff', 0);
    ell(c, 66, -108, 9, 9, (Math.floor(t * 2) % 2) ? '#ffd23f' : '#ff5252', 3);
  } else if (kind === 'calendar') {
    rect(c, -80, -160, 160, 160, 12, '#ffffff', 6); rect(c, -80, -160, 160, 44, 12, '#e53950', 6);
    for (const x of [-40, 40]) rect(c, x - 6, -176, 12, 30, 6, '#7b7f8c', 4);
    text(c, '30', 0, -62, 70, '#2b201d', { weight: 900 }); text(c, 'FIN', 0, -136, 24, '#ffffff', { weight: 900 });
  } else if (kind === 'lock') {
    c.beginPath(); c.arc(0, -110, 40, Math.PI, 0); c.lineWidth = 16; c.strokeStyle = OL; c.stroke(); c.lineWidth = 8; c.strokeStyle = '#cfd6e6'; c.stroke();
    rect(c, -70, -112, 140, 112, 14, C || '#ffd23f', 6); ell(c, 0, -66, 14, 14, '#2b201d', 0); rect(c, -5, -66, 10, 32, 4, '#2b201d', 0);
  } else if (kind === 'cracked') {
    rect(c, -90, -190, 180, 190, 14, '#ffffff', 6); c.fillStyle = '#9aa6c4'; c.fillRect(-76, -146, 152, 120); c.strokeStyle = OL; c.lineWidth = 4; c.strokeRect(-76, -146, 152, 120);
    line(c, [[-60, -150], [-20, -100], [-40, -70], [10, -40], [0, -20]], 6, '#2b201d'); line(c, [[-20, -100], [40, -120], [70, -140]], 5, '#2b201d');
  } else if (kind === 'abc') {
    rect(c, -100, -140, 100, 130, 8, '#ffffff', 6); rect(c, 0, -140, 100, 130, 8, '#ffffff', 6); rect(c, -6, -146, 12, 142, 4, C || '#7b3fe4', 4);
    text(c, 'A', -50, -100, 44, '#e53950', { weight: 900 }); text(c, 'B', 50, -100, 44, '#2f6db5', { weight: 900 }); text(c, 'C', 50, -46, 36, '#3ccf6e', { weight: 900 });
    for (let i = 0; i < 3; i++) line(c, [[-80, -60 + i * 16], [-20, -60 + i * 16]], 4, '#cfd6e6');
  } else if (kind === 'speech') {
    const k = Math.floor(t * 3) % 3;
    rect(c, -110, -170, 140, 80, 30, C || '#ffffff', 6); poly(c, [[-80, -92], [-96, -60], [-56, -92]], C || '#ffffff', 5);
    rect(c, -10, -110, 120, 70, 30, '#ffd23f', 6); poly(c, [[70, -42], [88, -14], [50, -42]], '#ffd23f', 5);
    for (let i = 0; i < 3; i++) ell(c, -68 + i * 28, -130, 8, 8, i === k ? '#7b3fe4' : '#cfd6e6', 0);
    for (let i = 0; i < 3; i++) ell(c, 22 + i * 28, -75, 7, 7, '#2b201d', 0);
  } else if (kind === 'tree') {
    rect(c, -16, -80, 32, 80, 8, '#8a5a3a', 6); line(c, [[0, -60], [-40, -100]], 8, '#8a5a3a'); line(c, [[0, -70], [40, -110]], 8, '#8a5a3a');
    for (const [x, y, r] of [[0, -150, 58], [-60, -120, 44], [60, -126, 46]]) ell(c, x, y + Math.sin(t * 2 + x) * 3, r, r, C || '#3ccf6e', 6);
    for (const [x, y] of [[-20, -160], [30, -140], [-60, -110]]) ell(c, x, y, 9, 9, '#e53950', 3);
  } else if (kind === 'ball') {
    c.translate(0, -Math.abs(Math.sin(t * 5)) * 18 - 60); c.rotate(t * 3); ell(c, 0, 0, 60, 60, '#ffffff', 6);
    poly(c, [[0, -20], [19, -6], [12, 16], [-12, 16], [-19, -6]], '#2b201d', 3);
    for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * 2 * Math.PI / 5; line(c, [[Math.cos(a) * 22, Math.sin(a) * 22], [Math.cos(a) * 58, Math.sin(a) * 58]], 4); }
  } else if (kind === 'couscous') {
    c.beginPath(); c.moveTo(-70, -60); c.quadraticCurveTo(0, -180 - Math.sin(t * 3) * 4, 70, -60); fillStroke(c, '#f2d58a', 5);
    for (let i = 0; i < 14; i++) ell(c, -50 + (i * 37) % 100, -80 - (i * 23) % 50, 3, 3, '#d9b35a', 0);
    ell(c, -20, -100, 16, 12, '#ff8f2a', 4); ell(c, 24, -92, 14, 10, '#3ccf6e', 4); ell(c, 0, -128, 13, 10, '#e53950', 4);
    c.beginPath(); c.moveTo(-100, -64); c.lineTo(100, -64); c.quadraticCurveTo(90, 0, 0, 0); c.quadraticCurveTo(-90, 0, -100, -64); fillStroke(c, C || '#2f6db5', 6);
    for (let i = 0; i < 4; i++) ell(c, -54 + i * 36, -34, 8, 8, '#ffd23f', 3);
    for (let i = 0; i < 3; i++) { const k = (t * 0.6 + i / 3) % 1; ell(c, -30 + i * 30, -170 - k * 50, 8 * (1 - k * 0.5), 8 * (1 - k * 0.5), 'rgba(255,255,255,0.8)', 3); }
  } else if (kind === 'pasta') {
    ell(c, 0, -50, 100, 40, '#ffffff', 6);
    for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-30 + i * 12, -60, 26 + (i % 3) * 6, Math.PI * 1.1, Math.PI * 1.9); c.strokeStyle = '#f2c94c'; c.lineWidth = 7; c.stroke(); }
    ell(c, 10, -70, 22, 14, '#e53950', 4);
  } else if (kind === 'salad') {
    c.beginPath(); c.moveTo(-90, -70); c.lineTo(90, -70); c.quadraticCurveTo(80, 0, 0, 0); c.quadraticCurveTo(-80, 0, -90, -70); fillStroke(c, C || '#ffffff', 6);
    c.beginPath(); c.ellipse(0, -72, 86, 22, 0, 0, Math.PI * 2); fillStroke(c, '#d9481f', 5);
    ell(c, -30, -78, 14, 9, '#3ccf6e', 3); ell(c, 26, -74, 12, 8, '#ffd23f', 3); ell(c, 0, -84, 10, 7, '#ffffff', 3); ell(c, 50, -80, 8, 6, '#2b201d', 0);
  } else if (kind === 'tv') {
    rect(c, -110, -170, 220, 140, 14, '#2b2b3a', 6); c.save(); c.beginPath(); c.rect(-96, -156, 192, 112); c.clip();
    c.fillStyle = '#3ccf6e'; c.fillRect(-96, -156, 192, 112); line(c, [[0, -156], [0, -44]], 4, '#ffffff'); ell(c, 0, -100, 24, 24, null, 4);
    ell(c, -60 + Math.sin(t * 2.5) * 50, -80, 9, 9, '#ffffff', 3); c.restore();
    rect(c, -50, -30, 100, 30, 8, '#7b7f8c', 5);
  } else if (kind === 'ticket') {
    c.rotate(-0.1); rect(c, -110, -120, 220, 100, 12, C || '#7fd0ff', 6); line(c, [[40, -120], [40, -20]], 4, '#ffffff');
    text(c, 'BILLET', -36, -84, 30, '#2b201d', { weight: 900 }); text(c, '€€€', -36, -46, 30, '#e53950', { weight: 900 });
    c.save(); c.translate(76, -70); c.scale(0.3, 0.3); drawIcon(c, 'plane', t, 160); c.restore();
  } else if (kind === 'family') {
    for (const [x, r, col] of [[-50, 34, '#5a3824'], [50, 34, '#6b4128'], [0, 24, '#5e3a24']]) { ell(c, x, -60 - r, r, r, col, 5); rect(c, x - r, -60, r * 2, 60, r, ['#2ec4a0', '#ffd23f', '#ff7a1a'][[-50, 50, 0].indexOf(x)], 5); }
    drawSymbol(c, 'heart', t, 50); 
  } else { c.translate(0, -70); drawSymbol(c, kind, t, 130, C); }
  c.restore();
}

function drawScreen(c, p, t, lt) {
  const w = p.w || 520, h = p.h || 340;
  rect(c, -w / 2 - 22, -h - 22, w + 44, h + 44, 22, '#2b3346', 7);
  c.save(); c.beginPath(); rrPath(c, -w / 2, -h, w, h, 10); c.clip();
  c.fillStyle = '#3a3f86'; c.fillRect(-w / 2, -h, w, h);
  const cols = ['#f2c9a0', '#c98a5a', '#f5d3b5'];
  for (let i = 0; i < 3; i++) { const x = (i - 1) * 150, y = -h / 2 + 10 + Math.sin(lt * 9 + i) * 8; ell(c, x, y, 52, 52, cols[i], 5); c.beginPath(); c.arc(x, y + 12, 22, 0, Math.PI); fillStroke(c, '#6e2626', 4); line(c, [[x - 26, y - 14], [x - 10, y - 8], [x - 26, y - 2]], 5); line(c, [[x + 26, y - 14], [x + 10, y - 8], [x + 26, y - 2]], 5); }
  text(c, p.text || 'HA HA HA', 0, -h + 50, 46, '#ffd23f', { outline: 8, weight: 900 });
  c.fillStyle = 'rgba(255,255,255,0.08)'; for (let y = -h; y < 0; y += 8) c.fillRect(-w / 2, y, w, 3);
  c.restore();
  c.save(); c.translate(w / 2 - 50, -50); c.rotate(-lt * 3); c.lineWidth = 12; c.strokeStyle = '#ffffff'; c.beginPath(); c.arc(0, 0, 26, 0.4, Math.PI * 1.8); c.stroke(); c.restore();
  rect(c, -30, 22, 60, 40, 4, '#2b3346', 5);
}
