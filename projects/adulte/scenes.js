/* « Pourquoi c'est horrible de devenir adulte en France ? » — v2 : zooms, plongées dans les têtes, objets qui jouent. */
'use strict';
const DUR = 77.09, B = i => i * 640;
const TITLE = { l1: 'Devenir adulte', l2: 'était une arnaque', out: 4.0 };
/* scènes extérieures reliées par panoramiques ; les scènes intérieures (2, 10b=22, 14, 19) s'ouvrent par zoom dans une fenêtre */
const CAM = [[0, 0], [2.6, B(1)], [6, B(3), .01], [12.2, B(4)], [17.88, B(5)], [18.98, B(6), .42], [19.95, B(7), .42], [22.1, B(8), .42], [23.18, B(9), .42], [24.22, B(10), .42], [26, B(11), .01], [36.6, B(12)], [41.6, B(13)], [50, B(15), .01], [57.55, B(16), .42], [58.62, B(17), .42], [60.75, B(18)], [66, B(20), .01], [71.95, B(21)]];
const PORTALS = [
  { a: 4.02, b: 5.1, dir: 1, inn: 2 }, { a: 9.72, b: 10.75, dir: -1, inn: 2 },
  { a: 24.86, b: 25.72, dir: 1, inn: 22, win: () => ({ x: 408, y: 385, w: 214, h: 380 }) }, { a: 26.72, b: 27.6, dir: -1, inn: 22 },
  { a: 47.05, b: 48.1, dir: 1, inn: 14 }, { a: 53.72, b: 54.75, dir: -1, inn: 14, win: () => ({ x: 152, y: 818 + osc(.4) * 2, r: 50 }) },
  { a: 64.05, b: 65.1, dir: 1, inn: 19 }, { a: 67.62, b: 68.62, dir: -1, inn: 19 }];
const INNER = [[5.1, 9.72, 2], [25.72, 26.72, 22], [48.1, 53.72, 14], [65.1, 67.62, 19]];
/* zooms / dézooms sur les temps forts */
const ZM = [[.62, 1.07, 200, 700], [1.9, 1.0, 288, 760], [3.05, 1.08, 320, 700], [3.9, 1, 320, 700, .15],
  [7.75, 1.08, 300, 780], [8.55, 1, 288, 600], [8.95, 1.1, 288, 470, .55], [9.45, 1, 288, 512, .3],
  [11.05, 1.12, 250, 720], [12.1, 1, 288, 720], [12.98, 1.09, 190, 760], [13.8, 1, 288, 720], [14.75, 1.08, 420, 760], [15.75, 1, 300, 760, .35], [16.12, 1.1, 300, 760, .35], [17.75, 1, 288, 760],
  [18.3, 1.1, 180, 800, .4], [18.9, 1, 288, 760, .45], [19.3, 1.07, 330, 760], [19.9, 1, 288, 760, .4], [21.75, 1.05, 300, 780], [22.1, 1, 288, 760, .4], [22.6, 1.12, 400, 760, .45], [23.15, 1, 288, 760, .4], 
  [28.3, 1.09, 240, 740], [29.3, 1, 288, 740], [30.35, 1.07, 250, 560], [33.5, 1.0, 288, 700, .5], [34.5, 1.13, 230, 740, .8], [35.65, 1, 288, 760], [36.05, 1.06, 400, 820, .45], [36.55, 1, 288, 760, .5],
  [37.45, 1.08, 290, 800], [38.4, 1, 288, 780], [39.6, 1.09, 400, 820], [40.4, 1.13, 200, 860, .55], [41.1, 1.03, 300, 780, .4], [41.55, 1, 288, 760, .5],
  [42.4, 1.05, 400, 700], [43.0, 1, 288, 600], [44.35, 1.11, 210, 820], [45.7, 1.12, 160, 740, .8], [46.9, 1, 160, 700, .15],
  [50.2, 1.07, 330, 640], [51.3, 1, 288, 700], [51.65, 1.09, 300, 420], [52.5, 1, 288, 700, .5], [53.0, 1.13, 440, 520, .45], [53.55, 1, 288, 600, .16],
  [55.0, 1.07, 200, 620], [55.75, 1, 250, 600, .4], [56.8, 1.13, 170, 810, .8], [57.5, 1, 288, 760, .4], [58.0, 1.09, 400, 810, .5], [58.6, 1, 288, 760, .42], [59.1, 1.07, 330, 640, .5], [59.95, 1.13, 190, 720, .7], [60.7, 1, 288, 760, .5],
  [61.5, 1.07, 440, 660], [62.7, 1, 288, 700], [63.15, 1.12, 160, 690, .6], [63.9, 1, 160, 690, .15],
  [65.75, 1.08, 210, 740], [66.5, 1.0, 288, 720, .5], [66.85, 1.12, 390, 700, .5], [67.4, 1, 288, 600, .2],
  [70.4, 1.07, 300, 620], [71.3, 1.12, 390, 770, .7], [71.95, 1, 288, 760, .5],
  [72.55, 1.08, 250, 700], [73.2, 1, 288, 700, .5], [73.95, 1.05, 400, 600, .5], [74.75, 1, 288, 700], [75.4, 1.04, 288, 600], [76.15, 1.13, 240, 740, .8]];
const HX = [[0, B(1) + 300], [6, B(3) + 230, .01], [12.2, B(4) + 190], [17.88, B(5) + 330], [18.98, B(6) + 200, .42], [19.95, B(7) + 190, .42], [22.1, B(8) + 190, .42], [23.18, B(9) + 200, .42], [24.22, B(10) + 170, .42], [26, B(11) + 190, .01], [36.6, B(12) + 135], [38.0, B(12) + 285, .4], [41.6, B(13) + 150], [50, B(15) + 300, .01], [57.55, B(16) + 170, .42], [58.62, B(17) + 185, .42], [60.75, B(18) + 150], [66, B(20) + 220, .01], [71.95, B(21) + 240]];
const HY = [[0, 915], [6, 875, .01], [12.2, 915, .3], [38.0, 868, .4], [41.55, 915, .25], [66, 872, .01], [71.95, 915, .3]];
const HS = [[0, .72], [13.0, 1, .5]];
const HIDE = [[17.98, 18.72], [49, 57.52]];
const FACE = [[0, 'smile'], [3.1, 'star'], [9, 'happy'], [10.75, 'smile'], [11.0, 'worry'], [11.4, 'angry'], [12.3, 'smile'], [13.0, 'happy'], [13.9, 'joy'], [14.8, 'star'], [15.9, 'neutral'], [16.15, 'shock'], [17.1, 'worry'], [17.6, 'shock'],
  [18.7, 'shock'], [19.1, 'tired'], [19.6, 'yawn'], [20.0, 'dead'], [21.0, 'sigh'], [21.6, 'worry'], [22.2, 'tired'], [22.6, 'shock'], [23.2, 'sigh'], [23.7, 'angry'], [24.3, 'tired'], [24.7, 'shock'], [27.6, 'star'], [28.3, 'joy'], [28.7, 'happy'], [29.4, 'neutral'], [30.4, 'shock'], [31.2, 'worry'], [32.1, 'shock'], [32.9, 'teeth'], [33.6, 'cry'], [34.7, 'dead'], [35.4, 'angry'], [35.85, 'roll'],
  [36.7, 'joy'], [37.4, 'star'], [38.7, 'smirk'], [39.4, 'worry'], [40.3, 'shock'], [41.1, 'cry'], [41.75, 'joy'], [42.4, 'star'], [43.1, 'shock'], [43.9, 'worry'], [44.4, 'smile'], [45.0, 'neutral'], [45.6, 'tired'], [46.4, 'dead'],
  [57.5, 'dead'], [58.1, 'roll'], [58.7, 'tired'], [59.4, 'sleep'], [60.0, 'proud'], [60.85, 'neutral'], [61.7, 'teeth'], [62.8, 'worry'], [68.6, 'tired'], [69.0, 'shock'], [69.6, 'smile'], [70.3, 'sad'], [71.2, 'proud'], [72.1, 'joy'], [73.2, 'worry'], [73.9, 'shock'], [74.9, 'smirk'], [76.15, 'proud'], [76.6, 'happy']];
FACES.teeth = ['dot', 'teeth', [-4, -5]];
const ARMS = [[0, 'down', 'down'], [3.1, 'down', 'chin'], [3.6, 'cheer', 'cheer'], [6, 'knee', 'knee'], [11.3, 'cross', 'cross'], [12.2, 'down', 'down'], [13.0, 'cheer', 'cheer'], [13.9, 'hips', 'fwd'], [14.8, 'cheer', 'cheer'], [16.12, 'head', 'head'], [17.1, 'shrug', 'chin'], [17.6, 'head', 'head'], [17.85, 'down', 'down'],
  [18.72, 'up', 'up'], [19.1, 'type', 'type'], [19.95, 'fwdL', 'fwd'], [20.3, 'pushL', 'push'], [22.15, 'down', 'fwd'], [22.6, 'head', 'fwd'], [23.25, 'hold', 'fwd'], [24.3, 'down', 'phone'], [24.7, 'head', 'phone'], [26, 'cheer', 'cheer'], [29.4, 'down', 'down'], [30.45, 'down', 'grab'], [31.2, 'head', 'grab'], [32.1, 'head', 'head'], [33.6, 'face', 'face'], [34.5, 'shrug', 'shrug'], [35.4, 'hips', 'hips'],
  [36.7, 'cheer', 'cheer'], [38.05, 'type', 'type'], [39.4, 'head', 'type'], [40.3, 'head', 'head'], [41.0, 'face', 'face'], [41.75, 'down', 'point'], [42.3, 'cheer', 'cheer'], [43.1, 'head', 'head'], [43.9, 'hips', 'fwd'], [45.0, 'hips', 'fwd'], [45.9, 'limp', 'cane'], [50, 'limp', 'limp'],
  [58.0, 'hips', 'chin'], [58.7, 'down', 'down'], [59.0, 'ears', 'ears'], [59.5, 'cross', 'cross'], [60.75, 'down', 'phone'], [62.6, 'maskL', 'phone'], [66, 'knee', 'knee'], [68.9, 'knee', 'chin'], [69.7, 'knee', 'fwd'], [71.0, 'knee', 'fwd'], [72.0, 'down', 'wave'], [72.6, 'hips', 'point'], [73.9, 'head', 'head'], [74.8, 'down', 'chin'], [76.1, 'hips', 'up']];
Object.assign(POSE, { grab: [96, -8], push: [88, 26], pushL: [-52, 34], fwdL: [-40, 40], cane: [54, 60], ears: [50, -52], maskL: [40, -10] });
const NIGHT = [[0, 0], [17.92, .95, .2], [18.2, 0, .3], [20.0, .85, .4], [26, 0, .01], [56.75, .95, .35], [57.5, 0, .3]];
const SHAKE = [[16.1, 11, .4], [30.5, 4, .2], [31.3, 4, .2], [32.15, 4, .2], [32.95, 4, .2], [40.42, 9, .35], [41.2, 5, .25], [43.2, 6, .3], [48.85, 6, .25], [50.15, 6, .25], [51.55, 5, .25], [53.45, 9, .3], [73.95, 5, .3]];

function pose(t, i, L = ARMS) {
  let k = 0; while (k + 1 < L.length && L[k + 1][0] <= t) k++;
  const g = n => n === 'wave' ? [70 + osc(2.2) * 14, -66] : n === 'dance' ? [66, (i ? 1 : -1) * Math.sin(T * 9) * 62 - 8] : POSE[n] || n; const b = g(L[k][1 + i]); if (!k) return b; const a = g(L[k - 1][1 + i]);
  const q = back(ramp(t, L[k][0], L[k][0] + .26)); return [lerp(a[0], b[0], q), lerp(a[1], b[1], q)];
}
const arms = L => [pose(T, 0, L), pose(T, 1, L)], fc = L => step(L, T)[1];
const pulse = (a, d = .3) => T > a && T < a + d ? Math.sin((T - a) / d * Math.PI) : 0;

function heroHat() {
  if (T < 13.0) return HATS.cap;
  if (T < 13.4) return () => alpha(1 - ramp(T, 13.1, 13.4), () => at(0, -(T - 13) * 260, HATS.cap, (T - 13) * 5));
  if (T > 44.95 && T < 49) return () => HATS.beard(io(ramp(T, 44.95, 46.6)));
  if (T > 58.95 && T < 61.0) return () => at(0, -60 * (1 - outc(ramp(T, 58.95, 59.2))), HATS.phones);
  if (T > 62.7 && T < 66) return () => at(lerp(-90, 0, outc(ramp(T, 62.7, 63.05))), lerp(60, 0, outc(ramp(T, 62.7, 63.05))), HATS.mask);
  if (T > 76.25) return () => at(0, 0, HATS.crown, 0, back(ramp(T, 76.25, 76.55)));
}
const seatAt = t => (t > 5 && t < 12.2) || (t > 38.15 && t < 41.5) || (t > 65.5 && t < 71.95);
const jig = (t0, t1, a = 26, fr = 2.4) => T > t0 && T < t1 ? Math.abs(Math.sin((T - t0) * fr * Math.PI)) * a : 0;
let HERO = [[0, 0], [0, 0]];
function hero() {
  if (T < 2.3) return; for (const [a, b] of HIDE) if (T > a && T < b) return;
  const x = kf(HX, T), v0 = (kf(HX, T + .02) - kf(HX, T - .02)) / .04, v = Math.abs(v0) > 9000 ? 0 : v0, sp = clamp(Math.abs(v) / 420), sit = seatAt(T), s = kf(HS, T, .5, back), y = kf(HY, T), push = T > 20.35 && T < 22.1;
  const f = step(FACE, T), fq = ramp(T, f[0], f[0] + .16);
  const hop = sp > .1 ? 0 : jig(3.5, 3.92, 24) + jig(13.05, 13.85) + jig(14.8, 15.64, 18) + jig(27.7, 29.3, 34) + jig(42.3, 42.95, 18) + jig(36.95, 37.75, 18) + jig(76.2, 77, 20) + pulse(16.1) * 50 + pulse(43.15) * 24;
  const sad = (T > 20 && T < 24.8) || (T > 45.6 && T < 49) || (T > 57.5 && T < 58.7);
  const old = T > 45 && T < 49 ? io(ramp(T, 45, 46.4)) : 0;
  HERO = fig({ mark: true, x, y, s, face: f[1], arms: [pose(T, 0), pose(T, 1)], walk: sit ? 0 : push ? .55 : sp, phase: push ? T * 9 : x * .026, dir: Math.sign(v) || 1, vx: clamp(v / 900, -1.3, 1.3), legs: sit ? 'sit' : 'stand', shY: 915, noshadow: T > 38.1 && T < 41.6,
    lean: clamp(v / 900, -1, 1) * .4 + (sad ? .24 : 0) + old * .22, look: sp > .2 ? .8 : kf(LK, T, .2), lookY: kf(LKY, T, .2), hop, sy: 1 - Math.sin(fq * Math.PI) * .05, sx: 1 + Math.sin(fq * Math.PI) * .045,
    hat: heroHat(), seed: 4, sweat: (T > 30.4 && T < 33.6) || (T > 61.6 && T < 62.7) || push, talk: (T > 72.2 && T < 73.1) || (T > 70.3 && T < 71.0), tie: (T > 13.95 && T < 29.3) || T > 76.2, tilt: sad ? .08 : osc(.3) * .03 });
  for (const [t] of CAM) if (T > t && T < t + .8 && t > 11) dust(x - 30, 912, t + .12);
}
const LK = [[0, 0], [2.9, .3], [6, .9], [13.9, .7], [17.1, .8], [19.1, .7], [22.2, .9], [23.3, .7], [24.3, .9], [26, 0], [29.5, .8], [34.6, 0], [35.7, 1], [36.7, .9], [38.1, 0], [39.6, .9], [40.4, -.8], [41.7, .9], [45.6, .3], [50, .9], [57.6, .9], [58.7, .8], [59.4, 0], [60.9, .9], [62.7, 0], [66, .9], [68.8, 0], [69.6, .9], [72, 0], [73.2, .5], [74.8, 0]];
const LKY = [[0, -.4], [3, -.9], [6, -.7], [12, 0], [24.3, -.5], [26, -.4], [29.5, -.6], [34.6, 0], [41.7, -.5], [45, 0], [69, -.4], [69.7, 0], [72.7, -.3], [74.8, 0]];
const SC = []; const scene = (i, back, front, inner) => SC[i] = { back, front, inner };

/* 0 — accroche */
scene(0, () => {
  const spots = [[.12, 100, 372, () => at(0, -2, I.house, 0, .62)], [.42, 205, 338, () => at(0, 0, I.bill, -.1, .68)], [.75, 318, 372, () => at(0, 0, I.ex, 0, .62)], [1.1, 424, 336, () => at(0, 0, I.doc, 0, .55)], [1.45, 505, 408, () => I.clock(1 + T, 4 + T * 9, 24)], [1.75, 110, 462, () => at(0, 0, I.pump, 0, .56)], [2.0, 392, 446, () => at(0, 0, I.lock, 0, .56)]];
  for (const [t0, x, y, fn] of spots) { const k = outc(ramp(T, t0, t0 + .35)); if (T > t0) pop(t0, 9, lerp(330, x, k), lerp(740, y, k), () => I.mini(fn)); }
  fig({ x: 188, face: T < .6 ? 'worry' : T < 1.15 ? 'angry' : 'shock', arms: ['head', 'head'], tie: true, sweat: true, look: .3, lean: osc(3) * .04, seed: 4, hop: pulse(.68, .28) * 22 });
  const h = papier(398, 915, 1.05, { hop: Math.abs(Math.sin(T * 8)) * 12, arms: [[-78, -84], [64, -62 + osc(2) * 10]] })[0];
  at(h[0] - 6, h[1] - 4, () => { P('M4 -12L-44 -34L-44 32L4 12Z', { fill: '#dc4a42' }); ell(-45, -1, 9, 35, { fill: '#f7f3ea' }); rr(2, -11, 18, 22, 4, { fill: '#4b5163' }); }, .1 + osc(3) * .04);
  for (let i = 0; i < 3; i++) { const q = (T * 1.8 + i / 3) % 1; P(`M${f1(272 - q * 34)} ${f1(764 - q * 8)}Q${f1(258 - q * 38)} 806 ${f1(270 - q * 34)} ${f1(846 + q * 8)}`, { stroke: RED, w: 5, a: (1 - q) * .6 }); }
  pop(1.98, 9, 492, 880, () => at(0, 0, I.flag, 0, .95)); burst(2.0, 518, 862, 56);
});
/* 1 — l'enfant ; on plonge dans sa tête */
const teddy = () => { circ(0, 0, 24, { fill: '#c98f57' }); circ(0, 4, 13, { fill: '#e3bd8b', w: 3 }); circ(-15, -49, 7, { fill: '#c98f57', w: 3.6 }); circ(15, -49, 7, { fill: '#c98f57', w: 3.6 }); circ(0, -34, 18, { fill: '#c98f57' }); ell(-6, -37, 2.5, 3.5, { fill: INK, stroke: null }); ell(6, -37, 2.5, 3.5, { fill: INK, stroke: null }); P('M-5 -28Q0 -24 5 -28', { w: 3 }); P('M-23 -2Q-36 8 -30 18M23 -2Q36 8 30 18M-12 22Q-20 34 -28 32M12 22Q20 34 28 32', { w: 5 }); };
scene(1, () => {
  at(440, 880 - pulse(3.55, .3) * 26, teddy, osc(.8) * .06);
  // jouets
  at(110, 905, () => { for (const [x, y, k] of [[-30, -18, '#dc4a42'], [12, -18, '#4f97dd'], [-9, -55, '#f3c33c']]) { rr(x - 18, y - 18, 36, 36, 3, { fill: k }); } });
}, () => { if (T < 5.2) sketch(3.12, .62, () => at(300, 738, HATS.crown, 0, .85), {}); });
/* 2 — INTÉRIEUR : le rêve d'adulte */
scene(2, () => {
  hang(5.95, 7.2, 288, 350, I.disco, { w: 3, h: 36, s: 1.2 });
  if (T > 6.1 && T < 7.4) for (let i = 0; i < 4; i++) { const a = T * 1.6 + i * 1.57; alpha(.28 * (1 - ramp(T, 7.1, 7.4)), () => { c.fillStyle = ['#ff8fa8', '#8fc7ff', '#ffe07a', '#a9e6a0'][i]; c.beginPath(); c.moveTo(288, 355); c.lineTo(288 + Math.cos(a) * 520 - 60, 950); c.lineTo(288 + Math.cos(a) * 520 + 60, 950); c.fill(); }); }
  confetti(5.2, 9.6, 288, 60, 560, 760, 40);
  const cx = lerp(820, 412, outc(ramp(T, 7.28, 7.75))), jump = jig(5.4, 7.3, 26, 2.4) + jig(8.7, 9.6, 18);
  const h = fig({ x: 230, s: .9, face: fc([[0, 'happy'], [7.35, 'star'], [8.5, 'joy'], [9.1, 'happy']]), arms: arms([[0, 'hips', 'up'], [6.0, 'dance', 'dance'], [7.3, 'cheer', 'fwd'], [8.5, 'hips', 'up'], [9.0, 'hips', 'wave']]), tie: true, hop: jump, seed: 4, tilt: osc(1.2) * .06, hat: () => { HATS.crown(); if (T > 5.5) at(0, -120 * (1 - outc(ramp(T, 5.5, 5.8))), HATS.shades); } });
  if (T > 7.25) at(cx, 912, () => I.cart(() => { const it = [[-44, -92, I.gift, 1, 0], [10, -100, I.ice, 1, .2], [50, -96, () => I.ball('#4f97dd'), .8, .1], [-16, -128, I.pad, .9, -.2], [34, -150, teddy, .8, .2], [-54, -140, I.ice, .8, -.3]]; it.forEach(([x, y, f, s, r], i) => { const q = ramp(T, 7.55 + i * .1, 7.8 + i * .1); if (q > 0) at(x, lerp(-520, y, q * q), f, r, s); }); }), cx > 420 ? -.05 : 0);
  if (T > 7.4 && T < 8.6) for (let i = 0; i < 10; i++) { const q = (T - 7.4 - i * .09); if (q > 0) at(40 + rnd(i) * 500, 200 + q * 520, () => alpha(clamp((8.6 - T) * 5), () => at(0, 0, I.bill, Math.sin(q * 5 + i) * .6, .75))); }
  hang(8.5, 99, 250, 400, () => I.clock((T - 8.5) * 4.2, (T - 8.5) * 38, 78), { w: 44, h: 72 });
  pop(9.0, 99, 470, 350, () => at(0, 0, I.moon, 0, 1.35)); for (const [a, b, d] of [[9.1, 530, 290], [9.2, 405, 290], [9.3, 520, 440]]) pop(a, 99, b, d, () => star(0, 0, 13));
}, null, true);
/* 3 — l'impatience */
scene(3, () => {
  at(230, 882, () => I.bench(260));
  at(440, 470, () => { I.cal('', 0); rr(-40, -14, 80, 56, 5, { fill: '#fdfcf8', w: 3 }); txt(String(8 + Math.floor(Math.max(0, (T - 10.8) * 7.5))), 0, 16, 46); }, osc(5) * .03, 1.7);
  for (let i = 0; i < 14; i++) { const t0 = 10.75 + i * .1, q = T - t0; if (q > 0 && q < .9) alpha(1 - q / .9, () => at(430 + (rnd(i) - .75) * 360 * q, 480 + 300 * q * q - 130 * q, () => { rr(-30, -26, 60, 52, 3, { fill: '#fdfcf8', w: 4 }); P('M-18 -8Q-8 -14 2 -8T18 -8M-18 6Q-8 0 2 6T14 6', { stroke: '#b9b1a1', w: 3 }); }, q * (rnd(i + 5) - .5) * 9)); }
  // tapote du pied
  if (T > 11.2) for (let i = 0; i < 3; i++) { const q = (T * 5 + i / 3) % 1; line(262 + i * 9 + q * 8, 908 - i * 4, 272 + i * 9 + q * 10, 900 - i * 5, { w: 3, a: 1 - q }); }
});
/* 4 — tu grandis → la liberté → l'impôt */
scene(4, () => {
  const ruler = () => at(80, 0, () => { line(0, 912, 0, 640, { stroke: '#6b4a2c', w: 6 }); for (let i = 0; i < 6; i++) line(0, 890 - i * 48, i % 2 ? 14 : 22, 890 - i * 48, { stroke: '#6b4a2c', w: 4 }); });
  if (T < 15.4) alpha(1 - ramp(T, 15.1, 15.4), () => { sketch(12.42, .42, ruler, { from: 'b' }); const h = lerp(745, 628, back(ramp(T, 13, 13.5))); if (T > 12.85) line(68, h, 122, h, { stroke: RED, w: 6 }); });
  burst(13.05, 190, 760, 130, '#e9a22e', 20, .6);
  sketch(13.95, .62, () => at(420, 915, () => { P('M-62 -2L-62 -236L62 -238L62 -2', { fill: '#fff3b4', w: 7 }); }), {});
  if (T > 14.57) {
    const o = io(ramp(T, 14.62, 14.95)); alpha(.6 * o * (1 - ramp(T, 16, 16.2) * .7), () => { c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(420, 790, 20, 420, 790, 260); g.addColorStop(0, '#ffe680'); g.addColorStop(1, 'rgba(255,230,128,0)'); c.fillStyle = g; c.fillRect(150, 520, 540, 540); });
    if (T < 16) for (let i = 0; i < 10; i++) { const a = -Math.PI + i / 9 * Math.PI, r = 150 + osc(1.5, i * .3) * 8; line(420 + Math.cos(a) * r * .8, 760 + Math.sin(a) * r, 420 + Math.cos(a) * (r + 26) * .8, 760 + Math.sin(a) * (r + 26), { stroke: '#e9a22e', w: 5, a: o }); }
    // la liberté : des oiseaux s'envolent de la porte
    for (let i = 0; i < 6; i++) { const q = (T - 14.8 - i * .1) / 1.1; if (q > 0 && q < 1.1) at(420 - q * (90 + i * 62), 780 - q * (330 + (i % 3) * 70), () => I.bird(i), -.2, .4 + q * .7); }
    if (T > 15.55 && T < 15.95) for (let i = 0; i < 5; i++) line(330 + i * 38, 560 - rnd(i) * 80, 330 + i * 38, 640 - rnd(i) * 60, { w: 3, a: .5 });
    at(420, 915, () => { const w = lerp(120, 34, o), sk2 = 14 * o; P(`M61 -237L${f1(61 - w)} ${f1(-237 - sk2)}L${f1(61 - w)} ${f1(sk2)}L61 -2Z`, { fill: '#5f8fbe', w: 6 }); circ(61 - w + 10, -112, 5, { fill: '#f7cf3e', w: 3 }); });
  }
  if (T > 15.8) {
    const q = ramp(T, 15.86, 16.1), y = lerp(-60, 915, q * q), sq = 1 - pulse(16.1) * .2 + pulse(16.4, .2) * .06, grow = 1.32 + .16 * back(ramp(T, 17.42, 17.7));
    at(405, y, () => papier(0, 0, grow, { arms: T > 16.6 ? [[-92, -76 + osc(2) * 5], [66, -110]] : [[-60, -130], [60, -130]], hop: T > 17.4 ? Math.abs(Math.sin(T * 9)) * 10 : 0 }), 0, 2 - sq, sq); burst(16.1, 405, 915, 110, INK, 18, .5); dust(340, 912, 16.1); dust(470, 912, 16.1, 1);
    // il déroule un formulaire interminable au-dessus du héros
    if (T > 16.6) { const k = outc(ramp(T, 16.62, 17.45)), x0 = 285, L = 285 * k, wv = i => Math.sin(i * .9 + T * 4) * 7; let up = '', dn = ''; for (let i = 0; i <= 12; i++) { const x = x0 + 60 - L * i / 12, y2 = 400 + wv(i); up += (i ? 'L' : 'M') + f1(x) + ' ' + f1(y2); dn = 'L' + f1(x) + ' ' + f1(y2 + 112) + dn; } P(up + dn + 'Z', { fill: '#fdfcf8', w: 5 }); for (let r = 0; r < 4; r++) { let d = ''; for (let i = 1; i < 12; i++) d += (i > 1 ? 'L' : 'M') + f1(x0 + 60 - L * i / 12) + ' ' + f1(400 + wv(i) + 22 + r * 23); P(d, { stroke: r ? '#a9a498' : '#c93040', w: 3.6, dash: r ? [26, 9, 40, 9] : [60, 12] }); }
      at(x0 + 60, 456, () => { rr(-17, -66, 34, 132, 16, { fill: '#f1e6c9', w: 5 }); P('M-6 -54Q8 -46 0 -38', { w: 3 }); }); P(`M345 520Q352 660 ${f1(405 - 92 * grow)} ${f1(915 - 76 * grow)}`, { w: 4.6 });
      for (let i = 0; i < 4; i++) pop(17.0 + i * .13, 99, 298 - i * 66, 472, () => at(0, 0, [I.bill, I.q, I.coin, I.ex][i], 0, i === 0 ? .55 : .62)); }
  }
});
/* 5 — réveil */
const bed = (bump, st = [[230, 850], [290, 865], [350, 845], [400, 870]]) => { at(260, 915, () => P(bump, { fill: '#5673b4' })); for (const [x, y] of st) star(x, y, 7, { stroke: null }); };
const bedFrame = x => at(x, 915, () => { line(-190, -2, -190, -160, { stroke: '#6b4a2c', w: 10 }); line(190, -2, 190, -84, { stroke: '#6b4a2c', w: 10 }); rr(-186, -62, 372, 44, 8, { fill: '#e6e3dc' }); rr(-178, -96, 96, 38, 12, { fill: '#fbfaf6' }); });
scene(5, () => {
  bedFrame(260); const inBed = T < 18.72, wake = T > 18.3;
  if (inBed) { const j = wake ? Math.sin(T * 70) * 3 : 0; at(140 + j, 822 - (wake ? 26 + pulse(18.3, .25) * 40 : osc(.8) * 2), () => head(0, 0, 50, wake ? 'shock' : 'sleep', { tilt: wake ? 0 : -.25 })); }
  bed(!inBed ? 'M-60 -20L-52 -66Q30 -78 100 -62Q160 -70 186 -56L186 -18Z' : `M-96 -20Q-104 ${f1(-112 - pulse(18.3, .3) * 40)} -40 -106Q60 -96 130 -100Q188 -100 187 -60L186 -18Z`, inBed ? undefined : []);
  at(512, 838, () => I.table(84, 76)); const ring = T > 18.28 && T < 19.0;
  at(512 + (ring ? Math.sin(T * 80) * 5 : 0), 792 - (ring ? Math.abs(Math.sin(T * 22)) * 16 : 0), () => { circ(-20, -34, 11, { fill: RED }); circ(20, -34, 11, { fill: RED }); I.clock(3.6, 0, 34); line(-18, 32, -24, 40); line(18, 32, 24, 40); if (ring) { ell(-9, -4, 4, 6, { fill: INK, stroke: null }); ell(9, -4, 4, 6, { fill: INK, stroke: null }); ell(0, 14, 9, 8, { fill: '#3b0f12', w: 3 }); } }, ring ? Math.sin(T * 60) * .14 : 0, ring ? 1.15 : 1);
  if (ring) for (let i = 0; i < 3; i++) { const q = (T * 3 + i / 3) % 1; for (const s of [-1, 1]) P(`M${f1(512 + s * (50 + q * 24))} ${f1(740 - q * 10)}Q${f1(512 + s * (64 + q * 26))} 775 ${f1(512 + s * (54 + q * 24))} ${f1(808 + q * 8)}`, { stroke: RED, w: 5, a: 1 - q }); }
  if (T < 18.3) for (let i = 0; i < 3; i++) { const q = (T * .8 + i / 3) % 1; txt('z', 205 + q * 50, 760 - q * 80, 22 + q * 20, '#e8e6ff', {}); }
  if (T > 18.3) at(120, lerp(620, 430, outc(ramp(T, 18.3, 18.75))), () => I.sun(38));
});
/* 6 — bureau */
scene(6, () => { at(300, 250, I.lamp); }, () => {
  at(330, 800, () => I.table(330, 112));
  at(290, 794, () => { P('M-46 0L-34 -62L44 -62L36 0Z', { fill: '#5a6170' }); circ(4, -32, 6, { fill: '#cfd6df', stroke: null }); rr(-56, -6, 100, 9, 3, { fill: '#8b93a3', w: 3.6 }); });
  for (let i = 0; i < 13; i++) { const t0 = 19.12 + i * .055; if (T > t0) { const y = lerp(200, 790 - i * 19, outc(ramp(T, t0, t0 + .16))); rr(392 + (rnd(i) - .5) * 14 + (T > 19.8 ? (i * i) * .14 * Math.sin(T * 5) : 0), y - 16, 84, 17, 3, { fill: ['#fdfcf8', '#f1e6c9', '#e8eef5'][i % 3], w: 3.8 }); } }
  // la main dépose encore du travail
});
/* 7 — courses : le caddie-montagne */
scene(7, () => { at(500, 915, () => { rr(-60, -232, 120, 232, 3, { fill: '#a5683a', w: 7 }); rr(-42, -212, 84, 86, 2, { fill: '#b67a48', w: 4 }); rr(-42, -108, 84, 86, 2, { fill: '#b67a48', w: 4 }); circ(-44, -112, 6, { fill: '#f7cf3e', w: 3 }); }); }, () => {
  if (T > 20.1) { const j = Math.abs(Math.sin(T * 9)) * 3; at(Math.min(kf(HX, T) - B(7), 190) + 190 + lerp(300, 0, outc(ramp(T, 20.1, 20.5))), 912 - j, () => I.cart(() => { const F = [I.bread, I.milk, I.carrot, I.apple, I.milk, I.bread, I.apple, I.carrot, I.apple, I.bread, I.milk, I.apple]; F.forEach((f, i) => { const row = i / 4 | 0, x = -48 + (i % 4) * 34 + row * 9, y = -96 - row * 42, t0 = 20.55 + i * .1, q = ramp(T, t0, t0 + .22); if (q > 0) at(x, lerp(-560, y, q * q), f, (rnd(i) - .5) * 1.1, 1.05); }); }), Math.sin(T * 9) * .012); }
});
/* 8 — cuisine en feu */
scene(8, () => {
  // casseroles au mur
  line(290, 400, 545, 400, { stroke: '#8a5a33', w: 7 }); ['#cfd6df', '#d3382f', '#f0b73a', '#5aa9dd'].forEach((k, i) => at(322 + i * 64, 402, () => { line(0, 0, 0, 42, { w: 4 }); circ(0, 62, 20, { fill: k }); }, osc(1, i * .2) * (.08 + (T > 22.6 ? .1 : 0))));
  at(420, 915, () => { rr(-88, -128, 176, 128, 4, { fill: '#f3eee2', w: 5.5 }); rr(-70, -92, 140, 74, 4, { fill: '#5d6573' }); rr(-54, -78, 108, 46, 3, { fill: T > 22.5 ? '#f0a23c' : '#8f96a3', w: 3.6 }); for (const x of [-56, -28, 0, 28, 56]) circ(x, -110, 7, { fill: INK, stroke: null }); });
  at(405, 772, () => { P('M-46 -22L46 -22Q42 12 26 14L-26 14Q-42 12 -46 -22Z', { fill: '#5a6170' }); rr(-112, -20, 68, 11, 5, { fill: '#8a5a33', w: 4 }); }, osc(3) * .07);
  if (T > 22.45) { const g = 1 + pulse(22.5, .4) * .8; for (let i = 0; i < 5; i++) { const h = (58 + Math.sin(T * 14 + i * 2) * 16) * g; P(`M${365 + i * 19} 752Q${356 + i * 19} ${f1(752 - h * .5)} ${366 + i * 19} ${f1(752 - h)}Q${384 + i * 19} ${f1(752 - h * .4)} ${379 + i * 19} 752Z`, { fill: i % 2 ? '#f6b13a' : '#e8622d', w: 3.8 }); } for (let i = 0; i < 6; i++) { const q = (T * .9 + i / 6) % 1; ell(405 + Math.sin(q * 5 + i) * 20, 700 - q * 330, 18 + q * 40, 16 + q * 30, { fill: '#6b6660', stroke: null, a: (1 - q) * .42 }); } }
});
/* 9 — le tas de linge vivant */
scene(9, () => {
  const cols = ['#5f8fbe', '#d8666a', '#f0c25a', '#7fb87a', '#b283c4', '#e6e3dc', '#e8912d'];
  const br = Math.sin(T * 7) * 3; for (let i = 0; i < 15; i++) { const row = i < 6 ? 0 : i < 11 ? 1 : i < 14 ? 2 : 3, n = [0, 6, 11, 14][row], x = 415 + (i - n - [2.5, 2, 1, 0][row]) * 46, y = 892 - row * (36 + br * .6), q = back(ramp(T, 23.1 + i * .03, 23.32 + i * .03)); if (q > 0) at(x, y, () => { P('M-32 16Q-40 -8 -18 -20Q-2 -12 12 -22Q38 -12 33 16Q0 24 -32 16Z', { fill: cols[i % 7] }); P('M-14 2Q-4 -4 6 4', { w: 3 }); }, (rnd(i) - .5) * .5, q * 1.15); }
  if (T > 23.55) at(415, 836 + br, () => { for (const q of [-26, 26]) { ell(q, 0, 13, 15 * back(ramp(T, 23.55, 23.75)), { fill: '#ffffff' }); ell(q - 5, 2, 5, 6, { fill: INK, stroke: null }); line(q * 1.8, -26, q * .5, -17, { w: 5 }); } P('M-32 26Q0 36 32 25Q24 52 0 52Q-24 52 -32 26Z', { fill: '#3b0f12' }); });
}, () => { if (T > 23.1 && T < 24.24) { const h = HERO[1]; at(h[0] - B(9), h[1], () => { line(-14, -66, 26, 92, { stroke: '#8a5a33', w: 7 }); P('M14 84L42 78L62 118L10 126Z', { fill: '#e6b354' }); P('M24 92L26 118M36 90L44 116', { w: 3 }); }, osc(2.5) * .16); } });
/* 10 — le téléphone ; on plonge dedans */
const bub = (x, y, w, blue, n = 2) => { rr(x - w / 2, y - 27, w, 54, 18, { fill: blue ? '#a9d5f2' : '#fffefb', w: 5, seed: 5 }); for (let i = 0; i < n; i++) line(x - w / 2 + 22, y - 9 + i * 16, x + w / 2 - 22 - (i === n - 1 ? 34 : 0), y - 9 + i * 16, { stroke: '#7d8ea3', w: 3.6 }); };
scene(10, () => { const k = back(ramp(T, 24.25, 24.6)); at(408, 385, () => { rr(-122, -222, 244, 444, 28, { fill: '#3a3f4c', w: 7 }); rr(-107, -190, 214, 380, 8, { fill: '#ecdcd3', w: 3.4 }); rr(-28, -210, 56, 9, 4, { fill: '#6b7282', stroke: null }); if (T < 24.62) { bub(-26, -120, 120, true); bub(30, -50, 120, false); } }, osc(2.2) * .03 * (T < 24.86 ? 1 - ramp(T, 24.5, 24.62) : 0), k); }, () => { const h = HERO[1]; if (T > 24.2 && T < 26) at(h[0] - B(10), h[1] - 6, () => I.phone(26, 42), .12); });
/* 22 — INTÉRIEUR du téléphone : il repousse le mur de messages */
scene(22, () => {
  const p = Math.sin((T - 25.4) * 9) * 9, back2 = -34 * io(ramp(T, 25.9, 26.6)), wx = 400 + p + back2;
  for (let r = 0; r < 9; r++) { const t0 = 24.9 + r * .07, q = ramp(T, t0, t0 + .25); if (q > 0) { const y = 892 - r * 60, w = 150 + rnd(r) * 90; bub(wx + 20 + w / 2 - 90 + (rnd(r + 3) - .5) * 30, lerp(-60, y, q * q), w, r % 2 === 0); } }
  for (let r = 0; r < 5; r++) { const t0 = 25.3 + r * .16; pop(t0, 99, 110 + (r % 2) * 60, 210 + r * 62, () => bub(0, 0, 130 + rnd(r + 9) * 40, r % 2 === 1)); }
  fig({ x: 235 + p + back2, face: fc([[0, 'teeth'], [26.0, 'mad'], [26.5, 'dead']]), arms: [[-58, 6], [82, -4]], lean: .55, walk: .6, phase: T * 11, sweat: true, tie: true, seed: 4 }); dust(200 + back2, 912, 25.5); dust(200 + back2, 912, 26.0);
  // trois semaines, trois calendriers barrés
  for (let i = 0; i < 3; i++) pop(26.05 + i * .13, 99, 150 + i * 130, 150, () => { I.cal('', 0); I.chk(); }, { r: (i - 1) * .08, s: 1.15 });
}, null, true);
/* 11 — salaire → les objets-ogres suspendus */
const eat = (t0, x, y, sx, sy, n) => { for (let i = 0; i < n; i++) { const q = ramp(T, t0 + i * .08, t0 + .5 + i * .08); if (q > 0 && q < 1) at(lerp(sx, x, io(q)), lerp(sy, y, io(q)) - Math.sin(q * Math.PI) * 60, I.bill, q * 7, 1 - q * .6); } };
scene(11, () => {
  const spent = [[30.55, 3], [31.35, 5], [32.2, 7], [33.0, 8], [33.75, 10]]; let left = 10; for (const [t, n] of spent) if (T > t) left = 10 - n; const cx = 372;
  for (let i = 0; i < left; i++) { const t0 = 27.3 + i * .07, y = lerp(-60, 893 - i * 19, outc(ramp(T, t0, t0 + .26))); if (T > t0) at(cx + (rnd(i) - .5) * 12, y, () => { P('M-52 8L-46 -10L58 -10L52 8Z', { fill: '#9fce8f', w: 4 }); P('M-52 8L52 8L52 14L-52 14Z', { fill: '#7fb372', w: 3.6 }); ell(3, -1, 13, 5.5, { fill: '#d4ebc7', w: 2.8 }); }); }
  if (T < 29.8) { for (let i = 0; i < 16; i++) { const q = T - 27.3 - i * .09; if (q > 0) at(30 + rnd(i) * 520, 120 + q * (300 + rnd(i + 2) * 120), () => alpha(clamp((29.7 - T) * 4) * clamp((900 - 120 - q * 380) / 60), () => at(0, 0, I.bill, Math.sin(q * 5 + i) * .7, .85))); } burst(28.35, 190, 700, 100, '#e9a22e', 18); confetti(28.3, 29.3, 288, 100, 540, 620, 30); }
  const bite = t => 1 + pulse(t + .4, .25) * .18, arm2 = (y, w) => { P(`M${-w} ${y}Q${-w - 26} ${y + 34} ${-w - 8} ${y + 56 + osc(3) * 6}M${w} ${y}Q${w + 26} ${y + 34} ${w + 8} ${y + 56 - osc(3) * 6}`); };
  const E = [
    [30.4, 96, 365, () => { arm2(8, 44); P('M20 -44L20 -72L38 -72L38 -30', { fill: '#b9573f' }); rr(-46, -18, 92, 78, 3, { fill: '#f3e3bd' }); P('M-62 -14L0 -70L62 -14Z', { fill: '#c0453b' }); eyes(0, 14, 20); }],
    [31.15, 230, 335, () => { arm2(4, 26); P('M-12 -48L12 -48M-10 -58L10 -58', { w: 6 }); circ(0, 0, 46, { fill: '#ffe36b' }); eyes(0, -4, 17); for (let i = 0; i < 7; i++) { const a = i / 6 * Math.PI; line(Math.cos(a) * 56, 10 + Math.sin(a) * 50, Math.cos(a) * 70, 10 + Math.sin(a) * 64, { stroke: '#e9a22e', w: 4.4 }); } }],
    [32.05, 368, 372, () => { arm2(4, 30); at(0, 0, () => { P('M0 -58Q26 -38 50 -42Q54 34 0 62Q-54 34 -50 -42Q-26 -38 0 -58Z', { fill: '#7fa6cf' }); }); eyes(0, -8, 18); }],
    [32.85, 496, 335, () => { arm2(6, 52); P('M-16 -38L0 -58L18 -40', { w: 4 }); rr(-56, -40, 112, 82, 10, { fill: '#474c58' }); rr(-46, -31, 92, 64, 5, { fill: '#d8eaf6', w: 3 }); eyes(0, -8, 18); }]];
  for (const [t0, x, y, fn] of E) { hang(t0, 35.45, x, y, () => at(0, 0, fn, 0, bite(t0)), { h: 40 }); eat(t0 + .12, x, y + 20, cx, 800, t0 < 31 ? 4 : 3); burst(t0 + .52, x, y, 78, RED); }
  if (T > 33.5 && T < 35.8) [[33.55, 62, 505, I.wifi], [33.67, 168, 480, I.pump], [33.79, 300, 508, I.wrench], [33.91, 432, 482, I.key], [34.03, 530, 505, I.phone]].forEach(([t0, x, y, f], i) => { pop(t0, 35.45, x, y, () => at(0, 0, f, 0, .7)); eat(t0, x, y, cx, 860, 1); });
  if (T > 33.9 && T < 35.75) { const q = T - 33.9; at(cx + Math.sin(q * 5) * 34, 830 - q * 24 + Math.cos(q * 9) * 12, () => { ell(-8, -7, 9, 5, { fill: '#fff', w: 2.6 }); ell(8, -7, 9, 5, { fill: '#fff', w: 2.6 }); circ(0, 0, 6, { fill: INK, stroke: null }); }, Math.sin(T * 40) * .2); ell(cx, 906, 60, 9, { dash: [9, 9], w: 3, stroke: '#7d6a4c' }); }
  // l'enfant qu'il était, insouciant, traverse avec son ballon
  if (T > 35.55) { const x = lerp(700, 410, outc(ramp(T, 35.6, 36.05))), run = 1 - ramp(T, 35.9, 36.05); const h = fig({ x, s: .64, face: 'happy', hat: HATS.cap, arms: ['down', 'up'], seed: 6, walk: run, phase: x * .05, dir: -1, hop: jig(36.1, 37, 20, 2.6) }); at(h[1][0], h[1][1] - 112, () => I.ball('#e0534a'), osc(.6) * .1); }
});
/* 12 — la voiture se fait dépouiller */
const G = () => [38.8, 39.6, 40.42, 41.2].filter(t => T > t).length;
function car() { at(290, 915, () => { at(0, G() > 2 ? 14 : 0, () => { P('M-150 -36L-150 -72Q-148 -88 -122 -92L-82 -98L-46 -150Q-42 -156 -32 -156L58 -156Q68 -156 74 -148L104 -98Q148 -94 150 -74L150 -36Z', { fill: '#dc4a42', w: 6 }); if (T < 38.1) { P('M-66 -100L-34 -143L4 -143L4 -100Z', { fill: '#cfe6f2' }); P('M18 -100L18 -143L54 -143L84 -100Z', { fill: '#cfe6f2' }); } }, G() > 2 ? -.07 : 0); }); }
function carFront() { at(290, 915, () => { const g = G(); at(0, g > 2 ? 14 : 0, () => { P('M-150 -36L-150 -72Q-148 -88 -122 -92L-82 -98L104 -98Q148 -94 150 -74L150 -36Z', { fill: '#dc4a42', w: 6 }); P('M-136 -78Q-100 -88 -40 -88', { stroke: '#f08d84', w: 5 }); line(12, -96, 12, -40, { w: 4 }); line(24, -80, 42, -80, { w: 5 }); circ(-138, -70, 8, { fill: '#ffe36b', w: 3.6 }); if (g > 2) P('M-110 -84l12 10l-6 10l14 12', { w: 3.4 }); }, g > 2 ? -.07 : 0);
  const wh = r => { circ(0, 0, 30, { fill: '#474c58', w: 6 }); circ(0, 0, 13, { fill: '#cfd6df', w: 4 }); at(0, 0, () => { line(0, -12, 0, 12, { w: 3 }); line(-12, 0, 12, 0, { w: 3 }); }, r); };
  at(92, -26, () => wh(0)); if (g < 3) at(-88, -26, () => wh(0)); else { const q = T - 40.42, x = -88 - Math.min(q, .8) * 150; at(x, -28 - Math.abs(Math.sin(Math.min(q, .9) * 7)) * 34 * Math.max(0, 1 - q), () => wh(-q * 6)); }
  if (g > 3) at(92, -26, () => { const k = back(ramp(T, 41.2, 41.4)); at(0, 0, () => { P('M-38 -14L38 -14L38 14L-38 14Z', { fill: '#f7cf3e' }); circ(0, 0, 15, { fill: '#f7cf3e' }); circ(0, 0, 5, { fill: INK, stroke: null }); }, .5, k); }); }); }
scene(12, () => {
  if (T < 37.72) { sketch(36.82, .85, () => { car(); carFront(); }, { from: 'b' }); } else if (T < 38.05) car(); else at(290, 915, () => P(`M-66 ${-96 + (G() > 2 ? 14 : 0)}L-36 -190`, { w: 6 }));
  burst(37.75, 290, 820, 180, '#e9a22e', 20);
  if (T > 38.7) { const op = back(ramp(T, 38.8, 39.1)); at(345, lerp(150, 440, outc(ramp(T, 38.7, 38.95))), () => I.umbrella(op, '#7fa6cf', 270), osc(.8) * .025, 1.4); }
  // carburant : la pompe qui boit les billets
  if (T > 39.35) { const x = lerp(700, 500, outc(ramp(T, 39.35, 39.7))); at(x, 915, () => { rr(-48, -176, 84, 176, 8, { fill: '#e0a02e', w: 5.5 }); rr(-36, -160, 60, 62, 5, { fill: '#fdf6df', w: 3.6 }); eyes(-6, -140, 14); P(`M36 -120Q66 -140 56 -70Q50 -30 -10 -52Q-40 -62 -62 -76`, { w: 6 }); }, 0, 1 + pulse(40.0, .25) * .08); eat(39.6, x - 6, 790, 285, 740, 4); }
  // stationnement : le panneau s'écrase
  if (T > 41.0) { const q = ramp(T, 41.0, 41.2); at(120, lerp(-200, 915, q * q), () => { line(0, 0, 0, -170, { stroke: '#5a6170', w: 8 }); rr(-40, -246, 80, 80, 8, { fill: '#2f6cc4', w: 5 }); txt('P', 0, -204, 70, '#fff'); }, Math.sin((T - 41.2) * 30) * .06 * (1 - ramp(T, 41.2, 41.55))); burst(41.2, 120, 915, 60); }
}, () => {
  if (T > 37.72) carFront();
  // assurance : un parapluie s'ouvre au-dessus… puis pleuvent les billets à payer
  if (T > 38.95) eat(38.95, 330, 430, 285, 760, 3);
  if (T > 40.42) for (let i = 0; i < 5; i++) { const q = (T * .9 + i / 5) % 1; ell(170 + Math.sin(i + q * 4) * 16, 830 - q * 150, 10 + q * 26, 9 + q * 20, { fill: '#6b6660', stroke: null, a: (1 - q) * .45 }); } burst(40.45, 200, 880, 70, RED);
});
/* 13 — l'appartement : il vieillit en économisant */
scene(13, () => {
  sketch(41.92, .85, () => at(440, 915, () => { rr(-88, -350, 176, 350, 3, { fill: '#e8cfa6', w: 6 }); P('M-98 -350L-74 -396L74 -396L98 -350Z', { fill: '#6f7f94', w: 5.4 }); for (let f = 0; f < 3; f++) for (const x of [-48, 12]) rr(x, -322 + f * 82, 38, 48, 2, { fill: '#cfe6f2', w: 4 }); rr(-22, -66, 44, 66, 2, { fill: '#4a9a86', w: 4.6 }); }), {});
  if (T > 42.6) for (let f = 0; f < 3; f++) pop(42.6 + f * .06, 99, 440, 647 + f * 82, () => P('M-58 -2L58 -2M-58 -20L58 -20M-54 -20L-54 -2M-36 -20L-36 -2M-18 -20L-18 -2M0 -20L0 -2M18 -20L18 -2M36 -20L36 -2M54 -20L54 -2', { w: 2.8 }), { still: true });
  if (T > 42.95) sketch(42.98, .5, () => at(200, 400, () => { for (let i = 0; i < 6; i++) { const x = -138 + i * 46 + (i > 2 ? 14 : 0); if (!i) P(`M${x - 13} -20Q${x} -36 ${x + 13} -20Q${x + 14} -6 ${x - 14} 22L${x + 15} 22`, { stroke: '#c93040', w: 7.5 }); else if (i === 1) { P(`M${x} -2C${x - 19} -6 ${x - 15} -28 ${x} -28C${x + 15} -28 ${x + 19} -6 ${x} -2C${x - 24} 3 ${x - 19} 25 ${x} 25C${x + 19} 25 ${x + 24} 3 ${x} -2Z`, { stroke: '#c93040', w: 7.5 }); } else if (i === 2) P(`M${x + 14} -26L${x - 11} -26L${x - 13} -4Q${x + 16} -10 ${x + 14} 10Q${x + 8} 28 ${x - 14} 20`, { stroke: '#c93040', w: 7.5 }); else P(`M${x} -27Q${x + 17} -24 ${x + 16} 0Q${x + 14} 26 ${x} 25Q${x - 16} 24 ${x - 15} -2Q${x - 14} -26 ${x} -27Z`, { stroke: '#c93040', w: 7.5 }); } P('M172 -22Q146 -34 142 0Q144 32 172 21M132 -7L162 -7M132 7L160 7', { stroke: '#c93040', w: 7 }); }), {});
  if (T > 43.9) { const g = pulse(44.8, .25) * .14 + pulse(45.3, .25) * .1 + pulse(45.8, .25) * .1; at(268, 876, () => { ell(0, 0, 48, 33, { fill: '#f0a3b4' }); circ(44, -4, 15, { fill: '#f0a3b4' }); circ(48, -5, 2.4, { fill: INK, stroke: null }); circ(41, -5, 2.4, { fill: INK, stroke: null }); ell(22, -14, 3.4, 4.5, { fill: INK, stroke: null }); P('M2 -32L12 -47L21 -30Z', { fill: '#f0a3b4', w: 4 }); line(-20, 30, -20, 39, { w: 6 }); line(20, 30, 20, 39, { w: 6 }); line(-12, -31, 0, -33, { w: 4 }); P('M-47 -4q-10 -4 -8 6q6 6 10 -2', { w: 3.4 }); if (T > 45.4) P('M-30 -44L-6 -34M-34 -40L-60 -20', { stroke: '#8d8a92', w: 2 }); }, 0, back(ramp(T, 43.9, 44.2)) * (1 + g), back(ramp(T, 43.9, 44.2)) * (1 - g)); for (const t0 of [44.42, 44.95, 45.45]) { const q = ramp(T, t0, t0 + .35); if (q > 0 && q < 1) at(lerp(238, 262, q), lerp(752, 845, q * q), () => I.coin(15)); burst(t0 + .36, 266, 846, 40, '#e9a22e', 9); } }
  // les années défilent
  if (T > 44.95) pop(44.95, 99, 318, 482, () => I.clock((T - 45) * 6, (T - 45) * 60, 38));
}, () => { if (T > 45.95) { const h = HERO[1]; at(h[0] - B(13), h[1], () => { P('M-8 -4Q-8 -18 6 -14Q12 -10 8 0L12 104', { stroke: '#8a5a33', w: 7 }); }); } });
/* 14 — INTÉRIEUR : la tempête administrative */
scene(14, () => {
  for (let i = 0; i < 20; i++) { const a = T * (1.5 + rnd(i) * .9) + i, r = 150 + rnd(i + 5) * 160; at(288 + Math.cos(a) * r, 470 + Math.sin(a) * r * .42 + (rnd(i + 8) - .5) * 260, () => at(0, 0, I.doc, a * 1.3, .5 + .18 * Math.sin(a))); }
  papier(76, 915, .8, { title: '', hop: Math.abs(Math.sin(T * 7)) * 24, arms: [[-60, -70 + osc(3) * 12], [66, -76]] }); papier(502, 915, .86, { title: '', hop: Math.abs(Math.sin(T * 7 + 1.3)) * 24, arms: [[-62, -76], [60, -70 + osc(3) * 12]] });
  fig({ x: 288, face: fc([[0, 'worry'], [48.8, 'shock'], [50.1, 'teeth'], [51.5, 'mad'], [52.8, 'worry'], [53.45, 'shock']]), arms: arms([[0, 'head', 'head'], [48.85, 'up', 'up'], [49.6, 'shrug', 'shrug'], [50.15, 'up', 'up'], [51.4, 'head', 'head'], [52.8, 'chin', 'point'], [53.4, 'head', 'head']]), sweat: true, hop: pulse(48.85, .25) * 26 + pulse(50.15, .25) * 26, lean: osc(1.6) * .1, look: Math.sin(T * 4) * .9, seed: 4 });
}, () => {
  // formulaire / justificatif : deux feuilles géantes tombent l'une après l'autre, tamponnées
  const slam = (t0, x, y, r, fn) => { if (T < t0) return; const q = ramp(T, t0, t0 + .2), k = lerp(2.6, 1, q * q); alpha(clamp(q * 3), () => at(x, y, fn, r + osc(.5, x) * .03, k)); burst(t0 + .2, x, y, 92, INK, 16); };
  const out = T > 51.35 ? io(ramp(T, 51.35, 51.65)) : 0;
  at(-out * 330, 0, () => slam(48.65, 150, 380, -.08, () => { rr(-72, -92, 144, 184, 4, { fill: '#fdfcf8', w: 5.4 }); for (let i = 0; i < 5; i++) { rr(-54, -66 + i * 30, 16, 16, 2, { w: 3 }); line(-26, -58 + i * 30, 52, -58 + i * 30, { stroke: '#a9a498', w: 3.6 }); } if (T > 49.1) P('M-52 -60l5 7l12 -16', { stroke: '#3a9a4a', w: 5 }); if (T > 49.3) P('M-52 -30l5 7l12 -16', { stroke: '#3a9a4a', w: 5 }); }));
  at(-out * 330, 0, () => slam(49.95, 400, 370, .08, () => { rr(-78, -88, 156, 176, 4, { fill: '#f6ecd2', w: 5.4 }); rr(-58, -68, 52, 60, 2, { fill: '#cfe6f2', w: 3.6 }); head(-32, -40, 17, 'neutral', {}); for (let i = 0; i < 4; i++) line(i < 2 ? 8 : -56, -58 + i * 28 + (i > 1 ? 12 : 0), 56, -58 + i * 28 + (i > 1 ? 12 : 0), { stroke: '#a9a498', w: 3.6 }); if (T > 50.7) at(26, 52, () => { circ(0, 0, 30, { stroke: RED, w: 5 }); I.chk(); }, -.2, lerp(2, 1, outc(ramp(T, 50.7, 50.85)))); }));
  // rendez-vous dans trois semaines : la main barre les jours
  if (T > 51.4) { const o2 = io(ramp(T, 52.65, 52.95)); at(-o2 * 140, 0, () => at(278, 400, () => { rr(-128, -96, 256, 192, 8, { fill: '#fdfcf8', w: 5.6 }); P('M-126 -52L-126 -88Q-126 -96 -118 -96L118 -96Q127 -96 127 -88L127 -52Z', { fill: RED, w: 5 }); for (const x of [-70, 70]) line(x, -112, x, -82, { w: 7 }); for (let i = 0; i < 21; i++) rr(-112 + (i % 7) * 33, -38 + (i / 7 | 0) * 42, 25, 30, 3, { fill: i === 20 ? '#ffd34a' : '#e8e1d3', stroke: i === 20 ? INK : null, w: 3 }); }, osc(.5) * .02, back(ramp(T, 51.4, 51.7)) * (1 - o2 * .28))); if (T < 52.7) for (let r = 0; r < 3; r++) sketch(51.75 + r * .27, .25, () => { const y = 377 + r * 42; P(`M164 ${y}` + [...Array(13).keys()].map(i => `L${164 + (i + 1) * 17 - (r === 2 && i > 10 ? 28 : 0)} ${y + (i % 2 ? 10 : -10)}`).join(''), { stroke: RED, w: 6 }); }, {}); }
  // mot de passe : le cadenas se moque
  if (T > 52.75) { const mad = T > 53.4; at(436, 420, () => { P(`M-34 -16L-34 ${-50}Q-32 -86 0 -86Q32 -86 34 -50L34 -16`, { w: 12 }); rr(-62, -20, 124, 100, 12, { fill: mad ? '#e8694a' : '#f0b73a', w: 5.6 }); eyes(0, 8, 22, { sweet: !mad && T < 53.0 }); rr(-74, 94, 148, 40, 9, { fill: '#fffefb', w: 4.6 }); const n = Math.min(5, Math.floor((T - 52.85) * 9)); for (let i = 0; i < n; i++) circ(-48 + i * 24, 114, 7, { fill: mad ? RED : INK, stroke: null }); }, mad ? Math.sin(T * 60) * .1 : osc(1) * .04, back(ramp(T, 52.75, 53.0))); burst(53.42, 436, 420, 110, RED, 18); }
}, true);
/* 15 — week-end au lit (on sort de sa tête) */
scene(15, () => {
  bedFrame(270); const zz = T > 56.7;
  at(152, 818 + osc(.4) * 2, () => head(0, 0, 50, T < 55.2 ? 'dead' : T < 55.8 ? 'worry' : T < 56.3 ? 'roll' : zz ? 'sleep' : 'yawn', { tilt: zz ? -.25 : -.1, look: .4, lookY: T < 56.3 ? -.6 : 0 }));
  at(270, 915, () => { const u = io(ramp(T, 56.3, 56.7)) * 16; P(`M-96 -20Q-104 ${f1(-112 - u + osc(.4) * 3)} -40 ${f1(-106 - u + osc(.4) * 4)}Q60 ${f1(-98 + osc(.4) * 4)} 130 -100Q188 -100 187 -60L186 -18Z`, { fill: '#5673b4' }); }); for (const [x, y] of [[240, 850], [300, 865], [360, 845], [410, 870]]) star(x, y, 7, { stroke: null });
  // les amis viennent le chercher à la fenêtre-bulle… la main barre tout
  if (T > 54.7 && T < 56.55) { const o = 1 - io(ramp(T, 56.3, 56.55)); at(0, 0, () => { sketch(54.72, .4, () => at(300, 400, () => I.cloud(200, 118)), {}); if (T > 55.1) at(300, 400, () => { for (const [x, col, i] of [[-110, '#2f63c9', 0], [0, '#4f9a58', 1], [110, '#c45f94', 2]]) pop(55.1 + i * .08, 99, x, 92, () => fig({ x: 0, y: 0, s: .56, face: 'happy', scarf: col, arms: [[66, i % 2 ? -58 + osc(2.4) * 20 : -8], [66, -58 - osc(2.4) * 20]], hop: Math.abs(Math.sin(T * 9 + i)) * 14, noshadow: true, seed: 7 + i }), { still: true }); }); if (T > 55.8) sketch(55.85, .36, () => at(300, 400, () => { P('M-160 -96L160 96', { stroke: RED, w: 14 }); P('M160 -96L-160 96', { stroke: RED, w: 14 }); }), {}); }, 0, o || .001); }
  for (const [t0, x, y, r] of [[54.65, 190, 545, 8], [54.6, 172, 738, 6]]) pop(t0, 56.3, x, y, () => circ(0, 0, r, { fill: '#fffefb', w: 4 }));
  if (zz) for (let i = 0; i < 4; i++) { const q = (T * .7 + i / 4) % 1; alpha(Math.sin(q * Math.PI), () => txt('Z', 215 + q * 80, 750 - q * 190, 34 + q * 34, '#f1efff')); }
});
/* 16 — lessive */
scene(16, () => {
  at(400 + Math.sin(T * 60) * 2.5, 915 - Math.abs(Math.sin(T * 13)) * 5, () => { rr(-96, -212, 192, 212, 10, { fill: '#f6f4ee', w: 6 }); line(-94, -168, 94, -168, { w: 4 }); circ(66, -190, 9, { fill: '#5aa9dd', w: 3.6 }); rr(-78, -200, 62, 18, 4, { fill: '#cfd6df', w: 3 }); circ(0, -88, 66, { fill: '#c9d0d8', w: 5.5 }); circ(0, -88, 50, { fill: '#8fc6e6' }); const a = T * 7; for (let i = 0; i < 5; i++) at(Math.cos(a + i * 1.26) * 28, -88 + Math.sin(a + i * 1.26) * 28, () => P('M-14 6Q-14 -12 2 -12Q18 -8 13 8Q0 14 -14 6Z', { fill: ['#d8666a', '#f0c25a', '#5f8fbe', '#ffffff', '#7fb87a'][i], w: 3 }), a + i); P('M-34 -118Q-24 -130 -8 -132', { stroke: '#fff', w: 5 }); }, Math.sin(T * 30) * .012);
  for (let i = 0; i < 9; i++) { const q = (T * .6 + i / 9) % 1; circ(320 + rnd(i) * 170 + osc(.6, i) * 10, 690 - q * 360, 8 + rnd(i + 4) * 17, { stroke: '#4f97c8', fill: 'rgba(220,240,252,.55)', w: 3, a: Math.sin(q * Math.PI) }); }
});
/* 17 — ne parler à personne : il s'enferme dans sa bulle */
scene(17, () => {
  const x = lerp(445, 760, io(ramp(T, 60.05, 60.6))), w = T > 60.05 ? 1 : 0, hit = pulse(59.62, .25);
  if (T < 60.62) fig({ x: x + hit * 22, face: T < 59.55 ? 'joy' : T < 60.0 ? 'shock' : 'sad', arms: arms([[0, 'fwd', 'wave'], [59.5, 'fwd', 'down'], [60.0, 'limp', 'limp']]), scarf: '#2f63c9', look: w ? .7 : -.7, talk: T < 59.55, seed: 9, walk: w, phase: x * .03, dir: 1 });
  if (T > 58.9 && T < 59.75) for (let i = 0; i < 5; i++) { const q = ((T - 58.9) * 1.5 + i / 5) % 1; at(400 - q * 130, 640 - 50 * Math.sin(q * 3) - i % 2 * 26, () => [I.q, I.heart, I.ex, I.thumb, I.heart][i](), 0, .55 * Math.sin(q * Math.PI)); }
}, () => { if (T > 59.42) { const k = back(ramp(T, 59.42, 59.85)); at(185, 770, () => { circ(0, 0, 168, { fill: 'rgba(190,226,246,.34)', stroke: '#4f97c8', w: 5 }); P('M-128 -58Q-104 -118 -48 -138', { stroke: '#fff', w: 9 }); }, osc(.4) * .03, k * (1 + pulse(59.62, .25) * .05), k); if (T > 60.0) for (let i = 0; i < 3; i++) { const q = ((T - 60) * .9 + i / 3) % 1; at(236 + i * 14 + osc(1, i) * 8, 660 - q * 60, () => alpha(Math.sin(q * Math.PI), () => { P('M-7 12L-7 -14L11 -18L11 8', { stroke: '#2f63c9', w: 4 }); circ(-12, 13, 6, { fill: '#2f63c9', stroke: null }); circ(6, 9, 6, { fill: '#2f63c9', stroke: null }); })); } } });
/* 18 — les parents ; il met son masque ; on plonge dans sa tête */
scene(18, () => {
  sketch(60.95, .35, () => P('M292 610Q276 680 300 740Q276 820 296 918', { w: 5 }), { nohand: true });
  fig({ x: 392, s: .94, face: T < 63.4 ? 'worry' : 'happy', hat: HATS.bun, scarf: '#c45f94', arms: ['phone', T > 63.4 ? 'up' : 'chin'], look: -.6, talk: T > 61.3 && T < 62.7, seed: 11 }); fig({ x: 500, s: .97, face: T < 63.4 ? 'worry' : 'smile', hat: HATS.dad, scarf: '#4f9a58', arms: ['down', T > 63.4 ? 'up' : 'hips'], look: -.6, seed: 12 });
  pop(61.45, 63.9, 425, 400, () => { I.speech(122, 72, 4, 166); at(-46, 0, I.heart, 0, 1.15 + osc(1.6) * .06); at(44, 0, I.q, 0, 1.15); }, { still: true });
  pop(63.35, 64.0, 150, 420, () => { I.speech(82, 62, 8, 148); at(0, 2, I.thumb, osc(2) * .1, 1.35); }, { still: true });
}, () => { const h = HERO[1]; if (T > 60.95 && T < 66) at(h[0] - B(18), h[1] - 6, () => I.phone(24, 40), .1); at(362, 770, () => I.phone(22, 36), -.1); });
/* 19 — INTÉRIEUR : la vérité, payer pour exister */
scene(19, () => {
  for (let i = 0; i < 7; i++) { const x = [20, 74, 128, 300, 470, 522, 566][i], hh = (70 + rnd(i) * 40 + Math.sin(T * 13 + i * 2) * 16); at(x, 918, () => { P(`M-24 0Q-34 ${f1(-hh * .5)} -4 ${f1(-hh * 1.3)}Q2 ${f1(-hh * .8)} 14 ${f1(-hh)}Q34 ${f1(-hh * .4)} 22 0Z`, { fill: '#e8622d', w: 4.4 }); P(`M-11 0Q-14 ${f1(-hh * .4)} 0 ${f1(-hh * .7)}Q16 ${f1(-hh * .3)} 11 0Z`, { fill: '#ffd34a', stroke: null }); }); }
  at(418, 915, () => { const sh = T > 66.3 && T < 67.08 ? Math.sin(T * 50) * 3 : 0; at(sh, 0, () => { line(0, 0, 0, -150, { stroke: '#5a6170', w: 14 }); rr(-34, -8, 68, 10, 3, { fill: '#5a6170' }); P('M-66 -146L-66 -272Q-64 -344 0 -344Q64 -344 66 -272L66 -146Z', { fill: '#7e8ba0', w: 6 }); rr(-48, -300, 96, 62, 8, { fill: '#e8f3e2', w: 4 }); const live = T > 67.1; at(0, -270, () => at(0, 4, I.heart, 0, live ? 1 + osc(2) * .12 : .55 + .1 * Math.abs(osc(3)))); const lv = live ? 1 : 1 - ramp(T, 64.6, 67.0) * .94; rr(-46, -228, 92, 18, 5, { fill: '#fff', w: 3.6 }); rr(-43, -225, 86 * lv + 1, 12, 2, { fill: live ? '#5cba55' : '#dd3a35', stroke: null }); rr(-9, -196, 18, 36, 4, { fill: INK, stroke: null }); }); });
  const go = T > 66.4, h = fig({ x: 215 + (T > 66.4 ? 20 * outc(ramp(T, 66.4, 66.7)) : 0), face: fc([[0, 'dead'], [65.9, 'cry'], [66.6, 'worry'], [67.1, 'sigh']]), arms: arms([[0, 'limp', 'limp'], [66.5, 'limp', 'coin'], [67.2, 'limp', 'limp']]), lean: .5, look: .6, sweat: true, seed: 4, sy: .97 + osc(.7) * .015 });
  at(h[0][0] - 28, 772, () => papier(0, 0, .8, { face: 'smirk', arms: [[-54, -104 + osc(2) * 6], [70, -92]], hop: Math.abs(Math.sin(T * 6)) * 6 }), -.24);
  if (T > 66.55) { const q = ramp(T, 66.82, 67.08); if (q < 1) at(lerp(h[1][0], 416, io(q)), lerp(h[1][1], 735, q) - Math.sin(q * Math.PI) * 26, () => I.coin(17)); burst(67.1, 418, 690, 90, '#5cba55', 16); }
  // batterie à plat
  pop(65.2, 66.45, 215, 420, () => { I.cloud(118, 74); rr(-66, -30, 120, 60, 10, { fill: '#fff', w: 5 }); rr(55, -12, 12, 24, 3, { fill: INK, stroke: null }); if (Math.floor(T * 6) % 2) rr(-59, -23, 20, 46, 3, { fill: RED, stroke: null }); });
}, null, true);
POSE.coin = [104, -14];
/* 20 — le banc, avec soi-même enfant */
scene(20, () => {
  at(290, 878, () => I.bench(380)); at(76, 300, () => I.sun(36));
  const h = fig({ x: 395, y: 872 - jig(71.0, 72, 10), s: .7, face: T < 70.2 ? 'joy' : T < 71.0 ? 'neutral' : 'happy', hat: HATS.cap, legs: 'sit', arms: ['knee', 'up'], look: T < 70 ? .4 : -.8, noshadow: true, seed: 6 });
  at(h[1][0], h[1][1] - 112, () => I.ball('#e0534a'), osc(.4) * .06, 1); ell(290, 922, 190, 10, { fill: '#6d5636', stroke: null, a: .22 });
  if (T > 70.6) for (let i = 0; i < 3; i++) at(500 + i * 30 - (T - 70.6) * 50, 330 + i * 34, () => I.bird(i), 0, .5);
  pop(68.95, 69.8, 222, 500, () => at(0, 0, I.bulb, 0, 1.3)); if (T > 69 && T < 69.85) for (let i = 0; i < 8; i++) { const a = -Math.PI + i / 7 * Math.PI; line(222 + Math.cos(a) * 60, 495 + Math.sin(a) * 60, 222 + Math.cos(a) * 76, 495 + Math.sin(a) * 76, { stroke: '#e9a22e', w: 5 }); }
  pop(70.0, 99, 270, 400, () => { I.speech(104, 88, -28, 200); const tl = clamp((T - 70.2) / 1.6); at(0, 0, () => { P('M-34 -52L34 -52M-34 52L34 52', { w: 9, stroke: '#8a5a33' }); P('M-27 -49Q-27 -16 0 0Q-27 16 -27 49L27 49Q27 16 0 0Q27 -16 27 -49Z', { fill: '#eef6fa' }); const y = -30 + tl * 24; P(`M${f1(-22 + tl * 14)} ${f1(y)}Q0 ${f1(y + 5)} ${f1(22 - tl * 14)} ${f1(y)}Q12 -10 0 -1Q-12 -10 ${f1(-22 + tl * 14)} ${f1(y)}Z`, { fill: '#e6b354', stroke: null }); P(`M-23 47Q0 ${f1(44 - tl * 40)} 23 47Z`, { fill: '#e6b354', stroke: null }); line(0, 0, 0, 40, { stroke: '#e6b354', w: 3.4 }); }, osc(.6) * .08); }, { still: true });
});
/* 21 — et toi ? */
scene(21, () => {
  papier(440, 915, 1, { face: T < 76.1 ? 'smirk' : 'sweet', hop: T > 76.2 ? Math.abs(Math.sin(T * 8)) * 14 : pulse(74.0) * 40, arms: [[-66, T > 76.1 ? -100 : -56], [62, -62 + osc(1.6) * 10]] });
  if (T > 76.2) at(440, 915 - 168 - Math.abs(Math.sin(T * 8)) * 14, () => { P('M-24 0L0 -58L24 0Z', { fill: '#6aa6e0' }); circ(0, -60, 8, { fill: '#f3c33c', w: 3 }); }, 0, back(ramp(T, 76.2, 76.45)));
  const Q = () => { P('M-44 -46Q-46 -98 6 -98Q58 -94 50 -44Q44 -10 6 6L4 40', { stroke: RED, w: 21 }); circ(4, 82, 12, { fill: RED, stroke: RED }); };
  if (T < 73.1) sketch(72.6, .48, () => at(288, 415, Q), {}); else if (T < 73.32) at(288, 415, Q, 0, 1 - ramp(T, 73.12, 73.32) * .96);
  const o = T < 75.25; pop(73.22, 75.2, 150, 400, () => { I.cloud(108, 80); at(-24, -8, I.bill, -.12, 1.1); at(38, 16, () => I.coin(22)); }); pop(73.92, 75.2, 428, 400, () => { I.cloud(108, 80); at(-34, 0, I.doc, -.1, 1); at(36, 4, I.house, 0, 1); }); if (o) { burst(73.3, 150, 400, 125, RED, 16); burst(74.0, 428, 400, 125, RED, 16); }
  // la bulle commentaire se dessine, vide : à toi d'écrire
  if (T > 75.2) { sketch(75.28, .5, () => at(288, 395, () => I.speech(168, 96, 60, 150)), {}); if (T > 75.78) for (let i = 0; i < 3; i++) circ(288 - 52 + i * 52, 395 - Math.max(0, Math.sin(T * 8 - i * .9)) * 16, 13, { fill: '#5b6472', stroke: null }); }
  confetti(76.2, 78, 288, 80, 560, 760, 40); burst(76.3, 240, 700, 100, '#e9a22e', 18);
});
function sky() {
  const n = kf(NIGHT, T), cam = kf(CAM, T, .5); const m = (x, y, a) => { if (a < .02) return; c.save(); c.globalAlpha *= a; const g = c.createRadialGradient(x, y, 10, x, y, 170); g.addColorStop(0, 'rgba(255,236,170,.75)'); g.addColorStop(.35, 'rgba(255,236,170,.25)'); g.addColorStop(1, 'rgba(255,236,170,0)'); c.fillStyle = g; c.fillRect(x - 180, y - 180, 360, 360); P(`M${x + 10} ${y - 32}Q${x - 34} ${y - 26} ${x - 26} ${y + 10}Q${x - 14} ${y + 38} ${x + 20} ${y + 26}Q${x - 8} ${y + 14} ${x - 6} ${y - 8}Q${x - 4} ${y - 24} ${x + 10} ${y - 32}Z`, { fill: '#fbf1b4', w: 4.6 }); c.restore(); };
  if (T > 17.8 && T < 18.5) m(140 + B(5) - cam, 390, n); if (T > 19.9 && T < 25.8) m(110, 260, n); if (T > 56.75 && T < 57.9) m(430 + B(15) - cam, 390, n);
}
const SFX = [[0.02, 'pop', 0], [4.02, 'dive', 1], [9.72, 'dive', -1], [24.86, 'dive', 1], [26.72, 'dive', -1], [47.05, 'dive', 1], [53.72, 'dive', -1], [64.05, 'dive', 1], [67.62, 'dive', -1], [13.05, 'ding', 0], [16.1, 'boom', 0], [17.42, 'boom', 0], [18.3, 'ring', .62], [30.45, 'pop', 0], [31.2, 'pop', 0], [32.1, 'pop', 0], [32.9, 'pop', 0], [38.8, 'pop', 0], [40.42, 'boom', 0], [41.2, 'boom', 0], [44.78, 'ding', 0], [48.85, 'boom', 0], [50.15, 'boom', 0], [53.45, 'boom', 0], [59.45, 'pop', 0], [67.1, 'ding', 0], [69.0, 'ding', 0], [73.95, 'boom', 0], [76.25, 'ding', 0]];
