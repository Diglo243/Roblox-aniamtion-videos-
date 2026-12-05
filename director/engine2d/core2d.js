// 2D flat-cartoon renderer core: a pinhole camera projects world points (same units and camera paths as the
// 3D engine) onto a Canvas2D; sets are flat-coloured outlined boxes/quads, characters are upright cartoon
// billboards. Painter's algorithm: background layer in insertion order, then scene items far -> near.
export const W = 1080, H = 1920;
export const INK = '#3b2b2b';
export const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => t * t * (3 - 2 * t);
export const easeOutBack = (t) => { const c = 1.7; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
export function rng(seed) {
  let h = 1779033703 ^ String(seed).length;
  for (const ch of String(seed)) { h = Math.imul(h ^ ch.charCodeAt(0), 3432918353); h = (h << 13) | (h >>> 19); }
  let a = h >>> 0;
  const r = () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  r.range = (x, y) => x + (y - x) * r(); r.pick = (arr) => arr[Math.floor(r() * arr.length) % arr.length]; r.int = (x, y) => Math.floor(r.range(x, y + 1));
  return r;
}
export function shade(hex, k) {
  const c = hex.replace('#', ''); const n = parseInt(c.length === 3 ? c.split('').map(x => x + x).join('') : c, 16);
  let r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
  const f = (v) => clamp(Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k), 0, 255);
  return '#' + [f(r), f(g), f(b)].map(v => v.toString(16).padStart(2, '0')).join('');
}
export const FONT = 'Poppins, sans-serif';

// ------------------------------------------------------------------ camera --
export class Cam {
  set(pos, look, fov, roll = 0) {
    this.p = pos; const f = norm(sub(look, pos)); let r = cross(f, [0, 1, 0]);
    if (len(r) < 1e-4) r = [1, 0, 0]; r = norm(r); const u = cross(r, f);
    const cr = Math.cos(roll), sr = Math.sin(roll);
    this.f = f; this.r = add(mul(r, cr), mul(u, sr)); this.u = add(mul(u, cr), mul(r, -sr));
    this.F = (H / 2) / Math.tan(fov * Math.PI / 360); this.fov = fov;
  }
  // camera-space coordinates
  cs(P) { const d = sub(P, this.p); return [dot(d, this.r), dot(d, this.u), dot(d, this.f)]; }
  proj(P) { const [x, y, z] = this.cs(P); const zz = Math.max(z, 0.05); return [W / 2 + x / zz * this.F, H / 2 - y / zz * this.F, z]; }
  scale(z) { return this.F / Math.max(z, 0.05); }
  depth(P) { return dot(sub(P, this.p), this.f); }
}
export const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
export const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
export const mul = (a, k) => [a[0] * k, a[1] * k, a[2] * k];
export const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
export const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
export const len = (a) => Math.hypot(a[0], a[1], a[2]);
export const norm = (a) => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

// ------------------------------------------------------------------ scene --
// items: { layer: 0 bg | 1 scene, depth, draw(ctx, cam, t) }
export class Scene {
  constructor() { this.items = []; this.updates = []; this.screenBg = null; this.post = []; }
  bg(draw) { this.items.push({ layer: 0, draw }); }
  add(anchor, draw, bias = 0) { this.items.push({ layer: 1, anchor, bias, draw }); }
  render(ctx, cam, t) {
    if (this.screenBg) this.screenBg(ctx, t, cam); else { ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, W, H); }
    for (const it of this.items) if (it.layer === 0) it.draw(ctx, cam, t);
    const sc = this.items.filter(i => i.layer === 1).map(i => ({ i, d: (typeof i.anchor === 'function' ? cam.depth(i.anchor(t)) : cam.depth(i.anchor)) + i.bias }));
    sc.sort((a, b) => b.d - a.d);
    for (const { i, d } of sc) if (d > 0.3) i.draw(ctx, cam, t);
    for (const p of this.post) p(ctx, cam, t);
  }
}

// polygon clipped to the near plane, in screen space
export function projPoly(cam, pts) {
  const NEAR = 0.3; const cs = pts.map(p => cam.cs(p)); const out = [];
  for (let i = 0; i < cs.length; i++) {
    const a = cs[i], b = cs[(i + 1) % cs.length];
    const ina = a[2] > NEAR, inb = b[2] > NEAR;
    if (ina) out.push(a);
    if (ina !== inb) { const k = (NEAR - a[2]) / (b[2] - a[2]); out.push([lerp(a[0], b[0], k), lerp(a[1], b[1], k), NEAR]); }
  }
  return out.map(([x, y, z]) => [W / 2 + x / z * cam.F, H / 2 - y / z * cam.F]);
}
export function lineW(cam, P, k = 1) { return clamp(cam.scale(cam.depth(P)) * 0.07 * k, 1.2, 7 * k); }
export function polyPath(ctx, pts) { ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); }
export function fillPoly(ctx, cam, pts3, fill, stroke = INK, lw = null) {
  const pts = projPoly(cam, pts3); if (pts.length < 3) return;
  polyPath(ctx, pts); ctx.fillStyle = fill; ctx.fill();
  if (stroke) { ctx.lineJoin = 'round'; ctx.strokeStyle = stroke; ctx.lineWidth = lw ?? lineW(cam, pts3[0]); ctx.stroke(); }
}
// textured quad (corners: TL, TR, BR, BL) with an affine map of the image, clipped to the projected quad
export function texQuad(ctx, cam, c4, img, stroke = INK) {
  const pts = projPoly(cam, c4); if (pts.length < 3) return;
  const [a, b, , d] = c4.map(p => cam.proj(p));
  if ([a, b, d].some(p => p[2] < 0.3)) { fillPoly(ctx, cam, c4, '#cccccc', stroke); return; }
  ctx.save(); polyPath(ctx, pts); ctx.clip();
  const w = img.width, h = img.height;
  ctx.setTransform((b[0] - a[0]) / w, (b[1] - a[1]) / w, (d[0] - a[0]) / h, (d[1] - a[1]) / h, a[0], a[1]);
  ctx.drawImage(img, 0, 0); ctx.restore();
  if (stroke) { polyPath(ctx, pts); ctx.lineJoin = 'round'; ctx.strokeStyle = stroke; ctx.lineWidth = lineW(cam, c4[0]); ctx.stroke(); }
}
// box with bottom at y: visible faces only, flat shading
export function drawBox(ctx, cam, x, y, z, w, h, d, color, o = {}) {
  const x0 = x - w / 2, x1 = x + w / 2, y0 = y, y1 = y + h, z0 = z - d / 2, z1 = z + d / 2;
  const faces = [
    { n: [0, 0, 1], c: [x, y + h / 2, z1], p: [[x0, y1, z1], [x1, y1, z1], [x1, y0, z1], [x0, y0, z1]], col: o.front || color },
    { n: [0, 1, 0], c: [x, y1, z], p: [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], col: o.top || shade(color, 0.18) },
    { n: [0, -1, 0], c: [x, y0, z], p: [[x0, y0, z1], [x1, y0, z1], [x1, y0, z0], [x0, y0, z0]], col: shade(color, -0.3) },
    { n: [1, 0, 0], c: [x1, y + h / 2, z], p: [[x1, y1, z1], [x1, y1, z0], [x1, y0, z0], [x1, y0, z1]], col: o.side || shade(color, -0.14) },
    { n: [-1, 0, 0], c: [x0, y + h / 2, z], p: [[x0, y1, z0], [x0, y1, z1], [x0, y0, z1], [x0, y0, z0]], col: o.side || shade(color, -0.14) },
    { n: [0, 0, -1], c: [x, y + h / 2, z0], p: [[x1, y1, z0], [x0, y1, z0], [x0, y0, z0], [x1, y0, z0]], col: shade(color, -0.2) },
  ];
  for (const f of faces) {
    if (dot(f.n, sub(cam.p, f.c)) <= 0) continue;
    if (f.n[2] === 1 && o.frontTex) texQuad(ctx, cam, f.p, o.frontTex, o.stroke === false ? null : INK);
    else fillPoly(ctx, cam, f.p, f.col, o.stroke === false ? null : (o.stroke || INK), o.lw);
  }
}
// vertical cylinder (bottom at y): side + top ellipse, screen-space approximation
export function drawCyl(ctx, cam, x, y, z, r, h, color, o = {}) {
  const top = cam.proj([x, y + h, z]), bot = cam.proj([x, y, z]); if (top[2] < 0.3) return;
  const s = cam.scale(top[2]); const rx = r * s;
  const fT = cam.proj([x, y + h, z + r]), bT = cam.proj([x, y + h, z - r]); const ryT = Math.abs(fT[1] - bT[1]) / 2;
  const fB = cam.proj([x, y, z + r]), bB = cam.proj([x, y, z - r]); const ryB = Math.abs(fB[1] - bB[1]) / 2;
  const lw = lineW(cam, [x, y, z]);
  ctx.beginPath(); ctx.moveTo(top[0] - rx, top[1]); ctx.lineTo(bot[0] - rx * (cam.scale(bot[2]) / s), bot[1]);
  ctx.ellipse(bot[0], bot[1], rx * (cam.scale(bot[2]) / s), Math.max(0.5, ryB), 0, Math.PI, 0, true);
  ctx.lineTo(top[0] + rx, top[1]); ctx.closePath(); ctx.fillStyle = o.side || color; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke();
  if (cam.p[1] > y + h) { ctx.beginPath(); ctx.ellipse(top[0], top[1], rx, Math.max(0.5, ryT), 0, 0, Math.PI * 2); ctx.fillStyle = o.top || shade(color, 0.2); ctx.fill(); ctx.stroke(); }
}

// offscreen canvas cache (textures for signs, cards, screens)
const TEX = new Map();
export function tex(key, w, h, draw) {
  if (TEX.has(key)) return TEX.get(key);
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); TEX.set(key, c);
  if (TEX.size > 400) TEX.delete(TEX.keys().next().value);
  return c;
}
export function roundRect(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
export function fitText(ctx, text, maxW, size, weight = 800, font = FONT) {
  let s = size; do { ctx.font = `${weight} ${s}px ${font}`; if (ctx.measureText(text).width <= maxW) break; s -= 2; } while (s > 8); return s;
}
// billboard helper: anchor world point -> screen transform with world units (y down = local -y up)
export function billboard(ctx, cam, P, fn) {
  const [sx, sy, z] = cam.proj(P); if (z < 0.3) return;
  const s = cam.scale(z); ctx.save(); ctx.translate(sx, sy); ctx.scale(s, s); fn(ctx, s); ctx.restore();
}
// ground decal: local x -> world +x, local -y (up) -> world -z ; affine approximation at the anchor
export function groundDecal(ctx, cam, P, fn, rot = 0) {
  const o = cam.proj(P); if (o[2] < 0.3) return;
  const ca = Math.cos(rot), sa = Math.sin(rot);
  const ex = cam.proj([P[0] + ca, P[1], P[2] - sa]), ey = cam.proj([P[0] + sa, P[1], P[2] + ca]);
  ctx.save(); ctx.transform(ex[0] - o[0], ex[1] - o[1], ey[0] - o[0], ey[1] - o[1], o[0], o[1]); fn(ctx); ctx.restore();
}
