// « Pourquoi c'est horrible de naître Marocain » — 21 shots, 2D classic style (Algérien / Ivoirien / Camerounais), ~87 s.
// Country rule (CLAUDE.md): intro family in Moroccan flag t-shirts + red shorts, Moroccan skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/marocain
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, cos = Math.cos, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], above: [x, y + (p.headY - p.hry * 1.4) * k - 40] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const MA = ['#c1272d', '#006233'], MA3 = ['#c1272d', '#006233', '#ffd23f'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const big = (txt, size = 90, col = '#ffd23f') => Tx(0, 0, txt, size, col, { stroke: INK, sw: 9 });
const badge = (txt, col = '#c1272d', fg = '#ffffff', size = 64) => { const w = txt.length * size * 0.62 + 80; return R(-w / 2, -size * 1.1, w, size * 2.2, col, { r: 24, sw: 6 }) + Tx(0, size * 0.36, txt, size, fg); };

// ------------------------------------------------------------------ cast (Moroccan skin tones, assets/formats/pays/pays.json)
const SK = ['#d9a878', '#c98d5e', '#f2c09c', '#b0703f'];
const FLAGTEE = { type: 'tee', color: '#c1272d', flag: 'ma' }, FLAGSHORT = { type: 'shorts', color: '#c1272d' };
const hero = (age, top, bottom, o = {}) => ({ age, gender: 'm', skin: '#c98d5e', hair: { style: 'curly', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff', ...o });
const A = {
  bebe: hero('baby', { type: 'long', color: '#fff3c4', emblem: 'star', emblemColor: '#006233' }, { type: 'pants', color: '#fff3c4' }),
  p3: hero('baby', { type: 'tee', color: '#ffd23f', emblem: 'star', emblemColor: '#c1272d' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#3d8bff', emblem: 'star', emblemColor: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }),
  kTowel: hero('kid', { type: 'tee', color: '#ffffff', stripes: '#7fd3ff' }, { type: 'shorts', color: '#7fd3ff' }),
  kRed: hero('kid', { type: 'tee', color: '#c1272d', emblem: 'star', emblemColor: '#006233' }, { type: 'shorts', color: '#ffffff' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  t: hero('teen', { type: 'hoodie', color: '#006233' }),
  tSuit: hero('teen', { type: 'blazer', color: '#1f2a52', shirt: '#ffffff', tie: true, tieColor: '#c1272d' }),
  tDoc: hero('teen', { type: 'long', color: '#ffffff' }, { type: 'pants', color: '#1f2a52' }),
  t18: hero('teen', { type: 'blazer', color: '#2b3150', shirt: '#ffffff', tie: false }),
  tGrey: hero('teen', { type: 'hoodie', color: '#5a6070' }),
  mere: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'hijab', color: '#e0866a' }, top: { type: 'dress', color: '#006233', stripes: '#ffd23f', sleeves: 'long' }, bottom: { type: 'skirt', color: '#006233' }, shoes: '#ffd23f' },
  mereF: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'hijab', color: '#006233' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#b0703f', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: { type: 'shirt', color: '#e9e4d8' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  pereF: { age: 'adult', gender: 'm', build: 'big', skin: '#b0703f', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  jedda: { age: 'senior', gender: 'f', skin: '#c98d5e', hair: { style: 'hijab', color: '#ffffff' }, top: { type: 'dress', color: '#7b3fe4', stripes: '#ffd23f', sleeves: 'long' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#ffd23f' },
  jeddaF: { age: 'senior', gender: 'f', skin: '#c98d5e', hair: { style: 'hijab', color: '#ffffff' }, top: FLAGTEE, bottom: { type: 'skirt', color: '#c1272d' }, shoes: '#ffffff' },
  oncle: { age: 'adult', gender: 'm', skin: '#d9a878', hair: { style: 'short', color: '#3b2314' }, beard: true, top: { type: 'long', color: '#f4efe6', stripes: '#d9c7a3' }, bottom: { type: 'pants', color: '#f4efe6' }, shoes: '#ffd23f' },
  nurse: { age: 'adult', gender: 'f', skin: '#f2c09c', hair: { style: 'ponytail', color: '#3b2314' }, top: { type: 'shirt', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'long', 'bob', 'ponytail', 'bun', 'hijab'], HC = ['#1b1210', '#2a1a12', '#3b2314', '#4a2c1a'];
const COLS = ['#c1272d', '#006233', '#ffd23f', '#3d8bff', '#ff6b9a', '#7b3fe4', '#3dc9a5', '#f2a33a'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['long', 'bob', 'ponytail', 'bun', 'hijab'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: st === 'hijab' ? COLS[Math.floor(r(6) * 8)] : HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.45,
    top: fem ? { type: r(4) < 0.5 ? 'dress' : 'tee', color: c, stripes: COLS[Math.floor(r(7) * 8)], sleeves: 'short' } : { type: r(4) < 0.5 ? 'tee' : 'shirt', color: c }, bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const tata = (i) => ({ ...pp(i), gender: 'f', hair: { style: i % 2 ? 'hijab' : 'bun', color: COLS[i % 8] }, top: { type: 'dress', color: COLS[(i + 3) % 8], stripes: '#ffd23f', sleeves: 'long' }, bottom: { type: 'skirt', color: COLS[(i + 3) % 8] }, beard: false });
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y, k)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false, talk: o.talk }); k++; } return s; };

// ------------------------------------------------------------------ local props
const steam = (x, y, u, n = 3, h = 120, w = 9) => { let s = ''; for (let i = 0; i < n; i++) { const a = (u * 0.6 + i / n) % 1; s += `<path d="M${x + (i - 1) * 40},${y - a * h}q-18,-25 0,-50q18,-25 0,-50" fill="none" stroke="#ffffff" stroke-width="${w}" stroke-linecap="round" opacity="${(0.7 * (1 - a)).toFixed(2)}"/>`; } return s; };
// Moroccan living room: green zellige band, long red banquettes, a lantern
const salonMA = (u, o = {}) => { let s = D.salon(u, { wall: o.wall || '#fff4e0', wall2: '#f6e2bf', sofa: o.sofa || '#c1272d' });
  s += R(-300, 760, 1680, 70, '#006233', { stroke: false }) + [...Array(14)].map((_, i) => Pa(`M${-280 + i * 120},795l30,-26l30,26l-30,26Z`, '#ffd23f', { sw: 3 })).join('') + Li('M-300,760H1380M-300,830H1380', INK, 4);
  if (o.lantern !== false) s += Li('M960,-300V200', INK, 4) + G('translate(960,260)', Pa('M-50,-60H50L70,0L50,80H-50L-70,0Z', '#e0a840', { sw: 5 }) + Pa('M-30,-40H30L44,0L30,60H-30L-44,0Z', '#fff3c4', { stroke: false, op: 0.9 }) + Pa('M-30,-60L0,-100L30,-60Z', '#e0a840', { sw: 4 })) + Ci(960, 270, 140, '#fff3c4', { stroke: false, op: 0.18 });
  return s; };
const teapot = (k = 1, tilt = 0) => G(`rotate(${tilt}) scale(${k})`, Pa('M-70,40Q-90,-40 -40,-70H40Q90,-40 70,40Z', '#c9ced8', { sw: 5 }) + El(0, 40, 75, 14, '#9aa3b5', { sw: 4 }) + Pa('M-40,-70Q-30,-110 0,-115Q30,-110 40,-70Z', '#c9ced8', { sw: 5 }) + Ci(0, -122, 9, '#9aa3b5', { sw: 3 }) + Pa('M70,0Q130,-10 150,-70L160,-64Q145,10 74,24Z', '#c9ced8', { sw: 4 }) + Pa('M-70,-30Q-130,-20 -110,30Q-95,40 -72,20', 'none', { sw: 8 }) + [...Array(3)].map((_, i) => Ci(-40 + i * 40, -10, 8, '#e0a840', { sw: 2 })).join(''));
const SPOUT = (x, y, k, tilt) => { const a = tilt * Math.PI / 180, px = 155 * k, py = -68 * k; return [x + px * cos(a) - py * sin(a), y + px * sin(a) + py * cos(a)]; };
const glass = (x, y, k = 1, fill = 0.8, foam = true, sugar = 0) => G(`translate(${x},${y}) scale(${k})`, (fill > 0 ? Pa(`M${-38 + (1 - fill) * 4},${60 - fill * 120}H${38 - (1 - fill) * 4}L32,60H-32Z`, '#c8741e', { stroke: false, op: 0.9 }) : '') + (foam && fill > 0 ? El(0, 60 - fill * 120, 36, 8, '#f6e2bf', { stroke: false }) : '') +
  [...Array(Math.floor(sugar))].map((_, i) => R(-30 + (i % 3) * 22, 36 - Math.floor(i / 3) * 22, 20, 20, '#ffffff', { r: 3, sw: 2 })).join('') + Pa('M-42,-62H42L34,62H-34Z', 'none', { sw: 5 }) + Pa('M-40,-30H40', 'none', { sw: 2, stroke: '#e0a840' }) + Li('M-30,-50L-26,40', '#ffffff', 5, ' opacity="0.6"'));
const pourStream = (x0, y0, x1, y1, u, w = 10) => `<path d="M${x0},${y0}Q${x0 + 10},${(y0 + y1) / 2} ${x1},${y1}" fill="none" stroke="#c8741e" stroke-width="${w}" stroke-linecap="round" stroke-dasharray="30 6" stroke-dashoffset="${-u * 300}"/>`;
const khamsa = (k = 1) => G(`scale(${k})`, Pa('M-40,60Q-60,0 -50,-40Q-50,-70 -40,-70Q-28,-70 -28,-40V-70Q-28,-95 -14,-95Q0,-95 0,-70V-95Q0,-110 14,-110Q28,-110 28,-95V-70Q28,-90 40,-90Q52,-90 52,-60V0Q60,-20 70,-14Q76,-8 60,30Q40,70 -40,60Z', '#ffd23f', { sw: 5 }) + El(6, -4, 26, 14, '#ffffff', { sw: 3 }) + Ci(6, -4, 8, '#3d8bff', { stroke: false }) + Li('M6,-140V-105', INK, 3));
const tajine = (x, y, k = 1, u = 0, open = 0) => G(`translate(${x},${y}) scale(${k})`, El(0, 10, 200, 40, '#b5532a', { sw: 6 }) + Pa('M-160,0Q-150,-40 0,-50Q150,-40 160,0Z', '#e0a840', { sw: 4 }) + [[-90, -20], [-20, -40], [60, -24], [110, -10]].map(([a, b], i) => Ci(a, b, 22, i % 2 ? '#3c9a52' : '#f77f00', { sw: 3 })).join('') + G(`translate(0,${-open * 160}) rotate(${open * -10})`, Pa('M-170,0Q-90,-40 -20,-200H20Q90,-40 170,0Z', '#d2693a', { sw: 6 }) + Ci(0, -210, 22, '#d2693a', { sw: 5 }) + Li('M-150,-10Q0,-40 150,-10', '#ffd23f', 6)) + (open > 0.3 ? steam(0, -60, u, 3, 160, 10) : ''));
const breadPiece = (rot = 0, k = 1) => G(`rotate(${rot}) scale(${k})`, Pa('M-40,-20Q0,-46 40,-20L30,26Q0,40 -30,26Z', '#e8b56a', { sw: 4 }) + Ci(-10, -4, 3, '#a86f2c', { stroke: false }) + Ci(12, 6, 3, '#a86f2c', { stroke: false }));
const hammam = (u) => { let s = R(-300, -300, 1680, 2600, '#bfe0ea', { stroke: false }); for (let y = -300; y < 1100; y += 90) for (let x = -300; x < 1400; x += 90) s += R(x + 3, y + 3, 84, 84, (x / 90 + y / 90) % 2 ? '#9fd0de' : '#cfeaf2', { stroke: false }); s += R(-300, 1100, 1680, 1400, '#e8e0cf', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + Pa('M140,600Q540,300 940,600V1100H140Z', '#7fb8c8', { sw: 6, op: 0.7 }); for (let i = 0; i < 7; i++) { const a = (u * 0.15 + i / 7) % 1; s += El(100 + (i * 173) % 900, 1300 - a * 1100, 220, 90, '#ffffff', { stroke: false, op: 0.35 * (1 - a) }); } return s; };
const kessa = (rot = 0) => G(`rotate(${rot})`, R(-40, -60, 80, 120, '#1d1a26', { r: 20, sw: 4 }) + [...Array(5)].map((_, i) => Li(`M-30,${-45 + i * 22}H30`, '#3a3f52', 3)).join(''));
const flood = (lvl) => lvl > 0 ? Pa(`M-300,${1600 - lvl * 300}Q0,${1580 - lvl * 300} 300,${1600 - lvl * 300}T900,${1600 - lvl * 300}T1500,${1600 - lvl * 300}V2400H-300Z`, '#c8741e', { stroke: false, op: 0.75 }) : '';
const luggage = (u, n = 9) => { let s = ''; for (let i = 0; i < n; i++) { const w = 160 + (i * 37) % 120, h = 70 + (i * 23) % 50, x = -w / 2 + ((i * 53) % 60 - 30), y = -i * 72 - h; s += G(`rotate(${sin(u * 3 + i) * (1 + i * 0.4)} 0 ${y})`, R(x, y, w, h, ['#3d8bff', '#ffd23f', '#c1272d', '#7b3fe4', '#3dc9a5', '#f2a33a', '#ff6b9a'][i % 7], { r: 10, sw: 5 })); } return Li('M-150,0H150', INK, 6) + s + Li(`M-120,0L-60,${-n * 72}M120,0L60,${-n * 72}`, '#7a5a3a', 4); };
const carBack = (x, y, k, u) => G(`translate(${x},${y}) scale(${k})`, R(-200, -160, 400, 160, '#ffffff', { r: 30, sw: 6 }) + Pa('M-150,-160L-110,-260H110L150,-160Z', '#bfe6ff', { sw: 6 }) + R(-190, -80, 60, 30, '#e53935', { r: 6, sw: 3 }) + R(130, -80, 60, 30, '#e53935', { r: 6, sw: 3 }) + R(-60, -60, 120, 34, '#ffd23f', { r: 4, sw: 3 }) + Tx(0, -34, 'MA', 26, INK) + R(-180, 0, 70, 40, '#2b2f3a', { r: 8, stroke: false }) + R(110, 0, 70, 40, '#2b2f3a', { r: 8, stroke: false }) + G('translate(0,-262)', luggage(u, 10)));
const tv = (x, y, k = 1, inner = '') => G(`translate(${x},${y}) scale(${k})`, R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + `<clipPath id="tvc"><rect x="-235" y="-145" width="470" height="290" rx="8"/></clipPath><rect x="-235" y="-145" width="470" height="290" rx="8" fill="#4caf6a"/><g clip-path="url(#tvc)">${inner}</g>` + Li('M-60,170L-90,230M60,170L90,230', INK, 10));
const greyRoom = (u) => D.chambre(u, { night: true, dark: 0.35 }).replace(/#(ffd6e6|ffe2ad|fff1d6|ffd9ec|f9d5e5|ffe0ef)/gi, '#c9ccd4');
const rainWindow = (x, y, w, h, u) => `<clipPath id="rw"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath>` + R(x, y, w, h, '#5d6778', { sw: 8 }) + `<g clip-path="url(#rw)">${S.rain(u, true, 40)}</g>` + Li(`M${x + w / 2},${y}V${y + h}M${x},${y + h / 2}H${x + w}`, INK, 8);
const msemen = (k = 1) => G(`scale(${k})`, R(-60, -50, 120, 100, '#e8b56a', { r: 12, sw: 4 }) + Li('M-40,-20H40M-40,10H40', '#c98b3a', 3));
const amlou = (k = 1) => G(`scale(${k})`, R(-40, -60, 80, 110, '#8a5232', { r: 12, sw: 4 }) + R(-46, -76, 92, 26, '#e0a840', { r: 6, sw: 4 }) + R(-30, -20, 60, 34, '#fff3c4', { r: 4, stroke: false }) + Tx(0, 4, 'AMLOU', 16, INK));
const olives = (k = 1) => G(`scale(${k})`, R(-45, -70, 90, 130, '#bfe6ff', { r: 16, sw: 4, op: 0.9 }) + R(-50, -86, 100, 24, '#c1272d', { r: 6, sw: 4 }) + [...Array(8)].map((_, i) => El(-22 + (i % 3) * 22, 40 - Math.floor(i / 3) * 30, 12, 9, '#5b7a2a', { sw: 2 })).join(''));
const voiceMsg = (x, y, k, u, play) => G(`translate(${x},${y}) scale(${k})`, R(-300, -60, 600, 120, '#d3f5c9', { r: 40, sw: 5 }) + Ci(-240, 0, 34, '#006233', { stroke: false }) + (play ? R(-252, -14, 8, 28, '#ffffff', { stroke: false }) + R(-236, -14, 8, 28, '#ffffff', { stroke: false }) : Pa('M-252,-18L-222,0L-252,18Z', '#ffffff', { stroke: false })) + [...Array(26)].map((_, i) => { const h = 8 + Math.abs(sin(i * 1.7 + (play ? u * 6 : 0))) * 34; return R(-190 + i * 15, -h / 2, 8, h, i < (play ? (u * 3) % 26 : 0) ? '#006233' : '#7d9b7a', { r: 4, stroke: false }); }).join('') + Tx(240, 14, '5:00', 34, INK));

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in Moroccan flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = salonMA(u, { lantern: false }) + S.bunting(150, MA, u) + S.wallFlag(270, 330, 540, 'ma', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(8, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance… ta grand-mère t'a déjà accroché une petite main de Fatma. Au cas où. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 960, 1.0], to: [480, 1000, 1.15] }, draw(u, sh) {
    let s = D.maternite(u);
    const hung = u > sh.w('main de Fatma') - 0.2, wink = u > sh.w('Au cas où') - 0.1;
    s += R(160, 1180, 360, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 340, y: 1200, scale: 1.4, t: u, expr: 'sleepy' });
    s += ch(A.jedda, { x: 700, y: 1320, scale: 1.8, t: u, expr: wink ? 'smug' : 'happy', pose: hung ? (wink ? 'point' : 'reach') : 'idle', flip: true });
    if (hung) s += G(`translate(340,${1000 + sin(u * 3) * 6}) rotate(${sin(u * 2.4) * 8})`, khamsa(1.1));
    if (wink) s += PopAt(u, sh.w('Au cas où') - 0.1, 760, 620, bubble('Au cas où…', 0.8, 54, 40));
    return s; } },
  // 3 · « À 3 ans, tu bois ton premier thé à la menthe. Il y a plus de sucre que de thé. »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [620, 1060, 1.2] }, draw(u, sh) {
    let s = salonMA(u);
    const t0 = sh.w('plus de sucre') - 0.3, n = u < t0 ? 1 : 1 + Math.min(9, Math.floor((u - t0) * 6));
    s += ch(A.p3, { x: 330, y: 1300, scale: 2.1, t: u, expr: n > 6 ? 'shocked' : 'love', pose: 'sit', shadow: false }) + R(100, 1300, 900, 40, '#a0703f', { r: 10, sw: 5 }) + R(140, 1340, 30, 160, '#7a5a3a', { sw: 4 }) + R(930, 1340, 30, 160, '#7a5a3a', { sw: 4 });
    s += G('translate(820,1210)', teapot(0.9)) + glass(620, 1238, 1.0, n > 7 ? 0.25 : 0.7, true, n);
    if (u > t0) { for (let i = 0; i < 2; i++) { const a = ((u - t0) * 3 + i * 0.5) % 1; s += R(600, 700 + a * 470, 36, 36, '#ffffff', { r: 4, sw: 3 }); } }
    s += PopAt(u, t0, 620, 560, badge(`SUCRE ×${n}`, '#ffffff', '#c1272d', 60));
    return s; } },
  // 4 · « À 5 ans, tu apprends que le pain, c'est une cuillère. Le tajine se mange avec les doigts. Et ta mère te rappelle : Bismillah d'abord ! »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1040, 1.1] }, draw(u, sh) {
    let s = salonMA(u);
    const op = clamp((u - sh.w('Le tajine') + 0.3) / 0.6), dip = u > sh.w('cuillère') - 0.2, bis = u > sh.w('Et ta mère') - 0.1;
    s += ch(A.k, { x: 300, y: 1260, scale: 1.9, t: u, expr: bis ? 'worried' : 'love', pose: 'sit', shadow: false });
    s += ch(A.mere, { x: 820, y: 1280, scale: 1.9, t: u, expr: bis ? 'serious' : 'happy', pose: bis ? 'point' : 'idle', flip: true, talk: bis });
    s += R(80, 1300, 920, 40, '#a0703f', { r: 10, sw: 5 }) + tajine(560, 1290, 0.85, u, op);
    if (dip) { const a = clamp((u - sh.w('cuillère') + 0.2) / 0.5); s += G(`translate(${400 + a * 90},${1110 + a * 120})`, breadPiece(-30, 1.1)); }
    s += PopAt(u, sh.w('le pain') - 0.1, 300, 600, badge('PAIN = CUILLÈRE', '#ffd23f', INK, 50));
    if (bis) s += PopAt(u, sh.w('Bismillah') - 0.2, 720, 680, bubble('Bismillah d\'abord !', 0.85, 58, 60));
    return s; } },
  // 5 · « À 7 ans, ta mère t'emmène au hammam. Elle te frotte si fort avec le gant que tu changes de couleur. »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [480, 1000, 1.12], shake: 3 }, draw(u, sh) {
    let s = hammam(u);
    const rub = u > sh.w('Elle te frotte') - 0.1, red = u > sh.w('changes de couleur') - 0.1;
    s += ch(red ? { ...A.kTowel, skin: '#ff6b6b' } : A.kTowel, { x: 380, y: 1380, scale: 2.1, t: u, expr: rub ? (red ? 'shocked' : 'cry') : 'happy', pose: rub ? 'hands_face' : 'idle', tilt: rub ? sin(u * 30) * 3 : 0 });
    s += ch({ ...A.mere, top: { type: 'tee', color: '#ffffff' }, bottom: { type: 'skirt', color: '#7fd3ff' } }, { x: 780, y: 1380, scale: 1.95, t: u, expr: 'serious', pose: rub ? 'reach' : 'idle', flip: true });
    if (rub) { const h = AN(A.kTowel, 380, 1380, 2.1).head; s += G(`translate(${h[0] + 130 + sin(u * 28) * 60},${h[1] + 230 + cos(u * 28) * 30})`, kessa(sin(u * 28) * 20)); for (let i = 0; i < 3; i++) s += Li(`M${h[0] + 230},${h[1] + 160 + i * 50}h${80 + i * 20}`, '#ffffff', 7); }
    if (red) s += PopAt(u, sh.w('changes de couleur'), 380, 560, big('ROUGE !', 100, '#ff3b3b'));
    return s; } },
  // 6 · « À 9 ans, ton oncle verse le thé de très haut. Pas une goutte à côté. »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [600, 960, 1.08] }, draw(u, sh) {
    let s = salonMA(u);
    const hi = clamp((u - sh.w('de très haut') + 0.6) / 0.8), tilt = 35 * hi, tx = 700, ty = 1160 - hi * 420;
    s += ch(A.oncle, { x: 860, y: 1320, scale: 1.9, t: u, expr: 'smug', pose: hi > 0 ? 'hold_up' : 'idle', flip: true }) + ch(A.k, { x: 280, y: 1300, scale: 1.8, t: u, expr: 'love', pose: 'sit', shadow: false });
    s += R(80, 1300, 920, 40, '#a0703f', { r: 10, sw: 5 }) + glass(540, 1238, 1.0, 0.2 + hi * 0.6);
    s += G(`translate(${tx},${ty})`, teapot(0.85, -tilt)) ; if (hi > 0.4) { const [sx, sy] = SPOUT(tx, ty, 0.85, -tilt); s += pourStream(sx, sy, 548, 1185, u, 9); }
    s += PopAt(u, sh.w('Pas une goutte') - 0.1, 300, 600, badge('0 GOUTTE', '#006233', '#ffffff', 64));
    return s; } },
  // 7 · « Toi, tu essaies. Tu inondes le salon. »
  { at: 'Toi tu essaies', cam: { from: [540, 980, 1.05], to: [540, 1000, 1.1], shake: 4 }, draw(u, sh) {
    let s = salonMA(u);
    const fl = u > sh.w('Tu inondes') - 0.2, lvl = fl ? clamp((u - sh.w('Tu inondes') + 0.2) / 1.0) : 0, tilt = 45 + sin(u * 7) * 18;
    s += R(80, 1300, 920, 40, '#a0703f', { r: 10, sw: 5 }) + glass(540, 1238, 1.0, 0.15);
    s += ch(A.k, { x: 360, y: 1380, scale: 2.0, t: u, expr: fl ? 'scared' : 'serious', pose: 'hold_up', tilt: sin(u * 6) * 4 }) + ch(A.oncle, { x: 880, y: 1320, scale: 1.85, t: u, expr: fl ? 'shocked' : 'happy', pose: fl ? 'hands_face' : 'idle', flip: true });
    const tx = 470, ty = 760; s += G(`translate(${tx},${ty})`, teapot(0.85, -tilt)); const [sx, sy] = SPOUT(tx, ty, 0.85, -tilt);
    s += pourStream(sx, sy, 760 + sin(u * 5) * 120, 1300, u, 12) + flood(lvl);
    if (fl) s += [0, 1, 2, 3].map(i => Ci(600 + i * 90 + sin(u * 4 + i) * 20, 1280 - ((u * 2 + i * 0.3) % 1) * 80, 12, '#c8741e', { sw: 2 })).join('') + PopAt(u, sh.w('le salon') - 0.1, 540, 520, big('SPLASH !', 100, '#ff6b6b'));
    return s; } },
  // 8 · « À 11 ans, chaque été, on part au bled en voiture. Trois mille kilomètres. Les bagages sur le toit sont plus hauts que la voiture. »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 900, 1.06] }, draw(u, sh) {
    let s = D.autoroute(u).replace('PARIS', 'TANGER').replace('300 km', '3 000 km');
    const big2 = u > sh.w('Les bagages') - 0.2;
    s += carBack(540, 1480, big2 ? 1.25 : 1.0, u);
    s += PopAt(u, sh.w('Trois mille') - 0.1, 780, 560, badge('3 000 KM', '#c1272d', '#ffffff', 60));
    if (big2) s += PopAt(u, sh.w('plus hauts') - 0.2, 860, 820, big('?!', 110, '#ffd23f'));
    return s; } },
  // 9 · « Ton père refuse de s'arrêter. Même pour faire pipi. Surtout en Espagne. »
  { at: 'Ton père refuse', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u, sh) {
    let s = D.carInside(u);
    const esp = u > sh.w('Surtout en Espagne') - 0.4, pipi = u > sh.w('Même pour') - 0.1;
    if (esp) { const a = clamp((u - sh.w('Surtout en Espagne') + 0.4) / 1.2); s += G(`translate(${560 + a * 500},${560 - a * 120}) scale(${0.6 + a * 0.8})`, Li('M0,60V220', INK, 10) + R(-160, -60, 320, 120, '#3d6fb0', { r: 12, sw: 5 }) + Tx(0, 18, 'ESPAÑA', 52, '#ffffff')); }
    s += CH(A.pere, { x: 380, y: 1280, scale: 1.9, t: u, expr: 'serious', talk: u < 1.2 }) + CH(A.k, { x: 740, y: 1300, scale: 1.75, t: u, expr: pipi ? 'scared' : 'worried', pose: pipi ? 'hands_face' : 'idle', tilt: pipi ? sin(u * 14) * 6 : 0 });
    s += D.dashboard() + PopAt(u, 0.2, 400, 620, bubble('On s\'arrête PAS.', 0.85, 60));
    if (pipi) s += PopAt(u, sh.w('pipi') - 0.1, 760, 820, bubble('Papa… pipi !', 0.7, 54, -40));
    return s; } },
  // 10 · « À 14 ans, le Maroc arrive en demi-finale de la Coupe du monde. Ta grand-mère, qui ne regarde jamais le foot, danse sur la table. »
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05], shake: 8 }, draw(u, sh) {
    let s = salonMA(u, { lantern: false });
    const semi = u > sh.w('demi-finale') - 0.2, gm = u > sh.w('Ta grand-mère') - 0.2, dance = u > sh.w('danse') - 0.2;
    s += tv(540, 560, 0.95, R(-235, -145, 470, 290, '#4caf6a', { stroke: false }) + Li('M-235,40H235', '#ffffff', 4) + (semi ? Tx(0, -40, 'DEMI-FINALE', 54, '#ffffff', { stroke: INK, sw: 5 }) + Tx(0, 60, 'MAROC !', 70, '#ffd23f', { stroke: INK, sw: 6 }) : Ci(0, 60, 14, '#ffffff', { sw: 3 })));
    const red = (i) => ({ ...pp(500 + i), top: { type: 'tee', color: '#c1272d', flag: i % 2 ? 'ma' : undefined, emblem: 'star', emblemColor: '#006233' } });
    s += crowd(u, [[1380, 1.5, 5, 40, 1040]], 500, { app: red, expr: semi ? 'laugh' : 'worried', pose: semi ? (k) => (Math.floor(u * 3) + k) % 2 ? 'cheer' : 'hold_up' : 'hands_face', skip: (x, y, k) => k === 2 });
    s += R(320, 1240, 440, 40, '#a0703f', { r: 8, sw: 5 }) + R(350, 1280, 26, 140, '#7a5a3a', { sw: 4 }) + R(704, 1280, 26, 140, '#7a5a3a', { sw: 4 });
    s += ch(A.jeddaF, { x: 540, y: gm ? 1236 : 1420, scale: 1.65, t: u * (dance ? 2.2 : 1), expr: dance ? 'laugh' : (gm ? 'happy' : 'neutral'), pose: dance ? (Math.floor(u * 4) % 2 ? 'cheer' : 'wave') : 'idle', tilt: dance ? sin(u * 10) * 8 : 0, shadow: false });
    if (semi) s += S.confetti(u, 50);
    if (dance) s += S.notes(820, 900, u, 4);
    return s; } },
  // 11 · « À 16 ans, tu vas à un mariage. Il dure trois jours. Le troisième jour, tu ne sais plus qui se marie. »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.fete(u, { wall: '#5a2340', wall2: '#6e2c4f', banner: 'MABROUK' }) + dim(0.15, '#ffb347');
    const d3 = u > sh.w('Le troisième') - 0.2, day = u < sh.w('trois jours') - 0.1 ? 1 : d3 ? 3 : 1 + Math.min(2, Math.floor((u - sh.w('trois jours')) * 1.6));
    const lift = sin(u * 3) * 10;
    s += G(`translate(540,${880 + lift})`, R(-240, 0, 480, 60, '#e0a840', { r: 10, sw: 6 }) + Pa('M-200,0Q-200,-300 0,-340Q200,-300 200,0Z', '#ffd23f', { sw: 6, op: 0.35 }));
    s += ch({ ...pp(60, 'adult', { gender: 'f', hair: { style: 'long', color: '#1b1210' } }), top: { type: 'dress', color: '#ffffff', stripes: '#e0a840', sleeves: 'long' }, bottom: { type: 'skirt', color: '#ffffff' } }, { x: 460, y: 880 + lift, scale: 1.2, t: u, expr: 'joy', pose: 'wave', shadow: false }) + ch(hero('adult', { type: 'blazer', color: '#ffffff', shirt: '#ffffff', tie: false }, { type: 'pants', color: '#ffffff' }, { hair: { style: 'short', color: '#1b1210' }, skin: '#d9a878' }), { x: 620, y: 880 + lift, scale: 1.2, t: u, expr: 'joy', pose: 'wave', shadow: false, flip: true });
    s += crowd(u, [[1200, 1.3, 4, 300, 780]], 620, { expr: 'laugh', pose: 'hold_up' }) + crowd(u, [[1320, 1.45, 4, -20, 1100]], 640, { expr: 'laugh', pose: (k) => (Math.floor(u * 4) + k) % 2 ? 'cheer' : 'wave', skip: (x) => Math.abs(x - 540) < 200 });
    s += ch(A.tSuit, { x: 540, y: 1520, scale: 1.8, t: u, expr: d3 ? 'sleepy' : 'happy', pose: d3 ? 'idle' : 'cheer', tilt: d3 ? 8 : 0 });
    if (u > sh.w('trois jours') - 0.2) s += G('translate(860,420)', badge(`JOUR ${day}`, '#ffd23f', INK, 56));
    if (d3) s += PopAt(u, sh.w('qui se marie') - 0.2, 540, 460, big('C\'est qui ?', 80, '#ffffff'));
    return s; } },
  // 12 · « À 17 ans, ta mère te présente à toutes ses copines : Il va être médecin. Tu n'as jamais dit que tu voulais être médecin. »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.08] }, draw(u, sh) {
    let s = salonMA(u, { sofa: '#006233' });
    const med = u > sh.w('Il va être') - 0.1, nev = u > sh.w('Tu n\'as jamais') - 0.1;
    s += crowd(u, [[1200, 1.4, 4, 40, 1040]], 700, { app: tata, expr: med ? 'love' : 'happy', pose: med ? 'hands_face' : 'idle' });
    s += ch(A.mere, { x: 800, y: 1400, scale: 1.9, t: u, expr: 'joy', pose: 'present', flip: true, talk: med && !nev });
    const app = med ? A.tDoc : A.t; s += ch(app, { x: 360, y: 1420, scale: 1.95, t: u, expr: nev ? 'shocked' : 'happy', pose: 'idle' });
    if (med) { const h = AN(app, 360, 1420, 1.95).head; s += Pa(`M${h[0] - 50},${h[1] + 150}Q${h[0]},${h[1] + 300} ${h[0] + 50},${h[1] + 150}`, 'none', { sw: 6, stroke: '#3a3f52' }) + Ci(h[0], h[1] + 300, 16, '#9aa3b5', { sw: 4 }); }
    if (med) s += PopAt(u, sh.w('Il va être') - 0.1, 720, 620, bubble('Il va être MÉDECIN !', 0.8, 56, 60));
    if (nev) s += PopAt(u, sh.w('Tu n\'as jamais'), 300, 820, big('MOI ?!', 90, '#ff6b6b'));
    return s; } },
  // 13 · « À 18 ans, tu pars étudier loin. Ta mère remplit ta valise : msemen, amlou, olives. Il n'y a plus de place pour tes vêtements. »
  { at: 'À 18 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 1020, 1.1] }, draw(u, sh) {
    let s = D.chambre(u);
    const ej = u > sh.w('Il n\'y a plus') - 0.1;
    s += ch(A.mere, { x: 840, y: 1330, scale: 1.85, t: u, expr: 'smug', pose: u > sh.w('remplit') - 0.2 ? 'present' : 'idle', flip: true }) + ch(A.t18, { x: 240, y: 1330, scale: 1.85, t: u, expr: ej ? 'shocked' : 'happy', pose: ej ? 'hands_face' : 'idle' });
    s += G('translate(540,1300)', R(-220, -40, 440, 160, '#006233', { r: 16, sw: 6 }) + Pa('M-220,-40L-200,-200H200L220,-40Z', '#0a7a42', { sw: 6 }));
    s += PopAt(u, sh.w('msemen') - 0.1, 450, 1220, msemen(0.9)) + PopAt(u, sh.w('amlou') - 0.1, 560, 1200, amlou(1.0)) + PopAt(u, sh.w('olives') - 0.1, 650, 1210, olives(0.9));
    if (ej) { const a = clamp((u - sh.w('Il n\'y a plus') + 0.1) / 1.0); [['#3d8bff', -1], ['#ffd23f', 1], ['#ff6b9a', -0.4]].forEach(([c, d], i) => { s += G(`translate(${540 + d * a * 380},${1180 - sin(a * 3.14) * 380 - i * 30}) rotate(${a * 300 * d})`, R(-50, -40, 100, 80, c, { r: 8, sw: 4 }) + R(-70, -40, 30, 50, c, { sw: 4 }) + R(40, -40, 30, 50, c, { sw: 4 })); }); s += PopAt(u, sh.w('place') - 0.1, 540, 560, badge('PLUS DE PLACE', '#c1272d', '#ffffff', 54)); }
    return s; } },
  // 14 · « Là-bas, ton thé n'a pas de mousse. Ton pain n'a pas de goût. Et personne ne te dit bsahtek quand tu manges. »
  { at: 'Là-bas', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 1000, 1.08] }, draw(u, sh) {
    let s = greyRoom(u) + rainWindow(620, 380, 340, 400, u) + dim(0.12, '#3a4258');
    s += ch(A.tGrey, { x: 330, y: 1330, scale: 2.0, t: u, expr: 'sad', pose: 'sit' }) + R(120, 1340, 760, 30, '#8a8f9c', { sw: 5 });
    s += PopAt(u, sh.w('mousse') - 0.3, 560, 1275, glass(0, 0, 0.9, 0.6, false)) + PopAt(u, sh.w('Ton pain') - 0.1, 740, 1300, R(-60, -60, 120, 70, '#f4efe6', { r: 12, sw: 4 }) + Tx(0, -10, 'bof', 30, '#9aa3b5'));
    if (u > sh.w('Et personne') - 0.1) s += PopAt(u, sh.w('bsahtek') - 0.4, 600, 720, `<g opacity="0.75">${bubble('« Bsahtek ! »', 0.8, 54, -60)}</g>` + Li('M-180,30L180,-30', '#ff3b3b', 9));
    s += S.rain(u, true, 18).replace(/opacity="0.65"/g, 'opacity="0.25"');
    return s; } },
  // 15 · « Un soir, tu essaies de verser le thé de haut, comme ton oncle. Pas une goutte à côté. »
  { at: 'Un soir', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 960, 1.12] }, draw(u, sh) {
    let s = D.chambre(u, { night: true, dark: 0.25 }) + S.spotlight(540, 400, 1400, 260, 0.2);
    const hi = clamp((u - sh.w('de haut') + 0.6) / 1.0), tilt = 35 * hi, perfect = u > sh.w('Pas une goutte') - 0.1, tx = 690, ty = 1120 - hi * 400;
    s += ch(A.t, { x: 830, y: 1400, scale: 1.95, t: u, expr: perfect ? 'joy' : 'serious', pose: 'hold_up', flip: true }) + R(140, 1300, 560, 36, '#a0703f', { r: 8, sw: 5 }) + glass(420, 1238, 1.0, 0.2 + hi * 0.6);
    s += G(`translate(${tx},${ty})`, teapot(0.85, -tilt)); if (hi > 0.4) { const [sx, sy] = SPOUT(tx, ty, 0.85, -tilt); s += pourStream(sx, sy, 428, 1185, u, 9); }
    if (perfect) s += PopAt(u, sh.w('Pas une goutte') - 0.1, 400, 600, badge('0 GOUTTE', '#006233', '#ffffff', 64)) + S.confetti(u, 16);
    return s; } },
  // 16 · « Tu prends une photo. Tu l'envoies au groupe de la famille. »
  { at: 'Tu prends une photo', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = D.phoneUI(u);
    const sent = u > sh.w('Tu l\'envoies') - 0.1;
    let inner = R(140, 200, 800, 1520, '#efe7dc', { stroke: false });
    if (!sent) inner += R(140, 200, 800, 1520, '#3a2a20', { stroke: false }) + glass(540, 960, 3.2, 0.8) + Ci(540, 1560, 60, '#ffffff', { sw: 6 });
    else inner += R(140, 200, 800, 130, '#006233', { stroke: false }) + Tx(540, 285, 'Famille ❤ Maroc', 48, '#ffffff', { font: 'sans-serif' }) + G(`translate(${640 - (1 - pop(u, sh.w('Tu l\'envoies'))) * 200},760)`, R(-220, -260, 440, 520, '#d3f5c9', { r: 30, sw: 5 }) + R(-190, -230, 380, 400, '#3a2a20', { r: 16, stroke: false }) + glass(0, -30, 2.2, 0.8) + Tx(110, 220, '✓✓ 20:14', 30, '#3d8bff', { font: 'sans-serif' }));
    s += `<clipPath id="ph"><rect x="140" y="200" width="800" height="1520" rx="60"/></clipPath><g clip-path="url(#ph)">${inner}</g>`;
    const fl = u - sh.w('photo'); if (fl > 0 && fl < 0.3) s += R(-300, -300, 1680, 2600, '#ffffff', { stroke: false, op: (0.3 - fl) / 0.3 });
    return s; } },
  // 17 · « Trente secondes plus tard : quarante messages. Ta grand-mère t'envoie un vocal de cinq minutes. »
  { at: 'Trente secondes', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.phoneUI(u);
    const t0 = sh.w('quarante') - 0.4, n = u < t0 ? 0 : Math.min(40, Math.floor((u - t0) * 40)), vm = u > sh.w('un vocal') - 0.2;
    let inner = R(140, 200, 800, 1520, '#efe7dc', { stroke: false }) + R(140, 200, 800, 130, '#006233', { stroke: false }) + Tx(540, 285, 'Famille ❤ Maroc', 48, '#ffffff', { font: 'sans-serif' });
    const msgs = ['Machallah !!', 'Bravo mon fils', 'Comme ton oncle 😂', 'Tu manges bien ?', 'Envoie ton adresse', 'Reviens l\'été !', 'Qui t\'a appris ?', 'Le verre est propre ?'];
    const shown = vm ? 3 : Math.min(8, Math.ceil(n / 5));
    for (let i = 0; i < shown; i++) inner += G(`translate(${i % 2 ? 600 : 460},${1500 - (shown - 1 - i) * 130 - (vm ? 560 : 0)})`, R(-250, -48, 500, 96, '#ffffff', { r: 30, sw: 4 }) + Tx(0, 14, msgs[i], 34, INK, { font: 'sans-serif' }));
    if (vm) inner += voiceMsg(540, 1260, 1.15, u, u > sh.w('cinq minutes')) + Tx(300, 1170, 'Jedda', 32, '#006233', { font: 'sans-serif' });
    s += `<clipPath id="ph"><rect x="140" y="200" width="800" height="1520" rx="60"/></clipPath><g clip-path="url(#ph)">${inner}</g>`;
    if (n > 0) s += G('translate(900,240)', Ci(0, 0, 70, '#ff3b3b', { sw: 6 }) + Tx(0, 24, String(n), 64, '#ffffff'));
    return s; } },
  // 18 · « Elle ne dit qu'une chose, en boucle : Reviens vite, mon fils. »
  { at: 'Elle ne dit', trans: 'white', cam: { from: [540, 980, 1.05], to: [540, 920, 1.18] }, draw(u, sh) {
    let s = D.chambre(u, { night: true, dark: 0.3 }) + S.wallFlag(330, 330, 420, 'ma', u) + S.spotlight(540, 600, 1400, 260, 0.25);
    const h = AN(A.t, 540, 1360, 2.1).head, rv = u > sh.w('Reviens') - 0.2;
    s += ch(A.t, { x: 540, y: 1360, scale: 2.1, t: u, expr: rv ? 'love' : 'sad', pose: 'hold', holdR: G('scale(0.42)', S.phone({ screenColor: '#d3f5c9' })) });
    if (rv) { const a = (u * 0.8) % 1; s += S.tear(h[0] - 50, h[1] + 20 + a * 60, 1.4) + S.tear(h[0] + 50, h[1] + 20 + ((a + 0.5) % 1) * 60, 1.4) + PopAt(u, sh.w('Reviens') - 0.1, 540, 720, bubble('Reviens vite, mon fils ❤', 0.8, 54, 0)); }
    else s += PopAt(u, 0.1, 540, 720, voiceMsg(0, 0, 0.9, u, true));
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', MA3[i % 2], { sw: 4.5 })}</g>`); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'sparkle', at: 'main de Fatma', gain: -26 }, { shot: 2, name: 'pop', at: 'Au cas où', gain: -28 },
    { shot: 3, name: 'pop', at: 'premier thé', gain: -28 }, { shot: 3, name: 'pop', at: 'plus de sucre', gain: -26 }, { shot: 3, name: 'pop', at: 'que de thé', gain: -26 },
    { shot: 4, name: 'pop', at: 'le pain', gain: -26 }, { shot: 4, name: 'pop', at: 'Le tajine', gain: -28 }, { shot: 4, name: 'ding', at: 'Bismillah', gain: -26 },
    { shot: 5, name: 'whoosh', at: 'Elle te frotte', gain: -28 }, { shot: 5, name: 'whoosh', at: 'si fort', gain: -28 }, { shot: 5, name: 'boom', at: 'changes de couleur', gain: -30 },
    { shot: 6, name: 'riser', at: 'verse', gain: -30 }, { shot: 6, name: 'sparkle', at: 'Pas une goutte', gain: -26 },
    { shot: 7, name: 'waves', at: 'Tu inondes', gain: -26 }, { shot: 7, name: 'crack', at: 'le salon', gain: -30 },
    { shot: 8, name: 'engine', at: 0, gain: -28 }, { shot: 8, name: 'pop', at: 'Trois mille', gain: -26 }, { shot: 8, name: 'boom', at: 'Les bagages', gain: -30 },
    { shot: 9, name: 'engine', at: 0, gain: -32 }, { shot: 9, name: 'pop', at: 'pipi', gain: -28 }, { shot: 9, name: 'whoosh', at: 'Surtout en Espagne', gain: -26 }, { shot: 9, name: 'horn', at: 'Espagne', gain: -30 },
    { shot: 10, name: 'cheer', at: 'demi-finale', gain: -24 }, { shot: 10, name: 'boom', at: 'demi-finale', gain: -30 }, { shot: 10, name: 'cheer', at: 'danse', gain: -30 },
    { shot: 11, name: 'cheer', at: 0.1, gain: -30 }, { shot: 11, name: 'pop', at: 'trois jours', gain: -26 }, { shot: 11, name: 'pop', at: 'Le troisième', gain: -26 },
    { shot: 12, name: 'pop', at: 'Il va être', gain: -26 }, { shot: 12, name: 'sparkle', at: 'médecin', gain: -28 }, { shot: 12, name: 'boom', at: 'Tu n\'as jamais', gain: -32 },
    { shot: 13, name: 'pop', at: 'msemen', gain: -26 }, { shot: 13, name: 'pop', at: 'amlou', gain: -26 }, { shot: 13, name: 'pop', at: 'olives', gain: -26 }, { shot: 13, name: 'whoosh', at: 'Il n\'y a plus', gain: -26 },
    { shot: 14, name: 'wind', at: 0, gain: -28 },
    { shot: 15, name: 'riser', at: 0.3, gain: -30 }, { shot: 15, name: 'sparkle', at: 'Pas une goutte', gain: -26 },
    { shot: 16, name: 'shutter', at: 'photo', gain: -24 }, { shot: 16, name: 'whoosh', at: 'Tu l\'envoies', gain: -28 },
    { shot: 17, name: 'ding', at: 'quarante', gain: -26 }, { shot: 17, name: 'ding', at: 'messages', gain: -28 }, { shot: 17, name: 'ding', at: 'Ta grand-mère', gain: -28 }, { shot: 17, name: 'pop', at: 'un vocal', gain: -26 },
    { shot: 18, name: 'pad', at: 0, gain: -30 }, { shot: 18, name: 'sparkle', at: 'Reviens', gain: -30 },
  ],
};
