// 2D "crayon de couleur" engine — core helpers (canvas, ink, easing, texture, camera).
'use strict';
const W = 1080, H = 1920, FPS = 30;
const INK = '#1c1a1a';
const LW = 6;

const E = {
  clamp: (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
  lerp: (a, b, t) => a + (b - a) * t,
  inOut: (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2),
  out: (t) => 1 - Math.pow(1 - t, 3),
  backOut: (t, s = 2.2) => { const c = s + 1; return 1 + c * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2); },
};

function rng(seed) {
  let s = (seed >>> 0) || 1;
  return () => { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
}

function shade(hex, f) {
  const n = parseInt(hex.slice(1), 16);
  let r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
  if (f < 0) { r *= 1 + f; g *= 1 + f; b *= 1 + f; } else { r += (255 - r) * f; g += (255 - g) * f; b += (255 - b) * f; }
  return '#' + [r, g, b].map(v => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('');
}

// ---- ink primitives: fill then outline -------------------------------------------------------
function ink(ctx, fill, lw = LW, stroke = INK) {
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (lw > 0) { ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.stroke(); }
}
function rrect(ctx, x, y, w, h, r = 8) {
  r = Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2);
  ctx.beginPath();
  ctx.moveTo(x + r, y); ctx.lineTo(x + w - r, y); ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r); ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h); ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r); ctx.quadraticCurveTo(x, y, x + r, y); ctx.closePath();
}
function box(ctx, x, y, w, h, fill, r = 6, lw = LW) { rrect(ctx, x, y, w, h, r); ink(ctx, fill, lw); }
function circ(ctx, x, y, r, fill, lw = LW) { ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ink(ctx, fill, lw); }
function ell(ctx, x, y, rx, ry, fill, lw = LW) { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); ink(ctx, fill, lw); }
function poly(ctx, pts, fill, lw = LW, close = true) {
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  if (close) ctx.closePath();
  ink(ctx, close ? fill : null, lw);
}
function line(ctx, x1, y1, x2, y2, lw = LW, col = INK) {
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.lineWidth = lw; ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.stroke();
}
function redX(ctx, x, y, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (const [a, b, c, d] of [[-60, -60, 60, 60], [60, -60, -60, 60]]) { line(ctx, a, b, c, d, 34, INK); }
  for (const [a, b, c, d] of [[-60, -60, 60, 60], [60, -60, -60, 60]]) { line(ctx, a, b, c, d, 22, '#E0332B'); }
  ctx.restore();
}

// ---- pencil hatching texture (static overlay, the signature of the style) --------------------
let HATCH = null;
function buildHatch() {
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d'); const R = rng(77);
  const ang = -1.15; // steep "/" strokes
  const dx = Math.cos(ang), dy = Math.sin(ang);
  g.lineCap = 'round';
  for (let i = 0; i < 26000; i++) {
    const x = R() * (W + 300) - 150, y = R() * (H + 300) - 150, L = 25 + R() * 110;
    const light = R() < 0.6;
    g.strokeStyle = light ? `rgba(255,255,255,${0.05 + R() * 0.08})` : `rgba(40,30,30,${0.03 + R() * 0.045})`;
    g.lineWidth = 1 + R() * 2.2;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + dx * L, y + dy * L); g.stroke();
  }
  HATCH = c;
}

// ---- camera ---------------------------------------------------------------------------------
// keys: [{t, x, y, z}] — (x,y) = world point at frame centre, z = zoom. Eased between keys.
function camAt(keys, t) {
  if (!keys || !keys.length) return { x: W / 2, y: H / 2, z: 1 };
  if (t <= keys[0].t) return keys[0];
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i], b = keys[i + 1];
    if (t <= b.t) {
      const u = (t - a.t) / Math.max(1e-6, b.t - a.t);
      const e = b.ease === 'linear' ? u : b.ease === 'out' ? E.out(u) : E.inOut(u);
      return { x: E.lerp(a.x, b.x, e), y: E.lerp(a.y, b.y, e), z: E.lerp(a.z, b.z, e) };
    }
  }
  return keys[keys.length - 1];
}

// ---- appearance animation of an item: returns {s, a, dx, dy} ----------------------------------
function appear(it, t) {
  const at = it.at || 0, f = (t - at) * FPS;
  if (f < 0) return null;
  if (it.until !== undefined && t >= it.until) return null;
  // shrink-out exit (reference: everything scales to 0 before the next group pops in)
  let k = 1;
  if (it.out !== undefined && t >= it.out) {
    const u = (t - it.out) * FPS / 6; if (u >= 1) return null;
    k = u < 0.25 ? 1 + 0.12 * (u / 0.25) : 1.12 * (1 - E.inOut((u - 0.25) / 0.75));
  }
  const r = appear0(it, t, f);
  if (r && k !== 1) r.s *= k;
  return r;
}
function appear0(it, t, f) {
  const kind = it.anim || 'pop';
  if (kind === 'none') return { s: 1, a: 1, dx: 0, dy: 0 };
  if (kind === 'pop') { const u = E.clamp(f / 8); return { s: Math.max(0, E.backOut(u)), a: 1, dx: 0, dy: 0 }; }
  if (kind === 'drop') { const u = E.clamp(f / 9); return { s: 1, a: 1, dx: 0, dy: -(1 - E.backOut(u, 1.4)) * 500 }; }
  if (kind === 'rise') { const u = E.clamp(f / 10); return { s: 1, a: 1, dx: 0, dy: (1 - E.out(u)) * 260 }; }
  if (kind === 'slideL') { const u = E.clamp(f / 10); return { s: 1, a: 1, dx: -(1 - E.backOut(u, 1.2)) * 900, dy: 0 }; }
  if (kind === 'slideR') { const u = E.clamp(f / 10); return { s: 1, a: 1, dx: (1 - E.backOut(u, 1.2)) * 900, dy: 0 }; }
  if (kind === 'fade') { const u = E.clamp(f / 8); return { s: 1, a: u, dx: 0, dy: 0 }; }
  if (kind === 'stamp') { const u = E.clamp(f / 5); const s = u < 1 ? E.lerp(1.8, 1, E.out(u)) : 1; const sh = f > 5 && f < 11 ? Math.sin(f * 3) * 6 : 0; return { s, a: E.clamp(u * 2), dx: sh, dy: 0 }; }
  return { s: 1, a: 1, dx: 0, dy: 0 };
}

window.CORE = { W, H, FPS, INK, LW, E, rng, shade, ink, rrect, box, circ, ell, poly, line, redX, buildHatch, camAt, appear, get HATCH() { return HATCH; } };
