// core2d.js — shared helpers for the flat-cartoon 2D engine.
// World units: 1 unit = 1 px of a 1080x1920 frame at camera zoom 1.
'use strict';
const W = 1080, H = 1920;
const INK = '#24201f';          // outline colour (near black, as in the references)
const LW = 5;                   // default outline width in world units

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const smooth = (t) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const EASE = {
  linear: t => clamp(t, 0, 1),
  in: t => { t = clamp(t, 0, 1); return t * t; },
  out: t => { t = clamp(t, 0, 1); return 1 - (1 - t) * (1 - t); },
  inout: t => { t = clamp(t, 0, 1); return t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; },
  back: t => { t = clamp(t, 0, 1); const c = 1.7; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
  elastic: t => { t = clamp(t, 0, 1); if (t === 0 || t === 1) return t; return Math.pow(2, -10 * t) * Math.sin((t * 10 - .75) * 2.094) + 1; },
  smooth,
};
const rad = d => d * Math.PI / 180;

// deterministic pseudo random
function hash(n) { n = Math.sin(n * 127.1 + 311.7) * 43758.5453; return n - Math.floor(n); }
function rng(seed) { let s = seed >>> 0 || 1; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

function shade(hex, f) { // f<0 darker, f>0 lighter
  let c = hex.replace('#', ''); if (c.length === 3) c = c.split('').map(x => x + x).join('');
  let r = parseInt(c.slice(0, 2), 16), g = parseInt(c.slice(2, 4), 16), b = parseInt(c.slice(4, 6), 16);
  const t = f < 0 ? 0 : 255, p = Math.abs(f);
  r = Math.round((t - r) * p + r); g = Math.round((t - g) * p + g); b = Math.round((t - b) * p + b);
  return '#' + [r, g, b].map(x => x.toString(16).padStart(2, '0')).join('');
}

// ---- drawing helpers -------------------------------------------------------
function rr(ctx, x, y, w, h, r) { // rounded rect path (r may be number or [tl,tr,br,bl])
  const R = Array.isArray(r) ? r : [r, r, r, r];
  ctx.moveTo(x + R[0], y);
  ctx.lineTo(x + w - R[1], y); ctx.quadraticCurveTo(x + w, y, x + w, y + R[1]);
  ctx.lineTo(x + w, y + h - R[2]); ctx.quadraticCurveTo(x + w, y + h, x + w - R[2], y + h);
  ctx.lineTo(x + R[3], y + h); ctx.quadraticCurveTo(x, y + h, x, y + h - R[3]);
  ctx.lineTo(x, y + R[0]); ctx.quadraticCurveTo(x, y, x + R[0], y);
  ctx.closePath();
}
function fs(ctx, fill, lw = LW, stroke = INK) {
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (lw > 0) { ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.stroke(); }
}
function box(ctx, x, y, w, h, r, fill, lw = LW) { ctx.beginPath(); rr(ctx, x, y, w, h, r); fs(ctx, fill, lw); }
function ell(ctx, x, y, rx, ry, fill, lw = LW, rot = 0) { ctx.beginPath(); ctx.ellipse(x, y, Math.max(.1, rx), Math.max(.1, ry), rot, 0, Math.PI * 2); fs(ctx, fill, lw); }
function circ(ctx, x, y, r, fill, lw = LW) { ell(ctx, x, y, r, r, fill, lw); }
function line(ctx, pts, lw = LW, col = INK) {
  ctx.beginPath(); ctx.moveTo(pts[0], pts[1]);
  for (let i = 2; i < pts.length; i += 2) ctx.lineTo(pts[i], pts[i + 1]);
  ctx.lineWidth = lw; ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
}
function poly(ctx, pts, fill, lw = LW) {
  ctx.beginPath(); ctx.moveTo(pts[0], pts[1]);
  for (let i = 2; i < pts.length; i += 2) ctx.lineTo(pts[i], pts[i + 1]);
  ctx.closePath(); fs(ctx, fill, lw);
}
// capsule between two points
function capsule(ctx, x1, y1, x2, y2, w, fill, lw = LW) {
  const a = Math.atan2(y2 - y1, x2 - x1), r = w / 2, nx = -Math.sin(a) * r, ny = Math.cos(a) * r;
  ctx.beginPath();
  ctx.moveTo(x1 + nx, y1 + ny); ctx.lineTo(x2 + nx, y2 + ny);
  ctx.arc(x2, y2, r, a + Math.PI / 2, a - Math.PI / 2, true);
  ctx.lineTo(x1 - nx, y1 - ny);
  ctx.arc(x1, y1, r, a - Math.PI / 2, a + Math.PI / 2, true);
  ctx.closePath(); fs(ctx, fill, lw);
}
// text with thick outline (sign boards, tags, captions)
function otext(ctx, s, x, y, size, fill, opts = {}) {
  ctx.save();
  ctx.font = `${opts.weight || 800} ${size}px ${opts.font || 'Poppins'}`;
  ctx.textAlign = opts.align || 'center'; ctx.textBaseline = 'middle';
  if (opts.ls) ctx.letterSpacing = opts.ls + 'px';
  if (opts.outline) { ctx.lineWidth = opts.outline; ctx.strokeStyle = opts.ocol || INK; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); }
  ctx.fillStyle = fill; ctx.fillText(s, x, y);
  ctx.restore();
}
function textW(ctx, s, size, weight = 800, font = 'Poppins') { ctx.save(); ctx.font = `${weight} ${size}px ${font}`; const w = ctx.measureText(s).width; ctx.restore(); return w; }

// keyframe interpolation: keys [{t, ...values, ease}] -> value object at time t
function keyAt(keys, t, fields) {
  if (!keys || !keys.length) return null;
  if (t <= keys[0].t) return keys[0];
  for (let i = 1; i < keys.length; i++) {
    if (t < keys[i].t) {
      const a = keys[i - 1], b = keys[i], f = (EASE[b.ease || 'inout'])((t - a.t) / Math.max(1e-6, b.t - a.t));
      const o = {};
      for (const k of fields) o[k] = (a[k] !== undefined && b[k] !== undefined) ? lerp(a[k], b[k], f) : (b[k] !== undefined ? b[k] : a[k]);
      return o;
    }
  }
  return keys[keys.length - 1];
}

window.C2D = { W, H, INK, LW, clamp, lerp, smooth, EASE, rad, hash, rng, shade, rr, fs, box, ell, circ, line, poly, capsule, otext, textW, keyAt };
