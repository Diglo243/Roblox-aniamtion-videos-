// « Pourquoi c'est horrible de naître Congolais » (RDC) — 32 shots, 2D reference style, ~85 s.
// Country rule (CLAUDE.md): in the intro the family wears RDC-flag t-shirts + red shorts, Congolese skin tones,
// and the RDC flag hangs on the wall right behind the hero. Effects follow script_annote.md.
// render: node director/engine2d/render_film.js projects/congolais
import { drawCharacter as CH, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { chest: [x, y + (p.top + p.th * 0.62) * k], mouth: [x, y + (p.headY + p.hry * 0.6) * k], head: [x, y + p.headY * k] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const INK = '#2b2421';
const RDC = ['#007fff', '#ce1021', '#f7d618'];

// ------------------------------------------------------------------ cast (Congolese skin tones, assets/formats/pays/pays.json)
const SK = ['#5e3620', '#46281a', '#8a5232', '#6b3d22'];
const FLAGTEE = { type: 'tee', color: '#007fff', flag: 'cd' }, FLAGSHORT = { type: 'shorts', color: '#ce1021' };
const hero = (age, top, bottom) => ({ age, gender: 'm', skin: '#5e3620', hair: { style: 'short', color: '#1b1210' }, top, bottom: bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff' });
const A = {
  bebe: hero('baby', { type: 'long', color: '#ffd23f', emblem: 'star', emblemColor: '#007fff' }, { type: 'pants', color: '#ffd23f' }),
  p3: hero('baby', { type: 'shirt', color: '#ffffff', bowtie: '#ce1021' }, { type: 'shorts', color: '#1f2a52' }),
  k: hero('kid', { type: 'tee', color: '#ffd23f', emblem: 'star', emblemColor: '#007fff' }),
  kFlag: hero('kid', FLAGTEE, FLAGSHORT),
  kFlagB: { ...hero('baby', FLAGTEE, FLAGSHORT) },
  t: hero('teen', { type: 'hoodie', color: '#3d8bff' }),
  t18: hero('teen', { type: 'blazer', color: '#2b3150', shirt: '#ffffff', tie: false }),
  mere: { age: 'adult', gender: 'f', skin: '#46281a', hair: { style: 'hijab', color: '#e8590c' }, top: { type: 'dress', color: '#e8590c', stripes: '#ffd23f', sleeves: 'short' }, bottom: { type: 'skirt', color: '#e8590c' }, shoes: '#ffd23f' },
  mereF: { age: 'adult', gender: 'f', skin: '#46281a', hair: { style: 'hijab', color: '#e8590c' }, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  pere: { age: 'adult', gender: 'm', skin: '#6b3d22', hair: { style: 'short', color: '#1b1210' }, beard: true, top: { type: 'suit', color: '#ff8fb8', tie: '#ffd23f' }, bottom: { type: 'pants', color: '#ff8fb8' }, shoes: '#6f8a2e' },
  pereF: { age: 'adult', gender: 'm', skin: '#6b3d22', hair: { style: 'short', color: '#1b1210' }, beard: true, top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' },
  mamie: { age: 'old', gender: 'f', skin: '#46281a', hair: { style: 'bun', color: '#bdbdbd', tie: '#3d8bff' }, accessory: 'glasses', top: { type: 'dress', color: '#3d8bff', stripes: '#ffd23f', sleeves: 'short' }, bottom: { type: 'skirt', color: '#3d8bff' }, shoes: '#ffffff' },
  mamieJeune: { age: 'teen', gender: 'f', skin: '#46281a', hair: { style: 'puffs', color: '#1b1210' }, top: { type: 'dress', color: '#3d8bff', sleeves: 'short' }, bottom: { type: 'skirt', color: '#3d8bff' }, shoes: '#c98b55' },
  petitFrere: { age: 'baby', gender: 'm', skin: '#5e3620', hair: { style: 'buzz', color: '#1b1210' }, top: { type: 'tee', color: '#ffd23f' }, bottom: { type: 'shorts', color: '#1f2a52' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'afro', 'bob', 'ponytail', 'hijab'], HC = ['#1b1210', '#2a1a12', '#1b1210', '#bdbdbd'];
const PAGNE = ['#e8590c', '#3dc9a5', '#ffd23f', '#7b3fe4', '#ce1021', '#007fff', '#22b07d', '#ff6b9a'];
function fam(i, age = 'adult', o = {}) { // tontons / tatas / cousins — Congolese skin tones, colourful outfits
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'hijab'].includes(st);
  const c = PAGNE[Math.floor(r(5) * PAGNE.length)];
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: st === 'hijab' ? PAGNE[Math.floor(r(6) * 8)] : HC[Math.floor(r(3) * HC.length)] }, beard: !fem && age === 'adult' && r(9) < 0.4,
    top: fem ? { type: 'dress', color: c, stripes: PAGNE[Math.floor(r(7) * 8)], sleeves: 'short' } : (r(4) < 0.5 ? { type: 'suit', color: c, tie: '#ffd23f' } : { type: 'shirt', color: c }), bottom: fem ? { type: 'skirt', color: c } : { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b', ...o };
}
const flagFam = (i, age = 'adult') => ({ ...fam(i, age), top: FLAGTEE, bottom: FLAGSHORT, shoes: '#ffffff' });
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0 = -60, x1 = 1140] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch((o.app || fam)(seed + k, k % 5 === 4 ? 'teen' : 'adult'), { x, y, scale: sc, t: u + k * 0.6, expr: typeof o.expr === 'function' ? o.expr(k) : (o.expr || 'happy'), pose: typeof o.pose === 'function' ? o.pose(k) : o.pose, flip: x > 540, shadow: false }); k++; } return s; };
const noteRain = (u, x, y) => S.notes(x, y, u, 5);
const counter = (txt, col) => R(-230, -64, 460, 128, '#ffffff', { r: 30, sw: 6 }) + Tx(0, 24, txt, 66, col);

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · intro: the family in RDC-flag t-shirts, the flag on the wall right behind the hero
  { at: 'Pourquoi', cam: { from: [540, 940, 1.0], to: [540, 880, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#3d8bff' }) + S.bunting(150, RDC, u);
    s += S.wallFlag(270, 330, 540, 'cd', u);
    s += ch(A.mereF, { x: 140, y: 1300, scale: 1.8, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.pereF, { x: 940, y: 1300, scale: 1.8, t: u + 1, expr: 'laugh', pose: 'cheer', flip: true });
    s += ch(flagFam(3, 'teen'), { x: 300, y: 1260, scale: 1.6, t: u + 2, expr: 'joy', pose: 'wave' }) + ch(flagFam(7, 'teen'), { x: 780, y: 1260, scale: 1.6, t: u + 3, expr: 'joy', pose: 'wave', flip: true });
    s += ch(A.kFlag, { x: 540, y: 1360, scale: 2.2, t: u, expr: 'laugh', pose: 'cheer' }) + S.confetti(u, 40);
    return s; } },
  // 2 · « À ta naissance, ton nom est tellement long qu'il ne rentre pas sur le bracelet de la maternité »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.maternite(u);
    s += ch(A.mere, { x: 760, y: 1200, scale: 1.7, t: u, expr: 'love', pose: 'present' });
    s += R(160, 1180, 460, 60, '#ffffff', { r: 20, sw: 5 }) + CH(A.bebe, { x: 380, y: 1200, scale: 1.4, t: u, expr: 'happy' });
    const k = pop(u, sh.w('bracelet') - 0.2);
    if (k > 0) { const w = 300 + clamp((u - sh.w('bracelet')) / 1.2) * 900; s += G(`translate(140,620) scale(${k})`, R(0, -50, w, 100, '#ffffff', { r: 50, sw: 6 }) + Tx(30, 18, 'KABONGO MUKENDI ILUNGA TSHIBANDA wa NGALULA…', 52, INK, { anchor: 'start' })); }
    return s; } },
  // 3 · « Prénom, post-nom, nom, et le prénom du grand-père en bonus »
  { at: 'Prénom post-nom', cam: { from: [540, 900, 1.0], to: [540, 900, 1.04] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    s += R(60, 760, 960, 260, '#ffffff', { r: 130, sw: 8 }) + Tx(540, 925, 'BÉBÉ', 110, '#c8ccd6');
    [['PRÉNOM', 'Prénom', '#3d8bff', 300], ['POST-NOM', 'post-nom', '#ce1021', 480], ['NOM', 'nom', '#22b07d', 660], ['+ GRAND-PÈRE', 'grand-père', '#ffd23f', 1250]].forEach(([lbl, w, c, y]) => { s += PopAt(u, sh.w(w) - 0.05, 540, y, R(-260, -60, 520, 120, c, { r: 24, sw: 6 }) + Tx(0, 22, lbl, 60, '#ffffff', { stroke: INK, sw: 6 })); });
    return s; } },
  // 4 · « À 3 ans, ta mère n'a jamais besoin de crier »  wedding
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u) {
    let s = D.scene(u, { banner: 'MARIAGE' }).replace('#3b2a5c', '#f6e7d8').replace('#4a3570', '#e7d3bd');
    s += crowd(u, [[1220, 1.35, 6]], 30, { expr: 'joy', pose: (k) => k % 2 ? 'cheer' : 'idle' });
    s += ch(A.mere, { x: 820, y: 1440, scale: 1.8, t: u, expr: 'serious', pose: 'sit', shadow: false });
    s += ch(A.p3, { x: 330, y: 1460, scale: 2.0, t: u * 1.6, expr: 'laugh', pose: 'cheer' });
    return s; } },
  // 5 · « Un seul regard, au milieu du mariage »  crash zoom on mum's eyes
  { at: 'Un seul regard', cam: { from: [820, 1000, 1.0], to: [820, 1010, 3.1], ease: 'crash', dur: 0.6 }, draw(u) {
    let s = D.scene(u, { banner: 'MARIAGE' }).replace('#3b2a5c', '#f6e7d8').replace('#4a3570', '#e7d3bd');
    s += ch(A.mere, { x: 820, y: 1440, scale: 1.8, t: u, expr: 'angry', pose: 'sit', shadow: false });
    if (u > 0.5) { const [hx, hy] = AN(A.mere, 820, 1440, 1.8).head; s += Li(`M${hx - 40},${hy - 10}l-60,-50M${hx + 40},${hy - 10}l60,-50`, '#ffd23f', 6) + S.lightning(hx + 50, hy - 140, 0.25); }
    return s; } },
  // 6 · « et tu sais déjà ce qui t'attend à la maison »
  { at: 'et tu sais déjà', cam: { from: [330, 1100, 1.6], to: [330, 1100, 1.7], shake: 4 }, draw(u) {
    let s = D.scene(u, { banner: 'MARIAGE' }).replace('#3b2a5c', '#f6e7d8').replace('#4a3570', '#e7d3bd');
    s += ch(A.p3, { x: 330, y: 1460, scale: 2.0, t: 0, expr: 'scared', pose: 'idle', still: true }) + Tx(500, 900, '!', 120, '#ff6b6b', { stroke: INK, sw: 10 });
    return s; } },
  // 7 · « À 5 ans, tu as quarante-sept tontons et trente-deux tatas »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 980, 1.05], to: [540, 960, 1.0] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    s += crowd(u, [[1120, 1.25, 8], [1240, 1.4, 7, -20, 1100], [1380, 1.55, 6, 0, 1080]], 50, { expr: 'happy', skip: (x, y) => y > 1300 && Math.abs(x - 540) < 120 });
    s += ch(A.k, { x: 540, y: 1460, scale: 1.75, t: u, expr: 'shocked' });
    s += PopAt(u, sh.w('quarante-sept') - 0.1, 300, 560, counter('47 TONTONS', '#007fff'), 0.9) + PopAt(u, sh.w('trente-deux') - 0.1, 780, 700, counter('32 TATAS', '#ce1021'), 0.9);
    return s; } },
  // 8 · « Aucun n'est vraiment de ta famille. Mais tous ont le droit de te gronder. »
  { at: 'Aucun n\'est', cam: { from: [540, 1000, 1.05], to: [540, 1020, 1.15] }, draw(u, sh) {
    const gr = u > sh.w('Mais tous') - 0.1;
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#e0866a' });
    s += crowd(u, [[1140, 1.3, 7], [1290, 1.5, 6, 0, 1080]], 50, { expr: gr ? 'angry' : 'happy', pose: gr ? 'point' : 'idle', skip: (x, y) => y > 1250 && Math.abs(x - 540) < 120 });
    s += ch(A.k, { x: 540, y: 1460, scale: 1.75, t: u, expr: gr ? 'scared' : 'neutral' });
    if (!gr) s += PopAt(u, 0.4, 540, 600, Tx(0, 0, '?', 150, '#ffd23f', { stroke: INK, sw: 10 }));
    return s; } },
  // 9 · « À 6 ans, à chaque fête, on te pousse au milieu du cercle. Tu danses le ndombolo mieux que les adultes. »
  { at: 'À 6 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 960, 1.12] }, draw(u, sh) {
    let s = D.parc(u) + S.bunting(120, RDC, u);
    s += crowd(u, [[1180, 1.35, 7]], 70, { expr: 'joy', pose: (k) => k % 2 ? 'cheer' : 'hold_up' });
    const dance = u > sh.w('Tu danses') - 0.2;
    s += El(540, 1430, 300, 70, '#ffd27a', { sw: 5, op: 0.9 });
    s += ch(A.k, { x: 540 + (dance ? sin(u * 9) * 30 : 0), y: 1420, scale: 2.0, t: u * 2, expr: 'laugh', pose: dance ? (Math.floor(u * 4) % 2 ? 'cheer' : 'wave') : 'idle', tilt: dance ? sin(u * 9) * 6 : 0 });
    s += crowd(u, [[1540, 1.7, 5, -40, 1120]], 80, { expr: 'laugh', pose: 'cheer' });
    if (dance) s += noteRain(u, 700, 900);
    return s; } },
  // 10 · « Et tu n'as même pas encore tes dents de devant »
  { at: 'Et tu n\'as même pas', cam: { from: [540, 1170, 3.2], to: [540, 1170, 3.45] }, draw(u) {
    let s = D.parc(u) + S.bunting(120, RDC, u);
    s += ch(A.k, { x: 540, y: 1420, scale: 2.0, t: u * 2, expr: 'laugh', pose: 'cheer' });
    const [mx, my] = AN(A.k, 540, 1420, 2.0).mouth; s += R(mx - 6, my - 9, 12, 12, '#3a0d12', { stroke: false });
    return s; } },
  // 11 · « À 8 ans, tu invites tes copains à manger. Fufu, pondu et poisson salé. »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 1060, 1.2] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(fam(90, 'kid'), { x: 200, y: 1250, scale: 1.7, t: u, expr: 'love', pose: 'sit', shadow: false }) + ch(A.k, { x: 540, y: 1240, scale: 1.75, t: u, expr: 'joy', pose: 'sit', shadow: false }) + ch(fam(91, 'kid'), { x: 880, y: 1250, scale: 1.7, t: u, expr: 'love', pose: 'sit', shadow: false });
    s += D.kitchenTable();
    s += PopAt(u, sh.w('Fufu'), 300, 1300, S.fufu(0, 0, 1)) + PopAt(u, sh.w('pondu'), 540, 1300, S.pondu(0, 0, 1)) + PopAt(u, sh.w('poisson'), 790, 1300, S.fish(0, 0, 1));
    return s; } },
  // 12 · « Depuis, ils viennent tous les dimanches. Sans être invités. »
  { at: 'Depuis', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    const n = 2 + Math.floor(clamp(u / 2.5) * 5);
    for (let i = 0; i < n; i++) s += ch(fam(90 + i, 'kid'), { x: 120 + i * 140, y: 1250, scale: 1.45, t: u + i, expr: 'love', pose: 'sit', shadow: false });
    s += D.kitchenTable() + S.fufu(300, 1300, 0.9) + S.pondu(540, 1300, 0.9) + S.fish(790, 1300, 0.9);
    const page = Math.floor(clamp(u / 0.6) * 3);
    s += G('translate(540,540)', `<g transform="rotate(${(u * 400) % 6 - 3})">` + R(-200, -150, 400, 300, '#ffffff', { r: 16, sw: 6 }) + R(-200, -150, 400, 80, '#ce1021', { r: 16, sw: 6 }) + Tx(0, -95, 'CHAQUE', 44, '#ffffff') + Tx(0, 70, 'DIMANCHE', 70, INK) + '</g>');
    if (u > sh.w('Sans être')) s += PopAt(u, sh.w('Sans être'), 540, 780, R(-220, -50, 440, 100, '#ffd23f', { r: 20, sw: 5 }) + Tx(0, 20, 'NON INVITÉS', 56, INK));
    return s; } },
  // 13 · « À 10 ans, ton père va acheter du pain en costume rose et en chaussures en croco »
  { at: 'À 10 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [600, 940, 1.08] }, draw(u, sh) {
    let s = D.parc(u);
    s += crowd(u, [[1060, 1.2, 4, 60, 1020]], 120, { expr: 'shocked' });
    const x = 220 + clamp(u / 3.6) * 500;
    s += ch(A.pere, { x, y: 1380, scale: 2.0, t: u * 1.3, expr: 'smug', pose: 'hold', holdR: R(-12, -90, 24, 150, '#e0a840', { r: 12, sw: 4 }) }) + S.sparkles(x, 1000, u, 6, 220, '#ffd23f');
    s += PopAt(u, sh.w('croco'), x + 60, 1420, R(-140, -40, 280, 80, '#6f8a2e', { r: 16, sw: 5 }) + Tx(0, 16, 'CROCO', 44, '#ffffff'));
    return s; } },
  // 14 · « Parce qu'un sapeur ne sort jamais mal habillé »
  { at: 'Parce qu\'un sapeur', cam: { from: [540, 1100, 1.6], to: [540, 980, 1.25], ease: 'out' }, draw(u, sh) {
    let s = D.parc(u) + S.spotlight(540, -300, 1380, 280, 0.35);
    s += ch(A.pere, { x: 540, y: 1380, scale: 2.1, t: u, expr: 'smug', pose: 'present' }) + S.sparkles(540, 1000, u, 8, 260, '#ffd23f');
    s += PopAt(u, sh.w('sapeur'), 540, 520, Tx(0, 0, 'SAPEUR', 140, '#ff8fb8', { stroke: INK, sw: 12 }));
    return s; } },
  // 15 · « À 12 ans, tu vas à un mariage. Tu arrives à quatorze heures. »
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = D.scene(u, { banner: 'MARIAGE' }).replace('#3b2a5c', '#f6e7d8').replace('#4a3570', '#e7d3bd');
    s += crowd(u, [[1250, 1.4, 7]], 140, { expr: 'joy' }) + ch(A.k, { x: 540, y: 1460, scale: 1.8, t: u, expr: 'happy' });
    s += PopAt(u, sh.w('quatorze heures') - 0.1, 540, 600, R(-200, -80, 400, 160, '#1d1a26', { r: 20, sw: 6 }) + Tx(0, 30, '14:00', 100, '#3dc9a5'));
    return s; } },
  // 16 · « Tu repars le lendemain matin. »  the night goes by, sunrise
  { at: 'Tu repars', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.04] }, draw(u) {
    let s = D.scene(u, { banner: 'MARIAGE' }) + dim(0.35 - clamp(u / 1.2) * 0.2, '#1b1440');
    const h = 2 + Math.floor(clamp(u / 1.1) * 4), m = Math.floor((u * 600) % 60);
    s += crowd(u, [[1250, 1.4, 7]], 140, { expr: 'sleepy' }) + ch(A.k, { x: 540, y: 1460, scale: 1.8, t: u, expr: 'sleepy' }) + Tx(700, 1080, 'Zzz', 60, '#9fd3ff', { stroke: INK, sw: 6 });
    s += R(340, 520, 400, 160, '#1d1a26', { r: 20, sw: 6 }) + Tx(540, 630, `0${h}:${String(m).padStart(2, '0')}`, 100, '#ffd23f');
    return s; } },
  // 17 · « Les discours ont duré plus longtemps que la fête »
  { at: 'Les discours', cam: { from: [540, 900, 1.15], to: [540, 880, 1.2] }, draw(u) {
    let s = D.scene(u, { banner: 'MARIAGE' }) + S.spotlight(540, -300, 900, 220, 0.3);
    s += ch(fam(150), { x: 540, y: 900, scale: 1.9, t: u, expr: 'happy', pose: 'phone', holdR: S.mic(1.1), talk: true });
    for (let i = 0; i < 3; i++) { const a = (u * 0.5 + i / 3) % 1; s += Tx(760 + i * 40, 700 - a * 300, 'bla bla', 50, '#ffffff', { stroke: INK, sw: 6, extra: ` opacity="${(1 - a).toFixed(2)}"` }); }
    s += crowd(u, [[1380, 1.6, 6]], 140, { expr: 'sleepy' });
    return s; } },
  // 18 · « À 14 ans, ton bulletin passe en conseil de famille »  video call mosaic
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false }) + R(90, 260, 900, 1180, '#1d1a26', { r: 30, sw: 8 });
    for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) { if (r === 1) continue; const x0 = 120 + c * 430, y0 = 290 + r * 380, i = r * 2 + c; s += `<clipPath id="v${i}"><rect x="${x0}" y="${y0}" width="410" height="360" rx="16"/></clipPath><rect x="${x0}" y="${y0}" width="410" height="360" rx="16" fill="${['#ffe7a8', '#d3f5c9', '#ffd6e6', '#bfe6ff'][i % 4]}"/><g clip-path="url(#v${i})">${CH(fam(160 + i), { x: x0 + 205, y: y0 + 700, scale: 2.2, t: u + i, expr: 'serious', talk: (u * 2 + i) % 3 < 1 })}</g>`; }
    s += G(`translate(540,860) scale(${0.6 + 0.4 * pop(u, sh.w('bulletin') - 0.2)})`, S.paper(0, 0, 0.9, [['BULLETIN', 44, INK, -130], ['Maths', 40, INK, -40], ['12', 160, '#e53935', 120]]));
    return s; } },
  // 19 · « Les tontons du pays appellent en visio pour commenter ton douze en maths »
  { at: 'Les tontons du pays', cam: { from: [540, 960, 1.04], to: [540, 960, 1.1] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false }) + R(90, 260, 900, 1180, '#1d1a26', { r: 30, sw: 8 });
    for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) { const x0 = 120 + c * 430, y0 = 290 + r * 380, i = r * 2 + c; s += `<clipPath id="w${i}"><rect x="${x0}" y="${y0}" width="410" height="360" rx="16"/></clipPath><rect x="${x0}" y="${y0}" width="410" height="360" rx="16" fill="${['#ffe7a8', '#d3f5c9', '#ffd6e6', '#bfe6ff', '#e9e4d8', '#ffd6a8'][i]}"/><g clip-path="url(#w${i})">${CH(fam(160 + i), { x: x0 + 205, y: y0 + 700, scale: 2.2, t: u + i, expr: i % 2 ? 'angry' : 'shocked', talk: true })}</g>`; }
    s += PopAt(u, sh.w('douze'), 540, 1560, R(-200, -70, 400, 140, '#e53935', { r: 30, sw: 6 }) + Tx(0, 30, '12 ?!', 90, '#ffffff'));
    return s; } },
  // 20 · « À 16 ans, tu dis que tu es fatigué »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += ch(A.t, { x: 380, y: 1300, scale: 2.0, t: u, expr: 'sleepy', pose: 'sit', tilt: 8 }) + ch(A.mamie, { x: 780, y: 1310, scale: 1.85, t: u, expr: 'smug', pose: 'cross', flip: true });
    s += PopAt(u, 0.4, 380, 640, S.speech(0, 0, 'Je suis fatigué…', 0.8, { size: 54 }));
    return s; } },
  // 21 · « Ta grand-mère te rappelle qu'elle faisait dix kilomètres à pied pour aller à l'école »
  { at: 'Ta grand-mère', cam: { from: [640, 940, 1.15], to: [680, 920, 1.25] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' });
    s += ch(A.mamie, { x: 780, y: 1310, scale: 1.85, t: u, expr: 'serious', pose: 'point', flip: true, talk: true }) + ch(A.t, { x: 380, y: 1300, scale: 2.0, t: u, expr: 'worried', pose: 'sit' });
    s += PopAt(u, sh.w('dix kilomètres') - 0.2, 600, 560, Ci(0, 0, 200, '#ffffff', { sw: 6 }) + Ci(-170, 210, 30, '#ffffff', { sw: 5 }) + Ci(-210, 270, 18, '#ffffff', { sw: 4 }) + Li('M-120,80L120,-40', '#9aa3b5', 18) + R(40, -120, 110, 60, '#22b07d', { r: 8, sw: 4 }) + Tx(95, -80, '10 KM', 30, '#ffffff'));
    return s; } },
  // 22 · « Sous la pluie. Avec son petit frère sur le dos. »  the memory
  { at: 'Sous la pluie', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.autoroute(u).replace('#6b7080', '#c98b55').replace('PARIS', 'ÉCOLE').replace('300 km', '10 km') + R(-300, -300, 1680, 2600, '#5a6a8a', { stroke: false, op: 0.35 });
    const back = u > sh.w('petit frère') - 0.2;
    if (back) s += CH(A.petitFrere, { x: 520, y: 1180, scale: 1.3, t: u, expr: 'joy', pose: 'cheer' });
    s += ch(A.mamieJeune, { x: 540, y: 1420, scale: 2.0, t: u * 1.2, expr: 'serious', pose: 'run' });
    s += S.rain(u, true, 120) + `<rect x="-300" y="-300" width="1680" height="2600" fill="#d8c3a0" opacity="0.18"/>`;
    return s; } },
  // 23 · « Puis arrive le jour de tes 18 ans. Tu pars étudier loin, de l'autre côté du monde. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.t18, { x: 320, y: 1330, scale: 2.0, t: u, expr: 'happy', pose: 'hold' }) + S.suitcase(560, 1350, 1.0, '#ce1021');
    s += S.globe(840, 780, 150, u * 3);
    if (u > sh.w('Tu pars')) { const a = clamp((u - sh.w('Tu pars')) / 1.5); s += S.plane(760 + a * 200, 700 - sin(a * 3.14) * 80, 0.45, -20 + a * 40); }
    return s; } },
  // 24 · « À l'aéroport, tu crois partir discrètement »
  { at: 'À l\'aéroport', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.08] }, draw(u) {
    let s = D.aeroport(u);
    s += ch(A.t18, { x: 540, y: 1420, scale: 2.1, t: u, expr: 'smug', pose: 'idle' }) + S.suitcase(720, 1430, 0.85, '#ce1021');
    s += ch(fam(200, 'adult', { top: { type: 'suit', color: '#2b3150', tie: '#3d8bff' } }), { x: 140, y: 1260, scale: 1.4, t: u, expr: 'neutral' });
    return s; } },
  // 25 · « Mais ils sont tous là. »  pull back: the whole family arrives
  { at: 'Mais ils sont tous là', cam: { from: [540, 1200, 1.6], to: [540, 1020, 0.95], ease: 'out' }, draw(u) {
    let s = D.aeroport(u);
    s += crowd(u, [[1180, 1.25, 9], [1300, 1.4, 8, -40, 1120]], 210, { expr: 'joy', pose: (k) => k % 2 ? 'cheer' : 'wave' });
    s += ch(A.t18, { x: 540, y: 1500, scale: 2.0, t: u, expr: 'shocked' }) + S.suitcase(720, 1510, 0.8, '#ce1021');
    return s; } },
  // 26 · « Ta mère. »
  { at: 'Ta mère', cam: { from: [540, 760, 1.8], to: [540, 760, 1.9] }, draw(u) { return D.aeroport(u) + ch(A.mere, { x: 540, y: 1300, scale: 1.95, t: u, expr: 'love', pose: 'wave' }); } },
  // 27 · « Ton père en costume. »
  { at: 'Ton père en costume', cam: { from: [540, 900, 1.3], to: [540, 900, 1.38] }, draw(u) { return D.aeroport(u) + ch(A.pere, { x: 540, y: 1330, scale: 2.0, t: u, expr: 'smug', pose: 'present' }) + S.sparkles(540, 960, u, 6, 240); } },
  // 28 · « Les quarante-sept tontons. Les trente-deux tatas. »
  { at: 'Les quarante-sept', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.04] }, draw(u, sh) {
    let s = D.aeroport(u) + crowd(u, [[1150, 1.2, 10], [1280, 1.35, 9, -40, 1120], [1430, 1.55, 7, 0, 1080]], 230, { expr: 'laugh', pose: 'cheer' });
    s += PopAt(u, 0.05, 300, 560, counter('47 TONTONS', '#007fff'), 0.9) + PopAt(u, sh.w('trente-deux') - 0.1, 780, 700, counter('32 TATAS', '#ce1021'), 0.9);
    return s; } },
  // 29 · « Quelqu'un a ramené une enceinte. Toute la famille danse au milieu du terminal. »
  { at: 'Quelqu\'un', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.08] }, draw(u, sh) {
    let s = D.aeroport(u);
    s += S.speaker(150, 1400, 1.0, u) + noteRain(u, 200, 900);
    const dance = u > sh.w('Toute la famille') - 0.2;
    s += crowd(u, [[1200, 1.3, 7, 280, 1100], [1380, 1.5, 5, 320, 1060]], 250, { expr: 'laugh', pose: (k) => dance ? ((Math.floor(u * 4) + k) % 2 ? 'cheer' : 'wave') : 'idle' });
    s += ch(A.t18, { x: 660, y: 1520, scale: 1.8, t: u * 2, expr: 'laugh', pose: dance ? 'cheer' : 'idle' });
    if (dance) s += S.confetti(u, 50);
    return s; } },
  // 30 · « Ta mère te glisse un sac de fufu dans la valise. »
  { at: 'Ta mère te glisse', cam: { from: [540, 1000, 1.2], to: [540, 1020, 1.35] }, draw(u, sh) {
    let s = D.aeroport(u) + dim(0.15);
    s += R(140, 1080, 800, 420, '#ce1021', { r: 30, sw: 7 }) + R(170, 1110, 740, 360, '#f4efe6', { r: 20, sw: 4 }) + Pa('M140,1080L240,820H840L940,1080Z', '#a50f1b', { sw: 7 });
    const drop = clamp((u - 0.3) / 0.8);
    s += G(`translate(540,${900 + drop * 330})`, R(-130, -100, 260, 200, '#f4efe6', { r: 30, sw: 6 }) + Tx(0, 18, 'FUFU', 64, '#e8590c')) + PopAt(u, 1.2, 700, 980, S.realHeart(0, 0, 1.6));
    s += ch(A.mere, { x: 900, y: 1500, scale: 1.7, t: u, expr: 'love', pose: 'reach', flip: true });
    return s; } },
  // 31 · « Et pour la première fois de ta vie, tu comprends que tu ne seras jamais seul. »  group hug
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 920, 1.18] }, draw(u) {
    let s = D.aeroport(u);
    s += crowd(u, [[1180, 1.3, 9], [1300, 1.45, 8, -40, 1120]], 210, { expr: 'love', pose: 'hug' });
    s += ch(A.mere, { x: 380, y: 1440, scale: 1.8, t: u, expr: 'cry', pose: 'hug' }) + ch(A.pere, { x: 700, y: 1440, scale: 1.8, t: u, expr: 'love', pose: 'hug', flip: true });
    s += ch(A.t18, { x: 540, y: 1460, scale: 1.9, t: u, expr: 'love' });
    s += S.confetti(u, 60);
    for (let i = 0; i < 8; i++) { const a = (u * 0.35 + i / 8) % 1; s += S.realHeart(150 + i * 110, 1000 - a * 600, 0.9, Math.min(1, (1 - a) * 2)); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'cheer', at: 0.05, gain: -28 },
    { shot: 2, name: 'pop', at: 'bracelet', gain: -26 },
    { shot: 3, name: 'pop', at: 'Prénom', gain: -26 }, { shot: 3, name: 'pop', at: 'post-nom', gain: -26 }, { shot: 3, name: 'pop', at: 'nom et', gain: -26 }, { shot: 3, name: 'ding', at: 'grand-père', gain: -26 },
    { shot: 5, name: 'whoosh', at: 0, gain: -26 }, { shot: 5, name: 'crack', at: 0.5, gain: -30 },
    { shot: 7, name: 'cheer', at: 0.2, gain: -34 }, { shot: 7, name: 'pop', at: 'quarante-sept', gain: -26 }, { shot: 7, name: 'pop', at: 'trente-deux', gain: -26 },
    { shot: 9, name: 'cheer', at: 'Tu danses', gain: -28 },
    { shot: 11, name: 'pop', at: 'Fufu', gain: -26 }, { shot: 11, name: 'pop', at: 'pondu', gain: -26 }, { shot: 11, name: 'pop', at: 'poisson', gain: -26 },
    { shot: 12, name: 'knock', at: 0.3, gain: -30 },
    { shot: 13, name: 'sparkle', at: 0.3, gain: -28 }, { shot: 14, name: 'sparkle', at: 'sapeur', gain: -26 },
    { shot: 15, name: 'pop', at: 'quatorze heures', gain: -26 }, { shot: 16, name: 'whoosh', at: 0.1, gain: -30 },
    { shot: 18, name: 'ding', at: 0.1, gain: -28 }, { shot: 19, name: 'pop', at: 'douze', gain: -26 },
    { shot: 21, name: 'pop', at: 'dix kilomètres', gain: -28 }, { shot: 22, name: 'wind', at: 0, gain: -32 },
    { shot: 23, name: 'whoosh', at: 'Tu pars', gain: -30 }, { shot: 24, name: 'ding', at: 0.3, gain: -30 },
    { shot: 25, name: 'cheer', at: 0.1, gain: -28 }, { shot: 28, name: 'cheer', at: 0, gain: -30 },
    { shot: 29, name: 'cheer', at: 'Toute la famille', gain: -26 },
    { shot: 30, name: 'pop', at: 1.2, gain: -26 },
    { shot: 31, name: 'cheer', at: 0.1, gain: -28 }, { shot: 31, name: 'sparkle', at: 0.4, gain: -30 },
  ],
};
