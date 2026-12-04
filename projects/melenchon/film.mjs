// « Pourquoi c'est horrible de naître Jean-Luc Mélenchon » — 18 shots, 2D reference style, ~90 s.
// Affectionate cartoon caricature (no real images), public facts only, neutral tone, no party name on screen.
// render: node director/engine2d/render_film.js projects/melenchon
import { drawCharacter as CH } from '../../director/engine2d/character.js';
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
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56, fg = '#ffffff', w = 460) => R(-w / 2, -54, w, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, fg, { stroke: INK, sw: 6 });

// ------------------------------------------------------------------ cast (cartoon caricatures)
const JL = { gender: 'm', skin: '#f2c09c' };
const A = {
  bebe: { ...JL, age: 'baby', hair: { style: 'short', color: '#3b2314' }, top: { type: 'long', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
  k: { ...JL, age: 'kid', hair: { style: 'side_part', color: '#3b2314' }, top: { type: 'tee', color: '#ef4135' }, bottom: { type: 'shorts', color: '#0055a4' }, shoes: '#ffffff' },
  kCoat: { ...JL, age: 'kid', hair: { style: 'side_part', color: '#3b2314' }, top: { type: 'hoodie', color: '#8d5a34' }, bottom: { type: 'pants', color: '#2b3150' }, hat: 'beanie', hatColor: '#ef4135', shoes: '#1b1b1b' },
  t: { ...JL, age: 'teen', hair: { style: 'side_part', color: '#3b2314' }, accessory: 'glasses', top: { type: 'cardigan', color: '#7b3fe4', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
  prof: { ...JL, age: 'adult', hair: { style: 'side_part', color: '#3b2314' }, accessory: 'glasses', top: { type: 'blazer', color: '#8d5a34', shirt: '#ffffff', tie: '#ef4135' }, bottom: { type: 'pants', color: '#3a2a20' }, shoes: '#1b1b1b' },
  sen: { ...JL, age: 'adult', hair: { style: 'side_part', color: '#3b2314' }, accessory: 'glasses', top: { type: 'suit', color: '#2b3150', tie: '#ef4135' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
  a: { ...JL, age: 'adult', hair: { style: 'side_part', color: '#9a9a9a' }, accessory: 'glasses', top: { type: 'suit', color: '#1d1f2e', tie: '#ef4135' }, bottom: { type: 'pants', color: '#1d1f2e' }, shoes: '#1b1b1b' },
  old: { ...JL, age: 'old', hair: { style: 'side_part', color: '#d0d0d0' }, accessory: 'glasses', top: { type: 'suit', color: '#1d1f2e', tie: '#ef4135' }, bottom: { type: 'pants', color: '#1d1f2e' }, shoes: '#1b1b1b' },
  oldHome: { ...JL, age: 'old', hair: { style: 'side_part', color: '#d0d0d0' }, accessory: 'glasses', top: { type: 'long', color: '#ef4135', stripes: '#ffffff' }, bottom: { type: 'pants', color: '#1d1f2e' }, shoes: '#1b1b1b' },
  pere: { gender: 'm', age: 'adult', skin: '#f2c09c', hair: { style: 'short', color: '#1b1210' }, beard: true, top: { type: 'shirt', color: '#2f5fa8', badge: true }, bottom: { type: 'pants', color: '#1f2a52' }, hat: 'cap', hatColor: '#1f2a52', shoes: '#1b1b1b' },
  mere: { gender: 'f', age: 'adult', skin: '#f2c09c', hair: { style: 'bun', color: '#1b1210' }, top: { type: 'cardigan', color: '#3dc9a5', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
  maitresse: { gender: 'f', age: 'adult', skin: '#d9a878', hair: { style: 'bun', color: '#3b2314' }, accessory: 'glasses', top: { type: 'cardigan', color: '#ff9ab8', shirt: '#ffffff' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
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
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: o.flip !== undefined ? o.flip : x > 540, shadow: false, view: o.view }); k++; } return s; };

// ------------------------------------------------------------------ local decors & props
// white terrace above the sea (Tanger); sunset = 0..1 turns it golden
const terrace = (u, sunset = 0) => {
  const sky = sunset ? '#ffb36b' : '#8fd3ff', sea = sunset ? '#e8735a' : '#2f8fd8';
  let s = R(-300, -300, 1680, 1100, sky, { stroke: false });
  if (sunset) s += Ci(540, 720, 170, '#ffe08a', { stroke: false }) + R(-300, -300, 1680, 1100, '#ff7a59', { stroke: false, op: 0.18 });
  else s += Ci(860, 220, 90, '#ffe66b', { sw: 5 }) + El(220, 260, 120, 40, '#ffffff', { stroke: false, op: 0.9 }) + El(300, 240, 80, 34, '#ffffff', { stroke: false, op: 0.9 });
  s += R(-300, 760, 1680, 360, sea, { stroke: false });
  for (let i = 0; i < 8; i++) s += Pa(`M${-200 + i * 180 + (u * 30) % 180},${820 + (i % 3) * 80}q30,-14 60,0`, 'none', { stroke: '#ffffff', sw: 5, op: 0.7 });
  s += R(-300, 1100, 1680, 1400, '#f4efe6', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  s += R(-300, 1040, 1680, 70, '#ffffff', { sw: 5 }) + [...Array(12)].map((_, i) => R(-260 + i * 140, 1050, 60, 50, '#2f8fd8', { r: 25, sw: 3, op: 0.5 })).join('');
  return s;
};
const gull = (x, y, k = 1, t = 0) => G(`translate(${x},${y}) scale(${k})`, Pa(`M-50,0Q-25,${-24 - sin(t * 6) * 10} 0,0Q25,${-24 - sin(t * 6) * 10} 50,0`, 'none', { stroke: INK, sw: 6 }));
const jura = (u, grey = 1) => {
  let s = R(-300, -300, 1680, 1400, '#b7bfcc', { stroke: false });
  s += Pa('M-300,900L80,420L360,760L620,380L900,700L1380,450V1100H-300Z', '#8b97a8', { sw: 5 }) + Pa('M80,420L20,500L140,500ZM620,380L560,470L690,470Z', '#ffffff', { sw: 4 });
  for (let i = 0; i < 6; i++) s += G(`translate(${-150 + i * 260},${1000 + (i % 2) * 40})`, Pa('M0,-200L-70,0H70Z', '#3e6b5a', { sw: 5 }) + Pa('M0,-200L-30,-120H30Z', '#ffffff', { stroke: false }));
  s += R(-300, 1100, 1680, 1400, '#e8edf4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  return s + S.snow(u, 50) + dim(0.12 * grey, '#5a6375');
};
const hemicycle = (u) => {
  let s = R(-300, -300, 1680, 2600, '#7a2230', { stroke: false }) + R(-300, -300, 1680, 500, '#5a1822', { stroke: false });
  for (let r = 0; r < 4; r++) s += Pa(`M${-200 - r * 60},${560 + r * 190}Q540,${380 + r * 190} ${1280 + r * 60},${560 + r * 190}`, 'none', { stroke: '#b23a48', sw: 70 }) + Pa(`M${-200 - r * 60},${560 + r * 190}Q540,${380 + r * 190} ${1280 + r * 60},${560 + r * 190}`, 'none', { stroke: INK, sw: 4, op: 0.4 });
  return s + R(390, 160, 300, 120, '#d9b45a', { r: 10, sw: 6 }) + Tx(540, 236, 'SÉNAT', 56, INK);
};
const office = (u) => {
  let s = R(-300, -300, 1680, 2600, '#f2e6cf', { stroke: false }) + R(-300, 1100, 1680, 1400, '#a5683d', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  s += R(600, 300, 420, 500, '#bfe6ff', { sw: 6 }) + Li('M810,300V800M600,550H1020', INK, 5) + G('translate(810,700)', S.car(0, 0, 0.55, { color: '#1b1b1b' }));
  s += S.wallFlag(120, 260, 300, 'fr', u);
  return s;
};
const pile = (x, y, n, w = 160) => { let s = ''; for (let i = 0; i < n; i++) s += R(x - w / 2 + (i % 2) * 8, y - (i + 1) * 34, w, 34, ['#ffd23f', '#ffffff', '#7fd3ff', '#ff9ab8'][i % 4], { r: 4, sw: 4 }); return s; };
const books = (x, y, n) => { let s = ''; for (let i = 0; i < n; i++) s += R(x - 90 + ((i * 37) % 3) * 8, y - (i + 1) * 40, 180 - (i % 3) * 20, 40, ['#ef4135', '#0055a4', '#3dc9a5', '#ffd23f', '#7b3fe4'][i % 5], { r: 4, sw: 4 }); return s; };
const poster = (x, y, k, year) => G(`translate(${x},${y}) scale(${k})`, R(-120, -170, 240, 340, '#ffffff', { sw: 5 }) + R(-120, -170, 240, 80, '#e8590c', { stroke: false }) + Tx(0, -112, 'MÉLENCHON', 34, '#ffffff') + Ci(0, 20, 60, '#d9dde6', { sw: 3 }) + R(-120, 110, 240, 60, '#1d1a26', { stroke: false }) + Tx(0, 155, year, 44, '#ffd23f'));
const holo = (svg, u) => `<g opacity="${(0.55 + sin(u * 20) * 0.08).toFixed(2)}">${svg}</g>` + [...Array(14)].map((_, i) => R(-300, 300 + i * 70 + (u * 120) % 70, 1680, 6, '#7fd3ff', { stroke: false, op: 0.25 })).join('');
const plaza = (u, dusk = 0) => {
  let s = R(-300, -300, 1680, 1400, dusk ? '#2d2a5a' : '#ffcf9a', { stroke: false });
  for (let i = 0; i < 5; i++) s += R(-260 + i * 340, 240, 260, 860, dusk ? '#3d3a6e' : '#f2d7b0', { sw: 5 }) + [...Array(6)].map((_, r) => R(-220 + i * 340 + (r % 2) * 110, 300 + Math.floor(r / 2) * 240, 70, 110, dusk ? '#ffd27a' : '#bfe6ff', { sw: 3, op: dusk ? 0.7 : 1 })).join('');
  return s + R(-300, 1100, 1680, 1400, dusk ? '#4a476f' : '#d8c3a5', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
};
const flagPole = (x, y, drop = 0) => Li(`M${x},${y}V${y - 520}`, INK, 8) + G(`translate(${x},${y - 500 + drop * 420})`, R(0, 0, 210, 140, '#fff', { stroke: false }) + `<g>${S.FLAGS.fr.draw(0, 0, 210, 140)}</g>` + R(0, 0, 210, 140, 'none', { sw: 5 }));

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · little Jean-Luc on a cardboard box, fist up, French flag on the wall
  { at: 'Pourquoi', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.2] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e8590c' }) + S.wallFlag(310, 300, 460, 'fr', u);
    s += R(380, 1250, 320, 170, '#c98b55', { r: 6, sw: 6 }) + Tx(540, 1350, 'CARTON', 40, '#8d5a34');
    s += CH(A.k, { x: 540, y: 1260, scale: 1.9, t: u, expr: 'laugh', pose: 'cheer', talk: true });
    return s; } },
  // 2 · Tanger: baby facing the sea; father at the post, mother teacher
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = terrace(u) + gull(300, 500, 1, u) + gull(760, 420, 0.8, u + 1);
    s += R(380, 1240, 320, 90, '#c98b55', { r: 40, sw: 6 }) + CH(A.bebe, { x: 540, y: 1260, scale: 1.8, t: u, expr: 'happy', view: u < sh.w('Tu nais à Tanger') ? 'front' : 'front' });
    s += PopAt(u, sh.w('Tu nais à Tanger') - 0.1, 540, 640, tag('TANGER', '#e8590c', 60), 0.8);
    if (u > sh.w('Ton père') - 0.2) s += ch(A.pere, { x: 180, y: 1500, scale: 1.7, t: u, expr: 'happy', pose: 'hold', holdR: R(-28, -20, 56, 40, '#ffffff', { r: 4, sw: 3 }) + Li('M-28,-20L0,4L28,-20', INK, 3) });
    if (u > sh.w('Ta mère') - 0.2) s += ch(A.mere, { x: 900, y: 1500, scale: 1.7, t: u, expr: 'happy', pose: 'point', flip: true }) + PopAt(u, sh.w('Ta mère') - 0.2, 900, 1000, R(-120, -70, 240, 140, '#2f6b4f', { r: 8, sw: 6 }) + Tx(0, 15, 'a b c', 44, '#ffffff'), 0.9);
    return s; } },
  // 3 · school yard: loudest kid, everyone covers their ears
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06], shake: 3 }, draw(u) {
    let s = D.cour(u);
    [[150, 1280], [330, 1360], [760, 1360], [940, 1280]].forEach(([x, y], i) => { s += ch(pp(20 + i, 'kid'), { x, y, scale: 1.5, t: u + i, expr: 'shocked', pose: 'hands_face', flip: x > 540 }); });
    s += ch(A.k, { x: 540, y: 1420, scale: 1.8, t: u, expr: 'laugh', pose: 'cheer', talk: true });
    for (let i = 0; i < 3; i++) { const a = (u * 1.6 + i / 3) % 1; s += Pa(`M${540 - 120 - a * 200},${960 - a * 60}Q540,${880 - a * 160} ${540 + 120 + a * 200},${960 - a * 60}`, 'none', { stroke: '#ffd23f', sw: 10, op: 1 - a }); }
    return s; } },
  // 4 · « La maîtresse te demande de baisser d'un ton. Tu ne baisseras jamais d'un ton. »
  { at: 'La maîtresse te demande', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    const close = u > sh.w('Tu ne baisseras') - 0.1;
    let s = D.cour(u);
    if (!close) {
      s += ch(A.maitresse, { x: 780, y: 1400, scale: 1.9, t: u, expr: 'angry', pose: 'point', flip: true, talk: true }) + ch(A.k, { x: 330, y: 1420, scale: 1.8, t: u, expr: 'smug' });
      s += PopAt(u, 0.2, 760, 720, bubble('Chut !', 0.8, 64, 60));
    } else {
      s += G('translate(540,1000) scale(1.7) translate(-540,-1000)', ch(A.k, { x: 540, y: 1420, scale: 1.8, t: u, expr: 'smug' }));
      s += S.sparkles(540, 620, u, 6, 260);
    }
    return s; } },
  // 5 · « À 11 ans, tes parents se séparent. Tu quittes le soleil de Tanger pour le Jura. »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const go = u > sh.w('Tu quittes') - 0.1;
    if (!go) {
      const gap = clamp((u - 0.4) / 1.0) * 120;
      let s = terrace(u);
      s += G(`translate(${-gap},0)`, ch(A.pere, { x: 240, y: 1420, scale: 1.75, t: u, expr: 'sad' })) + G(`translate(${gap},0)`, ch(A.mere, { x: 840, y: 1420, scale: 1.75, t: u, expr: 'sad', flip: true }));
      s += Li(`M540,1120V1700`, '#ef4135', 8) + ch(A.k, { x: 540, y: 1460, scale: 1.6, t: u, expr: 'sad' });
      return s;
    }
    const k = clamp((u - sh.w('Tu quittes')) / 1.6);
    let s = `<g opacity="${(1 - k).toFixed(2)}">${terrace(u)}</g><g opacity="${k.toFixed(2)}">${jura(u)}</g>`;
    s += S.suitcase(380, 1440, 1.2, '#e8590c') + ch(A.kCoat, { x: 600, y: 1440, scale: 1.9, t: u, expr: 'worried', pose: 'hold' });
    s += PopAt(u, sh.w('pour le Jura') - 0.1, 540, 560, tag('JURA', '#5a6375', 64), 0.8);
    return s; } },
  // 6 · « Il fait froid, il fait gris, et personne ici ne connaît ta mer. »
  { at: 'Il fait froid', cam: { from: [540, 1000, 1.25], to: [540, 1000, 1.35] }, draw(u, sh) {
    let s = jura(u, 1.4) + ch(A.kCoat, { x: 540, y: 1420, scale: 2.0, t: u, expr: 'sad', pose: 'hold', holdR: S.postcard(0, 0, 0.16, '', 'TANGER') });
    s += Tx(780, 820, 'brrr', 52, '#ffffff', { stroke: INK, sw: 6 });
    return s; } },
  // 7 · « À 18 ans, tu découvres la philosophie… Tu as un avis sur tout. Vraiment sur tout. »
  { at: 'À 18 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = D.chambre(u, { night: true });
    s += books(150, 1500, 18) + books(930, 1500, 16);
    s += ch(A.t, { x: 540, y: 1430, scale: 1.9, t: u, expr: u > sh.w('Tu as un avis') ? 'smug' : 'happy', pose: 'hold', holdR: R(-34, -44, 68, 88, '#0055a4', { r: 4, sw: 3 }) + Tx(0, 6, 'PHILO', 16, '#ffffff') });
    if (u > sh.w('Tu as un avis') - 0.2) [[200, 480], [860, 460], [380, 300], [700, 300], [120, 760], [960, 760]].forEach(([x, y], i) => { s += PopAt(u, sh.w('Tu as un avis') - 0.2 + i * 0.18, x, y, Tx(0, 0, '!', 110, '#ffd23f', { stroke: INK, sw: 8 })); });
    return s; } },
  // 8 · teacher: 5-second question, 40-minute answer
  { at: 'À 25 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 980, 1.04] }, draw(u, sh) {
    const ans = u > sh.w('Tu réponds') - 0.1;
    let s = D.classe(u) + (ans ? S.clockFace(900, 260, 80, u, 25) : S.clockFace(900, 260, 80, u, 1));
    s += ch(A.prof, { x: 860, y: 1160, scale: 1.6, t: u, expr: ans ? 'laugh' : 'neutral', pose: ans ? 'present' : 'idle', flip: true, talk: ans });
    for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) { const k = r * 4 + i; s += ch(pp(40 + k, 'teen'), { x: 120 + i * 200, y: 1230 + r * 170, scale: 1.3 + r * 0.15, t: u + i, expr: ans ? 'sleepy' : 'neutral', shadow: false }) + D.desk(120 + i * 200, 1160 + r * 170, 0.55 + r * 0.08); }
    s += PopAt(u, sh.w('Un élève') - 0.1, 320, 760, bubble('?', 0.6, 70, 40));
    if (ans) s += PopAt(u, sh.w('quarante minutes') - 0.1, 540, 560, tag('40 MIN', '#ef4135', 64), 0.8) + Tx(300, 900, 'Zzz', 54, '#9fd3ff', { stroke: INK, sw: 6 });
    return s; } },
  // 9 · youngest senator among white hair
  { at: 'À 35 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = hemicycle(u);
    const oldie = (i) => pp(60 + i, 'old', { hair: { style: i % 2 ? 'bald' : 'side_part', color: '#e6e6e6' }, top: { type: 'suit', color: ['#2b3150', '#4a5068', '#1b1b1b'][i % 3], tie: '#7a2230' } });
    s += crowd(u, [[980, 1.2, 6, -40, 1120], [1260, 1.45, 4, 80, 1000]], 0, { app: (i) => oldie(i), expr: 'neutral' });
    s += ch(A.sen, { x: 540, y: 1560, scale: 1.8, t: u, expr: u > sh.w('stagiaire') - 0.2 ? 'shocked' : 'happy', pose: u > sh.w('stagiaire') - 0.2 ? 'hold' : 'wave', holdR: u > sh.w('stagiaire') - 0.2 ? G('scale(0.4)', pile(0, 60, 5, 120)) : undefined });
    s += PopAt(u, sh.w('stagiaire') - 0.2, 540, 820, tag('STAGIAIRE ?', '#ffd23f', 56, INK, 520), 0.85);
    return s; } },
  // 10 · minister: office, car, files up to the ceiling
  { at: 'À 48 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = office(u) + PopAt(u, sh.w('tu deviens ministre') - 0.1, 540, 200, tag('MINISTRE', '#0055a4', 60), 0.8);
    const n = u > sh.w('des dossiers') - 0.3 ? Math.min(26, Math.floor((u - sh.w('des dossiers') + 0.3) * 18)) : 2;
    s += R(220, 1180, 640, 60, '#6b3f22', { r: 8, sw: 6 }) + pile(320, 1180, n) + pile(760, 1180, Math.max(2, n - 3));
    s += ch(A.sen, { x: 540, y: 1460, scale: 1.8, t: u, expr: n > 15 ? 'shocked' : 'happy', pose: 'present' });
    return s; } },
  // 11 · slams the door; everybody says it's over; restarts from zero
  { at: 'À 57 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05], shake: 4 }, draw(u, sh) {
    if (u < sh.w('Toi tu repars') - 0.1) {
      let s = D.couloir(u).replace('>SDB<', '>CAMP<');
      const slam = clamp((u - sh.w('tu claques') - 0.2) / 0.3);
      s += ch(A.a, { x: 260, y: 1400, scale: 1.9, t: u, expr: 'angry', pose: 'point' });
      s += Tx(620, 600, 'BAM !', 90 * (slam > 0 ? 1 : 0.01), '#ffd23f', { stroke: INK, sw: 8 });
      if (u > sh.w('Tout le monde') - 0.2) [0, 1, 2].forEach(i => { s += PopAt(u, sh.w('Tout le monde') - 0.2 + i * 0.15, 640 + i * 140, 850 + (i % 2) * 110, bubble("C'est fini !", 0.55, 50, 40)); });
      return s;
    }
    let s = D.autoroute(u) + ch(A.a, { x: 540, y: 1460, scale: 1.9, t: u, expr: 'serious', pose: 'run' });
    s += PopAt(u, sh.w('Toi tu repars'), 540, 600, R(-110, -110, 220, 220, '#1d1a26', { r: 30, sw: 6 }) + Tx(0, 45, '0', 140, '#3dff8a'));
    return s; } },
  // 12 · first and second presidential runs: posters
  { at: 'À 60 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    s += PopAt(u, sh.w('À 60 ans') - 0.1, 320, 700, poster(0, 0, 1.0, '2012')) + PopAt(u, sh.w('À 65 ans') - 0.1, 760, 700, poster(0, 0, 1.0, '2017'));
    s += ch(A.a, { x: 540, y: 1460, scale: 1.8, t: u, expr: 'happy', pose: 'cheer' });
    return s; } },
  // 13 · hologram meetings: in two places at once
  { at: 'tu fais des meetings', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.scene(u, { banner: 'MEETING' }) + Li('M540,-300V2300', INK, 8);
    s += ch(A.a, { x: 260, y: 960, scale: 1.6, t: u, expr: 'laugh', pose: 'cheer', talk: true }) + S.spotlight(260, -300, 960, 220, 0.3);
    const holoMe = CH({ ...A.a, top: { ...A.a.top, color: '#3d8bff' }, bottom: { type: 'pants', color: '#3d8bff' } }, { x: 820, y: 960, scale: 1.6, t: u, expr: 'laugh', pose: 'cheer', talk: true, flip: true });
    s += holo(holoMe, u) + PopAt(u, sh.w('hologramme') - 0.1, 820, 360, tag('HOLOGRAMME', '#3d8bff', 46, '#ffffff', 420), 0.8);
    s += crowd(u, [[1380, 1.5, 6, -40, 1120]], 120, { expr: 'shocked', view: 'back' });
    return s; } },
  // 14 · third run, the bar stops just short of the line
  { at: 'À 70 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    s += PopAt(u, 0.1, 540, 420, poster(0, 0, 0.8, '2022'));
    const fill = clamp((u - sh.w('Il te manque') + 0.2) / 1.4) * 0.92;
    s += R(90, 760, 900, 100, '#ffffff', { r: 50, sw: 6 }) + R(98, 768, 884 * fill, 84, '#e8590c', { r: 42, stroke: false }) + Li('M930,720V900', '#ef4135', 8) + Tx(930, 700, '2ᵉ TOUR', 40, '#ef4135');
    if (u > sh.w('Pas des millions') - 0.1) s += Tx(540, 980, 'SI PROCHE…', 64, '#ffd23f', { stroke: INK, sw: 7 });
    s += ch(A.old, { x: 540, y: 1500, scale: 1.8, t: u, expr: u > sh.w('Pas des millions') - 0.1 ? 'sad' : 'worried', pose: u > sh.w('Pas des millions') - 0.1 ? 'facepalm' : 'idle' });
    return s; } },
  // 15 · street: applause on one side, shouting on the other
  { at: 'Partout', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = plaza(u, 0) + Li('M540,1100V2300', '#ffffff', 6);
    const show = u > sh.w('Dans la rue') - 0.2;
    if (show) { s += crowd(u, [[1300, 1.45, 3, -40, 260]], 150, { expr: 'joy', pose: 'cheer', flip: false }) + crowd(u, [[1300, 1.45, 3, 820, 1120]], 160, { expr: 'angry', pose: 'point', flip: true });
      s += PopAt(u, sh.w("on t'applaudit") - 0.1, 160, 620, Tx(0, 0, 'BRAVO !', 64, '#3dc9a5', { stroke: INK, sw: 7 })) + PopAt(u, sh.w('on te crie') - 0.1, 920, 620, Tx(0, 0, 'HOU !', 70, '#ef4135', { stroke: INK, sw: 7 })); }
    s += ch(A.old, { x: 540, y: 1500, scale: 1.9, t: u, expr: u > sh.w('Jamais entre') - 0.1 ? 'smug' : 'neutral', pose: 'shrug', talk: u < sh.w('Dans la rue') });
    return s; } },
  // 16 · evening: flags fall, crowd gone, broken voice
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1010, 1.08] }, draw(u, sh) {
    let s = plaza(u, 1);
    const drop = clamp((u - sh.w('Les drapeaux') + 0.1) / 1.0), gone = clamp((u - sh.w('La foule') + 0.1) / 1.0);
    s += flagPole(140, 1100, drop) + flagPole(880, 1100, drop);
    if (gone < 1) s += `<g opacity="${(1 - gone).toFixed(2)}">${crowd(u, [[1520, 1.5, 6, -40, 1120]], 180, { expr: 'happy', view: 'back' })}</g>`;
    const tired = u > sh.w('Ta voix') - 0.2;
    s += ch(tired ? { ...A.oldHome, hat: 'beanie', hatColor: '#ef4135' } : A.old, { x: 540, y: 1380, scale: 1.9, t: u, expr: tired ? 'sleepy' : 'neutral', pose: tired ? 'hold' : 'idle', holdR: tired ? R(-16, -20, 32, 36, '#ffffff', { r: 5, sw: 3 }) : undefined });
    if (tired) s += Tx(720, 860, '…', 80, '#ffffff', { stroke: INK, sw: 6 }) + [0, 1, 2].map(i => Pa(`M${640 + i * 14},${1000 - ((u * 40 + i * 20) % 60)}q10,-20 0,-40`, 'none', { stroke: '#ffffff', sw: 4, op: 0.7 })).join('');
    return s; } },
  // 17 · eyes closed → golden memory bubble of the boy facing the sea in Tanger
  { at: 'Tu fermes les yeux', trans: 'white', cam: { from: [540, 960, 1.15], to: [540, 940, 1.25] }, draw(u, sh) {
    let s = plaza(u, 1) + dim(0.25) + ch({ ...A.oldHome, hat: 'beanie', hatColor: '#ef4135' }, { x: 540, y: 1460, scale: 2.0, t: u, expr: 'sleepy', blink: 1 });
    const m = pop(u, sh.w('Et tu revois') - 0.1, 0.5);
    if (m > 0) {
      const mem = `<clipPath id="mb"><circle cx="0" cy="0" r="300"/></clipPath><g clip-path="url(#mb)"><g transform="translate(-540,-1150)">${terrace(u, 1)}${CH(A.k, { x: 540, y: 1300, scale: 1.7, t: u, view: 'back', pose: 'sit' })}</g></g>` + Ci(0, 0, 300, 'none', { stroke: '#ffd23f', sw: 10 });
      s += G(`translate(540,640) scale(${m})`, mem) + Ci(560, 1000, 18, '#ffffff', { sw: 4 }) + Ci(600, 960, 28, '#ffffff', { sw: 4 });
    }
    return s; } },
  // 18 · the boy facing the sunset sea, gull, golden hearts
  { at: 'Il ne sait pas', trans: 'white', cam: { from: [540, 1100, 1.0], to: [540, 1180, 1.3] }, draw(u) {
    let s = terrace(u, 1) + gull(260 + u * 40, 460, 1, u) + gull(700 + u * 30, 380, 0.7, u + 1);
    s += CH(A.k, { x: 540, y: 1300, scale: 2.0, t: u, view: 'back', pose: 'sit' });
    for (let i = 0; i < 6; i++) { const a = (u * 0.3 + i / 6) % 1; s += S.realHeart(300 + i * 90, 1000 - a * 400, 0.8, Math.min(1, (1 - a) * 2)); }
    return s + R(-300, -300, 1680, 2600, '#ffb347', { stroke: false, op: 0.1 }); } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'sparkle', at: 0.1, gain: -30 },
    { shot: 2, name: 'waves', at: 0, gain: -34 }, { shot: 2, name: 'pop', at: 'Tu nais à Tanger', gain: -26 }, { shot: 2, name: 'pop', at: 'Ton père', gain: -28 }, { shot: 2, name: 'pop', at: 'Ta mère', gain: -28 },
    { shot: 3, name: 'whoosh', at: 0.2, gain: -26 }, { shot: 4, name: 'pop', at: 0.2, gain: -26 }, { shot: 4, name: 'sparkle', at: 'Tu ne baisseras', gain: -28 },
    { shot: 5, name: 'wind', at: 'Tu quittes', gain: -32 }, { shot: 6, name: 'wind', at: 0, gain: -32 },
    { shot: 7, name: 'pop', at: 'Tu as un avis', gain: -26 }, { shot: 7, name: 'pop', at: 'Vraiment sur tout', gain: -26 },
    { shot: 8, name: 'pop', at: 'Un élève', gain: -26 }, { shot: 8, name: 'whoosh', at: 'Tu réponds', gain: -28 },
    { shot: 9, name: 'pop', at: 'stagiaire', gain: -26 }, { shot: 10, name: 'ding', at: 'tu deviens ministre', gain: -28 }, { shot: 10, name: 'pop', at: 'des dossiers', gain: -28 },
    { shot: 11, name: 'boom', at: 'la porte', gain: -24 }, { shot: 11, name: 'whoosh', at: 'Toi tu repars', gain: -28 },
    { shot: 12, name: 'pop', at: 'À 60 ans', gain: -26 }, { shot: 12, name: 'pop', at: 'À 65 ans', gain: -26 },
    { shot: 13, name: 'sparkle', at: 'hologramme', gain: -26 }, { shot: 13, name: 'cheer', at: 0.1, gain: -34 },
    { shot: 14, name: 'riser', at: 'Il te manque', gain: -32 }, { shot: 14, name: 'boom', at: 'Pas des millions', gain: -30 },
    { shot: 15, name: 'cheer', at: "on t'applaudit", gain: -32 },
    { shot: 16, name: 'pad', at: 0, gain: -40 }, { shot: 17, name: 'waves', at: 'Et tu revois', gain: -34 }, { shot: 18, name: 'waves', at: 0, gain: -34 }, { shot: 18, name: 'sparkle', at: 1.0, gain: -32 },
  ],
};
