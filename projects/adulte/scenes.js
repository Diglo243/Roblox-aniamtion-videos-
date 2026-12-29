/* « Pourquoi c'est horrible de devenir adulte en France ? » — mise en scène calée sur la voix off (secondes). */
'use strict';
const DUR = 77.09, B = i => i * 640;
const TITLE = { l1: 'Devenir adulte', l2: 'était une arnaque', out: 4.2 };
const CAM = [[0, 0], [2.62, B(1)], [5.12, B(2)], [9.95, B(3)], [12.2, B(4)], [17.85, B(5)], [19.0, B(6), .4], [19.92, B(7), .4], [22.12, B(8), .4], [23.18, B(9), .4], [24.3, B(10), .45], [26.8, B(11)], [36.6, B(12)], [41.6, B(13)], [46.92, B(14)], [53.9, B(15)], [57.62, B(16), .4], [58.68, B(17), .4], [60.75, B(18)], [65.25, B(19)], [67.85, B(20)], [71.95, B(21)]];
/* héros : position monde */
const HX = [[0, B(1) + 330], [5.12, B(2) + 288, .5], [9.95, B(3) + 250], [12.2, B(4) + 190], [17.85, B(5) + 330], [19.0, B(6) + 200, .4], [19.92, B(7) + 270, .4], [22.12, B(8) + 190, .4], [23.18, B(9) + 215, .4], [24.3, B(10) + 170, .45], [26.8, B(11) + 215], [36.6, B(12) + 135], [38.0, B(12) + 285, .4], [41.6, B(13) + 150], [46.92, B(14) + 288], [53.9, B(15) + 300], [57.62, B(16) + 170, .4], [58.68, B(17) + 185, .4], [60.75, B(18) + 150], [65.25, B(19) + 215], [67.85, B(20) + 220], [71.95, B(21) + 240]];
const HY = [[0, 915], [10.05, 875, .4], [12.2, 915, .3], [38.0, 868, .4], [41.55, 915, .25], [58.75, 915], [67.95, 872, .4], [71.95, 915, .3]];
const HS = [[0, .7], [13.0, 1, .5]];
const HIDE = [[17.95, 18.78], [54.05, 57.6]];
const FACE = [[0, 'star'], [2.9, 'smile'], [4.0, 'happy'], [5.3, 'joy'], [6.2, 'happy'], [7.35, 'star'], [8.6, 'joy'], [9.5, 'happy'], [10.1, 'smile'], [10.6, 'worry'], [11.3, 'angry'], [12.3, 'smile'], [13.0, 'happy'], [13.9, 'joy'], [14.8, 'star'], [15.9, 'neutral'], [16.2, 'shock'], [17.2, 'worry'],
  [18.7, 'shock'], [19.1, 'tired'], [20.0, 'dead'], [21.8, 'worry'], [22.2, 'tired'], [22.8, 'shock'], [23.2, 'sigh'], [24.35, 'tired'], [25.2, 'worry'], [26.1, 'dead'], [27.0, 'joy'], [28.45, 'happy'], [29.4, 'neutral'], [30.45, 'shock'], [31.2, 'worry'], [32.1, 'shock'], [32.9, 'worry'], [33.8, 'cry'], [34.7, 'neutral'], [35.4, 'angry'], [35.8, 'roll'],
  [36.7, 'joy'], [37.5, 'star'], [38.7, 'neutral'], [39.4, 'worry'], [40.3, 'shock'], [41.1, 'cry'], [41.75, 'joy'], [42.5, 'star'], [43.1, 'neutral'], [43.9, 'worry'], [44.5, 'smile'], [45.0, 'shock'], [45.8, 'smirk'], [46.5, 'sad'], [47.0, 'worry'], [48.7, 'shock'], [50.0, 'worry'], [51.4, 'mad'], [52.8, 'worry'], [53.5, 'shock'],
  [57.6, 'dead'], [58.8, 'tired'], [59.4, 'sleep'], [60.0, 'proud'], [60.85, 'neutral'], [61.7, 'worry'], [62.9, 'fake'], [64.0, 'fake'], [65.2, 'sad'], [65.9, 'dead'], [66.7, 'worry'], [67.1, 'dead'], [67.95, 'tired'], [68.8, 'shock'], [69.4, 'smile'], [70.3, 'sad'], [71.2, 'smile'], [72.1, 'joy'], [73.2, 'worry'], [73.9, 'shock'], [74.9, 'smirk'], [76.15, 'proud'], [76.6, 'happy']];
const ARMS = [[0, 'down', 'down'], [3.1, 'down', 'chin'], [4.6, 'cheer', 'cheer'], [5.2, 'down', 'down'], [5.9, 'cheer', 'cheer'], [7.4, 'up', 'up'], [8.6, 'cheer', 'cheer'], [10.0, 'knee', 'knee'], [11.2, 'cross', 'cross'], [12.2, 'down', 'down'], [13.0, 'cheer', 'cheer'], [13.9, 'down', 'down'], [14.8, 'cheer', 'cheer'], [16.15, 'head', 'head'], [17.85, 'down', 'down'],
  [19.1, 'type', 'type'], [19.95, 'limp', 'limp'], [22.2, 'down', 'fwd'], [23.25, 'hold', 'fwd'], [24.35, 'down', 'phone'], [25.2, 'head', 'phone'], [26.1, 'limp', 'phone'], [26.9, 'cheer', 'cheer'], [29.4, 'down', 'down'], [30.45, 'head', 'down'], [31.2, 'down', 'fwd'], [32.1, 'head', 'head'], [33.7, 'fwd', 'fwd'], [34.7, 'shrug', 'shrug'], [35.4, 'hips', 'hips'],
  [36.7, 'cheer', 'cheer'], [38.05, 'type', 'type'], [39.3, 'head', 'type'], [41.0, 'face', 'face'], [41.75, 'down', 'point'], [43.1, 'down', 'chin'], [43.9, 'hips', 'fwd'], [45.0, 'head', 'head'], [45.8, 'down', 'chin'], [46.5, 'limp', 'limp'], [47.0, 'down', 'down'], [47.7, 'head', 'head'], [51.4, 'up', 'up'], [52.8, 'chin', 'down'], [53.5, 'head', 'head'], [53.9, 'limp', 'limp'],
  [57.6, 'limp', 'limp'], [58.8, 'down', 'down'], [59.5, 'cross', 'cross'], [60.75, 'down', 'phone'], [63.0, 'thumb', 'phone'], [64.0, 'down', 'phone'], [65.2, 'limp', 'limp'], [66.5, 'limp', 'fwd'], [67.4, 'limp', 'limp'], [67.95, 'knee', 'knee'], [68.8, 'knee', 'chin'], [69.6, 'knee', 'fwd'], [71.0, 'knee', 'fwd'], [72.0, 'down', 'wave'], [72.6, 'hips', 'fwd'], [73.9, 'head', 'head'], [74.8, 'down', 'chin'], [76.1, 'hips', 'up']];
/* teinte nuit (multiply) & fond clair */
const NIGHT = [[0, 0], [9.0, .0], [17.9, .95, .22], [18.2, 0, .3], [20.0, .8, .4], [26.75, 0, .4], [57.2, .95, .25], [57.6, .0, .3]];
const PINK = [[0, 0], [47.0, .8, .4], [53.85, 0, .4]];
const SHAKE = [[16.1, 9, .4], [30.5, 4, .2], [31.3, 4, .2], [32.15, 4, .2], [32.95, 4, .2], [48.8, 5, .25], [50.1, 5, .25], [51.5, 5, .25], [53.55, 9, .45], [73.95, 5, .3]];

function pose(t, i) {
  let k = 0; while (k + 1 < ARMS.length && ARMS[k + 1][0] <= t) k++;
  const g = n => n === 'wave' ? [70 + osc(2.2) * 14, -66] : POSE[n]; const b = g(ARMS[k][1 + i]); if (!k) return b; const a = g(ARMS[k - 1][1 + i]);
  const q = back(ramp(t, ARMS[k][0], ARMS[k][0] + .26)); return [lerp(a[0], b[0], q), lerp(a[1], b[1], q)];
}
const L = i => B(i); // raccourci
const moonSun = [];

function heroHat() {
  if (T < 13.0) return T > 4.55 && T < 9.95 ? () => at(0, 0, HATS.crown, 0, back(ramp(T, 4.55, 4.85))) : HATS.cap;
  if (T < 13.4) return () => alpha(1 - ramp(T, 13.1, 13.4), () => at(0, -(T - 13) * 260, HATS.cap, (T - 13) * 5));
  if (T > 58.95 && T < 61.0) return () => at(0, -60 * (1 - outc(ramp(T, 58.95, 59.2))), HATS.phones);
  if (T > 76.25) return () => at(0, 0, HATS.crown, 0, back(ramp(T, 76.25, 76.55)));
}
const seatAt = t => (t > 10.15 && t < 12.2) || (t > 38.15 && t < 41.5) || (t > 68.05 && t < 71.95);
function hero(layer) {
  if (T < 2.3) return; for (const [a, b] of HIDE) if (T > a && T < b) return;
  const x = kf(HX, T), v = (kf(HX, T + .02) - kf(HX, T - .02)) / .04, sp = clamp(Math.abs(v) / 420), sit = seatAt(T), s = kf(HS, T, .5, back), y = kf(HY, T);
  const f = step(FACE, T), fq = ramp(T, f[0], f[0] + .16), jig = (t0, t1, a = 26, fr = 2.4) => T > t0 && T < t1 ? Math.abs(Math.sin((T - t0) * fr * Math.PI)) * a : 0;
  const hop = sp > .1 ? 0 : jig(4.6, 5.02) + jig(6.0, 8.55) + jig(8.7, 9.95, 14) + jig(13.05, 13.85) + jig(14.8, 15.64, 18) + jig(27.3, 29.3, 30) + jig(42.0, 42.8, 18) + jig(36.95, 37.75, 18) + jig(76.2, 77, 20) + (T > 16.1 && T < 16.4 ? Math.sin((T - 16.1) / .3 * Math.PI) * 46 : 0);
  const sad = (T > 20 && T < 26.8) || (T > 57.6 && T < 58.7) || (T > 65.2 && T < 68.8);
  HERO = fig({
    x, y, s, face: f[1], arms: [pose(T, 0), pose(T, 1)], walk: sit ? 0 : sp, phase: x * .026, dir: Math.sign(v) || 1, vx: clamp(v / 900, -1.3, 1.3), legs: sit ? 'sit' : 'stand', shY: 915, noshadow: T > 38.1 && T < 41.6,
    lean: clamp(v / 900, -1, 1) * .35 + (sad ? .22 : 0), look: sp > .2 ? .8 : LOOK(), lookY: LOOKY(), hop, sy: 1 - Math.sin(fq * Math.PI) * .035, sx: 1 + Math.sin(fq * Math.PI) * .03,
    hat: heroHat(), seed: 4, sweat: (T > 30.4 && T < 33.6) || (T > 47.6 && T < 53.9) || (T > 63 && T < 65.2), talk: (T > 63.1 && T < 63.7) || (T > 72.2 && T < 73.1) || (T > 70.3 && T < 71.0), tie: T > 13.95 && T < 29.3 || T > 76.2, blush: T > 4.5 && T < 9.9,
    tilt: sad ? .08 : osc(.3) * .03
  });
}
let HERO = [[0, 0], [0, 0]];
const LK = [[0, 0], [2.9, .4], [10.2, .9], [13.9, .7], [17.2, .8], [19.1, .7], [22.2, .9], [23.3, .7], [24.4, .9], [27.0, 0], [29.5, .8], [34.6, 0], [35.7, 1], [36.7, .9], [38.1, 0], [41.7, .9], [46.4, 0], [57.7, .9], [58.9, .8], [59.4, 0], [60.9, .9], [62.9, 0], [65.3, .7], [68.2, .9], [68.8, 0], [69.4, .9], [72, 0], [73.2, .5], [74.8, 0]];
const LOOK = () => kf(LK, T, .2);
const LOOKY = () => kf([[0, -.4], [5, 0], [10.2, -.7], [12, 0], [13.9, 0], [24.4, -.5], [27, 0], [29.5, -.6], [34.6, 0], [41.7, -.5], [46.4, .3], [47, -.6], [53.8, 0], [68.8, -.4], [69.5, 0], [72.7, -.3], [74.8, 0]], T, .2);

/* cadrage local d'une scène */
const SC = [];
const scene = (i, back, front) => SC[i] = { back, front };

/* 0 — accroche */
scene(0, () => {
  const spots = [[.12, 100, 372, () => at(0, -2, I.house, 0, .62)], [.42, 205, 338, () => at(0, 0, I.bill, -.1, .68)], [.75, 318, 372, () => at(0, 0, I.ex, 0, .62)], [1.1, 424, 336, () => at(0, 0, I.doc, 0, .55)], [1.45, 505, 408, () => at(0, 0, () => I.clock(1, 4, 30), 0, .75)], [1.75, 110, 462, () => at(0, 0, I.pump, 0, .56)], [2.0, 392, 446, () => at(0, 0, I.lock, 0, .56)]];
  for (const [t0, x, y, fn] of spots) { const k = outc(ramp(T, t0, t0 + .35)); if (T > t0) pop(t0, 9, lerp(330, x, k), lerp(740, y, k), () => I.mini(fn)); }
  const f = T < .6 ? 'worry' : T < 1.15 ? 'angry' : 'shock';
  fig({ x: 188, face: f, arms: ['head', 'head'], tie: true, sweat: true, look: .3, lean: osc(3) * .04, seed: 4, sy: 1 + osc(4) * .008 });
  const h = papier(398, 915, 1.05, { hop: Math.abs(Math.sin(T * 8)) * 12, arms: [[-78, -84], [64, -62 + osc(2) * 10]] })[0];
  at(h[0] - 6, h[1] - 4, () => { P('M4 -12L-44 -34L-44 32L4 12Z', { fill: '#dc4a42' }); ell(-45, -1, 9, 35, { fill: '#f7f3ea' }); rr(2, -11, 18, 22, 4, { fill: '#4b5163' }); }, .1 + osc(3) * .04);
  for (let i = 0; i < 3; i++) { const q = (T * 1.8 + i / 3) % 1; P(`M${-0 + 272 - q * 34} ${790 - 26 - q * 8}Q${258 - q * 38} ${806} ${270 - q * 34} ${846 + q * 8}`, { stroke: RED, w: 5, a: (1 - q) * .6 }); }
  pop(1.98, 9, 492, 880, () => at(0, 0, I.flag, 0, .95)); burst(2.0, 518, 862, 56);
});
/* 1 — l'enfant rêve */
scene(1, () => {
  sketch(2.95, .95, () => at(330, 398, () => I.cloud(168, 96)), {});
  for (const [t0, x, y, r] of [[2.92, 338, 548, 7], [2.8, 335, 604, 5]]) pop(t0, 9, x, y, () => circ(0, 0, r, { fill: '#fffefb', w: 4 }));
  pop(3.95, 9, 330, 410, () => { fig({ x: 0, y: 78, s: .64, face: 'proud', arms: ['hips', 'cheer'], tie: true, noshadow: true, hat: T > 4.7 ? HATS.crown : null }); }, { still: true });
  pop(4.25, 9, 238, 415, () => at(0, 0, I.bill, -.15, .9)); pop(4.45, 9, 428, 408, () => at(0, 0, I.key, .2, 1)); burst(4.7, 330, 398, 150, '#e9a22e', 18);
  // Doudou au sol
  at(470, 880, () => { circ(0, 0, 24, { fill: '#c98f57' }); circ(0, -34, 18, { fill: '#c98f57' }); circ(-15, -49, 7, { fill: '#c98f57', w: 3.6 }); circ(15, -49, 7, { fill: '#c98f57', w: 3.6 }); ell(-6, -37, 2.5, 3.5, { fill: INK, stroke: null }); ell(6, -37, 2.5, 3.5, { fill: INK, stroke: null }); P('M-5 -28Q0 -24 5 -28', { w: 3 }); P('M-23 -2Q-36 8 -30 18M23 -2Q36 8 30 18M-12 22Q-20 34 -28 32M12 22Q20 34 28 32', { w: 5 }); });
});
/* 2 — tout ce que tu veux */
scene(2, () => {
  confetti(5.9, 9.3, 288, 60, 560, 700, 44);
  pop(5.75, 8.35, 120, 420, () => at(0, 0, I.pad, -.15, 1.35)); pop(6.05, 8.35, 455, 385, () => at(0, 0, () => I.ball('#e0534a'), 0, 1.05)); pop(6.25, 8.35, 505, 420, () => at(0, 0, () => I.ball('#4f97dd'), 0, .95)); burst(5.8, 120, 420, 66);
  const fall = (t0, x, y, fn, s, r) => { if (T > t0) { const q = ramp(T, t0, t0 + .32), b = q < 1 ? q * q : 1; const yy = lerp(-120, y, b) - (T > t0 + .32 ? Math.abs(Math.sin(ramp(T, t0 + .32, t0 + .62) * Math.PI)) * 24 : 0); at(x, yy, fn, r, s); burst(t0 + .32, x, y + 20, 46); } };
  fall(7.3, 108, 855, I.gift, 1.6, -.06); fall(7.55, 480, 832, I.ice, 1.7, .08); fall(7.8, 400, 874, () => { circ(0, 0, 32, { fill: '#fff' }); P('M0 -14L13 -4L8 12L-8 12L-13 -4Z', { fill: INK, w: 3 }); P('M0 -14L0 -31M13 -4L29 -10M8 12L18 26M-8 12L-18 26M-13 -4L-29 -10', { w: 3.6 }); }, 1, 0); fall(8.05, 185, 885, I.pad, 1, .1);
  sketch(8.42, .45, () => at(288, 400, () => { circ(0, 0, 86, { fill: '#fff', w: 6 }); }), {});
  if (T > 8.87) at(288, 400, () => { const q = (T - 8.87); I.clock(q * 3.2, q * 30, 86); });
  pop(9.15, 99, 455, 372, () => at(0, 0, I.moon, 0, 1.1)); for (const [a, b, d] of [[9.3, 505, 300], [9.4, 398, 300], [9.5, 520, 450]]) pop(a, 99, b, d, () => star(0, 0, 13)); pop(9.45, 99, 118, 392, () => at(0, 0, I.pad, .1, 1.05));
});
/* 3 — l'impatience */
scene(3, () => {
  at(250, 882, () => I.bench(270)); 
  sketch(10.15, .5, () => at(410, 400, () => rr(-68, -66, 136, 142, 8, { fill: '#fdfcf8' })), {});
  if (T > 10.62) at(410, 400, () => { I.cal('', 0); const n = Math.floor((T - 10.65) * 7); rr(-40, -14, 80, 56, 5, { fill: '#fdfcf8', w: 3 }); txt(String(8 + Math.floor(Math.max(0, n) * .75)), 0, 16, 44); txt('ans', 26, 33, 12, '#8d8576'); }, osc(5) * .03, 1.7);
  for (let i = 0; i < 12; i++) { const t0 = 10.75 + i * .14, q = T - t0; if (q > 0 && q < .9) alpha(1 - q / .9, () => at(410 - 20 + (rnd(i) - .7) * 330 * q, 420 + 260 * q * q - 130 * q, () => { rr(-30, -26, 60, 52, 3, { fill: '#fdfcf8', w: 4 }); P('M-18 -8Q-8 -14 2 -8T18 -8M-18 6Q-8 0 2 6T14 6', { stroke: '#b9b1a1', w: 3 }); }, q * (rnd(i + 5) - .5) * 9)); }
  pop(11.3, 99, 385, 690, () => txt('Vite !', 0, 0, 40, RED), { r: -.12 });
}, () => { });
/* 4 — tu grandis → déclaration */
scene(4, () => {
  // toise
  if (T < 15) { sketch(12.4, .45, () => at(80, 0, () => { line(0, 912, 0, 640, { stroke: '#6b4a2c', w: 6 }); for (let i = 0; i < 6; i++) line(0, 890 - i * 48, i % 2 ? 14 : 22, 890 - i * 48, { stroke: '#6b4a2c', w: 4 }); }), { from: 'b' }); const h = lerp(745, 628, back(ramp(T, 13, 13.5))); if (T > 12.8) line(68, h, 122, h, { stroke: RED, w: 6 }); }
  else at(80, 0, () => alpha(1 - ramp(T, 15, 15.3), () => { line(0, 912, 0, 640, { stroke: '#6b4a2c', w: 6 }); }));
  burst(13.05, 190, 760, 130, '#e9a22e', 20, .6);
  // porte de la liberté
  sketch(13.95, .62, () => at(420, 915, () => { P('M-62 -2L-62 -236L62 -238L62 -2', { fill: '#fff3b4', w: 7 }); }), {});
  if (T > 14.57) {
    const o = io(ramp(T, 14.62, 14.95)), sh = io(ramp(T, 17.4, 17.6)); alpha(.5 * o, () => { c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(420, 790, 20, 420, 790, 230); g.addColorStop(0, '#ffe680'); g.addColorStop(1, 'rgba(255,230,128,0)'); c.fillStyle = g; c.fillRect(180, 550, 480, 480); });
    at(420, 915, () => { const w = lerp(120, 34, o), sk2 = 14 * o; P(`M61 -237L${f1(61 - w)} ${f1(-237 - sk2)}L${f1(61 - w)} ${f1(sk2)}L61 -2Z`, { fill: '#5f8fbe', w: 6 }); circ(61 - w + 10, -112, 5, { fill: '#f7cf3e', w: 3 }); });
    if (T < 16) { for (let i = 0; i < 10; i++) { const a = -Math.PI + i / 9 * Math.PI, r = 150 + osc(1.5, i * .3) * 8; line(420 + Math.cos(a) * r * .8, 760 + Math.sin(a) * r, 420 + Math.cos(a) * (r + 26) * .8, 760 + Math.sin(a) * (r + 26), { stroke: '#e9a22e', w: 5 }); } }
  }
  pop(14.75, 15.85, 405, 440, () => at(0, 0, () => { txt('LIBERTÉ', 0, 0, 62, '#e08a1e'); }), { r: -.05 });
  // la chute du document
  if (T > 15.8) { const q = ramp(T, 15.86, 16.1); const y = lerp(120, 915, q * q), sq = T > 16.1 ? 1 - Math.sin(ramp(T, 16.1, 16.4) * Math.PI) * .16 : 1; at(405, y, () => papier(0, 0, 1.32, { title: '', arms: T > 16.9 ? [[-70, -60 + osc(2) * 8], [66, -64]] : [[-60, -40], [60, -40]], face: 'mad' }), 0, 2 - sq, sq); burst(16.1, 405, 915, 110, INK, 18, .5); }
  if (T > 16.35) sketch(16.42, .5, () => at(320, 432, () => { P('M-170 -66L168 -74L172 66L-166 74Z', { fill: '#fdfcf8', w: 5.4 }); }), {});
  if (T > 16.86) at(320, 432, () => { txt('Déclaration', 0, -28, 50, INK); alpha(ramp(T, 17.4, 17.5), () => txt("D'IMPÔTS", 0, 28, 62 * lerp(1.7, 1, outc(ramp(T, 17.4, 17.55))), '#c93040')); }, -.03);
  burst(17.42, 320, 432, 180, RED, 18);
});
/* 5 — réveil */
scene(5, () => {
  at(260, 915, () => { line(-190, -2, -190, -150, { stroke: '#6b4a2c', w: 9 }); line(190, -2, 190, -84, { stroke: '#6b4a2c', w: 9 }); rr(-186, -62, 372, 44, 8, { fill: '#e6e3dc' }); rr(-178, -92, 92, 34, 12, { fill: '#fbfaf6' }); });
  const inBed = T < 18.78; if (inBed) { const j = T > 18.32 ? Math.sin(T * 70) * 3 : 0; at(140 + j, 822 - (T > 18.32 ? 16 : osc(.8) * 2), () => { head(0, 0, 50, T < 18.32 ? 'sleep' : 'shock', { tilt: T < 18.32 ? -.25 : 0 }); }); }
  const up = inBed ? 0 : 1; at(260, 915, () => P(up ? 'M-60 -20L-52 -66Q30 -78 100 -62Q160 -70 186 -56L186 -18Z' : 'M-96 -20Q-104 -112 -40 -106Q60 -96 130 -100Q188 -100 187 -60L186 -18Z', { fill: '#5673b4' }));
  if (inBed) for (const [x, y] of [[230, 850], [290, 865], [350, 845], [400, 870]]) star(x, y, 7, { stroke: null });
  // table de nuit + réveil
  at(512, 838, () => { I.table(84, 76); });
  const ring = T > 18.3 && T < 19.0; at(512 + (ring ? Math.sin(T * 80) * 4 : 0), 792, () => { circ(-20, -34, 11, { fill: RED }); circ(20, -34, 11, { fill: RED }); I.clock(3.6, 0, 34); line(-18, 32, -24, 40); line(18, 32, 24, 40); }, ring ? Math.sin(T * 60) * .1 : 0);
  if (ring) { for (let i = 0; i < 3; i++) { const q = (T * 3 + i / 3) % 1; for (const s of [-1, 1]) P(`M${512 + s * (46 + q * 24)} ${745 - q * 10}Q${512 + s * (60 + q * 26)} 775 ${512 + s * (50 + q * 24)} ${808 + q * 8}`, { stroke: RED, w: 4.4, a: 1 - q }); } pop(18.32, 99, 440, 690, () => txt('DRIIING', 0, 0, 44, RED), { r: -.1 }); }
  if (T < 18.4) for (let i = 0; i < 3; i++) { const q = ((T * .8 + i / 3) % 1); txt('z', 205 + q * 50, 760 - q * 80, 22 + q * 20, '#e8e6ff', {}); }
  if (T > 18.4) at(120, lerp(620, 430, outc(ramp(T, 18.4, 18.8))), () => I.sun(38));
});
/* 6 — bureau */
scene(6, null, () => {
  at(330, 800, () => { I.table(330, 112); }); 
  at(290, 794, () => { P('M-46 0L-34 -62L44 -62L36 0Z', { fill: '#5a6170' }); circ(4, -32, 6, { fill: '#cfd6df', stroke: null }); rr(-56, -6, 100, 9, 3, { fill: '#8b93a3', w: 3.6 }); });
  for (let i = 0; i < 9; i++) { const t0 = 19.18 + i * .07; if (T > t0) { const y = lerp(300, 790 - i * 19, outc(ramp(T, t0, t0 + .16))); rr(392 + (rnd(i) - .5) * 14, y - 16, 84, 17, 3, { fill: ['#fdfcf8', '#f1e6c9', '#e8eef5'][i % 3], w: 3.8 }); } }
  pop(19.3, 99, 288, 430, () => I.clock(4.7 + (T - 19.3) * 5, (T - 19.3) * 40, 62));
});
/* 7 — rentrer le soir, courses */
scene(7, () => {
  at(110, 915, () => { rr(-60, -232, 120, 232, 3, { fill: '#a5683a', w: 7 }); rr(-42, -212, 84, 86, 2, { fill: '#b67a48', w: 4 }); rr(-42, -108, 84, 86, 2, { fill: '#b67a48', w: 4 }); circ(44, -112, 6, { fill: '#f7cf3e', w: 3 }); });
  sketch(20.95, .5, () => at(440, 430, () => { rr(-58, -84, 116, 168, 5, { fill: '#fdfcf8' }); }), {});
  if (T > 21.45) at(440, 430, () => { txt('Courses', 0, -60, 27, RED); ['pâtes', 'pâtes', 'pâtes', 'beurre'].forEach((w, i) => { const t0 = 21.48 + i * .13; if (T > t0) { txt(w, 8, -28 + i * 27, 25, INK); rr(-46, -36 + i * 27, 14, 14, 2, { w: 3 }); } }); });
}, () => { if (T > 21.6 && T < 22.6) for (const h of HERO) at(h[0] - B(7) - 0, h[1] + 34, I.bag, 0, back(ramp(T, 21.62, 21.9)) * 1.12); });
/* 8 — cuisine */
scene(8, () => {
  at(420, 915, () => { rr(-88, -128, 176, 128, 4, { fill: '#f3eee2', w: 5.5 }); rr(-70, -92, 140, 74, 4, { fill: '#5d6573' }); rr(-54, -78, 108, 46, 3, { fill: T > 22.6 ? '#f0a23c' : '#8f96a3', w: 3.6 }); for (const x of [-56, -28, 0, 28, 56]) circ(x, -110, 7, { fill: INK, stroke: null }); });
  at(405, 772, () => { P('M-46 -22L46 -22Q42 12 26 14L-26 14Q-42 12 -46 -22Z', { fill: '#5a6170' }); rr(-112, -20, 68, 11, 5, { fill: '#8a5a33', w: 4 }); }, osc(3) * .05);
  if (T > 22.55) { for (let i = 0; i < 5; i++) { const h = 34 + Math.sin(T * 14 + i * 2) * 12; P(`M${365 + i * 19} 752Q${356 + i * 19} ${752 - h * .5} ${366 + i * 19} ${752 - h}Q${384 + i * 19} ${752 - h * .4} ${379 + i * 19} 752Z`, { fill: i % 2 ? '#f6b13a' : '#e8622d', w: 3.4 }); } for (let i = 0; i < 6; i++) { const q = (T * .9 + i / 6) % 1; ell(405 + Math.sin(q * 5 + i) * 20, 700 - q * 330, 18 + q * 40, 16 + q * 30, { fill: '#6b6660', stroke: null, a: (1 - q) * .42 }); } }
});
/* 9 — ranger */
scene(9, () => {
  const cols = ['#5f8fbe', '#d8666a', '#f0c25a', '#7fb87a', '#b283c4', '#e6e3dc', '#e8912d'];
  for (let i = 0; i < 13; i++) { const row = i < 6 ? 0 : i < 10 ? 1 : i < 12 ? 2 : 3, n = [0, 6, 10, 12][row], x = 415 + (i - n - [2.5, 1.5, .5, 0][row]) * 44, y = 892 - row * 34, q = back(ramp(T, 23.1 + i * .03, 23.3 + i * .03)); if (q > 0) at(x, y, () => { P('M-30 14Q-38 -8 -16 -18Q-2 -10 10 -20Q36 -12 31 14Q0 22 -30 14Z', { fill: cols[i % 7] }); P('M-14 2Q-4 -4 6 4', { w: 3 }); }, (rnd(i) - .5) * .5, q * 1.1); }
  for (let i = 0; i < 3; i++) { const q = (T * .8 + i / 3) % 1; P(`M${370 + i * 45} ${690 - q * 60}q8 -10 0 -20t0 -20`, { stroke: '#7d9a4c', w: 4, a: Math.sin(q * Math.PI) }); }
}, () => { if (T > 23.1 && T < 24.6) { const h = HERO[1]; at(h[0] - B(9), h[1], () => { line(-14, -66, 26, 92, { stroke: '#8a5a33', w: 7 }); P('M14 84L42 78L62 118L10 126Z', { fill: '#e6b354' }); P('M24 92L26 118M36 90L44 116', { w: 3 }); }, osc(2.5) * .12); } });
/* 10 — messages */
scene(10, () => {
  at(410, 915, () => { rr(-118, -625, 236, 420, 26, { fill: '#3a3f4c', w: 6 }); rr(-102, -598, 204, 366, 8, { fill: '#e9f1f8', w: 3.4 }); rr(-26, -617, 52, 9, 4, { fill: '#6b7282', stroke: null }); });
  const M = [[24.55, 'Tu fais quoi ?'], [24.85, 'Allô ?'], [25.15, 'T\'es vivant ?'], [25.42, '???'], [25.68, 'Bon...']]; let y = 342;
  M.forEach(([t0, m], i) => { pop(t0, 99, (i % 2 ? 432 : 390) - (m.length > 9 ? 0 : i % 2 ? 0 : 20), y + i * 46, () => { const w = 36 + m.length * 8.4; rr(-w / 2, -18, w, 36, 13, { fill: i % 2 ? '#fff' : '#a9d5f2', w: 4 }); txt(m, 0, 1, 23); }, { still: true }); });
  if (T > 25.0) { const n = Math.min(99, Math.floor(ramp(T, 25, 26.4) * 100)); at(520, 296, () => { circ(0, 0, 32, { fill: RED, w: 5 }); txt(n >= 99 ? '99+' : String(n + 1), 0, 1, 32, '#fff'); }, 0, back(ramp(T, 25, 25.3))); }
  // toile d'araignée
  if (T > 26.0) sketch(26.05, .5, () => at(296, 292, () => { P('M0 0L78 8M0 0L58 52M0 0L8 80', { stroke: '#6d6a72', w: 3.4 }); P('M30 3Q28 18 22 20Q10 24 3 31M56 6Q50 32 42 38Q24 46 6 56', { stroke: '#6d6a72', w: 3 }); }), { nohand: true });
  if (T > 26.3) { const y2 = lerp(300, 420, outc(ramp(T, 26.3, 26.7))); line(330, 296, 330, y2, { stroke: '#6d6a72', w: 2.6 }); at(330, y2, () => { for (const s of [-1, 1]) for (const a of [-8, 0, 8]) P(`M0 0Q${s * 14} ${a - 8} ${s * 20} ${a + 6}`, { w: 2.8 }); circ(0, 0, 10, { fill: INK, stroke: null }); ell(-3, -2, 2, 2.6, { fill: '#fff', stroke: null }); ell(4, -2, 2, 2.6, { fill: '#fff', stroke: null }); }); }
}, () => { if (T > 24.2 && T < 27.1) { const h = HERO[1]; at(h[0] - B(10), h[1] - 6, () => I.phone(26, 42), .12); } });
/* 11 — salaire → dépenses */
scene(11, () => {
  const spent = [[30.5, 3], [31.25, 5], [32.12, 6], [32.95, 7], [33.7, 9]]; let left = 9; for (const [t, n] of spent) if (T > t) left = 9 - n; const cx = 385;
  const drops = 9; for (let i = 0; i < drops; i++) { const t0 = 27.15 + i * .1; if (T > t0 && i < left) { const y = lerp(150, 893 - i * 19, outc(ramp(T, t0, t0 + .22))); at(cx + (rnd(i) - .5) * 12, y, () => { P('M-52 8L-46 -10L58 -10L52 8Z', { fill: '#9fce8f', w: 4 }); P('M-52 8L52 8L52 14L-52 14Z', { fill: '#7fb372', w: 3.6 }); ell(3, -1, 13, 5.5, { fill: '#d4ebc7', w: 2.8 }); }); } }
  if (T < 29.4) { confetti(28.4, 29.3, 288, 100, 540, 620, 40); for (let i = 0; i < 6; i++) { const q = (T * .7 + i / 6) % 1; if (T > 27.6) at(60 + i * 92, 700 - q * 420, () => alpha(Math.sin(q * Math.PI), () => at(0, 0, I.bill, osc(1, i) * .3, .7))); } pop(27.5, 29.25, 205, 420, () => { txt('1er salaire', 0, -30, 40, INK); txt('+ 1 426 €', 0, 24, 62, '#2f8a3d'); }, { r: -.05 }); burst(28.5, 215, 700, 90, '#e9a22e', 18); }
  const E = [[30.45, 92, 372, () => at(0, -4, I.house, 0, 1.05), 'LOYER', 3], [31.2, 222, 345, () => at(0, 0, I.bolt, 0, 1), 'FACTURES', 2], [32.1, 356, 372, () => at(0, 0, I.shield, 0, .95), 'ASSURANCES', 1], [32.9, 488, 345, () => at(0, 4, I.tv, 0, .9), 'ABONNEMENTS', 1]];
  for (const [t0, x, y, fn, lab, n] of E) { pop(t0, 35.55, x, y, () => { circ(0, 0, 56, { fill: '#fffefb' }); fn(); rr(-58, 50, 116, 28, 6, { fill: '#c93040', w: 4 }); txt(lab, 0, 65, lab.length > 8 ? 17.5 : 22, '#fff'); }); burst(t0 + .05, x, y, 72, RED);
    for (let i = 0; i < n + 1; i++) { const q = ramp(T, t0 + .05 + i * .07, t0 + .5 + i * .07); if (q > 0 && q < 1) at(lerp(cx, x, io(q)), lerp(800, y, io(q)) - Math.sin(q * Math.PI) * 60, I.bill, q * 7, 1 - q * .55); } }
  if (T > 33.55 && T < 35.7) { const X = [[33.6, 60, 508, I.wifi], [33.72, 160, 500, I.pump], [33.84, 290, 508, I.wrench], [33.96, 420, 500, I.doc], [34.08, 522, 508, I.phone]]; for (const [t0, x, y, f] of X) pop(t0, 35.5, x, y, () => at(0, 0, f, 0, .6)); }
  if (T > 33.9 && T < 35.75) { const q = T - 33.9; at(cx + Math.sin(q * 5) * 34, 830 - q * 24 + Math.cos(q * 9) * 12, () => { ell(-8, -7, 9, 5, { fill: '#fff', w: 2.6 }); ell(8, -7, 9, 5, { fill: '#fff', w: 2.6 }); circ(0, 0, 6, { fill: INK, stroke: null }); }, Math.sin(T * 40) * .2); ell(cx, 906, 60, 9, { dash: [9, 9], w: 3, stroke: '#7d6a4c' }); }
  // toi, petit
  pop(35.7, 99, 420, 915, () => { fig({ x: 0, y: 0, s: .62, face: 'happy', hat: HATS.cap, arms: ['down', [70 + osc(2.4) * 14, -66]], noshadow: true, seed: 6 }); }, { still: true }); pop(36.0, 99, 470, 672, () => { I.speech(60, 38, -26, 62); txt('Trop bien !', 0, 0, 23); }, { still: true });
});
/* 12 — voiture */
const CARY = () => 915;
function car() { at(290, CARY(), () => { const g = [38.75, 39.55, 40.35, 41.2].filter(t => T > t).length, sag = g * 5; at(0, sag, () => { P('M-150 -36L-150 -72Q-148 -88 -122 -92L-82 -98L-46 -150Q-42 -156 -32 -156L58 -156Q68 -156 74 -148L104 -98Q148 -94 150 -74L150 -36Z', { fill: '#dc4a42', w: 6 }); }); if (T < 38.1) at(0, sag, () => { P('M-66 -100L-34 -143L4 -143L4 -100Z', { fill: '#cfe6f2' }); P('M18 -100L18 -143L54 -143L84 -100Z', { fill: '#cfe6f2' }); }); }); }
function carFront() { at(290, CARY(), () => { const g = [38.75, 39.55, 40.35, 41.2].filter(t => T > t).length, sag = g * 5; at(0, sag, () => { P('M-150 -36L-150 -72Q-148 -88 -122 -92L-82 -98L104 -98Q148 -94 150 -74L150 -36Z', { fill: '#dc4a42', w: 6 }); line(12, -96, 12, -40, { w: 4 }); line(24, -80, 42, -80, { w: 5 }); circ(-138, -70, 8, { fill: '#ffe36b', w: 3.6 }); if (g > 1) P('M-110 -84l12 10l-6 10l14 12', { w: 3.4 }); if (g > 2) { rr(60, -78, 34, 26, 2, { fill: '#e6d9b8', w: 3.4 }); line(64, -74, 90, -56, { w: 3 }); } });
  [-88, 92].forEach((x, i) => { const flat = g > 2 + i ? .72 : 1; at(x, -26 * flat, () => { circ(0, 0, 30, { fill: '#474c58', w: 6 }); circ(0, 0, 12, { fill: '#cfd6df', w: 4 }); line(0, -12, 0, 12, { w: 3 }); line(-12, 0, 12, 0, { w: 3 }); }, 0, 1, flat); }); }); }
scene(12, () => {
  if (T < 37.75) { sketch(36.85, .85, () => { car(); carFront(); }, { from: 'b' }); } else if (T < 38.05) car(); else { at(290, 915, () => { const g = [38.75, 39.55, 40.35, 41.2].filter(t => T > t).length * 5; P(`M-66 ${-96 + g}L-36 ${-196 + g * .5}`, { w: 6 }); }); }
  pop(37.3, 38.6, 330, 430, () => { rr(-90, -40, 180, 80, 8, { fill: '#fdfcf8' }); at(-52, 0, I.key, 0, .95); txt('À TOI !', 38, 1, 30, '#2f8a3d'); }, { r: -.05 });
  const E = [[38.72, 88, 372, I.shield, 'ASSURANCE'], [39.5, 222, 345, I.pump, 'CARBURANT'], [40.3, 356, 372, I.wrench, 'ENTRETIEN'], [41.15, 488, 345, I.parking, 'PARKING']];
  E.forEach(([t0, x, y, fn, lab], i) => { pop(t0, 99, x, y, () => { circ(0, 0, 56, { fill: '#fffefb' }); at(0, i == 3 ? 4 : 0, fn, 0, .9); rr(-58, 50, 116, 28, 6, { fill: '#c93040', w: 4 }); txt(lab, 0, 65, 20.5, '#fff'); }); burst(t0 + .05, x, y, 72, RED); });
  for (let i = 0; i < 5; i++) if (T > 40.4) { const q = (T * .8 + i / 5) % 1; ell(440 + q * 60, 860 - q * 90, 10 + q * 22, 9 + q * 18, { fill: '#6b6660', stroke: null, a: (1 - q) * .4 }); }
}, () => { if (T >= 37.75 || T < 36.6) { if (T > 37.75) carFront(); } });
/* 13 — appartement */
scene(13, () => {
  sketch(41.95, .9, () => at(430, 915, () => { rr(-88, -350, 176, 350, 3, { fill: '#e8cfa6', w: 6 }); P('M-98 -350L-74 -396L74 -396L98 -350Z', { fill: '#6f7f94', w: 5.4 }); for (let f = 0; f < 3; f++) for (const x of [-48, 12]) rr(x, -322 + f * 82, 38, 48, 2, { fill: '#cfe6f2', w: 4 }); rr(-22, -66, 44, 66, 2, { fill: '#4a9a86', w: 4.6 }); }), {});
  if (T > 42.7) for (let f = 0; f < 3; f++) pop(42.72 + f * .06, 99, 430, 915 - 268 + f * 82, () => { P('M-58 -2L58 -2M-58 -20L58 -20M-54 -20L-54 -2M-36 -20L-36 -2M-18 -20L-18 -2M0 -20L0 -2M18 -20L18 -2M36 -20L36 -2M54 -20L54 -2', { w: 2.8 }); }, { still: true });
  pop(43.15, 99, 226, 400, () => { rr(-130, -44, 260, 88, 8, { fill: '#fdfcf8' }); txt('285 000 €', 0, 2, 58, '#c93040'); circ(-112, -28, 5, { fill: INK, stroke: null }); }, { r: -.05 }); burst(43.2, 226, 400, 150, RED, 18);
  if (T > 43.95) { at(250, 878, () => { ell(0, 0, 44, 31, { fill: '#f0a3b4' }); circ(40, -4, 14, { fill: '#f0a3b4' }); circ(44, -5, 2.4, { fill: INK, stroke: null }); circ(38, -5, 2.4, { fill: INK, stroke: null }); ell(20, -14, 3.4, 4.5, { fill: INK, stroke: null }); P('M2 -30L12 -44L20 -28Z', { fill: '#f0a3b4', w: 4 }); line(-20, 28, -20, 38, { w: 6 }); line(20, 28, 20, 38, { w: 6 }); line(-12, -29, 0, -31, { w: 4 }); P('M-43 -4q-10 -4 -8 6q6 6 10 -2', { w: 3.4 }); }, 0, back(ramp(T, 43.95, 44.25))); const q = ramp(T, 44.42, 44.8); if (q > 0 && q < 1) at(244, lerp(740, 845, q * q), () => I.coin(15), 0, 1); if (T > 44.8) burst(44.82, 250, 850, 40, '#e9a22e', 10); }
  if (T > 44.85) pop(44.85, 99, 200, 500, () => { rr(-140, -18, 280, 36, 9, { fill: '#fff' }); const w = 6 + outc(ramp(T, 45, 46.4)) * 7; rr(-134, -12, w, 24, 3, { fill: RED, stroke: null }); txt('0,3 %', 0, 1, 25, INK); }, { still: true });
  if (T > 46.05) { const y = lerp(-100, 868, Math.pow(ramp(T, 46.1, 46.4), 2)); papier(254, y, .82, { title: 'REFUS', face: 'smirk', arms: [[-60, -70], [64, -70]], hop: T > 46.4 ? Math.abs(Math.sin(T * 9)) * 8 : 0 }); burst(46.4, 254, 890, 70); }
});
/* 14 — démarches */
scene(14, () => {
  for (let i = 0; i < 16; i++) { const q = (T * (.55 + rnd(i) * .3) + rnd(i + 40)) % 1; if (T > 47.3) at(30 + rnd(i + 7) * 520, 230 + q * 700, () => alpha(.5 * Math.sin(q * Math.PI), () => at(0, 0, I.doc, T * (rnd(i) - .5) * 4, .55))); }
  papier(78, 915, .74, { title: 'CERFA', hop: Math.abs(Math.sin(T * 7)) * 22, arms: [[-60, -70 + osc(3) * 12], [66, -76]] }); papier(500, 915, .8, { title: 'URGENT', hop: Math.abs(Math.sin(T * 7 + 1.3)) * 22, arms: [[-62, -76], [60, -70 + osc(3) * 12]] });
}, () => {
  const E = [[48.75, 92, 372, () => I.doc('CERFA'), 'FORMULAIRE'], [50.05, 232, 345, () => { at(0, 0, () => I.doc(), 0, 1); at(16, 20, I.thumb, -.1, .5); }, 'JUSTIFICATIF']];
  for (const [t0, x, y, f, lab] of E) { pop(t0, 99, x, y, () => { rr(-60, -58, 120, 128, 8, { fill: '#fffefb' }); at(0, -12, f, 0, 1.05); rr(-62, 40, 124, 30, 6, { fill: '#3f6fb5', w: 4 }); txt(lab, 0, 56, 19.5, '#fff'); }); burst(t0 + .05, x, y, 82, INK); }
  pop(51.5, 99, 368, 368, () => { at(0, -6, () => I.cal(T < 52.1 ? 'RDV' : '3 sem.', T < 52.1 ? 30 : 25), 0, 1.35); }); burst(51.55, 368, 368, 78, RED);
  pop(52.85, 99, 494, 350, () => { at(0, -16, I.lock, T > 53.5 ? Math.sin(T * 60) * .12 : 0, 1.05); rr(-56, 34, 112, 34, 7, { fill: '#fff', w: 4 }); const n = Math.min(4, Math.floor((T - 53.0) * 9)); for (let i = 0; i < n; i++) circ(-33 + i * 22, 51, 6, { fill: T > 53.5 ? RED : INK, stroke: null }); });
  if (T > 53.45) sketch(53.48, .28, () => at(494, 356, () => I.cross(50)), { nohand: true }); burst(53.55, 494, 350, 84, RED, 18);
  // la pile qui monte
  const n = Math.floor(clamp((T - 47.8) / 5.6) * 11); for (let i = 0; i < n; i++) rr(206 + (rnd(i + 2) - .5) * 22, 896 - i * 14, 160, 15, 3, { fill: ['#fdfcf8', '#f1e6c9', '#e8eef5'][i % 3], w: 3.8 });
});
/* 15 — week-end au lit */
scene(15, () => {
  at(270, 915, () => { line(-190, -2, -190, -160, { stroke: '#6b4a2c', w: 9 }); line(190, -2, 190, -84, { stroke: '#6b4a2c', w: 9 }); rr(-186, -62, 372, 44, 8, { fill: '#e6e3dc' }); rr(-178, -96, 96, 38, 12, { fill: '#fbfaf6' }); });
  if (T > 54.0) at(152, 818 + osc(.4) * 2, () => head(0, 0, 50, T < 55.0 ? 'yawn' : T < 56.9 ? 'dead' : 'sleep', { tilt: -.2, look: .4, lookY: T > 55 && T < 56.8 ? -.8 : 0 }));
  at(270, 915, () => P(`M-96 -20Q-104 ${-112 + osc(.4) * 3} -40 ${-106 + osc(.4) * 4}Q60 ${-98 + osc(.4) * 4} 130 -100Q188 -100 187 -60L186 -18Z`, { fill: '#5673b4' })); for (const [x, y] of [[240, 850], [300, 865], [360, 845], [410, 870]]) star(x, y, 7, { stroke: null });
  pop(54.3, 56.7, 480, 400, () => at(0, 0, () => I.cal('SAM.', 32), .06, 1.25));
  if (T < 56.95) { sketch(54.95, .42, () => at(236, 410, () => I.cloud(140, 84)), {}); if (T > 55.38) at(236, 410, () => { I.scarfHead(-68, '#3f79d8', 'happy'); I.scarfHead(68, '#59a35a', 'happy'); at(0, -40 + osc(1) * 3, () => { line(0, -30, 0, -18, { w: 3 }); circ(0, 0, 19, { fill: '#c7d3e6' }); P('M-18 0Q0 6 18 0M-13 -11Q0 -6 13 -11M0 -18Q-9 0 0 18M0 -18Q9 0 0 18', { w: 2 }); }); at(0, 32, () => { P('M-9 14L-9 -16L12 -20L12 10', { w: 4 }); circ(-14, 15, 6, { fill: INK, stroke: null }); circ(7, 11, 6, { fill: INK, stroke: null }); }); });
    sketch(55.88, .36, () => at(236, 410, () => { P('M-128 -78L128 78', { stroke: RED, w: 11 }); P('M128 -78L-128 78', { stroke: RED, w: 11 }); }), {}); for (const [x, y, r] of [[196, 520, 7], [178, 548 + 40, 5]]) circ(x, y > 540 ? 740 : y, r, { fill: '#fffefb', w: 4 }); }
  if (T > 56.95) for (let i = 0; i < 4; i++) { const q = ((T * .7 + i / 4) % 1); alpha(Math.sin(q * Math.PI), () => txt('Z', 215 + q * 80, 750 - q * 190, 34 + q * 34, '#f1efff')); }
});
/* 16 — lessive */
scene(16, () => {
  at(400, 915, () => { const j = Math.sin(T * 60) * 2; at(j, 0, () => { rr(-96, -212, 192, 212, 10, { fill: '#f6f4ee', w: 6 }); line(-94, -168, 94, -168, { w: 4 }); circ(66, -190, 9, { fill: '#5aa9dd', w: 3.6 }); rr(-78, -200, 62, 18, 4, { fill: '#cfd6df', w: 3 }); circ(0, -88, 66, { fill: '#c9d0d8', w: 5.5 }); circ(0, -88, 50, { fill: '#8fc6e6' }); const a = T * 7; for (let i = 0; i < 4; i++) at(Math.cos(a + i * 1.6) * 26, -88 + Math.sin(a + i * 1.6) * 26, () => P('M-14 6Q-14 -12 2 -12Q18 -8 13 8Q0 14 -14 6Z', { fill: ['#d8666a', '#f0c25a', '#5f8fbe', '#fff'][i], w: 3 }), a + i); }); });
  for (let i = 0; i < 7; i++) { const q = (T * .6 + i / 7) % 1; circ(330 + rnd(i) * 150 + osc(.6, i) * 10, 690 - q * 330, 7 + rnd(i + 4) * 13, { stroke: '#4f97c8', fill: 'rgba(220,240,252,.55)', w: 3, a: Math.sin(q * Math.PI) }); }
});
/* 17 — ne parler à personne */
scene(17, () => {
  const x = lerp(455, 760, io(ramp(T, 60.05, 60.6))), w = T > 60.05 ? 1 : 0;
  if (T < 60.62) fig({ x, face: T < 59.5 ? 'joy' : 'shock', arms: ['down', [70 + osc(2.2) * 12, -60]], scarf: '#2f63c9', look: -.6, talk: T < 59.5, seed: 9, walk: w, phase: x * .03, dir: 1 });
  pop(58.95, 60.0, 400, 400, () => { I.speech(108, 60, 48, 172); txt('Bla bla bla', 0, 0, 38); }, { still: true });
  if (T > 59.42 && T < 60.05) sketch(59.48, .34, () => at(400, 400, () => P('M-104 -62L104 62', { stroke: RED, w: 11 })), {});
  pop(59.9, 99, 185, 440, () => { rr(-86, -44, 172, 88, 8, { fill: '#fdfcf8' }); txt('Ne pas', 0, -17, 33, INK); txt('déranger', 0, 17, 36, RED); }, { r: -.05 });
});
/* 18 — les parents */
scene(18, () => {
  P('M302 640L292 720L306 800L294 915', { dash: [12, 12], w: 4, stroke: '#7d6a4c' });
  fig({ x: 392, s: .94, face: T < 63.7 ? 'worry' : 'proud', hat: HATS.bun, scarf: '#c45f94', arms: ['phone', 'down'], look: -.6, talk: T > 61.3 && T < 63, seed: 11 }); fig({ x: 500, s: .97, face: T < 63.7 ? 'worry' : 'smile', hat: HATS.dad, scarf: '#4f9a58', arms: ['down', 'hips'], look: -.6, seed: 12 });
  pop(61.45, 63.75, 430, 410, () => { I.speech(122, 70, 4, 158); txt('Tout va', 0, -18, 40); txt('bien ?', 0, 20, 42); }, { still: true });
  pop(63.12, 99, 142, 420, () => { I.speech(104, 62, 18, 158); at(-42, 2, I.thumb, 0, .95); txt('Oui !', 38, 0, 38, '#2f8a3d'); }, { still: true });
  pop(63.9, 99, 446, 545, () => I.heart(.8));
}, () => {
  const h = HERO[1]; if (T > 60.95 && T < 65.5) at(h[0] - B(18), h[1] - 6, () => I.phone(24, 40), .1); at(362, 770, () => I.phone(22, 36), -.1);
  // l'incendie qu'il ne montre pas
  if (T > 64.0) { const k = back(ramp(T, 64.0, 64.35)); for (let i = 0; i < 4; i++) { const x = [30, 74, 226, 268][i], hh = (62 + Math.sin(T * 13 + i * 2) * 14) * k; P(`M${x - 24} 916Q${x - 34} ${916 - hh * .5} ${x - 4} ${916 - hh * 1.3}Q${x + 2} ${916 - hh * .8} ${x + 14} ${916 - hh}Q${x + 34} ${916 - hh * .4} ${x + 22} 916Z`, { fill: '#e8622d', w: 4 }); P(`M${x - 11} 914Q${x - 14} ${916 - hh * .4} ${x} ${916 - hh * .7}Q${x + 16} ${916 - hh * .3} ${x + 11} 914Z`, { fill: '#ffd34a', stroke: null }); } }
});
/* 19 — payer pour exister */
scene(19, () => {
  at(410, 915, () => { line(0, 0, 0, -150, { stroke: '#5a6170', w: 14 }); rr(-34, -8, 68, 10, 3, { fill: '#5a6170' }); P('M-62 -146L-62 -262Q-60 -330 0 -330Q60 -330 62 -262L62 -146Z', { fill: '#7e8ba0', w: 6 }); rr(-46, -276, 92, 62, 8, { fill: '#e8f3e2', w: 4 }); txt('EXISTER', 0, -300, 25, '#fff'); const v = T < 67.12 ? Math.max(0, 5 - Math.floor((T - 65.3) * 2.9)) : 9; txt('00:0' + v, 0, -245, 38, T < 67.12 ? RED : '#2f8a3d'); rr(-8, -196, 16, 34, 4, { fill: INK, stroke: null }); });
  if (T > 66.68) { const q = ramp(T, 66.8, 67.1); if (q < 1) at(lerp(302, 408, io(q)), 738 - Math.sin(q * Math.PI) * 26, () => I.coin(15)); burst(67.1, 410, 690, 82, '#e9a22e', 14); }
  pop(66.75, 99, 300, 400, () => { txt('2 € / heure', 0, 0, 56, '#c93040'); }, { r: -.05 });
  pop(65.55, 66.65, 215, 430, () => { I.cloud(80, 50); rr(-42, -18, 78, 36, 6, { fill: '#fff' }); rr(37, -8, 8, 16, 2, { fill: INK, stroke: null }); rr(-37, -13, 13, 26, 2, { fill: RED, stroke: null }); });
}, () => { if (T > 65.3) { const h = T < 65.95 ? 0 : 1, y = 748; if (T > 65.8) at(168, lerp(500, y + 60, outc(ramp(T, 65.8, 66.05))), () => papier(0, 0, .62, { face: 'smirk', arms: [[-50, -100], [54, -86]] }), -.12); } });
/* 20 — le banc, avec soi-même */
scene(20, () => {
  at(290, 878, () => I.bench(380));
  at(76, 300, () => I.sun(36));
  const ch = { x: 395, y: 872, s: .7, face: T < 70.2 ? 'joy' : T < 71.0 ? 'neutral' : 'happy', hat: HATS.cap, legs: 'sit', arms: ['knee', 'up'], look: T < 70 ? .4 : -.8, noshadow: true, seed: 6 }; const h = fig(ch);
  at(h[1][0], h[1][1] - 112, () => { I.ball('#e0534a'); }, osc(.4) * .06, 1);
  ell(290, 922, 190, 10, { fill: '#6d5636', stroke: null, a: .22 });
  pop(68.75, 69.75, 222, 500, () => at(0, 0, I.bulb, 0, 1.3)); if (T > 68.8 && T < 69.8) for (let i = 0; i < 8; i++) { const a = -Math.PI + i / 7 * Math.PI; line(222 + Math.cos(a) * 60, 495 + Math.sin(a) * 60, 222 + Math.cos(a) * 76, 495 + Math.sin(a) * 76, { stroke: '#e9a22e', w: 5 }); }
  pop(70.0, 99, 280, 410, () => { I.speech(152, 80, -34, 190); at(0, 0, () => { P('M-26 -40L26 -40M-26 40L26 40', { w: 7, stroke: '#8a5a33' }); P('M-20 -38Q-20 -12 0 0Q-20 12 -20 38L20 38Q20 12 0 0Q20 -12 20 -38Z', { fill: '#eef6fa' }); P('M-14 -20Q0 -14 14 -20Q12 -10 0 -1Q-12 -10 -14 -20Z', { fill: '#e6b354', stroke: null }); P('M-16 36Q0 14 16 36Z', { fill: '#e6b354', stroke: null }); line(0, 0, 0, 26, { stroke: '#e6b354', w: 3 }); }, osc(.6) * .08); txt("T'as le", -84, 0, 27); txt('temps...', 80, 0, 27); }, { still: true });
});
/* 21 — et toi ? */
scene(21, () => {
  const p = papier(440, 915, 1, { face: T < 76.1 ? 'smirk' : 'sweet', hop: T > 76.2 ? Math.abs(Math.sin(T * 8)) * 14 : 0, arms: [[-66, T > 76.1 ? -100 : -56], [62, -62 + osc(1.6) * 10]] });
  if (T < 73.15) sketch(72.62, .5, () => at(288, 415, () => { P('M-44 -46Q-46 -98 6 -98Q58 -94 50 -44Q44 -10 6 6L4 40', { stroke: RED, w: 21 }); circ(4, 82, 12, { fill: RED, stroke: RED }); }), {});
  else if (T < 73.35) at(288, 415, () => { P('M-44 -46Q-46 -98 6 -98Q58 -94 50 -44Q44 -10 6 6L4 40', { stroke: RED, w: 21 }); circ(4, 82, 12, { fill: RED, stroke: RED }); }, 0, 1 - ramp(T, 73.15, 73.35) * .96);
  pop(73.25, 99, 150, 405, () => { I.cloud(104, 72); at(-24, -8, I.bill, -.12, 1.05); at(34, 14, () => I.coin(20)); }); pop(73.6, 99, 288, 405, () => txt('ou', 0, 0, 50)); pop(73.95, 99, 428, 405, () => { I.cloud(104, 72); at(-32, 0, I.doc, -.1, .95); at(32, 4, I.house, 0, .95); });
  burst(73.3, 150, 405, 120, RED, 16); burst(74.0, 428, 405, 120, RED, 16);
  pop(75.3, 99, 288, 285, () => { rr(-150, -30, 300, 60, 14, { fill: '#fff' }); circ(-116, 0, 18, { fill: SKIN, w: 4 }); txt('Dis-le en commentaire', 24, 1, 27, INK); }, { still: true });
  confetti(76.2, 78, 288, 80, 560, 760, 40); burst(76.3, 240, 700, 100, '#e9a22e', 18);
});
/* éléments célestes au-dessus de la teinte nuit */
function sky() {
  const n = kf(NIGHT, T), cam = kf(CAM, T, .5); const m = (x, y, a) => { if (a < .02) return; c.save(); c.globalAlpha = a; const g = c.createRadialGradient(x, y, 10, x, y, 170); g.addColorStop(0, 'rgba(255,236,170,.75)'); g.addColorStop(.35, 'rgba(255,236,170,.25)'); g.addColorStop(1, 'rgba(255,236,170,0)'); c.fillStyle = g; c.fillRect(x - 180, y - 180, 360, 360); P(`M${x + 10} ${y - 32}Q${x - 34} ${y - 26} ${x - 26} ${y + 10}Q${x - 14} ${y + 38} ${x + 20} ${y + 26}Q${x - 8} ${y + 14} ${x - 6} ${y - 8}Q${x - 4} ${y - 24} ${x + 10} ${y - 32}Z`, { fill: '#fbf1b4', w: 4.6 }); c.restore(); };
  if (T > 17.8 && T < 18.5) m(140 + B(5) - cam, 390, n); if (T > 19.9 && T < 26.9) m(110 - (T - 20) * 4, 260, n); if (T > 57.15 && T < 57.7) m(400 + B(15) - cam, 390, n);
}
/* effets sonores (doux) */
const SFX = [[0.02, 'pop', 0], [13.05, 'ding', 0], [16.1, 'boom', 0], [17.42, 'boom', 0], [18.32, 'ring', .62], [44.8, 'ding', 0], [46.4, 'boom', 0], [53.55, 'boom', 0], [67.1, 'ding', 0], [68.8, 'ding', 0], [73.95, 'boom', 0], [76.25, 'ding', 0]];
