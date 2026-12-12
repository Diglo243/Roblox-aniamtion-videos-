// Flat-vector drawing helpers: every shape gets the same dark ink outline (the "cartoon explainer" look).
export const INK = '#26232a';
export const LW = 5;           // default outline width (world px, 1080x1920 frame)
export const FLOOR = 1330;     // wall / floor junction
export const FEET = 1452;      // default feet line of characters

export function rr(c, x, y, w, h, r) {
  r = Math.max(0, Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2));
  c.beginPath();
  c.moveTo(x + r, y); c.lineTo(x + w - r, y); c.quadraticCurveTo(x + w, y, x + w, y + r);
  c.lineTo(x + w, y + h - r); c.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  c.lineTo(x + r, y + h); c.quadraticCurveTo(x, y + h, x, y + h - r);
  c.lineTo(x, y + r); c.quadraticCurveTo(x, y, x + r, y); c.closePath();
}
export function fillStroke(c, fill, lw = LW, stroke = INK) {
  if (fill) { c.fillStyle = fill; c.fill(); }
  if (lw > 0) { c.lineWidth = lw; c.strokeStyle = stroke; c.lineJoin = 'round'; c.lineCap = 'round'; c.stroke(); }
}
export function box(c, x, y, w, h, fill, r = 6, lw = LW) { rr(c, x, y, w, h, r); fillStroke(c, fill, lw); }
export function circle(c, x, y, r, fill, lw = LW) { c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); fillStroke(c, fill, lw); }
export function ellipse(c, x, y, rx, ry, fill, lw = LW, rot = 0) { c.beginPath(); c.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); fillStroke(c, fill, lw); }
export function poly(c, pts, fill, lw = LW) {
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  c.closePath(); fillStroke(c, fill, lw);
}
export function line(c, x1, y1, x2, y2, w = LW, col = INK) {
  c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.lineWidth = w; c.strokeStyle = col; c.lineCap = 'round'; c.stroke();
}
// a limb / tube with ink outline: polyline drawn twice (ink then colour)
export function tube(c, pts, w, fill, lw = LW) {
  c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  c.lineWidth = w + lw * 2; c.strokeStyle = INK; c.stroke();
  c.lineWidth = w; c.strokeStyle = fill; c.stroke();
}
export function text(c, s, x, y, size, col = INK, weight = 900, align = 'center', base = 'middle') {
  c.font = `${weight} ${size}px Poppins`; c.fillStyle = col; c.textAlign = align; c.textBaseline = base; c.fillText(s, x, y);
}
export function fitText(c, s, x, y, size, maxW, col = INK, weight = 900) {
  c.font = `${weight} ${size}px Poppins`;
  const w = c.measureText(s).width;
  if (w > maxW) size = size * maxW / w;
  text(c, s, x, y, size, col, weight);
}
export function shadow(c, x, y, rx, ry = 14, a = 0.18) {
  c.save(); c.globalAlpha = a; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); c.fillStyle = '#000'; c.fill(); c.restore();
}
// colour utils
export function shade(hex, k) { // k<0 darker, k>0 lighter
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
  const f = (v) => Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k);
  return '#' + ((1 << 24) | (f(r) << 16) | (f(g) << 8) | f(b)).toString(16).slice(1);
}
export function rand(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
export const ease = {
  inout: (t) => t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2,
  out: (t) => 1 - Math.pow(1 - t, 3),
  back: (t) => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
};
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
// pop-in scale for an element that appears at `at` (seconds) and optionally leaves at `until`
export function popScale(t, at = 0, until = null, dur = 0.26) {
  if (t < at) return 0;
  let s = at <= 0.001 ? 1 : ease.back(clamp((t - at) / dur));
  if (until != null && t > until) s *= 1 - ease.out(clamp((t - until) / 0.16));
  return Math.max(0, s);
}
