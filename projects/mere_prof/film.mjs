// « Pourquoi c'est horrible d'avoir ta mère comme prof dans ton collège » — 32 shots, 2D reference style, ~86 s.
// Effects follow script_annote.md. render: node director/engine2d/render_film.js projects/mere_prof
import { drawCharacter as CH, SKINS, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { chest: [x, y + (p.top + p.th * 0.62) * k], head: [x, y + p.headY * k], above: [x, y + (p.headY - p.hry * 1.4) * k - 40] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';

// ------------------------------------------------------------------ cast
const NINO = { gender: 'm', skin: '#f2c09c', hair: { style: 'spiky', color: '#ff7a1a' }, shoes: '#ff7a1a' };
const A = {
  petit: { ...NINO, age: 'baby', top: { type: 'tee', color: '#7fd3ff', emblem: 'star', emblemColor: '#ffd23f' }, bottom: { type: 'shorts', color: '#1f1f2e' } },
  k: { ...NINO, age: 'kid', top: { type: 'hoodie', color: '#7b3fe4' }, bottom: { type: 'pants', color: '#1f1f2e' } },
  t: { ...NINO, age: 'teen', top: { type: 'hoodie', color: '#7b3fe4' }, bottom: { type: 'pants', color: '#1f1f2e' } },
  tPj: { ...NINO, age: 'teen', top: { type: 'long', color: '#9fc5ff', stripes: '#ffffff' }, bottom: { type: 'pants', color: '#9fc5ff' } },
  mere: { age: 'adult', gender: 'f', skin: '#c98d5e', hair: { style: 'bob', color: '#3b2314' }, accessory: 'glasses', top: { type: 'cardigan', color: '#d94f6a', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'skirt', color: '#1f2a52' }, shoes: '#3a2a20' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#d9a878', hair: { style: 'short', color: '#5d3a1a' }, hat: 'cap', hatColor: '#2e9e4f', beard: true, top: { type: 'tee', color: '#2e9e4f', plaid: '#0f4d26' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
};
const SKL = Object.values(SKINS), HAIRS = ['short', 'curly', 'ponytail', 'bob', 'buzz', 'puffs', 'side_part', 'long', 'locs', 'braids'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#bdbdbd'];
const TOPS = ['#ff6b6b', '#3dc9a5', '#ffd23f', '#5b6ee1', '#ff9ab8', '#22b07d', '#ff7a1a', '#7fd3ff'];
function extra(i, age, o = {}) { const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1; const st = HAIRS[Math.floor(r(1) * HAIRS.length)];
  return { age, gender: ['ponytail', 'bob', 'puffs', 'long', 'braids'].includes(st) ? 'f' : 'm', skin: SKL[Math.floor(r(2) * SKL.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: age === 'adult' && r(9) < 0.35, accessory: age === 'adult' && r(10) < 0.4 ? 'glasses' : 'none',
    top: { type: age === 'adult' ? (r(4) < 0.5 ? 'cardigan' : 'blazer') : (r(4) < 0.4 ? 'hoodie' : 'tee'), color: TOPS[Math.floor(r(5) * TOPS.length)], shirt: '#ffffff', tie: false }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff', ...o }; }
// a classroom row: kids sitting behind desks
const classRow = (u, y, xs, k, seed, expr = 'neutral', pose) => xs.map((x, i) => ch(extra(seed + i, 'kid'), { x, y, scale: k, t: u + i, expr: typeof expr === 'function' ? expr(i) : expr, pose: pose || 'idle', shadow: false }) + D.desk(x, y - 70 * k / 1.5, 0.62 * k / 1.5)).join('');
const copies = (x, y, n = 6) => [...Array(n)].map((_, i) => R(x - 90 + (i % 2) * 6, y - i * 14, 180, 14, '#ffffff', { r: 2, sw: 3 })).join('');
const note = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k}) rotate(-8)`, R(-80, -60, 160, 120, '#fff6c8', { r: 6, sw: 5 }) + Pa('M0,30C-40,4 -26,-30 0,-12C26,-30 40,4 0,30Z', '#ff6b9a', { sw: 4 }));
const dico = (x, y, k = 1, open = 0) => G(`translate(${x},${y}) scale(${k})`, R(-160, -220, 320, 440, '#c0392b', { r: 18, sw: 7 }) + R(-130, -190, 260, 70, '#ffd23f', { r: 8, sw: 4 }) + Tx(0, -140, 'DICO', 56, '#c0392b') + R(140, -210, 26, 420, '#f4efe6', { r: 4, sw: 4 }));
const calendar = (x, y, k, top, big, col = '#ff6b6b') => G(`translate(${x},${y}) scale(${k})`, R(-130, -150, 260, 300, '#ffffff', { r: 16, sw: 6 }) + R(-130, -150, 260, 80, col, { r: 16, sw: 6 }) + Tx(0, -95, top, 44, '#ffffff') + Tx(0, 60, big, 130, INK));
const alarm = (x, y, k, t, ring) => G(`translate(${x + (ring ? sin(t * 70) * 6 : 0)},${y}) scale(${k}) rotate(${ring ? sin(t * 50) * 6 : 0})`, Ci(-70, -120, 40, '#ffd23f', { sw: 6 }) + Ci(70, -120, 40, '#ffd23f', { sw: 6 }) + Ci(0, 0, 130, '#ff6b6b', { sw: 7 }) + Ci(0, 0, 100, '#ffffff', { sw: 4 }) + Tx(0, 26, '7:00', 70, INK) + Li('M-80,120L-110,170M80,120L110,170', INK, 10));
const keys = (x, y, k) => G(`translate(${x},${y}) scale(${k})`, Ci(0, 0, 22, 'none', { sw: 6 }) + Li('M0,22V90M0,60h18M0,80h14', '#ffd23f', 8) + Li('M10,20L60,80M50,70h14', '#c8ccd6', 7));
const bulletin = (k = 0.25) => S.paper(0, -30, k, [['BULLETIN', 50, INK, -120], ['2e trimestre', 34, '#6b5f7a', -60], ['Maths .... 12', 34, INK, 10], ['Français .. 14', 34, INK, 70]]);
const examHall = (u) => { let s = D.classe(u).replace('2 + 2 = 4', 'BAC').replace('Bonjour !', 'Silence'); for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) s += D.desk(140 + c * 270, 1180 + r * 180, 0.55 + r * 0.08); return s; };
const profRoom = (u) => { let s = D.classe(u).replace('2 + 2 = 4', 'SALLE DES PROFS').replace('Bonjour !', 'Café ☕'.replace(' ☕', '')); s += R(820, 900, 200, 260, '#9aa3b5', { r: 10 }) + R(850, 940, 140, 60, '#2b2f3a', { r: 6, sw: 3 }); return s; };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · mother at the board with a ruler, Nino hiding behind his notebook
  { at: 'Pourquoi', cam: { from: [540, 960, 1.0], to: [480, 980, 1.12] }, draw(u) {
    let s = D.classe(u).replace('2 + 2 = 4', 'Leçon 1').replace('Bonjour !', 'Mme Martin');
    s += ch(A.mere, { x: 760, y: 1200, scale: 1.9, t: u, expr: 'serious', pose: 'point', flip: true, holdR: R(-6, -120, 12, 140, '#d8b27a', { r: 4, sw: 3 }) });
    s += classRow(u, 1250, [140, 340], 1.4, 10, 'neutral');
    s += ch(A.k, { x: 470, y: 1460, scale: 2.0, t: u, expr: 'worried', pose: 'hold', holdR: G('scale(0.5)', R(-110, -140, 220, 180, '#3d8bff', { r: 10, sw: 6 })) }) + D.desk(470, 1360, 0.85);
    return s; } },
  // 2 · « À la maternelle, tu crois que toutes les mamans corrigent des copies au petit déjeuner »
  { at: 'À la maternelle', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.mere, { x: 720, y: 1260, scale: 1.9, t: u, expr: 'serious', pose: 'sit' }) + ch(A.petit, { x: 330, y: 1270, scale: 2.0, t: u, expr: 'happy', pose: 'sit' });
    s += D.kitchenTable() + S.plate(330, 1300, 0.9, false) + El(330, 1270, 60, 24, '#ffd27a', { sw: 3 }) + copies(720, 1300, 7);
    for (let i = 0; i < 3; i++) if (u > sh.w('corrigent') + i * 0.3) s += Li(`M${640 + i * 50},${1180}l30,30m0,-30l-30,30`, '#e53935', 7);
    return s; } },
  // 3 · « À 6 ans, tu fais tes devoirs de vacances en juillet. Le premier juillet. »
  { at: 'À 6 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.08] }, draw(u, sh) {
    let s = D.chambre(u);
    s += R(560, 560, 420, 120, '#ffd27a', { stroke: false }) + R(560, 500, 420, 70, '#4fb3e8', { stroke: false });
    s += ch(A.k, { x: 420, y: 1330, scale: 2.0, t: u, expr: 'sad', pose: 'sit' }) + D.desk(420, 1240, 0.9) + S.paper(420, 1190, 0.22, [['DEVOIRS', 60, INK]]);
    s += PopAt(u, sh.w('Le premier juillet'), 820, 900, calendar(0, 0, 0.9, 'JUILLET', '1er'));
    return s; } },
  // 4 · « À sept heures du matin »  ringing alarm clock
  { at: 'À sept heures', cam: { from: [540, 900, 1.15], to: [540, 900, 1.2] }, draw(u) {
    let s = D.chambre(u) + dim(0.15);
    s += alarm(540, 850, 1.6, u, true) + Tx(300, 520, 'DRIIING', 70, '#ff6b6b', { stroke: INK, sw: 8 });
    return s; } },
  // 5 · « À 8 ans, ton cadeau d'anniversaire, c'est un dictionnaire »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.fete(u);
    s += ch(A.mere, { x: 820, y: 1300, scale: 1.9, t: u, expr: 'joy', pose: 'present', flip: true }) + ch(A.k, { x: 330, y: 1330, scale: 2.0, t: u, expr: u > sh.w('dictionnaire') ? 'shocked' : 'joy', pose: 'present', partyHat: true });
    const open = u > sh.w('dictionnaire') - 0.4;
    s += open ? G(`translate(560,1080) scale(${pop(u, sh.w('dictionnaire') - 0.4) * 0.55})`, dico(0, 0, 1)) : R(470, 1000, 180, 160, '#ff6b6b', { r: 10, sw: 5 }) + R(550, 1000, 20, 160, '#ffd23f', { stroke: false });
    return s; } },
  // 6 · « Avec un marque-page sur le mot gratitude »
  { at: 'Avec un marque-page', cam: { from: [540, 960, 1.0], to: [540, 900, 1.12] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    s += R(90, 380, 900, 1100, '#fffaf0', { r: 20, sw: 7 }) + Li('M540,380V1480', INK, 5);
    for (let i = 0; i < 12; i++) s += Li(`M150,${470 + i * 80}H${470 - (i % 3) * 40}M610,${470 + i * 80}H${930 - (i % 4) * 30}`, '#c9c2b4', 8);
    s += R(760, 250, 60, 360, '#ff6b6b', { stroke: INK, sw: 5 }) + PopAt(u, sh.w('gratitude') - 0.1, 770, 900, R(-200, -60, 400, 110, '#ffd23f', { r: 12, sw: 5 }) + Tx(0, 18, 'GRATITUDE', 60, INK));
    return s; } },
  // 7 · « À 9 ans, tes copains ne viennent jamais goûter chez toi »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.k, { x: 540, y: 1260, scale: 1.9, t: u, expr: 'sad', pose: 'sit' });
    s += D.kitchenTable() + S.plate(300, 1300, 1.0, false) + S.plate(780, 1300, 1.0, false) + R(470, 1230, 140, 60, '#a0703f', { r: 8, sw: 4 }) + S.cake(540, 1300, 0.35, false, u);
    for (const x of [200, 880]) s += R(x - 70, 1080, 140, 30, '#a0703f', { r: 6, sw: 4 }) + Li(`M${x - 60},1100V980M${x + 60},1100V980`, INK, 8);
    return s; } },
  // 8 · « Ils ont peur d'une dictée surprise »  friends flee, mother holds DICTÉE
  { at: 'Ils ont peur', cam: { from: [540, 960, 1.0], to: [560, 960, 1.04] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#5b6ee1' });
    s += ch(A.mere, { x: 240, y: 1320, scale: 1.95, t: u, expr: 'happy', pose: 'hold_up' }) + PopAt(u, 0.1, 240, 700, S.paper(0, 0, 0.6, [['DICTÉE', 70, '#c0392b', -40], ['SURPRISE', 46, INK, 40]]));
    for (let i = 0; i < 3; i++) { const run = clamp((u - sh.w('dictée') + 0.3) / 1.2); s += ch(extra(40 + i, 'kid'), { x: 600 + i * 150 + run * 700, y: 1320 + i * 20, scale: 1.7, t: u * 1.5 + i, expr: 'scared', pose: 'run', flip: false }); }
    s += Li('M560,1100h-120M560,1180h-160M560,1260h-120', '#ffffff', 8, ' opacity="0.9"');
    return s; } },
  // 9 · « À 11 ans, le jour de la rentrée, la prof de français fait l'appel »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u) {
    let s = D.classe(u).replace('2 + 2 = 4', 'RENTRÉE').replace('Bonjour !', 'Français');
    s += R(860, 520, 200, 560, '#a0703f', { r: 6, sw: 6 }) + Ci(890, 800, 12, '#ffd23f', { sw: 3 });
    s += classRow(u, 1230, [120, 320, 520, 720], 1.35, 60, 'neutral') + classRow(u, 1430, [160, 440, 720], 1.55, 70, 'neutral');
    s += ch(A.t, { x: 300, y: 1450, scale: 1.65, t: u, expr: 'happy', shadow: false }) + D.desk(300, 1380, 0.7);
    return s; } },
  // 10 · « C'est ta mère. »  the door opens, crash zoom
  { at: 'C\'est ta mère', cam: { from: [760, 900, 1.0], to: [760, 800, 1.9], ease: 'crash' }, draw(u) {
    let s = D.classe(u).replace('2 + 2 = 4', 'RENTRÉE').replace('Bonjour !', 'Français');
    s += R(660, 520, 200, 560, '#4a3570', { r: 6, sw: 6 }) + ch(A.mere, { x: 760, y: 1090, scale: 1.75, t: u, expr: 'smug', pose: 'idle' }) + Pa('M860,520L960,560V1120L860,1080Z', '#a0703f', { sw: 6 });
    s += classRow(u, 1430, [160, 440, 720], 1.55, 70, 'shocked');
    return s; } },
  // 11 · « Tu lèves la main et tu dis : présent, maman. »
  { at: 'Tu lèves la main', cam: { from: [380, 900, 1.35], to: [380, 880, 1.45] }, draw(u, sh) {
    let s = D.classe(u).replace('2 + 2 = 4', 'RENTRÉE').replace('Bonjour !', 'Français');
    s += classRow(u, 1230, [120, 620, 820], 1.35, 60);
    s += ch(A.t, { x: 380, y: 1300, scale: 1.8, t: u, expr: 'happy', pose: 'wave', shadow: false }) + D.desk(380, 1220, 0.78);
    s += PopAt(u, sh.w('présent maman'), 470, 620, S.speech(0, 0, 'Présent, maman !', 0.8, { size: 56, tail: -60 }));
    return s; } },
  // 12 · « Toute la classe explose de rire. Pendant quatre ans. »
  { at: 'Toute la classe', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.0], shake: 8 }, draw(u, sh) {
    let s = D.classe(u).replace('2 + 2 = 4', 'RENTRÉE').replace('Bonjour !', 'Français');
    s += classRow(u, 1230, [120, 320, 520, 720, 920], 1.35, 60, 'laugh', 'cheer') + classRow(u, 1430, [160, 720, 960], 1.55, 70, 'laugh', 'point');
    s += ch(A.t, { x: 440, y: 1450, scale: 1.65, t: u, expr: 'cry', shadow: false }) + D.desk(440, 1380, 0.7);
    for (const [x, y] of [[200, 820], [840, 760], [520, 700]]) s += Tx(x, y - (u * 40) % 60, 'HA HA', 58, '#ffffff', { stroke: INK, sw: 8 });
    s += PopAt(u, sh.w('Pendant quatre ans'), 540, 560, calendar(0, 0, 0.9, 'PENDANT', '4 ANS', '#7b3fe4'));
    return s; } },
  // 13 · « À 12 ans, tu dois l'appeler madame… Même quand tu as oublié tes clés. »
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 940, 1.05], to: [540, 920, 1.12] }, draw(u, sh) {
    let s = D.couloir(u).replace('>SDB<', '>CDI<');
    s += ch(A.t, { x: 330, y: 1330, scale: 2.0, t: u, expr: 'worried', pose: 'idle', talk: u > sh.w('Même quand') });
    s += ch(A.mere, { x: 740, y: 1320, scale: 1.95, t: u, expr: 'serious', pose: u > sh.w('tes clés') ? 'hold_up' : 'cross', flip: true, holdR: u > sh.w('tes clés') ? keys(0, 0, 0.5) : undefined });
    s += PopAt(u, sh.w('madame'), 400, 640, S.speech(0, 0, 'Madame…', 0.9, { size: 60 }));
    s += PopAt(u, sh.w('tes clés') - 0.2, 420, 800, S.speech(0, 0, '…mes clés ?', 0.8, { size: 56 }));
    return s; } },
  // 14 · « À 13 ans, tu as un mot doux dans ta trousse »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.1] }, draw(u) {
    let s = R(-300, -300, 1680, 2600, '#e0a840', { stroke: false }) + R(-300, 1500, 1680, 900, '#c98b30', { stroke: false });
    s += R(180, 860, 720, 330, '#3d8bff', { r: 60, sw: 7 }) + Li('M200,960H880', INK, 5) + R(480, 940, 120, 40, '#ffd23f', { r: 8, sw: 4 });
    s += G(`translate(0,${-pop(u, 0.3) * 120})`, note(560, 960, 1.4)) + S.sparkles(560, 840, u, 5, 180, '#ffffff');
    return s; } },
  // 15 · « Il est confisqué. Par ta mère. »
  { at: 'Il est confisqué', cam: { from: [600, 900, 1.25], to: [600, 880, 1.35] }, draw(u, sh) {
    let s = D.classe(u);
    s += ch(A.t, { x: 330, y: 1330, scale: 2.0, t: u, expr: 'shocked', pose: 'hands_face' }) + D.desk(330, 1250, 0.9);
    const take = u > sh.w('Par ta mère') - 0.3;
    s += ch(A.mere, { x: 780, y: 1320, scale: 1.95, t: u, expr: 'smug', pose: take ? 'hold_up' : 'reach', flip: true, holdR: take ? note(0, 0, 0.35) : undefined });
    if (!take) s += note(500, 1180, 0.55);
    return s; } },
  // 16 · « Et lu à voix haute. Au dîner. »
  { at: 'Et lu à voix haute', cam: { from: [540, 1000, 1.08], to: [540, 980, 1.15] }, draw(u, sh) {
    let s = D.cuisine(u);
    s += ch(A.mere, { x: 260, y: 1260, scale: 1.85, t: u, expr: 'joy', pose: 'hold_up', talk: true, holdR: note(0, 0, 0.35) }) + ch(A.pere, { x: 820, y: 1260, scale: 1.85, t: u, expr: 'laugh', pose: 'sit' });
    s += ch(A.t, { x: 540, y: 1240, scale: 1.9, t: u, expr: 'cry', pose: 'sit' }) + El(540, AN(A.t, 540, 1240, 1.9).head[1] + 30, 80, 60, '#ff3b3b', { stroke: false, op: 0.25 });
    s += D.kitchenTable() + S.plate(300, 1300, 1.0) + S.plate(560, 1290, 1.0) + S.plate(800, 1300, 1.0) + S.candle(680, 1320, 0.7, u);
    s += PopAt(u, sh.w('Au dîner'), 760, 620, Tx(0, 0, 'OUUUH !', 80, '#ff9ab8', { stroke: INK, sw: 9 }));
    return s; } },
  // 17 · « À 14 ans, le conseil de classe ne s'arrête jamais. Il continue dans la voiture, »
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u) {
    let s = D.carInside(u);
    s += CH(A.t, { x: 600, y: 1320, scale: 2.1, t: u, expr: 'sleepy' }) + CH(A.mere, { x: 250, y: 1640, scale: 2.0, t: u, view: 'back' });
    s += D.dashboard() + G('translate(300,1050) rotate(-10)', bulletin(0.35));
    s += S.speech(320, 620, 'Et ton 12 en maths ?', 0.75, { size: 50, tail: -60 });
    return s; } },
  // 18 · « puis à table, »
  { at: 'puis à table', cam: { from: [540, 1000, 1.2], to: [540, 1000, 1.25] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0.1"');
    s += ch(A.mere, { x: 300, y: 1260, scale: 1.85, t: u, expr: 'serious', pose: 'hold_up', talk: true, holdR: bulletin(0.3) }) + ch(A.t, { x: 720, y: 1250, scale: 1.9, t: u, expr: 'sleepy', pose: 'sit' });
    s += D.kitchenTable() + S.plate(720, 1300, 1.0);
    return s; } },
  // 19 · « puis dans ta chambre. »
  { at: 'puis dans ta chambre', cam: { from: [540, 960, 1.15], to: [540, 960, 1.2] }, draw(u) {
    let s = D.chambre(u, { night: true, dark: 0.35 });
    s += ch(A.mere, { x: 820, y: 1300, scale: 1.9, t: u, expr: 'serious', pose: 'hold_up', talk: true, holdR: bulletin(0.3) });
    s += ch(A.tPj, { x: 300, y: 1330, scale: 2.0, t: u, expr: 'sleepy', pose: 'hands_face' });
    s += Tx(300, 640, 'Zzz…', 70, '#9fd3ff', { stroke: INK, sw: 7 });
    return s; } },
  // 20 · « À 15 ans, les autres profs te disent : ta mère m'a parlé de toi. »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.couloir(u).replace('>SDB<', '>PROFS<');
    for (let i = 0; i < 3; i++) s += ch(extra(80 + i, 'adult'), { x: 560 + i * 200, y: 1320 - i * 20, scale: 1.8, t: u + i, expr: 'smug', pose: 'point', flip: true, talk: i === 0 && u > sh.w('ta mère') });
    s += ch(A.t, { x: 220, y: 1340, scale: 2.0, t: u, expr: 'worried', pose: 'idle' });
    s += PopAt(u, sh.w('ta mère'), 700, 600, S.speech(0, 0, 'Ta mère m\'a parlé de toi…', 0.72, { size: 50, tail: 60 }));
    return s; } },
  // 21 · « Et ce n'est jamais pour un compliment. »
  { at: 'Et ce n\'est jamais', cam: { from: [260, 880, 1.6], to: [260, 870, 1.7] }, draw(u) {
    let s = D.couloir(u).replace('>SDB<', '>PROFS<');
    s += ch(A.t, { x: 260, y: 1340, scale: 2.0, t: u, expr: 'sad', pose: 'idle' }) + S.tear(330, 1010 + (u * 140) % 90, 1.2);
    return s; } },
  // 22 · « À 16 ans, tu as dix-neuf en français. »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 920, 1.1] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#7b3fe4', { stroke: false });
    s += S.sparkles(540, 900, u, 10, 420, '#ffd23f');
    s += G(`translate(540,920) scale(${0.8 + 0.2 * pop(u, 0.1)}) rotate(-4)`, S.paper(0, 0, 2.0, [['Français', 46, INK, -130], ['Rédaction', 34, '#6b5f7a', -80]], { draw: '' }) + PopAt(u, sh.w('dix-neuf') - 0.2, 0, 140, Tx(0, 0, '19/20', 210, '#e53935', { font: 'LG' })));
    return s; } },
  // 23 · « Personne ne te croit. Tout le collège pense que c'est elle qui a corrigé. »
  { at: 'Personne ne te croit', cam: { from: [540, 960, 1.0], to: [560, 940, 1.06] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>COLLÈGE<');
    for (let i = 0; i < 5; i++) s += ch(extra(100 + i, 'teen'), { x: [100, 250, 400, 850, 1000][i], y: [1250, 1330, 1260, 1260, 1330][i], scale: 1.6, t: u + i, expr: 'smug', pose: i % 2 ? 'point' : 'idle', flip: i > 2 });
    s += ch(A.t, { x: 560, y: 1360, scale: 2.0, t: u, expr: 'worried', pose: 'hold', holdR: S.paper(0, -30, 0.25, [['19', 120, '#e53935', 20]]) });
    s += ch(A.mere, { x: 820, y: 1040, scale: 1.3, t: u, expr: 'neutral', pose: 'idle' });
    if (u > sh.w('pense que')) s += PopAt(u, sh.w('pense que'), 820, 700, Pa('M0,80L-50,10H-20V-60H20V10H50Z', '#ffd23f', { sw: 6 }));
    return s; } },
  // 24 · « Puis arrive le jour du bac de français. Tu entres dans la salle. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = examHall(u);
    const walk = clamp((u - sh.w('Tu entres')) / 1.0);
    s += ch(A.t, { x: 1020 - walk * 300, y: 1430, scale: 1.8, t: u * 1.4, expr: 'worried', pose: walk > 0 && walk < 1 ? 'run' : 'idle', flip: true });
    return s; } },
  // 25 · « Tu es seul. Et cette fois, elle n'est pas là. »
  { at: 'Tu es seul', cam: { from: [540, 1000, 1.15], to: [540, 1000, 1.2] }, draw(u, sh) {
    let s = examHall(u) + dim(0.45);
    s += S.spotlight(540, -300, 1440, 220, 0.4) + ch(A.t, { x: 540, y: 1440, scale: 1.8, t: u, expr: 'serious', pose: 'sit', shadow: false }) + D.desk(540, 1360, 0.8);
    if (u > sh.w('elle n\'est pas là')) s += G(`translate(860,760) scale(${pop(u, sh.w('elle n\'est pas là'))})`, Ci(0, 0, 90, '#ffffff', { sw: 6 }) + Tx(0, 30, '?', 100, '#9aa3b5'));
    return s; } },
  // 26 · « Tu écris pendant quatre heures. »  fast clock + growing pile of sheets
  { at: 'Tu écris', cam: { from: [540, 1000, 1.25], to: [540, 1000, 1.3] }, draw(u) {
    let s = examHall(u) + dim(0.35);
    s += S.clockFace(540, 420, 120, u, 6) + Tx(540, 610, '4 H', 70, '#ffd23f', { stroke: INK, sw: 7 });
    s += ch(A.t, { x: 480, y: 1440, scale: 1.8, t: u * 3, expr: 'serious', pose: 'sit', shadow: false }) + D.desk(540, 1360, 0.8) + copies(640, 1300, 3 + Math.floor(u * 4));
    return s; } },
  // 27 · « Le jour des résultats, tu l'appelles. Tu as dix-huit. »
  { at: 'Le jour des résultats', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = D.phoneUI(u);
    s += R(140, 200, 800, 150, '#7b3fe4', { r: 60, stroke: false }) + Tx(540, 300, 'RÉSULTATS BAC', 56, '#ffffff');
    s += PopAt(u, 0.2, 540, 700, R(-330, -150, 660, 300, '#ffffff', { r: 40, sw: 5 }) + Tx(0, -40, 'Français (écrit)', 46, INK) + Tx(0, 90, '18/20', 150, '#22b07d', { font: 'LG' }));
    s += PopAt(u, sh.w('tu l\'appelles'), 540, 1250, R(-300, -110, 600, 220, '#22b07d', { r: 110, sw: 5 }) + Tx(0, 25, 'Appel : Maman', 56, '#ffffff'));
    return s; } },
  // 28 · « Au bout du fil, il y a un long silence. »  split screen
  { at: 'Au bout du fil', cam: { from: [540, 960, 1.0], to: [540, 960, 1.02] }, draw(u) {
    const left = D.chambre(u) + ch(A.t, { x: 300, y: 1330, scale: 1.9, t: u, expr: 'serious', pose: 'phone', holdR: G('scale(0.4)', S.phone({})) });
    const right = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + ch(A.mere, { x: 780, y: 1330, scale: 1.9, t: u, expr: 'shocked', pose: 'phone', flip: true, holdR: G('scale(0.4)', S.phone({})) });
    return `<clipPath id="L"><path d="M-300,-300H720L360,2300H-300Z"/></clipPath><clipPath id="Rr"><path d="M720,-300H1380V2300H360Z"/></clipPath><g clip-path="url(#L)">${left}</g><g clip-path="url(#Rr)">${right}</g>` + Li('M720,-300L360,2300', INK, 24) + Li('M720,-300L360,2300', '#ffffff', 12) + Tx(540, 600, '. . .', 120, '#ffffff', { stroke: INK, sw: 10 }); } },
  // 29 · « Puis tu l'entends pleurer. »
  { at: 'Puis tu l\'entends', cam: { from: [540, 720, 1.85], to: [540, 720, 1.95] }, draw(u) {
    return D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + ch(A.mere, { x: 540, y: 1300, scale: 1.9, t: u, expr: 'cry', pose: 'hold', holdR: G('scale(0.4)', S.phone({})) }); } },
  // 30 · « Elle te dit : je l'ai toujours su, mais j'avais peur que tu croies que c'était grâce à moi. »
  { at: 'Elle te dit', cam: { from: [540, 760, 1.7], to: [540, 760, 1.85] }, draw(u) {
    let s = D.chambre(u) + ch(A.t, { x: 540, y: 1330, scale: 2.0, t: u, expr: 'love', pose: 'hold', holdR: G('scale(0.4)', S.phone({})) });
    for (let i = 0; i < 6; i++) { const a = (u * 0.4 + i / 6) % 1; s += S.realHeart(420 + i * 50, 780 - a * 300, 0.8, 1 - a); }
    return s; } },
  // 31 · « Le lendemain, dans la salle des profs, elle a accroché ta copie au mur. »
  { at: 'Le lendemain', trans: 'white', cam: { from: [540, 900, 1.0], to: [540, 840, 1.1] }, draw(u, sh) {
    let s = profRoom(u);
    s += R(400, 700, 280, 340, '#d8b27a', { r: 6, sw: 6 }) + G('translate(540,870)', S.paper(0, 0, 0.6, [['BAC', 50, INK, -90], ['18/20', 90, '#22b07d', 40]])) + S.sparkles(540, 870, u, 6, 200);
    for (let i = 0; i < 4; i++) s += ch(extra(80 + i, 'adult'), { x: [120, 300, 780, 960][i], y: 1360, scale: 1.75, t: u + i, expr: 'joy', pose: 'cheer', flip: i > 1 });
    s += ch(A.mere, { x: 540, y: 1380, scale: 1.85, t: u, expr: 'love', pose: 'present' });
    return s; } },
  // 32 · « Et pour la première fois de ta vie, tu l'appelles maman devant tout le monde. Et personne ne rigole. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 960, 1.05], to: [540, 900, 1.18] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>COLLÈGE<');
    for (let i = 0; i < 6; i++) s += ch(extra(100 + i, 'teen'), { x: [90, 230, 370, 710, 850, 990][i], y: 1260 + (i % 2) * 40, scale: 1.55, t: u + i, expr: u > sh.w('personne ne rigole') ? 'love' : 'happy', pose: u > sh.w('personne ne rigole') ? 'cheer' : 'idle', flip: i > 2 });
    const run = clamp(u / 1.5);
    s += ch(A.t, { x: 300 + run * 160, y: 1370, scale: 2.0, t: u, expr: 'joy', pose: run < 1 ? 'run' : 'hug' }) + ch(A.mere, { x: 640, y: 1370, scale: 1.95, t: u, expr: 'love', pose: 'hug', flip: true });
    s += S.confetti(u, 50);
    for (let i = 0; i < 8; i++) { const a = (u * 0.35 + i / 8) % 1; s += S.realHeart(200 + i * 95, 1000 - a * 600, 0.9, Math.min(1, (1 - a) * 2)); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'alarm', at: 0.05, gain: -36 },
    { shot: 2, name: 'pop', at: 'corrigent', gain: -30 },
    { shot: 3, name: 'waves', at: 0, gain: -36 }, { shot: 3, name: 'pop', at: 'Le premier juillet', gain: -26 },
    { shot: 4, name: 'alarm', at: 0, gain: -28 },
    { shot: 5, name: 'boom', at: 'dictionnaire', gain: -28 }, { shot: 6, name: 'pop', at: 'gratitude', gain: -26 },
    { shot: 8, name: 'whoosh', at: 'dictée', gain: -26 }, { shot: 8, name: 'steps', at: 'dictée', gain: -30 },
    { shot: 9, name: 'creak', at: 0.3, gain: -32 }, { shot: 10, name: 'boom', at: 0.05, gain: -24 },
    { shot: 11, name: 'pop', at: 'présent maman', gain: -26 }, { shot: 12, name: 'cheer', at: 0, gain: -28 }, { shot: 12, name: 'pop', at: 'Pendant quatre ans', gain: -26 },
    { shot: 13, name: 'pop', at: 'madame', gain: -28 },
    { shot: 14, name: 'sparkle', at: 0.2, gain: -30 }, { shot: 15, name: 'whoosh', at: 'Par ta mère', gain: -28 }, { shot: 16, name: 'pop', at: 'Au dîner', gain: -26 },
    { shot: 17, name: 'whoosh', at: 0, gain: -28 }, { shot: 18, name: 'whoosh', at: 0, gain: -28 }, { shot: 19, name: 'whoosh', at: 0, gain: -28 },
    { shot: 22, name: 'sparkle', at: 'dix-neuf', gain: -26 },
    { shot: 25, name: 'hum', at: 0, gain: -40 }, { shot: 26, name: 'knock', at: 0.2, gain: -34 },
    { shot: 27, name: 'ding', at: 0.2, gain: -28 }, { shot: 27, name: 'ding', at: 'tu l\'appelles', gain: -30 },
    { shot: 30, name: 'pad', at: 0, gain: -36 },
    { shot: 31, name: 'cheer', at: 0.2, gain: -28 }, { shot: 32, name: 'cheer', at: 'personne ne rigole', gain: -30 }, { shot: 32, name: 'sparkle', at: 0.5, gain: -32 },
  ],
};
