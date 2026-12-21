// Animated props & infographic overlays (documents, stamps, counters, photos, vehicles, symbols...).
'use strict';

function appear(t, t0, d = 0.25, e = 'back') { return t0 === undefined ? 1 : prog(t, t0, d, e); }
function popScale(ctx, x, y, k) { ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y); }

function drawStamp(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0) return;
  const k = prog(t, t0, 0.16, 'out'); const sc = lerp(2.4, 1, k);
  ctx.save(); ctx.globalAlpha *= Math.min(1, k * 1.6); ctx.translate(p.x, p.y); ctx.rotate((p.rot ?? -8) * Math.PI / 180); ctx.scale(sc, sc);
  const size = p.size || 64, col = p.color || RED;
  const w = fitSize(ctx, p.text, 900, size) * 0 + (() => { font(ctx, size); return ctx.measureText(p.text).width; })() + 60;
  rr(ctx, -w / 2, -size * 0.75, w, size * 1.5, 10); ctx.fillStyle = 'rgba(255,255,255,0.55)'; ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = col; ctx.stroke();
  rr(ctx, -w / 2 + 10, -size * 0.75 + 10, w - 20, size * 1.5 - 20, 6); ctx.lineWidth = 3; ctx.stroke();
  text(ctx, p.text, 0, 4, { size, color: col, spacing: 2 });
  ctx.restore();
}

function drawDoc(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0) return;
  const k = prog(t, t0, 0.35, 'out3');
  ctx.save(); ctx.translate(p.x, p.y + (1 - k) * 500); ctx.rotate(((p.rot || 0) + (1 - k) * 6) * Math.PI / 180); ctx.globalAlpha *= Math.min(1, k * 2);
  const w = p.w || 640, h = p.h || 820;
  ctx.fillStyle = 'rgba(0,0,0,0.3)'; rr(ctx, -w / 2 + 14, -h / 2 + 18, w, h, 6); ctx.fill();
  rr(ctx, -w / 2, -h / 2, w, h, 6); fillStroke(ctx, p.paper || '#f3ecdb', 6);
  let y = -h / 2 + 70;
  if (p.head) { text(ctx, p.head, 0, y - 20, { size: 22, color: '#8a2a2a', font: F_UI, weight: 800, spacing: 3 }); y += 22; }
  if (p.title) { const ts = fitSize(ctx, p.title, w - 80, p.titleSize || 50); text(ctx, p.title, 0, y, { size: ts, color: p.titleColor || INK }); y += ts * 0.7 + 14; }
  if (p.sub) { text(ctx, p.sub, 0, y, { size: 24, color: '#6a5f50', font: F_UI, weight: 800, spacing: 1 }); y += 40; }
  ctx.beginPath(); ctx.moveTo(-w / 2 + 40, y); ctx.lineTo(w / 2 - 40, y); fillStroke(ctx, null, 3, '#8a7f6c'); y += 40;
  const rows = p.rows || [];
  rows.forEach((r, i) => {
    const rt = p.rowTs ? p.rowTs[i] : (p.rowT0 !== undefined ? p.rowT0 : t0 + 0.25) + i * (p.rowStep || 0.12);
    if (t < rt) return; const a = prog(t, rt, 0.15, 'out');
    ctx.save(); ctx.globalAlpha *= a;
    const yy = y + i * (p.rowH || 58);
    if (Array.isArray(r)) {
      text(ctx, r[0], -w / 2 + 50, yy, { size: p.rowSize || 30, color: INK, align: 'left' });
      if (r[1] === null) { ctx.fillStyle = INK; ctx.fillRect(w / 2 - 50 - 170, yy - 16, 170, 32); } else text(ctx, r[1], w / 2 - 50, yy, { size: p.rowSize || 30, color: p.valColor || RED, align: 'right' });
      ctx.beginPath(); ctx.setLineDash([4, 8]); ctx.moveTo(-w / 2 + 50, yy + 24); ctx.lineTo(w / 2 - 50, yy + 24); ctx.strokeStyle = '#b5aa94'; ctx.lineWidth = 2; ctx.stroke(); ctx.setLineDash([]);
    } else if (r === '~') {
      ctx.strokeStyle = '#9a917f'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-w / 2 + 50, yy); ctx.lineTo(w / 2 - 50 - (i * 53 % 140), yy); ctx.stroke();
    } else text(ctx, r, -w / 2 + 50, yy, { size: p.rowSize || 30, color: INK, align: 'left' });
    if (p.strike && p.strike[i] !== undefined && t > p.strike[i]) { const s = prog(t, p.strike[i], 0.2, 'out'); ctx.beginPath(); ctx.moveTo(-w / 2 + 40, yy); ctx.lineTo(-w / 2 + 40 + (w - 80) * s, yy); ctx.lineWidth = 7; ctx.strokeStyle = RED; ctx.stroke(); }
    ctx.restore();
  });
  if (p.sign) { const st = p.sign; if (t > st) { const s = prog(t, st, 0.6, 'io'); ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, h / 2 - 160, 60 + (w - 60) * s, 160); ctx.clip(); ctx.strokeStyle = '#1f3d7a'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(w / 2 - 320, h / 2 - 80); for (let i = 0; i < 12; i++) ctx.quadraticCurveTo(w / 2 - 300 + i * 22, h / 2 - 140 + (i % 2) * 90, w / 2 - 290 + i * 22, h / 2 - 80); ctx.stroke(); ctx.restore(); } }
  ctx.restore();
  if (p.stamp) drawStamp(ctx, Object.assign({ x: p.x + (p.stamp.dx || 0), y: p.y + (p.stamp.dy ?? h * 0.28) }, p.stamp), t);
}

function drawCounter(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0) return;
  const a = prog(t, t0, 0.22, 'back'); let v = lerp(p.from || 0, p.to, prog(t, t0 + 0.1, p.dur || 1.4, 'out3')); if (p.int !== false && Number.isInteger(p.to)) v = Math.round(v);
  const val = (p.prefix || '') + fmtNum(p.to >= 100 ? Math.round(v) : Math.round(v * 10) / 10) + (p.suffix || '');
  const x = p.x || 540, y = p.y || 1500, w = p.w || 520, h = p.h || 190;
  ctx.save(); popScale(ctx, x, y, a); ctx.globalAlpha *= clamp(a * 1.5, 0, 1);
  rr(ctx, x - w / 2, y - h / 2, w, h, 18); ctx.fillStyle = 'rgba(22,17,16,0.92)'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = p.border || '#6b5a48'; ctx.stroke();
  text(ctx, (p.label || '').toUpperCase(), x, y - h / 2 + 38, { size: 24, font: F_UI, weight: 800, color: '#bfb3a3', spacing: 2 });
  text(ctx, val, x, y + 26, { size: fitSize(ctx, val, w - 60, p.size || 100), color: p.color || '#fff' });
  ctx.restore();
}
function fmtNum(v) { const s = String(v); const [i, d] = s.split('.'); return i.replace(/\B(?=(\d{3})+(?!\d))/g, '\u202F') + (d ? ',' + d : ''); }

function drawBubble(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0 || (p.t1 !== undefined && t > p.t1)) return;
  const a = prog(t, t0, 0.25, 'back');
  const size = p.size || 56; const lines = String(p.text).split('\n');
  font(ctx, size); const tw = Math.max(...lines.map(l => ctx.measureText(l).width)); const w = tw + 70, h = lines.length * size * 1.15 + 50;
  ctx.save(); popScale(ctx, p.x, p.y + h / 2, a);
  const tx = p.tail === 'l' ? p.x - w * 0.25 : p.x + w * 0.25;
  rr(ctx, p.x - w / 2, p.y - h / 2, w, h, 26); ctx.fillStyle = '#fffdf6'; ctx.fill();
  ctx.beginPath(); ctx.moveTo(tx - 22, p.y + h / 2 - 4); ctx.lineTo(tx + (p.tail === 'l' ? -40 : 40), p.y + h / 2 + 50); ctx.lineTo(tx + 22, p.y + h / 2 - 4); ctx.fillStyle = '#fffdf6'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.lineJoin = 'round'; ctx.stroke();
  rr(ctx, p.x - w / 2, p.y - h / 2, w, h, 26); ctx.stroke(); ctx.fillStyle = '#fffdf6'; ctx.fillRect(tx - 19, p.y + h / 2 - 8, 38, 10);
  lines.forEach((l, i) => text(ctx, l, p.x, p.y - (lines.length - 1) * size * 0.575 + i * size * 1.15 + 3, { size, color: p.red ? RED : INK }));
  ctx.restore();
}

function drawPhoto(ctx, p, t) { // framed sepia photograph with optional erasing of one figure
  const t0 = p.t0 || 0; if (t < t0) return;
  const k = prog(t, t0, 0.35, 'out3');
  const w = p.w || 760, h = p.h || 560;
  ctx.save(); ctx.translate(p.x, p.y + (1 - k) * 300); ctx.rotate(((p.rot || -2)) * Math.PI / 180); ctx.globalAlpha *= k;
  ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.fillRect(-w / 2 - 30 + 14, -h / 2 - 30 + 18, w + 60, h + 110);
  rr(ctx, -w / 2 - 30, -h / 2 - 30, w + 60, h + 110, 4); fillStroke(ctx, '#f2ecdf', 5);
  ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
  ctx.filter = 'grayscale(1) sepia(0.35) contrast(1.05)';
  ctx.fillStyle = vgrad(ctx, -h / 2, h / 2, [[0, '#c9cdd2'], [0.55, '#e6e6e0'], [0.56, '#7d8a6a'], [1, '#6b7a5c']]); ctx.fillRect(-w / 2, -h / 2, w, h);
  ctx.fillStyle = '#9aa7b3'; ctx.fillRect(-w / 2, -h / 2 + h * 0.5, w, h * 0.12);
  (p.people || []).forEach((pp, i) => {
    let alpha = 1;
    if (p.erase && p.erase.idx === i) alpha = 1 - prog(t, p.erase.t0, p.erase.dur || 0.9, 'io');
    if (alpha <= 0.001) return;
    ctx.save(); ctx.globalAlpha *= alpha;
    drawChar(ctx, CAST[pp.id], { x: pp.x, y: h / 2 + 40, s: pp.s || 0.75, face: pp.face || 'neutral', t, action: pp.action || 'idle', noShadow: true, photo: true, turn: pp.turn || 0, blink: 0, item: pp.item });
    ctx.restore();
  });
  ctx.filter = 'none';
  if (p.erase && t > p.erase.t0 && t < p.erase.t0 + (p.erase.dur || 0.9) + 0.2) { // retouch brush
    const e = p.erase, pp = p.people[e.idx], ph = (t - e.t0) * 9;
    const bx = pp.x + Math.sin(ph) * 90, by = -40 + Math.cos(ph * 0.7) * 120;
    ctx.restore(); ctx.save(); ctx.translate(bx, by); ctx.rotate(-0.7); limb(ctx, [[0, 0], [0, -200]], 22, '#b08a54', 5); poly(ctx, [[-16, 0], [16, 0], [10, 36], [-10, 36]], '#3a2b20', 4); ctx.restore(); ctx.save();
  }
  ctx.restore();
  ctx.fillStyle = 'rgba(80,60,30,0.12)'; ctx.fillRect(-w / 2, -h / 2, w, h); rr(ctx, -w / 2, -h / 2, w, h, 2); fillStroke(ctx, null, 4);
  if (p.caption) text(ctx, p.caption, 0, h / 2 + 42, { size: 30, color: '#5a4f42', font: F_UI, weight: 800 });
  ctx.restore();
}

function drawVan(ctx, p, t) { // NKVD "black raven" van
  const k = p.dur ? prog(t, p.t0 || 0, p.dur, p.ease || 'out3') : 1;
  const x = lerp(p.x0, p.x1 ?? p.x0, k), y = p.y, s = p.s || 1, dir = (p.x1 ?? p.x0) < p.x0 ? -1 : 1;
  const moving = p.dur && k > 0 && k < 1;
  ctx.save(); ctx.translate(x, y + (moving ? Math.sin(t * 30) * 2 : 0)); ctx.scale(s * dir, s);
  if (p.lights) { const g = ctx.createLinearGradient(220, 0, 900, 0); g.addColorStop(0, 'rgba(255,240,170,0.6)'); g.addColorStop(1, 'rgba(255,240,170,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(230, -90); ctx.lineTo(950, -260); ctx.lineTo(950, 60); ctx.lineTo(230, -50); ctx.fill(); }
  rr(ctx, -260, -300, 330, 250, 14); fillStroke(ctx, p.col || '#1d1f24');
  ctx.beginPath(); ctx.moveTo(70, -230); ctx.lineTo(160, -230); ctx.quadraticCurveTo(220, -230, 235, -150); ctx.lineTo(250, -50); ctx.lineTo(70, -50); ctx.closePath(); fillStroke(ctx, p.col || '#1d1f24');
  rr(ctx, 95, -210, 90, 70, 8); fillStroke(ctx, '#3a4a6a', 4);
  rr(ctx, 230, -110, 26, 30, 6); fillStroke(ctx, p.lights ? '#fff3b0' : '#9a9a8a', 4);
  ctx.fillStyle = 'rgba(255,255,255,0.08)'; ctx.fillRect(-240, -280, 290, 30);
  for (const wx of [-170, 160]) { circle(ctx, wx, -45, 52, '#141414'); circle(ctx, wx, -45, 22, '#6b6b6b', 4); }
  if (p.label) text(ctx, p.label, -95, -180, { size: 34, color: '#d9d4c7', font: F_UI, weight: 800 });
  ctx.restore();
}

function drawEnvelope(ctx, p, t) {
  const k = prog(t, p.t0 || 0, p.dur || 0.8, 'io'); if (t < (p.t0 || 0)) return;
  const x = lerp(p.x0, p.x1, k), y = lerp(p.y0, p.y1, k) - Math.sin(k * Math.PI) * (p.arc || 160);
  ctx.save(); ctx.translate(x, y); ctx.rotate((p.rot || 0) + k * (p.spin || 0)); const s = p.s || 1; ctx.scale(s, s);
  rr(ctx, -110, -70, 220, 140, 6); fillStroke(ctx, '#efe2c4'); poly(ctx, [[-110, -70], [0, 10], [110, -70]], '#e3d3ad', 5);
  if (p.seal) circle(ctx, 0, 6, 20, RED, 4);
  ctx.restore();
}

function drawSymbol(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0 || (p.t1 !== undefined && t > p.t1)) return;
  const a = prog(t, t0, 0.3, 'back'), s = (p.s || 1) * a, bob = Math.sin(t * 4) * 6;
  ctx.save(); ctx.translate(p.x, p.y + bob); ctx.scale(s, s);
  switch (p.kind) {
    case '?': text(ctx, '?', 0, 0, { size: 150, color: '#f2c94c', stroke: 12 }); break;
    case '!': text(ctx, '!', 0, 0, { size: 150, color: RED, stroke: 12 }); break;
    case 'x': circle(ctx, 0, 0, 46, RED, 6); ctx.beginPath(); ctx.moveTo(-18, -18); ctx.lineTo(18, 18); ctx.moveTo(18, -18); ctx.lineTo(-18, 18); fillStroke(ctx, null, 10, '#fff'); break;
    case 'check': circle(ctx, 0, 0, 46, '#2e9a4e', 6); ctx.beginPath(); ctx.moveTo(-20, 0); ctx.lineTo(-5, 16); ctx.lineTo(22, -16); fillStroke(ctx, null, 10, '#fff'); break;
    case 'zz': text(ctx, 'Z', 0, 0, { size: 70, stroke: 8 }); text(ctx, 'z', 50, -50, { size: 50, stroke: 6 }); break;
    case 'heart': ctx.beginPath(); ctx.moveTo(0, 30); ctx.bezierCurveTo(-60, -10, -30, -60, 0, -26); ctx.bezierCurveTo(30, -60, 60, -10, 0, 30); fillStroke(ctx, RED, 6); break;
    case 'knock': text(ctx, p.text || 'TOC TOC', 0, 0, { size: 70, color: '#fff', stroke: 10, strokeColor: INK }); break;
    default: text(ctx, p.kind, 0, 0, { size: p.size || 80, color: p.color || '#fff', stroke: 10 });
  }
  ctx.restore();
}

function drawReticle(ctx, p, t) { // red corner brackets around a subject + label (e.g. "TOI")
  const t0 = p.t0 || 0; if (t < t0 || (p.t1 !== undefined && t > p.t1)) return;
  const a = prog(t, t0, 0.25, 'out3'); const w = p.w * lerp(1.4, 1, a), h = p.h * lerp(1.4, 1, a), x = p.x, y = p.y, c = p.color || RED, L = 46;
  ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = c; ctx.lineWidth = 9; ctx.lineCap = 'square';
  for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { ctx.beginPath(); ctx.moveTo(x + sx * w / 2, y + sy * h / 2 - sy * L); ctx.lineTo(x + sx * w / 2, y + sy * h / 2); ctx.lineTo(x + sx * w / 2 - sx * L, y + sy * h / 2); ctx.stroke(); }
  if (p.label) drawPill(ctx, p.label, x, y - h / 2 - 40, { bg: '#1d1a19', size: 26 });
  ctx.restore();
}
function drawPill(ctx, s, x, y, o = {}) {
  const size = o.size || 24; font(ctx, size, F_UI, 800); ctx.letterSpacing = (o.spacing ?? 2) + 'px'; const w = ctx.measureText(s).width + size * 1.4; ctx.letterSpacing = '0px';
  rr(ctx, x - w / 2, y - size * 0.85, w, size * 1.7, size * 0.5); ctx.fillStyle = o.bg || '#1d1a19'; ctx.fill(); if (o.border !== false) { ctx.lineWidth = 3; ctx.strokeStyle = o.border || 'rgba(255,255,255,0.18)'; ctx.stroke(); }
  text(ctx, s, x, y + 1, { size, font: F_UI, weight: 800, color: o.color || '#f4efe6', spacing: o.spacing ?? 2 });
}
function drawLabel(ctx, p, t) { if (t < (p.t0 || 0) || (p.t1 !== undefined && t > p.t1)) return; const a = prog(t, p.t0 || 0, 0.2, 'back'); ctx.save(); popScale(ctx, p.x, p.y, a); drawPill(ctx, p.text, p.x, p.y, { bg: p.bg || (p.red ? '#c8262b' : '#1d1a19'), size: p.size || 30, color: p.color }); ctx.restore(); }

function drawCalendar(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0) return; const a = prog(t, t0, 0.3, 'back');
  const w = p.w || 420, h = p.h || 480;
  ctx.save(); popScale(ctx, p.x, p.y, a);
  rr(ctx, p.x - w / 2, p.y - h / 2, w, h, 12); fillStroke(ctx, '#f6f1e6'); rr(ctx, p.x - w / 2, p.y - h / 2, w, 100, 12); fillStroke(ctx, RED);
  text(ctx, p.head || 'CALENDRIER', p.x, p.y - h / 2 + 52, { size: 34, font: F_UI, weight: 800, spacing: 3 });
  const flip = p.to !== undefined ? prog(t, t0 + (p.flipAt || 0.4), 0.4, 'io') : 1;
  const val = p.to !== undefined && flip > 0.5 ? p.to : (p.from ?? p.to ?? '');
  ctx.save(); ctx.translate(p.x, p.y + 60); ctx.scale(1, Math.abs(Math.cos(flip * Math.PI)) || 0.02); text(ctx, String(val), 0, 0, { size: p.size || 170, color: p.color || INK }); ctx.restore();
  if (p.sub) text(ctx, p.sub, p.x, p.y + h / 2 - 40, { size: 30, color: '#6a5f50', font: F_UI, weight: 800 });
  ctx.restore();
}

function drawIconGrid(ctx, p, t) { // grid of small people; a share turn red (or crossed) over time
  const t0 = p.t0 || 0; if (t < t0) return;
  const cols = p.cols || 10, rows = p.rows || 12, cw = p.cell || 70, x0 = p.x - cols * cw / 2 + cw / 2, y0 = p.y - rows * cw / 2 + cw / 2;
  const R = rng(p.seed || 3), n = cols * rows, marked = new Set(); const order = Array.from({ length: n }, (_, i) => i).sort(() => R() - 0.5);
  const ratio = p.ratio || 0.5, mk = prog(t, (p.markT0 ?? t0 + 0.4), p.markDur || 1.2, 'io');
  for (let i = 0; i < Math.floor(n * ratio * mk); i++) marked.add(order[i]);
  for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
    const idx = j * cols + i, at = t0 + (idx / n) * (p.fill || 0.5); if (t < at) continue;
    const a = prog(t, at, 0.15, 'back'), x = x0 + i * cw, y = y0 + j * cw, s = cw / 70 * a;
    const m = marked.has(idx), col = m ? (p.markColor || RED) : (p.color || '#d8d0c2');
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    circle(ctx, 0, -14, 13, col, 3); ctx.beginPath(); ctx.moveTo(-20, 26); ctx.quadraticCurveTo(-20, 2, 0, 2); ctx.quadraticCurveTo(20, 2, 20, 26); ctx.closePath(); fillStroke(ctx, col, 3);
    if (m && p.cross) { ctx.beginPath(); ctx.moveTo(-18, -24); ctx.lineTo(18, 22); ctx.moveTo(18, -24); ctx.lineTo(-18, 22); fillStroke(ctx, null, 5, '#fff'); }
    ctx.restore();
  }
}

function drawTrain(ctx, p, t) { // freight wagons (deportation)
  const k = prog(t, p.t0 || 0, p.dur || 3, p.ease || 'lin'); const x = lerp(p.x0, p.x1, k), y = p.y, s = p.s || 1;
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (let i = 0; i < (p.n || 4); i++) { const wx = -i * 420; rr(ctx, wx - 190, -260, 380, 220, 6); fillStroke(ctx, '#6b3b2a'); ctx.strokeStyle = 'rgba(0,0,0,0.25)'; ctx.lineWidth = 4; for (let k2 = 1; k2 < 6; k2++) { ctx.beginPath(); ctx.moveTo(wx - 190 + k2 * 63, -260); ctx.lineTo(wx - 190 + k2 * 63, -40); ctx.stroke(); } rr(ctx, wx - 40, -230, 80, 40, 3); fillStroke(ctx, '#1d1515', 4); for (const d of [-120, 120]) circle(ctx, wx + d, -30, 34, '#222', 5); limb(ctx, [[wx + 190, -80], [wx + 230, -80]], 10, '#333', 3); }
  ctx.restore();
}

function drawBigTitle(ctx, p, t) {
  const t0 = p.t0 || 0; if (t < t0) return;
  (p.lines || []).forEach((l, i) => {
    const lt = t0 + (l.dt ?? i * 0.15); if (t < lt) return; const a = prog(t, lt, 0.28, 'back');
    ctx.save(); popScale(ctx, p.x || 540, l.y, a); ctx.globalAlpha *= clamp(a * 2, 0, 1);
    const size = fitSize(ctx, l.text, l.maxW || 900, l.size || 140, l.font || F_CAP, 700);
    text(ctx, l.text, p.x || 540, l.y, { size, color: l.color || '#fff', stroke: l.stroke ?? 14, shadow: 10, font: l.font || F_CAP, weight: l.font === F_UI ? 800 : 700, spacing: l.spacing });
    ctx.restore();
  });
}


function drawCow(ctx, p, t) {
  const k = p.dur ? prog(t, p.t0 || 0, p.dur, 'lin') : 0; const x = lerp(p.x0, p.x1 ?? p.x0, k), y = p.y, s = p.s || 1, dir = (p.x1 ?? p.x0) < p.x0 ? -1 : 1;
  const walk = p.dur && k > 0 && k < 1 ? t * 7 : 0;
  ctx.save(); ctx.translate(x, y); ctx.scale(s * dir, s);
  for (const [lx, ph] of [[-110, 0], [-70, Math.PI], [70, Math.PI], [110, 0]]) limb(ctx, [[lx, -110], [lx + Math.sin(walk + ph) * 14, 0]], 26, '#f4efe6', 5);
  ellipse(ctx, 0, -150, 170, 90, '#f4efe6');
  ctx.save(); ctx.beginPath(); ctx.ellipse(0, -150, 170, 90, 0, 0, Math.PI * 2); ctx.clip(); for (const [sx, sy, r] of [[-60, -190, 46], [50, -120, 40], [110, -190, 30]]) ellipse(ctx, sx, sy, r, r * 0.75, '#2b2523', 0); ctx.restore();
  ellipse(ctx, 0, -150, 170, 90, null);
  ctx.save(); ctx.translate(180, -190 + Math.sin(t * 2) * 4); ellipse(ctx, 0, 0, 62, 54, '#f4efe6'); ellipse(ctx, 26, 30, 40, 26, '#f2b8a8'); circle(ctx, 16, 28, 5, INK, 0); circle(ctx, 38, 28, 5, INK, 0); circle(ctx, -6, -14, 10, '#fff', 4); circle(ctx, -4, -14, 5, INK, 0);
  poly(ctx, [[-30, -40], [-50, -66], [-18, -48]], '#e8d9a8', 4); ellipse(ctx, -56, -20, 22, 10, '#f4efe6', 4, INK, -0.4); ctx.restore();
  limb(ctx, [[-170, -170], [-200, -110 + Math.sin(t * 4) * 10]], 8, '#f4efe6', 4);
  if (p.rope) { ctx.beginPath(); ctx.moveTo(200, -170); ctx.quadraticCurveTo(300, -100, p.rope, -260); fillStroke(ctx, null, 5, '#8a6a42'); }
  ctx.restore();
}
function drawClock(ctx, p, t) {
  const sp = p.speed || 1, x = p.x, y = p.y, r = p.r || 110;
  circle(ctx, x, y, r + 16, '#6b4325'); circle(ctx, x, y, r, '#f4efe2');
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r * 0.8, y + Math.sin(a) * r * 0.8); ctx.lineTo(x + Math.cos(a) * r * 0.92, y + Math.sin(a) * r * 0.92); fillStroke(ctx, null, 5); }
  const m = t * sp * Math.PI * 2, h = m / 12 + (p.h0 || 0);
  limb(ctx, [[x, y], [x + Math.sin(h) * r * 0.5, y - Math.cos(h) * r * 0.5]], 10, INK, 0);
  limb(ctx, [[x, y], [x + Math.sin(m) * r * 0.78, y - Math.cos(m) * r * 0.78]], 6, INK, 0); circle(ctx, x, y, 9, RED, 3);
}
function drawSign(ctx, p, t) {
  const k = p.t0 !== undefined ? prog(t, p.t0, 0.3, 'back') : 1; const x = p.x, y = p.y;
  ctx.save(); ctx.translate(x, y); ctx.scale(1, k);
  limb(ctx, [[0, 0], [0, -320]], 18, '#7a5a3a', 5);
  const w = p.w || 420; rr(ctx, -w / 2, -420, w, 130, 8); fillStroke(ctx, p.col || '#c8262b'); text(ctx, p.text, 0, -352, { size: fitSize(ctx, p.text, w - 40, 52), color: '#f6e7c1' });
  ctx.restore();
}
function drawSacks(ctx, p, t) { for (let i = 0; i < (p.n || 3); i++) { const x = p.x + i * 90 - (p.n || 3) * 45, y = p.y; ctx.beginPath(); ctx.moveTo(x - 40, y); ctx.quadraticCurveTo(x - 50, y - 90, x - 20, y - 110); ctx.lineTo(x + 20, y - 110); ctx.quadraticCurveTo(x + 50, y - 90, x + 40, y); ctx.closePath(); fillStroke(ctx, '#d9c395'); } }
function drawBowls(ctx, p, t) { for (let i = 0; i < (p.n || 3); i++) { const x = p.x + (i - ((p.n || 3) - 1) / 2) * (p.dx || 170); ellipse(ctx, x, p.y, 70, 22, '#e9e4d8'); ellipse(ctx, x, p.y - 8, 56, 12, '#c9bfa9', 4); } }
function drawTable(ctx, p, t) { rr(ctx, p.x - p.w / 2, p.y, p.w, 30, 4); fillStroke(ctx, p.col || '#7a5230'); rr(ctx, p.x - p.w / 2 + 20, p.y + 30, p.w - 40, 400, 0); fillStroke(ctx, shade(p.col || '#7a5230', -0.2)); }

const FLOAT = new Set(['doc', 'photo', 'calendar', 'portrait', 'counter', 'label', 'bubble', 'stamp', 'flag', 'banner', 'radio', 'card', 'newspaper', 'title']);
function drawPropsFor(ctx, list, t) {
  let idx = 0;
  for (const p of list || []) {
    idx++;
    if (p.t1 !== undefined && t > p.t1 && !['bubble', 'symbol', 'label', 'reticle'].includes(p.type)) continue;
    ctx.save();
    if (FLOAT.has(p.type) && p.float !== false) { // nothing stays still: gentle floating drift
      const ph = idx * 1.7, cx = p.x ?? 540, cy = p.y ?? 960;
      ctx.translate(cx, cy); ctx.rotate(Math.sin(t * 1.1 + ph) * 0.012); ctx.scale(1 + Math.sin(t * 0.9 + ph) * 0.008, 1 + Math.sin(t * 0.9 + ph) * 0.008); ctx.translate(-cx, -cy + Math.sin(t * 1.5 + ph) * 6);
    }
    drawOne(ctx, p, t);
    ctx.restore();
  }
}
function drawOne(ctx, p, t) {
  {
    switch (p.type) {
      case 'doc': drawDoc(ctx, p, t); break;
      case 'stamp': drawStamp(ctx, p, t); break;
      case 'counter': drawCounter(ctx, p, t); break;
      case 'bubble': drawBubble(ctx, p, t); break;
      case 'photo': drawPhoto(ctx, p, t); break;
      case 'van': drawVan(ctx, p, t); break;
      case 'envelope': drawEnvelope(ctx, p, t); break;
      case 'symbol': drawSymbol(ctx, p, t); break;
      case 'reticle': drawReticle(ctx, p, t); break;
      case 'label': drawLabel(ctx, p, t); break;
      case 'calendar': drawCalendar(ctx, p, t); break;
      case 'grid': drawIconGrid(ctx, p, t); break;
      case 'train': drawTrain(ctx, p, t); break;
      case 'title': drawBigTitle(ctx, p, t); break;
      case 'flag': if (t >= (p.t0 || 0)) { const a = appear(t, p.t0, 0.3); ctx.save(); popScale(ctx, p.x + p.w / 2, p.y, a); ussrFlag(ctx, p.x, p.y, p.w, t); ctx.restore(); } break;
      case 'banner': if (t >= (p.t0 || 0)) banner(ctx, p.x, p.y, p.w, p.h, p.text, p); break;
      case 'portrait': if (t >= (p.t0 || 0)) { const a = appear(t, p.t0, 0.3); ctx.save(); popScale(ctx, p.x, p.y, a); portraitFrame(ctx, p.x, p.y, p.w, p.h, CAST[p.id], { t, ribbon: p.ribbon && (p.ribbonT === undefined || t > p.ribbonT), face: p.face, gray: p.gray, frame: p.frame, bg: p.bg }); ctx.restore(); } break;
      case 'door': door(ctx, p.x, p.y, p.w, p.h, { open: p.openT !== undefined ? prog(t, p.openT, 0.6, 'io') * (p.open || 0.9) : (p.open || 0), col: p.col, inside: p.inside }); if (p.knock) for (const kt of p.knock) if (t > kt && t < kt + 0.5) drawSymbol(ctx, { kind: 'knock', x: p.x + (p.w || 220) / 2, y: p.y - (p.h || 460) - 70, t0: kt, s: 0.9 }, t); break;
      case 'wheat': drawWheatEar(ctx, p.x, p.y + (p.fall ? prog(t, p.fall, 0.6, 'in') * 400 : 0), p.s || 1); break;
      case 'desk': desk(ctx, p.x, p.y, p.w || 700, p); break;
      case 'lamp': deskLamp(ctx, p.x, p.y, p.on !== false); break;
      case 'files': fileStack(ctx, p.x, p.y, p.n || 6); break;
      case 'bowl': ellipse(ctx, p.x, p.y, 110, 36, '#e9e4d8'); ellipse(ctx, p.x, p.y - 10, 90, 20, p.empty ? '#cfc6b2' : '#d6c08a', 4); break;
      case 'lampPost': lampPost(ctx, p.x, p.y, p.on !== false, t); break;
      case 'bigFlag': ussrFlag(ctx, p.x, p.y, p.w, t); break;
      case 'crowdBacks': drawCrowdBacks(ctx, p.y, p.rows || 2, Object.assign({ t }, p)); break;
      case 'snow': snowfall(ctx, t, p.n || 80, p.seed || 9); break;
      case 'rect': ctx.fillStyle = p.color; ctx.fillRect(p.x, p.y, p.w, p.h); break;
      case 'bed': bed(ctx, p.x, p.y, p); break;
      case 'window': windowFrame(ctx, p.x, p.y, p.w, p.h, Object.assign({ t }, p)); break;
      case 'cow': drawCow(ctx, p, t); break;
      case 'clock': drawClock(ctx, p, t); break;
      case 'sign': drawSign(ctx, p, t); break;
      case 'sacks': drawSacks(ctx, p, t); break;
      case 'bowls': drawBowls(ctx, p, t); break;
      case 'table': drawTable(ctx, p, t); break;
      case 'custom': if (window.CUSTOM && CUSTOM[p.fn]) CUSTOM[p.fn](ctx, p, t); break;
      default: if (window.EXTRA_PROPS && EXTRA_PROPS[p.type]) EXTRA_PROPS[p.type](ctx, p, t); break;
    }
  }
}
