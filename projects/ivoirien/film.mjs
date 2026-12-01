// « Pourquoi c'est horrible de naître Ivoirien » — 28 shots, 2D reference style, ~86 s.
// Country rule (CLAUDE.md): intro family in Côte d'Ivoire flag t-shirts + green shorts, Ivorian skin tones,
// flag on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/ivoirien
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], above: [x, y + (p.headY - p.hry * 1.4) * k - 40] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const CIV = ['#f77f00', '#ffffff', '#009e60'];
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });

// ------------------------------------------------------------------ cast (Ivorian skin tones, assets/formats/pays/pays.json)
const SK = ['#5e3620', '#8a5232', '#46281a', '#6b3d22'];
const FLAGTEE = { type: 'tee', color: '#f77f00', flag: 'ci' }, FLAGSHORT = { type: 'shorts', color: '#009e60' };
const hero = (age, top, bottom) => ({ age, gender: 'm', skin: '#8a5232', hair: { style: 'buzz', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#ffd9a8', emblem: 'star', emblemColor: '#f77f00' }, { type: 'pants', color: '#ffd9a8' }),
  p3: hero('baby', { type: 'tee', color: '#009e60', emblem: 'star', emblemColor: '#ffd23f' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#f77f00', emblem: 'star', emblemColor: '#ffffff' }, { type: 'shorts', color: '#1f2a52' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  t: hero('teen', { type: 'hoodie', color: '#009e60' }),
  tParty: hero('teen', { type: 'shirt', color: '#7b3fe4' }),
  tPj: hero('teen', { type: 'long', color: '#ffd9a8', stripes: '#ffffff' }, { type: 'pants', color: '#ffd9a8' }),
  t18: hero('teen', { type: 'blazer', color: '#2b3150', shirt: '#ffffff', tie: false }),
  tCold: { ...hero('teen', { type: 'hoodie', color: '#4a5068' }), hat: 'beanie', hatColor: '#f77f00' },
  mere: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'hijab', color: '#f77f00' }, top: { type: 'dress', color: '#009e60', stripes: '#f77f00', sleeves: 'short' }, bottom: { type: 'skirt', color: '#009e60' }, shoes: '#ffd23f' },
  mereF: { age: 'adult', gender: 'f', skin: '#5e3620', hair: { style: 'hijab', color: '#f77f00' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#3b2314' }, beard: true, accessory: 'glasses', top: { type: 'shirt', color: '#f4efe6' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  pereF: { age: 'adult', gender: 'm', build: 'big', skin: '#46281a', hair: { style: 'short', color: '#3b2314' }, beard: true, accessory: 'glasses', top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  tantie: { age: 'adult', gender: 'f', skin: '#6b3d22', hair: { style: 'hijab', color: '#ff6b9a' }, top: { type: 'dress', color: '#ff6b9a', stripes: '#ffd23f', sleeves: 'short' }, bottom: { type: 'skirt', color: '#ff6b9a' }, shoes: '#ffd23f' },
  nurse: { age: 'adult', gender: 'f', skin: '#8a5232', hair: { style: 'bun', color: '#1b1210' }, top: { type: 'shirt', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'afro', 'bob', 'ponytail'], HC = ['#1b1210', '#2a1a12', '#1b1210', '#3b2314'];
const COLS = ['#f77f00', '#009e60', '#ffd23f', '#3d8bff', '#ff6b9a', '#7b3fe4', '#e53935', '#3dc9a5'];
function pp(i, age = 'adult', o = {}) { // neighbours / friends — Ivorian skin tones
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail'].includes(st), c = COLS[Math.floor(r(5) * COLS.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.4,
    top: fem ? { type: r(4) < 0.5 ? 'dress' : 'tee', color: c, stripes: COLS[Math.floor(r(7) * 8)], sleeves: 'short' } : { type: r(4) < 0.5 ? 'tee' : 'shirt', color: c }, bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || pp)(seed + k, o.age ? o.age(k) : (k % 4 === 3 ? 'teen' : 'adult')), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false }); k++; } return s; };

// ------------------------------------------------------------------ local props
const attieke = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, El(0, 0, 120, 34, '#ffffff', { sw: 4 }) + El(-20, -20, 70, 26, '#fbf3d6', { sw: 3 }) + [...Array(14)].map((_, i) => Ci(-70 + (i * 37) % 100, -28 + (i * 13) % 18, 3, '#e8dcb0', { stroke: false })).join('') + Pa('M10,-24Q60,-50 100,-24Q60,0 10,-24Z', '#c98b55', { sw: 4 }) + Pa('M100,-24L125,-40V-8Z', '#c98b55', { sw: 4 }) + Ci(-60, -16, 8, '#e53935', { sw: 2 }));
const alloco = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, El(0, 0, 100, 28, '#ffffff', { sw: 4 }) + [...Array(7)].map((_, i) => R(-70 + i * 20, -34 - (i % 2) * 10, 30, 18, '#f2a33a', { r: 8, sw: 3 })).join(''));
const stand = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, R(-160, -160, 320, 160, '#a0703f', { r: 8, sw: 5 }) + Pa('M-190,-360H190L170,-300H-170Z', '#f77f00', { sw: 5 }) + Li('M-170,-300V-160M170,-300V-160', INK, 8) + alloco(0, -170, 1.1) + Tx(0, -60, 'ALLOCO', 46, '#ffffff', { stroke: INK, sw: 5 }));
const gbaka = (x, y, k = 1, inside = '') => G(`translate(${x},${y}) scale(${k})`, R(-320, -330, 640, 290, '#22b07d', { r: 40, sw: 6 }) + R(-320, -150, 640, 40, '#ffd23f', { stroke: false }) + [0, 1, 2, 3].map(i => R(-280 + i * 150, -300, 120, 110, '#bfe6ff', { r: 14, sw: 4 })).join('') + inside + Ci(-200, -30, 60, '#2b2f3a', { sw: 6 }) + Ci(200, -30, 60, '#2b2f3a', { sw: 6 }) + Ci(-200, -30, 24, '#9aa3b5', { sw: 4 }) + Ci(200, -30, 24, '#9aa3b5', { sw: 4 }) + Tx(0, -122, 'ADJAMÉ', 34, INK));
const tv = (x, y, k = 1, inner = '') => G(`translate(${x},${y}) scale(${k})`, R(-260, -170, 520, 340, '#1d1a26', { r: 18, sw: 6 }) + `<clipPath id="tvc"><rect x="-235" y="-145" width="470" height="290" rx="8"/></clipPath><rect x="-235" y="-145" width="470" height="290" rx="8" fill="#4caf6a"/><g clip-path="url(#tvc)">${inner}</g>` + Li('M-60,170L-90,230M60,170L90,230', INK, 10));
const pitchTV = (u, miss) => { let s = Li('M-235,40H235', '#ffffff', 4) + R(-90, -120, 180, 110, 'none', { sw: 6, stroke: '#ffffff' }); const b = clamp(u / 0.8); s += Ci(-20 + (miss ? b * 140 : 0), 60 - b * (miss ? 200 : 150), 14, '#ffffff', { sw: 3 }); return s; };
const bucket = (k = 1) => G(`scale(${k})`, Pa('M-60,-60H60L48,60H-48Z', '#3d8bff', { sw: 5 }) + El(0, -60, 60, 14, '#7fd3ff', { sw: 4 }) + Li('M-58,-58Q0,-140 58,-58', INK, 5));
const parcel = (x, y, k = 1, open = 0) => G(`translate(${x},${y}) scale(${k})`, R(-200, -150, 400, 300, '#c98b55', { r: 8, sw: 6 }) + (open ? '' : R(-200, -150, 400, 60, '#b5793f', { sw: 5 }) + R(-30, -150, 60, 300, '#e9d8a6', { stroke: false, op: 0.8 })) + G('translate(70,30)', S.FLAGS && S.wallFlag(-60, -40, 120, 'ci')) + Tx(-70, 70, 'ABIDJAN', 40, INK));
const chili = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, Pa('M0,0Q40,-10 60,30Q20,20 0,0Z', '#e53935', { sw: 4 }) + Li('M0,0l-12,-14', '#3c9a52', 5));
const supermarket = (u) => { let s = R(-300, -300, 1680, 2600, '#eef1f5', { stroke: false }) + R(-300, 1150, 1680, 1300, '#d9dde6', { stroke: false }) + Li('M-300,1150H1380', INK, 5); for (let r = 0; r < 4; r++) { s += R(-200, 260 + r * 220, 1480, 26, '#9aa3b5', { sw: 4 }); for (let i = 0; i < 9; i++) s += R(-180 + i * 160, 160 + r * 220, 120, 100, ['#ffd27a', '#bfe6ff', '#ffd6e6', '#d3f5c9'][(i + r) % 4], { r: 8, sw: 3 }); } return s; };
const snowStreet = (u) => { let s = D.rue_nuit(u).replace(/#1f1d4a/g, '#b9c2d0').replace(/#2c2a63/g, '#a7b1c2').replace(/#3e3c7a/g, '#d6dce6').replace(/#2b2d4f/g, '#cfd6e0').replace(/#ffd27a/g, '#e8edf3'); return s + R(-300, 1000, 1680, 60, '#ffffff', { stroke: false }) + S.snow(u, 30); };
const studentRoom = (u, dark = 0.4) => D.chambre(u, { night: true, dark });

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: family in Ivorian flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#009e60' }) + S.bunting(150, CIV, u) + S.wallFlag(270, 330, 540, 'ci', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch({ ...pp(3, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch({ ...pp(8, 'teen'), top: FLAGTEE, bottom: FLAGSHORT }, { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance… ta tantie a déjà lancé du coupé-décalé dans la maternité »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 960, 1.0], to: [560, 940, 1.08] }, draw(u, sh) {
    let s = D.maternite(u);
    const on = u > sh.w('coupé-décalé') - 0.3;
    s += R(160, 1180, 360, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 340, y: 1200, scale: 1.4, t: u, expr: on ? 'joy' : 'neutral' });
    s += S.speaker(900, 1330, 0.75, on ? u : 0) + ch(A.tantie, { x: 680, y: 1320, scale: 1.8, t: u * (on ? 2 : 1), expr: 'laugh', pose: on ? (Math.floor(u * 4) % 2 ? 'cheer' : 'wave') : 'idle', tilt: on ? sin(u * 9) * 5 : 0 });
    if (on) s += S.notes(820, 900, u, 5) + ch(A.nurse, { x: 120, y: 1260, scale: 1.6, t: u, expr: 'shocked', pose: 'hands_face' });
    return s; } },
  // 3 · « À 3 ans, tu manges de l'attiéké poisson au petit déjeuner, au déjeuner et au dîner »
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 1040, 1.15] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.p3, { x: 540, y: 1240, scale: 2.0, t: u, expr: 'love', pose: 'sit', shadow: false }) + D.kitchenTable();
    [['petit déjeuner', '8H', 270], ['au déjeuner', '13H', 540], ['dîner', '20H', 810]].forEach(([w, h, x]) => { s += PopAt(u, sh.w(w) - 0.1, x, 1300, attieke(0, 0, 0.9) + R(-60, -170, 120, 60, '#ffd23f', { r: 14, sw: 4 }) + Tx(0, -126, h, 40, INK)); });
    return s; } },
  // 4 · « Et tu en redemandes »
  { at: 'Et tu en redemandes', cam: { from: [540, 960, 1.5], to: [540, 960, 1.6] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.p3, { x: 540, y: 1300, scale: 2.2, t: u, expr: 'joy', pose: 'hold_up', holdR: G('scale(0.45)', El(0, 0, 120, 34, '#ffffff', { sw: 6 })) }) + PopAt(u, 0.3, 780, 640, bubble('ENCORE !', 0.9, 64));
    return s; } },
  // 5 · « À 5 ans, tout le quartier est ta famille. La voisine te gronde. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.05] }, draw(u, sh) {
    let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#d9b98a');
    s += crowd(u, [[1040, 1.15, 6, 40, 1040]], 300, { expr: 'happy' });
    s += ch(A.k, { x: 540, y: 1380, scale: 2.0, t: u, expr: u > sh.w('La voisine') ? 'worried' : 'joy' });
    if (u > sh.w('La voisine') - 0.1) s += ch(pp(310, 'adult', { gender: 'f', hair: { style: 'braids', color: '#1b1210' } }), { x: 860, y: 1360, scale: 1.9, t: u, expr: 'angry', pose: 'point', flip: true, talk: true });
    return s; } },
  // 6 · « Le vendeur d'alloco te gronde. »
  { at: 'Le vendeur', cam: { from: [600, 980, 1.1], to: [600, 960, 1.15] }, draw(u) {
    let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#d9b98a');
    s += stand(820, 1300, 0.95) + ch(pp(320, 'adult', { gender: 'm', hair: { style: 'short', color: '#1b1210' }, hat: 'cap', hatColor: '#f77f00' }), { x: 820, y: 1180, scale: 1.6, t: u, expr: 'angry', pose: 'point', flip: true, talk: true });
    s += ch(A.k, { x: 340, y: 1380, scale: 2.0, t: u, expr: 'worried' });
    return s; } },
  // 7 · « Même le chauffeur de gbaka te gronde. »
  { at: 'Même le chauffeur', cam: { from: [540, 1000, 1.0], to: [560, 980, 1.06], shake: 5 }, draw(u) {
    let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#d9b98a');
    const drv = G('translate(-210,-245) scale(0.55)', CH(pp(330, 'adult', { gender: 'm', hair: { style: 'buzz', color: '#1b1210' }, beard: true }), { x: 0, y: 260, scale: 1, t: u, expr: 'angry', talk: true, still: true }));
    s += gbaka(700, 1250, 1.0, drv) + ch(A.k, { x: 260, y: 1400, scale: 2.0, t: u, expr: 'scared', pose: 'hands_face' });
    s += PopAt(u, 0.2, 440, 700, Tx(0, 0, 'TUUUT !', 90, '#ffd23f', { stroke: INK, sw: 9 }));
    return s; } },
  // 8 · « À 7 ans, tu parles déjà nouchi mieux que ton père. À table, tu lui dis : on dit quoi, le vieux père ? »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 980, 1.12] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.k, { x: 330, y: 1250, scale: 1.9, t: u, expr: 'smug', pose: 'point', talk: u > sh.w('on dit quoi') - 0.1 && u < sh.w('vieux père', 'end') }) + ch(A.pere, { x: 760, y: 1260, scale: 1.85, t: u, expr: 'neutral', pose: 'sit', flip: true });
    s += D.kitchenTable() + attieke(330, 1300, 0.8) + attieke(760, 1300, 0.8);
    s += PopAt(u, sh.w('on dit quoi') - 0.1, 460, 620, bubble('On dit quoi, le vieux père ?', 0.72, 50, -100));
    return s; } },
  // 9 · « Il ne sait pas s'il doit rire ou te punir. »
  { at: 'Il ne sait pas', cam: { from: [760, 860, 1.7], to: [760, 860, 1.8] }, draw(u, sh) {
    const e = u > sh.w('te punir') - 0.1 ? 'angry' : (u > sh.w('rire') - 0.1 ? 'laugh' : 'shocked');
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"') + ch(A.pere, { x: 760, y: 1260, scale: 1.85, t: u, expr: (Math.floor(u * 3) % 2 && u > 1.2) ? 'laugh' : e, pose: 'sit', flip: true });
    s += Tx(900, 700, '?!', 110, '#ff6b6b', { stroke: INK, sw: 9 });
    return s; } },
  // 10 · « À 9 ans, ta mère t'envoie acheter du pain. Tu reviens trois heures plus tard. »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#009e60' });
    const back = u > sh.w('Tu reviens') - 0.1;
    s += ch(A.mere, { x: 760, y: 1320, scale: 1.95, t: u, expr: back ? 'angry' : 'happy', pose: back ? 'cross' : 'point', flip: true });
    s += ch(A.k, { x: 330, y: 1350, scale: 2.0, t: u, expr: back ? 'smug' : 'happy', pose: back ? 'hold' : 'idle', holdR: back ? R(-12, -100, 24, 160, '#e0a840', { r: 12, sw: 4 }) : undefined });
    if (back) s += S.clockFace(540, 520, 100, u, 4) + PopAt(u, sh.w('trois heures') - 0.1, 540, 700, Tx(0, 0, '+3 H', 90, '#ff6b6b', { stroke: INK, sw: 9 }));
    return s; } },
  // 11 · « Tu as joué au foot, fait deux maquis et dit bonjour à tout Abidjan. »  three quick vignettes
  { at: 'Tu as joué', cam: { from: [540, 960, 1.0], to: [540, 960, 1.0] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    const pan = (i, y, inner, t0) => { const k = pop(u, t0, 0.3); return k > 0 ? G(`translate(540,${y}) scale(${k}) translate(-540,${-y})`, `<clipPath id="pn${i}"><rect x="90" y="${y - 260}" width="900" height="520" rx="30"/></clipPath><g clip-path="url(#pn${i})">${inner}</g>` + R(90, y - 260, 900, 520, 'none', { r: 30, sw: 8 })) : ''; };
    s += pan(0, 420, R(0, 160, 1080, 520, '#5cc46b', { stroke: false }) + Li('M90,560H990', '#ffffff', 6) + ch(A.k, { x: 420, y: 640, scale: 1.8, t: u * 2, expr: 'joy', pose: 'run' }) + S.ball(660, 600, 0.9, u * 300), sh.w('foot') - 0.2);
    s += pan(1, 980, R(0, 720, 1080, 520, '#ffd27a', { stroke: false }) + Tx(300, 820, 'MAQUIS', 60, '#e53935', { stroke: INK, sw: 6 }) + ch(A.k, { x: 380, y: 1200, scale: 1.8, t: u, expr: 'love', pose: 'sit', shadow: false }) + R(500, 1110, 420, 30, '#a0703f', { sw: 4 }) + attieke(620, 1105, 0.7) + alloco(820, 1105, 0.7), sh.w('deux maquis') - 0.2);
    s += pan(2, 1540, R(0, 1280, 1080, 520, '#bfe6ff', { stroke: false }) + R(0, 1640, 1080, 200, '#c9b79c', { stroke: false }) + ch(A.k, { x: 300, y: 1760, scale: 1.8, t: u, expr: 'joy', pose: 'wave' }) + crowd(u, [[1760, 1.6, 3, 540, 900]], 340, { expr: 'joy', pose: 'wave' }), sh.w('bonjour') - 0.2);
    return s; } },
  // 12 · « À 11 ans, à chaque match des Éléphants, la maison tremble. Les voisins crient. Le chien crie. »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 980, 1.04], shake: 10 }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#f77f00' });
    s += tv(540, 620, 1.0, pitchTV(u % 1.2, false));
    const orange = (i) => ({ ...pp(400 + i), top: { type: 'tee', color: '#f77f00', emblem: 'star', emblemColor: '#ffffff' } });
    s += crowd(u, [[1300, 1.55, 6, 60, 1020]], 400, { app: (i) => orange(i), expr: 'laugh', pose: (k) => (Math.floor(u * 3) + k) % 2 ? 'cheer' : 'hold_up' });
    s += ch(A.k, { x: 540, y: 1460, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' });
    return s; } },
  // 13 · « Toi, tu pleures quand ils perdent aux tirs au but. »
  { at: 'Toi tu pleures', cam: { from: [540, 900, 1.15], to: [540, 920, 1.25] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#f77f00' }) + tv(540, 560, 0.9, pitchTV(u, true));
    s += ch(A.k, { x: 540, y: 1400, scale: 2.1, t: u, expr: 'cry', pose: 'cry' });
    s += PopAt(u, sh.w('tirs au but'), 820, 420, Tx(0, 0, 'RATÉ…', 70, '#ffffff', { stroke: INK, sw: 8 }));
    return s; } },
  // 14 · « À 13 ans, tu dis : ma mère, je suis fatigué. »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += ch(A.t, { x: 360, y: 1300, scale: 2.0, t: u, expr: 'sleepy', pose: 'sit', tilt: 8 }) + ch(A.mere, { x: 800, y: 1310, scale: 1.9, t: u, expr: 'neutral', pose: 'cross', flip: true });
    s += PopAt(u, sh.w('ma mère') - 0.1, 380, 640, bubble('Je suis fatigué…', 0.8));
    return s; } },
  // 15 · « Elle te répond : y'a pas fatigue ici. Va puiser l'eau. »
  { at: 'Elle te répond', cam: { from: [640, 940, 1.15], to: [640, 940, 1.22] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    const give = u > sh.w('Va puiser') - 0.1;
    s += ch(A.mere, { x: 800, y: 1310, scale: 1.9, t: u, expr: 'smug', pose: give ? 'present' : 'point', flip: true, talk: true }) + ch(A.t, { x: 400, y: 1300, scale: 2.0, t: u, expr: give ? 'sad' : 'shocked', pose: give ? 'hold' : 'sit', holdR: give ? bucket(0.5) : undefined });
    if (!give) s += G('translate(980,1200)', bucket(1.0));
    s += PopAt(u, sh.w('y\'a pas fatigue') - 0.1, 680, 600, bubble('Y\'a pas fatigue ici !', 0.8, 54, 80));
    return s; } },
  // 16 · « À 15 ans, tu fais ta première fête. À vingt-deux heures, »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = D.fete(u, { wall: '#3b2a5c', wall2: '#4a3570', banner: 'SOIRÉE' }) + dim(0.3);
    for (let i = 0; i < 4; i++) s += S.spotlight(150 + i * 260, -300, 1400, 120, 0.12 + 0.08 * Math.abs(sin(u * 3 + i)));
    s += crowd(u, [[1250, 1.45, 6]], 420, { age: () => 'teen', expr: 'laugh', pose: (k) => (Math.floor(u * 4) + k) % 2 ? 'cheer' : 'wave' });
    s += ch(A.tParty, { x: 540, y: 1420, scale: 1.9, t: u * 2, expr: 'laugh', pose: Math.floor(u * 4) % 2 ? 'cheer' : 'wave' }) + S.notes(860, 900, u, 4);
    s += PopAt(u, sh.w('vingt-deux heures') - 0.1, 540, 520, R(-200, -80, 400, 160, '#1d1a26', { r: 20, sw: 6 }) + Tx(0, 30, '22:00', 100, '#ff6b6b'));
    return s; } },
  // 17 · « ta mère débarque en pagne et en babouches pour te ramener à la maison »
  { at: 'ta mère débarque', cam: { from: [540, 1000, 1.0], to: [700, 940, 1.15] }, draw(u) {
    let s = D.fete(u, { wall: '#3b2a5c', wall2: '#4a3570', banner: 'SOIRÉE' }) + dim(0.15);
    s += R(820, 560, 240, 540, '#fff3c4', { stroke: false }) + ch(A.mere, { x: 940, y: 1120, scale: 1.75, t: u, expr: 'angry', pose: 'point', flip: true });
    s += crowd(u, [[1300, 1.5, 5, 40, 700]], 420, { age: () => 'teen', expr: 'shocked', pose: 'hands_face' }) + ch(A.tParty, { x: 640, y: 1440, scale: 1.9, t: 0, expr: 'scared', still: true });
    s += Tx(260, 700, '♪ ✕', 90, '#ff6b6b', { font: 'sans-serif', stroke: INK, sw: 7 });
    return s; } },
  // 18 · « Devant tout le monde. »
  { at: 'Devant tout le monde', cam: { from: [540, 1000, 1.05], to: [540, 1000, 1.1] }, draw(u) {
    let s = D.fete(u, { wall: '#3b2a5c', wall2: '#4a3570', banner: 'SOIRÉE' });
    const x = 520 + clamp(u / 1.4) * 320;
    s += crowd(u, [[1260, 1.45, 6]], 420, { age: () => 'teen', expr: 'laugh', pose: 'point' });
    s += ch(A.tParty, { x: x - 170, y: 1440, scale: 1.85, t: u * 2, expr: 'cry', pose: 'reach' }) + ch(A.mere, { x, y: 1430, scale: 1.8, t: u * 2, expr: 'serious', pose: 'run' });
    return s; } },
  // 19 · « À 17 ans, le jour de tes résultats, tout le quartier connaît ta note avant toi. »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.parc(u).replace(/#9fdc8f/g, '#e8c690').replace(/#f0dcb4/g, '#d9b98a');
    s += R(380, 640, 320, 520, '#a0703f', { r: 6, sw: 6 }) + R(400, 660, 280, 480, '#fff3c4', { stroke: false }) + ch(A.tPj, { x: 540, y: 1160, scale: 1.7, t: u, expr: 'shocked' });
    s += crowd(u, [[1380, 1.55, 7, -40, 1120]], 440, { expr: 'joy', pose: 'cheer' });
    s += PopAt(u, sh.w('ta note') - 0.2, 540, 480, bubble('14/20 !', 1.0, 70));
    return s; } },
  // 20 · « Puis arrive le jour de tes 18 ans. Tu pars faire tes études en France. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.t18, { x: 320, y: 1330, scale: 2.0, t: u, expr: 'happy', pose: 'hold' }) + S.suitcase(560, 1350, 1.0, '#f77f00') + S.globe(840, 780, 150, u * 3);
    if (u > sh.w('Tu pars') - 0.1) { const a = clamp((u - sh.w('Tu pars')) / 1.4); s += S.plane(760 + a * 200, 700 - sin(a * 3.14) * 80, 0.45, -20 + a * 40); }
    return s; } },
  // 21 · « Là-bas, il fait froid. Personne ne te dit bonjour dans la rue. »
  { at: 'Là-bas', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u) {
    let s = snowStreet(u);
    for (let i = 0; i < 3; i++) { const x = ((u * 260 + i * 420) % 1500) - 200; s += ch(pp(500 + i, 'adult', { skin: ['#f2c09c', '#d9a878', '#fde3d1'][i], top: { type: 'blazer', color: ['#4a5068', '#2b3150', '#6b7080'][i], shirt: '#ffffff', tie: false } }), { x, y: 1260, scale: 1.6, t: u * 1.5 + i, expr: 'serious', pose: 'run', flip: i % 2 === 1 }); }
    s += ch(A.tCold, { x: 540, y: 1420, scale: 2.0, t: u, expr: 'sad', pose: 'cross', tilt: sin(u * 40) * 1.5 }) + S.snow(u * 1.3, 20);
    return s; } },
  // 22 · « Et l'attiéké du supermarché n'a aucun goût. »
  { at: 'Et l\'attiéké', cam: { from: [540, 960, 1.05], to: [540, 960, 1.12] }, draw(u, sh) {
    let s = supermarket(u);
    s += ch(A.tCold, { x: 420, y: 1420, scale: 2.0, t: u, expr: u > sh.w('aucun goût') - 0.2 ? 'sad' : 'happy', pose: 'hold', holdR: G('scale(0.6)', R(-120, -60, 240, 110, '#ffffff', { r: 10, sw: 5 }) + Tx(0, 10, 'ATTIÉKÉ', 40, '#9aa3b5')) });
    s += PopAt(u, sh.w('aucun goût') - 0.1, 780, 640, Tx(0, 0, 'BOF…', 110, '#9aa3b5', { stroke: INK, sw: 9 }));
    return s; } },
  // 23 · « Un soir, tu reçois un colis d'Abidjan. »
  { at: 'Un soir', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = studentRoom(u, 0.4);
    s += ch(A.t, { x: 330, y: 1330, scale: 2.0, t: u, expr: u > sh.w('colis') - 0.2 ? 'shocked' : 'sad', pose: 'idle' });
    s += PopAt(u, sh.w('colis') - 0.2, 760, 1260, parcel(0, 0, 0.9));
    return s; } },
  // 24 · « Dedans, de l'attiéké, du piment, et un mot de ta mère »
  { at: 'Dedans', cam: { from: [540, 1000, 1.15], to: [540, 1000, 1.25] }, draw(u, sh) {
    let s = studentRoom(u, 0.3) + dim(0.2);
    s += G('translate(540,1260) scale(1.6)', R(-200, -150, 400, 300, '#c98b55', { r: 8, sw: 6 }) + R(-180, -130, 360, 260, '#a8743c', { stroke: false }));
    s += PopAt(u, sh.w('l\'attiéké') - 0.1, 400, 1080, attieke(0, 0, 1.0)) + PopAt(u, sh.w('piment') - 0.1, 650, 1050, chili(0, 0, 1.4) + chili(50, 10, 1.2)) + PopAt(u, sh.w('un mot') - 0.1, 540, 760, S.paper(0, 0, 0.7, [['Mon fils,', 44, '#e8590c', -90]], { ruled: true }));
    return s; } },
  // 25 · « mon fils, pars aussi loin que tu veux, ici on t'attend toujours. »
  { at: 'mon fils', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    s += S.paper(540, 900, 2.0, [['Mon fils,', 46, '#e8590c', -130], ['pars aussi loin', 32, INK, -50], ['que tu veux,', 32, INK, 0], ['ici on t\'attend', 32, INK, 50], ['toujours.', 32, INK, 100], ['Maman ♥', 34, '#e53935', 160]], { ruled: true, rot: -2 });
    for (let i = 0; i < 4; i++) { const a = (u * 0.4 + i / 4) % 1; s += S.realHeart(300 + i * 160, 1500 - a * 300, 0.9, 1 - a); }
    return s; } },
  // 26 · « Tu appelles la maison en visio. Tout le quartier est là, devant l'écran. Ils dansent pour toi. »
  { at: 'Tu appelles', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.phoneUI(u);
    const inner = D.parc(u).replace(/#9fdc8f/g, '#e8c690') + S.bunting(320, CIV, u) + crowd(u, [[1250, 1.35, 6, 120, 960], [1420, 1.55, 5, 160, 920]], 600, { expr: 'laugh', pose: (k) => u > sh.w('Ils dansent') - 0.2 ? ((Math.floor(u * 4) + k) % 2 ? 'cheer' : 'wave') : 'wave' });
    s += `<clipPath id="ph"><rect x="140" y="200" width="800" height="1520" rx="60"/></clipPath><g clip-path="url(#ph)">${inner}</g>` + R(140, 200, 800, 130, '#009e60', { r: 60, stroke: false, op: 0.9 }) + Tx(540, 285, 'Maison Abidjan', 50, '#ffffff');
    if (u > sh.w('Ils dansent') - 0.2) s += S.notes(760, 900, u, 4);
    return s; } },
  // 27 · « Et pour la première fois de ta vie, tu comprends qu'Abidjan ne t'a jamais vraiment laissé partir. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 980, 1.05], to: [540, 920, 1.18] }, draw(u) {
    let s = studentRoom(u, 0.45) + S.spotlight(540, 600, 1400, 260, 0.25);
    s += ch(A.t, { x: 540, y: 1360, scale: 2.1, t: u, expr: 'love', pose: 'hold', holdR: G('scale(0.42)', S.phone({ screenColor: '#ffd27a' })) });
    const cols = ['#f77f00', '#ffffff', '#009e60'];
    for (let i = 0; i < 9; i++) { const a = (u * 0.35 + i / 9) % 1; s += G(`translate(${150 + i * 95 + sin(a * 6 + i) * 20},${1050 - a * 600}) scale(${0.9 + (i % 3) * 0.2})`, `<g opacity="${Math.min(1, (1 - a) * 2).toFixed(2)}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', cols[i % 3], { sw: 4.5 })}</g>`); }
    s += S.confetti(u, 40);
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'cheer', at: 'coupé-décalé', gain: -30 },
    { shot: 3, name: 'pop', at: 'petit déjeuner', gain: -26 }, { shot: 3, name: 'pop', at: 'au déjeuner', gain: -26 }, { shot: 3, name: 'pop', at: 'dîner', gain: -26 },
    { shot: 4, name: 'pop', at: 0.3, gain: -26 },
    { shot: 5, name: 'pop', at: 'La voisine', gain: -28 }, { shot: 6, name: 'pop', at: 0.1, gain: -28 }, { shot: 7, name: 'horn', at: 0.15, gain: -26 },
    { shot: 8, name: 'pop', at: 'on dit quoi', gain: -26 },
    { shot: 10, name: 'knock', at: 'trois heures', gain: -30 },
    { shot: 11, name: 'whoosh', at: 'foot', gain: -28 }, { shot: 11, name: 'whoosh', at: 'deux maquis', gain: -28 }, { shot: 11, name: 'whoosh', at: 'bonjour', gain: -28 },
    { shot: 12, name: 'cheer', at: 0, gain: -24 }, { shot: 12, name: 'boom', at: 0.4, gain: -30 },
    { shot: 13, name: 'boom', at: 'tirs au but', gain: -28 },
    { shot: 14, name: 'pop', at: 'ma mère', gain: -28 }, { shot: 15, name: 'pop', at: 'y\'a pas fatigue', gain: -26 }, { shot: 15, name: 'knock', at: 'Va puiser', gain: -28 },
    { shot: 16, name: 'pop', at: 'vingt-deux heures', gain: -26 }, { shot: 17, name: 'crack', at: 0, gain: -28 },
    { shot: 18, name: 'cheer', at: 0.3, gain: -32 },
    { shot: 19, name: 'cheer', at: 0.1, gain: -28 },
    { shot: 20, name: 'whoosh', at: 'Tu pars', gain: -28 }, { shot: 21, name: 'wind', at: 0, gain: -28 },
    { shot: 23, name: 'knock', at: 'colis', gain: -26 }, { shot: 24, name: 'sparkle', at: 'un mot', gain: -28 },
    { shot: 26, name: 'ding', at: 0.05, gain: -28 }, { shot: 26, name: 'cheer', at: 'Ils dansent', gain: -28 },
    { shot: 27, name: 'cheer', at: 0.1, gain: -32 }, { shot: 27, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
