// « Pourquoi c'est horrible de jouer à GTA 6 » — style 2 « têtes blanches », ~67 s.
// Le jeu n'apparaît que sur l'écran, de façon générique (néon, palmiers, étoiles) : pas de logo ni de personnage officiel.
// render: node director/engine2d/render_film.js projects/gta6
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
const card = (big, label, col = '#7b3fe4', w = 520) => R(-w / 2, -130, w, 260, '#ffffff', { r: 30, sw: 7 }) + Tx(0, 30, big, 100, col, { font: 'LG', stroke: INK, sw: 8 }) + Tx(0, 100, label, 38, INK, { font: 'LG' });
const counter = (n, label, col = '#ffd23f') => R(-190, -110, 380, 220, '#1d1a26', { r: 24, sw: 6 }) + Tx(0, 25, String(n), 100, col, { font: 'LG' }) + Tx(0, 90, label, 32, '#ffffff', { font: 'LG' });

// ------------------------------------------------------------------ cast
const EZ = { gender: 'm', age: 'adult', hair: { style: 'spiky', color: '#1b1210' }, top: { type: 'hoodie', color: '#2b2b2b' }, bottom: { type: 'pants', color: '#3a3f4d' }, shoes: '#ffffff' };
const A = {
  e12: { ...EZ, age: 'kid', top: { type: 'hoodie', color: '#ef4135' }, bottom: { type: 'pants', color: '#2b3150' } },
  e22: { ...EZ, top: { type: 'tee', color: '#7b3fe4' } },
  e: EZ,
  e38: { ...EZ, age: 'old', hair: { style: 'spiky', color: '#8a8a8a' } },
  mom: { gender: 'f', age: 'adult', hair: { style: 'bob', color: '#5d3a1a' }, top: { type: 'long', color: '#3dc9a5' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  gf: { gender: 'f', age: 'adult', hair: { style: 'ponytail', color: '#c0532a' }, top: { type: 'tee', color: '#ff9ab8' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
};

// ------------------------------------------------------------------ props & decors
const neon = (u, w, h) => { // generic open-world screen: sunset, palms, neon skyline
  let s = `<linearGradient id="sun${w}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff4fa3"/><stop offset="0.6" stop-color="#ff9a3c"/><stop offset="1" stop-color="#ffd23f"/></linearGradient>` + R(0, 0, w, h, `url(#sun${w})`, { stroke: false });
  s += Ci(w * 0.5, h * 0.62, h * 0.26, '#fff3a0', { stroke: false, op: 0.9 });
  for (let i = 0; i < 7; i++) s += R(i * w / 7, h * (0.45 + (i % 3) * 0.08), w / 7 - 6, h, ['#2b1b4f', '#3a1f66', '#24163f'][i % 3], { stroke: false });
  for (let i = 0; i < 7; i++) for (let j = 0; j < 3; j++) s += R(i * w / 7 + 10, h * (0.52 + (i % 3) * 0.08) + j * 26, 12, 8, '#5ff2ff', { stroke: false, op: (Math.floor(u * 3) + i + j) % 3 ? 0.9 : 0.3 });
  const palm = (x, k) => G(`translate(${x},${h}) scale(${k})`, Li('M0,0Q10,-90 -6,-180', '#1b1030', 12) + [0, 1, 2, 3, 4].map(i => Pa(`M-6,-180q${-70 + i * 35},${-30 + Math.abs(i - 2) * 18} ${-110 + i * 55},${30 + Math.abs(i - 2) * 20}`, 'none', { stroke: '#1b1030', sw: 10 })).join(''));
  return s + palm(w * 0.12, h / 260) + palm(w * 0.9, h / 300) + R(0, h * 0.92, w, h * 0.08, '#1b1030', { stroke: false });
};
const tv = (u, x, y, w = 620, h = 360, inner = null) => G(`translate(${x - w / 2},${y - h})`, R(-18, -18, w + 36, h + 36, '#16181d', { r: 18, sw: 6 }) + `<clipPath id="tvc${w}"><rect width="${w}" height="${h}"/></clipPath><g clip-path="url(#tvc${w})">${inner ?? neon(u, w, h)}</g>` + R(w / 2 - 70, h + 18, 140, 30, '#2b2f3a', { sw: 5 }));
const stars = (n, k = 1) => G(`scale(${k})`, [...Array(5)].map((_, i) => `<path d="${S.starD(-160 + i * 80, 0, 32, 14)}" fill="${i < n ? '#ffffff' : '#555'}" stroke="${INK}" stroke-width="4"/>`).join(''));
const pad = (k = 1) => G(`scale(${k})`, Pa('M-90,-30Q-60,-60 0,-50Q60,-60 90,-30Q120,40 80,60Q50,70 30,30H-30Q-50,70 -80,60Q-120,40 -90,-30Z', '#2b2f3a', { sw: 5 }) + Ci(-45, -15, 14, '#5a6070', { sw: 3 }) + [[45, -30, '#3dc9a5'], [70, -10, '#ef4135'], [45, 10, '#5b8def'], [20, -10, '#ffd23f']].map(([x, y, c]) => Ci(x, y, 9, c, { sw: 2 })).join(''));
const notebook = (k = 1) => G(`scale(${k}) rotate(-8)`, R(-110, -80, 220, 160, '#5b8def', { r: 8, sw: 5 }) + R(-95, -65, 190, 130, '#ffffff', { r: 4, sw: 3 }) + Li('M-80,-30H80M-80,0H80M-80,30H50', '#9aa3b5', 4) + Tx(0, -40, 'DEVOIRS', 26, '#ef4135', { font: 'LG' }));
const nightRoom = (u, o = {}) => { let s = room(o.wall || '#3a3566', o.floor || '#2b2747'); s += R(80, 250, 260, 260, '#1b2b52', { sw: 6 }) + Ci(180, 330, 40, '#fff3a0', { stroke: false }) + Li('M210,250V510M80,380H340', INK, 5);
  return s + R(820, 330, 300, 820, '#5a4a8a', { sw: 6 }) + Ci(845, 760, 14, '#ffd23f', { sw: 4 }); };
const doorPeek = (u, t0, app) => { const p = clamp((u - t0) / 0.3); return p > 0 ? R(820, 330, 300, 820, '#1b1730', { stroke: false }) + ch(app, { x: 1000 - (1 - p) * 120, y: 1300, scale: 2.0, t: u, expr: 'serious', pose: 'idle', flip: true, shadow: false }) + R(1120, 300, 300, 900, '#3a3566', { stroke: false }) : ''; };
const glow = (x, y, op = 0.35) => El(x, y, 420, 300, '#8fd8ff', { stroke: false, op });
const phoneBig = (inner) => R(-230, -420, 460, 840, '#1d1a26', { r: 56, sw: 6 }) + R(-210, -395, 420, 790, '#101018', { r: 40, stroke: false }) + inner + R(-50, -408, 100, 16, '#1d1a26', { r: 8, stroke: false });
const alarmClock = (u, txt) => G(`rotate(${sin(u * 40) * 6})`, Ci(-90, -110, 40, '#ef4135', { sw: 5 }) + Ci(90, -110, 40, '#ef4135', { sw: 5 }) + Ci(0, 0, 150, '#ef4135', { sw: 7 }) + Ci(0, 0, 120, '#ffffff', { sw: 5 }) + Tx(0, 28, txt, 80, INK, { font: 'LG' }));
const calendarCard = (txt, col) => R(-260, -200, 520, 400, '#ffffff', { r: 26, sw: 7 }) + R(-260, -200, 520, 100, col, { r: 26, sw: 7 }) + R(-260, -130, 520, 30, col, { stroke: false }) + Tx(0, 80, txt, 110, INK, { font: 'LG' });
const permis = () => R(-170, -110, 340, 220, '#ff9ab8', { r: 16, sw: 5 }) + Tx(0, -50, 'PERMIS', 40, INK, { font: 'LG' }) + R(-140, -20, 100, 110, '#ffffff', { sw: 4 }) + Ci(-90, 20, 24, '#ffffff', { sw: 3 }) + Li('M-20,10H140M-20,50H120', '#9aa3b5', 6);
const diplome = () => R(-170, -120, 340, 240, '#fff8e6', { r: 6, sw: 5 }) + Tx(0, -50, 'DIPLÔME', 46, '#7a4a26', { font: 'LG' }) + Li('M-120,10H120M-120,50H80', '#9aa3b5', 5) + Ci(110, 80, 34, '#ef4135', { sw: 4 });
const broken = () => Pa('M0,90C-150,0 -100,-120 0,-50C100,-120 150,0 0,90Z', '#ff3b5c', { sw: 6 }) + Li('M0,-50L-20,0L15,20L-10,80', '#ffffff', 10);
const loadBar = (p) => R(-380, -45, 760, 90, '#1d1a26', { r: 45, sw: 6 }) + R(-368, -33, 736 * p, 66, '#3dc9a5', { r: 33, stroke: false }) + Tx(0, 18, `CHARGEMENT ${Math.round(p * 100)} %`, 40, '#ffffff', { font: 'LG', stroke: INK, sw: 6 });
const priceTag = (txt) => G('rotate(-10)', Pa('M-200,-70H160L230,0L160,70H-200Z', '#ffd23f', { sw: 7 }) + Ci(170, 0, 14, '#ffffff', { sw: 4 }) + Tx(-20, 26, txt, 76, INK, { font: 'LG' }));
const pastaPlate = () => El(0, 30, 200, 60, '#ffffff', { sw: 6 }) + El(0, 10, 130, 50, '#fff3a0', { sw: 4 }) + [...Array(6)].map((_, i) => Li(`M${-90 + i * 36},${-5 + (i % 2) * 14}q20,-14 40,0`, '#e8b830', 6)).join('');
const sofaFront = (col = '#5a4a8a') => R(80, 1200, 920, 200, col, { r: 30, sw: 6 }) + R(40, 1130, 120, 280, col, { r: 30, sw: 6 }) + R(920, 1130, 120, 280, col, { r: 30, sw: 6 });
const suitcase = (k = 1) => S.suitcase(0, 0, k, '#ff6b9a');
const credits = (u) => { let s = R(0, 0, 620, 360, '#000', { stroke: false }); for (let i = 0; i < 9; i++) { const y = 380 - ((u * 70 + i * 60) % 520); s += R(200, y, 220, 14, '#bdbdbd', { r: 7, stroke: false }); } return s + Tx(310, 60, 'FIN', 54, '#ffffff', { font: 'LG' }); };
const searchBar = (txt) => R(-430, -70, 860, 140, '#ffffff', { r: 70, sw: 6 }) + R(-410, -40, 120, 80, '#ef4135', { r: 18, stroke: false }) + Pa('M-365,-20L-325,0L-365,20Z', '#ffffff', { stroke: false }) + Tx(-260, 18, txt, 46, INK, { font: 'LG', anchor: 'start' });

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · titre néon
  { at: 'Pourquoi', cam: { from: [540, 1000, 1.08], to: [540, 960, 1.0], dur: 0.6, ease: 'out' }, draw(u) {
    let s = M.rays(u, '#ff6ec7', '#9b5cff') + G(`translate(540,1150) rotate(${sin(u * 3) * 12})`, pad(3.2));
    s += PopAt(u, 0.05, 540, 420, tag("POURQUOI C'EST HORRIBLE", '#1d1a26', 54)) + PopAt(u, 0.4, 540, 620, tag('DE JOUER À GTA 6', '#ff4fa3', 70));
    return s; } },
  // 2 · VOICI ENZO
  { at: 'Voici Enzo', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u) {
    return M.rays(u, '#ffe27a', '#ffc93f') + ch(A.e, { x: 540, y: 1430, scale: 2.4, t: u, expr: 'smug', pose: 'hold', holdR: pad(0.35) }) + PopAt(u, 0.05, 540, 330, M.title('VOICI', 'ENZO', 0, 0, 120)); } },
  // 3 · 12 ans, en cachette ; la mère passe la tête
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    const mom = sh.w('Sa mère croit') - 0.1, hide = u > mom + 0.2;
    let s = nightRoom(u) + glow(330, 900, 0.25) + tv(u, 330, 980, 460, 270);
    s += ch(A.e12, { x: 640, y: 1430, scale: 2.4, t: u, expr: hide ? 'scared' : 'laugh', pose: 'hold', holdR: hide ? notebook(0.5) : pad(0.35), flip: false });
    s += doorPeek(u, mom, A.mom) + PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 12 ANS'));
    if (u > mom) s += PopAt(u, mom + 0.2, 760, 560, bubble('Tu fais tes devoirs ?', 0.85, 50, 60));
    return s; } },
  // 4 · « Le 6 ? Bientôt ! » … bientôt
  { at: 'Il se dit', cam: { from: [540, 960, 1.0], to: [540, 820, 1.35] }, draw(u, sh) {
    const b = u > sh.w('Bientôt Il ne') - 0.1;
    let s = nightRoom(u) + glow(330, 900, 0.25) + tv(u, 330, 980, 460, 270) + ch(A.e12, { x: 540, y: 1430, scale: 2.4, t: u, expr: b ? 'worried' : 'happy', pose: 'hold', holdR: pad(0.35) });
    s += PopAt(u, sh.w('Le 6') - 0.1, 600, 470, bubble('Le 6 ? Bientôt !', 1.0, 56, -40));
    if (b) s += PopAt(u, sh.w('Bientôt Il ne') - 0.05, 540, 650, stamp('BIENTÔT…', '#7b3fe4', 70, -6) + (u > sh.w('ce mot') ? Li('M-60,-60L0,0L-20,40L30,80', '#1d1a26', 6) : ''));
    return s; } },
  // 5 · 22 ans : le trailer ×100, il pleure, réveil 2025
  { at: 'À 22 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const rev = u > sh.w('Il met un réveil') - 0.1;
    let s = M.rays(u, '#c9b8ff', '#a58cf0');
    if (!rev) { s += G('translate(760,760) scale(0.85)', phoneBig(G('translate(-210,-250)', neon(u, 420, 420)) + Ci(0, -40, 60, '#ffffff', { sw: 5, op: 0.9 }) + Pa('M-18,-70L28,-40L-18,-10Z', INK, { stroke: false }) + Tx(0, 260, 'TRAILER 1', 50, '#ffffff', { font: 'LG' })));
      s += ch(A.e22, { x: 300, y: 1430, scale: 2.3, t: u, expr: u > sh.w('Il pleure') - 0.1 ? 'cry' : 'love', pose: u > sh.w('Il pleure') - 0.1 ? 'cry' : 'point' });
      s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 22 ANS')) + PopAt(u, sh.w('cent fois') - 0.1, 760, 1200, counter('× 100', 'VUES', '#ff4fa3'), 0.85); return s; }
    return s + ch(A.e22, { x: 300, y: 1430, scale: 2.3, t: u, expr: 'happy', pose: 'point' }) + PopAt(u, sh.w('Il met un réveil') - 0.1, 760, 760, alarmClock(u, '2025')); } },
  // 6 · reports
  { at: '2025 arrive', trans: 'flash', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const m = u > sh.w('Mai 2026') - 0.1, r2 = u > sh.w('Puis report') - 0.1, n = u > sh.w('Novembre 2026') - 0.1;
    let s = M.rays(u, '#e9eef5', '#d6dcea');
    if (!m) s += PopAt(u, 0.05, 540, 700, calendarCard('2025', '#3d8bff')) + PopAt(u, sh.w('Report') - 0.05, 540, 720, stamp('REPORTÉ', '#ef4135', 84, -10));
    else if (!n) s += PopAt(u, sh.w('Mai 2026') - 0.1, 540, 700, calendarCard('MAI 2026', '#3dc9a5')) + (r2 ? PopAt(u, sh.w('Puis report') - 0.05, 540, 720, stamp('REPORTÉ', '#ef4135', 84, 8)) : '');
    else s += PopAt(u, sh.w('Novembre 2026') - 0.1, 540, 700, calendarCard('NOV. 2026', '#ff4fa3'));
    s += ch(A.e22, { x: 540, y: 1500, scale: 1.9, t: u, expr: m ? (n ? 'sleepy' : 'cry') : 'shocked', pose: 'idle', shadow: false });
    return s; } },
  // 7 · permis, diplôme, rupture… en attendant un jeu
  { at: 'Enzo a eu son permis', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = M.rays(u, '#ffe0c2', '#ffc999') + ch(A.e22, { x: 540, y: 1430, scale: 2.3, t: u, expr: 'sleepy', pose: 'idle' });
    s += PopAt(u, sh.w('son permis') - 0.1, 230, 420, M.insert(0, 0, 160, G('scale(0.8)', permis()), { bg: '#ffe3ec' }));
    s += PopAt(u, sh.w('son diplôme') - 0.1, 850, 420, M.insert(0, 0, 160, G('scale(0.8)', diplome()), { bg: '#fff3a0' }));
    s += PopAt(u, sh.w('première rupture') - 0.1, 540, 700, M.insert(0, 0, 150, G('scale(0.9)', broken()), { bg: '#d6e4ff' }));
    s += PopAt(u, sh.w('en attendant') - 0.1, 540, 1120, loadBar(clamp(0.6 + (u - sh.w('en attendant')) * 0.25, 0, 0.99)), 0.85);
    return s; } },
  // 8 · 25 ans : 19 nov. minuit, 79,99 €, pâtes
  { at: 'À 25 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const price = u > sh.w('Quatre-vingts') - 0.1, pasta = u > sh.w('Il ne mange plus') - 0.1;
    let s = (price ? room('#fff1d6', '#d8c3a5') : M.rays(u, '#ff6ec7', '#9b5cff') + S.confetti(u, 50));
    s += ch(A.e, { x: pasta ? 330 : 540, y: 1430, scale: 2.3, t: u, expr: pasta ? 'sleepy' : 'laugh', pose: price ? 'idle' : 'cheer' });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 25 ANS'));
    if (!price) s += PopAt(u, sh.w('Dix-neuf') - 0.1, 540, 480, card('00:00', '19 NOVEMBRE', '#ff4fa3'));
    else s += PopAt(u, sh.w('Quatre-vingts') - 0.1, 600, 470, priceTag('79,99 €')) + (pasta ? PopAt(u, sh.w('Il ne mange plus') - 0.1, 780, 860, M.insert(0, 0, 180, pastaPlate(), { bg: '#d6e4ff' })) : '');
    return s; } },
  // 9 · il lance le jeu : nuits blanches, congés 2 → 0
  { at: 'Il lance le jeu', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const night = Math.floor(u * 1.6) % 2 === 1;
    let s = room(night ? '#2b2747' : '#fff1d6', night ? '#221f3a' : '#d8c3a5') + R(760, 220, 260, 220, night ? '#1b2b52' : '#bfe6ff', { sw: 6 }) + (night ? Ci(880, 300, 36, '#fff3a0', { stroke: false }) : Ci(880, 300, 44, '#ffd23f', { sw: 4 }));
    s += glow(540, 760, night ? 0.3 : 0.12) + tv(u, 540, 900, 700, 400) + G('translate(390,560)', stars(Math.min(5, 1 + Math.floor(u * 2)), 0.7));
    s += ch(A.e, { x: 540, y: 1500, scale: 2.2, t: u, expr: u > sh.w('Il ne dort plus') - 0.1 ? 'sleepy' : 'laugh', pose: 'hold', holdR: pad(0.35), view: 'back' }) + sofaFront();
    const c = u > sh.w("Puis il n'a plus") - 0.1 ? 0 : u > sh.w('Puis deux') - 0.1 ? 1 : u > sh.w('Il pose un congé') - 0.1 ? 2 : null;
    if (c !== null) s += PopAt(u, sh.w('Il pose un congé') - 0.1, 540, 220, counter(c, 'CONGÉS RESTANTS', c ? '#ffd23f' : '#ef4135'));
    return s; } },
  // 10 · « Faut qu'on parle » / « Après cette mission »
  { at: 'Sa copine lui envoie', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const a0 = sh.w("Faut qu'on parle") - 0.15, a1 = sh.w('Après cette mission') - 0.15;
    return M.rays(u, '#ffd1e0', '#ffb3c8') + M.chat(540, 900, 1.3, 'Chloé ❤', [{ txt: "Faut qu'on parle." }, { me: true, txt: 'Après cette mission' }], (i) => clamp((u - (i ? a1 : a0)) / 0.25), { bar: '#ff4fa3', me: '#7b3fe4' }); } },
  // 11 · elle part… il s'en rend compte 3 jours plus tard
  { at: 'Elle part', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const t3 = sh.w('trois jours') - 0.1, late = u > sh.w('plus tard') - 0.05;
    let s = room('#2b2747', '#221f3a') + R(40, 330, 300, 820, '#5a4a8a', { sw: 6 }) + glow(720, 760, 0.25) + tv(u, 720, 900, 560, 320);
    const gx = 300 - clamp(u / 2.2) * 560;
    s += ch(A.e, { x: 720, y: 1500, scale: 2.2, t: u, expr: late ? 'shocked' : 'laugh', pose: 'hold', holdR: pad(0.35), view: late ? 'front' : 'back' }) + sofaFront();
    if (!late) s += ch(A.gf, { x: gx, y: 1560, scale: 2.2, t: u, expr: 'angry', pose: 'hold', holdR: suitcase(0.35) });
    if (u > t3) s += PopAt(u, t3, 300, 300, M.timer(0, 0, 110, clamp((u - t3) / 0.8), 1, '3 J'));
    if (late) s += M.burstLines(720, 950, 180, 260, 12, u) + PopAt(u, sh.w('plus tard'), 700, 360, tag('ELLE EST OÙ ?', '#ef4135', 52));
    return s; } },
  // 12 · la mère, 25 ans plus tard : « Tu fais tes devoirs ? » « Oui maman. »
  { at: 'Sa mère crie', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    const mom = 0.2, rep = u > sh.w('Oui maman') - 0.1;
    let s = nightRoom(u) + glow(330, 900, 0.25) + tv(u, 330, 980, 460, 270);
    s += ch(A.e, { x: 640, y: 1430, scale: 2.3, t: u, expr: rep ? 'smug' : 'scared', pose: 'hold', holdR: rep ? notebook(0.5) : pad(0.35) });
    s += doorPeek(u, mom, A.mom) + PopAt(u, sh.w('Tu fais tes devoirs') - 0.1, 760, 560, bubble('Tu fais tes devoirs ?', 0.85, 50, 60));
    s += PopAt(u, sh.w('Il a 25 ans') - 0.1, 540, 200, M.badge(0, 0, 'IL A 25 ANS', '#7b3fe4'));
    if (rep) s += PopAt(u, sh.w('Oui maman') - 0.1, 420, 700, bubble('Oui maman !', 0.95, 54, 40));
    return s; } },
  // 13 · fin du jeu : générique, vide, recherche « GTA 7 »
  { at: 'Puis un matin', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const yt = u > sh.w('Il ouvre YouTube') - 0.1, fin = u > sh.w('Écran noir') - 0.1;
    let s = room('#fff1d6', '#d8c3a5') + R(760, 220, 260, 220, '#bfe6ff', { sw: 6 }) + Ci(880, 300, 44, '#ffd23f', { sw: 4 });
    s += tv(u, 540, 900, 700, 400, fin ? credits(u) : null);
    if (!yt) s += ch(A.e, { x: 540, y: 1500, scale: 2.2, t: u, expr: u > sh.w('Il se sent vide') - 0.1 ? 'sad' : 'neutral', pose: 'idle', view: u > sh.w('Il se sent vide') - 0.1 ? 'front' : 'back' }) + sofaFront();
    else { const txt = 'GTA 7 date de sortie'; const n = Math.floor(clamp((u - sh.w('GTA 7') + 0.3) / 1.3) * txt.length);
      s += R(-300, -300, 1680, 2600, '#000', { stroke: false, op: 0.35 }) + G('translate(540,640) scale(0.95)', searchBar(txt.slice(0, n) + ((u * 3) % 1 < 0.5 ? '|' : '')));
      s += ch(A.e, { x: 540, y: 1500, scale: 2.2, t: u, expr: 'worried', pose: 'phone' }); }
    return s; } },
  // 14 · « il aura 38 ans »
  { at: 'Si tout va bien', trans: 'flash', cam: { from: [540, 960, 1.0], to: [540, 900, 1.15], ease: 'lin' }, draw(u, sh) {
    const old = u > sh.w('il aura') - 0.15;
    let s = M.rays(u, old ? '#c9b8ff' : '#e9eef5', old ? '#a58cf0' : '#d6dcea');
    s += ch(old ? A.e38 : A.e, { x: 540, y: 1430, scale: 2.4, t: u, expr: old ? 'cry' : 'worried', pose: 'hold', holdR: pad(0.35) });
    s += PopAt(u, 0.1, 540, 560, tag('GTA 7', '#1d1a26', 70, '#ffd23f'));
    if (old) s += PopAt(u, sh.w('il aura') - 0.15, 540, 330, M.badge(0, 0, 'À 38 ANS ?', '#ff4fa3'));
    return s; } },
];

export default {
  captionY: 1560, captionFont: 'LG', shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.02, gain: -26 }, { shot: 1, name: 'pop', at: 0.4, gain: -26 },
    { shot: 2, name: 'pop', at: 0.05, gain: -24 },
    { shot: 3, name: 'whoosh', at: 0.05, gain: -28 }, { shot: 3, name: 'creak', at: 'Sa mère croit', gain: -26 },
    { shot: 4, name: 'ding', at: 'Le 6', gain: -28 }, { shot: 4, name: 'riser', at: 'Bientôt Il ne', gain: -28 },
    { shot: 5, name: 'sparkle', at: 'le premier trailer', gain: -26 }, { shot: 5, name: 'alarmclock', at: 'Il met un réveil', gain: -30 },
    { shot: 6, name: 'boom', at: 'Report', gain: -24 }, { shot: 6, name: 'boom', at: 'Puis report', gain: -24 },
    { shot: 7, name: 'pop', at: 'son permis', gain: -26 }, { shot: 7, name: 'pop', at: 'son diplôme', gain: -26 }, { shot: 7, name: 'pop', at: 'première rupture', gain: -26 },
    { shot: 8, name: 'cheer', at: 'Dix-neuf', gain: -28 }, { shot: 8, name: 'cash', at: 'Quatre-vingts', gain: -24 },
    { shot: 9, name: 'pop', at: 'Il pose un congé', gain: -26 }, { shot: 9, name: 'pop', at: 'Puis deux', gain: -26 }, { shot: 9, name: 'knock', at: "Puis il n'a plus", gain: -26 },
    { shot: 10, name: 'ding', at: "Faut qu'on parle", gain: -26 }, { shot: 10, name: 'ding', at: 'Après cette mission', gain: -26 },
    { shot: 11, name: 'creak', at: 0.1, gain: -26 }, { shot: 11, name: 'boom', at: 'plus tard', gain: -24 },
    { shot: 12, name: 'knock', at: 0.1, gain: -26 }, { shot: 12, name: 'pop', at: 'Oui maman', gain: -26 },
    { shot: 13, name: 'pad', at: 'Écran noir', gain: -30 }, { shot: 13, name: 'knock', at: 'GTA 7', gain: -28 },
    { shot: 14, name: 'riser', at: 0.0, gain: -28 }, { shot: 14, name: 'boom', at: '38 ans', gain: -22 },
  ],
};
