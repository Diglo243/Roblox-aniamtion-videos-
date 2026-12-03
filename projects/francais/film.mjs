// « Pourquoi c'est horrible de naître Français » — 30 shots, 2D reference style, ~88 s.
// Country rule (CLAUDE.md): intro family in French flag t-shirts + blue shorts, varied French skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/francais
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
const FR = ['#0055a4', '#ffffff', '#ef4135'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56, fg = '#ffffff') => R(-230, -54, 460, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, fg, { stroke: INK, sw: 6 });

// ------------------------------------------------------------------ cast (varied French skin tones, assets/formats/pays/pays.json)
const SK = ['#fde3d1', '#f2c09c', '#d9a878', '#b0703f', '#8a5232', '#5e3620'];
const FLAGTEE = { type: 'tee', color: '#0055a4', flag: 'fr' }, FLAGSHORT = { type: 'shorts', color: '#0055a4' };
const hero = (age, top, bottom) => ({ age, gender: 'm', skin: '#c98d5e', hair: { style: 'curly', color: '#3b2314' }, top, bottom: bottom || { type: 'pants', color: '#1f2a52' }, shoes: '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#bfe6ff', emblem: 'star', emblemColor: '#ef4135' }, { type: 'pants', color: '#bfe6ff' }),
  p3: hero('baby', { type: 'tee', color: '#ef4135', emblem: 'star', emblemColor: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#0055a4', emblem: 'star', emblemColor: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  t: hero('teen', { type: 'hoodie', color: '#0055a4' }),
  t18: hero('teen', { type: 'tee', color: '#ef4135', emblem: 'star', emblemColor: '#ffffff' }),
  pere: { age: 'adult', gender: 'm', skin: '#f2c09c', hair: { style: 'short', color: '#5d3a1a' }, beard: true, top: { type: 'shirt', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#3e2723' },
  pereF: { age: 'adult', gender: 'm', skin: '#f2c09c', hair: { style: 'short', color: '#5d3a1a' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  mere: { age: 'adult', gender: 'f', skin: '#8a5232', hair: { style: 'braids', color: '#1b1210' }, top: { type: 'cardigan', color: '#ef4135', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'pants', color: '#1f2a52' }, shoes: '#1b1b1b' },
  mereF: { age: 'adult', gender: 'f', skin: '#8a5232', hair: { style: 'braids', color: '#1b1210' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  oncle: { age: 'adult', gender: 'm', build: 'big', skin: '#d9a878', hair: { style: 'bald', color: '#5d3a1a' }, beard: true, accessory: 'glasses', top: { type: 'long', color: '#2e9e4f', stripes: '#ffffff' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  mamie: { age: 'old', gender: 'f', skin: '#fde3d1', hair: { style: 'bun', color: '#f0f0f0', tie: '#0055a4' }, accessory: 'glasses', top: { type: 'cardigan', color: '#9b6bf0', shirt: '#ffffff', trim: '#ffd23f' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#3a2a20' },
  prof: { age: 'adult', gender: 'f', skin: '#f2c09c', hair: { style: 'bob', color: '#121212' }, accessory: 'glasses', top: { type: 'cardigan', color: '#e0a526', shirt: '#ffffff', trim: '#7a5300' }, bottom: { type: 'skirt', color: '#3a4a6b' }, shoes: '#3a2a20' },
  nurse: { age: 'adult', gender: 'f', skin: '#b0703f', hair: { style: 'bun', color: '#1b1210' }, top: { type: 'shirt', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'bob', 'ponytail', 'long', 'side_part'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b'];
const COLS = ['#0055a4', '#ef4135', '#ffd23f', '#3dc9a5', '#ff9ab8', '#7b3fe4', '#e8590c', '#7fd3ff'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.35, accessory: r(10) < 0.2 ? 'glasses' : 'none',
    top: { type: r(4) < 0.4 ? 'hoodie' : 'tee', color: c }, bottom: { type: fem && r(6) < 0.4 ? 'skirt' : 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false }); k++; } return s; };

// ------------------------------------------------------------------ local props & decors
const camembert = (k = 1, t = 0, smell = true) => G(`scale(${k})`, El(0, 0, 90, 30, '#f4efe6', { sw: 5 }) + Pa('M-90,0V-30Q0,-60 90,-30V0', '#f8f3e3', { sw: 5 }) + Pa('M0,-45L90,-30V0L0,-6Z', '#ffe9a8', { sw: 4 }) + (smell ? [0, 1, 2].map(i => Li(`M${-50 + i * 50},-70q-20,-25 0,-50q20,-25 0,-50`, '#7fbf4d', 7, ` opacity="${(0.5 + 0.4 * Math.abs(sin(t * 3 + i))).toFixed(2)}"`)).join('') : ''));
const baguette = (len = 1, k = 1, rot = -30) => G(`rotate(${rot}) scale(${k})`, R(-160 * len, -24, 320 * len, 48, '#e0a840', { r: 24, sw: 5 }) + [...Array(Math.max(1, Math.round(4 * len)))].map((_, i) => Li(`M${-110 * len + i * 70},-14l30,26`, '#b5793f', 5)).join(''));
const bakery = (u) => { let s = R(-300, -300, 1680, 2600, '#f6e7d8', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  s += R(60, 260, 960, 840, '#0055a4', { r: 8, sw: 7 }) + R(100, 300, 880, 120, '#ffffff', { r: 8, sw: 5 }) + Tx(540, 385, 'BOULANGERIE', 74, '#0055a4', { font: 'LG' }) + R(110, 460, 420, 520, '#ffe7a8', { sw: 5 }) + R(570, 460, 380, 640, '#fff3d6', { sw: 5 }) + Ci(600, 780, 12, '#ffd23f', { sw: 3 });
  for (let i = 0; i < 5; i++) s += G(`translate(${200 + (i % 3) * 120},${560 + Math.floor(i / 3) * 140})`, baguette(0.6, 0.6, -20)); for (let i = 0; i < 4; i++) s += Pa(`M${170 + i * 90},900q40,-50 80,0z`, '#e0a840', { sw: 4 });
  for (let i = 0; i < 8; i++) s += Pa(`M${60 + i * 120},260l60,-70l60,70z`, i % 2 ? '#ffffff' : '#ef4135', { sw: 4 }); return s; };
const tray = (k = 1, spinach = true, fish = true, gratin = true) => G(`scale(${k})`, R(-260, -150, 520, 300, '#e9eef5', { r: 20, sw: 6 }) + (spinach ? El(-140, -50, 90, 56, '#3c7a2e', { sw: 5 }) : '') + (fish ? [0, 1, 2].map(i => R(40 + i * 60, -90, 44, 110, '#e8a83a', { r: 10, sw: 4 })).join('') : '') + (gratin ? R(-200, 30, 260, 100, '#f2c14e', { r: 14, sw: 5 }) + R(-200, 30, 70, 100, '#c9872e', { r: 14, stroke: false }) : '') + Ci(160, 80, 50, '#ffffff', { sw: 4 }));
const fork = (x, y, rot, k = 1) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-8, 0, 16, 160, '#c8ccd6', { r: 6, sw: 4 }) + [-16, -5, 6, 17].map(dx => R(dx - 3, -60, 7, 64, '#c8ccd6', { r: 3, sw: 2 })).join(''));
const gate = (u, closed = true) => { let s = D.cour(u); s += R(-300, 1000, 1680, 30, INK, { stroke: false }); for (let i = 0; i < 18; i++) s += R(-280 + i * 95, 760, 16, 460, '#4a5068', { r: 6, sw: 3 }); s += R(-300, 760, 1680, 24, '#4a5068', { sw: 4 }) + R(-300, 1180, 1680, 24, '#4a5068', { sw: 4 }); if (closed) s += Ci(540, 980, 40, '#9aa3b5', { sw: 5 }) + R(380, 820, 320, 110, '#ffffff', { r: 10, sw: 6 }) + Tx(540, 900, 'GRÈVE', 70, '#ef4135'); return s; };
const tableLong = (y = 1250, col = '#ffffff') => R(-200, y, 1480, 60, col, { r: 12 }) + R(-180, y + 50, 1440, 300, '#e9d8c4', { sw: 4 });
const dish = (x, y, k, kind) => { const plate = El(0, 0, 100, 28, '#ffffff', { sw: 4 }); const inner = { entree: El(0, -16, 60, 18, '#7fbf4d', { sw: 3 }) + Ci(-20, -20, 10, '#ef4135', { sw: 2 }), plat: El(0, -18, 70, 22, '#8d4a2a', { sw: 3 }) + El(30, -24, 24, 14, '#f2c14e', { sw: 2 }), fromage: Pa('M-60,-10L40,-40L60,-10Z', '#ffe08a', { sw: 4 }) + Ci(-10, -20, 6, '#e0c060', { stroke: false }) + camembert(0.4, 0, false), dessert: Pa('M-40,-10L-30,-60H30L40,-10Z', '#8d4a2a', { sw: 4 }) + El(0, -62, 34, 10, '#ffffff', { sw: 3 }) + Ci(0, -76, 8, '#ef4135', { sw: 2 }), cafe: R(-26, -50, 52, 46, '#ffffff', { r: 6, sw: 4 }) + El(0, -48, 22, 6, '#5a3218', { stroke: false }) + Pa('M26,-40q22,6 0,22', 'none', { sw: 4 }) }[kind]; return G(`translate(${x},${y}) scale(${k})`, plate + inner); };
const xmasTree = (x, y, k) => G(`translate(${x},${y}) scale(${k})`, Pa('M0,-420L-160,-120H-80L-200,60H200L80,-120H160Z', '#2e9e4f', { sw: 6 }) + R(-30, 60, 60, 70, '#8d5a34', { sw: 4 }) + `<path d="${S.starD(0, -430, 36, 16)}" fill="#ffd23f" stroke="${INK}" stroke-width="4"/>` + [[-60, -200, '#ef4135'], [50, -150, '#ffd23f'], [-100, -30, '#0055a4'], [90, 0, '#ef4135'], [0, -80, '#ffd23f']].map(([a, b, c]) => Ci(a, b, 16, c, { sw: 3 })).join(''));
const turkey = (k = 1, cold = 0) => G(`scale(${k})`, El(0, 30, 140, 34, '#ffffff', { sw: 5 }) + El(0, -10, 110, 70, '#c9872e', { sw: 5 }) + R(80, -40, 70, 26, '#ffffff', { r: 12, sw: 4 }) + R(-150, -40, 70, 26, '#ffffff', { r: 12, sw: 4 }) + (cold ? [0, 1, 2].map(i => Tx(-60 + i * 60, -90 - (i % 2) * 20, '❄', 40, '#bfe6ff', { font: 'sans-serif', stroke: INK, sw: 3 })).join('') : [0, 1, 2].map(i => Li(`M${-40 + i * 40},-80q-12,-20 0,-40`, '#ffffff', 5, ' opacity="0.7"')).join('')));
const volume = (n) => G('translate(820,520)', R(-150, -90, 300, 180, '#1d1a26', { r: 16, sw: 5 }) + Tx(-60, -30, 'VOL', 36, '#ffffff') + [...Array(10)].map((_, i) => R(-120 + i * 24, 60 - i * 10, 16, 20 + i * 10, i < n ? '#3dc9a5' : '#4a5068', { stroke: false })).join(''));
const busStop = (u) => R(-300, -300, 1680, 2600, '#d9dde6', { stroke: false }) + R(-300, 1100, 1680, 1300, '#a9a39a', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + R(600, 500, 400, 600, '#bfe6ff', { r: 10, sw: 6, op: 1 }) + R(600, 440, 400, 80, '#0055a4', { r: 10, sw: 6 }) + Tx(800, 495, 'BUS 42', 44, '#ffffff') + R(640, 600, 320, 150, '#1d1a26', { r: 10, sw: 4 }) + Tx(800, 660, 'RETARD', 40, '#ffd23f') + Tx(800, 720, '20 MIN', 50, '#ef4135');
const examHall = (u) => { let s = D.classe(u).replace('2 + 2 = 4', 'LE BONHEUR').replace('Bonjour !', 'EST-IL POSSIBLE ?'); for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) s += D.desk(140 + c * 270, 1180 + r * 180, 0.55 + r * 0.08); return s; };
const croissant = (k = 1, flat = false) => G(`scale(${k},${flat ? k * 0.45 : k})`, Pa('M-120,20Q-150,-30 -100,-50Q-60,-90 0,-90Q60,-90 100,-50Q150,-30 120,20Q60,0 0,10Q-60,0 -120,20Z', flat ? '#e8c27a' : '#e0a840', { sw: 6 }) + (flat ? '' : Li('M-60,-70q10,40 0,70M0,-88v80M60,-70q-10,40 0,70', '#b5793f', 5)));
const abroad = (u) => D.fete(u, { wall: '#dfe7f2', wall2: '#c9d6ea', banner: 'STUDENT PARTY', bannerColor: '#3d8bff' });
const breadSoft = (k = 1, t = 0) => G(`scale(${k},${k * (1 - 0.25 * Math.abs(sin(t * 3)))})`, R(-120, -110, 240, 200, '#f6e3c0', { r: 60, sw: 6 }) + R(-100, -80, 200, 150, '#fff6e0', { r: 40, sw: 3 }));
const slices = (k = 1) => G(`scale(${k})`, [0, 1, 2].map(i => R(-90 + i * 14, -90 + i * 14, 180, 180, '#ffd27a', { r: 10, sw: 4 })).join('') + Tx(30, 40, 'CHEESE', 30, '#e8590c'));

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in French flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#0055a4' }) + S.bunting(150, FR, u) + S.wallFlag(270, 330, 540, 'fr', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(8, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance, ton père fête ça avec un fromage qui sent fort. »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 980, 1.0], to: [560, 960, 1.06] }, draw(u, sh) {
    let s = D.maternite(u) + R(160, 1180, 360, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 340, y: 1200, scale: 1.4, t: u, expr: 'neutral' });
    const cheese = u > sh.w('un fromage') - 0.2;
    s += ch(A.pere, { x: 700, y: 1320, scale: 1.9, t: u, expr: 'joy', pose: cheese ? 'hold_up' : 'cheer', holdR: cheese ? camembert(0.6, u) : undefined });
    if (u > sh.w('sent fort') - 0.1) s += ch(A.nurse, { x: 960, y: 1300, scale: 1.75, t: u, expr: 'scared', pose: 'facepalm', flip: true });
    return s; } },
  // 3 · « Tu as trois heures. Tu as déjà un avis sur le camembert. »
  { at: 'Tu as trois heures', cam: { from: [340, 1040, 2.1], to: [340, 1040, 2.3] }, draw(u, sh) {
    let s = D.maternite(u) + R(160, 1180, 360, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 340, y: 1200, scale: 1.4, t: u, expr: u > sh.w('un avis') - 0.2 ? 'angry' : 'neutral' });
    s += PopAt(u, 0.1, 340, 880, tag('3 HEURES', '#0055a4', 54), 0.45) + (u > sh.w('camembert') - 0.2 ? G('translate(450,1040)', camembert(0.35, u)) : '');
    return s; } },
  // 4 · « À 3 ans, ta première mission : aller chercher la baguette. »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = bakery(u);
    s += ch(A.p3, { x: 420, y: 1380, scale: 2.2, t: u, expr: 'joy', pose: 'hold_up', holdR: u > sh.w('la baguette') - 0.2 ? baguette(1, 0.75, -70) : undefined });
    s += PopAt(u, sh.w('mission') - 0.1, 760, 1000, tag('MISSION', '#ef4135', 56), 0.7);
    return s; } },
  // 5 · « Tu en manges la moitié sur le chemin du retour. »
  { at: 'Tu en manges', cam: { from: [540, 1000, 1.05], to: [600, 980, 1.1] }, draw(u, sh) {
    let s = D.parc(u);
    const len = 1 - clamp(u / 2.0) * 0.5, x = 260 + clamp(u / 2.2) * 500;
    s += ch(A.p3, { x, y: 1420, scale: 2.1, t: u * 1.5, expr: 'love', pose: 'hold', holdR: baguette(len, 0.7, -15) });
    for (let i = 0; i < 6; i++) s += Ci(x - 80 - i * 70, 1430 + (i % 2) * 10, 6, '#e0a840', { stroke: false });
    s += PopAt(u, sh.w('la moitié') - 0.1, x + 60, 900, Tx(0, 0, '½', 120, '#ef4135', { stroke: INK, sw: 9 }));
    return s; } },
  // 6 · « Ta mère fait semblant de ne rien voir. »
  { at: 'Ta mère fait', cam: { from: [540, 980, 1.1], to: [540, 960, 1.15] }, draw(u) {
    let s = D.salon(u, { sofa: '#0055a4' });
    s += ch(A.mere, { x: 740, y: 1320, scale: 1.95, t: u, expr: 'smug', pose: 'cross', gaze: -1 }) + ch(A.p3, { x: 330, y: 1360, scale: 2.1, t: u, expr: 'smug', pose: 'hold', holdR: baguette(0.45, 0.7, -15) });
    s += Tx(900, 720, '♪', 90, '#7b3fe4', { font: 'sans-serif', stroke: INK, sw: 5 });
    return s; } },
  // 7 · « À 6 ans, à la cantine, c'est épinards le lundi, poisson pané le vendredi. »
  { at: 'À 6 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.classe(u).replace('2 + 2 = 4', 'CANTINE').replace('Bonjour !', 'Menu de la semaine');
    s += ch(A.k, { x: 300, y: 1380, scale: 1.9, t: u, expr: u > sh.w('épinards') && u < sh.w('poisson') ? 'sad' : 'happy' });
    s += G('translate(700,1200)', tray(0.95, u > sh.w('épinards') - 0.2, u > sh.w('poisson pané') - 0.2, false));
    s += PopAt(u, sh.w('le lundi') - 0.1, 600, 820, tag('LUNDI', '#3c7a2e', 52), 0.65) + PopAt(u, sh.w('le vendredi') - 0.1, 860, 900, tag('VENDREDI', '#e8a83a', 48), 0.65);
    return s; } },
  // 8 · « Et tu te bats pour la croûte du gratin. »
  { at: 'Et tu te bats', cam: { from: [540, 1060, 1.5], to: [540, 1060, 1.6], shake: 4 }, draw(u) {
    let s = D.classe(u).replace('2 + 2 = 4', 'CANTINE').replace('Bonjour !', 'Menu de la semaine') + dim(0.2);
    s += G('translate(540,1150) scale(1.2)', tray(1, false, false, true));
    s += fork(420 + sin(u * 20) * 10, 1060, -150, 1.1) + fork(660 - sin(u * 20) * 10, 1060, 150, 1.1) + S.sparkles(470, 1150, u * 3, 4, 60, '#ffffff');
    return s; } },
  // 9 · « À 8 ans, tu découvres la grève. Ton école est fermée. »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = gate(u, true);
    s += ch(A.k, { x: 540, y: 1420, scale: 2.0, t: u, expr: u > sh.w('Ton école') - 0.1 ? 'joy' : 'shocked', pose: u > sh.w('Ton école') - 0.1 ? 'cheer' : 'idle' });
    return s; } },
  // 10 · « Tu adores la France. Et tu demandes quand est la prochaine. »
  { at: 'Tu adores la France', cam: { from: [540, 1000, 1.15], to: [540, 980, 1.22] }, draw(u, sh) {
    let s = gate(u, true);
    s += ch(A.k, { x: 540, y: 1420, scale: 2.0, t: u * 2, expr: 'laugh', pose: Math.floor(u * 4) % 2 ? 'cheer' : 'hold_up' }) + S.confetti(u, 30);
    s += PopAt(u, sh.w('quand est') - 0.1, 540, 620, bubble('C\'est quand la prochaine ?', 0.75, 54));
    return s; } },
  // 11 · « À 10 ans, le repas du dimanche chez mamie dure quatre heures. »
  { at: 'À 10 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.04] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    [[60, A.oncle], [260, A.mamie], [460, A.pere], [660, A.mere], [860, pp(30)], [1040, pp(31)]].forEach(([x, a], i) => { s += ch(a, { x, y: 1240, scale: 1.45, t: u + i, expr: 'happy', pose: 'sit', shadow: false }); });
    s += tableLong(1240) + ch(A.k, { x: 540, y: 1500, scale: 1.6, t: u, expr: 'sleepy', view: 'back', shadow: false });
    s += S.clockFace(540, 480, 100, u, 5) + PopAt(u, sh.w('quatre heures') - 0.1, 540, 660, Tx(0, 0, '4 H', 100, '#ef4135', { stroke: INK, sw: 8 }));
    return s; } },
  // 12 · « Entrée, plat, fromage, dessert, café. Et encore du fromage. »
  { at: 'Entrée', cam: { from: [540, 1100, 1.4], to: [540, 1100, 1.45] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' }) + tableLong(1240);
    const steps = [['Entrée', 'entree', 'ENTRÉE'], ['plat', 'plat', 'PLAT'], ['fromage', 'fromage', 'FROMAGE'], ['dessert', 'dessert', 'DESSERT'], ['café', 'cafe', 'CAFÉ'], ['encore du fromage', 'fromage', 'ENCORE !']];
    let cur = 0; steps.forEach(([w], i) => { if (u > sh.w(w) - 0.15) cur = i; });
    s += G('translate(540,1250)', dish(0, 0, 2.0, steps[cur][1])) + G('translate(540,880)', tag(steps[cur][2], cur === 5 ? '#ef4135' : '#0055a4', 52));
    return s; } },
  // 13 · « À 12 ans, au collège, tu dis bonjour madame en entrant, merci madame en sortant, et pardon madame au milieu. »
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.classe(u);
    s += ch(A.prof, { x: 820, y: 1280, scale: 1.9, t: u, expr: 'happy', pose: 'idle', flip: true }) + ch(A.t, { x: 300, y: 1320, scale: 1.9, t: u, expr: 'happy', pose: 'wave' });
    s += PopAt(u, sh.w('bonjour madame') - 0.1, 340, 560, bubble('Bonjour madame !', 0.7, 54)) + PopAt(u, sh.w('merci madame') - 0.1, 380, 720, bubble('Merci madame !', 0.7, 54)) + PopAt(u, sh.w('pardon madame') - 0.1, 420, 880, bubble('Pardon madame !', 0.7, 54));
    return s; } },
  // 14 · « À 14 ans, à Noël, ton oncle et ton père parlent politique. »
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06], shake: 3 }, draw(u) {
    let s = D.salon(u, { wall: '#ffe8d6', wall2: '#f5cfb5', sofa: '#ef4135' }) + xmasTree(900, 1000, 0.9) + S.bunting(150, ['#ef4135', '#2e9e4f', '#ffd23f'], u);
    s += ch(A.oncle, { x: 220, y: 1250, scale: 1.7, t: u, expr: 'angry', pose: 'point', talk: true, shadow: false }) + ch(A.pere, { x: 700, y: 1250, scale: 1.7, t: u, expr: 'angry', pose: 'point', flip: true, talk: true, shadow: false });
    s += tableLong(1250, '#ef4135') + G('translate(460,1260)', turkey(0.9)) + ch(A.t, { x: 460, y: 1520, scale: 1.6, t: u, expr: 'sleepy', view: 'back', shadow: false });
    s += Tx(460, 800, '⚡', 0, INK) + S.lightning(460, 640, 0.4);
    return s; } },
  // 15 · « La dinde refroidit. Ta grand-mère monte le son de la télé. »
  { at: 'La dinde', cam: { from: [540, 1100, 1.3], to: [540, 1080, 1.35] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#ffe8d6', wall2: '#f5cfb5', sofa: '#ef4135' }) + xmasTree(900, 1000, 0.9) + tableLong(1250, '#ef4135');
    s += G('translate(460,1260)', turkey(1.0, 1));
    if (u > sh.w('Ta grand-mère') - 0.2) { s += ch(A.mamie, { x: 200, y: 1250, scale: 1.65, t: u, expr: 'smug', pose: 'point', shadow: false, holdR: R(-12, -40, 24, 60, '#2b2f3a', { r: 6, sw: 3 }) }); s += volume(Math.min(10, 2 + Math.floor((u - sh.w('monte le son')) * 8))); }
    return s; } },
  // 16 · « À 16 ans, tu râles déjà comme un adulte. »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u) {
    let s = D.chambre(u);
    s += ch(A.t, { x: 540, y: 1360, scale: 2.1, t: u, expr: 'angry', pose: 'cross', talk: true }) + Tx(820, 700, 'Pfff…', 70, '#9aa3b5', { stroke: INK, sw: 6 });
    return s; } },
  // 17 · « Il fait trop chaud. Il fait trop froid. Le bus est en retard. »  three quick vignettes
  { at: 'Il fait trop chaud', cam: { from: [540, 960, 1.0], to: [540, 960, 1.0] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    const pan = (i, y, inner, t0) => { const k = pop(u, t0, 0.3); return k > 0 ? G(`translate(540,${y}) scale(${k}) translate(-540,${-y})`, `<clipPath id="fp${i}"><rect x="90" y="${y - 260}" width="900" height="520" rx="30"/></clipPath><g clip-path="url(#fp${i})">${inner}</g>` + R(90, y - 260, 900, 520, 'none', { r: 30, sw: 8 })) : ''; };
    s += pan(0, 420, R(0, 160, 1080, 520, '#ffb36b', { stroke: false }) + Ci(820, 300, 90, '#ffe08a', { sw: 5 }) + ch(A.t, { x: 400, y: 640, scale: 1.55, t: u, expr: 'angry', pose: 'facepalm' }) + Tx(820, 520, '38°', 80, '#ef4135', { stroke: INK, sw: 7 }), sh.w('trop chaud') - 0.2);
    s += pan(1, 980, R(0, 720, 1080, 520, '#cfe8ff', { stroke: false }) + S.snow(u, 8).replace(/<text/g, '<text') + ch({ ...A.t, hat: 'beanie', hatColor: '#ef4135' }, { x: 400, y: 1200, scale: 1.55, t: u, expr: 'angry', pose: 'cross', tilt: sin(u * 40) * 2 }) + Tx(820, 1080, '-2°', 80, '#0055a4', { stroke: INK, sw: 7 }), sh.w('trop froid') - 0.2);
    s += pan(2, 1540, G('translate(0,-120) scale(1) translate(0,0)', `<g transform="translate(-200,900) scale(0.75)">${busStop(u)}</g>`) + ch(A.t, { x: 330, y: 1760, scale: 1.55, t: u, expr: 'angry', pose: 'cross' }), sh.w('en retard') - 0.3);
    return s; } },
  // 18 · « Et tu adores ça. »
  { at: 'Et tu adores ça', cam: { from: [540, 860, 1.6], to: [540, 860, 1.7] }, draw(u) { return D.chambre(u) + ch(A.t, { x: 540, y: 1360, scale: 2.1, t: u, expr: 'smug', pose: 'cross' }) + S.sparkles(540, 900, u, 5, 200, '#ffd23f'); } },
  // 19 · « À 17 ans, le bac de philo. Quatre heures pour répondre à une seule question : le bonheur est-il possible ? »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 880, 1.12] }, draw(u, sh) {
    let s = examHall(u);
    for (let i = 0; i < 3; i++) s += ch(pp(60 + i, 'teen'), { x: 140 + i * 270 + (i > 0 ? 270 : 0), y: 1260, scale: 1.3, t: u + i, expr: 'worried', pose: 'sit', shadow: false });
    s += ch(A.t, { x: 410, y: 1440, scale: 1.7, t: u, expr: 'worried', pose: 'sit', shadow: false }) + D.desk(410, 1370, 0.75);
    s += S.clockFace(980, 280, 70, u, 2) + PopAt(u, sh.w('Quatre heures') - 0.1, 980, 440, Tx(0, 0, '4 H', 60, '#ef4135', { stroke: INK, sw: 6 }));
    return s; } },
  // 20 · « Tu ne sais pas. Tu as faim. »
  { at: 'Tu ne sais pas', cam: { from: [410, 1120, 1.7], to: [410, 1120, 1.8] }, draw(u, sh) {
    let s = examHall(u) + ch(A.t, { x: 410, y: 1440, scale: 1.7, t: u, expr: u > sh.w('Tu as faim') - 0.1 ? 'love' : 'worried', pose: 'sit', shadow: false }) + D.desk(410, 1370, 0.75) + R(340, 1320, 140, 30, '#ffffff', { sw: 3 });
    if (u > sh.w('Tu as faim') - 0.2) s += G(`translate(560,880) scale(${pop(u, sh.w('Tu as faim') - 0.2)})`, Ci(0, 0, 130, '#ffffff', { sw: 6 }) + Ci(-120, 130, 24, '#ffffff', { sw: 5 }) + baguette(0.6, 0.8, -20));
    return s; } },
  // 21 · « Puis arrive le jour de tes 18 ans. Tu pars étudier à l'étranger. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.t18, { x: 320, y: 1330, scale: 2.0, t: u, expr: 'happy', pose: 'hold' }) + S.suitcase(560, 1350, 1.0, '#0055a4') + S.globe(840, 780, 150, u * 3);
    if (u > sh.w('Tu pars') - 0.1) { const a = clamp((u - sh.w('Tu pars')) / 1.2); s += S.plane(760 + a * 200, 700 - sin(a * 3.14) * 80, 0.45, -20 + a * 40); }
    return s; } },
  // 22 · « Là-bas, le pain est mou. Le fromage est en tranches. Et personne ne fait la bise. »
  { at: 'Là-bas', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = abroad(u);
    const step = u > sh.w('personne ne fait') - 0.2 ? 2 : (u > sh.w('Le fromage') - 0.2 ? 1 : 0);
    if (step === 0) s += G('translate(540,1050)', breadSoft(1.6, u)) + ch(A.t18, { x: 220, y: 1420, scale: 1.8, t: u, expr: 'shocked' });
    if (step === 1) s += G('translate(560,1050)', slices(1.6)) + ch(A.t18, { x: 220, y: 1420, scale: 1.8, t: u, expr: 'sad' });
    if (step === 2) { const lean = clamp((u - sh.w('personne ne fait') + 0.2) / 0.6); s += ch(A.t18, { x: 400 + lean * 40, y: 1400, scale: 1.95, t: u, expr: 'happy', tilt: lean * 14 }) + ch(pp(70, 'teen', { skin: '#fde3d1', hair: { style: 'side_part', color: '#f2d16b' }, top: { type: 'shirt', color: '#3d8bff' } }), { x: 720, y: 1400, scale: 1.95, t: u, expr: 'shocked', pose: 'reach', flip: true }); }
    return s; } },
  // 23 · « Un soir, un inconnu te sert un croissant industriel en disant que c'est français. »
  { at: 'Un soir', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = abroad(u) + crowd(u, [[1150, 1.3, 6]], 80, { age: () => 'teen', expr: 'joy' });
    s += ch(pp(71, 'teen', { skin: '#fde3d1', hair: { style: 'side_part', color: '#f2d16b' }, top: { type: 'shirt', color: '#3d8bff' } }), { x: 720, y: 1420, scale: 1.9, t: u, expr: 'joy', pose: 'present', flip: true, talk: true }) + ch(A.t18, { x: 330, y: 1420, scale: 1.9, t: u, expr: 'happy' });
    s += PopAt(u, sh.w('croissant') - 0.2, 560, 1080, croissant(0.9, true)) + PopAt(u, sh.w('français') - 0.3, 720, 640, bubble('Typical French!', 0.8, 58, 60));
    return s; } },
  // 24 · crash zoom on the hero's face
  { at: 'Tu te lèves', cam: { from: [330, 1000, 1.0], to: [330, 880, 2.0], ease: 'crash', dur: 0.5 }, draw(u) {
    let s = abroad(u) + ch(A.t18, { x: 330, y: 1420, scale: 1.9, t: u, expr: 'angry' });
    return s; } },
  // 25 · « Tu prends la parole. Tu parles pendant vingt minutes de beurre, de boulangerie et de ta grand-mère. »
  { at: 'Tu prends la parole', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = abroad(u) + crowd(u, [[1300, 1.45, 5, -40, 1120]], 80, { age: () => 'teen', expr: 'shocked', skip: (x) => Math.abs(x - 540) < 200 });
    s += R(440, 1300, 200, 30, '#a0703f', { r: 6, sw: 4 }) + Li('M460,1330v120M620,1330v120', INK, 8) + ch(A.t18, { x: 540, y: 1300, scale: 1.85, t: u, expr: 'serious', pose: Math.floor(u * 2) % 2 ? 'point' : 'present', talk: true, shadow: false });
    s += PopAt(u, sh.w('vingt minutes') - 0.1, 880, 400, R(-150, -60, 300, 120, '#1d1a26', { r: 16, sw: 5 }) + Tx(0, 22, '20 MIN', 64, '#ffd23f'));
    [['beurre', 'BEURRE', '#ffd23f', 260, 560], ['boulangerie', 'BOULANGERIE', '#0055a4', 360, 720], ['ta grand-mère', 'MAMIE ♥', '#ef4135', 760, 640]].forEach(([w, t, c, x, y]) => { s += PopAt(u, sh.w(w) - 0.1, x, y, tag(t, c, 46, c === '#ffd23f' ? INK : '#ffffff'), 0.7); });
    return s; } },
  // 26 · « Toute la salle t'écoute. Certains prennent même des notes. »
  { at: 'Toute la salle', cam: { from: [540, 1100, 1.15], to: [540, 1100, 1.2] }, draw(u, sh) {
    let s = abroad(u) + crowd(u, [[1250, 1.5, 6, -40, 1120]], 80, { age: () => 'teen', expr: 'love', pose: (k) => u > sh.w('des notes') - 0.3 && k % 2 ? 'hold' : 'idle' });
    if (u > sh.w('des notes') - 0.3) s += PopAt(u, sh.w('des notes') - 0.3, 540, 640, S.paper(0, 0, 0.6, [['NOTES', 50, INK, -120], ['- beurre', 34, INK, -50], ['- boulangerie', 34, INK, 0], ['- mamie', 34, INK, 50]], { ruled: true }));
    return s; } },
  // 27 · « Et pour la première fois de ta vie, tu comprends que tu aimes la France plus que tu ne voulais l'avouer. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 940, 1.15] }, draw(u) {
    let s = abroad(u) + crowd(u, [[1280, 1.5, 6, -40, 1120]], 80, { age: () => 'teen', expr: 'love', pose: 'cheer', skip: (x) => Math.abs(x - 540) < 160 });
    s += ch(A.t18, { x: 540, y: 1460, scale: 1.9, t: u, expr: 'love', pose: 'hold_up', holdR: croissant(0.45) });
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', FR[i % 3], { sw: 4.5 })}</g>`); }
    s += S.confetti(u, 50);
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'pop', at: 'un fromage', gain: -26 }, { shot: 3, name: 'pop', at: 0.1, gain: -26 },
    { shot: 4, name: 'ding', at: 0.2, gain: -28 }, { shot: 4, name: 'pop', at: 'mission', gain: -26 },
    { shot: 5, name: 'crack', at: 0.4, gain: -32 }, { shot: 5, name: 'pop', at: 'la moitié', gain: -26 },
    { shot: 7, name: 'pop', at: 'le lundi', gain: -26 }, { shot: 7, name: 'pop', at: 'le vendredi', gain: -26 }, { shot: 8, name: 'whoosh', at: 0.1, gain: -28 },
    { shot: 9, name: 'boom', at: 0.1, gain: -28 }, { shot: 10, name: 'cheer', at: 0, gain: -28 }, { shot: 10, name: 'pop', at: 'quand est', gain: -26 },
    { shot: 11, name: 'knock', at: 'quatre heures', gain: -30 },
    { shot: 12, name: 'pop', at: 'Entrée', gain: -28 }, { shot: 12, name: 'pop', at: 'plat', gain: -28 }, { shot: 12, name: 'pop', at: 'fromage', gain: -28 }, { shot: 12, name: 'pop', at: 'dessert', gain: -28 }, { shot: 12, name: 'pop', at: 'café', gain: -28 }, { shot: 12, name: 'ding', at: 'encore du fromage', gain: -28 },
    { shot: 13, name: 'pop', at: 'bonjour madame', gain: -26 }, { shot: 13, name: 'pop', at: 'merci madame', gain: -26 }, { shot: 13, name: 'pop', at: 'pardon madame', gain: -26 },
    { shot: 14, name: 'crack', at: 0.3, gain: -30 }, { shot: 15, name: 'pop', at: 'monte le son', gain: -28 },
    { shot: 17, name: 'whoosh', at: 'trop chaud', gain: -28 }, { shot: 17, name: 'wind', at: 'trop froid', gain: -34 }, { shot: 17, name: 'horn', at: 'en retard', gain: -32 },
    { shot: 18, name: 'sparkle', at: 0.1, gain: -30 },
    { shot: 19, name: 'knock', at: 'Quatre heures', gain: -32 }, { shot: 20, name: 'pop', at: 'Tu as faim', gain: -26 },
    { shot: 21, name: 'whoosh', at: 'Tu pars', gain: -28 },
    { shot: 22, name: 'pop', at: 'Le fromage', gain: -28 }, { shot: 22, name: 'pop', at: 'personne ne fait', gain: -28 },
    { shot: 23, name: 'pop', at: 'croissant', gain: -26 }, { shot: 24, name: 'boom', at: 0.05, gain: -24 },
    { shot: 25, name: 'pop', at: 'beurre', gain: -26 }, { shot: 25, name: 'pop', at: 'boulangerie', gain: -26 }, { shot: 25, name: 'pop', at: 'ta grand-mère', gain: -26 },
    { shot: 26, name: 'sparkle', at: 'des notes', gain: -30 },
    { shot: 27, name: 'cheer', at: 0.1, gain: -28 }, { shot: 27, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
