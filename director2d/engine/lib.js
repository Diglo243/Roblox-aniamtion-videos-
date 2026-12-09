// Shared helpers for the 2D cartoon engine (flat vector look, thick dark outlines).
'use strict';
const OL = '#2b201d';           // outline colour
const LW = 6;                   // default outline width (world px)
const W = 1080, H = 1920;

const clamp01 = (t) => Math.max(0, Math.min(1, t));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = (t) => { t = clamp01(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const easeOut = (t) => { t = clamp01(t); return 1 - Math.pow(1 - t, 3); };
const easeIn = (t) => { t = clamp01(t); return t * t * t; };
const backOut = (t) => { t = clamp01(t); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
const smooth = (t) => { t = clamp01(t); return t * t * (3 - 2 * t); };

function hash(n) { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); }
function noise1(x, seed = 0) { // smooth value noise in [0,1]
  const i = Math.floor(x), f = x - i; const u = f * f * (3 - 2 * f);
  return lerp(hash(i + seed * 17.3), hash(i + 1 + seed * 17.3), u);
}

function hexToRgb(h) { h = h.replace('#', ''); if (h.length === 3) h = h.split('').map(c => c + c).join(''); const n = parseInt(h, 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
function rgbToHex(r, g, b) { return '#' + [r, g, b].map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join(''); }
function shade(h, amt) { // amt<0 darker, >0 lighter
  const [r, g, b] = hexToRgb(h);
  if (amt < 0) return rgbToHex(r * (1 + amt), g * (1 + amt), b * (1 + amt));
  return rgbToHex(r + (255 - r) * amt, g + (255 - g) * amt, b + (255 - b) * amt);
}
function mixHex(a, b, t) { const A = hexToRgb(a), B = hexToRgb(b); return rgbToHex(lerp(A[0], B[0], t), lerp(A[1], B[1], t), lerp(A[2], B[2], t)); }

// ---- path helpers -------------------------------------------------------
function rrPath(c, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  c.moveTo(x + r, y); c.lineTo(x + w - r, y); c.quadraticCurveTo(x + w, y, x + w, y + r);
  c.lineTo(x + w, y + h - r); c.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  c.lineTo(x + r, y + h); c.quadraticCurveTo(x, y + h, x, y + h - r);
  c.lineTo(x, y + r); c.quadraticCurveTo(x, y, x + r, y); c.closePath();
}
function fillStroke(c, fill, lw = LW, stroke = OL) {
  if (fill) { c.fillStyle = fill; c.fill(); }
  if (lw > 0) { c.lineWidth = lw; c.strokeStyle = stroke; c.lineJoin = 'round'; c.lineCap = 'round'; c.stroke(); }
}
function rect(c, x, y, w, h, r, fill, lw = LW) { c.beginPath(); rrPath(c, x, y, w, h, r); fillStroke(c, fill, lw); }
function ell(c, x, y, rx, ry, fill, lw = LW, rot = 0) { c.beginPath(); c.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, Math.PI * 2); fillStroke(c, fill, lw); }
function poly(c, pts, fill, lw = LW, close = true) {
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  if (close) c.closePath(); fillStroke(c, close ? fill : null, lw);
}
// smooth closed shape through points (Catmull-Rom -> bezier)
function blobPath(c, pts, closed = true) {
  const n = pts.length; const P = (i) => pts[closed ? (i + n) % n : Math.max(0, Math.min(n - 1, i))];
  c.moveTo(P(0)[0], P(0)[1]);
  const last = closed ? n : n - 1;
  for (let i = 0; i < last; i++) {
    const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2);
    c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
  }
  if (closed) c.closePath();
}
function blob(c, pts, fill, lw = LW) { c.beginPath(); blobPath(c, pts, true); fillStroke(c, fill, lw); }
// thick outlined limb along a polyline
function limb(c, pts, width, color, lw = LW) {
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  c.strokeStyle = OL; c.lineWidth = width + lw * 2; c.stroke();
  c.strokeStyle = color; c.lineWidth = width; c.stroke();
}
function line(c, pts, w = LW, col = OL) {
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  c.lineWidth = w; c.strokeStyle = col; c.lineCap = 'round'; c.lineJoin = 'round'; c.stroke();
}
function vgrad(c, y0, y1, a, b) { const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, a); g.addColorStop(1, b); return g; }

const FONT = 'Poppins';
function text(c, s, x, y, size, fill = '#fff', opts = {}) {
  c.save();
  c.font = `${opts.weight || 800} ${size}px ${opts.font || FONT}`;
  c.textAlign = opts.align || 'center'; c.textBaseline = 'middle';
  if (opts.rot) { c.translate(x, y); c.rotate(opts.rot); x = 0; y = 0; }
  if (opts.outline) { c.lineJoin = 'round'; c.lineWidth = opts.outline; c.strokeStyle = opts.outlineColor || OL; c.strokeText(s, x, y); }
  c.fillStyle = fill; c.fillText(s, x, y);
  c.restore();
}

// ---- keyframe tracks ------------------------------------------------------
// keys: [[t, value], ...]; value may be number or array of numbers. Eased between keys.
function track(keys, t, ef = ease) {
  if (keys === undefined || keys === null) return undefined;
  if (!Array.isArray(keys) || !Array.isArray(keys[0])) return keys;
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, v0] = keys[i], [t1, v1] = keys[i + 1];
    if (t < t1) {
      const u = ef((t - t0) / Math.max(1e-6, t1 - t0));
      if (Array.isArray(v0)) return v0.map((v, j) => lerp(v, v1[j], u));
      if (typeof v0 === 'number') return lerp(v0, v1, u);
      return u < 0.5 ? v0 : v1;
    }
  }
  return keys[keys.length - 1][1];
}
// step track: value of last key <= t, and time since it began
function stepTrack(keys, t) {
  if (!Array.isArray(keys) || !Array.isArray(keys[0])) return { v: keys, since: 99, prev: keys, start: 0 };
  let k = 0; for (let i = 0; i < keys.length; i++) if (keys[i][0] <= t) k = i;
  if (t < keys[0][0]) return { v: keys[0][1], since: 99, prev: keys[0][1], start: 0 };
  return { v: keys[k][1], since: t - keys[k][0], prev: k > 0 ? keys[k - 1][1] : keys[k][1], start: keys[k][0] };
}
function inWindows(wins, t) { if (!wins) return null; for (const w of wins) if (t >= w[0] && t < w[1]) return w; return null; }
