/* « Headbutt Test » : la bête recule, baisse la tête et charge ; l'objet se fissure à chaque coup puis éclate. Tout est fonction du numéro d'image.
   EP = { items:[…], champs:[{ id, stop }] } ; hits = images des impacts, le dernier (C) casse l'objet ou assomme la bête. */
'use strict';
let DUR, N, LOOP, FLAT = [], SEIS = [];
const GY = 737, IX = 296, REST = [470, 436];
function build() {
  let f = 0, ko = 0;
  EP.champs.forEach((ch, ci) => {
    const last = ch.stop ?? EP.items.length - 1;
    for (let i = 0; i <= last; i++) {
      const fail = ch.stop === i, near = last - i, final = i === last && !fail, n = fail ? 4 : final ? 5 : near === 1 ? 3 : near === 2 ? 2 : 1, lag = !i && ci ? 20 : 0, H = f + lag + (ci ? 13 : 15), gaps = { 1: [], 2: [13], 3: [12, 13], 4: [14, 13, 25], 5: [14, 12, 11, 30] }[n], hits = [H]; gaps.forEach(g => hits.push(hits[hits.length - 1] + g));
      const C = hits[n - 1], E = C + (fail ? 50 : final ? 122 : ci ? 16 : 18); FLAT.push({ ci, ch, B: BEASTS[ch.id], i, s: f, n0: lag, H, hits, C, E, fail, final, last: i === last, it: ITEMS[EP.items[i]], ko }); f = E;
    }
    if (ch.stop !== undefined) ko++;
  });
  LOOP = f; N = f + 8; DUR = N / FPS; for (let k = -100; k <= N; k++) { let e = 0; const R = k < 0 ? null : rungAt(k); if (R && !R.loop) R.hits.forEach((h, j) => { if (k >= h) e = Math.max(e, (.35 + .65 * (j + 1) / R.hits.length * hard(R)) * Math.exp(-(k - h) / 7)); }); for (let q = 0; q < 4; q++) SEIS.push((rnd(k, q) - .5) * (2 + 46 * e)); }
}
const rungAt = f => { if (f >= LOOP) return { ...FLAT[0], s: LOOP, H: LOOP + 15, hits: [LOOP + 15], C: LOOP + 15, E: LOOP + 40, loop: 1 }; let r = FLAT[0]; for (const q of FLAT) if (q.s <= f) r = q; return r; };
const hard = R => (R.hits.length - 1) / 3.2, MX = R => Math.min(1, hard(R));
const nHit = (R, f) => R.hits.filter(h => f >= h).length;
const dmg = (R, f) => { const n = nHit(R, f); if (!R.fail && f >= R.C) return 1; return n / R.hits.length * (R.fail ? .72 : .85); };
const stress = (R, f) => { const n = nHit(R, f); if (R.fail && f >= R.C) return 1; if (R.hits.length < 3 || !n) return 0; return MX(R) * clamp(n / (R.hits.length - 1)) * (f >= R.C ? 1 - ramp(f, R.C, R.C + 10) : 1); };
const zoomOf = (R, f) => { const m = 1 + .2 * MX(R), n = R.hits.length; if (n < 3) return 1; return f < R.C ? lerp(1, m, smooth(ramp(f, R.H, R.C - 2))) : lerp(m + .04, 1, smooth(ramp(f, R.C + 6, R.C + 20))); };
const KOPECK = 74; // après C dans la finale : le poussin donne son coup de tête
/* position de la charnière + rotation de la tête */
function pose(R, f) {
  const B = R.B, z = B.z, w = Math.sin(f * .11) * 3, rest = { x: REST[0], y: REST[1] + w, r: 0 }, rr0 = B.r * D2R, dx = (B.k[0] - B.h[0]) * z, dy = (B.k[1] - B.h[1]) * z, iy = GY + R.it.iy, hitP = { x: IX - (dx * Math.cos(rr0) - dy * Math.sin(rr0)), y: iy - (dx * Math.sin(rr0) + dy * Math.cos(rr0)), r: B.r };
  const back = q => ({ x: 556 + 26 * q, y: hitP.y * .4 + REST[1] * .6 - 10 * q, r: B.r * .85 }), mp = (a, b, k) => ({ x: lerp(a.x, b.x, k), y: lerp(a.y, b.y, k), r: lerp(a.r, b.r, k) }), ko = { x: 462, y: REST[1] + 30, r: 6 }, kb = { x: 476, y: Math.min(hitP.y - 30, 520), r: 9 };
  if (f >= R.C) {
    const g = f - R.C;
    if (R.fail) { const p = g < 5 ? mp(hitP, kb, outk(g / 5)) : mp(kb, ko, smooth(ramp(g, 5, 16))); p.x += Math.sin(g * .24) * 13; p.y += Math.cos(g * .48) * 4; p.r += Math.sin(g * .24) * 7; return p; }
    if (R.final) { const look = { x: 456, y: 536, r: -30 }; if (g < KOPECK) { let p = mp(hitP, rest, smooth(ramp(g, 1, 12))); p = mp(p, look, smooth(ramp(g, 34, 50))); return p; } const k = g - KOPECK, p = mp(look, { x: 482, y: 430, r: 9 }, outk(ramp(k, 0, 5))); p.x += Math.sin(k * .24) * 12 + 150 * ramp(k, 26, 40) ** 2; p.y += 330 * ramp(k, 24, 40) ** 2; p.r += Math.sin(k * .24) * 7 + 50 * ramp(k, 24, 40) ** 2; return p; }
    return g < 2 ? { ...hitP, x: hitP.x - 10 * g } : mp({ ...hitP, x: hitP.x - 20 }, rest, smooth(ramp(g, 2, 11)));
  }
  let a = -99, b = R.H, i = 0; for (; i < R.hits.length; i++) if (f < R.hits[i]) { b = R.hits[i]; a = i ? R.hits[i - 1] : -99; break; }
  const from = i ? hitP : rest, start = i ? a : b - 13, big = i === R.hits.length - 1 && R.hits.length > 2 ? 1 : 0, ch = b - 3;  // charge : 3 images
  if (f >= ch) { const k = (f - ch) / 3; return mp(back(big), hitP, k ** 1.4); }
  const p = mp(from, back(big), i ? outk(ramp(f, start, start + (ch - start) * .75)) : smooth(ramp(f, start, ch - 1))); if (big) { p.x += Math.sin(f * 1.3) * 2.5; p.y += Math.sin(f * .9) * 3; } return p;
}
/* ---------- corps : épaule, cou, pattes avant ---------- */
function body(R, f, p) {
  const B = R.B, [c1, c2, hoof] = B.body, S = B.human ? [p.x + 78, 662] : [p.x + 128, 610], run = f < R.C && R.hits.some(h => f >= h - 5 && f < h) ? 1 : 0, dead = R.final && f >= R.C + KOPECK + 24 ? 1 : 0, neckTo = [p.x + 22, p.y + 12], sw = run ? Math.sin(f * 2.1) * 42 : Math.sin(f * .11) * 3;
  if (dead) S[1] += 330 * ramp(f, R.C + KOPECK + 24, R.C + KOPECK + 40) ** 2;
  if (B.human) { limb([S[0] + 20, S[1] - 20], [S[0] + 96 - sw * .4, S[1] + 30], 24, 20, shade(c1, .8)); limb([neckTo[0] + 6, neckTo[1] + 10], [S[0], S[1] - 20], B.neck * .9, B.neck, '#b36c42'); P(`M${S[0] - 78} ${GY + 90}C${S[0] - 84} ${S[1] - 10} ${S[0] - 50} ${S[1] - 66} ${S[0]} ${S[1] - 62}C${S[0] + 70} ${S[1] - 60} ${S[0] + 130} ${S[1] - 20} ${S[0] + 160} ${GY + 90}Z`, GX(S[0] - 80, 0, S[0] + 140, 0, c1, c2), 5); T('YOU', S[0] - 14, S[1] + 24, 27, hoof, { w: 6 }); limb([S[0] + 44, S[1] - 14], [S[0] + 70 - sw * .5, GY + 36], 28, 24, shade(c1, 1.1)); return; }
  const leg = (x, d, k) => { const a = [S[0] + x, S[1] + 40], b = [S[0] + x + d, GY - 12]; limb(a, b, 44 * B.neck / 74 + 6, 24 * B.neck / 74 + 8, shade(c1, k)); P(rr(b[0] - 26, GY - 24, 50, 24, 7), hoof, 5); };
  leg(64, -sw, .72);
  P(`M${S[0] - 130} ${S[1] + 20}C${S[0] - 134} ${S[1] - 90} ${S[0] - 60} ${S[1] - (B.hump ? 230 : 130)} ${S[0] + 50} ${S[1] - (B.hump ? 210 : 120)}C${S[0] + 200} ${S[1] - 100} ${S[0] + 330} ${S[1] - 70} ${S[0] + 340} ${S[1] + 40}C${S[0] + 200} ${S[1] + 130} ${S[0] - 90} ${S[1] + 130} ${S[0] - 130} ${S[1] + 20}Z`, G(S[1] - 130, S[1] + 110, shade(c1, 1.06), c2), 5);
  limb(neckTo, [S[0] - 10, S[1] - 12], B.neck * .82, B.neck * 1.12, G(p.y - 40, S[1] + 70, shade(c1, 1.05), shade(c1, .86)));
  if (B.wool) for (let i = 0; i < 11; i++) { const x = S[0] - 80 + (i % 4) * 58, y = S[1] - 66 + Math.floor(i / 4) * 50 + (i % 2) * 14; L(`M${x} ${y}q14 -18 28 0q-4 18 -16 12`, 5, c2); }
  else for (let i = 0; i < 9; i++) { const x = S[0] - 60 + (i % 3) * 60, y = S[1] - 60 + Math.floor(i / 3) * 44; L(`M${x} ${y}q6 12 16 14`, 5, shade(c2, .85), .7); }
  leg(-34, sw, .95);
}
/* ---------- destruction : fissures et morceaux partagent la même géométrie ---------- */
const SEC = 9, RAD = [0, 74, 158, 420];
const fx = (it, j, k) => { const a = 1.35 + (j % (SEC + 1)) * (3.6 / SEC) + (j && j < SEC ? (rnd(j, it.rx) - .5) * .26 : 0) + (k ? (rnd(j, k * 7 + it.rx) - .5) * .2 : 0), r = RAD[k] * (k && k < 3 ? .82 + .36 * rnd(j, k + it.rx) : 1); return [it.rx - 8 + Math.cos(a) * r, it.iy + Math.sin(a) * r]; };
function cracks(it, p) { if (p <= 0) return; inside(it.sil, () => { for (let j = 0; j <= SEC; j++) { const L1 = p * 1.25 - rnd(j, 3) * .28; if (L1 <= 0) continue; const a = fx(it, j, 0), b = fx(it, j, 1), e = fx(it, j, 2), z = fx(it, j, 3), k1 = ramp(L1, 0, .35), k2 = ramp(L1, .35, .7), k3 = ramp(L1, .7, 1.2); let d = `M${a}`; const seg = (u, v, k, s) => { const m = [lerp(u[0], v[0], .5 * k) + (rnd(j, s) - .5) * 16 * k, lerp(u[1], v[1], .5 * k) + (rnd(j, s + 1) - .5) * 16 * k]; d += `L${m}L${lerp(u[0], v[0], k)} ${lerp(u[1], v[1], k)}`; }; seg(a, b, k1, 1); if (k2) seg(b, e, k2, 4); if (k3) seg(e, z, k3 * .45, 7); L(d, 8, it.in[0], .75); L(d, 4.5, '#1a0f22'); } if (p > .4) for (let j = 0; j < SEC; j++) if (rnd(j, 12) < p * .8) L(`M${fx(it, j, 1)}L${fx(it, j + 1, 1)}`, 4.5, '#1a0f22'); if (p > .55) for (let j = 0; j < SEC; j++) if (rnd(j, 13) < p * .55) L(`M${fx(it, j, 2)}L${fx(it, j + 1, 2)}`, 4.5, '#1a0f22'); E(it.rx, it.iy, 14 + 18 * p, 20 + 22 * p, '#1a0f22', 0); }); }
function pieces(R, g) {
  const it = R.it, ox = IX - it.rx; if (g > 34) return;
  const one = (pts, id) => { const cx = pts.reduce((s, q) => s + clamp(q[0], -125, 125), 0) / pts.length, cy = pts.reduce((s, q) => s + clamp(q[1], -240, 0), 0) / pts.length, d = Math.hypot(cx - it.rx, cy - it.iy), t = g / FPS, v = 620 * Math.exp(-d / 330), ux = (cx - it.rx - 60) / (d + 70), uy = (cy - it.iy) / (d + 50), [dx, dy] = fly(ux * v - 90, uy * v - 190 - 170 * rnd(id, 3), t * 1.15, 1500), pth = new Path2D(`M${pts.map(q => q.map(v => v.toFixed(1)).join(' ')).join('L')}Z`);
    if (cy + dy > 330) return; c.save(); c.translate(ox + cx + dx, GY + cy + dy); c.rotate((rnd(id, 5) - .6) * t * 9); c.translate(-cx, -cy); c.save(); c.clip(pth); it.draw(it.sil); inside(it.sil, () => { L(new Path2D(pth), 20, it.in[1]); L(new Path2D(pth), 9, it.in[0]); }); P(it.sil, null, 6); c.restore(); inside(it.sil, () => L(new Path2D(pth), 4.5)); c.restore(); };
  for (let k = 2; k >= 0; k--) for (let j = 0; j < SEC; j++) one(k ? [fx(it, j, k), fx(it, j + 1, k), fx(it, j + 1, k + 1), fx(it, j, k + 1)] : [fx(it, j, 0), fx(it, j, 1), fx(it, j + 1, 1)], j + k * 20);
}
/* ---------- décor, étoiles, tableau de bord ---------- */
const STAR = 'M0 -14L4.2 -4.6L14 -4.2L6.4 2.2L9 12L0 6.4L-9 12L-6.4 2.2L-14 -4.2L-4.2 -4.6Z';
function backdrop(B, z) {
  c.fillStyle = RG(250, 520, 640, ...B.bg); c.fillRect(0, 0, W, 780); const zz = 1 + (z - 1) * .3; c.save(); c.translate(240, 600); c.scale(zz, zz); c.translate(-240, -600);
  for (let r = -1; r < 11; r++) for (let q = -1; q < 8; q++) { const x = q * 88 + (r % 2 ? 44 : 0), y = r * 78; c.globalAlpha = .08 + .07 * rnd(r, q); P(`M${x + 30} ${y}L${x} ${y + 30}L${x + 30} ${y + 60}L${x + 48} ${y + 60}L${x + 18} ${y + 30}L${x + 48} ${y}Z`, '#fff', 0); c.globalAlpha = 1; } c.restore();
}
function dizzy(x, y, f, k, s = 1) { if (k <= 0) return; for (let i = 0; i < 5; i++) { const a = f * .16 + i * 1.257; at(x + Math.cos(a) * 82 * s, y + Math.sin(a) * 20 * s, () => P(STAR, i % 2 ? '#ffe13a' : '#fff', 3), a, (1.15 + .3 * Math.sin(a)) * s * k); } }
function hud(R, f) {
  const B = R.B, g = f - R.C, failed = R.fail && g >= 0, beaten = R.final && g >= KOPECK, done = !R.fail && g >= 0, pop = 1 + .16 * (1 - outk(ramp(f - R.s, 0, 5))), big = beaten ? 'TINY CHICK' : R.it.en;
  T((B.name + ' VS').toUpperCase(), 288, 111, 27, '#ffe23d', { w: 9, max: 420 }); T(big, 288, 158, 64, failed || beaten ? '#ff4b5e' : '#fff', { s: (beaten ? 1 + .3 * (1 - outk(ramp(g, KOPECK, KOPECK + 6))) : pop) * (failed ? 1 + .12 * (1 - ramp(g, 0, 6)) : 1), r: -.02, max: 484, w: 18, shadow: 4 });
  for (let i = 0; i < 10; i++) { const cur = i === R.i, ok = i < R.i || cur && done; let s = 1; if (cur && !done) s = 1.25; if (cur && done) s = 1 + .85 * (1 - ramp(g, 0, 8)); at(139 + i * 33.1, 218, () => { P(STAR, ok ? '#fff' : cur ? failed ? '#f0344b' : '#ffe13a' : '#14143a99', 3.6); if (cur && failed) L('M-7 -7L7 7M7 -7L-7 7', 3.2, '#fff'); }, 0, s); }
  c.fillStyle = G(735, 1024, '#4a4f86', '#2b2d5c', '#1a1a3c'); c.fillRect(0, 737, W, 290); c.save(); c.beginPath(); c.rect(0, 739, W, 20); c.clip(); c.fillStyle = '#ffd23f'; c.fillRect(0, 737, W, 24); for (let i = -1; i < 16; i++) P(`M${i * 42} 762L${i * 42 + 22} 736H${i * 42 + 43}L${i * 42 + 21} 762Z`, NAVY, 0); c.restore(); L('M-5 737H600M-5 760H600', 4);
  // radio du cerveau + sismographe + force
  const st = stress(R, f), out = failed || beaten, red = out || (f < R.C && st > .55), bl = .5 + .5 * Math.sin(f * .55), col = red ? '#ff4b62' : '#45e6ff', sc = rr(30, 785, 366, 142, 10); P(rr(22, 777, 382, 158, 17), G(777, 935, '#ffd977', '#e08a1e'), 5); P(sc, '#0a1026', 4); c.save(); c.clip(sc); if (red) { c.fillStyle = `rgba(210,24,48,${out ? .18 + .22 * bl : .16})`; c.fillRect(20, 780, 400, 160); }
  let since = 99, lh = beaten ? R.C + KOPECK : R.hits.filter(h => f >= h).pop(); if (lh !== undefined) since = f - lh; const bx = since < 30 ? Math.cos(since * 1.1) * -15 * Math.exp(-since / 7) * (.5 + MX(R)) : 0, sq = since < 8 ? 1 - .22 * Math.exp(-since / 3) : 1;
  c.globalAlpha = .22; E(94, 852, 58, 54, col, 0); c.globalAlpha = 1; P('M46 868C28 812 60 792 100 794C144 796 160 830 150 868C146 888 138 890 134 906H84L80 892C64 894 50 890 46 868Z', '#16264f', 4, col); L('M58 862q12 -8 24 0M92 906V894M106 906V894M120 906V894', 4, col);
  at(103 + bx, 838, () => { const b = out ? '#ff7d92' : st > .4 ? '#ffb3b8' : '#ff9ec4'; [[-22, 4, 17], [-12, -12, 17], [6, -17, 17], [22, -8, 16], [26, 8, 14], [6, 10, 17], [-8, 12, 14]].forEach(([x, y, r]) => E(x, y, r, r * .86, b, 6, 0, '#8d2c55')); [[-22, 4, 17], [-12, -12, 17], [6, -17, 17], [22, -8, 16], [26, 8, 14], [6, 10, 17], [-8, 12, 14], [2, 0, 18]].forEach(([x, y, r]) => E(x, y, r, r * .86, b, 0)); L('M-24 2q8 -10 16 0t16 -2t16 2M-10 -14q8 6 16 -2M-6 14q10 -8 20 0', 3.4, '#c94f7c'); if (out) L('M-16 -6l8 8M-8 -6l-8 8M10 -6l8 8M18 -6l-8 8M-6 16q8 -7 14 0', 4, NAVY); }, 0, sq);
  c.beginPath(); for (let x = 0; x <= 96; x += 1.25) { const j = Math.round((f + 100) * 4 - (96 - x) / 1.25), v = SEIS[clamp(j, 0, SEIS.length - 1)]; x ? c.lineTo(168 + x, 856 - v) : c.moveTo(168, 856 - v); } c.lineWidth = 2.8; c.lineJoin = 'round'; c.strokeStyle = col; c.stroke(); L('M163 800V912', 2, col, .4); L('M268 800V912', 2, col, .4);
  const base = (R.i + 1) * 10, n = nHit(R, f), tgt = n ? Math.round(base * (.55 + .45 * n / R.hits.length)) : 0, prev = n > 1 ? Math.round(base * (.55 + .45 * (n - 1) / R.hits.length)) : 0, val = beaten ? 'x_x' : Math.round(lerp(prev, tgt, ramp(since, 0, 4))) + 't';
  T('IMPACT', 332, 815, 20, '#fff', { w: 1 }); T(val, 332, 856, 47, out ? '#ff4b62' : done ? '#5dffa8' : '#fff', { w: 1, max: 108, s: since < 6 ? 1 + .25 * (1 - since / 6) : 1 }); T(out ? 'K.O.' : done ? 'SMASHED' : n ? 'CRACKING' : f > R.H - 9 ? 'CHARGING' : 'READY', 332, 899, 18, out ? '#ff4b62' : done ? '#5dffa8' : '#8fb4e8', { w: 1, max: 112 }); c.restore();
  // bocal à étoiles : une par K.O.
  const add = R.fail ? R.C + 30 : R.final ? R.C + KOPECK + 22 : 1e9, nj = (R.loop ? 0 : R.ko) + (f >= add ? 1 : 0), J = 'M430 806H502C510 813 512 822 512 830V916Q512 932 496 932H436Q420 932 420 916V830C420 822 422 813 430 806Z'; P(J, '#ffffff1e', 0); inside(J, () => { for (let i = 0; i < nj; i++) at(440 + (i % 3) * 26 + (Math.floor(i / 3) % 2) * 8, 914 - Math.floor(i / 3) * 24, () => P(STAR, '#ffe13a', 3), rnd(i, 3) * 2, 1.05 + (f >= add && i === nj - 1 ? .5 * (1 - ramp(f, add, add + 6)) : 0)); }); P(J, null, 5); P(rr(428, 789, 76, 17, 6), '#aab4ff66', 5); L('M432 834V884', 5, '#fff', .75); const k = ramp(f, add - 11, add); if (k > 0 && k < 1) at(lerp(450, 466, k), lerp(420, 890, k * k), () => P(STAR, '#ffe13a', 3), f * .4, 1.5); T('x' + nj, 522, 914, 25, '#fff', { align: 'left', w: 8, max: 46, s: f >= add ? 1 + .3 * (1 - ramp(f, add, add + 5)) : 1 });
}
/* transition : nuage de poussière */
function wipe(f) {
  for (const S of [...FLAT.filter(r => !r.i && r.ci).map(r => r.s), LOOP]) {
    if (f < S - 9 || f > S + 7) continue; const inn = f <= S, P2 = [];
    for (let i = 0; i < 30; i++) { const x = (i % 5) * 144 + (Math.floor(i / 5) % 2 ? 60 : -10) - 20, y = Math.floor(i / 5) * 205 - 20, d = (W - x) / W * 3.2, k = inn ? smooth(ramp(f, S - 9 + d, S - 4 + d)) : 1 - smooth(ramp(f, S + d * .8, S + 3.6 + d)); if (k > .06) P2.push([x, y, 172 * k * (.9 + .25 * rnd(i, 1)), i]); }
    P2.forEach(([x, y, r]) => E(x, y, r, r, '#fff', 14)); P2.forEach(([x, y, r, i]) => E(x, y, r - 3, r - 3, i % 2 ? '#fff3dc' : '#ffe7c0', 0)); P2.forEach(([x, y, r]) => r > 60 && L(`M${x - r * .5} ${y + r * .3}q${r * .2} ${r * .3} ${r * .55} ${r * .18}`, 6, '#d9b98a'));
    if (f >= S - 1 && f <= S) { c.fillStyle = '#ffe7c0'; c.globalAlpha = .6; c.fillRect(0, 0, W, H); c.globalAlpha = 1; }
  }
}
/* finale : le poussin du premier œuf conduisait le char */
function chick(f, g) {
  const k = g - KOPECK, hop = g > 24 && k < -8 ? Math.abs(Math.sin(f * .3)) * 8 : 0, lunge = k > -5 && k < 6 ? Math.sin(Math.PI * ramp(k, -5, 5)) : 0, win = k > 14 ? Math.abs(Math.sin(f * .35)) * 18 : 0, x = 196 + 34 * ramp(g, 40, 56) + 32 * lunge;
  at(x, GY - hop - win - 84 * lunge, () => { L('M-12 -10V0M10 -10V0M-20 0H-6M2 0H18', 5, '#e07a1a'); E(0, -48, 44, 42, G(-90, -6, '#ffe860', '#ffc21f'), 5.5); const fl = win ? -.9 + Math.sin(f * .9) * .4 : .2; at(-12, -46, () => P('M0 -10C-26 -14 -44 0 -50 14C-30 22 -8 18 2 8Z', '#ffb30f', 5), fl); E(20, -60, 9, 10, '#fff', 3.5); E(23, -59, 5, 6, NAVY, 0); L('M8 -76L28 -70', 5); P('M40 -56L64 -46L40 -38Z', '#ff8a1a', 4.5); E(8, -40, 8, 5, '#ff8a7a88', 0); P('M-36 -72C-34 -108 34 -110 38 -74C20 -82 -16 -82 -36 -72Z', '#6d843b', 5.5); P(STAR, null, 0); at(2, -90, () => P(STAR, '#fff', 3), 0, .62); L('M-40 -71C-14 -84 20 -84 44 -72', 6); }, lunge * .3, 1.2);
}
/* ---------- image ---------- */
function frame(f) {
  f = Math.round(f); const R = rungAt(f), B = R.B, it = R.it, z = zoomOf(R, f), g = f - R.C, failed = R.fail && g >= 0, done = !R.fail && g >= 0, st = stress(R, f), n = nHit(R, f), last = n ? R.hits[n - 1] : -99, since = f - last, d = dmg(R, f), beaten = R.final && g >= KOPECK, kg = failed ? g : beaten ? g - KOPECK : -1, p = pose(R, f);
  c.setTransform(K, 0, 0, K, 0, 0); backdrop(B, z); c.save(); const amp = since < 9 ? (4 + 8 * MX(R) + (g >= 0 && since === g ? 4 : 0)) * (1 - since / 9) : 0; c.translate(250 + (rnd(f, 41) - .5) * amp * 2, 590 + (rnd(f, 42) - .5) * amp * 2); c.scale(z, z); c.translate(-250, -590);
  // objet (derrière la tête)
  const ent = f - R.s - R.n0, slide = ent < 0 ? -460 : -340 * .6 ** ent, ox = IX - it.rx, iy = GY + it.iy;
  if (R.final && g >= 0) chick(f, g);
  if (!done && ent > -1) { const knock = since < 12 ? -13 * Math.exp(-since / 3) * Math.cos(since * .9) : 0; c.save(); c.translate(ox + slide + knock, GY); c.rotate(since < 12 ? -.03 * Math.exp(-since / 4) * Math.cos(since) : 0); it.back && it.back(); it.draw(it.sil); cracks(it, d); P(it.sil, null, 6); c.restore(); }
  // poussière de course
  R.hits.forEach((h, j) => { for (let q = 0; q < 5; q++) { const t = f - (h - 4 + q * .7), a = t / 12; if (t >= 0 && a < 1) E(560 + q * 14 - t * 2, GY - 12 - t * 2.2 * rnd(q, j), 10 + 20 * a, 9 + 17 * a, `rgba(255,243,220,${.8 * (1 - a)})`, 0); } });
  body(R, f, p);
  // tête
  const chg = f < R.C && R.hits.some(h => f >= h - 9 && f < h), intro = !R.i && R.ci && f < R.s + R.n0 ? 15 * Math.sin(Math.PI * ramp(f, R.s + 2, R.s + R.n0)) : 0, a = kg >= 0 ? 13 + 3 * Math.sin(kg * .3) : intro ? intro + 1 : R.final && g > 34 ? 2 + 9 * ramp(g, 50, 56) : chg ? 9 : since < 6 ? 3 : 2 + 1.5 * Math.sin(f * .12);
  const S = { mode: kg >= 0 ? 'dizzy' : since < 4 ? 'pain' : done && g > 6 && g < 10 && R.i % 3 === 1 ? 'blink' : 'open', strain: R.final && done ? .3 * ramp(g, 36, 44) : f < R.C ? st : 0, spin: -f * .35 }, k = B.z;
  c.save(); c.translate(p.x, p.y); c.rotate(p.r * D2R); if (since < 3) c.scale(1 - .07 * (3 - since) / 3, 1 + .05 * (3 - since) / 3); c.scale(k, k); c.translate(-B.h[0], -B.h[1]);
  if (kg >= 0) at(330, 560, () => P('M-20 -14C-50 10 -58 60 -36 84C-14 96 10 70 14 6Z', '#ff7d92', 7), .2 + Math.sin(f * .2) * .12);
  headRig(B, a, S, () => { failed ? B.broke() : B.horns(); if (B.human && !failed && st > .3) { c.globalAlpha = .55 * st; E(278, 236, 40, 34, '#ff4b3a', 0); c.globalAlpha = 1; } const sw = sweatDrop(B, f); if (f < R.C) { sw(0, 0, ramp(st, .28, .36)); sw(28, 50, ramp(st, .58, .66), .9); sw(56, 4, ramp(st, .85, .92), .85); } if (R.final && g > 52 && !beaten) sw(0, 0, 1); });
  c.restore();
  if (kg >= 3) dizzy(p.x - 20, p.y - 150 * (k / .43) + 6, f, outk(ramp(kg, 3, 9)), 1.05);
  // lignes de vitesse
  if (chg && f >= R.hits.find(h => h > f) - 4) for (let i = 0; i < 7; i++) L(`M${430 + rnd(i, f) * 80} ${330 + i * 52}h${90 + 90 * rnd(i, f + 1)}`, 5, '#fff', .55);
  // éclats
  if (!done && n) R.hits.slice(0, n).forEach((h, j) => burst(f, h, IX - 14, iy, 9, { v: 330, up: 90, draw: (x, y, i, t) => chip(x, y, 3 + rnd(i, 5) * 5, i + t * 7, it.chip[i % 3]) }));
  if (done) { pieces(R, g); burst(f, R.C, IX - 60, iy, 34, { v: 760, up: 170, draw: (x, y, i, t, r) => it.juice && i % 2 ? drop(x, y, .7 + rnd(i, 5) * .8, r, it.juice) : chip(x, y, 4 + rnd(i, 5) * 7, i + t * 7, it.chip[i % it.chip.length]) }); }
  if (failed) { burst(f, R.C, IX, iy, 9, { v: 520, up: 160, draw: (x, y, i, t) => at(x, y, () => P(STAR, '#ffe13a', 3), t * 8, .7 + rnd(i, 4) * .6) }); if (!B.human && g < 30) { const [dx, dy] = fly(-150, -640, g / FPS, 1300); at(IX + 10 + dx, iy - 30 + dy, () => P('M-18 34C-26 -4 -10 -40 24 -56C14 -20 20 6 26 30L10 20L0 34L-8 22Z', '#f3e6cc', 5), g * .4, .9); } }
  n && burstStar(f, last, IX, iy); if (beaten) burstStar(f, R.C + KOPECK, 296, GY - 156);
  if (since < 3 && n) { c.globalAlpha = .5 - since * .16; c.fillStyle = '#fff'; c.fillRect(-200, -200, 1000, 1400); c.globalAlpha = 1; }
  c.restore(); hud(R, f); wipe(f);
}
async function init(ov) { Object.assign(EP, ov || {}); const cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d'); await document.fonts.load('900 semi-expanded 40px Archivo', 'AÉ'); build(); return N; }
const grab = (f, q = .93) => { frame(f); return document.getElementById('c').toDataURL('image/jpeg', q).split(',')[1]; };
const events = () => ({ dur: DUR, peck: KOPECK / FPS, rungs: FLAT.map(R => ({ s: R.s / FPS, n0: R.n0 / FPS, hits: R.hits.map(h => h / FPS), f: [R.s, R.H, R.C, R.E], C: R.C / FPS, i: R.i, ci: R.ci, first: !R.i, fail: R.fail, final: R.final, snd: R.it.snd, juice: !!R.it.juice, hard: MX(R), voice: R.B.voice })), wipes: [...FLAT.filter(r => !r.i && r.ci).map(r => r.s), LOOP].map(x => x / FPS) });
