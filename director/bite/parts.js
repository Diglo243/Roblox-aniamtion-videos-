/* Dents, éclats, étoile d'impact : communs aux formats « Bite » et « Claw ». */
'use strict';
const FPS = 30;
let TOOTHFX = null; // (hauteur) => dégradé : dents spéciales (lave, pierre…), sans sang
const TG = (t, ...cols) => TOOTHFX ? TOOTHFX(t) : G(0, t, ...cols);
/* ---------- dents ---------- */
function tooth(w, h, type, i) {
  const t = h, e = w / 2, g = TG(t, '#fff', '#fffdf4', '#efe6cc');
  if (type === 'sq') return P(rr(-e, -4, w, t + 2, 7), TG(t, '#fff', '#fff', '#ece8dc'), 6);
  if (type === 'mo') return P(`M${-e} -4L${-e - 1} ${t * .6}Q${-e + 2} ${t} ${-e * .3} ${t * .92}Q0 ${t * .84} ${e * .3} ${t * .95}Q${e} ${t} ${e} ${t * .55}L${e} -4Z`, g, 6);
  if (type === 'ser') { let d = `M${-e} -4`; for (let k = 1; k < 7; k++) d += `L${-e + e * k / 6.5 - (k % 2 ? 3.5 : 0)} ${t * k / 7}`; d += `L0 ${t}`; for (let k = 6; k > 0; k--) d += `L${e - e * k / 6.5 + (k % 2 ? 3.5 : 0)} ${t * k / 7}`; return P(d + `L${e} -4Z`, g, 5.5); }
  if (type === 'stub') return P(`M${-e} -4L${-e} ${t * .38}L${-e * .5} ${t * .2}L${-e * .1} ${t * .5}L${e * .3} ${t * .22}L${e * .6} ${t * .42}L${e} ${t * .18}L${e} -4Z`, TOOTHFX ? TOOTHFX(t) : '#c9b98a', 5);
  P(`M${-e} -4C${-e} ${t * .45} ${-e * .5} ${t * .8} ${-e * .1} ${t}C${e * .5} ${t * .75} ${e} ${t * .4} ${e} -4Z`, g, 5.5); L(`M${-e * .4} ${t * .12}Q${-e * .4} ${t * .4} ${-e * .1} ${t * .62}`, 3, '#d9cda6', .7);
}
function row(H, up, o) {
  const [[x0, y0], [x1, y1]] = up ? H.u : H.l, a = Math.atan2(y1 - y0, x1 - x0), len = Math.hypot(x1 - x0, y1 - y0), list = up ? H.tu : H.tl, d = up ? 1 : -1;
  at(x0, y0, () => {
    const lost = o.lost ? (up ? 3 : 2) : 0;
    c.fillStyle = '#e9707e'; c.beginPath(); c.moveTo(6, 0); list.forEach(([u, w]) => { c.lineTo(u * len - w / 2, d * 5); c.lineTo(u * len, d * 4); c.lineTo(u * len + w / 2, d * 15); }); c.lineTo(len, 0); c.fill();
    list.forEach(([u, w, h, ty], i) => { if (o.drop && up && i === 2) return; const st = i < lost; at(u * len, d * 2, () => { up || c.scale(1, -1); if (st && (h > 70 || i !== 1)) tooth(w * .9, Math.min(h, 60), 'stub', i); else if (!st) { tooth(w, h, ty, i); if (o.crack > .55 && i < 4) L(`M${-w * .1} 2l${w * .2} ${h * .2}l${-w * .25} ${h * .15}l${w * .2} ${h * .2}`, 3, '#2a0f12', ramp(o.crack, .55, .8)); } }); if (st && !TOOTHFX) L(`M${u * len - w * .3} 0v${d * (10 + 16 * rnd(i, 3))}M${u * len + w * .2} 0v${d * (8 + 20 * rnd(i, 4))}`, 7, BLOOD); });
    if (o.drop && up) { const [u, w] = list[2]; L(`M${u * len - 8} 2v16M${u * len + 7} 2v24`, 7, BLOOD); }
    L(`M-2 ${-d * 3}L${len + 4} ${-d * 3}`, 11, H.lip);
  }, a);
}

/* ---------- particules ---------- */
const fly = (vx, vy, t, g = 520) => [vx * (1 - Math.exp(-3.2 * t)) / 3.2, vy * (1 - Math.exp(-3.2 * t)) / 3.2 + g * t * t / 2];
const drop = (x, y, s, r, col = BLOOD) => at(x, y, () => P('M0 -13C4 -5 7 0 7 5C7 11 3 13 0 13C-3 13 -7 11 -7 5C-7 0 -4 -5 0 -13Z', col, 3), r, s);
const chip = (x, y, s, r, col) => at(x, y, () => P(new Path2D(`M${-s} ${-s * .8}L${s * .9} ${-s}L${s} ${s * .7}L${-s * .7} ${s}Z`), col, 2.6), r);
const miniTooth = (x, y, s, r, i) => at(x, y, () => { P(i % 3 ? 'M-6 -8H6V8H-6Z' : 'M-6 -7H6L1 12Z', '#fff', 3); P(i % 3 ? 'M-6 -8H6V-3L2 -5L-2 -2L-6 -4Z' : 'M-6 -7H6L5 -2L1 -4L-4 -1Z', BLOOD, 0); P(i % 3 ? 'M-6 -8H6V8H-6Z' : 'M-6 -7H6L1 12Z', null, 3); }, r, s);
function burst(f, t0, x, y, n, o) { const t = (f - t0) / FPS; if (t < 0 || t > 1.5) return; for (let i = 0; i < n; i++) { const a = rnd(i, t0) * 6.3, v = (o.v || 230) * (.25 + rnd(i, t0 + 1)), vx = Math.cos(a) * v * (o.sx || 1), vy = Math.sin(a) * v - (o.up || 60), [dx, dy] = fly(vx, vy, t), X = x + dx + (rnd(i, 9) - .5) * 40, Y = y + dy + (rnd(i, 10) - .5) * 30; if (Y > 820) continue; o.draw(X, Y, i, t, Math.atan2(vx, -(vy + 520 * t)) + Math.PI); } }

function burstStar(f, F, x, y, win) {
  const k = (f - F) / 6; if (k < 0 || k > 1) return; const pts = (R, r, n = 13) => { let d = ''; for (let i = 0; i < n * 2; i++) { const a = i * Math.PI / n + .15, q = i % 2 ? r : R * (.78 + .32 * rnd(i, 3)); d += (i ? 'L' : 'M') + Math.cos(a) * q + ' ' + Math.sin(a) * q; } return new Path2D(d + 'Z'); };
  at(x, y, () => { c.globalAlpha = k < .2 ? 1 : .75 * (1 - k); P(pts(80 + 75 * k, 38 + 14 * k), k < .5 ? '#ffd52e' : '#b9b4c8', 6); if (k < .75) E(0, 0, 32 - 12 * k, 32 - 12 * k, '#fffdf0', 0); c.globalAlpha = 1; }, 0, 1);
}

/* ---------- membres, icônes, tête articulée (communs claw / ram) ---------- */
function limb(a, b, r1, r2, col, S) { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l, d = new Path2D(); d.moveTo(a[0] + nx * r1, a[1] + ny * r1); d.quadraticCurveTo((a[0] + b[0]) / 2 + nx * (r1 + r2) * .56, (a[1] + b[1]) / 2 + ny * (r1 + r2) * .56, b[0] + nx * r2, b[1] + ny * r2); const an = Math.atan2(dy, dx); d.arc(b[0], b[1], r2, an + Math.PI / 2, an - Math.PI / 2, true); d.quadraticCurveTo((a[0] + b[0]) / 2 - nx * (r1 + r2) * .56, (a[1] + b[1]) / 2 - ny * (r1 + r2) * .56, a[0] - nx * r1, a[1] - ny * r1); d.arc(a[0], a[1], r1, an - Math.PI / 2, an + Math.PI / 2, true); P(d, col, 5); return { an, l, d }; }
const shade = (hex, k) => { const n = parseInt(hex.slice(1), 16), q = [n >> 16, n >> 8 & 255, n & 255].map(v => Math.round(clamp(v * k, 0, 255))); return `rgb(${q})`; };
/* à appeler dans le repère « d » de la tête ; a = ouverture de la bouche, S = état de l'œil, extra = dessins fixés au crâne */
function headRig(B, a, S, extra) {
  const rot = (r, fn) => { c.save(); c.translate(...B.h); c.rotate(r * D2R); c.translate(-B.h[0], -B.h[1]); fn(); c.restore(); };
  const ua = a - B.su, la = -a * 1.15 - B.sl, rp = (x, y, r) => { const dx = x - B.h[0], dy = y - B.h[1], q = r * D2R; return [B.h[0] + dx * Math.cos(q) - dy * Math.sin(q), B.h[1] + dx * Math.sin(q) + dy * Math.cos(q)]; }, mx = (a1, b1, q) => a1.map((v, i) => lerp(v, b1[i], q));
  const u0 = rp(...B.u[0], ua), u1 = rp(...B.u[1], ua), l0 = rp(...B.l[0], la), l1 = rp(...B.l[1], la); { P(new Path2D(`M${mx(u0, u1, .16)}L${u1}L${B.h}L${l1}L${mx(l0, l1, .16)}Z`), GX(u0[0], 0, u1[0], 0, '#6b0d26', '#2c0410'), 0); P(new Path2D(`M${mx(l0, l1, .25)}Q${(l0[0] + l1[0]) / 2 + 10} ${(l0[1] + l1[1]) / 2 - 36} ${l1}Z`), '#e9707e', 0); P(new Path2D(`M${u1}L${B.h[0] + 40} ${B.h[1] + 6}L${l1}Z`), '#8f4354', 6); }
  rot(la, () => { if (B.tl.length) row(B, false, {}); B.lower(); L(`M${B.l[0]}L${B.l[1]}`, 11, B.lip); });
  rot(ua, () => { if (B.tu.length) row(B, true, {}); B.upper(S); L(`M${B.u[0]}L${B.u[1]}`, 11, B.lip); extra && extra(); });
}
const sweatDrop = (B, f) => (dx, dy, q, zz = 1) => q > 0 && at(B.sweat[0] + dx, B.sweat[1] + dy + 10 * Math.sin(f * .12 + dx), () => { P('M4 -26C12 -12 16 -4 16 5C16 15 8 21 0 21C-9 21 -16 14 -16 5C-16 -6 -4 -14 4 -26Z', '#6fcaf7', 5.5); E(-4, 6, 4, 7, '#ddf5ff', 0); }, .1, 1.15 * zz * outk(q));
/* ---------- destruction : fissures et morceaux partagent la même géométrie ---------- */
const SEC = 9, RAD = [0, 74, 158, 420];
const fx = (it, j, k) => { const a = 1.35 + (j % (SEC + 1)) * (3.6 / SEC) + (j && j < SEC ? (rnd(j, it.rx) - .5) * .26 : 0) + (k ? (rnd(j, k * 7 + it.rx) - .5) * .2 : 0), r = RAD[k] * (k && k < 3 ? .82 + .36 * rnd(j, k + it.rx) : 1); return [it.rx - 8 + Math.cos(a) * r, it.iy + Math.sin(a) * r]; };
function cracks(it, p) { if (p <= 0) return; inside(it.sil, () => { for (let j = 0; j <= SEC; j++) { const L1 = p * 1.25 - rnd(j, 3) * .28; if (L1 <= 0) continue; const a = fx(it, j, 0), b = fx(it, j, 1), e = fx(it, j, 2), z = fx(it, j, 3), k1 = ramp(L1, 0, .35), k2 = ramp(L1, .35, .7), k3 = ramp(L1, .7, 1.2); let d = `M${a}`; const seg = (u, v, k, s) => { const m = [lerp(u[0], v[0], .5 * k) + (rnd(j, s) - .5) * 16 * k, lerp(u[1], v[1], .5 * k) + (rnd(j, s + 1) - .5) * 16 * k]; d += `L${m}L${lerp(u[0], v[0], k)} ${lerp(u[1], v[1], k)}`; }; seg(a, b, k1, 1); if (k2) seg(b, e, k2, 4); if (k3) seg(e, z, k3 * .45, 7); L(d, 8, it.in[0], .75); L(d, 4.5, '#1a0f22'); } if (p > .4) for (let j = 0; j < SEC; j++) if (rnd(j, 12) < p * .8) L(`M${fx(it, j, 1)}L${fx(it, j + 1, 1)}`, 4.5, '#1a0f22'); if (p > .55) for (let j = 0; j < SEC; j++) if (rnd(j, 13) < p * .55) L(`M${fx(it, j, 2)}L${fx(it, j + 1, 2)}`, 4.5, '#1a0f22'); E(it.rx, it.iy, 14 + 18 * p, 20 + 22 * p, '#1a0f22', 0); }); }
function pieces(it, g, ox, GY) {
  if (g > 34) return;
  const one = (pts, id) => { const cx = pts.reduce((s, q) => s + clamp(q[0], -125, 125), 0) / pts.length, cy = pts.reduce((s, q) => s + clamp(q[1], -240, 0), 0) / pts.length, d = Math.hypot(cx - it.rx, cy - it.iy), t = g / FPS, v = 620 * Math.exp(-d / 330), ux = (cx - it.rx - 60) / (d + 70), uy = (cy - it.iy) / (d + 50), [dx, dy] = fly(ux * v - 90, uy * v - 190 - 170 * rnd(id, 3), t * 1.15, 1500), pth = new Path2D(`M${pts.map(q => q.map(v => v.toFixed(1)).join(' ')).join('L')}Z`);
    if (cy + dy > 330) return; c.save(); c.translate(ox + cx + dx, GY + cy + dy); c.rotate((rnd(id, 5) - .6) * t * 9); c.translate(-cx, -cy); c.save(); c.clip(pth); it.draw(it.sil); inside(it.sil, () => { L(new Path2D(pth), 20, it.in[1]); L(new Path2D(pth), 9, it.in[0]); }); P(it.sil, null, 6); c.restore(); inside(it.sil, () => L(new Path2D(pth), 4.5)); c.restore(); };
  for (let k = 2; k >= 0; k--) for (let j = 0; j < SEC; j++) one(k ? [fx(it, j, k), fx(it, j + 1, k), fx(it, j + 1, k + 1), fx(it, j, k + 1)] : [fx(it, j, 0), fx(it, j, 1), fx(it, j + 1, 1)], j + k * 20);
}
const STAR = 'M0 -14L4.2 -4.6L14 -4.2L6.4 2.2L9 12L0 6.4L-9 12L-6.4 2.2L-14 -4.2L-4.2 -4.6Z';
function dizzy(x, y, f, k, s = 1) { if (k <= 0) return; for (let i = 0; i < 5; i++) { const a = f * .16 + i * 1.257; at(x + Math.cos(a) * 82 * s, y + Math.sin(a) * 20 * s, () => P(STAR, i % 2 ? '#ffe13a' : '#fff', 3), a, (1.15 + .3 * Math.sin(a)) * s * k); } }
