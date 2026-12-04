// « Voici Yanis, l'enfant d'immigrés qui fait les papiers de sa famille » — 12 shots, 2D reference style, ~85.5 s.
// render: node director/engine2d/render_film.js projects/yanis_papiers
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

// ------------------------------------------------------------------ cast
const SKIN = '#c68a5a';
const yk = (age, top, o = {}) => ({ age, gender: 'm', skin: SKIN, hair: { style: 'short', color: '#1b1210' }, top, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff', ...o });
const A = {
  k9: yk('kid', { type: 'tee', color: '#3dc9a5' }, { bottom: { type: 'shorts', color: '#2b3150' } }),
  k9m: yk('kid', { type: 'tee', color: '#3dc9a5' }, { bottom: { type: 'shorts', color: '#2b3150' }, beard: true }),
  k12: yk('kid', { type: 'hoodie', color: '#ef4135' }),
  t15: yk('teen', { type: 'hoodie', color: '#7b3fe4' }),
  t17: yk('teen', { type: 'hoodie', color: '#2f5fa8' }, { hat: 'beanie', hatColor: '#ffd23f' }),
  a: yk('adult', { type: 'tee', color: '#e8590c' }),
  robe: yk('adult', { type: 'long', color: '#1b1b1b', trim: '#ffffff' }, { bottom: { type: 'pants', color: '#1b1b1b' }, shoes: '#1b1b1b' }),
  pere: { age: 'adult', gender: 'm', skin: '#b87a4b', hair: { style: 'short', color: '#2b2b2b' }, beard: true, top: { type: 'shirt', color: '#5a7fa8', plaid: '#3f5f85' }, bottom: { type: 'pants', color: '#4a4036' }, shoes: '#3a2a20' },
  pereOld: { age: 'old', gender: 'm', skin: '#b87a4b', hair: { style: 'short', color: '#bdbdbd' }, beard: true, top: { type: 'suit', color: '#3a3f4d', shirt: '#ffffff', tie: '#ffd23f' }, bottom: { type: 'pants', color: '#3a3f4d' }, shoes: '#1b1b1b' },
  pereNight: { age: 'old', gender: 'm', skin: '#b87a4b', hair: { style: 'short', color: '#bdbdbd' }, beard: true, top: { type: 'cardigan', color: '#8d6e55', shirt: '#ffffff' }, bottom: { type: 'pants', color: '#4a4036' }, shoes: '#3a2a20' },
  mere: { age: 'adult', gender: 'f', skin: '#c68a5a', hair: { style: 'hijab', color: '#8b5cc7' }, top: { type: 'dress', color: '#3dc9a5', sleeves: 'long' }, bottom: { type: 'skirt', color: '#3dc9a5' }, shoes: '#3a2a20' },
  mereOld: { age: 'old', gender: 'f', skin: '#c68a5a', hair: { style: 'hijab', color: '#ff9ab8' }, top: { type: 'dress', color: '#7b3fe4', sleeves: 'long' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#3a2a20' },
  soeur: { age: 'teen', gender: 'f', skin: SKIN, hair: { style: 'curly', color: '#1b1210' }, top: { type: 'tee', color: '#ff9ab8' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  doc: { age: 'adult', gender: 'm', skin: '#fde3d1', hair: { style: 'bald', color: '#bdbdbd' }, accessory: 'glasses', top: { type: 'blazer', color: '#ffffff', shirt: '#7fd3ff', tie: false }, bottom: { type: 'pants', color: '#4a5068' }, shoes: '#1b1b1b' },
  prof: { age: 'adult', gender: 'f', skin: '#fde3d1', hair: { style: 'bob', color: '#c0532a' }, accessory: 'glasses', top: { type: 'cardigan', color: '#ffd23f', shirt: '#ffffff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#3a2a20' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'bob', 'ponytail', 'long', 'side_part', 'hijab'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#bdbdbd'];
const SK = ['#fde3d1', '#f2c09c', '#d9a878', '#b0703f', '#8a5232', '#5e3620'];
const COLS = ['#0055a4', '#ef4135', '#ffd23f', '#3dc9a5', '#ff9ab8', '#7b3fe4', '#e8590c', '#7fd3ff'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long', 'hijab'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.35, accessory: r(10) < 0.2 ? 'glasses' : 'none',
    top: { type: r(4) < 0.6 ? 'hoodie' : 'long', color: c }, bottom: { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}

// ------------------------------------------------------------------ local props & decors
const sheet = (x, y, k = 1, rot = 0, col = '#ffffff') => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-60, -80, 120, 160, col, { r: 4, sw: 4 }) + [...Array(5)].map((_, i) => Li(`M-40,${-50 + i * 24}H40`, '#9aa3b5', 4)).join(''));
const paperRain = (u, n = 14, seed = 0) => { let s = ''; for (let i = 0; i < n; i++) { const x = ((i * 157 + seed) % 1180) - 50, y = ((u * 260 + i * 211) % 1500) - 300; s += sheet(x, y, 0.7, sin(u * 2 + i) * 30); } return s; };
const papersPile = (x, y, n = 10) => { let s = ''; for (let i = 0; i < n; i++) s += R(x - 140 + ((i * 7) % 3) * 14, y - (i + 1) * 22, 280, 22, i % 3 ? '#ffffff' : '#fff1c8', { r: 3, sw: 3 }); return s; };
const office = (u) => {
  let s = R(-300, -300, 1680, 2600, '#e6f4f1', { stroke: false }) + R(-300, 1100, 1680, 1400, '#cfd8dc', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  s += R(140, 260, 260, 340, '#ffffff', { sw: 5 }) + Pa('M270,330V530M170,430H370', 'none', { stroke: '#ef4135', sw: 30 });
  s += R(640, 300, 300, 200, '#bfe6ff', { sw: 5 }) + Tx(790, 420, 'Dr', 60, '#2f5fa8');
  return s + R(560, 1000, 480, 60, '#c98b55', { r: 8, sw: 5 });
};
const prefecture = (u) => {
  let s = R(-300, -300, 1680, 2600, '#141a3a', { stroke: false }); for (let i = 0; i < 30; i++) s += Ci((i * 211) % 1600 - 260, (i * 97) % 500 - 220, 3, '#fff6c8', { stroke: false, op: 0.6 });
  s += R(60, 180, 960, 860, '#c9c2b4', { sw: 6 }) + Pa('M40,180L540,20L1040,180Z', '#b3ab9c', { sw: 6 });
  for (let i = 0; i < 5; i++) s += R(110 + i * 190, 360, 70, 580, '#e0d9cc', { sw: 4 });
  s += R(240, 210, 600, 100, '#1f2a52', { r: 10, sw: 5 }) + Tx(540, 280, 'PRÉFECTURE', 56, '#ffffff') + R(450, 760, 180, 280, '#4a4036', { sw: 5 });
  s += S.wallFlag(860, 120, 150, 'fr', u);
  return s + R(-300, 1100, 1680, 1400, '#3a3d5c', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + S.snow(u, 40);
};
const contacts = (u, sh) => {
  let s = D.phoneUI(u) + R(140, 200, 800, 160, '#3dc9a5', { r: 0, stroke: false }) + Tx(540, 310, 'CONTACTS', 60, '#ffffff', { stroke: INK, sw: 5 });
  ['CAF', 'CPAM', 'PRÉFECTURE', 'IMPÔTS', 'POLE EMPLOI', 'BAILLEUR', 'MAIRIE', 'EDF'].forEach((n, i) => {
    s += PopAt(u, 0.15 + i * 0.25, 540, 450 + i * 150, R(-360, -60, 720, 120, '#ffffff', { r: 20, sw: 4 }) + Ci(-290, 0, 38, COLS[i % COLS.length], { sw: 4 }) + Tx(-220, 18, n, 50, INK, { anchor: 'start' }));
  });
  return s;
};
const hall = (u) => D.scene(u, { banner: 'REMISE DES DIPLÔMES' });
const nightClass = (u) => { let s = D.classe(u) + R(-300, -300, 1680, 2600, '#1b1440', { stroke: false, op: 0.35 }); return s; };
const gold = (op = 0.22) => R(-300, -300, 1680, 2600, '#ffb347', { stroke: false, op });

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · Yanis behind a mountain of papers, papers raining
  { at: 'Voici', cam: { from: [540, 1000, 1.0], to: [540, 1020, 1.15] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + paperRain(u, 12);
    s += ch(A.k9, { x: 540, y: 1300, scale: 2.1, t: u, expr: 'worried', pose: 'hold', holdR: G('scale(0.5)', Li('M0,-60V40', '#3d8bff', 14)), shadow: false });
    s += D.kitchenTable() + papersPile(250, 1300, 14) + papersPile(830, 1300, 17);
    return s; } },
  // 2 · calls the CAF with a deep voice and a drawn moustache
  { at: 'À 9 ans pendant', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const call = u > sh.w('Yanis appelle') - 0.2;
    let s = '';
    if (!call) { s += D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#7b3fe4' }) + R(380, 560, 320, 220, '#1d1a26', { r: 14, sw: 6 }) + R(398, 578, 284, 184, '#8fd8ff', { r: 6, sw: 3 }) + Tx(540, 690, '★ ☺ ★', 50, '#ffd23f');
      [[260, 1320], [540, 1340], [820, 1320]].forEach(([x, y], i) => { s += ch(pp(10 + i, 'kid'), { x, y, scale: 1.6, t: u + i, expr: 'laugh', pose: 'sit', view: 'back', shadow: false }); });
      return s; }
    const asked = u > sh.w('La dame') - 0.1, hang = u > sh.w('Il raccroche') - 0.15;
    s += D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + ch(A.k9m, { x: 540, y: 1400, scale: 2.0, t: u, expr: hang ? 'scared' : (asked ? 'worried' : 'serious'), pose: hang ? 'hands_face' : 'phone', talk: !asked });
    s += PopAt(u, sh.w('Yanis appelle'), 540, 520, tag('CAF', '#2f5fa8', 70, '#ffffff', 300), 0.9);
    if (!asked && u > sh.w('Bonjour') - 0.2) s += PopAt(u, sh.w('Bonjour') - 0.2, 600, 820, bubble('Bonjour… je suis Monsieur Benali', 0.95, 50, -80));
    if (asked && !hang) s += PopAt(u, sh.w('La dame') - 0.1, 540, 820, bubble('Vous avez quel âge ?', 1.0, 58, -40));
    if (hang) s += Tx(540, 800, 'CLAC !', 90, '#ffd23f', { stroke: INK, sw: 8 });
    return s; } },
  // 3 · doctor: « gastro-entérite » → « mal au ventre, mais en sérieux »
  { at: 'À 10 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = office(u);
    s += ch(A.doc, { x: 830, y: 1380, scale: 1.8, t: u, expr: 'neutral', pose: 'present', flip: true, talk: u > sh.w('Il doit traduire') - 0.2 && u < sh.w('Il ne connaît') });
    s += ch(A.mere, { x: 220, y: 1400, scale: 1.8, t: u, expr: 'worried', pose: 'hands_face' }) + ch(A.k9, { x: 470, y: 1440, scale: 1.6, t: u, expr: u > sh.w('Il ne connaît') - 0.1 && u < sh.w('Alors il dit') ? 'shocked' : 'serious', talk: u > sh.w('Elle a mal') - 0.1 });
    if (u > sh.w('Il doit traduire') - 0.2 && u < sh.w('Alors il dit')) s += PopAt(u, sh.w('Il doit traduire') - 0.2, 780, 760, bubble('GASTRO-ENTÉRITE', 1.0, 60, 60));
    if (u > sh.w('Il ne connaît') - 0.1 && u < sh.w('Alors il dit')) [0, 1, 2].forEach(i => { s += PopAt(u, sh.w('Il ne connaît') + i * 0.15, 400 + i * 80, 900 - (i % 2) * 50, Tx(0, 0, '?', 90, '#ffd23f', { stroke: INK, sw: 7 })); });
    if (u > sh.w('Elle a mal') - 0.2) s += PopAt(u, sh.w('Elle a mal') - 0.2, 540, 760, bubble('Mal au ventre… mais en sérieux', 0.92, 50, -60));
    return s; } },
  // 4 · parents-teachers meeting: fake translation, one-minute handshake
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.classe(u);
    const lie = u > sh.w('Yanis se tourne') - 0.1, shake = u > sh.w('Son père est') - 0.1;
    s += ch(A.prof, { x: 860, y: 1400, scale: 1.8, t: u, expr: shake ? 'shocked' : 'serious', pose: shake ? 'reach' : 'present', flip: true, talk: !lie });
    s += ch(A.pere, { x: 560, y: 1420, scale: 1.85, t: u, expr: shake ? 'joy' : 'neutral', pose: shake ? 'reach' : 'idle' }) + ch(A.k12, { x: 250, y: 1440, scale: 1.6, t: u, expr: lie ? 'smug' : 'worried', talk: lie && !shake });
    if (!lie) s += PopAt(u, sh.w('Le prof de maths') - 0.1, 600, 720, S.paper(0, 0, 1.0, [['BULLETIN', 46, INK, -100], ['BAVARD', 60, '#ef4135', 0], ['DEVOIRS : 0', 44, '#ef4135', 90]]));
    if (lie && !shake) s += PopAt(u, sh.w('Il dit que') - 0.2, 380, 760, bubble('Le meilleur de la classe !', 0.95, 54, -40)) + S.sparkles(560, 900, u, 6, 200);
    if (shake) { const sec = Math.min(60, Math.floor((u - sh.w('Son père est')) * 18)); s += R(380, 560, 320, 130, '#1d1a26', { r: 20, sw: 6 }) + Tx(540, 652, `0:${String(sec).padStart(2, '0')}`.replace('0:60', '1:00'), 80, '#3dff8a'); }
    return s; } },
  // 5 · tax form at night on the kitchen table
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.08] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + dim(0.4);
    s += ch(A.t15, { x: 540, y: 1300, scale: 1.8, t: u, expr: 'worried', pose: 'hold', shadow: false }) + D.kitchenTable();
    s += G('translate(540,560)', S.paper(0, 0, 0.85, [['DÉCLARATION', 54, INK, -170], ['D\'IMPÔTS', 54, '#2f5fa8', -100], ['Case 1AJ : ???', 42, '#ef4135', 0], ['Case 7UF : ???', 42, '#ef4135', 80]]));
    return s; } },
  // 6 · 4 a.m. in the cold at the préfecture, revising for the bac
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.06] }, draw(u, sh) {
    let s = prefecture(u);
    s += PopAt(u, sh.w('4 heures') - 0.1, 880, 560, R(-130, -60, 260, 120, '#1d1a26', { r: 16, sw: 5 }) + Tx(0, 28, '4:00', 70, '#ff5a5a'), 0.9);
    const sit = u > sh.w('Il révise') - 0.2;
    for (let i = 0; i < 5; i++) s += ch(pp(30 + i, 'adult', { top: { type: 'hoodie', color: ['#4a5068', '#2b3150', '#5d3a1a', '#3e6b5a', '#7a2230'][i] } }), { x: 120 + i * 140, y: 1300, scale: 1.3, t: u + i, expr: 'sleepy', shadow: false });
    s += ch(A.t17, { x: 860, y: 1460, scale: 1.8, t: u, expr: sit ? 'serious' : 'sad', pose: sit ? 'sit' : 'cross', holdR: sit ? R(-40, -30, 80, 60, '#ffd23f', { r: 4, sw: 3 }) + Tx(0, 10, 'BAC', 22, INK) : undefined });
    s += Tx(700, 980, 'brrr', 50, '#ffffff', { stroke: INK, sw: 6 });
    return s; } },
  // 7 · phone contacts: only administrations; registered letters
  { at: 'Yanis connaît', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.03] }, draw(u, sh) {
    let s = contacts(u, sh);
    if (u > sh.w('Il écrit des lettres') - 0.2) s += dim(0.35) + PopAt(u, sh.w('Il écrit des lettres') - 0.2, 540, 960, R(-320, -210, 640, 420, '#fff6e0', { r: 10, sw: 6 }) + Tx(0, -90, 'Veuillez agréer…', 50, INK) + G('rotate(-12)', R(-230, -10, 460, 120, 'none', { r: 14, stroke: '#ef4135', sw: 10 }) + Tx(0, 75, 'RECOMMANDÉ', 66, '#ef4135')));
    return s; } },
  // 8 · he cracks: « Pourquoi c'est toujours moi ? » — father lowers his eyes
  { at: 'Et un soir', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06], shake: 3 }, draw(u, sh) {
    const dad = u > sh.w('Son père baisse') - 0.15;
    if (!dad) { let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + dim(0.45) + paperRain(u * 2, 10, 50); s += ch(A.t17, { x: 540, y: 1420, scale: 2.0, t: u, expr: 'angry', pose: 'cheer', talk: u > sh.w('Il crie') - 0.1 }); s += PopAt(u, sh.w('Pourquoi') - 0.1, 540, 640, bubble("Pourquoi c'est toujours moi ?", 0.66, 54, -10)); return s; }
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + dim(0.5);
    s += ch(A.pere, { x: 540, y: 1500, scale: 2.3, t: u, expr: 'sad', tilt: -8, gaze: 0.8 });
    return s; } },
  // 9 · graduation day, family in the front row
  { at: 'À 24 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = hall(u) + S.spotlight(540, -300, 900, 260, 0.35);
    s += ch(A.robe, { x: 540, y: 900, scale: 1.7, t: u, expr: 'happy', pose: u > sh.w('Yanis cherche') - 0.1 ? 'idle' : 'wave', gaze: u > sh.w('Yanis cherche') ? Math.sin(u * 2) : 0 });
    s += ch(A.mereOld, { x: 360, y: 1420, scale: 1.6, t: u, expr: 'happy', view: 'back', shadow: false }) + ch(A.pereOld, { x: 560, y: 1420, scale: 1.65, t: u, expr: 'happy', view: 'back', shadow: false }) + ch(A.soeur, { x: 760, y: 1430, scale: 1.5, t: u, expr: 'happy', view: 'back', shadow: false });
    s += ch(pp(70), { x: 120, y: 1440, scale: 1.5, t: u, view: 'back', shadow: false }) + ch(pp(71), { x: 960, y: 1440, scale: 1.5, t: u, view: 'back', shadow: false });
    s += PopAt(u, sh.w('diplôme') - 0.1, 540, 1080, tag('DIPLÔME D\'AVOCAT', '#ffd23f', 46, INK, 560), 1.0);
    return s; } },
  // 10 · the father stands up and reads, trembling; Yanis in tears
  { at: 'Mais son père se lève', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.08] }, draw(u, sh) {
    let s = hall(u) + dim(0.35) + S.spotlight(320, -300, 1500, 300, 0.4);
    const tr = sin(u * 30) * 3;
    s += ch(A.pereOld, { x: 320, y: 1460, scale: 2.0, t: u, expr: u > sh.w('Mon fils') - 0.1 ? 'cry' : 'worried', pose: 'hold', talk: u > sh.w('Mon fils') - 0.1, holdR: G(`translate(${tr},0)`, R(-22, -28, 44, 56, '#ffffff', { r: 3, sw: 2.5 }) + [...Array(3)].map((_, i) => Li(`M-14,${-14 + i * 14}H14`, '#9aa3b5', 2.5)).join('')) });
    s += ch(A.robe, { x: 800, y: 1200, scale: 1.7, t: u, expr: u > sh.w('Mon fils') ? 'cry' : 'shocked', flip: true });
    if (u > sh.w('Mon fils') - 0.2) s += PopAt(u, sh.w('Mon fils') - 0.2, 540, 620, G('scale(1.45)', R(-330, -110, 660, 220, '#ffffff', { r: 30, sw: 6 }) + Tx(0, -20, 'Mon fils…', 52, INK) + Tx(0, 50, u > sh.w('Ce soir') - 0.1 ? 'c\'est moi qui parle pour toi.' : 'tu as parlé pour nous…', 40, '#2f5fa8')));
    return s; } },
  // 11 · golden flashback: evening French classes in secret
  { at: 'Pendant deux ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = nightClass(u) + R(220, 280, 640, 260, '#2f6b4f', { r: 8, sw: 6 }) + Tx(540, 440, 'bonjour', 90 * clamp(u / 1.2), '#ffffff');
    s += ch(A.pereNight, { x: 760, y: 1300, scale: 1.9, t: u, expr: 'serious', pose: 'point', flip: true });
    s += Tx(200, 760, 'COURS DU SOIR', 44, '#ffd23f', { stroke: INK, sw: 6 });
    return s + gold(0.25); } },
  // 12 · « Yanis n'a rien à traduire » — hug, golden hearts
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1040, 1.1], to: [540, 1000, 1.25] }, draw(u) {
    let s = hall(u) + S.spotlight(540, -300, 1500, 360, 0.45);
    s += ch(A.pereOld, { x: 450, y: 1400, scale: 2.0, t: u, expr: 'cry', pose: 'hug' }) + ch(A.robe, { x: 640, y: 1400, scale: 2.0, t: u, expr: 'cry', pose: 'hug', flip: true });
    for (let i = 0; i < 6; i++) { const a = (u * 0.3 + i / 6) % 1; s += S.realHeart(300 + i * 90, 900 - a * 400, 0.8, Math.min(1, (1 - a) * 2)); }
    return s + gold(0.12); } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.1, gain: -28 }, { shot: 1, name: 'pop', at: 'papiers', gain: -28 },
    { shot: 2, name: 'ding', at: 'Yanis appelle', gain: -30 }, { shot: 2, name: 'pop', at: 'La dame', gain: -26 }, { shot: 2, name: 'knock', at: 'Il raccroche', gain: -24 },
    { shot: 3, name: 'pop', at: 'Il doit traduire', gain: -26 }, { shot: 3, name: 'pop', at: 'Il ne connaît', gain: -28 }, { shot: 3, name: 'ding', at: 'Elle a mal', gain: -30 },
    { shot: 4, name: 'pop', at: 'Le prof de maths', gain: -26 }, { shot: 4, name: 'sparkle', at: 'Il dit que', gain: -26 }, { shot: 4, name: 'whoosh', at: 'Son père est', gain: -28 },
    { shot: 5, name: 'pop', at: 0.2, gain: -28 }, { shot: 6, name: 'wind', at: 0, gain: -30 },
    { shot: 7, name: 'pop', at: 0.2, gain: -30 }, { shot: 7, name: 'knock', at: 'Il écrit des lettres', gain: -24 },
    { shot: 8, name: 'whoosh', at: 'il craque', gain: -26 },
    { shot: 9, name: 'cheer', at: 0.1, gain: -32 }, { shot: 10, name: 'pad', at: 0, gain: -38 }, { shot: 11, name: 'pad', at: 0, gain: -38 },
    { shot: 12, name: 'sparkle', at: 0.3, gain: -30 },
  ],
};
