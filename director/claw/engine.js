/* « Claw Test » : la patte accroche l'objet à gauche et le lacère en tirant vers elle. Tout est fonction du numéro d'image (30 i/s).
   EP (episode.js) = { items:[…], champs:[{ id, stop }] } : stop = rang de l'objet qui casse les griffes (absent = gagne tout). La chronologie est calculée ici. */
'use strict';
let DUR, N, LOOP, FLAT = [], WAVE = [];
const OX = 188, OY = 737, ANG = 17 * D2R, M = [Math.cos(ANG), Math.sin(ANG)], NV = [-M[1], M[0]], A0 = [44, 566], RUN = 300;
const SH = [566, 612], HEADAT = [462, 428];
function build() {
  let f = 0, jar = 0;
  EP.champs.forEach((ch, ci) => {
    const last = ch.stop ?? EP.items.length - 1;
    for (let i = 0; i <= last; i++) {
      const fail = ch.stop === i, near = last - i, final = i === last && !fail, first = i === 0;
      const lag = first ? (ci ? 20 : 0) : 0, H = f + lag + (ci === 0 ? 15 : Math.max(11, 14 - ci)), D = fail ? 66 : final ? 84 : near === 1 ? 26 : near === 2 ? 15 : near === 3 ? 9 : 4, C = H + D, E = C + (fail ? 46 : final ? 78 : ci === 0 ? 17 : 15);
      FLAT.push({ ci, ch, B: BEASTS[ch.id], i, s: f, n0: lag, H, C, E, D, fail, final, last: i === last, it: ITEMS[EP.items[i]], jar }); f = E;
    }
    if (ch.stop !== undefined) jar += 3;
  });
  LOOP = f; N = f + 8; DUR = N / FPS; let ph = 0; for (let k = -100; k <= N; k++) { const e = heat(k); for (let q = 0; q < 4; q++) { ph += .05 + .1 * e; WAVE.push(Math.sin(ph) * (2 + 5 * e) + (rnd(k, q) - .5) * (1 + 22 * e)); } }
}
const rungAt = f => { if (f >= LOOP) return { ...FLAT[0], s: LOOP, H: LOOP + 15, C: LOOP + 19, E: LOOP + 40, loop: 1 }; let r = FLAT[0]; for (const q of FLAT) if (q.s <= f) r = q; return r; };
const hard = R => clamp((R.D - 8) / 45);                     // difficulté 0..1
const effort = (R, f) => f < R.H ? 0 : f < R.C ? hard(R) * (1 - (1 - ramp(f, R.H, R.C - 2)) ** 1.5) : R.fail ? 1 : hard(R) * (1 - ramp(f, R.C, R.C + 9));
function heat(f) { if (f < 0) return 0; const R = rungAt(f); if (R.loop) return 0; if (f >= R.H && f < R.C) return .35 + .65 * effort(R, f); if (R.fail && f >= R.C) return 1 - .6 * ramp(f, R.C, R.C + 30); return 0; }
/* avancée des griffes dans l'objet : net si facile, par à-coups si dur, bloquée si échec */
function cut(R, f) {
  if (f < R.H) return 0; if (R.fail) { const k = ramp(f, R.H, R.C); return .4 * (outk(ramp(k, 0, .12)) * .45 + .55 * (Math.floor(k * 7) / 7 + smooth(ramp(k * 7 % 1, .55, 1)) / 7)); }
  if (f >= R.C) return 1; const k = (f - R.H) / R.D; if (R.D < 6) return k; const n = R.D < 20 ? 3 : R.D < 40 ? 4 : 8, slow = (Math.floor(k * n) + smooth(ramp(k * n % 1, .45, 1))) / n; return slow < .999 && k < .84 ? slow * .74 : lerp(.62, 1, ramp(k, .84, 1) ** 2);
}
const zoomOf = (R, f) => { const m = 1 + .24 * hard(R); return f < R.C ? lerp(1, m, smooth(ramp(f, R.H, R.C))) : lerp(R.fail ? m + .05 : m, 1, smooth(ramp(f, R.C + (R.fail ? 7 : 1), R.C + (R.fail ? 20 : 11)))); };
const tipLen = p => (62 + p.fr + p.cl * .86) * p.s;
/* poignet + rotation de la patte */
function hand(R, f) {
  const p = R.B.paw, T0 = tipLen(p), c0 = cut(R, f), sw = Math.sin(f * .16) * 3, up = { x: 262, y: 408 + sw, r: 62 * D2R + Math.sin(f * .16) * .04 }, on = q => ({ x: A0[0] + M[0] * (RUN * q + T0), y: A0[1] + M[1] * (RUN * q + T0), r: ANG });
  const big = p.s > .9 ? 1 : 0, rest = { x: 372 + 8 * big, y: 560 + 42 * big + sw * 1.4, r: .5 }, mixp = (a, b, k) => ({ x: lerp(a.x, b.x, k), y: lerp(a.y, b.y, k), r: lerp(a.r, b.r, k) }); let P0;
  if (f < R.H) { const a = R.H - 11, b = R.H - 4; if (f < b) { P0 = mixp(rest, up, smooth(ramp(f, a, b - 1))); P0.y -= 14 * ramp(f, b - 3, b); P0.r += .22 * ramp(f, b - 3, b); } else { const k = ramp(f, b, R.H) ** 1.5; P0 = mixp(up, on(0), k); P0.x -= 34 * Math.sin(Math.PI * k); } }
  else if (f < R.C) { P0 = on(c0); const e = effort(R, f); P0.x += (rnd(f, 1) - .5) * 9 * e; P0.y += (rnd(f, 2) - .5) * 7 * e; P0.r += (rnd(f, 3) - .5) * .05 * e; }
  else { const g = f - R.C; if (R.fail) { P0 = mixp(on(.4), { x: 318 - 52 * big, y: 418 + 34 * big, r: .75 }, outk(ramp(g, 0, 6))); P0.x += Math.sin(g * 1.7) * 9 * Math.exp(-g / 13); P0.y += Math.sin(g * .3) * 3; } else P0 = mixp(on(1.08), R.final ? { x: 500, y: 640, r: .75 } : rest, smooth(ramp(g, 3, 9))); }
  return P0;
}
/* ---------- patte et bras ---------- */
function limb(a, b, r1, r2, col, S) { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l, d = new Path2D(); d.moveTo(a[0] + nx * r1, a[1] + ny * r1); d.quadraticCurveTo((a[0] + b[0]) / 2 + nx * (r1 + r2) * .56, (a[1] + b[1]) / 2 + ny * (r1 + r2) * .56, b[0] + nx * r2, b[1] + ny * r2); const an = Math.atan2(dy, dx); d.arc(b[0], b[1], r2, an + Math.PI / 2, an - Math.PI / 2, true); d.quadraticCurveTo((a[0] + b[0]) / 2 - nx * (r1 + r2) * .56, (a[1] + b[1]) / 2 - ny * (r1 + r2) * .56, a[0] - nx * r1, a[1] - ny * r1); d.arc(a[0], a[1], r1, an - Math.PI / 2, an + Math.PI / 2, true); P(d, col, 5); return { an, l, d }; }
const shade = (hex, k) => { const n = parseInt(hex.slice(1), 16), q = [n >> 16, n >> 8 & 255, n & 255].map(v => Math.round(clamp(v * k, 0, 255))); return `rgb(${q})`; };
function limbMarks(B, a, b, r, q) { const { stripes, fur, scaly } = B.paw, at0 = k => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)], an = Math.atan2(b[1] - a[1], b[0] - a[0]); for (let i = 0; i < 6; i++) { const [x, y] = at0(.12 + i * .15); at(x, y, () => { if (stripes || B.name === 'Cat') { if (i % 2 === 0 || stripes) L(`M0 ${-r}Q9 ${-r * .4} 0 ${-r * .05}`, 8, stripes ? '#1c1420' : '#c65a14'); } else if (scaly) L(`M-5 ${(i % 2 ? -.4 : .25) * r}q6 6 11 0`, 3, '#0008'); else L(`M0 ${(rnd(i, q) - .5) * r * 1.2}l12 5l-10 3`, 3.5, shade('#5a3a1c', .9)); }, an); } }
function pawDraw(B, h, o) {
  const p = B.paw, n = p.n; at(h.x, h.y, () => {
    const ys = [...Array(n).keys()].map(i => (i - (n - 1) / 2) * p.sp), W0 = (n - 1) * p.sp / 2 + p.fr;
    ys.forEach((y, i) => { // griffes
      const x = -62 - p.fr * .55, cl = p.cl, w = p.fr * .72, snapped = o.snap && (i < 3 || n > 4 && i < 3);
      const g = GX(x - cl, 0, x, 0, p.claw[1], p.claw[0]);
      if (snapped) { P(`M${x + 6} ${y - w}L${x - cl * .22} ${y - w * .9}L${x - cl * .1} ${y - w * .3}L${x - cl * .34} ${y + w * .1}L${x - cl * .14} ${y + w * .5}L${x + 6} ${y + w}Z`, g, 4.5); L(`M${x + 2} ${y - w * .5}L${x - 5} ${y + w * .3}`, 7, BLOOD); }
      else { P(`M${x + 6} ${y - w}C${x - cl * .4} ${y - w * 1.25} ${x - cl * .85} ${y - w * .3} ${x - cl} ${y + w * .95}C${x - cl * .7} ${y + w * .35} ${x - cl * .3} ${y + w * .75} ${x + 6} ${y + w}Z`, g, 4.5); L(`M${x} ${y - w * .5}Q${x - cl * .4} ${y - w * .7} ${x - cl * .7} ${y - w * .1}`, 3, '#fff', .55); if (o.crack > .5) L(`M${x - cl * .3} ${y - w * .8}l5 ${w * .6}l-7 ${w * .4}l5 ${w * .5}`, 2.6, '#2a0f12', ramp(o.crack, .5, .75)); }
    });
    ys.forEach((y, i) => { const f = new Path2D(); f.moveTo(-14, y * .8 - p.fr); f.lineTo(-62, y - p.fr); f.arc(-62, y, p.fr, -Math.PI / 2, Math.PI / 2, true); f.lineTo(-14, y * .8 + p.fr); f.closePath(); P(f, GX(-80, 0, 0, 0, shade(p.col, 1.08), shade(p.col, .9)), 5); if (p.scaly) L(`M-34 ${y * .9 - p.fr * .6}q6 ${p.fr * .6} 0 ${p.fr * 1.2}M-48 ${y * .95 - p.fr * .6}q6 ${p.fr * .6} 0 ${p.fr * 1.2}`, 3, '#0006'); if (o.snap && i < 3) E(-70, y, p.fr * .6, p.fr * .6, '#d3182f88', 0); });
    const r2 = B.arm[3] / p.s, W1 = Math.max(W0 * .92, r2); const palm = `M26 ${-r2}C0 ${-r2 * 1.05} -30 ${-W1 * 1.02} -40 ${-W1 * .72}C-48 ${-W1 * .3} -48 ${W1 * .3} -40 ${W1 * .72}C-30 ${W1 * 1.02} 0 ${r2 * 1.05} 26 ${r2}`;
    c.fillStyle = GX(-40, -40, 30, 40, shade(p.col, 1.05), B.arm[2]); c.fill(new Path2D(palm + 'Z')); L(palm, 5); if (p.stripes) L(`M-6 ${-W1 * .85}Q2 ${-W1 * .5} -6 ${-W1 * .2}M14 ${-r2 * .9}Q20 ${-r2 * .5} 12 ${-r2 * .1}`, 8, '#1c1420'); if (p.fur) L(`M-20 ${-W1 * .4}l12 5l-10 4M-4 ${W1 * .2}l12 5l-10 4M-24 ${W1 * .5}l12 4l-10 4`, 4, shade(p.col, .6)); if (p.scaly) for (let i = 0; i < 6; i++) L(`M${-32 + (i % 3) * 16} ${(i < 3 ? -.35 : .3) * W1}q6 6 11 0`, 3, '#0005');
  }, h.r, p.s);
}
function arm(B, h, dx) {
  const S = [SH[0] + dx, SH[1]], w = [h.x + Math.cos(h.r) * 16 * B.paw.s, h.y + Math.sin(h.r) * 16 * B.paw.s], D = Math.min(Math.hypot(w[0] - S[0], w[1] - S[1]), 436), l = 220, a = Math.atan2(w[1] - S[1], w[0] - S[0]), k = Math.acos(clamp(D / (2 * l), 0, .999)), el = [S[0] + Math.cos(a - k) * l, S[1] + Math.sin(a - k) * l];
  const [c1, r1, c2, r2] = B.arm; limb(S, el, r1 * 1.18, r1 * .92, GX(S[0], S[1] - r1, S[0], S[1] + r1, shade(c1, 1.1), shade(c1, .8))); limbMarks(B, S, el, r1, 1);
  if (B.name === 'Eagle') { const g = [lerp(el[0], w[0], .34), lerp(el[1], w[1], .34)]; limb(el, w, r2, r2 * .9, G(el[1] - 20, el[1] + 40, shade(c2, 1.08), shade(c2, .85))); limb(el, g, r1 * .9, r2 * 1.35, shade(c1, 1.05)); for (let i = 0; i < 4; i++) L(`M${lerp(el[0], g[0], i / 3)} ${lerp(el[1], g[1], i / 3) - 14}l-9 12l12 3`, 4, '#33201a'); }
  else limb(el, w, r1 * .9, r2, G(Math.min(el[1], w[1]) - r2, Math.max(el[1], w[1]) + r2, shade(c2, 1.08), shade(c2, .86)));
  limbMarks(B, el, w, r2, 2);
}
/* ---------- objet en tranches ---------- */
function lines(B) { const p = B.paw; return [...Array(p.n).keys()].map(i => (i - (p.n - 1) / 2) * p.sp * p.s); }   // décalages le long de la normale
const onLine = (o, q) => [A0[0] + NV[0] * (o + p0off) + M[0] * q, A0[1] + NV[1] * (o + p0off) + M[1] * q]; let p0off = 0;
function gouge(it, sil, B, prog, w) { // sillons, dans le repère de l'objet
  inside(sil, () => lines(B).forEach((o, i) => { const a = onLine(o, -40), q = RUN * prog, b = onLine(o, q), n = [NV[0] * w, NV[1] * w], d = new Path2D(`M${a[0] - OX - n[0]} ${a[1] - OY - n[1]}L${b[0] - OX - n[0] * .5} ${b[1] - OY - n[1] * .5}L${b[0] - OX + 9} ${b[1] - OY + 3}L${b[0] - OX + n[0] * .5} ${b[1] - OY + n[1] * .5}L${a[0] - OX + n[0]} ${a[1] - OY + n[1]}Z`); P(d, '#1a0f22', 4, it.in[0]); }));
}
function sliced(R, g) {
  const it = R.it, ls = lines(R.B), n = ls.length;
  for (let b = n; b >= 0; b--) {
    const lo = b ? ls[b - 1] : -900, hi = b < n ? ls[b] : 900, t = Math.max(0, g - 2 - b * 1.6) / FPS, still = b === n; // tranche b : du haut (0) vers le bas (n)
    const push = still ? 0 : 460 * t * t + 70 * t, fall = still ? 0 : 1250 * Math.max(0, t - .12) ** 2, dir = b % 2 ? -1 : 1, gone = still ? Math.max(0, g - (R.final ? 30 : 9)) : 0;
    c.save(); c.translate(OX + dir * M[0] * push - 34 * gone ** 1.35, OY + (dir > 0 ? M[1] * push : -M[1] * push * .4) + fall + (still ? 0 : -3 * Math.min(1, g / 2))); c.translate(0, -120); c.rotate(dir * t * 1.3 * (still ? 0 : 1)); c.translate(0, 120);
    const q = (o, s) => { const p = onLine(o, s); return `${p[0] - OX} ${p[1] - OY}`; }, band = new Path2D(`M${q(lo, -500)}L${q(lo, 900)}L${q(hi, 900)}L${q(hi, -500)}Z`);
    c.save(); c.clip(band); it.draw(it.sil); inside(it.sil, () => { [[lo, 1], [hi, -1]].forEach(([o, s]) => { if (Math.abs(o) > 800) return; const e = o + s * 9; L(`M${q(e, -500)}L${q(e, 900)}`, 22, it.in[1]); L(`M${q(o + s * 3, -500)}L${q(o + s * 3, 900)}`, 9, it.in[0]); }); }); P(it.sil, null, 6); c.restore();
    inside(it.sil, () => [lo, hi].forEach(o => Math.abs(o) < 800 && L(`M${q(o, -500)}L${q(o, 900)}`, 5))); c.restore();
  }
}
function stand() { P(`M${OX - 46} ${OY}L${OX - 34} ${OY - 14}H${OX + 34}L${OX + 46} ${OY}Z`, '#aab4c6', 5); P(rr(OX - 9, OY - 44, 18, 34, 5), '#d5dbe8', 5); }
/* chute finale : le petit chat du début était caché dans le coffre */
function surprise(f, g) {
  const H = BEASTS.cat, hop = Math.abs(Math.sin(f * .22)) * 7 * ramp(g, 22, 30); c.save(); c.translate(OX, OY - hop * .4);
  [[-88, 0], [-34, 0], [22, 0], [-62, -24], [-6, -24], [66, 0]].forEach(([x, y]) => { P(`M${x - 26} ${y}L${x - 18} ${y - 24}H${x + 20}L${x + 28} ${y}Z`, G(y - 24, y, '#ffe98a', '#f2ae1c'), 4.5); L(`M${x - 10} ${y - 17}h18`, 4, '#fff', .8); });
  c.translate(-40, 6); P('M22 -24C6 -70 20 -112 58 -112C98 -112 108 -66 98 -8H26Z', '#ff9d3c', 5); P('M34 -22C28 -60 36 -88 50 -90C64 -80 66 -50 62 -10Z', '#fff1dc', 0); P(`M96 -20C132 -26 138 -64 ${120 + 8 * Math.sin(f * .2)} -84`, null, 17); L(`M96 -20C132 -26 138 -64 ${120 + 8 * Math.sin(f * .2)} -84`, 9, '#ff9d3c'); L('M28 -106Q60 -92 92 -106', 12, H.collar); E(56, -92, 7, 7, '#ffd23f', 3.5);
  const a = 4 + 9 * smooth(ramp(g, 34, 38)) * (1 - smooth(ramp(g, 50, 56))), z = .255; c.translate(66 - H.h[0] * z, -166 - H.h[1] * z + 32 - hop); c.scale(z, z); const rot = (r, fn) => { c.save(); c.translate(...H.h); c.rotate(r * D2R); c.translate(-H.h[0], -H.h[1]); fn(); c.restore(); };
  P(`M320 480L500 480L${H.h[0]} 520L500 570L330 ${565 + a * 5}Z`, '#5c0a20', 6); rot(-a, () => { row(H, false, {}); H.lower(); }); rot(a * .5, () => { row(H, true, {}); H.upper({ mode: g > 60 && g < 65 ? 'blink' : 'open', strain: 0 }); }); c.restore();
}
/* ---------- décor ---------- */
function backdrop(B, z) {
  c.fillStyle = RG(210, 520, 640, ...B.bg); c.fillRect(0, 0, W, 780); const zz = 1 + (z - 1) * .3; c.save(); c.translate(200, 600); c.scale(zz, zz); c.translate(-200, -600);
  for (let r = -1; r < 13; r++) for (let q = -1; q < 9; q++) { const x = q * 78 + (r % 2 ? 39 : 0), y = r * 67; let d = ''; for (let i = 0; i < 6; i++) d += (i ? 'L' : 'M') + (x + Math.cos(i * 1.0472 + .5236) * 45).toFixed(1) + ' ' + (y + Math.sin(i * 1.0472 + .5236) * 45).toFixed(1); d += 'Z'; if (rnd(r, q) > .86) P(d, '#ffffff14', 0); L(d, 2, '#fff', .13); }
  c.restore();
}
const CLAWI = 'M-7 -15C3 -17 10 -8 9 2C8 10 2 16 -7 17C-2 10 -1 4 -4 -2C-7 -7 -10 -12 -7 -15Z';
const shard = (x, y, s, r, col) => at(x, y, () => { P('M-6 -9L-1 -5L3 -10L7 -6C8 2 4 10 -4 14C-1 6 -3 0 -6 -9Z', col, 3 / s); L('M-5 -8L0 -5L3 -9', 4 / s, BLOOD); }, r, s);
function hud(R, f) {
  const B = R.B, failed = R.fail && f >= R.C, done = !R.fail && f >= R.C, pop = 1 + .16 * (1 - outk(ramp(f - R.s, 0, 5)));
  T((B.name + ' VS').toUpperCase(), 288, 111, 27, '#ffe23d', { w: 9, max: 420 }); T(R.it.en, 288, 158, 64, failed ? '#ff4b5e' : '#fff', { s: pop * (failed ? 1 + .12 * (1 - ramp(f, R.C, R.C + 6)) : 1), r: -.02, max: 484, w: 18, shadow: 4 });
  for (let i = 0; i < 10; i++) { const cur = i === R.i, ok = i < R.i || cur && done; let s = 1; if (cur && !done) s = 1.25; if (cur && done) s = 1 + .85 * (1 - ramp(f, R.C, R.C + 8)); at(139 + i * 33.1, 218, () => { P(CLAWI, ok ? '#fff' : cur ? failed ? '#f0344b' : '#ffe13a' : '#14143a99', 3.6); if (cur && failed) L('M-6 -4L2 0L-1 5L7 8', 3); }, 0, s); }
  // table + bandes de chantier + écran de profondeur
  c.fillStyle = G(735, 1024, '#4a4f86', '#2b2d5c', '#1a1a3c'); c.fillRect(0, 737, W, 290); c.save(); c.beginPath(); c.rect(0, 739, W, 20); c.clip(); c.fillStyle = '#ffd23f'; c.fillRect(0, 737, W, 24); for (let i = -1; i < 16; i++) P(`M${i * 42} 762L${i * 42 + 22} 736H${i * 42 + 43}L${i * 42 + 21} 762Z`, NAVY, 0); c.restore(); L('M-5 737H600M-5 760H600', 4);
  const e = effort(R, f), red = failed || (f < R.C && e > .5), bl = .5 + .5 * Math.sin(f * .55), pr = cut(R, f), sc = rr(30, 785, 366, 142, 10); P(rr(22, 777, 382, 158, 17), G(777, 935, '#ffd977', '#e08a1e'), 5); P(sc, '#0a1026', 4); c.save(); c.clip(sc);
  if (red) { c.fillStyle = `rgba(210,24,48,${failed ? .18 + .22 * bl : .1 + .16 * e})`; c.fillRect(20, 780, 400, 160); }
  const col = red ? '#ff4b62' : '#45e6ff', lay = [['#25406e', 834, 24], ['#1f3560', 858, 26], ['#192b52', 884, 43]]; lay.forEach(([k, y, h]) => { c.fillStyle = red ? '#4a2440' : k; c.fillRect(42, y, 214, h); }); L('M42 834H256M42 858H256M42 884H256', 2, col, .5);
  const n = B.paw.n; for (let i = 0; i < n; i++) { const x = 149 + (i - (n - 1) / 2) * 38, h = 4 + 92 * pr, br = failed && i < 3; P(`M${x - 9} 830L${x - 4} ${830 + h * .8}L${x} ${830 + h}L${x + 4} ${830 + h * .8}L${x + 9} 830Z`, br ? '#ff2f4a' : col, 0); c.globalAlpha = .25; E(x, 830 + h, 9, 9, col, 0); c.globalAlpha = 1; if (br) L(`M${x - 10} ${826 + h * .5}l8 6l4 -9l8 7`, 4, '#fff'); }
  c.beginPath(); for (let x = 0; x <= 214; x += 1.25) { const j = Math.round((f + 100) * 4 - (214 - x) / 1.25), v = WAVE[clamp(j, 0, WAVE.length - 1)]; x ? c.lineTo(42 + x, 809 - v) : c.moveTo(42, 809 - v); } c.lineWidth = 2.6; c.strokeStyle = col; c.stroke();
  T('DEPTH', 326, 816, 21, '#fff', { w: 1 }); T(Math.round(pr * 100) + '%', 326, 856, 47, failed ? '#ff4b62' : done ? '#5dffa8' : '#fff', { w: 1, max: 106, s: done ? 1 + .25 * (1 - ramp(f, R.C, R.C + 6)) : 1 }); T(failed ? 'BROKEN' : done ? 'SLICED' : f < R.H ? 'READY' : 'CUTTING', 326, 899, 19, failed ? '#ff4b62' : done ? '#5dffa8' : '#8fb4e8', { w: 1, max: 118 }); c.restore();
  // bocal à griffes cassées
  let nj = R.loop ? 0 : R.jar, pj = 1; if (R.fail) [16, 19, 22].forEach((q, i) => { if (f >= R.C + q) { nj++; pj = 1 + .25 * (1 - ramp(f, R.C + q, R.C + q + 4)); } const k = ramp(f, R.C + q - 9, R.C + q); if (k > 0 && k < 1) shard(lerp(230, 466, k), lerp(600, 880, k) - 130 * Math.sin(Math.PI * k), 1.3, f * .4 + i, B.paw.claw[0]); });
  const J = 'M430 806H502C510 813 512 822 512 830V916Q512 932 496 932H436Q420 932 420 916V830C420 822 422 813 430 806Z'; P(J, '#ffffff1e', 0); inside(J, () => { for (let i = 0; i < nj; i++) shard(436 + (i % 4) * 20 + (Math.floor(i / 4) % 2) * 6, 918 - Math.floor(i / 4) * 17, 1.05, rnd(i, 3) * 6, EP.champs.map(q => BEASTS[q.id].paw.claw[0])[Math.floor(i / 3)] || '#fff'); }); P(J, null, 5); P(rr(428, 789, 76, 17, 6), '#aab4ff66', 5); L('M432 834V884', 5, '#fff', .75); T('x' + nj, 522, 914, 25, '#fff', { align: 'left', w: 8, s: pj, max: 46 });
}
/* transition : l'écran est lacéré par trois griffes */
function wipe(f) {
  for (const S of [...FLAT.filter(r => r.i === 0 && r.ci).map(r => r.s), LOOP]) {
    if (f < S - 9 || f > S + 7) continue; const inn = f <= S;
    for (let i = 0; i < 4; i++) { const k = inn ? outk(ramp(f, S - 9 + i, S - 4 + i)) : 1 - ramp(f, S + 1 + i, S + 4 + i); if (k <= 0) continue; const w = lerp(0, 178, inn ? smooth(ramp(f, S - 7 + i, S - 1)) * .97 + .03 : k), y0 = -120 + i * 330, len = inn ? k : 1; c.save(); c.translate(-60, y0 + 250); c.rotate(-.42); const X = 860 * len; let d = 'M-60 0'; for (let j = 0; j <= 12; j++) d += `L${X * j / 12} ${-w * (.9 + .2 * rnd(i, j)) * (j === 12 && inn && k < 1 ? 0 : 1)}`; for (let j = 12; j >= 0; j--) d += `L${X * j / 12} ${w * (.9 + .2 * rnd(i + 9, j)) * (j === 12 && inn && k < 1 ? 0 : 1)}`; P(new Path2D(d + 'Z'), '#231a52', 16, '#fff'); P(new Path2D(d + 'Z'), '#231a52', 0); c.restore(); }
    if (f >= S - 1 && f <= S + 1) { c.fillStyle = '#231a52'; c.fillRect(0, 0, W, H); }
  }
}
/* ---------- image ---------- */
function frame(f) {
  f = Math.round(f); const R = rungAt(f), B = R.B, it = R.it, z = zoomOf(R, f), g = f - R.C, failed = R.fail && g >= 0, done = !R.fail && g >= 0, e = effort(R, f), h = hand(R, f), pr = cut(R, f), hit = f - R.H;
  c.setTransform(K, 0, 0, K, 0, 0); backdrop(B, z); c.save(); const sh = Math.max(g >= 0 && g < 9 ? (R.fail ? 10 : 3 + 6 * hard(R)) * (1 - g / 9) : 0, hit >= 0 && hit < 5 ? 4 * (1 - hit / 5) : 0);
  c.translate(210 + (rnd(f, 41) - .5) * sh * 2, 590 + (rnd(f, 42) - .5) * sh * 2); c.scale(z, z); c.translate(-210, -590);
  // corps + tête
  const w = { x: Math.sin(f * .07) * 2, y: Math.sin(f * .105) * 2.2 }; let hx = w.x, hy = w.y; if (hit > -4 && hit < 8) hx -= 12 * Math.sin(Math.PI * ramp(hit, -4, 8)); if (e > .2 && f < R.C) { hx += (rnd(f, 5) - .5) * 6 * e; hy += (rnd(f, 6) - .5) * 5 * e; } if (failed) hx += 16 * outk(ramp(g, 0, 4));
  const [t1, t2, belly] = B.torso; c.save(); c.translate(hx * .5, hy * .4); P('M470 430C420 500 396 600 392 800H680V360L560 380Z', GX(400, 480, 640, 760, t1, t2), 5); if (belly) { P('M452 520C420 590 408 680 408 800H470C480 690 484 590 484 520Z', belly, 0); L('M470 430C420 500 396 600 392 800', 5); } if (B.collar) L('M440 482Q500 530 600 500', 17, B.collar); c.restore();
  let a; if (failed) a = lerp(5, 17, outk(ramp(g, 0, 4))) + Math.sin(g * .9) * 2 * Math.exp(-g / 14); else if (R.final && done) a = lerp(1, 15, smooth(ramp(g, 22, 27))) * (1 - .7 * smooth(ramp(g, 58, 66))); else if (hit > -6 && f < R.C + 5) a = R.D < 12 ? 13 * Math.sin(Math.PI * clamp((hit + 6) / (R.D + 11))) : hit < 6 ? 13 * ramp(hit, -6, 0) * (1 - .8 * ramp(hit, 0, 6)) : 2.6 + (rnd(f, 9) - .5) * 1.5 * e; else a = 2 + 1.6 * Math.sin(f * .12); if (!R.i && f < R.s + R.n0 && R.ci) a = 16 * Math.sin(Math.PI * ramp(f, R.s + 2, R.s + R.n0)) + 1;
  const k = B.z, po = { a }, S = { mode: failed ? 'pain' : done && g > 6 && g < 10 && R.i % 3 === 1 ? 'blink' : 'open', strain: failed ? .3 : R.final && done && g > 20 ? .33 : e }, hs = (rot, fn) => { c.save(); c.translate(HEADAT[0] + (B.hx || 0) + hx - B.h[0] * k, HEADAT[1] + hy - B.h[1] * k); c.scale(k, k); c.translate(...B.h); c.rotate(rot * D2R); c.translate(-B.h[0], -B.h[1]); fn(); c.restore(); };
  const ua = a - B.su, la = -a * 1.15 - B.sl, rp = (x, y, r) => { const dx = x - B.h[0], dy = y - B.h[1], q = r * D2R; return [B.h[0] + dx * Math.cos(q) - dy * Math.sin(q), B.h[1] + dx * Math.sin(q) + dy * Math.cos(q)]; }, mx = (a1, b1, q) => a1.map((v, i) => lerp(v, b1[i], q));
  const u0 = rp(...B.u[0], ua), u1 = rp(...B.u[1], ua), l0 = rp(...B.l[0], la), l1 = rp(...B.l[1], la); hs(0, () => { P(new Path2D(`M${mx(u0, u1, .16)}L${u1}L${B.h}L${l1}L${mx(l0, l1, .16)}Z`), GX(u0[0], 0, u1[0], 0, '#6b0d26', '#2c0410'), 0); P(new Path2D(`M${mx(l0, l1, .25)}Q${(l0[0] + l1[0]) / 2 + 10} ${(l0[1] + l1[1]) / 2 - 36} ${l1}Z`), '#e9707e', 0); P(new Path2D(`M${u1}L${B.h[0] + 40} ${B.h[1] + 6}L${l1}Z`), '#8f4354', 6); });
  hs(la, () => { if (B.tl.length) row(B, false, {}); B.lower(); L(`M${B.l[0]}L${B.l[1]}`, 11, B.lip); });
  hs(ua, () => { if (B.tu.length) row(B, true, {}); B.upper(S); L(`M${B.u[0]}L${B.u[1]}`, 11, B.lip); const sw = (dx, dy, q, zz = 1) => q > 0 && at(B.sweat[0] + dx, B.sweat[1] + dy + 10 * Math.sin(f * .12 + dx), () => { P('M4 -26C12 -12 16 -4 16 5C16 15 8 21 0 21C-9 21 -16 14 -16 5C-16 -6 -4 -14 4 -26Z', '#6fcaf7', 5.5); E(-4, 6, 4, 7, '#ddf5ff', 0); }, .1, 1.15 * zz * outk(q)); if (failed) sw(-70, 66, 1); else if (R.final && done && g > 24) sw(0, 0, 1); else { sw(0, 0, ramp(e, .3, .38)); sw(24, 52, ramp(e, .6, .68), .9); sw(52, 4, ramp(e, .85, .92), .85); } const vs = failed ? .8 : ramp(e, .6, .75); if (vs > 0) L(`M${B.vein[0] - 26} ${B.vein[1] - 10}l22 8l14 -26M${B.vein[0] - 4} ${B.vein[1] - 2}l8 30M${B.vein[0] + 4} ${B.vein[1] - 12}l26 -4`, 7, '#d8334c', vs); });
  // objet
  const ent = f - R.s - R.n0, slide = ent < 0 ? -420 : -340 * .6 ** ent, behind = f < R.H - 5 || g > (R.fail ? 999 : 999); p0off = 0;
  if (behind) arm(B, h, hx * .5);
  if (R.final && g >= 0) surprise(f, g);
  if (done) { if (it.stand) stand(); if (g < 40 || R.final) sliced(R, g); }
  else if (ent > -1) { const jx = f >= R.H && !failed ? (rnd(f, 8) - .5) * 5 * e : failed ? Math.sin(g * 2) * 7 * Math.exp(-g / 6) : 0; c.save(); c.translate(slide, 0); if (it.stand) stand(); c.translate(OX + jx, OY); const sq = ent < 9 ? 1 + .05 * Math.sin(ent * 1.1) * (1 - ent / 9) : 1; c.scale(1 / sq, sq); it.draw(it.sil); if (pr > 0) gouge(it, it.sil, B, pr, 7); P(it.sil, null, 6); c.restore(); }
  if (!behind) arm(B, h, hx * .5); pawDraw(B, h, { snap: failed, crack: R.fail && f < R.C ? e : 0 });
  // traînées blanches
  const sl = R.D < 12 ? ramp(f, R.H - 1, R.C) : done ? 1 : 0, fade = 1 - ramp(f, R.C, R.C + 6); if (sl > 0 && fade > 0) lines(B).forEach((o, i) => { const p1 = onLine(o, -30), p2 = onLine(o, (RUN + 70) * sl), mid = onLine(o - 6, RUN * sl * .5), wd = 9 * fade; c.globalAlpha = fade; P(new Path2D(`M${p1}Q${mid[0] - NV[0] * wd} ${mid[1] - NV[1] * wd} ${p2}Q${mid[0] + NV[0] * wd} ${mid[1] + NV[1] * wd} ${p1}Z`), '#fff', 0); c.globalAlpha = 1; });
  // étincelles / copeaux pendant l'effort
  if (f >= R.H && f < R.C && R.D > 8) lines(B).forEach((o, i) => { const metal = it.snd === 'metal' || it.snd === 'stone'; for (let q = 0; q < 5; q++) { const t0 = f - q, k0 = cut(R, t0); if (t0 < R.H) continue; const p1 = onLine(o, RUN * k0), t = q / FPS, vx = -120 - 260 * rnd(t0, i), vy = -220 * rnd(t0, i + 7); if (rnd(t0, i + 20) > .3 + .5 * e) continue; const X = p1[0] + vx * t, Y = p1[1] + vy * t + 700 * t * t; metal ? L(`M${X} ${Y}l${vx * .04} ${vy * .04 + 4}`, 4, q % 2 ? '#fff6b0' : '#ffb52e') : chip(X, Y, 3 + 4 * rnd(t0, i + 3), f + i, it.chip[(t0 + i) % 3]); } });
  if (done) { [110, 190, 270].forEach((bx, q) => burst(f, R.C - q / 1e3, bx, 572 + q * 26, it.feather ? 10 : 8, { v: 420, up: 110, draw: (x, y, i, t, r) => it.feather ? at(x, y - 120 * t * t, () => P('M0 -13C8 -8 8 6 0 14C-8 6 -8 -8 0 -13Z', '#fff', 2.6), i + t * 4) : it.juice && i % 2 ? drop(x, y, .6 + rnd(i, 5) * .7, r, it.juice) : chip(x, y, 4 + rnd(i, 5) * 6, i + t * 6, it.chip[i % 3]) })); if (hard(R) > .3) burstStar(f, R.C, 250, 610); }
  if (failed) { const [bx, by] = onLine(0, RUN * .4); burst(f, R.C, bx, by, 12, { v: 420, up: 120, draw: (x, y, i, t) => shard(x, y, 1.1 + rnd(i, 4) * .5, i + t * 9, B.paw.claw[0]) }); burst(f, R.C, bx, by, 9, { v: 380, up: 90, draw: (x, y, i, t, r) => drop(x, y, .6 + rnd(i, 5) * .5, r) }); burstStar(f, R.C, bx, by); lines(B).slice(0, 3).forEach((o, i) => { const p1 = onLine(o, RUN * .4); shard(p1[0], p1[1], 1.25, .9 + i * .3, B.paw.claw[0]); }); }
  c.restore(); hud(R, f); wipe(f);
}
async function init(ov) { Object.assign(EP, ov || {}); const cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d'); await document.fonts.load('900 semi-expanded 40px Archivo', 'AÉ'); build(); return N; }
const grab = (f, q = .93) => { frame(f); return document.getElementById('c').toDataURL('image/jpeg', q).split(',')[1]; };
const events = () => ({ dur: DUR, rungs: FLAT.map(R => ({ s: R.s / FPS, n0: R.n0 / FPS, H: R.H / FPS, C: R.C / FPS, i: R.i, ci: R.ci, first: !R.i, fail: R.fail, final: R.final, snd: R.it.snd, juice: !!R.it.juice, hard: hard(R), voice: R.B.voice })), wipes: [...FLAT.filter(r => !r.i && r.ci).map(r => r.s), LOOP].map(x => x / FPS) });
