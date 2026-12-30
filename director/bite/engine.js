/* Mise en scène : tout est fonction du numéro d'image (30 i/s). EP (episode.js) = { lang, end, loop, champs:[{ id, name, rungs:[[début, morsure]...], fail }] } */
'use strict';
const TIP = 338, AX = 483, FPS = 30;
let DUR, N, FLAT = [], ECG = [], JAR0 = [];
const LG = () => EP.lang || 'en';
function build() {
  let jar = 0; EP.champs.forEach((ch, ci) => { JAR0[ci] = jar; const e = EP.champs[ci + 1] ? EP.champs[ci + 1].rungs[0][0] : EP.loop; ch.rungs.forEach(([s, C], i) => { const last = i === ch.rungs.length - 1; FLAT.push({ ci, ch, i, s, C, last, end: last ? e : ch.rungs[i + 1][0], it: ITEMS[EP.items[i]], fail: last && ch.fail, n0: i ? 0 : Math.max(0, C - s - 18) }); }); jar += ch.fail ? 3 : 1; });
  N = EP.end; DUR = N / FPS;
  let ph = .3; for (let f = -100; f < N + 1; f++) { const e = excite(f); for (let k = 0; k < 4; k++) { ph += lerp(1 / 25.5, 1 / 10, e) / 4; const p = ph % 1, b = Math.exp(-(((p - .12) / .022) ** 2)) * lerp(10, 24, e) - Math.exp(-(((p - .17) / .02) ** 2)) * lerp(3, 14, e) + Math.exp(-(((p - .36) / .06) ** 2)) * 2; ECG.push(b + (e > .55 ? (rnd(f, k) - .5) * 9 * e : 0)); } }
}
const rungAt = f => { let r = FLAT[0]; for (const q of FLAT) if (q.s <= f) r = q; return f >= EP.loop ? { ...FLAT[0], s: EP.loop, C: EP.loop + 60, ci: 0, n0: 40, loop: 1 } : r; };
const rise = p => 1 - (1 - p) ** 1.45;
function prog(R, f) { return ramp(f, R.s + R.n0 + 9, R.C - 2); }
const smax = R => R.it.gore ? .42 : clamp((R.C - R.s - R.n0 - 20) / 52);
function strain(R, f) { return f >= R.C ? (R.fail ? 1 : smax(R) * (1 - ramp(f, R.C, R.C + 8))) : smax(R) * rise(prog(R, f)); }
function excite(f) { if (f < 0) return 0; const R = rungAt(f); if (R.loop) return 0; if (R.fail && f >= R.C) return 1; if (R.last && f >= R.C) return .8; const s = strain(R, f); return s > .5 && !R.it.gore ? ramp(s, .5, .9) : 0; }
const zoomOf = (R, f) => { const m = 1 + (R.it.gore ? .21 : .3 * clamp((R.C - R.s - R.n0 - 20) / 60)); if (f < R.C) return lerp(1, m, rise(prog(R, f))); return R.fail ? lerp(m + .05, 1, smooth(ramp(f, R.C + 7, R.C + 19))) : lerp(m, 1, smooth(ramp(f, R.C, R.C + 9))); };
/* angle de la mâchoire haute (la basse = ×1,15) */
function jaw(R, f) {
  const k = HEADS[R.ch.id].f, m = f - R.s - R.n0, ct = R.it.a * k, op = ct + 7 * k, st = strain(R, f);
  if (R.loop) return 16 * k * Math.abs(Math.cos((f - R.s) * .13)) + 3;
  if (m < 0) return lerp(20, 5, smooth(ramp(f, R.s + 1, R.s + R.n0 * .55))) * k + 6 * k * smooth(ramp(m, -5, 0));
  if (f < R.C - 2) { const a = m < 4 ? lerp(R.i ? 6 : 9, op, outk(m / 4)) : lerp(op, ct, smooth(ramp(m, 4, 8))); return a * (1 - (R.it.snd === 'soft' ? .45 : .2) * smooth(prog(R, f))) + (st > .2 ? (rnd(f, 1) - .5) * 1.6 * st : 0); }
  if (R.fail) return f < R.C ? ct * .75 : lerp(ct * .75, Math.max(21, ct + 5) * k, outk(ramp(f, R.C - 1, R.C + 3))) + Math.sin(f * 1.1) * 2 * Math.exp(-(f - R.C) / 14);
  if (f < R.C) return ct * (f - R.C + 2 ? .22 : .6);
  if (R.last && !R.ch.fail) { const g = f - R.C; return g < 38 ? (g < 5 ? 0 : 3.2 * k * Math.abs(Math.sin((g - 5) * .16))) : lerp(3, 12 * k, outk(ramp(g, 38, 42))) - 3 * smooth(ramp(g, 44, 60)); }
  return f < R.C + 5 ? 0 : 6.5 * k * Math.abs(Math.sin((f - R.C - 5) * .3));
}
const wob = f => ({ x: Math.sin(f * .07) * 1.6, y: Math.sin(f * .105) * 1.8 });
function pose(R, f) { const a = jaw(R, f), w = wob(f), s = strain(R, f); let x = w.x, y = w.y; if (f < R.C && s > .25) { x += (rnd(f, 5) - .5) * 5 * s; y += (rnd(f, 6) - .5) * 4 * s; } if (R.fail && f >= R.C) x += 20 * outk(ramp(f, R.C, R.C + 4)); else if (f >= R.C - 2) x -= 7 * Math.sin(Math.PI * ramp(f, R.C - 2, R.C + 9)); return { a, x, y, tilt: R.fail && f >= R.C ? 3 * ramp(f, R.C, R.C + 4) : 0 }; }
/* point tête → écran */
function scr(H, po, part, x, y) { const r = (part === 'u' ? po.a + po.tilt - H.su : -po.a * 1.15 - H.sl) * D2R, dx = x - H.h[0], dy = y - H.h[1], X = H.h[0] + dx * Math.cos(r) - dy * Math.sin(r), Y = H.h[1] + dx * Math.sin(r) + dy * Math.cos(r); const q = .54 * (H.z || 1); return [100 + po.x + (H.ox || 0) + X * q, 200 + po.y + (H.oy || 0) + Y * q]; }

/* ---------- dents ---------- */
function tooth(w, h, type, i) {
  const t = h, e = w / 2, g = G(0, t, '#fff', '#fffdf4', '#efe6cc');
  if (type === 'sq') return P(rr(-e, -4, w, t + 2, 7), G(0, t, '#fff', '#fff', '#ece8dc'), 6);
  if (type === 'mo') return P(`M${-e} -4L${-e - 1} ${t * .6}Q${-e + 2} ${t} ${-e * .3} ${t * .92}Q0 ${t * .84} ${e * .3} ${t * .95}Q${e} ${t} ${e} ${t * .55}L${e} -4Z`, g, 6);
  if (type === 'ser') { let d = `M${-e} -4`; for (let k = 1; k < 7; k++) d += `L${-e + e * k / 6.5 - (k % 2 ? 3.5 : 0)} ${t * k / 7}`; d += `L0 ${t}`; for (let k = 6; k > 0; k--) d += `L${e - e * k / 6.5 + (k % 2 ? 3.5 : 0)} ${t * k / 7}`; return P(d + `L${e} -4Z`, g, 5.5); }
  if (type === 'stub') return P(`M${-e} -4L${-e} ${t * .38}L${-e * .5} ${t * .2}L${-e * .1} ${t * .5}L${e * .3} ${t * .22}L${e * .6} ${t * .42}L${e} ${t * .18}L${e} -4Z`, '#c9b98a', 5);
  P(`M${-e} -4C${-e} ${t * .45} ${-e * .5} ${t * .8} ${-e * .1} ${t}C${e * .5} ${t * .75} ${e} ${t * .4} ${e} -4Z`, g, 5.5); L(`M${-e * .4} ${t * .12}Q${-e * .4} ${t * .4} ${-e * .1} ${t * .62}`, 3, '#d9cda6', .7);
}
function row(H, up, o) {
  const [[x0, y0], [x1, y1]] = up ? H.u : H.l, a = Math.atan2(y1 - y0, x1 - x0), len = Math.hypot(x1 - x0, y1 - y0), list = up ? H.tu : H.tl, d = up ? 1 : -1;
  at(x0, y0, () => {
    const lost = o.lost ? (up ? 3 : 2) : 0;
    c.fillStyle = '#e9707e'; c.beginPath(); c.moveTo(6, 0); list.forEach(([u, w]) => { c.lineTo(u * len - w / 2, d * 5); c.lineTo(u * len, d * 4); c.lineTo(u * len + w / 2, d * 15); }); c.lineTo(len, 0); c.fill();
    list.forEach(([u, w, h, ty], i) => { if (o.drop && up && i === 2) return; const st = i < lost; at(u * len, d * 2, () => { up || c.scale(1, -1); if (st && (h > 70 || i !== 1)) tooth(w * .9, Math.min(h, 60), 'stub', i); else if (!st) { tooth(w, h, ty, i); if (o.crack > .55 && i < 4) L(`M${-w * .1} 2l${w * .2} ${h * .2}l${-w * .25} ${h * .15}l${w * .2} ${h * .2}`, 3, '#2a0f12', ramp(o.crack, .55, .8)); } }); if (st) L(`M${u * len - w * .3} 0v${d * (10 + 16 * rnd(i, 3))}M${u * len + w * .2} 0v${d * (8 + 20 * rnd(i, 4))}`, 7, BLOOD); });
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

/* ---------- décor et tableau de bord (fixes) ---------- */
function backdrop(H, z) {
  c.fillStyle = RG(235, 470, 620, H.bg[0], H.bg[1], H.bg[2]); c.fillRect(0, 0, W, 770); const zz = 1 + (z - 1) * .3;
  c.save(); c.translate(240, 483); c.scale(zz, zz); c.translate(-240, -483); for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#ffffff0a' : '#0000100a'; c.fillRect(Math.floor(rnd(i, 1) * 10) * 64 - 1, Math.floor(rnd(i, 2) * 13) * 64 - 25, 64, 64); }
  for (let i = -1; i < 11; i++) L(`M${i * 64 - 1} -60V800`, 2, '#fff', .15); for (let i = -1; i < 14; i++) L(`M-60 ${i * 64 - 25}H640`, 2, '#fff', .15); c.restore();
}
function burstStar(f, F, x, y, win) {
  const k = (f - F) / 6; if (k < 0 || k > 1) return; const pts = (R, r, n = 13) => { let d = ''; for (let i = 0; i < n * 2; i++) { const a = i * Math.PI / n + .15, q = i % 2 ? r : R * (.78 + .32 * rnd(i, 3)); d += (i ? 'L' : 'M') + Math.cos(a) * q + ' ' + Math.sin(a) * q; } return new Path2D(d + 'Z'); };
  at(x, y, () => { c.globalAlpha = k < .2 ? 1 : .75 * (1 - k); P(pts(80 + 75 * k, 38 + 14 * k), k < .5 ? '#ffd52e' : '#b9b4c8', 6); if (k < .75) E(0, 0, 32 - 12 * k, 32 - 12 * k, '#fffdf0', 0); c.globalAlpha = 1; }, 0, 1);
}
function hud(R, f) {
  const H = HEADS[R.ch.id], n = f - R.s, failed = R.fail && f >= R.C, done = !R.fail && f >= R.C, pop = 1 + .16 * (1 - outk(ramp(n, 0, 5)));
  T((EP.names[LG()][R.ch.id] + ' VS').toUpperCase(), 288, 111, 27, '#ffe23d', { w: 9, max: 420 });
  T(R.it[LG()], 288, 158, 64, failed ? '#ff4b5e' : '#fff', { s: pop * (failed ? 1 + .12 * (1 - ramp(f, R.C, R.C + 6)) : 1), r: -.02, max: 484, w: 18, shadow: 4 });
  for (let i = 0; i < 10; i++) {
    const cur = i === R.i, ok = i < R.i || (cur && done); let col = ok ? '#fff' : cur ? (failed ? '#f0344b' : '#ffe13a') : '#14143a99', s = cur && !failed && !done ? 1.22 : 1; if (cur && done) s = 1 + .85 * (1 - ramp(f, R.C, R.C + 8)); if (cur && failed) s = 1.3;
    at(139 + i * 33.1, 217, () => { P(ICON, col, 3.6); if (cur && failed) L('M1 -14L-3 -6L3 -1L-2 6L1 12', 3); }, 0, s);
  }
  // plateau
  c.fillStyle = G(760, 1024, '#f3ead7', '#d9cbae', '#c5b28f'); c.fillRect(0, 760, W, 264); c.fillStyle = '#fff8'; c.fillRect(0, 762, W, 5); L('M-5 760H600', 4);
  // bocal
  const base = R.loop ? 0 : JAR0[R.ci]; let nj = base, popj = 1; const add = R.fail ? [17, 20, 23] : R.last && !R.ch.fail ? [47] : []; add.forEach(q => { if (f >= R.C + q) { nj++; popj = 1 + .25 * (1 - ramp(f, R.C + q, R.C + q + 4)); } });
  const jar = 'M47 661H132C139 668 139 676 139 684V748Q139 764 124 764H55Q40 764 40 748V684C40 676 40 668 47 661Z'; P(jar, H.bg[0] + '55', 0); c.fillStyle = '#ffffff22'; c.fill(PP(jar));
  inside(jar, () => { const lv = Math.min(24, nj * 2.2); if (nj) { c.fillStyle = '#d3182f99'; c.beginPath(); c.moveTo(38, 766); c.lineTo(38, 764 - lv * .4); c.quadraticCurveTo(100, 768 - lv, 141, 758 - lv); c.lineTo(141, 766); c.fill(); }
    for (let i = 0; i < nj; i++) { const ly = Math.floor(i / 5), q = i % 5; miniTooth(56 + q * 17 + (ly % 2) * 7 + rnd(i, 1) * 5, 753 - ly * 14 - rnd(i, 2) * 6, 1, rnd(i, 3) * 6, i); } });
  if (R.fail) add.forEach((q, i) => { const k = ramp(f, R.C + q - 9, R.C + q); if (k > 0 && k < 1) miniTooth(lerp(150 - i * 25, 90, k), lerp(560, 740, k * k), 1.1, f * .3 + i, i + 1); });
  P(jar, null, 5); P(rr(46, 645, 87, 16, 6), '#ffffff55', 5); L('M52 684V726', 5, '#fff', .75); T('x' + nj, 152, 717, 27, '#fff', { align: 'left', w: 8, s: popj });
  // moniteur radio
  const s = strain(R, f), red = failed || (s > .42 && f < R.C) || (R.last && !R.ch.fail && f >= R.C + 38), bl = .5 + .5 * Math.sin(f * .55);
  P(rr(23, 779, 490, 133, 17), G(779, 912, '#ff978b', '#c23a55'), 5); const sc = rr(31, 787, 474, 117, 10); P(sc, '#07140f', 4);
  c.save(); c.clip(sc); if (red) { c.fillStyle = `rgba(200,24,48,${failed ? .2 + .25 * bl : .12 + .16 * s})`; c.fillRect(20, 780, 500, 140); }
  const hurt = failed ? 1 : f < R.C ? s : 0, brk = failed ? 3 : R.last && !R.ch.fail && f >= R.C + 38 ? 2 : 0;
  for (let i = 0; i < 11; i++) {
    const z = i > 5 && i < 9, b = brk && i > 5 && i < 6 + brk; at(56 + i * 41.6, 868, () => {
      const t = 'M-17 -20C-18 -32 -6 -32 0 -27C6 -32 18 -32 17 -20C17 -4 14 12 13 32H5C5 14 3 2 0 2C-3 2 -5 14 -5 32H-13C-14 12 -17 -4 -17 -20Z';
      if (b) { P('M-15 -4L-6 -9L2 -3L9 -9L15 -4C15 10 13 20 13 32H5C5 14 3 4 0 4C-3 4 -5 14 -5 32H-13C-13 20 -15 10 -15 -4Z', `rgba(240,30,60,${.35 + .5 * bl})`, 2.4, '#ff9aa8'); at((i - 7) * 5, -14 - 3, () => P('M-17 -8C-16 -22 -6 -20 0 -15C6 -20 18 -20 16 -6L9 2L2 -4L-7 3Z', '#2c6b57aa', 2.4, '#8ff0c4'), (i - 7) * .2 + .1); return; }
      P(t, red ? '#4d6b5f99' : '#2c6b5799', 2.4, red ? '#b9e8d2' : '#8ff0c4'); L('M-8 24L-5 0L0 -13L5 0L8 24', 3, z && hurt > .35 ? '#ff3b55' : '#4766b8', z && hurt > .35 ? .5 + .5 * bl : .85);
      if (z && hurt > .7) L('M2 -28L-4 -20L4 -13L-2 -6', 3, '#fff', ramp(hurt, .7, .8));
    });
  }
  c.beginPath(); for (let x = 0; x <= 466; x += 1.25) { const j = Math.round((f + 100) * 4 - (466 - x) / 1.25), v = ECG[clamp(j, 0, ECG.length - 1)]; x ? c.lineTo(34 + x, 819 - v) : c.moveTo(34, 819 - v); } c.lineWidth = 3; c.lineJoin = 'round'; c.strokeStyle = red ? '#ff4560' : '#3ff0a5'; c.stroke();
  P('M31 787H165L118 904H31Z', '#ffffff12', 0); c.restore();
}
function wipe(f) {
  for (const S of [...EP.champs.slice(1).map(q => q.rungs[0][0]), EP.loop]) {
    const k = f <= S ? smooth(ramp(f, S - 9, S - 2)) : 1 - smooth(ramp(f, S + 1, S + 7)); if (k <= 0 || f < S - 9 || f > S + 7) continue;
    for (const d of [1, -1]) { // dents du haut puis du bas, emboîtées
      c.save(); if (d < 0) { c.translate(0, 1024); c.scale(1, -1); } const e = lerp(-90, d > 0 ? 478 : 494, k), ph = d > 0 ? 45 : 2;
      for (let i = -1; i < 8; i++) { const x = ph + i * 86; P(`M${x - 33} ${e - 12}C${x - 28} ${e + 26} ${x - 10} ${e + 44} ${x} ${e + 62}C${x + 10} ${e + 44} ${x + 28} ${e + 26} ${x + 33} ${e - 12}Z`, G(e - 10, e + 62, '#fff6dc', '#ffffff', '#f3e8cc'), 5); }
      let s = `M-20 -20V${e}`; for (let i = -1; i < 8; i++) { const x = ph + i * 86; s += `L${x - 43} ${e + 10}Q${x - 24} ${e + 6} ${x} ${e - 14}Q${x + 24} ${e + 6} ${x + 43} ${e + 10}`; } P(new Path2D(s + `L620 ${e}V-20Z`), G(e - 330, e, '#7b0f22', '#8d1528', '#e23a55'), 5); c.restore();
    }
  }
}

/* ---------- image ---------- */
function frame(f) {
  f = Math.round(f); const R = rungAt(f), H = HEADS[R.ch.id], it = R.it, z = zoomOf(R, f), po = pose(R, f), s = strain(R, f), m = f - R.s - R.n0, p = prog(R, f), failed = R.fail && f >= R.C, crunched = !R.fail && f >= R.C, g = f - R.C;
  c.setTransform(K, 0, 0, K, 0, 0); backdrop(H, z);
  c.save(); const sh = g >= 0 && g < 9 ? (R.fail ? 9 : 4 * (.4 + smax(R))) * (1 - g / 9) : 0; c.translate(240 + (rnd(f, 41) - .5) * sh * 2, 483 + (rnd(f, 42) - .5) * sh * 2); c.scale(z, z); c.translate(-240, -483);
  const headSpace = (rot, fn, ox = 1) => { c.save(); c.translate(100 + po.x * ox + (H.ox || 0), 200 + po.y * ox + (H.oy || 0)); c.scale(.54 * (H.z || 1), .54 * (H.z || 1)); c.translate(...H.h); c.rotate(rot * D2R); c.translate(-H.h[0], -H.h[1]); fn(); c.restore(); };
  const dropT = R.last && !R.ch.fail && g >= 38;
  headSpace(0, () => H.body(), .4);
  // intérieur de la bouche
  const u0 = scr(H, po, 'u', ...H.u[0]), u1 = scr(H, po, 'u', ...H.u[1]), l0 = scr(H, po, 'l', ...H.l[0]), l1 = scr(H, po, 'l', ...H.l[1]), hh = scr(H, po, 'u', ...H.h), mix = (a, b, k) => a.map((v, i) => lerp(v, b[i], k)), pt = a => a.map(v => v.toFixed(1)).join(' ');
  P(new Path2D(`M${pt(mix(u0, u1, .2))}L${pt(u1)}L${pt(hh)}L${pt(l1)}L${pt(mix(l0, l1, .2))}Z`), GX(u0[0], 0, u1[0], 0, '#6b0d26', '#2c0410'), 0);
  P(new Path2D(`M${pt(mix(l0, l1, .3))}Q${(l0[0] + l1[0]) / 2 + 10} ${(l0[1] + l1[1]) / 2 - 24} ${pt(l1)}Z`), '#e9707e', 0);
  // objet
  let ix = TIP - 235 * .62 ** Math.max(0, m); if (m < 0) ix = -200; const stay = R.end - (R.last ? -20 : R.it.gore ? 4 : 5);
  if (failed) ix -= 10 * outk(ramp(f, R.C, R.C + 4)); if (crunched) ix -= 24 * outk(ramp(g, 0, 5)); if (crunched && f > stay) ix -= 60 * (f - stay) ** 1.35; if (R.fail && f < R.C && s > .3) ix += (rnd(f, 8) - .5) * 3 * s;
  if (m >= 0) drawItem(it, ix, AX, { q: f < R.C ? smooth(p) : R.fail ? 1 : .4, crack: smax(R) * 1.1 * p + (smax(R) < .3 ? p * .4 : 0) + (failed ? .4 : 0), broken: crunched, after() {
    if (it.gore && !crunched && p > .35) for (let i = 0; i < 5; i++) { const h = ramp(p, .35 + i * .07, 1) * (18 + 26 * rnd(i, 2)); L(`M${-108 + i * 9} ${24 + i % 2 * 3}v${h}`, 4.5, BLOOD); }
    if (it.gore && crunched) { P('M-134 -32L-112 -20L-126 -8L-104 4L-124 14L-110 30L-138 34C-146 10 -146 -10 -134 -32Z', BLOOD, 4); P('M-134 -14L-120 -8L-130 4L-116 10L-132 16Z', BLOOD2, 0); const h = 70 * outk(ramp(g, 2, 14)); L(`M-122 18v${h}`, 7, BLOOD); E(-122, 20 + h, 5.5, 8, BLOOD, 0); }
    if (failed) { const y = it.sil(1), top = { walnut: -56, femur: -30, shell: -46, brick: -44, ball: -69, pipe: -34 }[EP.items[R.i]] || -40; inside(y, () => { L(`M-125 ${top + 2}L-50 ${top + 6}`, 16, BLOOD); L(`M-112 ${top}v28M-92 ${top}v20M-72 ${top}v34M-60 ${top}v18`, 8, BLOOD); }); }
  } });
  // membrane de joue, mâchoires
  const memb = new Path2D(`M${pt(u1)}Q${pt(mix(u1, l1, .5).map((v, i) => v - (i ? 0 : 6)))} ${pt(l1)}L${pt(hh)}Z`), nk = [hh[0] + 26, hh[1] + 3]; P(new Path2D(`M${pt(u1)}L${pt(nk)}L${pt(l1)}Z`), '#8f4354', 0); P(memb, '#b85a6c', 3.6);
  const tdmg = f < R.C ? s * (it.gore ? 0 : 1) : 0, S = { strain: failed ? .35 : f < R.C ? s : 0, mode: failed ? 'pain' : (g > 6 && g < 11 && R.i % 3 === 1) || (R.i === 0 && m < -4 && m > -9) ? 'blink' : 'open' };
  headSpace(-po.a * 1.15 - H.sl, () => { row(H, false, { lost: failed, crack: tdmg }); H.lower(); L(`M${H.l[0].join(' ')}L${H.l[1].join(' ')}`, 11, H.lip); });
  headSpace(po.a + po.tilt - H.su, () => {
    row(H, true, { lost: failed, crack: tdmg, drop: dropT }); H.upper(S); L(`M${H.u[0].join(' ')}L${H.u[1].join(' ')}`, 11, H.lip);
    const vs = failed ? 1 - ramp(g, 18, 30) * .7 : f < R.C ? ramp(s, .6, .75) : 0; if (vs > 0) L(`M${H.vein[0] - 26} ${H.vein[1] - 10}l22 8l14 -26M${H.vein[0] - 4} ${H.vein[1] - 2}l8 30M${H.vein[0] + 4} ${H.vein[1] - 12}l26 -4`, 6, '#d8334c', vs);
    const sw = (dx, dy, k, z = 1) => k > 0 && at(H.sweat[0] + dx, H.sweat[1] + dy + 10 * Math.sin(f * .12 + dx), () => { P('M4 -26C12 -12 16 -4 16 5C16 15 8 21 0 21C-9 21 -16 14 -16 5C-16 -6 -4 -14 4 -26Z', '#6fcaf7', 5.5); E(-4, 6, 4, 7, '#ddf5ff', 0); }, .1, z * outk(k));
    if (failed) sw(-90, 60, 1, 1.05); else if (f < R.C || dropT) { const q = dropT ? .4 : s; sw(0, 0, ramp(q, .3, .38)); sw(22, 48, ramp(q, .6, .68), .9); sw(48, 6, ramp(q, .85, .92), .85); }
  });
  // fil de sang + dent pendante
  if (failed && g > 1) { const a = scr(H, po, 'u', H.u[0][0] + 22, H.u[0][1] + 16), e = [Math.min(ix - 22, a[0] - 6), AX - 28 + 4 * Math.sin(f * .3)]; L(`M${pt(a)}L${pt(e)}`, 6, BLOOD); L(`M${pt(a)}L${pt(e)}`, 2.5, '#ff8b98'); miniTooth(e[0], e[1] + 8, 1.35, .35, 1); }
  // éclats
  if (!it.gore && it.snd !== 'soft' && f < R.C && p > .15) for (let i = 0; i < 14; i++) { const t0 = R.s + R.n0 + 12 + i * 6; if (t0 < R.C - 3 && f >= t0) { const t = (f - t0) / FPS, [dx, dy] = fly((rnd(i, 31) - .6) * 90, -30, t); if (dy < 330) chip(262 + rnd(i, 32) * 40 + dx, 500 + dy, 4 + rnd(i, 33) * 3, f * .15 + i, it.chip[i % 3]); } }
  if (crunched) { if (it.gore) burst(f, R.C, 236, 470, 32, { v: 430, up: 90, draw: (x, y, i, t, r) => i % 9 ? drop(x, y, .55 + rnd(i, 5) * .6, r, it.chip[i % 3]) : chip(x, y, 7, t * 5 + i, '#ffd9cf') }); else burst(f, R.C, 252, 478, it.snd === 'soft' ? 12 : 24, { v: 210, up: 40, draw: (x, y, i, t) => chip(x, y, 4 + rnd(i, 5) * 6, i + t * 5, it.chip[i % 3]) }); if (R.last && !R.ch.fail) burstStar(f, R.C, 245, AX, 1); }
  if (failed) { burst(f, R.C, 250, 462, 18, { v: 480, up: 80, draw: (x, y, i, t, r) => drop(x, y, .6 + rnd(i, 5) * .7, r) }); burst(f, R.C, 250, 462, 8, { v: 460, up: 110, draw: (x, y, i, t) => miniTooth(x, y, 1.2, i + t * 6, i) }); burstStar(f, R.C, 245, AX); }
  if (dropT && g < 47) { const t = (g - 38) / 9, a = scr(H, po, 'u', H.u[0][0] + 110, H.u[0][1] + 60); at(lerp(a[0], 95, t), lerp(a[1], 660, t * t) - 60 * Math.sin(Math.PI * t), () => { tooth(46, 84, 'fang'); P('M-23 -6H23L20 10L8 4L-4 12L-16 5L-23 10Z', BLOOD, 5); }, t * 5, .56); }
  c.restore(); hud(R, f); wipe(f);
}
async function init(ov) { Object.assign(EP, ov || {}); const cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d'); await document.fonts.load('900 semi-expanded 40px Archivo', 'AÉ'); build(); return N; }
const grab = (f, q = .93) => { frame(f); return document.getElementById('c').toDataURL('image/jpeg', q).split(',')[1]; };
const events = () => ({ dur: DUR, rungs: FLAT.map(R => ({ s: R.s / FPS, n0: R.n0 / FPS, C: R.C / FPS, i: R.i, first: !R.i, last: R.last, fail: !!R.fail, end: R.end / FPS, snd: R.it.snd, smax: smax(R), voice: HEADS[R.ch.id].voice })), wipes: [...EP.champs.slice(1).map(q => q.rungs[0][0]), EP.loop].map(x => x / FPS) });
