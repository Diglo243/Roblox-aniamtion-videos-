// « Pourquoi c'est horrible d'être payé au SMIC en France » — style 2 « têtes blanches », ~70 s.
// render: node director/engine2d/render_film.js projects/smic
import { drawCharacter as CH, setStyle } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';
import * as M from '../../director/engine2d/meme.js';
setStyle('meme');

const { R, Ci, El, Pa, Li, Tx } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 60 * (o.scale || 1))) + CH(app, o);
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${(p * k).toFixed(3)})`, svg) : ''; };
const INK = '#1d1a26';
const bubble = (txt, k = 1, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 50, fg = '#ffffff', w = 0) => { w = w || txt.length * size * 0.62 + 70; return R(-w / 2, -size, w, size * 2, col, { r: 24, sw: 6 }) + Tx(0, size * 0.36, txt, size, fg, { font: 'LG', stroke: fg === INK ? '#ffffff' : INK, sw: 7 }); };
const stamp = (txt, col = '#ef4135', size = 64, rot = -10) => G(`rotate(${rot})`, R(-txt.length * size * 0.34 - 30, -size * 0.85, txt.length * size * 0.68 + 60, size * 1.5, '#ffffff', { r: 16, stroke: col, sw: 10, op: 0.92 }) + Tx(0, size * 0.32, txt, size, col, { font: 'LG' }));
const room = (wall, floor) => R(-300, -300, 1680, 2600, wall, { stroke: false }) + R(-300, 1150, 1680, 1400, floor, { stroke: false }) + Li('M-300,1150H1380', INK, 5);
const card = (big, label, col = '#3dc9a5', w = 520) => R(-w / 2, -130, w, 260, '#ffffff', { r: 30, sw: 7 }) + Tx(0, 30, big, 110, col, { font: 'LG', stroke: INK, sw: 8 }) + Tx(0, 100, label, 38, INK, { font: 'LG' });

// ------------------------------------------------------------------ cast
const KEV = { gender: 'm', age: 'adult', hair: { style: 'short', color: '#4a2f1c' }, top: { type: 'tee', color: '#1f2a52' }, bottom: { type: 'pants', color: '#3a3f4d' }, shoes: '#ffffff' };
const A = {
  k18: { ...KEV, age: 'teen', top: { type: 'hoodie', color: '#9aa3b5' }, bottom: { type: 'pants', color: '#2b3150' } },
  k: KEV,
  kOld: { ...KEV, age: 'old', hair: { style: 'short', color: '#bdbdbd' }, top: { type: 'shirt', color: '#8d6e63' } },
  baby: { gender: 'f', age: 'baby', hair: { style: 'puffs', color: '#4a2f1c' }, top: { type: 'tee', color: '#ffd23f' }, bottom: { type: 'shorts', color: '#ff9ab8' }, shoes: '#ffffff' },
  girl: { gender: 'f', age: 'adult', hair: { style: 'puffs', color: '#4a2f1c' }, top: { type: 'tee', color: '#ffd23f' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  agent: { gender: 'm', age: 'adult', hair: { style: 'side_part', color: '#c0532a' }, accessory: 'glasses', top: { type: 'suit', color: '#2b2b2b', tie: '#ef4135' }, bottom: { type: 'pants', color: '#2b2b2b' }, shoes: '#1b1b1b' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'bob', 'ponytail', 'long', 'side_part', 'bald'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#bdbdbd'];
const TOPS = ['#5aa0e8', '#3dc9a5', '#ff9ab8', '#e8590c', '#7b3fe4', '#9aa3b5'];
function pp(i, age = 'adult', col) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long'].includes(st);
  return { age, gender: fem ? 'f' : 'm', hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, accessory: 'none',
    top: { type: r(4) < 0.5 ? 'hoodie' : 'tee', color: col || TOPS[Math.floor(r(5) * TOPS.length)] }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' };
}

// ------------------------------------------------------------------ props & decors
const bill = (x, y, rot, k = 1) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-70, -36, 140, 72, '#8fd18f', { r: 6, sw: 4 }) + Ci(0, 0, 20, '#c8f0c8', { sw: 3 }) + Tx(0, 12, '€', 30, '#2f6b2f', { font: 'LG' }));
const billRain = (u, n = 18) => { let s = ''; for (let i = 0; i < n; i++) { const y = ((u * 420 + i * 173) % 1900) - 250; s += bill((i * 151) % 1100 - 20, y, sin(u * 3 + i) * 50); } return s; };
const office = () => { let s = room('#e9f1fb', '#c9c2b4'); s += R(120, 300, 320, 260, '#bfe6ff', { sw: 6 }) + Li('M280,300V560M120,430H440', INK, 4) + R(680, 330, 260, 180, '#ffffff', { sw: 5 }) + Tx(810, 440, 'BIENVENUE', 36, '#3d8bff', { font: 'LG' });
  return s + R(560, 1000, 480, 40, '#8d5a34', { sw: 6 }) + R(590, 1040, 30, 200, '#8d5a34', { sw: 5 }) + R(980, 1040, 30, 200, '#8d5a34', { sw: 5 }); };
const contract = (k = 1, signed = 0) => G(`scale(${k}) rotate(-4)`, R(-120, -160, 240, 320, '#ffffff', { sw: 5 }) + Tx(0, -100, 'CDI', 60, '#3d8bff', { font: 'LG' }) + [...Array(4)].map((_, i) => Li(`M-90,${-40 + i * 34}H90`, '#9aa3b5', 5)).join('') + (signed ? Li(`M-80,120q30,-${40 * signed} 60,0t60,0`, '#1f2a52', 5) : '') + Li('M-90,130H90', INK, 2));
const wallet = (k = 1) => G(`scale(${k})`, R(-150, -100, 300, 200, '#8d5a34', { r: 24, sw: 6 }) + R(-150, -100, 300, 80, '#7a4a26', { r: 24, sw: 6 }) + Ci(110, -20, 16, '#ffd23f', { sw: 4 }));
const moth = (x, y, t) => G(`translate(${x},${y})`, El(-22, 0, 24, 14 + 8 * Math.abs(sin(t * 20)), '#d8cdb8', { sw: 3 }) + El(22, 0, 24, 14 + 8 * Math.abs(sin(t * 20)), '#d8cdb8', { sw: 3 }) + El(0, 0, 8, 20, '#8a7a64', { sw: 3 }));
const agency = () => { let s = R(-300, -300, 1680, 2600, '#cfe8ff', { stroke: false }) + R(-300, 1150, 1680, 1400, '#b8bcc6', { stroke: false }) + Li('M-300,1150H1380', INK, 5);
  s += R(40, 120, 1000, 1030, '#f2e2c4', { sw: 6 }) + R(140, 160, 800, 140, '#1f2a52', { r: 14, sw: 6 }) + Tx(540, 260, 'AGENCE IMMO', 76, '#ffd23f', { font: 'LG' });
  s += R(110, 360, 860, 560, '#bfe6ff', { sw: 6 });
  [[170, 400], [450, 400], [730, 400]].forEach(([x, y], i) => { s += R(x, y, 220, 220, '#ffffff', { sw: 4 }) + R(x + 20, y + 20, 180, 100, ['#ffd8a8', '#c9f2c9', '#ffd1e0'][i], { stroke: false }) + Tx(x + 110, y + 170, ['1 200 €', '950 €', '1 400 €'][i], 34, '#ef4135', { font: 'LG' }); });
  return s; };
const annonce = () => R(-230, -170, 460, 340, '#ffffff', { r: 16, sw: 6 }) + R(-200, -140, 400, 150, '#ffd8a8', { r: 8, stroke: false }) + Pa('M-120,0V-80L-60,-120L0,-80V0Z', '#ffffff', { sw: 4 }) + Tx(0, 60, 'STUDIO 12 m²', 44, INK, { font: 'LG' }) + Tx(0, 130, '800 € / MOIS', 52, '#ef4135', { font: 'LG' });
const compareBars = (p) => { const H = 520; const a = H * p, b = H * p * 1478 / 2400;
  return R(-260, -H, 200, H, '#ffffff', { r: 16, sw: 5, op: 0.6 }) + R(-260, -a, 200, a, '#ef4135', { r: 16, sw: 5 }) + Tx(-160, 70, 'REQUIS', 40, INK, { font: 'LG' }) + Tx(-160, -a - 24, '2 400 €', 52, '#ef4135', { font: 'LG', stroke: '#ffffff', sw: 6 }) +
    R(60, -H, 200, H, '#ffffff', { r: 16, sw: 5, op: 0.6 }) + R(60, -b, 200, b, '#3dc9a5', { r: 16, sw: 5 }) + Tx(160, 70, 'KEVIN', 40, INK, { font: 'LG' }) + Tx(160, -b - 24, '1 478 €', 52, '#2f8f6f', { font: 'LG', stroke: '#ffffff', sw: 6 }); };
const dossier = (x, y, rot) => G(`translate(${x},${y}) rotate(${rot})`, R(-170, -220, 340, 440, '#f7f3ea', { sw: 5 }) + Tx(0, -150, 'DOSSIER', 44, INK, { font: 'LG' }) + [...Array(6)].map((_, i) => Li(`M-130,${-80 + i * 40}H130`, '#9aa3b5', 6)).join(''));
const counter = (n, label) => R(-170, -110, 340, 220, '#1d1a26', { r: 24, sw: 6 }) + Tx(0, 25, String(n), 110, '#ffd23f', { font: 'LG' }) + Tx(0, 90, label, 34, '#ffffff', { font: 'LG' });
const bathroom = () => { let s = room('#d9f0f5', '#b9d8de'); for (let i = 0; i < 9; i++) for (let j = 0; j < 4; j++) s += R(-220 + i * 160, 200 + j * 160, 160, 160, 'none', { sw: 2, stroke: '#a8cfd8' });
  return s + R(820, 400, 300, 750, '#c98b55', { sw: 6 }) + R(870, 470, 200, 90, '#ffffff', { r: 10, sw: 4 }) + Tx(970, 530, 'SDB', 48, INK, { font: 'LG' }) + Ci(850, 800, 14, '#ffd23f', { sw: 4 }) + R(860, 300, 200, 70, '#ef4135', { r: 12, sw: 4 }) + Tx(960, 350, 'OCCUPÉ', 34, '#ffffff', { font: 'LG' }); };
const brush = (k = 1) => G(`scale(${k}) rotate(-30)`, R(-8, -10, 16, 120, '#3d8bff', { r: 6, sw: 3 }) + R(-12, -40, 24, 34, '#ffffff', { r: 4, sw: 3 }));
const calendar = (d, money) => R(-230, -280, 460, 520, '#ffffff', { r: 26, sw: 7 }) + R(-230, -280, 460, 120, d >= 15 ? '#ef4135' : '#3d8bff', { r: 26, sw: 7 }) + R(-230, -190, 460, 30, d >= 15 ? '#ef4135' : '#3d8bff', { stroke: false }) + Ci(-130, -280, 18, '#ffffff', { sw: 4 }) + Ci(130, -280, 18, '#ffffff', { sw: 4 }) + Tx(0, -190, 'JOUR', 50, '#ffffff', { font: 'LG' }) + Tx(0, 80, String(d), 220, d >= 15 ? '#ef4135' : INK, { font: 'LG' }) + Tx(0, 190, `COMPTE : ${money} €`, 40, money <= 0 ? '#ef4135' : '#2f8f6f', { font: 'LG' });
const shop = () => { let s = room('#fff8e6', '#e9e2d0'); for (let r = 0; r < 4; r++) { s += R(-200, 260 + r * 210, 1480, 26, '#b0b6c2', { sw: 4 });
    for (let i = 0; i < 14; i++) s += R(-180 + i * 100, 160 + r * 210, 70, 100, ['#ff6b6b', '#ffd23f', '#3dc9a5', '#5aa0e8', '#ff9ab8'][(i + r) % 5], { r: 8, sw: 3 }); }
  return s + R(140, 80, 800, 90, '#ef4135', { r: 14, sw: 5 }) + Tx(540, 145, 'SUPERMARCHÉ', 58, '#ffffff', { font: 'LG', stroke: INK, sw: 6 }); };
const cart = (k = 1) => G(`scale(${k})`, Pa('M-180,-200H200L170,0H-150Z', '#d9dde6', { sw: 6 }) + [...Array(4)].map((_, i) => Li(`M${-140 + i * 90},-190V-10`, '#9aa3b5', 4)).join('') + Li('M-180,-200L-230,-260H-280', INK, 8) + Ci(-120, 50, 30, '#2b2b2b', { sw: 4 }) + Ci(130, 50, 30, '#2b2b2b', { sw: 4 }) + R(-60, -260, 70, 80, '#ffd23f', { r: 6, sw: 4 }) + R(30, -250, 60, 70, '#f2e2b8', { r: 6, sw: 4 }));
const calc = (k = 1) => G(`scale(${k})`, R(-50, -70, 100, 140, '#2b2f3a', { r: 12, sw: 4 }) + R(-38, -58, 76, 34, '#c9f2c9', { r: 4, stroke: false }) + [...Array(6)].map((_, i) => R(-36 + (i % 3) * 26, -10 + Math.floor(i / 3) * 30, 20, 22, '#9aa3b5', { r: 4, stroke: false })).join(''));
const cheese = () => Pa('M-140,60L140,60L140,-20L-140,-80Z', '#ffd23f', { sw: 6 }) + Pa('M-140,-80L140,-20L140,-60L-60,-110Z', '#ffe27a', { sw: 6 }) + Ci(-50, 10, 18, '#e8b830', { stroke: false }) + Ci(60, 30, 14, '#e8b830', { stroke: false }) + Ci(20, -20, 10, '#e8b830', { stroke: false });
const pasta = () => R(-110, -160, 220, 300, '#3d8bff', { r: 16, sw: 6 }) + R(-80, -60, 160, 120, '#fff3a0', { r: 10, sw: 4 }) + [...Array(5)].map((_, i) => Li(`M${-60 + i * 30},-40V40`, '#e8b830', 6)).join('') + Tx(0, -100, 'PÂTES', 40, '#ffffff', { font: 'LG' });
const cross = (k = 1) => G(`scale(${k})`, Li('M-120,-120L120,120M120,-120L-120,120', '#ef4135', 30));
const check = (k = 1) => G(`scale(${k})`, Li('M-110,0L-30,80L120,-90', '#3dc9a5', 30));
const warehouse = (u) => { let s = room('#e3d9c4', '#9aa3b5'); s += [...Array(3)].map((_, r) => [...Array(4)].map((_, i) => R(-60 + i * 300, 300 + r * 220, 240, 180, '#c98b55', { r: 6, sw: 5 }) + Li(`M${60 + i * 300},${300 + r * 220}V${480 + r * 220}`, '#8d5a34', 5)).join('')).join('');
  return s + M.timer(540, 190, 70, (u * 0.25) % 1, 1, ''); };
const box = (k = 1) => G(`scale(${k})`, R(-90, -70, 180, 140, '#c98b55', { r: 6, sw: 5 }) + Li('M0,-70V70', '#8d5a34', 5));
const deckchair = () => Pa('M-160,0L-60,-260L100,-260L0,0Z', '#3dc9a5', { sw: 6 }) + Li('M-160,0L60,-120M0,0L-140,-120', '#8d5a34', 10);
const park = () => R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false }) + Ci(880, 260, 90, '#ffe066', { sw: 5 }) + R(-300, 1150, 1680, 1400, '#7fcf6a', { stroke: false }) + Li('M-300,1150H1380', INK, 5) + S.bush(100, 1170, 1) + S.bush(980, 1180, 0.9);
const doorway = () => { let s = room('#fff1d6', '#d8c3a5'); return s + R(560, 330, 420, 820, '#ffffff', { sw: 6 }) + R(580, 350, 380, 800, '#bfe6ff', { stroke: false }) + Pa('M580,1150V350L700,420V1100Z', '#c98b55', { sw: 6 }) + R(140, 360, 280, 200, '#ffd1e0', { sw: 5 }) + Tx(280, 480, '♥', 80, '#ff3b5c', { font: 'sans-serif' }); };
const flagRays = (u) => M.rays(u, '#ffffff', '#dfe8ff');

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · titre
  { at: 'Pourquoi', cam: { from: [540, 1000, 1.08], to: [540, 960, 1.0], dur: 0.6, ease: 'out' }, draw(u) {
    let s = flagRays(u) + R(-300, -300, 330, 2600, '#0055a4', { stroke: false, op: 0.85 }) + R(1050, -300, 330, 2600, '#ef4135', { stroke: false, op: 0.85 });
    s += G(`translate(${540 + sin(u * 2) * 200},${-100 + u * 380}) rotate(${u * 140})`, bill(0, 0, 0, 2.2));
    s += PopAt(u, 0.05, 540, 520, tag('POURQUOI C\'EST HORRIBLE', '#1d1a26', 54, '#ffffff')) + PopAt(u, 0.35, 540, 700, tag("D'ÊTRE PAYÉ AU SMIC", '#ef4135', 62)) + PopAt(u, 0.65, 540, 880, tag('EN FRANCE', '#0055a4', 60));
    return s; } },
  // 2 · 1 sur 10 → VOICI KEVIN
  { at: "Plus d'un salarié", cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const kev = u > sh.w('Voici Kevin') - 0.1;
    if (!kev) { let s = M.rays(u, '#e9eef5', '#d6dcea');
      for (let i = 0; i < 10; i++) { const x = 120 + (i % 5) * 210, y = i < 5 ? 900 : 1380, hi = i === 6 && u > sh.w('sur dix') - 0.1; s += (hi ? Ci(x, y - 200, 150, '#ffd23f', { stroke: false, op: 0.6 }) : '') + ch(hi ? A.k : pp(10 + i), { x, y, scale: 1.25, t: u + i, expr: hi ? 'worried' : 'neutral', shadow: false }); }
      return s + PopAt(u, sh.w('sur dix') - 0.1, 540, 260, tag('1 SALARIÉ SUR 10', '#ef4135', 64)); }
    return M.rays(u, '#ffe27a', '#ffc93f') + ch(A.k, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'happy', pose: 'wave' }) + PopAt(u, sh.w('Voici Kevin') - 0.05, 540, 330, M.title('VOICI', 'KEVIN', 0, 0, 120)); } },
  // 3 · 18 ans, premier CDI, 1478 €
  { at: 'À 18 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = office() + ch(A.k18, { x: 380, y: 1430, scale: 2.3, t: u, expr: 'happy', pose: 'reach' }) + G('translate(800,880)', contract(1, clamp((u - sh.w('signe son') ) / 0.6)));
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 18 ANS')) + PopAt(u, sh.w('Mille quatre cent') - 0.1, 540, 480, card('1 478 €', 'NET / MOIS'));
    return s; } },
  // 4 · riche… une semaine
  { at: 'Il se sent riche', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const wk = u > sh.w('Pendant exactement') - 0.1;
    if (!wk) return M.rays(u, '#ffe27a', '#ffc93f') + billRain(u) + ch(A.k18, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'laugh', pose: 'cheer' }) + PopAt(u, 0.05, 540, 300, tag('RICHE !', '#3dc9a5', 80));
    let s = room('#e9eef5', '#c9c2b4') + ch(A.k18, { x: 330, y: 1430, scale: 2.3, t: u, expr: 'sad', pose: 'hold' }) + G('translate(760,900)', wallet(1.3)) + moth(760 + sin(u * 3) * 60, 760 - (u - sh.w('Pendant exactement')) * 200, u);
    return s + PopAt(u, sh.w('Pendant exactement') - 0.05, 540, 300, counter('J+7', 'LE COMPTE EST VIDE')); } },
  // 5 · 22 ans : agence, 3x le loyer
  { at: 'À 22 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const ag = u > sh.w("L'agence lui demande") - 0.1, cmp = u > sh.w("Il n'a même pas") - 0.1;
    if (!ag) { let s = agency() + ch(A.k, { x: 300, y: 1430, scale: 2.3, t: u, expr: 'happy', pose: 'point' });
      return s + PopAt(u, 0.05, 760, 1060, M.badge(0, 0, 'À 22 ANS')) + PopAt(u, sh.w('Un studio') - 0.1, 700, 760, annonce(), 0.9); }
    let s = room('#f2e2c4', '#c9a27a') + R(-300, 1000, 1680, 60, '#8d5a34', { sw: 6 });
    if (!cmp) s += ch(A.agent, { x: 800, y: 1300, scale: 2.0, t: u, expr: 'smug', pose: 'point', flip: true, talk: true });
    s += ch(A.k, { x: cmp ? 230 : 280, y: 1430, scale: 2.3, t: u, expr: cmp ? 'shocked' : 'worried', pose: cmp ? 'hands_face' : 'idle' });
    if (!cmp) s += PopAt(u, sh.w("L'agence lui demande") + 0.2, 720, 520, bubble('3 × le loyer !', 1.05, 62, 60)) + PopAt(u, sh.w('Trois fois') - 0.1, 300, 300, tag('× 3', '#ef4135', 90));
    else s += G('translate(720,1080)', compareBars(clamp((u - sh.w("Il n'a même pas") + 0.1) / 0.6)));
    return s; } },
  // 6 · dossier refusé ×40
  { at: 'Dossier refusé', trans: 'flash', cam: { from: [540, 960, 1.1], to: [540, 960, 1.0], dur: 0.4, ease: 'out', shake: 10 }, draw(u, sh) {
    let s = M.rays(u, '#ffd1d1', '#ffb3b3');
    for (let i = 0; i < 5; i++) s += PopAt(u, i * 0.18, 300 + (i % 3) * 230, 700 + (i % 2) * 200, dossier(0, 0, (i - 2) * 8) + G('translate(0,40)', stamp('REFUSÉ', '#ef4135', 54, -14)), 0.9);
    const n = Math.min(40, Math.max(1, Math.floor((u - sh.w('Quarante fois') + 0.2) / 0.02)));
    return s + PopAt(u, sh.w('Quarante fois') - 0.15, 540, 300, counter(u > sh.w('Quarante fois') - 0.2 ? n : 1, 'REFUS'), 1.1); } },
  // 7 · 25 ans coloc
  { at: 'À 25 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = bathroom();
    for (let i = 0; i < 3; i++) s += ch(pp(40 + i), { x: 620 - i * 190, y: 1420, scale: 1.9, t: u + i, expr: i === 0 ? 'angry' : 'sleepy', pose: 'idle', flip: true, shadow: false });
    s += ch(A.k, { x: 100, y: 1440, scale: 2.0, t: u, expr: 'smug', pose: 'hold', holdR: brush(0.5), flip: true });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 25 ANS')) + PopAt(u, sh.w('Quatre personnes') - 0.1, 300, 400, tag('4 PERSONNES', '#5aa0e8', 46)) + PopAt(u, sh.w('une salle de bain') - 0.1, 400, 560, tag('1 SALLE DE BAIN', '#3dc9a5', 46)) + PopAt(u, sh.w('zéro intimité') - 0.1, 400, 720, tag('0 INTIMITÉ', '#ef4135', 50));
    return s; } },
  // 8 · 30 ans : augmentation… +34 €
  { at: 'À 30 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const non = u > sh.w('Ah non') - 0.1;
    let s = non ? room('#e9eef5', '#c9c2b4') : M.rays(u, '#c9f2c9', '#9fe09f') + S.confetti(u, 60);
    s += ch(A.k, { x: 540, y: 1430, scale: 2.4, t: u, expr: non ? 'sleepy' : 'laugh', pose: non ? 'cross' : 'cheer' });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 30 ANS'));
    if (!non) s += PopAt(u, sh.w('son salaire augmente') - 0.1, 540, 420, tag('AUGMENTATION !', '#3dc9a5', 62));
    else { s += PopAt(u, sh.w("C'est juste le SMIC") - 0.1, 540, 400, tag('LE SMIC AUGMENTE', '#5aa0e8', 50)); s += PopAt(u, sh.w('De trente-quatre') - 0.1, 540, 620, card('+34 €', 'PAR MOIS', '#2f8f6f', 460)); }
    return s; } },
  // 9 · 35 ans : une fille, couches/cantine/nounou
  { at: 'À 35 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = S.DECORS.salon(u, { wall: '#ffe9f0', wall2: '#ffd1e0', sofa: '#9aa3b5' });
    s += ch(A.k, { x: 400, y: 1430, scale: 2.3, t: u, expr: 'love', pose: 'hold' }) + ch(A.baby, { x: 470, y: 1140, scale: 1.3, t: u, expr: 'happy', pose: 'cheer', shadow: false });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 35 ANS'));
    [['COUCHES', '#5aa0e8', 'Les couches'], ['CANTINE', '#e8590c', 'la cantine'], ['NOUNOU', '#7b3fe4', 'la nounou']].forEach(([t, c, w], i) => { s += PopAt(u, sh.w(w) - 0.1, 830, 480 + i * 200, tag(t + ' −€', c, 44)); });
    return s; } },
  // 10 · le mois commence le 1er et se termine le 15
  { at: 'Chez Kevin', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const t0 = sh.w('le premier') - 0.2, t1 = sh.w('le quinze');
    const d = Math.max(1, Math.min(15, 1 + Math.floor(clamp((u - t0) / (t1 - t0)) * 14))), money = Math.round(1478 * (1 - (d - 1) / 14));
    let s = M.rays(u, d >= 15 ? '#ffd1d1' : '#e9eef5', d >= 15 ? '#ffb3b3' : '#d6dcea') + G('translate(540,600)', calendar(d, money));
    s += ch(A.k, { x: 540, y: 1480, scale: 1.8, t: u, expr: d >= 15 ? 'cry' : 'worried', pose: d >= 15 ? 'cry' : 'idle', shadow: false });
    return s; } },
  // 11 · supermarché : fromage reposé, pâtes gardées
  { at: 'Au supermarché', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = shop() + G('translate(760,1330)', cart(1.1)) + ch(A.k, { x: 380, y: 1430, scale: 2.3, t: u, expr: 'serious', pose: 'phone', holdR: calc(0.55) });
    s += PopAt(u, sh.w('il calcule tout') - 0.1, 540, 380, tag('IL CALCULE TOUT', '#1d1a26', 46, '#ffd23f'));
    if (u > sh.w('Il repose le fromage') - 0.1 && u < sh.w('Il garde les pâtes') - 0.1) s += PopAt(u, sh.w('Il repose le fromage') - 0.1, 760, 700, M.insert(0, 0, 210, cheese() + cross(0.9), { bg: '#fff3a0' }));
    if (u > sh.w('Il garde les pâtes') - 0.1) s += PopAt(u, sh.w('Il garde les pâtes') - 0.1, 760, 700, M.insert(0, 0, 210, G('translate(0,20) scale(0.9)', pasta()) + G('translate(40,40)', check(0.7)), { bg: '#d6e4ff' }));
    s += PopAt(u, sh.w('Encore') - 0.1, 760, 1000, tag('ENCORE.', '#ef4135', 56));
    return s; } },
  // 12 · 45 ans : même travail, même salaire… son dos
  { at: 'À 45 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const dos = u > sh.w('Seule différence') - 0.1;
    let s = warehouse(u);
    if (!dos) { s += ch(A.k18, { x: 280, y: 1430, scale: 2.1, t: u, expr: 'neutral', pose: 'hold', holdR: box(0.5) }) + ch(A.k, { x: 800, y: 1430, scale: 2.1, t: u, expr: 'sleepy', pose: 'hold', holdR: box(0.5) }) + Li('M540,330V1600', INK, 6, ' stroke-dasharray="20 16"');
      s += Tx(280, 640, '18 ANS', 54, INK, { font: 'LG', stroke: '#ffffff', sw: 8 }) + Tx(800, 640, '45 ANS', 54, INK, { font: 'LG', stroke: '#ffffff', sw: 8 });
      s += PopAt(u, 0.05, 540, 400, M.badge(0, 0, 'À 45 ANS')) + PopAt(u, sh.w('Même salaire') - 0.1, 540, 1100, tag('MÊME SALAIRE', '#3dc9a5', 44)) + PopAt(u, sh.w('Mêmes horaires') - 0.1, 540, 1250, tag('MÊMES HORAIRES', '#5aa0e8', 44));
      return s; }
    s += ch(A.k, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'cry', pose: 'facepalm' }) + G('translate(800,950)', box(0.9));
    s += PopAt(u, sh.w('son dos') - 0.1, 700, 980, S.lightning(0, 0, 0.6)) + PopAt(u, sh.w('son dos') - 0.05, 540, 420, tag('SON DOS', '#ef4135', 72)) + M.burstLines(540, 1120, 160, 240, 10, u);
    return s; } },
  // 13 · la retraite… pension plus petite
  { at: 'Puis vient la retraite', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const pen = u > sh.w('Mais sa pension') - 0.1;
    let s = park() + G('translate(820,1430)', deckchair()) + ch(A.kOld, { x: 480, y: 1430, scale: 2.2, t: u, expr: pen ? 'cry' : 'sleepy', pose: pen ? 'cry' : 'idle' });
    s += PopAt(u, 0.05, 540, 200, tag('LA RETRAITE', '#3dc9a5', 64));
    if (pen) { const k = 1.8 - clamp((u - sh.w('plus petite')) / 1.0) * 1.2; s += PopAt(u, sh.w('Mais sa pension') - 0.1, 780, 600, bill(0, 0, -8, k)) + PopAt(u, sh.w('plus petite') - 0.1, 540, 400, tag('PENSION < SMIC', '#ef4135', 54)); }
    return s; } },
  // 14 · sa fille part au travail : premier CDI
  { at: 'Un matin', trans: 'white', cam: { from: [540, 960, 1.0], to: [600, 940, 1.08] }, draw(u, sh) {
    let s = doorway() + ch(A.girl, { x: 770, y: 1430, scale: 2.3, t: u, expr: u > sh.w('Elle sourit') - 0.1 ? 'happy' : 'neutral', pose: 'hold', holdR: contract(0.4, 1), flip: true });
    s += ch(A.kOld, { x: 300, y: 1430, scale: 2.2, t: u, expr: 'cry', pose: 'wave' });
    s += PopAt(u, sh.w('Premier CDI') - 0.1, 770, 420, tag('PREMIER CDI', '#3d8bff', 54));
    if (u > sh.w('Elle se sent riche') - 0.1) s += S.sparkles(770, 900, u, 7, 220);
    return s; } },
  // 15 · … une semaine (boucle)
  { at: 'Pendant exactement', cam: { from: [540, 960, 1.0], to: [540, 960, 1.12], ease: 'lin' }, draw(u, sh) {
    let s = room('#e9eef5', '#c9c2b4') + ch(A.girl, { x: 330, y: 1430, scale: 2.3, t: u, expr: 'sad', pose: 'hold' }) + G('translate(760,900)', wallet(1.3)) + moth(760 + sin(u * 3) * 60, 760 - u * 200, u);
    s += PopAt(u, 0.05, 540, 300, counter('J+7', 'LE COMPTE EST VIDE'));
    const fade = clamp((u - 1.4) / 0.7);
    return s + (fade > 0 ? R(-300, -300, 1680, 2600, '#000', { stroke: false, op: fade }) : ''); } },
];

export default {
  captionY: 1560, captionFont: 'LG', shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.02, gain: -26 }, { shot: 1, name: 'pop', at: 0.35, gain: -26 }, { shot: 1, name: 'pop', at: 0.65, gain: -26 },
    { shot: 2, name: 'ding', at: 'sur dix', gain: -28 }, { shot: 2, name: 'pop', at: 'Voici Kevin', gain: -24 },
    { shot: 3, name: 'whoosh', at: 0.05, gain: -28 }, { shot: 3, name: 'cash', at: 'Mille quatre cent', gain: -24 },
    { shot: 4, name: 'sparkle', at: 0.05, gain: -26 }, { shot: 4, name: 'knock', at: 'Pendant exactement', gain: -24 },
    { shot: 5, name: 'ding', at: 'Un studio', gain: -28 }, { shot: 5, name: 'riser', at: "L'agence lui demande", gain: -28 }, { shot: 5, name: 'pop', at: "Il n'a même pas", gain: -26 },
    { shot: 6, name: 'boom', at: 0.0, gain: -24 }, { shot: 6, name: 'boom', at: 'Quarante fois', gain: -24 },
    { shot: 7, name: 'knock', at: 'Quatre personnes', gain: -26 }, { shot: 7, name: 'pop', at: 'zéro intimité', gain: -26 },
    { shot: 8, name: 'cheer', at: 'son salaire augmente', gain: -28 }, { shot: 8, name: 'pop', at: 'De trente-quatre', gain: -24 },
    { shot: 9, name: 'pop', at: 'Les couches', gain: -26 }, { shot: 9, name: 'pop', at: 'la cantine', gain: -26 }, { shot: 9, name: 'pop', at: 'la nounou', gain: -26 },
    { shot: 10, name: 'alarmclock', at: 'le quinze', gain: -30 },
    { shot: 11, name: 'ding', at: 'il calcule tout', gain: -28 }, { shot: 11, name: 'pop', at: 'Il repose le fromage', gain: -26 }, { shot: 11, name: 'pop', at: 'Il garde les pâtes', gain: -26 },
    { shot: 12, name: 'wind', at: 0.1, gain: -30 }, { shot: 12, name: 'crack', at: 'son dos', gain: -24 },
    { shot: 13, name: 'birds', at: 0.1, gain: -30 }, { shot: 13, name: 'knock', at: 'Mais sa pension', gain: -26 },
    { shot: 14, name: 'pad', at: 0.0, gain: -30 }, { shot: 14, name: 'sparkle', at: 'Elle se sent riche', gain: -26 },
    { shot: 15, name: 'knock', at: 0.05, gain: -24 },
  ],
};
