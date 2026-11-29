// « Pourquoi c'est horrible d'avoir des parents influenceurs » — 24 shots in the 2D reference style.
// Each shot starts on the first words given in `at` (matched in the aligned voice-over).
// render: node director/engine2d/render_film.js projects/influenceurs
import { drawCharacter as CH, drawCat, SKINS } from '../../director/engine2d/character.js';
import * as S from '../../director/engine2d/scenery.js';

const { R, Ci, El, Pa, Li, Tx, DECORS: D } = S;
const sin = Math.sin, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const pop = (u, t0, d = 0.25) => { const x = clamp((u - t0) / d); return x <= 0 ? 0 : 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2); };
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
const phoneHold = (k = 0.42, o = {}) => G(`translate(0,-6) scale(${k})`, S.phone(o));
const stickHold = (k = 0.42) => G(`scale(${k})`, S.selfieStick(150, { rec: true }));
const shadow = (x, y, w) => El(x, y, w, w * 0.16, '#000', { stroke: false, op: 0.12 });
function ch(app, o) { const p = o.shadow === false ? '' : shadow(o.x, o.y + 4, 70 * (o.scale || 1)); return p + CH(app, o); }

// ------------------------------------------------------------------ cast (brand style, own skins & hairs)
const NINO = { gender: 'm', skin: '#f2c09c', hair: { style: 'spiky', color: '#ff7a1a' } };
const A = {
  bebe:   { ...NINO, age: 'baby', top: { type: 'long', color: '#bfe6ff', emblem: 'star', emblemColor: '#ffd23f', emblemBg: '#ffffff' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
  bambin: { ...NINO, age: 'baby', top: { type: 'tee', color: '#7fd3ff' }, bottom: { type: 'shorts', color: '#ffffff' }, shoes: '#ffffff' },
  nino6:  { ...NINO, age: 'kid', partyHat: '#3dc9a5', top: { type: 'long', color: '#7b3fe4', emblem: 'bolt', emblemColor: '#ffd23f' }, bottom: { type: 'pants', color: '#1f1f2e' }, shoes: '#ff7a1a' },
  licorne:{ ...NINO, age: 'kid', partyHat: '#fff1a8', top: { type: 'long', color: '#ffc6e0', emblem: 'star', emblemColor: '#ffd23f', emblemBg: '#ffffff' }, bottom: { type: 'pants', color: '#ffc6e0' }, shoes: '#ffffff' },
  nino11: { ...NINO, age: 'kid', top: { type: 'hoodie', color: '#7b3fe4' }, bottom: { type: 'pants', color: '#1f1f2e' }, shoes: '#ff7a1a' },
  nino13: { ...NINO, age: 'teen', top: { type: 'long', color: '#7b3fe4', emblem: 'bolt', emblemColor: '#ffd23f' }, bottom: { type: 'pants', color: '#1f1f2e' }, shoes: '#ff7a1a' },
  nino15: { ...NINO, age: 'teen', top: { type: 'blazer', color: '#3d4a7a', shirt: '#ffffff', tie: false }, bottom: { type: 'pants', color: '#1f1f2e' }, shoes: '#ffffff' },
  nino16: { ...NINO, age: 'teen', partyHat: '#ff7a1a', top: { type: 'hoodie', color: '#7b3fe4' }, bottom: { type: 'pants', color: '#1f1f2e' }, shoes: '#ff7a1a' },
  ninoPj: { ...NINO, age: 'teen', top: { type: 'long', color: '#9fc5ff', stripes: '#ffffff' }, bottom: { type: 'pants', color: '#9fc5ff' }, shoes: '#ffffff' },
  mere:   { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'long', color: '#1b1210' }, top: { type: 'tee', color: '#e5368a', emblem: 'heart', emblemColor: '#ffffff' }, bottom: { type: 'pants', color: '#f4efe6' }, shoes: '#ffc928' },
  merePj: { age: 'adult', gender: 'f', skin: '#d9a878', hair: { style: 'long', color: '#1b1210' }, top: { type: 'long', color: '#ffd6e6', emblem: 'heart' }, bottom: { type: 'pants', color: '#ffd6e6' }, shoes: '#ffffff' },
  pere:   { age: 'adult', gender: 'm', build: 'big', skin: '#b0703f', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: { type: 'hoodie', color: '#3d8bff' }, bottom: { type: 'pants', color: '#2b3150' }, shoes: '#ffffff' },
  perePj: { age: 'adult', gender: 'm', build: 'big', skin: '#b0703f', hair: { style: 'short', color: '#2a1a12' }, beard: true, top: { type: 'long', color: '#bfe6ff', plaid: '#3d6fb0' }, bottom: { type: 'pants', color: '#bfe6ff' }, shoes: '#ffffff' },
  lila:   { age: 'teen', gender: 'f', skin: '#b0703f', hair: { style: 'ponytail', color: '#1b1210', tie: '#7b3fe4' }, accessory: 'glasses', top: { type: 'tee', color: '#ffd23f', emblem: 'heart' }, bottom: { type: 'skirt', color: '#7b3fe4' }, shoes: '#ffffff' },
};
// deterministic extras (kids at school, influencers at the party)
const SKL = Object.values(SKINS), HAIRS = ['short', 'curly', 'ponytail', 'bob', 'buzz', 'puffs', 'side_part', 'long', 'locs', 'braids', 'afro'], HC = ['#1b1210', '#3b2314', '#5d3a1a', '#c0532a', '#f2d16b', '#2a1a12'];
const TOPS = ['#ff6b6b', '#3dc9a5', '#ffd23f', '#5b6ee1', '#ff9ab8', '#22b07d', '#ff7a1a', '#9b6bf0', '#7fd3ff'];
function extra(i, age, o = {}) {
  const r = (k) => Math.abs(Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1;
  const st = HAIRS[Math.floor(r(1) * HAIRS.length)];
  return { age, gender: ['ponytail', 'bob', 'puffs', 'long', 'braids'].includes(st) ? 'f' : 'm', skin: SKL[Math.floor(r(2) * SKL.length)], hair: { style: st, color: HC[Math.floor(r(3) * HC.length)] },
    top: { type: r(4) < 0.4 ? 'hoodie' : 'tee', color: TOPS[Math.floor(r(5) * TOPS.length)] }, bottom: { type: r(6) < 0.3 ? 'skirt' : 'pants', color: ['#2b3150', '#4a3b2a', '#1f1f2e', '#3a4a6b'][Math.floor(r(7) * 4)] }, shoes: r(8) < 0.5 ? '#ffffff' : '#222222', ...o };
}

// ------------------------------------------------------------------ shots
const shots = [
  // 1 · hook: baby in his crib surrounded by phones on selfie sticks, flashes and likes raining
  { at: 'Pourquoi', cam: { from: [540, 1000, 1.0], to: [540, 1060, 1.12] }, draw(u) {
    let s = D.crib(u);
    for (let i = 0; i < 14; i++) { const a = (u * 0.45 + i / 14) % 1; s += S.likeHeart(80 + (i * 173) % 920, -80 + a * 1500, 0.9 + (i % 3) * 0.25, Math.min(1, (1 - a) * 3)); }
    s += ch(A.bebe, { x: 540, y: 1330, scale: 3.0, t: u, expr: 'sleepy', shadow: false });
    s += D.cribFront();
    for (const [x, y, rot, ph] of [[150, 820, 20, 0], [930, 820, -20, 1.3], [300, 420, 12, 0.6], [790, 400, -12, 0.9]]) {
      const fl = ((u + ph) % 1.1) < 0.08;
      if (y > 600) s += Li(`M${x},${y + 90}L${x + (x - 540) * 0.25},1900`, '#2b2421', 18) + Li(`M${x},${y + 90}L${x + (x - 540) * 0.25},1900`, '#9aa3b5', 9);
      else s += Li(`M${x},${y - 90}L${x + (x - 540) * 0.4},-300`, '#2b2421', 18) + Li(`M${x},${y - 90}L${x + (x - 540) * 0.4},-300`, '#9aa3b5', 9);
      s += G(`translate(${x},${y}) rotate(${rot})`, G('scale(1.4)', S.phone({ rec: true })) + (fl ? Ci(0, -40, 170, '#ffffff', { stroke: false, op: 0.8 }) : ''));
    }
    return s; } },
  // 2 · « À ta naissance… deux millions de likes »  maternity selfie, counter explodes
  { at: 'À ta naissance', trans: 'white', cam: { from: [500, 980, 1.0], to: [500, 940, 1.08] }, draw(u, sh) {
    let s = D.maternite(u);
    s += ch(A.pere, { x: 820, y: 1300, scale: 2.0, t: u, expr: 'joy', pose: 'cheer' });
    s += D.bed();
    s += CH(A.mere, { x: 330, y: 1350, scale: 2.05, t: u, expr: 'happy', pose: 'selfie', holdR: phoneHold(0.5, { rec: true }) });
    s += CH(A.bebe, { x: 200, y: 1190, scale: 1.25, t: u, expr: 'sleepy', still: true });
    const t0 = sh.w('ta première photo'), k = pop(u, t0, 0.3);
    if (k > 0) { const n = Math.round(2000000 * clamp((u - t0) / Math.max(0.5, sh.w('likes', 'end') - t0))); s += G(`translate(540,520) scale(${k})`, S.counterBubble(0, 0, n, 1.15)); }
    return s; } },
  // 3 · « Toi, tu n'as même pas encore ouvert les yeux »  close-up of the sleeping baby
  { at: 'Toi tu', cam: { from: [540, 760, 1.65], to: [540, 760, 1.8] }, draw(u) {
    let s = D.crib(u) + ch(A.bebe, { x: 540, y: 1180, scale: 3.1, t: u, expr: 'sleepy', shadow: false });
    s += S.Tx(700 + sin(u * 2) * 8, 420 - u * 20, 'z', 70, '#7fb6ff', { stroke: '#1d1a26', sw: 7 }) + S.Tx(760, 340 - u * 25, 'Z', 90, '#7fb6ff', { stroke: '#1d1a26', sw: 8 });
    for (let i = 0; i < 6; i++) { const a = (u * 0.4 + i / 6) % 1; s += S.likeHeart(200 + i * 140, 900 - a * 700, 0.7, (1 - a) * 0.8); }
    return s; } },
  // 4 · « À 3 ans, tes premiers pas sont sponsorisés… »  studio living room, sponsor banner
  { at: 'À 3 ans', trans: 'white', cam: { from: [540, 900, 1.0], to: [540, 960, 1.06] }, draw(u, sh) {
    let s = D.salon_studio(u);
    s += S.ringLight(150, 1340, 520, 1, 1) + S.tripodCam(1000, 1380, 1, true, u);
    const walk = clamp(u / 2.6);
    s += ch(A.bambin, { x: 330 + walk * 260, y: 1330 + sin(u * 9) * 3, scale: 2.4, t: u, expr: 'happy', pose: 'cheer' });
    s += ch(A.mere, { x: 820, y: 1300, scale: 1.7, t: u, expr: 'joy', pose: 'phone', holdR: phoneHold(0.5, { rec: true }) });
    return s; } },
  // 5 · « Tu dois les refaire sept fois… »  clapperboard PRISE 7, exhausted toddler
  { at: 'Tu dois les refaire', cam: { from: [560, 900, 1.25], to: [560, 900, 1.32] }, draw(u, sh) {
    let s = D.salon_studio(u);
    s += S.tripodCam(860, 1380, 1.1, true, u);
    s += ch(A.pere, { x: 760, y: 1340, scale: 1.9, t: u, expr: 'serious', pose: 'point' });
    s += ch(A.bambin, { x: 390, y: 1360, scale: 2.5, t: u, expr: 'worried', pose: 'idle' });
    const kc = pop(u, 0.15); const open = clamp(1 - (u % 0.9) / 0.15);
    s += G(`translate(400,720) scale(${kc})`, S.clap(0, 0, 1.25, 'PRISE ' + (u < sh.w('parce') ? 6 : 7), open));
    return s; } },
  // 6 · « À 6 ans, ton gâteau d'anniversaire est magnifique »
  { at: 'À 6 ans', trans: 'white', cam: { from: [540, 900, 1.0], to: [540, 840, 1.12] }, draw(u) {
    let s = D.fete(u);
    s += ch(A.nino6, { x: 830, y: 1260, scale: 2.3, t: u, expr: 'love', pose: 'hands_face' });
    s += D.table(1180, 820) + S.cake(470, 1185, 1.05, true, u);
    for (let i = 0; i < 8; i++) { const a = (u * 0.5 + i / 8) % 1; s += `<path d="${S.starD(200 + i * 100, 700 - a * 300, 14, 6)}" fill="#ffd23f" stroke="#2b2421" stroke-width="3" opacity="${1 - a}"/>`; }
    return s; } },
  // 7 · « Mais tu n'as pas le droit d'y toucher avant la fin du live »
  { at: 'Mais tu', cam: { from: [600, 860, 1.15], to: [600, 860, 1.22] }, draw(u) {
    let s = D.fete(u);
    s += ch(A.mere, { x: 300, y: 1250, scale: 1.85, t: u, expr: 'joy', pose: 'selfie', talk: true, holdR: stickHold(0.55) });
    s += ch(A.nino6, { x: 830, y: 1270, scale: 2.3, t: u, expr: 'worried', pose: 'reach' });
    s += D.table(1180, 700) + S.cake(620, 1185, 0.9, true, u);
    s += S.liveBadge(300, 450, 1.3, u);
    for (let i = 0; i < 7; i++) { const a = (u * 0.7 + i / 7) % 1; s += S.likeHeart(130 + (i % 3) * 60, 900 - a * 500, 0.7, 1 - a); }
    s += S.tear(900, 650 + (u * 180) % 120, 1.5);
    return s; } },
  // 8 · « À 9 ans, toute l'école connaît ton pyjama licorne »
  { at: 'À 9 ans', trans: 'white', cam: { from: [540, 980, 1.08], to: [540, 1000, 1.0] }, draw(u) {
    let s = D.cour(u);
    const pos = [[150, 1230, 0], [330, 1150, 1], [760, 1150, 2], [940, 1230, 3], [60, 1380, 4], [1030, 1380, 5]];
    for (const [x, y, i] of pos) s += ch(extra(i + 3, 'kid'), { x, y, scale: 1.75, t: u + i, expr: 'laugh', pose: i % 2 ? 'point' : 'phone', flip: x > 540, holdR: i % 2 ? undefined : phoneHold(0.5) });
    s += ch(A.nino11, { x: 545, y: 1330, scale: 2.2, t: u, expr: 'sad', pose: 'hands_face' });
    s += El(545, 820, 150, 30, '#ff6b6b', { stroke: false, op: 0.0 });
    for (const [x, y] of [[260, 820], [830, 820]]) s += Tx(x, y - (u * 30) % 40, 'HA HA', 54, '#ffffff', { stroke: '#1d1a26', sw: 8 });
    return s; } },
  // 9 · « Ta mère l'a montré à huit cent mille abonnés »  the video on a giant phone
  { at: 'Ta mère l\'a montré', cam: { from: [540, 960, 1.0], to: [540, 960, 1.05] }, draw(u, sh) {
    let s = D.phoneUI(u);
    s += `<clipPath id="ph"><rect x="140" y="200" width="800" height="1520" rx="60"/></clipPath><g clip-path="url(#ph)">${D.chambre(u)}${ch(A.licorne, { x: 540, y: 1300, scale: 2.6, t: u, expr: 'joy', pose: 'cheer' })}</g>`;
    s += S.liveBadge(300, 300, 1.0, u) + R(640, 262, 260, 76, '#00000066', { r: 38, stroke: false }) + Tx(770, 316, '👁 800 K', 44, '#ffffff', { font: 'CAP' }).replace('👁 ', '');
    const k = pop(u, sh.w('huit cent'), 0.3);
    if (k > 0) s += G(`translate(540,1240) scale(${k * 0.9})`, S.counterBubble(0, 0, '800 000', 1.0, 'abonnés'));
    for (let i = 0; i < 9; i++) { const a = (u * 0.6 + i / 9) % 1; s += S.likeHeart(860 - (i % 2) * 40, 1450 - a * 900, 0.8, 1 - a); }
    return s; } },
  // 10 · « À 11 ans, tu pleures parce que ton chat est malade »
  { at: 'À 11 ans', trans: 'white', cam: { from: [540, 1000, 1.05], to: [540, 1040, 1.15] }, draw(u) {
    let s = D.chambre(u);
    s += S.catCushion(720, 1290, 1.3) + G('translate(720,1290) rotate(-90) scale(1.4)', '') + G('translate(720,1300) scale(1.35)', drawCat({ t: u * 0.3 })) + S.thermometer(790, 1110, 1.1);
    s += Pa('M640,1040q30,-26 60,0', 'none', { sw: 0 });
    s += ch(A.nino11, { x: 330, y: 1330, scale: 2.3, t: u, expr: 'cry', pose: 'sit' });
    return s; } },
  // 11 · « Ton père te demande de recommencer, mais face caméra »
  { at: 'Ton père te demande', cam: { from: [540, 960, 1.0], to: [600, 900, 1.12] }, draw(u, sh) {
    let s = D.chambre(u);
    s += S.tripodCam(800, 1380, 1.15, true, u);
    s += ch(A.pere, { x: 960, y: 1360, scale: 1.95, t: u, expr: 'serious', pose: 'point', flip: true });
    s += ch(A.nino11, { x: 360, y: 1330, scale: 2.3, t: u, expr: 'cry', pose: 'cry' });
    s += G('translate(150,1360) scale(0.9)', drawCat({ t: u }));
    const k = pop(u, sh.w('face caméra'), 0.25);
    if (k > 0) s += G(`translate(560,560) scale(${k})`, R(-260, -70, 520, 140, '#ffffff', { r: 30, sw: 6 }) + Tx(0, 24, 'ACTION !', 70, '#ff2d55'));
    return s; } },
  // 12 · « À 13 ans, tu ne sais jamais si ta mère te fait un câlin pour toi, »
  { at: 'À 13 ans', trans: 'white', cam: { from: [540, 820, 1.35], to: [540, 820, 1.45] }, draw(u) {
    let s = D.salon(u);
    s += ch(A.nino13, { x: 470, y: 1330, scale: 2.2, t: u, expr: 'neutral', pose: 'idle' });
    s += ch(A.mere, { x: 640, y: 1330, scale: 2.05, t: u, expr: 'love', pose: 'hug', flip: true });
    for (let i = 0; i < 5; i++) { const a = (u * 0.5 + i / 5) % 1; s += S.realHeart(400 + i * 60, 600 - a * 220, 0.9, 1 - a); }
    return s; } },
  // 13 · « ou pour la story »  pull back: the phone was there all along
  { at: 'ou pour la story', cam: { from: [540, 820, 1.45], to: [560, 880, 1.0], ease: 'crash' }, draw(u) {
    let s = D.salon(u);
    s += ch(A.nino13, { x: 470, y: 1330, scale: 2.2, t: u, expr: 'shocked', pose: 'idle' });
    s += ch(A.mere, { x: 640, y: 1330, scale: 2.05, t: u, expr: 'joy', pose: 'selfie', holdR: G('scale(-1,1)', phoneHold(0.55, { rec: true })) });
    s += G(`translate(840,700) scale(${pop(u, 0.2)})`, S.storyRing(0, 0, 70, 1.4) + Ci(0, 0, 64, '#ffffff', { stroke: false }) + Tx(0, 14, 'STORY', 36, '#e5368a'));
    return s; } },
  // 14 · « À 15 ans, ta première copine te demande si elle peut passer dans une vidéo »
  { at: 'À 15 ans', trans: 'white', cam: { from: [540, 900, 1.05], to: [540, 880, 1.15] }, draw(u, sh) {
    let s = D.parc(u);
    s += ch(A.nino15, { x: 400, y: 1330, scale: 2.15, t: u, expr: 'happy', pose: 'idle' }) + S.flowers(470, 1140);
    s += ch(A.lila, { x: 650, y: 1330, scale: 2.1, t: u, expr: u > sh.w('passer') ? 'love' : 'happy', pose: u > sh.w('vidéo') ? 'hands_face' : 'idle', talk: u < sh.w('vidéo', 'end') });
    const k = pop(u, sh.w('vidéo'), 0.25);
    if (k > 0) s += G(`translate(760,560) scale(${k})`, R(-150, -110, 300, 200, '#ffffff', { r: 40, sw: 6 }) + Pa('M-40,88L-70,140L10,88Z', '#ffffff', { sw: 6 }) + R(-60, 82, 80, 14, '#ffffff', { stroke: false }) + G('scale(0.9)', S.phone({ rec: true })));
    return s; } },
  // 15 · « C'est là que tu comprends qu'elle ne venait pas pour toi »
  { at: 'C\'est là que', cam: { from: [600, 880, 1.0], to: [560, 860, 1.08] }, draw(u) {
    let s = D.parc(u);
    s += ch(A.nino15, { x: 150, y: 1240, scale: 1.7, t: u, expr: 'sad', pose: 'idle' }) + S.flowers(205, 1090);
    s += S.ringLight(980, 1360, 440, 0.9, 1);
    s += ch(A.lila, { x: 600, y: 1330, scale: 2.1, t: u, expr: 'joy', pose: 'wave' });
    s += ch(A.mere, { x: 860, y: 1360, scale: 1.95, t: u, expr: 'happy', pose: 'phone', flip: true, holdR: phoneHold(0.5, { rec: true }) });
    for (let i = 0; i < 6; i++) { const a = (u * 0.6 + i / 6) % 1; s += S.likeHeart(560 + (i % 3) * 70, 900 - a * 500, 0.7, 1 - a); }
    return s; } },
  // 16 · « À 16 ans, à ton anniversaire, il y a quarante influenceurs que tu ne connais pas »
  { at: 'À 16 ans', trans: 'white', cam: { from: [540, 920, 1.12], to: [540, 960, 1.0] }, draw(u) {
    let s = D.fete(u, { banner: '#HAPPYBDAY', bannerColor: '#7b3fe4' });
    const rows = [[1080, 1.35, 9], [1180, 1.55, 7]];
    let k = 0;
    for (const [y, sc, n] of rows) for (let i = 0; i < n; i++) { const x = 60 + i * (960 / (n - 1)); if (Math.abs(x - 540) < 120 && y > 1100) continue; s += ch(extra(40 + k, 'teen', { accessory: k % 3 ? 'sunglasses' : 'none' }), { x, y, scale: sc, t: u + k * 0.7, expr: 'joy', pose: k % 2 ? 'selfie' : 'phone', flip: x > 540, holdR: k % 2 ? stickHold(0.4) : phoneHold(0.5) }); k++; }
    s += ch(A.nino16, { x: 540, y: 1360, scale: 2.15, t: u, expr: 'worried', pose: 'idle' });
    for (let i = 0; i < 6; i++) if (((u * 1.7 + i * 0.37) % 1) < 0.07) s += Ci(80 + i * 180, 760 + (i % 2) * 120, 120, '#ffffff', { stroke: false, op: 0.7 });
    return s; } },
  // 17 · « Et pas un seul de tes amis »
  { at: 'Et pas un seul', cam: { from: [540, 760, 1.6], to: [540, 760, 1.75] }, draw(u) {
    let s = D.fete(u, { banner: '#HAPPYBDAY', bannerColor: '#7b3fe4' });
    for (let i = 0; i < 6; i++) s += ch(extra(60 + i, 'teen', { accessory: 'sunglasses' }), { x: 120 + i * 170, y: 1120, scale: 1.4, t: u + i, expr: 'joy', pose: 'selfie', holdR: stickHold(0.4), flip: i > 2 });
    s += R(-300, -300, 1680, 2600, '#2b2340', { stroke: false, op: 0.25 });
    s += ch(A.nino16, { x: 540, y: 1360, scale: 2.4, t: u, expr: 'sad', pose: 'idle' });
    return s; } },
  // 18 · « Puis un soir, une tempête coupe internet dans tout le quartier »
  { at: 'Puis un soir', trans: 'flash', cam: { from: [540, 900, 1.0], to: [540, 960, 1.08], shake: 10 }, draw(u, sh) {
    const off = sh.w('coupe internet');
    let s = D.rue_nuit(u, { off });
    s += S.rain(u, true, 110);
    const fl = [0.0, off - 0.05, off + 0.12].some(x => u > x && u < x + 0.09);
    if (fl) s += R(-300, -300, 1680, 2600, '#e8edff', { stroke: false, op: 0.55 }) + S.lightning(640, -80, 1.6);
    if (u > off) s += G(`translate(540,520) scale(${pop(u, off, 0.3)})`, S.wifiIcon(0, 0, 0.9, true));
    return s; } },
  // 19 · « Plus de wifi, plus de réseau, plus de live »  icons pop on each word, parents in the dark
  { at: 'Plus de wifi', cam: { from: [540, 960, 1.0], to: [540, 980, 1.04] }, draw(u, sh) {
    let s = D.salon(u, { dark: 0.62, lampOn: false });
    s += ch(A.mere, { x: 360, y: 1330, scale: 2.0, t: u, expr: 'shocked', pose: 'phone', holdR: phoneHold(0.5, { screenColor: '#2b2f3a' }) });
    s += ch(A.pere, { x: 730, y: 1330, scale: 2.0, t: u, expr: 'shocked', pose: 'hands_face' });
    const ic = [['wifi', S.wifiIcon], ['réseau', S.signalIcon], ['live', S.liveIcon]];
    ic.forEach(([w, fn], i) => { const k = pop(u, sh.w(w) - 0.05, 0.25); if (k > 0) s += G(`translate(${230 + i * 310},460) scale(${k})`, fn(0, 0, 0.75, true)); });
    return s; } },
  // 20 · « Ta mère pose son téléphone »
  { at: 'Ta mère pose', cam: { from: [480, 820, 1.45], to: [480, 860, 1.55] }, draw(u) {
    let s = D.salon(u, { dark: 0.55, lampOn: false });
    const drop = clamp((u - 0.2) / 0.6);
    s += ch(A.mere, { x: 440, y: 1330, scale: 2.1, t: u, expr: drop > 0.9 ? 'happy' : 'neutral', pose: 'idle', armR: 30 - drop * 20 });
    s += R(560, 1180, 360, 40, '#a0703f', { r: 8 }) + Li('M600,1220v120M880,1220v120', '#2b2421', 8);
    s += G(`translate(${640 + drop * 60},${1050 + drop * 115}) rotate(${-90 * drop}) scale(0.75)`, S.phone({ screenColor: '#2b2f3a' }));
    s += Ci(560, 700, 260, '#ffd98a', { stroke: false, op: 0.06 });
    return s; } },
  // 21 · « Ton père sort un vieux jeu de société »
  { at: 'Ton père sort', cam: { from: [560, 860, 1.3], to: [560, 840, 1.4] }, draw(u) {
    let s = D.salon(u, { dark: 0.5, lampOn: false });
    s += ch(A.pere, { x: 560, y: 1340, scale: 2.15, t: u, expr: 'joy', pose: 'hold_up' });
    const k = pop(u, 0.15, 0.3);
    s += G(`translate(560,${560 - k * 20}) scale(${0.95 * k})`, S.boardGame(0, 0, 1, u)) + S.dust(560, 540, u, 12, 200);
    return s; } },
  // 22 · « Vous mangez des pâtes trop cuites, à la bougie, en pyjama »
  { at: 'Vous mangez', trans: 'white', cam: { from: [540, 1120, 1.3], to: [540, 1100, 1.2] }, draw(u) {
    let s = D.cuisine(u);
    s += ch(A.merePj, { x: 230, y: 1270, scale: 1.85, t: u, expr: 'laugh', pose: 'sit' });
    s += ch(A.ninoPj, { x: 540, y: 1240, scale: 1.9, t: u, expr: 'joy', pose: 'sit' });
    s += ch(A.perePj, { x: 850, y: 1270, scale: 1.85, t: u, expr: 'laugh', pose: 'sit' });
    s += D.kitchenTable() + S.plate(300, 1300, 1.1) + S.plate(560, 1290, 1.1) + S.plate(800, 1300, 1.1) + S.candle(680, 1320, 0.9, u) + S.boardGame(430, 1395, 0.4);
    s += R(-300, -300, 1680, 2600, '#ff9f3a', { stroke: false, op: 0.06 });
    return s; } },
  // 23 · « Personne ne filme. Personne ne recommence. »  phones switched off on the shelf
  { at: 'Personne ne filme', cam: { from: [540, 800, 1.25], to: [540, 860, 1.12] }, draw(u) {
    let s = D.cuisine(u);
    s += R(160, 560, 760, 30, '#a0703f', { r: 6 }) + [0, 1, 2].map(i => G(`translate(${320 + i * 220},500) scale(0.8)`, S.phone({ screenColor: '#2b2f3a' }))).join('');
    s += ch(A.ninoPj, { x: 470, y: 1280, scale: 2.2, t: u, expr: 'joy', pose: 'sit' }) + G('translate(560,1240) scale(0.95)', drawCat({ t: u }));
    s += ch(A.merePj, { x: 790, y: 1300, scale: 2.0, t: u, expr: 'happy', pose: 'sit', flip: true });
    s += S.candle(160, 1350, 1.1, u);
    s += R(-300, -300, 1680, 2600, '#ff9f3a', { stroke: false, op: 0.06 });
    return s; } },
  // 24 · « Et pour la première fois de ta vie, tes parents te regardent toi, et pas l'écran. »
  { at: 'Et pour la première', trans: 'white', cam: { from: [540, 840, 1.25], to: [540, 820, 1.42] }, draw(u, sh) {
    let s = D.salon(u, { dark: 0.3, lampOn: true, sofa: '#e0866a' });
    s += ch(A.merePj, { x: 300, y: 1300, scale: 2.0, t: u, expr: u > sh.w('tes parents') ? 'love' : 'laugh', pose: 'sit', gaze: 1 });
    s += ch(A.ninoPj, { x: 540, y: 1290, scale: 2.1, t: u, expr: 'laugh', pose: 'sit' });
    s += ch(A.perePj, { x: 790, y: 1300, scale: 2.0, t: u, expr: u > sh.w('tes parents') ? 'love' : 'laugh', pose: 'sit', gaze: -1 });
    s += G('translate(540,1330) scale(0.9)', drawCat({ t: u }));
    for (let i = 0; i < 10; i++) { const a = (u * 0.35 + i / 10) % 1; s += S.realHeart(160 + i * 85 + sin(a * 6 + i) * 25, 1000 - a * 650, 0.8 + (i % 3) * 0.25, Math.min(1, (1 - a) * 2)); }
    s += R(-300, -300, 1680, 2600, '#ff9f3a', { stroke: false, op: 0.07 });
    return s; } },
];

export default {
  captionY: 1460,
  shots,
  sfx: [
    { shot: 1, name: 'shutter', at: 0.3, gain: -26 }, { shot: 1, name: 'shutter', at: 1.2, gain: -28 },
    { shot: 2, name: 'pop', at: 'ta première photo', gain: -24 }, { shot: 2, name: 'sparkle', at: 'likes', gain: -28 },
    { shot: 5, name: 'knock', at: 0.15, gain: -30 },
    { shot: 9, name: 'pop', at: 'huit cent', gain: -24 },
    { shot: 11, name: 'pop', at: 'face caméra', gain: -26 },
    { shot: 13, name: 'whoosh', at: 0, gain: -26 },
    { shot: 18, name: 'boom', at: 0, gain: -22 }, { shot: 18, name: 'crack', at: 'coupe internet', gain: -24 }, { shot: 18, name: 'wind', at: 0.2, gain: -32 },
    { shot: 19, name: 'pop', at: 'wifi', gain: -24 }, { shot: 19, name: 'pop', at: 'réseau', gain: -24 }, { shot: 19, name: 'pop', at: 'live', gain: -24 },
    { shot: 21, name: 'pop', at: 0.15, gain: -26 },
    { shot: 24, name: 'sparkle', at: 'tes parents', gain: -30 },
  ],
};
