// fable2d — signs & effects layered over the stage (world space). Drawn centred at their position.
import { lerp, clamp, rng, hash, shade, rgba, ease } from './core.js';
import { ellipse, circle, rrect, rrectPath, shape, text, glow, limb } from './draw.js';

const S = Math.sin, C = Math.cos, PI = Math.PI;
export const FX = {};

FX.mark = (ctx, lt, d, o) => { // "!" "?" floating above a head
  const s = o.size || 70, wob = S(lt * 7) * 0.08;
  ctx.rotate(wob);
  text(ctx, o.text || '!', 0, -s * 0.2 + S(lt * 4) * 4, { size: s, color: o.color || (o.text === '?' ? '#FFB224' : '#E8423A'), font: 'Poppins', weight: 800, outline: s * 0.14 });
};
FX.label = (ctx, lt, d, o) => { // red tag "CE N'EST PAS GRAVE"
  const size = o.size || 34; ctx.font = `800 ${size}px Poppins`;
  const w = ctx.measureText(o.text).width + size * 1.1, h = size * 1.6;
  ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 5;
  rrect(ctx, -w / 2, -h / 2, w, h, 8, o.color || '#C9302C', shade(o.color || '#C9302C', -0.4), 3);
  ctx.shadowColor = 'transparent';
  text(ctx, o.text, 0, 2, { size, color: '#fff', outline: 0, shadow: false });
};
FX.counter = (ctx, lt, d, o) => { // big "10 ANS" / "JOUR 3"
  let s = o.text; if (o.steps) for (const [t, v] of o.steps) if (lt >= t) s = v;
  const last = o.steps ? Math.max(...o.steps.filter(x => lt >= x[0]).map(x => x[0]), 0) : 0;
  const pk = 1 + 0.18 * Math.max(0, 1 - (lt - last) / 0.18);
  ctx.scale(pk, pk);
  text(ctx, s, 0, 0, { size: o.size || 92, color: o.color || '#F0643A', outline: (o.size || 92) * 0.12 });
};
FX.bubble = (ctx, lt, d, o) => { // speech bubble with text/icon, tail toward speaker (o.tail = -1 left / 1 right)
  const size = o.size || 46; ctx.font = `800 ${size}px Poppins`;
  const w = Math.max(size * 2.2, ctx.measureText(o.text).width + size * 1.2), h = size * 1.9, tl = o.tail ?? -1;
  shape(ctx, c => { rrectPath(c, -w / 2, -h / 2, w, h, h * 0.45); }, '#ffffff', '#1d1d22', 5);
  shape(ctx, c => { c.moveTo(tl * w * 0.12, h / 2 - 3); c.lineTo(tl * w * 0.32, h / 2 + 30); c.lineTo(tl * w * 0.3, h / 2 - 3); }, '#ffffff', false);
  ctx.strokeStyle = '#1d1d22'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(tl * w * 0.12, h / 2); ctx.lineTo(tl * w * 0.32, h / 2 + 30); ctx.lineTo(tl * w * 0.3, h / 2); ctx.stroke();
  text(ctx, o.text, 0, 3, { size, color: o.color || '#1d1d22', outline: 0, shadow: false });
};
FX.thought = (ctx, lt, d, o, R) => { // thought cloud; content drawn via R.drawMini(name)
  const w = o.w || 300, h = o.h || 220;
  const puffs = [[-0.38, -0.2], [0, -0.38], [0.38, -0.2], [0.42, 0.18], [0, 0.34], [-0.42, 0.18]];
  ctx.fillStyle = '#ffffff'; ctx.strokeStyle = '#2a2a30'; ctx.lineWidth = 5;
  for (const pass of [0, 1]) for (const [x, y] of puffs) { ctx.beginPath(); ctx.arc(x * w, y * h, h * 0.36, 0, PI * 2); pass ? ctx.fill() : ctx.stroke(); }
  ctx.beginPath(); ctx.ellipse(0, 0, w * 0.5, h * 0.42, 0, 0, PI * 2); ctx.fill();
  const tl = o.tail ?? -1;
  circle(ctx, tl * w * 0.38, h * 0.62, 18, '#fff', '#2a2a30', 5); circle(ctx, tl * w * 0.5, h * 0.84, 11, '#fff', '#2a2a30', 4);
  ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, w * 0.5, h * 0.45, 0, 0, PI * 2); ctx.clip();
  if (o.tint) { ctx.fillStyle = o.tint; ctx.fillRect(-w, -h, w * 2, h * 2); }
  if (o.content && R) R.drawMini(o.content, lt, o);
  ctx.restore();
  if (o.text) text(ctx, o.text, 0, 0, { size: o.size || 44, color: o.color || '#1d1d22', outline: 0, shadow: false });
};
FX.ring = (ctx, lt, d, o) => { // hand-drawn highlight circle
  const k = clamp(lt / 0.35), r = o.r || 90;
  ctx.strokeStyle = o.color || '#E8423A'; ctx.lineWidth = o.lw || 9; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.ellipse(0, 0, r * (o.sx || 1), r, -0.15, -PI / 2, -PI / 2 + PI * 2.1 * k); ctx.stroke();
};
FX.cross = (ctx, lt, d, o) => {
  const s = o.size || 60, k = clamp(lt / 0.25);
  ctx.strokeStyle = o.color || '#E8423A'; ctx.lineCap = 'round'; ctx.lineWidth = s * 0.25;
  ctx.shadowColor = 'rgba(0,0,0,.4)'; ctx.shadowBlur = 8;
  ctx.beginPath(); ctx.moveTo(-s, -s); ctx.lineTo(lerp(-s, s, Math.min(1, k * 2)), lerp(-s, s, Math.min(1, k * 2)));
  if (k > 0.5) { ctx.moveTo(s, -s); ctx.lineTo(lerp(s, -s, (k - 0.5) * 2), lerp(-s, s, (k - 0.5) * 2)); }
  ctx.stroke(); ctx.shadowColor = 'transparent';
};
FX.check = (ctx, lt, d, o) => {
  const s = o.size || 46; circle(ctx, 0, 0, s, '#2FBF5B', '#1c7a39', 4);
  ctx.strokeStyle = '#fff'; ctx.lineWidth = s * 0.22; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-s * 0.4, 0); ctx.lineTo(-s * 0.1, s * 0.3); ctx.lineTo(s * 0.45, -s * 0.3); ctx.stroke();
};
FX.glow = (ctx, lt, d, o) => { const p = 1 + S(lt * 3) * 0.06; glow(ctx, 0, 0, (o.r || 160) * p, o.color || '#FFE08A', o.a ?? 0.55); };
FX.rays = (ctx, lt, d, o) => {
  const r = o.r || 300, n = o.n || 14; ctx.rotate(lt * 0.25);
  for (let i = 0; i < n; i++) { ctx.rotate(PI * 2 / n); const g = ctx.createLinearGradient(0, 0, r, 0); g.addColorStop(0, rgba(o.color || '#FFD66B', o.a ?? 0.45)); g.addColorStop(1, rgba(o.color || '#FFD66B', 0)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(r, -r * 0.09); ctx.lineTo(r, r * 0.09); ctx.fill(); }
};
FX.sweat = (ctx, lt, d, o) => { // drops flying off
  for (let i = 0; i < 3; i++) {
    const ph = (lt * 1.6 + i / 3) % 1, dir = i % 2 ? 1 : -1;
    const x = dir * (30 + ph * 70), y = -20 - S(ph * PI) * 50 + ph * 40;
    ctx.globalAlpha *= 1 - ph * 0.6;
    shape(ctx, c => { c.moveTo(x, y - 18); c.quadraticCurveTo(x + 11, y, x, y + 8); c.quadraticCurveTo(x - 11, y, x, y - 18); }, '#7CC8F2', '#3b86b5', 3);
    ctx.globalAlpha /= 1 - ph * 0.6;
  }
};
FX.effort = (ctx, lt, d, o) => { // strain lines around a point
  ctx.strokeStyle = o.color || '#ffffff'; ctx.lineWidth = 6; ctx.lineCap = 'round';
  for (let i = 0; i < 5; i++) { const a = -PI * 0.9 + i * PI * 0.2, r0 = 60 + S(lt * 20 + i) * 8; ctx.beginPath(); ctx.moveTo(C(a) * r0, S(a) * r0); ctx.lineTo(C(a) * (r0 + 28), S(a) * (r0 + 28)); ctx.stroke(); }
};
FX.dust = (ctx, lt, d, o) => { // one-shot puff
  const r = rng(hash(o.seed || 'd')); const n = o.n || 9, k = clamp(lt / (o.life || 0.8));
  for (let i = 0; i < n; i++) { const a = PI + r() * PI, sp = (40 + r() * 110) * (o.spread || 1), rr = (14 + r() * 22) * (o.scale || 1) * (1 - k * 0.5);
    ctx.globalAlpha = (1 - k) * 0.9; circle(ctx, C(a) * sp * ease.out(k), S(a) * sp * 0.35 * ease.out(k) - k * 20, rr, o.color || '#D8C6A4', false); }
};
FX.particles = (ctx, lt, d, o) => { // hearts / sparkles / zz rising
  const r = rng(hash(o.seed || o.kind)); const n = o.n || 5;
  for (let i = 0; i < n; i++) {
    const off = r(), ph = (lt * (o.speed || 0.6) + off) % 1, x = (r() - 0.5) * (o.spread || 120) + S(lt * 2 + i) * 10, y = -ph * (o.rise || 160);
    ctx.save(); ctx.translate(x, y); ctx.globalAlpha *= S(ph * PI); const s = (o.size || 26) * (0.7 + r() * 0.5);
    if (o.kind === 'heart') shape(ctx, c => { c.moveTo(0, s * 0.35); c.bezierCurveTo(-s, -s * 0.25, -s * 0.45, -s * 0.95, 0, -s * 0.45); c.bezierCurveTo(s * 0.45, -s * 0.95, s, -s * 0.25, 0, s * 0.35); }, '#F2567A', '#a82a49', 3);
    else if (o.kind === 'zz') text(ctx, 'z', 0, 0, { size: s * 1.4, color: '#dfe7ff', outline: 5 });
    else { ctx.fillStyle = o.color || '#FFE27A'; ctx.beginPath(); for (let k = 0; k < 8; k++) { const rr = k % 2 ? s * 0.25 : s * 0.7, a = k * PI / 4; ctx.lineTo(C(a) * rr, S(a) * rr); } ctx.fill(); }
    ctx.restore();
  }
};
FX.impact = (ctx, lt, d, o) => { // comic "POW" burst
  const s = (o.size || 90) * (1 + S(lt * 30) * 0.05);
  ctx.fillStyle = '#FFE15A'; ctx.strokeStyle = '#2a2a2a'; ctx.lineWidth = 5; ctx.beginPath();
  for (let k = 0; k < 20; k++) { const rr = k % 2 ? s * 0.6 : s, a = k * PI / 10; ctx.lineTo(C(a) * rr * 1.3, S(a) * rr); }
  ctx.closePath(); ctx.fill(); ctx.stroke();
  text(ctx, o.text || 'POW', 0, 4, { size: s * 0.45, color: '#E8423A', outline: 6 });
};
FX.arrow = (ctx, lt, d, o) => { // animated arrow from (0,0) to o.to (relative)
  const k = ease.out(clamp(lt / 0.4)), [dx, dy] = o.to, x = dx * k, y = dy * k, a = Math.atan2(dy, dx);
  ctx.strokeStyle = o.color || '#fff'; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(x, y); ctx.stroke();
  ctx.fillStyle = o.color || '#fff'; ctx.beginPath(); ctx.moveTo(x + C(a) * 26, y + S(a) * 26); ctx.lineTo(x + C(a + 2.3) * 26, y + S(a + 2.3) * 26); ctx.lineTo(x + C(a - 2.3) * 26, y + S(a - 2.3) * 26); ctx.fill();
};
FX.words = (ctx, lt, d, o) => text(ctx, o.text, 0, 0, { size: o.size || 60, color: o.color || '#fff', outline: (o.size || 60) * 0.12, italic: o.italic });
FX.shadowFig = (ctx, lt, d, o, R) => R.drawMini(o.content, lt, o); // silhouette / ghost of something
