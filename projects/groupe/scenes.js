/* « Le groupe que personne n'a quitté » — métaphore : un feu de camp de messages. Style de référence (parchemin). */
'use strict';
const DUR = 63.4, B = i => i * 640;
const TITLE = { l1: 'Ce groupe est mort', l2: "mais personne ne l'a quitté", out: 4.3 };
const KEYS = new Set("groupe jamais personne impossible 147 ridicule journée tout délires comprendre occupés d'école déménagé couple rares silencieux semaines soudain 23 rire pouce rien anciennes photos vocaux disputes bêtises détail inconnus historique bizarre quitté vraie soir exactement toi".split(' ').concat(['vivants']));
const CAM = [[0, 0], [5.0, B(1), .5], [7.2, B(2), .45], [16, B(4), .01], [19.8, B(5), .5], [29.55, B(6), .5], [37, B(7), .01], [44.0, B(8), .5], [47.4, B(9), .5], [51.9, B(10), .5], [57.05, B(11), .5]];
const PH = () => ({ x: 408, y: 385, w: 214, h: 380 });
const PORTALS = [{ a: 9.15, b: 9.95, dir: 1, inn: 20, win: PH }, { a: 16.45, b: 17.25, dir: -1, inn: 20 }, { a: 31.9, b: 32.75, dir: 1, inn: 21, win: PH }, { a: 37.75, b: 38.65, dir: -1, inn: 21 }];
const INNER = [[9.95, 16.45, 20], [32.75, 37.75, 21]];
const ZM = [[.6, 1.08, 240, 780], [2.4, 1, 288, 760], [3.3, 1.05, 330, 780], [4.85, 1, 288, 760, .4], [5.7, 1.07, 288, 760], [7.15, 1, 288, 760, .5], [8.0, 1.1, 420, 760, .5], [8.75, 1, 288, 760, .35], [10.4, 1.08, 330, 420, .4], [11.3, 1, 288, 600, .5], [12.0, 1.05, 330, 500], [13.0, 1, 288, 600, .5], [14.2, 1.07, 230, 720], [15.1, 1, 288, 600, .4], [15.7, 1.08, 330, 800, .5], [16.35, 1, 288, 512, .2],
  [18.1, 1.09, 440, 740], [19.6, 1, 288, 760, .5], [21.8, 1.06, 300, 800, .6], [22.9, 1, 288, 760, .5], [23.4, 1.06, 300, 800, .5], [24.1, 1, 288, 760, .4], [24.6, 1.05, 380, 640, .6], [25.4, 1, 288, 760, .6], [27.8, 1.13, 200, 800, 1.6], [29.4, 1, 288, 760, .4], [30.5, 1.07, 330, 480], [31.6, 1, 288, 760, .3],
  [33.0, 1.07, 288, 480, .4], [33.85, 1, 288, 600, .5], [34.9, 1.08, 200, 740, .5], [35.55, 1, 288, 700, .4], [36.2, 1.13, 440, 800, .6], [37.05, 1, 288, 600, .4], [39.6, 1.05, 230, 700], [40.7, 1, 288, 700], [42.8, 1.06, 380, 480], [43.9, 1, 288, 700, .5], [45.0, 1.06, 288, 680], [46.4, 1.0, 288, 700, .8], [49.3, 1.08, 288, 720, 1.2], [51.6, 1, 288, 760, .3], [53.2, 1.05, 288, 480], [54.9, 1, 288, 760, .5], [56.0, 1.06, 288, 800], [57.0, 1, 288, 760, .1], [59.0, 1.06, 420, 740], [60.2, 1, 288, 760, .8], [61.6, 1.09, 288, 800, 1.5]];
const NIGHT = [[0, .82], [4.99, .82], [5.0, 0, .01], [27.0, .8, .7], [31.0, .85], [37, .55, .01], [44, 0, .01], [57.05, .85, .01], [62.6, .55, .7]];
const SHAKE = [[8.9, 6, .4], [33.9, 5, .3], [35.6, 5, .3]];
const SFX = [[5.0, 'pan', 0], [8.0, 'ring', .7], [9.15, 'dive', 1], [10.36, 'pop', 0], [16.45, 'dive', -1], [19.8, 'pan', 0], [29.55, 'pan', 0], [31.75, 'ding', 0], [31.9, 'dive', 1], [33.95, 'boom', 0], [35.65, 'pop', 0], [37.1, 'boom', 0], [37.75, 'dive', -1], [44.0, 'pan', 0], [51.9, 'pan', 0], [57.05, 'pan', 0], [62.7, 'ding', 0]];
const SC = [], scene = (i, back, front, inner) => SC[i] = { back, front, inner };
Object.assign(POSE, { knee2: [30, 58], ph: [36, 14], wav: [66, -66], mic: [38, -30], gr: [88, -30] });
const jig = (a, b, h = 22, f = 2.4) => T > a && T < b ? Math.abs(Math.sin((T - a) * f * Math.PI)) * h : 0;
const pulse = (a, d = .3) => T > a && T < a + d ? Math.sin((T - a) / d * Math.PI) : 0;
const fc = L => step(L, T)[1], waveArm = i => [66, -58 + osc(2.3, i * .3) * 14];
const phone = (x, y, r = .12) => at(x, y, () => { I.phone(26, 42, '#9fd0f0'); }, r);
const gros = (t0, fn) => at(408, 385, () => { rr(-122, -222, 244, 444, 28, { fill: '#3a3f4c', w: 7 }); rr(-107, -190, 214, 380, 8, { fill: '#f3e7e0', w: 3.4 }); rr(-28, -210, 56, 9, 4, { fill: '#6b7282', stroke: null }); fn && fn(); }, 0, back(ramp(T, t0, t0 + .32)));
const COL = ['#fffefb', '#a9d5f2', '#fffefb', '#a9d5f2', '#fbe3a0'];
const bub = (w, h, col, fn, side = 1) => { const u = Math.min(1, w / 130); P(`M${-w / 2 + 14} ${-h / 2}L${w / 2 - 14} ${-h / 2}Q${w / 2} ${-h / 2} ${w / 2} ${-h / 2 + 14}L${w / 2} ${h / 2 - 14}Q${w / 2} ${h / 2} ${w / 2 - 14} ${h / 2}${side > 0 ? '' : `L${f1(-w / 2 + 50 * u)} ${h / 2}`}L${f1(side * (w / 2 - (side > 0 ? 28 : 18) * u))} ${side > 0 ? h / 2 : f1(h / 2 + 18 * u)}L${f1(side * (w / 2 - (side > 0 ? 18 : 28) * u))} ${side > 0 ? f1(h / 2 + 18 * u) : h / 2}${side > 0 ? `L${f1(w / 2 - 50 * u)} ${h / 2}` : ''}L${-w / 2 + 14} ${h / 2}Q${-w / 2} ${h / 2} ${-w / 2} ${h / 2 - 14}L${-w / 2} ${-h / 2 + 14}Q${-w / 2} ${-h / 2} ${-w / 2 + 14} ${-h / 2}Z`, { fill: col, w: 4.4 }); if (fn) fn(); else P(`M${-w / 2 + 16} -6L${w / 2 - 16} -6M${-w / 2 + 16} 9L${w / 4} 9`, { stroke: '#8d84ab', w: 3.4 }); };
const mini = (i, s = 1) => at(0, 0, () => bub(52, 34, COL[i % 5], () => { for (const q of [-12, 0, 12]) circ(q, 0, 3, { fill: INK, stroke: null }); }, i % 2 ? 1 : -1), 0, s);
/* le feu : k = 0 (braises) → 1.4 (brasier) ; les étincelles sont des messages */
function feu(x, y, k, n = 0) {
  at(x, y, () => {
    if (!meas) { const R = 90 + 190 * k, g = c.createRadialGradient(0, -30, 8, 0, -30, R); g.addColorStop(0, 'rgba(255,170,60,.55)'); g.addColorStop(1, 'rgba(255,170,60,0)'); c.fillStyle = g; c.fillRect(-R, -30 - R, R * 2, R * 2); }
    if (k > .06) for (const [col, q, w] of [['#ff7a1a', 1, 1], ['#ffd23f', .62, .58]]) { const h = 150 * k * q, W2 = (34 + 40 * k) * w, f = i => Math.sin(T * 11 + i * 2.1) * 9 * k; P(`M${f1(-W2)} -8Q${f1(-W2 * 1.25)} ${f1(-h * .45)} ${f1(-W2 * .55 + f(1))} ${f1(-h * .82)}Q${f1(-W2 * .35)} ${f1(-h * .5)} ${f1(-W2 * .12)} ${f1(-h * .56)}Q${f1(-W2 * .1 + f(2))} ${f1(-h * .9)} ${f1(W2 * .16 + f(3))} ${f1(-h * 1.2)}Q${f1(W2 * .28)} ${f1(-h * .7)} ${f1(W2 * .45)} ${f1(-h * .54)}Q${f1(W2 * .62)} ${f1(-h * .7)} ${f1(W2 * .7 + f(4))} ${f1(-h * .84)}Q${f1(W2 * 1.3)} ${f1(-h * .4)} ${f1(W2)} -8Z`, { fill: col, w: 4.4 }); }
    for (const r of [-.22, .22]) at(0, -8, () => { rr(-62, -11, 124, 22, 10, { fill: '#a5683a' }); circ(r > 0 ? 58 : -58, 0, 9, { fill: '#e3b27c', w: 3 }); }, r);
    if (k <= .3) for (let i = 0; i < 5; i++) ell(-32 + i * 16, -16 - (i % 2) * 7, 8, 5, { fill: ['#ff7a1a', '#ff5a2a'][i % 2], stroke: null, a: .55 + .4 * osc(.9, i * .2) });
    if (k < .5) for (let i = 0; i < 3; i++) { const q = (T * .35 + i / 3) % 1; P(`M${-10 + i * 12} ${f1(-34 - q * 130)}q12 -13 0 -26t0 -26`, { stroke: '#9a93b5', w: 3.6, a: Math.sin(q * Math.PI) * .7 }); }
    for (let i = 0; i < n; i++) { const q = (T * .55 + i / n) % 1, a = (rnd(i) - .5) * 2; at(a * 230 * q + osc(.8, i) * 12, -90 * k - q * 400, () => alpha(Math.sin(q * Math.PI) ** .6, () => mini(i, .65 + q * .55)), a * .25); }
  });
}
const buche = (x, w = 76, y = 890) => at(x, y, () => { rr(-w / 2, -12, w, 26, 11, { fill: '#b97a48' }); circ(w / 2 - 6, 1, 9, { fill: '#e8c08e', w: 3 }); });
const SEAT = { nino: [92, 895, 1], max: [186, 868, .8], zoe: [288, 852, .76], tom: [392, 868, .8], lila: [488, 895, 1] };
const siege = (n, o = {}) => { const [x, y, s] = SEAT[n]; return perso(n, { x, y, s, legs: 'sit', shY: y + 14, ...o }); };
const ghost = (a, fn) => { if (a <= 0) return; GHOST = true; alpha(a, fn); GHOST = false; };
const canard = (hat = 1) => { P('M-52 4Q-60 -26 -38 -22Q-14 -14 2 -18Q-4 -58 26 -58Q54 -56 48 -26Q46 -14 52 0Q50 34 4 34Q-42 34 -52 4Z', { fill: JAUNE }); P('M50 -40L78 -34L50 -26Z', { fill: '#e08a1e' }); circ(32, -40, 4.4, { fill: INK, stroke: null }); P('M-30 2Q-8 22 18 2', { w: 4 }); if (hat) { rr(4, -106, 44, 44, 4, { fill: '#3f79d8' }); rr(-8, -66, 68, 11, 4, { fill: '#3f79d8' }); P('M5 -76L47 -76', { stroke: JAUNE, w: 6 }); } };
const cadre = (fn, col) => { rr(-86, -100, 172, 204, 3, { fill: '#fffefb', w: 5.4 }); rr(-70, -84, 140, 136, 2, { fill: col, w: 4 }); c.save(); if (!meas) { c.beginPath(); c.rect(-68, -82, 136, 132); c.clip(); } fn(); c.restore(); };
const sky = () => { const n = kf(NIGHT, T); if (T < 5.3 || (T > 27 && T < 32.7) || T > 57) { const y = T < 5.3 ? 410 : 270, x = T < 5.3 ? 480 : T > 57 ? 288 : 470; if (T > 29.5 && T < 57) return; c.save(); c.globalAlpha *= clamp(n * 1.2); const g = c.createRadialGradient(x, y, 10, x, y, 150); g.addColorStop(0, 'rgba(255,236,170,.7)'); g.addColorStop(1, 'rgba(255,236,170,0)'); c.fillStyle = g; c.fillRect(x - 160, y - 160, 320, 320); P(`M${x + 10} ${y - 32}Q${x - 34} ${y - 26} ${x - 26} ${y + 10}Q${x - 14} ${y + 38} ${x + 20} ${y + 26}Q${x - 8} ${y + 14} ${x - 6} ${y - 8}Q${x - 4} ${y - 24} ${x + 10} ${y - 32}Z`, { fill: '#fff0a8', w: 4.6 }); c.restore(); } };

function hero() {
  for (const [t0, , d] of CAM) if (t0 && d >= .4 && T >= t0 && T < t0 + d) { const k = T; T = t0 - .001; hero1(); T = k; }
  hero1();
}
function hero1() {
  if (T < 5) { const h = siege('nino', { mark: true, face: fc([[0, 'neutral'], [.7, 'smile'], [1.6, 'worry'], [2.2, 'neutral'], [3.4, 'sad'], [4.4, 'sigh']]), arms: ['knee2', 'ph'], look: T > 3.2 ? .9 : .5, lookY: T > 3.2 ? 0 : .3, tilt: T > 1.6 && T < 2.3 ? Math.sin(T * 14) * .1 : 0 }); phone(h[1][0], h[1][1] - 6); }
  else if (T < 7.2) { siege('nino', { x: B(1) + 92, mark: true, face: 'happy', arms: ['up', waveArm(0)], hop: jig(5.2, 7.2, 14) }); }
  else if (T < 10) { }
  else if (T < 19.8) { perso('nino', { mark: true, x: B(4) + 90, face: fc([[0, 'joy'], [17.5, 'happy'], [18.6, 'smirk']]), arms: ['down', 'fwd'], hop: jig(17.4, 18.6, 16), look: .8, tilt: Math.sin(T * 15) * .05 }); }
  else if (T < 29.55) { const h = siege('nino', { x: B(5) + 92, mark: true, face: fc([[0, 'smile'], [21.9, 'joy'], [22.6, 'worry'], [23.5, 'shock'], [24.4, 'worry'], [25.4, 'sad'], [26.4, 'neutral'], [27.2, 'tired'], [28.6, 'sigh']]), arms: T < 21.8 ? ['knee2', 'fwd'] : T < 25.3 ? ['knee2', waveArm(1)] : ['knee2', 'ph'], look: .8, lookY: T > 24.3 && T < 25.3 ? -.8 : 0 }); if (T > 25.4) phone(h[1][0], h[1][1] - 6); }
  else if (T < 37) { const s = T > 31.75, h = perso('nino', { mark: true, x: B(6) + 160, face: fc([[0, 'tired'], [30.4, 'yawn'], [31.0, 'half2'], [31.75, 'shock']]), arms: ['down', 'ph'], look: .8, lookY: -.4, hop: pulse(31.75) * 40 }); phone(h[1][0], h[1][1] - 6, .12 + (s ? Math.sin(T * 60) * .1 : 0)); }
  else if (T < 44) { const w = T > 38.9; perso('nino', { mark: true, x: B(7) + 170, y: 905 + (w ? osc(1.6) * 7 : 0), noshadow: w, face: fc([[0, 'neutral'], [38.9, 'smile'], [40.8, 'joy'], [42.0, 'proud'], [42.8, 'happy'], [43.6, 'smile']]), arms: w ? [[26, -84 + osc(1.6) * 34], [26, -84 - osc(1.6) * 34]] : ['down', 'down'], look: .7, lookY: -.7, walk: w ? .55 : 0, phase: T * 10 }); }
  else if (T < 47.4) { perso('nino', { mark: true, x: B(8) + 288, face: fc([[0, 'smile'], [45.2, 'proud'], [46.2, 'worry']]), arms: ['down', 'hips'], blush: T > 45.4 }); }
}
FACES.half2 = ['half', 'flat'];
/* 0 — le feu presque éteint, les places vides */
scene(0, () => {
  for (const [n, t0] of [['max', 3.35], ['zoe', 3.6], ['tom', 3.85], ['lila', 4.1]]) { const [x, y, s] = SEAT[n]; at(x, y, () => buche(0, 84, 0), 0, s); ghost(ramp(T, t0, t0 + .3) * .95, () => siege(n, { noshadow: true, face: 'smile', arms: ['knee2', 'knee2'] })); }
  buche(92, 90);
  // la porte « quitter », jamais franchie
  if (T < 3.3) alpha(1 - ramp(T, 3.0, 3.3), () => { sketch(1.0, .5, () => at(430, 760, () => { rr(-50, -84, 100, 170, 4, { fill: '#c4d8ee' }); circ(32, 4, 6, { fill: JAUNE, w: 3 }); P('M-26 -34L18 -34M2 -52L20 -34L2 -16', { w: 7 }); }), {}); if (T > 1.95) sketch(1.98, .3, () => at(430, 760, () => { P('M-64 -92L64 92', { stroke: '#e5484d', w: 12 }); P('M64 -92L-64 92', { stroke: '#e5484d', w: 12 }); }), {}); });
}, () => { feu(288, 908, .16); pixel(200, 926, .62, { pose: 'sleep' }); });
/* 1 — le brasier */
const tous = (o = {}) => { siege('max', { face: 'happy', arms: ['up', 'knee2'], hop: jig(0, 99, 10), ...o }); siege('zoe', { face: 'joy', arms: [waveArm(1), 'knee2'], talk: true, ...o }); siege('tom', { face: 'happy', arms: ['knee2', 'up'], hop: jig(.2, 99, 9), ...o }); siege('lila', { face: 'joy', arms: ['fwd', 'up'], look: -.6, talk: true, ...o }); };
scene(1, () => { buche(92, 90); buche(186, 70, 866); buche(288, 66, 850); buche(392, 70, 866); buche(488, 90); tous(); }, () => { feu(288, 916, 1.0 + osc(1.4) * .06, 13); pixel(545, 930, .55, { flip: true, happy: true }); });
/* 2 — 147 messages au réveil */
scene(2, () => {
  at(215, 915, () => { line(-165, -2, -165, -160, { stroke: '#a5683a', w: 11 }); line(165, -2, 165, -84, { stroke: '#a5683a', w: 11 }); rr(-162, -62, 324, 44, 8, { fill: '#e9e4f5' }); rr(-154, -98, 92, 40, 12, { fill: '#fff' }); });
  const wk = T > 8.0; head(112, 818 - (wk ? 14 + pulse(8.0) * 30 : 0) + (T > 8.9 ? 10 : 0), 50, T < 8.0 ? 'sleep' : T < 8.9 ? 'shock' : 'dead', { hat: HATS.nino, tilt: wk ? 0 : -.2, seed: 4, look: .8 });
  at(215, 915, () => P('M-86 -20Q-94 -112 -30 -106Q60 -98 110 -100Q166 -100 163 -60L162 -18Z', { fill: '#5673b4' })); for (const [x, y] of [[190, 850], [250, 866], [310, 846], [345, 876]]) star(x, y, 7, { stroke: null, fill: JAUNE });
  if (T < 8.7) pixel(300, 818, .5, { pose: wk ? 'sit' : 'sleep', look: 1 });
  gros(7.75); if (T > 7.95) { const n = Math.floor(ramp(T, 7.98, 8.75) * 147), k = 1 + ramp(T, 8, 8.75) * .7, j = Math.sin(T * 60) * (T < 8.9 ? 5 : 0); at(408 + j, 385, () => { circ(0, 0, 62, { fill: '#e5484d', w: 6 }); txt(String(n), 0, 3, n > 99 ? 60 : 68, '#fff'); }, j * .02, k); }
}, () => { for (let i = 0; i < 34; i++) { const t0 = 8.3 + i * .025, q = ramp(T, t0, t0 + .36); if (q <= 0) continue; const row = i / 9 | 0, tx = 40 + (i % 9) * 62 + (row % 2) * 26, ty = 902 - row * 34 + rnd(i) * 10; if (tx > 330 || row < 2) at(lerp(408, tx, q), lerp(480, ty, q * q) - Math.sin(q * Math.PI) * 120, () => mini(i, 1.05), (rnd(i) - .5) * .7 + (1 - q) * 4); } });
/* 20 — INTÉRIEUR : la photo, la journée, celui qui répond à tout */
scene(20, () => {
  const p1 = T < 11.35, p2 = T >= 11.25 && T < 13.0, p3 = T >= 12.85, solo = T > 15.1;
  if (T < 11.6) { const o = io(ramp(T, 11.2, 11.55)) * 640; at(-o, 0, () => { perso('max', { x: 130, face: T < 10.4 ? 'smirk' : 'happy', arms: ['hips', T < 10.36 ? 'up' : 'fwd'], hop: jig(10.4, 11.2, 18), look: .7 }); if (T > 9.9) { pop(10.3, 99, 370, 420, () => { cadre(() => { head(0, 0, 50, 'star', { hat: HATS.max, seed: 3 }); for (const q of [-1, 1]) at(q * 8, 6, () => { P('M-7 -2L7 -2L0 40Z', { fill: '#e08a1e', w: 3.4 }); }, q * -.45 + Math.PI * 0); P('M-10 28Q-10 52 2 50Q12 48 12 28Z', { fill: '#ff7f98', w: 3.4 }); }, '#c4d8ee'); }, { r: .07, s: 1.15 }); if (T > 10.3 && T < 10.52) alpha(1 - ramp(T, 10.3, 10.52), () => { c.fillStyle = '#fff'; c.fillRect(-300, -100, 1200, 1300); }); } }); }
  if (T > 11.2 && T < 13.25) { const o = (1 - io(ramp(T, 11.2, 11.55))) * 640 - io(ramp(T, 12.9, 13.2)) * 640; at(o, 0, () => { perso('zoe', { x: 140, face: 'joy', talk: true, arms: ['hips', 'mic'], look: .5, tilt: osc(2) * .06 }); const J = [() => I.sun(20), () => at(0, 0, () => { rr(-34, -22, 68, 36, 6, { fill: JAUNE }); for (const q of [-20, 0, 20]) rr(q - 7, -15, 14, 13, 2, { fill: '#cfe6ff', w: 2.6 }); circ(-18, 16, 7, { fill: INK, w: 2 }); circ(18, 16, 7, { fill: INK, w: 2 }); }), () => { P('M-28 4Q-34 -18 -12 -18Q-4 -34 14 -24Q34 -24 28 0Z', { fill: '#b9c6dd' }); for (const q of [-14, 2, 18]) drop(q, 16 + osc(2, q) * 4, .7); }, () => { P('M-30 14L0 -26L30 14Z', { fill: '#ffe0a3' }); P('M-24 6L24 6', { stroke: '#6fbf5e', w: 6 }); }, () => { ell(0, 0, 30, 22, { fill: '#ff9fb4' }); ell(-8, -2, 3, 5, { fill: INK, stroke: null }); P('M6 6Q14 0 20 8', { w: 3 }); }, () => at(0, 0, I.moon, 0, .8)]; J.forEach((f, i) => { const t0 = 11.6 + i * .2, x = 250 + (i % 3) * 112, y = 330 + (i / 3 | 0) * 120; pop(t0, 99, x, y, () => { circ(0, 0, 48, { fill: '#fffefb' }); f(); }); if (i && T > t0) line(x - (i % 3 ? 62 : -170), y, x - (i % 3 ? 52 : -170), y, { w: 4, stroke: '#e08a1e' }); }); }); }
  if (p3) { const o = (1 - io(ramp(T, 12.9, 13.25))) * 640; at(o, 0, () => {
    const h = perso('tom', { x: 170, face: fc([[0, 'joy'], [14.2, 'star'], [15.15, 'proud'], [15.8, 'joy']]), arms: [[48, 20 + osc(9) * 12], [48, 20 - osc(9) * 12]], look: .7, hop: jig(13.9, 15.1, 10, 4), talk: solo }); phone(170, h[0][1] - 4, 0);
    // il répond à absolument tout ce qui passe
    if (T < 15.4) for (let i = 0; i < 9; i++) { const q = T - 13.35 - i * .2; if (q > 0 && q < .95) { at(590 - q * 330, 300 + (i % 3) * 82, () => mini(i, 1.25), .05); if (q > .32) at(500 - q * 180 + 60, 300 + (i % 3) * 82 - 44, () => at(0, 0, [I.thumb, I.heart, I.ex][i % 3], 0, .62 * back(ramp(q, .32, .5)))); } }
    // …même à un cactus
    if (solo) { const k = back(ramp(T, 15.12, 15.4)); at(420, 915, () => { P('M-34 -46L34 -46L26 0L-26 0Z', { fill: '#e08a1e' }); P('M-22 -48L-22 -132Q-20 -156 0 -156Q20 -156 22 -132L22 -48Z', { fill: '#5bb87a' }); P('M22 -88L44 -88L44 -112M-22 -72L-42 -72L-42 -94', { stroke: INK, w: 19 }); P('M22 -88L44 -88L44 -112M-22 -72L-42 -72L-42 -94', { stroke: '#5bb87a', w: 11 }); for (const [a, b] of [[-8, -130], [8, -110], [-6, -88], [9, -68]]) P(`M${a} ${b}l5 -6m-5 6l-5 -5`, { w: 2.6 }); circ(4, -158, 9, { fill: '#ff8fb8', w: 3 }); }, 0, k); pop(15.55, 99, 300, 430, () => bub(170, 84, '#9cc6ff', () => { at(-34, 0, I.thumb, 0, .9); at(36, 0, I.heart, 0, .8); }, -1), { still: true }); }
  }); }
  pixel(530, 940, .7, { pose: 'peek', look: -1 });
}, null, true);
/* 4 — le délire incompréhensible : un canard à chapeau */
scene(4, () => {
  at(288, 915, () => { P('M-56 0L-46 -70L46 -70L56 0Z', { fill: '#c4d8ee' }); rr(-58, -82, 116, 16, 4, { fill: '#5673b4' }); at(0, -116 - jig(17.3, 19.8, 12), canard, osc(1.2) * .08, 1.12); });
  for (let i = 0; i < 9; i++) { const a = -Math.PI + i / 8 * Math.PI; line(288 + Math.cos(a) * 118, 770 + Math.sin(a) * 118, 288 + Math.cos(a) * (134 + osc(2, i * .3) * 7), 770 + Math.sin(a) * (134 + osc(2, i * .3) * 7), { stroke: '#e08a1e', w: 5 }); }
  const out = io(ramp(T, 18.0, 18.35)); at(-out * 0, 0, () => { perso('lila', { x: 186, s: .86, face: 'happy', arms: ['belly2', 'belly2'], tilt: Math.sin(T * 16) * .08, hop: jig(17.2, 19.8, 10) }); });
  if (T < 18.4) at(out * 420, 0, () => { perso('tom', { x: 396, s: .86, face: 'happy', arms: ['belly2', 'up'], tilt: Math.sin(T * 14) * .08 }); perso('zoe', { x: 500, s: .9, face: 'joy', arms: ['fwd', 'belly2'], look: -.6 }); });
  if (T > 17.95) { const x = lerp(760, 0, outc(ramp(T, 17.95, 18.35))); for (const [a, s, q] of [[412, .9, 0], [512, .96, 1]]) { fig({ x: x + a, s, face: q ? 'worry' : 'neutral', scarf: '#a9a4bb', arms: q ? ['down', 'chin'] : ['cross', 'cross'], look: -.8, seed: 13 + q, hat: () => P(q ? 'M-52 -14Q-56 -62 0 -62Q56 -62 52 -14Q0 -42 -52 -14Z' : 'M-50 -20Q-40 -70 20 -64Q52 -58 50 -20Q10 -44 -50 -20Z', { fill: '#c9c5d6' }) }); pop(18.5 + q * .25, 99, x + a, 470 + q * 20, () => I.q(INK), { s: 1.35 }); } }
  pixel(40, 940, .55, { pose: 'peek', look: 1 });
});
POSE.belly2 = [16, 30];
/* 5 — ils partent un par un ; le feu baisse */
scene(5, () => {
  for (const n of ['nino', 'max', 'zoe', 'tom', 'lila']) { const [x, y, s] = SEAT[n]; at(x, y, () => buche(0, 86, 0), 0, s); }
  // Max : le bus de la nouvelle école
  const bx = lerp(760, -330, ramp(T, 21.75, 23.0)); if (T < 22.32) siege('max', { face: T < 21.7 ? 'smile' : 'joy', arms: ['knee2', T < 21.7 ? 'knee2' : waveArm(1)], hat: null });
  // Zoé : le carton de déménagement
  if (T < 23.5) siege('zoe', { face: T < 23.0 ? 'smile' : 'shock', arms: T < 23.0 ? ['knee2', 'knee2'] : ['up', 'up'] });
  // Tom : il s'envole, amoureux
  const fl = Math.max(0, T - 24.55), ty = 868 - fl * fl * 620; if (T < 25.6) { siege('tom', { x: 392 + fl * 60, y: ty, shY: 882, noshadow: fl > .1, face: T < 24.2 ? 'smile' : 'star', arms: ['knee2', T < 24.2 ? 'knee2' : [12, -96]], legs: fl > 0 ? 'stand' : 'sit', blush: T > 24.2 }); if (T > 24.2) at(404 + fl * 60, ty - 330 * back(ramp(T, 24.2, 24.55)), () => { line(0, 60, 0, 170, { w: 3 }); I.heart(2.1); head(0, -8, 22, 'proud', { seed: 15 }); }, osc(1) * .06); }
  // Lila s'efface doucement avec les messages
  const lf = ramp(T, 25.5, 26.8); alpha(1 - lf, () => siege('lila', { face: fc([[0, 'smile'], [22.2, 'joy'], [23.5, 'shock'], [24.6, 'smile'], [25.3, 'neutral'], [26, 'sad']]), arms: ['knee2', T > 21.9 && T < 25.2 ? waveArm(2) : 'knee2'], look: -.6 }));
  for (const [n, t0] of [['max', 23.0], ['zoe', 24.3], ['tom', 25.6], ['lila', 26.2]]) ghost(ramp(T, t0, t0 + .4) * .75, () => siege(n, { noshadow: true, face: 'smile', arms: ['knee2', 'knee2'] }));
  if (T > 21.7 && T < 23.1) at(bx, 896 - Math.abs(Math.sin(T * 14)) * 5, () => { rr(-165, -190, 330, 160, 18, { fill: JAUNE, w: 6 }); for (let i = 0; i < 4; i++) rr(-146 + i * 74, -166, 58, 56, 6, { fill: '#cfe6ff', w: 4 }); line(-162, -78, 162, -78, { w: 5 }); at(0, -52, () => { P('M-34 -8L0 -22L34 -8L0 6Z', { fill: INK, w: 3 }); P('M-18 0L-18 14Q0 22 18 14L18 0', { fill: INK, w: 3 }); }); for (const q of [-98, 98]) { circ(q, -26, 29, { fill: '#3a3f4c', w: 5 }); circ(q, -26, 11, { fill: '#d5d3de', w: 3 }); } if (T > 22.3) head(-43, -136, 25, 'happy', { hat: HATS.max, seed: 3 }); });
  if (T > 23.2 && T < 24.5) { const q = ramp(T, 23.25, 23.5), g = io(ramp(T, 23.85, 24.35)); at(288 + g * 480, lerp(200, 866, q * q) - jig(23.85, 24.35, 20, 4), () => { rr(-66, -112, 132, 116, 4, { fill: '#dba45a', w: 5.6 }); P('M-66 -112L-88 -136M66 -112L88 -136M-10 -112L-10 4M10 -112L10 4', { w: 4.4 }); head(0, -70, 24, 'shock', { hat: HATS.zoe, seed: 6, look: .6 }); }, 0, 1, 1 - pulse(23.5, .25) * .18); burst(23.5, 288, 830, 90); }
}, () => {
  const k = kf([[0, .95], [22.3, .72, .5], [23.6, .5, .5], [24.7, .3, .5], [25.6, .14, 1]], T); feu(288, 916, k, Math.round(k * 9) - (T > 25.4 ? 1 : 0)); pixel(200, 934, .6, { pose: T > 26 ? 'sleep' : 'sit', look: 1 });
  // les semaines passent
  if (T > 27.6) { pop(27.65, 99, 340, 400, () => I.cal('', 0), { s: 1.5 }); for (let i = 0; i < 10; i++) { const q = T - 27.95 - i * .14; if (q > 0 && q < .9) alpha(1 - q / .9, () => at(340 + (rnd(i) - .4) * 300 * q, 400 - 90 * q + 330 * q * q, () => { rr(-32, -26, 64, 52, 3, { fill: '#fffefb', w: 4 }); P('M-18 -6L18 -6M-18 8L6 8', { stroke: '#b9b1cf', w: 3 }); }, q * (rnd(i + 5) - .5) * 8)); } }
});
/* 6 — mardi, 23 h */
scene(6, () => {
  hang(30.3, 99, 150, 400, () => I.cal('MAR.', 33), { w: 24, h: 48, s: 1.35 });
  if (T > 30.85) pop(30.85, 31.6, 390, 400, () => I.clock(5.76, 0, 74)); if (T > 31.55) gros(31.55, () => { }); if (T > 31.75) burst(31.78, 408, 385, 190, '#e08a1e', 18);
  pixel(500, 915, .8, { pose: T > 31.75 ? 'sit' : 'sleep', look: -1, flip: false });
});
/* 21 — INTÉRIEUR : le cimetière des vivants */
const tombe = (x, col, s = 1) => at(x, 915, () => { P('M-54 0L-54 -96Q-52 -150 0 -150Q52 -150 54 -96L54 0Z', { fill: '#cfcadd', w: 5.4 }); rr(-20, -118, 40, 62, 7, { fill: '#3a3f4c', w: 3.6 }); rr(-15, -110, 30, 46, 2, { fill: col, stroke: null }); P('M30 -138L22 -116L34 -100', { w: 3 }); }, 0, s);
const terre = (x, w = 72) => P(`M${x - w} 922Q${x - w * .6} 890 ${x} 888Q${x + w * .6} 890 ${x + w} 922Z`, { fill: '#a5683a', w: 4.6 });
scene(21, () => {
  P('M-60 915Q288 900 640 915', { w: 5 }); tombe(110, '#ffb27a'); tombe(288, '#a8e3dc', .92); tombe(466, '#9cc6ff');
  const sink = io(ramp(T, 37.05, 37.4)), up = (t0) => back(ramp(T, t0, t0 + .3)) * (1 - sink);
  // le message tombe du ciel, tenu par Lila
  if (T > 32.6) { const o = 1 - io(ramp(T, 37.0, 37.25)); pop(32.9, 37.0, 288, 380, () => { bub(390, 128, '#fffefb', () => { txt('Vous êtes vivants ?', 14, 4, 46); }, -1); at(-196, -52, () => head(0, 0, 34, 'worry', { hat: HATS.lila, seed: 9 })); }, { still: true }); }
  const clipG = fn => { c.save(); if (!meas) { c.beginPath(); c.rect(-300, -200, 1300, 1112); c.clip(); } fn(); c.restore(); };
  clipG(() => {
    for (const [n, x, t0] of [['max', 110, 33.95], ['zoe', 288, 34.15]]) if (T > t0) { const k = up(t0); perso(n, { x, y: 1210 - 225 * k, noshadow: true, face: T < 34.7 ? 'joy' : T < 36.6 ? 'happy' : 'sigh', arms: T < 36.6 ? ['up', waveArm(x)] : ['down', 'down'], hop: T < 35.5 ? jig(34.4, 35.5, 14, 4) : 0 }); if (T > 34.8 && T < 36.4) for (const s of [-1, 1]) { const q = (T * 1.6 + (s > 0 ? .5 : 0)) % 1; drop(x + s * (52 + q * 18), 730 + q * 40, .8, 1 - q); } }
    // le troisième : juste une main, un pouce
    if (T > 35.7) { const k = up(35.72); at(466, 960 - 190 * k, () => { P('M0 200Q8 90 0 40', { w: 13 }); P('M0 200Q8 90 0 40', { stroke: SKIN, w: 5 }); at(0, 10, I.thumb, osc(1.4) * .08, 1.9); P('M-14 62L16 60M10 62L12 96', { stroke: '#3f86e0', w: 9 }); }); }
  });
  for (const [x, t0] of [[110, 33.95], [288, 34.15], [466, 35.72]]) { terre(x); burst(t0, x, 890, 62, '#a5683a', 12); if (T > 37.35) burst(37.35, x, 890, 50, '#a5683a', 10); }
  // plus rien : une fleur pousse
  if (T > 37.3) { const k = back(ramp(T, 37.35, 37.65)); at(288, 890, () => { P('M0 0L0 -44', { stroke: '#5bb87a', w: 6 }); for (let i = 0; i < 5; i++) circ(Math.cos(i * 1.257) * 12, -54 + Math.sin(i * 1.257) * 12, 9, { fill: '#ff8fb8', w: 3 }); circ(0, -54, 7, { fill: JAUNE, w: 3 }); }, 0, k); }
  pixel(545, 940, .6, { pose: 'peek', look: -1 });
}, null, true);
/* 7 — remonter la conversation, à l'échelle */
scene(7, () => {
  const s = T < 38.9 ? 0 : (T - 38.9) * 210; // défilement
  for (const x of [128, 212]) line(x, -60, x, 1100, { stroke: '#a5683a', w: 9 }); for (let i = -1; i < 15; i++) { const y = i * 78 + (s % 78); line(128, y, 212, y, { stroke: '#a5683a', w: 7 }); }
  const it = [[80, () => bub(230, 74, '#c4d8ee')], [-150, () => bub(180, 62, '#fffefb', null, -1)], [-340, () => at(0, 0, () => cadre(() => at(-4, 34, canard, 0, 1), '#a8e3dc'), .06, .92)],
    [-540, () => bub(270, 80, '#fbe3a0', () => { P('M-112 -16L-86 0L-112 16Z', { fill: INK, w: 3 }); for (let i = 0; i < 17; i++) { const h = (6 + rnd(i) * 22) * (.7 + .4 * Math.abs(osc(3, i * .13))); line(-68 + i * 11, -h, -68 + i * 11, h, { w: 5, stroke: i < (T - 42) * 14 ? '#3f79d8' : '#a99fc4' }); } })],
    [-720, () => bub(300, 176, '#fffefb', () => { head(-92, 6, 38, 'mad', { hat: HATS.tom, seed: 8, look: .6 }); head(92, 6, 38, 'angry', { hat: HATS.zoe, seed: 6, look: -.6 }); at(0, 4 + Math.abs(osc(2)) * 5, () => { P('M-34 -26Q0 -42 34 -26L0 48Z', { fill: JAUNE }); P('M-34 -26Q0 -42 34 -26', { stroke: '#c9793a', w: 11 }); circ(-8, -6, 7, { fill: '#e5484d', w: 2.6 }); circ(9, 8, 7, { fill: '#ffe9a8', w: 2.6 }); }); for (const q of [-1, 1]) P(`M${q * 40} -56l${q * 10} 14l${q * -8} 5l${q * 9} 14`, { stroke: '#e5484d', w: 4.4 }); }, -1)], [-930, () => bub(200, 66, '#ffb27a')]];
  for (const [y0, f] of it) { const y = 430 + y0 + s * .92; if (y > -200 && y < 1200) at(400 + Math.sin(y0) * 8, y, f, osc(.3, y0) * .015); }
  if (T < 39) pixel(300, 915, .8, { look: -1 }); else pixel(170 + 86, 800 + osc(1.6) * 6, .5, { look: 1 });
});
/* 8 — ils savaient tout de toi : le héros annoté */
scene(8, () => {
  const L = [['max', 78, .66], ['zoe', 168, .66], ['tom', 410, .66], ['lila', 505, .7]]; L.forEach(([n, x, s], i) => perso(n, { x, s, face: i % 2 ? 'happy' : 'smile', arms: x < 288 ? ['down', 'chin'] : ['chin', 'down'], look: x < 288 ? .8 : -.8, lookY: -.5, hop: jig(44.6 + i * .3, 45.0 + i * .3, 16) }));
for (const [t0, x, y, f] of [[45.0, 108, 440, () => { at(-10, 4, I.bird2, 0, 1.25); at(40, 0, I.ex, 0, .8); }], [45.55, 288, 372, () => { at(-12, 6, I.ice, 0, .85); at(38, -22, I.heart, 0, .6); }], [46.15, 470, 440, () => { at(-12, 0, I.tv, 0, .85); drop(38, -8 + osc(1) * 5, 1.1); drop(30, 22 - osc(1) * 5, .9); }]]) { sketch(t0, .34, () => at(x, y, () => I.cloud(88, 62)), {}); pop(t0 + .32, 99, x, y, f); }
  pixel(345, 925, .5, { flip: true, look: -1 });
});
/* 9 — des inconnus qui tiennent le même historique */
scene(9, () => {
  const g = ramp(T, 49.1, 50.0), N = [['nino', 78], ['max', 183], ['zoe', 288], ['tom', 393], ['lila', 498]];
  const H = N.map(([n, x], i) => perso(n, { x, s: .86, face: g < .3 ? (i ? 'smile' : 'worry') : ['sad', 'neutral', 'tired', 'neutral', 'half2'][i], arms: ['ph', 'ph'].map((q, k) => T > 50.1 ? [42, 34] : 'down'), look: g > .5 ? (i % 2 ? .9 : -.9) : (i < 2 ? .6 : -.6), seed: i + 3 }));
  if (T > 50.15) { const k = outc(ramp(T, 50.15, 50.9)); let a = 'M-20 800', b = ''; const y = q => 800 + Math.sin(q * .02 + T * 2) * 6, E = -20 + 620 * k; for (let x = 0; x <= E; x += 30) { a += `L${x} ${f1(y(x))}`; b = `L${x} ${f1(y(x) + 66)}` + b; } P(a + b + 'L-20 866Z', { fill: '#fffefb', w: 5 }); for (let x = 20, i = 0; x < E - 60; x += 82, i++) at(x + 28, y(x) + 33, () => rr(-28, i % 2 ? -4 : -20, 56, 24, 9, { fill: COL[i % 5], w: 3 })); }
  if (g > 0) { c.save(); c.globalCompositeOperation = 'saturation'; c.globalAlpha = g * .92 * (1 - ramp(T, 51.8, 52.1)); c.fillStyle = '#808080'; c.fillRect(-800, -100, 2200, 1300); c.restore(); }
  if (T > 49.5) N.forEach(([, x], i) => pop(49.55 + i * .1, 99, x, 480 + (i % 2) * 22, () => I.q('#3f79d8'), { s: .95 }));
  pixel(548, 640 - 0, .001);
}, () => { pixel(236, 940, .55, { look: osc(.4) > 0 ? 1 : -1 }); });
/* 10 — dans le groupe, oui ; à table, non */
scene(10, () => {
  const V = [['nino', 70], ['max', 165], ['tom', 411], ['lila', 506]];
  for (const [n, x] of V) at(x, 872, () => { rr(-34, -4, 68, 12, 3, { fill: '#b97a48' }); line(-24, 8, -28, 42, { w: 6 }); line(24, 8, 28, 42, { w: 6 }); });
  V.forEach(([n, x], i) => { const f = () => perso(n, { x, y: 892, s: .84, legs: 'sit', noshadow: true, face: T < 55 ? 'smile' : 'neutral', arms: ['knee2', 'knee2'], look: x < 288 ? .7 : -.7 }); if (T < 55.35 + i * .2) f(); else gomme(55.35 + i * .2, .5, x - 50, 630, 100, 290, f); ghost(ramp(T, 55.9 + i * .2, 56.3 + i * .2) * .8, f); });
  // le téléphone-immeuble : ils sont tous encore là
  at(288, 352, () => { rr(-124, -212, 248, 424, 28, { fill: '#3a3f4c', w: 7 }); rr(-108, -182, 216, 362, 8, { fill: '#f3e7e0', w: 3.6 }); [['nino', 4], ['max', 3], ['zoe', 6], ['tom', 8], ['lila', 9]].forEach(([n, sd], i) => pop(52.4 + i * .16, 99, -52 + (i % 2) * 104, -122 + (i / 2 | 0) * 112, () => { circ(0, 0, 44, { fill: COL[(i + 1) % 5] }); at(0, 8, () => head(0, 0, 28, T > 55.2 ? 'neutral' : 'smile', { hat: HATS[n], seed: sd })); if (T > 53.9) { circ(32, 28, 11, { fill: '#44c26b', w: 3.4 }); P('M27 28l4 5l7 -9', { stroke: '#fff', w: 3.4 }); } })); });
  at(288, 838, () => I.table(200, 74)); 
}, () => { at(230, 812, () => { P('M-15 -16L15 -16L13 18L-13 18Z', { fill: '#e08a1e', w: 4 }); }); at(346, 812, () => { P('M-15 -16L15 -16L13 18L-13 18Z', { fill: '#5673b4', w: 4 }); }); pixel(288, 925, .5, { pose: 'sleep' }); });
/* 11 — ce soir, deux fenêtres ; la braise repart */
const fenetre = (x, on) => at(x, 420, () => { rr(-88, -96, 176, 192, 4, { fill: on ? '#fff0a0' : '#7d7aa8', w: 6 }); line(0, -94, 0, 94, { w: 5 }); line(-86, 0, 86, 0, { w: 5 }); rr(-100, 94, 200, 16, 3, { fill: '#b97a48' }); });
scene(11, () => {
  if (T < 99) { sketch(57.55, .4, () => P('M288 480Q276 600 296 700Q280 760 290 800', { w: 5, dash: null }), { nohand: true }); }
  const on = T > 58.85, chair = x => at(x, 896, () => { rr(-70, -110, 140, 86, 18, { fill: x < 288 ? '#5673b4' : '#d9a441' }); rr(-78, -46, 156, 38, 12, { fill: x < 288 ? '#5673b4' : '#d9a441' }); line(-58, -8, -60, 18, { w: 7 }); line(58, -8, 60, 18, { w: 7 }); });
  chair(120); const h = perso('nino', { x: 120, y: 890, legs: 'sit', noshadow: true, face: fc([[0, 'sad'], [60.6, 'neutral'], [61.8, 'smile'], [62.75, 'joy']]), arms: ['knee2', 'ph'], look: T > 62.7 ? .8 : .4, lookY: T > 62.7 ? 0 : .6 }); phone(h[1][0], h[1][1] - 6);
  if (on) alpha(ramp(T, 58.85, 59.2), () => { chair(462); const g = perso('lila', { x: 462, y: 890, legs: 'sit', noshadow: true, face: fc([[0, 'sad'], [60.9, 'smile'], [62.75, 'proud']]), arms: ['ph', 'knee2'], look: T > 62.7 ? -.8 : -.4, lookY: T > 62.7 ? 0 : .6, blush: T > 62 }); phone(g[0][0], g[0][1] - 6, -.12); });
  // le même souvenir, au même moment
  pop(60.1, 99, 120, 440, () => { I.cloud(92, 80); at(-4, 26, canard, 0, .9); }); pop(60.35, 62.2, 456, 440, () => { I.cloud(92, 80); at(-4, 26, canard, 0, .9); }); if (T > 62.05) pop(62.3, 99, 456, 440, () => { I.cloud(92, 80); at(0, 6, () => head(0, 0, 44, 'joy', { hat: HATS.nino, seed: 4 })); });
}, () => { const k = T < 62.7 ? .12 : lerp(.12, .62, back(ramp(T, 62.7, 63.1))); if (T > 61.0) alpha(ramp(T, 61, 61.4), () => feu(288, 928, k, T > 62.8 ? 3 : 0)); burst(62.72, 288, 860, 90, '#e08a1e', 18); if (T < 61.3 || T > 99) pixel(288, 925, .6, { pose: 'sleep' }); else pixel(205, 945, .5, { pose: T > 62.7 ? 'sit' : 'sleep', look: 1, happy: true }); });
