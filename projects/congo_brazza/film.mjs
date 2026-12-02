// « Pourquoi c'est horrible de naître Congolais de Brazzaville » — 30 shots, 2D reference style, ~87 s.
// Country rule (CLAUDE.md): intro family in Congo-Brazzaville flag t-shirts + green shorts, Congolese skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/congo_brazza
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], chest: [x, y + (p.top + p.th * 0.5) * k], feet: [x, y] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const CG = ['#009543', '#fbde4a', '#dc241f'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56) => R(-230, -54, 460, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, '#ffffff', { stroke: INK, sw: 6 });

// ------------------------------------------------------------------ cast (Congolese skin tones, assets/formats/pays/pays.json)
const SK = ['#5e3620', '#46281a', '#8a5232', '#6b3d22'];
const FLAGTEE = { type: 'tee', color: '#009543', flag: 'cg' }, FLAGSHORT = { type: 'shorts', color: '#009543' };
const hero = (age, top, bottom, shoes) => ({ age, gender: 'm', skin: '#5e3620', hair: { style: 'short', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: shoes || '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#fbde4a', emblem: 'star', emblemColor: '#009543' }, { type: 'pants', color: '#fbde4a' }),
  p3: hero('baby', { type: 'shirt', color: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#fbde4a', emblem: 'star', emblemColor: '#dc241f' }, { type: 'shorts', color: '#1f2a52' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  kSchool: hero('kid', { type: 'shirt', color: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }, '#3e2723'),
  t: hero('teen', { type: 'hoodie', color: '#dc241f' }),
  tParty: hero('teen', { type: 'shirt', color: '#7b3fe4' }),
  t18: hero('teen', { type: 'tee', color: '#ffffff' }),
  tSuit: hero('teen', { type: 'suit', color: '#d62828', tie: '#fbde4a' }, { type: 'pants', color: '#d62828' }, '#1b1b1b'),
  ya: { age: 'teen', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'buzz', color: '#1b1210' }, top: { type: 'tee', color: '#3d8bff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  oncle: { age: 'adult', gender: 'm', skin: '#6b3d22', hair: { style: 'side_part', color: '#1b1210' }, accessory: 'sunglasses', top: { type: 'suit', color: '#fbde4a', tie: '#dc241f' }, bottom: { type: 'pants', color: '#fbde4a' }, shoes: '#6f8a2e' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#1b1210' }, beard: true, top: { type: 'shirt', color: '#3dc9a5' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  pereF: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#1b1210' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  mere: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'hijab', color: '#009543' }, top: { type: 'dress', color: '#fbde4a', stripes: '#009543', sleeves: 'short' }, bottom: { type: 'skirt', color: '#fbde4a' }, shoes: '#dc241f' },
  mereF: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'hijab', color: '#009543' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  tante: { age: 'adult', gender: 'f', skin: '#8a5232', hair: { style: 'braids', color: '#1b1210' }, top: { type: 'dress', color: '#7b3fe4', stripes: '#ffd23f', sleeves: 'short' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#ffd23f' },
  mamie: { age: 'old', gender: 'f', skin: '#46281a', hair: { style: 'hijab', color: '#ff6b9a' }, accessory: 'glasses', top: { type: 'dress', color: '#ff6b9a', stripes: '#fbde4a', sleeves: 'short' }, bottom: { type: 'skirt', color: '#ff6b9a' }, shoes: '#fbde4a' },
  papi: { age: 'old', gender: 'm', skin: '#46281a', hair: { style: 'short', color: '#d0d0d0' }, beard: true, accessory: 'glasses', top: { type: 'cardigan', color: '#8d6e55', shirt: '#ffffff', trim: '#fbde4a' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  papiSuit: { age: 'old', gender: 'm', skin: '#46281a', hair: { style: 'short', color: '#d0d0d0' }, beard: true, accessory: 'glasses', top: { type: 'suit', color: '#2b3150', tie: '#dc241f' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'afro', 'bob', 'ponytail'], HC = ['#1b1210', '#2a1a12', '#1b1210', '#3b2314'];
const COLS = ['#009543', '#fbde4a', '#dc241f', '#3d8bff', '#ff6b9a', '#7b3fe4', '#e8590c', '#3dc9a5'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.4,
    top: fem ? { type: 'dress', color: c, stripes: COLS[Math.floor(r(7) * 8)], sleeves: 'short' } : { type: r(4) < 0.5 ? 'tee' : 'shirt', color: c }, bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false }); k++; } return s; };

// ------------------------------------------------------------------ local props & decors
const sign = (txt, col) => R(-170, -60, 340, 120, col, { r: 14, sw: 6 }) + Tx(0, 22, txt, 56, '#ffffff', { stroke: INK, sw: 6 }) + Li('M0,60V200', INK, 10);
const sakaSaka = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, S.pondu(0, 0, 1) + S.fish(160, 10, 0.7));
const bigShoe = (x, y, k = 1, flip = false) => G(`translate(${x},${y}) scale(${flip ? -k : k},${k})`, Pa('M-70,0Q-80,-70 -20,-70Q40,-70 80,-40Q170,-30 170,0Z', '#3e2723', { sw: 6 }) + Li('M-20,-60l30,30M10,-60l30,30', '#ffffff', 4));
const dog = (x, y, k = 1, sad = false) => G(`translate(${x},${y}) scale(${k})`, El(0, -60, 90, 55, '#c98b55', { sw: 5 }) + [-60, -20, 30, 70].map(dx => R(dx - 12, -30, 24, 40, '#c98b55', { r: 8, sw: 4 })).join('') + Pa('M80,-80Q120,-110 110,-60', 'none', { sw: 8, stroke: '#c98b55' }) + Ci(-95, -120, 52, '#c98b55', { sw: 5 }) + Pa(sad ? 'M-140,-140Q-170,-100 -150,-60L-130,-120Z' : 'M-140,-150Q-170,-180 -150,-120Z', '#8d5a34', { sw: 4 }) + Pa(sad ? 'M-50,-140Q-20,-100 -40,-60L-60,-120Z' : 'M-50,-150Q-20,-180 -40,-120Z', '#8d5a34', { sw: 4 }) + Ci(-115, -125, 6, INK, { stroke: false }) + Ci(-80, -125, 6, INK, { stroke: false }) + El(-97, -100, 14, 10, INK, { stroke: false }) + Li(sad ? 'M-112,-82q15,-10 30,0' : 'M-112,-86q15,10 30,0', INK, 3));
const tvBox = (inner) => R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + `<clipPath id="tvb"><rect x="-235" y="-145" width="470" height="290" rx="8"/></clipPath><rect x="-235" y="-145" width="470" height="290" rx="8" fill="#4caf6a"/><g clip-path="url(#tvb)">${inner}</g>` + Li('M-60,170L-90,230M60,170L90,230', INK, 10);
const staticNoise = (t) => { let s = ''; for (let i = 0; i < 40; i++) { const x = -230 + ((i * 97 + Math.floor(t * 20) * 31) % 460), y = -140 + ((i * 53 + Math.floor(t * 20) * 17) % 280); s += R(x, y, 40, 4, i % 2 ? '#ffffff' : '#9aa3b5', { stroke: false, op: 0.8 }); } return s; };
const vintageCase = (x, y, k = 1, open = 0, t = 0) => G(`translate(${x},${y}) scale(${k})`, R(-260, -40, 520, 200, '#8d5a34', { r: 16, sw: 6 }) + Li('M-260,40H260', '#5a3218', 6) + Ci(-200, 40, 12, '#ffd23f', { sw: 3 }) + Ci(200, 40, 12, '#ffd23f', { sw: 3 }) +
  (open ? Pa('M-260,-40L-240,-260H240L260,-40Z', '#a0703f', { sw: 6 }) + R(-220, -40, 440, 150, '#ffe7a8', { stroke: false }) + Pa('M-160,-30H160L130,90H-130Z', '#d62828', { sw: 5 }) + Pa('M-40,-30L0,40L40,-30Z', '#ffffff', { sw: 3 }) + Pa('M-6,-20H6L10,50L0,70L-10,50Z', '#fbde4a', { sw: 3 }) + S.sparkles(0, -60, t, 6, 220, '#ffd23f') + Ci(0, -40, 300, '#ffe08a', { stroke: false, op: 0.15 }) : R(-260, -110, 520, 80, '#a0703f', { r: 14, sw: 6 }) + R(-50, -140, 100, 40, 'none', { r: 10, sw: 8 })));
const river = (u) => { let s = R(-300, -300, 1680, 2600, '#ffd9a8', { stroke: false }) + R(-300, -300, 1680, 600, '#ffb88a', { stroke: false });
  for (let i = 0; i < 10; i++) s += R(-260 + i * 160, 420 - (i % 3) * 70, 120, 300 + (i % 3) * 70, ['#9fb4d6', '#b8c6e6', '#8ea5cc'][i % 3], { sw: 4 }) + [0, 1, 2].map(r => R(-240 + i * 160, 460 - (i % 3) * 70 + r * 80, 30, 40, '#ffe08a', { sw: 2 }) + R(-190 + i * 160, 460 - (i % 3) * 70 + r * 80, 30, 40, '#ffe08a', { sw: 2 })).join('');
  s += Tx(540, 380, 'KINSHASA', 60, '#ffffff', { stroke: INK, sw: 7 }) + R(-300, 720, 1680, 420, '#4f8fb8', { stroke: false }) + Li('M-300,720H1380', INK, 5);
  for (let i = 0; i < 8; i++) s += Li(`M${((u * 60 + i * 230) % 1600) - 300},${780 + i * 40}h120`, '#a9d4f0', 6);
  s += R(-300, 1140, 1680, 1300, '#c9a77a', { stroke: false }) + Li('M-300,1140H1380', INK, 5) + Tx(540, 1100, 'BRAZZAVILLE', 0, INK);
  return s; };
const bacongo = (u, dusk = 0) => { let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#c9a77a'); if (dusk) s += R(-300, -300, 1680, 1200, '#ff8a5c', { stroke: false, op: 0.35 * dusk }); return s + R(140, 330, 260, 90, '#009543', { r: 12, sw: 5 }) + Tx(270, 392, 'BACONGO', 42, '#ffffff'); };
const papiRoom = (u) => { let s = D.chambre(u, { dark: 0 }).replace(/#e8f3e4/g, '#f1dcc0').replace(/#d3ead0/g, '#e3c59c'); s += R(-300, -300, 1680, 2600, '#ffb347', { stroke: false, op: 0.12 }); for (const [x, y] of [[700, 330], [860, 380], [760, 520]]) s += R(x - 60, y - 70, 120, 140, '#d8b27a', { r: 4, sw: 5 }) + R(x - 48, y - 58, 96, 116, '#c9b79c', { sw: 2 }) + Ci(x, y - 10, 24, '#8d6e55', { stroke: false }); return s; };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in Congo-Brazzaville flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#009543' }) + S.bunting(150, CG, u) + S.wallFlag(270, 330, 540, 'cg', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(11, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance, tout le monde te demande déjà : Brazza ou Kinshasa ? »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.maternite(u) + R(380, 1220, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1240, scale: 1.4, t: u, expr: 'neutral' });
    s += crowd(u, [[1300, 1.55, 4, 80, 1000]], 40, { expr: 'happy', pose: 'point', skip: (x) => Math.abs(x - 540) < 120 });
    s += PopAt(u, sh.w('Brazza') - 0.1, 300, 600, sign('BRAZZA', '#009543'), 0.9) + PopAt(u, sh.w('Kinshasa') - 0.1, 780, 600, sign('KINSHASA', '#007fff'), 0.9);
    return s; } },
  // 3 · « Tu as deux heures. Tu ne sais même pas encore parler. »
  { at: 'Tu as deux heures', cam: { from: [540, 1060, 2.0], to: [540, 1060, 2.2] }, draw(u, sh) {
    let s = D.maternite(u) + R(380, 1220, 320, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 540, y: 1240, scale: 1.4, t: u, expr: u > sh.w('Tu ne sais') ? 'shocked' : 'neutral', gaze: sin(u * 3) });
    s += PopAt(u, 0.1, 540, 860, tag('2 HEURES', '#dc241f', 54), 0.45) + (u > sh.w('Tu ne sais') ? Tx(660, 960, '?', 70, '#fbde4a', { stroke: INK, sw: 6 }) : '');
    return s; } },
  // 4 · « À 3 ans, ta mère te prépare du saka-saka avec du poisson salé. »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1020, 1.05], to: [540, 1040, 1.15] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.mere, { x: 850, y: 1260, scale: 1.85, t: u, expr: 'love', pose: 'present', flip: true }) + ch(A.p3, { x: 430, y: 1250, scale: 2.0, t: u, expr: 'love', pose: 'sit', shadow: false }) + D.kitchenTable();
    s += PopAt(u, sh.w('saka-saka') - 0.1, 500, 1300, sakaSaka(0, 0, 1.0));
    return s; } },
  // 5 · « Tu manges avec les doigts. Ta chemise aussi. »
  { at: 'Tu manges', cam: { from: [460, 1000, 1.6], to: [460, 1000, 1.7] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.p3, { x: 460, y: 1250, scale: 2.0, t: u, expr: 'joy', pose: 'hold', holdR: Ci(0, 0, 14, '#3c7a2e', { sw: 3 }), shadow: false }) + D.kitchenTable() + sakaSaka(560, 1300, 1.0);
    const [cx, cy] = AN(A.p3, 460, 1250, 2.0).chest;
    [[-30, 0], [25, 20], [0, 40], [35, -15]].forEach(([dx, dy], i) => { s += PopAt(u, sh.w('Ta chemise') - 0.1 + i * 0.12, cx + dx, cy + dy, El(0, 0, 18, 12, '#3c7a2e', { stroke: false })); });
    return s; } },
  // 6 · « À 5 ans, ton grand frère, c'est ton ya. Et ton ya, c'est ton deuxième père. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += ch(A.ya, { x: 700, y: 1330, scale: 2.0, t: u, expr: 'smug', pose: 'cross', flip: true }) + ch(A.k, { x: 320, y: 1350, scale: 1.75, t: u, expr: 'neutral' });
    s += PopAt(u, sh.w('ton ya') - 0.1, 700, 620, tag('YA', '#3d8bff', 70), 0.8) + PopAt(u, sh.w('deuxième père') - 0.1, 700, 760, tag('2ᵉ PAPA', '#7b3fe4', 54), 0.75);
    return s; } },
  // 7 · « Il te donne des ordres. Mais jamais d'argent. »
  { at: 'Il te donne', cam: { from: [540, 960, 1.05], to: [540, 960, 1.1] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    const money = u > sh.w('jamais d\'argent') - 0.2;
    s += ch(A.ya, { x: 700, y: 1330, scale: 2.0, t: u, expr: money ? 'smug' : 'serious', pose: money ? 'point' : 'point', flip: true, talk: !money });
    s += ch(A.k, { x: 320, y: 1350, scale: 1.75, t: u, expr: money ? 'sad' : 'worried', pose: money ? 'reach' : 'idle' });
    if (!money) ['Range !', 'Va chercher !', 'Silence !'].forEach((t, i) => { s += PopAt(u, 0.15 + i * 0.3, 360 + i * 170, 560 + (i % 2) * 120, bubble(t, 0.6, 52)); });
    else s += PopAt(u, sh.w('jamais d\'argent') - 0.2, 700, 620, Tx(0, 0, 'NON.', 110, '#dc241f', { stroke: INK, sw: 9 }));
    return s; } },
  // 8 · « À 7 ans, chaque dimanche, ton oncle sort son costume jaune et ses chaussures en croco. Il traverse Bacongo comme un défilé de mode. »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [580, 960, 1.06] }, draw(u, sh) {
    let s = bacongo(u) + crowd(u, [[1060, 1.15, 5, 40, 1040]], 70, { expr: 'shocked' });
    const x = 160 + clamp(u / 5.5) * 700;
    s += ch(A.oncle, { x, y: 1400, scale: 2.0, t: u * 1.3, expr: 'smug', pose: Math.floor(u * 2) % 2 ? 'present' : 'idle' }) + S.sparkles(x, 1000, u, 6, 230, '#fbde4a');
    s += PopAt(u, sh.w('croco') - 0.1, x + 40, 1440, R(-140, -40, 280, 80, '#6f8a2e', { r: 16, sw: 5 }) + Tx(0, 16, 'CROCO', 44, '#ffffff'));
    return s; } },
  // 9 · « Les voisins applaudissent. Et toi, tu rêves de le dépasser un jour. »
  { at: 'Les voisins applaudissent', cam: { from: [540, 1000, 1.0], to: [400, 980, 1.25] }, draw(u, sh) {
    let s = bacongo(u) + crowd(u, [[1100, 1.25, 6, 40, 1040]], 70, { expr: 'joy', pose: 'cheer' });
    s += ch(A.oncle, { x: 760, y: 1420, scale: 1.95, t: u, expr: 'smug', pose: 'present' }) + ch(A.k, { x: 330, y: 1440, scale: 1.75, t: u, expr: 'love', pose: 'hands_face' });
    if (u > sh.w('tu rêves') - 0.2) s += S.sparkles(330, 1080, u, 6, 130, '#fbde4a');
    return s; } },
  // 10 · « À 9 ans, tu demandes pourquoi Kinshasa est juste en face, de l'autre côté du fleuve. »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 900, 1.0], to: [540, 920, 1.05] }, draw(u) {
    let s = river(u);
    s += ch(A.pere, { x: 680, y: 1440, scale: 1.95, t: u, expr: 'happy', pose: 'idle', view: 'back' }) + ch(A.k, { x: 420, y: 1460, scale: 1.75, t: u, expr: 'neutral', pose: 'point', view: 'back' });
    return s; } },
  // 11 · « Ton père répond : ce sont nos frères. Mais nous, on danse mieux. »
  { at: 'Ton père répond', cam: { from: [600, 1040, 1.2], to: [600, 1020, 1.28] }, draw(u, sh) {
    let s = river(u);
    const dance = u > sh.w('on danse') - 0.2;
    s += ch(A.pere, { x: 680, y: 1440, scale: 1.95, t: u * (dance ? 2 : 1), expr: dance ? 'smug' : 'happy', pose: dance ? (Math.floor(u * 4) % 2 ? 'cheer' : 'wave') : 'point', talk: true, tilt: dance ? sin(u * 10) * 6 : 0 });
    s += ch(A.k, { x: 380, y: 1460, scale: 1.75, t: u, expr: dance ? 'laugh' : 'happy' });
    if (dance) s += S.notes(820, 1000, u, 4);
    return s; } },
  // 12 · « À 11 ans, à chaque match des Diables Rouges, ta tante prie. Ton père crie. Et toi, tu dois tenir l'antenne de la télé. »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 980, 1.05], shake: 4 }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#dc241f' });
    const ant = u > sh.w('l\'antenne') - 0.3;
    s += G('translate(600,620)', tvBox(Li('M-235,40H235', '#ffffff', 4) + Ci(sin(u * 3) * 80, 0, 14, '#ffffff', { sw: 3 }) + (ant ? '' : staticNoise(u))) + Li('M-30,-170L-90,-300M30,-170L90,-300', INK, 6));
    s += ch(A.tante, { x: 150, y: 1360, scale: 1.75, t: u, expr: 'sleepy', pose: 'hands_face' }) + ch(A.pere, { x: 440, y: 1370, scale: 1.85, t: u, expr: 'angry', pose: 'hold_up', talk: true });
    s += R(780, 1260, 160, 30, '#a0703f', { r: 6, sw: 4 }) + Li('M800,1290v80M920,1290v80', INK, 8) + ch(A.k, { x: 860, y: 1260, scale: 1.6, t: u, expr: 'worried', pose: 'hold_up', shadow: false });
    return s; } },
  // 13 · « À 13 ans, tu pars à l'école avec des chaussures trop grandes. »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1060, 1.12] }, draw(u) {
    let s = D.cour(u);
    const x = 200 + clamp(u / 3) * 500;
    s += ch(A.kSchool, { x, y: 1380, scale: 2.0, t: u * 1.5, expr: 'worried', pose: 'run' }) + bigShoe(x - 60, 1390 - Math.abs(sin(u * 8)) * 16, 0.95, true) + bigShoe(x + 60, 1390 - Math.abs(sin(u * 8 + 1.6)) * 16, 0.95);
    return s; } },
  // 14 · « Ce sont celles de ton cousin. Qui les tenait de ton oncle. »
  { at: 'Ce sont celles', cam: { from: [540, 1300, 1.8], to: [540, 1300, 1.9] }, draw(u, sh) {
    let s = D.cour(u);
    s += ch(A.kSchool, { x: 540, y: 1380, scale: 2.0, t: 0, expr: 'sad', still: true }) + bigShoe(470, 1390, 0.95, true) + bigShoe(610, 1390, 0.95);
    s += PopAt(u, sh.w('ton cousin') - 0.1, 380, 1180, tag('COUSIN', '#3d8bff', 50), 0.55) + PopAt(u, sh.w('ton oncle') - 0.1, 700, 1180, tag('ONCLE', '#dc241f', 50), 0.55);
    return s; } },
  // 15 · « À 15 ans, ta première soirée rumba. Tu essaies de danser. »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u) {
    let s = D.fete(u, { wall: '#3b2a5c', wall2: '#4a3570', banner: 'RUMBA' }) + dim(0.25);
    for (let i = 0; i < 4; i++) s += S.spotlight(150 + i * 260, -300, 1400, 120, 0.12 + 0.08 * Math.abs(sin(u * 3 + i)));
    s += crowd(u, [[1250, 1.45, 6]], 120, { age: () => 'teen', expr: 'laugh', pose: 'idle' });
    s += ch(A.tParty, { x: 540, y: 1430, scale: 1.9, t: u * 3, expr: 'worried', pose: Math.floor(u * 6) % 2 ? 'shrug' : 'hands_face', tilt: sin(u * 13) * 10 }) + S.notes(860, 900, u, 4);
    return s; } },
  // 16 · « Ta grand-mère te remplace au bout de trente secondes. »
  { at: 'Ta grand-mère te remplace', cam: { from: [540, 980, 1.05], to: [540, 960, 1.12] }, draw(u, sh) {
    let s = D.fete(u, { wall: '#3b2a5c', wall2: '#4a3570', banner: 'RUMBA' }) + dim(0.2) + S.spotlight(540, -300, 1400, 260, 0.35);
    s += crowd(u, [[1250, 1.45, 6]], 120, { age: () => 'teen', expr: 'love', pose: 'cheer' });
    s += ch(A.mamie, { x: 560, y: 1430, scale: 1.85, t: u * 2.5, expr: 'laugh', pose: Math.floor(u * 4) % 2 ? 'cheer' : 'wave', tilt: sin(u * 8) * 8 }) + ch(A.tParty, { x: 150, y: 1440, scale: 1.7, t: u, expr: 'shocked' });
    s += PopAt(u, sh.w('trente secondes') - 0.2, 860, 620, R(-150, -70, 300, 140, '#1d1a26', { r: 20, sw: 6 }) + Tx(0, 28, '30 SEC', 70, '#ff6b6b')) + S.notes(800, 1000, u, 5);
    return s; } },
  // 17 · « À 17 ans, ton bulletin arrive. Toute la famille le lit à voix haute. Même les voisins donnent leur avis. »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += R(760, 380, 300, 280, '#bfe6ff', { r: 8, sw: 6 });
    if (u > sh.w('les voisins') - 0.2) s += `<clipPath id="win"><rect x="760" y="380" width="300" height="280"/></clipPath><g clip-path="url(#win)">${crowd(u, [[760, 1.1, 3, 790, 1030]], 200, { expr: 'smug', pose: 'point' })}</g>`;
    s += crowd(u, [[1300, 1.6, 5, 60, 1020]], 210, { app: (i) => [A.pere, A.mere, A.tante, A.ya, A.mamie][i % 5], expr: 'serious', pose: (k) => k % 2 ? 'point' : 'idle' });
    s += G(`translate(540,800) scale(${0.7 + 0.3 * pop(u, 0.1)})`, S.paper(0, 0, 0.8, [['BULLETIN', 44, INK, -130], ['Maths ..... 9', 30, INK, -40], ['Français .. 11', 30, INK, 10], ['Sport ...... 18', 30, INK, 60]]));
    return s; } },
  // 18 · « Et le chien a l'air déçu. »
  { at: 'Et le chien', cam: { from: [540, 1200, 1.7], to: [540, 1200, 1.8] }, draw(u) {
    let s = D.salon(u, { sofa: '#e0866a' }) + dog(600, 1400, 1.4, u > 0.3);
    return s; } },
  // 19 · « Puis arrive le jour de tes 18 ans. Ton grand-père t'appelle dans sa chambre. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u) {
    let s = papiRoom(u);
    s += ch(A.papi, { x: 760, y: 1320, scale: 1.85, t: u, expr: 'happy', pose: 'wave', flip: true }) + ch(A.t18, { x: 320, y: 1340, scale: 1.9, t: u, expr: 'happy' });
    return s; } },
  // 20 · « Il ouvre une vieille valise. Dedans, son premier costume de sapeur. Rouge. Impeccable. »
  { at: 'Il ouvre', cam: { from: [540, 1000, 1.1], to: [540, 1060, 1.3] }, draw(u, sh) {
    let s = papiRoom(u) + dim(0.15);
    const open = u > sh.w('Dedans') - 0.2;
    s += ch(A.papi, { x: 820, y: 1300, scale: 1.8, t: u, expr: 'love', pose: 'present', flip: true }) + ch(A.t18, { x: 230, y: 1320, scale: 1.85, t: u, expr: open ? 'shocked' : 'neutral', pose: open ? 'hands_face' : 'idle' });
    s += vintageCase(530, 1290, 0.85, open ? 1 : 0, u);
    s += PopAt(u, sh.w('Rouge') - 0.1, 400, 760, tag('ROUGE', '#d62828', 54), 0.7) + PopAt(u, sh.w('Impeccable') - 0.1, 680, 860, tag('IMPECCABLE', '#3dc9a5', 46), 0.7);
    return s; } },
  // 21 · « Il te dit : un sapeur ne porte pas des vêtements. Il porte une histoire. »
  { at: 'Il te dit', cam: { from: [700, 900, 1.7], to: [700, 890, 1.8] }, draw(u, sh) {
    let s = papiRoom(u) + dim(0.1);
    s += ch(A.papi, { x: 760, y: 1300, scale: 1.85, t: u, expr: u > sh.w('une histoire') - 0.2 ? 'love' : 'serious', pose: 'present', flip: true, talk: true });
    if (u > sh.w('une histoire') - 0.2) for (let i = 0; i < 5; i++) { const a = (u * 0.5 + i / 5) % 1; s += S.realHeart(620 + i * 50, 820 - a * 250, 0.8, 1 - a); }
    return s; } },
  // 22 · « Le soir, tu marches dans Bacongo avec son costume. »
  { at: 'Le soir', trans: 'white', cam: { from: [540, 1060, 1.25], to: [540, 1000, 1.1] }, draw(u) {
    let s = bacongo(u, 1);
    const x = 300 + clamp(u / 2.6) * 300;
    s += ch(A.tSuit, { x, y: 1440, scale: 2.0, t: u * 1.3, expr: 'smug', pose: Math.floor(u * 2) % 2 ? 'present' : 'idle' }) + S.sparkles(x, 1040, u, 6, 230, '#fbde4a');
    return s; } },
  // 23 · « Les voisins sortent. Les enfants te suivent. Ils applaudissent. »
  { at: 'Les voisins sortent', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = bacongo(u, 1);
    s += crowd(u, [[1100, 1.25, 6, 40, 1040]], 300, { expr: 'shocked', pose: (k) => u > sh.w('Ils applaudissent') - 0.2 ? 'cheer' : 'idle' });
    const x = 540 + clamp(u / 3) * 120;
    s += ch(A.tSuit, { x, y: 1440, scale: 1.95, t: u * 1.3, expr: 'smug', pose: 'present' });
    if (u > sh.w('Les enfants') - 0.2) for (let i = 0; i < 3; i++) s += ch(pp(330 + i, 'kid'), { x: x - 260 - i * 130, y: 1470, scale: 1.45, t: u * 1.5 + i, expr: 'joy', pose: 'run' });
    return s; } },
  // 24 · « Ton grand-père sourit à la fenêtre. »
  { at: 'Ton grand-père sourit', cam: { from: [540, 760, 1.5], to: [540, 760, 1.6] }, draw(u) {
    let s = bacongo(u, 1) + R(300, 420, 480, 560, '#a0703f', { r: 10, sw: 7 }) + R(330, 450, 420, 500, '#ffe7a8', { sw: 4 });
    s += `<clipPath id="wpp"><rect x="330" y="450" width="420" height="500"/></clipPath><g clip-path="url(#wpp)">${CH(A.papi, { x: 540, y: 1100, scale: 1.7, t: u, expr: 'cry', pose: 'wave' })}</g>` + Li('M540,450V950M330,700H750', '#a0703f', 10);
    return s; } },
  // 25 · « Et pour la première fois de ta vie, tu comprends que l'élégance, c'était la famille. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 940, 1.15] }, draw(u) {
    let s = bacongo(u, 1);
    s += crowd(u, [[1300, 1.55, 6, -20, 1100]], 400, { app: (i) => [A.mere, A.pere, A.oncle, A.tante, A.mamie, A.ya][i % 6], expr: 'love', pose: 'cheer', skip: (x) => Math.abs(x - 540) < 200 });
    s += ch(A.papiSuit, { x: 660, y: 1460, scale: 1.8, t: u, expr: 'love', pose: 'hug', flip: true }) + ch(A.tSuit, { x: 440, y: 1470, scale: 1.9, t: u, expr: 'love', pose: 'hug' });
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', CG[i % 3], { sw: 4.5 })}</g>`); }
    s += S.confetti(u, 50);
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'pop', at: 'Brazza', gain: -26 }, { shot: 2, name: 'pop', at: 'Kinshasa', gain: -26 }, { shot: 3, name: 'pop', at: 0.1, gain: -26 },
    { shot: 4, name: 'pop', at: 'saka-saka', gain: -26 }, { shot: 5, name: 'pop', at: 'Ta chemise', gain: -26 },
    { shot: 6, name: 'pop', at: 'ton ya', gain: -26 }, { shot: 6, name: 'pop', at: 'deuxième père', gain: -26 },
    { shot: 7, name: 'pop', at: 0.15, gain: -28 }, { shot: 7, name: 'pop', at: 0.45, gain: -28 }, { shot: 7, name: 'pop', at: 0.75, gain: -28 }, { shot: 7, name: 'boom', at: 'jamais d\'argent', gain: -28 },
    { shot: 8, name: 'sparkle', at: 0.3, gain: -28 }, { shot: 9, name: 'cheer', at: 0, gain: -28 },
    { shot: 10, name: 'waves', at: 0, gain: -34 }, { shot: 11, name: 'pop', at: 'on danse', gain: -26 },
    { shot: 12, name: 'cheer', at: 0, gain: -30 }, { shot: 12, name: 'hum', at: 0, gain: -38 },
    { shot: 13, name: 'steps', at: 0.2, gain: -26 }, { shot: 14, name: 'pop', at: 'ton cousin', gain: -26 }, { shot: 14, name: 'pop', at: 'ton oncle', gain: -26 },
    { shot: 15, name: 'cheer', at: 0.2, gain: -34 }, { shot: 16, name: 'cheer', at: 0.2, gain: -26 }, { shot: 16, name: 'pop', at: 'trente secondes', gain: -26 },
    { shot: 17, name: 'cheer', at: 0.3, gain: -36 }, { shot: 18, name: 'ding', at: 0.3, gain: -30 },
    { shot: 19, name: 'pad', at: 0, gain: -38 }, { shot: 20, name: 'creak', at: 0.1, gain: -28 }, { shot: 20, name: 'sparkle', at: 'Dedans', gain: -26 },
    { shot: 22, name: 'steps', at: 0.1, gain: -28 }, { shot: 23, name: 'cheer', at: 'Ils applaudissent', gain: -26 },
    { shot: 25, name: 'cheer', at: 0.1, gain: -30 }, { shot: 25, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
