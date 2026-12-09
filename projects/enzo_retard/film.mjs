// « Voici Enzo, le mec qui arrive toujours en retard » — style 2 « têtes blanches » (références Voici), ~75 s. Voix : Guillaume.
// render: node director/engine2d/render_film.js projects/enzo_retard
import { drawCharacter as CH, setStyle } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';
import * as M from '../../director/engine2d/meme.js';
setStyle('meme');

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, cos = Math.cos, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 60 * (o.scale || 1))) + CH(app, o);
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${(p * k).toFixed(3)})`, svg) : ''; };
const INK = '#1d1a26', RED = '#ef4135';
const bubble = (txt, k = 1, size = 54, tail = -30) => S.speech(0, 0, txt, k, { size, tail });
const tag = (txt, col, size = 50, fg = '#ffffff', w = 0) => { w = w || txt.length * size * 0.62 + 70; return R(-w / 2, -size, w, size * 2, col, { r: 24, sw: 6 }) + Tx(0, size * 0.36, txt, size, fg, { font: 'LG', stroke: fg === INK ? '#ffffff' : INK, sw: 7 }); };
const stamp = (txt, col = RED, size = 64, rot = -10) => G(`rotate(${rot})`, R(-txt.length * size * 0.34 - 30, -size * 0.85, txt.length * size * 0.68 + 60, size * 1.5, '#ffffff', { r: 16, stroke: col, sw: 10, op: 0.92 }) + Tx(0, size * 0.32, txt, size, col, { font: 'LG' }));
const room = (wall, floor) => R(-300, -300, 1680, 2600, wall, { stroke: false }) + R(-300, 1150, 1680, 1400, floor, { stroke: false }) + Li('M-300,1150H1380', INK, 5);
const card = (big, label, col = '#3dc9a5', w = 520) => R(-w / 2, -130, w, 260, '#ffffff', { r: 30, sw: 7 }) + Tx(0, 30, big, 110, col, { font: 'LG', stroke: INK, sw: 8 }) + Tx(0, 100, label, 38, INK, { font: 'LG' });
const digital = (txt, col = '#ff6b6b', label = '') => R(-230, -90, 460, 180, '#1d1a26', { r: 24, sw: 6 }) + Tx(0, 38, txt, 110, col, { font: 'LG' }) + (label ? Tx(0, 140, label, 40, INK, { font: 'LG', stroke: '#ffffff', sw: 6 }) : '');

// ------------------------------------------------------------------ cast
const ENZO = { gender: 'm', age: 'teen', hair: { style: 'curly', color: '#3b2314' }, top: { type: 'hoodie', color: '#ff7a1a' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' };
const A = {
  e: ENZO,
  ePj: { ...ENZO, top: { type: 'long', color: '#9fd3ff', stripes: '#ffffff' }, bottom: { type: 'pants', color: '#9fd3ff' }, shoes: '#9fd3ff' },
  eSock: { ...ENZO, shoes: '#ff9ab8' },
  mere: { gender: 'f', age: 'adult', hair: { style: 'bob', color: '#6b4a2f' }, top: { type: 'tee', color: '#3dc9a5' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  prof: { gender: 'm', age: 'adult', hair: { style: 'side_part', color: '#9e9e9e' }, accessory: 'glasses', top: { type: 'shirt', color: '#5aa0e8' }, bottom: { type: 'pants', color: '#4a4f5a' }, shoes: '#1b1b1b' },
  frere: { gender: 'm', age: 'baby', hair: { style: 'curly', color: '#3b2314' }, top: { type: 'tee', color: '#ffd23f' }, bottom: { type: 'shorts', color: '#5aa0e8' }, shoes: '#ffffff' },
};
const HAIRS = ['short', 'buzz', 'curly', 'puffs', 'braids', 'bob', 'ponytail', 'long', 'side_part'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b'];
const TOPS = ['#5aa0e8', '#3dc9a5', '#ff9ab8', '#7b3fe4', '#9aa3b5', '#ffd23f'];
function pp(i, age = 'teen') {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)], fem = ['puffs', 'braids', 'bob', 'ponytail', 'long'].includes(st);
  return { age, gender: fem ? 'f' : 'm', hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, top: { type: r(4) < 0.5 ? 'hoodie' : 'tee', color: TOPS[Math.floor(r(5) * TOPS.length)] }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' };
}

// ------------------------------------------------------------------ props & decors
const bedroom = (night = 0) => { let s = room('#dfe8ff', '#c9b08a') + R(640, 260, 300, 340, night ? '#1f2a52' : '#bfe6ff', { sw: 6 }) + Li('M790,260V600M640,430H940', INK, 5) + (night ? Ci(860, 340, 30, '#fff3c4', { stroke: false }) : Ci(870, 340, 40, '#ffe066', { sw: 4 })) + R(120, 300, 220, 160, '#ffd1e0', { sw: 5 }) + Tx(230, 400, 'GAME', 40, INK, { font: 'LG' }); return s + (night ? R(-300, -300, 1680, 2600, '#1b1440', { stroke: false, op: 0.35 }) : ''); };
const bed = () => R(40, 1040, 760, 120, '#ffffff', { r: 20, sw: 6 }) + R(40, 1150, 760, 120, '#7b3fe4', { r: 10, sw: 6 }) + R(30, 900, 40, 380, '#8d5a34', { r: 10, sw: 5 }) + R(60, 990, 200, 70, '#ffffff', { r: 30, sw: 5 });
const duvet = () => Pa('M240,1060Q420,980 800,1030V1160H240Z', '#7b3fe4', { sw: 6 }) + Li('M300,1080Q500,1040 780,1070', '#9b6bff', 5);
const alarm = (txt, u, ring = 1) => G(`rotate(${ring ? sin(u * 40) * 8 : 0})`, Ci(0, 0, 150, '#ef4135', { sw: 8 }) + Ci(0, 0, 118, '#ffffff', { sw: 5 }) + Ci(-110, -120, 46, '#ffd23f', { sw: 6 }) + Ci(110, -120, 46, '#ffd23f', { sw: 6 }) + Li('M-80,130L-110,180M80,130L110,180', INK, 10) + Tx(0, 28, txt, 74, INK, { font: 'LG' })) + (ring ? M.burstLines(0, 0, 180, 260, 12, u) : '');
const brush = (k = 1) => G(`scale(${k}) rotate(-30)`, R(-8, -10, 16, 120, '#3d8bff', { r: 6, sw: 3 }) + R(-12, -40, 24, 34, '#ffffff', { r: 4, sw: 3 }));
const bag = (open = 1) => R(-90, -110, 180, 200, '#3d8bff', { r: 30, sw: 6 }) + (open ? Pa('M-90,-80Q0,-150 90,-80', 'none', { sw: 6 }) : R(-90, -110, 180, 60, '#2a6ad6', { r: 30, sw: 6 })) + R(-40, -20, 80, 60, '#2a6ad6', { r: 12, sw: 4 });
const paper = (x, y, r) => G(`translate(${x},${y}) rotate(${r})`, R(-50, -64, 100, 128, '#ffffff', { sw: 4 }) + Li('M-30,-30H30M-30,0H30M-30,30H20', '#9aa3b5', 4));
const hallway = () => room('#fff1d6', '#d8c3a5') + R(700, 300, 360, 850, '#c98b55', { sw: 6 }) + Ci(740, 760, 16, '#ffd23f', { sw: 4 }) + R(140, 360, 300, 200, '#bfe6ff', { sw: 5 });
const messyRoom = () => { let s = bedroom() + bed(); ['#ff6b6b', '#3dc9a5', '#ffd23f', '#7b3fe4', '#5aa0e8'].forEach((c, i) => { s += G(`translate(${120 + i * 200},${1250 + (i % 2) * 60}) rotate(${i * 37})`, R(-60, -30, 120, 60, c, { r: 10, sw: 4 })); }); return s; };
const classroom = () => D.classe(0).replace('2 + 2 = 4', 'PHYSIQUE').replace('Bonjour !', 'Cours : 8 h 00');
const desk = (x, y) => R(x - 110, y, 220, 30, '#c98b55', { sw: 5 }) + R(x - 95, y + 30, 20, 120, '#8d5a34', { sw: 4 }) + R(x + 75, y + 30, 20, 120, '#8d5a34', { sw: 4 });
const painChoc = (k = 1) => G(`scale(${k})`, Pa('M-70,20Q-80,-40 0,-44Q80,-40 70,20Z', '#e8a14a', { sw: 5 }) + Li('M-30,-30V14M20,-34V14', '#6b3d22', 8));
const mapInsert = (u) => R(-170, -170, 340, 340, '#c9f2c9', { stroke: false }) + Li('M-170,-40H170M-60,-170V170M60,-170V170', '#ffffff', 22) + G('translate(-110,90)', Pa('M-40,20V-20L0,-50L40,-20V20Z', '#ff9ab8', { sw: 4 })) + G('translate(110,-100)', R(-50, -40, 100, 70, '#ffd23f', { sw: 4 }) + Tx(0, 6, 'LYCÉE', 20, INK, { font: 'LG' })) + `<path d="M-100,70L-60,-40L100,-80" fill="none" stroke="${RED}" stroke-width="8" stroke-dasharray="14 10" stroke-dashoffset="${-u * 60}"/>`;
const lycee = (dawn = 0) => { let s = R(-300, -300, 1680, 1500, dawn ? '#ffc9a8' : '#bfe6ff', { stroke: false }) + (dawn ? Ci(880, 760, 120, '#ffe066', { stroke: false, op: 0.9 }) : ''); s += R(60, 300, 960, 820, '#f2e2c4', { sw: 6 }) + R(160, 340, 760, 120, '#1f2a52', { r: 12, sw: 6 }) + Tx(540, 425, 'LYCÉE', 80, '#ffd23f', { font: 'LG' });
  for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) s += R(120 + i * 230, 520 + r * 200, 150, 140, '#bfe6ff', { sw: 5 }); s += R(440, 900, 200, 220, '#8d5a34', { sw: 6 }) + R(-300, 1120, 1680, 1400, '#b8bcc6', { stroke: false }) + Li('M-300,1120H1380', INK, 5); return s; };
const bus = (k = 1) => G(`scale(${k})`, R(-320, -280, 640, 260, '#ffd23f', { r: 30, sw: 6 }) + [0, 1, 2, 3].map(i => R(-290 + i * 150, -250, 120, 100, '#bfe6ff', { r: 12, sw: 4 })).join('') + Ci(-200, -20, 56, '#2b2f3a', { sw: 6 }) + Ci(200, -20, 56, '#2b2f3a', { sw: 6 }) + Tx(0, -110, 'SORTIE', 40, INK, { font: 'LG' }));
const tableau = (n) => { let s = R(-330, -260, 660, 520, '#ffffff', { r: 16, sw: 7 }) + Tx(0, -190, 'RETARDS D\'ENZO', 46, RED, { font: 'LG' }); const L = ['Lun  8h37', 'Mar  9h12', 'Mer  8h54', 'Jeu  10h05', 'Ven  11h46 !!']; for (let i = 0; i < Math.min(n, 5); i++) s += Tx(-260, -110 + i * 76, L[i], 44, i === 4 ? RED : INK, { font: 'LG', anchor: 'start' }) + Li(`M-280,${-90 + i * 76}H280`, '#e3e6ee', 3); return s; };
const excuse = (txt, col) => R(-200, -50, 400, 100, col, { r: 20, sw: 5 }) + Tx(0, 16, txt, 38, '#ffffff', { font: 'LG', stroke: INK, sw: 5 });
const tumble = (x, y, u) => G(`translate(${x},${y}) rotate(${u * 200})`, Ci(0, 0, 60, 'none', { sw: 6, stroke: '#a9744a' }) + Li('M-50,-20L50,20M-40,30L40,-30M0,-55V55', '#a9744a', 5));
const phoneBox = (inner, k = 1) => G(`scale(${k})`, R(-200, -360, 400, 720, '#1d1a26', { r: 50, sw: 6 }) + R(-176, -320, 352, 640, '#ffffff', { r: 30, stroke: false }) + inner);

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · Voici Enzo, le mec qui arrive toujours en retard.
  { at: 'Voici Enzo', cam: { from: [540, 1000, 1.08], to: [540, 960, 1.0], dur: 0.6, ease: 'out' }, draw(u, sh) {
    let s = M.rays(u, '#ffe27a', '#ffc93f') + ch(A.e, { x: 540, y: 1430, scale: 2.4, t: u * (u > sh.w('le mec') ? 2 : 1), expr: 'smug', pose: u > sh.w('le mec') ? 'run' : 'wave' });
    s += PopAt(u, 0.05, 540, 330, M.title('VOICI', 'ENZO', 0, 0, 130));
    s += PopAt(u, sh.w('en retard') - 0.2, 540, 560, tag('TOUJOURS EN RETARD', RED, 58)) + PopAt(u, sh.w('toujours') - 0.2, 860, 840, S.clockFace(0, 0, 90, u, 3));
    return s; } },
  // 2 · Tous les matins, Enzo promet qu'aujourd'hui, il sera à l'heure.
  { at: 'Tous les matins', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = bedroom() + ch(A.ePj, { x: 540, y: 1430, scale: 2.3, t: u, expr: 'serious', pose: 'hold_up' });
    s += PopAt(u, sh.w('promet') - 0.1, 540, 520, bubble('Aujourd\'hui, je serai à l\'heure !', 0.8, 54, 0)) + PopAt(u, sh.w('à l\'heure') - 0.1, 820, 820, stamp('PROMIS', '#3dc9a5', 60, 10));
    return s; } },
  // 3 · Son réveil sonne à six heures trente. Mais il demande encore cinq minutes.
  { at: 'Son réveil', cam: { from: [540, 960, 1.0], to: [540, 1000, 1.08] }, draw(u, sh) {
    const snooze = u > sh.w('Mais il') - 0.1;
    if (!snooze) return M.rays(u, '#ffd1d1', '#ffb3b3') + G('translate(540,880) scale(1.4)', alarm('06:30', u, 1));
    let s = bedroom(1) + bed() + CH(A.ePj, { x: 520, y: 1220, scale: 1.7, t: u, expr: 'sleepy', still: true, tilt: -80 }) + duvet() + G('translate(900,1010) scale(0.5)', alarm('06:30', u, 0));
    s += PopAt(u, sh.w('cinq minutes') - 0.4, 520, 640, bubble('Encore 5 minutes…', 0.85, 56, 0)) + Tx(700, 900 - (u * 40) % 80, 'Z', 60 + (u * 20) % 30, '#ffffff', { font: 'LG', stroke: INK, sw: 5 });
    return s; } },
  // 4 · À sept heures quarante-cinq, il sort du lit, se brosse les dents en marchant et quitte la maison avec son sac ouvert.
  { at: 'À sept', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05], shake: 4 }, draw(u, sh) {
    const brushT = u > sh.w('se brosse') - 0.1, out = u > sh.w('quitte la maison') - 0.1;
    if (!brushT) return M.rays(u, '#ffd1d1', '#ffb3b3') + PopAt(u, 0, 540, 600, digital('07:45', RED), 1.3) + ch(A.ePj, { x: 540, y: 1450, scale: 2.2, t: u, expr: 'shocked', pose: 'hands_face' }) + PopAt(u, sh.w('sort du lit') - 0.1, 540, 900, tag('PANIQUE', RED, 64));
    let s = hallway(); const x = out ? 300 + clamp((u - sh.w('quitte la maison')) / 1.5) * 500 : 380;
    s += ch(A.e, { x, y: 1440, scale: 2.2, t: u * 2.5, expr: 'scared', pose: 'run', holdR: out ? undefined : brush(0.5) });
    if (!out) s += Ci(x + 10, 1440 - 2.2 * 255, 26, '#ffffff', { sw: 3, op: 0.9 }) + Ci(x + 40, 1440 - 2.2 * 260, 14, '#ffffff', { sw: 3 });
    if (out) { s += G(`translate(${x - 120},1200)`, bag(1)); for (let i = 0; i < 4; i++) { const a = ((u - sh.w('quitte la maison')) * 1.2 + i * 0.25) % 1; s += paper(x - 160 - a * 240, 1100 + a * 260, a * 200 + i * 40); } s += PopAt(u, sh.w('sac ouvert') - 0.1, 540, 500, tag('SAC OUVERT', '#5aa0e8', 56)); }
    else s += PopAt(u, sh.w('se brosse') - 0.1, 540, 500, tag('EN MARCHANT', '#3dc9a5', 56));
    return s; } },
  // 5 · À huit heures deux, sa mère l'appelle. « Déjà dans le bus. » En réalité, il cherche encore ses chaussures.
  { at: 'À huit', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const real = u > sh.w('En réalité') - 0.1;
    if (!real) { let s = M.rays(u, '#dfe8ff', '#c7d4f5') + PopAt(u, 0, 540, 260, digital('08:02', RED), 0.8);
      s += PopAt(u, sh.w('sa mère') - 0.1, 270, 640, M.insert(0, 0, 200, ch(A.mere, { x: 0, y: 330, scale: 1.5, t: u, expr: 'angry', pose: 'phone', shadow: false, talk: true }), { bg: '#ffe3ec' })) + PopAt(u, sh.w('sa mère') + 0.2, 300, 900, bubble('T\'es où ?!', 0.8, 54, 0));
      s += ch(A.eSock, { x: 760, y: 1450, scale: 2.1, t: u, expr: 'smug', pose: 'phone', flip: true }) + PopAt(u, sh.w('Il répond') - 0.1, 740, 660, bubble('Déjà dans le bus !', 0.8, 54, 40));
      return s; }
    let s = messyRoom() + ch(A.eSock, { x: 540, y: 1440, scale: 2.2, t: u, expr: 'scared', pose: Math.floor(u * 3) % 2 ? 'reach' : 'hands_face', tilt: 20 });
    s += PopAt(u, sh.w('En réalité') - 0.1, 540, 420, stamp('EN RÉALITÉ…', '#7b3fe4', 60, -6)) + PopAt(u, sh.w('chaussures') - 0.2, 820, 820, tag('CHAUSSURES ?', '#9aa3b5', 44));
    return s; } },
  // 6 · Au lycée, les cours commencent à huit heures. Enzo arrive à 8h37 avec un pain au chocolat…
  { at: 'Au lycée', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const arr = u > sh.w('Enzo arrive') - 0.1, ann = u > sh.w('et annonce') - 0.1, map = u > sh.w('Alors qu\'il') - 0.1;
    let s = classroom();
    for (let i = 0; i < 3; i++) s += ch(pp(20 + i), { x: 180 + i * 300, y: 1300, scale: 1.5, t: u + i, expr: arr ? 'laugh' : 'neutral', pose: 'sit', shadow: false }) + desk(180 + i * 300, 1180);
    s += ch(A.prof, { x: 900, y: 1450, scale: 1.9, t: u, expr: arr ? 'angry' : 'serious', pose: arr ? 'cross' : 'point', flip: true });
    if (arr) s += ch(A.e, { x: 230, y: 1500, scale: 2.0, t: u, expr: ann ? 'smug' : 'happy', pose: 'hold', holdR: painChoc(0.8) }) + PopAt(u, sh.w('Enzo arrive') - 0.1, 540, 700, digital('08:37', RED), 0.7);
    if (ann && !map) s += PopAt(u, sh.w('et annonce') - 0.1, 400, 960, bubble('Y avait des embouteillages !', 0.68, 54, -60));
    if (map) s += PopAt(u, sh.w('Alors qu\'il') - 0.1, 540, 800, M.insert(0, 0, 200, mapInsert(u), { bg: '#c9f2c9' })) + PopAt(u, sh.w('quatre minutes') - 0.1, 540, 1060, tag('4 MIN À PIED', RED, 50));
    return s; } },
  // 7 · Mardi : panne de bus. Mercredi : réveil. Jeudi : son petit frère a caché ses chaussures. Il a trois ans.
  { at: 'Mardi', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const fr = u > sh.w('Son petit frère a trois') - 0.1;
    if (!fr) { let s = M.rays(u, '#e9eef5', '#d6dcea') + ch(A.e, { x: 540, y: 1460, scale: 2.2, t: u, expr: 'smug', pose: 'shrug' });
      [['MARDI', 'PANNE DE BUS', '#5aa0e8', 'Mardi'], ['MERCREDI', 'RÉVEIL CASSÉ', '#7b3fe4', 'Mercredi'], ['JEUDI', 'MON PETIT FRÈRE', '#ff7a1a', 'Jeudi']].forEach(([d, e, c, w], i) => { s += PopAt(u, sh.w(w) - 0.1, 540, 300 + i * 220, R(-420, -80, 840, 160, '#ffffff', { r: 24, sw: 6 }) + Tx(-390, 18, d, 46, c, { font: 'LG', anchor: 'start' }) + Tx(400, 18, e, 40, INK, { font: 'LG', anchor: 'end' })); });
      return s; }
    let s = M.rays(u, '#fff3a0', '#ffe066') + ch(A.frere, { x: 540, y: 1400, scale: 2.6, t: u, expr: 'smug', pose: 'hold', holdR: G('scale(0.7)', Pa('M-60,10Q-60,-30 -20,-30L20,-10H60Q70,10 60,30H-60Z', '#ff7a1a', { sw: 5 }) + R(-64, 24, 128, 14, '#ffffff', { r: 6, sw: 3 })) });
    s += PopAt(u, sh.w('trois ans') - 0.2, 540, 520, tag('3 ANS', RED, 80)) + PopAt(u, sh.w('trois ans') + 0.3, 820, 900, Tx(0, 0, '?!', 120, '#ffd23f', { font: 'LG', stroke: INK, sw: 8 }));
    return s; } },
  // 8 · 17 excuses. Le prof tient un tableau. Record : 11h46. Un vendredi.
  { at: 'Enzo possède', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const tab = u > sh.w('Son professeur') - 0.1, rec = u > sh.w('Son record') - 0.1, ven = u > sh.w('Un vendredi') - 0.2;
    if (!tab) { let s = M.rays(u, '#c9f2c9', '#9fe09f') + ch(A.e, { x: 540, y: 1460, scale: 2.2, t: u, expr: 'smug', pose: 'present' });
      const E = [['PANNE DE BUS', '#5aa0e8'], ['RÉVEIL', '#7b3fe4'], ['MON CHAT', '#ff9ab8'], ['GRÈVE', '#e8590c'], ['BOUCHONS', '#3dc9a5'], ['PLUIE', '#9aa3b5']];
      E.forEach(([t, c], i) => { s += PopAt(u, 0.25 + i * 0.25, 300 + (i % 2) * 480, 700 + Math.floor(i / 2) * 140, excuse(t, c), 0.85); });
      return s + PopAt(u, sh.w('dixsept') - 0.1, 540, 360, card('17', 'EXCUSES DIFFÉRENTES', RED, 560)); }
    let s = room('#fff4d6', '#e6d3bd') + G('translate(540,720) scale(1.05)', tableau(rec ? 5 : Math.min(4, 1 + Math.floor((u - sh.w('Son professeur')) * 3))));
    s += ch(A.prof, { x: 860, y: 1460, scale: 1.9, t: u, expr: rec ? 'shocked' : 'serious', pose: 'point', flip: true }) + ch(A.e, { x: 240, y: 1460, scale: 1.9, t: u, expr: rec ? 'smug' : 'worried', pose: rec ? 'cheer' : 'idle' });
    if (rec) s += PopAt(u, sh.w('Son record') - 0.1, 540, 300, tag('RECORD : 11 H 46', '#ffd23f', 60, INK));
    if (ven) s += PopAt(u, sh.w('Un vendredi') - 0.1, 540, 1080, stamp('UN VENDREDI', RED, 56, -8));
    return s; } },
  // 9 · Sortie scolaire, rendez-vous à 7 h. Cette fois : sac prêt la veille, trois réveils.
  { at: 'Le lycée organise', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const prep = u > sh.w('Cette fois') - 0.1;
    if (!prep) { let s = M.rays(u, '#dfe8ff', '#c7d4f5') + G('translate(540,1250)', bus(1.2)) + PopAt(u, 0.1, 540, 380, tag('SORTIE SCOLAIRE', '#3dc9a5', 64));
      return s + PopAt(u, sh.w('Rendezvous') - 0.1, 540, 620, digital('07:00', '#7dff9a', 'RENDEZ-VOUS'), 0.9); }
    let s = bedroom(1) + ch(A.ePj, { x: 300, y: 1440, scale: 2.1, t: u, expr: 'serious', pose: 'present' }) + G('translate(560,1250)', bag(0));
    [0, 1, 2].forEach(i => { s += PopAt(u, sh.w('trois réveils') - 0.2 + i * 0.2, 640 + i * 150, 900, alarm('06:00', 0, 0), 0.4); });
    s += PopAt(u, sh.w('prépare son sac') - 0.1, 540, 360, tag('SAC PRÊT LA VEILLE', '#5aa0e8', 50)) + PopAt(u, sh.w('trois réveils') - 0.1, 540, 560, tag('× 3 RÉVEILS', RED, 56));
    return s; } },
  // 10 · Le lendemain, 6h30, il est déjà devant le lycée. Mais à 7h30, toujours personne.
  { at: 'Le lendemain', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    const late = u > sh.w('Mais à') - 0.1;
    let s = lycee(1) + ch(A.e, { x: 540, y: 1500, scale: 2.2, t: u, expr: late ? 'worried' : 'joy', pose: late ? 'idle' : 'cheer' });
    s += PopAt(u, 0, 540, 220, digital(late ? '07:30' : '06:30', late ? RED : '#7dff9a'), 0.8);
    if (!late) s += PopAt(u, sh.w('déjà devant') - 0.1, 540, 1000, tag('EN AVANCE !', '#3dc9a5', 60)) + S.confetti(u, 25);
    else s += tumble(-100 + ((u - sh.w('Mais à')) * 300) % 1300, 1420, u) + PopAt(u, sh.w('toujours personne') - 0.1, 540, 1000, tag('TOUJOURS PERSONNE', '#9aa3b5', 56));
    return s; } },
  // 11 · Il appelle le professeur. Sortie annulée la veille. 38 messages dans le groupe.
  { at: 'Il appelle', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const msgs = u > sh.w('Trentehuit') - 0.2;
    if (!msgs) { let s = M.rays(u, '#ffd1d1', '#ffb3b3') + ch(A.e, { x: 300, y: 1460, scale: 2.2, t: u, expr: u > sh.w('annulée') - 0.2 ? 'shocked' : 'worried', pose: 'phone' });
      s += PopAt(u, 0.1, 780, 640, M.insert(0, 0, 200, ch(A.prof, { x: 0, y: 330, scale: 1.5, t: u, expr: 'serious', pose: 'phone', shadow: false, talk: true, flip: true }), { bg: '#dfe8ff' }));
      return s + PopAt(u, sh.w('annulée') - 0.2, 540, 1000, stamp('ANNULÉE', RED, 80, -10)); }
    let s = M.rays(u, '#e9eef5', '#d6dcea');
    let inner = R(-176, -320, 352, 110, '#3dc9a5', { r: 30, stroke: false }) + Tx(0, -250, 'Terminale B', 36, '#ffffff', { font: 'LG' });
    ['Prof : sortie ANNULÉE', 'ok merci', 'trop bien 😴', 'Enzo t\'as vu ?', 'Enzo ??'].forEach((m, i) => { inner += PopAt(u, sh.w('Trentehuit') + i * 0.25, i % 2 ? 40 : -30, -150 + i * 100, R(-150, -36, 300, 72, i === 0 ? '#ffe3ec' : '#eef1f5', { r: 20, sw: 3 }) + Tx(0, 12, m, 26, INK, { font: 'LG' })); });
    s += G('translate(540,880) scale(1.4)', phoneBox(inner)) + PopAt(u, sh.w('Trentehuit') - 0.1, 840, 380, Ci(0, 0, 90, RED, { sw: 6 }) + Tx(0, 34, '38', 90, '#ffffff', { font: 'LG' }));
    return s; } },
  // 12 · Enzo, c'était la première fois qu'il arrivait en avance. Le seul problème, c'est que personne ne venait.
  { at: 'Enzo c\'était', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1060, 1.15] }, draw(u, sh) {
    const fin = u > sh.w('Le seul') - 0.1;
    let s = lycee(1) + R(-300, -300, 1680, 2600, '#1b1440', { stroke: false, op: fin ? 0.25 : 0.05 });
    s += ch(A.e, { x: 540, y: 1480, scale: 2.2, t: u, expr: fin ? 'cry' : 'happy', pose: fin ? 'sit' : 'idle', shadow: !fin });
    s += PopAt(u, sh.w('première fois') - 0.2, 540, 720, tag('1re FOIS EN AVANCE', '#3dc9a5', 54));
    if (fin) s += PopAt(u, sh.w('personne ne venait') - 0.2, 540, 1000, tag('PERSONNE NE VENAIT', '#9aa3b5', 54)) + tumble(1200 - ((u - sh.w('Le seul')) * 350) % 1500, 1440, -u);
    return s; } },
];

export default {
  captionY: 1560,
  captionFont: 'LG',
  shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.05, gain: -26 }, { shot: 1, name: 'pop', at: 'en retard', gain: -26 },
    { shot: 2, name: 'pop', at: 'promet', gain: -28 }, { shot: 2, name: 'ding', at: 'à l\'heure', gain: -26 },
    { shot: 3, name: 'alarmclock', at: 0.05, gain: -28 }, { shot: 3, name: 'pop', at: 'cinq minutes', gain: -28 },
    { shot: 4, name: 'boom', at: 0.05, gain: -30 }, { shot: 4, name: 'steps', at: 'se brosse', gain: -26 }, { shot: 4, name: 'whoosh', at: 'quitte la maison', gain: -26 },
    { shot: 5, name: 'ding', at: 'sa mère', gain: -26 }, { shot: 5, name: 'pop', at: 'Il répond', gain: -28 }, { shot: 5, name: 'knock', at: 'En réalité', gain: -26 },
    { shot: 6, name: 'creak', at: 'Enzo arrive', gain: -26 }, { shot: 6, name: 'pop', at: 'et annonce', gain: -28 }, { shot: 6, name: 'ding', at: 'quatre minutes', gain: -26 },
    { shot: 7, name: 'pop', at: 'Mardi', gain: -26 }, { shot: 7, name: 'pop', at: 'Mercredi', gain: -26 }, { shot: 7, name: 'pop', at: 'Jeudi', gain: -26 }, { shot: 7, name: 'boom', at: 'trois ans', gain: -30 },
    { shot: 8, name: 'pop', at: 0.3, gain: -30 }, { shot: 8, name: 'ding', at: 'dixsept', gain: -26 }, { shot: 8, name: 'pop', at: 'Son record', gain: -26 }, { shot: 8, name: 'knock', at: 'Un vendredi', gain: -24 },
    { shot: 9, name: 'horn', at: 0.2, gain: -30 }, { shot: 9, name: 'pop', at: 'prépare son sac', gain: -28 }, { shot: 9, name: 'alarmclock', at: 'trois réveils', gain: -32 },
    { shot: 10, name: 'birds', at: 0, gain: -30 }, { shot: 10, name: 'cheer', at: 'déjà devant', gain: -32 }, { shot: 10, name: 'wind', at: 'Mais à', gain: -26 },
    { shot: 11, name: 'ding', at: 0.1, gain: -28 }, { shot: 11, name: 'boom', at: 'annulée', gain: -28 }, { shot: 11, name: 'ding', at: 'Trentehuit', gain: -26 },
    { shot: 12, name: 'pad', at: 0, gain: -30 }, { shot: 12, name: 'wind', at: 'Le seul', gain: -30 },
  ],
};
