// « Voici Emmanuel » — satirical format, 12 shots, 2D reference style, ~92.6 s.
// Cartoon caricature, public verified facts only (see script_annote.md), no party logo or name on screen.
// render: node director/engine2d/render_film.js projects/emmanuel_voici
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
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], hr: p.hry * k }; };
const INK = '#2b2421';
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56, fg = '#ffffff', w = 460) => R(-w / 2, -54, w, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, fg, { stroke: INK, sw: 6 });
const stamp = (txt, col = '#ef4135', size = 54, rot = -10) => G(`rotate(${rot})`, R(-txt.length * size * 0.36 - 30, -size * 0.85, txt.length * size * 0.72 + 60, size * 1.5, 'none', { r: 16, stroke: col, sw: 10 }) + Tx(0, size * 0.32, txt, size, col));
const plain = (bg = '#e9eef5', floor = '#c9c2b4') => R(-300, -300, 1680, 2600, bg, { stroke: false }) + R(-300, 1100, 1680, 1400, floor, { stroke: false }) + Li('M-300,1100H1380', INK, 5);

// ------------------------------------------------------------------ cast
const EM = { gender: 'm', age: 'adult', skin: '#f7d2b6', hair: { style: 'side_part', color: '#7a5a3a' }, top: { type: 'suit', color: '#1f2a52', tie: '#0b1a3a' }, bottom: { type: 'pants', color: '#1f2a52' }, shoes: '#1b1b1b' };
const A = {
  e: EM,
  eYoung: { ...EM, hair: { style: 'side_part', color: '#6a4a2a' } },
  eSun: { ...EM, accessory: 'sunglasses' },
  banker: { ...EM, top: { type: 'suit', color: '#2b2b2b', tie: '#7b3fe4' } },
  pm: (i) => ({ gender: i === 3 ? 'f' : 'm', age: i === 1 ? 'old' : 'adult', skin: ['#fde3d1', '#f2c09c', '#f7d2b6', '#fde3d1', '#f2c09c'][i % 5], hair: { style: ['side_part', 'bald', 'short', 'bob', 'buzz'][i % 5], color: ['#3b2314', '#e0e0e0', '#5d3a1a', '#bdbdbd', '#1b1210'][i % 5] }, accessory: i === 2 ? 'glasses' : 'none', top: { type: 'suit', color: ['#2b3150', '#4a5068', '#1b1b1b', '#3a3f4d', '#2b3150'][i % 5], tie: ['#ef4135', '#0055a4', '#7b3fe4', false, '#3dc9a5'][i % 5] }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' }),
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'locs', 'bob', 'ponytail', 'long', 'side_part'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#bdbdbd'];
const SK = ['#fde3d1', '#f2c09c', '#d9a878', '#b0703f', '#8a5232', '#5e3620'];
function pp(i, age = 'adult', o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long'].includes(st);
  return { age, gender: fem ? 'f' : 'm', skin: SK[Math.floor(r(2) * SK.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: !fem && r(9) < 0.35, accessory: r(10) < 0.2 ? 'glasses' : 'none',
    top: { type: r(4) < 0.6 ? 'hoodie' : 'tee', color: o.color || '#7fd3ff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b' };
}
const crowd = (u, rows, seed, o = {}) => { let s = '', k = 0; for (const [y, sc, n, x0, x1] of rows) for (let i = 0; i < n; i++) { const x = x0 + i * (x1 - x0) / Math.max(1, n - 1); s += ch(pp(seed + k, 'adult', { color: o.color }), { x, y, scale: sc, t: u + k * 0.6, expr: o.expr || 'happy', pose: o.pose, flip: o.flip !== undefined ? o.flip : x > 540, shadow: false }); k++; } return s; };

// ------------------------------------------------------------------ props & decors
const RED = '#ff6b6b', BLUE = '#5b8def';
const halves = () => R(-300, -300, 840, 2600, '#ffd6d6', { stroke: false }) + R(540, -300, 840, 2600, '#d6e4ff', { stroke: false }) + R(-300, 1100, 840, 1400, '#f2b8b8', { stroke: false }) + R(540, 1100, 840, 1400, '#b8ccf2', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + Li('M540,-300V2300', INK, 6, ' stroke-dasharray="20 16"');
const signpost = (x, y, txt, dir, col) => Li(`M${x},${y}V${y - 420}`, '#8d5a34', 14) + G(`translate(${x},${y - 380})`, Pa(dir < 0 ? 'M-230,-50H170V50H-230L-280,0Z' : 'M-170,-50H230L280,0L230,50H-170Z', col, { sw: 6 }) + Tx(0, 18, txt, 48, '#ffffff', { stroke: INK, sw: 5 }));
const briefcase = (k = 1) => G(`scale(${k})`, R(-70, -50, 140, 100, '#5a3218', { r: 10, sw: 5 }) + R(-24, -70, 48, 24, 'none', { r: 8, stroke: INK, sw: 5 }) + Tx(0, 18, '$', 50, '#ffd23f'));
const crosswalk = () => { let s = R(-300, -300, 1680, 1400, '#cfe8ff', { stroke: false }); for (let i = 0; i < 4; i++) s += R(-260 + i * 380, 300, 300, 800, ['#f2d7b0', '#e9c49a', '#d8c3a5', '#f2d7b0'][i], { sw: 5 }) + [...Array(4)].map((_, r) => R(-210 + i * 380 + (r % 2) * 120, 360 + Math.floor(r / 2) * 260, 80, 140, '#bfe6ff', { sw: 3 })).join(''); s += R(-300, 1100, 1680, 1400, '#5a5f6e', { stroke: false }) + Li('M-300,1100H1380', INK, 5); for (let i = 0; i < 6; i++) s += R(-200 + i * 230, 1250, 130, 420, '#ffffff', { stroke: false, op: 0.9 }); return s; };
const bill = (x, y, rot) => G(`translate(${x},${y}) rotate(${rot})`, R(-60, -30, 120, 60, '#8fd18f', { r: 6, sw: 4 }) + Ci(0, 0, 16, '#c8f0c8', { sw: 3 }) + Tx(0, 10, '€', 26, '#2f6b2f'));
const gaulois = (k = 1) => G(`scale(${k})`, Pa('M-120,0Q-120,-140 0,-150Q120,-140 120,0Z', '#b0b6c2', { sw: 6 }) + R(-140, -10, 280, 34, '#8a8f99', { r: 10, sw: 5 }) + Pa('M-110,-70Q-200,-150 -180,-230Q-140,-150 -90,-110Z', '#ffffff', { sw: 5 }) + Pa('M110,-70Q200,-150 180,-230Q140,-150 90,-110Z', '#ffffff', { sw: 5 }) + Pa('M-80,60Q-40,30 0,50Q40,30 80,60Q50,90 0,70Q-50,90 -80,60Z', '#e0a040', { sw: 4 }));
const bigButton = (pressed = 0) => El(0, 40, 200, 60, '#5a5f6e', { sw: 6 }) + El(0, 10 + pressed * 20, 160, 70, '#ef4135', { sw: 6 }) + El(-40, -10 + pressed * 20, 50, 18, '#ffffff', { stroke: false, op: 0.5 }) + Tx(0, 24 + pressed * 20, '49.3', 56, '#ffffff', { stroke: INK, sw: 5 });
const parcel = (txt) => R(-80, -60, 160, 120, '#c98b55', { r: 6, sw: 5 }) + Li('M0,-60V60', '#8d5a34', 6) + Tx(0, 14, txt, 40, '#ffffff', { stroke: INK, sw: 5 });
const hemicycle = (fizz = 0) => {
  let s = R(-300, -300, 1680, 2600, '#7a2230', { stroke: false }) + R(-300, -300, 1680, 500, '#5a1822', { stroke: false });
  const op = (1 - fizz).toFixed(2);
  let rows = ''; for (let r = 0; r < 4; r++) rows += Pa(`M${-200 - r * 60},${560 + r * 190}Q540,${380 + r * 190} ${1280 + r * 60},${560 + r * 190}`, 'none', { stroke: '#b23a48', sw: 70 });
  s += `<g opacity="${op}">${rows}</g>` + R(330, 160, 420, 120, '#d9b45a', { r: 10, sw: 6 }) + Tx(540, 236, 'ASSEMBLÉE', 52, INK);
  return s;
};
const fizzBubbles = (u, n = 26) => { let s = ''; for (let i = 0; i < n; i++) { const a = (u * 0.8 + i / n) % 1; s += Ci(((i * 137) % 1100) - 10, 1400 - a * 1100, 10 + (i % 4) * 8, '#ffffff', { stroke: '#ffffff', sw: 3, op: 0.7 * (1 - a) }); } return s; };
const conveyor = (u) => { let s = R(-300, 1180, 1680, 90, '#5a5f6e', { sw: 6 }); for (let i = 0; i < 14; i++) s += Ci(-260 + i * 120 + ((u * 120) % 120), 1225, 26, '#9aa3b5', { sw: 4 }); return s; };
const chrono = (txt, col = '#3dff8a') => R(-170, -80, 340, 160, '#1d1a26', { r: 24, sw: 6 }) + Tx(0, 30, txt, 84, col);
const plane = () => { let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false }) + R(-300, 1300, 1680, 1200, '#9aa3b5', { stroke: false }) + Li('M-300,1300H1380', INK, 5);
  s += Pa('M-300,200H1000Q1300,200 1380,500V900H-300Z', '#ffffff', { sw: 7 }) + R(-300, 560, 1680, 40, '#0055a4', { stroke: false }) + [...Array(4)].map((_, i) => Ci(-100 + i * 160, 420, 36, '#8fd8ff', { sw: 4 })).join('');
  s += R(520, 280, 340, 620, '#2b2d4f', { r: 20, sw: 7 });
  for (let i = 0; i < 6; i++) s += R(500 + i * 10, 900 + i * 70, 380, 70, '#d9dde6', { sw: 4 });
  return s; };
const replayBar = (p) => R(140, 1660, 800, 110, '#1d1a26', { r: 30, sw: 5, op: 0.9 }) + R(260, 1708, 520, 14, '#555', { r: 7, stroke: false }) + R(260, 1708, 520 * p, 14, '#ef4135', { r: 7, stroke: false }) + Ci(260 + 520 * p, 1715, 18, '#ffffff', { sw: 3 }) + Tx(200, 1735, '↺', 56, '#ffffff') + Tx(860, 1732, '×0,25', 36, '#ffd23f');
const davos = (u) => { let s = R(-300, -300, 1680, 2600, '#bfe0ff', { stroke: false }) + Pa('M-300,1000L120,380L360,700L620,300L900,650L1380,420V1100H-300Z', '#e9eef5', { sw: 6 }) + Pa('M120,380L60,480L180,480ZM620,300L555,410L690,410Z', '#ffffff', { sw: 4 }); s += R(-300, 1100, 1680, 1400, '#f4f7fb', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + S.snow(u, 35); return s + R(360, 160, 360, 110, '#1f2a52', { r: 14, sw: 6 }) + Tx(540, 236, 'DAVOS', 64, '#ffffff'); };
const priceTag = (txt) => G('rotate(-10)', Pa('M-160,-60H140L200,0L140,60H-160Z', '#ffd23f', { sw: 6 }) + Ci(150, 0, 12, '#ffffff', { sw: 4 }) + Tx(-10, 22, txt, 64, INK));
const shades = (app, x, y, k) => { const a = AN(app, x, y, k), [hx, hy] = a.head, r = a.hr; return G(`translate(${hx},${hy - r * 0.08})`, El(-r * 0.36, 0, r * 0.3, r * 0.22, '#5b8def', { sw: 5 }) + El(r * 0.36, 0, r * 0.3, r * 0.22, '#5b8def', { sw: 5 }) + Li(`M${-r * 0.08},-${r * 0.04}H${r * 0.08}`, INK, 5) + El(-r * 0.44, -r * 0.06, r * 0.1, r * 0.05, '#ffffff', { stroke: false, op: 0.8 }) + El(r * 0.28, -r * 0.06, r * 0.1, r * 0.05, '#ffffff', { stroke: false, op: 0.8 })); };
const hands = (app, x, y, k, push) => { const a = AN(app, x, y, k), [hx, hy] = a.head, r = a.hr; return G(`translate(${hx - r * (1.25 - push * 0.35)},${hy})`, Li(`M-400,40L-20,0`, '#ffb3c6', 34) + Li(`M-400,40L-20,0`, INK, 4, ' opacity="0"') + Ci(-10, -10, 34, '#fde3d1', { sw: 5 }) + Ci(-30, 40, 30, '#fde3d1', { sw: 5 })); };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · « en même temps »: split in two, red & blue
  { at: 'Voici Emmanuel Le président', cam: { from: [540, 960, 1.0], to: [540, 980, 1.12] }, draw(u, sh) {
    let s = halves() + ch(A.e, { x: 540, y: 1460, scale: 2.0, t: u, expr: 'happy', pose: 'present' });
    s += PopAt(u, sh.w('en même temps') - 0.1, 540, 420, tag('« EN MÊME TEMPS »', '#ffffff', 52, INK, 620));
    return s; } },
  // 2 · 2017: 39 years old, ex-banker; « ni de droite ni de gauche » → both sides against him
  { at: 'En 2017', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const promise = u > sh.w('Il promet') - 0.2, against = u > sh.w('Quelques années') - 0.1;
    let s = plain('#fff1d6', '#e8d9b5');
    if (!promise) {
      s += ch(A.banker, { x: 540, y: 1460, scale: 2.0, t: u, expr: 'smug', pose: 'hold', holdR: briefcase(0.45) });
      s += PopAt(u, 0.2, 260, 420, R(-130, -130, 260, 260, '#ffd23f', { r: 130, sw: 6 }) + Tx(0, 0, '39', 110, INK) + Tx(0, 70, 'ANS', 40, INK));
      s += PopAt(u, sh.w('Ancien banquier') - 0.1, 780, 420, tag('EX-BANQUIER', '#2b2b2b', 50, '#ffd23f', 420));
      s += PopAt(u, sh.w('le plus jeune') - 0.1, 540, 720, tag('PLUS JEUNE PRÉSIDENT', '#0055a4', 42, '#ffffff', 620));
      return s; }
    s = halves() + signpost(180, 1100, 'DROITE', -1, BLUE) + signpost(900, 1100, 'GAUCHE', 1, RED);
    s += ch(A.e, { x: 540, y: 1460, scale: 1.9, t: u, expr: against ? 'worried' : 'happy', pose: against ? 'shrug' : 'present' });
    if (against) { s += crowd(u, [[1420, 1.4, 3, -40, 260]], 10, { color: BLUE, expr: 'angry', pose: 'point', flip: false }) + crowd(u, [[1420, 1.4, 3, 820, 1120]], 20, { color: RED, expr: 'angry', pose: 'point', flip: true });
      s += PopAt(u, sh.w('contre lui') - 0.15, 540, 400, tag('ENFIN D\'ACCORD', '#3dc9a5', 50, '#ffffff', 520)); }
    else s += PopAt(u, sh.w('ni de droite') - 0.1, 540, 400, bubble('Ni de droite, ni de gauche !', 1.0, 52, -20));
    return s; } },
  // 3 · « Je traverse la rue, je vous trouve du travail »
  { at: 'Emmanuel aime parler', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = crosswalk();
    s += ch(A.e, { x: 330, y: 1500, scale: 1.9, t: u, expr: 'smug', pose: 'point', talk: u > sh.w('Je traverse') - 0.1 });
    s += ch(pp(40, 'adult', { color: '#e8590c' }), { x: 800, y: 1480, scale: 1.8, t: u, expr: u > sh.w('Je traverse') ? 'shocked' : 'sad', flip: true });
    s += PopAt(u, sh.w('À un chômeur') - 0.1, 800, 820, tag('CHÔMEUR', '#9aa3b5', 44, '#ffffff', 320), 0.9);
    s += PopAt(u, sh.w('Je traverse') - 0.1, 480, 520, bubble('Je traverse la rue…', 1.0, 54, -60)) + PopAt(u, sh.w('je vous trouve') - 0.1, 560, 700, bubble('…je vous trouve du travail !', 0.95, 52, -60));
    s += PopAt(u, sh.w('Je traverse') + 0.4, 840, 260, stamp('2018', '#ef4135', 60, 10));
    return s; } },
  // 4 · « pognon de dingue » + « Gaulois réfractaires »
  { at: 'Les aides sociales', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const gaul = u > sh.w('Les Français Des') - 0.1;
    let s = plain('#e7f7e7', '#cde6c8');
    if (!gaul) { for (let i = 0; i < 16; i++) { const y = ((u * 300 + i * 173) % 1600) - 300; s += bill((i * 151) % 1100 - 20, y, sin(u * 3 + i) * 40); }
      s += ch(A.e, { x: 540, y: 1480, scale: 1.95, t: u, expr: 'shocked', pose: 'hands_face' });
      s += PopAt(u, sh.w('Un pognon') - 0.1, 540, 420, tag('UN POGNON DE DINGUE', '#3dc9a5', 46, '#ffffff', 620)); return s; }
    s = plain('#f2e6cf', '#d8c3a5') + PopAt(u, sh.w('Les Français Des') - 0.1, 540, 640, gaulois(1.6));
    s += ch(A.e, { x: 300, y: 1480, scale: 1.9, t: u, expr: 'smug', pose: 'point', flip: false }) + crowd(u, [[1460, 1.45, 3, 640, 1040]], 50, { color: '#3d8bff', expr: 'angry', flip: true });
    s += PopAt(u, sh.w('réfractaires') - 0.1, 540, 260, tag('« RÉFRACTAIRES »', '#e8590c', 46, '#ffffff', 560));
    return s; } },
  // 5 · non-vaccinés: censored bubble · « pas en même temps »
  { at: 'Et aux non-vaccinés', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#eef0ff', wall2: '#dfe3ff', sofa: '#0055a4' }) + R(-300, -300, 1680, 2600, '#ffffff', { stroke: false, op: 0.15 });
    const end = u > sh.w('Le président de tous') - 0.1;
    s += ch(A.e, { x: 540, y: 1480, scale: 2.0, t: u, expr: end ? 'smug' : 'laugh', pose: end ? 'shrug' : 'point', talk: !end });
    if (!end) s += PopAt(u, sh.w('il annonce') - 0.1, 540, 520, bubble("J'ai très envie de les ★★★★★ !", 0.95, 52, 0)) + PopAt(u, sh.w('il annonce') + 0.5, 860, 260, stamp('2022', '#ef4135', 60, 10));
    else s += PopAt(u, sh.w('Le président de tous') - 0.1, 540, 420, tag('PRÉSIDENT DE TOUS', '#0055a4', 44, '#ffffff', 560)) + PopAt(u, sh.w('mais pas') - 0.1, 540, 600, stamp('PAS EN MÊME TEMPS', '#ef4135', 46, -6));
    return s; } },
  // 6 · retirement 62→64, protests, 49.3 button, express delivery
  { at: 'En 2023', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const demo = u > sh.w("Plus d'un million") - 0.1, btn = u > sh.w("Le vote à l'Assemblée") - 0.1, deliv = u > sh.w('La démocratie') - 0.1;
    let s = plain('#e9eef5', '#c9c2b4');
    if (!demo) { const n = u > sh.w('de 62') + 0.6 ? '64' : '62'; s += PopAt(u, sh.w('l\'âge') - 0.1, 540, 600, R(-260, -160, 520, 320, '#1d1a26', { r: 30, sw: 6 }) + Tx(0, 30, n, 200, n === '64' ? '#ef4135' : '#3dff8a') + Tx(0, 130, 'ÂGE DE LA RETRAITE', 34, '#ffffff'));
      s += ch(A.e, { x: 540, y: 1480, scale: 1.9, t: u, expr: 'serious', pose: 'present' }); return s; }
    if (!btn) { s = crosswalk() + crowd(u, [[1250, 1.3, 6, -40, 1120], [1480, 1.55, 5, 40, 1040]], 60, { color: '#ef4135', expr: 'angry', pose: 'hold_up' });
      ['64 ANS NON', 'RETRAITE', 'NON !'].forEach((t, i) => { s += G(`translate(${180 + i * 360},${720 + (i % 2) * 60}) rotate(${sin(u * 3 + i) * 6})`, Li('M0,60V300', '#8d5a34', 10) + R(-140, -50, 280, 110, '#ffffff', { r: 8, sw: 5 }) + Tx(0, 22, t, 40, '#ef4135')); });
      s += PopAt(u, sh.w("Plus d'un million") - 0.1, 540, 300, tag('+1 MILLION', '#ef4135', 60, '#ffffff', 460)); return s; }
    s = plain('#fff1d6', '#e8d9b5');
    if (!deliv) { const pressed = u > sh.w('Le 49.3') - 0.05 ? 1 : 0; s += G('translate(700,1000) scale(1.6)', bigButton(pressed)) + ch(A.e, { x: 330, y: 1480, scale: 1.9, t: u, expr: pressed ? 'smug' : 'neutral', pose: 'reach' });
      s += PopAt(u, sh.w("Le vote à l'Assemblée") - 0.1, 540, 360, bubble('Le vote ? Zappé.', 1.0, 56, -40)); if (pressed) s += Tx(700, 760, 'CLIC !', 90, '#ffd23f', { stroke: INK, sw: 8 }); return s; }
    const bx = -200 + clamp((u - sh.w('La démocratie')) / 1.4) * 900;
    s += G(`translate(${bx},1300)`, S.bike(0, 0, 1.2) + G('translate(-20,-280)', parcel('LOI')));
    s += ch(A.e, { x: 880, y: 1480, scale: 1.8, t: u, expr: 'happy', pose: 'wave', flip: true });
    s += PopAt(u, sh.w('livraison express') - 0.1, 540, 380, tag('LIVRAISON EXPRESS', '#e8590c', 46, '#ffffff', 560));
    return s; } },
  // 7 · June 2024 dissolution: the Assembly fizzes away; PMs on a conveyor like interns
  { at: 'En juin 2024', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const conv = u > sh.w('Résultat') - 0.1;
    if (!conv) { const fz = clamp((u - sh.w('dissout') + 0.2) / 1.6); let s = hemicycle(fz) + (fz > 0 ? fizzBubbles(u, 30) : '') + PopAt(u, sh.w('un dimanche') - 0.1, 540, 420, tag('DIMANCHE SOIR', '#1d1a26', 50, '#ffd23f', 480));
      s += ch(A.e, { x: 540, y: 1500, scale: 1.9, t: u, expr: fz > 0.3 ? 'laugh' : 'smug', pose: fz > 0 ? 'cheer' : 'point' }); return s; }
    let s = plain('#eef0ff', '#d6dbea') + conveyor(u);
    for (let i = 0; i < 5; i++) { const x = ((u * 160 + i * 260) % 1300) - 140; s += ch(A.pm(i), { x, y: 1180, scale: 1.35, t: u + i, expr: 'worried', shadow: false }) + G(`translate(${x},${1180 - 330})`, R(-90, -24, 180, 48, '#ffd23f', { r: 8, sw: 3 }) + Tx(0, 12, 'STAGIAIRE', 26, INK)); }
    s += PopAt(u, sh.w('plus de majorité') - 0.1, 540, 400, stamp('0 MAJORITÉ', '#ef4135', 60, -8));
    s += ch(A.e, { x: 860, y: 1600, scale: 1.6, t: u, expr: 'smug', pose: 'wave', flip: true });
    return s; } },
  // 8 · Barnier 3 months · Lecornu 14 hours, renamed 4 days later · « même Netflix n'oserait pas »
  { at: 'Barnier tombe', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const lec = u > sh.w('Lecornu') - 0.1, back = u > sh.w('puis il est renommé') - 0.1, nf = u > sh.w('Même Netflix') - 0.1;
    let s = plain('#eef0ff', '#d6dbea');
    if (!lec) { s += ch(A.pm(1), { x: 540, y: 1480, scale: 1.9, t: u, expr: 'shocked', pose: 'hands_face' }) + PopAt(u, 0.2, 540, 500, chrono('3 MOIS', '#ff5a5a'), 1.1); return s; }
    if (!nf) { s += ch(A.pm(0), { x: 540, y: 1480, scale: 1.9, t: u, expr: back ? 'happy' : 'sad', pose: back ? 'wave' : 'idle' });
      s += back ? PopAt(u, sh.w('puis il est renommé') - 0.1, 540, 480, tag('RENOMMÉ (+4 JOURS)', '#3dc9a5', 44, '#ffffff', 600)) : PopAt(u, sh.w('quatorze heures') - 0.1, 540, 480, chrono('14 H', '#ff5a5a'), 1.1);
      return s; }
    s = R(-300, -300, 1680, 2600, '#141414', { stroke: false }) + R(140, 360, 800, 600, '#1d1a26', { r: 20, sw: 6 }) + Tx(540, 600, 'SÉRIE', 60, '#e50914') + Tx(540, 720, 'SAISON 7', 90, '#ffffff', { stroke: INK, sw: 6 }) + Tx(540, 840, '« Matignon »', 54, '#bdbdbd');
    s += ch(A.e, { x: 540, y: 1500, scale: 1.8, t: u, expr: 'laugh', pose: 'cheer' });
    return s; } },
  // 9 · 2025 plane door: the push, « on se chamaillait », replay in slow-mo
  { at: 'En 2025', trans: 'white', cam: { from: [700, 820, 1.25], to: [700, 820, 1.35] }, draw(u, sh) {
    let s = plane();
    const t0 = sh.w('qui lui pousse') - 0.2, push = clamp((u - t0) / 0.3) * (u < t0 + 1.8 ? 1 : 0) + (u > sh.w('repasse') ? clamp(((u - sh.w('repasse')) * 0.25) % 1 * 3) : 0);
    const ex = 700, ey = 900;
    s += ch(A.e, { x: ex - push * 30, y: ey, scale: 1.35, t: u, expr: push > 0.3 ? 'shocked' : 'happy', pose: u > sh.w('Emmanuel explique') - 0.1 && u < sh.w('repasse') ? 'wave' : 'idle', tilt: -push * 14, shadow: false });
    if (push > 0) s += hands(A.e, ex - push * 30, ey, 1.35, push);
    if (u > sh.w('Emmanuel explique') - 0.1 && u < sh.w('repasse')) s += PopAt(u, sh.w('Emmanuel explique') - 0.1, 620, 440, bubble('On se chamaillait !', 0.7, 54, 40));
    if (u > sh.w('repasse') - 0.2) s += replayBar(((u - sh.w('repasse')) * 0.25) % 1);
    return s; } },
  // 10 · Davos 2026: aviator sunglasses, « for sure », 659 €
  { at: 'Et en janvier 2026', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 940, 1.1] }, draw(u, sh) {
    let s = davos(u);
    const x = 540, y = 1480, k = 2.0;
    s += ch(A.e, { x, y, scale: k, t: u, expr: 'smug', pose: u > sh.w('Il lâche') - 0.1 ? 'point' : 'idle', talk: u > sh.w('Il lâche') - 0.1 && u < sh.w('Internet') }) + shades(A.e, x, y, k);
    s += PopAt(u, sh.w('un petit vaisseau') - 0.1, 840, 520, tag('ŒIL : RAS', '#ffffff', 40, INK, 300), 0.9);
    if (u > sh.w('Il lâche') - 0.1) s += PopAt(u, sh.w('Il lâche') - 0.1, 300, 560, bubble('FOR SURE', 1.1, 64, 40));
    if (u > sh.w('Internet') - 0.1) s += S.notes(540, 700, u, 6);
    if (u > sh.w('659') - 0.2) s += PopAt(u, sh.w('659') - 0.2, 760, 900, priceTag('659 €'));
    return s; } },
  // 11 · loop: both crowds laugh together — « en même temps »
  { at: 'Voici Emmanuel Il avait', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 940, 1.12] }, draw(u, sh) {
    const laugh = u > sh.w('Mission accomplie') - 0.1;
    let s = halves();
    s += crowd(u, [[1300, 1.35, 3, -40, 330]], 10, { color: BLUE, expr: laugh ? 'laugh' : 'neutral', pose: laugh ? 'point' : undefined, flip: false }) + crowd(u, [[1300, 1.35, 3, 750, 1120]], 20, { color: RED, expr: laugh ? 'laugh' : 'neutral', pose: laugh ? 'point' : undefined, flip: true });
    s += ch(A.e, { x: 540, y: 1520, scale: 1.9, t: u, expr: laugh ? 'worried' : 'happy', pose: laugh ? 'shrug' : 'present' }) + shades(A.e, 540, 1520, 1.9);
    if (laugh) s += PopAt(u, sh.w('Mission accomplie') - 0.1, 540, 380, tag('MISSION ACCOMPLIE', '#3dc9a5', 46, '#ffffff', 560)) + PopAt(u, sh.w('en même temps') - 0.1, 540, 560, stamp('EN MÊME TEMPS', '#1f2a52', 54, -6));
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.1, gain: -28 }, { shot: 1, name: 'ding', at: 'en même temps', gain: -28 },
    { shot: 2, name: 'pop', at: 0.2, gain: -28 }, { shot: 2, name: 'cash', at: 'Ancien banquier', gain: -28 }, { shot: 2, name: 'pop', at: 'ni de droite', gain: -26 }, { shot: 2, name: 'whoosh', at: 'Quelques années', gain: -28 },
    { shot: 3, name: 'pop', at: 'Je traverse', gain: -26 }, { shot: 3, name: 'knock', at: 'je vous trouve', gain: -28 },
    { shot: 4, name: 'cash', at: 'Un pognon', gain: -26 }, { shot: 4, name: 'pop', at: 'Les Français Des', gain: -26 },
    { shot: 5, name: 'ding', at: 'emmerder', gain: -24 }, { shot: 5, name: 'knock', at: 'mais pas', gain: -26 },
    { shot: 6, name: 'pop', at: "l'âge", gain: -28 }, { shot: 6, name: 'cheer', at: "Plus d'un million", gain: -32 }, { shot: 6, name: 'boom', at: 'Le 49.3', gain: -26 }, { shot: 6, name: 'ding', at: 'La démocratie', gain: -28 },
    { shot: 7, name: 'whoosh', at: 'dissout', gain: -26 }, { shot: 7, name: 'pop', at: 'plus de majorité', gain: -26 },
    { shot: 8, name: 'boom', at: 0.2, gain: -30 }, { shot: 8, name: 'pop', at: 'quatorze heures', gain: -26 }, { shot: 8, name: 'ding', at: 'puis il est renommé', gain: -28 }, { shot: 8, name: 'riser', at: 'Même Netflix', gain: -32 },
    { shot: 9, name: 'pop', at: 'qui lui pousse', gain: -24 }, { shot: 9, name: 'whoosh', at: 'repasse', gain: -28 },
    { shot: 10, name: 'riser', at: 0.1, gain: -34 }, { shot: 10, name: 'sparkle', at: 'Il lâche', gain: -26 }, { shot: 10, name: 'cash', at: '659', gain: -26 },
    { shot: 11, name: 'cheer', at: 'Mission accomplie', gain: -30 }, { shot: 11, name: 'ding', at: 'en même temps', gain: -26 },
  ],
};
