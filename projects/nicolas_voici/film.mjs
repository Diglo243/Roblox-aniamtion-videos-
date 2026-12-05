// « Voici Nicolas » — satire, style 2 « têtes blanches » (references/style2), ~94 s.
// Faits publics vérifiés uniquement (voir script_annote.md) ; Libye : décision non définitive (cassation).
// render: node director/engine2d/render_film.js projects/nicolas_voici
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
const room = (wall, floor, line = true) => R(-300, -300, 1680, 2600, wall, { stroke: false }) + R(-300, 1150, 1680, 1400, floor, { stroke: false }) + (line ? Li('M-300,1150H1380', INK, 5) : '');
const planks = (col = '#c9a27a') => { let s = ''; for (let i = 0; i < 9; i++) s += Li(`M${-300 + i * 220},1150L${-500 + i * 300},2300`, col, 3); return s + Li('M-300,1400H1380M-300,1700H1380', col, 3); };

// ------------------------------------------------------------------ cast
const NI = { gender: 'm', age: 'adult', hair: { style: 'side_part', color: '#4a2f1c' }, top: { type: 'suit', color: '#1f2a52', tie: '#0b1a3a' }, bottom: { type: 'pants', color: '#1f2a52' }, shoes: '#1b1b1b' };
const A = {
  n: NI, nSun: { ...NI, accessory: 'sunglasses' },
  nPolo: { ...NI, accessory: 'sunglasses', top: { type: 'tee', color: '#ffffff' }, bottom: { type: 'shorts', color: '#3d8bff' }, shoes: '#ffffff' },
  nPrison: { ...NI, top: { type: 'tee', color: '#9aa3b5' }, bottom: { type: 'pants', color: '#6b7385' } },
  judge: { gender: 'f', age: 'old', hair: { style: 'bun', color: '#bdbdbd' }, accessory: 'glasses', top: { type: 'suit', color: '#1b1b1b', tie: '#ef4135' }, bottom: { type: 'pants', color: '#1b1b1b' }, shoes: '#1b1b1b' },
  farmer: { gender: 'm', age: 'old', hair: { style: 'bald', color: '#bdbdbd' }, top: { type: 'shirt', color: '#3d8bff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#3a2a20' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'bob', 'ponytail', 'long', 'side_part', 'bald'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#bdbdbd'];
const TOPS = ['#5aa0e8', '#3dc9a5', '#ff9ab8', '#ffd23f', '#e8590c', '#7b3fe4', '#ef4135'];
function pp(i, age = 'adult') {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long'].includes(st);
  return { age, gender: fem ? 'f' : 'm', hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, accessory: r(10) < 0.2 ? 'glasses' : 'none',
    top: { type: r(4) < 0.5 ? 'hoodie' : 'tee', color: TOPS[Math.floor(r(5) * TOPS.length)] }, bottom: { type: 'pants', color: '#2b3150' }, shoes: r(8) < 0.5 ? '#ffffff' : '#1b1b1b' };
}

// ------------------------------------------------------------------ decors & props
const elysee = () => { let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false }) + R(-300, 1150, 1680, 1400, '#d8cdb8', { stroke: false }) + Li('M-300,1150H1380', INK, 5);
  s += R(40, 380, 1000, 770, '#f4ecdc', { sw: 6 }) + Pa('M20,390L540,220L1060,390Z', '#e9dfc9', { sw: 6 }) + R(20, 380, 1040, 30, '#e0d4bb', { sw: 5 });
  for (let i = 0; i < 6; i++) s += R(110 + i * 160, 430, 40, 720, '#ffffff', { sw: 4 });
  for (let i = 0; i < 5; i++) s += R(165 + i * 160, 520, 80, 160, '#8fd8ff', { r: 30, sw: 4 }) + R(165 + i * 160, 790, 80, 160, '#8fd8ff', { r: 30, sw: 4 });
  s += Li('M540,220V120', INK, 6) + R(540, 120, 120, 76, '#ffffff', { sw: 4 }) + R(540, 120, 40, 76, '#0055a4', { stroke: false }) + R(620, 120, 40, 76, '#ef4135', { stroke: false }) + R(540, 120, 120, 76, 'none', { sw: 4 });
  return s + R(440, 1000, 200, 150, '#5a3218', { r: 10, sw: 5 }); };
const trophy = (x, y, k) => S.trophy(x, y, k);
const bars = (x0 = -40, x1 = 1120, y0 = 300, y1 = 1500, op = 1) => { let s = `<g opacity="${op}">` + R(x0, y0 - 40, x1 - x0, 50, '#5a5f6e', { sw: 5 }) + R(x0, y1, x1 - x0, 50, '#5a5f6e', { sw: 5 }); for (let x = x0 + 60; x < x1; x += 130) s += R(x - 14, y0, 28, y1 - y0, '#7a8394', { r: 10, sw: 5 }); return s + '</g>'; };
const cite = () => { let s = R(-300, -300, 1680, 2600, '#cfe8ff', { stroke: false }) + R(-300, 1150, 1680, 1400, '#a3a8b3', { stroke: false }) + Li('M-300,1150H1380', INK, 5);
  for (const [x, w, h, c] of [[-60, 360, 900, '#e7cfa8'], [330, 420, 1000, '#d9b98c'], [780, 360, 860, '#e7cfa8']]) {
    s += R(x, 1150 - h, w, h, c, { sw: 6 });
    for (let r = 0; r < Math.floor(h / 120) - 1; r++) for (let k = 0; k < 3; k++) s += R(x + 30 + k * (w - 60) / 3, 1150 - h + 50 + r * 120, (w - 60) / 3 - 30, 70, '#8fd8ff', { sw: 3 });
  }
  return s; };
const karcher = (k = 1, spray = 0, t = 0) => { let s = R(-30, -20, 60, 130, '#ffd23f', { r: 12, sw: 5 }) + R(-14, -120, 28, 110, '#2b2b2b', { r: 6, sw: 4 }) + R(-10, -260, 20, 150, '#5a5f6e', { r: 4, sw: 4 });
  if (spray) for (let i = 0; i < 7; i++) s += Li(`M0,-262L${f2((i - 3) * 26 + sin(t * 30 + i) * 6)},${-262 - 260 * spray}`, '#8fd8ff', 9, ' opacity="0.85"');
  return G(`scale(${k})`, s); };
const f2 = (n) => n.toFixed(1);
const terrace = () => R(-200, -60, 400, 180, '#c9b49a', { sw: 0, stroke: false }) + [...Array(9)].map((_, i) => El(-160 + (i % 3) * 150 + (i * 37) % 40, -20 + Math.floor(i / 3) * 60, 34, 16, '#6b5a40', { stroke: false, op: 0.7 })).join('') + Li('M-200,0H200M-200,60H200M-60,-60V120M80,-60V120', '#a8937a', 4);
const fouquets = (u) => { let s = room('#7a1f2b', '#3a1418'); s += R(60, 260, 960, 160, '#c8243a', { sw: 6 }) + Tx(540, 370, "LE FOUQUET'S", 84, '#ffd23f', { font: 'LG', stroke: INK, sw: 8 });
  for (let i = 0; i < 9; i++) s += Pa(`M${60 + i * 107},420h107l-54,60Z`, i % 2 ? '#ffffff' : '#c8243a', { sw: 4 });
  for (let i = 0; i < 3; i++) s += Ci(200 + i * 340, 640, 40, '#fff6c8', { sw: 4 }) + Li(`M${200 + i * 340},540V600`, INK, 4);
  return s + S.sparkles(540, 700, u, 8, 380); };
const flute = (k = 1) => G(`scale(${k})`, Pa('M-30,-110L30,-110L10,-30H-10Z', '#fff3a0', { sw: 4 }) + Li('M0,-30V40M-30,40H30', INK, 5));
const sea = (u) => { let s = R(-300, -300, 1680, 1500, '#9fdcff', { stroke: false }) + Ci(880, 260, 90, '#ffe066', { sw: 5 }) + R(-300, 900, 1680, 1600, '#2f8fd8', { stroke: false }) + Li('M-300,900H1380', INK, 5);
  for (let i = 0; i < 12; i++) s += Li(`M${(i * 173 + u * 40) % 1300 - 120},${1000 + (i % 4) * 160}q30,-20 60,0t60,0`, '#ffffff', 5, ' opacity="0.7"');
  return s; };
const yacht = (u) => G(`translate(540,${1240 + sin(u * 2) * 8})`, Pa('M-520,-60H520L420,140H-440Z', '#ffffff', { sw: 7 }) + R(-520, 20, 1040, 24, '#1f2a52', { stroke: false }) + R(-300, -220, 520, 160, '#f2f4f8', { r: 20, sw: 6 }) + [...Array(5)].map((_, i) => R(-260 + i * 95, -190, 60, 60, '#8fd8ff', { r: 10, sw: 3 })).join('') + R(-120, -330, 280, 110, '#ffffff', { r: 16, sw: 6 }) + Tx(260, 100, 'PALOMA', 46, '#1f2a52', { font: 'LG' }));
const receipt = (len, k = 1) => { let s = R(-150, 0, 300, len, '#ffffff', { sw: 5 }); for (let y = 40; y < len - 20; y += 44) s += Tx(-120, y + 10, ['CHAMPAGNE', 'YACHT', 'HOMARD', 'SUITE'][(y / 44 | 0) % 4], 26, INK, { anchor: 'start' }) + Tx(120, y + 10, '€€€', 26, '#ef4135', { anchor: 'end' }); return G(`scale(${k})`, s); };
const garden = () => { let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false }) + R(-300, 1050, 1680, 1500, '#7fcf6a', { stroke: false }) + Li('M-300,1050H1380', INK, 5);
  s += G('translate(820,1050) scale(0.45)', R(-500, -770, 1000, 770, '#f4ecdc', { sw: 10 }) + Pa('M-520,-760L0,-940L520,-760Z', '#e9dfc9', { sw: 10 }) + [...Array(5)].map((_, i) => R(-420 + i * 190, -660, 90, 200, '#8fd8ff', { r: 30, sw: 6 })).join(''));
  s += Tx(820, 560, 'ÉLYSÉE', 40, INK, { font: 'LG' });
  return s + S.bush(80, 1080, 0.9) + S.bush(1000, 1100, 0.8); };
const tent = (k = 1) => G(`scale(${k})`, Pa('M-330,0L-260,-260Q0,-380 260,-260L330,0Z', '#f2e2b8', { sw: 7 }) + Pa('M-260,-260Q0,-380 260,-260', 'none', { sw: 0, stroke: false }) + [...Array(6)].map((_, i) => Li(`M${-300 + i * 120},-10L${-240 + i * 96},-250`, '#c8243a', 10, ' opacity="0.6"')).join('') + Pa('M-70,0L0,-230L70,0Z', '#5a3218', { sw: 6 }) + Li('M0,-330V-420', INK, 6) + Pa('M0,-420L80,-395L0,-370Z', '#3dc9a5', { sw: 4 }));
const warn = (k = 1) => G(`scale(${k})`, Pa('M0,-120L120,90H-120Z', '#ffd23f', { sw: 8 }) + Tx(0, 60, '!', 140, INK, { font: 'LG' }));
const salonAgri = () => { let s = R(-300, -300, 1680, 2600, '#f6e7c1', { stroke: false }) + R(-300, 1150, 1680, 1400, '#d9b86a', { stroke: false }) + Li('M-300,1150H1380', INK, 5);
  for (let i = 0; i < 8; i++) s += Pa(`M${-200 + i * 180},150h180l-90,90Z`, ['#ef4135', '#ffffff', '#0055a4'][i % 3], { sw: 4 });
  s += Li('M-300,150H1380', INK, 4) + R(250, 230, 580, 120, '#3c9a52', { r: 18, sw: 6 }) + Tx(540, 315, "SALON DE L'AGRICULTURE", 46, '#ffffff', { font: 'LG', stroke: INK, sw: 6 });
  for (let i = 0; i < 6; i++) s += R(-200 + i * 260, 1120, 160, 80, '#e8c45a', { r: 14, sw: 5 });
  return s; };
const cow = (x, y, k = 1) => G(`translate(${x},${y}) scale(${k})`, R(-180, -230, 360, 180, '#ffffff', { r: 80, sw: 6 }) + El(-60, -170, 50, 34, INK, { stroke: false }) + El(80, -120, 40, 28, INK, { stroke: false }) + [-140, -70, 70, 140].map(dx => R(dx - 16, -70, 32, 90, '#ffffff', { r: 10, sw: 5 })).join('') + R(150, -320, 150, 140, '#ffffff', { r: 60, sw: 6 }) + El(240, -200, 60, 36, '#ffb3c1', { sw: 5 }) + Ci(200, -280, 9, INK, { stroke: false }) + Ci(260, -280, 9, INK, { stroke: false }) + Pa('M160,-320L130,-370L190,-330Z', '#f2e2b8', { sw: 4 }) + Pa('M290,-320L320,-370L260,-330Z', '#f2e2b8', { sw: 4 }));
const bowtie = (k = 1) => G(`scale(${k})`, Pa('M0,0L-150,-90V90Z', '#1b1b1b', { sw: 7 }) + Pa('M0,0L150,-90V90Z', '#1b1b1b', { sw: 7 }) + Ci(0, 0, 36, '#2b2b2b', { sw: 6 }) + El(-90, -30, 20, 12, '#ffffff', { stroke: false, op: 0.3 }));
const podium = () => Pa('M-170,0L-130,-300H130L170,0Z', '#1f2a52', { sw: 6 }) + R(-150, -330, 300, 50, '#2b3a6e', { r: 8, sw: 5 }) + Ci(0, -160, 60, '#ffffff', { sw: 5 }) + Tx(0, -140, 'RF', 50, '#1f2a52', { font: 'LG' });
const stage = () => { let s = R(-300, -300, 1680, 2600, '#1f2a52', { stroke: false }) + R(-300, 1150, 1680, 1400, '#2b3150', { stroke: false }) + Li('M-300,1150H1380', INK, 5);
  for (let i = 0; i < 9; i++) s += R(-260 + i * 180, 200, 90, 900, i % 3 === 0 ? '#0055a4' : i % 3 === 1 ? '#ffffff' : '#ef4135', { stroke: false, op: 0.18 });
  return s; };
const courtroom = (judge = '') => { let s = room('#efe0c4', '#8d5a34'); for (let i = 0; i < 6; i++) s += R(-220 + i * 280, 200, 60, 950, '#e3cfa6', { sw: 5 });
  return s + Tx(540, 330, 'TRIBUNAL', 76, '#7a4a26', { font: 'LG' }) + judge + R(220, 760, 640, 390, '#7a4a26', { r: 8, sw: 6 }) + R(240, 720, 600, 60, '#5a3218', { r: 8, sw: 5 }); };
const gavel = (k = 1, t = 0) => G(`scale(${k}) rotate(${-20 + Math.abs(sin(t * 6)) * 20})`, R(-12, -10, 24, 140, '#8d5a34', { r: 6, sw: 4 }) + R(-60, -40, 120, 50, '#5a3218', { r: 10, sw: 5 }));
const ankle = (on) => G('', R(-260, -200, 520, 400, '#1f2a52', { r: 60, sw: 0, stroke: false }) + R(-140, -260, 280, 300, '#1f2a52', { sw: 6 }) + Pa('M-160,40H200Q260,40 260,120V200H-160Z', '#1b1b1b', { sw: 6 }) + R(-170, -40, 340, 90, '#2b2b2b', { r: 20, sw: 6 }) + R(-60, -60, 120, 130, '#3a3f4d', { r: 20, sw: 6 }) + Ci(0, 5, 22, on ? '#3dff8a' : '#1b5e30', { sw: 4 }));
const gauge = (p) => { const h = 900, fill = h * p; return R(-110, -h, 220, h, '#ffffff', { r: 30, sw: 7 }) + R(-96, -Math.min(fill, h * 1.25), 192, Math.min(fill, h * 1.25), p > 0.5 ? '#ef4135' : '#3dc9a5', { r: 24, stroke: false }) + Li(`M-200,${-h * 0.5}H200`, '#ef4135', 10, ' stroke-dasharray="26 16"') + Tx(130, -h * 0.5 - 20, 'PLAFOND', 42, '#ef4135', { font: 'LG', anchor: 'start', stroke: '#ffffff', sw: 6 }); };
const cell = () => { let s = room('#b7bcc6', '#8a8f99'); s += R(620, 420, 260, 180, '#cfe8ff', { sw: 6 }) + [0, 1, 2, 3].map(i => Li(`M${650 + i * 65},420V600`, INK, 8)).join('') + R(-80, 1000, 560, 150, '#6b7385', { r: 10, sw: 6 }) + R(-80, 960, 560, 60, '#ffffff', { r: 20, sw: 5 });
  return s + Tx(540, 370, 'LA SANTÉ', 70, '#5a5f6e', { font: 'LG' }); };
const book = (k = 1) => G(`scale(${k}) rotate(-6)`, R(-150, -200, 300, 400, '#1f2a52', { r: 12, sw: 6 }) + R(-150, -200, 30, 400, '#0b1a3a', { stroke: false }) + Tx(15, -90, 'JOURNAL', 40, '#ffffff', { font: 'LG' }) + Tx(15, -40, "D'UN", 36, '#ffffff', { font: 'LG' }) + Tx(15, 10, 'PRISONNIER', 34, '#ffd23f', { font: 'LG' }) + Li('M-100,80H130M-100,120H130', '#5b8def', 5));
const laptop = () => R(-220, -260, 440, 280, '#2b2f3a', { r: 16, sw: 6 }) + R(-195, -235, 390, 230, '#bfe6ff', { r: 8, stroke: false }) + [...Array(5)].map((_, i) => Li(`M-170,${-200 + i * 40}H${120 - (i % 2) * 70}`, '#5a6070', 6)).join('') + Pa('M-280,20H280L240,70H-240Z', '#9aa3b5', { sw: 6 });
const sheet = (x, y, rot) => G(`translate(${x},${y}) rotate(${rot})`, R(-60, -80, 120, 160, '#ffffff', { sw: 4 }) + Li('M-40,-50H40M-40,-20H40M-40,10H40M-40,40H20', '#9aa3b5', 4));
const signpost = (x, y, txt, col) => Li(`M${x},${y}V${y - 520}`, '#8d5a34', 16) + G(`translate(${x},${y - 470})`, Pa('M-200,-60H230L290,0L230,60H-200Z', col, { sw: 6 }) + Tx(40, 20, txt, 52, '#ffffff', { font: 'LG', stroke: INK, sw: 6 }));
const dossiers = (n, u) => { let s = ''; for (let i = 0; i < n; i++) s += G(`translate(${540 + sin(i * 2.3) * 30},${1150 - i * 70})`, R(-230, -60, 460, 70, ['#f2d7b0', '#e9c49a', '#d8c3a5'][i % 3], { r: 6, sw: 5 }) + Tx(0, -12, ['ÉCOUTES', 'BYGMALION', 'LIBYE', 'APPEL', 'CASSATION'][i % 5], 34, '#7a4a26', { font: 'LG' })); return s; };
const counter = (n) => R(-170, -110, 340, 220, '#1d1a26', { r: 24, sw: 6 }) + Tx(0, 25, String(n), 110, '#ffd23f', { font: 'LG' }) + Tx(0, 90, 'JOURS', 34, '#ffffff', { font: 'LG' });

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · VOICI NICOLAS devant l'Élysée
  { at: 'Voici', cam: { from: [540, 1000, 1.08], to: [540, 960, 1.0], dur: 0.6, ease: 'out' }, draw(u) {
    return elysee() + ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'smug', pose: 'present' }) + PopAt(u, 0.05, 540, 290, M.title('VOICI', 'NICOLAS', 0, 0, 110)) + M.beams(u, 5, 0.12); } },
  // 2 · ancien président : record (trophée sur rayons)
  { at: 'Ancien président de la République', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = M.rays(u, '#ffe27a', '#ffc93f') + ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'happy', pose: 'hold_up' });
    s += PopAt(u, sh.w('un record') - 0.1, 540, 600, trophy(0, 0, 1.6)) + PopAt(u, sh.w('un record') + 0.1, 540, 330, tag('RECORD', '#ef4135', 64));
    return s; } },
  // 3 · premier ex-président de la Ve en prison
  { at: 'premier ancien président', trans: 'flash', cam: { from: [540, 900, 1.12], to: [540, 920, 1.0], dur: 0.5, ease: 'crash', shake: 14 }, draw(u, sh) {
    const b = clamp((u - sh.w('dormir en prison') + 0.15) / 0.25);
    let s = room('#b7bcc6', '#8a8f99') + ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: b > 0 ? 'shocked' : 'worried', pose: b > 0 ? 'hands_face' : 'idle' });
    if (b > 0) s += G(`translate(0,${(1 - b) * -1400})`, bars()) + M.burstLines(540, 760, 260, 360, 12, u);
    s += PopAt(u, 0.1, 540, 330, tag('1ER EX-PRÉSIDENT', '#1d1a26', 54, '#ffd23f')) + PopAt(u, sh.w('Cinquième') - 0.1, 540, 470, tag('DE LA Ve RÉPUBLIQUE', '#0055a4', 40));
    if (b > 0) s += PopAt(u, sh.w('dormir en prison'), 540, 1150, stamp('EN PRISON', '#ef4135', 72, -8));
    return s; } },
  // 4 · 2005 Kärcher
  { at: 'En 2005', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    const hab = u > sh.w('Les habitants') - 0.1, spray = clamp((u - sh.w('au Kärcher') + 0.1) / 0.3);
    let s = cite();
    if (!hab) { s += ch(A.n, { x: 420, y: 1430, scale: 2.3, t: u, expr: spray ? 'angry' : 'serious', pose: 'hold', holdR: karcher(0.75, spray, u) });
      s += PopAt(u, 0.05, 540, 260, M.badge(0, 0, 'EN 2005')) + PopAt(u, sh.w("ministre de l'Intérieur") - 0.1, 540, 430, tag("MINISTRE DE L'INTÉRIEUR", '#1f2a52', 40));
      if (spray) s += PopAt(u, sh.w('au Kärcher') - 0.05, 780, 620, bubble('Au Kärcher !', 1.0, 58, -60));
      return s; }
    for (let i = 0; i < 3; i++) s += ch(pp(30 + i), { x: 200 + i * 340, y: 1430, scale: 2.1, t: u + i, expr: i === 1 ? 'smug' : 'serious', pose: 'cross', flip: i === 2 });
    s += PopAt(u, sh.w('une terrasse sale') - 0.15, 540, 520, M.insert(0, 0, 200, G('scale(0.9)', terrace()), { bg: '#c9b49a' }));
    s += PopAt(u, sh.w('moyennement') - 0.1, 540, 220, tag('MOYENNEMENT', '#e8590c', 52));
    return s; } },
  // 5 · 2007 élu, Fouquet's
  { at: 'En 2007', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const fq = u > sh.w("Soirée au Fouquet's") - 0.1;
    let s = fq ? fouquets(u) : elysee() + S.confetti(u, 50);
    s += ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'laugh', pose: fq ? 'hold' : 'cheer', holdR: fq ? flute(0.5) : undefined });
    if (fq) for (let i = 0; i < 2; i++) s += ch(pp(50 + i), { x: 170 + i * 740, y: 1440, scale: 2.0, t: u + i, expr: 'laugh', pose: 'hold', holdR: flute(0.5), flip: i === 1 });
    s += PopAt(u, 0.05, 540, 240, M.badge(0, 0, 'EN 2007')) + (fq ? '' : PopAt(u, sh.w('il est élu') - 0.1, 540, 420, tag('ÉLU !', '#3dc9a5', 70)));
    return s; } },
  // 6 · yacht d'un milliardaire
  { at: 'puis vacances', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = sea(u) + yacht(u) + ch(A.nPolo, { x: 540, y: 1000 + sin(u * 2) * 8, scale: 1.9, t: u, expr: 'happy', pose: 'wave', shadow: false });
    s += PopAt(u, sh.w("d'un milliardaire") - 0.1, 540, 300, tag("YACHT D'UN MILLIARDAIRE", '#1f2a52', 42));
    return s; } },
  // 7 · président du pouvoir d'achat… le sien
  { at: 'Il voulait être', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    const sien = u > sh.w('Il a commencé') - 0.1;
    let s = M.rays(u, '#c9f2c9', '#9fe09f') + PopAt(u, 0.1, 540, 300, tag("PRÉSIDENT DU POUVOIR D'ACHAT", '#3dc9a5', 38));
    if (sien) { const len = 120 + clamp((u - sh.w('Il a commencé')) / 1.0) * 760; s += G('translate(780,480)', receipt(len, 1.0)); }
    s += ch(A.n, { x: sien ? 330 : 540, y: 1430, scale: 2.4, t: u, expr: sien ? 'laugh' : 'smug', pose: sien ? 'point' : 'present', flip: false });
    if (sien) s += PopAt(u, sh.w('par le sien') - 0.05, 330, 620, bubble('Le mien !', 1.0, 58, 20));
    return s; } },
  // 8 · Kadhafi plante sa tente près de l'Élysée
  { at: 'La même année', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const tn = pop(u, sh.w('plante sa tente') - 0.1);
    let s = garden() + (tn > 0 ? G(`translate(330,1080) scale(${tn})`, tent(0.85)) : '');
    s += ch(A.n, { x: 820, y: 1440, scale: 2.1, t: u, expr: 'happy', pose: 'wave', flip: true });
    s += PopAt(u, sh.w('il accueille Kadhafi') - 0.1, 540, 260, tag('KADHAFI À PARIS', '#3dc9a5', 52)) + PopAt(u, sh.w('à deux pas') - 0.1, 540, 420, tag("À 2 PAS DE L'ÉLYSÉE", '#1d1a26', 40, '#ffd23f'));
    return s; } },
  // 9 · « Retenez bien ce nom »
  { at: 'Retenez bien ce nom', cam: { from: [430, 900, 1.25], to: [420, 880, 1.55], ease: 'out' }, draw(u, sh) {
    let s = garden() + G('translate(330,1080)', tent(0.85)) + ch(A.n, { x: 820, y: 1440, scale: 2.1, t: u, expr: 'smug', pose: 'idle', flip: true });
    s += PopAt(u, 0.1, 330, 640, warn(0.7 + 0.06 * sin(u * 12))) + PopAt(u, sh.w('Il va revenir') - 0.1, 400, 1250, tag('IL VA REVENIR…', '#ef4135', 40));
    return s; } },
  // 10 · Salon de l'agriculture : « Casse-toi pov' con »
  { at: 'En 2008', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const rep = u > sh.w('Réponse du président') - 0.1, cl = u > sh.w('La classe') - 0.1;
    if (cl) return M.rays(u, '#e0e0e0', '#c8c8c8') + PopAt(u, sh.w('La classe') - 0.1, 540, 760, bowtie(1.6)) + PopAt(u, sh.w('La classe'), 540, 1050, tag('LA CLASSE.', '#1b1b1b', 70, '#ffd23f'));
    let s = salonAgri() + cow(230, 1150, 0.9);
    s += ch(A.n, { x: 400, y: 1440, scale: 2.3, t: u, expr: rep ? 'angry' : 'happy', pose: rep ? 'point' : 'reach', talk: rep });
    s += ch(A.farmer, { x: 820, y: 1440, scale: 2.2, t: u, expr: rep ? 'shocked' : 'serious', pose: 'cross', flip: true });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'EN 2008')) + (rep ? '' : PopAt(u, sh.w('refuse') - 0.1, 820, 640, tag('NON MERCI', '#ef4135', 42)));
    if (rep) s += PopAt(u, sh.w('Casse-toi') - 0.1, 540, 560, bubble("Casse-toi, pov' ★★★ !", 1.05, 56, -100));
    return s; } },
  // 11 · 2012 : « si je suis battu, j'arrête » … il revient
  { at: 'En 2012', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const bat = u > sh.w('Il est battu') - 0.1, two = u > sh.w('Deux ans plus tard') - 0.1, back = u > sh.w('il revient') - 0.1;
    let s = stage();
    if (!bat) { s += ch(A.n, { x: 540, y: 1230, scale: 2.2, t: u, expr: 'serious', pose: 'present', talk: u > sh.w('Si je suis') }) + G('translate(540,1440)', podium());
      s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'EN 2012')) + PopAt(u, sh.w('Si je suis') - 0.1, 540, 440, bubble("Si je suis battu, j'arrête !", 0.95, 52, 0)); return s; }
    if (!two) { const x = 540 + clamp((u - sh.w('Il est battu')) / 1.0) * 700; s += ch(A.n, { x, y: 1430, scale: 2.2, t: u, expr: 'cry', pose: 'run' }) + G(`translate(${x + 120},1430)`, S.suitcase(0, 0, 0.6, '#1f2a52')) + PopAt(u, sh.w('Il est battu'), 540, 400, stamp('BATTU', '#ef4135', 80)); return s; }
    if (!back) return s + PopAt(u, sh.w('Deux ans plus tard') - 0.1, 540, 760, M.timer(0, 0, 160, clamp((u - sh.w('Deux ans plus tard')) / 0.9), 1, '2 ANS'));
    const x = 1300 - clamp((u - sh.w('il revient')) / 0.4) * 760;
    return s + ch(A.n, { x, y: 1430, scale: 2.3, t: u, expr: 'smug', pose: 'wave', flip: true }) + PopAt(u, sh.w('il revient') + 0.3, 540, 400, tag('COUCOU !', '#3dc9a5', 70)); } },
  // 12 · les juges : écoutes, condamné définitivement
  { at: 'Puis viennent les juges', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    let s = courtroom(ch(A.judge, { x: 540, y: 900, scale: 1.7, t: u, expr: 'serious', pose: 'hold', holdR: gavel(0.5, u > sh.w('condamné') ? u : 0), shadow: false }));
    s += ch(A.n, { x: 540, y: 1460, scale: 2.2, t: u, expr: u > sh.w('condamné') ? 'shocked' : 'worried', pose: 'idle', view: 'front' });
    s += PopAt(u, sh.w('Affaire des écoutes') - 0.1, 540, 200, tag('AFFAIRE DES ÉCOUTES', '#1f2a52', 46));
    s += PopAt(u, sh.w('définitivement') - 0.1, 540, 640, stamp('DÉFINITIF', '#ef4135', 84, -10));
    return s; } },
  // 13 · bracelet électronique + Légion d'honneur
  { at: 'Nicolas porte un bracelet', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const med = u > sh.w('Il perd même') - 0.1;
    let s = S.DECORS.salon(u, { wall: '#eef0ff', wall2: '#dfe3ff', sofa: '#9aa3b5' }) + ch(A.n, { x: 540, y: 1420, scale: 2.3, t: u, expr: med ? 'cry' : 'sad', pose: med ? 'cry' : 'cross' });
    if (!med) { s += PopAt(u, sh.w('électronique') - 0.15, 790, 640, M.insert(0, 0, 190, G('translate(0,20) scale(0.7)', ankle((u * 2) % 1 < 0.5)), { bg: '#dfe3ff' }));
      s += PopAt(u, sh.w('comme un ado') - 0.1, 540, 230, tag('PRIVÉ DE SORTIE', '#e8590c', 52)); return s; }
    const fly = clamp((u - sh.w('Il perd même')) / 1.2);
    s += G(`translate(${540 + fly * 300},${1000 - fly * 800}) rotate(${fly * 220})`, S.medal(0, 0, 1.4)) + PopAt(u, sh.w("Légion d'honneur") - 0.1, 540, 230, tag("LÉGION D'HONNEUR", '#ef4135', 46)) + S.sparkles(540 + fly * 300, 1000 - fly * 800, u, 5, 90);
    return s; } },
  // 14 · Bygmalion : plafond explosé, définitif encore
  { at: 'Affaire Bygmalion', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const fin = u > sh.w('Condamné définitivement') - 0.1;
    let s = room('#fff1d6', '#e8d9b5') + PopAt(u, 0.05, 540, 200, tag('AFFAIRE BYGMALION', '#7b3fe4', 52));
    const p = clamp((u - sh.w('une campagne') + 0.2) / 2.4) * 1.18;
    s += G('translate(700,1380)', gauge(p)) + (p > 0.55 ? M.burstLines(700, 1380 - 900 * Math.min(p, 1.25), 120, 200, 10, u) : '');
    s += ch(A.n, { x: 330, y: 1430, scale: 2.3, t: u, expr: fin ? 'serious' : p > 0.5 ? 'scared' : 'happy', pose: fin ? 'cross' : 'point' });
    if (fin) s += PopAt(u, sh.w('Condamné définitivement') - 0.05, 540, 560, stamp('DÉFINITIF', '#ef4135', 84, 8)) + PopAt(u, sh.w('Encore') - 0.1, 540, 360, tag('ENCORE.', '#1d1a26', 64, '#ffd23f'));
    return s; } },
  // 15 · la Libye revient : prison de la Santé, 20 jours
  { at: 'Et puis', trans: 'flash', cam: { from: [540, 960, 1.1], to: [540, 960, 1.0], dur: 0.6, ease: 'out' }, draw(u, sh) {
    const pri = u > sh.w('Condamné en première') - 0.1;
    if (!pri) return M.rays(u * 2, '#ffd8a8', '#ffb877') + PopAt(u, sh.w('la Libye') - 0.15, 540, 820, M.insert(0, 0, 300, G('translate(0,170)', tent(0.75)), { bg: '#bfe6ff' })) + PopAt(u, sh.w('la Libye'), 540, 300, tag('LA LIBYE', '#3dc9a5', 80)) + M.burstLines(540, 820, 340, 440, 14, u);
    const days = u > sh.w('Il y reste') - 0.1;
    let s = cell() + ch(A.nPrison, { x: 280, y: 1430, scale: 2.3, t: u, expr: days ? 'sad' : 'shocked', pose: days ? 'cross' : 'hands_face' });
    s += PopAt(u, sh.w('Condamné en première') - 0.1, 540, 200, tag('1RE INSTANCE', '#1f2a52', 52));
    s += G('translate(0,0)', bars(480, 1120, 400, 1430, 1));
    if (days) { const n = Math.min(20, 1 + Math.floor((u - sh.w('Il y reste')) / 0.05)); s += PopAt(u, sh.w('Il y reste') - 0.1, 780, 760, counter(n)); }
    return s; } },
  // 16 · il en sort avec un livre — 200 pages en 20 jours
  { at: 'Et il en sort', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const typ = u > sh.w('Vingt jours deux') - 0.1;
    if (!typ) { let s = M.rays(u, '#ffe27a', '#ffc93f') + ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'happy', pose: 'hold_up' });
      s += PopAt(u, sh.w('un livre') - 0.1, 540, 560, book(1.1)) + S.sparkles(540, 560, u, 7, 260); return s; }
    let s = room('#eef0ff', '#c9c2b4') + R(140, 1150, 800, 50, '#8d5a34', { sw: 6 }) + G('translate(540,1150)', laptop());
    for (let i = 0; i < 8; i++) { const a = ((u - sh.w('Vingt jours deux')) * 1.2 + i / 8) % 1; s += sheet(540 + sin(i * 2.1) * 120 + (i % 2 ? 1 : -1) * a * 420, 1000 - a * 800, a * 300 * (i % 2 ? 1 : -1)); }
    s += ch(A.n, { x: 540, y: 1700, scale: 2.0, t: u * 3, expr: 'laugh', pose: 'hold', view: 'back' });
    s += PopAt(u, sh.w('Vingt jours deux') - 0.05, 300, 260, tag('20 JOURS', '#1d1a26', 50, '#ffd23f')) + PopAt(u, sh.w('deux cents pages') - 0.05, 780, 260, tag('200 PAGES', '#ef4135', 50));
    s += PopAt(u, sh.w('Un rythme') - 0.1, 540, 420, tag('STAGIAIRE MOTIVÉ', '#3dc9a5', 46));
    return s; } },
  // 17 · appel nov. 2026 : 5 ans ferme … libre, cassation, pas définitif
  { at: 'Fin novembre', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const free = u > sh.w('Mais il reste libre') - 0.1;
    if (!free) { let s = courtroom(ch(A.judge, { x: 540, y: 900, scale: 1.7, t: u, expr: 'serious', pose: 'hold', holdR: gavel(0.5, u), shadow: false })) + ch(A.n, { x: 540, y: 1460, scale: 2.2, t: u, expr: u > sh.w('cinq ans ferme') ? 'shocked' : 'worried', pose: 'idle' });
      s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'APPEL · NOV. 2026', '#1f2a52')) + PopAt(u, sh.w("d'association") - 0.1, 540, 340, tag('ASSOCIATION DE MALFAITEURS', '#7a4a26', 34));
      s += PopAt(u, sh.w('cinq ans ferme') - 0.1, 540, 640, stamp('5 ANS FERME', '#ef4135', 70, -6)); return s; }
    const x = 120 + clamp((u - sh.w('Mais il reste libre')) / 2.5) * 500;
    let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false }) + R(-300, 1150, 1680, 1400, '#9fd18a', { stroke: false }) + Li('M-300,1150H1380', INK, 5) + signpost(820, 1170, 'CASSATION', '#1f2a52');
    s += ch(A.n, { x, y: 1440, scale: 2.2, t: u, expr: 'smug', pose: 'run' }) + PopAt(u, sh.w('libre') - 0.1, 300, 300, tag('LIBRE', '#3dc9a5', 64));
    s += PopAt(u, sh.w("Rien n'est encore") - 0.1, 540, 480, tag('PAS ENCORE DÉFINITIF', '#ffffff', 44, INK));
    return s; } },
  // 18 · « Je suis innocent » ×3 / la justice répète autre chose
  { at: 'Depuis des années', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const jus = u > sh.w('La justice elle') - 0.1;
    if (!jus) { let s = room('#fff1d6', '#e8d9b5') + ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'serious', pose: 'present', talk: u > sh.w('Je suis innocent') - 0.1 });
      [[280, 430, 1.0], [800, 600, 0.85], [300, 760, 0.7]].forEach(([x, y, k], i) => { s += PopAt(u, sh.w('Je suis innocent') - 0.3 + i * 0.25, x, y, bubble('Je suis innocent !', k, 52, i === 1 ? -80 : 60)); });
      return s; }
    let s = courtroom('') + dossiers(Math.min(5, 1 + Math.floor((u - sh.w('La justice elle')) / 0.3)), u);
    [[260, 380, -12], [820, 520, 10], [300, 820, 6]].forEach(([x, y, r], i) => { s += PopAt(u, sh.w('répète autre') - 0.2 + i * 0.3, x, y, stamp('CONDAMNÉ', '#ef4135', 54, r)); });
    return s; } },
  // 19 · « Et vous… vous croyez qui ? »
  { at: 'Et vous', trans: 'white', cam: { from: [540, 820, 1.2], to: [540, 760, 1.45], ease: 'lin' }, draw(u, sh) {
    return M.rays(u, '#c9b8ff', '#a58cf0') + ch(A.n, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'smug', pose: 'shrug', gaze: 0 }) + PopAt(u, sh.w('vous croyez qui') - 0.1, 540, 360, tag('VOUS CROYEZ QUI ?', '#ffffff', 46, INK)); } },
];

export default {
  captionY: 1560, captionFont: 'LG', shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.02, gain: -26 }, { shot: 1, name: 'pop', at: 0.1, gain: -26 },
    { shot: 2, name: 'sparkle', at: 'un record', gain: -26 },
    { shot: 3, name: 'boom', at: 'dormir en prison', gain: -22 },
    { shot: 4, name: 'whoosh', at: 0.05, gain: -28 }, { shot: 4, name: 'wind', at: 'au Kärcher', gain: -26 }, { shot: 4, name: 'pop', at: 'une terrasse sale', gain: -26 },
    { shot: 5, name: 'cheer', at: 'il est élu', gain: -28 }, { shot: 5, name: 'ding', at: "Soirée au Fouquet's", gain: -28 },
    { shot: 6, name: 'waves', at: 0.1, gain: -28 },
    { shot: 7, name: 'cash', at: 'Il a commencé', gain: -24 },
    { shot: 8, name: 'creak', at: 'plante sa tente', gain: -28 },
    { shot: 9, name: 'riser', at: 0.05, gain: -28 },
    { shot: 10, name: 'knock', at: 'refuse', gain: -28 }, { shot: 10, name: 'horn', at: 'Casse-toi', gain: -28 }, { shot: 10, name: 'ding', at: 'La classe', gain: -28 },
    { shot: 11, name: 'ding', at: 'Si je suis', gain: -28 }, { shot: 11, name: 'boom', at: 'Il est battu', gain: -26 }, { shot: 11, name: 'whoosh', at: 'il revient', gain: -26 },
    { shot: 12, name: 'knock', at: 'Affaire des écoutes', gain: -26 }, { shot: 12, name: 'boom', at: 'définitivement', gain: -24 },
    { shot: 13, name: 'alarmclock', at: 'électronique', gain: -30 }, { shot: 13, name: 'whoosh', at: 'Il perd même', gain: -26 },
    { shot: 14, name: 'riser', at: 'une campagne', gain: -28 }, { shot: 14, name: 'boom', at: 'Condamné définitivement', gain: -24 }, { shot: 14, name: 'knock', at: 'Encore', gain: -26 },
    { shot: 15, name: 'riser', at: 0.0, gain: -28 }, { shot: 15, name: 'boom', at: 'la Libye', gain: -24 }, { shot: 15, name: 'creak', at: 'Condamné en première', gain: -26 },
    { shot: 16, name: 'sparkle', at: 'un livre', gain: -26 }, { shot: 16, name: 'pop', at: 'Vingt jours deux', gain: -26 }, { shot: 16, name: 'pop', at: 'deux cents pages', gain: -26 },
    { shot: 17, name: 'knock', at: 0.2, gain: -26 }, { shot: 17, name: 'boom', at: 'cinq ans ferme', gain: -24 }, { shot: 17, name: 'whoosh', at: 'Mais il reste libre', gain: -26 },
    { shot: 18, name: 'pop', at: 'Je suis innocent', gain: -26 }, { shot: 18, name: 'knock', at: 'répète autre', gain: -26 },
    { shot: 19, name: 'pad', at: 0.0, gain: -30 },
  ],
};
