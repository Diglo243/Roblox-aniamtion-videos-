// « Pourquoi c'est horrible de naître Emmanuel Macron » — 30 shots, 2D reference style, ~84 s.
// Affectionate cartoon caricature (no real images), public facts only. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/macron
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const FR = ['#0055a4', '#ffffff', '#ef4135'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56, fg = '#ffffff') => R(-230, -54, 460, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, fg, { stroke: INK, sw: 6 });

// ------------------------------------------------------------------ cast (cartoon caricatures)
const EM = { gender: 'm', skin: '#f2c09c', hair: { style: 'side_part', color: '#6b4a2f' } };
const em = (age, top, bottom, o = {}) => ({ ...EM, age, top, bottom: bottom || { type: 'pants', color: '#1f2a52' }, shoes: '#1b1b1b', ...o });
const A = {
  bebe: em('baby', { type: 'long', color: '#bfe6ff', emblem: 'star', emblemColor: '#0055a4' }, { type: 'pants', color: '#bfe6ff' }, { shoes: '#ffffff' }),
  bigSuit: em('kid', { type: 'suit', color: '#1f2a52', tie: '#0055a4' }),
  k: em('kid', { type: 'shirt', color: '#ffffff', bowtie: '#0055a4' }, { type: 'shorts', color: '#1f2a52' }),
  t: em('teen', { type: 'shirt', color: '#bfe6ff' }),
  tCostume: em('teen', { type: 'long', color: '#7b3fe4', stripes: '#ffd23f' }),
  a: em('adult', { type: 'suit', color: '#1f2a52', tie: '#0055a4' }),
  aYoung: em('teen', { type: 'suit', color: '#1f2a52', tie: '#0055a4' }),
  brigitte: { age: 'teen', gender: 'f', skin: '#fde3d1', hair: { style: 'bob', color: '#f2d16b' }, top: { type: 'blazer', color: '#ffffff', shirt: '#1f2a52', tie: false }, bottom: { type: 'skirt', color: '#1f2a52' }, shoes: '#1b1b1b' },
  mamie: { age: 'old', gender: 'f', skin: '#fde3d1', hair: { style: 'bun', color: '#e0e0e0', tie: '#7b3fe4' }, accessory: 'glasses', top: { type: 'cardigan', color: '#9b6bf0', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
  papa: { age: 'adult', gender: 'm', skin: '#f2c09c', hair: { style: 'short', color: '#5d3a1a' }, accessory: 'glasses', top: { type: 'shirt', color: '#ffffff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
  maman: { age: 'adult', gender: 'f', skin: '#f7d2b6', hair: { style: 'bob', color: '#3b2314' }, top: { type: 'shirt', color: '#ffffff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'bob', 'ponytail', 'long', 'side_part'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#bdbdbd'];
const SK = ['#fde3d1', '#f2c09c', '#d9a878', '#b0703f', '#8a5232', '#5e3620'];
const COLS = ['#0055a4', '#ef4135', '#ffd23f', '#3dc9a5', '#ff9ab8', '#7b3fe4', '#e8590c', '#7fd3ff'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.35, accessory: r(10) < 0.2 ? 'glasses' : 'none',
    top: { type: age === 'adult' && r(4) < 0.5 ? 'blazer' : (r(4) < 0.7 ? 'hoodie' : 'tee'), color: c, shirt: '#ffffff', tie: false }, bottom: { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false, view: o.view }); k++; } return s; };

// ------------------------------------------------------------------ local props & decors
const goldOffice = (u) => { let s = R(-300, -300, 1680, 2600, '#f6ecd2', { stroke: false }) + R(-300, -300, 1680, 1400, '#efe0b8', { stroke: false });
  for (let i = 0; i < 7; i++) s += R(-240 + i * 240, 180, 180, 760, 'none', { sw: 6, stroke: '#d9b45a' }) + R(-220 + i * 240, 200, 140, 720, 'none', { sw: 3, stroke: '#e9cf8a' });
  s += Ci(540, 60, 120, '#ffe7a8', { sw: 6 }) + [...Array(8)].map((_, i) => Li(`M540,60l${Math.cos(i / 8 * 6.28) * 160},${Math.sin(i / 8 * 6.28) * 160}`, '#d9b45a', 6)).join('');
  s += R(-300, 1100, 1680, 1400, '#8d5a34', { stroke: false }) + [...Array(12)].map((_, i) => Li(`M${-300 + i * 160},1100l80,1300`, '#7a4a26', 4)).join('') + Li('M-300,1100H1380', INK, 5) + El(540, 1450, 640, 160, '#b23b3b', { sw: 5 }) + El(540, 1450, 540, 120, 'none', { sw: 6, stroke: '#ffd23f' });
  return s; };
const bigDesk = (x, y, k) => G(`translate(${x},${y}) scale(${k})`, R(-380, -60, 760, 50, '#7a4a26', { r: 8, sw: 6 }) + R(-350, -10, 700, 300, '#8d5a34', { sw: 6 }) + R(-300, 40, 240, 200, '#a0703f', { sw: 4 }) + R(60, 40, 240, 200, '#a0703f', { sw: 4 }) + Ci(-180, 140, 10, '#ffd23f', { sw: 3 }) + Ci(180, 140, 10, '#ffd23f', { sw: 3 }));
const stetho = (k = 1) => G(`scale(${k})`, Pa('M-40,-80Q-50,0 0,10Q50,0 40,-80', 'none', { sw: 8, stroke: '#4a5068' }) + Ci(0, 40, 22, '#c8ccd6', { sw: 5 }) + Li('M0,10V20', '#4a5068', 8));
const bookPile = (x, y, k) => G(`translate(${x},${y}) scale(${k})`, [0, 1, 2, 3, 4].map(i => R(-90 + (i % 2) * 10, -40 - i * 40, 180, 40, ['#ef4135', '#0055a4', '#ffd23f', '#3dc9a5', '#7b3fe4'][i], { r: 4, sw: 4 })).join(''));
const bikeOld = (x, y, k) => S.bike(x, y, k, 0);
const piano = (x, y, k, t) => G(`translate(${x},${y}) scale(${k})`, R(-260, -360, 520, 300, '#1d1a26', { r: 16, sw: 6 }) + R(-260, -70, 520, 60, '#ffffff', { sw: 5 }) + [...Array(12)].map((_, i) => Li(`M${-240 + i * 42},-70V-10`, INK, 3) + (i % 7 !== 2 && i % 7 !== 6 ? R(-222 + i * 42, -70, 22, 36, INK, { stroke: false }) : '')).join('') + R(-240, -10, 30, 200, '#1d1a26', { sw: 5 }) + R(210, -10, 30, 200, '#1d1a26', { sw: 5 }) + R(-120, -340, 240, 120, '#f4efe6', { sw: 4 }));
const theatre = (u) => { let s = R(-300, -300, 1680, 2600, '#3b2a5c', { stroke: false }) + R(-300, 900, 1680, 120, '#7a4a26') + R(-300, 1020, 1680, 1400, '#4a3570', { stroke: false });
  s += R(-300, -300, 1680, 260, '#b23b52', { stroke: false }) + Pa('M-300,-40Q0,120 300,-40T900,-40T1380,-40V-300H-300Z', '#c4485f', { sw: 5 }) + Pa('M-300,-40Q-100,500 -160,900H-300Z', '#b23b52', { sw: 5 }) + Pa('M1380,-40Q1180,500 1240,900H1380Z', '#b23b52', { sw: 5 });
  return s + R(310, 160, 460, 100, '#ffffff', { r: 20, sw: 5 }) + Tx(540, 228, 'CLUB THÉÂTRE', 50, '#b23b52'); };
const resultSheet = (k = 1, rot = 0) => G(`rotate(${rot}) scale(${k})`, S.paper(0, 0, 1, [['RÉSULTATS', 44, INK, -130], ['ENS', 40, '#6b5f7a', -70]], { draw: '' }) + G('rotate(-12)', R(-150, -10, 300, 100, 'none', { sw: 8, stroke: '#ef4135', r: 10 }) + Tx(0, 62, 'RECALÉ', 64, '#ef4135')));
const skyline = (u) => { let s = R(-300, -300, 1680, 2600, '#dfe9f5', { stroke: false }); for (let i = 0; i < 9; i++) s += R(-280 + i * 180, 200 + (i % 3) * 80, 140, 1000, ['#9fb4d6', '#b8c6e6', '#8ea5cc'][i % 3], { sw: 4 }) + [...Array(8)].map((_, r) => R(-260 + i * 180, 240 + (i % 3) * 80 + r * 100, 100, 50, '#e8f1fb', { sw: 2 })).join(''); return s + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5); };
const chart = (k = 1) => G(`scale(${k})`, R(-200, -150, 400, 300, '#ffffff', { r: 16, sw: 6 }) + Pa('M-160,100L-80,40L0,70L80,-40L160,-100', 'none', { sw: 10, stroke: '#3dc9a5' }) + Li('M-170,120H170M-170,120V-130', INK, 5));
const ministry = (u) => { let s = goldOffice(u); return s + R(330, 300, 420, 120, '#0055a4', { r: 10, sw: 6 }) + Tx(540, 382, 'MINISTÈRE', 60, '#ffffff'); };
const coffee = (k = 1) => G(`scale(${k})`, R(-30, -50, 60, 60, '#ffffff', { r: 8, sw: 4 }) + Pa('M30,-40q24,10 0,30', 'none', { sw: 5 }) + Li('M-10,-60q-8,-14 0,-28M10,-60q-8,-14 0,-28', '#9aa3b5', 4));
const louvre = (u) => { let s = R(-300, -300, 1680, 2600, '#141a3a', { stroke: false }); for (let i = 0; i < 40; i++) s += Ci((i * 211) % 1600 - 260, (i * 97) % 700 - 200, 3 + (i % 3), '#fff6c8', { stroke: false, op: 0.5 + 0.5 * Math.abs(sin(u * 2 + i)) });
  s += R(-300, 500, 1680, 600, '#2b3360', { sw: 5 }) + [...Array(12)].map((_, i) => R(-260 + i * 140, 560, 80, 140, '#ffd98a', { sw: 3, op: 0.85 })).join('') + [...Array(12)].map((_, i) => R(-260 + i * 140, 760, 80, 140, '#ffd98a', { sw: 3, op: 0.85 })).join('');
  s += Pa('M540,520L820,1060H260Z', '#bfe6ff', { sw: 7, op: 0.9 }) + Li('M540,520L540,1060M400,790H680M330,925H750', '#8ea5cc', 4) + Ci(540, 820, 300, '#ffe9a8', { stroke: false, op: 0.12 });
  return s + R(-300, 1060, 1680, 1400, '#3a3f5c', { stroke: false }) + Li('M-300,1060H1380', INK, 5); };
const tv = (inner) => R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + `<clipPath id="tvm"><rect x="-235" y="-145" width="470" height="290" rx="8"/></clipPath><rect x="-235" y="-145" width="470" height="290" rx="8" fill="#0055a4"/><g clip-path="url(#tvm)">${inner}</g>` + Li('M-60,170L-90,230M60,170L90,230', INK, 10);

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · the little Emmanuel in an oversized suit behind a huge desk, French flag behind him
  { at: 'Pourquoi', cam: { from: [540, 980, 1.0], to: [540, 1000, 1.2] }, draw(u) {
    let s = goldOffice(u) + S.wallFlag(310, 300, 460, 'fr', u);
    s += ch(A.bigSuit, { x: 540, y: 1240, scale: 2.0, t: u, expr: 'smug', pose: 'present', shadow: false }) + bigDesk(540, 1300, 0.95);
    return s; } },
  // 2 · « À ta naissance, à Amiens, tes deux parents sont médecins. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = D.maternite(u) + R(380, 1200, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.4, t: u, expr: 'neutral' });
    s += ch(A.papa, { x: 220, y: 1320, scale: 1.9, t: u, expr: 'happy', pose: 'hold', holdR: stetho(0.7) }) + ch(A.maman, { x: 860, y: 1320, scale: 1.85, t: u, expr: 'love', pose: 'hold', flip: true, holdR: stetho(0.7) });
    s += PopAt(u, 0.4, 540, 560, tag('AMIENS', '#0055a4', 56), 0.8);
    return s; } },
  // 3 · « Ton premier diagnostic : beaucoup trop sérieux pour un bébé. »
  { at: 'Ton premier diagnostic', cam: { from: [540, 1040, 2.0], to: [540, 1040, 2.2] }, draw(u, sh) {
    let s = D.maternite(u) + R(380, 1200, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.4, t: u, expr: 'serious' });
    s += PopAt(u, sh.w('beaucoup trop') - 0.1, 540, 870, S.paper(0, 0, 0.32, [['DIAGNOSTIC', 46, INK, -90], ['TROP', 70, '#ef4135', 10], ['SÉRIEUX', 60, '#ef4135', 90]]));
    return s; } },
  // 4 · « À 5 ans, pendant que les autres jouent dehors, toi, tu lis des livres avec ta grand-mère. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = D.salon(u, { sofa: '#7b3fe4' });
    s += `<clipPath id="win"><rect x="440" y="240" width="200" height="260"/></clipPath>` + R(440, 240, 200, 260, '#bfe6ff', { sw: 6 }) + `<g clip-path="url(#win)">${R(440, 420, 200, 80, '#8bd696', { stroke: false }) + S.ball(500 + sin(u * 3) * 40, 430, 0.4, u * 200) + CH(pp(5, 'kid'), { x: 600, y: 560, scale: 0.8, t: u * 2, expr: 'joy', pose: 'run' })}</g>`;
    s += ch(A.mamie, { x: 700, y: 1300, scale: 1.8, t: u, expr: 'love', pose: 'sit', shadow: false }) + ch(A.k, { x: 400, y: 1310, scale: 1.75, t: u, expr: 'happy', pose: 'hold', holdR: R(-50, -40, 100, 70, '#ef4135', { r: 4, sw: 4 }), shadow: false });
    s += bookPile(940, 1330, 0.9);
    return s; } },
  // 5 · « Elle t'apprend tout. Tu lis Molière avant de savoir faire du vélo. »
  { at: 'Elle t\'apprend', cam: { from: [540, 1000, 1.15], to: [540, 1000, 1.22] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#7b3fe4' });
    s += ch(A.mamie, { x: 700, y: 1300, scale: 1.8, t: u, expr: 'love', pose: 'point', shadow: false }) + ch(A.k, { x: 400, y: 1310, scale: 1.75, t: u, expr: 'smug', pose: 'hold_up', holdR: R(-60, -50, 120, 90, '#0055a4', { r: 4, sw: 4 }), shadow: false });
    s += PopAt(u, sh.w('Molière') - 0.1, 400, 640, tag('MOLIÈRE', '#0055a4', 56), 0.8) + PopAt(u, sh.w('vélo') - 0.2, 900, 1400, bikeOld(0, 0, 0.6) + Tx(0, -160, 'plus tard…', 40, '#9aa3b5', { stroke: INK, sw: 4 }));
    return s; } },
  // 6 · « Les autres enfants ne comprennent pas pourquoi tu parles comme un adulte. »
  { at: 'Les autres enfants', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.cour(u);
    s += ch(A.k, { x: 300, y: 1380, scale: 1.85, t: u, expr: 'serious', pose: 'present', talk: true });
    s += crowd(u, [[1350, 1.6, 3, 560, 960]], 20, { age: () => 'kid', expr: 'shocked' });
    s += PopAt(u, 0.2, 380, 640, bubble('Néanmoins, je pense que…', 0.7, 52)) + PopAt(u, sh.w('comme un adulte') - 0.2, 760, 880, Tx(0, 0, '???', 90, '#ffd23f', { stroke: INK, sw: 8 }));
    return s; } },
  // 7 · « À 8 ans, tu fais du piano. Tous les jours. Même le dimanche. Le voisin connaît tes morceaux par cœur. »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    s += piano(380, 1360, 0.95, u) + ch(A.k, { x: 380, y: 1440, scale: 1.7, t: u * 2, expr: 'happy', pose: 'hold', view: 'back', shadow: false }) + S.notes(500, 900, u, 4);
    const nb = u > sh.w('Le voisin') - 0.2;
    s += R(760, 300, 30, 1100, '#c9b79c', { sw: 5 });
    if (nb) s += ch(pp(40, 'adult', { gender: 'm', hair: { style: 'bald', color: '#5d3a1a' }, top: { type: 'long', color: '#3dc9a5', stripes: '#ffffff' } }), { x: 960, y: 1360, scale: 1.75, t: u * 2, expr: 'sleepy', pose: 'hold_up', talk: true, flip: true }) + S.notes(960, 860, u + 1, 3);
    s += PopAt(u, sh.w('Même le dimanche') - 0.1, 380, 560, tag('DIMANCHE', '#ef4135', 50), 0.7);
    return s; } },
  // 8 · « À 15 ans, au lycée, tu t'inscris au club de théâtre. Tu y rencontres Brigitte. »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 900, 1.08] }, draw(u, sh) {
    let s = theatre(u) + S.spotlight(540, -300, 900, 300, 0.35);
    s += ch(A.tCostume, { x: 380, y: 900, scale: 1.8, t: u, expr: 'happy', pose: 'present' });
    if (u > sh.w('Brigitte') - 0.3) s += ch(A.brigitte, { x: 700, y: 900, scale: 1.8, t: u, expr: 'happy', pose: 'wave', flip: true }) + PopAt(u, sh.w('Brigitte') - 0.1, 540, 520, S.realHeart(0, 0, 1.4));
    return s; } },
  // 9 · « Tout le monde dit que ça ne durera pas. Spoiler : ça dure. »
  { at: 'Tout le monde dit', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = theatre(u) + S.spotlight(540, -300, 900, 300, 0.35);
    s += ch(A.tCostume, { x: 420, y: 900, scale: 1.8, t: u, expr: 'love' }) + ch(A.brigitte, { x: 660, y: 900, scale: 1.8, t: u, expr: 'love', flip: true });
    s += crowd(u, [[1380, 1.6, 5, -40, 1120]], 60, { age: () => 'teen', expr: 'smug', view: undefined, pose: 'cross' });
    if (u > sh.w('Spoiler') - 0.1) { s += PopAt(u, sh.w('Spoiler') - 0.1, 540, 420, tag('SPOILER', '#7b3fe4', 60), 0.9); const k = 1 + clamp((u - sh.w('ça dure')) / 0.8) * 1.6; s += G(`translate(540,620) scale(${u > sh.w('ça dure') - 0.1 ? k : 0.01})`, S.realHeart(0, 0, 1.2)); }
    return s; } },
  // 10 · « À 16 ans, tu pars à Paris. Tu rates deux fois le concours de l'École normale supérieure. »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#dfe9f5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    s += Pa('M800,1100L880,600L960,1100Z', 'none', { sw: 10, stroke: '#6b5f7a' }) + Li('M820,960H940M845,800H915M880,600V480', '#6b5f7a', 8) + S.suitcase(560, 1400, 0.8, '#0055a4');
    s += ch(A.t, { x: 330, y: 1400, scale: 1.95, t: u, expr: u > sh.w('deux fois') ? 'shocked' : 'happy', pose: u > sh.w('deux fois') ? 'hands_face' : 'wave' });
    s += PopAt(u, sh.w('deux fois') - 0.1, 600, 640, resultSheet(0.6, -8)) + PopAt(u, sh.w('deux fois') + 0.35, 740, 800, resultSheet(0.6, 6));
    return s; } },
  // 11 · « Pour la première fois de ta vie, tu n'es pas le premier. »
  { at: 'Pour la première fois de ta vie tu n\'es', cam: { from: [540, 880, 1.6], to: [540, 880, 1.7] }, draw(u) {
    return R(-300, -300, 1680, 2600, '#dfe9f5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + ch(A.t, { x: 540, y: 1400, scale: 1.95, t: u, expr: 'cry', pose: 'cry' }) + PopAt(u, 0.3, 760, 640, Tx(0, 0, '2ᵉ', 130, '#9aa3b5', { stroke: INK, sw: 10 })); } },
  // 12 · « À 24 ans, l'ENA. À 30 ans, tu deviens banquier. »
  { at: 'À 24 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const bank = u > sh.w('À 30 ans') - 0.1;
    let s = bank ? skyline(u) + G('translate(820,720)', chart(0.8)) : goldOffice(u);
    s += ch(bank ? A.aYoung : A.t, { x: 360, y: 1400, scale: 2.0, t: u, expr: 'smug', pose: 'hold_up', holdR: bank ? undefined : S.paper(0, -30, 0.25, [['ENA', 90, '#0055a4', 20]]) });
    if (bank) s += PopAt(u, sh.w('banquier') - 0.1, 360, 620, tag('BANQUIER', '#3dc9a5', 56), 0.8);
    return s; } },
  // 13 · « Ta famille ne comprend toujours pas ton métier. Ta grand-mère, elle, est fière quand même. »
  { at: 'Ta famille', cam: { from: [540, 1000, 1.05], to: [540, 980, 1.1] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    const proud = u > sh.w('Ta grand-mère') - 0.2;
    s += ch(A.papa, { x: 140, y: 1300, scale: 1.75, t: u, expr: 'worried', shadow: false }) + ch(A.maman, { x: 340, y: 1300, scale: 1.7, t: u, expr: 'worried', shadow: false }) + ch(A.aYoung, { x: 580, y: 1320, scale: 1.85, t: u, expr: 'happy', pose: 'present' }) + ch(A.mamie, { x: 880, y: 1300, scale: 1.7, t: u, expr: proud ? 'love' : 'happy', pose: proud ? 'cheer' : 'idle', flip: true, shadow: false });
    if (!proud) s += PopAt(u, 0.2, 140, 760, Tx(0, 0, '?', 100, '#ffd23f', { stroke: INK, sw: 8 })) + PopAt(u, 0.35, 340, 760, Tx(0, 0, '?', 100, '#ffd23f', { stroke: INK, sw: 8 }));
    else for (let i = 0; i < 5; i++) { const a = (u * 0.5 + i / 5) % 1; s += S.realHeart(820 + (i % 3) * 50, 900 - a * 260, 0.8, 1 - a); }
    return s; } },
  // 14 · « À 36 ans, tu deviens ministre. Tu as l'air tellement jeune que tout le monde te prend pour le stagiaire. »
  { at: 'À 36 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = ministry(u);
    const stag = u > sh.w('le stagiaire') - 0.3;
    s += ch(pp(70, 'adult', { gender: 'm', hair: { style: 'bald', color: '#5d3a1a' }, beard: true, top: { type: 'suit', color: '#4a5068', tie: '#ef4135' } }), { x: 820, y: 1400, scale: 1.95, t: u, expr: stag ? 'smug' : 'happy', pose: stag ? 'present' : 'idle', flip: true, holdR: stag ? coffee(0.7) : undefined, talk: stag });
    s += ch(A.a, { x: 360, y: 1400, scale: 1.9, t: u, expr: stag ? 'shocked' : 'smug', pose: 'idle' });
    if (stag) s += PopAt(u, sh.w('le stagiaire') - 0.3, 360, 1060, R(-90, -30, 180, 60, '#ffd23f', { r: 8, sw: 4 }) + Tx(0, 14, 'STAGIAIRE', 32, INK));
    s += PopAt(u, sh.w('ministre') - 0.1, 540, 620, tag('MINISTRE', '#0055a4', 56), 0.8);
    return s; } },
  // 15 · « À 38 ans, tu crées ton propre mouvement politique. Tout le monde rigole. Même tes amis. »
  { at: 'À 38 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>MEETING<');
    const laugh = u > sh.w('Tout le monde rigole') - 0.2;
    s += crowd(u, [[1250, 1.45, 6]], 80, { expr: laugh ? 'laugh' : 'neutral', pose: laugh ? 'point' : 'idle' });
    s += ch(A.a, { x: 540, y: 1430, scale: 1.95, t: u, expr: 'happy', pose: 'hold_up', holdR: G('scale(0.5)', R(-150, -260, 300, 140, '#ffffff', { r: 14, sw: 6 }) + Tx(0, -170, 'MON', 50, '#0055a4') + Tx(0, -130, 'MOUVEMENT', 40, '#ef4135') + Li('M0,-120V60', INK, 10)) });
    return s; } },
  // 16 · « Un an plus tard, plus personne ne rigole. »
  { at: 'Un an plus tard', cam: { from: [540, 980, 1.0], to: [540, 980, 1.04] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>MEETING<') + crowd(u, [[1250, 1.45, 6]], 80, { expr: 'shocked' }) + ch(A.a, { x: 540, y: 1430, scale: 1.95, t: u, expr: 'smug', pose: 'cross' });
    s += PopAt(u, 0.05, 540, 620, R(-150, -60, 300, 120, '#1d1a26', { r: 16, sw: 5 }) + Tx(0, 22, '+1 AN', 64, '#ffd23f'));
    return s; } },
  // 17 · « Puis arrive le soir du 7 mai 2017. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u) {
    let s = louvre(u) + dim(0.2);
    s += G(`translate(540,620) scale(${0.9 + 0.1 * pop(u, 0.1)})`, R(-220, -150, 440, 300, '#ffffff', { r: 16, sw: 6 }) + R(-220, -150, 440, 80, '#ef4135', { r: 16, sw: 6 }) + Tx(0, -95, 'MAI 2017', 44, '#ffffff') + Tx(0, 90, '7', 160, INK));
    return s; } },
  // 18 · « Tu as 39 ans. Tu viens d'être élu président de la République. Le plus jeune de l'histoire. »
  { at: 'Tu as 39 ans', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#1f2a52', wall2: '#2b3360', sofa: '#0055a4' }) + dim(0.15);
    s += G('translate(540,620)', tv(Tx(0, 20, 'ÉLU', 110, '#ffffff', { stroke: INK, sw: 8 }) + `<g transform="translate(0,90) scale(0.8)">${CH(A.a, { x: 0, y: 260, scale: 1.0, t: u, expr: 'joy', still: true })}</g>`));
    s += PopAt(u, sh.w('39 ans') - 0.1, 260, 1020, tag('39 ANS', '#ef4135', 56), 0.75) + PopAt(u, sh.w('plus jeune') - 0.1, 820, 1020, tag('LE + JEUNE', '#0055a4', 50), 0.75);
    s += crowd(u, [[1450, 1.6, 6, -40, 1120]], 120, { expr: 'joy', pose: 'cheer', view: 'back' }) + S.confetti(u, 60);
    return s; } },
  // 19 · « Devant le Louvre, des milliers de personnes t'attendent. »
  { at: 'Devant le Louvre', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = louvre(u) + crowd(u, [[1300, 1.2, 10], [1450, 1.4, 9, -40, 1120]], 200, { expr: 'joy', pose: (k) => k % 3 ? 'cheer' : 'hold_up', view: 'back' });
    for (let i = 0; i < 6; i++) s += G(`translate(${60 + i * 190},${1010 + (i % 2) * 40}) rotate(${sin(u * 3 + i) * 8})`, Li('M0,0V-120', INK, 6) + `<g transform="translate(0,-120)">${S.wallFlag(0, 0, 90, 'fr', u).replace(/<circle[^>]*>/g, '')}</g>`);
    return s; } },
  // 20 · « Tu marches seul, dans la nuit, pendant que résonne l'Hymne à la joie. »
  { at: 'Tu marches seul', cam: { from: [540, 1100, 1.15], to: [540, 1000, 1.25] }, draw(u) {
    let s = louvre(u) + S.spotlight(540, -300, 1500, 220, 0.35);
    s += ch(A.a, { x: 540, y: 1560 - clamp(u / 3) * 160, scale: 1.9 - clamp(u / 3) * 0.2, t: u * 1.2, expr: 'serious', view: 'back' }) + S.notes(300, 900, u, 4);
    return s; } },
  // 21 · « Tu entends ton propre cœur battre. »
  { at: 'Tu entends', cam: { from: [540, 900, 1.6], to: [540, 900, 1.7] }, draw(u) {
    const beat = 1 + 0.18 * Math.max(0, sin(u * 7.5));
    return louvre(u) + dim(0.3) + ch(A.a, { x: 540, y: 1400, scale: 1.95, t: u, expr: 'serious' }) + G(`translate(540,1080) scale(${beat})`, S.realHeart(0, 0, 1.3)); } },
  // 22 · « Dans la foule, tu cherches un visage que tu ne trouveras pas. Celui de ta grand-mère, partie quelques années plus tôt. »
  { at: 'Dans la foule', cam: { from: [540, 880, 1.5], to: [540, 880, 1.6] }, draw(u, sh) {
    let s = louvre(u) + dim(0.25) + ch(A.a, { x: 540, y: 1400, scale: 1.95, t: u, expr: 'sad', gaze: sin(u * 1.5) });
    if (u > sh.w('Celui de ta grand-mère') - 0.3) s += G(`translate(690,560) scale(${0.8 * pop(u, sh.w('Celui de ta grand-mère') - 0.3, 0.4)})`, Ci(0, 0, 200, '#fff6e0', { sw: 6 }) + Ci(-190, 210, 30, '#fff6e0', { sw: 5 }) + `<clipPath id="mem"><circle cx="0" cy="0" r="194"/></clipPath><g clip-path="url(#mem)">${R(-200, -200, 400, 400, '#ffe7a8', { stroke: false }) + CH(A.mamie, { x: -60, y: 330, scale: 1.2, t: u, expr: 'love', still: true }) + CH(A.k, { x: 90, y: 330, scale: 1.1, t: u, expr: 'happy', still: true })}</g>`);
    return s; } },
  // 23 · « Tu lèves les yeux vers le ciel. »
  { at: 'Tu lèves les yeux', cam: { from: [540, 1000, 1.0], to: [540, 600, 1.2] }, draw(u) {
    let s = louvre(u) + ch(A.a, { x: 540, y: 1400, scale: 1.95, t: u, expr: 'sad', view: 'back' });
    const b = 0.5 + 0.5 * Math.abs(sin(u * 2));
    s += Ci(760, 140, 40 + b * 20, '#fff6c8', { stroke: false, op: 0.3 }) + `<path d="${S.starD(760, 140, 30, 12)}" fill="#fff6c8" stroke="${INK}" stroke-width="3"/>`;
    return s; } },
  // 24 · « Et pour la première fois de ta vie, tu as l'impression qu'elle t'a appris à lire pour ce moment-là. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1000, 1.1], to: [540, 940, 1.2] }, draw(u) {
    let s = louvre(u) + Ci(540, 900, 420, '#ffe9a8', { stroke: false, op: 0.12 });
    s += ch(A.a, { x: 540, y: 1430, scale: 1.95, t: u, expr: 'love', pose: 'hold', holdR: G('scale(0.6)', Pa('M-120,-60L0,-40L120,-60V60L0,80L-120,60Z', '#ffffff', { sw: 5 }) + Li('M0,-40V80', INK, 4) + Ci(0, 0, 120, '#fff6c8', { stroke: false, op: 0.35 })) });
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', FR[i % 3], { sw: 4.5 })}</g>`); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'sparkle', at: 0.1, gain: -28 },
    { shot: 2, name: 'pop', at: 0.4, gain: -26 }, { shot: 3, name: 'pop', at: 'beaucoup trop', gain: -26 },
    { shot: 5, name: 'pop', at: 'Molière', gain: -26 }, { shot: 5, name: 'pop', at: 'vélo', gain: -28 },
    { shot: 6, name: 'pop', at: 0.2, gain: -26 }, { shot: 7, name: 'ding', at: 0.2, gain: -30 }, { shot: 7, name: 'pop', at: 'Même le dimanche', gain: -28 },
    { shot: 8, name: 'sparkle', at: 'Brigitte', gain: -28 }, { shot: 9, name: 'pop', at: 'Spoiler', gain: -26 }, { shot: 9, name: 'sparkle', at: 'ça dure', gain: -28 },
    { shot: 10, name: 'boom', at: 'deux fois', gain: -28 }, { shot: 10, name: 'boom', at: 'deux fois', gain: -30 },
    { shot: 12, name: 'cash', at: 'banquier', gain: -26 }, { shot: 13, name: 'sparkle', at: 'Ta grand-mère', gain: -30 },
    { shot: 14, name: 'pop', at: 'ministre', gain: -26 }, { shot: 14, name: 'pop', at: 'le stagiaire', gain: -26 },
    { shot: 15, name: 'cheer', at: 'Tout le monde rigole', gain: -32 }, { shot: 16, name: 'pop', at: 0.05, gain: -26 },
    { shot: 17, name: 'pad', at: 0, gain: -38 }, { shot: 18, name: 'cheer', at: 0.1, gain: -24 },
    { shot: 19, name: 'cheer', at: 0, gain: -30 }, { shot: 21, name: 'heartbeat', at: 0, gain: -24 },
    { shot: 23, name: 'sparkle', at: 0.3, gain: -28 }, { shot: 24, name: 'cheer', at: 0.2, gain: -34 },
  ],
};
