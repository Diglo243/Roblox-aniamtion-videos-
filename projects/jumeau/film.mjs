// « Pourquoi c'est horrible d'avoir un jumeau parfait » — 43 shots, 2D reference style, ~102 s.
// render: node director/engine2d/render_film.js projects/jumeau
import { drawCharacter as CH, drawCat, SKINS, proportions } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
const ch = (app, o) => (o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1))) + CH(app, o);
// anchor points of a character placed at (x,y) with scale k: chest, mouth, above-head
const AN = (app, x, y, k) => { const p = proportions(app); return { chest: [x, y + (p.top + p.th * 0.62) * k], mouth: [x, y + (p.headY + p.hry * 0.6) * k], above: [x, y + (p.headY - p.hry * 1.4) * k - 40] }; };
const dim = (op, c = '#1b1440') => R(-300, -300, 1680, 2600, c, { stroke: false, op });
const PopAt = (u, t0, x, y, svg, k = 1) => { const p = pop(u, t0); return p > 0 ? G(`translate(${x},${y}) scale(${p * k})`, svg) : ''; };

// ------------------------------------------------------------------ cast
const SK = '#f2c09c', OR = '#ff7a1a';
const hero = (age, o = {}) => ({ age, gender: 'm', skin: SK, hair: { style: o.hair || 'spiky', color: OR }, accessory: o.glasses ? 'glasses' : 'none', top: o.top || { type: 'hoodie', color: '#7b3fe4' }, bottom: o.bottom || { type: 'pants', color: '#1f1f2e' }, shoes: '#ff7a1a', partyHat: o.party });
const twin = (age, o = {}) => ({ age, gender: 'm', skin: SK, hair: { style: 'side_part', color: OR }, top: o.top || { type: 'shirt', color: '#cfe8ff' }, bottom: o.bottom || { type: 'pants', color: '#1f2a52' }, shoes: '#ffffff', partyHat: o.party });
const A = {
  hb: hero('baby', { top: { type: 'long', color: '#ffd27a' }, bottom: { type: 'pants', color: '#ffd27a' } }),
  tb: twin('baby', { top: { type: 'long', color: '#bfe6ff' }, bottom: { type: 'pants', color: '#bfe6ff' } }),
  hk: hero('kid'), tk: twin('kid'),
  hk7: hero('kid', { party: '#3dc9a5' }), tk7: twin('kid', { party: '#ffd23f' }),
  hf: hero('kid', { top: { type: 'tee', color: '#7b3fe4', emblem: 'bolt', emblemColor: '#ffd23f' }, bottom: { type: 'shorts', color: '#1f1f2e' } }),
  tf: twin('kid', { top: { type: 'tee', color: '#ffffff', emblem: 'star', emblemColor: '#3d8bff' }, bottom: { type: 'shorts', color: '#1f2a52' } }),
  ht: hero('teen'), tt: twin('teen', { top: { type: 'polo', color: '#ffffff', trim: '#3d8bff' } }),
  hg: hero('teen', { hair: 'short', glasses: true }), // after 14: new haircut + glasses
  hgS: hero('teen', { hair: 'short', glasses: true, top: { type: 'blazer', color: '#7b3fe4', shirt: '#ffffff', tie: false } }),
  tS: twin('teen', { top: { type: 'suit', color: '#1f2a52', tie: '#3d8bff' } }),
  mere: { age: 'adult', gender: 'f', skin: '#c98d5e', hair: { style: 'bob', color: '#3b2314' }, top: { type: 'long', color: '#ff7a1a' }, bottom: { type: 'pants', color: '#1f3a68' }, shoes: '#1b1b1b' },
  pere: { age: 'adult', gender: 'm', build: 'big', skin: '#d9a878', hair: { style: 'short', color: '#5d3a1a' }, hat: 'cap', hatColor: '#2e9e4f', beard: true, top: { type: 'tee', color: '#2e9e4f', plaid: '#0f4d26' }, bottom: { type: 'pants', color: '#4a3b2a' }, shoes: '#3e2723' },
  prof: { age: 'adult', gender: 'f', skin: '#f2d4b8', hair: { style: 'bob', color: '#121212' }, accessory: 'glasses', top: { type: 'cardigan', color: '#e0a526', shirt: '#ffffff', trim: '#7a5300' }, bottom: { type: 'skirt', color: '#3a4a6b' }, shoes: '#3a2a20' },
  lila: { age: 'teen', gender: 'f', skin: '#b0703f', hair: { style: 'ponytail', color: '#1b1210', tie: '#7b3fe4' }, accessory: 'glasses', top: { type: 'tee', color: '#ffd23f', emblem: 'heart' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#ffffff' },
};
const SKL = Object.values(SKINS), HAIRS = ['short', 'curly', 'ponytail', 'bob', 'buzz', 'puffs', 'side_part', 'long', 'locs', 'braids', 'afro'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#2a1a12', '#bdbdbd'];
const TOPS = ['#ff6b6b', '#3dc9a5', '#ffd23f', '#5b6ee1', '#ff9ab8', '#22b07d', '#ff7a1a', '#9b6bf0', '#7fd3ff'];
function extra(i, age, o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)];
  return { age, gender: ['ponytail', 'bob', 'puffs', 'long', 'braids'].includes(st) ? 'f' : 'm', skin: SKL[Math.floor(r(2) * SKL.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] }, beard: age === 'adult' && r(9) < 0.3,
    top: { type: r(4) < 0.4 ? 'hoodie' : 'tee', color: TOPS[Math.floor(r(5) * TOPS.length)] }, bottom: { type: 'pants', color: ['#2b3150', '#4a3b2a', '#1f1f2e', '#3a4a6b'][Math.floor(r(7) * 4)] }, shoes: r(8) < 0.5 ? '#ffffff' : '#222222', ...o };
}
const bassinet = (x, y, k = 1, col = '#ffffff') => G(`translate(${x},${y}) scale(${k})`, Pa('M-170,-90H170L140,60H-140Z', col, { sw: 6 }) + R(-150, 60, 20, 140, '#cfd8e3', { sw: 4 }) + R(130, 60, 20, 140, '#cfd8e3', { sw: 4 }) + R(-180, 190, 360, 18, '#cfd8e3', { r: 9, sw: 4 }));
const audience = (u, y0, n, rows, sc, seed, o = {}) => { let s = ''; let k = 0; rows.forEach(([y, scl, cnt, off]) => { for (let i = 0; i < cnt; i++) { const x = -40 + off + i * (1160 / (cnt - 1)); if (o.skip && o.skip(x, y)) { k++; continue; } s += ch(extra(seed + k, k % 4 ? 'adult' : 'teen'), { x, y, scale: scl, t: u + k * 0.5, expr: o.expr || 'neutral', pose: o.pose || 'idle', flip: x > 540, shadow: false }); k++; } }); return s; };

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · hook: the perfect twin covered in trophies and sparkles, the hero with a ketchup stain
  { at: 'Pourquoi', cam: { from: [540, 960, 1.05], to: [540, 920, 1.15] }, draw(u) {
    let s = D.salon(u, { wall: '#fff1d6', wall2: '#ffe2ad', sofa: '#7b3fe4' });
    s += S.trophy(250, 700, 0.9) + S.trophy(830, 700, 0.9);
    s += ch(A.tk, { x: 680, y: 1330, scale: 2.3, t: u, expr: 'joy', pose: 'hold_up' }) + S.sparkles(680, 820, u, 7, 230) + S.medal(AN(A.tk, 680, 1330, 2.3).chest[0], AN(A.tk, 680, 1330, 2.3).chest[1] + 30, 0.9, '1er');
    s += ch(A.hk, { x: 360, y: 1330, scale: 2.3, t: u, expr: 'smug', pose: 'idle' }) + El(380, AN(A.hk, 360, 1330, 2.3).chest[1] + 30, 26, 16, '#e53935', { sw: 3 }) + El(404, AN(A.hk, 360, 1330, 2.3).chest[1] + 48, 12, 8, '#e53935', { sw: 2 });
    return s; } },
  // 2 · « À ta naissance, vous arrivez à deux minutes d'écart »
  { at: 'À ta naissance', trans: 'white', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.06] }, draw(u, sh) {
    let s = D.maternite(u);
    s += ch(A.mere, { x: 540, y: 1180, scale: 1.7, t: u, expr: 'happy', pose: 'present' });
    s += bassinet(300, 1260, 1) + CH(A.tb, { x: 300, y: 1240, scale: 1.25, t: u, expr: 'sleepy', still: true }) + bassinet(780, 1260, 1);
    s += CH(A.hb, { x: 780, y: 1240, scale: 1.25, t: u, expr: 'neutral' });
    s += PopAt(u, sh.w('deux minutes'), 540, 600, R(-170, -70, 340, 140, '#ffffff', { r: 30, sw: 6 }) + Ci(-105, 0, 40, '#ffffff', { sw: 5 }) + Li('M-105,0V-26M-105,0H-85', '#2b2421', 5) + Tx(40, 26, '+2 min', 64, '#ff7a1a'));
    return s; } },
  // 3 · « Lui dort comme un ange »
  { at: 'Lui dort', cam: { from: [300, 980, 1.7], to: [300, 980, 1.8] }, draw(u) {
    let s = D.maternite(u) + bassinet(300, 1260, 1) + CH(A.tb, { x: 300, y: 1240, scale: 1.25, t: u, expr: 'sleepy' });
    s += S.halo(300, 1010 + sin(u * 3) * 4, 0.9) + S.sparkles(300, 1080, u, 5, 150);
    return s; } },
  // 4 · « Toi, tu hurles déjà »
  { at: 'Toi tu hurles', cam: { from: [780, 980, 1.8], to: [780, 980, 1.9], shake: 6 }, draw(u) {
    let s = D.maternite(u) + bassinet(780, 1260, 1) + CH(A.hb, { x: 780, y: 1240, scale: 1.25, t: u, expr: 'cry', tilt: sin(u * 25) * 4 });
    for (const [x, y, r] of [[640, 960, -30], [920, 960, 30], [780, 900, 0]]) s += G(`translate(${x},${y}) rotate(${r})`, Li('M0,0V-50', '#2b2421', 8));
    s += Tx(780, 860, 'OUIIIN !', 70, '#ffffff', { stroke: '#2b2421', sw: 9 });
    return s; } },
  // 5 · « Et c'est la dernière fois que tu passes en premier »
  { at: 'Et c\'est la dernière', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.08] }, draw(u, sh) {
    let s = D.maternite(u) + bassinet(300, 1260, 1) + CH(A.tb, { x: 300, y: 1240, scale: 1.25, t: u, expr: 'sleepy', still: true }) + bassinet(780, 1260, 1) + CH(A.hb, { x: 780, y: 1240, scale: 1.25, t: u, expr: 'happy' });
    const fade = clamp((u - sh.w('premier') - 0.2) / 0.5);
    s += G(`translate(780,980) scale(${pop(u, 0.2)})`, `<g opacity="${(1 - fade).toFixed(2)}">${Ci(0, 0, 70, '#ffd23f', { sw: 6 })}${Tx(0, 22, '1er', 60, '#2b2421')}${Pa('M-40,50L-60,130L-20,110L0,140L10,60Z', '#ff6b6b', { sw: 4 })}</g>`);
    return s; } },
  // 6 · « À 2 ans, il fait ses premiers pas. Toi, tu tombes sur les fesses. »
  { at: 'À 2 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 980, 1.05] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#3dc9a5' });
    const fall = u > sh.w('tu tombes');
    s += ch(A.tb, { x: 620 + clamp(u / 3) * 120, y: 1330 + sin(u * 9) * 3, scale: 2.4, t: u, expr: 'joy', pose: 'cheer' });
    s += ch(A.hb, { x: 300, y: 1330, scale: 2.4, t: u, expr: fall ? 'shocked' : 'happy', pose: fall ? 'sit' : 'idle' });
    if (fall) s += S.sparkles(300, 1000, u * 3, 4, 90, '#ffffff');
    return s; } },
  // 7 · « Tout le monde applaudit… lui. »
  { at: 'Tout le monde applaudit', cam: { from: [620, 900, 1.0], to: [700, 880, 1.15] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#3dc9a5' });
    s += ch(A.mere, { x: 900, y: 1300, scale: 1.9, t: u, expr: 'joy', pose: 'cheer', flip: true }) + ch(A.pere, { x: 160, y: 1300, scale: 1.9, t: u, expr: 'joy', pose: 'cheer' });
    s += ch(A.tb, { x: 640, y: 1330, scale: 2.4, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.hb, { x: 380, y: 1340, scale: 2.2, t: u, expr: 'sad', pose: 'sit' });
    s += PopAt(u, sh.w('lui'), 640, 760, Pa('M0,60L-50,-10H-20V-70H20V-10H50Z', '#ffd23f', { sw: 6 }));
    return s; } },
  // 8 · « À 4 ans, à la crèche, il range ses jouets tout seul »
  { at: 'À 4 ans', trans: 'white', cam: { from: [600, 960, 1.0], to: [620, 940, 1.08] }, draw(u, sh) {
    let s = D.creche(u);
    s += R(560, 1180, 260, 160, '#ff9ab8', { r: 10 }) + Tx(690, 1280, 'JOUETS', 44, '#ffffff', { stroke: '#2b2421', sw: 5 });
    s += ch(A.tk, { x: 700, y: 1330, scale: 2.0, t: u, expr: 'happy', pose: 'hold', holdR: R(-25, -25, 50, 50, '#3d8bff', { r: 8, sw: 4 }) }) + PopAt(u, sh.w('tout seul'), 760, 820, `<path d="${S.starD(0, 0, 60, 26)}" fill="#ffd23f" stroke="#2b2421" stroke-width="5"/>`);
    s += ch(A.hk, { x: 300, y: 1330, scale: 2.0, t: u, expr: 'neutral', pose: 'idle' });
    return s; } },
  // 9 · « Toi, tu as mangé de la pâte à modeler. La bleue. »
  { at: 'Toi tu as mangé', cam: { from: [320, 1000, 1.25], to: [320, 860, 2.1], dur: 2.0, ease: 'io' }, draw(u, sh) {
    let s = D.creche(u);
    s += R(380, 1220, 160, 110, '#3d8bff', { r: 12 }) + Tx(460, 1290, 'PÂTE', 34, '#ffffff', { stroke: '#2b2421', sw: 4 });
    s += ch(A.hk, { x: 300, y: 1330, scale: 2.0, t: u, expr: u > sh.w('La bleue') ? 'smug' : 'joy', pose: 'hold', holdR: Ci(0, 0, 14, '#3d8bff', { sw: 3 }) });
    { const [mx, my] = AN(A.hk, 300, 1330, 2.0).mouth; s += El(mx + 8, my + 10, 34, 16, '#3d8bff', { sw: 3 }) + El(mx - 26, my + 22, 10, 8, '#3d8bff', { stroke: false }); }
    return s; } },
  // 10 · « À 5 ans, il dessine un château. Toi, un bonhomme. »
  { at: 'À 5 ans', trans: 'white', cam: { from: [540, 940, 1.05], to: [540, 920, 1.1] }, draw(u, sh) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += ch(A.tk, { x: 700, y: 1330, scale: 2.1, t: u, expr: 'joy', pose: 'present' }) + PopAt(u, 0.2, 700, AN(A.tk, 700, 1330, 2.1).chest[1] + 80, S.paper(0, 0, 0.5, [], { draw: S.castleDrawing }));
    s += ch(A.hk, { x: 340, y: 1330, scale: 2.1, t: u, expr: 'happy', pose: 'present' }) + PopAt(u, sh.w('un bonhomme'), 340, AN(A.hk, 340, 1330, 2.1).chest[1] + 80, S.paper(0, 0, 0.5, [], { draw: S.stickDrawing, rot: -6 }));
    return s; } },
  // 11 · « Le château finit sur le frigo »
  { at: 'Le château finit', cam: { from: [540, 760, 1.25], to: [540, 760, 1.4] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += S.fridge(540, 1300, 1.1, S.paper(0, -560, 0.7, [], { draw: S.castleDrawing, rot: 4 }) + Ci(-60, -690, 14, '#ff6b6b', { sw: 3 }) + Ci(60, -690, 14, '#3dc9a5', { sw: 3 }));
    s += S.sparkles(540, 690, u, 6, 220);
    return s; } },
  // 12 · « Ton bonhomme, dans la poubelle »
  { at: 'Ton bonhomme', cam: { from: [540, 1000, 1.35], to: [540, 1060, 1.5] }, draw(u) {
    let s = D.cuisine(u).replace('opacity="0.38"', 'opacity="0"');
    s += S.bin(640, 1330, 1.2, S.paper(0, -240, 0.6, [], { draw: S.stickDrawing, rot: 25, color: '#f4efe6' }));
    s += ch(A.hk, { x: 300, y: 1330, scale: 2.0, t: u, expr: 'sad', pose: 'idle' });
    s += Pa('M560,1040q20,-30 40,0', 'none', { sw: 0 });
    return s; } },
  // 13 · « À 7 ans, pour votre anniversaire, il y a un seul gâteau. Avec son prénom écrit en gros. »
  { at: 'À 7 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 900, 1.08] }, draw(u, sh) {
    let s = D.fete(u, { banner: 'JOYEUX ANNIV' });
    s += ch(A.tk7, { x: 800, y: 1250, scale: 2.0, t: u, expr: 'joy', pose: 'cheer' }) + ch(A.hk7, { x: 260, y: 1250, scale: 2.0, t: u, expr: 'neutral', pose: 'idle' });
    s += D.table(1180, 760) + S.cake(540, 1185, 1.0, true, u);
    if (u > sh.w('son prénom')) s += G(`translate(540,1060) scale(${pop(u, sh.w('son prénom'))})`, Tx(0, 0, 'LÉO', 110, '#7b3fe4', { stroke: '#ffffff', sw: 12 }));
    return s; } },
  // 14 · « Et le tien, tout petit, sur le côté. »
  { at: 'Et le tien', cam: { from: [540, 1060, 1.6], to: [680, 1080, 2.6], dur: 1.6 }, draw(u) {
    let s = D.fete(u, { banner: 'JOYEUX ANNIV' }) + D.table(1180, 760) + S.cake(540, 1185, 1.0, true, u) + Tx(540, 1060, 'LÉO', 110, '#7b3fe4', { stroke: '#ffffff', sw: 12 });
    s += Tx(686, 1112, 'nino', 18, '#7b3fe4', { stroke: '#ffffff', sw: 3 });
    return s; } },
  // 15 · « À 8 ans, la maîtresse t'appelle par son prénom. Toute l'année. »
  { at: 'À 8 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [560, 940, 1.06] }, draw(u, sh) {
    let s = D.classe(u);
    s += ch(A.prof, { x: 860, y: 1250, scale: 1.9, t: u, expr: 'happy', pose: 'point', flip: true, talk: u < sh.w('prénom', 'end') });
    for (let i = 0; i < 3; i++) s += ch(extra(70 + i, 'kid'), { x: 120 + i * 200, y: 1200, scale: 1.5, t: u + i, expr: 'neutral', shadow: false }) + D.desk(120 + i * 200, 1130, 0.7);
    s += ch(A.hk, { x: 420, y: 1420, scale: 2.0, t: u, expr: 'serious', pose: 'idle' }) + D.desk(420, 1330, 0.9);
    s += PopAt(u, sh.w('par son prénom'), 700, 680, S.speech(0, 0, 'LÉO ?', 1, { size: 70, tail: 60 }));
    if (u > sh.w('Toute l\'année')) s += G(`translate(300,620) scale(${pop(u, sh.w('Toute l\'année'))})`, R(-170, -60, 340, 120, '#ff6b6b', { r: 20, sw: 6 }) + Tx(0, 22, '365 JOURS', 52, '#ffffff'));
    return s; } },
  // 16 · « Même sur ton bulletin »
  { at: 'Même sur ton bulletin', cam: { from: [540, 900, 1.2], to: [540, 900, 1.35] }, draw(u) {
    let s = D.classe(u) + dim(0.25, '#2b2340');
    s += S.paper(540, 900, 1.9, [['BULLETIN', 46, '#2b2421', -140], ['Élève : LÉO', 34, '#c0392b', -70], ['Maths ........ 18', 26, '#2b2421', 0], ['Français ..... 17', 26, '#2b2421', 45], ['Sport ......... 19', 26, '#2b2421', 90]], { ruled: false });
    s += Tx(700, 640, 'nino ?', 44, '#3d8bff', { font: 'LG', extra: ' transform="rotate(-10,700,640)"' });
    return s; } },
  // 17 · « À 10 ans, il gagne la coupe de foot »
  { at: 'À 10 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [540, 920, 1.1] }, draw(u) {
    let s = D.foot(u);
    s += ch(A.tf, { x: 540, y: 1330, scale: 2.4, t: u, expr: 'joy', pose: 'hold_up' }) + S.trophy(540, 820 + sin(u * 6) * 8, 1.0);
    for (let i = 0; i < 4; i++) s += ch(extra(90 + i, 'kid', { top: { type: 'tee', color: '#ffffff' } }), { x: [120, 300, 780, 960][i], y: 1260, scale: 1.7, t: u + i, expr: 'joy', pose: 'cheer', flip: i > 1 });
    s += S.confetti(u, 60);
    return s; } },
  // 18 · « Toi, tu reçois une médaille de participation »
  { at: 'Toi tu reçois', cam: { from: [540, 840, 1.45], to: [540, 840, 1.55] }, draw(u, sh) {
    let s = D.foot(u);
    s += ch(A.hf, { x: 540, y: 1330, scale: 2.4, t: u, expr: 'serious', pose: 'idle' }) + PopAt(u, sh.w('médaille'), 540, AN(A.hf, 540, 1330, 2.4).chest[1] + 30, S.medal(0, 0, 0.9));
    s += PopAt(u, sh.w('participation'), 540, 560, R(-260, -60, 520, 120, '#ffffff', { r: 24, sw: 6 }) + Tx(0, 20, 'PARTICIPATION', 54, '#9aa3b5'));
    return s; } },
  // 19 · « Et tu marques contre ton camp »
  { at: 'Et tu marques', cam: { from: [540, 1000, 1.0], to: [540, 1000, 1.0], shake: 12 }, draw(u) {
    let s = D.foot(u) + D.goal(540, 1150, 1.2);
    const b = clamp(u / 0.5);
    s += S.ball(540 + (1 - b) * 300, 1100 - b * 40 - sin(b * 3.14) * 160, 1.1, u * 400);
    s += ch(A.hf, { x: 900, y: 1380, scale: 2.2, t: u, expr: 'shocked', pose: 'hands_face', flip: true });
    for (let i = 0; i < 2; i++) s += ch(extra(95 + i, 'kid', { top: { type: 'tee', color: '#7b3fe4' } }), { x: [140, 320][i], y: 1380, scale: 1.9, t: u, expr: 'angry', pose: 'point' });
    if (u > 0.5) s += G(`translate(540,560) scale(${pop(u, 0.5)})`, Tx(0, 0, 'BUT ?!', 130, '#ff6b6b', { stroke: '#2b2421', sw: 12 }));
    return s; } },
  // 20 · « À 12 ans, à chaque bulletin, ta mère pose la même question »
  { at: 'À 12 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 920, 1.08] }, draw(u) {
    let s = D.salon(u, { sofa: '#5b6ee1' });
    s += ch(A.mere, { x: 700, y: 1320, scale: 2.0, t: u, expr: 'angry', pose: 'hold', holdR: S.paper(0, -30, 0.25, [['B', 120, '#c0392b', 0]]), talk: true });
    s += ch(A.ht, { x: 320, y: 1340, scale: 2.0, t: u, expr: 'worried', pose: 'idle' });
    return s; } },
  // 21 · « pourquoi tu ne fais pas comme ton frère ? »
  { at: 'pourquoi tu ne fais', cam: { from: [600, 900, 1.15], to: [800, 820, 1.35] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#5b6ee1' });
    s += S.trophy(880, 760, 0.6) + S.trophy(980, 760, 0.5);
    s += ch(A.tt, { x: 900, y: 1300, scale: 1.9, t: u, expr: 'joy', pose: 'wave', flip: true }) + S.sparkles(900, 880, u, 6, 170);
    s += ch(A.mere, { x: 560, y: 1320, scale: 2.0, t: u, expr: 'angry', pose: 'point', talk: true });
    s += ch(A.ht, { x: 250, y: 1340, scale: 2.0, t: u, expr: 'sad', pose: 'idle' });
    s += PopAt(u, sh.w('comme ton frère'), 640, 600, S.speech(0, 0, 'COMME TON FRÈRE !', 0.9, { size: 50, tail: -120 }));
    return s; } },
  // 22 · « À 13 ans, au collège, tout le monde veut être son ami »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 960, 1.0], to: [560, 940, 1.08] }, draw(u) {
    let s = D.cour(u).replace('>ÉCOLE<', '>COLLÈGE<');
    s += ch(A.tt, { x: 640, y: 1300, scale: 2.0, t: u, expr: 'laugh', pose: 'wave' });
    for (let i = 0; i < 6; i++) s += ch(extra(110 + i, 'teen'), { x: [400, 860, 500, 780, 300, 980][i], y: [1250, 1250, 1380, 1380, 1340, 1340][i], scale: 1.7, t: u + i, expr: 'joy', pose: i % 2 ? 'cheer' : 'wave', flip: i % 2 === 1 });
    s += ch(A.ht, { x: 90, y: 1200, scale: 1.5, t: u, expr: 'sad', pose: 'idle' });
    for (let i = 0; i < 5; i++) { const a = (u * 0.5 + i / 5) % 1; s += S.realHeart(560 + i * 50, 900 - a * 300, 0.7, 1 - a); }
    return s; } },
  // 23 · « Toi, on te demande juste s'il est là. »
  { at: 'Toi on te demande', cam: { from: [420, 900, 1.3], to: [420, 900, 1.42] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>COLLÈGE<');
    s += ch(extra(120, 'teen'), { x: 640, y: 1320, scale: 2.1, t: u, expr: 'happy', pose: 'point', flip: true, talk: true });
    s += ch(A.ht, { x: 330, y: 1320, scale: 2.1, t: u, expr: 'serious', pose: 'idle' });
    s += PopAt(u, sh.w('s\'il est là') - 0.2, 600, 620, S.speech(0, 0, 'LÉO EST LÀ ?', 0.9, { size: 56, tail: 40 }));
    return s; } },
  // 24 · « À 14 ans, tu changes de coiffure et tu mets des lunettes »
  { at: 'À 14 ans', trans: 'white', cam: { from: [540, 880, 1.2], to: [540, 860, 1.3] }, draw(u, sh) {
    let s = D.chambre(u);
    const after = u > sh.w('des lunettes');
    s += R(640, 520, 320, 760, '#cfe8ff', { r: 160, sw: 8 }) + R(660, 540, 280, 720, '#e6f4ff', { r: 140, sw: 3 });
    s += ch(after ? A.hg : A.ht, { x: 400, y: 1330, scale: 2.2, t: u, expr: after ? 'smug' : 'neutral', pose: after ? 'present' : 'idle' });
    s += `<g opacity="0.65">${CH(after ? A.hg : A.ht, { x: 800, y: 1250, scale: 1.6, t: u, expr: after ? 'smug' : 'neutral', flip: true })}</g>`;
    if (u > sh.w('coiffure')) s += S.sparkles(400, 870, u, 6, 160, '#ffffff');
    return s; } },
  // 25 · « Juste pour qu'on arrête de vous confondre »
  { at: 'Juste pour qu\'on', cam: { from: [540, 940, 1.05], to: [540, 920, 1.1] }, draw(u, sh) {
    let s = D.cour(u).replace('>ÉCOLE<', '>COLLÈGE<');
    s += ch(A.tt, { x: 340, y: 1330, scale: 2.1, t: u, expr: 'happy', pose: 'idle' }) + ch(A.hg, { x: 740, y: 1330, scale: 2.1, t: u, expr: 'smug', pose: 'idle' });
    s += PopAt(u, 0.3, 340, 640, R(-110, -50, 220, 100, '#3d8bff', { r: 20, sw: 6 }) + Tx(0, 18, 'LUI', 56, '#ffffff')) + PopAt(u, 0.6, 740, 640, R(-110, -50, 220, 100, '#ff7a1a', { r: 20, sw: 6 }) + Tx(0, 18, 'TOI', 56, '#ffffff'));
    return s; } },
  // 26 · « À 15 ans, la fille que tu aimes t'écrit enfin »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 900, 1.05], to: [540, 880, 1.15] }, draw(u, sh) {
    let s = D.parc(u);
    s += ch(A.hg, { x: 540, y: 1330, scale: 2.3, t: u, expr: u > sh.w('t\'écrit') ? 'love' : 'neutral', pose: 'hold', holdR: G('scale(0.45)', S.phone({})) });
    s += G('translate(900,700) scale(0.9)', `<g opacity="0.85">${ch(A.lila, { x: 0, y: 500, scale: 1.4, t: u, expr: 'happy', pose: 'phone', holdR: G('scale(0.45)', S.phone({})) })}</g>`);
    if (u > sh.w('t\'écrit')) for (let i = 0; i < 6; i++) { const a = (u * 0.6 + i / 6) % 1; s += S.realHeart(460 + (i % 3) * 80, 900 - a * 400, 0.9, 1 - a); }
    return s; } },
  // 27 · « Pour te demander le numéro de ton frère »
  { at: 'Pour te demander', cam: { from: [540, 960, 1.0], to: [540, 960, 1.04] }, draw(u, sh) {
    let s = D.phoneUI(u);
    s += R(140, 200, 800, 150, '#ffd23f', { r: 60, stroke: false }) + Ci(250, 275, 50, '#b0703f', { sw: 4 }) + Tx(330, 295, 'Lila', 56, '#2b2421', { anchor: 'start' });
    s += PopAt(u, 0.1, 470, 620, R(-270, -90, 540, 180, '#ffffff', { r: 40, sw: 5 }) + Tx(0, -10, 'Salut !! ❤', 50, '#2b2421').replace(' ❤', '') + Tx(0, 50, 'tu vas bien ?', 40, '#6b5f7a'));
    s += PopAt(u, sh.w('le numéro') - 0.3, 520, 950, R(-330, -130, 660, 260, '#ffffff', { r: 40, sw: 5 }) + Tx(0, -40, 'Tu peux me donner', 48, '#2b2421') + Tx(0, 30, 'le numéro de', 48, '#2b2421') + Tx(0, 100, 'TON FRÈRE ?', 56, '#e5368a'));
    s += PopAt(u, sh.w('ton frère', 'end') + 0.1, 760, 1320, R(-120, -60, 240, 120, '#3d8bff', { r: 40, sw: 5 }) + Tx(0, 18, '...', 70, '#ffffff'));
    return s; } },
  // 28 · « À 16 ans, il a son code du premier coup »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 900, 1.1] }, draw(u, sh) {
    let s = D.rue_nuit(u).replace('#1f1d4a', '#bfe6ff').replace('#2c2a63', '#9fd3f5');
    s += R(-300, -300, 1680, 1300, '#bfe6ff', { stroke: false, op: 0.55 });
    s += ch(A.tt, { x: 600, y: 1330, scale: 2.2, t: u, expr: 'joy', pose: 'hold_up' }) + PopAt(u, 0.4, 600, AN(A.tt, 600, 1330, 2.2).above[1] - 110, S.paper(0, 0, 0.62, [['CODE', 70, '#2b2421', -60], ['RÉUSSI', 56, '#22b07d', 30], ['✔', 90, '#22b07d', 130]]));
    s += S.confetti(u, 40);
    return s; } },
  // 29 · « Toi, tu recules dans la voiture de papa »
  { at: 'Toi tu recules', cam: { from: [600, 960, 1.0], to: [520, 960, 1.05] }, draw(u) {
    let s = D.garage(u);
    const back = clamp(u / 2.0);
    s += S.car(560 - back * 160, 1300, 1.25, { color: '#e53950', inside: G('translate(80,-160) scale(0.55)', CH(A.hg, { x: 0, y: 250, scale: 1, t: u, expr: 'scared', still: true })) });
    s += ch(A.pere, { x: 990, y: 1330, scale: 1.9, t: u, expr: 'shocked', pose: 'hands_face', flip: true });
    return s; } },
  // 30 · « Dans le garage. Fermé. »
  { at: 'Dans le garage', cam: { from: [380, 960, 1.15], to: [380, 960, 1.2], shake: 16 }, draw(u, sh) {
    const hit = sh.w('Fermé') - 0.15;
    let s = D.garage(u, { dent: u > hit });
    const b = u > hit ? 1 : clamp(u / hit);
    s += S.car(400 - b * 120, 1300, 1.25, { color: '#e53950', inside: G('translate(80,-160) scale(0.55)', CH(A.hg, { x: 0, y: 250, scale: 1, t: u, expr: u > hit ? 'shocked' : 'scared', still: true })) });
    if (u > hit) s += S.dust(0, 1150, u, 12, 200) + G(`translate(420,560) scale(${pop(u, hit)})`, Tx(0, 0, 'BOUM !', 140, '#ffd23f', { stroke: '#2b2421', sw: 13 }));
    return s; } },
  // 31 · « À 17 ans, il est accepté dans la meilleure école du pays »
  { at: 'À 17 ans', trans: 'white', cam: { from: [540, 940, 1.0], to: [540, 900, 1.1] }, draw(u, sh) {
    let s = D.salon(u, { sofa: '#5b6ee1' });
    s += ch(A.mere, { x: 220, y: 1310, scale: 1.9, t: u, expr: 'love', pose: 'cheer' }) + ch(A.pere, { x: 880, y: 1310, scale: 1.9, t: u, expr: 'joy', pose: 'cheer', flip: true });
    s += ch(A.tS, { x: 550, y: 1330, scale: 2.2, t: u, expr: 'joy', pose: 'hold_up' }) + PopAt(u, sh.w('accepté'), 550, AN(A.tS, 550, 1330, 2.2).above[1] - 110, S.paper(0, 0, 0.62, [['ADMIS', 70, '#22b07d', -40], ['Grande École', 34, '#2b2421', 30], ['★ ★ ★', 46, '#ffd23f', 110]]));
    s += S.confetti(u, 60);
    return s; } },
  // 32 · « Toi, tu restes dans ta chambre, avec ta vieille guitare »
  { at: 'Toi tu restes', cam: { from: [500, 980, 1.05], to: [480, 960, 1.15] }, draw(u, sh) {
    let s = D.chambre(u, { night: true, dark: 0.45 });
    s += ch(A.hg, { x: 460, y: 1330, scale: 2.2, t: u, expr: 'sad', pose: 'sit' });
    s += u > sh.w('guitare') - 0.2 ? S.guitar(500, 1180, 1.0, -30) : S.guitar(850, 1280, 0.9, -8);
    s += Ci(900, 450, 160, '#ffd98a', { stroke: false, op: 0.08 });
    return s; } },
  // 33 · « Et tu joues pour personne »
  { at: 'Et tu joues', cam: { from: [480, 960, 1.3], to: [480, 940, 1.45] }, draw(u) {
    let s = D.chambre(u, { night: true, dark: 0.5 });
    s += ch(A.hg, { x: 460, y: 1330, scale: 2.2, t: u, expr: 'sleepy', pose: 'sit' }) + S.guitar(500, 1180 + sin(u * 8) * 3, 1.0, -30) + S.notes(560, 900, u, 4);
    return s; } },
  // 34 · « Puis arrive le soir de vos 18 ans. Toute la famille est là. »
  { at: 'Puis arrive', trans: 'white', cam: { from: [540, 980, 1.0], to: [540, 960, 1.05] }, draw(u) {
    let s = D.scene(u);
    s += audience(u, 0, 0, [[1250, 1.35, 8, 0], [1420, 1.6, 7, 40]], 0, 200, { expr: 'happy', skip: (x, y) => y > 1400 && Math.abs(x - 900) < 90 });
    s += ch(A.hgS, { x: 920, y: 1440, scale: 1.75, t: u, expr: 'neutral', pose: 'idle', shadow: false });
    return s; } },
  // 35 · « Il monte sur scène pour faire un discours. Il prend le micro. »
  { at: 'Il monte sur scène', cam: { from: [540, 840, 1.15], to: [540, 820, 1.25] }, draw(u, sh) {
    let s = D.scene(u) + S.spotlight(540, -300, 900, 260, 0.35);
    const mic = u > sh.w('Il prend le micro');
    s += ch(A.tS, { x: 540, y: 900, scale: 2.0, t: u, expr: 'happy', pose: mic ? 'phone' : 'wave', holdR: mic ? S.mic(1.2) : undefined });
    s += audience(u, 0, 0, [[1350, 1.6, 7, 20]], 0, 210, { expr: 'happy' });
    return s; } },
  // 36 · « Il te cherche dans la salle »
  { at: 'Il te cherche', cam: { from: [540, 1100, 1.1], to: [800, 1200, 1.3] }, draw(u) {
    let s = D.scene(u) + dim(0.3);
    const sx = 200 + clamp(u / 1.1) * 700;
    s += audience(u, 0, 0, [[1250, 1.35, 8, 0], [1420, 1.6, 7, 40]], 0, 200, { expr: 'neutral', skip: (x, y) => y > 1400 && Math.abs(x - 900) < 90 });
    s += ch(A.hgS, { x: 920, y: 1440, scale: 1.75, t: u, expr: u > 1.0 ? 'shocked' : 'neutral', pose: 'idle', shadow: false });
    s += S.spotlight(sx, -300, 1440, 150, 0.4);
    return s; } },
  // 37 · « Il te regarde, et il dit : toute ma vie, j'ai été jaloux de toi. »
  { at: 'Il te regarde', cam: { from: [540, 740, 1.7], to: [540, 740, 1.85] }, draw(u, sh) {
    let s = D.scene(u) + S.spotlight(540, -300, 900, 260, 0.35);
    s += ch(A.tS, { x: 540, y: 900, scale: 2.0, t: u, expr: u > sh.w('jaloux') ? 'sad' : 'serious', pose: 'phone', holdR: S.mic(1.2), talk: u > sh.w('toute ma vie') });
    return s; } },
  // 38 · « Moi, je travaillais pour qu'on m'aime. Toi, tu faisais rire tout le monde sans même essayer. »
  { at: 'Moi je travaillais', cam: { from: [540, 760, 1.9], to: [540, 750, 2.05] }, draw(u) {
    let s = D.scene(u) + S.spotlight(540, -300, 900, 260, 0.35);
    s += ch(A.tS, { x: 540, y: 900, scale: 2.0, t: u, expr: 'cry', pose: 'phone', holdR: S.mic(1.2), talk: true });
    return s; } },
  // 39 · « Tout le monde se tait »
  { at: 'Tout le monde se tait', cam: { from: [540, 1240, 1.25], to: [540, 1240, 1.3] }, draw(u) {
    let s = D.scene(u) + dim(0.35);
    s += audience(u, 0, 0, [[1250, 1.35, 8, 0], [1420, 1.6, 7, 40]], 0, 200, { expr: 'shocked' });
    s += Tx(540, 820, '. . .', 130, '#ffffff', { stroke: '#2b2421', sw: 10 });
    return s; } },
  // 40 · « Il descend de la scène, et il te tend ta guitare. »
  { at: 'Il descend', cam: { from: [540, 960, 1.15], to: [560, 940, 1.25] }, draw(u, sh) {
    let s = D.scene(u) + dim(0.15);
    const give = u > sh.w('il te tend');
    s += ch(A.tS, { x: 680, y: 1380, scale: 2.1, t: u, expr: 'happy', pose: give ? 'present' : 'idle', flip: true });
    s += ch(A.hgS, { x: 340, y: 1380, scale: 2.1, t: u, expr: give ? 'shocked' : 'sad', pose: 'idle' });
    s += S.guitar(give ? 540 : 760, give ? 1100 : 1180, 1.0, give ? -60 : -20);
    return s; } },
  // 41 · « Tes mains tremblent »
  { at: 'Tes mains tremblent', cam: { from: [540, 1060, 1.7], to: [540, 1060, 1.8], shake: 5 }, draw(u) {
    let s = D.scene(u) + dim(0.2);
    s += ch(A.hgS, { x: 540 + sin(u * 40) * 2, y: 1330, scale: 2.3, t: u, expr: 'scared', pose: 'sit' }) + S.guitar(580 + sin(u * 45) * 3, 1150, 1.05, -30);
    return s; } },
  // 42 · « Tu joues la chanson que tu as écrite dans ta chambre »
  { at: 'Tu joues la chanson', cam: { from: [540, 860, 1.1], to: [540, 840, 1.25] }, draw(u) {
    let s = D.scene(u) + S.spotlight(540, -300, 900, 300, 0.45);
    s += ch(A.hgS, { x: 540, y: 900, scale: 2.1, t: u, expr: 'sleepy', pose: 'sit' }) + S.guitar(580, 735 + sin(u * 8) * 3, 1.0, -30) + S.notes(640, 640, u, 6);
    s += audience(u, 0, 0, [[1350, 1.6, 7, 20]], 0, 210, { expr: 'love' });
    return s; } },
  // 43 · « Et pour la première fois de ta vie, c'est toi qu'on applaudit. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 960, 1.15] }, draw(u, sh) {
    let s = D.scene(u) + S.spotlight(540, -300, 900, 300, 0.45);
    s += ch(A.hgS, { x: 540, y: 900, scale: 2.0, t: u, expr: 'joy', pose: 'hold_up' }) + S.guitar(400, 640, 0.7, -10);
    s += ch(A.tS, { x: 860, y: 920, scale: 1.8, t: u, expr: 'laugh', pose: 'cheer', flip: true });
    s += audience(u, 0, 0, [[1250, 1.35, 8, 0], [1420, 1.6, 7, 40]], 0, 200, { expr: 'laugh', pose: 'cheer' });
    s += S.confetti(u, 70);
    for (let i = 0; i < 8; i++) { const a = (u * 0.4 + i / 8) % 1; s += S.realHeart(150 + i * 110, 1000 - a * 600, 0.9, Math.min(1, (1 - a) * 2)); }
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 2, name: 'pop', at: 'deux minutes', gain: -26 }, { shot: 3, name: 'sparkle', at: 0.2, gain: -30 },
    { shot: 7, name: 'cheer', at: 0, gain: -30 }, { shot: 8, name: 'ding', at: 'tout seul', gain: -30 },
    { shot: 13, name: 'pop', at: 'son prénom', gain: -26 }, { shot: 15, name: 'pop', at: 'par son prénom', gain: -26 },
    { shot: 17, name: 'cheer', at: 0, gain: -30 }, { shot: 19, name: 'whoosh', at: 0, gain: -26 }, { shot: 19, name: 'boom', at: 0.5, gain: -30 },
    { shot: 21, name: 'pop', at: 'comme ton frère', gain: -26 }, { shot: 23, name: 'pop', at: 's\'il est là', gain: -26 },
    { shot: 24, name: 'sparkle', at: 'coiffure', gain: -30 }, { shot: 27, name: 'pop', at: 'le numéro', gain: -26 },
    { shot: 29, name: 'engine', at: 0, gain: -32 }, { shot: 30, name: 'boom', at: 'Fermé', gain: -22 },
    { shot: 31, name: 'cheer', at: 'accepté', gain: -30 },
    { shot: 39, name: 'hum', at: 0, gain: -40 },
    { shot: 43, name: 'cheer', at: 0, gain: -26 }, { shot: 43, name: 'sparkle', at: 0.2, gain: -30 },
  ],
};
