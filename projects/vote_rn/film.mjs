// « Pourquoi c'est horrible de voter pour le RN » — style 2 « têtes blanches », ~84 s.
// Satire sourcée (voir script_annote.md) : on se moque des promesses, pas de l'électeur.
// Aucun responsable politique n'est dessiné : pupitres génériques et citations seulement. Pas de logo.
// render: node director/engine2d/render_film.js projects/vote_rn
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
const NAVY = '#1f2a52', BLUE = '#0055a4', RED = '#ef4135';

// ------------------------------------------------------------------ cast (fictifs)
const PAT = { gender: 'm', age: 'adult', hair: { style: 'short', color: '#6b4a2f' }, beard: true, hat: 'cap', hatColor: NAVY, top: { type: 'shirt', color: '#2b3a6b' }, bottom: { type: 'pants', color: '#4a4f5a' }, shoes: '#ffffff' };
const A = {
  p: PAT,
  pGrey: { ...PAT, hair: { style: 'short', color: '#9e9e9e' } },
  pYoung: { ...PAT, age: 'teen', beard: false, hat: undefined, hair: { style: 'short', color: '#4a2f1c' }, top: { type: 'tee', color: '#e8590c' } },
  pSofa: { ...PAT, hat: undefined, hair: { style: 'short', color: '#9e9e9e' } },
  fille: { gender: 'f', age: 'teen', hair: { style: 'ponytail', color: '#6b4a2f' }, top: { type: 'hoodie', color: '#ff9ab8' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  banquier: { gender: 'm', age: 'adult', hair: { style: 'side_part', color: '#3b2314' }, accessory: 'glasses', top: { type: 'suit', color: '#2b2b2b', tie: RED }, bottom: { type: 'pants', color: '#2b2b2b' }, shoes: '#1b1b1b' },
};

// ------------------------------------------------------------------ props & decors
const salon = () => room('#efe6d6', '#c9b08a') + R(160, 300, 260, 200, '#ffffff', { sw: 5 }) + Pa('M180,480L260,380L320,440L360,400L400,480Z', '#7fcf6a', { sw: 3 }) + R(700, 280, 220, 260, '#ffd8a8', { sw: 5 }) + Ci(810, 380, 50, '#ffe066', { sw: 4 });
const sofa = (col = '#8d6e63') => R(-40, 1020, 1160, 120, col, { r: 30, sw: 6 }) + R(-40, 1120, 1160, 180, col, { r: 20, sw: 6 }) + R(-60, 1060, 120, 240, col, { r: 30, sw: 6 }) + R(1020, 1060, 120, 240, col, { r: 30, sw: 6 });
const urne = (k = 1, slip = -1) => G(`scale(${k})`, R(-170, -200, 340, 300, '#e9f4ff', { r: 14, sw: 6, op: 0.85 }) + R(-190, -230, 380, 40, '#9aa3b5', { r: 8, sw: 5 }) + R(-70, -216, 140, 12, INK, { stroke: false }) + R(-120, 40, 240, 40, '#ffffff', { r: 6, sw: 4 }) + Tx(0, 70, 'URNE', 30, INK, { font: 'LG' }) + (slip >= 0 ? G(`translate(0,${-420 + slip * 260})`, R(-70, -50, 140, 100, '#fff3c4', { r: 6, sw: 4 }) + Li('M-70,-50L0,0L70,-50', INK, 3)) : ''));
const megaphone = (k = 1) => G(`scale(${k})`, Pa('M-120,-50L60,-130V130L-120,50Z', '#ffd23f', { sw: 6 }) + R(-170, -50, 60, 100, '#9aa3b5', { r: 10, sw: 5 }) + Li('M-150,50L-170,130', INK, 10));
const coin = (txt, col, k = 1, sx = 1) => G(`scale(${sx * k},${k})`, Ci(0, 0, 90, col, { sw: 6 }) + Ci(0, 0, 66, 'none', { sw: 3 }) + Tx(0, 34, txt, 96, '#ffffff', { font: 'LG', stroke: INK, sw: 6 }));
const drawer = (open = 1, full = 0, label = 'FRANCS') => R(-230, -150, 460, 300, '#a9744a', { r: 10, sw: 6 }) + G(`translate(0,${open * 60})`, R(-210, -40, 420, 160, '#c98b55', { r: 8, sw: 5 }) + R(-120, 10, 240, 60, '#ffffff', { r: 8, sw: 3 }) + Tx(0, 54, label, 36, INK, { font: 'LG' }) + Ci(0, 100, 12, '#ffd23f', { sw: 3 }) + (full ? [...Array(5)].map((_, i) => R(-170 + i * 70, -80, 60, 40, '#c8f0c8', { r: 4, sw: 3 })).join('') : ''));
const programme = (erase, u) => { let s = R(-280, -380, 560, 760, '#ffffff', { r: 18, sw: 7 }) + Tx(0, -300, 'PROGRAMME', 64, NAVY, { font: 'LG' });
  const L = ['Sécurité', 'Pouvoir d\'achat', 'SORTIE DE L\'EURO', 'Immigration', 'Retraites'];
  L.forEach((l, i) => { const y = -180 + i * 110, hot = i === 2; s += Ci(-220, y - 14, 12, hot ? RED : '#3dc9a5', { stroke: false }) + `<g opacity="${hot ? (1 - erase).toFixed(2) : 1}">${Tx(-190, y, l, hot ? 44 : 40, hot ? RED : INK, { font: 'LG', anchor: 'start' })}</g>`; });
  if (erase > 0 && erase < 1) s += G(`translate(${-150 + erase * 340 + sin(u * 30) * 20},${40})`, R(-50, -30, 100, 60, '#ff9ab8', { r: 10, sw: 5 }) + R(-50, -30, 40, 60, '#5aa0e8', { r: 10, sw: 5 }));
  return s; };
const calendar = (big, label, col = RED) => R(-230, -280, 460, 520, '#ffffff', { r: 26, sw: 7 }) + R(-230, -280, 460, 120, col, { r: 26, sw: 7 }) + R(-230, -190, 460, 30, col, { stroke: false }) + Ci(-130, -280, 18, '#ffffff', { sw: 4 }) + Ci(130, -280, 18, '#ffffff', { sw: 4 }) + Tx(0, -190, label, 50, '#ffffff', { font: 'LG' }) + Tx(0, 100, big, 200, INK, { font: 'LG' });
const podium = (place) => { const H = [0, 260, 180, 120]; let s = ''; [[2, -300], [1, 0], [3, 300]].forEach(([n, x]) => { s += R(x - 140, -H[n], 280, H[n], n === place ? '#ffd23f' : '#d9dde6', { sw: 6 }) + Tx(x, -H[n] + 90, n === 1 ? '1er' : n + 'e', 72, INK, { font: 'LG' }); }); return s; };
const champagne = (open = 0, u = 0) => G('scale(1)', R(-28, -80, 56, 160, '#2f6b2f', { r: 20, sw: 5 }) + R(-14, -150, 28, 80, '#2f6b2f', { sw: 4 }) + R(-22, -20, 44, 50, '#ffd23f', { r: 6, sw: 3 }) + (open ? R(-14, -190 - open * 200, 28, 36, '#e8c27a', { r: 8, sw: 3 }) + [...Array(6)].map((_, i) => Ci(sin(i * 2 + u * 9) * 40, -170 - ((u * 2 + i / 6) % 1) * 220, 10, '#fff3c4', { sw: 2 })).join('') : R(-14, -186, 28, 36, '#e8c27a', { r: 8, sw: 3 })));
const pupitre = (col = BLUE, k = 1) => G(`scale(${k})`, Pa('M-150,-220H150L110,180H-110Z', col, { sw: 6 }) + R(-170, -250, 340, 40, '#ffffff', { r: 10, sw: 5 }) + Li('M60,-250L100,-360', INK, 6) + El(104, -370, 16, 24, '#3a3f52', { sw: 4 }) + Ci(0, -40, 50, '#ffffff', { sw: 4, op: 0.6 }));
const quote = (txt, w = 820) => R(-w / 2, -110, w, 220, '#ffffff', { r: 26, sw: 7 }) + Tx(-w / 2 + 60, -20, '«', 120, '#c9ced8', { font: 'LG' }) + Tx(0, 30, txt, 62, NAVY, { font: 'LG' });
const hourglass = (u, k = 1) => G(`scale(${k}) rotate(${(u * 120) % 360})`, R(-110, -170, 220, 30, '#8d5a34', { r: 8, sw: 5 }) + R(-110, 140, 220, 30, '#8d5a34', { r: 8, sw: 5 }) + Pa('M-80,-140H80Q80,-40 10,0Q80,40 80,140H-80Q-80,40 -10,0Q-80,-40 -80,-140Z', '#e9f4ff', { sw: 5 }) + Pa('M-50,-110H50Q40,-60 0,-30Q-40,-60 -50,-110Z', '#ffd23f', { stroke: false }) + Pa('M-60,130H60Q40,80 0,70Q-40,80 -60,130Z', '#ffd23f', { stroke: false }));
const bill = (x, y, rot, k = 1) => G(`translate(${x},${y}) rotate(${rot}) scale(${k})`, R(-70, -36, 140, 72, '#8fd18f', { r: 6, sw: 4 }) + Ci(0, 0, 20, '#c8f0c8', { sw: 3 }) + Tx(0, 12, '€', 30, '#2f6b2f', { font: 'LG' }));
const billRain = (u, n = 18) => { let s = ''; for (let i = 0; i < n; i++) { const y = ((u * 420 + i * 173) % 1900) - 250; s += bill((i * 151) % 1100 - 20, y, sin(u * 3 + i) * 50); } return s; };
const bank = () => room('#e3ecf5', '#b8bcc6') + R(-300, 980, 1680, 200, '#8d5a34', { sw: 6 }) + R(140, 120, 800, 130, NAVY, { r: 14, sw: 6 }) + Tx(540, 210, 'BANQUE', 76, '#ffd23f', { font: 'LG' });
const dossier = (label, k = 1) => G(`scale(${k})`, R(-170, -220, 340, 440, '#f7f3ea', { sw: 5 }) + Tx(0, -150, label, 40, INK, { font: 'LG' }) + [...Array(6)].map((_, i) => Li(`M-130,${-80 + i * 40}H130`, '#9aa3b5', 6)).join(''));
const court = () => { let s = room('#e9dcc6', '#a9744a') + R(-300, 300, 1680, 40, '#8d5a34', { stroke: false }); for (let i = 0; i < 4; i++) s += R(-100 + i * 330, 340, 60, 700, '#d9c7a3', { sw: 5 }); return s + R(240, 900, 600, 250, '#8d5a34', { r: 10, sw: 6 }) + G('translate(540,880) rotate(-20)', R(-80, -30, 160, 60, '#6b4a2f', { r: 14, sw: 5 }) + R(-10, 30, 20, 120, '#6b4a2f', { sw: 4 })); };
const stairs = (lvl, u) => { const L = ['1re INSTANCE', 'APPEL', 'CASSATION']; let s = ''; L.forEach((l, i) => { const on = i <= lvl, x = -330 + i * 330, h = 120 + i * 110; s += R(x - 150, -h, 300, h, on ? ['#5aa0e8', '#ffd23f', RED][i] : '#d9dde6', { r: 10, sw: 6 }) + Tx(x, -h + 64, l, 44, on ? '#ffffff' : '#9aa3b5', { font: 'LG', stroke: on ? INK : 'none', sw: on ? 5 : 0 }); }); return s; };
const calc = (k = 1, txt = '60', smoke = 0, u = 0) => G(`scale(${k})`, R(-150, -220, 300, 440, '#2b2f3a', { r: 30, sw: 6 }) + R(-120, -190, 240, 110, '#c9f2c9', { r: 10, stroke: false }) + Tx(100, -110, txt, 80, INK, { font: 'LG', anchor: 'end' }) + [...Array(12)].map((_, i) => R(-115 + (i % 3) * 82, -50 + Math.floor(i / 3) * 62, 66, 48, i === 11 ? RED : '#9aa3b5', { r: 8, stroke: false })).join('') + (smoke ? [...Array(4)].map((_, i) => { const a = (u * 0.8 + i / 4) % 1; return Ci(-60 + i * 40 + sin(a * 6) * 20, -240 - a * 240, 30 + a * 40, '#9aa3b5', { stroke: false, op: 0.6 * (1 - a) }); }).join('') : ''));
const tv = (x, y, k = 1, inner = '', on = true) => G(`translate(${x},${y}) scale(${k})`, R(-300, -190, 600, 380, '#1d1a26', { r: 18, sw: 6 }) + `<clipPath id="tvc"><rect x="-275" y="-165" width="550" height="330" rx="8"/></clipPath><rect x="-275" y="-165" width="550" height="330" rx="8" fill="${on ? '#bfe6ff' : '#14121c'}"/><g clip-path="url(#tvc)">${on ? inner : ''}</g>` + Li('M-60,190L-90,250M60,190L90,250', INK, 10));
const debate = (u, promis) => { let s = R(-275, -165, 550, 330, '#2b3a6b', { stroke: false }) + M.beams(u, 4, 0.15); ['#5aa0e8', RED, '#3dc9a5', '#ffd23f', '#7b3fe4'].forEach((c, i) => { s += G(`translate(${-220 + i * 110},120)`, pupitre(c, 0.28)); if (promis) s += PopAt(u, promis + i * 0.15, -220 + i * 110, -80 + (i % 2) * 60, R(-60, -26, 120, 52, '#ffffff', { r: 14, sw: 3 }) + Tx(0, 12, 'PROMIS !', 22, c, { font: 'LG' })); }); return s; };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · titre
  { at: 'Pourquoi', cam: { from: [540, 1000, 1.08], to: [540, 960, 1.0], dur: 0.6, ease: 'out' }, draw(u) {
    let s = M.rays(u, '#2b3a6b', '#1f2a52') + G('translate(540,1250)', urne(1.5, clamp(u / 1.2)));
    s += PopAt(u, 0.05, 540, 420, tag('POURQUOI C\'EST HORRIBLE', '#ffffff', 54, INK)) + PopAt(u, 0.4, 540, 600, tag('DE VOTER', BLUE, 66)) + PopAt(u, 0.8, 540, 780, tag('POUR LE RN', RED, 70));
    return s; } },
  // 2 · VOICI PATRICK · il ne fait plus confiance à personne
  { at: 'Voici Patrick', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const conf = u > sh.w('ne fait plus') - 0.1;
    let s = M.rays(u, '#ffe27a', '#ffc93f') + ch(A.p, { x: 540, y: 1430, scale: 2.4, t: u, expr: conf ? 'serious' : 'happy', pose: conf ? 'cross' : 'wave' });
    s += PopAt(u, 0.05, 540, 330, M.title('VOICI', 'PATRICK', 0, 0, 120));
    if (conf) s += PopAt(u, sh.w('confiance') - 0.2, 540, 560, tag('CONFIANCE : 0', RED, 58));
    return s; } },
  // 3 · Alors il vote pour ceux qui promettent de tout changer
  { at: 'Alors il vote', cam: { from: [540, 960, 1.0], to: [540, 940, 1.06] }, draw(u, sh) {
    let s = M.rays(u, '#dfe8ff', '#c7d4f5') + G('translate(800,1240)', urne(0.9, clamp((u - 0.3) / 0.8)));
    s += ch(A.p, { x: 360, y: 1430, scale: 2.3, t: u, expr: 'smug', pose: 'reach' });
    s += PopAt(u, sh.w('promettent') - 0.3, 330, 520, G('rotate(-10)', megaphone(1.2))) + PopAt(u, sh.w('tout changer') - 0.3, 680, 480, bubble('ON VA TOUT CHANGER !', 0.85, 58, -60));
    return s; } },
  // 4 · À 45 ans, en 2017 : sortir de l'euro. Un tiroir pour les francs. Au cas où.
  { at: 'À 45 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.06] }, draw(u, sh) {
    const flip = clamp((u - sh.w('sortir de') + 0.2) / 0.6), dr = u > sh.w('prépare un tiroir') - 0.2, wink = u > sh.w('Au cas où') - 0.1;
    let s = salon() + ch(A.p, { x: 300, y: 1430, scale: 2.3, t: u, expr: wink ? 'smug' : 'happy', pose: dr ? 'point' : 'idle' });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 45 ANS')) + PopAt(u, sh.w('2017') - 0.1, 540, 360, tag('2017', NAVY, 50));
    const cx = Math.abs(Math.cos(flip * Math.PI)); s += G('translate(760,620)', flip < 0.5 ? coin('€', '#e0a840', 1.2, Math.max(0.05, cx)) : coin('F', '#5aa0e8', 1.2, Math.max(0.05, cx)));
    if (dr) s += PopAt(u, sh.w('prépare un tiroir') - 0.2, 760, 1060, drawer(1, 0));
    if (wink) s += PopAt(u, sh.w('Au cas où') - 0.1, 400, 600, bubble('Au cas où…', 0.8, 54, -40));
    return s; } },
  // 5 · À 47 ans, la sortie de l'euro disparaît du programme. Il vide son tiroir. Personne ne l'a prévenu.
  { at: 'À 47 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const er = clamp((u - sh.w('disparaît') + 0.3) / 1.2), vide = u > sh.w('Patrick vide') - 0.2, nobody = u > sh.w('Personne') - 0.1;
    let s = salon();
    if (!vide) s += G('translate(540,820) scale(0.95)', programme(er, u)) + ch(A.p, { x: 160, y: 1440, scale: 2.0, t: u, expr: er > 0.5 ? 'shocked' : 'neutral', pose: 'idle' });
    else s += ch(A.p, { x: 360, y: 1430, scale: 2.3, t: u, expr: nobody ? 'worried' : 'sad', pose: nobody ? 'shrug' : 'hold' }) + G('translate(780,1080)', drawer(1, 0)) + (nobody ? PopAt(u, sh.w('Personne') - 0.1, 540, 560, tag('PERSONNE NE L\'A PRÉVENU', '#9aa3b5', 44)) + PopAt(u, sh.w('Personne'), 360, 760, Tx(0, 0, '?', 140, '#ffd23f', { font: 'LG', stroke: INK, sw: 8 })) : '');
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 47 ANS'));
    return s; } },
  // 6 · À 50 ans : retraite à 60 ans pour ceux qui ont commencé tôt. Il a commencé à 17 ans. Il compte les jours.
  { at: 'À 50 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const st = u > sh.w('Patrick a commencé') - 0.2, cnt = u > sh.w('Il compte') - 0.1;
    let s = M.rays(u, '#c9f2c9', '#9fe09f') + ch(A.p, { x: 300, y: 1430, scale: 2.3, t: u, expr: cnt ? 'joy' : 'happy', pose: cnt ? 'point' : 'cheer' });
    s += PopAt(u, sh.w('retraite à 60') - 0.2, 760, 760, calendar('60', 'RETRAITE', '#3dc9a5'), 0.9);
    if (cnt) { const d = Math.max(0, Math.floor((u - sh.w('Il compte')) * 9)); s += G('translate(760,1180)', [...Array(Math.min(14, d))].map((_, i) => Li(`M${-200 + (i % 7) * 60},${(Math.floor(i / 7)) * 60}l40,40M${-160 + (i % 7) * 60},${(Math.floor(i / 7)) * 60}l-40,40`, RED, 7)).join('')); }
    if (st) s += PopAt(u, sh.w('Patrick a commencé') - 0.2, 260, 560, M.insert(0, 0, 180, ch(A.pYoung, { x: 0, y: 230, scale: 1.3, t: u, expr: 'happy', pose: 'hold', holdR: R(-14, -60, 28, 120, '#9aa3b5', { r: 6, sw: 3 }), shadow: false }), { bg: '#ffe3c4' })) + PopAt(u, sh.w('17 ans') - 0.1, 260, 790, tag('DÈS 17 ANS', '#e8590c', 40));
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 50 ANS'));
    return s; } },
  // 7 · À 52 ans : en tête au 1er tour, champagne. 2nd tour : troisième. Il range le champagne.
  { at: 'À 52 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const t2 = u > sh.w('Au second tour') - 0.1, rng = u > sh.w('range') - 0.2, cham = u > sh.w('sort le champagne') - 0.2;
    let s = (t2 ? M.rays(u, '#e9eef5', '#d6dcea') : M.rays(u, '#ffe27a', '#ffc93f') + (cham ? S.confetti(u, 50) : ''));
    s += G('translate(540,1150)', podium(t2 ? 3 : 1));
    s += ch(A.p, { x: t2 ? 840 : 540, y: t2 ? 1030 : 890, scale: 1.5, t: u, expr: t2 ? 'sad' : 'laugh', pose: t2 ? 'hold' : (cham ? 'cheer' : 'idle'), shadow: false, holdR: t2 ? G('scale(0.5)', champagne(0)) : undefined });
    if (cham && !t2) s += G(`translate(${700},${780}) rotate(20)`, champagne(clamp((u - sh.w('sort le champagne')) / 0.4), u));
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 52 ANS')) + (t2 ? PopAt(u, sh.w('troisième') - 0.1, 540, 420, tag('2nd TOUR : 3e', '#9aa3b5', 56)) : PopAt(u, sh.w('en tête') - 0.1, 540, 420, tag('1er TOUR : EN TÊTE', '#3dc9a5', 52)));
    if (rng) s += PopAt(u, sh.w('range') - 0.1, 840, 600, Tx(0, 0, '…', 120, INK, { font: 'LG' }));
    return s; } },
  // 8 · « Dans un second temps. » Patrick ne sait pas combien de temps dure un second temps.
  { at: 'Et sur la retraite', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const q = u > sh.w('Dans un second') - 0.2, pat = u > sh.w('Patrick ne sait') - 0.2;
    let s = M.rays(u, '#2b3a6b', '#1f2a52') + M.beams(u, 4, 0.12);
    if (!pat) s += G('translate(540,1250)', pupitre(BLUE, 1.2)) + PopAt(u, 0.1, 540, 360, tag('RETRAITES ?', '#ffffff', 56, INK)) + (q ? PopAt(u, sh.w('Dans un second') - 0.2, 540, 620, quote('Dans un second temps.')) + PopAt(u, sh.w('Dans un second') + 0.4, 540, 780, Tx(0, 0, '— J. Bardella, juin 2024', 34, '#ffffff', { font: 'LG' })) : '');
    else { s = M.rays(u, '#e9eef5', '#d6dcea') + ch(clamp((u - sh.w('Patrick ne sait')) / 2) > 0.5 ? A.pGrey : A.p, { x: 340, y: 1430, scale: 2.3, t: u, expr: 'worried', pose: 'shrug' }) + G('translate(780,760)', hourglass(u, 1.2)) + PopAt(u, sh.w('second temps') - 0.2, 540, 300, tag('UN « SECOND TEMPS » = ?', NAVY, 46)); }
    return s; } },
  // 9 · 2014 : plus de 9 millions empruntés à une banque tchéco-russe. Patrick : prêt auto refusé.
  { at: 'Puis il apprend', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    const me = u > sh.w('Patrick lui') - 0.2;
    if (!me) { let s = M.rays(u, '#c9f2c9', '#9fe09f') + billRain(u, 22) + ch(A.p, { x: 540, y: 1450, scale: 2.2, t: u, expr: u > sh.w('neuf millions') - 0.2 ? 'shocked' : 'neutral', pose: u > sh.w('neuf millions') ? 'hands_face' : 'idle' });
      return s + PopAt(u, sh.w('2014') - 0.1, 540, 300, tag('2014', NAVY, 56)) + PopAt(u, sh.w('neuf millions') - 0.2, 540, 520, card('9 400 000 €', 'EMPRUNTÉS', '#2f8f6f', 700)) + PopAt(u, sh.w('tchécorusse') - 0.3, 540, 760, tag('BANQUE TCHÉCO-RUSSE', RED, 46)); }
    let s = bank() + ch(A.banquier, { x: 800, y: 1000, scale: 1.7, t: u, expr: 'smug', pose: 'point', flip: true, shadow: false }) + R(-300, 980, 1680, 200, '#8d5a34', { sw: 6 }) + ch(A.p, { x: 300, y: 1440, scale: 2.3, t: u, expr: u > sh.w('refuser') ? 'sad' : 'happy', pose: 'idle' });
    s += G('translate(560,820) rotate(-6)', dossier('PRÊT AUTO', 0.7)) + PopAt(u, sh.w('refuser') - 0.1, 560, 840, stamp('REFUSÉ', RED, 60, -14));
    return s; } },
  // 10 · À 53 ans : condamnée, appel, peine réduite, cassation
  { at: 'À 53 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    const lvl = u < sh.w('Elle fait appel') - 0.1 ? 0 : u < sh.w('Elle va en cassation') - 0.1 ? 1 : 2;
    let s = court() + G('translate(540,1400) scale(0.92)', stairs(lvl, u));
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 53 ANS'));
    s += PopAt(u, sh.w('condamnée') - 0.2, 540, 420, tag('CONDAMNÉE EN 1re INSTANCE', RED, 42));
    if (u > sh.w('Sa peine') - 0.1) s += PopAt(u, sh.w('Sa peine') - 0.1, 540, 600, tag('APPEL : PEINE RÉDUITE', '#ffd23f', 42, INK));
    if (lvl === 2) s += PopAt(u, sh.w('cassation') - 0.2, 540, 780, tag('PAS DÉFINITIF', '#5aa0e8', 42));
    return s; } },
  // 11 · Patrick ne comprend plus rien. Mais il connaît le mot « cassation ».
  { at: 'Patrick ne comprend', cam: { from: [540, 960, 1.0], to: [540, 920, 1.08] }, draw(u, sh) {
    const know = u > sh.w('Mais il connaît') - 0.1;
    let s = (know ? M.rays(u, '#ffe27a', '#ffc93f') : M.rays(u, '#e9eef5', '#d6dcea')) + ch({ ...A.p, accessory: know ? 'glasses' : undefined }, { x: 540, y: 1430, scale: 2.4, t: u, expr: know ? 'smug' : 'shocked', pose: know ? 'hold_up' : 'hands_face', holdR: know ? G('scale(0.6)', R(-110, -80, 220, 160, '#7b3fe4', { r: 10, sw: 5 }) + Tx(0, 14, 'DICO', 40, '#ffffff', { font: 'LG' })) : undefined });
    if (!know) s += M.burstLines(540, 700, 140, 260, 12, u) + PopAt(u, 0.1, 540, 420, Tx(0, 0, '???', 140, '#ffd23f', { font: 'LG', stroke: INK, sw: 9 }));
    else s += PopAt(u, sh.w('cassation') - 0.2, 540, 420, tag('« CASSATION » ✓', '#3dc9a5', 60)) + S.confetti(u, 25);
    return s; } },
  // 12 · À 54 ans : retraite à 62 ans, voire 60, à partir de 2028. Il refait ses calculs. Encore.
  { at: 'À 54 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05], shake: 2 }, draw(u, sh) {
    const calcOn = u > sh.w('Patrick refait') - 0.2, enc = u > sh.w('Encore') - 0.1;
    const nums = ['62', '60', '62', '60']; const n = u < sh.w('voire') - 0.1 ? '62' : nums[Math.floor(u * 3) % 4];
    let s = M.rays(u, '#ffe3ec', '#ffc7d8') + ch(A.pGrey, { x: 300, y: 1430, scale: 2.3, t: u, expr: enc ? 'sleepy' : 'worried', pose: calcOn ? 'hands_face' : 'idle' });
    s += PopAt(u, 0.05, 540, 200, M.badge(0, 0, 'À 54 ANS')) + PopAt(u, sh.w('nouvelle promesse') - 0.1, 540, 380, tag('NOUVELLE PROMESSE', RED, 50));
    s += PopAt(u, sh.w('la retraite') - 0.2, 760, 900, calc(1.0, n, calcOn ? 1 : 0, u)) + PopAt(u, sh.w('2028') - 0.1, 760, 560, tag('EN 2028', NAVY, 44));
    if (enc) s += PopAt(u, sh.w('Encore') - 0.1, 320, 700, stamp('ENCORE', '#e8590c', 64, -8));
    return s; } },
  // 13 · Ce soir, Patrick regarde le débat. Tout le monde lui promet tout.
  { at: 'Ce soir', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 900, 1.08] }, draw(u, sh) {
    let s = salon() + sofa() + tv(540, 620, 1.1, debate(u, sh.w('Tout le monde') - 0.2));
    s += ch(A.pSofa, { x: 540, y: 1300, scale: 2.0, t: u, expr: u > sh.w('promet tout') - 0.2 ? 'sleepy' : 'neutral', pose: 'sit', view: 'back', shadow: false });
    return s; } },
  // 14 · Il éteint la télé. « Moi, je voulais juste qu'on m'écoute. »
  { at: 'Il éteint', cam: { from: [540, 1000, 1.0], to: [540, 1040, 1.1] }, draw(u, sh) {
    let s = salon() + R(-300, -300, 1680, 2600, '#1b1440', { stroke: false, op: 0.3 }) + sofa('#6d5a50') + tv(540, 560, 0.9, '', false);
    s += ch(A.pSofa, { x: 360, y: 1300, scale: 2.0, t: u, expr: 'sad', pose: 'sit', shadow: false, talk: u > sh.w('Moi je voulais') - 0.1 && u < sh.w("m'écoute", 'end') });
    s += ch(A.fille, { x: 740, y: 1300, scale: 1.85, t: u, expr: 'neutral', pose: 'phone', sit: true, shadow: false, flip: true });
    s += PopAt(u, sh.w('Moi je voulais') - 0.1, 540, 780, bubble('Moi, je voulais juste qu\'on m\'écoute.', 0.66, 54, -120));
    return s; } },
  // 15 · Elle pose son téléphone. « Alors raconte, papa. Je t'écoute. »
  { at: 'Elle pose', cam: { from: [540, 1000, 1.05], to: [540, 960, 1.15] }, draw(u, sh) {
    const warm = clamp((u - sh.w('Alors raconte') + 0.3) / 1.2);
    let s = salon() + `<g opacity="${warm.toFixed(2)}">${M.rays(u, '#ffe27a', '#ffc93f')}</g>` + sofa('#8d6e63');
    s += ch(A.pSofa, { x: 360, y: 1300, scale: 2.0, t: u, expr: warm > 0.5 ? 'love' : 'sad', pose: 'sit', shadow: false });
    s += ch(A.fille, { x: 720, y: 1300, scale: 1.85, t: u, expr: 'happy', pose: warm > 0.6 ? 'hug' : 'sit', shadow: false, flip: true });
    s += PopAt(u, sh.w('Alors raconte') - 0.1, 700, 820, bubble('Alors raconte, papa.', 0.75, 54, 40));
    if (u > sh.w('Je t\'écoute') - 0.1) s += PopAt(u, sh.w('Je t\'écoute') - 0.1, 700, 660, bubble('Je t\'écoute. ❤', 0.75, 54, 40)) + [...Array(6)].map((_, i) => { const a = (u * 0.4 + i / 6) % 1; return S.realHeart(250 + i * 120, 1150 - a * 500, 0.8, 1 - a); }).join('');
    return s; } },
];

export default {
  captionY: 1560,
  captionFont: 'LG',
  shots,
  sfx: [
    { shot: 1, name: 'whoosh', at: 0.05, gain: -26 }, { shot: 1, name: 'pop', at: 0.8, gain: -28 },
    { shot: 2, name: 'pop', at: 0.1, gain: -26 }, { shot: 2, name: 'knock', at: 'confiance', gain: -28 },
    { shot: 3, name: 'ding', at: 'promettent', gain: -26 }, { shot: 3, name: 'cheer', at: 'tout changer', gain: -32 },
    { shot: 4, name: 'cash', at: 'sortir de', gain: -26 }, { shot: 4, name: 'creak', at: 'prépare un tiroir', gain: -28 }, { shot: 4, name: 'pop', at: 'Au cas où', gain: -28 },
    { shot: 5, name: 'whoosh', at: 'disparaît', gain: -26 }, { shot: 5, name: 'knock', at: 'Patrick vide', gain: -28 }, { shot: 5, name: 'pop', at: 'Personne', gain: -28 },
    { shot: 6, name: 'ding', at: 'retraite à 60', gain: -26 }, { shot: 6, name: 'pop', at: 'Patrick a commencé', gain: -28 },
    { shot: 7, name: 'cheer', at: 'en tête', gain: -28 }, { shot: 7, name: 'pop', at: 'sort le champagne', gain: -24 }, { shot: 7, name: 'boom', at: 'troisième', gain: -28 },
    { shot: 8, name: 'riser', at: 'Dans un second', gain: -30 }, { shot: 8, name: 'ding', at: 'second temps', gain: -28 },
    { shot: 9, name: 'cash', at: 'neuf millions', gain: -24 }, { shot: 9, name: 'knock', at: 'refuser', gain: -24 },
    { shot: 10, name: 'boom', at: 'condamnée', gain: -30 }, { shot: 10, name: 'boom', at: 'Elle fait appel', gain: -30 }, { shot: 10, name: 'boom', at: 'Elle va en cassation', gain: -30 },
    { shot: 11, name: 'sparkle', at: 'Mais il connaît', gain: -26 },
    { shot: 12, name: 'pop', at: 'nouvelle promesse', gain: -26 }, { shot: 12, name: 'pop', at: 'la retraite', gain: -28 }, { shot: 12, name: 'knock', at: 'Encore', gain: -26 },
    { shot: 13, name: 'hum', at: 0, gain: -32 },
    { shot: 14, name: 'creak', at: 0.05, gain: -28 }, { shot: 14, name: 'pad', at: 'Moi je voulais', gain: -32 },
    { shot: 15, name: 'pad', at: 0, gain: -30 }, { shot: 15, name: 'sparkle', at: 'Je t\'écoute', gain: -28 },
  ],
};
