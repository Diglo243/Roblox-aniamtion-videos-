// Flat pastel sets for the « Pourquoi c'est horrible de naître en … » series, laid out exactly like the 3D
// sets (same coordinates) so the same directions and camera paths frame them the same way.
import { INK, W, H, FONT, clamp, lerp, shade, rng, tex, fillPoly, texQuad, drawBox, drawCyl, billboard, groundDecal, projPoly, polyPath, lineW, fitText } from './core2d.js';
import { drawCrowdPerson, drawHandProp } from './chars2d.js';

const PASTEL = ['#ff8a80', '#ffd23f', '#7bd389', '#64b5f6', '#b39ddb', '#ffab76', '#f48fb1'];

// ------------------------------------------------------------------ builder --
function B(S) {
  const b = {
    S,
    bg: (fn) => S.bg(fn),
    poly: (pts, fill, stroke = INK) => S.bg((c, cam) => fillPoly(c, cam, pts, fill, stroke)),
    wall: (x0, x1, y0, y1, z, fill, stroke = INK) => b.poly([[x0, y1, z], [x1, y1, z], [x1, y0, z], [x0, y0, z]], fill, stroke),
    wallTex: (x, y, z, w, h, img, stroke = INK) => S.bg((c, cam) => texQuad(c, cam, [[x - w / 2, y + h, z], [x + w / 2, y + h, z], [x + w / 2, y, z], [x - w / 2, y, z]], img, stroke)),
    floor: (x0, x1, z0, z1, fill, y = 0, stroke = null) => b.poly([[x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1]], fill, stroke),
    checker: (x0, x1, z0, z1, n, a, c, y = 0) => S.bg((ctx, cam) => {
      fillPoly(ctx, cam, [[x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1]], a, null);
      for (let i = 0; i * n < x1 - x0; i++) for (let j = 0; j * n < z1 - z0; j++) if ((i + j) % 2) fillPoly(ctx, cam, [[x0 + i * n, y, z0 + j * n], [Math.min(x1, x0 + (i + 1) * n), y, z0 + j * n], [Math.min(x1, x0 + (i + 1) * n), y, Math.min(z1, z0 + (j + 1) * n)], [x0 + i * n, y, Math.min(z1, z0 + (j + 1) * n)]], c, null);
    }),
    planks: (x0, x1, z0, z1, n, a, y = 0) => S.bg((ctx, cam) => {
      fillPoly(ctx, cam, [[x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1]], a, null);
      for (let j = 0; j * n < z1 - z0; j++) { const z = z0 + j * n; if (j % 2) fillPoly(ctx, cam, [[x0, y, z], [x1, y, z], [x1, y, Math.min(z1, z + n)], [x0, y, Math.min(z1, z + n)]], shade(a, -0.05), null); gridLine(ctx, cam, [x0, y, z], [x1, y, z], shade(a, -0.22)); }
    }),
    grid: (x0, x1, z0, z1, n, a, y = 0) => S.bg((ctx, cam) => { fillPoly(ctx, cam, [[x0, y, z0], [x1, y, z0], [x1, y, z1], [x0, y, z1]], a, null); for (let x = x0; x <= x1; x += n) gridLine(ctx, cam, [x, y, z0], [x, y, z1], shade(a, -0.12)); for (let z = z0; z <= z1; z += n) gridLine(ctx, cam, [x0, y, z], [x1, y, z], shade(a, -0.12)); }),
    box: (x, y, z, w, h, d, color, o = {}) => S.add([x, y + h / 2, z], (c, cam) => drawBox(c, cam, x, y, z, w, h, d, color, o), o.bias || 0),
    bgBox: (x, y, z, w, h, d, color, o = {}) => S.bg((c, cam) => drawBox(c, cam, x, y, z, w, h, d, color, o)),
    cyl: (x, y, z, r, h, color, o = {}) => S.add([x, y + h / 2, z], (c, cam) => drawCyl(c, cam, x, y, z, r, h, color, o), o.bias || 0),
    bill: (x, y, z, fn, bias = 0) => S.add([x, y, z], (c, cam, t) => billboard(c, cam, [x, y, z], (cc, s) => fn(cc, t, s)), bias),
    bgBill: (x, y, z, fn) => S.bg((c, cam, t) => billboard(c, cam, [x, y, z], (cc, s) => fn(cc, t, s))),
    decal: (x, y, z, fn, bias = 0) => S.add([x, y, z], (c, cam, t) => cam.depth([x, y, z]) > 5 && groundDecal(c, cam, [x, y, z], (cc) => fn(cc, t)), bias),
    bgDecal: (x, y, z, fn) => S.bg((c, cam, t) => groundDecal(c, cam, [x, y, z], (cc) => fn(cc, t))),
  };
  return b;
}
function gridLine(ctx, cam, a, b, col) { const p = projPoly(cam, [a, b, b]); if (p.length < 2) return; ctx.beginPath(); ctx.moveTo(p[0][0], p[0][1]); ctx.lineTo(p[1][0], p[1][1]); ctx.strokeStyle = col; ctx.lineWidth = lineW(cam, a, 0.5); ctx.stroke(); }
const O = (ctx, fill, path, lw = 0.08) => { path(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } ctx.strokeStyle = INK; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); };
const RR = (ctx, x, y, w, h, r) => () => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
const C = (ctx, x, y, r) => () => { ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); };

// ------------------------------------------------------------------ skies --
function daySky(S, top = '#8fd3ff', bot = '#d8f1ff') {
  S.screenBg = (ctx) => { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.fillStyle = 'rgba(255,255,255,0.85)'; for (const [x, y, s] of [[180, 260, 1], [820, 420, 1.3], [520, 150, 0.8]]) { ctx.beginPath(); ctx.ellipse(x, y, 110 * s, 42 * s, 0, 0, 7); ctx.ellipse(x - 60 * s, y + 10, 70 * s, 34 * s, 0, 0, 7); ctx.ellipse(x + 70 * s, y + 8, 80 * s, 36 * s, 0, 0, 7); ctx.fill(); } };
}
function nightSky(S, o = {}) {
  const r = rng('ns' + (o.seed || 1)); const stars = Array.from({ length: o.n || 160 }, () => [r() * W, r() * H * (o.h || 0.75), r() < 0.1 ? 4 : 2.2, r() * 6]);
  const streaks = Array.from({ length: o.shooting || 0 }, () => ({ x: r.range(-100, W), y: r.range(0, H * 0.45), ph: r(), sp: r.range(0.45, 0.8) }));
  S.screenBg = (ctx, t) => {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, o.top || '#0e1846'); g.addColorStop(0.65, o.mid || '#2a2f7a'); g.addColorStop(1, o.bottom || '#5a3f9a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    for (const [x, y, s, ph] of stars) { ctx.fillStyle = `rgba(255,250,225,${0.55 + 0.45 * Math.sin(t * 3 + ph)})`; ctx.fillRect(x, y, s, s); }
    if (o.moon !== false) { const mx = (o.moonX ?? 0.75) * W, my = (o.moonY ?? 0.1) * H; ctx.fillStyle = 'rgba(255,250,220,0.15)'; ctx.beginPath(); ctx.arc(mx, my, 95, 0, 7); ctx.fill(); ctx.fillStyle = '#fff6cf'; ctx.beginPath(); ctx.arc(mx, my, 58, 0, 7); ctx.fill(); ctx.fillStyle = o.top || '#0e1846'; ctx.beginPath(); ctx.arc(mx + 26, my - 14, 50, 0, 7); ctx.fill(); }
    for (const s of streaks) { const k = (t * s.sp + s.ph) % 1; const x = s.x + k * 520, y = s.y + k * 330; const a = Math.sin(Math.min(1, k * 1.3) * Math.PI); const gr = ctx.createLinearGradient(x - 190, y - 120, x, y); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, `rgba(255,250,215,${a})`); ctx.strokeStyle = gr; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - 190, y - 120); ctx.lineTo(x, y); ctx.stroke(); ctx.fillStyle = `rgba(255,255,240,${a})`; ctx.beginPath(); ctx.arc(x, y, 6, 0, 7); ctx.fill(); }
  };
}
function skyCanvas(key, night, o = {}) {
  return tex('sky' + key + night, 400, 400, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); if (night) { gr.addColorStop(0, '#0e1846'); gr.addColorStop(1, '#3b3f8f'); } else { gr.addColorStop(0, '#8fd3ff'); gr.addColorStop(1, '#d8f1ff'); }
    g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rng(key);
    if (night) { for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(255,250,225,${r.range(0.4, 1)})`; g.fillRect(r() * w, r() * h * 0.75, 2.5, 2.5); } g.fillStyle = '#fff6cf'; g.beginPath(); g.arc(w * 0.3, h * 0.25, 28, 0, 7); g.fill(); g.fillStyle = '#0e1846'; g.beginPath(); g.arc(w * 0.3 + 13, h * 0.25 - 7, 24, 0, 7); g.fill();
      if (o.city !== false) for (let i = 0; i < 8; i++) { const bh = 70 + (i * 37 % 5) * 22; g.fillStyle = '#1c2456'; g.fillRect(i * 52, h - bh, 48, bh); g.fillStyle = '#ffd27a'; for (let k = 0; k < 4; k++) if ((i + k) % 2) g.fillRect(i * 52 + 10 + (k % 2) * 18, h - bh + 14 + Math.floor(k / 2) * 26, 10, 12); } }
    else { g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(110, 110, 70, 26, 0, 0, 7); g.ellipse(290, 170, 60, 22, 0, 0, 7); g.fill(); g.fillStyle = '#9fd67a'; g.beginPath(); g.ellipse(90, h + 30, 200, 110, 0, 0, 7); g.ellipse(330, h + 40, 200, 120, 0, 0, 7); g.fill(); g.fillStyle = '#6ab85a'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(60 + i * 100, h - 70, 30, 0, 7); g.fill(); } }
  });
}
function windowFrame(b, x, y, z, w, h, night, o = {}) {
  const fm = o.frame || '#ffffff';
  b.wallTex(x, y - h / 2, z + 0.02, w, h, skyCanvas('w' + (o.seed || 0), night, o), null);
  const T = 0.5;
  b.poly([[x - w / 2 - T, y + h / 2 + T, z + 0.05], [x + w / 2 + T, y + h / 2 + T, z + 0.05], [x + w / 2 + T, y + h / 2, z + 0.05], [x - w / 2 - T, y + h / 2, z + 0.05]], fm);
  b.poly([[x - w / 2 - T, y - h / 2, z + 0.05], [x + w / 2 + T, y - h / 2, z + 0.05], [x + w / 2 + T, y - h / 2 - T, z + 0.05], [x - w / 2 - T, y - h / 2 - T, z + 0.05]], fm);
  b.poly([[x - w / 2 - T, y + h / 2, z + 0.05], [x - w / 2, y + h / 2, z + 0.05], [x - w / 2, y - h / 2, z + 0.05], [x - w / 2 - T, y - h / 2, z + 0.05]], fm);
  b.poly([[x + w / 2, y + h / 2, z + 0.05], [x + w / 2 + T, y + h / 2, z + 0.05], [x + w / 2 + T, y - h / 2, z + 0.05], [x + w / 2, y - h / 2, z + 0.05]], fm);
  if (o.cross !== false) { b.poly([[x - 0.12, y + h / 2, z + 0.06], [x + 0.12, y + h / 2, z + 0.06], [x + 0.12, y - h / 2, z + 0.06], [x - 0.12, y - h / 2, z + 0.06]], fm); b.poly([[x - w / 2, y + 0.12, z + 0.06], [x + w / 2, y + 0.12, z + 0.06], [x + w / 2, y - 0.12, z + 0.06], [x - w / 2, y - 0.12, z + 0.06]], fm); }
  if (o.curtains) for (const sx of [-1, 1]) b.poly([[x + sx * (w / 2 + 0.3), y + h / 2 + 0.6, z + 0.15], [x + sx * (w / 2 - 1.4), y + h / 2 + 0.6, z + 0.15], [x + sx * (w / 2 - 0.9), y - h / 2 - 0.8, z + 0.15], [x + sx * (w / 2 + 0.6), y - h / 2 - 0.8, z + 0.15]], o.curtains);
}

// frontal room: floor (extends towards the camera), back wall at z=-D, side walls
function room(b, o) {
  const Wd = o.W || 34, D = o.D || 9, Hh = o.H || 15, Fz = 40;
  const wall = o.wallColor || '#f3e1c8';
  if (o.floor === 'check') b.checker(-Wd / 2, Wd / 2, -D, Fz, o.tile || 2.4, o.fa, o.fb);
  else if (o.floor === 'tiles') b.grid(-Wd / 2, Wd / 2, -D, Fz, o.tile || 2.4, o.fa);
  else b.planks(-Wd / 2, Wd / 2, -D, Fz, 1.4, o.fa || '#d6b384');
  for (const sx of [-1, 1]) b.poly([[sx * Wd / 2, Hh, -D], [sx * Wd / 2, Hh, Fz], [sx * Wd / 2, 0, Fz], [sx * Wd / 2, 0, -D]], shade(wall, -0.08), null);
  b.wall(-Wd / 2, Wd / 2, 0, Hh, -D, wall, null);
  if (o.wallPattern) b.bg((ctx, cam) => { const pts = projPoly(cam, [[-Wd / 2, Hh, -D], [Wd / 2, Hh, -D], [Wd / 2, 0, -D], [-Wd / 2, 0, -D]]); if (pts.length < 3) return; ctx.save(); polyPath(ctx, pts); ctx.clip(); o.wallPattern(ctx, cam); ctx.restore(); });
  if (o.wainscot) { b.wall(-Wd / 2, Wd / 2, 0, o.wainscotH || 4, -D + 0.02, o.wainscot, null); b.wall(-Wd / 2, Wd / 2, (o.wainscotH || 4) - 0.25, o.wainscotH || 4, -D + 0.04, shade(o.wainscot, -0.15), null); }
  b.wall(-Wd / 2, Wd / 2, 0, 0.45, -D + 0.06, o.skirting || '#ffffff');
  b.poly([[-Wd / 2, 0, -D + 0.07], [Wd / 2, 0, -D + 0.07], [Wd / 2, 0.02, -D + 0.07], [-Wd / 2, 0.02, -D + 0.07]], INK);
}
// wall-mounted decorations (bg, flat on the back wall)
const shelf = (b, x, y, z, w, n, r) => { b.wall(x - w / 2, x + w / 2, y, y + 0.28, z + 0.1, '#9b6a3c'); for (let i = 0; i < n; i++) { const bw = r.range(0.35, 0.6), bh = r.range(1, 1.5); const bx = x - w / 2 + 0.4 + i * (w - 0.8) / n; b.wall(bx, bx + bw, y + 0.28, y + 0.28 + bh, z + 0.12, r.pick(['#e2553a', '#3d8f6a', '#f2c14e', '#5b7fc7', '#b07cc6', '#f08a5d'])); } };
const clock = (b, x, y, z) => b.bgBill(x, y, z + 0.1, (c) => { O(c, '#ffffff', C(c, 0, 0, 0.95), 0.12); c.strokeStyle = INK; c.lineWidth = 0.1; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -0.6); c.moveTo(0, 0); c.lineTo(0.42, 0.1); c.stroke(); });
const frameArt = (b, x, y, z, w, h, col) => { b.wall(x - w / 2 - 0.25, x + w / 2 + 0.25, y - 0.25, y + h + 0.25, z + 0.1, '#c89b5a'); b.wall(x - w / 2, x + w / 2, y, y + h, z + 0.12, col); b.wall(x - w * 0.2, x + w * 0.2, y, y + h * 0.4, z + 0.13, shade(col, -0.3), null); };
function bunting(b, x0, x1, y, z, n = 14, sag = 1.2) {
  b.bg((ctx, cam) => { for (let i = 0; i <= n; i++) { const t = i / n, x = lerp(x0, x1, t), yy = y - Math.sin(t * Math.PI) * sag; fillPoly(ctx, cam, [[x - 0.55, yy, z], [x + 0.55, yy, z], [x, yy - 1.3, z]], PASTEL[i % 7]); } const p = Array.from({ length: 21 }, (_, k) => { const t = k / 20; return cam.proj([lerp(x0, x1, t), y - Math.sin(t * Math.PI) * sag, z]); }); ctx.beginPath(); p.forEach(([px, py], k) => k ? ctx.lineTo(px, py) : ctx.moveTo(px, py)); ctx.strokeStyle = INK; ctx.lineWidth = lineW(cam, [x0, y, z], 0.5); ctx.stroke(); });
}
function stringLights(b, x0, x1, y, z, n = 16, sag = 1.2, bgLayer = true) {
  const draw = (ctx, cam, t) => { const p = Array.from({ length: 31 }, (_, k) => { const tt = k / 30; return cam.proj([lerp(x0, x1, tt), y - Math.sin(tt * Math.PI) * sag, z]); }); if (p[0][2] < 0.3 && p[30][2] < 0.3) return; ctx.beginPath(); p.forEach(([px, py], k) => k ? ctx.lineTo(px, py) : ctx.moveTo(px, py)); ctx.strokeStyle = '#2b2440'; ctx.lineWidth = lineW(cam, [x0, y, z], 0.5); ctx.stroke(); for (let i = 0; i <= n; i++) { const tt = i / n; const P = [lerp(x0, x1, tt), y - Math.sin(tt * Math.PI) * sag - 0.2, z]; const [sx, sy, sz] = cam.proj(P); if (sz < 0.3) continue; const s = cam.scale(sz); const tw = 0.8 + 0.2 * Math.sin(t * 4 + i); ctx.fillStyle = `rgba(255,220,120,${0.25 * tw})`; ctx.beginPath(); ctx.arc(sx, sy, 0.7 * s, 0, 7); ctx.fill(); ctx.fillStyle = ['#fff2b8', '#ffd0e0', '#d0f0ff'][i % 3]; ctx.beginPath(); ctx.arc(sx, sy, 0.28 * s, 0, 7); ctx.fill(); } };
  if (bgLayer) b.bg(draw); else b.S.add([(x0 + x1) / 2, y, z], draw);
}
function tree(b, x, z, s = 1, bgLayer = false) {
  const fn = (c) => { c.scale(s, s); O(c, '#8a5a34', RR(c, -0.5, -4, 1, 4, 0.2)); for (const [dx, dy, r] of [[-1.6, -5.5, 2.2], [1.6, -5.6, 2.2], [0, -7.2, 2.6], [0, -5.2, 2.3]]) O(c, '#6fbf5a', C(c, dx, dy, r), 0.12); c.fillStyle = '#8fd16a'; c.beginPath(); c.arc(-0.8, -7.6, 1.0, 0, 7); c.fill(); };
  if (bgLayer) b.bgBill(x, 0, z, fn); else b.bill(x, 0, z, fn);
}
function facade(b, x, z, o = {}) {
  const w = o.w || 16, h = o.h || 12, d = 8, zf = z + d / 2;
  b.bgBox(x, 0, z, w, h, d, o.color || '#f1e2bd');
  b.poly([[x - w / 2 - 0.8, h, zf + 0.3], [x + w / 2 + 0.8, h, zf + 0.3], [x, h + 5, zf - 1]], o.roof || '#c9553d');
  for (const [wx, wy] of [[-w / 4, h * 0.6], [w / 4, h * 0.6], [w / 4, h * 0.12]]) { b.wall(x + wx - 1.3, x + wx + 1.3, wy, wy + 3, zf + 0.02, o.night ? '#ffd27a' : '#a9d8f5'); for (const sx of [-1, 1]) b.wall(x + wx + sx * 1.9 - 0.55, x + wx + sx * 1.9 + 0.55, wy, wy + 3.1, zf + 0.04, o.shutter || '#4a9bd9'); b.wall(x + wx - 1.8, x + wx + 1.8, wy - 0.35, wy, zf + 0.05, '#ffffff'); }
  b.wall(x - w / 4 - 1.3, x - w / 4 + 1.3, 0, 5.2, zf + 0.03, o.door || '#7a4b2a');
}
// ------------------------------------------------------------------ furniture (scene layer) --
export function table(b, x, z, w, d, o = {}) {
  const h = o.h ?? 3.2;
  const cloth = { check: ['#ffffff', '#e8433a'], stripe: ['#ffffff', '#6aa9e8'], green: ['#f4f1e8', '#9fc9a8'] }[o.cloth];
  const top = cloth ? cloth[1] : (o.color || '#a5713f');
  b.S.add([x, h, z], (ctx, cam) => {
    if (!cloth) for (const [sx, sz] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) drawBox(ctx, cam, x + sx * (w / 2 - 0.4), 0, z + sz * (d / 2 - 0.4), 0.35, h - 0.3, 0.35, shade(top, -0.25));
    if (cloth) {
      drawBox(ctx, cam, x, h * 0.4, z, w + 0.1, h * 0.6, d + 0.1, cloth[0], { stroke: INK });
      const pts = [[x - w / 2 - 0.05, h, z + d / 2 + 0.05], [x + w / 2 + 0.05, h, z + d / 2 + 0.05], [x + w / 2 + 0.05, h * 0.4, z + d / 2 + 0.05], [x - w / 2 - 0.05, h * 0.4, z + d / 2 + 0.05]];
      const img = tex('cloth' + o.cloth + w, 512, 160, (g, ww, hh) => { g.fillStyle = cloth[0]; g.fillRect(0, 0, ww, hh); g.fillStyle = cloth[1]; const n = Math.round(w / (o.cloth === 'stripe' ? 0.9 : 0.8)); const s = ww / n; for (let i = 0; i < n; i++) { if (o.cloth === 'stripe') { if (i % 2) g.fillRect(i * s, 0, s, hh); } else for (let j = 0; j < 4; j++) if ((i + j) % 2) g.fillRect(i * s, j * hh / 4, s, hh / 4); } });
      texQuad(ctx, cam, pts, img);
      const tp = [[x - w / 2 - 0.05, h, z - d / 2], [x + w / 2 + 0.05, h, z - d / 2], [x + w / 2 + 0.05, h, z + d / 2 + 0.05], [x - w / 2 - 0.05, h, z + d / 2 + 0.05]];
      if (cam.p[1] > h) fillPoly(ctx, cam, tp, shade(cloth[0], -0.03));
    } else drawBox(ctx, cam, x, h - 0.35, z, w, 0.35, d, top);
  }, o.bias || 0);
}
export function chair(b, x, z, ry = 0, c = '#d9b27c') {
  const bz = z - Math.cos(ry) * 0.9, bx = x - Math.sin(ry) * 0.9;
  b.S.add([x, 1, z], (ctx, cam) => { for (const [sx, sz] of [[-0.8, -0.8], [0.8, -0.8], [-0.8, 0.8], [0.8, 0.8]]) drawBox(ctx, cam, x + sx, 0, z + sz, 0.25, 2, 0.25, shade(c, -0.2)); drawBox(ctx, cam, x, 2, z, 2, 0.3, 2, c); drawBox(ctx, cam, bx, 2.2, bz, Math.abs(Math.cos(ry)) > 0.5 ? 2 : 0.3, 2.6, Math.abs(Math.cos(ry)) > 0.5 ? 0.3 : 2, c); });
}
export function cake(b, x, y, z, o = {}) {
  const s = o.s || 1, col = o.color || '#6b3e26', ic = o.icing || shade(col, 0.25), n = o.candles ?? 6;
  b.S.add([x, y + 1, z], (ctx, cam, t) => {
    drawCyl(ctx, cam, x, y, z, 1.75 * s, 0.15 * s, '#ffffff');
    drawCyl(ctx, cam, x, y + 0.15 * s, z, 1.45 * s, 1.0 * s, col);
    drawCyl(ctx, cam, x, y + 1.15 * s, z, 1.5 * s, 0.22 * s, ic);
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const p = cam.proj([x + Math.cos(a) * 1.45 * s, y + 1.3 * s, z + Math.sin(a) * 1.45 * s]); if (Math.sin(a) < -0.2) continue; ctx.fillStyle = o.dots || '#ffffff'; ctx.beginPath(); ctx.arc(p[0], p[1], 0.17 * s * cam.scale(p[2]), 0, 7); ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lineW(cam, [x, y, z], 0.4); ctx.stroke(); }
    if (o.text) { const [sx, sy, sz] = cam.proj([x, y + 0.55 * s, z + 1.45 * s]); const sc = cam.scale(sz); ctx.save(); ctx.translate(sx, sy); ctx.fillStyle = '#c2185b'; ctx.textAlign = 'center'; const ls = o.text.split('|'); ctx.font = `800 ${0.42 * s * sc}px ${FONT}`; ctx.fillText(ls[0], 0, 0); if (ls[1]) { ctx.font = `700 ${0.16 * s * sc}px ${FONT}`; ctx.fillText(ls[1], 0, 0.3 * s * sc); } ctx.restore(); }
    const cand = []; for (let i = 0; i < n; i++) { const a = i / Math.max(1, n) * Math.PI * 2 + 0.3, rr = n > 1 ? 0.85 * s : 0; cand.push([i, a, rr]); }
    cand.sort((A, B) => Math.sin(A[1]) - Math.sin(B[1]));
    for (const [i, a, rr] of cand) {
      const cx = x + Math.cos(a) * rr, cz = z + Math.sin(a) * rr; const b0 = cam.proj([cx, y + 1.37 * s, cz]), b1 = cam.proj([cx, y + 2.05 * s, cz]); const w = 0.15 * s * cam.scale(b0[2]);
      ctx.fillStyle = PASTEL[i % 7]; ctx.strokeStyle = INK; ctx.lineWidth = Math.max(1, w * 0.25); ctx.beginPath(); ctx.rect(b1[0] - w / 2, b1[1], w, b0[1] - b1[1]); ctx.fill(); ctx.stroke();
      const lit = o.lit === undefined ? true : (Array.isArray(o.lit) ? o.lit.includes(i) : o.lit);
      if (lit) { const fl = 1 + 0.15 * Math.sin(t * 20 + i); ctx.fillStyle = 'rgba(255,200,60,0.35)'; ctx.beginPath(); ctx.arc(b1[0], b1[1] - w * 1.2, w * 1.9, 0, 7); ctx.fill(); ctx.fillStyle = '#ffcc33'; ctx.beginPath(); ctx.ellipse(b1[0], b1[1] - w * 1.0, w * 0.55, w * 1.0 * fl, 0, 0, 7); ctx.fill(); ctx.fillStyle = '#fff3b0'; ctx.beginPath(); ctx.ellipse(b1[0], b1[1] - w * 0.8, w * 0.25, w * 0.45, 0, 0, 7); ctx.fill(); }
    }
  }, o.bias ?? -0.3);
}
function crib(b, x, z, o = {}) {
  const glass = 'rgba(225,242,255,0.45)';
  // back half (behind the baby)
  b.S.add([x, 2.5, z - 1.0], (ctx, cam) => { for (const sx of [-1.5, 1.5]) for (const sz of [-0.9, 0.9]) drawBox(ctx, cam, x + sx, 0.3, z + sz, 0.16, 1.0, 0.16, '#cfd4da'); for (const sx of [-1.5, 1.5]) for (const sz of [-0.9, 0.9]) drawBox(ctx, cam, x + sx, 0, z + sz, 0.4, 0.3, 0.4, '#555'); drawBox(ctx, cam, x, 1.0, z, 3.4, 0.25, 2.2, '#cfd4da'); drawBox(ctx, cam, x, 1.25, z, 3.4, 0.5, 2.2, '#ffffff'); fillPoly(ctx, cam, [[x - 1.8, 4.5, z - 1.2], [x + 1.8, 4.5, z - 1.2], [x + 1.8, 1.4, z - 1.2], [x - 1.8, 1.4, z - 1.2]], glass); });
  // front half (glass + date card)
  b.S.add([x, 2.5, z + 1.25], (ctx, cam) => {
    fillPoly(ctx, cam, [[x - 1.8, 4.3, z + 1.2], [x + 1.8, 4.3, z + 1.2], [x + 1.8, 1.4, z + 1.2], [x - 1.8, 1.4, z + 1.2]], glass);
    for (const sx of [-1, 1]) fillPoly(ctx, cam, [[x + sx * 1.8, 4.3, z - 1.2], [x + sx * 1.8, 4.3, z + 1.2], [x + sx * 1.8, 1.4, z + 1.2], [x + sx * 1.8, 1.4, z - 1.2]], glass);
    drawBox(ctx, cam, x, 4.3, z, 3.7, 0.22, 2.5, '#ffffff');
    if (o.text) { const img = tex('date' + o.text, 300, 240, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 300, 240); c.fillStyle = '#e8433a'; c.fillRect(0, 0, 300, 52); c.fillStyle = '#ffffff'; c.beginPath(); c.arc(70, 26, 9, 0, 7); c.arc(230, 26, 9, 0, 7); c.fill(); c.fillStyle = '#2a2a2a'; c.textAlign = 'center'; const [a, bb] = o.text.split(' '); c.font = `800 120px ${FONT}`; c.fillText(a, 150, 175); c.font = `800 40px ${FONT}`; c.fillText((bb || '').toUpperCase(), 150, 225); }); texQuad(ctx, cam, [[x - 0.85, 2.85, z + 1.27], [x + 0.85, 2.85, z + 1.27], [x + 0.85, 1.5, z + 1.27], [x - 0.85, 1.5, z + 1.27]], img); }
  });
}
function sofa(b, x, z, c = '#3b5fb0', w = 8) {
  b.box(x, 0.4, z - 1.3, w, 3, 0.9, c); b.box(x, 0.4, z, w, 1.6, 3, shade(c, 0.05)); for (const sx of [-1, 1]) b.box(x + sx * (w / 2 - 0.45), 0.4, z, 0.9, 2.4, 3, shade(c, -0.08)); for (let i = 0; i < 2; i++) b.box(x - w / 4 + i * w / 2, 2.0, z - 0.6, w / 2 - 0.4, 0.4, 1.6, shade(c, 0.12), { bias: -0.05 });
}
function plant(b, x, z, s = 1, y = 0) { b.bill(x, y, z, (c) => { c.scale(s, s); O(c, '#d9774a', () => { c.beginPath(); c.moveTo(-0.7, -1.2); c.lineTo(0.7, -1.2); c.lineTo(0.55, 0); c.lineTo(-0.55, 0); c.closePath(); }); for (let i = 0; i < 5; i++) { c.save(); c.translate(0, -1.2); c.rotate((i - 2) * 0.35); O(c, '#4caf50', () => { c.beginPath(); c.ellipse(0, -0.95, 0.28, 0.95, 0, 0, 7); }); c.restore(); } }); }
function suitcase(b, x, z, o = {}) { const s = o.s || 1; b.bill(x, o.y || 0, z, (c, t) => { c.scale(s * 1.3, s * 1.3); drawHandProp(c, 'suitcase', -0.5, -2.4, t); }); }
function speaker(b, x, z, s = 1.3, y = 0, bgLayer = false) {
  const fn = (c, t) => { c.scale(s, s); const k = 1 + 0.05 * Math.max(0, Math.sin(t * 14)); O(c, '#26262c', RR(c, -1.1, -3.6, 2.2, 3.6, 0.2)); for (const [yy, rr] of [[-2.4, 0.75], [-0.95, 0.45]]) { O(c, '#4a4a55', C(c, 0, yy, rr * k)); c.fillStyle = '#222'; c.beginPath(); c.arc(0, yy, rr * 0.4, 0, 7); c.fill(); } };
  if (bgLayer) b.bgBill(x, y, z, fn); else b.bill(x, y, z, fn, -0.1);
}
function bbq(b, x, z, lit) { b.bill(x, 0, z, (c, t) => { c.strokeStyle = INK; c.lineWidth = 0.16; for (const dx of [-0.8, 0, 0.8]) { c.beginPath(); c.moveTo(dx * 0.4, -3); c.lineTo(dx, 0); c.stroke(); } O(c, '#2a2a2a', () => { c.beginPath(); c.ellipse(0, -3.3, 1.4, 0.9, 0, 0, Math.PI); c.closePath(); }); O(c, '#888', RR(c, -1.4, -3.45, 2.8, 0.18, 0.05)); if (lit) for (let i = 0; i < 3; i++) { c.fillStyle = `rgba(255,${150 + i * 30},60,${0.6 + 0.3 * Math.sin(t * 8 + i)})`; c.beginPath(); c.ellipse(-0.6 + i * 0.6, -3.7, 0.25, 0.35 + 0.1 * Math.sin(t * 9 + i), 0, 0, 7); c.fill(); } }); }
function ring(b, x, y, z, R = 1.1, col = '#ffd23f') { b.decal(x, y, z, (c) => { c.beginPath(); c.arc(0, 0, R, 0, 7); c.arc(0, 0, R * 0.45, 0, 7, true); c.fillStyle = col; c.fill(); c.strokeStyle = INK; c.lineWidth = 0.08; c.stroke(); c.fillStyle = '#fff'; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(0, 0, R, i * Math.PI / 2, i * Math.PI / 2 + 0.4); c.arc(0, 0, R * 0.45, i * Math.PI / 2 + 0.4, i * Math.PI / 2, true); c.fill(); } }); }
function ball(b, x, z, R = 0.6) { b.bill(x, 0, z, (c) => { c.save(); c.beginPath(); c.arc(0, -R, R, 0, 7); c.clip(); ['#e8433a', '#fff', '#3d7bd9', '#fff', '#ffd23f'].forEach((col, i) => { c.fillStyle = col; c.fillRect(-R + i * R * 0.4, -2 * R, R * 0.4, 2 * R); }); c.restore(); O(c, null, C(c, 0, -R, R)); }); }
function cooler(b, x, z) { b.box(x, 0, z, 2, 1.4, 1.3, '#e8433a'); b.box(x, 1.4, z, 2.05, 0.4, 1.35, '#ffffff'); }
function beachBag(b, x, z) { b.bill(x, 0, z, (c) => { O(c, '#ffffff', RR(c, -0.9, -1.6, 1.8, 1.6, 0.25)); c.fillStyle = '#3d7bd9'; for (let i = 0; i < 3; i++) c.fillRect(-0.85, -1.4 + i * 0.5, 1.7, 0.22); O(c, null, RR(c, -0.9, -1.6, 1.8, 1.6, 0.25)); c.beginPath(); c.arc(0, -1.6, 0.5, Math.PI, 0); c.lineWidth = 0.12; c.stroke(); }); }
function bike(b, x, y, z, col = '#2b5fd0') { b.bill(x, y, z, (c) => { c.strokeStyle = INK; c.lineWidth = 0.14; for (const sx of [-1.3, 1.3]) { c.beginPath(); c.arc(sx, -0.85, 0.85, 0, 7); c.stroke(); } c.strokeStyle = col; c.lineWidth = 0.18; c.beginPath(); c.moveTo(-1.3, -0.85); c.lineTo(-0.2, -1.8); c.lineTo(1.0, -1.8); c.lineTo(1.3, -0.85); c.moveTo(-0.2, -1.8); c.lineTo(0.2, -0.85); c.lineTo(-1.3, -0.85); c.stroke(); }); }
function familyCar(b, x, z, ry, o = {}) {
  const col = o.color || '#3f6fb5';
  b.S.add([x, 2, z], (ctx, cam) => {
    drawBox(ctx, cam, x, 0.7, z, 4.2, 2.0, 8.6, col); drawBox(ctx, cam, x, 2.7, z + 0.4, 3.8, 1.8, 4.6, shade(col, 0.05));
    for (const sz of [-1, 1]) fillPoly(ctx, cam, [[x - 1.92, 4.3, z + 0.4 + sz * 1.0], [x - 1.92, 4.3, z + 0.4 + sz * 2.0], [x - 1.92, 3.0, z + 0.4 + sz * 2.0], [x - 1.92, 3.0, z + 0.4 + sz * 1.0]], '#bfe6ff');
    fillPoly(ctx, cam, [[x - 1.7, 4.3, z + 2.71], [x + 1.7, 4.3, z + 2.71], [x + 1.7, 3.0, z + 2.71], [x - 1.7, 3.0, z + 2.71]], '#bfe6ff');
    for (const [sx, sz] of [[-2.15, -2.8], [-2.15, 2.8], [2.15, -2.8], [2.15, 2.8]]) drawCyl(ctx, cam, x + sx, 0, z + sz, 0.85, 0.01, '#222');
    for (const sz of [-2.8, 2.8]) { const p = cam.proj([x - 2.2, 0.85, z + sz]); const s = cam.scale(p[2]); ctx.fillStyle = '#222'; ctx.beginPath(); ctx.arc(p[0], p[1], 0.85 * s, 0, 7); ctx.fill(); ctx.fillStyle = '#ccc'; ctx.beginPath(); ctx.arc(p[0], p[1], 0.35 * s, 0, 7); ctx.fill(); }
    fillPoly(ctx, cam, [[x - 1.7, 1.5, z + 4.31], [x - 1.1, 1.5, z + 4.31], [x - 1.1, 1.0, z + 4.31], [x - 1.7, 1.0, z + 4.31]], '#ffe9a0'); fillPoly(ctx, cam, [[x + 1.1, 1.5, z + 4.31], [x + 1.7, 1.5, z + 4.31], [x + 1.7, 1.0, z + 4.31], [x + 1.1, 1.0, z + 4.31]], '#ffe9a0');
    if (o.roof !== false) drawBox(ctx, cam, x, 4.5, z - 0.3, 3.4, 1.0, 4.8, '#2b2b2b');
    if (o.open !== false) { drawBox(ctx, cam, x, 2.7, z - 4.4, 1.6, 1.6, 0.9, '#3fbf5f'); drawBox(ctx, cam, x + 1.2, 2.7, z - 4.2, 1.0, 1.4, 0.9, '#f0a03c'); }
  });
}
function caddie(b, x, z, ry = 0, items = 6) {
  const r = rng('cad' + x + z);
  b.S.add([x, 2, z], (ctx, cam) => {
    const along = Math.abs(Math.sin(ry)) > 0.5; const w = along ? 4.4 : 3.2, d = along ? 3.2 : 4.4;
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) drawCyl(ctx, cam, x + sx * (w / 2 - 0.3), 0, z + sz * (d / 2 - 0.3), 0.3, 0.6, '#444');
    drawBox(ctx, cam, x, 0.6, z, w * 0.9, 0.15, d * 0.9, '#9aa3ad');
    for (let i = 0; i < items; i++) drawBox(ctx, cam, x + r.range(-w / 3, w / 3), 1.5, z + r.range(-d / 3, d / 3), r.range(0.8, 1.3), r.range(0.8, 1.8), r.range(0.6, 1.0), PASTEL[i % 7]);
    const cage = 'rgba(200,210,220,0.45)'; const y0 = 1.4, y1 = 3.8;
    fillPoly(ctx, cam, [[x - w / 2, y1, z + d / 2], [x + w / 2, y1, z + d / 2], [x + w / 2, y0, z + d / 2], [x - w / 2, y0, z + d / 2]], cage);
    for (const sx of [-1, 1]) fillPoly(ctx, cam, [[x + sx * w / 2, y1, z - d / 2], [x + sx * w / 2, y1, z + d / 2], [x + sx * w / 2, y0, z + d / 2], [x + sx * w / 2, y0, z - d / 2]], cage);
    drawBox(ctx, cam, x, y1, z, w, 0.12, d, '#b8c0c9', { top: 'rgba(0,0,0,0)' });
  }, -0.2);
}
function crowd(b, wp) {
  const n = wp.n || 120, [x0, z0, x1, z1] = wp.area || [-16, 6, 16, 14]; const r = rng('crowd' + x0 + z0 + n);
  const people = Array.from({ length: n }, (_, i) => ({ x: r.range(x0, x1), z: r.range(z0, z1), ph: r() * 6, seed: 'p' + i + x0 + z0, s: r.range(0.92, 1.12) }));
  for (const p of people) b.S.add([p.x, (wp.y || 0) + 2, p.z], (cc, cam, t) => cam.depth([p.x, 2, p.z]) > 9 && billboard(cc, cam, [p.x, wp.y || 0, p.z], (c) => { c.scale(p.s, p.s); drawCrowdPerson(c, rng(p.seed), t, p.ph, wp.cheer !== false); }));
}

// ------------------------------------------------------------------ sets --
const SETS = {};
SETS.maternite = (b, night, o) => {
  room(b, { W: 30, D: 6, H: 15, wallColor: o.wall || '#f6d2b2', wainscot: '#9fb2c6', wainscotH: 4.2, floor: 'check', fa: '#c79a72', fb: '#b8895f', tile: 2 });
  windowFrame(b, -3, 10.5, -5.85, 8, 6.5, !o.day, { curtains: '#ffe3c2' });
  b.bgBill(-6.4, 7.0, -5.3, (c) => { O(c, '#ffffff', RR(c, -0.8, -0.25, 1.6, 0.25, 0.05)); O(c, '#9aa7b6', RR(c, -0.5, -1.15, 1.0, 0.9, 0.2)); c.strokeStyle = '#9b7fd6'; c.lineWidth = 0.1; for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(-0.2 + i * 0.07, -1.1); c.lineTo(-0.6 + i * 0.13, -2.6); c.stroke(); } });
  b.box(-13, 0.8, -1, 8, 2.6, 6, '#e9e9ee'); b.box(-13, 3.4, -1, 8, 1, 6, '#ffffff'); b.box(-9, 2.2, -1, 0.4, 2, 6, '#c9c9d1');
  b.bill(7.5, 0, -3.5, (c, t) => { O(c, '#e0e0e0', RR(c, -1.2, -0.3, 2.4, 0.3, 0.1)); O(c, '#e0e0e0', RR(c, -0.12, -5.4, 0.24, 5.2, 0.1)); O(c, '#eef6ff', C(c, 0, -6.4, 1.6), 0.12); c.save(); c.translate(0, -6.4); c.rotate(t * 8); for (let i = 0; i < 3; i++) { c.rotate(2.1); O(c, '#bfe3ff', () => { c.beginPath(); c.ellipse(0, -0.75, 0.3, 0.7, 0, 0, 7); }, 0.06); } c.restore(); });
  b.wall(9.2, 13.8, 0, 9.5, -5.75, '#f2e6d2'); b.wall(9.5, 13.5, 0, 9.0, -5.7, '#e7d6bc');
  if (o.crib !== false) crib(b, o.cribX ?? -1.5, o.cribZ ?? 1.4, { text: o.date || '12 août' });
  if (o.calendar) b.wallTex(-11, 10.2, -5.6, 3, 2.6, tex('wd' + o.calendar, 256, 220, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 256, 220); c.fillStyle = '#5aa0d8'; c.fillRect(0, 0, 256, 40); c.fillStyle = '#333'; c.textAlign = 'center'; const [a, bb] = o.calendar.split(' '); c.font = `800 100px ${FONT}`; c.fillText(a, 128, 150); c.font = `700 36px ${FONT}`; c.fillText((bb || '').toUpperCase(), 128, 200); }));
};
SETS.fenetre_nuit = (b, night, o) => {
  nightSky(b.S, { seed: 3, shooting: o.stars ?? 5, moonX: 0.3, moonY: 0.18, n: 220, h: 0.8 });
  for (let i = 0; i < 9; i++) { const x = -18 + i * 4.6, h = 4 + (i * 37 % 5); b.wall(x - 2.1, x + 2.1, 2, 2 + h, -30, '#18224f', null); for (let k = 0; k < 3; k++) if ((i + k) % 2) b.wall(x - 1 + k - 0.3, x - 1 + k + 0.3, 2 + h * 0.5, 2.6 + h * 0.5, -29.9, '#ffd27a', null); }
  const wc = '#eadfcd';
  b.wall(-15, 15, 0, 6, -6.3, wc, null); b.wall(-15, 15, 20, 26, -6.3, wc, null); b.wall(-15, -8, 6, 20, -6.3, wc, null); b.wall(8, 15, 6, 20, -6.3, wc, null);
  b.floor(-15, 15, -6.3, 30, '#cbb89e');
  const fm = '#f6f2ea', x = 0, y = 13, w = 16, h = 14, z = -6.1, T = 0.6;
  b.wall(x - w / 2 - T, x + w / 2 + T, y + h / 2, y + h / 2 + T, z, fm); b.wall(x - w / 2 - T, x + w / 2 + T, y - h / 2 - T, y - h / 2, z, fm); b.wall(x - w / 2 - T, x - w / 2, y - h / 2, y + h / 2, z, fm); b.wall(x + w / 2, x + w / 2 + T, y - h / 2, y + h / 2, z, fm); b.wall(-0.15, 0.15, y - h / 2, y + h / 2, z + 0.05, fm); b.wall(x - w / 2, x + w / 2, y - 0.15, y + 0.15, z + 0.05, fm);
  for (let i = 0; i < 10; i++) b.wall(-4.8 + i, -4.2 + i, 1.4, 4.4, -5.4, '#f2f2f2');
  b.wallTex(2, 2.4, -4.95, 4, 2.2, tex('towel', 120, 80, (g) => { g.fillStyle = '#fff'; g.fillRect(0, 0, 120, 80); g.fillStyle = '#3d7bd9'; for (let i = 0; i < 4; i++) g.fillRect(0, i * 20, 120, 10); }));
};
SETS.ciel_etoiles = (b, night, o) => {
  nightSky(b.S, { seed: 5, shooting: o.stars ?? 12, moonX: o.moonX ?? 0.75, moonY: 0.12, n: 240, moon: o.moon, h: 0.7 });
  b.floor(-150, 150, -100, 100, '#2a2f4a');
  const cols = ['#e9c9a0', '#d9a77c', '#f1dcbb', '#c98e68'];
  for (const k of [1, 0]) for (let i = k; i < 9; i += 2) { const x = -40 + i * 10, h = 8 + (i * 31 % 5), z = -24 - (i % 2) * 6; b.bgBox(x, 0, z, 9, h, 8, cols[i % 4]); b.poly([[x - 5.5, h, z + 4], [x + 5.5, h, z + 4], [x, h + 3.2, z + 1]], '#3a3f5c'); for (const wx of [-2.2, 2.2]) b.wall(x + wx - 0.9, x + wx + 0.9, h * 0.45, h * 0.45 + 2.2, z + 4.05, (i + wx > 0) ? '#ffd27a' : '#2b3560'); }
  for (let k = 0; k < 3; k++) stringLights(b, -40, 40, 12 - k, -12 - k * 6, 26, 1.6);
  if (o.terrace) { b.planks(-20, 20, -11, 19, 1.4, '#a57a50'); bbq(b, o.bbqX ?? 0, -3, true); }
};
SETS.terrasse_top = (b, night, o) => {
  b.S.screenBg = (ctx) => { ctx.fillStyle = '#6e4a2e'; ctx.fillRect(0, 0, W, H); };
  b.planks(-30, 30, -30, 30, 1.2, '#b58556');
  for (const [x, c] of (o.towels || [[0, '#3d7bd9']])) b.bgDecal(x, 0.01, 0.6, (g) => { g.fillStyle = '#fffaf0'; g.fillRect(-2.1, -4.5, 4.2, 9); g.fillStyle = c; for (let i = 0; i < 4; i++) g.fillRect(-2.1 + 0.45 + i * 1.0, -4.5, 0.5, 9); g.strokeStyle = INK; g.lineWidth = 0.08; g.strokeRect(-2.1, -4.5, 4.2, 9); });
  for (let i = 0; i < 4; i++) b.bgDecal(-5 + i * 3.2, 0.02, -6.8, (g) => { O(g, '#ffffff', C(g, 0, 0, 0.9)); O(g, '#f2c14e', C(g, 0, 0, 0.55)); });
  b.S.post.push((ctx) => { const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.75); g.addColorStop(0, 'rgba(10,10,40,0)'); g.addColorStop(1, 'rgba(10,10,40,0.45)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); });
};
SETS.maison_depart = (b, night, o) => {
  daySky(b.S);
  b.floor(-120, 120, -80, 80, '#e3d6bd');
  b.floor(-120, 120, -80, -9, '#9fd67a');
  tree(b, -10, -30, 1.4, true); facade(b, -18, -20, { w: 14, h: 10, color: '#efc9a7', roof: '#b84c33', shutter: '#e0a33a', night });
  facade(b, 6, -16, { w: 18, h: 13, color: '#f1e2bd', roof: '#cf5a3c', shutter: '#5aa0d8', night });
  tree(b, -28, -14, 1.2, true); tree(b, 20, -14, 1.1, true);
  b.bg((ctx, cam) => { for (let i = -30; i < 30; i += 2) fillPoly(ctx, cam, [[i - 0.15, 2.6, -9], [i + 0.15, 2.6, -9], [i + 0.15, 0, -9], [i - 0.15, 0, -9]], '#ffffff'); fillPoly(ctx, cam, [[-30, 2.3, -8.95], [30, 2.3, -8.95], [30, 2.0, -8.95], [-30, 2.0, -8.95]], '#ffffff'); });
  familyCar(b, o.carX ?? -9, o.carZ ?? -3, o.carRy ?? 0.25, { open: o.open !== false });
  if (o.gear !== false) { cooler(b, -4, 3.5); beachBag(b, -1.5, 4.5); ball(b, 4, 5); ring(b, 2, 0.05, 6, 0.9); suitcase(b, 6.5, 3, { s: 0.6 }); bike(b, 9, 0, 1, '#e8433a'); }
  if (o.bbq) bbq(b, 8, 2, false);
};
SETS.salon_fete = (b, night, o) => {
  const r = rng('salon');
  room(b, { W: 34, D: 7, H: 15, wallColor: o.wall || '#d9efe3', wainscot: o.wainscot || '#efe2c8', wainscotH: 4.5, fa: '#d9b58a',
    wallPattern: (ctx, cam) => { ctx.fillStyle = 'rgba(255,255,255,0.35)'; for (let i = 0; i < 24; i++) for (let j = 0; j < 12; j++) { const p = cam.proj([-17 + i * 1.5 + (j % 2) * 0.75, 4.8 + j * 1.0, -7]); ctx.beginPath(); ctx.arc(p[0], p[1], 0.12 * cam.scale(p[2]), 0, 7); ctx.fill(); } } });
  windowFrame(b, o.winX ?? 2, 10.5, -6.85, 8, 6, night || o.nightWin, { curtains: '#f7c6d9' });
  shelf(b, -9, 12.5, -7, 7, 10, r); shelf(b, 10.5, 12.5, -7, 6, 8, r); clock(b, -3.5, 12.3, -6.9);
  frameArt(b, -10, 8, -6.9, 2.6, 3.2, '#f6a24a');
  b.bgBill(11, 8.6, -6.85, (c) => { O(c, '#c89b5a', () => { c.beginPath(); c.ellipse(0, 0, 1.75, 2.15, 0, 0, 7); }, 0.1); O(c, '#dff3ff', () => { c.beginPath(); c.ellipse(0, 0, 1.4, 1.8, 0, 0, 7); }, 0.06); });
  if (o.bunting !== false) bunting(b, -15, 15, 14.5, -6.8, 20, 1.4);
  if (o.balloons) for (let i = 0; i < 3; i++) b.bill(13 + i * 0.9, 10 + (i % 2), -5.5, (c) => { c.strokeStyle = INK; c.lineWidth = 0.05; c.beginPath(); c.moveTo(0, 0.9); c.lineTo(0, 4); c.stroke(); O(c, PASTEL[(i * 2) % 7], () => { c.beginPath(); c.ellipse(0, 0, 0.85, 1.0, 0, 0, 7); }); c.fillStyle = 'rgba(255,255,255,0.6)'; c.beginPath(); c.ellipse(-0.3, -0.35, 0.18, 0.28, 0.4, 0, 7); c.fill(); });
  if (o.rug) b.bgDecal(0, 0.02, 4, (g) => { g.fillStyle = '#26365e'; g.fillRect(-11, -5, 22, 10); for (let i = 0; i < 11; i++) for (let j = 0; j < 5; j++) { g.fillStyle = ['#e2553a', '#f2c14e', '#f6efe2', '#3d8f6a'][(i + j * 3) % 4]; g.save(); g.translate(-10 + i * 2, -4 + j * 2); g.rotate(Math.PI / 4); g.fillRect(-0.45, -0.45, 0.9, 0.9); g.restore(); } g.strokeStyle = '#f6efe2'; g.lineWidth = 0.4; g.strokeRect(-10.6, -4.6, 21.2, 9.2); });
  if (o.sofa) sofa(b, o.sofaX ?? 0, -3.8, o.sofaColor || '#3b5fb0', o.sofaW || 10);
  b.tableH = 2.3;
  if (o.table) { table(b, o.tableX ?? 0, o.tableZ ?? 2.5, o.tableW ?? 9, 4, { cloth: o.cloth || 'stripe', h: b.tableH }); if (o.cake !== false) cake(b, o.tableX ?? 0, b.tableH, o.tableZ ?? 2.5, { candles: o.candles ?? 6, color: o.cakeColor || '#6b3e26', icing: '#f8f0e0', dots: '#f48fb1' }); }
  if (o.plant !== false) plant(b, -15, -4.5, 1.3);
};
SETS.piscine = (b, night, o) => {
  daySky(b.S);
  b.grid(-60, 60, -12, 60, 2.2, '#f4efe6');
  b.bgBox(0, 0, -12, 60, 16, 1, '#fbfaf5'); for (const x of [-12, 12]) { b.wall(x - 3.5, x + 3.5, 5, 12, -11.4, '#b9e0ff'); b.wall(x - 3.8, x + 3.8, 4.8, 5.2, -11.35, '#ffffff'); }
  b.bgBox(0, 15, -9, 40, 0.5, 6, '#a5713f'); for (const x of [-18, -6, 6, 18]) b.bgBox(x, 0, -6.5, 0.5, 15, 0.5, '#a5713f');
  const r = rng('wis'); b.bg((ctx, cam) => { for (let i = 0; i < 26; i++) { const x = -19 + i * 1.5; const p = cam.proj([x, 12.8 - (i % 3) * 0.4, -8 + (i % 2)]); const s = cam.scale(p[2]); ctx.fillStyle = ['#b49be0', '#9c7fd6', '#c7b2ec'][i % 3]; ctx.strokeStyle = INK; ctx.lineWidth = Math.max(1, 0.06 * s); ctx.beginPath(); ctx.ellipse(p[0], p[1] + 0.6 * s, 0.55 * s, 1.3 * s, 0, 0, 7); ctx.fill(); ctx.stroke(); } });
  b.floor(-30, 30, 9, 21, '#3ab0e8', 0.01, INK); b.bg((ctx, cam) => { ctx.strokeStyle = 'rgba(255,255,255,0.6)'; ctx.lineWidth = 4; for (let i = 0; i < 10; i++) { const p = cam.proj([-24 + i * 5.3, 0.02, 11 + (i % 3) * 3]); ctx.beginPath(); ctx.moveTo(p[0] - 30, p[1]); ctx.quadraticCurveTo(p[0], p[1] - 10, p[0] + 30, p[1]); ctx.stroke(); } });
  ring(b, -6, 0.05, 13, 1.2, '#ff5a4a'); ring(b, 9, 0.05, 17, 1.0, '#ffd23f');
  b.tableH = 2.3;
  if (o.table !== false) { table(b, 0, 3, 14, 4, { cloth: 'check', h: b.tableH }); cake(b, o.cakeX ?? 0, b.tableH, 3, { candles: o.candles ?? 9, color: '#fff3e6', icing: '#ffffff', dots: '#f48fb1', s: 1.1 }); for (let i = 0; i < 5; i++) if (i !== 2) b.cyl(-6 + i * 3, b.tableH, 4.2, 0.28, 0.9, '#dff3ff', { bias: -0.2 }); }
  if (o.lounger) { b.box(0, 0.6, -2, 4.4, 1.1, 9, '#ffffff', { bias: 3 }); b.box(0, 1.7, -2, 4.2, 0.3, 8.6, '#3d7bd9', { top: '#9cc7f2', bias: 3 }); b.box(0, 1.7, -6.4, 4.2, 6, 0.4, '#3d7bd9', { front: '#9cc7f2', bias: 3 }); }
};
SETS.ecole = (b, night, o) => {
  daySky(b.S);
  b.grid(-80, 80, -40, 60, 2.5, '#ddd8cf');
  const zf = -26;
  b.bgBox(0, 0, -32, 60, 18, 12, '#f3ead6'); b.bgBox(0, 18, -32, 62, 1, 13, '#e5d9bf'); b.bgBox(0, 19, -32, 14, 6, 10, '#f3ead6'); b.poly([[-9, 25, zf - 1], [9, 25, zf - 1], [0, 30, zf - 4]], '#b84c33');
  b.bgBill(0, 21.5, zf + 0.6, (c) => { O(c, '#ffffff', C(c, 0, 0, 1.9), 0.15); c.strokeStyle = INK; c.lineWidth = 0.15; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -1.3); c.moveTo(0, 0); c.lineTo(0.9, 0.2); c.stroke(); });
  for (let i = 0; i < 8; i++) for (let k = 0; k < 2; k++) b.wall(-26 + i * 7.4 - 1.7, -26 + i * 7.4 + 1.7, 3 + k * 7.5, 7 + k * 7.5, zf + 0.05, '#a9d8f5');
  b.wallTex(0, 13.6, zf + 0.1, 18, 2.2, tex('sign' + (o.sign || 'ÉCOLE'), 1000, 130, (g, w, h) => { g.fillStyle = '#2f6d4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 96px ${FONT}`; g.fillText(o.sign || 'ÉCOLE', w / 2, h / 2 + 6); }));
  tree(b, -24, -20, 1.0, true); tree(b, 24, -20, 1.0, true); tree(b, -14, -16, 1.1, true); tree(b, 14, -16, 1.2, true);
  b.bg((ctx, cam) => { for (let x = -30; x <= 30; x += 1.2) if (Math.abs(x) > 5 || o.gateClosed) fillPoly(ctx, cam, [[x - 0.11, 6, -10], [x + 0.11, 6, -10], [x + 0.11, 0, -10], [x - 0.11, 0, -10]], '#2f6d4a', null); for (const y of [5.6, 1]) fillPoly(ctx, cam, [[-30, y + 0.35, -10], [30, y + 0.35, -10], [30, y, -10], [-30, y, -10]], '#2f6d4a', null); });
  for (const x of [-5.5, 5.5]) b.bgBox(x, 0, -10, 1, 7.5, 1, '#e5d9bf');
  const r = rng('leaves'); const leaves = Array.from({ length: 90 }, () => [r.range(-25, 25), r.range(-9, 14), r.pick(['#e2a13a', '#d4762c', '#f2c14e', '#b85a2a']), r() * 6]);
  b.bg((ctx, cam) => { for (const [x, z, c, a] of leaves) { const p = cam.proj([x, 0.02, z]); if (p[2] < 0.5) continue; const s = cam.scale(p[2]); ctx.fillStyle = c; ctx.beginPath(); ctx.ellipse(p[0], p[1], 0.22 * s, 0.1 * s, a, 0, 7); ctx.fill(); } });
};
SETS.classe = (b, night, o) => {
  room(b, { W: 34, D: 7, H: 16, wallColor: o.wall || '#f6e7b8', wainscot: '#c99a64', wainscotH: 3.5, fa: '#c08e5e' });
  const bx = o.boardX ?? 0;
  b.wall(bx - 10, bx + 10, 5.3, 14.7, -6.9, '#7a5230');
  b.wallTex(bx, 5.7, -6.85, 19, 8.6, tex('board' + (o.board || ''), 1024, 464, (g, w, h) => { g.fillStyle = '#2e5b46'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 6; if (!o.board) for (let j = 0; j < 5; j++) { g.beginPath(); for (let i = 0; i <= 30; i++) g.lineTo(60 + i * 30, 60 + j * 60 + (i % 2) * 14); g.stroke(); } else { g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.textBaseline = 'middle'; const s = fitText(g, o.board, w * 0.86, 200, 800); g.fillText(o.board, w / 2, h / 2); } }));
  b.wall(bx - 10, bx + 10, 5.1, 5.5, -6.6, '#7a5230');
  const r = rng('cls'); shelf(b, 14, 9, -6.9, 5, 7, r); shelf(b, 14, 6, -6.9, 5, 7, r);
  b.wall(-15.5, -12.5, 7, 12, -6.9, '#ffffff'); b.wallTex(-14, 7.4, -6.85, 2.6, 4.2, tex('alpha', 100, 160, (g) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, 100, 160); g.fillStyle = '#e8433a'; g.font = `800 90px ${FONT}`; g.textAlign = 'center'; g.fillText('A', 50, 110); }));
  if (o.desk !== false) { const dx = o.deskX ?? 0, dz = o.deskZ ?? -1.5; b.box(dx, 0, dz, 9, 3.6, 3.6, '#8a5a30', { top: '#a5713f' }); b.box(dx - 2.8, 3.6, dz, 1.6, 0.25, 1.2, '#ffffff', { bias: -0.1 }); b.cyl(dx + 3.4, 3.6, dz, 0.35, 0.8, '#e8433a', { bias: -0.1 }); }
  if (o.pupils) for (let row = 0; row < 2; row++) for (let i = -1; i <= 1; i++) { const x = i * 7, z = 5 + row * 6; table(b, x, z, 5, 2.6, { color: '#d9a86a', h: 3.0 }); chair(b, x, z + 2.4, Math.PI, '#e8433a'); }
  b.bg((ctx, cam) => { if (cam.p[2] >= 19) return; fillPoly(ctx, cam, [[17, 16, 19], [-17, 16, 19], [-17, 0, 19], [17, 0, 19]], o.wall || '#f6e7b8', null); fillPoly(ctx, cam, [[17, 3.5, 18.95], [-17, 3.5, 18.95], [-17, 0, 18.95], [17, 0, 18.95]], '#c99a64', null); for (let i = 0; i < 4; i++) fillPoly(ctx, cam, [[-12 + i * 8 + 1.5, 11, 18.9], [-12 + i * 8 - 1.5, 11, 18.9], [-12 + i * 8 - 1.5, 7, 18.9], [-12 + i * 8 + 1.5, 7, 18.9]], PASTEL[i]); });
};
SETS.cuisine = (b, night, o) => {
  room(b, { W: 34, D: 7, H: 16, wallColor: o.wall || '#f4eee2', floor: 'check', fa: '#f1e6d2', fb: '#d9bc9c', tile: 2 });
  b.bg((ctx, cam) => { fillPoly(ctx, cam, [[-17, 8.6, -6.9], [17, 8.6, -6.9], [17, 3.6, -6.9], [-17, 3.6, -6.9]], '#dff0ee', null); for (let x = -17; x <= 17; x += 1.3) { const a = cam.proj([x, 8.6, -6.88]), bb = cam.proj([x, 3.6, -6.88]); ctx.strokeStyle = '#c4dcd8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(bb[0], bb[1]); ctx.stroke(); } });
  b.bgBox(-10, 0, -5.2, 12, 3.6, 3, '#e2cfa8'); b.bgBox(-10, 3.6, -5.2, 12.2, 0.3, 3.2, '#f6f2e8'); b.bgBox(-10, 10, -6.1, 12, 3, 1.6, '#e2cfa8'); for (let i = 0; i < 3; i++) b.wall(-15 + i * 4 + 0.3, -15 + i * 4 + 3.7, 0.4, 3.2, -3.68, '#ead9b6');
  b.bgBox(10, 0, -5, 4.6, 11, 3.4, '#f7f7f7'); b.wall(8.1, 8.4, 6, 8.6, -3.25, '#b0b0b0'); for (let i = 0; i < 6; i++) b.wall(9.3 + (i % 3) * 0.9, 9.9 + (i % 3) * 0.9, 7.5 + Math.floor(i / 3), 8.1 + Math.floor(i / 3), -3.25, PASTEL[i]);
  windowFrame(b, -1, 11, -6.85, 7, 5, night, { frame: '#9cc7a8' });
  b.bg((ctx, cam) => { const a = cam.proj([0, 16, 2]), bb = cam.proj([0, 13, 2]); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(bb[0], bb[1]); ctx.stroke(); });
  b.bgBill(0, 12.1, 2, (c) => { O(c, '#4a8a6a', () => { c.beginPath(); c.moveTo(-1.6, 0); c.lineTo(-0.5, -1.3); c.lineTo(0.5, -1.3); c.lineTo(1.6, 0); c.closePath(); }); c.fillStyle = '#fff3c8'; c.beginPath(); c.arc(0, 0.1, 0.45, 0, 7); c.fill(); });
  if (o.calendar !== false) b.wallTex(-6, 10, -6.85, 3, 3.8, tex('wcal' + (o.calendar || '2'), 200, 250, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 200, 250); c.fillStyle = '#9fd0e8'; c.fillRect(0, 0, 200, 70); c.fillStyle = '#e3a66a'; c.fillRect(45, 18, 110, 38); c.fillStyle = '#333'; c.font = `600 15px ${FONT}`; for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) { const d = j * 7 + i + 1; if (d > 30) continue; c.fillText(String(d), 12 + i * 26, 100 + j * 30); if (String(d) === String(o.calendar || '2')) { c.strokeStyle = '#2e9e4f'; c.lineWidth = 3; c.beginPath(); c.arc(17 + i * 26, 95 + j * 30, 12, 0, 7); c.stroke(); } } }));
  if (o.table !== false) { const tz = o.tableZ ?? 2.2, th = o.tableH ?? 2.7; table(b, 0, tz, o.tableW ?? 10, o.tableD ?? 3.4, { cloth: 'green', h: th }); chair(b, -6.5, tz, Math.PI / 2, '#a5713f'); chair(b, 6.5, tz, -Math.PI / 2, '#a5713f'); if (o.cake) cake(b, o.cakeX ?? 0, th, tz - 0.2, { candles: o.candles ?? 1, color: '#e0b077', icing: '#ffffff', dots: '#f48fb1', s: o.cakeS ?? 0.75 }); }
};
SETS.caisse = (b, night, o) => {
  room(b, { W: 36, D: 9, H: 15, wallColor: '#f4f1ea', floor: 'tiles', fa: '#eef0f2', tile: 2.5 });
  const r = rng('shelves');
  for (const x of [-9, 9]) { b.bgBox(x, 0, -7.2, 12, 10, 2.4, '#e8e2d6'); for (let s = 0; s < 4; s++) { b.wall(x - 6, x + 6, 1.6 + s * 2.4, 1.85 + s * 2.4, -5.95, '#c9c1b2'); for (let i = 0; i < 9; i++) { const hh = r.range(1.1, 1.9); b.wall(x - 5.5 + i * 1.25, x - 4.6 + i * 1.25, 1.85 + s * 2.4, 1.85 + s * 2.4 + Math.min(hh, 2.1), -5.9, r.pick(['#e8433a', '#3d7bd9', '#ffd23f', '#7bd389', '#ff9f5a', '#ffffff', '#b39ddb'])); } } }
  for (let i = 0; i < 8; i++) b.wall(-8 + i * 2.2 - 0.7, -8 + i * 2.2 + 0.7, 12.7, 13.3, -8.9, PASTEL[i % 7]);
  b.box(0, 0, 2.4, 16, 2.8, 3, '#2f2f38'); b.box(-1, 2.8, 2.4, 15, 0.12, 2.4, '#1b1b1b', { bias: -0.05 });
  b.box(6.4, 2.8, 2.4, 2.4, 1.6, 1.6, '#d9d9d9', { bias: -0.1 }); b.box(6.4, 4.4, 2.0, 1.8, 1.2, 0.2, '#5ad1ff', { bias: -0.15 });
  const ri = rng('items'); for (let i = 0; i < (o.items ?? 8); i++) b.box(-6 + i * 1.3, 2.92, 2.4 + ri.range(-0.4, 0.4), 1.1, ri.range(0.6, 1.6), 1, PASTEL[i % 7], { bias: -0.2 });
};
SETS.entree = (b, night, o) => {
  daySky(b.S);
  b.floor(-40, 40, -60, -6.3, '#d8cdb8');
  b.bgBill(-6, 0, -26, (c) => O(c, '#7cc46a', C(c, 0, -2, 2.6), 0.12)); b.bgBill(7, 0, -30, (c) => O(c, '#6ab85a', C(c, 0, -2, 2.8), 0.12)); tree(b, -14, -34, 1.3, true); tree(b, 12, -38, 1.2, true);
  b.checker(-15, 15, -6.3, 40, 2, '#efe4d0', '#c9a98a');
  for (const sx of [-1, 1]) b.poly([[sx * 15, 15, -6.3], [sx * 15, 15, 40], [sx * 15, 0, 40], [sx * 15, 0, -6.3]], shade(o.wall || '#efe2cf', -0.08), null);
  const wm = o.wall || '#efe2cf'; b.wall(-15, -4, 0, 15, -6.3, wm, null); b.wall(4, 15, 0, 15, -6.3, wm, null); b.wall(-4, 4, 10, 15, -6.3, wm, null);
  b.wall(-4.4, -4.0, 0, 10.4, -6.1, '#ffffff'); b.wall(4.0, 4.4, 0, 10.4, -6.1, '#ffffff'); b.wall(-4.4, 4.4, 10, 10.4, -6.1, '#ffffff');
  b.poly([[-4, 9.6, -6.1], [-4, 9.6, -2.3], [-4, 0, -2.3], [-4, 0, -6.1]], o.door || '#4a7fc0');
  b.wall(-11.8, -10.2, 5.8, 6.0, -6.0, '#7a4b2a'); for (let i = 0; i < 4; i++) b.wall(-12.3 + i * 0.8, -12.0 + i * 0.8, 3.6, 5.8, -5.95, '#555');
  plant(b, 9, -4.5, 1.2);
};
function street(b, night, o = {}) {
  if (night) nightSky(b.S, { seed: 11, moonX: 0.8, moonY: 0.08, top: '#1a1050', mid: '#3a2580', bottom: '#7a4aa0', h: 0.4 }); else daySky(b.S);
  b.floor(-80, 80, -14, 80, night ? '#6a6d82' : '#a4a6b0'); b.bg((ctx, cam) => { for (let z = -10; z < 40; z += 2.2) gridLineS(ctx, cam, [-60, 0.01, z], [60, 0.01, z], night ? '#5a5d72' : '#8f919b'); });
  const cols = night ? ['#e7d8f0', '#f1d7c4', '#d9d4ee', '#f3dcc8', '#d8e6d8'] : ['#f3ead6', '#efd9c0', '#e9e1f0', '#f6e3c8', '#e3ecdf'];
  for (let i = -3; i <= 3; i++) {
    const x = i * 13, h = 26 + ((i * 17 % 3) + 3) % 3 * 2, zf = -10;
    b.bgBox(x, 0, -14, 12.6, h, 8, cols[(i + 10) % 5]); b.bgBox(x, h, -14, 13, 1, 8.6, '#d8cdb8');
    for (let fl = 0; fl < 4; fl++) for (const wx of [-3.4, 0, 3.4]) { const lit = night && ((i + fl + wx) % 2 !== 0); b.wall(x + wx - 1.1, x + wx + 1.1, 6 + fl * 5, 9.6 + fl * 5, zf + 0.05, lit ? '#ffd27a' : (night ? '#3c4a7a' : '#a9d8f5')); if (fl > 0) b.wall(x + wx - 1.4, x + wx + 1.4, 6 + fl * 5 - 0.2, 6 + fl * 5 + 0.05, zf + 0.5, '#f4f1ea'); }
    b.wall(x - 6.3, x + 6.3, 0, 4.8, zf + 0.05, (i % 2) ? '#7a2a3a' : '#2f5d4a'); b.wall(x - 4, x + 4, 0.6, 4.2, zf + 0.08, night ? '#ffe3a8' : '#bfe3ff');
    b.poly([[x - 6.3, 5.6, zf + 1.5], [x + 6.3, 5.6, zf + 1.5], [x + 6.3, 4.8, zf + 0.1], [x - 6.3, 4.8, zf + 0.1]], (i % 2) ? '#e8433a' : '#ffffff');
  }
}
function gridLineS(ctx, cam, a, b, col) { const p = projPoly(cam, [a, b, b]); if (p.length < 2) return; ctx.beginPath(); ctx.moveTo(p[0][0], p[0][1]); ctx.lineTo(p[1][0], p[1][1]); ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.stroke(); }
function notes(b, pts) { for (const [x, y, z, i] of pts) b.bgBill(x, y, z, (c, t) => { c.translate(0, Math.sin(t * 2 + i) * 0.4); c.fillStyle = ['#ffd23f', '#ff8ad8', '#8fe0ff'][i % 3]; c.strokeStyle = INK; c.lineWidth = 0.1; c.font = `800 2.4px ${FONT}`; c.textAlign = 'center'; c.strokeText(i % 2 ? '♪' : '♫', 0, 0); c.fillText(i % 2 ? '♪' : '♫', 0, 0); }); }
SETS.rue_musique = (b, night, o) => {
  street(b, night, o);
  if (o.sign) b.wallTex(o.signX ?? 0, 11.3, -9.6, 16, 2.4, tex('rsign' + o.sign, 1100, 165, (g, w, h) => { g.fillStyle = '#2f6d4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 100px ${FONT}`; g.fillText(o.sign, w / 2, h / 2 + 5); }));
  for (let k = 0; k < 3; k++) { stringLights(b, -26, 26, 17 - k, -6 + k * 7, 26, 1.5); bunting(b, -26, 26, 19 - k, -4 + k * 7, 26, 1.4); }
  if (o.banner) b.wallTex(8, 4, -9.5, 6, 2.2, tex('ban' + o.banner, 700, 260, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); g.fillStyle = '#7b3fe4'; g.textAlign = 'center'; g.textBaseline = 'middle'; fitText(g, o.banner, w * 0.9, 70, 800); g.fillText(o.banner, w / 2, h / 2); }));
  if (o.speaker) speaker(b, o.speaker[0], o.speaker[1], 1.4);
  notes(b, Array.from({ length: 6 }, (_, i) => [-10 + i * 4, 20 + (i % 2) * 3, -8, i]));
};
SETS.maternite_ext = (b, night, o) => {
  SETS.rue_musique(b, true, {});
  b.bgBox(0, 0, -10.5, 40, 30, 10, '#f1ede4');
  b.wallTex(0, 20.7, -5.4, 20, 2.6, tex('matsign', 1100, 150, (g, w, h) => { g.fillStyle = '#2f6d4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 110px ${FONT}`; g.fillText('MATERNITÉ', w / 2, h / 2 + 5); }));
  for (let fl = 0; fl < 3; fl++) for (let i = -3; i <= 3; i++) b.wall(i * 5 - 1.5, i * 5 + 1.5, 4.2 + fl * 6, 7.8 + fl * 6, -5.4, (fl === 2 && i === 1) ? '#ffe3a8' : '#3c4a7a');
  stringLights(b, -26, 26, 16, -3, 26, 1.5); bunting(b, -26, 26, 18, -2, 26, 1.4);
};
SETS.scene_concert = (b, night, o) => {
  SETS.rue_musique(b, true, {});
  const sz = o.stageZ ?? -3;
  b.box(0, 0, sz, 22, 3, 10, '#2b2b33', { top: '#4a4a55', bias: 4 });
  b.bg((ctx, cam) => { for (const x of [-11, 11]) drawBox(ctx, cam, x, 3, sz - 4.5, 0.6, 16, 0.6, '#333'); drawBox(ctx, cam, 0, 18.8, sz - 4.5, 23, 0.6, 0.6, '#333'); });
  b.bg((ctx, cam, t) => { for (let i = 0; i < 6; i++) { const c = ['#ff4fd8', '#26c6da', '#ffd23f'][i % 3]; const p = cam.proj([-8 + i * 3.2, 17.6, sz - 4.2]); const s = cam.scale(p[2]); const a = -0.5 + 0.35 * Math.sin(t * 1.5 + i) + (i - 2.5) * 0.12; ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(a); const g = ctx.createLinearGradient(0, 0, 0, 16 * s); g.addColorStop(0, c + 'aa'); g.addColorStop(1, c + '00'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-0.4 * s, 0); ctx.lineTo(0.4 * s, 0); ctx.lineTo(2.5 * s, 16 * s); ctx.lineTo(-2.5 * s, 16 * s); ctx.fill(); ctx.restore(); ctx.fillStyle = c; ctx.beginPath(); ctx.arc(p[0], p[1], 0.6 * s, 0, 7); ctx.fill(); } });
  if (o.banner !== false) b.wallTex(0, 13.2, sz - 4.6, 16, 2.6, tex('cban' + (o.banner || ''), 1200, 195, (g, w, h) => { g.fillStyle = '#7b3fe4'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffd23f'; g.textAlign = 'center'; g.textBaseline = 'middle'; fitText(g, o.banner || 'FÊTE DE LA MUSIQUE', w * 0.92, 100, 800); g.fillText(o.banner || 'FÊTE DE LA MUSIQUE', w / 2, h / 2 + 4); }));
  speaker(b, -9, sz, 1.3, 3); speaker(b, 9, sz, 1.3, 3);
};
SETS.bar = (b, night, o) => {
  room(b, { W: 34, D: 8, H: 15, wallColor: '#b5603f', floor: 'check', fa: '#4a3428', fb: '#5e4434', tile: 2,
    wallPattern: (ctx, cam) => { ctx.strokeStyle = '#e2c7ae'; ctx.lineWidth = 2; for (let j = 0; j < 30; j++) { const y = j * 0.55; const a = cam.proj([-17, y, -8]), bb = cam.proj([17, y, -8]); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(bb[0], bb[1]); ctx.stroke(); for (let i = 0; i < 30; i++) { const x = -17 + i * 1.2 + (j % 2) * 0.6; const p = cam.proj([x, y, -8]), q = cam.proj([x, y + 0.55, -8]); ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); } } } });
  const r = rng('bottles');
  for (let s = 0; s < 3; s++) { b.wall(-12, 12, 7 + s * 2.6, 7.3 + s * 2.6, -7.6, '#6d4325'); for (let i = 0; i < 22; i++) { const c = r.pick(['#3e7a3a', '#a8432a', '#d9b44a', '#5a3a8f', '#2f6db0', '#e8e2d6']); const hh = r.range(1.2, 1.8), x = -11 + i * 1.05; b.wall(x - 0.3, x + 0.3, 7.3 + s * 2.6, 7.3 + s * 2.6 + hh * 0.75, -7.55, c); b.wall(x - 0.12, x + 0.12, 7.3 + s * 2.6 + hh * 0.75, 7.3 + s * 2.6 + hh, -7.55, c); } }
  stringLights(b, -16, 16, 14, -6.5, 22, 0.8);
  const cz = o.counterZ ?? 0.5;
  b.box(0, 0, cz, 28, 3.0, 2.6, '#5a341d', { top: '#8a5a32' }); b.box(0, 3.0, cz, 28.4, 0.35, 3, '#8a5a32', { bias: -0.05 });
  for (let i = 0; i < 3; i++) b.box(8 + i, 3.35, cz - 0.5, 0.3, 1.6, 0.3, '#c9c9c9', { bias: -0.1 });
  if (o.shots) for (let i = 0; i < o.shots; i++) b.cyl(-3 + i * 0.8, 3.35, cz + 0.6, 0.25, 0.6, '#ffd27a', { bias: -0.2 });
};
SETS.mairie = (b, night, o) => {
  room(b, { W: 30, D: 7, H: 15, wallColor: '#e6e9ef', wainscot: '#9aa5b8', wainscotH: 4, floor: 'check', fa: '#ececec', fb: '#c4c9d1', tile: 2 });
  b.wallTex(0, 10.5, -6.9, 12, 2, tex('mairie', 900, 150, (g, w, h) => { g.fillStyle = '#1e3a8a'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 110px ${FONT}`; g.fillText('MAIRIE', w / 2, h / 2 + 4); }));
  for (const [x, c] of [[-9, '#1e3a8a'], [-8.2, '#ffffff'], [-7.4, '#e8433a']]) b.wall(x - 0.4, x + 0.4, 8, 12, -6.85, c);
  b.wallTex(8, 7, -6.85, 4, 3, tex('fdlm', 700, 520, (g, w, h) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, w, h); g.fillStyle = '#7b3fe4'; g.textAlign = 'center'; g.font = `800 78px ${FONT}`; ['FÊTE DE', 'LA', 'MUSIQUE'].forEach((l, i) => g.fillText(l, w / 2, 150 + i * 120)); g.font = '120px serif'; g.fillText('♪', w * 0.85, h * 0.9); }));
  const cz = o.counterZ ?? 0;
  b.box(0, 0, cz, 18, 3.2, 2.4, '#d8d0c0', { top: '#b8a888' });
  if (o.form !== false) b.S.add([0, 3.5, cz + 0.3], (ctx, cam) => texQuad(ctx, cam, [[-1.1, 3.52, cz - 1.3], [1.1, 3.52, cz - 1.3], [1.1, 3.52, cz + 1.6], [-1.1, 3.52, cz + 1.6]], tex('form' + (o.formText || ''), 256, 340, (g) => { g.fillStyle = '#fff'; g.fillRect(0, 0, 256, 340); g.fillStyle = '#333'; g.font = `800 20px ${FONT}`; g.fillText('INSCRIPTION', 60, 40); g.font = `600 15px ${FONT}`; g.fillText('Nom du groupe :', 20, 90); g.fillStyle = '#2b4ec0'; g.font = `700 21px ${FONT}`; g.fillText(o.formText || '', 20, 126); g.fillStyle = '#bbb'; for (let i = 0; i < 6; i++) g.fillRect(20, 165 + i * 28, 216, 3); })), -0.1);
};
SETS.kebab = (b, night, o) => {
  nightSky(b.S, { seed: 12, moon: false, top: '#1a1050', mid: '#3a2580', bottom: '#7a4aa0', h: 0.35 });
  b.floor(-80, 80, -10, 80, '#6a6d82'); b.bg((ctx, cam) => { for (let z = -4; z < 40; z += 2.2) gridLineS(ctx, cam, [-60, 0.01, z], [60, 0.01, z], '#5a5d72'); });
  b.bgBox(-26, 0, -12, 26, 24, 6, '#e0d4ee'); b.bgBox(26, 0, -12, 26, 22, 6, '#f1d7c4');
  for (const x of [-30, -22, 22, 30]) for (let fl = 0; fl < 3; fl++) b.wall(x - 1.2, x + 1.2, 6 + fl * 5, 9.4 + fl * 5, -8.9, (x + fl) % 3 ? '#ffd27a' : '#3c4a7a');
  const zf = -4;
  b.bgBox(0, 0, -7, 26, 20, 6, '#f1e4cc');
  b.wallTex(0, 10.5, zf + 0.25, 24, 3, tex('kebab', 1100, 160, (g, w, h) => { g.fillStyle = '#c62828'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffd23f'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 130px ${FONT}`; g.fillText('KEBAB', w / 2, h / 2 + 6); }));
  b.bg((ctx, cam) => { for (let i = 0; i < 13; i++) fillPoly(ctx, cam, [[-13 + i * 2, 10.4, zf + 0.3], [-11 + i * 2, 10.4, zf + 0.3], [-11 + i * 2, 8.9, zf + 1.6], [-13 + i * 2, 8.9, zf + 1.6]], i % 2 ? '#c62828' : '#ffffff'); });
  b.wall(-9, 9, 0.8, 8.4, zf + 0.06, '#fff1c8');
  b.bgBill(-1.5, 1.6, zf + 0.3, (c) => { c.scale(0.8, 0.8); c.strokeStyle = '#999'; c.lineWidth = 0.1; c.beginPath(); c.moveTo(0, 0.6); c.lineTo(0, -5.8); c.stroke(); O(c, '#b5652e', () => { c.beginPath(); c.moveTo(-1.1, -0.2); c.lineTo(1.1, -0.2); c.lineTo(0.7, -5); c.lineTo(-0.7, -5); c.closePath(); }); c.strokeStyle = '#8a4520'; c.lineWidth = 0.08; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-1 + i * 0.05, -0.8 - i * 0.7); c.lineTo(1 - i * 0.05, -0.8 - i * 0.7); c.stroke(); } });
  b.wall(4.5, 7.5, 0, 7.4, zf + 0.1, '#2e5d3a'); b.wall(4.9, 7.1, 6.2, 6.8, zf + 0.12, '#ffffff');
  b.wallTex(9.5, 7.2, zf + 0.15, 4, 1.1, tex('ouvert', 500, 130, (g, w, h) => { g.fillStyle = '#2f8a3a'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 84px ${FONT}`; g.fillText('OUVERT', w / 2, h / 2 + 3); }));
  for (let k = 0; k < 2; k++) stringLights(b, -18, 18, 17 - k, -2 + k * 6, 20, 1.2);
  notes(b, Array.from({ length: 5 }, (_, i) => [-8 + i * 4, 16 + (i % 2) * 2, -3, i]));
  if (o.speaker !== false) speaker(b, o.speakerX ?? -6, 0.5, 1.3);
};
SETS.cantine = (b, night, o) => {
  room(b, { W: 36, D: 9, H: 15, wallColor: '#f3efe6', wainscot: '#b9dcd6', wainscotH: 5, floor: 'tiles', fa: '#dde1e6', tile: 2.5 });
  b.bgBox(0, 0, -7.4, 30, 3.6, 2.6, '#c9cfd6'); b.bgBox(0, 3.6, -7.4, 30, 0.3, 2.8, '#e6e9ee'); for (let i = 0; i < 6; i++) b.bgBox(-12 + i * 4.8, 3.9, -7.4, 3.4, 0.6, 2, '#a7b4c2');
  for (let row = 0; row < (o.rows ?? 2); row++) { const z = (o.z0 ?? -1) + row * 7; for (const sz of [-2.4, 2.4]) b.box(0, 1.7, z + sz, 26, 0.3, 1.2, '#7bb3d9'); b.S.add([0, 3, z], (ctx, cam) => { for (const x of [-11, 11]) drawBox(ctx, cam, x, 0, z, 0.4, 3, 0.4, '#999'); drawBox(ctx, cam, 0, 3, z, 26, 0.3, 3.4, '#e8d6b8'); for (let i = 0; i < 6; i++) { drawBox(ctx, cam, -10 + i * 4, 3.3, z - 0.6, 2.2, 0.08, 1.6, '#f2a65a', { stroke: false }); drawCyl(ctx, cam, -10 + i * 4, 3.38, z - 0.6, 0.5, 0.08, '#ffffff'); } }); }
};
SETS.examen = (b, night, o) => {
  SETS.classe(b, night, { board: o.board || 'BAC', desk: false, boardX: 0 });
  for (let row = 0; row < 3; row++) for (let i = -2; i <= 2; i++) { const x = i * 6, z = 2 + row * 6; table(b, x, z, 3.6, 2.4, { color: '#d9a86a', h: 3.0 }); b.box(x, 3.0, z, 1.6, 0.05, 2, '#ffffff', { bias: -0.05 }); }
};
// ------------------------------------------------------------------ inserts --
SETS.phone2 = (b, night, o) => {
  const bg = o.bg || '#cfe6f5';
  b.S.screenBg = (ctx) => { ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H); if (o.backdrop) { ctx.fillStyle = o.backdrop === 'room' ? '#e9d6bd' : o.backdrop === 'orange' ? '#ff8a2a' : o.backdrop; ctx.fillRect(0, 0, W, H); } };
  const mode = o.mode || 'chat';
  const screen = (t) => tex('ph|' + mode + '|' + (o.text || '') + (o.caption || '') + (o.name || '') + (mode === 'call' ? Math.floor(t * 2) % 2 : 0) + (o.dark ? 'd' : ''), 360, 720, (c) => {
    if (o.dark) { c.fillStyle = '#0c0c14'; c.fillRect(0, 0, 360, 720); return; }
    c.fillStyle = '#ffffff'; c.fillRect(0, 0, 360, 720); c.fillStyle = '#f0f0f0'; c.fillRect(0, 0, 360, 76); c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(40, 40, 20, 0, 7); c.fill(); c.fillStyle = '#333'; c.font = `700 22px ${FONT}`; c.fillText(o.name || 'Mamie', 72, 48);
    if (mode === 'vocal') { c.fillStyle = '#e6f0ff'; c.beginPath(); c.roundRect(24, 300, 300, 80, 40); c.fill(); c.fillStyle = '#3a6ee8'; c.beginPath(); c.arc(66, 340, 24, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(58, 326); c.lineTo(80, 340); c.lineTo(58, 354); c.fill(); c.fillStyle = '#3a6ee8'; for (let i = 0; i < 18; i++) { const hh = 8 + Math.abs(Math.sin(i * 1.7)) * 26; c.fillRect(104 + i * 11, 340 - hh / 2, 6, hh); } c.fillStyle = '#888'; c.font = `600 18px ${FONT}`; c.fillText('0:12', 270, 410); c.fillText('vocal', 40, 420); }
    else if (mode === 'photo_sky') { const sk = c.createLinearGradient(0, 180, 0, 480); sk.addColorStop(0, '#0d1640'); sk.addColorStop(1, '#3b4a8f'); c.fillStyle = sk; c.fillRect(30, 160, 300, 320); c.filter = 'blur(3px)'; c.fillStyle = '#fff'; for (let i = 0; i < 40; i++) c.fillRect(30 + (i * 73 % 300), 160 + (i * 131 % 300), 3, 3); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.moveTo(250, 200); c.lineTo(150, 290); c.stroke(); c.filter = 'none'; c.fillStyle = '#333'; c.font = `600 20px ${FONT}`; c.fillText(o.text || 'Ici aussi il en tombe', 34, 520); }
    else if (mode === 'video') { c.fillStyle = '#2b1b4a'; c.fillRect(0, 76, 360, 560); const sp = c.createRadialGradient(180, 300, 10, 180, 300, 220); sp.addColorStop(0, '#ffb0e0'); sp.addColorStop(1, '#2b1b4a'); c.fillStyle = sp; c.fillRect(0, 76, 360, 400); c.fillStyle = '#ff7a1a'; c.fillRect(160, 300, 40, 90); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(150, 220); c.lineTo(230, 270); c.lineTo(150, 320); c.fill(); c.fillStyle = '#fff'; c.font = `700 24px ${FONT}`; c.textAlign = 'center'; const words = (o.caption || '').split(' '); let line = '', y = 520; for (const w of words) { if (c.measureText(line + w).width > 320) { c.fillText(line, 180, y); line = ''; y += 32; } line += w + ' '; } c.fillText(line, 180, y); c.textAlign = 'left'; }
    else if (mode === 'call') { c.fillStyle = '#1b2a3a'; c.fillRect(0, 0, 360, 720); c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(180, 220, 70, 0, 7); c.fill(); c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = `700 32px ${FONT}`; c.fillText(o.name || 'Maman', 180, 340); c.font = `600 20px ${FONT}`; c.fillText('appel en cours…', 180, 380); c.fillStyle = '#e8433a'; c.beginPath(); c.arc(180, 600, 36, 0, 7); c.fill(); c.textAlign = 'left'; }
    else { c.fillStyle = '#e9e9ee'; c.beginPath(); c.roundRect(20, 300, 310, 40 + 30 * (o.text || '').split('|').length, 24); c.fill(); c.fillStyle = '#222'; c.font = `600 22px ${FONT}`; (o.text || '').split('|').forEach((l, i) => c.fillText(l, 38, 336 + i * 30)); }
  });
  b.S.add([0, 7, 0], (ctx, cam, t) => {
    const jx = o.buzz ? Math.sin(t * 60) * 0.12 * (Math.sin(t * 5) > 0 ? 1 : 0) : 0;
    const P = (x, y) => [x + jx, y, 0];
    if (o.hand !== false) billboard(ctx, cam, [1.2 + jx, 1.6, -0.5], (c) => { const sl = o.sleeve || '#ff7a1a'; O(c, sl, RR(c, -2.4, 2.2, 4.8, 7, 0.6), 0.14); O(c, '#f2c9a0', RR(c, -2.4, -1.0, 4.6, 3.8, 1.2), 0.14); });
    fillPoly(ctx, cam, [P(-3.2, 13.2), P(3.2, 13.2), P(3.2, 0.8), P(-3.2, 0.8)], o.dark ? '#111' : '#2a2a2a', INK, 6);
    texQuad(ctx, cam, [P(-2.9, 12.8), P(2.9, 12.8), P(2.9, 1.2), P(-2.9, 1.2)], screen(t), null);
    if (o.hand !== false) billboard(ctx, cam, [1.2 + jx, 1.6, 0.4], (c) => { O(c, '#f2c9a0', RR(c, 1.9, -3.6, 1.1, 3.2, 0.5), 0.14); for (let i = 0; i < 3; i++) O(c, '#f2c9a0', RR(c, -5.2, -3.2 + i * 1.15, 1.7, 1.0, 0.45), 0.14); });
  });
};
SETS.insert = (b, night, o) => {
  const bg = o.bg || '#f6d7e6';
  b.S.screenBg = (ctx) => { ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H); ctx.fillStyle = 'rgba(255,255,255,0.35)'; for (let i = 0; i < 12; i++) for (let j = 0; j < 22; j++) { ctx.beginPath(); ctx.arc(45 + i * 90 + (j % 2) * 45, 45 + j * 90, 9, 0, 7); ctx.fill(); } };
  const kind = o.kind || 'card';
  if (kind === 'card') {
    const img = tex('card' + o.title + o.sub + o.paper + o.ink + o.size, 720, 1280, (g, w, h) => { g.fillStyle = o.paper || '#f8d4e4'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,0.35)'; for (let i = 0; i < 12; i++) for (let j = 0; j < 20; j++) { g.beginPath(); g.arc(30 + i * 60 + (j % 2) * 30, 30 + j * 64, 9, 0, 7); g.fill(); } g.fillStyle = o.ink || '#a8234e'; g.textAlign = 'center'; const ls = (o.title || '').split('|'); let sz = o.size || 110; for (const l of ls) { g.font = `800 ${sz}px ${FONT}`; while (g.measureText(l).width > w * 0.88 && sz > 30) { sz -= 4; g.font = `800 ${sz}px ${FONT}`; } } const y0 = 600 - (ls.length - 1) * sz * 0.6; ls.forEach((l, i) => { g.font = `800 ${sz}px ${FONT}`; g.fillText(l, w / 2, y0 + i * sz * 1.18); }); g.font = `600 ${o.subSize || 40}px ${FONT}`; g.fillText(o.sub || '', w / 2, Math.max(860, y0 + ls.length * sz * 1.18 + 40)); });
    b.S.add([0, 7, 0], (ctx, cam) => texQuad(ctx, cam, [[-9, 23, 0], [9, 23, 0], [9, -9, 0], [-9, -9, 0]], img, null));
  } else if (kind === 'calendar') {
    const img = tex('calc' + o.day + o.offset, 720, 900, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#e3eef5'; g.fillRect(0, 0, w, 240); g.fillStyle = '#d9a35a'; g.fillRect(160, 50, 400, 150); g.fillStyle = '#7bd389'; g.beginPath(); g.arc(520, 110, 60, 0, 7); g.fill(); g.font = `700 54px ${FONT}`; g.textAlign = 'center'; for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) { const d = j * 7 + i - (o.offset ?? 0) + 1; if (d < 1 || d > 30) continue; g.fillStyle = i >= 5 ? '#e3a66a' : '#333'; g.fillText(String(d), 60 + i * 100, 330 + j * 120); if (d === (o.day || 2)) { g.strokeStyle = '#2e9e4f'; g.lineWidth = 10; g.beginPath(); g.arc(60 + i * 100, 312 + j * 120, 46, 0, 7); g.stroke(); } } });
    b.S.add([0, 7, -0.2], (ctx, cam) => { texQuad(ctx, cam, [[-8, 17, -0.2], [8, 17, -0.2], [8, -3, -0.2], [-8, -3, -0.2]], img); fillPoly(ctx, cam, [[-8.2, 17.8, 0], [8.2, 17.8, 0], [8.2, 17, 0], [-8.2, 17, 0]], '#555'); });
    if (o.finger !== false) b.bill(o.fx ?? 5, o.fy ?? 6, 1.2, (c) => { O(c, o.sleeve || '#2e9e4f', RR(c, 1.5, -1.2, 9, 2.6, 1.0), 0.12); O(c, '#f2c9a0', RR(c, -0.4, -1.3, 2.4, 2.6, 0.9), 0.12); O(c, '#f2c9a0', RR(c, -1.9, -0.9, 2.0, 0.85, 0.42), 0.12); });
  } else if (kind === 'flyers') {
    const img = tex('flyer', 320, 220, (g, w, h) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, w, h); g.strokeStyle = '#333'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); g.fillStyle = '#333'; g.textAlign = 'center'; g.font = `700 40px ${FONT}`; g.fillText('Viens à', w / 2, 90); g.fillText('ma fête !', w / 2, 145); });
    b.S.screenBg = (ctx) => { ctx.fillStyle = '#e9dcc4'; ctx.fillRect(0, 0, W, H); };
    for (let j = 0; j < 3; j++) for (let i = 0; i < 4; i++) { const x = -6 + i * 4, y = 3 + j * 3, a = ((i * 7 + j) % 5 - 2) * 0.03; b.S.add([x, y, 0.1 * ((i + j) % 2)], (ctx, cam) => { const ca = Math.cos(a), sa = Math.sin(a); const c = (dx, dy) => [x + dx * ca - dy * sa, y + 1.25 + dx * sa + dy * ca, 0.1 * ((i + j) % 2)]; texQuad(ctx, cam, [c(-1.8, 1.25), c(1.8, 1.25), c(1.8, -1.25), c(-1.8, -1.25)], img); }); }
  }
};

// ------------------------------------------------------------------ world props --
export function worldProp(b, wp) {
  const [x, z] = wp.pos || [0, 0];
  switch (wp.kind) {
    case 'cake': cake(b, x, (b.tableH && (wp.y ?? 3.2) === 3.2) ? b.tableH : (wp.y ?? 3.2), z, wp); return true;
    case 'crib': crib(b, x, z, wp); return true;
    case 'table': table(b, x, z, wp.w || 8, wp.d || 4, wp); return true;
    case 'chair': chair(b, x, z, wp.facing || 0, wp.color); return true;
    case 'sofa': sofa(b, x, z, wp.color, wp.w || 8); return true;
    case 'suitcase': suitcase(b, x, z, { s: (wp.scale || 1), y: wp.y }); return true;
    case 'ring': ring(b, x, (wp.y ?? 0.05), z, wp.r || 1.1, wp.color); return true;
    case 'bbq': bbq(b, x, z, wp.lit !== false); return true;
    case 'lights': stringLights(b, x - (wp.w || 20) / 2, x + (wp.w || 20) / 2, wp.y ?? 12, z, wp.n || 16, wp.sag ?? 1.2); return true;
    case 'garland': bunting(b, x - (wp.w || 20) / 2, x + (wp.w || 20) / 2, wp.y ?? 12, z, wp.n || 14, wp.sag ?? 1.2); return true;
    case 'balloons': for (let i = 0; i < (wp.n || 3); i++) b.bill(x + i * 0.9, (wp.y ?? 9) + (i % 2), z, (c) => O(c, PASTEL[(i * 3) % 7], () => { c.beginPath(); c.ellipse(0, 0, 0.85, 1.0, 0, 0, 7); })); return true;
    case 'caddie': caddie(b, x, z, wp.facing || 0, wp.items ?? 6); return true;
    case 'speaker': speaker(b, x, z, wp.scale || 1.3, wp.y || 0); return true;
    case 'mic_stand': b.bill(x, 0, z, (c) => { c.strokeStyle = INK; c.lineWidth = 0.14; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -5); c.stroke(); O(c, '#555', C(c, 0, -5.3, 0.3)); }); return true;
    case 'gear': cooler(b, x, z); beachBag(b, x + 2.6, z + 0.6); ball(b, x + 5, z + 1); return true;
    case 'car_family': familyCar(b, x, z, wp.facing ?? 0, wp); return true;
    case 'plant': plant(b, x, z, wp.scale || 1); return true;
    case 'board_text': { const w = wp.w || 8, h = wp.h || 3; b.S.add([x, wp.y ?? 8, z], (ctx, cam) => texQuad(ctx, cam, [[x - w / 2, (wp.y ?? 8) + h, z + 0.2], [x + w / 2, (wp.y ?? 8) + h, z + 0.2], [x + w / 2, wp.y ?? 8, z + 0.2], [x - w / 2, wp.y ?? 8, z + 0.2]], tex('bt' + wp.text + wp.bg, 600, Math.round(600 * h / w), (g, ww, hh) => { g.fillStyle = wp.bg || '#2e5b46'; g.fillRect(0, 0, ww, hh); g.fillStyle = wp.color || '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; fitText(g, wp.text || '', ww * 0.9, Math.round(hh * 0.6), 800); g.fillText(wp.text || '', ww / 2, hh / 2); }))); return true; }
    case 'confetti_floor': { const r = rng('cf' + x); const bits = Array.from({ length: wp.n || 60 }, (_, i) => [x + r.range(-8, 8), z + r.range(-5, 5), PASTEL[i % 7], r() * 6]); b.bg((ctx, cam) => { for (const [px, pz, c, a] of bits) { const p = cam.proj([px, 0.02, pz]); if (p[2] < 0.5) continue; const s = cam.scale(p[2]); ctx.fillStyle = c; ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(a); ctx.fillRect(-0.15 * s, -0.06 * s, 0.3 * s, 0.12 * s); ctx.restore(); } }); return true; }
    case 'crowd_wall': crowd(b, wp); return true;
  }
  return false;
}
export function buildSet(S, env, night, o) {
  const b = B(S);
  (SETS[env] || SETS.salon_fete)(b, night, o || {});
  return b;
}
export const HAS_SET = (env) => !!SETS[env];
