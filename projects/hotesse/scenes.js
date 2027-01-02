/* « Hôtesse de l'air, le métier le plus facile de France ? » — Nino = « tu » qui rêve ; Lila = la vraie hôtesse. Motif : le transat posé sur un nuage. */
'use strict';
const DUR = 86.12, B = i => i * 640, NUIT = '#2f2a6b', CIEL = '#bfe6fb';
const TITLE = { l1: "Hôtesse de l'air :", l2: 'un métier facile ?', out: 3.0 };
const KEYS = new Set(['facile', 'gratuitement', 'pays', 'uniforme', 'boissons', 'payé', 'nuages', '10 000', 'vacances', 'monde', 'faux', 'café', 'sécurité', 'secours', 'cabine', 'consignes', 'malaise', 'turbulence', "d'urgence", 'sang-froid', 'assister', 'kilomètres', 'debout', 'horaires', 'nuit', 'jamais', 'mécontents', 'hôtel', 'étoiles', '18', "l'anglais", 'nager', 'cca', 'combien', '1 897', 'brut', 'low-cost', 'primes', 'métier']);
const CAM = [[0, 0], [3.3, B(1)], [6.1, B(2)], [10.5, B(3)], [14.5, B(4)], [17.5, B(5), .01], [20.9, B(6), .01, 'page'], [24.85, B(7), .01, 'page'], [27.4, B(8)], [31.25, B(9)], [37.35, B(10), .01, 'page'], [40.45, B(11)], [44.8, B(12)], [48.1, B(13), .01, 'page'], [51.72, B(14), .01], [53.0, B(15)], [55.85, B(16)], [59.85, B(17), .01, 'page'], [64.1, B(18)], [65.0, B(19)], [69.1, B(20), .01, 'page'], [70.5, B(21)], [77.4, B(22)], [81.1, B(23), .01, 'page'], [84.7, B(24)]];
const PORTALS = [{ a: 15.0, b: 15.8, dir: 1, inn: 30 }, { a: 17.5, b: 18.1, dir: -1, inn: 30 }, { a: 50.1, b: 50.75, dir: 1, inn: 31 }, { a: 51.72, b: 52.3, dir: -1, inn: 31 }];
const INNER = [[15.8, 17.5, 30], [50.75, 51.72, 31]];
/* zooms : [début, fin, force, foyer x, foyer y] */
const ZM = [[.5, 1.5, 1.07, 270, 740], [1.95, 3.0, 1.1, 250, 720], [3.95, 5.9, 1.06, 300, 560], [6.9, 7.3, 1.05, 288, 480], [8.05, 8.9, 1.12, 220, 690], [9.5, 10.2, 1.05, 330, 780], [11.35, 12.3, 1.07, 200, 700], [12.95, 14.2, 1.08, 380, 430], [14.65, 14.85, 1.05, 288, 720], [16.0, 17.1, 1.06, 288, 620], [18.4, 19.0, 1.05, 288, 850], [19.15, 20.6, 1.08, 288, 400], [21.1, 22.1, 1.13, 230, 700], [22.5, 23.1, 1.06, 400, 720], [23.28, 24.5, 1.12, 288, 600], [25.1, 26.3, 1.06, 260, 720], [26.75, 27.2, 1.09, 380, 620], [28.2, 29.5, 1.05, 288, 700], [29.7, 31.0, 1.08, 230, 720], [32.6, 34.0, 1.06, 400, 420], [34.3, 35.2, 1.05, 200, 700], [35.6, 37.0, 1.07, 400, 480], [37.95, 38.55, 1.1, 180, 760], [38.66, 39.4, 1.05, 288, 640], [39.6, 40.3, 1.07, 300, 640], [40.8, 41.9, 1.12, 300, 700], [42.1, 43.1, 1.05, 200, 560], [43.3, 44.6, 1.08, 400, 740], [45.8, 47.6, 1.06, 300, 380], [48.7, 49.9, 1.08, 250, 740], [50.9, 51.5, 1.05, 288, 512], [52.34, 52.9, 1.08, 250, 780], [53.7, 54.6, 1.05, 380, 430], [54.8, 55.6, 1.07, 380, 430], [56.5, 57.5, 1.1, 380, 720], [58.5, 59.6, 1.07, 380, 480], [61.8, 62.9, 1.07, 180, 440], [63.25, 63.95, 1.07, 390, 440], [64.35, 64.9, 1.08, 288, 800], [65.75, 66.5, 1.08, 380, 430], [67.7, 68.9, 1.07, 200, 440], [69.6, 70.3, 1.13, 230, 700], [72.7, 74.6, 1.08, 370, 440], [74.8, 75.7, 1.05, 230, 700], [76.18, 77.2, 1.07, 380, 760], [78.3, 79.1, 1.05, 288, 420], [79.2, 80.1, 1.06, 380, 760], [80.2, 80.9, 1.09, 420, 740], [81.9, 82.8, 1.07, 240, 720], [83.94, 84.5, 1.09, 250, 800], [85.1, 86.1, 1.08, 250, 720]].flatMap(([a, b, z, x, y]) => [[a, z, x, y, .5], [b, 1, x, y, .35]]);
const NIGHT = [[0, 0], [51.6, .85, .1], [53.0, 0, .3]];
const SHAKE = [[23.28, 9, .5], [38.66, 11, .9], [39.6, 6, .5], [83.98, 9, .4]];
const SFX = [[3.9, 'ding', 0], [15.0, 'dive', 1], [17.5, 'dive', -1], [20.9, 'pan', 0], [23.28, 'boom', 0], [24.85, 'pan', 0], [37.35, 'pan', 0], [38.66, 'boom', 0], [39.6, 'ring', .5], [48.1, 'pan', 0], [50.1, 'dive', 1], [51.8, 'ring', .7], [56.9, 'ding', 0], [57.3, 'ding', 0], [59.85, 'pan', 0], [66.0, 'ding', 0], [69.1, 'pan', 0], [73.4, 'ding', 0], [80.2, 'ding', 0], [81.1, 'pan', 0], [83.98, 'boom', 0], [85.2, 'boom', 0]];
Object.assign(POSE, { verre: [52, -24], plateau: [66, -6], carte: [50, -18], tire: [70, 26], stop: [84, -40], mains: [22, 6], caddie: [72, 14], nage1: [84, -30], nage2: [70, 30], salut: [50, -70], poche: [30, 62], donne: [92, 2] });

/* ---------- acteurs ---------- */
const SC = [], scene = (i, back, front, inner) => SC[i] = { back, front, inner }, sky = () => {};
const jig = (a, b, h = 20, fr = 7.5) => T > a && T < b ? Math.abs(Math.sin((T - a) * fr)) * h : 0, pulse = (a, d = .35) => T > a && T < a + d ? Math.sin((T - a) / d * Math.PI) : 0;
function pose(i, L) { let k = 0; while (k + 1 < L.length && L[k + 1][0] <= T) k++; const g = n => POSE[n] || n, b = g(L[k][1 + i]); if (!k) return b; const a = g(L[k - 1][1 + i]), q = back(ramp(T, L[k][0], L[k][0] + .28)); return [lerp(a[0], b[0], q), lerp(a[1], b[1], q)]; }
/* X/F/A/L = pistes [temps, valeur] ; o = réglages directs de fig */
function act(who, X, F, A, L = [[0, 0]], o = {}) { X = Array.isArray(X) ? X : [[0, X]]; const x = kf(X, T, .7), v = (kf(X, T + .02, .7) - kf(X, T - .02, .7)) / .04, sp = o.legs === 'sit' ? 0 : clamp(Math.abs(v) / 240), f = step(F, T), q = Math.sin(ramp(T, f[0], f[0] + .16) * Math.PI); return who({ x, face: f[1], arms: [pose(0, A), pose(1, A)], look: sp > .3 ? Math.sign(v) * .8 : kf(L, T, .25), walk: sp, phase: x * .03, dir: Math.sign(v) || 1, vx: clamp(v / 900, -1, 1), sx: 1 + q * .045, sy: 1 - q * .05, ...o, hop: sp > .2 ? 0 : o.hop || 0 }); }
/* uniforme : calot à ailes dorées, veste violette (jupe pour Lila) */
const calot = () => { P('M-44 -44Q-20 -86 44 -74Q56 -66 48 -40Q4 -56 -44 -44Z', { fill: VIOLET, w: 4.6 }); P('M-40 -46Q4 -60 48 -46', { stroke: JAUNE, w: 5 }); P('M2 -62Q-12 -74 -20 -66Q-10 -60 2 -60Q14 -60 24 -66Q16 -74 2 -62Z', { fill: JAUNE, w: 2.6 }); };
const veste = jupe => (nx, n, h) => { P(`M${nx - 15} ${n + 12}L${nx + 15} ${n + 12}L22 ${h - 4}L-22 ${h - 4}Z`, { fill: VIOLET, w: 4.6 }); if (jupe) P(`M-21 ${h - 6}L21 ${h - 6}L29 ${h + 34}L-29 ${h + 34}Z`, { fill: NUIT, w: 4.6 }); P(`M${nx} ${n + 16}L0 ${h - 8}`, { stroke: '#a67bf0', w: 3 }); circ(7, h - 28, 2.6, { fill: JAUNE, stroke: null }); circ(7, h - 46, 2.6, { fill: JAUNE, stroke: null }); };
const HL = { body: veste(true), hat: calot }, HN = { body: veste(false), hat: calot };
const L_ = (X, F, A, L, o) => act(lila, X, F, A, L, { ...HL, ...o }), N_ = (X, F, A, L, o) => act(nino, X, F, A, L, o);
/* ---------- objets ---------- */
const borne = fn => { c.save(); if (!meas) { c.beginPath(); c.rect(-16, -200, 608, 1500); c.clip(); } fn(); c.restore(); }; // ne déborde pas sur la page voisine
const cloud = (x, y, s, v = 12) => borne(() => at(((x + T * v + 120) % 820) - 120, y, () => I.cloud(70, 34, { w: 4.4 }), 0, s));
/* coiffures des figurants */
const CHEV = [() => P('M-54 -8Q-62 -64 -10 -66Q50 -70 55 -14Q40 -40 14 -36Q-20 -30 -54 -8Z', { fill: '#8a5a33' }), () => { P('M-54 -4Q-64 -66 0 -66Q64 -66 54 -4L62 40Q44 44 44 10Q40 -30 0 -38Q-40 -30 -44 10Q-44 44 -62 40Z', { fill: JAUNE }); }, () => { for (const [x, y] of [[-44, -26], [-30, -50], [0, -60], [30, -50], [44, -26]]) circ(x, y, 19, { fill: '#3a2f5c' }); }, () => { P('M-52 -14Q-58 -60 0 -62Q58 -60 52 -14Q30 -34 0 -34Q-30 -34 -52 -14Z', { fill: '#b9b4cc' }); circ(0, -68, 17, { fill: '#b9b4cc' }); }], chev = k => CHEV[Math.abs(k - 3) / 2 % 4 | 0];
function avion(col = VIOLET, o = {}) { // nez à droite, ~380 de long
  P('M-60 -34L-120 -112L-84 -114L10 -36Z', { fill: shade2(col), w: 5 }); P('M-176 -18L-214 -92L-176 -94L-128 -26Z', { fill: col, w: 5 }); P('M-196 -12Q-150 -44 -60 -46L120 -46Q184 -42 200 -8Q186 22 120 28L-90 28Q-170 22 -196 -12Z', { fill: '#ffffff', w: 5.4 }); P('M-186 2Q0 10 196 2Q178 22 120 28L-90 28Q-160 22 -186 2Z', { fill: col, w: 3.6 }); P('M134 -36Q166 -30 176 -14L138 -14Z', { fill: CIEL, w: 4 });
  for (let i = 0; i < 7; i++) rr(-108 + i * 32, -30, 17, 19, 7, { fill: CIEL, w: 3.4 }); P('M-20 12L-74 88L-36 88L56 14Z', { fill: shade2(col), w: 5 }); rr(-30, 44, 42, 20, 9, { fill: '#d5d3de', w: 4 }); if (o.patch) { rr(40, -44, 34, 18, 3, { fill: '#ffd9a8', w: 3 }); P('M44 -40l6 -6M56 -40l6 -6M50 -24l5 6M64 -24l5 6', { w: 2.6 }); }
}
const shade2 = c0 => c0 === VIOLET ? '#a67bf0' : c0 === ORANGE ? '#ffb070' : '#b9c6e8';
function transat(col = ORANGE, broke = 0) { at(0, 0, () => { line(-78, 0, 40, -66 + broke * 50, { stroke: '#8a5a33', w: 8 }); line(74, 0, -30, -58 + broke * 44, { stroke: '#8a5a33', w: 8 }); P(`M-96 ${-152 + broke * 104}Q-60 ${-60 + broke * 40} -14 ${-44 + broke * 30}L84 ${-52 + broke * 40}L92 ${-34 + broke * 30}Q0 ${-16 + broke * 8} -36 ${-26 + broke * 16}Q-88 ${-60 + broke * 40} -114 ${-144 + broke * 100}Z`, { fill: col, w: 5 }); P(`M-84 ${-120 + broke * 84}L-102 ${-112 + broke * 78}M-60 ${-82 + broke * 56}L-78 ${-70 + broke * 48}M14 ${-46 + broke * 32}L12 ${-24 + broke * 14}M50 ${-49 + broke * 36}L50 ${-29 + broke * 22}`, { stroke: '#fff', w: 6 }); }); }
const nuageSol = (x, y, s = 1) => at(x, y, () => { P('M-230 30Q-262 -6 -214 -18Q-206 -52 -160 -36Q-130 -62 -90 -34Q-40 -56 0 -30Q46 -58 92 -32Q134 -58 164 -28Q214 -44 220 -8Q262 4 226 34Q120 60 0 50Q-130 62 -230 30Z', { fill: '#ffffff', w: 5 }); P('M-150 20Q-130 32 -104 22M60 24Q84 34 110 20', { stroke: '#b9c6e8', w: 4 }); }, 0, s);
const cocktail = () => { P('M-15 -20L15 -20L8 14L-8 14Z', { fill: '#ffb070', w: 4 }); P('M4 -20L16 -44', { stroke: '#f0344b', w: 4 }); P('M-22 -22A11 11 0 0 1 -2 -24Z', { fill: JAUNE, w: 3 }); };
const verre = (c0 = '#ffb070') => { P('M-11 -16L11 -16L8 14L-8 14Z', { fill: '#fff', w: 3.6 }); P('M-10 -4L10 -4L8 14L-8 14Z', { fill: c0, stroke: null }); };
const tasse = (st = 1) => { P('M-22 -18L22 -18L17 18L-17 18Z', { fill: '#fff', w: 4.6 }); P('M22 -10Q40 -8 36 6Q32 14 19 10', { w: 4.6 }); P('M-20 -14L20 -14L19 -6L-19 -6Z', { fill: '#7a4a28', stroke: null }); if (st) for (const q of [-8, 8]) P(`M${q} -28q${f1(6 * Math.sin(T * 4 + q))} -9 0 -18t0 -15`, { stroke: '#9a93b5', w: 3.4, a: .8 }); };
function siege(fc, o = {}) { rr(-46, -150, 92, 128, 20, { fill: o.col || '#8fa6ea', w: 5 }); rr(-30, -166, 60, 30, 10, { fill: '#fff', w: 4 }); if (fc) { P('M-30 -26Q-30 -84 0 -84Q30 -84 30 -26Z', { fill: o.pull || ORANGE, w: 4.6 }); head(0 + (o.dx || 0), -112 + (o.dy || 0), 30, fc, { seed: o.seed || 3, tilt: o.tilt || 0, look: o.look || 0, sweat: o.sweat, hat: o.hat || chev(o.seed || 0), talk: o.talk }); } rr(-56, -34, 112, 30, 10, { fill: o.col || '#8fa6ea', w: 5 }); if (fc) P('M-44 -40Q0 -28 44 -40', { stroke: '#3a2f5c', w: 7 }); line(-38, -4, -38, 6, { w: 6 }); line(38, -4, 38, 6, { w: 6 }); }
const cabine = () => { P('M-30 300Q288 214 606 300', { stroke: '#8fa6ea', w: 6 }); for (let i = 0; i < 4; i++) { const x = 72 + i * 144; rr(x - 32, 320, 64, 80, 28, { fill: CIEL, w: 5 }); P(`M${x - 20} ${386 - 8 * Math.sin(i)}q10 -14 20 -4q12 -8 20 4`, { stroke: '#fff', w: 6 }); } };
const coche = t0 => sketch(t0, .22, () => P('M-18 2L-4 18L24 -20', { stroke: '#2fa866', w: 11 }), { nohand: true });
const gilet = () => { P('M-30 -40L-10 -40Q0 -14 10 -40L30 -40L40 40L4 42L0 0L-4 42L-40 40Z', { fill: ORANGE, w: 5 }); P('M-36 6H-4M4 6H36', { stroke: JAUNE, w: 8 }); };
const extincteur = () => { P('M-18 -22Q-18 -36 0 -36Q18 -36 18 -22L18 42L-18 42Z', { fill: '#f0344b', w: 5 }); P('M-10 -38L-10 -50L22 -54', { w: 6 }); P('M14 -46Q40 -40 34 4', { w: 5 }); rr(-11, -4, 22, 24, 2, { fill: '#fff', w: 3 }); };
const masque = () => { P('M0 -70V-26', { stroke: '#9a93b5', w: 4 }); P('M-24 -24Q0 -38 24 -24L18 18Q0 34 -18 18Z', { fill: JAUNE, w: 5 }); P('M-22 -10Q-44 0 -32 22M22 -10Q44 0 32 22', { w: 3.6 }); };
const consigne = () => { rr(-42, -52, 84, 104, 5, { fill: '#fff', w: 5 }); rr(-42, -52, 84, 22, 3, { fill: '#f0344b', w: 4 }); circ(-18, -8, 10, { w: 4 }); P('M-18 2V20M-18 8L0 0', { w: 4 }); P('M10 -12H30M10 2H30M-28 32H28', { stroke: '#9a93b5', w: 4 }); };
const tour = () => { P('M-34 50Q-10 10 -5 -50L5 -50Q10 10 34 50L16 50Q0 24 -16 50Z', { fill: '#b9c6e8', w: 4.6 }); P('M-19 20H19M-10 -10H10', { w: 4.6 }); line(0, -50, 0, -68, { w: 4 }); };
const pyramide = () => { P('M-54 40L0 -44L54 40Z', { fill: JAUNE, w: 5 }); P('M0 -44L20 40', { w: 4 }); P('M-34 10L8 8M-20 -14L4 -14', { stroke: '#d9922a', w: 3.4 }); };
const torii = () => { P('M-52 -40Q0 -26 52 -40L48 -24Q0 -12 -48 -24Z', { fill: '#f0344b', w: 4.6 }); P('M-40 -4H40', { stroke: '#f0344b', w: 9 }); P('M-28 -20L-32 46M28 -20L32 46', { stroke: '#f0344b', w: 10 }); };
const cactus = () => { P('M-12 50V-34Q-12 -50 0 -50Q12 -50 12 -34V50Z', { fill: '#5fb86a', w: 4.8 }); P('M-12 14Q-38 14 -36 -14M12 2Q38 4 36 -22', { stroke: INK, w: 19 }); P('M-12 14Q-38 14 -36 -14M12 2Q38 4 36 -22', { stroke: '#5fb86a', w: 11 }); };
function chariot() { rr(-58, -126, 116, 104, 6, { fill: '#e6e3f2', w: 5 }); line(-50, -90, 50, -90, { w: 4 }); line(-50, -58, 50, -58, { w: 4 }); rr(-64, -136, 128, 14, 5, { fill: VIOLET, w: 4.6 }); circ(-40, -12, 11, { fill: '#474c58' }); circ(40, -12, 11, { fill: '#474c58' }); }
const globe = r => { circ(0, 0, r, { fill: '#7fc4f0', w: 5.4 }); c.save(); if (!meas) { c.beginPath(); c.arc(0, 0, r - 3, 0, TAU); c.clip(); } const dx = -((T * 46) % (r * 2.6)); for (const q of [0, 1, 2]) at(dx + q * r * 1.3, 0, () => { P('M-20 -60Q20 -76 40 -44Q20 -30 34 -6Q10 14 -4 -10Q-40 -24 -20 -60Z', { fill: '#7cc86a', w: 4 }); P('M6 26Q40 20 44 48Q26 84 8 66Q-10 44 6 26Z', { fill: '#7cc86a', w: 4 }); }); c.restore(); P(`M${-r * .5} ${-r * .68}Q${-r * .8} ${-r * .4} ${-r * .84} 0`, { stroke: '#fff', w: 7 }); };
const lit = () => { rr(-150, -56, 300, 44, 10, { fill: '#a8733f', w: 5 }); rr(-162, -112, 22, 104, 6, { fill: '#8a5a33', w: 5 }); line(-140, -8, -140, 2, { w: 8 }); line(140, -8, 140, 2, { w: 8 }); rr(-134, -86, 84, 36, 14, { fill: '#fff', w: 5 }); };
const reveil = () => { const r = T > 51.8 && T < 53 ? Math.sin(T * 60) * .14 : 0; at(0, 0, () => { circ(-18, -34, 11, { fill: JAUNE }); circ(18, -34, 11, { fill: JAUNE }); I.clock(3.4, .5, 32); line(-18, 28, -26, 40, { w: 5 }); line(18, 28, 26, 40, { w: 5 }); }, r); };
const sablier = () => {}; const bulle = (fn, w = 84, h = 52, tx = 40, ty = 84) => { I.speech(w, h, tx, ty); fn(); };
const ukflag = () => { rr(-44, -28, 88, 56, 3, { fill: '#2b4fb0', w: 4.6 }); P('M-42 -26L42 26M42 -26L-42 26', { stroke: '#fff', w: 10 }); P('M-42 -26L42 26M42 -26L-42 26', { stroke: '#f0344b', w: 4 }); P('M0 -27V27M-43 0H43', { stroke: '#fff', w: 17 }); P('M0 -27V27M-43 0H43', { stroke: '#f0344b', w: 9 }); rr(-44, -28, 88, 56, 3, { w: 4.6 }); };
const gateau = () => { rr(-52, -4, 104, 48, 8, { fill: '#ffb0c8', w: 5 }); P('M-52 8Q-39 24 -26 10Q-13 26 0 10Q13 26 26 10Q39 24 52 8V-2H-52Z', { fill: '#fff', w: 4 }); txt('18', 0, -36, 62, VIOLET, { font: 'Poppins', wt: 900 }); for (const x of [-16, 18]) P(`M${x} -66Q${x + 9} ${f1(-78 + osc(3, x) * 3)} ${x} -92Q${x - 9} -78 ${x} -66Z`, { fill: ORANGE, w: 3 }); rr(-64, 42, 128, 9, 4, { fill: '#d5d3de', w: 4 }); };
const diplome = () => { rr(-76, -54, 152, 104, 5, { fill: '#fffaf0', w: 5 }); rr(-66, -44, 132, 84, 3, { stroke: JAUNE, w: 4 }); txt('CCA', 0, -12, 46, VIOLET, { font: 'Poppins', wt: 900 }); P('M-44 20H20', { stroke: '#9a93b5', w: 4 }); P('M42 34L34 64L48 54L62 64L56 34Z', { fill: '#f0344b', w: 4 }); circ(48, 26, 17, { fill: JAUNE, w: 4.4 }); };
const pile = (n, x, y, k = 1) => { for (let i = 0; i < n * k; i++) at(x + (rnd(i + n) - .5) * 5, y - i * 13, () => { ell(0, 0, 32, 10, { fill: JAUNE, w: 4 }); }); };
const fleche = (x, y0, y1, k) => { const e = lerp(y0, y1, k); line(x, y0, x, e, { stroke: ORANGE, w: 7 }); if (k > .1) P(`M${x - 14} ${e - 16}L${x} ${e}L${x + 14} ${e - 16}`, { stroke: ORANGE, w: 7 }); };
const ASSIS = { legs: 'sit', noshadow: true };

/* ---------- héros des plongées ---------- */
function hero() {
  if (T > 14 && T < 15.9) act(nino, B(4) + 250, [[0, 'smile'], [14.7, 'star']], [[0, 'down', 'down'], [14.6, 'hips', 'chin']], [[0, .5]], { mark: true, ...HN });
  else if (T > 17 && T < 21) act(nino, B(5) + 288, [[0, 'star'], [18.15, 'joy']], [[0, 'cheer', 'cheer']], [[0, 0]], { mark: true, ...HN, y: 308, s: .62, hop: 0, legs: 'sit', noshadow: true });
  else if (T > 47 && T < 51.7) act(lila, B(13) + 220, [[0, 'neutral'], [48.7, 'tired'], [49.6, 'sigh'], [50.0, 'worry']], [[0, 'down', 'plateau'], [49.5, 'down', 'chin'], [50.05, 'head', 'head']], [[0, .4]], { mark: true, ...HL, lean: .06 + osc(.5) * .03, sweat: T > 49 });
  else if (T > 51.7 && T < 55) act(lila, B(14) + 190, [[0, 'sleep'], [51.95, 'shock'], [52.5, 'yawn']], [[0, 'down', 'down'], [51.95, 'cheer', 'cheer'], [52.45, 'down', 'limp']], [[0, .2]], { mark: true, y: 880, ...ASSIS, hop: pulse(51.9) * 30, body: (nx, n, h) => P(`M-17 ${n + 12}L17 ${n + 12}L24 ${h}L-24 ${h}Z`, { fill: '#8fa6ea', w: 4.6 }) });
}
/* 0 — le rêve : un transat sur un nuage */
scene(0, () => {
  sketch(0, .01, () => {}, { nohand: true }); at(470, 360, () => I.sun(34)); cloud(40, 330, .9); cloud(420, 470, .7, 9); pop(.9, 9, 400 - T * 14, 330, () => avion(), { s: .42 });
  nuageSol(270, 900 + osc(.3) * 4, 1.06); at(250, 888 + osc(.3) * 4, () => transat());
  N_(262, [[0, 'smile'], [1.9, 'proud'], [2.6, 'joy']], [[0, 'down', 'verre'], [1.5, 'head', 'verre']], [[0, .4]], { ...ASSIS, y: 862 + osc(.3) * 4, lean: -.25, hat: () => HATS.shades() });
  at(262 - 10 + 52, 862 - 127 - 24 + osc(.3) * 4, cocktail); pixel(470, 884 + osc(.3) * 4, .86, { pose: 'sleep' });
});
/* 1 — l'avion, le billet gratuit */
scene(1, () => {
  cloud(60, 300, .8); sketch(3.5, .8, () => at(330, 408, () => avion(), -.04, 1.12), {}); P('M300 906L300 842L350 842L350 776L400 776L400 712L452 712L452 906Z', { fill: '#d9d2f2', w: 5 }); line(286, 820, 440, 640, { stroke: VIOLET, w: 6 });
  hang(4.85, 6.0, 120, 420, () => { P('M-62 -36L62 -36L62 -12A12 12 0 0 0 62 12L62 36L-62 36L-62 12A12 12 0 0 0 -62 -12Z', { fill: JAUNE, w: 5 }); txt('0 €', 0, 2, 46, INK, { font: 'Poppins', wt: 900 }); }, { w: 40 });
  N_([[0, 110], [3.85, 190, .5]], [[0, 'joy'], [4.7, 'star']], [[0, 'down', 'down'], [4.7, 'cheer', 'down'], [5.4, 'cheer', 'cheer']], [[0, .8], [4.8, -.6]], { lookY: -.5, hop: jig(4.9, 5.9) }); pixel(510, 915, .85, { look: -1, happy: true });
});
/* 2 — les pays, l'uniforme, les boissons */
scene(2, () => {
  const P4 = [[6.35, 96, 400, tour, 1], [6.55, 236, 360, pyramide, .95], [6.75, 372, 372, torii, .95], [6.95, 496, 410, cactus, .95]]; P4.forEach(([t, x, y, fn, s]) => pop(t, 8.7, x, y, fn, { s }));
  const u = T > 7.95; if (u) burst(7.95, 200, 700, 120, JAUNE, 16);
  N_(200, [[0, 'joy'], [6.3, 'star'], [7.5, 'smile'], [8.0, 'proud'], [9.0, 'happy']], [[0, 'down', 'point'], [7.5, 'mains', 'mains'], [7.95, 'hips', 'hips'], [8.95, 'down', 'caddie']], [[0, .5], [7.5, 0], [9, .7]], { ...(u ? HN : {}), lookY: T < 7.3 ? -.6 : 0, hop: pulse(7.95) * 34 });
  if (T > 8.7) { const x = kf([[0, 700], [8.75, 370, .6]], T, .6); at(x, 915, chariot); [[-40, '#ffb070'], [-12, '#7fc4f0'], [16, '#f0344b'], [44, JAUNE]].forEach(([d, k], i) => pop(9.25 + i * .14, 99, x + d, 762, () => verre(k))); if (T > 9.9) pop(9.9, 99, 470, 440, () => { rr(-58, -36, 116, 72, 16, { fill: '#fff', w: 5 }); P('M-20 32L-40 66L8 34', { fill: '#fff', w: 5 }); at(0, 0, () => I.heart(.9)); }); } pixel(516, 915, .72, { flip: true, look: 1 });
});
/* 3 — payé pour regarder les nuages */
scene(3, () => {
  rr(196, 292, 330, 224, 84, { fill: '#fff', w: 6 }); rr(218, 312, 286, 184, 68, { fill: CIEL, w: 5 }); c.save(); if (!meas) { c.beginPath(); c.roundRect(220, 314, 282, 180, 66); c.clip(); } for (let i = 0; i < 4; i++) at(560 - ((T * 70 + i * 120) % 480), 372 + (i % 3) * 42, () => I.cloud(44, 22, { w: 4 }), 0, 1); c.restore();
  N_(180, [[0, 'smile'], [11.3, 'star'], [12.4, 'proud']], [[0, 'down', 'chin'], [11.3, 'cheer', 'chin'], [12.3, 'down', 'chin']], [[0, .7]], { lookY: -.7, ...HN });
  for (let i = 0; i < 9; i++) { const t = T - 11.38 - i * .16; if (t > 0 && t < 1.5) at(60 + (i * 67) % 260, 560 + t * t * 260 - 30, i % 2 ? () => I.bill() : () => I.coin(), t * 3 + i, .9); } if (T > 12.9) hang(12.9, 14.3, 440, 640, () => { rr(-84, -32, 168, 64, 10, { fill: NUIT, w: 5 }); txt('10 000 m', 0, 2, 36, JAUNE, { font: 'Poppins', wt: 900 }); }, { w: 50, h: 32 }); pixel(470, 915, .85, { look: -.6, happy: T > 11.5 });
});
scene(4, () => { cloud(80, 330, .9); cloud(380, 420, .8, 9); pixel(470, 915, .85, { look: -1 }); });
/* 5 — les autres travaillent, toi tu fais le tour du monde */
scene(5, () => {
  at(288, 400, () => globe(106)); const a = T * 1.9; if (Math.sin(a) < 0) at(288 + Math.cos(a) * 190, 400 + Math.sin(a) * 46, () => avion(ORANGE), 0, -.26 * Math.sign(-1), .26);
  [[110, 'dead', '#8fa6ea', 3], [466, 'tired', '#a8dcc4', 7]].forEach(([x, f, k, sd]) => { head(x, 742, 36, f, { seed: sd, look: -.2, sweat: true, hat: chev(sd) }); P(`M${x - 34} 850Q${x - 34} 786 ${x} 784Q${x + 34} 786 ${x + 34} 850Z`, { fill: k, w: 4.6 }); at(x, 846, () => I.table(150, 68)); for (let i = 0; i < 5; i++) rr(x - 66 + (i % 2) * 4, 830 - i * 9, 44, 9, 2, { fill: '#fff', w: 3 }); rr(x + 2, 804, 52, 36, 4, { fill: '#474c58', w: 4 }); }); pixel(288, 915, .9, { look: Math.cos(T * 1.9) });
}, () => { const a = T * 1.9; if (Math.sin(a) >= 0) at(288 + Math.cos(a) * 190, 400 + Math.sin(a) * 46, () => avion(ORANGE), 0, .3); });
/* 6 — trop facile, non ? … eh ben non ! */
scene(6, () => {
  const mad = T > 22.3; if (T < 23.28) { at(440, 350, () => I.sun(32)); cloud(40, 380, .8); } nuageSol(210, 902, .84); if (!(T > 23.28)) at(200, 890, () => transat(ORANGE), 0, .9); else at(200, 890, () => transat(ORANGE, outc(ramp(T, 23.28, 23.5))), 0, .9);
  N_(212, [[0, 'smirk'], [21.6, 'joy'], [22.35, 'neutral'], [22.7, 'worry'], [23.28, 'shock']], [[0, 'down', 'verre'], [21.1, 'shrug', 'shrug'], [22.7, 'down', 'down'], [23.28, 'head', 'head']], [[0, .3], [22.5, .9]], { ...ASSIS, y: T > 23.28 ? 888 : 866, hat: T < 22.9 ? () => HATS.shades() : null, hop: pulse(23.28) * 40 });
  if (mad) L_([[0, 720], [22.3, 434, .45]], [[0, 'neutral'], [22.7, 'angry'], [23.28, 'mad'], [24.4, 'angry']], [[0, 'down', 'down'], [22.6, 'hips', 'hips'], [23.2, 'stop', 'hips'], [24.0, 'hips', 'hips']], [[0, -.8]], { talk: T > 23.2 && T < 24.5, hop: pulse(23.28) * 18 });
  sketch(23.3, .38, () => { P('M90 300L486 520', { stroke: '#f0344b', w: 17 }); P('M486 300L90 520', { stroke: '#f0344b', w: 17 }); }, {}); burst(23.28, 288, 420, 260, '#f0344b', 18); pixel(66, 915, .7, { look: 1 });
});
/* 7 — pas simplement là pour le café */
scene(7, () => {
  cabine(); L_(200, [[0, 'neutral'], [25.9, 'roll'], [26.9, 'smirk']], [[0, 'hips', 'plateau'], [26.55, 'hips', 'donne'], [27.0, 'hips', 'thumb']], [[0, .6]], {});
  gomme(26.95, .5, 330, 640, 110, 120, () => at(384, 716, () => tasse(), 0, 1.7)); note(25.95, 99, 408, 640, 'pas que ça !', 430, 480); pixel(486, 915, .85, { flip: true, look: 1 });
});
/* 8 — première responsabilité : la sécurité */
scene(8, () => {
  cabine(); [[300, 'worry', 3, ORANGE], [404, 'worry', 7, '#5fb86a'], [508, 'worry', 5, '#f0344b']].forEach(([x, f, sd, k]) => at(x, 912, () => siege(T > 29.75 ? 'smile' : f, { seed: sd, pull: k, look: -.6 }), 0, .98));
  L_([[0, 130]], [[0, 'neutral'], [28.4, 'proud'], [29.6, 'proud']], [[0, 'down', 'down'], [28.3, 'hips', 'carte'], [29.6, 'hips', 'stop']], [[0, -.3]], {});
  pop(28.5, 99, 226, 776, () => I.shield(), { s: T > 29.62 ? lerp(1.4, 1.9, outc(ramp(T, 29.62, 29.9))) : 1.5 }); if (T > 29.62) burst(29.62, 226, 776, 120, JAUNE, 14); pixel(40, 915, .6, { look: 1 });
});
/* 9 — équipements, cabine, consignes */
scene(9, () => {
  cabine(); L_([[0, 130], [34.3, 190, .5]], [[0, 'neutral'], [32.5, 'smile'], [34.3, 'neutral'], [35.5, 'proud']], [[0, 'down', 'carte'], [32.6, 'down', 'point'], [34.3, 'down', 'up'], [35.5, 'hips', 'carte']], [[0, .8]], { lookY: T > 32.5 && T < 35.3 ? -.5 : 0 });
  [[32.7, 300, 440, gilet], [33.05, 404, 440, extincteur], [33.4, 504, 448, masque]].forEach(([t, x, y, fn]) => { pop(t, 34.25, x, y, fn, { s: 1.15 }); if (T > t + .3 && T < 34.4) at(x + 24, y + 50, () => coche(t + .32)); });
  pop(34.45, 35.4, 300, 780, () => siege(null), { s: 1 }); pop(34.55, 35.4, 430, 780, () => siege(null), { s: 1 }); if (T > 34.8 && T < 35.5) { at(310, 700, () => coche(34.85)); at(440, 700, () => coche(35.0)); }
  pop(35.55, 99, 410, 722, consigne, { s: 1.75 }); if (T > 36.0) at(470, 796, () => coche(36.5), 0, 1.6); pixel(540, 915, .6, { flip: true, look: 1 });
});
/* 10 — malaise, turbulence, urgence */
scene(10, () => {
  const tb = T > 38.6 && T < 39.5 ? 1 : 0, ang = tb * Math.sin(T * 17) * .07, red = T > 39.55 && T < 40.5; c.save(); c.translate(288, 640); c.rotate(ang); c.translate(-288, -640); cabine();
  if (red && !meas) { c.globalAlpha = .18 + .16 * Math.sin(T * 14); c.fillStyle = '#f0344b'; c.fillRect(-500, -500, 1600, 2200); c.globalAlpha = 1; }
  at(110, 912, () => siege(T > 37.95 ? 'dead' : 'neutral', { seed: 3, tilt: T > 37.95 ? .35 * outc(ramp(T, 37.95, 38.3)) : 0, dx: T > 37.95 ? 10 : 0, sweat: T > 37.95 })); at(452, 912, () => siege(tb || red ? 'shock' : 'neutral', { seed: 7, pull: '#5fb86a', dy: tb * Math.abs(Math.sin(T * 17)) * -22, sweat: tb || red }));
  if (T > 38.0 && T < 38.7) for (let i = 0; i < 3; i++) { const a = T * 6 + i * 2.1; star(120 + Math.cos(a) * 44, 752 + Math.sin(a) * 12, 9); } for (let i = 0; i < 5; i++) if (tb) at(160 + i * 66, 500 - Math.abs(Math.sin(T * 9 + i * 1.7)) * 90, i % 2 ? () => verre() : tasse.bind(null, 0), T * 7 + i, .9);
  if (red) at(288, 330, () => { rr(-34, 10, 68, 16, 4, { fill: '#474c58', w: 4 }); P('M-26 10Q-26 -34 0 -34Q26 -34 26 10Z', { fill: Math.sin(T * 14) > 0 ? '#ff6b7c' : '#b01f35', w: 5 }); });
  L_(284, [[0, 'neutral'], [38.05, 'worry'], [38.66, 'shock'], [39.5, 'neutral']], [[0, 'down', 'down'], [38.05, 'donne', 'down'], [38.66, 'cheer', 'cheer'], [39.55, 'hips', 'hips']], [[0, 0], [38, -.8], [38.7, 0]], { lean: tb * Math.sin(T * 17) * .5 }); c.restore(); if (T > 38.66 && T < 39.5) at(550, 890 - Math.abs(Math.sin(T * 12)) * 120, () => pixel(0, 0, .7, { flip: true }), T * 4); else pixel(550, 915, .66, { flip: true, look: 1 });
});
/* 11 — sang-froid, procédures, assister */
scene(11, () => {
  cabine(); N_(112, [[0, 'shock'], [43.4, 'worry'], [43.9, 'smile']], [[0, 'head', 'head'], [43.5, 'down', 'down']], [[0, .5]], { hop: T < 43.3 ? jig(40.4, 43.3, 16, 11) : 0, sweat: T < 43.5 }); at(478, 912, () => siege(T > 43.9 ? 'smile' : 'sad', { seed: 7, pull: '#5fb86a', look: -.7 }));
  L_([[0, 290], [43.15, 356, .4]], [[0, 'neutral'], [40.9, 'sleep'], [42.0, 'neutral'], [43.3, 'smile']], [[0, 'down', 'down'], [40.85, 'mains', 'mains'], [42.05, 'carte', 'point'], [43.3, 'hips', 'donne']], [[0, 0], [42.1, -.5], [43.2, .8]], {});
  if (T > 41.0 && T < 42.1) for (let i = 0; i < 3; i++) circ(290, 683, 74 + ((T * 40 + i * 26) % 78), { stroke: '#7fc4f0', w: 4, a: 1 - ((T * 40 + i * 26) % 78) / 78 }); pop(42.1, 43.25, 222, 470, () => { I.doc(null); }, { s: 1.7 }); [42.3, 42.55, 42.8].forEach((t, i) => T > t && T < 43.3 && at(300, 430 + i * 42, () => coche(t), 0, .7)); pop(43.55, 99, 486, 690, () => I.heart(.9)); pixel(40, 915, .55, { look: 1 });
});
/* 12 — à plusieurs kilomètres du sol */
scene(12, () => {
  cloud(40, 330, .8, 20); cloud(300, 450, .7, 26); cloud(420, 300, .9, 16); at(250, 380 + osc(.5) * 8, () => avion(), osc(.3) * .03, .92); borne(() => P('M-40 912Q120 868 300 900Q460 872 640 908L640 1100L-40 1100Z', { fill: '#a8dca0', w: 5 })); [[90, '#f0344b'], [170, VIOLET], [452, ORANGE]].forEach(([x, k]) => at(x, 876, () => I.house(k), 0, .62)); [[240, 884], [520, 884]].forEach(([x, y]) => { line(x, y + 8, x, y - 12, { stroke: '#8a5a33', w: 5 }); circ(x, y - 24, 15, { fill: '#5fb86a', w: 4 }); });
  fleche(378, 470, 850, io(ramp(T, 45.9, 46.9))); pop(46.5, 99, 466, 660, () => { rr(-62, -28, 124, 56, 10, { fill: '#fff', stroke: ORANGE, w: 5 }); txt('10 km', 0, 2, 36, ORANGE, { font: 'Poppins', wt: 900 }); });
  const y = 470 + ((T - 44.8) * 62), x = 130 + Math.sin(T * 1.6) * 26; at(x, y, () => { I.umbrella(.55, JAUNE, 40); pixel(0, 92, .62, { happy: true }); }, Math.sin(T * 1.6) * .12);
});
/* 13 — debout pendant des heures (Lila = hero) */
scene(13, () => { cabine(); pop(48.7, 99, 420, 470, () => I.clock(T * 2.4, T * 15, 62)); for (const x of [184, 256]) if (T > 49.1) P(`M${x - 14} 934l6 -9l5 9l6 -9`, { stroke: '#f0344b', w: 4 }); at(286, 742, () => { rr(-44, -6, 88, 10, 4, { fill: '#d5d3de', w: 4 }); at(-16, -18, () => verre()); at(16, -18, () => verre('#7fc4f0')); }); pixel(470, 915, .9, { pose: 'sleep' }); });
/* 14 — réveil en pleine nuit */
scene(14, () => { at(460, 340, () => I.moon()); for (let i = 0; i < 7; i++) star(60 + i * 62, 320 + (i * 53) % 130, 6 + osc(1, i * .2) * 2); at(220, 912, lit); at(440, 866, () => I.table(90, 48)); }, () => { rr(112, 858, 250, 44, 14, { fill: VIOLET, w: 5 }); P('M130 872Q230 862 344 874', { stroke: '#a67bf0', w: 4 }); at(440, 812, reveil); if (T > 51.8 && T < 52.8) for (const q of [-1, 1]) P(`M${440 + q * 50} 780q${q * 14} 14 0 30M${440 + q * 64} 768q${q * 22} 26 0 54`, { stroke: '#f0344b', w: 4.6 }); pixel(530, 915, .6, { flip: true, pose: T < 51.9 ? 'sleep' : 'sit' }); });
/* 15 — des journées jamais pareilles */
scene(15, () => {
  const k = Math.max(0, Math.floor((T - 53.1) / .42)), q = ramp(T - 53.1 - k * .42, 0, .2); const ic = [() => I.sun(20), () => at(0, 0, () => { I.cloud(30, 17, { w: 3.6 }); I.bolt(); }, 0, .9), () => at(0, 0, tour, 0, .5), () => I.moon(), () => { for (let i = 0; i < 3; i++) { const a = i * 1.047; line(-26 * Math.cos(a), -26 * Math.sin(a), 26 * Math.cos(a), 26 * Math.sin(a), { stroke: '#5cb4ea', w: 5 }); } }, () => at(0, 0, cactus, 0, .5), () => at(0, 0, pyramide, 0, .55), () => I.umbrella(.3, '#f0344b', 20)];
  at(380, 440, () => { rr(-84, -84, 168, 176, 10, { fill: '#fff', w: 5.4 }); P('M-84 -44V-76Q-84 -86 -74 -86H74Q84 -86 84 -76V-44Z', { fill: VIOLET, w: 5 }); line(-44, -102, -44, -72, { w: 7 }); line(44, -102, 44, -72, { w: 7 }); at(0, 24, ic[k % ic.length], 0, 1.5 * back(.5 + q / 2)); if (q < 1) at(0, -44, () => P('M-80 0H80V130H-80Z', { fill: '#fdfcf8', w: 4, a: 1 - q }), -.6 * q, 1, 1 - q * .7); });
  L_(190, [[0, 'neutral'], [53.5, 'shock'], [53.95, 'worry'], [54.4, 'star'], [54.8, 'tired']], [[0, 'down', 'down'], [53.5, 'shrug', 'shrug'], [54.8, 'limp', 'limp']], [[0, .7]], { lookY: -.6 }); pixel(480, 915, .85, { look: -.5 });
});
/* 16 — le client roi */
scene(16, () => {
  cabine(); for (let i = 0; i < 5; i++) pop(58.82 + i * .09, 99, 224 + i * 62, 448 - Math.sin((i + .5) / 5 * Math.PI) * 26, () => star(0, 0, 27, { stroke: INK, w: 4 })); at(400, 912, () => siege(null, { col: '#ffb0c8' }), 0, 1.5);
  L_(132, [[0, 'neutral'], [56.5, 'fake'], [57.9, 'roll'], [58.9, 'fake']], [[0, 'down', 'plateau'], [57.8, 'hips', 'plateau']], [[0, .7]], { sweat: T > 57 }); at(198, 744, () => { rr(-44, -6, 88, 10, 4, { fill: '#d5d3de', w: 4 }); P('M-26 -8Q-26 -34 0 -34Q26 -34 26 -8Z', { fill: JAUNE, w: 4.6 }); circ(0, -38, 5, { fill: JAUNE, w: 3.4 }); });
  N_(400, [[0, 'neutral'], [56.4, 'angry'], [57.0, 'mad'], [58.4, 'angry']], [[0, 'down', 'down'], [56.5, 'stop', 'down'], [57.5, 'point', 'hips']], [[0, -.7]], { ...ASSIS, y: 876, hat: () => T > 58.5 && at(0, lerp(-90, 0, back(ramp(T, 58.5, 58.85))), HATS.crown), talk: T > 56.6 && T < 58.4, body: T > 58.5 ? (nx, n, h) => P(`M-22 ${n + 10}L22 ${n + 10}L32 ${h + 4}L-32 ${h + 4}Z`, { fill: '#fff', w: 4.6 }) : null }); pixel(520, 915, .7, { flip: true, look: 1 });
});
/* 17 — 18 ans, anglais */
scene(17, () => {
  at(70, 330, () => I.flag(), 0, T > 60.3 && T < 61.6 ? 1.1 : .001); pop(61.75, 99, 170, 440, gateau, { s: 1.15 }); confetti(62.3, 64, 170, 40, 380, 300, 22); pop(63.3, 99, 400, 420, () => bulle(() => at(0, -8, ukflag, 0, 1.05), 96, 66, -40, 104));
  N_(210, [[0, 'neutral'], [61.8, 'joy'], [63.2, 'proud']], [[0, 'down', 'down'], [61.8, 'cheer', 'cheer'], [63.2, 'chin', 'fwd']], [[0, 0], [61.8, -.3], [63.2, .6]], { lookY: T > 61.7 ? -.5 : 0, hop: jig(62.0, 62.9), talk: T > 63.25 && T < 64 }); L_(400, [[0, 'smile'], [63.6, 'happy']], [[0, 'hips', 'down'], [63.5, 'thumb', 'hips']], [[0, -.7]], {}); pixel(516, 915, .72, { flip: true, look: 1, happy: true });
});
/* 18 — savoir nager */
const vagues = (y, k) => borne(() => { let d = `M-60 ${y}`; for (let i = 0; i < 12; i++) d += 'q16 -12 32 0t32 0'; at(((T * 60 * k) % 64) - 32, 0, () => P(d + 'V1100H-60Z', { fill: k > 0 ? '#7fc4f0' : '#9fd6f6', stroke: '#3a8fca', w: 4.6 })); });
scene(18, () => { vagues(800, -1); N_(270, [[0, 'yell'], [64.3, 'joy']], [[0, [84, -30 + 50 * Math.sin(T * 9)], [84, -30 - 50 * Math.sin(T * 9)]]], [[0, .5]], { y: 972 + osc(1.2) * 7, noshadow: true, lean: .2, hat: () => { P('M-52 -12Q-52 -62 0 -62Q52 -62 52 -12Q0 -28 -52 -12Z', { fill: VIOLET }); for (const q of [-17, 17]) circ(q, -3, 15, { w: 4, stroke: '#3a8fca' }); } }); pixel(452, 862, .8, { look: -1 }); ell(452, 866, 62, 17, { fill: '#f0344b', w: 5 }); }, () => { vagues(846, 1); });
/* 19 — le CCA en moins d'un an */
scene(19, () => {
  pop(65.75, 99, 386, 430, diplome, { s: 1.35 }); if (T > 65.9) burst(65.9, 386, 430, 170, JAUNE, 18); pop(68.1, 99, 150, 430, () => I.cal('< 1 an', 27), { s: 1.45 });
  N_(190, [[0, 'neutral'], [65.8, 'star'], [67.3, 'neutral'], [68.3, 'joy']], [[0, 'down', 'down'], [65.8, 'down', 'up'], [67.4, 'type', 'type'], [68.3, 'cheer', 'up']], [[0, .6], [67.4, 0], [68.2, -.5]], { lookY: T > 67.3 && T < 68.1 ? .7 : -.6, hop: jig(68.4, 69, 18) }); if (T > 66.7 && T < 68.2) { at(190, 838, () => I.table(150, 74)); at(190, 812, () => { rr(-44, -12, 44, 26, 2, { fill: '#fff', w: 4 }); rr(0, -12, 44, 26, 2, { fill: '#fff', w: 4 }); }); } L_(420, [[0, 'smile'], [66, 'happy']], [[0, 'hips', 'hips'], [66, 'hips', 'up']], [[0, -.6]], {}); pixel(530, 915, .62, { flip: true, look: 1 });
});
/* 20 — et ça paie combien ? */
scene(20, () => { N_(230, [[0, 'smirk'], [69.7, 'star']], [[0, 'down', 'chin'], [69.75, 'fwd', 'shrug']], [[0, .5]], { lean: .08, talk: T > 69.2 && T < 70.1 }); pop(69.6, 99, 400, 430, () => { bulle(() => at(0, -4, () => I.coin(34)), 78, 60, -60, 100); }, { s: 1.1 }); pixel(450, 915, 1.0, { look: -1, happy: true }); for (let i = 0; i < 3; i++) pop(69.75 + i * .12, 99, 504 - i * 8, 560 - i * 70 + 130, () => I.q(ORANGE), { s: .7 }); });
/* 21 — 1 897 € brut */
scene(21, () => {
  sketch(70.75, .9, () => at(370, 412, () => { rr(-140, -104, 280, 208, 8, { fill: '#fffefb', w: 5.4 }); P('M-140 -66H140', { w: 4 }); P('M-116 62H10M-116 82H-30', { stroke: '#9a93b5', w: 5 }); }), {}); if (T > 71.5) { txt('fiche de paie', 370, 329, 32, VIOLET); txt('source : Onisep', 436, 490, 22, '#7d76a0'); } pop(73.3, 99, 370, 416, () => { txt('1 897 €', 0, 0, 68, INK, { font: 'Poppins', wt: 900 }); }, { still: true }); if (T > 74.0) sketch(74.0, .35, () => P('M252 456Q370 446 490 454', { stroke: ORANGE, w: 9 }), { nohand: true }); note(74.75, 99, 250, 436, 'brut !', 96, 340);
  N_(170, [[0, 'smile'], [73.4, 'neutral'], [74.8, 'worry'], [76.4, 'neutral']], [[0, 'down', 'point'], [73.4, 'chin', 'down'], [74.8, 'poche', 'poche']], [[0, .7]], { lookY: T < 75.9 ? -.6 : 0 }); if (T > 75.6) at(kf([[0, 760], [75.6, 412, .8]], T, .8), 800 + osc(.9) * 7, () => avion('#8fa6ea', { patch: true }), osc(.8) * .05, -.74, .74); pixel(480, 915, .7, { look: -.8 });
});
/* 22 — les grandes compagnies, les primes */
scene(22, () => {
  cloud(40, 300, .7); at(kf([[0, 900], [77.5, 300, .9]], T, .9), 400 + osc(.4) * 6, () => avion(), 0, -1.22, 1.22); const k = ramp(T, 79.0, 79.8); pile(4, 330, 906); pile(11, 412, 906, Math.max(.3, k)); if (T > 80.15) pop(80.2, 99, 498, 872, () => I.gift(), { s: 1.35 }); if (T > 80.2) burst(80.25, 498, 850, 110, JAUNE, 14); if (T > 79.1) fleche(470, 820, 700, 0);
  N_(170, [[0, 'neutral'], [78.3, 'joy'], [79.3, 'star'], [80.2, 'happy']], [[0, 'down', 'down'], [78.3, 'down', 'point'], [79.3, 'cheer', 'cheer']], [[0, .6]], { lookY: T < 79 ? -.6 : 0, hop: jig(79.4, 80.9, 18) }); pixel(56, 915, .6, { look: 1 });
});
/* 23 — toujours convaincu que c'est des vacances ? le transat craque */
scene(23, () => {
  const k = outc(ramp(T, 83.98, 84.15)), dy = k * 26; cloud(60, 320, .8); at(470, 350, () => I.sun(28)); nuageSol(230, 902, .94); at(220, 890, () => transat(ORANGE, k)); L_(456, [[0, 'tired'], [82.1, 'smirk'], [84.0, 'happy']], [[0, 'limp', 'limp'], [82.0, 'hips', 'chin'], [84.0, 'hips', 'hips']], [[0, -.8]], {});
  N_(234, [[0, 'smile'], [82.1, 'worry'], [83.0, 'fake'], [83.98, 'shock'], [84.5, 'dead']], [[0, 'head', 'verre'], [82.1, 'down', 'chin'], [83.0, 'shrug', 'shrug'], [83.98, 'cheer', 'cheer'], [84.45, 'down', 'down']], [[0, .5]], { ...ASSIS, ...HN, y: 864 + dy, sweat: T > 82 && T < 84, tilt: k * .14 }); if (k > 0) dust(150, 900, 83.98, -1), dust(310, 900, 83.98, 1); pixel(520, 915, .6, { flip: true, look: 1, happy: T > 84 });
});
/* 24 — un autre métier ? c'est Pixel qui a le transat */
const toque = () => { P('M-38 -34L-40 -62Q-64 -84 -36 -98Q-16 -120 4 -102Q30 -118 42 -94Q64 -80 40 -60L38 -34Z', { fill: '#fff' }); P('M-38 -44H38', { w: 4 }); }, casque = () => { P('M-52 -26Q-52 -76 0 -76Q52 -76 52 -26Z', { fill: JAUNE }); rr(-62, -32, 124, 14, 6, { fill: JAUNE }); P('M-8 -74V-34M8 -74V-34', { w: 4 }); }, pompier = () => { P('M-56 -24Q-50 -78 0 -80Q50 -78 56 -24Z', { fill: '#f0344b' }); P('M-64 -24H64', { w: 7 }); P('M0 -70L14 -60L10 -40H-10L-14 -60Z', { fill: JAUNE, w: 4 }); };
scene(24, () => { const i = Math.min(2, Math.floor(Math.max(0, T - 84.95) / .36)), h = [toque, casque, pompier][i], q = back(ramp(T, 84.95 + i * .36, 85.1 + i * .36)); N_(190, [[0, 'neutral'], [84.9, 'joy'], [85.3, 'star'], [85.7, 'happy']], [[0, 'down', 'down'], [84.9, 'fwd', 'shrug'], [85.5, 'cheer', 'cheer']], [[0, 0]], { hat: () => T > 84.95 && at(0, lerp(-60, 0, q), h), hop: jig(85.3, 86.1, 18) }); at(420, 905, () => transat(VIOLET), 0, .86); pixel(432, 872, .92, { happy: true }); });
/* rêve : la plage */
scene(30, () => {
  at(440, 250, () => I.sun(52)); for (let r = 0; r < 3; r++) { let d = `M-460 ${470 + r * 34}`; for (let i = 0; i < 24; i++) d += 'q16 -10 32 0t32 0'; at(((T * (20 + r * 9)) % 64) - 32, 0, () => P(r ? d : d + 'V700H-460Z', { fill: r ? null : '#7fc4f0', stroke: '#3a8fca', w: 4 })); } P('M-460 660Q288 580 1030 660V1300H-460Z', { fill: '#ffe2a0', w: 5 });
  P('M92 860Q120 700 84 560', { stroke: INK, w: 23 }); P('M92 860Q120 700 84 560', { stroke: '#b97f45', w: 14 }); [[-90, -26], [-70, 40], [10, -70], [84, -20], [70, 44]].forEach(([x, y]) => P(`M84 556Q${84 + x * .5} ${540 + y - 26} ${84 + x} ${560 + y}Q${84 + x * .5} ${556 + y * .6} 84 560Z`, { fill: '#5fb86a', w: 4.4 })); at(430, 640, () => I.umbrella(.9, '#f0344b', 200)); at(330, 880, () => transat()); N_(344, [[0, 'proud'], [16.6, 'joy']], [[0, 'head', 'verre']], [[0, .3]], { ...ASSIS, y: 854, lean: -.25, hat: () => HATS.shades() }); at(386, 703, cocktail); pixel(150, 905, .9, { happy: true });
}, null, true);
/* vertige : décalage horaire */
scene(31, () => { for (let i = 0; i < 9; i++) { const a = T * .9 + i * .698, r = 190 + (i % 3) * 46; at(288 + Math.cos(a) * r, 512 + Math.sin(a) * r * 1.25, () => I.clock(i * 1.3 + T * 3, i + T * 11, 40), Math.sin(T * 3 + i) * .3); } at(180, 300, () => I.sun(34)); at(410, 300, () => I.moon()); L_(288, [[0, 'roll'], [51.2, 'dead']], [[0, 'head', 'head']], [[0, 0]], { y: 884, tilt: Math.sin(T * 5) * .18, noshadow: true }); pixel(440, 905, .9, { look: Math.sin(T * 6) }); }, null, true);
