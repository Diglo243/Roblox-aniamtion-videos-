// Text layers: word captions, ribbons (banderoles), titles, labels, badges, bubbles, buttons.
'use strict';
(() => {
const { ink, rrect, shade, INK, E, FPS, W } = window.CORE;
const F = (w, s) => `${w} ${s}px Montserrat`;

function outlined(ctx, txt, x, y, size, fill, weight = 900, stroke = 0.17, shadow = 0.06) {
  ctx.font = F(weight, size); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.lineJoin = 'round'; ctx.miterLimit = 2;
  if (shadow) { ctx.lineWidth = size * stroke; ctx.strokeStyle = INK; ctx.strokeText(txt, x, y + size * shadow); ctx.fillStyle = INK; ctx.fillText(txt, x, y + size * shadow); }
  ctx.lineWidth = size * stroke; ctx.strokeStyle = INK; ctx.strokeText(txt, x, y);
  ctx.fillStyle = fill; ctx.fillText(txt, x, y);
}

function fitSize(ctx, txt, size, maxW, weight = 900) {
  ctx.font = F(weight, size);
  const w = ctx.measureText(txt).width;
  return w > maxW ? size * maxW / w : size;
}

// one word at a time, keyword yellow / other white
function caption(ctx, cap, t) {
  if (!cap) return;
  const f = (t - cap.t0) * FPS;
  const s = f < 3 ? E.lerp(0.86, 1, f / 3) : 1;
  const size = fitSize(ctx, cap.text, 100, W * 0.86);
  ctx.save(); ctx.translate(W / 2, cap.y); ctx.scale(s, s);
  outlined(ctx, cap.text, 0, 0, size, cap.key ? '#FFD21F' : '#FFFFFF', 900, 0.2, 0.07);
  ctx.restore();
}

const RIBBON = { red: '#C8372D', blue: '#2F5DA8', green: '#2E8B57', purple: '#6B3FA0', orange: '#C8642D', navy: '#27365E', yellow: '#E2A72E' };

function banner(ctx, it, ap) {
  const size = it.size || 40, txt = it.text.toUpperCase();
  ctx.font = F(800, size);
  const tw = ctx.measureText(txt).width, w = tw + 70, h = size * 1.65;
  const col = RIBBON[it.color] || it.color || RIBBON.red;
  const f = ap.f;
  const sx = f < 7 ? E.backOut(E.clamp(f / 7), 1.6) : 1;
  ctx.save(); ctx.translate(it.x ?? W / 2, it.y); ctx.rotate((it.rot || 0) * Math.PI / 180); ctx.scale(Math.max(0.01, sx), 1);
  // tails
  const tl = 46, dd = 16;
  for (const s of [-1, 1]) {
    ctx.beginPath();
    const x0 = s * (w / 2 - 8);
    ctx.moveTo(x0, -h / 2 + dd); ctx.lineTo(x0 + s * tl, -h / 2 + dd); ctx.lineTo(x0 + s * (tl - 18), dd / 2 + 0);
    ctx.lineTo(x0 + s * tl, h / 2 + dd); ctx.lineTo(x0, h / 2 + dd); ctx.closePath(); ink(ctx, shade(col, -0.28), 4.5);
    ctx.beginPath(); ctx.moveTo(x0, h / 2); ctx.lineTo(x0 + s * 8, h / 2); ctx.lineTo(x0, h / 2 + dd); ctx.closePath(); ink(ctx, shade(col, -0.5), 3);
  }
  rrect(ctx, -w / 2, -h / 2, w, h, 4); ink(ctx, col, 4.5);
  ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = F(800, size);
  ctx.lineWidth = 3; ctx.strokeStyle = shade(col, -0.45); ctx.strokeText(txt, 0, 2); ctx.fillText(txt, 0, 2);
  ctx.restore();
}

function title(ctx, it) {
  const lines = it.text.toUpperCase().split('\n');
  const size0 = it.size || 92;
  lines.forEach((ln, i) => {
    const size = fitSize(ctx, ln, size0, W * 0.9);
    outlined(ctx, ln, it.x ?? W / 2, it.y + i * size0 * 1.08, size, it.color || '#FFD21F', 900, 0.18, 0.06);
  });
}

function label(ctx, it) {
  const size = it.size || 34;
  outlined(ctx, it.text.toUpperCase(), it.x, it.y, size, it.color || '#FFFFFF', 800, 0.2, 0);
}

function badge(ctx, it) {
  const size = it.size || 64, txt = it.text;
  ctx.font = F(900, size); const w = ctx.measureText(txt).width + 70, h = size * 1.5;
  rrect(ctx, it.x - w / 2, it.y - h / 2, w, h, 16); ink(ctx, it.bg || '#1F1F24', 5);
  ctx.fillStyle = it.color || '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, it.x, it.y + 3);
  if (it.sub) { ctx.font = F(800, size * 0.32); ctx.fillText(it.sub.toUpperCase(), it.x, it.y + h / 2 - size * 0.3); }
}

function bubble(ctx, it) {
  const size = it.size || 40, txt = it.text.toUpperCase();
  ctx.font = F(900, size); const w = ctx.measureText(txt).width + 80, h = size * 2.2;
  const x = it.x, y = it.y;
  ctx.beginPath(); ctx.ellipse(x, y, w / 2, h / 2, 0, 0, Math.PI * 2);
  ink(ctx, '#fff', 5);
  const tx = it.tail ?? -1;
  ctx.beginPath(); ctx.moveTo(x + tx * w * 0.15, y + h * 0.38); ctx.lineTo(x + tx * w * 0.32, y + h * 0.85); ctx.lineTo(x + tx * w * 0.02, y + h * 0.46);
  ink(ctx, '#fff', 5);
  ctx.fillStyle = '#fff'; ctx.fillRect(x + tx * w * 0.16 - (tx > 0 ? 6 : -6) - 14, y + h * 0.34, 34, 14);
  ctx.fillStyle = it.color || INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, x, y + 2);
}

function button(ctx, it, t) {
  const clickT = it.click ?? (it.at + 0.9);
  const done = t >= clickT;
  const txt = done ? (it.doneText || '✓ ABONNÉ') : (it.text || '▶ ABONNE-TOI');
  const size = it.size || 50;
  ctx.font = F(900, size); const w = ctx.measureText(txt).width + 80, h = size * 1.8;
  const press = Math.abs(t - clickT) < 0.08 ? 0.92 : 1;
  ctx.save(); ctx.translate(it.x, it.y); ctx.scale(press, press);
  rrect(ctx, -w / 2, -h / 2, w, h, 18); ink(ctx, done ? '#9A9AA2' : (it.color || '#E3342F'), 6);
  ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 3);
  ctx.restore();
  // hand cursor sliding in
  const u = E.clamp((t - it.at - 0.2) / 0.6);
  if (u > 0) {
    const hx = it.x + w * 0.22 + (1 - E.out(u)) * 260, hy = it.y + h * 0.35 + (1 - E.out(u)) * 220;
    hand(ctx, hx, hy, press < 1 ? 0.9 : 1);
  }
}
function hand(ctx, x, y, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.beginPath();
  ctx.moveTo(0, 0); ctx.lineTo(0, -10); ctx.quadraticCurveTo(0, -24, 12, -24); ctx.quadraticCurveTo(24, -24, 24, -10);
  ctx.lineTo(24, 30); ctx.quadraticCurveTo(40, 22, 52, 34); ctx.quadraticCurveTo(66, 30, 74, 44); ctx.quadraticCurveTo(90, 42, 94, 58);
  ctx.lineTo(94, 100); ctx.quadraticCurveTo(90, 140, 50, 140); ctx.lineTo(30, 140); ctx.quadraticCurveTo(8, 140, -6, 110);
  ctx.lineTo(-30, 64); ctx.quadraticCurveTo(-34, 48, -18, 48); ctx.lineTo(0, 72); ctx.closePath();
  ink(ctx, '#fff', 6); ctx.restore();
}

function stamp(ctx, it) {
  const size = it.size || 64, txt = it.text.toUpperCase(), col = it.color || '#D8332B';
  ctx.font = F(900, size); const w = ctx.measureText(txt).width + 60, h = size * 1.5;
  ctx.save(); ctx.translate(it.x, it.y); ctx.rotate((it.rot ?? -12) * Math.PI / 180); ctx.globalAlpha *= 0.92;
  rrect(ctx, -w / 2, -h / 2, w, h, 10); ctx.lineWidth = 9; ctx.strokeStyle = col; ctx.stroke();
  rrect(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 6); ctx.lineWidth = 3; ctx.stroke();
  ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 3);
  ctx.restore();
}
window.TEXT = { stamp,  caption, banner, title, label, badge, bubble, button, outlined, RIBBON };
})();
