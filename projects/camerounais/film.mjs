// « Pourquoi c'est horrible de naître Camerounais » — 27 shots, 2D reference style, ~87 s.
// Country rule (CLAUDE.md): intro family in Cameroon flag t-shirts + green shorts, Cameroonian skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/camerounais
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], mouth: [x, y + (p.headY + p.hry * 0.6) * k] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const CMR = ['#007a5e', '#ce1126', '#fcd116'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col) => R(-230, -54, 460, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, 52, '#ffffff', { stroke: INK, sw: 6 });

// ------------------------------------------------------------------ cast (Cameroonian skin tones, assets/formats/pays/pays.json)
const SK = ['#5e3620', '#8a5232', '#46281a', '#6b3d22'];
const FLAGTEE = { type: 'tee', color: '#007a5e', flag: 'cm' }, FLAGSHORT = { type: 'shorts', color: '#007a5e' };
const JERSEY = { type: 'tee', color: '#007a5e', emblem: 'star', emblemColor: '#fcd116' };
const hero = (age, top, bottom) => ({ age, gender: 'm', skin: '#5e3620', hair: { style: 'short', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#fcd116', emblem: 'star', emblemColor: '#007a5e' }, { type: 'pants', color: '#fcd116' }),
  p3: hero('baby', { type: 'tee', color: '#ce1126', emblem: 'star', emblemColor: '#fcd116' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#fcd116', emblem: 'star', emblemColor: '#ce1126' }, { type: 'shorts', color: '#1f2a52' }),
  kSchool: hero('kid', { type: 'shirt', color: '#bfe6ff' }, { type: 'shorts', color: '#1f2a52' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  t: hero('teen', { type: 'hoodie', color: '#ce1126' }),
  t18: hero('teen', JERSEY),
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#1b1210' }, beard: true, top: { type: 'shirt', color: '#e0a840' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  pereJ: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#1b1210' }, beard: true, top: JERSEY, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  pereF: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#1b1210' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  oncle: { age: 'adult', gender: 'm', skin: '#6b3d22', hair: { style: 'buzz', color: '#1b1210' }, accessory: 'glasses', top: { type: 'tee', color: '#ce1126', emblem: 'star', emblemColor: '#ffffff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  mere: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'hijab', color: '#ce1126' }, top: { type: 'dress', color: '#007a5e', stripes: '#fcd116', sleeves: 'short' }, bottom: { type: 'skirt', color: '#007a5e' }, shoes: '#fcd116' },
  mereF: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'hijab', color: '#ce1126' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  prof: { age: 'adult', gender: 'f', skin: '#8a5232', hair: { style: 'bob', color: '#1b1210' }, accessory: 'glasses', top: { type: 'cardigan', color: '#7b3fe4', shirt: '#ffffff', trim: '#fcd116' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'afro', 'bob', 'ponytail'], HC = ['#1b1210', '#2a1a12', '#1b1210', '#3b2314'];
const COLS = ['#007a5e', '#ce1126', '#fcd116', '#3d8bff', '#ff6b9a', '#7b3fe4', '#e8590c', '#3dc9a5'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.4,
    top: fem ? { type: r(4) < 0.6 ? 'dress' : 'tee', color: c, stripes: COLS[Math.floor(r(7) * 8)], sleeves: 'short' } : { type: r(4) < 0.5 ? 'tee' : 'shirt', color: c }, bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const maman = (i) => ({ ...pp(i, 'adult'), gender: 'f', hair: { style: 'hijab', color: COLS[i % 8] }, top: { type: 'dress', color: COLS[(i + 3) % 8], stripes: COLS[(i + 5) % 8], sleeves: 'short' }, bottom: { type: 'skirt', color: COLS[(i + 3) % 8] } });
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false }); k++; } return s; };

// ------------------------------------------------------------------ local props
const beignets = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, El(0, 0, 110, 30, '#ffffff', { sw: 4 }) + [[-50, -20], [0, -28], [50, -20], [-25, -50], [25, -50]].map(([a, b]) => Ci(a, b, 26, '#d9902f', { sw: 4 })).join(''));
const haricots = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, Pa('M-100,-30H100Q90,40 0,44Q-90,40 -100,-30Z', '#ffffff', { sw: 5 }) + El(0, -30, 100, 24, '#8e2f2f', { sw: 4 }) + [...Array(9)].map((_, i) => El(-70 + i * 18, -34 + (i % 2) * 6, 7, 5, '#b0413e', { stroke: false })).join(''));
const bouillie = (x, y, k = 1, t = 0) => G(`translate(${x},${y}) scale(${k})`, Pa('M-90,-30H90Q80,40 0,44Q-80,40 -90,-30Z', '#3d8bff', { sw: 5 }) + El(0, -30, 90, 22, '#f4e7c8', { sw: 4 }) + [0, 1, 2].map(i => Li(`M${-30 + i * 30},-60q-12,-20 0,-40q12,-20 0,-40`, '#ffffff', 5, ` opacity="${(0.4 + 0.3 * Math.abs(sin(t * 2 + i))).toFixed(2)}"`)).join(''));
const juiceTray = (k = 1) => G(`scale(${k})`, El(0, 0, 120, 22, '#c8ccd6', { sw: 5 }) + [-60, 0, 60].map(x => R(x - 18, -70, 36, 66, '#ffffff', { r: 6, sw: 4 }) + R(x - 15, -50, 30, 44, '#ff9a3c', { stroke: false })).join(''));
const moto = (x, y, k, inner, t) => G(`translate(${x},${y}) scale(${k})`, Ci(-230, 0, 70, '#2b2f3a', { sw: 7 }) + Ci(230, 0, 70, '#2b2f3a', { sw: 7 }) + Ci(-230, 0, 26, '#9aa3b5', { sw: 4 }) + Ci(230, 0, 26, '#9aa3b5', { sw: 4 }) + Pa('M-230,0L-120,-110H140L230,0', 'none', { sw: 12 }) + Pa('M-160,-120H160Q180,-90 150,-70H-170Q-190,-100 -160,-120Z', '#ce1126', { sw: 6 }) + Li('M170,-110L230,-220L280,-230', INK, 10) + inner);
const radio = (x, y, k, on = 0) => G(`translate(${x},${y}) scale(${k})`, R(-130, -80, 260, 160, '#a0703f', { r: 18, sw: 6 }) + Ci(-60, 0, 46, '#4a3b2a', { sw: 4 }) + R(10, -40, 90, 30, on ? '#ffd27a' : '#2b2f3a', { r: 4, sw: 3 }) + Li('M60,-80L110,-170', INK, 6));
const pot = (x, y, k, t) => G(`translate(${x},${y}) scale(${k})`, Pa('M-170,-140H170L150,40Q0,70 -150,40Z', '#4a4f5a', { sw: 6 }) + El(0, -140, 170, 36, '#3c7a2e', { sw: 5 }) + [...Array(8)].map((_, i) => El(-120 + i * 34, -146 + (i % 2) * 8, 14, 6, '#5fa64a', { stroke: false })).join('') + Li('M-200,-110h30M170,-110h30', INK, 12) + [0, 1, 2].map(i => Li(`M${-60 + i * 60},-190q-15,-30 0,-60q15,-30 0,-60`, '#ffffff', 7, ` opacity="${(0.4 + 0.3 * Math.abs(sin(t * 2 + i))).toFixed(2)}"`)).join(''));
const plantains = (x, y, k) => G(`translate(${x},${y}) scale(${k})`, El(0, 0, 120, 32, '#ffffff', { sw: 4 }) + Pa('M-70,-14Q-20,-50 40,-20Q-10,-26 -70,-14Z', '#f2c14e', { sw: 4 }) + Pa('M-30,4Q20,-30 80,0Q30,-8 -30,4Z', '#f2c14e', { sw: 4 }));
const ticket = (k = 1, rot = 0) => G(`rotate(${rot}) scale(${k})`, R(-170, -80, 340, 160, '#fcd116', { r: 14, sw: 6 }) + Li('M80,-80V80', INK, 4, ' stroke-dasharray="10 10"') + Tx(-40, -8, 'LIONS', 56, '#007a5e') + Tx(-40, 46, 'TRIBUNE A', 30, INK) + Tx(130, 18, '★', 60, '#ce1126', { font: 'sans-serif' }));
const stadium = (u, jump = 0) => {
  let s = R(-300, -300, 1680, 2600, '#1f2a52', { stroke: false }) + [80, 560, 1000].map(x => Li(`M${x},-300V200`, INK, 12) + R(x - 70, 150, 140, 60, '#fff6c8', { r: 10, sw: 5 })).join('');
  for (let r = 0; r < 6; r++) for (let i = 0; i < 16; i++) { const c = CMR[(i + r) % 3]; const j = jump ? Math.abs(sin(u * 9 + i * 1.3 + r)) * 14 * jump : 0; s += Ci(-260 + i * 100 + (r % 2) * 50, 300 + r * 90 - j, 30, c, { sw: 3 }); }
  s += R(-300, 860, 1680, 1600, '#5cc46b', { stroke: false }) + Li('M-300,860H1380', INK, 6) + Li('M-300,1300H1380', '#ffffff', 8, ' opacity="0.8"');
  return s;
};
const mane = (x, y, r, t) => { let s = ''; for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283 + t * 0.3; s += Pa(`M${x + Math.cos(a) * r * 0.8},${y + Math.sin(a) * r * 0.8}L${x + Math.cos(a + 0.2) * r * 1.3},${y + Math.sin(a + 0.2) * r * 1.3}L${x + Math.cos(a + 0.4) * r * 0.8},${y + Math.sin(a + 0.4) * r * 0.8}Z`, i % 2 ? '#e8590c' : '#fcd116', { sw: 4 }); } return s; };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in Cameroon flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#007a5e' }) + S.bunting(150, CMR, u) + S.wallFlag(270, 330, 540, 'cm', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(9, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance, ton père et ton oncle se disputent déjà. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = D.maternite(u) + R(370, 1200, 340, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.4, t: u, expr: 'neutral' });
    s += ch(A.pere, { x: 230, y: 1320, scale: 1.9, t: u, expr: 'angry', pose: 'point', talk: true }) + ch(A.oncle, { x: 860, y: 1320, scale: 1.85, t: u, expr: 'angry', pose: 'point', flip: true, talk: true });
    s += S.lightning(540, 540, 0.5);
    return s; } },
  // 3 · « L'un veut t'appeler Samuel, comme le footballeur. »
  { at: 'L\'un veut', cam: { from: [300, 940, 1.3], to: [300, 920, 1.38] }, draw(u, sh) {
    let s = D.maternite(u) + R(370, 1200, 340, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.4, t: u, expr: 'neutral' });
    s += ch(A.pere, { x: 230, y: 1320, scale: 1.9, t: u, expr: 'joy', pose: 'hold_up', talk: true });
    s += PopAt(u, sh.w('Samuel') - 0.1, 330, 560, bubble('SAMUEL !', 0.9, 70)) + PopAt(u, sh.w('footballeur') - 0.1, 470, 760, S.ball(0, 0, 0.9, u * 200));
    return s; } },
  // 4 · « L'autre a déjà acheté ton maillot du Canon de Yaoundé. »
  { at: 'L\'autre', cam: { from: [780, 940, 1.3], to: [780, 920, 1.38] }, draw(u, sh) {
    let s = D.maternite(u) + R(370, 1200, 340, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.4, t: u, expr: 'neutral' });
    const shirt = G('scale(0.55)', Pa('M-90,-90L-40,-110Q0,-90 40,-110L90,-90L120,-40L80,-20V90H-80V-20L-120,-40Z', '#007a5e', { sw: 6 }) + R(-80, 0, 160, 26, '#ce1126', { stroke: false }) + Tx(0, 70, '10', 60, '#ffffff', { stroke: INK, sw: 5 }));
    s += ch(A.oncle, { x: 860, y: 1320, scale: 1.85, t: u, expr: 'smug', pose: 'hold_up', flip: true, holdR: shirt });
    s += PopAt(u, sh.w('Canon') - 0.1, 760, 560, bubble('CANON !', 0.85, 66, 60));
    return s; } },
  // 5 · « Personne ne t'a demandé ton avis. »
  { at: 'Personne ne t\'a', cam: { from: [540, 1020, 2.2], to: [540, 1020, 2.4] }, draw(u) {
    let s = D.maternite(u) + R(370, 1200, 340, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.4, t: u, expr: 'smug', gaze: sin(u * 3) });
    s += Tx(680, 900, '…', 80, '#2b2421');
    return s; } },
  // 6 · « À 3 ans, ton petit déjeuner, c'est beignets, haricots, bouillie. »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1020, 1.05], to: [540, 1060, 1.18] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.p3, { x: 540, y: 1240, scale: 2.0, t: u, expr: 'love', pose: 'sit', shadow: false }) + D.kitchenTable();
    s += PopAt(u, sh.w('beignets') - 0.1, 280, 1300, beignets(0, 0, 0.95)) + PopAt(u, sh.w('haricots') - 0.1, 540, 1310, haricots(0, 0, 0.9)) + PopAt(u, sh.w('bouillie') - 0.1, 800, 1310, bouillie(0, 0, 0.9, u));
    return s; } },
  // 7 · « Tous les matins. Et tu ne t'en lasses jamais. »
  { at: 'Tous les matins', cam: { from: [540, 960, 1.15], to: [540, 960, 1.22] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.p3, { x: 540, y: 1260, scale: 2.1, t: u, expr: 'love', pose: 'sit', shadow: false }) + D.kitchenTable() + beignets(300, 1300, 0.9) + haricots(540, 1310, 0.85) + bouillie(790, 1310, 0.85, u);
    const days = ['LUNDI', 'MARDI', 'MERCREDI', 'JEUDI', 'VENDREDI', 'SAMEDI', 'DIMANCHE'], d = days[Math.min(6, Math.floor(u / 0.35))];
    s += G('translate(540,520)', R(-220, -110, 440, 220, '#ffffff', { r: 16, sw: 6 }) + R(-220, -110, 440, 70, '#ce1126', { r: 16, sw: 6 }) + Tx(0, -60, 'MATIN', 40, '#ffffff') + Tx(0, 70, d, 64, INK));
    return s; } },
  // 8 · « À 5 ans, ta mère organise la tontine. Toi, tu sers les jus à vingt mamans qui te pincent les joues. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.1] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    s += crowd(u, [[1120, 1.25, 8], [1260, 1.4, 7, -20, 1100]], 60, { app: maman, expr: 'laugh', skip: (x, y) => y > 1200 && Math.abs(x - 540) < 120 });
    s += PopAt(u, 0.2, 540, 520, R(-200, -60, 400, 120, '#ffd23f', { r: 24, sw: 6 }) + Tx(0, 22, 'TONTINE', 64, INK));
    const pinch = u > sh.w('pincent') - 0.1;
    s += ch(A.k, { x: 540, y: 1440, scale: 1.85, t: u, expr: pinch ? 'worried' : 'happy', pose: 'hold', holdR: juiceTray(0.45) });
    if (pinch) { const [hx, hy] = AN(A.k, 540, 1440, 1.85).head; s += El(hx - 55, hy + 30, 30, 20, '#ff3b5c', { stroke: false, op: 0.55 }) + El(hx + 55, hy + 30, 30, 20, '#ff3b5c', { stroke: false, op: 0.55 }) + Ci(hx - 110, hy + 30, 22, '#5e3620', { sw: 4 }) + Ci(hx + 110, hy + 30, 22, '#46281a', { sw: 4 }); }
    return s; } },
  // 9 · « À 7 ans, tu dis à la maîtresse : madame, je go au school demain. »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.classe(u);
    s += ch(A.prof, { x: 820, y: 1260, scale: 1.9, t: u, expr: 'neutral', pose: 'cross', flip: true }) + ch(A.kSchool, { x: 330, y: 1400, scale: 1.9, t: u, expr: 'smug', pose: 'wave', talk: u > sh.w('madame') && u < sh.w('demain', 'end') }) + D.desk(330, 1310, 0.85);
    s += PopAt(u, sh.w('madame') - 0.1, 430, 640, bubble('Madame, je go au school demain !', 0.68, 50, -120));
    return s; } },
  // 10 · « Elle te met zéro. En camfranglais aussi. »
  { at: 'Elle te met zéro', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u, sh) {
    let s = D.classe(u) + dim(0.3, '#2b2340');
    s += G(`translate(380,900) rotate(-6) scale(${pop(u, 0.05, 0.3)})`, S.paper(0, 0, 1.3, [['Français', 40, INK, -130], ['0', 260, '#e53935', 120]], { draw: '' }));
    s += PopAt(u, sh.w('camfranglais') - 0.1, 740, 1000, G('rotate(7)', S.paper(0, 0, 1.1, [['Camfranglais', 32, INK, -130], ['0', 230, '#e53935', 110]])));
    return s; } },
  // 11 · « À 9 ans, tu vas à l'école en bend-skin. Quatre enfants sur une seule moto. Avec les cartables. Et le chauffeur qui chante du makossa. »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.04] }, draw(u, sh) {
    let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#c9a77a');
    const x = -100 + ((u / (sh.dur || 7)) * 1300);
    let riders = ch({ ...pp(700, 'adult'), gender: 'm', hair: { style: 'buzz', color: '#1b1210' }, top: { type: 'tee', color: '#fcd116' } }, { x: 140, y: -60, scale: 1.4, t: u, expr: 'laugh', pose: 'sit', talk: u > sh.w('chante') - 0.2, shadow: false });
    [0, 1, 2].forEach(i => { riders += ch({ ...pp(710 + i, 'kid'), top: { type: 'shirt', color: '#bfe6ff' } }, { x: 20 - i * 80, y: -60 - (i % 2) * 14, scale: 1.2, t: u + i, expr: 'joy', pose: 'sit', shadow: false }); });
    riders += ch(A.kSchool, { x: -230, y: -70, scale: 1.2, t: u, expr: 'scared', pose: 'sit', shadow: false });
    if (u > sh.w('les cartables') - 0.1) riders += [-180, -60, 60].map(cx => R(cx - 30, -220, 60, 70, '#e8590c', { r: 10, sw: 4 })).join('');
    s += moto(x, 1450, 1.45, riders, u) + Li(`M${x - 400},1300h-200M${x - 420},1360h-150`, '#ffffff', 10, ' opacity="0.8"');
    if (u > sh.w('chante') - 0.2) s += S.notes(x + 140, 1000, u, 4);
    return s; } },
  // 12 · « À 11 ans, ton père regarde les Lions Indomptables. »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 980, 1.05], shake: 6 }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#007a5e' });
    s += G('translate(540,620)', R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + R(-235, -145, 470, 290, '#4caf6a', { r: 8, sw: 3 }) + Li('M-235,40H235', '#ffffff', 4) + Ci(-20 + sin(u * 3) * 80, 0, 14, '#ffffff', { sw: 3 }) + Li('M-60,170L-90,230M60,170L90,230', INK, 10));
    s += ch(A.pereJ, { x: 540, y: 1380, scale: 2.1, t: u, expr: 'angry', pose: 'hold_up', talk: true }) + ch(A.k, { x: 220, y: 1400, scale: 1.7, t: u, expr: 'worried' });
    return s; } },
  // 13 · « Quand ils perdent, personne ne parle pendant tout le dîner. Même la radio se tait. »
  { at: 'Quand ils perdent', cam: { from: [540, 1000, 1.05], to: [540, 1000, 1.1] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0.2"');
    s += ch(A.pereJ, { x: 260, y: 1260, scale: 1.85, t: u, expr: 'serious', pose: 'sit' }) + ch(A.k, { x: 540, y: 1250, scale: 1.75, t: u, expr: 'sad', pose: 'sit' }) + ch(A.mere, { x: 820, y: 1260, scale: 1.85, t: u, expr: 'serious', pose: 'sit' });
    s += D.kitchenTable() + S.plate(260, 1300, 1.0) + S.plate(540, 1290, 1.0) + S.plate(820, 1300, 1.0);
    s += radio(860, 560, 1.0, u < sh.w('la radio') ? 1 : 0) + Tx(540, 560, '. . .', 110, '#ffffff', { stroke: INK, sw: 9 });
    return s; } },
  // 14 · « À 13 ans, le dimanche, c'est ndolé. »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 960, 1.15] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.t, { x: 300, y: 1330, scale: 2.0, t: u, expr: 'love' }) + pot(720, 1250, 1.0, u) + R(560, 1250, 320, 40, '#a0703f', { r: 6, sw: 4 });
    return s; } },
  // 15 · « Mais ta mère dit : on attend les invités. »
  { at: 'Mais ta mère dit', cam: { from: [600, 980, 1.1], to: [600, 960, 1.15] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.t, { x: 280, y: 1330, scale: 2.0, t: u, expr: 'shocked', pose: 'reach' }) + pot(680, 1250, 1.0, u) + R(520, 1250, 320, 40, '#a0703f', { r: 6, sw: 4 });
    s += ch(A.mere, { x: 900, y: 1320, scale: 1.9, t: u, expr: 'smug', pose: 'point', flip: true, talk: true }) + PopAt(u, sh.w('on attend') - 0.1, 720, 600, bubble('On attend les invités !', 0.75, 54, 80));
    return s; } },
  // 16 · « Quand ils repartent, il ne reste que les plantains. Et l'odeur. »
  { at: 'Quand ils repartent', cam: { from: [540, 1000, 1.15], to: [540, 1020, 1.3] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.t, { x: 540, y: 1250, scale: 1.9, t: u, expr: u > sh.w('Et l\'odeur') - 0.1 ? 'sleepy' : 'sad', pose: 'sit' }) + D.kitchenTable() + plantains(540, 1300, 1.0);
    if (u > sh.w('Et l\'odeur') - 0.1) s += [0, 1, 2].map(i => Li(`M${470 + i * 70},1240q-20,-40 0,-80q20,-40 0,-80`, '#ffffff', 8, ' opacity="0.7"')).join('');
    return s; } },
  // 17 · « À 15 ans, tu ramènes quinze sur vingt. »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += ch(A.t, { x: 330, y: 1330, scale: 2.0, t: u, expr: 'joy', pose: 'hold_up', holdR: S.paper(0, -30, 0.3, [['15/20', 120, '#22b07d', 20]]) }) + ch(A.pere, { x: 780, y: 1320, scale: 1.95, t: u, expr: 'neutral', pose: 'cross', flip: true });
    return s; } },
  // 18 · « Ton père te demande : et les cinq points, tu les as donnés à qui ? »
  { at: 'Ton père te demande', cam: { from: [760, 880, 1.45], to: [760, 870, 1.55] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' }) + ch(A.pere, { x: 780, y: 1320, scale: 1.95, t: u, expr: 'angry', pose: 'point', flip: true, talk: true });
    s += PopAt(u, sh.w('les cinq points') - 0.1, 700, 560, bubble('Et les 5 points ?!', 0.8, 60, 60));
    return s; } },
  // 19 · « À 17 ans, tu ramènes un ami à la maison. Ta mère lui demande son village, son père, son grand-père, et son groupe sanguin. »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += ch(A.t, { x: 180, y: 1330, scale: 1.85, t: u, expr: 'worried' }) + ch(pp(800, 'teen', { gender: 'm', hair: { style: 'locs', color: '#1b1210' }, top: { type: 'hoodie', color: '#3d8bff' } }), { x: 450, y: 1330, scale: 1.85, t: u, expr: u > sh.w('son groupe') ? 'scared' : 'worried' });
    s += ch(A.mere, { x: 850, y: 1320, scale: 1.9, t: u, expr: 'serious', pose: 'point', flip: true, talk: true });
    [['village', 'VILLAGE ?', '#007a5e', 440], ['son père', 'PÈRE ?', '#3d8bff', 560], ['grand-père', 'GRAND-PÈRE ?', '#7b3fe4', 680], ['groupe sanguin', 'GROUPE SANGUIN ?', '#ce1126', 800]].forEach(([w, t, c, y]) => { s += PopAt(u, sh.w(w) - 0.1, 540, y, tag(t, c), 0.85); });
    return s; } },
  // 20 · « Puis arrive le jour de tes 18 ans. Ton premier salaire. Tu achètes deux places pour le grand match des Lions. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.t18, { x: 300, y: 1330, scale: 2.0, t: u, expr: 'joy', pose: 'hold_up' });
    s += PopAt(u, sh.w('premier salaire') - 0.1, 720, 700, S.paper(0, 0, 0.8, [['FICHE DE PAIE', 30, INK, -120], ['SALAIRE', 46, '#22b07d', -20], ['✔', 90, '#22b07d', 110]]));
    s += PopAt(u, sh.w('deux places') - 0.1, 640, 1140, ticket(0.9, -8)) + PopAt(u, sh.w('deux places') + 0.15, 700, 1260, ticket(0.9, 6));
    if (u > sh.w('deux places')) s += S.sparkles(680, 1200, u, 6, 220, '#fcd116');
    return s; } },
  // 21 · « Ton père râle pendant tout le trajet. Il dit que c'est trop cher. »
  { at: 'Ton père râle', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u, sh) {
    let s = D.carInside(u);
    s += CH(A.pereJ, { x: 380, y: 1280, scale: 1.9, t: u, expr: 'angry', talk: true }) + CH(A.t18, { x: 740, y: 1290, scale: 1.85, t: u, expr: 'smug' });
    s += D.dashboard() + PopAt(u, sh.w('trop cher') - 0.1, 400, 620, bubble('TROP CHER !', 0.85, 66));
    return s; } },
  // 22 · « Au stade, il ne dit plus rien. »
  { at: 'Au stade', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 960, 1.08] }, draw(u) {
    let s = stadium(u, 0.3);
    s += ch(A.pereJ, { x: 380, y: 1420, scale: 2.0, t: u, expr: 'shocked', pose: 'idle' }) + ch(A.t18, { x: 700, y: 1430, scale: 1.9, t: u, expr: 'smug', pose: 'idle' });
    return s; } },
  // 23 · « Les Lions marquent à la dernière minute. »
  { at: 'Les Lions marquent', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.0], shake: 14 }, draw(u, sh) {
    let s = stadium(u, 0.6) + D.goal(540, 1250, 1.2);
    const b = clamp(u / 0.6); s += S.ball(540 + (1 - b) * 380, 1200 - b * 30 - sin(b * 3.14) * 180, 1.1, u * 400);
    s += G('translate(900,520)', R(-110, -60, 220, 120, '#1d1a26', { r: 16, sw: 5 }) + Tx(0, 24, "90'", 72, '#fcd116'));
    if (u > 0.6) s += G(`translate(540,620) scale(${pop(u, 0.6)})`, Tx(0, 0, 'BUT !', 180, '#fcd116', { stroke: INK, sw: 14 }));
    return s; } },
  // 24 · « Tout le stade explose. »
  { at: 'Tout le stade', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05], shake: 8 }, draw(u) {
    let s = stadium(u, 1.2);
    s += crowd(u, [[1300, 1.55, 6, -40, 1120]], 820, { app: (i) => ({ ...pp(i), top: { type: 'tee', color: CMR[i % 3] } }), expr: 'laugh', pose: (k) => (Math.floor(u * 4) + k) % 2 ? 'cheer' : 'hold_up' });
    s += ch(A.pereJ, { x: 380, y: 1480, scale: 1.9, t: u * 2, expr: 'laugh', pose: 'cheer' }) + ch(A.t18, { x: 700, y: 1490, scale: 1.85, t: u * 2, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 70);
    return s; } },
  // 25 · « Ton père se lève, te prend dans ses bras, et tu le sens pleurer. »
  { at: 'Ton père se lève', cam: { from: [540, 980, 1.15], to: [540, 900, 1.35] }, draw(u, sh) {
    const hug = u > sh.w('te prend') - 0.1;
    let s = stadium(u, 0.8) + S.confetti(u, 40);
    s += ch(A.t18, { x: hug ? 460 : 640, y: 1430, scale: 1.95, t: u, expr: hug ? 'love' : 'laugh' }) + ch(A.pereJ, { x: hug ? 640 : 380, y: 1430, scale: 2.0, t: u, expr: u > sh.w('pleurer') - 0.2 ? 'cry' : 'joy', pose: hug ? 'hug' : 'cheer', flip: true });
    return s; } },
  // 26 · « Il te dit : mon fils, le vrai lion indomptable, c'est toi. »
  { at: 'Il te dit', cam: { from: [540, 860, 1.55], to: [540, 850, 1.7] }, draw(u, sh) {
    let s = stadium(u, 0.3) + dim(0.2);
    const [hx, hy] = AN(A.t18, 380, 1430, 1.9).head;
    if (u > sh.w('lion indomptable') - 0.2) s += G(`translate(${hx},${hy}) scale(${pop(u, sh.w('lion indomptable') - 0.2, 0.4)}) translate(${-hx},${-hy})`, mane(hx, hy, 130, u));
    s += ch(A.t18, { x: 380, y: 1430, scale: 1.9, t: u, expr: 'love' }) + ch(A.pereJ, { x: 700, y: 1430, scale: 2.0, t: u, expr: 'cry', talk: true, flip: true });
    return s; } },
  // 27 · « Et pour la première fois de ta vie, ton père te dit qu'il est fier de toi. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 940, 1.15] }, draw(u) {
    let s = stadium(u, 0.5) + S.wallFlag(310, 380, 460, 'cm', u);
    s += ch(A.pereJ, { x: 420, y: 1440, scale: 2.0, t: u, expr: 'love', pose: 'hug' }) + ch(A.t18, { x: 660, y: 1450, scale: 1.95, t: u, expr: 'love', pose: 'hug', flip: true });
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1080 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', CMR[i % 3], { sw: 4.5 })}</g>`); }
    s += S.confetti(u, 50);
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'crack', at: 0.3, gain: -30 }, { shot: 3, name: 'pop', at: 'Samuel', gain: -26 }, { shot: 4, name: 'pop', at: 'Canon', gain: -26 },
    { shot: 6, name: 'pop', at: 'beignets', gain: -26 }, { shot: 6, name: 'pop', at: 'haricots', gain: -26 }, { shot: 6, name: 'pop', at: 'bouillie', gain: -26 },
    { shot: 8, name: 'cheer', at: 0.2, gain: -32 }, { shot: 8, name: 'pop', at: 'pincent', gain: -24 },
    { shot: 9, name: 'pop', at: 'madame', gain: -26 }, { shot: 10, name: 'boom', at: 0.05, gain: -26 }, { shot: 10, name: 'boom', at: 'camfranglais', gain: -28 },
    { shot: 11, name: 'engine', at: 0, gain: -28 }, { shot: 11, name: 'horn', at: 0.6, gain: -32 },
    { shot: 12, name: 'cheer', at: 0, gain: -28 }, { shot: 13, name: 'hum', at: 0, gain: -42 },
    { shot: 14, name: 'pop', at: 'ndolé', gain: -26 }, { shot: 15, name: 'pop', at: 'on attend', gain: -26 }, { shot: 16, name: 'ding', at: 'plantains', gain: -28 },
    { shot: 18, name: 'pop', at: 'les cinq points', gain: -26 },
    { shot: 19, name: 'pop', at: 'village', gain: -26 }, { shot: 19, name: 'pop', at: 'son père', gain: -26 }, { shot: 19, name: 'pop', at: 'grand-père', gain: -26 }, { shot: 19, name: 'pop', at: 'groupe sanguin', gain: -26 },
    { shot: 20, name: 'cash', at: 'premier salaire', gain: -26 }, { shot: 20, name: 'sparkle', at: 'deux places', gain: -28 },
    { shot: 21, name: 'engine', at: 0, gain: -32 }, { shot: 22, name: 'cheer', at: 0, gain: -34 },
    { shot: 23, name: 'boom', at: 0.55, gain: -22 }, { shot: 24, name: 'cheer', at: 0, gain: -20 },
    { shot: 25, name: 'cheer', at: 0, gain: -30 }, { shot: 26, name: 'pad', at: 0, gain: -36 },
    { shot: 27, name: 'cheer', at: 0.1, gain: -30 }, { shot: 27, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
