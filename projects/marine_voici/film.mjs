// « Voici Marine » — satirical format, 13 shots, 2D reference style, ~100 s.
// Cartoon caricature, public verified facts only (see script_annote.md), no party logo or name on screen.
// render: node director/engine2d/render_film.js projects/marine_voici
import { drawCharacter as CH, drawCat, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const AN = (app, x, y, k) => { const p = proportions(app); return { head: [x, y + p.headY * k], hr: p.hry * k, feet: [x, y] }; };
const INK = '#2b2421';
const bubble = (txt, k = 0.85, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 56, fg = '#ffffff', w = 460) => R(-w / 2, -54, w, 108, col, { r: 24, sw: 6 }) + Tx(0, 20, txt, size, fg, { stroke: INK, sw: 6 });
const stamp = (txt, col = '#ef4135', size = 70, rot = -12) => G(`rotate(${rot})`, R(-txt.length * size * 0.36 - 30, -size * 0.85, txt.length * size * 0.72 + 60, size * 1.5, 'none', { r: 16, stroke: col, sw: 12 }) + Tx(0, size * 0.32, txt, size, col));
const cat = (x, y, k, t, color = '#ff9a3c') => G(`translate(${x},${y})`, drawCat({ t, scale: k, color }));
const CATC = ['#ff9a3c', '#9aa3b5', '#3a3f4d', '#f4efe6', '#c98b55'];

// ------------------------------------------------------------------ cast
const MLP = { gender: 'f', age: 'adult', skin: '#fde3d1', hair: { style: 'long', color: '#e8c86a' }, top: { type: 'blazer', color: '#1f2a52', shirt: '#ffffff', tie: false }, bottom: { type: 'pants', color: '#1f2a52' }, shoes: '#1b1b1b' };
const A = {
  m: MLP,
  mProf: { ...MLP, accessory: 'glasses' },
  pere: { age: 'old', gender: 'm', build: 'big', skin: '#f7d2b6', hair: { style: 'short', color: '#e0e0e0' }, top: { type: 'suit', color: '#2b3150', tie: '#ef4135' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' },
  juge: { age: 'old', gender: 'm', skin: '#f2c09c', hair: { style: 'bald', color: '#bdbdbd' }, accessory: 'glasses', top: { type: 'long', color: '#1b1b1b', trim: '#ffffff' }, bottom: { type: 'pants', color: '#1b1b1b' }, shoes: '#1b1b1b' },
  menage: { age: 'adult', gender: 'f', skin: '#8a5232', hair: { style: 'hijab', color: '#3dc9a5' }, top: { type: 'apron', color: '#7fd3ff', shirt: '#ffffff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  btp: { age: 'adult', gender: 'm', skin: '#b0703f', hair: { style: 'short', color: '#1b1210' }, beard: true, hat: 'cap', hatColor: '#ffd23f', top: { type: 'tee', color: '#e8590c' }, bottom: { type: 'pants', color: '#3a5a8c' }, shoes: '#5d3a1a' },
  cuisto: { age: 'adult', gender: 'm', skin: '#5e3620', hair: { style: 'buzz', color: '#1b1210' }, top: { type: 'apron', color: '#ffffff', shirt: '#ffffff' }, bottom: { type: 'pants', color: '#2b2b2b' }, shoes: '#1b1b1b' },
  aide: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'braids', color: '#1b1210' }, top: { type: 'tee', color: '#ff9ab8' }, bottom: { type: 'pants', color: '#ff9ab8' }, shoes: '#ffffff' },
  assist: (i) => ({ age: 'adult', gender: i % 2 ? 'f' : 'm', skin: ['#fde3d1', '#f2c09c', '#f7d2b6'][i % 3], hair: { style: ['side_part', 'bob', 'short'][i % 3], color: ['#3b2314', '#c0532a', '#5d3a1a'][i % 3] }, top: { type: 'blazer', color: '#2b3150', shirt: '#ffffff', tie: false, badge: true }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#1b1b1b' }),
};

// ------------------------------------------------------------------ props & decors
const broom = (k = 1) => G(`scale(${k})`, Li('M0,-120V160', '#8d5a34', 12) + Pa('M-50,160L50,160L70,260H-70Z', '#ffd23f', { sw: 5 }) + [...Array(5)].map((_, i) => Li(`M${-50 + i * 25},190L${-58 + i * 29},255`, '#c9a050', 3)).join(''));
const franceMap = (x, y, k = 1, col = '#bfe6ff') => G(`translate(${x},${y}) scale(${k})`, Pa('M-40,-260L60,-240L150,-170L250,-150L230,-40L180,40L230,160L140,250L20,230L-100,260L-160,150L-150,40L-250,-40L-200,-110L-110,-130Z', col, { sw: 7 }));
const house = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, R(-160, -220, 320, 220, '#ffe9d6', { sw: 6 }) + Pa('M-190,-210L0,-360L190,-210Z', '#c0532a', { sw: 6 }) + R(-40, -120, 80, 120, '#8d5a34', { sw: 5 }) + R(-130, -180, 60, 60, '#bfe6ff', { sw: 4 }) + R(70, -180, 60, 60, '#bfe6ff', { sw: 4 }));
const rugPile = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, [...Array(5)].map((_, i) => R(-90 + i * 8, -40 - i * 14, 160, 30, '#ffffff', { r: 3, sw: 3 })).join('') + El(0, 0, 200, 40, '#ef4135', { sw: 6 }) + Pa('M-200,0Q0,-70 200,0', 'none', { stroke: '#ffd23f', sw: 6 }));
const oldTV = (x, y, k, inner, label = '2013') => G(`translate(${x},${y}) scale(${k})`, R(-330, -250, 660, 480, '#8d5a34', { r: 30, sw: 8 }) + R(-290, -210, 480, 400, '#bfe6ff', { r: 20, sw: 6 }) + `<clipPath id="tv${label}"><rect x="-290" y="-210" width="480" height="400" rx="20"/></clipPath><g clip-path="url(#tv${label})">${inner}</g>` + Ci(250, -120, 26, '#ffd23f', { sw: 5 }) + Ci(250, -40, 26, '#ffd23f', { sw: 5 }) + Tx(250, 80, label.slice(0, 4), 40, '#ffffff', { stroke: INK, sw: 5 }) + Li('M-150,230L-200,300M150,230L200,300', INK, 10));
const court = (judge = '') => { let s = R(-300, -300, 1680, 2600, '#efe0c4', { stroke: false }) + R(-300, 1100, 1680, 1400, '#8d5a34', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
  for (let i = 0; i < 6; i++) s += R(-220 + i * 280, 200, 60, 900, '#e3cfa6', { sw: 5 });
  return s + Tx(540, 330, 'TRIBUNAL', 70, '#7a4a26') + judge + R(260, 620, 560, 300, '#7a4a26', { r: 8, sw: 6 }) + R(280, 580, 520, 60, '#5a3218', { r: 8, sw: 5 }); };
const gavel = (k = 1, t = 0) => G(`scale(${k}) rotate(${-20 + Math.abs(sin(t * 6)) * 20})`, R(-12, -10, 24, 140, '#8d5a34', { r: 6, sw: 4 }) + R(-60, -40, 120, 50, '#5a3218', { r: 10, sw: 5 }));
const poster = (x, y, k, rot = 0) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-120, -170, 240, 340, '#ffffff', { sw: 5 }) + R(-120, -170, 240, 80, '#0055a4', { stroke: false }) + Tx(0, -112, 'MARINE', 44, '#ffffff') + Ci(0, 20, 60, '#d9dde6', { sw: 3 }) + R(-120, 110, 240, 60, '#ef4135', { stroke: false }));
const door = (x, y, open = 1, sign = '') => { const w = 300 * open; return R(x - 170, y - 640, 340, 640, '#5a3218', { sw: 6 }) + R(x - 150, y - 620, w, 620, '#c98b55', { sw: 6 }) + (open > 0.4 ? Ci(x - 150 + w - 30, y - 300, 12, '#ffd23f', { sw: 3 }) : '') + (sign ? R(x - 220, y - 760, 440, 100, '#1f2a52', { r: 12, sw: 5 }) + Tx(x, y - 692, sign, 44, '#ffffff') : ''); };
const statCard = (x, y, big, label, col) => G(`translate(${x},${y})`, R(-150, -110, 300, 220, '#ffffff', { r: 24, sw: 6 }) + Tx(0, 10, big, 96, col, { stroke: INK, sw: 6 }) + Tx(0, 80, label, label.length > 14 ? 22 : 30, INK));
const firecracker = (txt) => { let s = ''; for (let i = 0; i < 10; i++) { const a = i * 0.628; s += Li(`M${Math.cos(a) * 110},${Math.sin(a) * 110}L${Math.cos(a) * 170},${Math.sin(a) * 170}`, '#ffd23f', 12); } return s + Ci(0, 0, 105, '#ef4135', { sw: 7 }) + Tx(0, 24, txt, 66, '#ffffff', { stroke: INK, sw: 6 }); };
const newspaper = (x, y, k, rot, head) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-170, -220, 340, 440, '#f7f3ea', { sw: 5 }) + Tx(0, -160, 'LE JOURNAL', 34, INK) + Li('M-150,-130H150', INK, 4) + Tx(0, -70, head, 52, '#ef4135') + [...Array(6)].map((_, i) => Li(`M-140,${0 + i * 30}H140`, '#9aa3b5', 6)).join(''));
const horns = (app, x, y, k, op = 1) => { const a = AN(app, x, y, k); const [hx, hy] = a.head, r = a.hr; return `<g opacity="${op.toFixed(2)}">` + Pa(`M${hx - r * 0.6},${hy - r * 0.8}L${hx - r * 0.85},${hy - r * 1.55}L${hx - r * 0.25},${hy - r * 0.95}Z`, '#ef4135', { sw: 5 }) + Pa(`M${hx + r * 0.6},${hy - r * 0.8}L${hx + r * 0.85},${hy - r * 1.55}L${hx + r * 0.25},${hy - r * 0.95}Z`, '#ef4135', { sw: 5 }) + '</g>'; };
const halo = (app, x, y, k, op = 1) => { const a = AN(app, x, y, k); return `<g opacity="${op.toFixed(2)}">` + El(a.head[0], a.head[1] - a.hr * 1.3, a.hr * 0.8, a.hr * 0.22, 'none', { stroke: '#ffd23f', sw: 12 }) + '</g>'; };
const box = (x, y, label, peel = 0) => R(x - 220, y - 300, 440, 300, '#c98b55', { r: 6, sw: 6 }) + Li(`M${x - 220},${y - 230}H${x + 220}`, INK, 4) + R(x - 150, y - 200, 300, 110, '#ffffff', { r: 8, sw: 5 }) + Tx(x, y - 128, label, 52, '#0055a4') + (peel ? G(`translate(${x + 120},${y - 200}) rotate(${-30 * peel})`, R(0, 0, 60, 110, '#ffe9d6', { sw: 3 })) : '');
const binder = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, R(-110, -150, 220, 300, '#4a5068', { r: 10, sw: 6 }) + R(-80, -100, 160, 70, '#f7f3ea', { r: 4, sw: 3 }) + Tx(0, -55, 'PROGRAMME', 26, INK) + Tx(0, 60, '1990', 50, '#9aa3b5') + Ci(-70, 110, 8, '#9aa3b5', { stroke: false }));
const ticket = (txt) => R(-230, -80, 460, 160, '#ffd23f', { r: 16, sw: 6 }) + Li('M-160,-80V80', INK, 4, ' stroke-dasharray="10 10"') + Tx(40, 20, txt, 46, INK);

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · broom over France… but not at home
  { at: 'Voici Marine Elle veut faire', cam: { from: [540, 960, 1.0], to: [540, 980, 1.08] }, draw(u, sh) {
    const home = u > sh.w('mais pas chez elle') - 0.1;
    let s = R(-300, -300, 1680, 2600, '#dff3ff', { stroke: false }) + R(-300, 1150, 1680, 1400, '#cfe7b5', { stroke: false }) + Li('M-300,1150H1380', INK, 5);
    s += franceMap(home ? 300 : 540, 620, home ? 0.8 : 1.15);
    s += ch(A.m, { x: home ? 300 : 540, y: 1480, scale: 1.9, t: u, expr: 'smug', pose: 'hold', holdR: G(`rotate(${sin(u * 6) * 18})`, broom(0.55)) });
    for (let i = 0; i < 3; i++) { const a = (u * 1.5 + i / 3) % 1; s += Ci(400 + i * 120 + a * 80, 1520 - a * 60, 14, '#c9a050', { stroke: false, op: 1 - a }); }
    if (home) s += PopAt(u, sh.w('mais pas chez elle') - 0.1, 830, 1200, house(0, 0, 0.9) + rugPile(0, 60, 0.9));
    return s; } },
  // 2 · 2013 on TV: « interdit d'élection, à vie »
  { at: 'En 2013', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#0055a4' });
    const prof = u > sh.w('Elle le dit') - 0.1;
    const inner = R(-300, -220, 520, 420, '#e9eef5', { stroke: false }) + CH(prof ? A.mProf : A.m, { x: -50, y: 300, scale: 1.25, t: u, expr: 'serious', pose: 'point', talk: true }) + (prof ? G('translate(110,40) rotate(-30)', R(-10, -110, 20, 220, '#ffd23f', { sw: 4 })) : '');
    s += oldTV(540, 760, 1.25, inner, '2013');
    s += PopAt(u, sh.w('Interdit') - 0.1, 540, 1170, stamp("INTERDIT D'ÉLECTION", '#ef4135', 50, -6));
    s += PopAt(u, sh.w('À vie') - 0.1, 820, 1300, stamp('À VIE', '#ef4135', 90, 6));
    return s; } },
  // 3 · twelve years later: condemned; assistants paid by Europe working for the party
  { at: 'Douze ans plus tard', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const posters = u > sh.w('Des assistants') - 0.2;
    if (!posters) {
      let s = court(CH(A.juge, { x: 540, y: 760, scale: 1.4, t: u, expr: 'serious' })) + G('translate(700,560)', gavel(1.0, u));
      s += ch(A.m, { x: 540, y: 1480, scale: 1.9, t: u, expr: 'shocked', view: 'front' });
      s += PopAt(u, sh.w('Pour détournement') - 0.1, 540, 1000, tag('DÉTOURNEMENT', '#ef4135', 50, '#ffffff', 520), 0.9);
      return s; }
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5) + R(-300, 300, 1680, 800, '#d9d2c4', { stroke: false });
    const n = Math.min(5, 1 + Math.floor((u - sh.w('Des assistants') + 0.2) * 2.5));
    [[140, 620, -4], [380, 560, 3], [620, 640, -2], [860, 580, 4], [500, 860, 2]].slice(0, n).forEach(([x, y, r]) => { s += poster(x, y, 0.85, r); });
    [[220, 1420], [540, 1440], [860, 1420]].forEach(([x, y], i) => { s += ch(A.assist(i), { x, y, scale: 1.7, t: u + i, expr: 'happy', pose: 'hold_up', flip: x > 540 }); s += G(`translate(${x},${y - 330})`, R(-70, -26, 140, 52, '#0055a4', { r: 8, sw: 3 }) + Tx(0, 12, 'EUROPE', 26, '#ffd23f')); });
    s += S.tag(540, 230, 'PAYÉS PAR L\'EUROPE', 1.1, false, '#ffffff');
    return s; } },
  // 4 · « décision politique », « tyrannie des juges », « c'était pour les autres »
  { at: 'Et là surprise', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#ffe2e2', { stroke: false }) + R(-300, 1100, 1680, 1400, '#e8c9c9', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    const others = u > sh.w("L'inéligibilité à vie") - 0.1;
    s += ch(A.m, { x: 540, y: 1480, scale: 1.95, t: u, expr: others ? 'smug' : 'angry', pose: others ? 'point' : 'cross', talk: !others, flip: others });
    if (!others) {
      s += PopAt(u, sh.w('une décision') - 0.1, 540, 560, bubble('« Décision politique ! »', 1.3, 56, 0));
      s += PopAt(u, sh.w('la tyrannie') - 0.1, 540, 860, bubble('« Tyrannie des juges ! »', 1.3, 56, 0));
    } else {
      const k = clamp((u - sh.w("L'inéligibilité à vie")) / 0.8);
      s += G(`translate(${540 + k * 320},${620 - k * 80}) rotate(${k * 40})`, stamp('À VIE', '#ef4135', 90, -8));
      s += PopAt(u, sh.w('c\'était pour les autres') - 0.1, 300, 820, R(-220, -60, 440, 120, '#ffd23f', { r: 16, sw: 6 }) + Tx(-20, 18, 'POUR LES AUTRES', 40, INK) + Pa('M190,-30L250,0L190,30Z', INK, { stroke: false }));
    }
    return s; } },
  // 5 · « préférence nationale »: French first for work, housing, benefits
  { at: 'Son grand combat', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    s += door(760, 1100, 0.5, "FRANÇAIS D'ABORD");
    s += ch(A.m, { x: 330, y: 1460, scale: 1.9, t: u, expr: 'serious', pose: 'present', talk: true });
    const t0 = sh.w("Les Français d'abord") - 0.1;
    s += PopAt(u, t0 + 0.6, 220, 260, R(-90, -70, 180, 140, '#ffffff', { r: 20, sw: 5 }) + Tx(0, 25, '💼', 70, INK)) + PopAt(u, t0 + 0.9, 540, 260, R(-90, -70, 180, 140, '#ffffff', { r: 20, sw: 5 }) + Tx(0, 25, '🏠', 70, INK)) + PopAt(u, t0 + 1.2, 860, 260, R(-90, -70, 180, 140, '#ffffff', { r: 20, sw: 5 }) + Tx(0, 25, '€', 80, '#3dc9a5', { stroke: INK, sw: 5 }));
    s += PopAt(u, sh.w('la préférence') - 0.1, 540, 480, tag('PRÉFÉRENCE NATIONALE', '#0055a4', 40, '#ffffff', 620), 0.95);
    return s; } },
  // 6 · the numbers: 4/10 domestic workers, 1/4 builders, 1/5 cooks — without them it all stops
  { at: 'Petit détail', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const grey = clamp((u - sh.w("sans eux") + 0.1) / 0.6);
    let s = R(-300, -300, 1680, 2600, '#fff6e0', { stroke: false }) + R(-300, 1100, 1680, 1400, '#e8d9b5', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    s += PopAt(u, sh.w('quatre employés') - 0.2, 185, 400, G('scale(1.02)', statCard(0, 0, '4/10', 'EMPLOYÉS DE MAISON', '#3dc9a5')));
    s += PopAt(u, sh.w("Plus d'un ouvrier") - 0.1, 540, 400, G('scale(1.02)', statCard(0, 0, '1/4', 'OUVRIERS DU BÂTIMENT', '#e8590c')));
    s += PopAt(u, sh.w("Plus d'un cuisinier") - 0.1, 895, 400, G('scale(1.02)', statCard(0, 0, '1/5', 'CUISINIERS', '#ffd23f')));
    const ppl = [[A.menage, 150, 'hold'], [A.btp, 410, 'hold_up'], [A.cuisto, 670, 'present'], [A.aide, 930, 'wave']];
    let crowdS = ''; ppl.forEach(([a, x, p], i) => { crowdS += PopAt(u, (i < 3 ? [sh.w('quatre employés'), sh.w("Plus d'un ouvrier"), sh.w("Plus d'un cuisinier")][i] : sh.w('Les chantiers')) , x, 1300, ch(a, { x: 0, y: 0, scale: 1.7, t: u + i, expr: 'happy', pose: p, flip: x > 540 })); });
    s += `<g opacity="${(1 - grey).toFixed(2)}">${crowdS}</g>`;
    if (grey > 0) s += `<g opacity="${grey.toFixed(2)}">${R(-300, -300, 1680, 2600, '#7a7f8c', { stroke: false, op: 0.55 })}${Tx(540, 900, 'TOUT S\'ARRÊTE', 84, '#ffffff', { stroke: INK, sw: 8 })}</g>`;
    return s; } },
  // 7 · she wants to close the door… they built it
  { at: 'Marine veut fermer', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    const built = u > sh.w("Mais c'est eux") - 0.1;
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    const close = built ? 0.15 : 1 - clamp((u - 0.2) / 1.2) * 0.85;
    s += door(560, 1100, close, "FRANÇAIS D'ABORD");
    s += ch(A.m, { x: 220, y: 1460, scale: 1.85, t: u, expr: 'smug', pose: 'reach' });
    if (built) { s += PopAt(u, sh.w("Mais c'est eux") - 0.1, 820, 1460, ch(A.btp, { x: 0, y: 0, scale: 1.6, t: u, expr: 'happy', pose: 'hold_up', flip: true })) + PopAt(u, sh.w("Mais c'est eux") + 0.15, 980, 1480, ch(A.menage, { x: 0, y: 0, scale: 1.5, t: u, expr: 'happy', pose: 'wave', flip: true }));
      s += PopAt(u, sh.w('construite') - 0.1, 560, 300, tag('CONSTRUITE PAR EUX', '#e8590c', 40, '#ffffff', 560)); }
    return s; } },
  // 8 · the shocking phrases: 2010, 2017, no retraction
  { at: 'Marine a aussi', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05], shake: 2 }, draw(u, sh) {
    let s = D.scene(u, { banner: 'MEETING' });
    s += ch(A.m, { x: 540, y: 960, scale: 1.7, t: u, expr: 'smug', pose: 'phone', talk: true, holdR: S.mic(1.1) });
    s += PopAt(u, sh.w('En 2010') - 0.1, 240, 420, firecracker('2010')) + PopAt(u, sh.w('En 2017') - 0.1, 840, 420, firecracker('2017'));
    if (u > sh.w('En 2017') + 0.6) [[220, 1350, -12], [540, 1420, 4], [860, 1350, 12]].forEach(([x, y, r], i) => { s += PopAt(u, sh.w('En 2017') + 0.6 + i * 0.4, x, y, newspaper(0, 0, 0.8, r, 'POLÉMIQUE')); });
    if (u > sh.w('Et à chaque polémique') - 0.1) s += dim(0.35) + PopAt(u, sh.w('Et à chaque polémique') - 0.1, 540, 760, R(-220, -80, 440, 160, '#c4c4c4', { r: 80, sw: 6 }) + Tx(0, 20, 'RETIRER', 60, '#8a8a8a') + Li('M-240,90L240,-90', '#ef4135', 14));
    return s; } },
  // 9 · image makeover: smiles, cats, father shown the door — less devil, more kittens
  { at: 'Puis elle comprend', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#ff9ab8' });
    const k = clamp((u - sh.w('Alors elle se refait')) / 1.4), pere = u > sh.w('son propre père') - 0.2, diable = u > sh.w('Moins de diable') - 0.1;
    const x = pere ? 360 : 540;
    s += ch(A.m, { x, y: 1460, scale: 1.9, t: u, expr: k > 0.5 ? 'happy' : 'smug', pose: u > sh.w('des photos') - 0.1 ? 'selfie' : 'idle' });
    s += horns(A.m, x, 1460, 1.9, diable ? 0 : 1 - k * 0.7) + halo(A.m, x, 1460, 1.9, diable ? 1 : k * 0.5);
    if (u > sh.w('des photos') - 0.1) [[200, 1530], [540, 1560]].forEach(([cx, cy], i) => { s += PopAt(u, sh.w('des photos') + i * 0.2, cx, cy, drawCat({ t: u + i, scale: 0.9, color: CATC[i] })); });
    if (pere) { const out = clamp((u - sh.w('son propre père')) / 1.2); s += door(900, 1100, 1) + `<g opacity="${(1 - out * 0.5).toFixed(2)}">${ch(A.pere, { x: 820 + out * 200, y: 1440, scale: 1.75, t: u, expr: 'angry', pose: 'hold', holdR: S.suitcase(0, 0, 0.45, '#5a3218'), flip: false })}</g>`; }
    if (diable) s += PopAt(u, sh.w('Moins de diable') - 0.1, 540, 420, tag('−😈  +🐱', '#ffffff', 64, INK, 420));
    return s; } },
  // 10 · new party name, same old programme
  { at: 'Le parti change', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false }) + R(-300, 1100, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1100H1380', INK, 5);
    const peel = clamp((u - 0.3) / 0.8), inside = u > sh.w('Mais le programme') - 0.1;
    s += G('translate(600,1250) scale(1.4) translate(-540,-1200)', box(540, 1200, peel > 0.5 ? 'NOUVEAU NOM' : 'ANCIEN NOM', 0));
    if (inside) s += PopAt(u, sh.w('Mais le programme') - 0.1, 540, 700, binder(0, 0, 1.3)) + S.dust(540, 900, u, 6);
    s += ch(A.m, { x: 180, y: 1480, scale: 1.7, t: u, expr: inside ? 'worried' : 'happy', pose: 'present' });
    return s; } },
  // 11 · appeal July 2026: condemned again, but can run — bracelet on the ankle
  { at: 'En juillet 2026', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = court(CH(A.juge, { x: 540, y: 760, scale: 1.4, t: u, expr: u > sh.w('mais la laisse') ? 'happy' : 'serious' })) + G('translate(700,560)', gavel(1.0, u));
    s += PopAt(u, sh.w('la condamne encore') - 0.1, 540, 200, tag('CONDAMNÉE EN APPEL', '#ef4135', 40, '#ffffff', 560), 0.9);
    const ok = u > sh.w('mais la laisse') - 0.1;
    s += ch(A.m, { x: 540, y: 1520, scale: 1.9, t: u, expr: ok ? 'joy' : 'worried', pose: ok ? 'cheer' : 'idle' }) + R(470, 1470, 44, 30, '#1b1b1b', { r: 6, sw: 3 }) + Ci(492, 1485, 5, '#3dff8a', { stroke: false });
    if (ok) s += PopAt(u, sh.w('mais la laisse') - 0.1, 540, 760, ticket('CANDIDATE 2027'), 1.2);
    if (u > sh.w('deuxième chance') - 0.1) s += S.sparkles(540, 760, u, 8, 300);
    return s; } },
  // 12 · loop: the 2013 list — everyone crossed out… except one
  { at: 'Voici Marine Elle voulait', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 900, 1.15] }, draw(u, sh) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#0055a4' });
    let list = R(-300, -220, 520, 420, '#f7f3ea', { stroke: false }) + Tx(-40, -160, 'INTERDITS À VIE', 40, '#ef4135');
    for (let i = 0; i < 6; i++) { const y = -100 + i * 52, me = i === 4; list += R(-240, y - 14, 300 + (i % 3) * 40, 22, '#9aa3b5', { r: 6, stroke: false }); if (!me && u > 0.6 + i * 0.25) list += Li(`M-250,${y - 3}H${80 + (i % 3) * 40}`, '#ef4135', 7); if (me && u > sh.w('sauf une') - 0.3) list += R(-250, y - 24, 340, 42, '#ffffff', { r: 10, sw: 3 }); }
    s += oldTV(540, 760, 1.25, list, '2013b');
    s += ch(A.m, { x: 540, y: 1560, scale: 1.7, t: u, expr: u > sh.w('sauf une') - 0.2 ? 'smug' : 'neutral', pose: u > sh.w('sauf une') - 0.2 ? 'shrug' : 'idle' });
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.1, gain: -28 }, { shot: 1, name: 'ding', at: 'mais pas chez elle', gain: -28 },
    { shot: 2, name: 'knock', at: 'Interdit', gain: -24 }, { shot: 2, name: 'knock', at: 'À vie', gain: -24 }, { shot: 2, name: 'pop', at: 'Elle le dit', gain: -28 },
    { shot: 3, name: 'knock', at: 0.2, gain: -24 }, { shot: 3, name: 'boom', at: 'Pour détournement', gain: -30 }, { shot: 3, name: 'pop', at: 'Des assistants', gain: -28 },
    { shot: 4, name: 'pop', at: 'une décision', gain: -26 }, { shot: 4, name: 'pop', at: 'la tyrannie', gain: -26 }, { shot: 4, name: 'whoosh', at: "L'inéligibilité à vie", gain: -26 },
    { shot: 5, name: 'pop', at: 'la préférence', gain: -26 }, { shot: 5, name: 'pop', at: "Les Français d'abord", gain: -30 },
    { shot: 6, name: 'pop', at: 'quatre employés', gain: -26 }, { shot: 6, name: 'pop', at: "Plus d'un ouvrier", gain: -26 }, { shot: 6, name: 'pop', at: "Plus d'un cuisinier", gain: -26 }, { shot: 6, name: 'rumble', at: 'sans eux', gain: -28 },
    { shot: 7, name: 'creak', at: 0.2, gain: -30 }, { shot: 7, name: 'pop', at: "Mais c'est eux", gain: -26 },
    { shot: 8, name: 'boom', at: 'En 2010', gain: -28 }, { shot: 8, name: 'boom', at: 'En 2017', gain: -28 }, { shot: 8, name: 'ding', at: 'Et à chaque polémique', gain: -30 },
    { shot: 9, name: 'sparkle', at: 'Alors elle se refait', gain: -28 }, { shot: 9, name: 'pop', at: 'des photos', gain: -28 }, { shot: 9, name: 'knock', at: 'son propre père', gain: -26 },
    { shot: 10, name: 'pop', at: 'Mais le programme', gain: -26 },
    { shot: 11, name: 'knock', at: 0.2, gain: -24 }, { shot: 11, name: 'ding', at: 'mais la laisse', gain: -28 }, { shot: 11, name: 'sparkle', at: 'deuxième chance', gain: -28 },
    { shot: 12, name: 'ding', at: 'sauf une', gain: -26 },
  ],
};
