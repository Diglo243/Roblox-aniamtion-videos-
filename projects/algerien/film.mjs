// « Pourquoi c'est horrible de naître Algérien » — 20 shots, 2D classic style (Ivoirien / Camerounais / Congolais), ~66 s.
// Country rule (CLAUDE.md): intro family in Algerian flag t-shirts + green shorts, Algerian skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/algerien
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
const DZ = ['#006233', '#ffffff', '#d21034'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const big = (txt, size = 90, col = '#ffd23f') => Tx(0, 0, txt, size, col, { stroke: INK, sw: 9 });

// ------------------------------------------------------------------ cast (Algerian skin tones, assets/formats/pays/pays.json)
const SK = ['#d9a878', '#c98d5e', '#f2c09c', '#b0703f'];
const FLAGTEE = { type: 'tee', color: '#006233', flag: 'dz' }, FLAGSHORT = { type: 'shorts', color: '#006233' };
const hero = (age, top, bottom) => ({ age, gender: 'm', skin: '#c98d5e', hair: { style: 'short', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#fff3c4', emblem: 'star', emblemColor: '#d21034' }, { type: 'pants', color: '#fff3c4' }),
  p3: hero('baby', { type: 'tee', color: '#ffd23f', emblem: 'star', emblemColor: '#d21034' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#3d8bff', emblem: 'star', emblemColor: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }),
  kDZ: hero('kid', { type: 'tee', color: '#006233', emblem: 'star', emblemColor: '#d21034' }, { type: 'shorts', color: '#ffffff' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  t: hero('teen', { type: 'hoodie', color: '#006233' }),
  tSum: hero('teen', { type: 'tee', color: '#ffffff', emblem: 'star', emblemColor: '#d21034' }, { type: 'shorts', color: '#3d8bff' }),
  t18: hero('teen', { type: 'blazer', color: '#2b3150', shirt: '#ffffff', tie: false }),
  tGrey: hero('teen', { type: 'hoodie', color: '#5a6070' }),
  mere: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'hijab', color: '#2f8f6a' }, top: { type: 'dress', color: '#7b3fe4', stripes: '#ffd23f', sleeves: 'long' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#3e2723' },
  mereF: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'hijab', color: '#ffffff' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#b0703f', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: { type: 'shirt', color: '#e9e4d8' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  pereF: { age: 'adult', gender: 'm', build: 'big', skin: '#b0703f', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  tante: { age: 'adult', gender: 'f', build: 'big', skin: '#c98d5e', hair: { style: 'bun', color: '#2a1a12' }, top: { type: 'dress', color: '#ff6b9a', stripes: '#ffd23f', sleeves: 'short' }, bottom: { type: 'skirt', color: '#ff6b9a' }, shoes: '#ffd23f' },
  nurse: { age: 'adult', gender: 'f', skin: '#f2c09c', hair: { style: 'ponytail', color: '#3b2314' }, top: { type: 'shirt', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'long', 'bob', 'ponytail', 'bun', 'hijab'], HC = ['#1b1210', '#2a1a12', '#3b2314', '#4a2c1a'];
const COLS = ['#006233', '#d21034', '#ffd23f', '#3d8bff', '#ff6b9a', '#7b3fe4', '#3dc9a5', '#f2a33a'];
function pp(i, age = 'adult', o = {}) { // relatives / neighbours — Algerian skin tones
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['long', 'bob', 'ponytail', 'bun', 'hijab'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: st === 'hijab' ? COLS[Math.floor(r(6) * 8)] : HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.45,
    top: fem ? { type: r(4) < 0.5 ? 'dress' : 'tee', color: c, stripes: COLS[Math.floor(r(7) * 8)], sleeves: 'short' } : { type: r(4) < 0.5 ? 'tee' : 'shirt', color: c }, bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y, k)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false, talk: o.talk }); k++; } return s; };

// ------------------------------------------------------------------ local props
const steam = (x, y, u, n = 3, h = 120) => { let s = ''; for (let i = 0; i < n; i++) { const a = (u * 0.6 + i / n) % 1; s += `<path d="M${x + (i - 1) * 40},${y - a * h}q-18,-25 0,-50q18,-25 0,-50" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="${(0.7 * (1 - a)).toFixed(2)}"/>`; } return s; };
const couscous = (x, y, k = 1, u = 0) => G(`translate(${x},${y}) scale(${k})`, El(0, 10, 260, 60, '#d9c7a3', { sw: 6 }) + El(0, 0, 240, 46, '#f4efe6', { sw: 5 }) + Pa('M-200,0Q-150,-150 0,-170Q150,-150 200,0Z', '#f2c94c', { sw: 5 }) +
  [...Array(26)].map((_, i) => Ci(-160 + (i * 53) % 320, -20 - (i * 29) % 120, 4, '#d9a830', { stroke: false })).join('') +
  Pa('M-70,-120l40,-30l14,14l-40,32Z', '#f77f00', { sw: 4 }) + Pa('M30,-150l50,10l-4,20l-50,-10Z', '#3c9a52', { sw: 4 }) + Pa('M90,-80l40,-30l14,14l-40,32Z', '#f77f00', { sw: 4 }) +
  [[-110, -60], [-30, -50], [60, -40], [130, -50], [0, -110]].map(([a, b]) => Ci(a, b, 13, '#e8c27a', { sw: 3 })).join('') + R(-60, -210, 120, 60, '#b5653a', { r: 26, sw: 4 }) + steam(0, -220, u, 3, 140));
const plate = (fill = 0, k = 1) => G(`scale(${k})`, El(0, 0, 130, 34, '#ffffff', { sw: 5 }) + (fill > 0 ? Pa(`M-100,-4Q0,${-4 - fill * 110} 100,-4Z`, '#f2c94c', { sw: 4 }) : ''));
const louche = (rot = 0) => G(`rotate(${rot})`, Li('M0,0L150,-120', '#9aa3b5', 12) + El(-10, 10, 50, 30, '#9aa3b5', { sw: 5 }) + El(-10, 4, 40, 18, '#f2c94c', { stroke: false }));
const claq = (x, y, rot = 0, k = 1) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, El(0, 0, 40, 90, '#3d8bff', { sw: 5 }) + El(0, 0, 30, 78, '#7fd3ff', { stroke: false }) + Pa('M-40,-30Q0,-70 40,-30L32,-6Q0,-36 -32,-6Z', '#1f2a52', { sw: 4 }));
const chorba = (x, y, k = 1, u = 0) => G(`translate(${x},${y}) scale(${k})`, Pa('M-160,-30Q-150,90 0,100Q150,90 160,-30Z', '#ffffff', { sw: 6 }) + El(0, -30, 160, 36, '#c8452a', { sw: 5 }) + [...Array(9)].map((_, i) => Ci(-110 + i * 28, -32 + (i % 3) * 8, 6, i % 2 ? '#e8c27a' : '#3c9a52', { stroke: false })).join('') + Pa('M120,-60l40,-20l10,30Z', '#ffe066', { sw: 4 }) + steam(0, -60, u, 3, 160));
const mane = (x, y, r, u) => { let s = ''; for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283 + sin(u * 3) * 0.05; s += Pa(`M${x + cos(a - 0.2) * r * 0.7},${y + sin(a - 0.2) * r * 0.7}L${x + cos(a) * r * 1.35},${y + sin(a) * r * 1.35}L${x + cos(a + 0.2) * r * 0.7},${y + sin(a + 0.2) * r * 0.7}Z`, i % 2 ? '#e8890c' : '#f2a33a', { sw: 4 }); } return Ci(x, y, r * 0.9, '#e8890c', { sw: 4 }) + s; };
const digital = (txt, col = '#ff6b6b') => R(-210, -80, 420, 160, '#1d1a26', { r: 20, sw: 6 }) + Tx(0, 34, txt, 100, col);
const tv = (x, y, k = 1, inner = '') => G(`translate(${x},${y}) scale(${k})`, R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + `<clipPath id="tvc"><rect x="-235" y="-145" width="470" height="290" rx="8"/></clipPath><rect x="-235" y="-145" width="470" height="290" rx="8" fill="#4caf6a"/><g clip-path="url(#tvc)">${inner}</g>` + Li('M-60,170L-90,230M60,170L90,230', INK, 10));
const handFlag = (x, y, k, u, code = 'dz') => G(`translate(${x},${y}) scale(${k})`, Li('M0,0V-260', '#7a5a3a', 8) + G(`translate(0,-260) skewY(${sin(u * 5) * 6})`, S.wallFlag(0, 0, 180, code, u)));
const parcel = (x, y, k = 1, open = 0) => G(`translate(${x},${y}) scale(${k})`, R(-200, -150, 400, 300, '#c98b55', { r: 8, sw: 6 }) + (open ? R(-180, -130, 360, 260, '#a8743c', { stroke: false }) : R(-200, -150, 400, 60, '#b5793f', { sw: 5 }) + R(-30, -150, 60, 300, '#e9d8a6', { stroke: false, op: 0.8 }) + G('translate(60,10)', S.wallFlag(0, 0, 110, 'dz')) + Tx(-90, 80, 'ALGER', 44, INK)));
const makrout = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, Pa('M-50,0L0,-26L50,0L0,26Z', '#d98c2b', { sw: 4 }) + Pa('M-28,0L0,-12L28,0L0,12Z', '#6b3d22', { stroke: false }) + Ci(-14, -4, 3, '#fff3c4', { stroke: false }) + Ci(12, 4, 3, '#fff3c4', { stroke: false }));
const datte = (x, y, k = 1, r = 0) => G(`translate(${x},${y}) rotate(${r}) scale(${k})`, El(0, 0, 34, 16, '#6b2f1a', { sw: 4 }) + Li('M-20,-6Q0,-10 20,-6', '#9a4a2a', 3));
const waves = (x, y, u, dir = 1) => { let s = ''; for (let i = 0; i < 3; i++) { const a = (u * 1.6 + i / 3) % 1, r = 40 + a * 160; s += `<path d="M${x + dir * r * 0.5},${y - r * 0.8}Q${x + dir * r},${y} ${x + dir * r * 0.5},${y + r * 0.8}" fill="none" stroke="#ff6b9a" stroke-width="10" stroke-linecap="round" opacity="${(1 - a).toFixed(2)}"/>`; } return s; };
const greyRoom = (u) => D.chambre(u, { night: true, dark: 0.35 }).replace(/#(ffd6e6|ffe2ad|fff1d6|ffd9ec|f9d5e5|ffe0ef)/gi, '#c9ccd4');
const rainWindow = (x, y, w, h, u) => `<clipPath id="rw"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath>` + R(x, y, w, h, '#5d6778', { sw: 8 }) + `<g clip-path="url(#rw)">${S.rain(u, true, 40)}</g>` + Li(`M${x + w / 2},${y}V${y + h}M${x},${y + h / 2}H${x + w}`, INK, 8);
const terrace = (u) => R(-300, -300, 1680, 1100, '#8fd3ff', { stroke: false }) + Ci(880, 260, 90, '#ffe066', { stroke: false }) + R(-300, 640, 1680, 160, '#2f8fd6', { stroke: false }) + [...Array(6)].map((_, i) => Li(`M${-200 + i * 260 + sin(u * 2 + i) * 20},${700 + (i % 2) * 40}h80`, '#ffffff', 5)).join('') +
  R(-300, 800, 1680, 1700, '#f6efe2', { stroke: false }) + Li('M-300,800H1380', INK, 5) + R(-300, 1060, 1680, 1400, '#e3c9a0', { stroke: false }) + Li('M-300,1060H1380', INK, 5) + [...Array(12)].map((_, i) => Li(`M${-300 + i * 140},1060L${-500 + i * 200},2000`, '#cfb183', 4)).join('');

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in Algerian flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff6e6', wall2: '#e8f4ea', sofa: '#006233' }) + S.bunting(150, DZ, u) + S.wallFlag(270, 330, 540, 'dz', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(8, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance, avant même ton premier cri, ta tante a déjà lancé les youyous dans la maternité. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 960, 1.0], to: [560, 940, 1.08] }, draw(u, sh) {
    let s = D.maternite(u);
    const on = u > sh.w('youyous') - 0.3;
    s += R(160, 1180, 360, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 340, y: 1200, scale: 1.4, t: u, expr: on ? 'shocked' : 'neutral' });
    s += ch(A.tante, { x: 720, y: 1320, scale: 1.85, t: u * (on ? 2 : 1), expr: on ? 'laugh' : 'joy', pose: on ? 'hands_face' : 'idle', flip: true, tilt: on ? sin(u * 9) * 4 : 0 });
    if (on) { const h = AN(A.tante, 720, 1320, 1.85).head; s += waves(h[0] - 60, h[1] + 30, u, -1) + PopAt(u, sh.w('youyous') - 0.1, 560, 560, big('YOUYOUYOU !', 84, '#ff6b9a')) + ch(A.nurse, { x: 120, y: 1260, scale: 1.6, t: u, expr: 'shocked', pose: 'hands_face' }); }
    return s; } },
  // 3 · « À 3 ans, tu as déjà un surnom. Personne ne t'appelle par ton vrai prénom. »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.08] }, draw(u, sh) {
    let s = D.cour(u);
    s += ch(A.p3, { x: 540, y: 1380, scale: 2.3, t: u, expr: u > sh.w('Personne') ? 'smug' : 'happy', pose: 'wave' });
    s += PopAt(u, sh.w('surnom') - 0.2, 540, 1520, S.tag(0, 0, 'YACINE', 1.0, u > sh.w('Personne') + 0.2));
    [['« Le petit »', 260, 560, 0], ['« Zizou »', 820, 480, 0.5], ['« Chouchou »', 600, 760, 1.0]].forEach(([w, x, y, d]) => { s += PopAt(u, sh.w('Personne') + d, x, y, bubble(w, 0.8, 54, x > 540 ? -60 : 60)); });
    return s; } },
  // 4 · « À 5 ans, le vendredi, c'est couscous. Tu n'as plus faim ? Ce n'est pas une question. Ressers-toi. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1040, 1.1] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    const t1 = sh.w('plus faim'), t2 = sh.w('Ressers-toi'), fill = u < t1 ? 0.5 : u < t2 ? 0.5 : 0.5 + clamp((u - t2) / 0.6) * 0.6;
    s += ch(A.k, { x: 330, y: 1240, scale: 1.9, t: u, expr: u > t1 - 0.2 ? (u > t2 ? 'scared' : 'worried') : 'love', pose: 'sit', shadow: false, tilt: u > t1 && u < t2 ? sin(u * 12) * 6 : 0 });
    s += ch(A.mere, { x: 820, y: 1280, scale: 1.9, t: u, expr: u > t1 ? 'smug' : 'happy', pose: u > t2 - 0.2 ? 'hold' : 'idle', flip: true, talk: u > t1 + 0.6 });
    s += D.kitchenTable() + couscous(620, 1270, 0.8, u) + G('translate(330,1300)', plate(fill, 1.1));
    if (u > t2 - 0.3) s += G(`translate(${470 + clamp((u - t2 + 0.3) / 0.4) * -60},${1180})`, louche(-10));
    s += PopAt(u, sh.w('vendredi') - 0.1, 540, 460, R(-230, -70, 460, 140, '#006233', { r: 20, sw: 6 }) + Tx(0, 26, 'VENDREDI', 70, '#ffffff'));
    if (u > t1 - 0.1 && u < t2) s += PopAt(u, t1 - 0.1, 330, 700, bubble('Non merci…', 0.7, 50, 40));
    if (u > t2 - 0.1) s += PopAt(u, t2 - 0.1, 740, 680, bubble('RESSERS-TOI !', 0.85, 60, 60));
    return s; } },
  // 5 · « À 7 ans, tu as appris à esquiver la claquette de ta mère. Elle, elle a appris à viser. Elle ne rate jamais. »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff6e6', wall2: '#ffe2ad', sofa: '#d21034' });
    const aim = sh.w('elle a appris'), hit = sh.w('ne rate jamais');
    if (u < aim) { // dodge, slow motion
      const a = clamp((u - sh.w('esquiver') + 0.1) / 1.6), duck = a > 0.25 && a < 0.85;
      s += ch(A.kDZ, { x: 300, y: duck ? 1420 : 1380, scale: duck ? 1.8 : 2.0, t: u, expr: duck ? 'smug' : 'worried', pose: duck ? 'hands_face' : 'idle', tilt: duck ? -22 : 0 });
      s += ch(A.mere, { x: 860, y: 1360, scale: 1.95, t: u, expr: 'angry', pose: a > 0 ? 'point' : 'cross', flip: true });
      if (a > 0) { const x = 760 - a * 900, y = 900 - sin(a * 3.14) * 160; s += `<path d="M760,900Q${(760 + x) / 2},${y - 120} ${x},${y}" fill="none" stroke="#ffffff" stroke-width="8" stroke-dasharray="18 16" opacity="0.8"/>` + claq(x, y, a * 900, 1.1); }
      if (a > 0.3 && a < 1) s += Tx(540, 520, 'RALENTI', 60, '#ffffff', { stroke: INK, sw: 7, op: 0.85 });
    } else { // she aims… and never misses
      const a = clamp((u - hit + 0.1) / 0.35), touched = a >= 1;
      s += ch(A.kDZ, { x: 300, y: 1380, scale: 2.0, t: u, expr: touched ? 'cry' : 'scared', pose: touched ? 'cry' : 'hands_face', tilt: touched ? 8 : 0 });
      s += ch(A.mere, { x: 860, y: 1360, scale: 1.95, t: u, expr: 'serious', pose: 'point', flip: true });
      const h = AN(A.kDZ, 300, 1380, 2.0).head;
      if (!touched) s += G(`translate(${h[0]},${h[1]}) rotate(${u * 40})`, Ci(0, 0, 110, 'none', { sw: 8, stroke: '#ff3b3b' }) + Li('M-150,0H-60M60,0H150M0,-150V-60M0,60V150', '#ff3b3b', 8)) + (a > 0 ? claq(760 - a * (760 - h[0]), 900 + a * (h[1] - 900), a * 700, 1.1) : '');
      else s += claq(h[0] + 90, h[1] + 260, 160, 1.0) + [0, 1, 2, 3].map(i => { const b = u * 4 + i * 1.57; return Tx(h[0] + cos(b) * 120, h[1] - 120 + sin(b) * 30, '★', 56, '#ffd23f', { font: 'sans-serif', stroke: INK, sw: 4 }); }).join('') + PopAt(u, hit + 0.25, 640, 560, big('BAM !', 110, '#ff6b6b'));
    }
    return s; } },
  // 6 · « À 9 ans, tu fais ton premier Ramadan. À dix-huit heures, tu fixes la chorba comme un lion. »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 1060, 1.2] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + dim(0.18, '#ff8a3d');
    const t18 = sh.w('dixhuit heures'), lion = u > sh.w('comme un lion') - 0.2, kx = 380, ky = 1250, kk = 1.9;
    if (lion) { const h = AN(A.k, kx, ky, kk).head; s += mane(h[0], h[1], 150, u); }
    s += ch(A.k, { x: kx, y: ky, scale: kk, t: u, expr: u > t18 ? 'love' : 'sleepy', pose: 'sit', shadow: false });
    s += D.kitchenTable() + chorba(720, 1250, 0.9, u) + G('translate(400,1300)', El(0, 0, 90, 24, '#ffffff', { sw: 4 }) + datte(-20, -14, 0.9, -10) + datte(24, -12, 0.9, 15));
    s += G('translate(540,500)', digital(u < t18 + 0.5 ? '17:59' : '18:00', u < t18 + 0.5 ? '#ff6b6b' : '#7dff9a'));
    if (u > t18 + 0.2) s += `<path d="M${kx + 70},${ky - 330}L690,1180" stroke="#ffd23f" stroke-width="8" stroke-dasharray="10 14" opacity="0.8"/>`;
    if (lion) s += PopAt(u, sh.w('comme un lion') - 0.1, 820, 820, big('GRRR…', 80, '#f2a33a'));
    return s; } },
  // 7 · « À 11 ans, l'Algérie gagne la Coupe d'Afrique. » (CAN 2019, finale 1-0)
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 980, 1.04], shake: 10 }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff6e6', wall2: '#e8f4ea', sofa: '#006233' });
    const win = u > sh.w('gagne') - 0.2;
    s += tv(540, 600, 1.0, R(-235, -145, 470, 290, '#4caf6a', { stroke: false }) + Li('M-235,40H235', '#ffffff', 4) + R(-150, -120, 300, 80, '#1d1a26', { r: 10, stroke: false, op: 0.8 }) + Tx(0, -64, win ? 'ALG 1 - 0 SEN' : 'ALG 0 - 0 SEN', 40, '#ffffff') + (win ? Tx(0, 80, 'CHAMPIONS !', 54, '#ffd23f', { stroke: INK, sw: 5 }) : Ci(0, 60, 14, '#ffffff', { sw: 3 })));
    const green = (i) => ({ ...pp(400 + i), top: { ...FLAGTEE, color: '#006233', flag: i % 2 ? 'dz' : undefined, emblem: 'star', emblemColor: '#d21034' } });
    s += crowd(u, [[1300, 1.55, 6, 60, 1020]], 400, { app: (i) => green(i), expr: win ? 'laugh' : 'worried', pose: win ? (k) => (Math.floor(u * 3) + k) % 2 ? 'cheer' : 'hold_up' : 'hands_face' });
    s += ch(A.kDZ, { x: 540, y: 1460, scale: 1.8, t: u, expr: win ? 'joy' : 'worried', pose: win ? 'cheer' : 'hands_face' });
    if (win) s += S.confetti(u, 50);
    return s; } },
  // 8 · « Tout le quartier klaxonne jusqu'à cinq heures du matin. »
  { at: 'Tout le quartier', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06], shake: 6 }, draw(u, sh) {
    let s = D.rue_nuit(u) + S.bunting(260, DZ, u);
    for (let i = 0; i < 3; i++) { const x = ((u * 320 + i * 560) % 1700) - 300; s += S.car(x, 1250 + i * 60, 0.8, { color: ['#ffffff', '#d21034', '#3d8bff'][i], flip: true }) + handFlag(x + 40, 1100 + i * 60, 0.8, u + i); }
    s += crowd(u, [[1560, 1.4, 5, 60, 1020]], 450, { app: (i) => ({ ...pp(450 + i), top: { type: 'tee', color: '#006233', flag: 'dz' } }), expr: 'laugh', pose: (k) => (Math.floor(u * 3) + k) % 2 ? 'cheer' : 'wave' });
    [0, 1, 2].forEach(i => { s += PopAt(u, 0.15 + i * 0.6, 220 + i * 320, 560 + (i % 2) * 120, big('TUUUT !', 80, '#ffd23f')); });
    s += PopAt(u, sh.w('cinq heures') - 0.1, 540, 300, digital('05:00', '#ffd23f'), 0.9) + S.confetti(u, 30);
    return s; } },
  // 9 · « Même ton père, qui ne klaxonne jamais. »
  { at: 'Même ton père', cam: { from: [540, 1000, 1.1], to: [560, 1000, 1.2], shake: 4 }, draw(u, sh) {
    let s = D.rue_nuit(u) + S.bunting(260, DZ, u);
    const honk = u > 0.3 && Math.floor(u * 3) % 2 === 0;
    const drv = `<clipPath id="cw"><path d="M-120,-155Q-80,-230 -5,-230V-155ZM20,-230H110Q160,-230 190,-155H20Z"/></clipPath><g clip-path="url(#cw)">${G('translate(80,-192) scale(0.9)', CH(A.pere, { x: 0, y: -proportions(A.pere).headY, scale: 1, t: u, expr: u > sh.w('ne klaxonne') ? 'shocked' : 'laugh', talk: true, still: true }))}</g>`;
    s += S.car(560, 1350, 1.55, { color: '#ffffff', inside: drv }) + handFlag(860, 1080, 1.0, u);
    if (honk) s += PopAt(u, 0, 260, 760, big('TUUUT !', 100, '#ffd23f'));
    s += PopAt(u, sh.w('ne klaxonne') - 0.1, 760, 560, R(-170, -60, 340, 120, '#ffffff', { r: 20, sw: 6 }) + Tx(0, 22, 'PAPA ?!', 64, '#d21034'));
    return s; } },
  // 10 · « À 14 ans, tu dis : « Yemma, je suis fatigué. » Elle te répond : « Fatigué de quoi ? » »
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [600, 940, 1.12] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    const rep = u > sh.w('Elle te répond') - 0.1;
    s += ch(A.t, { x: 360, y: 1300, scale: 2.0, t: u, expr: rep ? 'shocked' : 'sleepy', pose: 'sit', tilt: rep ? 0 : 10 }) + ch(A.mere, { x: 800, y: 1310, scale: 1.9, t: u, expr: rep ? 'angry' : 'neutral', pose: 'cross', flip: true, talk: u > sh.w('Fatigué de quoi') - 0.1 });
    s += PopAt(u, sh.w('Yemma') - 0.1, 360, 640, bubble('Yemma, je suis fatigué…', 0.72));
    s += PopAt(u, sh.w('Fatigué de quoi') - 0.1, 760, 820, bubble('Fatigué de QUOI ?!', 0.85, 60, 80));
    return s; } },
  // 11 · « À 16 ans, l'été au bled, tu as quarante cousins. Tu en connais trois. Les autres connaissent toute ta vie. »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = terrace(u);
    const k3 = u > sh.w('connais trois') - 0.1, oth = u > sh.w('Les autres') - 0.1, known = [2, 8, 13];
    s += crowd(u, [[1000, 0.95, 9, 40, 1040], [1180, 1.15, 8, -20, 1100]], 700, { age: (k) => k % 3 ? 'adult' : 'teen', expr: oth ? 'smug' : 'happy', pose: oth ? (k) => known.includes(k) ? 'wave' : 'point' : 'wave', talk: oth });
    if (k3) { const P = [[40 + 2 * 125, 1000], [-20 + 0 * 160, 1180], [-20 + 4 * 160, 1180]]; P.forEach(([x, y]) => { s += G(`translate(${x},${y - 290})`, Ci(0, 0, 34, '#7dff9a', { sw: 5 }) + Tx(0, 14, '✓', 40, INK, { font: 'sans-serif' })); }); }
    s += ch(A.tSum, { x: 540, y: 1500, scale: 2.0, t: u, expr: oth ? 'shocked' : 'happy', pose: oth ? 'hands_face' : 'wave' });
    s += PopAt(u, sh.w('quarante') - 0.1, 540, 430, R(-240, -80, 480, 160, '#d21034', { r: 24, sw: 6 }) + Tx(0, 30, '40 COUSINS', 70, '#ffffff'));
    if (oth) s += PopAt(u, sh.w('Les autres'), 260, 620, bubble('Il a eu 12 en maths…', 0.62, 50, 60)) + PopAt(u, sh.w('toute ta vie') - 0.3, 800, 760, bubble('Il dort à 3 h !', 0.62, 50, -60));
    return s; } },
  // 12 · « À 18 ans, tu pars étudier en France. »
  { at: 'À 18 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.t18, { x: 320, y: 1330, scale: 2.0, t: u, expr: 'happy', pose: 'hold' }) + S.suitcase(580, 1350, 1.0, '#006233') + S.globe(840, 780, 150, u * 3);
    if (u > sh.w('tu pars') - 0.1) { const a = clamp((u - sh.w('tu pars')) / 1.4); s += S.plane(760 + a * 200, 700 - sin(a * 3.14) * 80, 0.45, -20 + a * 40); }
    return s; } },
  // 13 · « À l'aéroport, toute la famille est là. Même des gens que tu n'as jamais vus. »
  { at: 'À l\'aéroport', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.aeroport(u);
    const str = u > sh.w('Même des gens') - 0.1;
    s += crowd(u, [[1160, 1.2, 7, 0, 1080], [1330, 1.45, 6, -40, 1120]], 800, { expr: (k) => k % 3 ? 'cry' : 'happy', pose: (k) => k % 2 ? 'wave' : 'cry', skip: (x, y, k) => k === 9 });
    s += ch(A.t18, { x: 540, y: 1520, scale: 1.9, t: u, expr: str ? 'shocked' : 'happy', pose: 'wave' }) + S.suitcase(760, 1530, 0.85, '#006233');
    if (str) { const sx = -40 + 3 * 1160 / 5; s += ch(pp(999, 'adult', { hat: 'cap', hatColor: '#3d8bff', accessory: 'glasses' }), { x: sx, y: 1330, scale: 1.45, t: u, expr: 'laugh', pose: 'wave', shadow: false }) + PopAt(u, sh.w('Même des gens'), sx, 760, big('?', 130, '#ffd23f')) + PopAt(u, sh.w('jamais vus') - 0.2, 820, 600, bubble('C\'est qui lui ?', 0.7, 50, -80)); }
    return s; } },
  // 14 · « Là-bas, personne ne te ressert. Personne ne t'appelle par ton surnom. »
  { at: 'Là-bas', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = greyRoom(u) + rainWindow(620, 380, 340, 400, u) + dim(0.12, '#3a4258');
    s += ch(A.tGrey, { x: 360, y: 1330, scale: 2.0, t: u, expr: 'sad', pose: 'sit' }) + R(140, 1340, 620, 30, '#8a8f9c', { sw: 5 }) + G('translate(560,1330)', plate(0, 0.9));
    s += PopAt(u, sh.w('surnom') - 0.4, 560, 680, G('', `<g opacity="0.75">${bubble('« Zizou » ?', 0.75, 54, -60)}</g>` + Li('M-160,30L160,-30', '#ff3b3b', 9)));
    s += S.rain(u, true, 18).replace(/opacity="0.65"/g, 'opacity="0.25"');
    return s; } },
  // 15 · « Tu reçois un colis. Dedans : des makrouts, des dattes, et un mot de Yemma : »
  { at: 'Tu reçois', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 1000, 1.12] }, draw(u, sh) {
    const d = sh.w('Dedans');
    let s = greyRoom(u) + rainWindow(620, 380, 340, 400, u) + dim(0.08, '#3a4258');
    if (u < d) { s += ch(A.tGrey, { x: 330, y: 1330, scale: 2.0, t: u, expr: u > 0.2 ? 'shocked' : 'sad', pose: 'idle' }) + PopAt(u, 0.15, 760, 1290, parcel(0, 0, 0.9)); return s; }
    s += G('translate(540,1300) scale(1.5)', parcel(0, 0, 1, 1));
    s += PopAt(u, sh.w('makrouts') - 0.1, 380, 1120, makrout(0, 0, 1.4) + makrout(70, 40, 1.2) + makrout(-50, 50, 1.2));
    s += PopAt(u, sh.w('dattes') - 0.1, 700, 1110, datte(0, 0, 1.6, -15) + datte(50, 40, 1.5, 20) + datte(-30, 50, 1.5, 5));
    s += PopAt(u, sh.w('un mot') - 0.1, 540, 700, S.paper(0, 0, 0.7, [['Mon fils,', 44, '#006233', -90]], { ruled: true }));
    return s; } },
  // 16 · « Mange, mon fils. Tu as maigri. Je le sais. »
  { at: 'Mange', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    const L = [['Mange, mon fils.', 31, '#006233', -110, 0], ['Tu as maigri.', 40, INK, -10, sh.w('Tu as maigri') - 0.1], ['Je le sais.', 40, INK, 80, sh.w('Je le sais') - 0.1], ['Yemma ♥', 36, '#d21034', 170, sh.w('Je le sais') + 0.3]];
    s += S.paper(540, 900, 2.0, L.filter(l => u > l[4]).map(l => l.slice(0, 4)), { ruled: true, rot: -2 });
    for (let i = 0; i < 4; i++) { const a = (u * 0.4 + i / 4) % 1; s += S.realHeart(300 + i * 160, 1500 - a * 300, 0.9, 1 - a); }
    return s; } },
  // 17 · « Tu ne lui as jamais envoyé de photo. »
  { at: 'Tu ne lui as', cam: { from: [540, 1060, 1.5], to: [540, 1060, 1.65] }, draw(u, sh) {
    let s = greyRoom(u) + dim(0.1, '#3a4258');
    s += ch(A.tGrey, { x: 540, y: 1380, scale: 2.1, t: u, expr: 'shocked', pose: 'hold', holdR: G('scale(0.42)', S.phone({ screenColor: '#d6dce6' })) });
    s += PopAt(u, sh.w('photo') - 0.2, 540, 420, R(-210, -60, 420, 120, '#ffffff', { r: 20, sw: 6 }) + Tx(0, 22, '0 PHOTO', 64, '#d21034'));
    return s; } },
  // 18 · « Tu appelles en visio. Toute la famille crie en même temps. »
  { at: 'Tu appelles', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05], shake: 3 }, draw(u, sh) {
    let s = D.phoneUI(u);
    const cry = u > sh.w('Toute la famille') - 0.2;
    let inner = R(140, 200, 800, 1520, '#1d1a26', { stroke: false });
    for (let i = 0; i < 6; i++) { const cx = 140 + (i % 2) * 400, cy = 330 + Math.floor(i / 2) * 460, a = i === 0 ? A.mere : pp(900 + i); inner += R(cx + 8, cy + 8, 384, 444, ['#ffe2ad', '#d3f5c9', '#bfe6ff', '#ffd6e6', '#fff3c4', '#e8dcff'][i], { r: 20, stroke: false }) + `<clipPath id="vt${i}"><rect x="${cx + 8}" y="${cy + 8}" width="384" height="444" rx="20"/></clipPath><g clip-path="url(#vt${i})">${CH(a, { x: cx + 200, y: cy + 640, scale: 1.7, t: u + i, expr: cry ? 'laugh' : 'happy', talk: cry, still: !cry, pose: cry && i % 2 ? 'wave' : 'idle' })}</g>`; }
    s += `<clipPath id="ph"><rect x="140" y="200" width="800" height="1520" rx="60"/></clipPath><g clip-path="url(#ph)">${inner}</g>` + R(140, 200, 800, 130, '#006233', { r: 60, stroke: false, op: 0.92 }) + Tx(540, 285, 'Famille ♥ Alger', 50, '#ffffff');
    if (cry) [['ALLÔ ?!', 330, 520], ['T\'as mangé ?', 760, 600], ['Tu rentres quand ?', 420, 980], ['Il fait froid ?', 720, 1080], ['Mets un pull !', 360, 1440], ['C\'est qui ?', 740, 1380]].forEach(([w, x, y], i) => { s += PopAt(u, sh.w('Toute la famille') + i * 0.18, x, y, bubble(w, 0.6, 50, i % 2 ? -50 : 50)); });
    return s; } },
  // 19 · « Et pour la première fois, ce bruit-là… te manque. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 980, 1.05], to: [540, 920, 1.18] }, draw(u, sh) {
    let s = D.chambre(u, { night: true, dark: 0.3 }) + S.wallFlag(330, 330, 420, 'dz', u) + S.spotlight(540, 600, 1400, 260, 0.25);
    const h = AN(A.t, 540, 1360, 2.1).head;
    s += ch(A.t, { x: 540, y: 1360, scale: 2.1, t: u, expr: 'love', pose: 'hold', holdR: G('scale(0.42)', S.phone({ screenColor: '#ffd27a' })) });
    if (u > sh.w('te manque') - 0.4) { const a = (u * 0.8) % 1; s += S.tear(h[0] - 50, h[1] + 20 + a * 60, 1.4) + S.tear(h[0] + 50, h[1] + 20 + ((a + 0.5) % 1) * 60, 1.4); }
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', DZ[i % 3], { sw: 4.5 })}</g>`); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'cheer', at: 'youyous', gain: -28 },
    { shot: 3, name: 'pop', at: 'surnom', gain: -26 }, { shot: 3, name: 'pop', at: 'Personne', gain: -26 }, { shot: 3, name: 'pop', at: 'vrai prénom', gain: -26 },
    { shot: 4, name: 'pop', at: 'vendredi', gain: -26 }, { shot: 4, name: 'pop', at: 'plus faim', gain: -28 }, { shot: 4, name: 'ding', at: 'Ressers-toi', gain: -26 },
    { shot: 5, name: 'whoosh', at: 'esquiver', gain: -26 }, { shot: 5, name: 'whoosh', at: 'ne rate jamais', gain: -26 }, { shot: 5, name: 'knock', at: 'jamais', gain: -22 },
    { shot: 6, name: 'alarmclock', at: 'dixhuit heures', gain: -30 }, { shot: 6, name: 'rumble', at: 'comme un lion', gain: -28 },
    { shot: 7, name: 'cheer', at: 'gagne', gain: -24 }, { shot: 7, name: 'boom', at: 'gagne', gain: -30 },
    { shot: 8, name: 'horn', at: 0.15, gain: -26 }, { shot: 8, name: 'horn', at: 0.75, gain: -28 }, { shot: 8, name: 'horn', at: 1.35, gain: -28 }, { shot: 8, name: 'cheer', at: 0.2, gain: -32 },
    { shot: 9, name: 'horn', at: 0.3, gain: -24 }, { shot: 9, name: 'pop', at: 'ne klaxonne', gain: -26 },
    { shot: 10, name: 'pop', at: 'Yemma', gain: -28 }, { shot: 10, name: 'knock', at: 'Fatigué de quoi', gain: -26 },
    { shot: 11, name: 'waves', at: 0, gain: -30 }, { shot: 11, name: 'pop', at: 'quarante', gain: -26 }, { shot: 11, name: 'pop', at: 'connais trois', gain: -28 }, { shot: 11, name: 'pop', at: 'Les autres', gain: -28 },
    { shot: 12, name: 'whoosh', at: 'tu pars', gain: -28 },
    { shot: 13, name: 'cheer', at: 0.1, gain: -32 }, { shot: 13, name: 'pop', at: 'Même des gens', gain: -26 },
    { shot: 14, name: 'wind', at: 0, gain: -28 },
    { shot: 15, name: 'knock', at: 0.15, gain: -26 }, { shot: 15, name: 'pop', at: 'makrouts', gain: -28 }, { shot: 15, name: 'pop', at: 'dattes', gain: -28 }, { shot: 15, name: 'sparkle', at: 'un mot', gain: -28 },
    { shot: 16, name: 'pad', at: 0, gain: -30 },
    { shot: 17, name: 'boom', at: 'photo', gain: -30 },
    { shot: 18, name: 'ding', at: 0.05, gain: -28 }, { shot: 18, name: 'cheer', at: 'Toute la famille', gain: -28 },
    { shot: 19, name: 'pad', at: 0, gain: -30 }, { shot: 19, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
