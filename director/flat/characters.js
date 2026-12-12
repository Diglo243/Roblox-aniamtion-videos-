// Flat-vector characters: front-facing, ink outline, big round eyes, poseable two-segment arms.
// Local space: feet at (0,0), y grows downward (so the head is around y = -475 for an adult).
import { INK, LW, rr, fillStroke, circle, ellipse, poly, tube, line, shade, shadow, clamp } from './draw.js';

const D2R = Math.PI / 180;
// arm poses: [shoulder angle, elbow bend] in degrees for the screen-left and screen-right arm.
// angle 0 = hanging down, positive = raised outward; bend positive keeps rotating outward/up.
export const POSES = {
  idle: [[8, -4], [8, -4]],
  hips: [[35, -71], [35, -71]],
  point: [[8, -4], [82, 4]],
  point_l: [[82, 4], [8, -4]],
  wave: [[8, -4], [140, 25]],
  scratch: [[8, -4], [150, 74]],
  phone: [[8, -4], [120, 117]],
  shock: [[150, 70], [150, 70]],
  arms_up: [[160, 10], [160, 10]],
  hold: [[8, -4], [48, 48]],
  hold2: [[48, 48], [48, 48]],
  offer: [[8, -4], [62, 28]],
  shrug: [[30, 92], [30, 92]],
  think: [[8, -4], [20, 190]],
  type: [[22, -40], [22, -40]],
  cheer: [[8, -4], [155, 15]],
  facepalm: [[8, -4], [150, 125]],
  hug: [[60, 40], [60, 40]],
};

const SKIN = { light: '#f6d2b5', fair: '#f3c9a6', tan: '#d9a27a', brown: '#a8714b', dark: '#7a4a2f' };

function armPts(sgn, a, e, sx, sy, L1 = 92, L2 = 88) {
  const ex = sx + sgn * Math.sin(a * D2R) * L1, ey = sy + Math.cos(a * D2R) * L1;
  const b = (a + e) * D2R;
  return [[sx, sy], [ex, ey], [ex + sgn * Math.sin(b) * L2, ey + Math.cos(b) * L2]];
}

function drawArm(c, sgn, ang, ch, held) {
  const [a, e] = ang;
  const p = armPts(sgn, a, e, sgn * 62, -382);
  const sleeve = ch.sleeves === 'short' ? 'short' : 'long';
  if (sleeve === 'short') {
    const mid = [(p[0][0] * 0.45 + p[1][0] * 0.55), (p[0][1] * 0.45 + p[1][1] * 0.55)];
    tube(c, [mid, p[1], p[2]], 30, ch.skin);
    tube(c, [p[0], mid], 38, ch.top);
  } else {
    tube(c, p, 34, ch.top);
    // cuff
    const dx = p[2][0] - p[1][0], dy = p[2][1] - p[1][1], l = Math.hypot(dx, dy) || 1;
    const cx = p[2][0] - dx / l * 12, cy = p[2][1] - dy / l * 12;
    line(c, cx - dy / l * 15, cy + dx / l * 15, cx + dy / l * 15, cy - dx / l * 15, 4, INK);
  }
  circle(c, p[2][0], p[2][1], 15, ch.skin, 4.5);
  if (held) held(c, p[2][0], p[2][1], sgn);
  return p[2];
}

function drawHairBack(c, ch) {
  const h = ch.hairColor, s = ch.hair;
  if (s === 'long' || s === 'bob') {
    const bot = s === 'long' ? -330 : -420;
    rr(c, -76, -555, 152, bot + 555, 50); fillStroke(c, h);
  } else if (s === 'ponytail') {
    ellipse(c, 70, -470, 24, 58, h, LW, -0.35);
  } else if (s === 'bun') {
    circle(c, 0, -563, 30, h);
  } else if (s === 'afro') {
    for (const [x, y, r] of [[-56, -520, 36], [56, -520, 36], [-36, -560, 38], [36, -560, 38], [0, -578, 38], [-66, -478, 26], [66, -478, 26]]) circle(c, x, y, r, h);
  } else if (s === 'hijab') {
    rr(c, -82, -560, 164, 215, 70); fillStroke(c, h);
  }
}

function drawHairFront(c, ch) {
  const h = ch.hairColor, s = ch.hair;
  c.save();
  if (s === 'short' || s === 'spiky' || s === 'bun' || s === 'ponytail' || s === 'bob' || s === 'long' || s === 'afro') {
    c.beginPath();
    c.moveTo(-61, -470);
    c.bezierCurveTo(-66, -560, 66, -560, 61, -470);
    if (s === 'spiky') {
      c.lineTo(58, -500); c.lineTo(40, -512); c.lineTo(28, -500); c.lineTo(10, -515); c.lineTo(-8, -500); c.lineTo(-26, -514); c.lineTo(-40, -500); c.lineTo(-58, -502);
    } else if (s === 'bob' || s === 'long') {
      c.bezierCurveTo(50, -515, 10, -522, -4, -512); c.bezierCurveTo(-24, -520, -52, -515, -61, -470);
    } else if (s === 'afro') {
      c.bezierCurveTo(40, -520, -40, -520, -61, -470);
    } else {
      c.bezierCurveTo(58, -512, 30, -524, 8, -510); c.bezierCurveTo(-12, -522, -50, -518, -61, -470);
    }
    c.closePath(); fillStroke(c, h);
    if (s === 'spiky') { // a couple of spikes on top
      poly(c, [[-30, -545], [-14, -578], [0, -548]], h); poly(c, [[0, -548], [20, -580], [30, -542]], h);
    }
  } else if (s === 'bald') {
    rr(c, -66, -505, 18, 50, 9); fillStroke(c, h);
    rr(c, 48, -505, 18, 50, 9); fillStroke(c, h);
  } else if (s === 'baby') {
    c.beginPath(); c.arc(4, -548, 14, Math.PI * 0.9, Math.PI * 2.3); c.lineWidth = 7; c.strokeStyle = h; c.stroke();
  } else if (s === 'cap') {
    c.beginPath(); c.moveTo(-63, -488); c.bezierCurveTo(-66, -566, 66, -566, 63, -488); c.closePath(); fillStroke(c, ch.capColor || '#2f6fdb');
    rr(c, -66, -498, 150, 20, 10); fillStroke(c, shade(ch.capColor || '#2f6fdb', -0.2));
  } else if (s === 'hijab') {
    c.beginPath(); c.moveTo(-62, -440); c.bezierCurveTo(-70, -575, 70, -575, 62, -440); c.bezierCurveTo(50, -520, -50, -520, -62, -440); c.closePath(); fillStroke(c, h);
  }
  c.restore();
}

function drawFace(c, ch, st, t) {
  const emo = st.emo || 'neutral';
  const look = (st.look || 0) * 5;
  // blink
  const ph = (ch.seed % 97) / 97 * 3.1;
  const bt = (t + ph) % 3.4;
  let closed = bt < 0.11 || emo === 'sleep' || emo === 'blissful';
  const er = emo === 'shock' || emo === 'scared' ? 17.5 : 15;
  const pr = emo === 'shock' || emo === 'scared' ? 5 : 6.5;
  for (const sx of [-1, 1]) {
    const x = sx * 23, y = -478;
    if (emo === 'dead') {
      line(c, x - 9, y - 9, x + 9, y + 9, 5); line(c, x - 9, y + 9, x + 9, y - 9, 5);
    } else if (closed) {
      c.beginPath(); c.arc(x, y - 2, 10, 0.15 * Math.PI, 0.85 * Math.PI); c.lineWidth = 4.5; c.strokeStyle = INK; c.stroke();
    } else if (emo === 'happy' && false) {
      // (kept open eyes for the explainer look)
    } else {
      circle(c, x, y, er, '#ffffff', 4);
      c.beginPath(); c.arc(x + look, y + 1, pr, 0, Math.PI * 2); c.fillStyle = INK; c.fill();
      c.beginPath(); c.arc(x + look + 2, y - 2, 1.8, 0, Math.PI * 2); c.fillStyle = '#fff'; c.fill();
    }
  }
  // glasses
  if (ch.glasses) {
    c.lineWidth = 4; c.strokeStyle = ch.glassesColor || '#3b3b44';
    for (const sx of [-1, 1]) { c.beginPath(); c.arc(sx * 23, -478, 21, 0, Math.PI * 2); c.stroke(); }
    line(c, -3, -480, 3, -480, 4, ch.glassesColor || '#3b3b44');
  }
  // eyebrows
  const brow = { neutral: [0, 0], happy: [-6, 0], sad: [2, 12], cry: [2, 14], shock: [-12, 0], scared: [-10, 10],
    angry: [4, -14], worried: [0, 12], sleep: [2, 0], smirk: [0, -6], love: [-6, 0], sick: [0, 8], dead: [0, 0], blissful: [-4, 0] }[emo] || [0, 0];
  if (!ch.noBrows) {
    for (const sx of [-1, 1]) {
      const y0 = -503 + brow[0];
      const inner = brow[1];
      line(c, sx * 34, y0, sx * 13, y0 - inner * 0.6, 4.5, shade(ch.hairColor || '#4a3020', -0.35));
    }
  }
  // blush
  c.save(); c.globalAlpha = emo === 'love' || emo === 'happy' || emo === 'cry' ? 0.55 : 0.32;
  for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 38, -452, 11, 7, 0, 0, Math.PI * 2); c.fillStyle = '#f08a8a'; c.fill(); }
  c.restore();
  // beard / mustache
  if (ch.beard) {
    c.beginPath(); c.moveTo(-58, -470); c.bezierCurveTo(-58, -400, 58, -400, 58, -470); c.bezierCurveTo(44, -425, -44, -425, -58, -470); c.closePath();
    fillStroke(c, ch.beardColor || ch.hairColor, 3.5);
  }
  if (ch.mustache || ch.beard) {
    c.beginPath(); c.moveTo(-22, -443); c.quadraticCurveTo(0, -458, 22, -443); c.quadraticCurveTo(0, -450, -22, -443); fillStroke(c, ch.beardColor || ch.hairColor, 3);
  }
  // mouth
  const my = -437;
  const talking = st.talk && Math.sin(t * 26 + ch.seed) > -0.2;
  c.lineWidth = 4.5; c.strokeStyle = INK; c.lineCap = 'round';
  if (talking || emo === 'shock' || emo === 'scared') {
    const o = emo === 'shock' || emo === 'scared' ? 12 : 6 + 5 * Math.abs(Math.sin(t * 13 + ch.seed));
    ellipse(c, 0, my + 2, emo === 'shock' ? 10 : 12, o, '#7a2b2b', 4);
  } else if (emo === 'happy' || emo === 'love' || emo === 'blissful') {
    c.beginPath(); c.moveTo(-17, my - 4); c.quadraticCurveTo(0, my + 20, 17, my - 4); c.closePath(); fillStroke(c, '#7a2b2b', 4);
  } else if (emo === 'sad' || emo === 'cry' || emo === 'sick') {
    c.beginPath(); c.arc(0, my + 12, 12, 1.15 * Math.PI, 1.85 * Math.PI); c.stroke();
  } else if (emo === 'angry') {
    line(c, -13, my + 2, 13, my + 2, 4.5);
  } else if (emo === 'worried' || emo === 'scared') {
    c.beginPath(); c.moveTo(-14, my + 3); c.quadraticCurveTo(-7, my - 4, 0, my + 3); c.quadraticCurveTo(7, my + 9, 14, my + 2); c.stroke();
  } else if (emo === 'smirk') {
    c.beginPath(); c.moveTo(-12, my + 2); c.quadraticCurveTo(6, my + 6, 16, my - 6); c.stroke();
  } else if (emo === 'dead' || emo === 'sleep') {
    line(c, -9, my + 3, 9, my + 3, 4);
  } else {
    c.beginPath(); c.arc(0, my - 8, 13, 0.25 * Math.PI, 0.75 * Math.PI); c.stroke();
  }
  // tears
  if (emo === 'cry') {
    c.save(); c.globalAlpha = 0.9;
    for (const sx of [-1, 1]) {
      const k = ((t * 1.4 + (sx > 0 ? 0.5 : 0)) % 1);
      c.beginPath(); c.moveTo(sx * 26, -462); c.lineTo(sx * 28, -462 + 50 * k + 10); c.lineWidth = 7; c.strokeStyle = '#6cc3ff'; c.stroke();
    }
    c.restore();
  }
}

function drawSweat(c, t) {
  const y = -520 + Math.sin(t * 4) * 3;
  c.beginPath(); c.moveTo(70, y - 18); c.quadraticCurveTo(84, y + 2, 70, y + 8); c.quadraticCurveTo(56, y + 2, 70, y - 18);
  fillStroke(c, '#8fd3ff', 3.5);
}

function drawTorso(c, ch, breathe) {
  const top = ch.top;
  c.save(); c.translate(0, -300); c.scale(1, breathe); c.translate(0, 300);
  if (ch.outfit === 'dress') {
    poly(c, [[-62, -300], [62, -300], [96, -150], [-96, -150]], top);
  }
  // hood behind the neck
  if (ch.outfit === 'hoodie') { rr(c, -50, -412, 100, 36, 18); fillStroke(c, shade(top, -0.12)); }
  rr(c, -70, -400, 140, 198, 28); fillStroke(c, top);
  if (ch.outfit === 'hoodie') {
    rr(c, -42, -282, 84, 52, 12); fillStroke(c, shade(top, -0.08), 4);
    line(c, -12, -388, -14, -340, 4); line(c, 12, -388, 14, -340, 4);
    c.beginPath(); c.arc(-14, -336, 4, 0, 7); c.fillStyle = INK; c.fill(); c.beginPath(); c.arc(14, -336, 4, 0, 7); c.fill();
  } else if (ch.outfit === 'cardigan' || ch.outfit === 'jacket' || ch.outfit === 'suit') {
    const inner = ch.inner || (ch.outfit === 'suit' ? '#ffffff' : '#f4e7d8');
    poly(c, [[-26, -400], [26, -400], [0, ch.outfit === 'jacket' ? -205 : -310]], inner, 4);
    if (ch.outfit === 'suit') {
      if (ch.tie === 'bow') { poly(c, [[-16, -394], [0, -386], [-16, -378]], ch.tieColor || INK, 3); poly(c, [[16, -394], [0, -386], [16, -378]], ch.tieColor || INK, 3); }
      else poly(c, [[-7, -396], [7, -396], [10, -340], [0, -326], [-10, -340]], ch.tieColor || '#c92a2a', 3.5);
      line(c, 0, -310, 0, -205, 4);
    } else if (ch.outfit === 'cardigan') {
      line(c, 0, -310, 0, -205, 4);
      for (const y of [-292, -262, -232]) { c.beginPath(); c.arc(9, y, 4, 0, 7); c.fillStyle = INK; c.fill(); }
    } else {
      line(c, -26, -400, -20, -205, 4); line(c, 26, -400, 20, -205, 4);
    }
  } else if (ch.outfit === 'tshirt' || ch.outfit === 'sweater') {
    c.beginPath(); c.arc(0, -404, 22, 0.1 * Math.PI, 0.9 * Math.PI); c.lineWidth = 4; c.strokeStyle = INK; c.stroke();
  } else if (ch.outfit === 'apron') {
    rr(c, -46, -370, 92, 165, 14); fillStroke(c, ch.inner || '#ffffff', 4);
  } else if (ch.outfit === 'uniform') {
    poly(c, [[-26, -400], [26, -400], [0, -350]], '#dfe7f5', 4);
    rr(c, 22, -360, 28, 26, 4); fillStroke(c, '#f2c94c', 3);
  }
  // shirt design
  if (ch.design === 'heart') { c.save(); c.translate(0, -300); c.scale(1.4, 1.4); c.beginPath(); c.moveTo(0, 8); c.bezierCurveTo(-18, -6, -8, -20, 0, -10); c.bezierCurveTo(8, -20, 18, -6, 0, 8); fillStroke(c, ch.designColor || '#ff6b8b', 3); c.restore(); }
  if (ch.design === 'star') { const p = []; for (let i = 0; i < 10; i++) { const r = i % 2 ? 9 : 22, a = i * Math.PI / 5 - Math.PI / 2; p.push([Math.cos(a) * r, -300 + Math.sin(a) * r]); } poly(c, p, ch.designColor || '#ffd43b', 3.5); }
  if (ch.design === 'bolt') poly(c, [[6, -330], [-14, -296], [0, -296], [-6, -266], [16, -304], [2, -304]], ch.designColor || '#ffd43b', 3.5);
  if (ch.design === 'code') { rr(c, -26, -322, 52, 36, 6); fillStroke(c, '#1f2937', 3); c.font = '900 18px Poppins'; c.fillStyle = '#69db7c'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('</>', 0, -303); }
  c.restore();
}

function drawLegs(c, ch, walk) {
  const sw = Math.sin(walk) * 16;
  const legC = ch.outfit === 'dress' ? ch.skin : ch.pants;
  for (const sx of [-1, 1]) {
    const dx = sx * sw * 0.5, lift = Math.max(0, sx * Math.sin(walk)) * 10;
    tube(c, [[sx * 25, -212], [sx * 25 + dx, -26 - lift]], 40, legC);
    // shoe
    rr(c, sx * 25 + dx - 26 + sx * 6, -34 - lift, 52, 28, 13); fillStroke(c, ch.shoes, 4.5);
    if (ch.shoes === '#ffffff' || ch.shoes === '#f5f5f5') { line(c, sx * 25 + dx - 18 + sx * 6, -10 - lift, sx * 25 + dx + 18 + sx * 6, -10 - lift, 4, '#9aa3b2'); }
  }
  if (ch.outfit !== 'dress') { rr(c, -56, -232, 112, 40, 14); fillStroke(c, legC, LW); }
  if (ch.outfit === 'dress') poly(c, [[-62, -230], [62, -230], [92, -140], [-92, -140]], ch.top);
}

// full character. st = {x, y, s, pose, emo, look, talk, sweat, rot, walk, sit, held, alpha}
export function drawCharacter(c, ch, st, t) {
  const age = ch.age || 'adult';
  const k = (st.s || 1) * (age === 'kid' ? 0.8 : age === 'baby' ? 0.5 : age === 'teen' ? 0.92 : 1) * (ch.scale || 1);
  const headK = age === 'kid' ? 1.22 : age === 'baby' ? 1.75 : 1;
  c.save();
  c.translate(st.x, st.y);
  if (!st.noShadow && !st.rot) shadow(c, 0, -4, 78 * k, 12 * k, 0.16);
  c.scale(k * (st.flip ? -1 : 1), k);
  if (st.rot) c.rotate(st.rot * D2R);
  const walking = st.walk != null;
  const bob = walking ? Math.abs(Math.sin(st.walk)) * -8 : Math.sin(t * 2.1 + ch.seed) * 1.5;
  const breathe = 1 + Math.sin(t * 2.1 + ch.seed) * 0.008;
  c.translate(0, bob);
  if (st.sit) c.translate(0, 110);
  const pose = POSES[st.pose] || POSES.idle;
  let pl = pose[0].slice(), pr = pose[1].slice();
  if (st.pose === 'wave') pr[1] += Math.sin(t * 9) * 18;
  if (st.pose === 'cheer') pr[1] += Math.sin(t * 10) * 14;
  if (walking) { pl = [8 - Math.sin(st.walk) * 14, -6]; pr = [8 + Math.sin(st.walk) * 14, -6]; }
  // head transform (big-head for kids / babies)
  const headT = () => { c.translate(0, -400); c.scale(headK, headK); c.translate(0, 400 + (headK - 1) * 40); };
  c.save(); headT(); drawHairBack(c, ch); c.restore();
  if (!st.sit && age !== 'baby') drawLegs(c, ch, walking ? st.walk : 0);
  if (age === 'baby') {
    rr(c, -52, -360, 104, 160, 40); fillStroke(c, ch.top);
  } else {
    drawTorso(c, ch, breathe);
  }
  // neck + head
  rr(c, -13, -418, 26, 24, 6); fillStroke(c, ch.skin, 4);
  c.save(); headT();
  ellipse(c, -60, -470, 11, 15, ch.skin, 4); ellipse(c, 60, -470, 11, 15, ch.skin, 4);
  rr(c, -60, -546, 120, 138, 50); fillStroke(c, ch.skin);
  drawFace(c, ch, st, t);
  drawHairFront(c, ch);
  if (st.sweat) drawSweat(c, t);
  c.restore();
  // arms on top of torso
  const held = st.held ? HELD[st.held] : null;
  if (age === 'baby') { tube(c, [[-46, -330], [-70, -280]], 26, ch.top); tube(c, [[46, -330], [70, -280]], 26, ch.top); circle(c, -72, -276, 12, ch.skin, 4); circle(c, 72, -276, 12, ch.skin, 4); }
  else { drawArm(c, -1, pl, ch, st.heldL ? HELD[st.heldL] : null); drawArm(c, 1, pr, ch, held); }
  c.restore();
}

// small objects held in the right hand
const HELD = {
  phone: (c, x, y) => { rr(c, x - 12, y - 38, 26, 44, 6); fillStroke(c, '#2b2f3a', 4); rr(c, x - 7, y - 33, 16, 30, 3); fillStroke(c, '#8fd3ff', 0); },
  spoon: (c, x, y, s) => { line(c, x, y, x + s * 60, y - 8, 6, '#c9ced6'); ellipse(c, x + s * 70, y - 9, 14, 8, '#dfe3ea', 3.5); },
  glass: (c, x, y) => { poly(c, [[x - 18, y - 70], [x + 18, y - 70], [x + 4, y - 40], [x - 4, y - 40]], '#f8e7a1', 3.5); line(c, x, y - 40, x, y - 10, 4); line(c, x - 12, y - 8, x + 12, y - 8, 4); },
  paper: (c, x, y) => { rr(c, x - 22, y - 56, 46, 60, 4); fillStroke(c, '#ffffff', 4); line(c, x - 12, y - 40, x + 12, y - 40, 3, '#9aa3b2'); line(c, x - 12, y - 28, x + 12, y - 28, 3, '#9aa3b2'); },
  money: (c, x, y) => { rr(c, x - 30, y - 30, 60, 34, 4); fillStroke(c, '#8ce99a', 4); c.beginPath(); c.arc(x, y - 13, 8, 0, 7); c.strokeStyle = '#2b8a3e'; c.lineWidth = 3; c.stroke(); },
  usb: (c, x, y) => { rr(c, x - 9, y - 50, 18, 40, 4); fillStroke(c, '#1f1f24', 4); rr(c, x - 6, y - 62, 12, 14, 2); fillStroke(c, '#c9ced6', 3); },
  key: (c, x, y) => { circle(c, x, y - 40, 10, '#ffd43b', 3.5); line(c, x, y - 30, x, y - 4, 5, '#c99a1a'); },
  flower: (c, x, y) => { line(c, x, y, x, y - 60, 5, '#2b8a3e'); circle(c, x, y - 66, 13, '#ff8fab', 3.5); },
  gift: (c, x, y) => { rr(c, x - 26, y - 52, 52, 46, 4); fillStroke(c, '#ff6b6b', 4); line(c, x, y - 52, x, y - 6, 6, '#ffd43b'); },
  bag: (c, x, y) => { rr(c, x - 28, y + 4, 56, 60, 8); fillStroke(c, '#c08552', 4); c.beginPath(); c.arc(x, y + 6, 14, Math.PI, 0); c.lineWidth = 4; c.strokeStyle = INK; c.stroke(); },
  coffee: (c, x, y) => { rr(c, x - 16, y - 48, 32, 42, 6); fillStroke(c, '#ffffff', 4); rr(c, x - 16, y - 36, 32, 14, 2); fillStroke(c, '#c08552', 0); },
  knife: (c, x, y) => { line(c, x, y, x, y - 16, 8, '#6b4226'); poly(c, [[x - 5, y - 16], [x + 5, y - 16], [x, y - 70]], '#dfe3ea', 3); },
  letter: (c, x, y) => { rr(c, x - 30, y - 46, 60, 40, 3); fillStroke(c, '#fff8e6', 4); c.beginPath(); c.moveTo(x - 30, y - 46); c.lineTo(x, y - 24); c.lineTo(x + 30, y - 46); c.lineWidth = 3; c.strokeStyle = INK; c.stroke(); },
};

// cast entry -> resolved character look
export function resolveLook(id, spec, idx) {
  const d = spec || {};
  const skin = SKIN[d.skin] || d.skin || SKIN.fair;
  let seed = 0; for (const ch of id) seed = (seed * 31 + ch.charCodeAt(0)) >>> 0;
  return {
    id, seed, skin,
    age: d.age || 'adult',
    hair: d.hair || (d.gender === 'f' ? 'bun' : 'short'),
    hairColor: d.hairColor || '#6b4226',
    outfit: d.outfit || 'hoodie',
    top: d.top || '#4a7fd6',
    inner: d.inner, tie: d.tie, tieColor: d.tieColor,
    pants: d.pants || '#2e3a5c',
    shoes: d.shoes || '#ffffff',
    sleeves: d.sleeves,
    glasses: !!d.glasses, glassesColor: d.glassesColor,
    beard: !!d.beard, mustache: !!d.mustache, beardColor: d.beardColor,
    design: d.design, designColor: d.designColor,
    capColor: d.capColor,
    scale: d.scale || 1,
  };
}
