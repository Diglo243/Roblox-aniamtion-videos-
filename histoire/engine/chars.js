// 2D cartoon characters: big expressive heads, simple bodies, articulated arms/legs, period outfits.
// Local frame: feet at (0,0), y up is negative. Unit scale: ~560 px tall.
'use strict';

const SKIN = { light: '#f3cfa8', fair: '#f6d9bd', tan: '#e0a97a', olive: '#d5a275', brown: '#b07a4f', pale: '#efd6c2', dark: '#8a5a3a', deep: '#6e4529' };

// ---------- poses ----------
// arm angles measured from "hanging down", positive = outward (away from body); forearm angle = a + b.
function pose(action, t, o = {}) {
  const P = { la: 0.12, lb: 0.08, ra: 0.12, rb: 0.08, legL: 0, legR: 0, bob: 0, lean: 0, armsFront: false, bodyY: 0, kneel: 0, fall: 0, shake: 0, tilt: 0 };
  const breathe = Math.sin(t * 2.4 + (o.seed || 0)) * 3;
  P.bob = breathe;
  P.la += Math.sin(t * 1.7 + 1 + (o.seed || 0)) * 0.03; P.ra += Math.sin(t * 1.9 + (o.seed || 0)) * 0.03;
  P.tilt = Math.sin(t * 0.9 + (o.seed || 0) * 3) * 0.025;
  const sw = (f, amp) => Math.sin(t * f) * amp;
  switch (action) {
    case 'walk': case 'march': {
      const f = action === 'march' ? 9 : 8.5, a = action === 'march' ? 0.42 : 0.34;
      P.legL = sw(f, a); P.legR = -P.legL; P.bob = -Math.abs(Math.sin(t * f)) * 10;
      P.la = 0.12 + sw(f, action === 'march' ? 0.05 : 0.35); P.ra = 0.12 - sw(f, action === 'march' ? 0.05 : 0.35);
      P.lb = 0.15; P.rb = 0.15; P.tilt = sw(f, 0.03); break;
    }
    case 'run': {
      const f = 13; P.legL = sw(f, 0.6); P.legR = -P.legL; P.bob = -Math.abs(Math.sin(t * f)) * 18;
      P.la = 0.5 + sw(f, 0.6); P.ra = 0.5 - sw(f, 0.6); P.lb = 1.2; P.rb = 1.2; P.lean = 0.12; break;
    }
    case 'talk': { // gesturing while speaking
      P.ra = 0.55 + Math.max(0, Math.sin(t * 3.1)) * 0.5; P.rb = 1.2 + Math.sin(t * 4.3) * 0.25; P.la = 0.18 + sw(2.1, 0.06); break;
    }
    case 'point': { const k = prog(t, 0, 0.25, 'out3'); P.ra = lerp(0.12, 1.55, k); P.rb = lerp(0.08, -0.05, k); P.point = 'r'; P.lean = 0.03 * k; break; }
    case 'point_up': { const k = prog(t, 0, 0.25, 'out3'); P.ra = lerp(0.12, 2.65, k); P.rb = 0.05; P.point = 'r'; break; }
    case 'wave': { P.ra = 2.4; P.rb = 0.6 + Math.sin(t * 10) * 0.45; break; }
    case 'fist': { P.ra = 2.5 + sw(6, 0.12); P.rb = 0.5; P.fist = true; break; }
    case 'cheer': case 'arms_up': { P.la = 2.55 + sw(7, 0.15); P.ra = 2.55 - sw(7, 0.15); P.lb = 0.3; P.rb = 0.3; P.bob = -Math.abs(Math.sin(t * 7)) * 16; break; }
    case 'panic': { P.la = 2.3 + sw(14, 0.25); P.ra = 2.3 - sw(14, 0.25); P.lb = 0.5; P.rb = 0.5; P.shake = 4; break; }
    case 'hands_head': { P.la = 2.7; P.ra = 2.7; P.lb = -0.15; P.rb = -0.15; P.armsFront = true; P.shake = 2.5; break; }
    case 'cower': { P.la = 2.2; P.ra = 2.2; P.lb = 1.5; P.rb = 1.5; P.armsFront = true; P.bodyY = 30; P.shake = 3; break; }
    case 'cry': { P.la = 2.45; P.ra = 2.45; P.lb = 1.75; P.rb = 1.75; P.armsFront = true; P.shake = 1.5; P.bob += sw(9, 3); break; }
    case 'shrug': { P.la = 0.9; P.ra = 0.9; P.lb = -1.3; P.rb = -1.3; P.bob += Math.max(0, Math.sin(t * 2.5)) * -8; break; }
    case 'hold': { P.la = 0.75; P.ra = 0.75; P.lb = 1.6; P.rb = 1.6; P.armsFront = true; break; }
    case 'hold_up': { P.la = 1.25; P.ra = 1.25; P.lb = 1.45; P.rb = 1.45; P.armsFront = true; break; }
    case 'write': { P.ra = 0.65 + sw(11, 0.06); P.rb = 1.65 + sw(17, 0.1); P.la = 0.55; P.lb = 1.6; P.armsFront = true; P.lean = 0.04; break; }
    case 'read': { P.la = 0.7; P.ra = 0.7; P.lb = 1.85; P.rb = 1.85; P.armsFront = true; break; }
    case 'salute': { P.ra = 2.2; P.rb = 1.9; P.armsFront = true; break; }
    case 'knock': { P.ra = 1.3; P.rb = 1.0 + Math.max(0, Math.sin(t * 12)) * 0.6; P.fist = true; break; }
    case 'pick': { const c = (Math.sin(t * 3) + 1) / 2; P.lean = 0.25 * c; P.ra = 0.35 + 0.35 * c; P.rb = 0.2; P.bodyY = 30 * c; P.la = 0.2; break; }
    case 'carry': { P.la = 2.85; P.ra = 2.85; P.lb = 0.35; P.rb = 0.35; P.bob += sw(8, 4); break; }
    case 'applaud': { const c = Math.abs(Math.sin(t * 9)); P.la = 0.9; P.ra = 0.9; P.lb = 1.45 + c * 0.3; P.rb = 1.45 + c * 0.3; P.armsFront = true; break; }
    case 'mourn': { P.la = 0.25; P.ra = 2.3; P.rb = 1.9; P.armsFront = true; P.lean = 0.06; break; }
    case 'tremble': { P.la = 0.35; P.ra = 0.35; P.lb = 0.9; P.rb = 0.9; P.shake = 3.5; break; }
    case 'think': { P.ra = 1.9; P.rb = 2.05; P.armsFront = true; P.tilt = 0.06; break; }
    case 'sleep': { P.lean = 0; P.tilt = 0.12; P.bob = Math.sin(t * 1.2) * 4; break; }
    case 'sit': { P.kneel = 1; P.la = 0.45; P.lb = 1.3; P.ra = 0.45; P.rb = 1.3; P.armsFront = true; break; }
    case 'kneel': { P.kneel = 1; P.la = 0.2; P.ra = 0.2; break; }
    case 'fall': { P.fall = prog(t, 0, 0.7, 'in'); P.la = 1.2 * P.fall; P.ra = 0.8 * P.fall; break; }
    case 'lie': { P.fall = 1; P.la = 1.2; P.ra = 0.8; P.bob = 0; break; }
    case 'hand_up': { P.ra = 2.55; P.rb = 0.15; break; }
    case 'stop': { P.ra = 1.45; P.rb = 1.1; P.armsFront = true; break; }
    case 'drink': { P.ra = 1.7; P.rb = 2.2; P.armsFront = true; break; }
    case 'phone': { P.ra = 2.45; P.rb = 2.15; P.armsFront = true; break; }
    case 'pipe': { P.ra = 1.6; P.rb = 2.35; P.armsFront = true; P.pipe = true; break; }
    default: break;
  }
  if (o.armR) { P.ra = o.armR[0]; P.rb = o.armR[1]; }
  if (o.armL) { P.la = o.armL[0]; P.lb = o.armL[1]; }
  return P;
}

// ---------- faces ----------
const EXPR = {
  // brow: [inner y offset, outer y offset] (negative = up), lid: 0..1 top lid, pupil scale, mouth
  neutral: { brow: [0, 0], lid: 0, pup: 1, mouth: 'line' },
  happy: { brow: [-8, -4], lid: 0, pup: 1, mouth: 'smile' },
  joy: { brow: [-12, -8], lid: 0, pup: 1, mouth: 'open_smile', eyes: 'arc' },
  sad: { brow: [-14, 6], lid: 0.15, pup: 1, mouth: 'frown' },
  angry: { brow: [14, -8], lid: 0.2, pup: 0.9, mouth: 'grit' },
  scared: { brow: [-16, -2], lid: 0, pup: 0.6, mouth: 'wavy', sweat: true },
  shocked: { brow: [-20, -16], lid: 0, pup: 0.55, mouth: 'O' },
  evil: { brow: [16, -10], lid: 0.35, pup: 1, mouth: 'grin' },
  smug: { brow: [2, -2], lid: 0.45, pup: 1, mouth: 'smirk' },
  bored: { brow: [4, 4], lid: 0.5, pup: 1, mouth: 'line' },
  stern: { brow: [10, -2], lid: 0.3, pup: 1, mouth: 'flat' },
  cry: { brow: [-16, 6], lid: 0.2, pup: 1, mouth: 'cry', tears: true },
  worried: { brow: [-12, 2], lid: 0.05, pup: 0.85, mouth: 'wavy' },
  sleep: { brow: [2, 2], lid: 1, pup: 1, mouth: 'line', eyes: 'closed' },
  dead: { brow: [0, 0], lid: 1, pup: 1, mouth: 'line', eyes: 'closed' },
};

function drawFace(ctx, L, st, P) {
  const E = EXPR[st.face] || EXPR.neutral;
  const tx = (st.turn || 0) * 34, ty = (st.lookY || 0) * 4;
  const hy = -430;
  const ex = 46, ey = hy - 4 + ty, er = L.kid ? 33 : 30;
  const lookX = (st.lookX !== undefined ? st.lookX : (st.turn || 0)) * 9, lookY = (st.lookY || 0) * 7;
  const blink = st.blink || 0; // 0..1
  const lid = Math.max(E.lid, blink);
  for (const s of [-1, 1]) {
    const cx = s * ex + tx, cy = ey;
    if (E.eyes === 'closed' || blink > 0.85) {
      ctx.beginPath(); ctx.moveTo(cx - er * 0.8, cy + 2); ctx.quadraticCurveTo(cx, cy + 14, cx + er * 0.8, cy + 2); fillStroke(ctx, null, 6);
      continue;
    }
    if (E.eyes === 'arc') {
      ctx.beginPath(); ctx.moveTo(cx - er * 0.8, cy + 8); ctx.quadraticCurveTo(cx, cy - 18, cx + er * 0.8, cy + 8); fillStroke(ctx, null, 7);
      continue;
    }
    circle(ctx, cx, cy, er, '#ffffff', 6);
    const pr = (L.kid ? 15 : 13.5) * E.pup;
    if (st.redEyes) {
      circle(ctx, cx + lookX, cy + lookY, er * 0.72, '#e0262b', 0);
      circle(ctx, cx + lookX, cy + lookY, er * 0.38, '#ffffff', 0);
      circle(ctx, cx + lookX, cy + lookY, er * 0.2, '#2a0a0a', 0);
    } else {
      circle(ctx, cx + lookX, cy + lookY, pr, '#1d1817', 0);
      circle(ctx, cx + lookX + pr * 0.35, cy + lookY - pr * 0.4, pr * 0.32, '#ffffff', 0);
    }
    if (lid > 0.02) { // eyelid as skin-coloured cap from top
      ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, er - 1, 0, Math.PI * 2); ctx.clip();
      const ly = cy - er + lid * er * 2;
      ctx.fillStyle = L.skinC; ctx.fillRect(cx - er, cy - er - 2, er * 2, ly - (cy - er) + 2);
      ctx.beginPath(); ctx.moveTo(cx - er, ly); ctx.lineTo(cx + er, ly); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
      ctx.restore();
      circle(ctx, cx, cy, er, null, 6);
    }
    if (L.female && !st.photo) { // lashes
      ctx.beginPath(); ctx.moveTo(cx + s * er * 0.7, cy - er * 0.7); ctx.lineTo(cx + s * er * 1.05, cy - er * 0.95); fillStroke(ctx, null, 5);
    }
  }
  // brows
  if (!L.noBrows) {
    const bw = L.bushyBrows ? 11 : 8;
    for (const s of [-1, 1]) {
      const bx = s * ex + tx, by = ey - er - 16;
      const inner = E.brow[0], outer = E.brow[1];
      ctx.beginPath(); ctx.moveTo(bx - s * 4, by + inner); ctx.lineTo(bx + s * 26, by + outer);
      ctx.lineWidth = bw; ctx.lineCap = 'round'; ctx.strokeStyle = L.browC || INK; ctx.stroke();
      if (L.bushyBrows) { ctx.beginPath(); ctx.moveTo(bx - s * 14, by + inner + 2); ctx.lineTo(bx + s * 30, by + outer - 1); ctx.lineWidth = 7; ctx.stroke(); }
    }
  }
  // nose
  const nx = tx * 1.1, ny = hy + 30 + ty;
  ctx.beginPath(); ctx.moveTo(nx - 8, ny - 4); ctx.quadraticCurveTo(nx - 2, ny + 10, nx + 9, ny + 2); fillStroke(ctx, null, 5);
  // cheeks
  if (L.blush) { ellipse(ctx, -80 + tx, hy + 34, 16, 9, rgba('#e8806b', 0.35), 0); ellipse(ctx, 80 + tx, hy + 34, 16, 9, rgba('#e8806b', 0.35), 0); }
  // mouth
  const mx = tx * 1.05, my = hy + 64 + ty;
  const talk = st.talk || 0;
  if (talk > 0.05 && E.mouth !== 'grin') {
    const h = 6 + talk * 30, w = 20 + talk * 6;
    ctx.beginPath(); ctx.ellipse(mx, my + h * 0.25, w, h * 0.6, 0, 0, Math.PI * 2); fillStroke(ctx, '#7a2a2a', 5);
    ctx.save(); ctx.clip(); ellipse(ctx, mx, my + h * 0.7 + 4, w * 0.7, h * 0.35, '#d0605b', 0); ctx.restore();
  } else {
    switch (E.mouth) {
      case 'smile': ctx.beginPath(); ctx.moveTo(mx - 22, my - 4); ctx.quadraticCurveTo(mx, my + 16, mx + 22, my - 4); fillStroke(ctx, null, 6); break;
      case 'open_smile': ctx.beginPath(); ctx.moveTo(mx - 28, my - 8); ctx.quadraticCurveTo(mx, my + 36, mx + 28, my - 8); ctx.closePath(); fillStroke(ctx, '#7a2a2a', 6); break;
      case 'frown': ctx.beginPath(); ctx.moveTo(mx - 20, my + 8); ctx.quadraticCurveTo(mx, my - 8, mx + 20, my + 8); fillStroke(ctx, null, 6); break;
      case 'grit': rr(ctx, mx - 24, my - 8, 48, 18, 6); fillStroke(ctx, '#fff', 5); ctx.beginPath(); ctx.moveTo(mx - 22, my + 1); ctx.lineTo(mx + 22, my + 1); fillStroke(ctx, null, 3); break;
      case 'wavy': ctx.beginPath(); ctx.moveTo(mx - 20, my + 2); ctx.quadraticCurveTo(mx - 10, my - 8, mx, my + 2); ctx.quadraticCurveTo(mx + 10, my + 10, mx + 20, my); fillStroke(ctx, null, 5); break;
      case 'O': ellipse(ctx, mx, my + 6, 15, 20, '#7a2a2a', 6); break;
      case 'grin': {
        ctx.beginPath(); ctx.moveTo(mx - 42, my - 12); ctx.quadraticCurveTo(mx, my + 40, mx + 42, my - 12); ctx.quadraticCurveTo(mx, my + 2, mx - 42, my - 12); fillStroke(ctx, '#fff', 6);
        for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(mx + i * 14, my - 4 + Math.abs(i) * -2); ctx.lineTo(mx + i * 14, my + 14 - Math.abs(i) * 4); fillStroke(ctx, null, 3); }
        break;
      }
      case 'smirk': ctx.beginPath(); ctx.moveTo(mx - 18, my + 2); ctx.quadraticCurveTo(mx + 4, my + 6, mx + 22, my - 6); fillStroke(ctx, null, 6); break;
      case 'flat': ctx.beginPath(); ctx.moveTo(mx - 18, my + 2); ctx.lineTo(mx + 18, my + 2); fillStroke(ctx, null, 6); break;
      case 'cry': ctx.beginPath(); ctx.moveTo(mx - 24, my + 10); ctx.quadraticCurveTo(mx, my - 14, mx + 24, my + 10); ctx.closePath(); fillStroke(ctx, '#7a2a2a', 6); break;
      default: ctx.beginPath(); ctx.moveTo(mx - 16, my); ctx.quadraticCurveTo(mx, my + 7, mx + 16, my); fillStroke(ctx, null, 6);
    }
  }
  if (L.mustache === 'toothbrush') { rr(ctx, mx - 20, my - 30, 40, 22, 5); fillStroke(ctx, L.mustacheC || L.hairC, 4); }
  else if (L.mustache) { // big bushy moustache (drawn over the mouth line)
    const c = L.mustacheC || L.hairC;
    ctx.beginPath();
    ctx.moveTo(mx, my - 24);
    ctx.bezierCurveTo(mx + 26, my - 34, mx + 56, my - 20, mx + 62, my + 4);
    ctx.bezierCurveTo(mx + 44, my + 2, mx + 22, my - 2, mx, my - 6);
    ctx.bezierCurveTo(mx - 22, my - 2, mx - 44, my + 2, mx - 62, my + 4);
    ctx.bezierCurveTo(mx - 56, my - 20, mx - 26, my - 34, mx, my - 24);
    fillStroke(ctx, c, 5);
    ctx.strokeStyle = shade(c, 0.25); ctx.lineWidth = 3;
    for (let i = -3; i <= 3; i++) { if (!i) continue; ctx.beginPath(); ctx.moveTo(mx + i * 12, my - 20 + Math.abs(i) * 2); ctx.lineTo(mx + i * 15, my - 6 + Math.abs(i) * 2); ctx.stroke(); }
  }
  if (L.beard) {
    ctx.beginPath(); ctx.moveTo(mx - 70, hy + 30); ctx.quadraticCurveTo(mx - 60, hy + 140, mx, hy + 150); ctx.quadraticCurveTo(mx + 60, hy + 140, mx + 70, hy + 30);
    ctx.quadraticCurveTo(mx + 30, my + 30, mx, my + 26); ctx.quadraticCurveTo(mx - 30, my + 30, mx - 70, hy + 30); fillStroke(ctx, L.hairC, 5);
  }
  if (L.shades) { for (const s of [-1, 1]) { rr(ctx, s * ex + tx - er - 12, ey - er + 2, (er + 12) * 2, er * 1.7, 14); fillStroke(ctx, '#151515', 5); } ctx.beginPath(); ctx.moveTo(-ex + tx + er, ey); ctx.lineTo(ex + tx - er, ey); fillStroke(ctx, null, 6); ctx.save(); ctx.globalAlpha *= 0.35; for (const s of [-1, 1]) ellipse(ctx, s * ex + tx - 10, ey - 6, 10, 6, '#fff', 0); ctx.restore(); }
  if (L.glasses) {
    for (const s of [-1, 1]) circle(ctx, s * ex + tx, ey, er + 9, null, 5, L.glassesC || INK);
    ctx.beginPath(); ctx.moveTo(-ex + er + 9 + tx, ey); ctx.lineTo(ex - er - 9 + tx, ey); fillStroke(ctx, null, 5, L.glassesC || INK);
  }
  if (E.tears || st.tears) {
    const tt = (st.t || 0) * 1.6;
    for (const s of [-1, 1]) for (let k = 0; k < 2; k++) {
      const ph = (tt + k * 0.5 + (s > 0 ? 0.25 : 0)) % 1;
      ellipse(ctx, s * (ex + 6) + tx, ey + er + ph * 120, 7, 11, '#7cc6f2', 3, '#3a7fb0');
    }
  }
  if (E.sweat && !st.photo) {
    const ph = ((st.t || 0) * 0.8) % 1;
    ctx.save(); ctx.translate(112 + tx, hy - 60 + ph * 30); ctx.globalAlpha *= 1 - ph * 0.6;
    ctx.beginPath(); ctx.moveTo(0, -18); ctx.quadraticCurveTo(14, 4, 0, 10); ctx.quadraticCurveTo(-14, 4, 0, -18); fillStroke(ctx, '#9fd6f7', 4, '#3a7fb0'); ctx.restore();
  }
}

// ---------- hair & hats ----------
const HY = -430, HRX = 128, HRY = 118;
function hairBack(ctx, L) {
  const c = L.hairC;
  if (L.hair === 'bob') { ctx.beginPath(); ctx.ellipse(0, HY + 6, HRX + 18, HRY + 22, 0, Math.PI * 0.95, Math.PI * 2.05); ctx.lineTo(HRX + 14, HY + 70); ctx.lineTo(-HRX - 14, HY + 70); ctx.closePath(); fillStroke(ctx, c); }
  if (L.hair === 'long') { rr(ctx, -HRX - 16, HY - 70, (HRX + 16) * 2, 250, 90); fillStroke(ctx, c); }
  if (L.hair === 'bun') circle(ctx, 0, HY - HRY - 18, 42, c);
}
function hairFront(ctx, L) {
  const c = L.hairC;
  const cap = (top, a0, fringe) => {
    ctx.beginPath(); ctx.ellipse(0, HY - 6, HRX + 6, HRY + top, 0, Math.PI + a0, Math.PI * 2 - a0);
    for (const [x, y] of fringe) ctx.lineTo(x, y);
    ctx.closePath(); fillStroke(ctx, c);
  };
  switch (L.hair) {
    case 'short': cap(10, 0.12, [[118, HY - 50], [70, HY - 74], [30, HY - 62], [-10, HY - 78], [-60, HY - 66], [-118, HY - 50]]); break;
    case 'side': cap(10, 0.1, [[120, HY - 46], [80, HY - 60], [20, HY - 82], [-40, HY - 92], [-90, HY - 80], [-120, HY - 46]]); break;
    case 'swept': { // thick hair brushed straight back, high forehead
      cap(26, 0.3, [[112, HY - 62], [70, HY - 96], [0, HY - 104], [-70, HY - 96], [-112, HY - 62]]);
      ctx.strokeStyle = shade(c, 0.28); ctx.lineWidth = 4; ctx.lineCap = 'round';
      for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(i * 26, HY - 104 + Math.abs(i) * 4); ctx.quadraticCurveTo(i * 30, HY - 128, i * 22, HY - 140 + Math.abs(i) * 6); ctx.stroke(); }
      break;
    }
    case 'messy': cap(14, 0.1, [[120, HY - 40], [96, HY - 70], [80, HY - 52], [52, HY - 80], [30, HY - 58], [0, HY - 84], [-26, HY - 60], [-56, HY - 82], [-82, HY - 56], [-104, HY - 72], [-120, HY - 40]]); break;
    case 'bob': cap(12, 0.0, [[124, HY + 60], [110, HY - 40], [40, HY - 70], [-20, HY - 54], [-110, HY - 40], [-124, HY + 60]]); break;
    case 'bun': case 'long': cap(10, 0.05, [[122, HY - 10], [90, HY - 66], [0, HY - 84], [-90, HY - 66], [-122, HY - 10]]); break;
    case 'bald': { ctx.fillStyle = c; for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(s * (HRX - 6), HY - 10, 14, 34, 0, 0, Math.PI * 2); fillStroke(ctx, c, 4); } break; }
    case 'thin': cap(8, 0.35, [[100, HY - 80], [0, HY - 100], [-100, HY - 80]]); break;
    default: break;
  }
}
function hat(ctx, L) {
  switch (L.hat) {
    case 'kepka': { // flat cap
      ctx.beginPath(); ctx.ellipse(0, HY - 66, HRX + 16, 70, 0, Math.PI, Math.PI * 2); ctx.lineTo(HRX + 16, HY - 58); ctx.lineTo(-HRX - 16, HY - 58); ctx.closePath(); fillStroke(ctx, L.hatC || '#5b5a58');
      ctx.beginPath(); ctx.moveTo(-HRX + 4, HY - 60); ctx.quadraticCurveTo(0, HY - 20, HRX - 4, HY - 60); ctx.quadraticCurveTo(0, HY - 48, -HRX + 4, HY - 60); fillStroke(ctx, shade(L.hatC || '#5b5a58', -0.35));
      circle(ctx, 0, HY - 132, 8, shade(L.hatC || '#5b5a58', -0.2), 4); break;
    }
    case 'nkvd': case 'army': { // peaked military cap
      const crown = L.hatC || (L.hat === 'nkvd' ? '#2e4c8c' : '#6f6a3e'), band = L.bandC || (L.hat === 'nkvd' ? '#b0263a' : '#7a2328');
      ctx.beginPath(); ctx.moveTo(-HRX - 34, HY - 120); ctx.quadraticCurveTo(0, HY - 190, HRX + 34, HY - 120); ctx.lineTo(HRX - 2, HY - 78); ctx.lineTo(-HRX + 2, HY - 78); ctx.closePath(); fillStroke(ctx, crown);
      rr(ctx, -HRX + 2, HY - 96, (HRX - 2) * 2, 32, 6); fillStroke(ctx, band);
      ctx.beginPath(); ctx.moveTo(-HRX + 8, HY - 66); ctx.quadraticCurveTo(0, HY - 28, HRX - 8, HY - 66); ctx.quadraticCurveTo(0, HY - 54, -HRX + 8, HY - 66); fillStroke(ctx, '#1d1b1a');
      if (L.badge !== false) { if (L.badge === 'round') circle(ctx, 0, HY - 112, 12, '#d9d4c7', 4); else star(ctx, 0, HY - 112, 17, '#e0262b', '#f2c94c'); } break;
    }
    case 'ushanka': {
      for (const s of [-1, 1]) { rr(ctx, s > 0 ? HRX - 34 : -HRX - 18, HY - 70, 52, 120, 24); fillStroke(ctx, '#6b5844'); }
      ctx.beginPath(); ctx.ellipse(0, HY - 70, HRX + 18, 84, 0, Math.PI, Math.PI * 2); ctx.closePath(); fillStroke(ctx, '#4a4038');
      rr(ctx, -HRX - 20, HY - 92, (HRX + 20) * 2, 40, 18); fillStroke(ctx, '#6b5844'); break;
    }
    case 'kerchief': {
      const c = L.hatC || '#c23b3b';
      ctx.beginPath(); ctx.ellipse(0, HY - 4, HRX + 16, HRY + 18, 0, Math.PI * 0.82, Math.PI * 2.18);
      ctx.ellipse(0, HY + 6, HRX - 22, HRY - 26, 0, Math.PI * 2.1, Math.PI * 0.9, true); ctx.closePath(); fillStroke(ctx, c);
      ctx.fillStyle = shade(c, 0.45); for (let i = 0; i < 9; i++) { const a = Math.PI * (1.08 + i * 0.105); circle(ctx, Math.cos(a) * (HRX - 2), HY - 4 + Math.sin(a) * (HRY + 0), 6, shade(c, 0.5), 0); }
      poly(ctx, [[-22, HY + HRY - 6], [22, HY + HRY - 6], [0, HY + HRY + 30]], c); break;
    }
    case 'helmet': { const hc = L.hatC || '#5d6b45'; ctx.beginPath(); ctx.ellipse(0, HY - 50, HRX + 22, 96, 0, Math.PI, Math.PI * 2); ctx.closePath(); fillStroke(ctx, hc); rr(ctx, -HRX - 30, HY - 60, (HRX + 30) * 2, 18, 8); fillStroke(ctx, shade(hc, -0.15)); if (L.camoHat) { ctx.save(); ctx.beginPath(); ctx.ellipse(0, HY - 50, HRX + 20, 94, 0, Math.PI, Math.PI * 2); ctx.clip(); for (let i = 0; i < 8; i++) ellipse(ctx, -110 + i * 32, HY - 90 - (i % 3) * 20, 16, 9, shade(hc, i % 2 ? -0.2 : 0.15), 0); ctx.restore(); } if (L.goggles) { rr(ctx, -70, HY - 120, 140, 34, 12); fillStroke(ctx, '#3a3a3a', 4); for (const s of [-1, 1]) { ellipse(ctx, s * 32, HY - 103, 24, 13, '#7fa3b8', 3); } } break; }
    case 'astrakhan': { // tall fur cap (căciulă / karakul)
      const ac = L.hatC || '#3a3836';
      rr(ctx, -HRX - 4, HY - 170, (HRX + 4) * 2, 112, 34); fillStroke(ctx, ac);
      ctx.fillStyle = shade(ac, 0.18); const R = rng(5); for (let i = 0; i < 26; i++) { ctx.beginPath(); ctx.arc(-HRX + 14 + R() * (HRX * 2 - 28), HY - 156 + R() * 84, 6 + R() * 4, 0, Math.PI * 2); ctx.fill(); }
      break;
    }
    case 'beret': { // military beret, slanted to the right, badge on the left
      const bc = L.hatC || '#1d1c1c';
      ctx.beginPath(); ctx.ellipse(16, HY - 92, HRX + 30, 58, 0.12, Math.PI * 0.95, Math.PI * 2.1); ctx.quadraticCurveTo(HRX + 40, HY - 40, HRX - 10, HY - 52); ctx.lineTo(-HRX + 4, HY - 60); ctx.closePath(); fillStroke(ctx, bc);
      rr(ctx, -HRX + 2, HY - 76, (HRX - 2) * 2, 22, 10); fillStroke(ctx, shade(bc, -0.2), 4);
      if (L.badge !== false) { ellipse(ctx, -62, HY - 96, 16, 20, '#d9b44a', 4); circle(ctx, -62, HY - 96, 6, '#a07a2a', 2); } break;
    }
    case 'turban': { // Kurdish wrapped head-cloth (jamadani)
      const tc = L.hatC || '#2b2b2b';
      ctx.beginPath(); ctx.ellipse(0, HY - 78, HRX + 18, 74, 0, Math.PI, Math.PI * 2); ctx.closePath(); fillStroke(ctx, tc);
      ctx.save(); ctx.clip(); ctx.strokeStyle = '#e8e2d2'; ctx.lineWidth = 6; for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(i * 30 - 30, HY - 150); ctx.lineTo(i * 30 + 30, HY - 70); ctx.stroke(); } ctx.restore();
      rr(ctx, -HRX - 18, HY - 92, (HRX + 18) * 2, 34, 16); fillStroke(ctx, tc, 5);
      ctx.fillStyle = '#e8e2d2'; for (let i = 0; i < 9; i++) ctx.fillRect(-HRX - 6 + i * 30, HY - 80, 12, 10);
      break;
    }
    case 'keffiyeh': { // shemagh draped head-cloth with black agal rope
      const kc = L.hatC || '#f2efe8';
      ctx.beginPath(); ctx.ellipse(0, HY - 30, HRX + 22, HRY + 28, 0, Math.PI * 0.92, Math.PI * 2.08); ctx.lineTo(HRX + 10, HY + 20); ctx.lineTo(HRX - 14, HY - 40); ctx.quadraticCurveTo(0, HY - 92, -HRX + 14, HY - 40); ctx.lineTo(-HRX - 10, HY + 20); ctx.closePath(); fillStroke(ctx, kc);
      if (L.check) { ctx.save(); ctx.clip(); ctx.fillStyle = L.check; for (let y = HY - 170; y < HY + 40; y += 22) for (let x = -HRX - 30; x < HRX + 30; x += 22) if (((x + y) / 22 | 0) % 2 === 0) ctx.fillRect(x, y, 9, 9); ctx.restore(); }
      for (const dy of [0, 16]) { ctx.beginPath(); ctx.ellipse(0, HY - 104 + dy, HRX - 6, 22, 0, Math.PI, Math.PI * 2); ctx.lineWidth = 14; ctx.strokeStyle = '#1b1a1a'; ctx.stroke(); }
      break;
    }
    case 'hijab': { // headscarf framing the face (front part)
      const hc = L.hatC || '#3a4a6a';
      ctx.beginPath(); ctx.ellipse(0, HY - 2, HRX + 20, HRY + 22, 0, 0, Math.PI * 2); ctx.ellipse(0, HY + 22, HRX - 20, HRY - 30, 0, 0, Math.PI * 2, true); ctx.fillStyle = hc; ctx.fill('evenodd');
      ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.beginPath(); ctx.ellipse(0, HY - 2, HRX + 20, HRY + 22, 0, Math.PI * 0.75, Math.PI * 2.25); ctx.stroke(); ctx.beginPath(); ctx.ellipse(0, HY + 22, HRX - 20, HRY - 30, 0, 0, Math.PI * 2); ctx.lineWidth = 4; ctx.stroke();
      break;
    }
    case 'fedora': {
      rr(ctx, -HRX - 46, HY - 82, (HRX + 46) * 2, 22, 11); fillStroke(ctx, L.hatC || '#3a3633');
      ctx.beginPath(); ctx.moveTo(-HRX + 6, HY - 74); ctx.quadraticCurveTo(-HRX + 10, HY - 190, 0, HY - 168); ctx.quadraticCurveTo(HRX - 10, HY - 190, HRX - 6, HY - 74); ctx.closePath(); fillStroke(ctx, L.hatC || '#3a3633');
      rr(ctx, -HRX + 8, HY - 104, (HRX - 8) * 2, 24, 4); fillStroke(ctx, '#1d1b1a', 4); break;
    }
    default: break;
  }
}
function star(ctx, x, y, r, fill, stroke = INK, lw = 3) {
  ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rad = i % 2 ? r * 0.45 : r; ctx.lineTo(x + Math.cos(a) * rad, y + Math.sin(a) * rad); }
  ctx.closePath(); fillStroke(ctx, fill, lw, stroke);
}

// ---------- body ----------
function torsoPath(ctx, L) {
  const k = L.kid ? 0.82 : 1;
  const top = -300 * (L.kid ? 0.92 : 1), bot = -112, wt = 82 * k, wb = (L.female ? 86 : 90) * k;
  ctx.beginPath(); ctx.moveTo(-wt + 22, top); ctx.lineTo(wt - 22, top); ctx.quadraticCurveTo(wt + 4, top + 2, wt + 4, top + 30);
  ctx.lineTo(wb, bot); ctx.lineTo(-wb, bot); ctx.lineTo(-wt - 4, top + 30); ctx.quadraticCurveTo(-wt - 4, top + 2, -wt + 22, top); ctx.closePath();
  return { top, bot, wt, wb };
}
function drawTorso(ctx, L) {
  const c = L.colorC;
  if (L.outfit === 'dress' || L.outfit === 'coat' || L.outfit === 'robe' || L.outfit === 'dishdasha' || L.outfit === 'abaya' || L.outfit === 'kanzu' || L.outfit === 'gomesi' || L.outfit === 'sari') { // long garment over the legs
    const hem = L.outfit === 'coat' ? -42 : ['robe', 'dishdasha', 'abaya', 'kanzu', 'gomesi', 'sari'].includes(L.outfit) ? -8 : -54;
    ctx.beginPath(); ctx.moveTo(-82, -270); ctx.lineTo(82, -270); ctx.lineTo(112, hem); ctx.quadraticCurveTo(0, hem + 14, -112, hem); ctx.closePath(); fillStroke(ctx, c);
  }
  const T = torsoPath(ctx, L); fillStroke(ctx, c);
  const top = T.top, mid = (T.top + T.bot) / 2;
  switch (L.outfit) {
    case 'tunic': case 'stalin': { // high-collar tunic with breast pockets
      rr(ctx, -40, top - 6, 80, 26, 8); fillStroke(ctx, shade(c, -0.08), 5);
      ctx.beginPath(); ctx.moveTo(0, top + 20); ctx.lineTo(0, T.bot); fillStroke(ctx, null, 4);
      for (let i = 0; i < 4; i++) circle(ctx, 0, top + 44 + i * 40, 6, shade(c, -0.35), 3);
      for (const s of [-1, 1]) { rr(ctx, s * 52 - 24, top + 48, 48, 48, 6); fillStroke(ctx, shade(c, -0.05), 4); poly(ctx, [[s * 52 - 26, top + 48], [s * 52 + 26, top + 48], [s * 52 + 20, top + 64], [s * 52 - 20, top + 64]], shade(c, -0.12), 4); }
      break;
    }
    case 'camo': case 'nkvd': case 'army': { // gymnastyorka with belt and cross strap
      if (L.outfit === 'camo') { ctx.save(); torsoPath(ctx, L); ctx.clip(); const R = rng(L.seed || 11); for (let i = 0; i < 14; i++) { ctx.fillStyle = [shade(c, -0.22), shade(c, 0.16), '#6b5640'][i % 3]; ctx.beginPath(); ctx.ellipse(-90 + R() * 180, top + R() * 200, 18 + R() * 16, 10 + R() * 8, R() * 3, 0, Math.PI * 2); ctx.fill(); } ctx.restore(); }
      rr(ctx, -40, top - 6, 80, 24, 8); fillStroke(ctx, shade(c, -0.08), 5);
      if (L.tabs !== false) for (const s of [-1, 1]) { rr(ctx, s * 26 - 12, top - 4, 24, 18, 3); fillStroke(ctx, L.tabC || (L.outfit === 'nkvd' ? '#b0263a' : '#7a2328'), 3); }
      ctx.beginPath(); ctx.moveTo(0, top + 18); ctx.lineTo(0, top + 90); fillStroke(ctx, null, 4);
      for (let i = 0; i < 3; i++) circle(ctx, 0, top + 34 + i * 24, 5, '#d9b44a', 3);
      ctx.save(); ctx.beginPath(); torsoPath(ctx, L); ctx.clip();
      if (L.strap !== false) { ctx.beginPath(); ctx.moveTo(-70, top); ctx.lineTo(80, T.bot - 30); ctx.lineWidth = 16; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 10; ctx.strokeStyle = '#6a4423'; ctx.stroke(); }
      ctx.restore();
      rr(ctx, -92, T.bot - 34, 184, 26, 4); fillStroke(ctx, '#6a4423', 5); rr(ctx, -16, T.bot - 36, 32, 30, 4); fillStroke(ctx, '#d9b44a', 4);
      break;
    }
    case 'kosovorotka': { // peasant shirt, side placket, rope belt
      ctx.beginPath(); ctx.moveTo(-24, top); ctx.lineTo(-24, top + 70); fillStroke(ctx, null, 4);
      ctx.fillStyle = '#c0392b'; for (let i = 0; i < 5; i++) { ctx.fillRect(-32, top + 6 + i * 13, 8, 6); }
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, shade(c, -0.06), 4);
      rr(ctx, -92, T.bot - 30, 184, 16, 6); fillStroke(ctx, L.beltC || '#9b7b4d', 4);
      break;
    }
    case 'jacket': case 'coat': { // worker jacket / long coat with lapels
      poly(ctx, [[-30, top], [0, top + 70], [30, top]], L.shirtC || '#e9e4d8', 4);
      poly(ctx, [[-30, top], [-6, top + 74], [-44, top + 40]], shade(c, -0.12), 4); poly(ctx, [[30, top], [6, top + 74], [44, top + 40]], shade(c, -0.12), 4);
      ctx.beginPath(); ctx.moveTo(0, top + 74); ctx.lineTo(0, L.outfit === 'coat' ? -60 : T.bot); fillStroke(ctx, null, 4);
      for (let i = 0; i < 3; i++) circle(ctx, 10, top + 96 + i * 34, 5, shade(c, -0.4), 3);
      if (L.outfit === 'coat') { rr(ctx, -90, T.bot - 28, 180, 18, 4); fillStroke(ctx, shade(c, -0.2), 4); }
      break;
    }
    case 'suit': {
      poly(ctx, [[-30, top], [0, top + 80], [30, top]], '#f2efe8', 4);
      poly(ctx, [[-8, top + 8], [8, top + 8], [12, top + 80], [0, top + 96], [-12, top + 80]], L.tieC || '#8e2a2a', 3);
      poly(ctx, [[-30, top], [-4, top + 90], [-46, top + 46]], shade(c, -0.15), 4); poly(ctx, [[30, top], [4, top + 90], [46, top + 46]], shade(c, -0.15), 4);
      break;
    }
    case 'telogreika': { // quilted padded jacket (gulag)
      ctx.save(); torsoPath(ctx, L); ctx.clip(); ctx.strokeStyle = shade(c, -0.3); ctx.lineWidth = 4;
      for (let y = top + 30; y < T.bot; y += 30) { ctx.beginPath(); ctx.moveTo(-100, y); ctx.lineTo(100, y); ctx.stroke(); }
      ctx.restore(); ctx.beginPath(); ctx.moveTo(0, top + 6); ctx.lineTo(0, T.bot); fillStroke(ctx, null, 4);
      rr(ctx, 18, top + 40, 56, 30, 3); fillStroke(ctx, '#ece8dd', 3); text(ctx, L.number || 'Щ-412', 46, top + 56, { size: 17, color: INK, weight: 700 });
      break;
    }
    case 'pioneer': {
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, shade(c, -0.06), 4);
      poly(ctx, [[-50, top + 2], [50, top + 2], [0, top + 70]], L.scarfC || '#d8262b', 4);
      break;
    }
    case 'dress': {
      rr(ctx, -64, top + 70, 128, 160, 20); fillStroke(ctx, L.apronC || '#efe6d2', 4);
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, shade(c, -0.08), 4);
      break;
    }
    case 'kanzu': { // East-African white robe with maroon neck embroidery
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, shade(c, -0.06), 4);
      limb(ctx, [[0, top + 8], [0, top + 90]], 8, L.trimC || '#7a2328', 2); circle(ctx, 0, top + 96, 7, L.trimC || '#7a2328', 2);
      if (L.jacketC) { ctx.save(); torsoPath(ctx, L); ctx.clip(); ctx.fillStyle = L.jacketC; ctx.fillRect(-120, top - 20, 70, 400); ctx.fillRect(50, top - 20, 70, 400); ctx.restore(); }
      break;
    }
    case 'gomesi': { // Buganda busuuti: long dress, puffed pointed shoulders, wide sash
      rr(ctx, -40, top - 10, 80, 22, 10); fillStroke(ctx, shade(c, -0.08), 4);
      rr(ctx, -96, T.bot - 60, 192, 44, 8); fillStroke(ctx, L.sashC || '#e0b43c', 5);
      ctx.save(); ctx.globalAlpha *= 0.4; ctx.fillStyle = shade(c, 0.3); for (let i = 0; i < 8; i++) circle(ctx, -60 + (i % 4) * 40, top + 40 + Math.floor(i / 4) * 60, 8, shade(c, 0.35), 0); ctx.restore();
      break;
    }
    case 'sari': { // sari: drape from the left shoulder across to the right hip
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, L.blouseC || shade(c, -0.2), 4);
      ctx.save(); torsoPath(ctx, L); ctx.clip(); ctx.beginPath(); ctx.moveTo(-100, top - 10); ctx.lineTo(-20, top - 10); ctx.lineTo(110, T.bot - 40); ctx.lineTo(110, T.bot + 10); ctx.lineTo(40, T.bot + 10); ctx.closePath(); fillStroke(ctx, L.drapeC || shade(c, 0.15), 4);
      ctx.strokeStyle = L.borderC || '#e0b43c'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-20, top - 10); ctx.lineTo(110, T.bot - 40); ctx.stroke(); ctx.restore();
      ctx.strokeStyle = L.borderC || '#e0b43c'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-104, -20); ctx.quadraticCurveTo(0, -8, 104, -20); ctx.stroke();
      break;
    }
    case 'floral': { // loud flowered shirt (security agents of the era)
      ctx.save(); torsoPath(ctx, L); ctx.clip(); const R = rng(L.seed || 7); for (let i = 0; i < 12; i++) { const fx = -80 + R() * 160, fy = top + R() * 200, fc = L.flowerC || '#f2c94c'; for (let k = 0; k < 5; k++) { const a = k * 1.256; circle(ctx, fx + Math.cos(a) * 10, fy + Math.sin(a) * 10, 7, fc, 0); } circle(ctx, fx, fy, 5, '#d8262b', 0); } ctx.restore();
      poly(ctx, [[-36, top - 4], [0, top + 40], [36, top - 4]], shade(c, -0.1), 4);
      ctx.beginPath(); ctx.moveTo(0, top + 40); ctx.lineTo(0, T.bot); fillStroke(ctx, null, 4);
      break;
    }
    case 'dishdasha': { // Iraqi long shirt-robe with collar placket
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, shade(c, -0.06), 4);
      ctx.beginPath(); ctx.moveTo(0, top + 8); ctx.lineTo(0, top + 110); fillStroke(ctx, null, 4);
      for (let i = 0; i < 3; i++) circle(ctx, 0, top + 30 + i * 30, 4.5, shade(c, -0.3), 3);
      ctx.save(); ctx.globalAlpha *= 0.35; ctx.strokeStyle = shade(c, -0.25); ctx.lineWidth = 4; for (const sx of [-44, 44]) { ctx.beginPath(); ctx.moveTo(sx, top + 140); ctx.lineTo(sx * 1.2, T.bot); ctx.stroke(); } ctx.restore();
      break;
    }
    case 'abaya': { // long black over-garment
      ctx.beginPath(); ctx.moveTo(0, top + 10); ctx.lineTo(0, T.bot); ctx.strokeStyle = shade(c, 0.25); ctx.lineWidth = 4; ctx.stroke();
      break;
    }
    case 'shal': { // Kurdish shal-u-shapik: short jacket + wide wrapped sash
      poly(ctx, [[-30, top], [0, top + 60], [30, top]], L.shirtC || '#e9e4d8', 4);
      ctx.beginPath(); ctx.moveTo(0, top + 60); ctx.lineTo(0, T.bot); fillStroke(ctx, null, 4);
      rr(ctx, -94, T.bot - 70, 188, 52, 8); fillStroke(ctx, L.sashC || '#b0473a', 5);
      ctx.strokeStyle = shade(L.sashC || '#b0473a', -0.3); ctx.lineWidth = 3; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-92, T.bot - 70 + i * 13); ctx.lineTo(92, T.bot - 70 + i * 13); ctx.stroke(); }
      break;
    }
    case 'robe': { // monk-style robe
      ctx.save(); torsoPath(ctx, L); ctx.clip(); ctx.beginPath(); ctx.moveTo(-90, top); ctx.lineTo(90, T.bot); ctx.lineWidth = 24; ctx.strokeStyle = shade(c, -0.15); ctx.stroke(); ctx.restore(); break;
    }
    case 'shirt': default: {
      rr(ctx, -36, top - 8, 72, 18, 8); fillStroke(ctx, shade(c, -0.06), 4);
      ctx.beginPath(); ctx.moveTo(0, top + 8); ctx.lineTo(0, T.bot); fillStroke(ctx, null, 4);
      for (let i = 0; i < 4; i++) circle(ctx, 0, top + 34 + i * 38, 4.5, shade(c, -0.3), 3);
    }
  }
  if (L.outfit === 'gomesi') for (const sx of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sx * 50, top + 6); ctx.quadraticCurveTo(sx * 120, top - 30, sx * 112, top + 40); ctx.quadraticCurveTo(sx * 96, top + 56, sx * 60, top + 40); ctx.closePath(); fillStroke(ctx, shade(c, 0.05), 5); }
  if (L.armband) { ctx.save(); torsoPath(ctx, L); ctx.restore(); rr(ctx, -112, -250, 30, 40, 4); fillStroke(ctx, L.armband, 4); }
  if (L.medals) { for (let i = 0; i < L.medals; i++) { circle(ctx, -50 + i * 22, top + 110, 9, '#e0b43c', 3); } }
  if (L.banda) { // presidential sash, right shoulder to left hip, three stripes
    ctx.save(); torsoPath(ctx, L); ctx.clip(); const cols = L.banda === true ? ['#0039a6', '#ffffff', '#d52b1e'] : L.banda;
    cols.forEach((cc, k) => { ctx.beginPath(); ctx.moveTo(90, top - 20 + k * 16); ctx.lineTo(-100, T.bot - 70 + k * 16); ctx.lineWidth = 17; ctx.strokeStyle = cc; ctx.stroke(); });
    ctx.beginPath(); ctx.moveTo(90, top - 30); ctx.lineTo(-100, T.bot - 80); ctx.moveTo(90, top + 22); ctx.lineTo(-100, T.bot - 28); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore();
  }
}

function armPts(side, a, b, k, P) {
  const sx = side * 80 * k, sy = -282 * (k < 1 ? 0.93 : 1);
  const u = 80 * k, f = 74 * k;
  const ex = sx + side * Math.sin(a) * u, ey = sy + Math.cos(a) * u;
  const hx = ex + side * Math.sin(a + b) * f, hy = ey + Math.cos(a + b) * f;
  return [[sx, sy], [ex, ey], [hx, hy]];
}
function drawArm(ctx, L, side, a, b, P) {
  const k = L.kid ? 0.82 : 1;
  const p = armPts(side, a, b, k, P);
  limb(ctx, p, 36 * k, L.sleeveC || L.colorC, 6);
  const [hx, hy] = p[2];
  const isPoint = P.point && ((P.point === 'r' && side > 0) || (P.point === 'l' && side < 0));
  if (isPoint) {
    const dx = p[2][0] - p[1][0], dy = p[2][1] - p[1][1], n = Math.hypot(dx, dy);
    limb(ctx, [[hx, hy], [hx + dx / n * 30, hy + dy / n * 30]], 9, L.skinC, 5);
  }
  circle(ctx, hx, hy, (P.fist ? 21 : 19) * k, L.gloveC || L.skinC, 6);
  return p[2];
}
function drawLegs(ctx, L, P) {
  const k = L.kid ? 0.8 : 1;
  const hipY = -118, len = 118 * k;
  for (const [side, ang] of [[-1, P.legL], [1, P.legR]]) {
    const hx = side * 38 * k;
    const fx = hx + Math.sin(ang) * len, fy = hipY + Math.cos(ang) * len;
    const boots = L.boots;
    limb(ctx, [[hx, hipY], [fx, fy - 6]], 44 * k, L.pantsC, 6);
    if (boots) { limb(ctx, [[hx + (fx - hx) * 0.5, hipY + (fy - hipY) * 0.5], [fx, fy - 8]], 46 * k, L.shoesC, 6); }
    ellipse(ctx, fx + side * 8, fy - 2, 34 * k, 18 * k, L.shoesC, 6);
  }
}

// resolve palette & defaults of a look spec
function resolveLook(spec) {
  const L = Object.assign({ skin: 'light', hair: 'short', hairColor: '#2b2523', outfit: 'shirt', color: '#d9d3c4', pants: '#4a4a52', shoes: '#2a2423' }, spec || {});
  L.skinC = SKIN[L.skin] || L.skin; L.hairC = L.hairColor; L.colorC = L.color; L.pantsC = L.pants; L.shoesC = L.shoes;
  if (L.sleeves) L.sleeveC = L.sleeves;
  return L;
}

// draw a character. st: {x,y,s,face,action,t,turn,lookX,lookY,talk,blink,flip,alpha,redEyes,photo}
function drawChar(ctx, spec, st) {
  const L = spec._resolved || (spec._resolved = resolveLook(spec));
  const t = st.t || 0;
  const P = pose(st.action || 'idle', st.at !== undefined ? st.at : t, { seed: st.seed || 0, armR: st.armR, armL: st.armL });
  ctx.save();
  ctx.translate(st.x, st.y); const s = (st.s || 1) * (L.kid ? 0.82 : 1) * (L.size || 1);
  ctx.scale(s * (st.flip ? -1 : 1), s);
  if (st.alpha !== undefined) ctx.globalAlpha *= st.alpha;
  if (P.shake) ctx.translate(Math.sin(t * 47) * P.shake, Math.cos(t * 53) * P.shake * 0.5);
  if (P.fall) { ctx.translate(P.fall * 40, 0); ctx.rotate(-P.fall * Math.PI / 2 * 0.98); }
  // shadow
  if (!st.noShadow && !P.fall) { ctx.save(); ctx.globalAlpha *= 0.18; ellipse(ctx, 0, 2, 120, 22, '#000', 0); ctx.restore(); }
  ctx.translate(0, P.bodyY + (P.kneel ? 60 : 0));
  ctx.rotate(P.lean + P.tilt * 0.3);
  if (!P.kneel) drawLegs(ctx, L, P); else { ellipse(ctx, -46, -40, 54, 30, L.pantsC, 6); ellipse(ctx, 46, -40, 54, 30, L.pantsC, 6); }
  ctx.translate(0, P.bob);
  const arms = () => {
    drawArm(ctx, L, -1, P.la, P.lb, P);
    const hand = drawArm(ctx, L, 1, P.ra, P.rb, P);
    if (st.item) drawItem(ctx, st.item, hand, t);
  };
  if (!P.armsFront) arms();
  drawTorso(ctx, L);
  // head
  ctx.save(); ctx.translate(0, -300); ctx.rotate(P.tilt + (st.headTilt || 0)); ctx.translate(0, 300);
  if (P.armsFront && (st.action === 'hold' || st.action === 'write' || st.action === 'applaud' || st.action === 'read' || st.action === 'hold_up' || st.action === 'stop' || st.action === 'sit')) { ctx.restore(); arms(); ctx.save(); ctx.translate(0, -300); ctx.rotate(P.tilt); ctx.translate(0, 300); P._armsDone = true; }
  if ((L.hat === 'hijab' || L.hat === 'keffiyeh')) { const dc = L.hatC || (L.hat === 'hijab' ? '#3a4a6a' : '#f2efe8'); ctx.beginPath(); ctx.moveTo(-HRX - 22, HY - 20); ctx.quadraticCurveTo(-HRX - 40, HY + 120, -120, HY + 170); ctx.lineTo(120, HY + 170); ctx.quadraticCurveTo(HRX + 40, HY + 120, HRX + 22, HY - 20); ctx.closePath(); fillStroke(ctx, dc); }
  else if (L.hat !== 'kerchief') hairBack(ctx, L);
  for (const sx of [-1, 1]) ellipse(ctx, sx * (HRX - 2), HY + 14, 16, 22, L.skinC, 6); // ears
  if (L.hat === 'kerchief' || L.hat === 'ushanka') { /* ears hidden */ }
  ctx.beginPath(); ctx.ellipse(0, HY, HRX, HRY, 0, 0, Math.PI * 2); fillStroke(ctx, L.skinC, 6);
  if (L.stubble) { ctx.save(); ctx.globalAlpha *= 0.18; ctx.beginPath(); ctx.ellipse(0, HY + 50, 96, 64, 0, 0, Math.PI); ctx.fillStyle = '#555'; ctx.fill(); ctx.restore(); }
  drawFace(ctx, L, st, P);
  if (!(L.hat === 'hijab' || L.hat === 'keffiyeh') && (L.hat !== 'kerchief' || L.hair === 'bob')) { if (L.hat !== 'kerchief') hairFront(ctx, L); }
  if (L.hat === 'kerchief') { ctx.save(); ctx.beginPath(); ctx.ellipse(0, HY, HRX, HRY, 0, 0, Math.PI * 2); ctx.clip(); ctx.beginPath(); ctx.ellipse(0, HY - 70, HRX, 60, 0, Math.PI, Math.PI * 2); ctx.lineTo(HRX, HY - 60); ctx.quadraticCurveTo(0, HY - 30, -HRX, HY - 60); ctx.closePath(); fillStroke(ctx, L.hairC, 5); ctx.restore(); }
  hat(ctx, L);
  if (P.pipe) { // pipe in mouth
    const tx = (st.turn || 0) * 34;
    limb(ctx, [[tx + 10, HY + 70], [tx + 62, HY + 92]], 9, '#5a3a22', 4);
    rr(ctx, tx + 54, HY + 70, 30, 34, 8); fillStroke(ctx, '#5a3a22', 5);
  }
  ctx.restore();
  if (P.armsFront && !P._armsDone) arms();
  ctx.restore();
}

// small handheld items drawn at the right hand
function drawItem(ctx, item, [hx, hy], t) {
  ctx.save(); ctx.translate(hx, hy);
  switch (item) {
    case 'paper': ctx.rotate(-0.15); rr(ctx, -40, -70, 80, 100, 4); fillStroke(ctx, '#f4efe2', 5); ctx.strokeStyle = '#9a917f'; ctx.lineWidth = 3; for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(-28, -50 + i * 16); ctx.lineTo(28, -50 + i * 16); ctx.stroke(); } break;
    case 'letter': ctx.rotate(-0.1); rr(ctx, -48, -60, 96, 64, 4); fillStroke(ctx, '#efe5cf', 5); poly(ctx, [[-48, -60], [0, -26], [48, -60]], null, 4); break;
    case 'wheat': ctx.rotate(-0.3); drawWheatEar(ctx, 0, 10, 1.1); break;
    case 'megaphone': ctx.rotate(-0.6); poly(ctx, [[0, -12], [80, -40], [80, 40], [0, 12]], '#e9e4d8', 5); break;
    case 'pistol': poly(ctx, [[-6, -10], [50, -10], [50, 4], [6, 4], [6, 26], [-10, 26]], '#2a2828', 4); break;
    case 'book': ctx.rotate(-0.2); rr(ctx, -36, -56, 72, 90, 4); fillStroke(ctx, '#b3262b', 5); break;
    case 'pen': ctx.rotate(0.6); limb(ctx, [[0, -10], [0, 40]], 8, '#222', 3); break;
    case 'flag': limb(ctx, [[0, 40], [0, -260]], 8, '#6b4b2b', 4); ctx.save(); ctx.translate(0, -255); const wv = Math.sin(t * 6) * 8; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(60, -10 + wv, 130, 0); ctx.lineTo(130, 90); ctx.quadraticCurveTo(60, 80 + wv, 0, 90); ctx.closePath(); fillStroke(ctx, '#d0262b', 5); star(ctx, 34, 26, 12, '#f2c94c', '#f2c94c', 1); ctx.restore(); break;
    case 'torch': limb(ctx, [[0, 30], [0, -60]], 12, '#6b4b2b', 4); ellipse(ctx, 0, -80 - Math.abs(Math.sin(t * 20)) * 6, 18, 30, '#f5a623', 4); break;
    case 'bowl': ellipse(ctx, 0, -10, 46, 18, '#e9e4d8', 5); break;
    case 'pot': { const k = Math.sin(t * 14) * 0.25; rr(ctx, -50, -40, 100, 60, 12); fillStroke(ctx, '#9aa4ac', 5); ellipse(ctx, 0, -40, 50, 12, '#c9d2d8', 4); limb(ctx, [[-50, -20], [-90, -26]], 10, '#3a3430', 4); ctx.save(); ctx.translate(30, -60); ctx.rotate(-0.6 + k); limb(ctx, [[0, 0], [0, -90]], 8, '#c9a16a', 4); ellipse(ctx, 0, -96, 14, 20, '#c9a16a', 4); ctx.restore(); break; }
    case 'ballot': ctx.rotate(-0.12); rr(ctx, -44, -80, 88, 110, 4); fillStroke(ctx, '#f6f1e6', 5); text(ctx, 'NO', 0, -24, { size: 40, color: '#1d1a19' }); ctx.beginPath(); ctx.moveTo(-26, 6); ctx.lineTo(26, 6); fillStroke(ctx, null, 3); break;
    case 'sack': ctx.beginPath(); ctx.moveTo(-60, 10); ctx.quadraticCurveTo(-80, -80, -30, -110); ctx.lineTo(40, -110); ctx.quadraticCurveTo(90, -80, 70, 10); ctx.closePath(); fillStroke(ctx, '#d9c395', 5); break;
    case 'phone': rr(ctx, -10, -60, 20, 70, 8); fillStroke(ctx, '#222', 4); break;
    default: break;
  }
  ctx.restore();
}

function drawWheatEar(ctx, x, y, s = 1, col = '#d9a53a') {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.beginPath(); ctx.moveTo(0, 60); ctx.lineTo(0, -70); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 3; ctx.strokeStyle = '#c8952f'; ctx.stroke();
  for (let i = 0; i < 6; i++) for (const sd of [-1, 1]) ellipse(ctx, sd * 9, -60 + i * 13, 8, 13, col, 3, INK, sd * 0.5);
  ctx.restore();
}

// rows of people seen from behind (audience / crowd)
function drawCrowdBacks(ctx, y0, rows, o = {}) {
  const R = rng(o.seed || 7);
  for (let r = 0; r < rows; r++) {
    const y = y0 + r * (o.dy || 70), sc = 1 + r * (o.grow || 0.18), n = Math.ceil(W / (90 * sc)) + 2;
    for (let i = -1; i < n; i++) {
      const x = i * 90 * sc + (r % 2) * 45 * sc + Math.sin((o.t || 0) * 1.5 + i + r) * 3;
      const bob = Math.sin((o.t || 0) * (o.agitate ? 9 : 2) + i * 1.7 + r) * (o.agitate ? 8 : 2);
      const col = o.colors ? o.colors[Math.floor(R() * o.colors.length)] : '#2e2a29';
      ellipse(ctx, x, y + 70 * sc + bob, 54 * sc, 40 * sc, shade(col, -0.1), 5);
      circle(ctx, x, y + bob, 40 * sc, o.hairC || '#1f1b1a', 5);
    }
  }
}

// rows of small front-facing characters (crowd of citizens)
function drawCrowdFaces(ctx, rowsSpec, t, looks) {
  for (const row of rowsSpec) {
    const R = rng(row.seed || 3);
    for (let i = 0; i < row.n; i++) {
      const x = row.x0 + i * row.dx + (R() - 0.5) * (row.jit || 10);
      const look = looks[Math.floor(R() * looks.length)];
      drawChar(ctx, look, { x, y: row.y + (R() - 0.5) * 8, s: row.s, t: t + R() * 10, face: row.face || ['neutral', 'worried', 'bored', 'neutral'][Math.floor(R() * 4)], action: row.action || 'idle', blink: blinkAt(t, i * 13 + (row.seed || 0)), seed: i, noShadow: true, lookX: row.lookX || 0, turn: row.turn || 0 });
    }
  }
}
function blinkAt(t, seed) { // periodic natural blink 0..1
  const period = 2.6 + hash(seed) * 2.2, ph = (t + hash(seed + 3) * period) % period;
  return ph < 0.14 ? Math.sin(ph / 0.14 * Math.PI) : 0;
}
