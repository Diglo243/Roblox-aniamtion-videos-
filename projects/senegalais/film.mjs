// « Pourquoi c'est horrible de naître Sénégalais » — 29 shots, 2D reference style, ~86 s.
// Country rule (CLAUDE.md): intro family in Senegal flag t-shirts + green shorts, Senegalese skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/senegalais
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], chest: [x, y + (p.top + p.th * 0.5) * k] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const SEN = ['#00853f', '#fdef42', '#e31b23'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56) => R(-230, -54, 460, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, '#ffffff', { stroke: INK, sw: 6 });

// ------------------------------------------------------------------ cast (Senegalese skin tones, assets/formats/pays/pays.json)
const SK = ['#46281a', '#5e3620', '#3a2016', '#6b3d22'];
const FLAGTEE = { type: 'tee', color: '#00853f', flag: 'sn' }, FLAGSHORT = { type: 'shorts', color: '#00853f' };
const hero = (age, top, bottom) => ({ age, gender: 'm', skin: '#46281a', hair: { style: 'short', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#fdef42', emblem: 'star', emblemColor: '#00853f' }, { type: 'pants', color: '#fdef42' }),
  p3: hero('baby', { type: 'tee', color: '#e31b23', emblem: 'star', emblemColor: '#fdef42' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#fdef42', emblem: 'star', emblemColor: '#00853f' }, { type: 'shorts', color: '#1f2a52' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  t: hero('teen', { type: 'hoodie', color: '#00853f' }),
  tBoubou: hero('teen', { type: 'dress', color: '#3d8bff', stripes: '#ffffff', sleeves: 'long' }, { type: 'pants', color: '#3d8bff' }),
  t18: hero('teen', { type: 'dress', color: '#ffffff', stripes: '#fdef42', sleeves: 'long' }, { type: 'pants', color: '#ffffff' }),
  frere: { age: 'teen', gender: 'm', skin: '#5e3620', hair: { style: 'buzz', color: '#1b1210' }, top: { type: 'tee', color: '#3d8bff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#3a2016', hair: { style: 'short', color: '#1b1210' }, beard: true, top: { type: 'dress', color: '#00853f', stripes: '#fdef42', sleeves: 'long' }, bottom: { type: 'pants', color: '#00853f' }, shoes: '#c98b55' },
  pereF: { age: 'adult', gender: 'm', build: 'big', skin: '#3a2016', hair: { style: 'short', color: '#1b1210' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  mere: { age: 'adult', gender: 'f', skin: '#46281a', hair: { style: 'hijab', color: '#e31b23' }, top: { type: 'dress', color: '#fdef42', stripes: '#e31b23', sleeves: 'short' }, bottom: { type: 'skirt', color: '#fdef42' }, shoes: '#e31b23' },
  mereF: { age: 'adult', gender: 'f', skin: '#46281a', hair: { style: 'hijab', color: '#e31b23' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  oncle: { age: 'adult', gender: 'm', skin: '#5e3620', hair: { style: 'buzz', color: '#3b2314' }, beard: true, accessory: 'glasses', top: { type: 'dress', color: '#7b3fe4', stripes: '#ffffff', sleeves: 'long' }, bottom: { type: 'pants', color: '#7b3fe4' }, shoes: '#c98b55' },
  mamie: { age: 'old', gender: 'f', skin: '#46281a', hair: { style: 'hijab', color: '#ff6b9a' }, accessory: 'glasses', top: { type: 'dress', color: '#ff6b9a', stripes: '#fdef42', sleeves: 'long' }, bottom: { type: 'skirt', color: '#ff6b9a' }, shoes: '#fdef42' },
  papi: { age: 'old', gender: 'm', skin: '#3a2016', hair: { style: 'short', color: '#e0e0e0' }, beard: true, hat: 'cap', hatColor: '#ffffff', top: { type: 'dress', color: '#f4efe6', stripes: '#c9b79c', sleeves: 'long' }, bottom: { type: 'pants', color: '#f4efe6' }, shoes: '#c98b55' },
  prof: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'braids', color: '#1b1210' }, accessory: 'glasses', top: { type: 'cardigan', color: '#e8590c', shirt: '#ffffff', trim: '#fdef42' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'bob', 'ponytail', 'hijab'], HC = ['#1b1210', '#2a1a12', '#1b1210'];
const COLS = ['#00853f', '#fdef42', '#e31b23', '#3d8bff', '#ff6b9a', '#7b3fe4', '#e8590c', '#3dc9a5'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'hijab'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: st === 'hijab' ? COLS[Math.floor(r(6) * 8)] : HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.4,
    top: fem ? { type: 'dress', color: c, stripes: COLS[Math.floor(r(7) * 8)], sleeves: 'short' } : { type: r(4) < 0.5 ? 'tee' : 'dress', color: c, stripes: '#ffffff', sleeves: 'long' }, bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: r(4) < 0.5 ? '#2b3150' : c }, shoes: r(8) < 0.5 ? '#ffffff' : '#c98b55', ...o };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false }); k++; } return s; };

// ------------------------------------------------------------------ local props
const thieb = (x, y, k = 1, fish = true) => G(`translate(${x},${y}) scale(${k})`, El(0, 0, 330, 80, '#c8ccd6', { sw: 6 }) + El(0, -10, 290, 62, '#d9822b', { sw: 4 }) + [...Array(26)].map((_, i) => Ci(-240 + (i * 61) % 480, -30 + (i * 17) % 50, 6, '#c86a1f', { stroke: false })).join('') + Ci(-120, -30, 30, '#ff7a1a', { sw: 4 }) + Ci(110, -20, 26, '#7fbf4d', { sw: 4 }) + El(10, -50, 34, 22, '#f2e6c8', { sw: 4 }) + (fish ? Pa('M-60,-40Q0,-80 70,-40Q0,-6 -60,-40Z', '#c98b55', { sw: 5 }) + Pa('M70,-40L110,-64V-16Z', '#c98b55', { sw: 5 }) : ''));
const fishBit = (k = 1) => G(`scale(${k})`, Pa('M-50,0Q0,-34 50,0Q0,30 -50,0Z', '#c98b55', { sw: 5 }) + Pa('M50,0L80,-20V20Z', '#c98b55', { sw: 5 }));
const sheep = (x, y, k = 1, t = 0, name = '') => G(`translate(${x},${y}) scale(${k})`, [-80, -30, 20, 70].map(dx => R(dx - 12, -60, 24, 70, INK, { r: 10, stroke: false })).join('') + [[-90, -110], [-40, -140], [10, -140], [60, -110], [-60, -80], [0, -90], [50, -80], [-100, -70], [90, -70]].map(([a, b]) => Ci(a, b, 46, '#f4efe6', { sw: 5 })).join('') + El(130, -140, 50, 40, '#3a2f2a', { sw: 5 }) + Pa('M105,-170q-30,-30 -10,-50', 'none', { sw: 8, stroke: '#c9b79c' }) + Ci(140, -150, 6, '#ffffff', { stroke: false }) + Ci(142, -150, 3, INK, { stroke: false }) + (name ? R(-120, -40, 240, 70, '#ffd23f', { r: 16, sw: 5 }) + Tx(0, 10, name, 44, INK) : ''));
const goat = (k = 1) => G(`scale(${k})`, El(0, 0, 60, 44, '#ffffff', { sw: 5 }) + Pa('M-30,-34l-20,-34M30,-34l20,-34', 'none', { sw: 7, stroke: '#c9b79c' }) + Ci(-18, -4, 6, INK, { stroke: false }) + Ci(18, -4, 6, INK, { stroke: false }) + El(0, 24, 16, 10, '#ff9ab8', { sw: 3 }) + Pa('M-6,38L0,62L6,38Z', '#ffffff', { sw: 3 }));
const teapot = (k = 1, pour = 0) => G(`scale(${k}) rotate(${-pour * 40})`, Pa('M-60,0Q-70,-80 0,-90Q70,-80 60,0Z', '#c8ccd6', { sw: 5 }) + R(-20, -110, 40, 24, '#9aa3b5', { r: 6, sw: 4 }) + Pa('M55,-40Q100,-50 120,-90', 'none', { sw: 10 }) + Pa('M-60,-60Q-110,-50 -60,-10', 'none', { sw: 8 }));
const glassT = (x, y, k = 1, fill = 0.7, foam = 0) => G(`translate(${x},${y}) scale(${k})`, Pa('M-22,-60H22L16,0H-16Z', '#ffffff', { sw: 4 }) + Pa(`M${-20 + (1 - fill) * 2},${-60 + 60 * (1 - fill)}H${20 - (1 - fill) * 2}L16,0H-16Z`, '#b5651d', { stroke: false, op: 0.85 }) + (foam ? El(0, -60 + 60 * (1 - fill) - foam * 14, 22, 10 + foam * 12, '#fff3d6', { sw: 3 }) : ''));
const stove = (x, y, k = 1, t = 0) => G(`translate(${x},${y}) scale(${k})`, R(-60, -40, 120, 60, '#4a4f5a', { r: 8, sw: 5 }) + [0, 1, 2].map(i => Ci(-30 + i * 30, -46, 12, '#ff7a1a', { stroke: false, op: 0.6 + 0.3 * Math.abs(sin(t * 6 + i)) })).join(''));
const mat = (x, y, w, h) => R(x - w / 2, y - h / 2, w, h, '#e9c46a', { r: 10, sw: 5 }) + [...Array(8)].map((_, i) => Li(`M${x - w / 2 + 20},${y - h / 2 + 12 + i * (h - 24) / 7}H${x + w / 2 - 20}`, i % 2 ? '#e76f51' : '#2a9d8f', 6)).join('');
const baobab = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, Pa('M-110,0Q-90,-300 -70,-420L70,-420Q90,-300 110,0Z', '#8d6e55', { sw: 7 }) + Li('M-70,-420L-200,-560M-30,-420L-60,-620M30,-420L80,-620M70,-420L220,-540', '#8d6e55', 40) + Li('M-70,-420L-200,-560M-30,-420L-60,-620M30,-420L80,-620M70,-420L220,-540', INK, 0) + [[-210, -580, 90], [-60, -650, 110], [90, -650, 100], [230, -560, 90], [0, -560, 120]].map(([a, b, r]) => El(a, b, r, r * 0.55, '#5f8f3e', { sw: 5 })).join(''));
const sunsetSky = (u) => { let s = R(-300, -300, 1680, 2600, '#ffb36b', { stroke: false }) + R(-300, -300, 1680, 600, '#ff8a5c', { stroke: false }) + Ci(820, 620, 140, '#ffe08a', { stroke: false }); s += R(-300, 1050, 1680, 1400, '#e3b36d', { stroke: false }) + Li('M-300,1050H1380', INK, 5) + Pa('M-300,1050Q200,980 600,1040T1380,1020V1060H-300Z', '#d29a55', { stroke: false }); return s; };
const carRapide = (x, y, k, inner = '') => G(`translate(${x},${y}) scale(${k})`, R(-360, -380, 720, 340, '#fdd835', { r: 40, sw: 6 }) + R(-360, -250, 720, 60, '#3d8bff', { stroke: false }) + [0, 1, 2, 3].map(i => R(-320 + i * 160, -350, 130, 100, '#bfe6ff', { r: 12, sw: 4 })).join('') + inner + Tx(0, -205, 'ALHAMDOULILLAH', 34, '#ffffff', { stroke: INK, sw: 4 }) + Ci(-230, -30, 64, '#2b2f3a', { sw: 6 }) + Ci(230, -30, 64, '#2b2f3a', { sw: 6 }) + Ci(-230, -30, 24, '#9aa3b5', { sw: 4 }) + Ci(230, -30, 24, '#9aa3b5', { sw: 4 }) + R(-400, -420, 140, 40, '#8d6e55', { r: 8, sw: 4 }));
const chrono = (txt) => R(-150, -70, 300, 140, '#1d1a26', { r: 20, sw: 6 }) + Tx(0, 28, txt, 80, '#ff6b6b');
const arena = (u) => { let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false }); for (let r = 0; r < 5; r++) for (let i = 0; i < 16; i++) s += Ci(-260 + i * 100 + (r % 2) * 50, 300 + r * 80, 28, SEN[(i + r) % 3], { sw: 3 }); return s + R(-300, 760, 1680, 1600, '#e7cfa0', { stroke: false }) + Li('M-300,760H1380', INK, 5) + El(540, 1300, 500, 120, 'none', { stroke: '#ffffff', sw: 8 }); };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in Senegal flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#00853f' }) + S.bunting(150, SEN, u) + S.wallFlag(270, 330, 540, 'sn', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(14, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance, ta maison est déjà pleine. La teranga, c'est tout le quartier qui vient te voir. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 980, 1.0] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    s += crowd(u, [[1120, 1.25, 8], [1260, 1.4, 7, -20, 1100]], 20, { expr: 'love', skip: (x, y) => y > 1200 && Math.abs(x - 540) < 160 });
    s += R(380, 1300, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1320, scale: 1.35, t: u, expr: 'happy' });
    s += PopAt(u, sh.w('La teranga') - 0.1, 540, 520, R(-220, -60, 440, 120, '#00853f', { r: 24, sw: 6 }) + Tx(0, 22, 'TERANGA', 70, '#ffffff', { stroke: INK, sw: 6 }));
    return s; } },
  // 3 · « Et qui reste manger. »
  { at: 'Et qui reste', cam: { from: [540, 1060, 1.1], to: [540, 1060, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    s += crowd(u, [[1180, 1.35, 7]], 20, { expr: 'joy', pose: 'sit' }) + thieb(540, 1330, 1.25);
    return s; } },
  // 4 · « À 3 ans, tu découvres le thiéboudienne. Toute la famille mange dans le même grand plat. »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1060, 1.05], to: [540, 1080, 1.12] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#f6e3c8', { stroke: false }) + R(-300, 1100, 1680, 1400, '#d9bfa0', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + El(540, 1360, 640, 160, '#e9c46a', { sw: 5 });
    s += ch(A.pere, { x: 180, y: 1270, scale: 1.65, t: u, expr: 'happy', pose: 'sit', shadow: false }) + ch(A.frere, { x: 380, y: 1240, scale: 1.6, t: u, expr: 'smug', pose: 'sit', shadow: false }) + ch(A.mere, { x: 900, y: 1270, scale: 1.65, t: u, expr: 'happy', pose: 'sit', shadow: false });
    s += ch(A.p3, { x: 680, y: 1260, scale: 1.8, t: u, expr: 'love', pose: 'sit', shadow: false });
    s += PopAt(u, sh.w('thiéboudienne') - 0.2, 540, 1400, thieb(0, 0, 1.15));
    return s; } },
  // 5 · « Et ton grand frère pique toujours ton morceau de poisson. »
  { at: 'Et ton grand frère', cam: { from: [540, 1220, 1.6], to: [540, 1220, 1.7] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#f6e3c8', { stroke: false }) + R(-300, 1100, 1680, 1400, '#d9bfa0', { stroke: false }) + El(540, 1360, 640, 160, '#e9c46a', { sw: 5 });
    s += ch(A.frere, { x: 330, y: 1240, scale: 1.6, t: u, expr: 'smug', pose: 'reach', shadow: false }) + ch(A.p3, { x: 740, y: 1260, scale: 1.8, t: u, expr: u > sh.w('poisson') - 0.3 ? 'shocked' : 'happy', pose: 'sit', shadow: false });
    s += thieb(540, 1400, 1.15, false);
    const a = clamp((u - sh.w('pique') + 0.1) / 0.6); s += G(`translate(${560 - a * 240},${1340 - a * 120})`, fishBit(0.9)) + (a > 0.2 ? Li(`M${620 - a * 240},1330h80M${630 - a * 240},1360h60`, '#ffffff', 7) : '');
    return s; } },
  // 6 · « À 5 ans, dans ta classe, il y a six Mamadou, quatre Fatou et trois Abdoulaye. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = D.classe(u);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) s += ch(pp(100 + r * 5 + i, 'kid'), { x: 120 + i * 210, y: 1230 + r * 170, scale: 1.3 + r * 0.15, t: u + i, expr: 'happy', shadow: false }) + D.desk(120 + i * 210, 1160 + r * 170, 0.55 + r * 0.08);
    s += PopAt(u, sh.w('six Mamadou') - 0.1, 300, 760, tag('6 MAMADOU', '#00853f', 50), 0.8) + PopAt(u, sh.w('quatre Fatou') - 0.1, 780, 760, tag('4 FATOU', '#e8590c', 50), 0.8) + PopAt(u, sh.w('trois Abdoulaye') - 0.1, 540, 900, tag('3 ABDOULAYE', '#e31b23', 50), 0.8);
    return s; } },
  // 7 · « Quand la maîtresse fait l'appel, la moitié de la classe se lève. »
  { at: 'Quand la maîtresse', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = D.classe(u);
    const up = u > sh.w('se lève') - 0.3;
    s += ch(A.prof, { x: 950, y: 1150, scale: 1.6, t: u, expr: up ? 'shocked' : 'neutral', pose: 'point', flip: true, talk: u < sh.w('l\'appel', 'end') });
    for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) { const k = r * 4 + i, stand = up && k % 2 === 0; s += ch(pp(100 + k, 'kid'), { x: 120 + i * 200, y: 1230 + r * 170 - (stand ? 60 : 0), scale: 1.3 + r * 0.15, t: u + i, expr: stand ? 'joy' : 'happy', pose: stand ? 'hold_up' : 'idle', shadow: false }) + D.desk(120 + i * 200, 1160 + r * 170, 0.55 + r * 0.08); }
    s += PopAt(u, sh.w('l\'appel') - 0.2, 760, 620, bubble('Mamadou ?', 0.85, 60, 80));
    return s; } },
  // 8 · « À 7 ans, pour la Tabaski, ton père ramène un mouton. Tu l'appelles Bouba. »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [560, 960, 1.06] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>MAISON<');
    s += ch(A.pere, { x: 230, y: 1340, scale: 1.9, t: u, expr: 'joy', pose: 'present' }) + sheep(640, 1350, 1.2, u, u > sh.w('Bouba') - 0.1 ? 'BOUBA' : '');
    s += ch(A.k, { x: 930, y: 1360, scale: 1.8, t: u, expr: 'love', pose: 'cheer', flip: true });
    return s; } },
  // 9 · « Tu deviens son meilleur ami. »
  { at: 'Tu deviens', cam: { from: [600, 1100, 1.35], to: [600, 1100, 1.45] }, draw(u) {
    let s = D.cour(u).replace('>ÉCOLE<', '>MAISON<') + sheep(640, 1350, 1.2, u, 'BOUBA');
    s += ch(A.k, { x: 470, y: 1360, scale: 1.8, t: u, expr: 'love', pose: 'hug' });
    for (let i = 0; i < 5; i++) { const a = (u * 0.5 + i / 5) % 1; s += S.realHeart(520 + i * 50, 1000 - a * 300, 0.9, 1 - a); }
    return s; } },
  // 10 · « Puis arrive le jour de la fête. »  (nothing shown: an orange sky and a shocked face)
  { at: 'Puis arrive le jour de la fête', cam: { from: [540, 900, 1.6], to: [540, 880, 1.9], ease: 'crash', dur: 0.7 }, draw(u) {
    let s = R(-300, -300, 1680, 2600, '#e8590c', { stroke: false }) + R(-300, -300, 1680, 2600, '#7a1f0c', { stroke: false, op: clamp(u / 1.4) * 0.4 });
    s += ch(A.k, { x: 540, y: 1360, scale: 1.9, t: 0, expr: 'shocked', still: true }) + Tx(540, 700, 'BOUBA ?!', 100, '#ffffff', { stroke: INK, sw: 10 });
    return s; } },
  // 11 · « À 9 ans, ton oncle prépare l'ataya. Trois verres. Trois heures. »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 1060, 1.05], to: [540, 1060, 1.1] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#f6e3c8', { stroke: false }) + R(-300, 1050, 1680, 1400, '#d9bfa0', { stroke: false }) + Li('M-300,1050H1380', INK, 5) + mat(540, 1340, 900, 200);
    s += ch(A.oncle, { x: 300, y: 1330, scale: 1.85, t: u, expr: 'happy', pose: 'sit', shadow: false }) + ch(A.k, { x: 800, y: 1330, scale: 1.7, t: u, expr: u > sh.w('Trois heures') ? 'sleepy' : 'happy', pose: 'sit', shadow: false });
    s += stove(540, 1360, 1.0, u) + G('translate(540,1290)', teapot(0.7));
    [0, 1, 2].forEach(i => { s += PopAt(u, sh.w('Trois verres') + i * 0.18, 420 + i * 120, 1440, glassT(0, 0, 1.2, 0.7, 0.6)); });
    if (u > sh.w('Trois heures') - 0.1) s += S.clockFace(540, 560, 110, u, 6) + PopAt(u, sh.w('Trois heures') - 0.1, 540, 760, Tx(0, 0, '3 H', 90, '#e31b23', { stroke: INK, sw: 8 }));
    return s; } },
  // 12 · « Et tu n'as pas le droit de partir avant le troisième. »
  { at: 'Et tu n\'as pas le droit', cam: { from: [800, 1060, 1.6], to: [800, 1060, 1.7] }, draw(u) {
    let s = R(-300, -300, 1680, 2600, '#f6e3c8', { stroke: false }) + R(-300, 1050, 1680, 1400, '#d9bfa0', { stroke: false }) + mat(540, 1340, 900, 200);
    s += ch(A.k, { x: 800, y: 1330, scale: 1.7, t: u, expr: 'sleepy', pose: 'sit', shadow: false, tilt: 10 }) + Tx(900, 760, 'Zzz', 70, '#9fd3ff', { stroke: INK, sw: 7 }) + glassT(660, 1440, 1.3, 0.2);
    return s; } },
  // 13 · « À 11 ans, tu regardes la lutte avec ton père. »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 980, 1.05] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#00853f' });
    const wr = (sk, cl, x, fl) => CH({ age: 'adult', gender: 'm', build: 'big', skin: sk, hair: { style: 'buzz', color: '#1b1210' }, top: { type: 'tee', color: sk, sleeves: 'none' }, bottom: { type: 'shorts', color: cl }, shoes: sk }, { x, y: 140, scale: 0.75, t: u * 2, expr: 'angry', pose: 'hug', flip: fl });
    s += G('translate(540,620)', R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + R(-235, -145, 470, 290, '#e7cfa0', { r: 8, sw: 3 }) + wr('#3a2016', '#e31b23', -40 + sin(u * 5) * 10, false) + wr('#5e3620', '#3d8bff', 40 + sin(u * 5) * 10, true) + Li('M-60,170L-90,230M60,170L90,230', INK, 10));
    s += ch(A.pere, { x: 330, y: 1340, scale: 1.9, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.k, { x: 740, y: 1360, scale: 1.75, t: u, expr: 'love', pose: 'cheer' });
    return s; } },
  // 14 · « Le lendemain, tu défies ton cousin dans la cour. Tu perds en deux secondes. »
  { at: 'Le lendemain', cam: { from: [540, 1020, 1.05], to: [540, 1020, 1.1], shake: 0 }, draw(u, sh) {
    let s = arena(u);
    const lost = u > sh.w('deux secondes') - 0.3;
    const cousin = { ...pp(300, 'teen', { gender: 'm', hair: { style: 'buzz', color: '#1b1210' } }), build: 'big', top: { type: 'tee', color: '#e31b23' }, bottom: { type: 'shorts', color: '#1f2a52' } };
    s += ch(cousin, { x: 700, y: 1330, scale: 2.0, t: u, expr: lost ? 'smug' : 'smug', pose: lost ? 'cheer' : 'hug', flip: true });
    s += lost ? CH(A.k, { x: 400, y: 1390, scale: 1.8, t: 0, expr: 'shocked', still: true, tilt: 90 }) + S.dust(400, 1380, u, 8, 160) : ch(A.k, { x: 420, y: 1340, scale: 1.8, t: u, expr: 'smug', pose: 'hold_up' });
    s += PopAt(u, sh.w('deux secondes') - 0.2, 540, 560, chrono('2 SEC'));
    return s; } },
  // 15 · « Devant toutes les filles du quartier. »
  { at: 'Devant toutes', cam: { from: [540, 1020, 1.0], to: [540, 1020, 1.04] }, draw(u) {
    let s = arena(u);
    s += crowd(u, [[1180, 1.4, 6]], 320, { app: (i) => ({ ...pp(i, 'teen'), gender: 'f', hair: { style: ['puffs', 'braids', 'ponytail'][i % 3], color: '#1b1210' } }), expr: 'laugh', pose: 'point' });
    s += CH(A.k, { x: 540, y: 1450, scale: 1.8, t: 0, expr: 'cry', still: true, tilt: 90 });
    return s; } },
  // 16 · « À 13 ans, tu prends le car rapide. Il est déjà plein. Pourtant, l'apprenti trouve encore de la place pour dix personnes. Et une chèvre. »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#c9a77a');
    const n = u < sh.w('dix personnes') ? 4 : 4 + Math.floor(clamp((u - sh.w('dix personnes')) / 1.0) * 6);
    let inner = ''; for (let i = 0; i < Math.min(n, 10); i++) inner += G(`translate(${-280 + (i % 5) * 140},${-260 + Math.floor(i / 5) * 40})`, CH(pp(400 + i), { x: 0, y: 120, scale: 0.6, t: u + i, expr: 'worried', still: true }));
    if (u > sh.w('une chèvre') - 0.2) inner += G('translate(250,-300)', goat(1.0));
    s += carRapide(540, 1400, 1.25, inner);
    s += ch({ ...pp(450, 'adult', { gender: 'm', hair: { style: 'buzz', color: '#1b1210' } }), top: { type: 'tee', color: '#e31b23' } }, { x: 1010, y: 1420, scale: 1.6, t: u, expr: 'joy', pose: 'wave', flip: true, talk: true });
    s += ch(A.t, { x: 180, y: 1450, scale: 1.7, t: u, expr: u > sh.w('Il est déjà plein') ? 'shocked' : 'happy' });
    return s; } },
  // 17 · « À 15 ans, à chaque mariage, ta grand-mère te présente une fille. Elle est sérieuse, elle sait cuisiner. »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = D.fete(u, { banner: 'MARIAGE', wall: '#fff1d6', wall2: '#ffe2ad' });
    s += ch(A.tBoubou, { x: 280, y: 1350, scale: 1.85, t: u, expr: 'worried' }) + ch({ ...pp(500, 'teen'), gender: 'f', hair: { style: 'hijab', color: '#3dc9a5' }, top: { type: 'dress', color: '#3dc9a5', stripes: '#ffffff', sleeves: 'long' }, bottom: { type: 'skirt', color: '#3dc9a5' } }, { x: 560, y: 1350, scale: 1.75, t: u, expr: 'happy' });
    s += ch(A.mamie, { x: 860, y: 1340, scale: 1.8, t: u, expr: 'joy', pose: 'point', flip: true, talk: true });
    s += PopAt(u, sh.w('sérieuse') - 0.1, 400, 620, bubble('Sérieuse !', 0.8, 58)) + PopAt(u, sh.w('sait cuisiner') - 0.1, 720, 780, bubble('Elle cuisine !', 0.8, 58, 60));
    return s; } },
  // 18 · « Tu as quinze ans. »
  { at: 'Tu as quinze ans', cam: { from: [280, 980, 1.7], to: [280, 980, 1.8] }, draw(u) {
    let s = D.fete(u, { banner: 'MARIAGE', wall: '#fff1d6', wall2: '#ffe2ad' }) + ch(A.tBoubou, { x: 280, y: 1350, scale: 1.85, t: u, expr: 'shocked', pose: 'hands_face' });
    s += PopAt(u, 0.1, 280, 740, tag('15 ANS', '#e31b23', 60), 0.8);
    return s; } },
  // 19 · « À 17 ans, ta mère te réveille à six heures pour aller chercher le pain. Le dimanche aussi. Même pendant les vacances. »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    const on = u > sh.w('te réveille') - 0.1;
    let s = D.chambre(u, { night: true, dark: on ? 0.1 : 0.55 });
    s += ch(A.t, { x: 330, y: 1330, scale: 1.9, t: u, expr: on ? 'sleepy' : 'sleepy', pose: on ? 'hands_face' : 'sit' }) + ch(A.mere, { x: 820, y: 1320, scale: 1.9, t: u, expr: 'joy', pose: 'point', flip: true, talk: on });
    s += PopAt(u, sh.w('six heures') - 0.1, 560, 560, R(-160, -70, 320, 140, '#1d1a26', { r: 20, sw: 6 }) + Tx(0, 28, '6:00', 90, '#ff6b6b'));
    s += PopAt(u, sh.w('Le dimanche') - 0.1, 300, 820, tag('DIMANCHE', '#3d8bff', 50), 0.75) + PopAt(u, sh.w('les vacances') - 0.1, 780, 900, tag('VACANCES', '#e8590c', 50), 0.75);
    return s; } },
  // 20 · « Puis arrive le jour de tes 18 ans. Ton grand-père t'appelle sous le baobab. »
  { at: 'Puis arrive le jour de tes', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(620, 1250, 560, 140);
    s += ch(A.papi, { x: 700, y: 1250, scale: 1.75, t: u, expr: 'happy', pose: 'wave', shadow: false }) + ch(A.t18, { x: 250, y: 1400, scale: 1.85, t: u, expr: 'happy', view: 'back' });
    return s; } },
  // 21 · « Il te tend la théière. »
  { at: 'Il te tend', cam: { from: [540, 1060, 1.5], to: [540, 1060, 1.6] }, draw(u) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(540, 1300, 700, 160);
    s += ch(A.papi, { x: 720, y: 1300, scale: 1.75, t: u, expr: 'happy', pose: 'present', flip: true, shadow: false }) + ch(A.t18, { x: 380, y: 1310, scale: 1.8, t: u, expr: 'shocked', pose: 'present', shadow: false });
    s += G(`translate(${600 - clamp(u / 0.8) * 60},1080)`, teapot(0.8)) + S.sparkles(560, 1060, u, 5, 120, '#ffffff');
    return s; } },
  // 22 · « Pour la première fois, c'est toi qui prépares l'ataya. »
  { at: 'Pour la première fois c\'est toi', cam: { from: [540, 1100, 1.2], to: [540, 1100, 1.28] }, draw(u) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(540, 1320, 760, 180);
    s += ch(A.t18, { x: 380, y: 1320, scale: 1.8, t: u, expr: 'serious', pose: 'sit', shadow: false }) + ch(A.papi, { x: 820, y: 1320, scale: 1.7, t: u, expr: 'smug', pose: 'cross', flip: true, shadow: false });
    s += stove(560, 1360, 1.0, u) + G('translate(560,1290)', teapot(0.6)) + [0, 1, 2].map(i => glassT(470 + i * 90, 1430, 1.0, 0.1)).join('');
    return s; } },
  // 23 · « Tu verses de très haut, comme il t'a appris. La mousse monte. »
  { at: 'Tu verses', cam: { from: [540, 960, 1.0], to: [540, 1000, 1.08] }, draw(u, sh) {
    let s = sunsetSky(u) + dim(0.15, '#7a1f0c');
    s += G('translate(560,420)', teapot(1.3, 1)) + Li('M640,470Q600,900 560,1250', '#b5651d', 14, ' opacity="0.9"');
    const f = clamp(u / 1.4), foam = u > sh.w('La mousse') - 0.1 ? clamp((u - sh.w('La mousse') + 0.1) / 0.8) : 0;
    s += glassT(560, 1500, 4.6, 0.25 + f * 0.6, foam) + S.sparkles(560, 1200, u, 4, 160, '#fff3d6');
    return s; } },
  // 24 · « Il goûte le premier verre. Il ferme les yeux. Il ne dit rien. »
  { at: 'Il goûte', cam: { from: [700, 900, 1.8], to: [700, 900, 1.9] }, draw(u, sh) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(540, 1320, 760, 180);
    s += ch(A.papi, { x: 720, y: 1320, scale: 1.8, t: u, expr: u > sh.w('ferme les yeux') - 0.1 ? 'sleepy' : 'neutral', pose: 'phone', holdR: glassT(0, 0, 0.6, 0.6, 0.3), shadow: false });
    return s; } },
  // 25 · « … ton visage inquiet » — same beat, reverse shot on the hero while the silence lasts
  { at: 'Il ne dit rien', cam: { from: [380, 900, 1.8], to: [380, 900, 1.9] }, draw(u) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(540, 1320, 760, 180);
    s += ch(A.t18, { x: 380, y: 1320, scale: 1.8, t: u, expr: 'worried', pose: 'sit', shadow: false }) + Tx(520, 720, '…', 100, INK);
    return s; } },
  // 26 · « Puis il pose sa main sur ton épaule et te dit : maintenant, c'est toi qui serviras la famille. »
  { at: 'Puis il pose', cam: { from: [540, 980, 1.35], to: [540, 960, 1.45] }, draw(u, sh) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(540, 1320, 760, 180);
    s += ch(A.t18, { x: 430, y: 1320, scale: 1.8, t: u, expr: u > sh.w('maintenant') ? 'love' : 'worried', pose: 'sit', shadow: false }) + ch(A.papi, { x: 640, y: 1320, scale: 1.8, t: u, expr: 'happy', pose: 'reach', flip: true, shadow: false, talk: u > sh.w('maintenant') - 0.1 });
    if (u > sh.w('maintenant')) for (let i = 0; i < 5; i++) { const a = (u * 0.45 + i / 5) % 1; s += S.realHeart(440 + i * 50, 900 - a * 280, 0.85, 1 - a); }
    return s; } },
  // 27 · « Et pour la première fois de ta vie, tu comprends que le thé n'a jamais été une question de thé. »
  { at: 'Et pour la première fois de ta vie', trans: 'white', cam: { from: [540, 1020, 1.05], to: [540, 980, 1.12] }, draw(u) {
    let s = sunsetSky(u) + baobab(620, 1150, 1.3) + mat(540, 1340, 1000, 200);
    s += crowd(u, [[1290, 1.45, 6, 40, 1040]], 600, { app: (i) => [A.pere, A.mere, A.oncle, A.mamie, A.frere, pp(i)][i % 6], expr: 'love', pose: 'present' });
    s += ch(A.papi, { x: 760, y: 1450, scale: 1.75, t: u, expr: 'joy', shadow: false }) + ch(A.t18, { x: 360, y: 1460, scale: 1.8, t: u, expr: 'love', pose: 'present', holdR: glassT(0, 0, 0.6, 0.7, 0.4), shadow: false });
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', SEN[i % 3], { sw: 4.5 })}</g>`); }
    s += S.confetti(u, 40);
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'cheer', at: 0.3, gain: -34 }, { shot: 2, name: 'pop', at: 'La teranga', gain: -26 },
    { shot: 4, name: 'pop', at: 'thiéboudienne', gain: -26 }, { shot: 5, name: 'whoosh', at: 'pique', gain: -26 },
    { shot: 6, name: 'pop', at: 'six Mamadou', gain: -26 }, { shot: 6, name: 'pop', at: 'quatre Fatou', gain: -26 }, { shot: 6, name: 'pop', at: 'trois Abdoulaye', gain: -26 },
    { shot: 7, name: 'boom', at: 'se lève', gain: -28 },
    { shot: 8, name: 'pop', at: 'Bouba', gain: -26 }, { shot: 9, name: 'sparkle', at: 0.2, gain: -32 }, { shot: 10, name: 'whoosh', at: 0, gain: -28 },
    { shot: 11, name: 'pop', at: 'Trois verres', gain: -28 }, { shot: 11, name: 'knock', at: 'Trois heures', gain: -30 },
    { shot: 13, name: 'cheer', at: 0.1, gain: -30 }, { shot: 14, name: 'boom', at: 'deux secondes', gain: -24 }, { shot: 15, name: 'cheer', at: 0, gain: -32 },
    { shot: 16, name: 'horn', at: 0.3, gain: -30 }, { shot: 16, name: 'pop', at: 'une chèvre', gain: -26 },
    { shot: 17, name: 'pop', at: 'sérieuse', gain: -26 }, { shot: 17, name: 'pop', at: 'sait cuisiner', gain: -26 }, { shot: 18, name: 'pop', at: 0.1, gain: -26 },
    { shot: 19, name: 'alarmclock', at: 'six heures', gain: -24 }, { shot: 19, name: 'pop', at: 'Le dimanche', gain: -28 }, { shot: 19, name: 'pop', at: 'les vacances', gain: -28 },
    { shot: 20, name: 'birds', at: 0, gain: -32 }, { shot: 21, name: 'sparkle', at: 0.1, gain: -30 },
    { shot: 23, name: 'waves', at: 0, gain: -36 }, { shot: 23, name: 'sparkle', at: 'La mousse', gain: -30 },
    { shot: 26, name: 'pad', at: 'maintenant', gain: -36 },
    { shot: 27, name: 'cheer', at: 0.1, gain: -30 }, { shot: 27, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
