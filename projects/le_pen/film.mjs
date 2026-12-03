// « Pourquoi c'est horrible de naître Marine Le Pen » — 27 shots, 2D reference style, ~84 s.
// Affectionate cartoon caricature (no real images), public facts only, neutral tone, no party name on screen.
// render: node director/engine2d/render_film.js projects/le_pen
import { drawCharacter as CH, drawCat } from '../../director/engine2d/character.js';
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
const cat = (x, y, k, t, color = '#ff9a3c') => G(`translate(${x},${y})`, drawCat({ t, scale: k, color }));
const CATC = ['#ff9a3c', '#9aa3b5', '#3a3f4d', '#f4efe6', '#c98b55'];

// ------------------------------------------------------------------ cast (cartoon caricatures)
const MLP = { gender: 'f', skin: '#fde3d1', hair: { style: 'long', color: '#e8c86a' } };
const ml = (age, top, bottom, o = {}) => ({ ...MLP, age, top, bottom: bottom || { type: 'pants', color: '#1f2a52' }, shoes: '#1b1b1b', ...o });
const A = {
  bebe: ml('baby', { type: 'long', color: '#ffd6e6', emblem: 'heart' }, { type: 'pants', color: '#ffd6e6' }, { hair: { style: 'short', color: '#e8c86a' }, shoes: '#ffffff' }),
  k: ml('kid', { type: 'dress', color: '#7fd3ff', sleeves: 'short' }, { type: 'skirt', color: '#7fd3ff' }, { hair: { style: 'ponytail', color: '#e8c86a', tie: '#ef4135' }, shoes: '#ffffff' }),
  kPj: ml('kid', { type: 'long', color: '#ffd6e6', stripes: '#ffffff' }, { type: 'pants', color: '#ffd6e6' }, { hair: { style: 'ponytail', color: '#e8c86a', tie: '#ef4135' }, shoes: '#ffffff' }),
  t: ml('teen', { type: 'hoodie', color: '#3d8bff' }, null, { hair: { style: 'long', color: '#e8c86a' }, shoes: '#ffffff' }),
  tScarf: ml('teen', { type: 'long', color: '#4a5068', stripes: '#ef4135' }, null, { hair: { style: 'long', color: '#e8c86a' }, hat: 'beanie', hatColor: '#ef4135', shoes: '#ffffff' }),
  avocate: ml('adult', { type: 'dress', color: '#1b1b1b', sleeves: 'long' }, { type: 'skirt', color: '#1b1b1b' }, { hair: { style: 'long', color: '#e8c86a' } }),
  a: ml('adult', { type: 'blazer', color: '#1f2a52', shirt: '#ffffff', tie: false }, null, { hair: { style: 'long', color: '#e8c86a' } }),
  aHome: ml('adult', { type: 'cardigan', color: '#bfe6ff', shirt: '#ffffff', trim: '#ffd23f' }, null, { hair: { style: 'long', color: '#e8c86a' }, shoes: '#ff9ab8' }),
  soeur1: { age: 'kid', gender: 'f', skin: '#fde3d1', hair: { style: 'bob', color: '#d9b45a' }, top: { type: 'tee', color: '#ff9ab8' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#ffffff' },
  soeur2: { age: 'kid', gender: 'f', skin: '#fde3d1', hair: { style: 'ponytail', color: '#c9a050' }, top: { type: 'tee', color: '#3dc9a5' }, bottom: { type: 'skirt', color: '#1f2a52' }, shoes: '#ffffff' },
  pere: { age: 'old', gender: 'm', build: 'big', skin: '#f7d2b6', hair: { style: 'short', color: '#e0e0e0' }, top: { type: 'suit', color: '#2b3150', tie: '#ef4135' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
  pereYoung: { age: 'adult', gender: 'm', build: 'big', skin: '#f7d2b6', hair: { style: 'short', color: '#8d6e55' }, top: { type: 'suit', color: '#2b3150', tie: '#ef4135' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
  mere: { age: 'adult', gender: 'f', skin: '#fde3d1', hair: { style: 'bob', color: '#f2d16b' }, top: { type: 'long', color: '#ff9ab8' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
  prof: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'bun', color: '#3b2314' }, accessory: 'glasses', top: { type: 'cardigan', color: '#3dc9a5', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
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
const nightBuilding = (u, smoke = 0) => { let s = R(-300, -300, 1680, 2600, '#141a3a', { stroke: false }); for (let i = 0; i < 30; i++) s += Ci((i * 211) % 1600 - 260, (i * 97) % 500 - 200, 3, '#fff6c8', { stroke: false, op: 0.6 });
  s += R(120, 140, 840, 960, '#5a5f8f', { sw: 6 }) + [...Array(4)].map((_, r) => [...Array(4)].map((_, c) => R(170 + c * 200, 200 + r * 210, 120, 140, r === 1 && c === 2 && smoke ? '#2b2b2b' : '#ffd27a', { sw: 4, op: r === 1 && c === 2 && smoke ? 1 : 0.9 })).join('')).join('');
  if (smoke) s += [...Array(6)].map((_, i) => Ci(620 + sin(i * 2) * 80, 420 - i * 60 - u * 20, 60 + i * 14, '#9aa3b5', { sw: 4, op: 0.85 - i * 0.1 })).join('');
  return s + R(-300, 1100, 1680, 1400, '#2b2d4f', { stroke: false }) + Li('M-300,1100H1380', INK, 5); };
const poster = (x, y, k, rot = 0) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-120, -170, 240, 340, '#ffffff', { sw: 5 }) + R(-120, -170, 240, 80, '#0055a4', { stroke: false }) + Tx(0, -112, 'LE PEN', 48, '#ffffff') + Ci(0, 20, 60, '#d9dde6', { sw: 3 }) + R(-120, 110, 240, 60, '#ef4135', { stroke: false }));
const court = (u) => { let s = R(-300, -300, 1680, 2600, '#efe0c4', { stroke: false }) + R(-300, 1100, 1680, 1400, '#8d5a34', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  for (let i = 0; i < 6; i++) s += R(-220 + i * 280, 200, 60, 900, '#e3cfa6', { sw: 5 });
  return s + R(260, 520, 560, 300, '#7a4a26', { r: 8, sw: 6 }) + R(280, 480, 520, 60, '#5a3218', { r: 8, sw: 5 }) + Tx(540, 300, 'TRIBUNAL', 70, '#7a4a26', { font: 'LG' }); };
const gavel = (k = 1, t = 0) => G(`scale(${k}) rotate(${-20 + Math.abs(sin(t * 6)) * 20})`, R(-12, -10, 24, 140, '#8d5a34', { r: 6, sw: 4 }) + R(-60, -40, 120, 50, '#5a3218', { r: 10, sw: 5 }));
const diploma = (k = 1) => S.paper(0, 0, k, [['DIPLÔME', 52, INK, -120], ['ÉLEVEUSE', 46, '#e8590c', -40], ['DE CHATS', 46, '#e8590c', 20], ['★ ★ ★', 46, '#ffd23f', 110]]);
const stage = (u) => D.scene(u, { banner: 'CONGRÈS' });
const tvStudio = (u) => { let s = R(-300, -300, 1680, 2600, '#1f2a52', { stroke: false }); for (let i = 0; i < 6; i++) s += S.spotlight(-100 + i * 260, -300, 1200, 90, 0.1); s += R(-300, 900, 1680, 1500, '#2b3360', { stroke: false }) + El(540, 1100, 560, 120, '#3d8bff', { sw: 6, op: 0.6 }); return s + R(100, 1000, 300, 80, '#ffffff', { r: 14, sw: 5 }) + R(680, 1000, 300, 80, '#ffffff', { r: 14, sw: 5 }) + R(330, 200, 420, 110, '#ef4135', { r: 14, sw: 6 }) + Tx(540, 278, 'LE DÉBAT', 64, '#ffffff'); };
const electionNight = (u, lights = 1) => { let s = D.scene(u, { banner: 'SOIRÉE ÉLECTORALE' }); for (let i = 0; i < 3; i++) s += S.spotlight(200 + i * 340, -300, 1400, 130, 0.25 * clamp(lights * 3 - i)); return s + dim(0.55 * (1 - lights)); };
const homeLiving = (u, warm = 0.1) => D.salon(u, { wall: '#ffe9d6', wall2: '#f5d5b8', sofa: '#7b3fe4', dark: 0.35, lampOn: true }) + R(-300, -300, 1680, 2600, '#ffb347', { stroke: false, op: warm });

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · the little Marine on the sofa with a cat, French flag on the wall
  { at: 'Pourquoi', cam: { from: [540, 1000, 1.0], to: [540, 1020, 1.18] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#0055a4' }) + S.wallFlag(310, 320, 460, 'fr', u);
    s += ch(A.k, { x: 480, y: 1310, scale: 2.0, t: u, expr: 'smug', pose: 'sit', shadow: false }) + cat(660, 1300, 0.95, u, CATC[0]);
    return s; } },
  // 2 · « À ta naissance, tu es la petite dernière de trois sœurs. Ton père est déjà connu. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.maternite(u) + R(380, 1200, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.9, t: u, expr: 'neutral' });
    s += ch(A.soeur1, { x: 200, y: 1330, scale: 1.7, t: u, expr: 'happy', pose: 'point' }) + ch(A.soeur2, { x: 860, y: 1330, scale: 1.7, t: u, expr: 'happy', pose: 'point', flip: true });
    s += PopAt(u, sh.w('trois sœurs') - 0.1, 540, 860, tag('N°3', '#ff9ab8', 60), 0.6);
    if (u > sh.w('Ton père') - 0.2) s += PopAt(u, sh.w('Ton père') - 0.2, 540, 520, R(-200, -130, 400, 260, '#1d1a26', { r: 18, sw: 6 }) + `<g transform="translate(0,-20) scale(0.6)">${CH(A.pereYoung, { x: 0, y: 260, scale: 1, still: true, blink: 0, expr: 'smug' })}</g>` + R(-200, 70, 400, 60, '#ef4135', { stroke: false }) + Tx(0, 112, 'À LA TÉLÉ', 40, '#ffffff'));
    return s; } },
  // 3 · « Toi, tu es surtout connue pour pleurer la nuit. »
  { at: 'Toi tu es surtout', cam: { from: [540, 1100, 1.5], to: [540, 1100, 1.62] }, draw(u) {
    let s = D.maternite(u) + dim(0.45) + Ci(780, 360, 60, '#fff6c8', { sw: 5 }) + R(380, 1200, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1220, scale: 1.9, t: u, expr: 'cry' });
    s += Tx(680, 940, 'OUIN !', 50, '#ffffff', { stroke: INK, sw: 6 });
    return s; } },
  // 4 · « À 5 ans, à l'école, la maîtresse fait l'appel. Quand elle dit ton nom de famille, toute la classe se retourne. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = D.classe(u);
    const turn = u > sh.w('toute la classe') - 0.2;
    s += ch(A.prof, { x: 940, y: 1150, scale: 1.6, t: u, expr: 'neutral', pose: 'point', flip: true, talk: u < sh.w('nom de famille', 'end') });
    for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) { const k = r * 4 + i, me = r === 0 && i === 1; s += ch(me ? A.k : pp(30 + k, 'kid'), { x: 120 + i * 200, y: 1230 + r * 170, scale: 1.3 + r * 0.15, t: u + i, expr: me ? (turn ? 'worried' : 'neutral') : 'shocked', view: !me && turn && r === 1 ? 'back' : 'front', gaze: !me && turn ? (i < 1 ? 1 : -1) : 0, shadow: false }) + D.desk(120 + i * 200, 1160 + r * 170, 0.55 + r * 0.08); }
    s += PopAt(u, sh.w('ton nom de famille') - 0.1, 760, 620, bubble('Le Pen ?', 0.85, 60, 80));
    return s; } },
  // 5 · « Même la maîtresse a l'air gênée. »
  { at: 'Même la maîtresse', cam: { from: [900, 860, 1.7], to: [900, 860, 1.8] }, draw(u) {
    let s = D.classe(u) + ch(A.prof, { x: 940, y: 1150, scale: 1.6, t: u, expr: 'worried', pose: 'hands_face', flip: true });
    s += El(940, 840, 60, 30, '#ff3b5c', { stroke: false, op: 0.35 });
    return s; } },
  // 6 · « À 8 ans, une nuit, une explosion détruit une partie de votre immeuble. Ta famille s'en sort. »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 900, 1.0], to: [540, 920, 1.05], shake: 6 }, draw(u, sh) {
    const boom = u > sh.w('une explosion') - 0.1;
    let s = nightBuilding(u, boom ? 1 : 0);
    if (boom && u < sh.w('une explosion') + 0.15) s += R(-300, -300, 1680, 2600, '#ffffff', { stroke: false, op: 0.7 });
    if (u > sh.w('Ta famille') - 0.2) s += ch(A.pereYoung, { x: 260, y: 1420, scale: 1.7, t: u, expr: 'shocked' }) + ch(A.mere, { x: 440, y: 1420, scale: 1.65, t: u, expr: 'scared' }) + ch(A.soeur1, { x: 640, y: 1440, scale: 1.5, t: u, expr: 'scared' }) + ch(A.soeur2, { x: 800, y: 1440, scale: 1.5, t: u, expr: 'scared' }) + ch(A.kPj, { x: 940, y: 1450, scale: 1.5, t: u, expr: 'sad' });
    return s; } },
  // 7 · « Toi, tu comprends trop tôt que ton nom n'est pas un nom comme les autres. »
  { at: 'Toi tu comprends', cam: { from: [540, 1000, 1.6], to: [540, 980, 1.7] }, draw(u) {
    let s = nightBuilding(u, 0) + dim(0.2);
    s += ch(A.kPj, { x: 540, y: 1420, scale: 2.0, t: u, expr: 'sad', gaze: 0.6 });
    return s; } },
  // 8 · « À 12 ans, à chaque repas de famille, on parle politique. Toi, tu voulais juste parler de ton chat. »
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    [[150, A.pereYoung], [360, pp(50)], [740, pp(51)], [930, A.mere]].forEach(([x, a], i) => { s += ch(a, { x, y: 1250, scale: 1.6, t: u + i, expr: 'angry', pose: 'point', talk: true, shadow: false, flip: x > 540 }); });
    s += ch(A.k, { x: 550, y: 1260, scale: 1.7, t: u, expr: 'neutral', pose: 'sit', shadow: false }) + D.kitchenTable();
    for (let i = 0; i < 4; i++) s += Tx(150 + i * 260, 640 - (i % 2) * 60, ['bla bla', 'blabla', 'BLA', 'bla…'][i], 54, '#ffffff', { stroke: INK, sw: 6 });
    if (u > sh.w('ton chat') - 0.2) s += PopAt(u, sh.w('ton chat') - 0.2, 600, 880, bubble('Et mon chat ?', 0.7, 52));
    return s; } },
  // 9 · « Personne ne t'écoute. Sauf le chat. »
  { at: 'Personne ne t\'écoute', cam: { from: [600, 1150, 1.6], to: [600, 1150, 1.7] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + ch(A.k, { x: 480, y: 1300, scale: 1.8, t: u, expr: u > sh.w('Sauf le chat') - 0.2 ? 'love' : 'sad', pose: 'sit', shadow: false });
    s += cat(720, 1320, 0.9, u, CATC[0]) + (u > sh.w('Sauf le chat') - 0.2 ? S.realHeart(720, 1060, 1.0) : '');
    return s; } },
  // 10 · « À 16 ans, tu rêves d'être invisible. Mais ton nom de famille est sur des affiches dans toute la ville. »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.parc(u);
    const n = u > sh.w('des affiches') - 0.3 ? Math.min(6, 1 + Math.floor((u - sh.w('des affiches') + 0.3) * 6)) : 0;
    [[160, 650, -4], [420, 560, 3], [700, 640, -2], [920, 560, 5], [280, 880, 2], [820, 880, -3]].slice(0, n).forEach(([x, y, r]) => { s += poster(x, y, 1.0, r); });
    s += ch(A.tScarf, { x: 540, y: 1420, scale: 2.0, t: u, expr: 'worried', pose: 'hands_face' });
    return s; } },
  // 11 · « À 24 ans, tu deviens avocate. Tu plaides pour les autres. »
  { at: 'À 24 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = court(u) + G('translate(540,500)', gavel(1.0, u));
    s += ch(A.avocate, { x: 380, y: 1400, scale: 1.95, t: u, expr: 'serious', pose: 'present', talk: u > sh.w('Tu plaides') - 0.1 });
    s += PopAt(u, sh.w('avocate') - 0.1, 780, 1000, tag('AVOCATE', '#1b1b1b', 56), 0.75);
    return s; } },
  // 12 · « Mais dans les couloirs, tout le monde te parle de ton père. »
  { at: 'Mais dans les couloirs', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.couloir(u).replace('>SDB<', '>SALLE 3<');
    s += ch(A.avocate, { x: 300, y: 1360, scale: 1.95, t: u, expr: 'smug' });
    s += crowd(u, [[1330, 1.75, 3, 600, 1000]], 70, { expr: 'happy', pose: 'point', app: (i) => pp(i, 'adult', { top: { type: 'blazer', color: ['#2b3150', '#4a5068', '#1b1b1b'][i % 3], shirt: '#ffffff', tie: false } }) });
    [0, 1, 2].forEach(i => { s += PopAt(u, sh.w('ton père') - 0.3 + i * 0.15, 640 + i * 150, 620 + (i % 2) * 120, bubble('Et ton père ?', 0.6, 52, 40)); });
    return s; } },
  // 13 · « Dans ta vie, il y a une seule chose qui ne change jamais : les chats. Tu en as tellement que tu passes un diplôme d'éleveuse. »
  { at: 'Dans ta vie', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#7b3fe4' });
    s += ch(A.aHome, { x: 540, y: 1360, scale: 1.9, t: u, expr: 'love', pose: 'cheer' });
    const t0 = sh.w('les chats') - 0.1;
    [[150, 1380], [930, 1380], [260, 980], [820, 980], [540, 760]].forEach(([x, y], i) => { s += PopAt(u, t0 + i * 0.2, x, y, drawCat({ t: u + i, scale: 1.0, color: CATC[i] })); });
    s += PopAt(u, sh.w('un diplôme') - 0.1, 540, 520, diploma(0.65));
    return s; } },
  // 14 · « À 42 ans, tu prends la tête du parti de ton père. Tout le monde se demande si tu vas réussir à exister sans lui. »
  { at: 'À 42 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = stage(u) + S.spotlight(540, -300, 900, 300, 0.35);
    s += ch(A.pere, { x: 760, y: 900, scale: 1.8, t: u, expr: 'smug', pose: 'present', flip: true, holdR: S.mic(1.1) }) + ch(A.a, { x: 380, y: 900, scale: 1.8, t: u, expr: 'serious', pose: u > sh.w('Tout le monde') ? 'phone' : 'idle', holdR: u > sh.w('Tout le monde') ? S.mic(1.1) : undefined });
    s += crowd(u, [[1380, 1.6, 6, -40, 1120]], 100, { expr: 'worried', view: 'back' });
    if (u > sh.w('se demande') - 0.2) for (let i = 0; i < 4; i++) s += PopAt(u, sh.w('se demande') - 0.2 + i * 0.1, 120 + i * 280, 1040, Tx(0, 0, '?', 90, '#ffd23f', { stroke: INK, sw: 7 }));
    return s; } },
  // 15 · « À 43 ans, ta première présidentielle. À 48 ans, la deuxième. À 53 ans, la troisième. »
  { at: 'À 43 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    [['À 43 ans', '2012', 220], ['À 48 ans', '2017', 540], ['À 53 ans', '2022', 860]].forEach(([w, y, x]) => { s += PopAt(u, sh.w(w) - 0.1, x, 700, poster(0, 0, 0.85) + R(-110, 210, 220, 80, '#1d1a26', { r: 12, sw: 4 }) + Tx(0, 268, y, 56, '#ffd23f')); });
    s += ch(A.a, { x: 540, y: 1460, scale: 1.8, t: u, expr: 'smug', pose: 'wave' });
    return s; } },
  // 16 · « Chaque fois, un débat télévisé. Chaque fois, des millions de Français devant leur écran. »
  { at: 'Chaque fois un débat', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = tvStudio(u);
    s += ch(A.a, { x: 250, y: 1000, scale: 1.6, t: u, expr: 'serious', pose: 'point', talk: true, shadow: false }) + ch(pp(110, 'adult', { gender: 'm', hair: { style: 'short', color: '#5d3a1a' }, top: { type: 'suit', color: '#2b3150', tie: '#0055a4' } }), { x: 830, y: 1000, scale: 1.6, t: u, expr: 'serious', pose: 'point', talk: true, flip: true, shadow: false });
    s += PopAt(u, sh.w('des millions') - 0.1, 540, 1340, R(-340, -70, 680, 140, '#ffd23f', { r: 24, sw: 6 }) + Tx(0, -6, 'MILLIONS DE', 48, INK) + Tx(0, 46, 'TÉLÉSPECTATEURS', 44, INK));
    return s; } },
  // 17 · « Puis arrive un soir d'élection. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.05] }, draw(u) {
    let s = electionNight(u, 1) + crowd(u, [[1380, 1.6, 6, -40, 1120]], 120, { expr: 'happy', view: 'back' });
    for (let i = 0; i < 5; i++) s += El(120 + i * 210, 520 + (i % 2) * 60, 44, 54, FR[i % 3], { sw: 4 });
    return s; } },
  // 18 · « Les caméras s'éteignent. Les salles se vident. Les micros sont rangés. »
  { at: 'Les caméras', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const lights = u < sh.w('Les salles') ? 1 - clamp((u - 0.2) / 1.0) * 0.6 : 0.4 - clamp((u - sh.w('Les salles')) / 1.2) * 0.4;
    let s = electionNight(u, Math.max(0, lights));
    const leave = clamp((u - sh.w('Les salles') + 0.2) / 1.0);
    if (leave < 1) s += `<g opacity="${(1 - leave).toFixed(2)}">${crowd(u, [[1380, 1.6, 6, -40, 1120]], 120, { expr: 'neutral', view: 'back' })}</g>`;
    if (u > sh.w('Les micros') - 0.2) s += G('translate(540,880) rotate(90)', S.mic(2.0));
    return s; } },
  // 19 · « Tu rentres chez toi, tard, dans le silence. Tu enlèves enfin tes chaussures. »
  { at: 'Tu rentres', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 1020, 1.12] }, draw(u, sh) {
    let s = homeLiving(u, 0.05);
    const off = u > sh.w('tes chaussures') - 0.2;
    s += R(820, 520, 220, 600, '#8d5a34', { r: 8, sw: 6 }) + Ci(850, 830, 12, '#ffd23f', { sw: 3 });
    s += ch({ ...A.a, shoes: off ? A.a.skin : '#1b1b1b' }, { x: 640, y: 1400, scale: 1.9, t: u, expr: off ? 'sleepy' : 'neutral', pose: off ? 'shrug' : 'idle' });
    if (off) s += G('translate(420,1420) rotate(-20)', El(0, 0, 40, 16, '#1b1b1b', { sw: 3 })) + G('translate(480,1440) rotate(30)', El(0, 0, 40, 16, '#1b1b1b', { sw: 3 }));
    return s; } },
  // 20 · « Sur le canapé, tes chats t'attendent. »
  { at: 'Sur le canapé', cam: { from: [540, 1000, 1.2], to: [540, 1000, 1.28] }, draw(u) {
    let s = homeLiving(u, 0.08);
    [[200, 1030], [420, 1010], [660, 1010], [880, 1030]].forEach(([x, y], i) => { s += cat(x, y, 1.25, u + i * 0.7, CATC[i]); });
    return s; } },
  // 21 · « Ils ne savent pas qui a gagné. Ils s'en moquent. »
  { at: 'Ils ne savent pas', cam: { from: [540, 960, 1.45], to: [540, 960, 1.5] }, draw(u, sh) {
    let s = homeLiving(u, 0.08);
    [[300, 1030], [540, 1010], [780, 1030]].forEach(([x, y], i) => { s += cat(x, y, 1.3, u + i, CATC[i + 1]); });
    s += PopAt(u, 0.2, 540, 620, Tx(0, 0, '?', 120, '#ffd23f', { stroke: INK, sw: 8 })) + (u > sh.w('Ils s\'en moquent') - 0.1 ? Tx(780, 760, 'Zzz', 60, '#9fd3ff', { stroke: INK, sw: 6 }) : '');
    return s; } },
  // 22 · « Ils veulent juste des croquettes et un câlin. »
  { at: 'Ils veulent', cam: { from: [540, 1060, 1.15], to: [540, 1040, 1.22] }, draw(u, sh) {
    let s = homeLiving(u, 0.1);
    s += ch(A.aHome, { x: 540, y: 1360, scale: 1.9, t: u, expr: 'love', pose: u > sh.w('un câlin') - 0.2 ? 'hug' : 'idle' });
    s += cat(270, 1400, 1.2, u, CATC[0]) + cat(810, 1400, 1.2, u + 1, CATC[2]) + G('translate(320,1480)', El(0, 0, 70, 20, '#ef4135', { sw: 4 }) + [...Array(6)].map((_, i) => Ci(-40 + i * 16, -10, 6, '#c98b55', { stroke: false })).join(''));
    if (u > sh.w('un câlin') - 0.2) for (let i = 0; i < 4; i++) { const a = (u * 0.5 + i / 4) % 1; s += S.realHeart(480 + i * 40, 880 - a * 240, 0.8, 1 - a); }
    return s; } },
  // 23 · « Et pour la première fois de la journée, personne ne t'appelle par ton nom de famille. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1040, 1.1], to: [540, 1000, 1.22] }, draw(u) {
    let s = homeLiving(u, 0.14) + Ci(540, 1000, 420, '#ffd98a', { stroke: false, op: 0.12 });
    s += ch(A.aHome, { x: 540, y: 1340, scale: 1.9, t: u, expr: 'sleepy', pose: 'sit', shadow: false });
    s += cat(330, 1240, 1.0, u * 0.3, CATC[0]) + cat(750, 1240, 1.0, u * 0.3 + 1, CATC[3]) + cat(540, 1120, 0.8, u * 0.3 + 2, CATC[1]);
    for (let i = 0; i < 6; i++) { const a = (u * 0.3 + i / 6) % 1; s += S.realHeart(300 + i * 90, 900 - a * 400, 0.8, Math.min(1, (1 - a) * 2)); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'sparkle', at: 0.1, gain: -30 },
    { shot: 2, name: 'pop', at: 'trois sœurs', gain: -26 }, { shot: 2, name: 'pop', at: 'Ton père', gain: -26 },
    { shot: 4, name: 'pop', at: 'ton nom de famille', gain: -26 }, { shot: 4, name: 'whoosh', at: 'toute la classe', gain: -26 },
    { shot: 6, name: 'rumble', at: 'une explosion', gain: -26 }, { shot: 8, name: 'pop', at: 'ton chat', gain: -26 }, { shot: 9, name: 'sparkle', at: 'Sauf le chat', gain: -28 },
    { shot: 10, name: 'pop', at: 'des affiches', gain: -28 }, { shot: 11, name: 'knock', at: 0.2, gain: -26 }, { shot: 11, name: 'pop', at: 'avocate', gain: -26 },
    { shot: 12, name: 'pop', at: 'ton père', gain: -26 },
    { shot: 13, name: 'pop', at: 'les chats', gain: -28 }, { shot: 13, name: 'sparkle', at: 'un diplôme', gain: -26 },
    { shot: 14, name: 'cheer', at: 0.1, gain: -32 },
    { shot: 15, name: 'pop', at: 'À 43 ans', gain: -26 }, { shot: 15, name: 'pop', at: 'À 48 ans', gain: -26 }, { shot: 15, name: 'pop', at: 'À 53 ans', gain: -26 },
    { shot: 16, name: 'ding', at: 0.1, gain: -30 }, { shot: 17, name: 'cheer', at: 0.1, gain: -34 },
    { shot: 18, name: 'knock', at: 'Les caméras', gain: -30 }, { shot: 18, name: 'knock', at: 'Les salles', gain: -30 }, { shot: 18, name: 'knock', at: 'Les micros', gain: -30 },
    { shot: 19, name: 'creak', at: 0.1, gain: -32 }, { shot: 20, name: 'pad', at: 0, gain: -40 }, { shot: 22, name: 'sparkle', at: 'un câlin', gain: -30 },
    { shot: 23, name: 'sparkle', at: 0.3, gain: -32 },
  ],
};
