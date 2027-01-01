/* « Lava Teeth » : les dents fondent l'objet tenu par un bras robot, mais chaque morsure les refroidit. Éteintes, elles deviennent pierre et s'effritent.
   Tout est fonction du numéro d'image. EP = { items:[…], champs:[{ id, stop }] } ; H = contact, C = objet coupé en deux (ou dents mortes). */
'use strict';
let DUR, N, LOOP, FLAT = [];
const AX = 548, TIP = 334, BX = -92, GY = 737, FRONT = 212;  // axe de la bouche, pointe de l'objet, centre de morsure (local), table, x des dents de devant
const SURGE = .66, FLOOD = 30;                                // finale : sursaut de chaleur, début de l'inondation (après C)
function build() {
  let f = 0, jar = 0;
  EP.champs.forEach((ch, ci) => {
    const last = ch.stop ?? EP.items.length - 1;
    for (let i = 0; i <= last; i++) { const fail = ch.stop === i, final = i === last && !fail, near = last - i, lag = !i && ci ? 20 : 0, H = f + lag + (ci ? 9 : 11), D = fail ? 74 : final ? 118 : near === 1 ? 30 : near === 2 ? 20 : near === 3 ? 14 : 9, C = H + D, E = C + (fail ? 54 : final ? 128 : ci ? 15 : 17); FLAT.push({ ci, ch, B: BEASTS[ch.id], i, s: f, n0: lag, H, C, E, D, fail, final, last: i === last, it: ITEMS[EP.items[i]], jar }); f = E; }
    if (ch.stop !== undefined) jar += 3;
  });
  LOOP = f; N = f + 8; DUR = N / FPS;
}
const rungAt = f => { if (f >= LOOP) return { ...FLAT[0], s: LOOP, H: LOOP + 11, C: LOOP + 20, E: LOOP + 40, loop: 1 }; let r = FLAT[0]; for (const q of FLAT) if (q.s <= f) r = q; return r; };
const hard = R => clamp((R.D - 10) / 55);
const P01 = (R, f) => ramp(f, R.H, R.C);
/* fonte 0..1 */
function melt(R, f) { const k = P01(R, f); if (R.fail) return .5 * (1 - (1 - k) ** 2.2); if (R.final) return k < SURGE ? .46 * (1 - (1 - k / SURGE) ** 2) : lerp(.46, 1, ramp(k, SURGE, 1) ** 1.6); return k ** (R.D < 12 ? 1 : 1.25); }
/* chaleur des dents 1 = lave, 0 = pierre */
function heat(R, f) {
  const k = P01(R, f), g = f - R.C; if (R.fail) return f < R.H ? 1 : 1 - clamp(k * 1.04) ** 1.3;
  if (R.final) { if (g >= FLOOD + 14) return 0; if (k < SURGE) return 1 - .93 * smooth(k / SURGE); return Math.min(1.25, lerp(.07, 1.25, outk(ramp(k, SURGE, SURGE + .1)))); }
  return 1 - .62 * hard(R) * k - .12 * k + (g > 0 ? .74 * hard(R) * smooth(ramp(g, 0, 12)) : 0);
}
const stress = (R, f) => f < R.H ? 0 : f < R.C ? (R.final ? Math.sin(Math.PI * .5 * ramp(P01(R, f), 0, SURGE)) * (P01(R, f) < SURGE + .04 ? 1 : .5) : hard(R) * P01(R, f) ** .7) : R.fail ? 1 : hard(R) * .6 * (1 - ramp(f, R.C, R.C + 8));
const zoomOf = (R, f) => { const m = 1 + .24 * hard(R); return f < R.C ? lerp(1, m, smooth(P01(R, f))) : lerp(R.fail ? m + .03 : m, 1, smooth(ramp(f, R.C + (R.fail ? 10 : 1), R.C + (R.fail ? 26 : 12)))); };
const hingeX = B => FRONT + (B.h[0] - B.u[0][0]) * B.z;
const fit = (B, h) => Math.min(27, Math.atan(Math.max(4, h - 17) / (hingeX(B) - TIP - BX)) / D2R);
function jaw(R, f) {
  const B = R.B, ct = fit(B, R.it.h), op = Math.min(ct + 8, 32), g = f - R.C, m = f - R.s - R.n0;
  if (R.loop) return 9 + 7 * Math.cos((f - R.s) * .4);
  if (m < 0) return 20 * Math.sin(Math.PI * ramp(f, R.s + 2, R.s + R.n0 - 2)) * (B.z / .5) + 2;
  if (f < R.H) return f < R.H - 3 ? lerp(3, op, outk(ramp(f, R.H - 9, R.H - 4))) : lerp(op, ct, ramp(f, R.H - 3, R.H));
  if (f < R.C) return Math.max(0, ct * (1 - melt(R, f) * .98)) + (rnd(f, 1) - .5) * 1.5 * stress(R, f);
  if (R.fail) return g < 24 ? lerp(ct * .5, 17, outk(ramp(g, 1, 6))) - 5 * ramp(g, 10, 24) : 3.2 + 3 * Math.sin(f * 2.3);
  if (R.final) return g < 6 ? 0 : g < FLOOD ? 5 * Math.abs(Math.sin(g * .25)) : 2 + 3.5 * ramp(g, FLOOD + 12, FLOOD + 22) + 1.2 * Math.sin(g * .2);
  return g < 4 ? 0 : 6 * Math.abs(Math.sin((g - 4) * .32));
}
/* ---------- dents de lave ---------- */
const mixc = (a, b, k) => { const q = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), A = q(a), Bb = q(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, Bb[i], clamp(k))))})`; };
const lavaFill = (h, clean) => t => clean ? G(0, t, '#ffffff', '#ffffff', '#dff3ff') : G(0, t, mixc('#3d3a48', '#e0220e', h * 1.1), mixc('#5a5666', '#ff6a12', h * 1.15), mixc('#7d788c', '#ffe14a', h * 1.1 - .05));
function teethGlow(B, po, h, lost) { if (h < .12) return; const side = (U, L, n, r) => { at(0, 0, () => { c.translate(po.x, po.y); c.scale(B.z, B.z); c.rotate(r * D2R); c.translate(-B.h[0], -B.h[1]); for (let i = 0; i < 6; i++) { const u = (i + .5) / 6, x = lerp(U[0][0], U[1][0], u), y = lerp(U[0][1], U[1][1], u) + n * 30; c.fillStyle = RG(x, y, 95, `rgba(255,190,60,${.42 * h})`, `rgba(255,90,20,${.2 * h})`, 'rgba(255,60,0,0)'); c.fillRect(x - 95, y - 95, 190, 190); } }); }; side(B.u, 0, 1, po.a - B.su); side(B.l, 0, -1, -po.a * 1.15 - B.sl); }
/* ---------- objet qui fond ---------- */
const bump = (x, w = 62) => Math.exp(-(((x - BX) / w) ** 2)) + .2 * Math.exp(-(((x - BX - 34) / 16) ** 2)) + .16 * Math.exp(-(((x - BX + 30) / 15) ** 2));
function region(it, p) { let u = 'M-420 -190', lo = '', H2 = it.h + 5, T2 = [], B2 = []; for (let x = -420; x <= 40; x += 9) { const b = clamp(bump(x) * p * 1.06), yt = -H2 * (1 - b), yb = H2 * (1 - b); T2.push([x, b > .01 ? yt : -190]); B2.push([x, b > .01 ? yb : 190]); } return { clip: new Path2D('M' + T2.join('L') + 'L' + B2.reverse().join('L') + 'Z'), top: new Path2D('M' + T2.filter(q => q[1] > -190).join('L')), bot: new Path2D('M' + B2.filter(q => q[1] < 190).join('L')) }; }
function hotEdge(it, path, p, h) { const q = it.cold ? ['#ffffff', '#c9f3ff', '#7fd0ff'] : ['#ffdf5a', '#ff8a1a', '#f0340e']; c.globalAlpha = clamp(.35 + h); L(path, 26, q[2], .55 * c.globalAlpha); c.globalAlpha = 1; L(path, 15, q[1]); L(path, 6, q[0]); }
function drawItem(R, f, x, h) {
  const it = R.it, p = melt(R, f), done = !R.fail && f >= R.C; c.save(); c.translate(x, AX); robot(it);
  const body = (clip, sel) => { c.save(); c.clip(clip); sel && c.clip(sel); it.draw(it.sil); if (!it.cold && p > 0) inside(it.sil, () => { c.fillStyle = RG(BX, 0, 110, `rgba(255,120,20,${.75 * Math.min(1, p * 1.6)})`, `rgba(255,70,10,${.35 * Math.min(1, p * 1.6)})`, 'rgba(255,60,0,0)'); c.fillRect(-230, -120, 280, 240); }); P(it.sil, null, 6); c.restore(); };
  if (p <= 0) { it.draw(it.sil); it.front && it.front(f); P(it.sil, null, 6); } else { const r = region(it, p); if (done) { const half = new Path2D('M-420 -190H' + BX + 'L' + (BX - 16) + ' 190H-420Z'); body(r.clip, half); inside(it.sil, () => inside(half, () => { hotEdge(it, r.top, p, h); hotEdge(it, r.bot, p, h); })); } else { body(r.clip); inside(it.sil, () => { hotEdge(it, r.top, p, h); hotEdge(it, r.bot, p, h); }); if (f < R.H + 12) it.front && it.front(f); } }
  c.restore();
}
/* gouttes + flaque sur la table */
const drops = (R, f) => { const out = []; if (f < R.H) return out; const end = R.C + 6, step = R.D > 40 ? 5 : 3; for (let t0 = R.H + 2, i = 0; t0 < end; t0 += step, i++) { if (R.fail && t0 > R.H + R.D * .75) break; const t = f - t0; if (t >= 0) out.push({ i, t, x: TIP + BX - 46 + rnd(i, R.i) * 96, s: .8 + rnd(i, 4) * .8 }); } return out; };
function puddle(R, f) { const n = drops(R, f).filter(d => d.t > 13).length; if (!n) return; const w = Math.min(118, 20 + n * 9), sl = f > R.E - 4 ? 0 : 0; P(`M${242 - w} ${GY}C${242 - w * .9} ${GY - 15} ${242 - w * .4} ${GY - 9} ${242 - w * .2} ${GY - 15}C${242 + w * .2} ${GY - 22} ${242 + w * .5} ${GY - 8} ${242 + w * .7} ${GY - 13}C${242 + w} ${GY - 10} ${242 + w} ${GY} ${242 + w} ${GY}Z`, R.it.drip, 5); L(`M${242 - w * .5} ${GY - 6}h${w * .4}`, 4, '#fff', .6); }
function falling(R, f) { drops(R, f).forEach(d => { const y0 = AX + R.it.h * .45, hang = Math.min(1, d.t / 6), y = y0 + (d.t < 6 ? 0 : 1.9 * (d.t - 6) ** 2); if (y < GY - 8) at(d.x, y, () => P(`M0 ${-16 - 16 * hang}C4 -6 ${9 * d.s} 0 ${9 * d.s} 8C${9 * d.s} 17 ${-9 * d.s} 17 ${-9 * d.s} 8C${-9 * d.s} 0 -4 -6 0 ${-16 - 16 * hang}Z`, R.it.drip, 4)); else { const q = (d.t - 15) / 6; if (q >= 0 && q < 1) for (const s of [-1, 1]) drop(d.x + s * 24 * q, GY - 12 - 26 * Math.sin(Math.PI * q), .5, s, R.it.drip); } }); }
function steam(f, t0, t1, x, y, rate, big = 1, col = '255,255,255') { for (let i = 0; i < 90; i++) { const b = t0 + i * rate; if (b > t1 || b > f) break; const t = (f - b) / (22 + 14 * rnd(i, 1)); if (t >= 1) continue; const X = x + (rnd(i, 2) - .5) * 110 + 34 * Math.sin(t * 5 + i), Y = y - 190 * t * big; c.fillStyle = `rgba(${col},${.55 * (1 - t) * Math.min(1, t * 5)})`; c.beginPath(); c.arc(X, Y, (11 + 30 * t) * big, 0, 7); c.fill(); } }
/* ---------- décor et tableau de bord ---------- */
function backdrop(B, z, f) {
  c.fillStyle = RG(250, 520, 640, ...B.bg); c.fillRect(0, 0, W, 780); const zz = 1 + (z - 1) * .3; c.save(); c.translate(240, 560); c.scale(zz, zz); c.translate(-240, -560);
  for (let i = 0; i < 40; i++) { const r = 10 + rnd(i, 3) * 38, sp = .25 + rnd(i, 5) * .5, x = rnd(i, 1) * 640 - 30, y = 780 - ((rnd(i, 2) * 860 + f * sp) % 860); c.globalAlpha = .1 + .08 * rnd(i, 4); E(x, y, r, r, '#fff', 0); c.globalAlpha = .16; E(x, y, r, r, null, 2.5, 0, '#fff'); c.globalAlpha = 1; } c.restore();
}
const FLAME = 'M0 -17C8 -9 12 -2 10 7C8 15 3 17 0 17C-5 17 -10 14 -10 6C-10 1 -7 -1 -6 -5C-4 -2 -3 -1 -2 -1C-3 -7 -2 -12 0 -17Z';
const rock = (x, y, s, r, i = 0) => at(x, y, () => { P('M-7 -12L6 -13L8 -2L3 13L-3 15L-9 0Z', '#6d6878', 3 / s); L(i % 2 ? 'M-3 -10L1 -2L-3 6' : 'M3 -10L-2 0L2 6', 2.4 / s, '#ff7a2a'); }, r, s);
function hud(R, f) {
  const B = R.B, g = f - R.C, failed = R.fail && g >= 0, done = !R.fail && g >= 0, wet = R.final && g >= FLOOD + 14, pop = 1 + .16 * (1 - outk(ramp(f - R.s, 0, 5))), h = heat(R, f);
  const home = R.final && g >= FLOOD + 34; T((B.name + (home ? ' IS' : ' VS')).toUpperCase(), 288, 111, 27, '#ffe23d', { w: 9, max: 420 }); T(home ? 'BACK HOME' : R.it.en, 288, 158, 64, home ? '#7fdcff' : failed ? '#8fd0ff' : '#fff', { s: (home ? 1 + .25 * (1 - outk(ramp(g, FLOOD + 34, FLOOD + 41))) : pop) * (failed ? 1 + .12 * (1 - ramp(g, 0, 6)) : 1), r: -.02, max: 484, w: 18, shadow: 4 });
  for (let i = 0; i < 10; i++) { const cur = i === R.i, ok = i < R.i || cur && done; let s = 1; if (cur && !done) s = 1.25; if (cur && done) s = 1 + .85 * (1 - ramp(g, 0, 8)); at(139 + i * 33.1, 218, () => { P(FLAME, ok ? '#ff7a1a' : cur ? failed ? '#8c879c' : '#ffe13a' : '#14143a99', 3.6); if (ok) P('M0 -5C5 2 5 12 0 13C-5 12 -5 4 0 -5Z', '#ffe13a', 0); if (cur && failed) L('M-6 -5L6 9M6 -5L-6 9', 3.4, '#fff'); }, 0, s); }
  c.fillStyle = G(735, 1024, '#4a4f86', '#2b2d5c', '#1a1a3c'); c.fillRect(0, 737, W, 290); c.save(); c.beginPath(); c.rect(0, 739, W, 20); c.clip(); c.fillStyle = '#ffd23f'; c.fillRect(0, 737, W, 24); for (let i = -1; i < 16; i++) P(`M${i * 42} 762L${i * 42 + 22} 736H${i * 42 + 43}L${i * 42 + 21} 762Z`, NAVY, 0); c.restore(); L('M-5 737H600M-5 760H600', 4);
  const cold = h < .3 && !wet, bl = .5 + .5 * Math.sin(f * .55), sc = rr(30, 785, 366, 142, 10); P(rr(22, 777, 382, 158, 17), G(777, 935, '#ffd977', '#e08a1e'), 5); P(sc, '#0a1026', 4); c.save(); c.clip(sc); c.fillStyle = cold ? `rgba(60,150,255,${.16 + .2 * bl})` : `rgba(255,90,20,${.16 * clamp(h)})`; c.fillRect(20, 780, 400, 160);
  // caméra thermique : rangées de dents, puis jauge
  for (const s of [1, -1]) for (let i = 0; i < 7; i++) { const k = clamp(h * 1.25 - .22 * rnd(i, 3) + .04 * Math.sin(f * .3 + i)), lostT = failed && g > 10 && i < 3; at(58 + i * 33, s > 0 ? 798 : 882, () => { c.scale(1, s); if (!lostT) { P('M-14 0H14L12 20Q0 42 -12 20Z', wet ? '#dff3ff' : mixc('#2a5fc0', k > .5 ? '#ffb52e' : '#c03a8a', k > .5 ? 1 : k * 2), 3, '#0a1026'); if (k > .6 && !wet) E(0, 12, 6, 8, '#fff3a8', 0); } else P('M-14 0H14L10 8L3 4L-4 10L-12 5Z', '#4d5a80', 3, '#0a1026'); }); }
  P(rr(44, 890, 226, 24, 12), '#1b2547', 3, '#8fb4e8'); const gw = 218 * clamp(h / 1.25); if (gw > 14) P(rr(48, 894, gw, 16, 8), GX(48, 0, 266, 0, '#3f8cff', '#c04ad0', '#ff4b2a', '#ffb52e', '#fff3a8'), 0);
  const deg = Math.round((lerp(32, 2000, clamp(h, 0, 1.3)) + (h > .05 ? Math.sin(f * 1.7) * 5 : 0)) / (h > .05 ? 5 : 1)) * (h > .05 ? 5 : 1); T('HEAT', 334, 813, 20, '#fff', { w: 1 }); T(deg + '°F', 334, 854, 40, cold || wet ? '#8fd0ff' : h > 1.05 ? '#fff3a8' : '#ffb52e', { w: 1, max: 108 }); const word = failed ? 'FROZEN' : wet ? 'SOAKED' : done ? 'MELTED' : f < R.H ? 'READY' : R.final && P01(R, f) > SURGE ? 'OVERHEAT!' : cold ? 'COOLING!' : 'MELTING'; T(word, 334, 899, 18, failed || cold ? '#8fd0ff' : done ? '#5dffa8' : '#ff9a5a', { w: 1, max: 112 }); c.restore();
  let nj = R.loop ? 0 : R.jar, pj = 1; if (R.fail) [30, 33, 36].forEach((q, i) => { if (f >= R.C + q) { nj++; pj = 1 + .25 * (1 - ramp(f, R.C + q, R.C + q + 4)); } const k = ramp(f, R.C + q - 11, R.C + q); if (k > 0 && k < 1) rock(lerp(236, 466, k), lerp(650, 880, k) - 120 * Math.sin(Math.PI * k), 1.3, f * .4 + i, i); });
  const J = 'M430 806H502C510 813 512 822 512 830V916Q512 932 496 932H436Q420 932 420 916V830C420 822 422 813 430 806Z'; P(J, '#ffffff1e', 0); inside(J, () => { for (let i = 0; i < nj; i++) rock(437 + (i % 4) * 19 + (Math.floor(i / 4) % 2) * 7, 916 - Math.floor(i / 4) * 21, 1, rnd(i, 3) * 6, i); }); P(J, null, 5); P(rr(428, 789, 76, 17, 6), '#aab4ff66', 5); L('M432 834V884', 5, '#fff', .75); T('x' + nj, 522, 914, 25, '#fff', { align: 'left', w: 8, s: pj, max: 46 });
}
/* transition : rideau de lave qui coule puis s'écoule */
function wipe(f) {
  for (const S of [...FLAT.filter(r => !r.i && r.ci).map(r => r.s), LOOP]) {
    if (f < S - 10 || f > S + 8) continue; const inn = f <= S, edge = q => { const k = inn ? ramp(f, S - 10, S - 1) ** 1.3 : ramp(f, S + 1, S + 8) ** 1.3, amp = 40 + 130 * rnd(q, 2); return lerp(-240, 1100, k) + amp * (q % 2 ? 1 : .15); };
    const wave = () => { let d = `L-40 ${edge(0)}L0 ${edge(0)}`; for (let q = 0; q < 9; q++) { const x = q * 72, x2 = x + 72; d += `C${x + 30} ${edge(q)} ${x2 - 30} ${edge(q + 1)} ${x2} ${edge(q + 1)}`; } return d; };
    const pth = inn ? new Path2D('M-40 -80' + wave() + 'V-80Z') : new Path2D('M-40 1200' + wave() + 'V1200Z'); c.save(); P(pth, G(0, 1024, '#ff5a1a', '#e0220e', '#ff7a1a'), 24, '#7a0f0a'); P(pth, null, 11, '#ffd23f'); c.clip(pth); for (let i = 0; i < 16; i++) { const r = 20 + 40 * rnd(i, 1); E(rnd(i, 2) * 576, (rnd(i, 3) * 1024 + f * 9) % 1024, r * 1.5, r * .7, i % 2 ? '#ffb52e' : '#a5160a', 0); } c.restore();
  }
}
/* finale : l'iceberg fondu inonde tout */
function flood(f, g) {
  const k = smooth(ramp(g, FLOOD, FLOOD + 26)); if (k <= 0) return; const y = lerp(760, 362, k), q = (o, a) => { let d = `M-250 1000V${y + o}`; for (let x = -250; x <= 850; x += 20) d += `L${x} ${(y + o + Math.sin(x * .02 + f * .16 + o) * a).toFixed(1)}`; return new Path2D(d + 'V1000Z'); };
  P(q(-10, 13), '#bdf0ff88', 0); P(q(0, 11), G(y, 780, '#7fdcff55', '#2f95f066', '#1560c48c'), 6, '#e9fbff'); for (let i = 0; i < 26; i++) { const t = ((f * (1.5 + rnd(i, 1) * 2) + rnd(i, 2) * 500) % 500), by = 740 - t; if (by > y + 16) E(rnd(i, 3) * 576 + Math.sin(f * .1 + i) * 6, by, 4 + rnd(i, 4) * 9, 4 + rnd(i, 4) * 9, '#ffffff44', 2.5, 0, '#ffffffbb'); }
  const d = ITEMS.duck, dx = lerp(-120, 210, smooth(ramp(g, FLOOD + 14, FLOOD + 60))); at(dx - 60, y - 26 + Math.sin(dx * .02 + f * .16) * 11, () => { c.scale(-.8, .8); d.draw(d.sil); P(d.sil, null, 6); }, Math.sin(f * .16 + 1) * .12, .95); // le canard rescapé
}
/* ---------- image ---------- */
function frame(f) {
  f = Math.round(f); const R = rungAt(f), B = R.B, it = R.it, z = zoomOf(R, f), g = f - R.C, failed = R.fail && g >= 0, done = !R.fail && g >= 0, h = heat(R, f), st = stress(R, f), k = P01(R, f), wet = R.final && g >= FLOOD + 14, surge = R.final && f < R.C && k > SURGE;
  c.setTransform(K, 0, 0, K, 0, 0); backdrop(B, z, f); c.save(); const sh = (g >= 0 && g < 9 ? (R.fail ? 7 : 3 + 5 * hard(R)) * (1 - g / 9) : 0) + (surge ? 4 : 0); c.translate(240 + (rnd(f, 41) - .5) * sh * 2, AX + (rnd(f, 42) - .5) * sh * 2); c.scale(z, z); c.translate(-240, -AX);
  const po = { a: jaw(R, f), x: hingeX(B) + Math.sin(f * .07) * 2, y: AX + Math.sin(f * .105) * 2 }; if (f < R.C && st > .2) { po.x += (rnd(f, 5) - .5) * 5 * st; po.y += (rnd(f, 6) - .5) * 4 * st; } if (f >= R.H - 3 && f < R.H + 6) po.x -= 9 * Math.sin(Math.PI * ramp(f, R.H - 3, R.H + 6)); if (failed) { po.x += 24 * outk(ramp(g, 1, 7)) + (g > 20 ? (rnd(f, 7) - .5) * 7 : 0); } if (wet) po.y += 7 * Math.sin(f * .16);
  const hs = (rot, fn) => { c.save(); c.translate(po.x, po.y); c.scale(B.z, B.z); c.rotate(rot * D2R); c.translate(-B.h[0], -B.h[1]); fn(); c.restore(); };
  hs(0, () => B.body()); puddle(R, f);
  // intérieur de la bouche, puis objet, puis mâchoires
  const ua = po.a - B.su, la = -po.a * 1.15 - B.sl, rp = (q, r) => { const dx = q[0] - B.h[0], dy = q[1] - B.h[1], a = r * D2R; return [B.h[0] + dx * Math.cos(a) - dy * Math.sin(a), B.h[1] + dx * Math.sin(a) + dy * Math.cos(a)]; }, mx = (a, b, q) => a.map((v, i) => lerp(v, b[i], q)), u0 = rp(B.u[0], ua), u1 = rp(B.u[1], ua), l0 = rp(B.l[0], la), l1 = rp(B.l[1], la);
  hs(0, () => { P(new Path2D(`M${mx(u0, u1, .16)}L${u1}L${B.h}L${l1}L${mx(l0, l1, .16)}Z`), GX(u0[0], 0, u1[0], 0, mixc('#6b0d26', '#c23a10', h * .6), '#2c0410'), 0); P(new Path2D(`M${mx(l0, l1, .25)}Q${(l0[0] + l1[0]) / 2 + 10} ${(l0[1] + l1[1]) / 2 - 36} ${l1}Z`), '#e9707e', 0); });
  const ent = f - R.s - R.n0; let ix = TIP - 430 * .6 ** Math.max(0, ent); if (ent < 0) ix = -260; const out = Math.max(0, f - (done ? R.C + 5 : R.E)); if (done) ix -= 9 * outk(ramp(g, 0, 4)) + 34 * out ** 1.35; if (failed) ix -= 14 * outk(ramp(g, 1, 7)); if (f < R.C && st > .3) ix += (rnd(f, 8) - .5) * 3 * st; if (ix > -250) drawItem(R, f, ix, h);
  hs(0, () => P(new Path2D(`M${u1}L${B.h[0] + 46} ${B.h[1] + 6}L${l1}Z`), '#8f4354', 7));
  const S = { mode: failed && g < 12 ? 'pain' : wet && (g % 40) > 34 ? 'blink' : done && !R.final && g > 5 && g < 9 && R.i % 3 === 1 ? 'blink' : 'open', strain: failed ? .5 : surge ? .9 : wet ? 0 : st }, lost = failed && g >= 12, rot = (r, fn) => hs(r, fn);
  TOOTHFX = lavaFill(h, wet); rot(la, () => { B.tl.length && row(B, false, { lost }); }); TOOTHFX = null; rot(la, () => { B.lower(); L(`M${B.l[0]}L${B.l[1]}`, 11, B.lip); });
  TOOTHFX = lavaFill(h, wet); rot(ua, () => { row(B, true, { lost }); }); TOOTHFX = null;
  rot(ua, () => { B.upper(S); B.name === 'You' || 0; L(`M${B.u[0]}L${B.u[1]}`, 11, B.lip); const sw = sweatDrop(B, f); if (f < R.C && !surge) { sw(0, 0, ramp(st, .28, .36)); sw(26, 50, ramp(st, .58, .66), .9); sw(54, 4, ramp(st, .85, .92), .85); } if (surge) L(`M${B.vein[0] - 26} ${B.vein[1] - 10}l22 8l14 -26M${B.vein[0] - 4} ${B.vein[1] - 2}l8 30M${B.vein[0] + 4} ${B.vein[1] - 12}l26 -4`, 8, '#d8334c'); });
  // gel : givre sur la tête et souffle froid
  if (failed && g > 8) { const a = ramp(g, 8, 22); hs(ua, () => { c.globalAlpha = a; const x0 = B.u[0][0], x1 = B.u[1][0]; for (let i = 0; i < 5; i++) { const x = lerp(x0 + 24, x1 - 10, i / 4), l = (26 + 34 * rnd(i, 2)) * a; P(`M${x - 10} ${B.u[0][1] - 4}L${x + 10} ${B.u[0][1] - 4}L${x} ${B.u[0][1] + l}Z`, '#d9f6ff', 4.5); } c.globalAlpha = 1; }); for (let i = 0; i < 4; i++) { const t = ((g + i * 9) % 36) / 36; c.fillStyle = `rgba(225,246,255,${.7 * (1 - t) * a})`; c.beginPath(); c.arc(po.x - 190 * (B.z / .5) * .8 - 90 * t, AX - 4 - 30 * t + i * 5, 10 + 24 * t, 0, 7); c.fill(); } }
  teethGlow(B, po, wet ? 0 : clamp(h) * (.75 + .25 * Math.sin(f * .5)), lost); falling(R, f);
  // vapeur / fumée, étincelles de fusion
  const bx = TIP + BX; if (f >= R.H) { const s1 = Math.min(R.C + 4, R.fail ? R.H + R.D : R.C + 4); steam(f, R.H, s1, bx, AX - it.h * .7, R.D > 40 ? 2.2 : 1.6, it.cold ? 1.05 : .75, it.cold ? '255,255,255' : '90,70,90'); if (failed) steam(f, R.C, R.C + 16, bx + 20, AX, .7, 1.15); if (R.final && done) steam(f, R.C, R.C + 26, bx - 40, AX + 10, .5, 1.5); }
  if (f >= R.H && f < R.C) for (let i = 0; i < 12; i++) { const t0 = f - (i % 6), a = rnd(t0, i), t = (i % 6) / FPS; if (rnd(t0, i + 30) > .25 + .6 * h) continue; const X = bx + (rnd(t0, i + 3) - .5) * 90 + (a - .5) * 340 * t, Y = AX + (i % 2 ? 1 : -1) * it.h * (1 - melt(R, f)) * .8 - 260 * rnd(t0, i + 9) * t + 700 * t * t; L(`M${X} ${Y}l${(a - .5) * 12} ${-5}`, 4.5, i % 3 ? '#ffd23f' : '#fff3a8'); }
  if (done) { burst(f, R.C, bx, AX, R.final ? 44 : 24, { v: R.final ? 720 : 430, up: 120, draw: (x, y, i, t, r) => drop(x, y, .7 + rnd(i, 5) * .9, r, i % 4 === 0 && !it.cold ? '#ff8a1a' : it.drip) }); if (hard(R) > .3) burstStar(f, R.C, bx, AX); }
  if (surge && k < SURGE + .07) { c.globalAlpha = .45; c.fillStyle = '#ffb52e'; c.fillRect(-200, -200, 1000, 1400); c.globalAlpha = 1; } if (surge) burstStar(f, R.H + Math.ceil(R.D * SURGE), bx, AX);
  if (failed) { burst(f, R.C + 12, FRONT + 34, AX + 6, 12, { v: 260, up: 60, draw: (x, y, i, t) => rock(x, y, .8 + rnd(i, 4) * .6, i + t * 7, i) }); burst(f, R.C + 12, FRONT + 34, AX, 14, { v: 180, up: 30, draw: (x, y, i, t) => E(x, y, 10 + 30 * t, 8 + 24 * t, `rgba(150,145,165,${Math.max(0, .5 - t)})`, 0) }); }
  if (R.final && g >= 0) flood(f, g);
  c.restore(); hud(R, f); wipe(f);
}
async function init(ov) { Object.assign(EP, ov || {}); const cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d'); await document.fonts.load('900 semi-expanded 40px Archivo', 'AÉ'); build(); return N; }
const grab = (f, q = .93) => { frame(f); return document.getElementById('c').toDataURL('image/jpeg', q).split(',')[1]; };
const events = () => ({ dur: DUR, surge: SURGE, flood: FLOOD / FPS, rungs: FLAT.map(R => ({ s: R.s / FPS, n0: R.n0 / FPS, H: R.H / FPS, C: R.C / FPS, E: R.E / FPS, f: [R.s, R.H, R.C, R.E], i: R.i, ci: R.ci, first: !R.i, fail: R.fail, final: R.final, snd: R.it.snd, cold: !!R.it.cold, hot: !!R.it.hot, hard: hard(R), voice: R.B.voice })), wipes: [...FLAT.filter(r => !r.i && r.ci).map(r => r.s), LOOP].map(x => x / FPS) });
