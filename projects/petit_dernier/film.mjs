// « Pourquoi c'est horrible d'être le petit dernier de six enfants » — 32 shots, 2D reference style, ~84 s.
// Visual and sound effects follow script_annote.md. render: node director/engine2d/render_film.js projects/petit_dernier
import { drawCharacter as CH, drawCat, SKINS, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
const AN = (app, x, y, k) => { const p = proportions(app); return { chest: [x, y + (p.top + p.th * 0.62) * k], mouth: [x, y + (p.headY + p.hry * 0.6) * k], head: [x, y + p.headY * k], above: [x, y + (p.headY - p.hry * 1.4) * k - 40] }; };
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const speed = (u, n = 14) => { let s = ''; for (let i = 0; i < n; i++) { const y = 300 + ((i * 137) % 1300), x = ((u * 2400 + i * 300) % 1700) - 300; s += Li(`M${x},${y}h-${120 + (i % 3) * 60}`, '#ffffff', 8, ' opacity="0.8"'); } return s; };

// ------------------------------------------------------------------ cast: Nino (6th) + Jade, Tom, Inès, Sami, Léa + parents
const NINO = { gender: 'm', skin: '#f2c09c', hair: { style: 'spiky', color: '#ff7a1a' } };
const nino = (age, top, o = {}) => ({ ...NINO, age, top, bottom: o.bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ff7a1a', ...o.x });
const A = {
  bebe: nino('baby', { type: 'long', color: '#c9c2b4', emblem: 'star', emblemColor: '#9aa3b5', emblemBg: '#e9e4d8' }, { bottom: { type: 'pants', color: '#c9c2b4' } }),
  k: nino('kid', { type: 'hoodie', color: '#9b6bf0' }),
  t: nino('teen', { type: 'hoodie', color: '#7b3fe4' }),
  tBlue: nino('teen', { type: 'hoodie', color: '#7b3fe4' }, { x: { skin: '#a9d4ff' } }),
  tree: nino('kid', { type: 'long', color: '#3c9a52' }, { bottom: { type: 'pants', color: '#7a4a26' } }),
  a18: nino('teen', { type: 'blazer', color: '#c9a47a', shirt: '#ffffff', tie: false }, { bottom: { type: 'pants', color: '#2b3150' } }),
  jade: { age: 'teen', gender: 'f', skin: '#c98d5e', hair: { style: 'ponytail', color: '#3b2314', tie: '#ff6b9a' }, top: { type: 'tee', color: '#ff9ab8', emblem: 'heart', emblemColor: '#ffffff' }, bottom: { type: 'skirt', color: '#2b3150' }, shoes: '#ffffff' },
  jadeAd: { age: 'adult', gender: 'f', skin: '#c98d5e', hair: { style: 'ponytail', color: '#3b2314', tie: '#ff6b9a' }, top: { type: 'long', color: '#ff9ab8' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  tom: { age: 'teen', gender: 'm', skin: '#d9a878', hair: { style: 'short', color: '#2a1a12' }, top: { type: 'hoodie', color: '#3d8bff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#222222' },
  tomAd: { age: 'adult', gender: 'm', skin: '#d9a878', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: { type: 'hoodie', color: '#3d8bff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#222222' },
  ines: { age: 'teen', gender: 'f', skin: '#b0703f', hair: { style: 'puffs', color: '#1b1210' }, top: { type: 'dress', color: '#ffd23f', sleeves: 'short' }, bottom: { type: 'skirt', color: '#ffd23f' }, shoes: '#ffffff' },
  inesP: { age: 'teen', gender: 'f', skin: '#b0703f', hair: { style: 'puffs', color: '#1b1210' }, crown: true, top: { type: 'dress', color: '#ff9ab8', sleeves: 'short' }, bottom: { type: 'skirt', color: '#ff9ab8' }, shoes: '#ffd23f' },
  sami: { age: 'kid', gender: 'm', skin: '#c98d5e', hair: { style: 'curly', color: '#2a1a12' }, top: { type: 'tee', color: '#22b07d', emblem: 'star', emblemColor: '#22b07d' }, bottom: { type: 'shorts', color: '#1f2340' }, shoes: '#ffffff' },
  lea: { age: 'kid', gender: 'f', skin: '#e0b088', hair: { style: 'bob', color: '#5d3a1a' }, top: { type: 'tee', color: '#ff7a1a', emblem: 'heart' }, bottom: { type: 'skirt', color: '#3a4a6b' }, shoes: '#ffffff' },
  mere: { age: 'adult', gender: 'f', skin: '#c98d5e', hair: { style: 'bob', color: '#3b2314' }, top: { type: 'long', color: '#ff7a1a' }, bottom: { type: 'pants', color: '#1f3a68' }, shoes: '#1b1b1b' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#d9a878', hair: { style: 'short', color: '#5d3a1a' }, hat: 'cap', hatColor: '#2e9e4f', beard: true, top: { type: 'tee', color: '#2e9e4f', plaid: '#0f4d26' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
};
const SIBS = [A.jade, A.tom, A.ines, A.sami, A.lea];
const NAMES = ['JADE', 'TOM', 'INÈS', 'SAMI', 'LÉA'];
const SKL = Object.values(SKINS), HAIRS = ['short', 'curly', 'ponytail', 'bob', 'buzz', 'puffs', 'side_part', 'long', 'locs'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b'];
const TOPS = ['#ff6b6b', '#3dc9a5', '#ffd23f', '#5b6ee1', '#ff9ab8', '#22b07d', '#ff7a1a'];
function extra(i, age, o = {}) { const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1; const st = HAIRS[Math.floor(r(1) * HAIRS.length)];
  return { age, gender: ['ponytail', 'bob', 'puffs', 'long'].includes(st) ? 'f' : 'm', skin: SKL[Math.floor(r(2) * SKL.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, top: { type: r(4) < 0.4 ? 'hoodie' : 'tee', color: TOPS[Math.floor(r(5) * TOPS.length)] }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff', ...o }; }
// family photo (wall frame / opening shot): the 5 siblings + parents, Nino cut at the edge or centred
function familyPhoto(u, ninoX, sharp = true, o = {}) {
  let s = '';
  const row = [[150, A.pere, 1.55], [880, A.mere, 1.55]];
  for (const [x, app, k] of row) s += CH(app, { x, y: 1250, scale: k, t: u, expr: o.expr || 'joy', pose: o.pose, still: !o.pose });
  [[300, 1], [420, 0], [540, 2], [660, 3], [780, 4]].forEach(([x, i]) => { s += CH(SIBS[i], { x, y: 1290, scale: [1.5, 1.45, 1.45, 1.6, 1.6][i], t: u + i, expr: o.expr || 'joy', pose: o.pose, still: !o.pose }); });
  s += CH(o.ninoApp || A.k, { x: ninoX, y: 1320, scale: 1.6, t: u, expr: o.ninoExpr || 'happy', pose: o.ninoPose, still: !o.ninoPose });
  return s;
}
const photoFrame = (inner, x0 = 60, y0 = 360, w = 960, h = 1060) => `<clipPath id="pf"><rect x="${x0}" y="${y0}" width="${w}" height="${h}"/></clipPath>` + R(x0 - 30, y0 - 30, w + 60, h + 60, '#d8b27a', { r: 10, sw: 7 }) + R(x0, y0, w, h, '#bfe6ff', { sw: 4 }) + `<g clip-path="url(#pf)">${R(x0, y0 + h * 0.62, w, h, '#9fdc8f', { stroke: false })}${inner}</g>` + R(x0, y0, w, h, 'none', { sw: 6 });
// small photo contents for the album (200x160 slot)
const mini = (app, o = {}) => CH(app, { x: o.x ?? 100, y: o.y ?? 200, scale: o.k ?? 0.62, still: true, blink: 0, expr: o.expr || 'joy', pose: o.pose });

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · family photo, Nino cut at the edge — push in, shutter flash
  { at: 'Pourquoi', cam: { from: [540, 900, 1.0], to: [820, 1060, 1.3] }, draw(u) {
    let s = R(-300, -300, 1680, 2600, '#f4ecdf', { stroke: false }) + photoFrame(familyPhoto(u, 1010, true, { ninoExpr: 'worried' }));
    if (u < 0.12) s += R(-300, -300, 1680, 2600, '#ffffff', { stroke: false, op: 0.85 - u * 7 });
    return s; } },
  // 2 · « À ta naissance, il n'y a plus de place dans l'album photo »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#e0866a' }) + dim(0.15);
    const ph = SIBS.concat(SIBS).slice(0, 12).map((a, i) => ({ svg: mini(a, { k: 0.55, y: 190 }), bg: ['#bfe6ff', '#ffe7a8', '#ffd6e6', '#d3f5c9'][i % 4] }));
    s += G(`translate(540,1050) scale(${0.9 + 0.1 * pop(u, 0.1)})`, S.album(0, 0, 1, ph));
    s += PopAt(u, sh.w('plus de place'), 540, 560, R(-260, -60, 520, 120, '#ff6b6b', { r: 24, sw: 6 }) + Tx(0, 22, 'COMPLET', 70, '#ffffff'));
    return s; } },
  // 3 · « Ta seule photo de bébé, c'est toi, flou, derrière ta sœur »
  { at: 'Ta seule photo', cam: { from: [540, 900, 1.0], to: [540, 900, 1.08] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    const blur = u > sh.w('flou') ? 7 : 7;
    const inner = `<filter id="bb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="${blur}"/></filter><g filter="url(#bb)">${CH(A.bebe, { x: 640, y: 1250, scale: 2.2, still: true, blink: 0, expr: 'happy' })}</g>` + CH(A.lea, { x: 420, y: 1460, scale: 2.6, still: true, blink: 0, expr: 'joy', pose: 'cheer' });
    s += G(`rotate(-3,540,900) translate(540,900) scale(${pop(u, 0.05, 0.3)}) translate(-540,-900)`, R(130, 320, 820, 1060, '#ffffff', { r: 10, sw: 6 }) + `<clipPath id="sp"><rect x="170" y="360" width="740" height="840"/></clipPath><rect x="170" y="360" width="740" height="840" fill="#ffe7a8"/><g clip-path="url(#sp)">${inner}</g>` + R(170, 360, 740, 840, 'none', { sw: 4 }) + Tx(540, 1300, 'bébé ?', 64, '#9aa3b5', { font: 'LG' }));
    if (u > sh.w('flou')) s += G(`translate(760,560) scale(${pop(u, sh.w('flou'))})`, Ci(0, 0, 70, '#ffd23f', { sw: 6 }) + Tx(0, 26, '?', 80, INK0()));
    return s; } },
  // 4 · « À 2 ans, tous tes vêtements ont déjà vécu cinq vies »
  { at: 'À 2 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 900, 1.12] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.bebe, { x: 540, y: 1330, scale: 2.8, t: u, expr: 'neutral', pose: 'idle' });
    NAMES.forEach((n, i) => { s += PopAt(u, sh.w('cinq vies') - 0.5 + i * 0.12, 200 + (i % 3) * 340, 520 + Math.floor(i / 3) * 140, S.tag(0, 0, n, 0.9, true)); });
    return s; } },
  // 5 · « Ton body dit encore : champion de judo deux mille douze »
  { at: 'Ton body', cam: { from: [540, 1060, 1.6], to: [540, 1080, 1.9] }, draw(u, sh) {
    let s = D.chambre(u) + ch(A.bebe, { x: 540, y: 1330, scale: 2.8, t: u, expr: 'serious', pose: 'idle' });
    const [cx, cy] = AN(A.bebe, 540, 1330, 2.8).chest;
    s += PopAt(u, sh.w('champion'), cx, cy - 10, Tx(0, -6, 'CHAMPION', 34, '#4a4f5a', { font: 'LG', stroke: '#ffffff', sw: 6 }) + Tx(0, 34, 'JUDO 2012', 38, '#c0392b', { font: 'LG', stroke: '#ffffff', sw: 6 }));
    return s; } },
  // 6 · « À 4 ans, à table, tu n'as jamais eu une frite chaude » — the plate travels along the table
  { at: 'À 4 ans', trans: 'white', cam: { from: [300, 980, 1.05], to: [760, 980, 1.05] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    const seats = [[60, A.pere], [230, A.jade], [400, A.tom], [570, A.ines], [740, A.sami], [910, A.lea]];
    for (const [x, app] of seats) s += ch(app, { x, y: 1250, scale: 1.45, t: u + x, expr: 'joy', pose: 'sit', shadow: false });
    s += ch(A.k, { x: 1080, y: 1250, scale: 1.45, t: u, expr: 'worried', pose: 'sit', shadow: false });
    s += R(-300, 1230, 1680, 60, '#d99a62', { r: 10 }) + R(-300, 1290, 1680, 400, '#c98b55', { stroke: false });
    const px = 60 + clamp(u / 2.8) * 1000, fr = Math.max(0, 8 - Math.floor(u * 3));
    s += S.plate(px, 1235, 1.0, false) + [...Array(fr)].map((_, i) => R(px - 50 + (i % 4) * 24, 1200 - Math.floor(i / 4) * 16, 12, 44, '#ffd23f', { r: 4, sw: 2.5, extra: ` transform="rotate(${(i * 37) % 60 - 30},${px - 44 + (i % 4) * 24},1220)"` })).join('');
    return s; } },
  // 7 · « Quand le plat arrive jusqu'à toi, il reste du persil »
  { at: 'Quand le plat', cam: { from: [800, 1080, 1.6], to: [800, 1120, 2.0] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.k, { x: 800, y: 1250, scale: 1.7, t: u, expr: u > sh.w('persil') ? 'sad' : 'happy', pose: 'sit', shadow: false });
    s += R(-300, 1230, 1680, 60, '#d99a62', { r: 10 }) + R(-300, 1290, 1680, 400, '#c98b55', { stroke: false }) + S.plate(800, 1240, 1.2, false);
    s += PopAt(u, sh.w('persil'), 800, 1215, Li('M-10,10L10,-30', '#3c9a52', 5) + Ci(10, -34, 10, '#4caf6a', { sw: 3 }) + Ci(-2, -40, 8, '#4caf6a', { sw: 3 }));
    return s; } },
  // 8 · « À 6 ans, ta famille t'oublie sur une aire d'autoroute »
  { at: 'À 6 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [480, 980, 1.08] }, draw(u, sh) {
    let s = D.aire(u);
    const go = clamp((u - 0.4) / 1.8);
    s += S.car(560 + go * go * 1100, 1180, 0.9, { color: '#3d8bff', flip: true });
    s += ch(A.k, { x: 360, y: 1420, scale: 2.2, t: u, expr: go > 0.5 ? 'shocked' : 'happy', pose: 'hold', holdR: G('translate(0,-20)', Pa('M-14,0L0,50L14,0Z', '#e0a840', { sw: 3 }) + Ci(0, -6, 18, '#ff9ab8', { sw: 3 })) });
    return s; } },
  // 9 · « Ils s'en rendent compte trois cents kilomètres plus loin »
  { at: 'Ils s\'en rendent', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.autoroute(u) + S.car(540, 1450, 0.75, { color: '#3d8bff', flip: true });
    s += PopAt(u, sh.w('trois cents'), 540, 520, R(-230, -80, 460, 160, '#ffffff', { r: 30, sw: 6 }) + Tx(0, 30, '300 KM', 90, '#3d6fb0'));
    return s; } },
  // 10 · « Parce que la voiture est trop silencieuse » — inside the car, everybody looks around
  { at: 'Parce que la voiture', cam: { from: [540, 900, 1.0], to: [540, 900, 1.05] }, draw(u, sh) {
    let s = D.carInside(u);
    const look = u > sh.w('silencieuse') - 0.3;
    [[200, A.jade], [380, A.tom], [560, A.ines], [740, A.sami], [900, A.lea]].forEach(([x, app], i) => { s += CH(app, { x, y: 1180 + (i % 2) * 25, scale: 1.5, t: u + i, expr: look ? 'shocked' : 'joy', gaze: look ? (i % 2 ? 1 : -1) : 0 }); });
    s += CH(A.pere, { x: 250, y: 1620, scale: 2.0, t: u, view: 'back' }) + CH(A.mere, { x: 830, y: 1620, scale: 2.0, t: u, view: 'back' });
    s += D.dashboard();
    if (look) s += G(`translate(540,560) scale(${pop(u, sh.w('silencieuse') - 0.3)})`, Tx(0, 0, '!?', 150, '#ff6b6b', { stroke: '#2b2421', sw: 12 }));
    return s; } },
  // 11 · « À 8 ans, ton premier vélo a déjà trois propriétaires et zéro frein »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [600, 980, 1.05], shake: 0 }, draw(u, sh) {
    let s = D.parc(u);
    const crashT = sh.w('zéro frein');
    const x = 120 + clamp(u / crashT) * 620;
    s += S.bush(900, 1390, 1.5);
    if (u < crashT) { s += S.bike(x, 1380, 1.0, 0) + CH(A.k, { x: x - 10, y: 1290, scale: 1.9, t: u, expr: 'scared', pose: 'sit', still: true }) + speed(u); }
    else { s += S.bike(860, 1380, 1.0, -25) + CH(A.k, { x: 940, y: 1300, scale: 1.9, t: u, expr: 'shocked', pose: 'cheer', tilt: 160 }) + S.bush(940, 1420, 1.25) + S.sparkles(940, 1050, u * 3, 5, 120, '#ffffff'); }
    s += PopAt(u, sh.w('trois propriétaires'), 300, 620, S.tag(0, 0, '3 PROPRIOS', 0.9, false, '#ffd23f'));
    return s; } },
  // 12 · « À 10 ans, ton premier téléphone a l'écran fissuré, et encore les photos de ton frère dedans »
  { at: 'À 10 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.phoneUI(u);
    s += R(140, 200, 800, 130, '#ffffff', { r: 60, stroke: false }) + Tx(540, 290, 'Galerie', 56, '#2b2421');
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const x0 = 170 + c * 255, y0 = 360 + r * 320; s += `<clipPath id="g${r}${c}"><rect x="${x0}" y="${y0}" width="235" height="300" rx="16"/></clipPath><rect x="${x0}" y="${y0}" width="235" height="300" rx="16" fill="${['#bfe6ff', '#ffe7a8', '#ffd6e6'][(r + c) % 3]}"/><g clip-path="url(#g${r}${c})">${CH(A.tom, { x: x0 + 117, y: y0 + 400, scale: 1.4, still: true, blink: 0, expr: ['joy', 'smug', 'laugh', 'love'][(r * 3 + c) % 4], pose: (r + c) % 2 ? 'selfie' : 'idle' })}</g>`; }
    if (u > sh.w('fissuré')) s += S.crack(600, 800, 1.6);
    return s; } },
  // 13 · « À 11 ans, pour ton spectacle de fin d'année, toute ta famille est venue » — Nino as a tree
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 840, 1.15], to: [540, 820, 1.25] }, draw(u) {
    let s = D.scene(u, { banner: 'FIN D\'ANNÉE' }) + S.spotlight(540, -300, 900, 260, 0.35);
    s += Ci(540, 600, 190, '#4caf6a', { sw: 6 }) + Ci(420, 520, 110, '#4caf6a', { sw: 5 }) + Ci(660, 520, 110, '#4caf6a', { sw: 5 });
    s += ch(A.tree, { x: 540, y: 900, scale: 2.0, t: u, expr: 'happy', pose: 'hold_up' });
    return s; } },
  // 14 · « Mais au mauvais spectacle » — diagonal split: empty hall / family cheering elsewhere
  { at: 'Mais au mauvais', cam: { from: [540, 960, 1.0], to: [540, 960, 1.03] }, draw(u) {
    const left = D.scene(u, { banner: 'FIN D\'ANNÉE' }) + Ci(540, 600, 190, '#4caf6a', { sw: 6 }) + ch(A.tree, { x: 540, y: 900, scale: 2.0, t: u, expr: 'sad', pose: 'idle' }) + [...Array(6)].map((_, i) => R(80 + i * 160, 1250, 120, 140, '#6b5f9a', { r: 16, sw: 4 })).join('');
    let right = D.scene(u, { banner: 'BRAVO INÈS' });
    [[150, A.pere], [350, A.jade], [550, A.tom], [750, A.mere], [950, A.lea]].forEach(([x, app], i) => { right += ch(app, { x, y: 1450, scale: 1.6, t: u + i, expr: 'joy', pose: 'cheer' }); });
    const k = clamp(u / 0.35), tx = 1380 - k * 680, bx = 1380 - k * 1080;
    return `<clipPath id="spl"><path d="M${tx},-300L1380,-300L1380,2300L${bx},2300Z"/></clipPath>` + left +
      `<g clip-path="url(#spl)"><g transform="translate(300,140) scale(0.78)">${right}</g></g>` + Li(`M${tx},-300L${bx},2300`, '#2b2421', 24) + Li(`M${tx},-300L${bx},2300`, '#ffffff', 12);} },
  // 15 · « Celui de ta sœur » — Inès the princess bows, the family cheers
  { at: 'Celui de ta sœur', cam: { from: [540, 900, 1.05], to: [540, 880, 1.12] }, draw(u) {
    let s = D.scene(u, { banner: 'BRAVO INÈS' }) + S.spotlight(540, -300, 900, 260, 0.4);
    s += ch(A.inesP, { x: 540, y: 900, scale: 2.0, t: u, expr: 'joy', pose: 'wave' });
    [[120, A.pere], [320, A.jade], [540, A.tom], [760, A.mere], [960, A.lea]].forEach(([x, app], i) => { s += ch(app, { x, y: 1450, scale: 1.6, t: u + i, expr: 'love', pose: 'cheer' }); });
    s += S.confetti(u, 40);
    return s; } },
  // 16 · « À 12 ans, à chaque bêtise, c'est toi qu'on accuse »
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [600, 900, 1.1] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#5b6ee1' });
    s += R(760, 300, 200, 240, '#d8b27a', { r: 4, sw: 6 }) + `<clipPath id="nf"><rect x="772" y="312" width="176" height="216"/></clipPath><rect x="772" y="312" width="176" height="216" fill="#ffe7a8"/><g clip-path="url(#nf)">${CH(A.k, { x: 860, y: 700, scale: 1.4, still: true, blink: 0, expr: 'happy' })}</g>`;
    s += S.vaseBroken(540, 1380, 1.1);
    [[120, A.mere], [300, A.jade], [460, A.tom], [640, A.ines], [800, A.lea]].forEach(([x, app], i) => { s += ch(app, { x, y: 1330, scale: 1.65, t: u + i, expr: 'angry', pose: 'point', flip: false }); });
    return s; } },
  // 17 · « Même quand tu étais en colo » — the postcard from summer camp
  { at: 'Même quand', cam: { from: [540, 900, 1.0], to: [540, 900, 1.06] }, draw(u) {
    let s = D.salon(u, { sofa: '#5b6ee1' }) + dim(0.35, '#2b2340');
    const inner = R(-240, 40, 280, 120, '#8bd696', { stroke: false }) + Pa('M-200,60L-140,-40L-80,60Z', '#ff7a1a', { sw: 4 }) + CH(A.k, { x: -20, y: 150, scale: 0.9, still: true, blink: 0, expr: 'joy', pose: 'wave' });
    s += G(`translate(540,900) scale(${pop(u, 0.05, 0.3) * 1.5})`, S.postcard(0, 0, 1, inner));
    return s; } },
  // 18 · « À 14 ans, ta mère t'appelle par les cinq prénoms des autres avant de trouver le tien »
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.05] }, draw(u, sh) {
    let s = D.couloir(u);
    s += ch(A.mere, { x: 260, y: 1330, scale: 2.0, t: u, expr: 'worried', pose: 'point', talk: true }) + ch(A.t, { x: 820, y: 1330, scale: 2.0, t: u, expr: 'serious', pose: 'idle', flip: true });
    const t0 = sh.w('cinq prénoms') - 0.3, t1 = sh.w('le tien');
    NAMES.forEach((n, i) => { s += PopAt(u, t0 + i * (t1 - t0) / 5.5, 360 + (i % 2) * 280, 380 + i * 110, S.tag(0, 0, n + ' ?', 0.85, true)); });
    s += PopAt(u, t1, 760, 980, S.tag(0, 0, 'nino', 0.55, false, '#ffd23f'));
    return s; } },
  // 19 · « À 15 ans, ton sac de cours, c'est celui de ta sœur »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 940, 1.08] }, draw(u) {
    let s = D.cour(u).replace('>ÉCOLE<', '>COLLÈGE<');
    for (let i = 0; i < 4; i++) s += ch(extra(300 + i, 'teen'), { x: [130, 290, 790, 950][i], y: 1260, scale: 1.6, t: u + i, expr: 'laugh', pose: 'point', flip: i > 1 });
    s += ch(A.t, { x: 540, y: 1330, scale: 2.1, t: u, expr: 'worried', pose: 'idle' }) + G('translate(700,1180) rotate(8)', R(-80, -110, 160, 200, '#ff9ab8', { r: 24, sw: 6 }) + S.sparkles(0, -10, u, 5, 60, '#ffffff'));
    return s; } },
  // 20 · « Rose, avec des paillettes. Et son prénom brodé dessus. »
  { at: 'Rose avec', cam: { from: [540, 960, 1.0], to: [540, 960, 1.08] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#ffd6e6', { stroke: false });
    s += R(190, 380, 700, 900, '#ff9ab8', { r: 80, sw: 8 }) + R(260, 760, 560, 380, '#ff7fae', { r: 40, sw: 6 }) + Li('M300,380Q540,180 780,380', '#2b2421', 14) + S.sparkles(540, 700, u, 10, 300, '#ffffff');
    s += PopAt(u, sh.w('son prénom'), 540, 960, Tx(0, 30, 'JADE', 150, '#ffffff', { font: 'LG', stroke: '#e5368a', sw: 10 }));
    return s; } },
  // 21 · « À 16 ans, tu attends quarante minutes pour la salle de bain »
  { at: 'À 16 ans', trans: 'white', cam: { from: [600, 960, 1.0], to: [600, 940, 1.06] }, draw(u) {
    let s = D.couloir(u);
    s += S.clockFace(300, 360, 90, u, 3);
    [[800, A.jade], [670, A.tom], [540, A.ines], [410, A.lea], [290, A.sami]].forEach(([x, app], i) => { s += ch(app, { x: x, y: 1300 + i * 10, scale: 1.55, t: u + i, expr: 'neutral', pose: i % 2 ? 'cross' : 'idle', shadow: false }); });
    s += ch(A.t, { x: 140, y: 1380, scale: 1.75, t: u, expr: 'sleepy', pose: 'idle' });
    s += Tx(300, 540, '40 min', 64, '#ff6b6b', { stroke: '#2b2421', sw: 6 });
    return s; } },
  // 22 · « Et quand c'est enfin ton tour, il n'y a plus d'eau chaude »
  { at: 'Et quand c\'est enfin', cam: { from: [540, 900, 1.15], to: [540, 900, 1.2], shake: 0 }, draw(u, sh) {
    let s = D.douche(u);
    const cold = u > sh.w('plus d\'eau');
    s += ch(cold ? A.tBlue : A.t, { x: 540 + (cold ? sin(u * 60) * 6 : 0), y: 1330, scale: 2.2, t: u, expr: cold ? 'scared' : 'happy', pose: cold ? 'cross' : 'idle' });
    s += S.rain(u, false, 50).replace(/opacity="0.65"/g, 'opacity="0.9"');
    if (cold) s += S.snow(u, 26) + G(`translate(540,560) scale(${pop(u, sh.w('plus d\'eau'))})`, Tx(0, 0, 'BRRR !', 130, '#7fd3ff', { stroke: '#2b2421', sw: 12 }));
    return s; } },
  // 23 · « Puis arrivent tes 18 ans. Tu fais tes valises pour partir faire tes études. »
  { at: 'Puis arrivent', trans: 'white', cam: { from: [540, 960, 1.05], to: [540, 940, 1.12] }, draw(u, sh) {
    let s = D.chambre(u);
    s += ch(A.a18, { x: 380, y: 1330, scale: 2.1, t: u, expr: 'happy', pose: u > sh.w('Tu fais') ? 'hold' : 'idle' });
    s += S.suitcase(760, 1350, 1.2) + R(620, 1090, 280, 30, '#ffffff', { r: 8, sw: 4, op: clamp(1 - (u - sh.w('valises')) * 2) });
    return s; } },
  // 24 · « Sur le quai de la gare, tu te retournes »
  { at: 'Sur le quai', cam: { from: [540, 1000, 1.0], to: [540, 960, 1.12] }, draw(u, sh) {
    let s = D.gare(u);
    const turn = u > sh.w('tu te retournes') + 0.3;
    s += ch(A.a18, { x: 540, y: 1400, scale: 2.2, t: u, expr: 'sad', view: turn ? 'front' : 'back' }) + S.suitcase(720, 1410, 0.8);
    return s; } },
  // 25 · « Ils sont tous là. Les cinq. » — pull back reveal of the whole family
  { at: 'Ils sont tous là', cam: { from: [540, 1100, 1.5], to: [540, 1020, 0.92], ease: 'out' }, draw(u) {
    let s = D.gare(u);
    [[0, A.pere, 1.55], [150, A.jadeAd, 1.5], [300, A.tomAd, 1.5], [750, A.ines, 1.5], [900, A.sami, 1.45], [1060, A.mere, 1.55]].forEach(([x, app, k], i) => { s += ch(app, { x, y: 1300, scale: k, t: u + i, expr: 'sad', pose: 'idle' }); });
    s += ch(A.lea, { x: 600, y: 1290, scale: 1.45, t: u, expr: 'sad' });
    s += ch(A.a18, { x: 450, y: 1470, scale: 1.9, t: u, expr: 'shocked', pose: 'idle' }) + S.suitcase(620, 1480, 0.7);
    return s; } },
  // 26 · « Ta grande sœur pleure »
  { at: 'Ta grande sœur', cam: { from: [540, 720, 1.9], to: [540, 720, 2.0] }, draw(u) { return D.gare(u) + ch(A.jadeAd, { x: 540, y: 1300, scale: 1.9, t: u, expr: 'cry', pose: 'cry' }); } },
  // 27 · « Ton grand frère fait semblant d'avoir une poussière dans l'œil »
  { at: 'Ton grand frère', cam: { from: [540, 720, 1.85], to: [540, 720, 1.95] }, draw(u, sh) {
    let s = D.gare(u) + ch(A.tomAd, { x: 540, y: 1300, scale: 1.9, t: u, expr: u > sh.w('poussière') ? 'smug' : 'sad', pose: 'facepalm' });
    s += PopAt(u, sh.w('poussière'), 620, 470, S.speech(0, 0, 'une poussière...', 0.62, { size: 50 }));
    return s; } },
  // 28 · « Et ta mère te serre si fort que tu ne peux plus respirer »
  { at: 'Et ta mère te serre', cam: { from: [540, 840, 1.4], to: [540, 820, 1.55] }, draw(u, sh) {
    let s = D.gare(u);
    const red = u > sh.w('respirer') - 0.4;
    s += ch(A.a18, { x: 450, y: 1330, scale: 2.0, t: u, expr: red ? 'shocked' : 'happy', pose: 'idle' });
    s += ch(A.mere, { x: 620, y: 1330, scale: 1.95, t: u, expr: 'love', pose: 'hug', flip: true });
    if (red) { const [hx, hy] = AN(A.a18, 450, 1330, 2.0).head; s += El(hx, hy + 20, 80, 70, '#ff3b3b', { stroke: false, op: 0.28 }); }
    for (let i = 0; i < 6; i++) { const a = (u * 0.5 + i / 6) % 1; s += S.realHeart(400 + i * 50, 640 - a * 260, 0.9, 1 - a); }
    return s; } },
  // 29 · « Ils te donnent un album photo. Rien que pour toi. »
  { at: 'Ils te donnent', trans: 'white', cam: { from: [540, 960, 1.05], to: [540, 940, 1.12] }, draw(u, sh) {
    let s = D.gare(u);
    s += ch(A.jadeAd, { x: 720, y: 1330, scale: 1.95, t: u, expr: 'happy', pose: 'present', flip: true }) + ch(A.a18, { x: 340, y: 1330, scale: 2.0, t: u, expr: u > sh.w('Rien que') ? 'love' : 'shocked', pose: 'idle' });
    s += G('translate(540,1050) scale(0.32)', S.album(0, 0, 1, [])) + Tx(540, 1050, 'NINO', 44, '#ffffff', { font: 'LG' });
    return s; } },
  // 30 · « Dedans, toutes les photos floues de ta vie, retrouvées une par une » — blur -> sharp, one by one
  { at: 'Dedans', cam: { from: [540, 960, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    const apps = [A.bebe, A.bebe, A.k, A.k, A.tree, A.k, A.t, A.t, A.t, A.t, A.a18, A.a18], ex = ['sleepy', 'joy', 'joy', 'laugh', 'happy', 'joy', 'smug', 'joy', 'laugh', 'love', 'joy', 'happy'];
    const t0 = sh.w('une par une') - 1.4;
    const ph = apps.map((a, i) => ({ svg: mini(a, { k: a.age === 'baby' ? 0.75 : 0.55, y: 200, expr: ex[i] }), bg: ['#bfe6ff', '#ffe7a8', '#ffd6e6', '#d3f5c9'][i % 4], blur: Math.max(0, 6 * (1 - clamp((u - t0 - i * 0.18) / 0.3))) }));
    s += S.album(540, 960, 1.0, ph, { id: 'f' }) + S.sparkles(540, 960, u, 8, 480, '#ffd23f');
    return s; } },
  // 31 · « Et pour la première fois de ta vie, tu passes en premier. » — the family photo, Nino in the centre
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 900, 1.12] }, draw(u) {
    let s = R(-300, -300, 1680, 2600, '#f4ecdf', { stroke: false });
    let fam = '';
    [[110, A.pere, 1.55], [960, A.mere, 1.55]].forEach(([x, app, k]) => { fam += CH(app, { x, y: 1250, scale: k, t: u, expr: 'laugh', pose: 'cheer' }); });
    [[260, A.jadeAd, 1.4], [400, A.tomAd, 1.4], [680, A.ines, 1.45], [820, A.sami, 1.5]].forEach(([x, app, k], i) => { fam += CH(app, { x, y: 1270, scale: k, t: u + i, expr: 'joy', pose: 'cheer' }); });
    fam += CH(A.lea, { x: 300, y: 1360, scale: 1.4, t: u, expr: 'love' });
    fam += CH(A.a18, { x: 540, y: 1360, scale: 1.75, t: u, expr: 'laugh', pose: 'hold_up' });
    s += photoFrame(fam + S.confetti(u, 40, [60, 1020]));
    if (u < 0.15) s += R(-300, -300, 1680, 2600, '#ffffff', { stroke: false, op: 0.85 - u * 5 });
    return s; } },
];
function INK0() { return '#2b2421'; }

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'shutter', at: 0.02, gain: -24 },
    { shot: 2, name: 'whoosh', at: 0.05, gain: -30 }, { shot: 2, name: 'pop', at: 'plus de place', gain: -26 },
    { shot: 3, name: 'pop', at: 0.05, gain: -26 },
    { shot: 4, name: 'pop', at: 'cinq vies', gain: -28 }, { shot: 4, name: 'pop', at: 'vies', gain: -28 },
    { shot: 5, name: 'pop', at: 'champion', gain: -26 },
    { shot: 6, name: 'whoosh', at: 0.3, gain: -32 }, { shot: 7, name: 'ding', at: 'persil', gain: -28 },
    { shot: 8, name: 'engine', at: 0.3, gain: -30 }, { shot: 9, name: 'wind', at: 0, gain: -34 }, { shot: 9, name: 'pop', at: 'trois cents', gain: -26 },
    { shot: 10, name: 'pop', at: 'silencieuse', gain: -24 },
    { shot: 11, name: 'whoosh', at: 0.2, gain: -28 }, { shot: 11, name: 'crack', at: 'zéro frein', gain: -24 },
    { shot: 12, name: 'crack', at: 'fissuré', gain: -24 },
    { shot: 14, name: 'whoosh', at: 0, gain: -28 }, { shot: 15, name: 'cheer', at: 0, gain: -28 },
    { shot: 16, name: 'crack', at: 0.1, gain: -24 }, { shot: 17, name: 'pop', at: 0.05, gain: -26 },
    { shot: 18, name: 'pop', at: 'cinq prénoms', gain: -28 }, { shot: 18, name: 'pop', at: 'autres', gain: -28 }, { shot: 18, name: 'ding', at: 'le tien', gain: -28 },
    { shot: 19, name: 'cheer', at: 0.2, gain: -34 }, { shot: 20, name: 'sparkle', at: 0.1, gain: -28 },
    { shot: 21, name: 'knock', at: 0.3, gain: -32 }, { shot: 22, name: 'waves', at: 0, gain: -32 }, { shot: 22, name: 'pop', at: 'plus d\'eau', gain: -24 },
    { shot: 23, name: 'whoosh', at: 'valises', gain: -30 }, { shot: 24, name: 'ding', at: 0.2, gain: -32 },
    { shot: 28, name: 'pop', at: 'respirer', gain: -26 },
    { shot: 30, name: 'sparkle', at: 0.2, gain: -28 }, { shot: 30, name: 'whoosh', at: 0, gain: -32 },
    { shot: 31, name: 'shutter', at: 0.02, gain: -24 }, { shot: 31, name: 'cheer', at: 0.1, gain: -28 },
  ],
};
