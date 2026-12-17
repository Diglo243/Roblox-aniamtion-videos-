// fable2d — flat-vector drawing primitives (fill + thin darker outline, like the references).
import { shade, rgba, clamp, lerp } from './core.js';

export const OL = 4; // default outline width (px at scale 1)

export function shape(ctx, build, fill, stroke = null, lw = OL) {
  ctx.beginPath(); build(ctx);
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke !== false && lw > 0) { ctx.lineWidth = lw; ctx.strokeStyle = stroke || shade(fill, -0.35); ctx.lineJoin = 'round'; ctx.stroke(); }
}
export const ellipse = (ctx, x, y, rx, ry, fill, stroke, lw, rot = 0) => shape(ctx, c => c.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), rot, 0, Math.PI * 2), fill, stroke, lw);
export const circle = (ctx, x, y, r, fill, stroke, lw) => ellipse(ctx, x, y, r, r, fill, stroke, lw);
export function rrectPath(c, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath();
}
export const rrect = (ctx, x, y, w, h, r, fill, stroke, lw) => shape(ctx, c => rrectPath(c, x, y, w, h, r), fill, stroke, lw);

// thick round "limb" through points (outline pass then fill pass); widths may taper
export function limb(ctx, pts, w, fill, stroke, lw = OL) {
  const ws = Array.isArray(w) ? w : pts.map(() => w);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (const pass of [0, 1]) {
    ctx.strokeStyle = pass ? fill : (stroke || shade(fill, -0.35));
    for (let i = 0; i < pts.length - 1; i++) {
      ctx.lineWidth = (ws[i] + ws[i + 1]) / 2 + (pass ? 0 : lw * 2);
      ctx.beginPath(); ctx.moveTo(pts[i][0], pts[i][1]); ctx.lineTo(pts[i + 1][0], pts[i + 1][1]); ctx.stroke();
    }
  }
}
// chain of segments from origin: angles relative to +x (radians), lengths
export function chain(x, y, angles, lens) {
  const pts = [[x, y]]; let a = 0;
  for (let i = 0; i < angles.length; i++) { a = angles[i]; x += Math.cos(a) * lens[i]; y += Math.sin(a) * lens[i]; pts.push([x, y]); }
  return pts;
}

// One cartoon eye: white + pupil + optional lid/brow; expression aware.
export function eye(ctx, x, y, r, o = {}) {
  const ex = o.expr || 'neutral', lx = (o.look?.[0] || 0) * r * 0.35, ly = (o.look?.[1] || 0) * r * 0.3;
  const blink = o.blink || 0, skin = o.skin || '#999', ol = o.ol || '#222';
  let ry = r * 1.12 * (ex === 'scared' || ex === 'surprised' ? 1.15 : 1);
  if (ex === 'effort' || ex === 'closed' || ex === 'happyClosed') {
    ctx.lineCap = 'round'; ctx.strokeStyle = ol; ctx.lineWidth = r * 0.28; ctx.beginPath();
    if (ex === 'effort') { ctx.moveTo(x - r * 0.7, y - r * 0.6); ctx.lineTo(x + r * 0.5, y); ctx.lineTo(x - r * 0.7, y + r * 0.6); }
    else if (ex === 'happyClosed') { ctx.arc(x, y + r * 0.3, r * 0.75, Math.PI * 1.1, Math.PI * 1.9); }
    else { ctx.arc(x, y - r * 0.2, r * 0.75, Math.PI * 0.15, Math.PI * 0.85); }
    ctx.stroke(); return;
  }
  ellipse(ctx, x, y, r, ry, '#ffffff', ol, Math.max(2, r * 0.14));
  const pr = r * (ex === 'scared' ? 0.32 : 0.5);
  circle(ctx, x + lx + r * 0.12, y + ly, pr, '#1b1b1f', false);
  circle(ctx, x + lx + r * 0.12 - pr * 0.35, y + ly - pr * 0.4, pr * 0.32, '#ffffff', false);
  // eyelid (skin coloured) for sad/tired/angry/blink
  let lid = { neutral: 0.12, sad: 0.45, tired: 0.55, angry: 0.35, happy: 0.2, determined: 0.3, smug: 0.45 }[ex] ?? 0;
  lid = Math.max(lid, blink);
  ctx.save(); ctx.beginPath(); ctx.ellipse(x, y, r, ry, 0, 0, Math.PI * 2); ctx.clip();
  if (lid > 0) {
    const tilt = ex === 'angry' ? 0.35 : ex === 'sad' ? -0.3 : 0;
    ctx.translate(x, y); ctx.rotate(tilt * (o.side || 1));
    ctx.fillStyle = skin; ctx.fillRect(-r * 1.6, -ry * 1.6, r * 3.2, ry * 0.6 + lid * 2 * ry);
    ctx.strokeStyle = ol; ctx.lineWidth = Math.max(2, r * 0.14); ctx.beginPath();
    ctx.moveTo(-r * 1.6, -ry + lid * 2 * ry); ctx.lineTo(r * 1.6, -ry + lid * 2 * ry); ctx.stroke();
  }
  ctx.restore();
  if (o.brow !== false) {
    const bt = { angry: 0.5, sad: -0.45, scared: -0.35, surprised: 0, determined: 0.3 }[ex] ?? 0.05;
    const by = y - ry - r * (ex === 'surprised' || ex === 'scared' ? 0.75 : 0.4);
    ctx.save(); ctx.translate(x, by); ctx.rotate(bt * (o.side || 1));
    ctx.strokeStyle = ol; ctx.lineCap = 'round'; ctx.lineWidth = r * 0.3;
    ctx.beginPath(); ctx.moveTo(-r * 0.8, 0); ctx.lineTo(r * 0.8, 0); ctx.stroke(); ctx.restore();
  }
}

export function mouth(ctx, x, y, w, expr, open = 0, col = '#3a2020') {
  ctx.lineCap = 'round'; ctx.strokeStyle = col; ctx.lineWidth = Math.max(3, w * 0.18);
  if (open > 0.05) { ellipse(ctx, x, y, w * 0.45, w * 0.45 * open + 2, '#5a1e22', col, Math.max(2, w * 0.12)); return; }
  ctx.beginPath();
  if (expr === 'happy' || expr === 'smug' || expr === 'happyClosed') ctx.arc(x, y - w * 0.5, w * 0.6, Math.PI * 0.2, Math.PI * 0.8);
  else if (expr === 'sad' || expr === 'scared' || expr === 'tired') ctx.arc(x, y + w * 0.55, w * 0.5, Math.PI * 1.2, Math.PI * 1.8);
  else if (expr === 'surprised') { ellipse(ctx, x, y, w * 0.22, w * 0.3, '#5a1e22', col, 2); return; }
  else if (expr === 'effort' || expr === 'angry') { ctx.moveTo(x - w * 0.45, y); ctx.lineTo(x + w * 0.45, y); }
  else { ctx.moveTo(x - w * 0.35, y); ctx.quadraticCurveTo(x, y + w * 0.12, x + w * 0.35, y); }
  ctx.stroke();
}

export function text(ctx, s, x, y, o = {}) {
  const size = o.size || 60;
  ctx.font = `${o.italic ? 'italic ' : ''}${o.weight || 800} ${size}px ${o.font || 'Poppins'}`;
  ctx.textAlign = o.align || 'center'; ctx.textBaseline = o.baseline || 'middle';
  if (o.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = size * 0.12; ctx.shadowOffsetY = size * 0.07; }
  if (o.outline !== 0) { ctx.lineJoin = 'round'; ctx.lineWidth = o.outline ?? size * 0.12; ctx.strokeStyle = o.stroke || '#16161a'; ctx.strokeText(s, x, y); }
  ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
  ctx.fillStyle = o.color || '#fff'; ctx.fillText(s, x, y);
}

export function glow(ctx, x, y, r, color, a = 0.6) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(color, a)); g.addColorStop(1, rgba(color, 0));
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2);
}
export { clamp, lerp };
