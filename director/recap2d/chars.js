// Recap 2D — chibi "big head" cartoon characters, drawn with canvas paths.
// Local space: feet at (0,0), y up = negative, full height ≈ 1030 units.
'use strict';

const CAST = {
  lucia: { female: true, skin: '#C98A60', hair: { style: 'long', color: '#1C130F' }, top: { type: 'tank', color: '#F3EFE6' },
    pants: '#5F82BE', shoes: '#F4F4F4', earrings: '#E9B93A', necklace: '#E9B93A', jaw: 'f', brows: '#1C130F', lips: '#9C4A44' },
  lucia_prison: { base: 'lucia', top: { type: 'jumpsuit', color: '#E8731F' }, pants: '#E8731F', shoes: '#ECECEC', necklace: null },
  lucia_kid: { base: 'lucia', kid: true, hair: { style: 'pony', color: '#1C130F' }, top: { type: 'tee', color: '#EE7EA1' }, pants: '#4E6FA8', shoes: '#FFFFFF', earrings: null, necklace: null },
  lucia_mask: { base: 'lucia', top: { type: 'long', color: '#1E1E24' }, pants: '#26262E', shoes: '#141418', mask: true, earrings: null, necklace: null },
  jason: { female: false, skin: '#E0AC86', hair: { style: 'short', color: '#5A3B22' }, top: { type: 'tee', color: '#34425F' }, pants: '#8A7752',
    shoes: '#4A3322', beard: '#5A3B22', jaw: 'm', brows: '#4A2F1B' },
  jason_army: { base: 'jason', top: { type: 'long', color: '#5F6B3A', camo: true }, pants: '#55603A', shoes: '#3A2E20', tags: true },
  jason_kid: { base: 'jason', kid: true, beard: null, top: { type: 'tee', color: '#C0392B', stripes: '#F2E6D8' }, pants: '#3E5A88', shoes: '#EDEDED' },
  jason_mask: { base: 'jason', top: { type: 'long', color: '#1E1E24' }, pants: '#26262E', shoes: '#141418', mask: true, beard: null },
  father: { female: false, skin: '#B47650', hair: { style: 'buzz', color: '#15100D' }, top: { type: 'tank', color: '#ECE6D9' }, pants: '#2F3E5E',
    shoes: '#2A2A2A', mustache: '#15100D', jaw: 'm', brows: '#15100D', big: true },
  mother: { female: true, skin: '#C08660', hair: { style: 'bun', color: '#2A1E19', grey: '#9C948E' }, top: { type: 'dress', color: '#D65A7C', color2: '#F6D36B' },
    pants: '#C08660', shoes: '#6A3B2B', earrings: '#E9B93A', jaw: 'f', brows: '#2A1E19', lips: '#8E3E3E', old: true },
  goon: { female: false, skin: '#9A6A4A', hair: { style: 'cap', color: '#1A1A1A', cap: '#1B1B20' }, top: { type: 'tee', color: '#1B1B22' }, pants: '#202028', shoes: '#111', jaw: 'm', brows: '#111', sun: true },
  boss: { female: false, skin: '#D7A27E', hair: { style: 'slick', color: '#2B2B2B' }, top: { type: 'suit', color: '#24242C', color2: '#F2F2F2' }, pants: '#24242C', shoes: '#111', jaw: 'm', brows: '#222', sun: true, beard: '#3A3A3A' },
  cop: { female: false, skin: '#E2B08E', hair: { style: 'cop', color: '#3A2A1E', cap: '#1E2C4E' }, top: { type: 'long', color: '#24375F', badge: true }, pants: '#1D2A47', shoes: '#111', jaw: 'm', brows: '#3A2A1E', mustache: '#3A2A1E' },
};
function resolveChar(name) {
  const c = CAST[name]; if (!c) throw new Error('unknown char ' + name);
  if (!c.base) return c;
  const b = resolveChar(c.base); const o = Object.assign({}, b, c);
  o.hair = Object.assign({}, b.hair, c.hair || {}); o.top = Object.assign({}, c.top || b.top); delete o.base; return o;
}

// hand targets per pose: R = screen-right arm, L = screen-left arm. [x, y, bend(1=elbow out/down, -1=other way)]
const POSES = {
  stand: { R: [142, -338, 1], L: [-142, -338, 1] },
  fists: { R: [58, -610, 1], L: [-58, -600, 1] },
  shock: { R: [152, -960, -1], L: [-152, -960, -1] },
  think: { R: [30, -672, 1], L: [-20, -520, 1] },
  cross: { R: [-70, -548, 1], L: [70, -530, 1] },
  hips: { R: [112, -415, 1], L: [-112, -415, 1] },
  open: { R: [300, -790, -1], L: [-300, -790, -1] },
  point: { R: [350, -665, 1], L: [-130, -365, 1] },
  fistup: { R: [150, -860, -1], L: [-130, -365, 1] },
  sad: { R: [34, -440, 1], L: [-34, -440, 1] },
  hold: { R: [150, -350, 1], L: [-130, -365, 1] },
  wave: { R: [235, -900, -1], L: [-130, -365, 1] },
  reach: { R: [330, -560, 1], L: [-130, -365, 1] },
  pray: { R: [6, -600, 1], L: [-6, -600, 1] },
};

function drawPerson(c, name, o) {
  const ch = resolveChar(name);
  const t = o.t || 0, s = (o.scale || 1) * (ch.kid ? 0.66 : 1) * (ch.big ? 1.04 : 1);
  const sil = o.shadow;   // silhouette mode
  const col = (x) => sil ? '#16131E' : x;
  const lw = 9;
  c.save();
  // ---- body motion: idle life + expression-driven acting + timed actions (o.acts) ----
  const E = o.expr || 'neutral', seed = o.seed || (o.x || 0) * 0.013, still = !!o.still;
  let bob = still ? 0 : Math.sin(t * 2.4 + seed) * 5, hop = 0, lean = o.lean || 0, tilt = 0, trem = 0;
  let ph = 0;
  const stepping = o.walk || o.stepping;
  if (stepping) { ph = t * 9; bob = -Math.abs(Math.sin(ph)) * 16; }
  if (!still && !stepping) {
    tilt = Math.sin(t * 1.3 + seed) * 0.035;
    if (E === 'joy' || E === 'love') hop = -Math.abs(Math.sin(t * 6.5 + seed)) * 20;
    else if (E === 'happy') hop = -Math.abs(Math.sin(t * 3.2 + seed)) * 8;
    if (E === 'rage' || E === 'angry') trem = Math.sin(t * 55) * 4;
    if (E === 'cry') { hop = -Math.abs(Math.sin(t * 9)) * 7; tilt = 0.07 + Math.sin(t * 9) * 0.02; }
    if (E === 'shock') { const k = clamp(t / 0.32, 0, 1); hop = -Math.sin(k * Math.PI) * 70; lean -= 0.06 * Math.sin(k * Math.PI); trem = t > 0.32 ? Math.sin(t * 40) * 2.5 : 0; }
    if (E === 'think') tilt = 0.1 + Math.sin(t * 1.5) * 0.04;
    if (E === 'worried' || E === 'sad') lean += Math.sin(t * 1.6 + seed) * 0.025;
    if (E === 'smirk' || E === 'cold') tilt = -0.06 + Math.sin(t * 1.1) * 0.02;
    if (E === 'determined') lean += 0.015 + Math.sin(t * 2) * 0.01;
  }
  let armOv = null, rotAct = 0;
  for (const a of o.acts || []) { // {at, type, dur}
    const d = a.dur || 0.5, k = (t - (a.at || 0)) / d; if (k < 0) continue; const kk = clamp(k, 0, 1), arc = Math.sin(kk * Math.PI);
    if (a.type === 'jump' && k <= 1) hop -= arc * (a.h || 130);
    if (a.type === 'nod' && k <= 1) tilt += Math.sin(kk * Math.PI * 4) * 0.09;
    if (a.type === 'punch' && k <= 1) armOv = { R: [lerp(150, 470, arc), lerp(-560, -700, arc), 1] };
    if (a.type === 'wave' && k <= 1) armOv = { R: [235 + Math.sin(kk * Math.PI * 6) * 45, -900, -1] };
    if (a.type === 'raise') armOv = { R: [lerp(142, 300, easeOut(kk)), lerp(-338, -900, easeOut(kk)), -1], L: [lerp(-142, -300, easeOut(kk)), lerp(-338, -900, easeOut(kk)), -1] };
    if (a.type === 'fall') rotAct = (a.dir || 1) * (o.flip ? -1 : 1) * Math.PI / 2 * easeOut(kk); // dir 1 = towards screen-right
    if (a.type === 'stomp' && k <= 1) trem += Math.sin(kk * 60) * 10 * (1 - kk);
  }
  const dx = o.walk ? o.walk * t * 140 : 0;
  const pop = o.noPop ? 1 : lerp(0.9, 1, easeBack(t / 0.22));
  c.translate(o.x + dx + trem, o.y);
  if (o.rot || rotAct) c.rotate((o.rot || 0) + rotAct);
  c.scale(s * pop * (o.flip ? -1 : 1), s * pop);
  if (o.shake) c.translate(Math.sin(t * 70) * 6, 0);
  // ground shadow
  if (!o.noGround) { ell(c, 0, 0, 190 * (1 + hop / 400), 30); c.fillStyle = 'rgba(0,0,0,0.28)'; c.fill(); }
  const sit = o.pose === 'sit' || o.sit;
  const sitDy = sit ? 190 : 0;
  c.translate(0, bob + hop + sitDy);
  if (lean) c.rotate(lean);
  if (!still) { const br = Math.sin(t * 2.2 + seed) * 0.012; c.translate(0, -380); c.scale(1 - br * 0.5, 1 + br); c.translate(0, 380); }
  const base = o.poseObj || POSES[o.pose] || POSES.stand;
  const pose = {};
  for (const side of ['L', 'R']) { // idle arm sway, bigger when acting
    const sg = side === 'R' ? 1 : -1; let [x, y, b] = (armOv && armOv[side]) || base[side];
    if (!still) {
      const amp = E === 'joy' || E === 'love' ? 28 : E === 'rage' || E === 'angry' ? 6 : 9, sp = E === 'joy' || E === 'love' ? 6.5 : 1.9;
      x += Math.sin(t * sp + seed + sg) * amp * 0.6; y += Math.cos(t * sp * 1.1 + seed + sg * 2) * amp;
      if (E === 'rage' || E === 'angry') { x += Math.sin(t * 50 + sg) * 5; y += Math.cos(t * 47) * 5; }
    }
    pose[side] = [x, y, b];
  }
  o = Object.assign({}, o, { _tilt: tilt });
  const back = !!o.back;
  const OUTC = sil ? '#0A0910' : OUT;

  // back hair (long)
  const hc = ch.hair || {};
  if (window.extraBehind) extraBehind(c, ch, o, col, OUTC, lw, t, back, sil);
  if (!back) backHair(c, hc, col, OUTC, lw, t);

  // legs
  const legW = 80;
  const swing = o.walk ? Math.sin(ph) * 55 : 0;
  const legs = sit ? [[-48, -380, -62, -160 - sitDy], [48, -380, 62, -160 - sitDy]] : [[-44, -380, -50 + swing, -42], [44, -380, 50 - swing, -42]];
  const pantsCol = col(ch.pants);
  const skirt = ch.top.type === 'dress';
  for (const [x1, y1, x2, y2] of legs) {
    capsule(c, x1, y1, x2, y2, legW); fillStroke(c, skirt ? col(ch.skin) : pantsCol, lw, OUTC);
    if (!sil && !skirt) { capsule(c, x1 + 18, y1, x2 + 18, y2, 22); c.fillStyle = 'rgba(0,0,0,0.12)'; c.fill(); }
    if (ch.shorts && !skirt) { const mx = lerp(x1, x2, 0.52), my = lerp(y1, y2, 0.52); capsule(c, mx, my, x2, y2, legW - 16); fillStroke(c, col(ch.skin), lw, OUTC); }
  }
  if (sit) { rr(c, -100, -410, 200, 90, 40); fillStroke(c, skirt ? col(ch.top.color) : pantsCol, lw, OUTC); }
  // shoes
  for (const [, , x2, y2] of legs) {
    const sx = x2 + (x2 < 0 ? -10 : 10);
    c.beginPath(); c.ellipse(sx, y2 + 22, 58, 32, 0, Math.PI, 0); c.lineTo(sx + 58, y2 + 30); c.quadraticCurveTo(sx, y2 + 46, sx - 58, y2 + 30); c.closePath();
    fillStroke(c, col(ch.shoes), lw, OUTC);
    if (!sil) { c.beginPath(); c.moveTo(sx - 52, y2 + 30); c.lineTo(sx + 52, y2 + 30); c.lineWidth = 8; c.strokeStyle = rgba('#FFFFFF', 0.55); c.stroke(); }
  }
  if (skirt) { // dress skirt
    c.beginPath(); c.moveTo(-95, -470); c.lineTo(95, -470); c.quadraticCurveTo(140, -300, 150, -200); c.quadraticCurveTo(0, -170, -150, -200); c.quadraticCurveTo(-140, -300, -95, -470); c.closePath();
    fillStroke(c, col(ch.top.color), lw, OUTC);
    if (!sil) dots(c, ch.top.color2, -140, -460, 280, 260, 13);
  }

  // torso
  torsoPath(c, ch);
  const topCol = col(ch.top.color);
  fillStroke(c, topCol, lw, OUTC);
  if (!sil) torsoDetail(c, ch, back);

  // neck
  rr(c, -36, -690, 72, 70, 20); fillStroke(c, col(ch.skin), 0); c.fillStyle = col(shade(ch.skin, -0.18)); c.fillRect(-36, -680, 72, 26);

  const armsBefore = !['shock', 'think', 'wave', 'fistup'].includes(o.pose);
  const drawArmsNow = () => arms(c, ch, pose, o, col, OUTC, lw, ph, sil);
  if (armsBefore) drawArmsNow();
  c.save(); if (o._tilt) { c.translate(0, -680); c.rotate(o._tilt); c.translate(0, 680); }
  head(c, ch, o, col, OUTC, lw, t, back, sil);
  if (window.extraFront) extraFront(c, ch, o, col, OUTC, lw, t, back, sil);
  c.restore();
  if (!armsBefore) drawArmsNow();
  c.restore();
}

function dots(c, color, x, y, w, h, r) {
  c.save(); c.clip(); c.fillStyle = color;
  for (let i = 0; i < 18; i++) { ell(c, x + hash(i * 3.1) * w, y + hash(i * 7.7) * h, r, r); c.fill(); }
  c.restore();
}

function torsoPath(c, ch) {
  const sw = ch.female ? 100 : 118, hw = ch.female ? 92 : 98, top = -650, bot = ch.top.type === 'dress' ? -440 : -370;
  c.beginPath(); c.moveTo(-sw + 30, top); c.lineTo(sw - 30, top); c.quadraticCurveTo(sw, top, sw + 4, top + 40);
  c.quadraticCurveTo(hw + 14, (top + bot) / 2, hw, bot); c.quadraticCurveTo(0, bot + 22, -hw, bot);
  c.quadraticCurveTo(-hw - 14, (top + bot) / 2, -sw - 4, top + 40); c.quadraticCurveTo(-sw, top, -sw + 30, top); c.closePath();
}
function torsoDetail(c, ch, back) {
  c.save(); torsoPath(c, ch); c.clip();
  // side shading
  c.fillStyle = 'rgba(0,0,0,0.13)'; c.fillRect(40, -700, 120, 400);
  const tp = ch.top;
  if (tp.type === 'tank' && !back) { // neckline
    c.beginPath(); c.moveTo(-58, -652); c.quadraticCurveTo(0, -560, 58, -652); c.closePath(); c.fillStyle = ch.skin; c.fill(); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
  }
  if ((tp.type === 'tee' || tp.type === 'long') && !back) { c.beginPath(); c.moveTo(-44, -650); c.quadraticCurveTo(0, -610, 44, -650); c.lineWidth = 8; c.strokeStyle = OUT; c.stroke(); }
  if (tp.stripes) { c.fillStyle = tp.stripes; for (let y = -620; y < -360; y += 56) c.fillRect(-140, y, 280, 22); }
  if (tp.camo) { const cs = ['#4A552C', '#76804C', '#3B3A26']; for (let i = 0; i < 22; i++) { c.fillStyle = cs[i % 3]; ell(c, -120 + hash(i) * 240, -640 + hash(i + 9) * 280, 26 + hash(i + 3) * 18, 14 + hash(i + 5) * 10, hash(i) * 3); c.fill(); } }
  if (tp.type === 'jumpsuit') {
    if (!back) { c.beginPath(); c.moveTo(-50, -652); c.lineTo(0, -560); c.lineTo(50, -652); c.closePath(); c.fillStyle = '#F2F2F2'; c.fill(); c.lineWidth = 6; c.strokeStyle = OUT; c.stroke();
      c.beginPath(); c.moveTo(0, -560); c.lineTo(0, -380); c.lineWidth = 5; c.strokeStyle = 'rgba(0,0,0,0.35)'; c.stroke();
      rr(c, 30, -560, 52, 40, 6); c.fillStyle = '#F7F1E6'; c.fill(); c.font = '900 20px Poppins'; c.fillStyle = '#222'; c.textAlign = 'center'; c.fillText('0417', 56, -533); }
    else { c.font = '900 46px Poppins'; c.fillStyle = 'rgba(30,20,10,0.6)'; c.textAlign = 'center'; c.fillText('LDC', 0, -520); }
  }
  if (tp.type === 'suit' && !back) {
    c.beginPath(); c.moveTo(-40, -652); c.lineTo(0, -470); c.lineTo(40, -652); c.closePath(); c.fillStyle = tp.color2; c.fill();
    c.beginPath(); c.moveTo(-12, -640); c.lineTo(12, -640); c.lineTo(8, -500); c.lineTo(0, -480); c.lineTo(-8, -500); c.closePath(); c.fillStyle = '#7A1E22'; c.fill();
    c.beginPath(); c.moveTo(-60, -652); c.lineTo(0, -440); c.lineTo(60, -652); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
  }
  if (tp.badge && !back) { c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 12 : 26; c.lineTo(-55 + Math.cos(a) * r, -580 + Math.sin(a) * r); } c.closePath(); c.fillStyle = '#E9C84A'; c.fill(); }
  if (ch.tags && !back) { c.beginPath(); c.moveTo(-40, -650); c.lineTo(0, -560); c.lineTo(40, -650); c.lineWidth = 4; c.strokeStyle = '#BFC5C9'; c.stroke(); rr(c, -14, -572, 28, 40, 8); c.fillStyle = '#D5DADD'; c.fill(); }
  if (ch.necklace && !back) { c.beginPath(); c.arc(0, -660, 52, 0.25 * Math.PI, 0.75 * Math.PI); c.lineWidth = 5; c.strokeStyle = ch.necklace; c.stroke(); }
  // belt line
  if (tp.type !== 'dress' && tp.type !== 'jumpsuit') { c.fillStyle = 'rgba(0,0,0,0.18)'; c.fillRect(-140, -392, 280, 22); }
  if (window.torsoExtra) torsoExtra(c, ch, back);
  c.restore();
}

function arms(c, ch, pose, o, col, OUTC, lw, ph, sil) {
  const l1 = 150, l2 = 145, aw = ch.female ? 60 : 70;
  const sleeve = ch.top.type === 'tee' ? 0.5 : ch.top.type === 'long' || ch.top.type === 'suit' ? 1.0 : ch.top.type === 'jumpsuit' ? 0.55 : ch.top.type === 'dress' ? 0.3 : 0;
  for (const side of ['L', 'R']) {
    const sg = side === 'R' ? 1 : -1;
    let [tx, ty, b] = pose[side];
    if ((o.walk || o.stepping) && (o.pose || 'stand') === 'stand') tx += Math.sin(ph) * 50 * sg * (side === 'R' ? 1 : -1);
    const sx = sg * (ch.female ? 100 : 114), sy = -625;
    if (ch.oneArm && side === 'L') { capsule(c, sx, sy, sx - 30, sy + 110, aw + 14); fillStroke(c, col(ch.top.color), lw, OUTC); continue; }
    const { ex, ey, hx, hy } = ik(sx, sy, tx, ty, l1, l2, b * -sg);
    const skin = col(ch.skin);
    capsule(c, sx, sy, ex, ey, aw); fillStroke(c, sleeve > 0.99 ? col(ch.top.color) : skin, lw, OUTC);
    capsule(c, ex, ey, hx, hy, aw - 4); fillStroke(c, sleeve > 0.99 ? col(ch.top.color) : skin, lw, OUTC);
    if (sleeve > 0 && sleeve < 0.99) { const mx = lerp(sx, ex, sleeve), my = lerp(sy, ey, sleeve); capsule(c, sx, sy, mx, my, aw + 12); fillStroke(c, col(ch.top.color), lw, OUTC); }
    // hand
    if (o.gloves) { ell(c, hx, hy, 50, 46); fillStroke(c, '#D62828', lw, OUTC); ell(c, hx - 12, hy - 14, 14, 10); c.fillStyle = 'rgba(255,255,255,0.4)'; c.fill(); }
    else { ell(c, hx, hy, 34, 34); fillStroke(c, skin, lw, OUTC); }
  }
  if (o.pose === 'cross' && !sil) { rr(c, -112, -580, 224, 66, 32); fillStroke(c, sleeve > 0.99 ? col(ch.top.color) : col(ch.skin), lw, OUTC); }
}

function backHair(c, hc, col, OUTC, lw, t) {
  if (hc.style === 'long') {
    c.beginPath(); c.moveTo(-182, -880); c.bezierCurveTo(-215, -720, -215, -640, -175, -560); c.quadraticCurveTo(0, -520, 175, -560);
    c.bezierCurveTo(215, -640, 215, -720, 182, -880); c.closePath(); fillStroke(c, col(hc.color), lw, OUTC);
  }
  if (hc.style === 'pony') {
    const sw = Math.sin(t * 3) * 12;
    c.beginPath(); c.moveTo(120, -980); c.bezierCurveTo(260 + sw, -960, 270 + sw, -760, 210 + sw, -700); c.bezierCurveTo(230 + sw, -820, 180, -900, 100, -930); c.closePath(); fillStroke(c, col(hc.color), lw, OUTC);
  }
}

function headPath(c, ch) {
  const f = ch.jaw === 'f';
  c.beginPath(); c.moveTo(-172, -860);
  c.bezierCurveTo(-176, -1062, 176, -1062, 172, -860);
  if (f) { c.bezierCurveTo(172, -760, 120, -680, 30, -652); c.quadraticCurveTo(0, -644, -30, -652); c.bezierCurveTo(-120, -680, -172, -760, -172, -860); }
  else { c.bezierCurveTo(174, -750, 150, -682, 60, -656); c.quadraticCurveTo(0, -642, -60, -656); c.bezierCurveTo(-150, -682, -174, -750, -172, -860); }
  c.closePath();
}

function head(c, ch, o, col, OUTC, lw, t, back, sil) {
  const hc = ch.hair || {};
  // ears
  for (const sg of [-1, 1]) { ell(c, sg * 170, -830, 26, 38); fillStroke(c, col(ch.skin), lw, OUTC); }
  headPath(c, ch); fillStroke(c, col(ch.skin), lw, OUTC);
  if (!sil) { c.save(); headPath(c, ch); c.clip(); c.fillStyle = rgrad(c, 190, -820, 40, 230, [[0, 'rgba(90,40,20,0.22)'], [1, 'rgba(90,40,20,0)']]); c.fillRect(-200, -1100, 400, 500); ell(c, 0, -640, 200, 40); c.fillStyle = 'rgba(90,40,20,0.12)'; c.fill(); c.restore(); }
  if (ch.mask) { // balaclava
    headPath(c, ch); fillStroke(c, '#1C1C22', lw, OUTC);
    for (const sg of [-1, 1]) { ell(c, sg * 170, -830, 26, 38); fillStroke(c, '#1C1C22', lw, OUTC); }
    rr(c, -130, -885, 260, 100, 50); c.fillStyle = col(ch.skin); c.fill();
  }
  if (back) { hairBack(c, ch, col, OUTC, lw); return; }
  if (!sil) face(c, ch, o, t);
  else if (o.eyes) { for (const sg of [-1, 1]) { ell(c, sg * 62, -835, 24, 14); c.fillStyle = o.eyes; c.shadowColor = o.eyes; c.shadowBlur = 20; c.fill(); c.shadowBlur = 0; } }
  if (!ch.mask) hairFront(c, ch, col, OUTC, lw, t);
  if (ch.earrings && !sil) for (const sg of [-1, 1]) { c.beginPath(); c.arc(sg * 172, -778, 20, 0, Math.PI * 2); c.lineWidth = 6; c.strokeStyle = ch.earrings; c.stroke(); }
  if (ch.sun && !sil) { // sunglasses
    c.beginPath(); rr(c, -130, -870, 110, 62, 22); fillStroke(c, '#101014', 6, OUTC); rr(c, 20, -870, 110, 62, 22); fillStroke(c, '#101014', 6, OUTC);
    c.beginPath(); c.moveTo(-20, -850); c.lineTo(20, -850); c.lineWidth = 8; c.strokeStyle = '#101014'; c.stroke();
    c.beginPath(); c.moveTo(-110, -858); c.lineTo(-80, -825); c.lineWidth = 6; c.strokeStyle = 'rgba(255,255,255,0.35)'; c.stroke();
  }
}

function hairBack(c, ch, col, OUTC, lw) {
  const hc = ch.hair;
  c.save(); headPath(c, ch); c.clip();
  const hcol = col(hc.color);
  if (hc.style === 'bald' || ch.mask) { c.restore(); return; }
  if (window.ANIME_HAIR && ANIME_HAIR.has(hc.style)) { c.restore(); hairExtraFront(c, ch, col, OUTC, lw, 0); return; }
  c.fillStyle = hcol; const bottom = hc.style === 'long' || hc.style === 'bun' || hc.style === 'pony' ? -640 : hc.style === 'buzz' ? -760 : -730;
  c.fillRect(-200, -1100, 400, bottom + 1100);
  c.restore();
  if (hc.style === 'long') { c.beginPath(); c.moveTo(-160, -760); c.bezierCurveTo(-190, -620, -150, -500, 0, -470); c.bezierCurveTo(150, -500, 190, -620, 160, -760); c.closePath(); fillStroke(c, hcol, lw, OUTC); }
  if (hc.style === 'bun') { ell(c, 0, -1040, 72, 62); fillStroke(c, hcol, lw, OUTC); }
  if (hc.style === 'pony') { c.beginPath(); c.moveTo(-40, -760); c.bezierCurveTo(-60, -620, 60, -620, 40, -760); c.closePath(); fillStroke(c, hcol, lw, OUTC); }
  if (hc.cap) { capShape(c, hc.cap, OUTC, lw, true); }
}

function capShape(c, color, OUTC, lw, back) {
  c.beginPath(); c.moveTo(-182, -900); c.bezierCurveTo(-180, -1090, 180, -1090, 182, -900); c.closePath(); fillStroke(c, color, lw, OUTC);
  if (!back) { c.beginPath(); c.moveTo(-190, -905); c.quadraticCurveTo(0, -950, 190, -905); c.quadraticCurveTo(200, -870, 170, -862); c.quadraticCurveTo(0, -900, -170, -862); c.quadraticCurveTo(-200, -870, -190, -905); c.closePath(); fillStroke(c, shade(color, -0.25), lw, OUTC); }
}

function hairFront(c, ch, col, OUTC, lw, t) {
  if (window.hairExtraFront && hairExtraFront(c, ch, col, OUTC, lw, t)) return;
  const hc = ch.hair, hcol = col(hc.color);
  if (hc.style === 'long' || hc.style === 'pony') {
    c.beginPath(); c.moveTo(-182, -800);
    c.bezierCurveTo(-205, -1090, 205, -1100, 182, -800);
    c.lineTo(166, -850); c.bezierCurveTo(150, -950, 60, -985, 0, -960);
    c.bezierCurveTo(-70, -940, -140, -905, -160, -830); c.closePath();
    fillStroke(c, hcol, lw, OUTC);
    c.beginPath(); c.moveTo(-90, -1000); c.quadraticCurveTo(-20, -1020, 40, -995); c.lineWidth = 10; c.strokeStyle = rgba('#FFFFFF', 0.18); c.stroke();
    c.beginPath(); c.moveTo(20, -960); c.quadraticCurveTo(-60, -930, -120, -870); c.lineWidth = 6; c.strokeStyle = rgba('#000000', 0.35); c.stroke();
    if (hc.style === 'pony') { ell(c, 118, -975, 26, 22); fillStroke(c, '#F2C94C', 6, OUTC); }
  } else if (hc.style === 'short') {
    c.beginPath(); c.moveTo(-176, -850);
    c.bezierCurveTo(-200, -1000, -150, -1070, -60, -1078); c.quadraticCurveTo(-30, -1100, 10, -1080); c.quadraticCurveTo(60, -1100, 90, -1068);
    c.bezierCurveTo(170, -1050, 200, -980, 176, -850);
    c.lineTo(160, -900); c.quadraticCurveTo(130, -960, 60, -955); c.quadraticCurveTo(0, -985, -60, -958); c.quadraticCurveTo(-140, -955, -160, -900); c.closePath();
    fillStroke(c, hcol, lw, OUTC);
    c.beginPath(); c.moveTo(-40, -1050); c.quadraticCurveTo(10, -1065, 60, -1040); c.lineWidth = 9; c.strokeStyle = rgba('#FFFFFF', 0.16); c.stroke();
  } else if (hc.style === 'buzz') {
    c.beginPath(); c.moveTo(-174, -880); c.bezierCurveTo(-180, -1060, 180, -1060, 174, -880); c.lineTo(160, -910); c.quadraticCurveTo(0, -985, -160, -910); c.closePath();
    fillStroke(c, hcol, lw, OUTC);
  } else if (hc.style === 'bun') {
    ell(c, 0, -1040, 72, 62); fillStroke(c, hcol, lw, OUTC);
    c.beginPath(); c.moveTo(-178, -840); c.bezierCurveTo(-200, -1070, 200, -1070, 178, -840); c.lineTo(160, -880); c.bezierCurveTo(120, -960, -120, -960, -160, -880); c.closePath();
    fillStroke(c, hcol, lw, OUTC);
    if (hc.grey) { c.beginPath(); c.moveTo(-60, -1005); c.quadraticCurveTo(-120, -980, -150, -900); c.lineWidth = 16; c.strokeStyle = hc.grey; c.stroke(); }
  } else if (hc.style === 'slick') {
    c.beginPath(); c.moveTo(-176, -870); c.bezierCurveTo(-190, -1070, 190, -1080, 176, -870); c.lineTo(160, -905); c.bezierCurveTo(100, -975, -100, -985, -160, -905); c.closePath();
    fillStroke(c, hcol, lw, OUTC);
    c.beginPath(); c.moveTo(-100, -1010); c.quadraticCurveTo(0, -1040, 110, -1000); c.lineWidth = 8; c.strokeStyle = rgba('#FFFFFF', 0.25); c.stroke();
  } else if (hc.style === 'cap' || hc.style === 'cop') {
    c.beginPath(); c.moveTo(-174, -880); c.bezierCurveTo(-180, -1000, 180, -1000, 174, -880); c.lineTo(160, -900); c.quadraticCurveTo(0, -950, -160, -900); c.closePath(); fillStroke(c, hcol, lw, OUTC);
    capShape(c, hc.cap, OUTC, lw, false);
    if (hc.style === 'cop') { c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 10 : 22; c.lineTo(Math.cos(a) * r, -985 + Math.sin(a) * r); } c.closePath(); c.fillStyle = '#E9C84A'; c.fill(); }
  }
}

const EXPR = {
  // brows: [innerY, outerY] offsets (negative = up), lid: 'none'|'sad'|'angry'|'half', mouth
  neutral: { brow: [0, 0], lid: 'none', mouth: 'line' },
  happy: { brow: [-10, -4], lid: 'none', mouth: 'smile', blush: true },
  joy: { brow: [-14, -6], lid: 'closed', mouth: 'grin', blush: true },
  sad: { brow: [-26, 10], lid: 'sad', mouth: 'frown' },
  cry: { brow: [-28, 12], lid: 'sad', mouth: 'wail', tears: true },
  angry: { brow: [26, -18], lid: 'angry', mouth: 'shout', vein: true },
  rage: { brow: [30, -22], lid: 'angry', mouth: 'teeth', vein: true },
  shock: { brow: [-40, -30], lid: 'wide', mouth: 'o', sweat: true },
  smirk: { brow: [-4, -16], lid: 'half', mouth: 'smirk' },
  determined: { brow: [18, -10], lid: 'angry', mouth: 'tight' },
  worried: { brow: [-22, 6], lid: 'none', mouth: 'wave', sweat: true },
  cold: { brow: [10, -4], lid: 'half', mouth: 'tight' },
  love: { brow: [-12, -4], lid: 'closed', mouth: 'smile', blush: true },
  think: { brow: [-18, 8], lid: 'half', mouth: 'side' },
};

function face(c, ch, o, t) {
  const e = EXPR[o.expr || 'neutral'] || EXPR.neutral;
  const lx = (o.look || 0) * 26, ly = o.lookY || 0;
  const blink = e.lid !== 'closed' && !o.noBlink && ((t + (o.seed || 0) * 0.7) % 3.4) < 0.12;
  const ex = 64, ey = -835;
  for (const sg of [-1, 1]) {
    const x = sg * ex + lx;
    if (e.lid === 'closed' || blink) {
      c.beginPath(); if (e.lid === 'closed') c.arc(x, ey + 10, 30, Math.PI * 1.15, Math.PI * 1.85); else { c.moveTo(x - 32, ey + 4); c.quadraticCurveTo(x, ey + 14, x + 32, ey + 4); }
      c.lineWidth = 10; c.strokeStyle = OUT; c.stroke(); continue;
    }
    const rx = e.lid === 'wide' ? 44 : 38, ry = e.lid === 'wide' ? 52 : 45;
    ell(c, x, ey, rx, ry); fillStroke(c, '#FFFFFF', 7);
    c.save(); ell(c, x, ey, rx, ry); c.clip();
    const ir = e.lid === 'wide' ? 19 : 26;
    const ix = x + lx * 0.5, iy = ey + 4 + ly;
    ell(c, ix, iy, ir, ir + 2); c.fillStyle = ch.eye || '#4A2A18'; c.fill();
    ell(c, ix, iy, ir * 0.5, ir * 0.5); c.fillStyle = '#100806'; c.fill();
    ell(c, ix - ir * 0.35, iy - ir * 0.4, ir * 0.28, ir * 0.28); c.fillStyle = '#FFFFFF'; c.fill();
    // lids
    c.fillStyle = ch.skin;
    if (e.lid === 'sad') { poly(c, [[x - 60, ey - 60], [x + 60, ey - 60], [x + 60, ey - 60 + (sg > 0 ? 50 : 22)], [x - 60, ey - 60 + (sg > 0 ? 22 : 50)]]); c.fill(); }
    if (e.lid === 'angry') { poly(c, [[x - 60, ey - 60], [x + 60, ey - 60], [x + 60, ey - 60 + (sg > 0 ? 34 : 58)], [x - 60, ey - 60 + (sg > 0 ? 58 : 34)]]); c.fill(); }
    if (e.lid === 'half') { c.fillRect(x - 60, ey - 60, 120, 40); }
    c.restore();
    ell(c, x, ey, rx, ry); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
    if (ch.female) { // lashes
      c.beginPath(); c.moveTo(x + sg * (rx - 6), ey - ry * 0.55); c.lineTo(x + sg * (rx + 14), ey - ry * 0.8); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
      c.beginPath(); c.arc(x, ey, rx + 1, Math.PI * 1.1, Math.PI * 1.9); c.lineWidth = 10; c.stroke();
    }
  }
  // brows
  for (const sg of [-1, 1]) {
    const x = sg * ex + lx; const [iy, oy] = e.brow;
    c.beginPath(); c.moveTo(x - sg * 34, -905 + iy); c.quadraticCurveTo(x, -925 + (iy + oy) / 2 - 6, x + sg * 40, -900 + oy);
    c.lineWidth = ch.female ? 13 : 19; c.strokeStyle = ch.brows || OUT; c.lineCap = 'round'; c.stroke();
  }
  if (ch.mask || ch.faceCover) return;
  if (window.faceExtra) faceExtra(c, ch, o, t);
  // nose
  if (!ch.noNose) {
  c.beginPath(); c.moveTo(lx * 1.2 - 4, -800); c.quadraticCurveTo(lx * 1.2 + 16, -770, lx * 1.2 - 8, -760); c.lineWidth = 6; c.strokeStyle = rgba(OUT, 0.75); c.stroke(); }
  if (ch.old) { for (const sg of [-1, 1]) { c.beginPath(); c.arc(sg * 64 + lx, -835, 58, sg > 0 ? -0.1 : Math.PI - 0.5, sg > 0 ? 0.5 : Math.PI + 0.1); c.lineWidth = 4; c.strokeStyle = rgba(OUT, 0.35); c.stroke(); } }
  // beard / stubble
  if (ch.beard) { c.save(); headPath(c, ch); c.clip(); c.beginPath(); c.moveTo(-175, -800); c.quadraticCurveTo(-150, -700, -60, -656); c.quadraticCurveTo(0, -640, 60, -656); c.quadraticCurveTo(150, -700, 175, -800); c.lineTo(175, -760); c.quadraticCurveTo(120, -790, 60, -770); c.quadraticCurveTo(0, -790, -60, -770); c.quadraticCurveTo(-120, -790, -175, -760); c.closePath(); c.fillStyle = rgba(ch.beard, 0.42); c.fill(); c.restore(); }
  if (ch.mustache) { c.beginPath(); c.moveTo(-62 + lx, -735); c.quadraticCurveTo(lx, -775, 62 + lx, -735); c.quadraticCurveTo(lx, -752, -62 + lx, -735); c.closePath(); fillStroke(c, ch.mustache, 4); }
  // mouth
  mouth(c, ch, e.mouth, lx, t);
  if (e.blush) for (const sg of [-1, 1]) { ell(c, sg * 108 + lx, -765, 30, 16); c.fillStyle = 'rgba(230,90,90,0.28)'; c.fill(); }
  if (e.tears) for (const sg of [-1, 1]) { const x = sg * 64 + lx; c.beginPath(); c.moveTo(x - 10, -800); c.quadraticCurveTo(x - 18 + sg * 6, -740, x - 6, -690); c.lineTo(x + 12, -690); c.quadraticCurveTo(x + 2 + sg * 6, -740, x + 10, -800); c.closePath(); c.fillStyle = 'rgba(120,190,255,0.85)'; c.fill(); }
  if (e.sweat) { c.beginPath(); c.moveTo(150, -980); c.quadraticCurveTo(178, -935, 165, -925); c.quadraticCurveTo(140, -930, 150, -980); c.closePath(); fillStroke(c, '#9FD4FF', 5); }
  if (e.vein) { c.save(); c.translate(120, -1010); c.rotate(0.3); c.strokeStyle = '#E02B2B'; c.lineWidth = 10; for (const [a, b, cc, d] of [[-24, -8, -8, -24], [8, -24, 24, -8], [24, 8, 8, 24], [-8, 24, -24, 8]]) { c.beginPath(); c.moveTo(a, b); c.quadraticCurveTo(0, 0, cc, d); c.stroke(); } c.restore(); }
}

function mouth(c, ch, m, lx, t) {
  const x = lx, y = -722; c.lineCap = 'round';
  const dark = '#5C1414';
  if (m === 'line') { c.beginPath(); c.moveTo(x - 30, y); c.quadraticCurveTo(x, y + 8, x + 30, y); c.lineWidth = 8; c.strokeStyle = OUT; c.stroke(); }
  else if (m === 'smile') { c.beginPath(); c.moveTo(x - 46, y - 8); c.quadraticCurveTo(x, y + 40, x + 46, y - 8); c.lineWidth = 9; c.strokeStyle = OUT; c.stroke(); }
  else if (m === 'grin' || m === 'shout' || m === 'teeth' || m === 'wail') {
    c.beginPath();
    if (m === 'grin') { c.moveTo(x - 58, y - 14); c.quadraticCurveTo(x, y - 4, x + 58, y - 14); c.quadraticCurveTo(x + 40, y + 60, x, y + 58); c.quadraticCurveTo(x - 40, y + 60, x - 58, y - 14); }
    else if (m === 'shout') { c.moveTo(x - 46, y - 10); c.quadraticCurveTo(x, y - 30, x + 46, y - 10); c.quadraticCurveTo(x + 40, y + 62, x, y + 64); c.quadraticCurveTo(x - 40, y + 62, x - 46, y - 10); }
    else if (m === 'wail') { c.moveTo(x - 40, y + 14); c.quadraticCurveTo(x, y - 28, x + 40, y + 14); c.quadraticCurveTo(x + 30, y + 46, x, y + 44); c.quadraticCurveTo(x - 30, y + 46, x - 40, y + 14); }
    else { rr(c, x - 56, y - 16, 112, 48, 20); }
    c.closePath(); fillStroke(c, dark, 8);
    c.save(); c.clip();
    c.fillStyle = '#FFFFFF'; c.fillRect(x - 70, y - 40, 140, m === 'teeth' ? 80 : 40);
    if (m === 'teeth') { c.strokeStyle = 'rgba(0,0,0,0.3)'; c.lineWidth = 3; c.beginPath(); c.moveTo(x - 60, y + 8); c.lineTo(x + 60, y + 8); for (let k = -40; k <= 40; k += 20) { c.moveTo(x + k, y - 16); c.lineTo(x + k, y + 32); } c.stroke(); }
    else { ell(c, x, y + 58, 34, 22); c.fillStyle = '#D9545F'; c.fill(); }
    c.restore();
  }
  else if (m === 'frown') { c.beginPath(); c.moveTo(x - 36, y + 14); c.quadraticCurveTo(x, y - 18, x + 36, y + 14); c.lineWidth = 9; c.strokeStyle = OUT; c.stroke(); }
  else if (m === 'o') { ell(c, x, y + 10, 26, 36); fillStroke(c, dark, 8); }
  else if (m === 'smirk') { c.beginPath(); c.moveTo(x - 34, y + 4); c.quadraticCurveTo(x + 10, y + 16, x + 44, y - 16); c.lineWidth = 9; c.strokeStyle = OUT; c.stroke(); }
  else if (m === 'tight') { c.beginPath(); c.moveTo(x - 34, y + 6); c.lineTo(x + 34, y + 2); c.lineWidth = 9; c.strokeStyle = OUT; c.stroke(); }
  else if (m === 'wave') { c.beginPath(); c.moveTo(x - 36, y + 4); c.quadraticCurveTo(x - 18, y - 10, x, y + 4); c.quadraticCurveTo(x + 18, y + 18, x + 36, y + 4); c.lineWidth = 8; c.strokeStyle = OUT; c.stroke(); }
  else if (m === 'side') { c.beginPath(); c.moveTo(x - 10, y + 6); c.quadraticCurveTo(x + 20, y + 10, x + 40, y - 4); c.lineWidth = 8; c.strokeStyle = OUT; c.stroke(); }
  if (ch.lips && ['line', 'smile', 'smirk', 'tight', 'frown', 'side'].includes(m)) { c.lineWidth = 3; c.strokeStyle = rgba(ch.lips, 0.0); }
}

Object.assign(window, { CAST, drawPerson, resolveChar });
