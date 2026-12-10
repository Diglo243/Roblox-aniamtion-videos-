// Cut-out cartoon characters: big round head, trapezoid body, noodle arms with round hands.
// Local space: origin between the feet, y grows downwards (canvas), 1 unit = 1 px at scale 1.
'use strict';

const AGES = {
  adult:   { leg: 165, torso: 168, R: 92, tw: 168, armW: 34, legW: 40, hand: 21 },
  teen:    { leg: 150, torso: 150, R: 90, tw: 156, armW: 32, legW: 38, hand: 20 },
  preteen: { leg: 124, torso: 132, R: 88, tw: 146, armW: 31, legW: 37, hand: 20 },
  kid:     { leg: 98,  torso: 114, R: 86, tw: 136, armW: 30, legW: 36, hand: 19 },
  small:   { leg: 72,  torso: 94,  R: 80, tw: 122, armW: 28, legW: 34, hand: 18 },
  baby:    { leg: 0,   torso: 0,   R: 64, tw: 120, armW: 20, legW: 20, hand: 14 },
};
function charHeight(app) { const a = AGES[app.age || 'adult']; return app.age === 'baby' ? 2 * a.R + 70 : a.leg + a.torso + a.R * 1.75; }

// arm poses: [upper angle from vertical (outward +), elbow bend (forearm folds inward +)]
const POSES = {
  idle:      { L: [0.16, 0.12], R: [0.16, 0.12] },
  relaxed:   { L: [0.22, 0.25], R: [0.22, 0.25] },
  hips:      { L: [0.75, 1.95], R: [0.75, 1.95] },
  cross:     { L: [0.42, 2.25], R: [0.42, 2.05] },
  shrug:     { L: [0.95, -0.95], R: [0.95, -0.95] },
  cheer:     { L: [2.6, 0.12], R: [2.6, 0.12] },
  wave:      { L: [0.16, 0.12], R: [2.35, 0.35], osc: { R: [0, 0.38, 11] } },
  waveBoth:  { L: [2.35, 0.35], R: [2.35, 0.35], osc: { L: [0, 0.38, 11], R: [0, -0.38, 11] } },
  raise:     { L: [0.16, 0.12], R: [2.75, 0.05] },
  raiseWave: { L: [0.16, 0.12], R: [2.7, 0.1], osc: { R: [0.18, 0, 8] } },
  point:     { L: [0.16, 0.12], R: [1.45, 0.0] },
  pointL:    { L: [1.45, 0.0], R: [0.16, 0.12] },
  pointUp:   { L: [0.16, 0.12], R: [0.55, 2.75] },   // finger up next to the face ("techniquement")
  face:      { L: [0.45, 2.75], R: [0.45, 2.75] },   // hands on cheeks
  think:     { L: [0.4, 2.0], R: [0.38, 2.7] },
  phone:     { L: [0.16, 0.12], R: [0.45, 2.95] },   // phone at the ear
  phoneLook: { L: [0.35, 1.95], R: [0.35, 1.95] },   // looking at a phone held in front
  hold:      { L: [0.3, 1.55], R: [0.3, 1.55] },     // carry something in front
  holdUp:    { L: [0.55, 1.75], R: [0.55, 1.75] },   // carry something high (big cake)
  holdOut:   { L: [1.05, 0.55], R: [1.05, 0.55] },   // a plate in each hand, arms out
  explain:   { L: [0.6, 1.2], R: [0.75, 0.9], osc: { L: [0.12, 0.2, 3.2], R: [-0.1, 0.25, 2.7] } },
  clap:      { L: [0.42, 1.75], R: [0.42, 1.75], osc: { L: [0, 0.22, 14], R: [0, 0.22, 14] } },
  laugh:     { L: [0.35, 2.2], R: [0.35, 2.2] },     // hands on belly
  fist:      { L: [0.5, 1.6], R: [0.5, 1.6] },       // angry fists
  writeIcing:{ L: [0.3, 1.45], R: [0.6, 1.25], osc: { R: [0.12, 0.1, 5] } },
  blow:      { L: [0.25, 0.4], R: [0.25, 0.4] },
};

const EXPR = {
  neutral:   { eyes: 'open', brows: 0, mouth: 'smallSmile' },
  happy:     { eyes: 'open', brows: 0.15, mouth: 'smile' },
  joy:       { eyes: 'happy', brows: 0.25, mouth: 'open' },
  laugh:     { eyes: 'squint', brows: 0.3, mouth: 'open' },
  surprised: { eyes: 'wide', brows: 0.55, mouth: 'o' },
  shock:     { eyes: 'shock', brows: 0.7, mouth: 'O' },
  sad:       { eyes: 'open', brows: -0.4, browsTilt: 'sad', mouth: 'frown' },
  angry:     { eyes: 'open', brows: -0.25, browsTilt: 'angry', mouth: 'grit' },
  annoyed:   { eyes: 'half', brows: -0.1, mouth: 'flat' },
  deadpan:   { eyes: 'half', brows: 0, mouth: 'flat' },
  confused:  { eyes: 'open', brows: 0, browsTilt: 'confused', mouth: 'wavy' },
  proud:     { eyes: 'closed', brows: 0.3, mouth: 'smirk' },
  smug:      { eyes: 'half', brows: 0.1, mouth: 'smirk' },
  blow:      { eyes: 'closed', brows: 0.1, mouth: 'blow', puff: true },
  teary:     { eyes: 'sparkle', brows: -0.2, browsTilt: 'sad', mouth: 'wobble', tears: true },
  desperate: { eyes: 'wide', brows: -0.3, browsTilt: 'sad', mouth: 'open', sweat: true },
  excited:   { eyes: 'sparkle', brows: 0.35, mouth: 'open' },
  sweet:     { eyes: 'happy', brows: 0.2, mouth: 'smile' },
  tired:     { eyes: 'half', brows: -0.25, browsTilt: 'sad', mouth: 'flat' },
  sleep:     { eyes: 'closed', brows: 0, mouth: 'flat' },
  worried:   { eyes: 'open', brows: -0.3, browsTilt: 'sad', mouth: 'wavy', sweat: true },
  awkward:   { eyes: 'open', brows: -0.2, browsTilt: 'sad', mouth: 'flatSmile', sweat: true },
};

function poseAngles(name, t, seed) {
  const p = POSES[name] || POSES.idle;
  const out = { L: p.L.slice(), R: p.R.slice() };
  if (p.osc) for (const s of ['L', 'R']) if (p.osc[s]) {
    const [a, b, f] = p.osc[s]; const w = Math.sin(t * f + seed);
    out[s][0] += a * w; out[s][1] += b * w;
  }
  return out;
}

// blended arm angles across a pose timeline with smooth transitions
function armState(actor, t) {
  const keys = actor.pose || [[0, 'idle']];
  const st = stepTrack(keys, t);
  const seed = (actor._seed || 0);
  const cur = poseAngles(st.v, t, seed);
  const TR = 0.24;
  if (st.since < TR && st.prev !== st.v) {
    const prev = poseAngles(st.prev, t, seed); const u = ease(st.since / TR);
    for (const s of ['L', 'R']) for (let i = 0; i < 2; i++) cur[s][i] = lerp(prev[s][i], cur[s][i], u);
    // a tiny overshoot so pose changes feel alive
    const ov = Math.sin(clamp01(st.since / (TR * 1.6)) * Math.PI) * 0.06;
    cur.L[0] += ov; cur.R[0] += ov;
  }
  return { arms: cur, pose: st.v, since: st.since };
}

function talkOpen(actor, t) {
  const w = inWindows(actor.talk, t);
  if (!w) return 0;
  const s = actor._seed || 0;
  const k = Math.abs(Math.sin((t - w[0]) * 15.5 + s)) * (0.55 + 0.45 * noise1(t * 9, s));
  const fade = Math.min(1, (t - w[0]) / 0.06, (w[1] - t) / 0.06);
  return k * fade;
}

function blinking(actor, t) {
  const s = actor._seed || 0; const period = 2.6 + (s % 1.7);
  const ph = (t + s * 1.37) % period;
  return ph < 0.13 ? Math.sin(ph / 0.13 * Math.PI) : 0;
}

// ---------------------------------------------------------------------------
function drawCharacter(c, actor, app, t, extra = {}) {
  const A = AGES[app.age || 'adult'];
  const s = actor._seed || 0;
  const expr = EXPR[stepTrack(actor.expr || 'neutral', t).v] || EXPR.neutral;
  const exprName = stepTrack(actor.expr || 'neutral', t).v;
  const { arms, pose } = armState(actor, t);
  const breath = Math.sin(t * 2 * Math.PI / 3.0 + s);
  const sway = Math.sin(t * 1.25 + s * 2.1) * 0.012;
  // walking
  const wk = extra.walk || { moving: 0, phase: 0 };
  const ph = wk.phase;
  const wAmt = wk.moving;
  let bob = -Math.abs(Math.sin(ph)) * 9 * wAmt;
  let rock = Math.sin(ph) * 0.06 * wAmt;
  // laughing / jumping bounce
  if (exprName === 'laugh') { bob += -Math.abs(Math.sin(t * 13 + s)) * 7; rock += Math.sin(t * 6.5 + s) * 0.03; }
  if (actor.hop) { const w = inWindows(actor.hop, t); if (w) bob -= Math.sin(clamp01((t - w[0]) / (w[1] - w[0])) * Math.PI) * 70; }
  if (pose === 'cheer' || pose === 'raiseWave') bob += -Math.abs(Math.sin(t * 7 + s)) * 8;
  if (actor.groove) bob += -Math.abs(Math.sin(t * 7.2)) * 6;

  c.save();
  // ground shadow
  if (!actor.headOnly) { c.fillStyle = 'rgba(60,40,30,0.16)';
  c.beginPath(); c.ellipse(0, 4, A.tw * 0.62, 16, 0, 0, Math.PI * 2); c.fill(); }
  c.translate(0, bob);

  if (app.kind === 'brain') { drawBrain(c, app, actor, t, expr, exprName, breath, pose, arms); c.restore(); return; }
  if (actor.headOnly) {
    const R0 = A.R; const look = track(actor.look, t) || 0;
    const tilt = (track(actor.tilt, t) || 0) + Math.sin(t * 0.9 + s * 3.1) * 0.04;
    c.translate(0, -R0 - breath * 4); c.rotate(tilt);
    drawHead(c, R0, app, actor, t, expr, exprName, look); c.restore(); return;
  }
  if (app.age === 'baby') { drawBaby(c, A, app, actor, t, expr, exprName, breath); c.restore(); return; }

  const hipY = -A.leg, topY = hipY - A.torso;
  c.rotate(rock + sway * 0.5);
  // ---- legs
  const legGap = A.tw * 0.21;
  const lift = 26 * wAmt;
  for (const side of [-1, 1]) {
    const lf = Math.max(0, Math.sin(ph + (side < 0 ? 0 : Math.PI))) * lift;
    const hx = side * legGap, fx = side * (legGap + 2) + Math.sin(ph + (side < 0 ? 0 : Math.PI)) * 6 * wAmt;
    const knee = [hx + side * lf * 0.35, hipY + A.leg * 0.5 - lf * 0.4];
    const ank = [fx, -14 - lf];
    limb(c, [[hx, hipY + 6], knee, ank], A.legW, app.pants || '#3b4a7a');
    // shoe
    c.save(); c.translate(ank[0] + side * 5, ank[1] + 8);
    c.beginPath(); c.moveTo(-26, 6); c.quadraticCurveTo(-26, -14, 0, -15); c.quadraticCurveTo(26, -14, 27, 6); c.closePath();
    fillStroke(c, app.shoes || '#5b3b2a', 5);
    c.restore();
  }
  // pelvis
  c.beginPath(); rrPath(c, -A.tw * 0.44, hipY - 12, A.tw * 0.88, 34, 12); fillStroke(c, app.pants || '#3b4a7a', LW);
  if (app.dress) {
    const skL = A.leg * 0.5;
    c.beginPath(); c.moveTo(-A.tw * 0.47, hipY - 10); c.lineTo(A.tw * 0.47, hipY - 10);
    c.lineTo(A.tw * 0.6, hipY + skL); c.quadraticCurveTo(0, hipY + skL + 10, -A.tw * 0.6, hipY + skL); c.closePath();
    fillStroke(c, app.pants, LW);
  }
  // ---- torso (breathing)
  c.save();
  c.translate(0, hipY); c.scale(1, 1 + breath * 0.012); c.translate(0, -hipY);
  const tw = A.tw, bw = A.tw * 1.05;
  const torsoPath = () => {
    c.beginPath();
    c.moveTo(-tw / 2 + 26, topY);
    c.lineTo(tw / 2 - 26, topY); c.quadraticCurveTo(tw / 2, topY, tw / 2 + 2, topY + 30);
    c.lineTo(bw / 2, hipY - 4); c.quadraticCurveTo(bw / 2, hipY + 8, bw / 2 - 14, hipY + 8);
    c.lineTo(-bw / 2 + 14, hipY + 8); c.quadraticCurveTo(-bw / 2, hipY + 8, -bw / 2, hipY - 4);
    c.lineTo(-tw / 2 - 2, topY + 30); c.quadraticCurveTo(-tw / 2, topY, -tw / 2 + 26, topY); c.closePath();
  };
  torsoPath();
  fillStroke(c, vgrad(c, topY, hipY + 8, shade(app.shirt, 0.06), shade(app.shirt, -0.1)), LW);
  c.save(); torsoPath(); c.clip(); drawShirtDesign(c, app, A, topY, hipY, tw); c.restore();
  torsoPath(); fillStroke(c, null, LW);
  c.restore();
  // ---- head (drawn before arms so hands can reach the face)
  const headCY = topY - A.R * 0.74 - breath * 2.2;
  const look = track(actor.look, t) || 0;
  const tilt = (track(actor.tilt, t) || 0) + Math.sin(t * 0.9 + s * 3.1) * 0.03 + (exprName === 'confused' ? 0.12 : 0) + (actor.groove ? Math.sin(t * 7.2) * 0.08 : 0);
  const blowCheeks = expr.puff;
  c.save();
  c.translate(0, headCY + A.R * 0.7); c.rotate(tilt - sway * 0.6); c.translate(0, -A.R * 0.7);
  drawHead(c, A.R, app, actor, t, expr, exprName, look);
  c.restore();
  // ---- arms
  const shY = topY + A.armW * 0.55;
  const L = A.torso * 0.96, up = L * 0.5, fo = L * 0.5;
  const hands = {};
  for (const side of [-1, 1]) {
    const key = side < 0 ? 'L' : 'R';
    let [a1, a2] = arms[key];
    if (wAmt > 0 && (pose === 'idle' || pose === 'relaxed')) a1 += Math.sin(ph + (side < 0 ? Math.PI : 0)) * 0.32 * wAmt;
    a1 += breath * 0.015;
    const sx = side * (tw / 2 - A.armW * 0.32), sy = shY;
    const el = [sx + side * Math.sin(a1) * up, sy + Math.cos(a1) * up];
    const fa = a1 - a2;
    const hd = [el[0] + side * Math.sin(fa) * fo, el[1] + Math.cos(fa) * fo];
    hands[key] = hd;
    const sleeve = app.sleeves || 'long';
    if (sleeve === 'short') {
      limb(c, [[sx, sy], el, hd], A.armW * 0.92, app.skin);
      const se = [lerp(sx, el[0], 0.78), lerp(sy, el[1], 0.78)];
      limb(c, [[sx, sy], se], A.armW * 1.12, app.sleeveColor || app.shirt);
    } else {
      limb(c, [[sx, sy], el, hd], A.armW, app.sleeveColor || app.shirt);
    }
    const held = actor.holdItems && stepTrack(actor.holdItems, t).v;
    if (held && held[key]) drawHeld(c, held[key], hd, side, t, A);
    ell(c, hd[0], hd[1], A.hand, A.hand, app.skin, 5);
  }
  const heldBoth = actor.holdItems && stepTrack(actor.holdItems, t).v;
  if (heldBoth && heldBoth.both) {
    const m = [(hands.L[0] + hands.R[0]) / 2, (hands.L[1] + hands.R[1]) / 2];
    drawHeld(c, heldBoth.both, m, 0, t, A);
    ell(c, hands.L[0], hands.L[1], A.hand, A.hand, app.skin, 5); ell(c, hands.R[0], hands.R[1], A.hand, A.hand, app.skin, 5);
  }
  c.restore();
}

function drawShirtDesign(c, app, A, topY, hipY, tw) {
  const d = app.design || 'plain';
  const mid = (topY + hipY) / 2;
  const dark = shade(app.shirt, -0.22);
  if (d === 'hoodie' || d === 'bolt') {
    // hood collar
    c.fillStyle = shade(app.shirt, -0.12);
    c.beginPath(); c.ellipse(0, topY + 2, tw * 0.36, 26, 0, 0, Math.PI); c.fill();
    line(c, [[-tw * 0.36, topY + 2], [0, topY + 26], [tw * 0.36, topY + 2]], 4, OL);
    // strings
    line(c, [[-14, topY + 20], [-16, topY + 62]], 5, app.trim || '#fff'); line(c, [[14, topY + 20], [16, topY + 62]], 5, app.trim || '#fff');
    // pocket
    c.beginPath(); c.moveTo(-tw * 0.3, hipY - 6); c.lineTo(-tw * 0.22, mid + 18); c.lineTo(tw * 0.22, mid + 18); c.lineTo(tw * 0.3, hipY - 6);
    c.lineWidth = 4; c.strokeStyle = dark; c.stroke();
    // cuff band
    c.fillStyle = shade(app.shirt, -0.12); c.fillRect(-tw, hipY - 8, tw * 2, 20);
    if (d === 'bolt') {
      const b = [[8, topY + 30], [-22, mid + 2], [-2, mid + 2], [-12, mid + 30], [22, mid - 8], [2, mid - 8], [14, topY + 30]];
      const sc = 0.95; poly(c, b.map(p => [p[0] * sc, p[1]]), app.trim || '#ffd23f', 4);
    }
  } else if (d === 'buttons' || d === 'cardigan') {
    if (d === 'cardigan') { c.fillStyle = '#fff6ea'; c.beginPath(); c.moveTo(-18, topY); c.lineTo(18, topY); c.lineTo(8, hipY + 8); c.lineTo(-8, hipY + 8); c.fill(); }
    line(c, [[0, topY + 10], [0, hipY + 6]], 4, dark);
    for (let i = 0; i < 4; i++) ell(c, d === 'cardigan' ? 12 : 9, topY + 34 + i * (hipY - topY - 40) / 4, 5, 5, app.trim || '#fff3d6', 2.5);
    // collar
    poly(c, [[-30, topY - 2], [0, topY + 16], [-6, topY + 26], [-34, topY + 12]], app.collar || '#fffaf0', 3.5);
    poly(c, [[30, topY - 2], [0, topY + 16], [6, topY + 26], [34, topY + 12]], app.collar || '#fffaf0', 3.5);
    c.fillStyle = shade(app.shirt, -0.1); c.fillRect(-tw, hipY - 6, tw * 2, 16);
  } else if (d === 'plaid') {
    c.globalAlpha = 0.28; c.fillStyle = shade(app.shirt, -0.45);
    for (let x = -tw; x < tw; x += 34) c.fillRect(x, topY, 9, hipY - topY + 20);
    for (let y = topY + 14; y < hipY + 10; y += 34) c.fillRect(-tw, y, tw * 2, 9);
    c.globalAlpha = 1;
    poly(c, [[-28, topY - 2], [0, topY + 18], [-8, topY + 28], [-32, topY + 12]], shade(app.shirt, -0.1), 3.5);
    poly(c, [[28, topY - 2], [0, topY + 18], [8, topY + 28], [32, topY + 12]], shade(app.shirt, -0.1), 3.5);
    for (let i = 0; i < 3; i++) ell(c, 0, topY + 40 + i * 38, 4, 4, '#fff', 2);
  } else if (d === 'stripes') {
    c.fillStyle = app.trim || '#2c4a8a';
    for (let y = topY + 20; y < hipY + 10; y += 26) c.fillRect(-tw, y, tw * 2, 11);
  } else if (d === 'leather') {
    poly(c, [[-34, topY - 2], [0, topY + 22], [-12, topY + 34], [-40, topY + 14]], app.trim || '#e53935', 3.5);
    poly(c, [[34, topY - 2], [0, topY + 22], [12, topY + 34], [40, topY + 14]], app.trim || '#e53935', 3.5);
    line(c, [[4, topY + 24], [4, hipY + 6]], 4, '#888');
  } else if (d === 'heart') {
    c.beginPath(); c.ellipse(0, topY + 6, 30, 12, 0, 0, Math.PI); c.lineWidth = 4; c.strokeStyle = dark; c.stroke();
    const y = mid - 4; c.beginPath(); c.moveTo(0, y + 18); c.bezierCurveTo(-30, y - 4, -14, y - 22, 0, y - 8); c.bezierCurveTo(14, y - 22, 30, y - 4, 0, y + 18);
    fillStroke(c, app.trim || '#ff5d8f', 3.5);
  } else if (d === 'tee' || d === 'plain') {
    c.beginPath(); c.ellipse(0, topY + 4, 32, 14, 0, 0, Math.PI); c.lineWidth = 4; c.strokeStyle = dark; c.stroke();
  }
  // soft side shading
  c.fillStyle = 'rgba(0,0,0,0.06)'; c.fillRect(tw * 0.28, topY, tw, hipY - topY + 20);
}

// ---------------------------------------------------------------------------
function drawHead(c, R, app, actor, t, expr, exprName, look) {
  const hair = app.hair || { style: 'short', color: '#4a2e1f' };
  drawHairBack(c, R, hair, look);
  // head
  c.beginPath(); c.ellipse(0, 0, R, R * 0.96, 0, 0, Math.PI * 2);
  fillStroke(c, app.skin, LW);
  // ears for short hair styles
  drawFace(c, R, app, actor, t, expr, exprName, look);
  drawHairFront(c, R, hair, look, app);
  if (app.glasses) {
    const tx = look * R * 0.2;
    c.lineWidth = 5; c.strokeStyle = app.glassesColor || '#3a2a22';
    for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * R * 0.34 + tx, R * 0.1, R * 0.2, R * 0.18, 0, 0, Math.PI * 2); c.stroke(); }
    line(c, [[-R * 0.14 + tx, R * 0.06], [R * 0.14 + tx, R * 0.06]], 4, app.glassesColor || '#3a2a22');
  }
  if (app.hat === 'headphones') {
    c.beginPath(); c.arc(0, -R * 0.05, R * 1.08, Math.PI * 1.08, Math.PI * 1.92); c.lineWidth = R * 0.16 + LW * 2; c.strokeStyle = OL; c.stroke();
    c.lineWidth = R * 0.16; c.strokeStyle = app.hatColor || '#ff5d8f'; c.stroke();
    for (const sd of [-1, 1]) { rect(c, sd * R * 1.02 - R * 0.17, -R * 0.2, R * 0.34, R * 0.5, R * 0.14, app.hatColor || '#ff5d8f', 5); ell(c, sd * R * 1.02, R * 0.05, R * 0.08, R * 0.12, '#ffffff', 3); }
  }
  if (app.hat === 'party') {
    c.save(); c.translate(R * 0.3, -R * 0.82); c.rotate(0.28);
    c.beginPath(); c.moveTo(-R * 0.34, 0); c.lineTo(0, -R * 0.95); c.lineTo(R * 0.34, 0); c.quadraticCurveTo(0, R * 0.12, -R * 0.34, 0);
    fillStroke(c, app.hatColor || '#ff5d8f', 5);
    c.save(); c.clip(); c.fillStyle = '#ffd23f';
    for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(0, -R * 0.95, R * (0.25 + i * 0.25), 0, Math.PI * 2); c.lineWidth = 9; c.strokeStyle = i % 2 ? '#fff' : '#ffd23f'; c.stroke(); }
    c.restore();
    c.beginPath(); c.moveTo(-R * 0.34, 0); c.lineTo(0, -R * 0.95); c.lineTo(R * 0.34, 0); c.quadraticCurveTo(0, R * 0.12, -R * 0.34, 0); fillStroke(c, null, 5);
    ell(c, 0, -R * 0.98, R * 0.1, R * 0.1, '#fff', 4);
    c.restore();
  }
}

function drawFace(c, R, app, actor, t, expr, exprName, look) {
  const tx = look * R * 0.2;
  const blink = blinking(actor, t);
  const kid = ['kid', 'small', 'preteen', 'baby'].includes(app.age);
  const er = kid ? 1.12 : 1.0;
  const ex = R * 0.34, ey = R * 0.1;
  // cheeks
  c.fillStyle = 'rgba(244,140,140,0.45)';
  const pr = expr.puff ? 1.9 : 1;
  for (const sd of [-1, 1]) { c.beginPath(); c.ellipse(sd * R * 0.55 + tx * 0.6, R * 0.42, R * 0.13 * pr, R * 0.08 * pr, 0, 0, Math.PI * 2); c.fill(); }
  if (expr.puff) { c.lineWidth = 3; c.strokeStyle = 'rgba(43,32,29,0.5)'; for (const sd of [-1, 1]) { c.beginPath(); c.arc(sd * R * 0.5 + tx, R * 0.42, R * 0.2, sd < 0 ? Math.PI * 0.6 : -Math.PI * 0.4, sd < 0 ? Math.PI * 1.3 : Math.PI * 0.3); c.stroke(); } }
  // beard
  if (app.beard) {
    c.save(); c.fillStyle = app.beardColor || 'rgba(90,60,35,0.45)';
    c.beginPath(); c.moveTo(-R * 0.86, R * 0.2); c.quadraticCurveTo(-R * 0.7, R * 0.95, 0, R * 0.96); c.quadraticCurveTo(R * 0.7, R * 0.95, R * 0.86, R * 0.2);
    c.quadraticCurveTo(R * 0.5, R * 0.55, 0 + tx, R * 0.36); c.quadraticCurveTo(-R * 0.5, R * 0.55, -R * 0.86, R * 0.2); c.fill(); c.restore();
  }
  // eyes
  let eyes = expr.eyes;
  for (const sd of [-1, 1]) {
    const x = sd * ex + tx, y = ey;
    const rx = R * 0.092 * er, ry = R * 0.13 * er;
    if (blink > 0.5 && !['closed', 'happy', 'squint'].includes(eyes)) { line(c, [[x - rx * 1.1, y + 2], [x, y + ry * 0.35], [x + rx * 1.1, y + 2]], 5); continue; }
    if (eyes === 'happy' || eyes === 'closed') {
      c.beginPath(); if (eyes === 'happy') c.arc(x, y + ry * 0.4, rx * 1.1, Math.PI * 1.1, Math.PI * 1.9); else c.arc(x, y - ry * 0.2, rx * 1.15, Math.PI * 0.15, Math.PI * 0.85);
      c.lineWidth = 6; c.strokeStyle = OL; c.lineCap = 'round'; c.stroke(); continue;
    }
    if (eyes === 'squint') { line(c, [[x - sd * rx * 1.2, y - ry * 0.6], [x + sd * rx * 0.9, y], [x - sd * rx * 1.2, y + ry * 0.6]], 6); continue; }
    if (eyes === 'shock') {
      if (app.eyeStyle === 'sclera') { ell(c, x, y, R * 0.25 * er, R * 0.28 * er, '#fff', 5); ell(c, x + look * 4, y, rx * 0.5, ry * 0.4, OL, 0); continue; }
      ell(c, x, y, rx * 1.9, ry * 1.5, '#fff', 5); ell(c, x + look * 4, y, rx * 0.55, ry * 0.45, OL, 0); continue;
    }
    const k = eyes === 'wide' ? 1.22 : 1;
    if (app.eyeStyle === 'sclera') { // brand look: white eyeball + small pupil
      const sx = R * 0.2 * er * k, sy = R * 0.235 * er * k;
      ell(c, x, y, sx, sy, '#ffffff', 5);
      const px = x + look * sx * 0.35, py = y + sy * 0.12;
      ell(c, px, py, sx * 0.5, sy * 0.48, '#231816', 0);
      ell(c, px - sx * 0.16, py - sy * 0.18, sx * 0.17, sx * 0.17, '#fff', 0);
      if (app.lashes) { line(c, [[x + sd * sx * 0.7, y - sy * 0.75], [x + sd * sx * 1.2, y - sy * 1.05]], 4); }
      if (eyes === 'half') { c.save(); c.beginPath(); c.ellipse(x, y, sx, sy, 0, 0, Math.PI * 2); c.clip(); c.fillStyle = app.skin; c.fillRect(x - sx, y - sy, sx * 2, sy * 1.05); c.restore(); line(c, [[x - sx * 1.05, y + sy * 0.05], [x + sx * 1.05, y + sy * 0.05]], 5); }
      else if (blink > 0) { c.save(); c.beginPath(); c.ellipse(x, y, sx, sy, 0, 0, Math.PI * 2); c.clip(); c.fillStyle = app.skin; c.fillRect(x - sx, y - sy, sx * 2, sy * 2 * blink); c.restore(); }
      continue;
    }
    ell(c, x, y, rx * k, ry * k, '#231816', 0);
    // highlight
    ell(c, x - rx * 0.3 + look * 2, y - ry * 0.4, rx * 0.38 * k, rx * 0.38 * k, '#fff', 0);
    if (eyes === 'sparkle') { ell(c, x + rx * 0.35, y + ry * 0.35, rx * 0.2, rx * 0.2, '#fff', 0); }
    if (app.lashes) { line(c, [[x + sd * rx * 0.75, y - ry * 0.75], [x + sd * rx * 1.45, y - ry * 1.15]], 4); line(c, [[x + sd * rx * 1.0, y - ry * 0.35], [x + sd * rx * 1.6, y - ry * 0.55]], 4); }
    if (eyes === 'half') { // heavy lid
      c.fillStyle = app.skin; c.beginPath(); c.ellipse(x, y - ry * 0.55, rx * 1.35, ry * 0.75, 0, 0, Math.PI * 2); c.fill();
      line(c, [[x - rx * 1.25, y - ry * 0.05], [x + rx * 1.25, y - ry * 0.05]], 5);
    } else if (blink > 0) { c.fillStyle = app.skin; c.fillRect(x - rx * 1.3, y - ry * 1.2, rx * 2.6, ry * 2.4 * blink); }
  }
  // brows
  const by = -R * 0.16 - expr.brows * R * 0.14;
  for (const sd of [-1, 1]) {
    const x = sd * ex + tx; let inner = 0, outer = 0;
    if (expr.browsTilt === 'angry') { inner = R * 0.1; outer = -R * 0.04; }
    if (expr.browsTilt === 'sad') { inner = -R * 0.09; outer = R * 0.04; }
    if (expr.browsTilt === 'confused') { inner = sd < 0 ? -R * 0.06 : R * 0.05; outer = sd < 0 ? -R * 0.12 : R * 0.02; }
    line(c, [[x - sd * R * 0.1, by + inner], [x + sd * R * 0.11, by + outer]], R * 0.055, app.browColor || shade((app.hair || {}).color || '#3a2a22', -0.25));
  }
  // nose
  c.beginPath(); c.arc(tx * 1.2 + R * 0.02, R * 0.3, R * 0.05, -Math.PI * 0.3, Math.PI * 0.6); c.lineWidth = 4; c.strokeStyle = shade(app.skin, -0.35); c.stroke();
  // mouth
  const mx = tx * 1.1, my = R * 0.55;
  const open = talkOpen(actor, t);
  drawMouth(c, R, mx, my, expr.mouth, open);
  if (expr.tears || exprName === 'teary') {
    const tt = (t * 0.9) % 1;
    ell(c, -ex + tx - R * 0.05, ey + R * 0.2 + tt * R * 0.4, R * 0.04, R * 0.06, '#7fd0ff', 3);
  }
  if (expr.sweat) {
    c.save(); c.translate(R * 0.78, -R * 0.35 + Math.sin(t * 3) * 3);
    c.beginPath(); c.moveTo(0, -R * 0.14); c.quadraticCurveTo(R * 0.09, 0, 0, R * 0.05); c.quadraticCurveTo(-R * 0.09, 0, 0, -R * 0.14);
    fillStroke(c, '#9fe0ff', 4); c.restore();
  }
}

function drawMouth(c, R, x, y, type, open) {
  const dark = '#6e2626';
  if (open > 0.05) {
    if (['smile', 'open', 'smirk', 'wobble', 'flatSmile'].includes(type)) {
      const w = R * 0.2, h = R * (0.06 + 0.17 * open);
      c.beginPath(); c.moveTo(x - w, y - h * 0.15); c.quadraticCurveTo(x, y - h * 0.35, x + w, y - h * 0.15); c.quadraticCurveTo(x + w * 0.9, y + h, x, y + h); c.quadraticCurveTo(x - w * 0.9, y + h, x - w, y - h * 0.15);
      fillStroke(c, dark, 4.5);
      c.save(); c.clip(); ell(c, x, y + h, w * 0.6, h * 0.5, '#f27a86', 0); c.restore();
    } else if (type === 'grit' || type === 'frown') {
      const w = R * 0.17, h = R * (0.05 + 0.13 * open);
      c.beginPath(); rrPath(c, x - w, y - h / 2, w * 2, h, h * 0.45); fillStroke(c, dark, 4.5);
      c.fillStyle = '#fff'; c.fillRect(x - w * 0.8, y - h / 2 + 2, w * 1.6, Math.min(8, h * 0.3));
    } else {
      ell(c, x, y, R * 0.09, R * (0.04 + 0.11 * open), dark, 4.5);
    }
    return;
  }
  switch (type) {
    case 'smile': c.beginPath(); c.moveTo(x - R * 0.16, y - R * 0.02); c.quadraticCurveTo(x, y + R * 0.14, x + R * 0.16, y - R * 0.02); c.lineWidth = 5.5; c.strokeStyle = OL; c.lineCap = 'round'; c.stroke(); break;
    case 'smallSmile': c.beginPath(); c.moveTo(x - R * 0.1, y); c.quadraticCurveTo(x, y + R * 0.08, x + R * 0.1, y); c.lineWidth = 5; c.strokeStyle = OL; c.stroke(); break;
    case 'flatSmile': c.beginPath(); c.moveTo(x - R * 0.12, y); c.quadraticCurveTo(x, y + R * 0.03, x + R * 0.12, y - R * 0.02); c.lineWidth = 5; c.strokeStyle = OL; c.stroke(); break;
    case 'open': drawMouth(c, R, x, y, 'smile', 0.75); break;
    case 'o': ell(c, x, y + R * 0.02, R * 0.07, R * 0.09, dark, 4.5); break;
    case 'O': ell(c, x, y + R * 0.04, R * 0.12, R * 0.15, dark, 5); break;
    case 'blow': ell(c, x, y + R * 0.02, R * 0.05, R * 0.05, dark, 4); break;
    case 'flat': line(c, [[x - R * 0.11, y + R * 0.02], [x + R * 0.11, y + R * 0.02]], 5.5); break;
    case 'frown': c.beginPath(); c.moveTo(x - R * 0.13, y + R * 0.08); c.quadraticCurveTo(x, y - R * 0.06, x + R * 0.13, y + R * 0.08); c.lineWidth = 5.5; c.strokeStyle = OL; c.stroke(); break;
    case 'grit': c.beginPath(); rrPath(c, x - R * 0.15, y - R * 0.04, R * 0.3, R * 0.1, 6); fillStroke(c, '#fff', 4.5); line(c, [[x - R * 0.14, y + R * 0.01], [x + R * 0.14, y + R * 0.01]], 3); break;
    case 'wavy': line(c, [[x - R * 0.13, y + R * 0.02], [x - R * 0.05, y - R * 0.02], [x + R * 0.03, y + R * 0.03], [x + R * 0.12, y - R * 0.01]], 5); break;
    case 'smirk': c.beginPath(); c.moveTo(x - R * 0.12, y + R * 0.02); c.quadraticCurveTo(x + R * 0.04, y + R * 0.08, x + R * 0.16, y - R * 0.06); c.lineWidth = 5.5; c.strokeStyle = OL; c.stroke(); break;
    case 'wobble': line(c, [[x - R * 0.13, y], [x - R * 0.06, y + R * 0.05], [x, y + R * 0.02], [x + R * 0.06, y + R * 0.05], [x + R * 0.13, y]], 5); break;
  }
}

// ---- hair -------------------------------------------------------------------
function ellPt(R, th, k = 1.06) { return [Math.cos(th) * R * k, Math.sin(th) * R * 0.98 * k]; }
function capPoints(R, side, fringe, spikes = 0, k = 1.07) {
  // side: temple height (radians below horizontal, negative=above); fringe: points from right temple to left
  const pts = []; const a0 = Math.PI - side, a1 = 2 * Math.PI + side;
  const N = spikes ? spikes * 2 : 14;
  for (let i = 0; i <= N; i++) {
    const th = lerp(a0, a1, i / N);
    let kk = k; if (spikes && i % 2 === 1 && i !== 0 && i !== N) kk = k + 0.3 + 0.06 * Math.sin(i * 2.3);
    pts.push(ellPt(R, th, kk));
  }
  for (const f of fringe) pts.push([f[0] * R, f[1] * R]);
  return pts;
}
function drawHairBack(c, R, hair, look) {
  const col = hair.color; const st = hair.style;
  const tx = -look * R * 0.06;
  if (st === 'bob') blob(c, [[-R * 1.12 + tx, -R * 0.2], [-R * 0.95 + tx, -R * 0.95], [0 + tx, -R * 1.12], [R * 0.95 + tx, -R * 0.95], [R * 1.12 + tx, -R * 0.2], [R * 1.12 + tx, R * 0.72], [R * 0.6, R * 0.78], [-R * 0.6, R * 0.78], [-R * 1.12 + tx, R * 0.72]], col);
  if (st === 'long') blob(c, [[-R * 1.1, -R * 0.3], [-R * 0.9, -R * 1.0], [0, -R * 1.12], [R * 0.9, -R * 1.0], [R * 1.1, -R * 0.3], [R * 1.15, R * 1.35], [R * 0.5, R * 1.45], [-R * 0.5, R * 1.45], [-R * 1.15, R * 1.35]], col);
  if (st === 'bun') { ell(c, 0 + tx, -R * 1.05, R * 0.36, R * 0.32, col); }
  if (st === 'topbun') { ell(c, R * 0.15 + tx, -R * 1.08, R * 0.42, R * 0.36, col); }
  if (st === 'pigtails') { ell(c, -R * 1.02, -R * 0.15, R * 0.34, R * 0.32, col); ell(c, R * 1.02, -R * 0.15, R * 0.34, R * 0.32, col); }
  if (st === 'ponytail') { c.save(); c.translate(R * 0.85, -R * 0.55); c.rotate(0.5); blob(c, [[-R * 0.2, -R * 0.2], [R * 0.25, -R * 0.15], [R * 0.38, R * 0.6], [R * 0.12, R * 1.1], [-R * 0.12, R * 0.6]], col); c.restore(); }
  if (st === 'braids') { for (const sd of [-1, 1]) { for (let i = 0; i < 5; i++) ell(c, sd * R * 0.98, R * (0.25 + i * 0.26), R * 0.16, R * 0.15, col, 4.5); } }
  if (st === 'curly') { const pts = []; for (let i = 0; i < 18; i++) { const th = i / 18 * Math.PI * 2; const r = R * (1.28 + 0.07 * (i % 2)); pts.push([Math.cos(th) * r, Math.sin(th) * r * 0.95 - R * 0.12]); } blob(c, pts, col); }
}
function drawHairFront(c, R, hair, look, app) {
  const col = hair.color; const st = hair.style; const tx = look * R * 0.12;
  const F = (pts) => pts.map(p => [p[0] + tx / R * 0.6, p[1]]);
  let pts = null;
  switch (st) {
    case 'spiky': pts = capPoints(R, -0.02, F([[0.88, -0.2], [0.62, -0.42], [0.42, -0.3], [0.18, -0.48], [-0.05, -0.33], [-0.3, -0.5], [-0.52, -0.34], [-0.8, -0.38], [-0.95, -0.15]]), 7); break;
    case 'short': pts = capPoints(R, 0.0, F([[0.92, -0.18], [0.55, -0.5], [0.1, -0.45], [-0.3, -0.55], [-0.7, -0.4], [-0.95, -0.1]])); break;
    case 'side': pts = capPoints(R, 0.02, F([[0.95, -0.1], [0.75, -0.55], [0.2, -0.62], [-0.4, -0.35], [-0.85, -0.1]])); break;
    case 'buzz': pts = capPoints(R, -0.15, F([[0.92, -0.3], [0, -0.62], [-0.92, -0.3]]), 0, 1.03); break;
    case 'bob': pts = capPoints(R, 0.35, F([[1.0, 0.25], [0.78, -0.3], [0.35, -0.6], [0.05, -0.78], [-0.25, -0.55], [-0.7, -0.35], [-1.0, 0.25]])); break;
    case 'long': case 'ponytail': case 'pigtails': case 'braids': pts = capPoints(R, 0.2, F([[0.98, 0.1], [0.75, -0.35], [0.3, -0.6], [0.02, -0.72], [-0.3, -0.58], [-0.75, -0.38], [-0.98, 0.1]])); break;
    case 'bun': case 'topbun': pts = capPoints(R, 0.15, F([[1.0, 0.05], [0.7, -0.45], [0.05, -0.72], [-0.7, -0.45], [-1.0, 0.05]])); break;
    case 'curly': { const p = []; for (let i = 0; i <= 12; i++) { const th = Math.PI + i / 12 * Math.PI; const r = R * (1.12 + 0.06 * (i % 2)); p.push([Math.cos(th) * r, Math.sin(th) * r - R * 0.04]); } p.push([R * 0.9, -R * 0.4], [R * 0.5, -R * 0.55], [0, -R * 0.48], [-R * 0.5, -R * 0.55], [-R * 0.9, -R * 0.4]); pts = p; break; }
    case 'cap': pts = capPoints(R, -0.05, F([[0.92, -0.25], [0, -0.4], [-0.92, -0.25]])); break;
    case 'babytuft': c.beginPath(); c.moveTo(-R * 0.1, -R * 0.9); c.quadraticCurveTo(-R * 0.05, -R * 1.25, R * 0.2, -R * 1.15); c.quadraticCurveTo(0, -R * 1.05, R * 0.06, -R * 0.92); fillStroke(c, col, 5); return;
    case 'bald': return;
  }
  if (pts) { c.beginPath(); blobPath(c, pts, true); fillStroke(c, col, LW); }
  if (st === 'cap') { // baseball cap
    const capc = hair.capColor || '#2e7d4f';
    c.beginPath(); c.ellipse(0, -R * 0.42, R * 1.02, R * 0.72, 0, Math.PI, 0); c.closePath(); fillStroke(c, capc, LW);
    c.beginPath(); c.ellipse(-R * 0.15 + tx, -R * 0.42, R * 1.15, R * 0.16, 0, 0, Math.PI * 2); fillStroke(c, shade(capc, -0.15), LW);
    ell(c, 0, -R * 1.12, R * 0.08, R * 0.06, shade(capc, -0.2), 4);
  }
  if (st === 'bun' || st === 'bob') line(c, [[tx * 0.6, -R * 1.0], [tx * 0.6 + R * 0.05, -R * 0.75]], 4, shade(col, -0.3));
}

// ---- held items -------------------------------------------------------------
function drawHeld(c, item, p, side, t, A) {
  const [x, y] = p;
  c.save(); c.translate(x, y);
  if (item === 'plate') {
    ell(c, 0, 8, 46, 14, '#ffffff', 5);
    poly(c, [[-26, 4], [18, 4], [-6, -34]], '#ffe0a8', 5);
    poly(c, [[-26, 4], [18, 4], [14, -6], [-22, -6]], '#ff9ec4', 0);
    ell(c, -6, -34, 7, 7, '#e53950', 4);
  } else if (item === 'phone') {
    c.rotate(side * 0.15); rect(c, -22, -40, 44, 76, 10, '#2b2b3a', 5); rect(c, -16, -32, 32, 56, 5, '#8fd3ff', 0);
  } else if (item === 'card') {
    c.rotate(side * -0.2); rect(c, -34, -46, 68, 48, 6, '#ffe36e', 5); ell(c, 0, -22, 9, 9, '#ff5d8f', 3);
  } else if (item === 'icing') {
    c.rotate(-0.6); poly(c, [[-18, -40], [18, -40], [4, 30], [-4, 30]], '#f5f5ff', 5); line(c, [[-12, -22], [12, -22]], 4, '#ff8fb8');
  } else if (item === 'book' || (item && item.kind === 'book')) {
    c.rotate(side * 0.08);
    rect(c, -58, -78, 116, 84, 8, '#5ec8ff', 5); line(c, [[0, -78], [0, 6]], 4); rect(c, -50, -70, 46, 70, 4, '#fff8ec', 3); rect(c, 4, -70, 46, 70, 4, '#fff8ec', 3);
    for (let i = 0; i < 4; i++) { line(c, [[-44, -58 + i * 14], [-12, -58 + i * 14]], 3, '#c9bfb0'); line(c, [[10, -58 + i * 14], [42, -58 + i * 14]], 3, '#c9bfb0'); }
  } else if (item === 'mug') {
    rect(c, -26, -56, 52, 56, 10, '#ff9ec4', 5); c.beginPath(); c.arc(30, -30, 14, -1.4, 1.4); c.lineWidth = 6 + LW; c.strokeStyle = OL; c.stroke(); c.lineWidth = 6; c.strokeStyle = '#ff9ec4'; c.stroke();
    for (let i = 0; i < 3; i++) { const k = ((t * 0.6 + i / 3) % 1); c.save(); c.globalAlpha = (1 - k) * 0.8; line(c, [[-12 + i * 12, -64 - k * 70], [-4 + i * 12 + Math.sin(t * 3 + i) * 8, -84 - k * 70]], 5, '#ffffff'); c.restore(); }
  } else if (item === 'clipboard') {
    c.rotate(side * -0.1); rect(c, -44, -110, 88, 116, 8, '#c98d57', 5); rect(c, -34, -98, 68, 94, 4, '#ffffff', 3); rect(c, -18, -118, 36, 18, 5, '#9aa7b8', 4);
    for (let i = 0; i < 4; i++) line(c, [[-24, -80 + i * 18], [24, -80 + i * 18]], 3, '#9ab');
  } else if (item && item.kind === 'sign') {
    rect(c, -120, -150, 240, 110, 16, item.color || '#ffffff', 6); text(c, item.text, 0, -95, item.size || 40, item.textColor || '#2b201d', { weight: 900 });
  } else if (item === 'mop') {
    c.rotate(side * 0.25); line(c, [[0, -170], [0, 150]], 16, OL); line(c, [[0, -170], [0, 150]], 9, '#c98d57');
    rect(c, -60, 140, 120, 30, 10, '#2f6db5', 5); for (let i = 0; i < 7; i++) { const sx = -54 + i * 18; line(c, [[sx, 168], [sx + Math.sin(t * 8 + i) * 6, 205]], 9, '#f2f2f2'); }
  } else if (item === 'diploma') {
    c.rotate(side * -0.3); rect(c, -70, -26, 140, 52, 24, '#fff8ec', 5); ell(c, -70, 0, 14, 26, '#efe2c8', 4); rect(c, -12, -27, 24, 54, 0, '#e53950', 4); ell(c, 0, 34, 14, 14, '#ffd23f', 4);
  } else if (item === 'bills') {
    c.rotate(side * -0.15); for (let i = 0; i < 3; i++) { rect(c, -60 + i * 8, -40 - i * 10, 120, 64, 8, '#9be7a8', 5); text(c, '€', i * 8, -8 - i * 10, 40, '#2e7d4f', { weight: 900 }); }
  } else if (item === 'bigcake') {
    drawCake(c, { tiers: 5, w: 230, text: '', candles: 5, base: 0 }, t, 0, -10);
  } else if (item === 'cake') {
    drawCake(c, { tiers: 1, w: 200, candles: 3, text: '', base: 0 }, t, 0, -10);
  }
  c.restore();
}

// ---- baby (swaddled) ---------------------------------------------------------
function drawBaby(c, A, app, actor, t, expr, exprName, breath) {
  const R = A.R;
  c.save(); c.rotate(Math.sin(t * 1.6 + (actor._seed || 0)) * 0.04);
  // swaddle
  blob(c, [[-R * 0.95, -R * 0.9], [R * 0.95, -R * 0.9], [R * 1.05, -R * 0.2], [R * 0.7, 0], [-R * 0.7, 0], [-R * 1.05, -R * 0.2]], app.shirt || '#bfe3ff');
  c.fillStyle = shade(app.shirt || '#bfe3ff', -0.1); c.beginPath(); c.moveTo(-R * 0.9, -R * 0.75); c.quadraticCurveTo(0, -R * 0.35, R * 0.9, -R * 0.75); c.lineTo(R * 0.9, -R * 0.6); c.quadraticCurveTo(0, -R * 0.2, -R * 0.9, -R * 0.6); c.fill();
  ell(c, -R * 0.35, -R * 0.62, A.hand, A.hand, app.skin, 4); ell(c, R * 0.35, -R * 0.62, A.hand, A.hand, app.skin, 4);
  c.translate(0, -R * 1.65 - breath * 1.5);
  drawHead(c, R, app, actor, t, expr, exprName, track(actor.look, t) || 0);
  c.restore();
}


// ---------------------------------------------------------------------------
// Brand mascot: a lavender brain with a yellow lightning antenna, sneakers and noodle arms.
function drawBrain(c, app, actor, t, expr, exprName, breath, pose, arms) {
  const s = actor._seed || 0;
  const col = app.body || '#c7a6ff', dark = shade(col, -0.32);
  const look = track(actor.look, t) || 0;
  const bw = 175, bh = 135, legH = 70;
  const cy = -legH - bh * 0.9 - breath * 4;
  // legs + sneakers
  for (const sd of [-1, 1]) {
    limb(c, [[sd * 45, cy + bh * 0.7], [sd * 48, -14]], 22, dark);
    c.save(); c.translate(sd * 52, -6); c.beginPath(); c.moveTo(-28, 6); c.quadraticCurveTo(-28, -16, 0, -17); c.quadraticCurveTo(30, -16, 31, 6); c.closePath(); fillStroke(c, app.shoes || '#ffd23f', 5); c.restore();
  }
  // arms (shoulders on the sides of the brain)
  const armL = 95;
  const hands = [];
  for (const sd of [-1, 1]) {
    const key = sd < 0 ? 'L' : 'R';
    const [a1, a2] = arms[key];
    const sh = [sd * bw * 0.92, cy + bh * 0.25];
    const el = [sh[0] + sd * Math.sin(a1) * armL * 0.55, sh[1] + Math.cos(a1) * armL * 0.55];
    const a3 = a1 - a2;
    const hd = [el[0] + sd * Math.sin(a3) * armL * 0.5, el[1] + Math.cos(a3) * armL * 0.5];
    limb(c, [sh, el, hd], 20, dark); hands.push(hd);
  }
  // body: two hemispheres
  c.save(); c.translate(0, cy); c.scale(1 + breath * 0.012, 1 - breath * 0.012);
  // puffy cloud outline: stroke every lobe, fill every lobe, then fill the core
  const lobes = [];
  for (let i = 0; i <= 8; i++) { const a = Math.PI * (0.92 + i * 1.16 / 8); lobes.push([Math.cos(a) * bw * 0.78, Math.sin(a) * bh * 0.72, 58 + 6 * Math.sin(i * 2.3)]); }
  lobes.push([-bw * 0.55, bh * 0.35, 70], [bw * 0.55, bh * 0.35, 70], [0, bh * 0.45, 80]);
  const shape = () => { c.beginPath(); for (const [x, y, r] of lobes) { c.moveTo(x + r, y); c.arc(x, y, r, 0, Math.PI * 2); } c.moveTo(bw * 0.85, 0); c.ellipse(0, 0, bw * 0.85, bh * 0.8, 0, 0, Math.PI * 2); };
  c.lineJoin = 'round'; shape(); c.lineWidth = 12; c.strokeStyle = OL; c.stroke(); shape(); c.fillStyle = col; c.fill();
  // folds
  c.save(); shape(); c.clip();
  c.strokeStyle = dark; c.lineWidth = 8; c.lineCap = 'round';
  const sq = (x0, y0, len, amp, ang) => { c.beginPath(); for (let k = 0; k <= 16; k++) { const u = k / 16; const px = u * len, py = Math.sin(u * Math.PI * 2.2) * amp; const X = x0 + Math.cos(ang) * px - Math.sin(ang) * py, Y = y0 + Math.sin(ang) * px + Math.cos(ang) * py; k ? c.lineTo(X, Y) : c.moveTo(X, Y); } c.stroke(); };
  line(c, [[0, -bh * 1.1], [4, -bh * 0.75], [-4, -bh * 0.5], [0, -bh * 0.38]], 7, dark);
  sq(-bw * 0.9, -bh * 0.45, bw * 0.6, 12, -0.35); sq(bw * 0.3, -bh * 0.66, bw * 0.6, 12, 0.35);
  sq(-bw * 0.75, -bh * 0.8, bw * 0.45, 9, 0.15); sq(bw * 0.3, -bh * 0.85, bw * 0.42, 9, -0.1);
  sq(-bw * 1.0, bh * 0.1, bw * 0.28, 9, -0.6); sq(bw * 0.75, -bh * 0.05, bw * 0.28, 9, 0.6);
  c.fillStyle = 'rgba(255,255,255,0.28)'; c.beginPath(); c.ellipse(-bw * 0.45, -bh * 0.62, bw * 0.22, bh * 0.1, -0.3, 0, Math.PI * 2); c.fill();
  c.restore();
  // cheeks + face
  const R = 120;
  c.save(); c.translate(look * 14, bh * 0.08);
  c.fillStyle = 'rgba(255,120,160,0.45)'; for (const sd of [-1, 1]) { c.beginPath(); c.ellipse(sd * 95, 34, 20, 12, 0, 0, Math.PI * 2); c.fill(); }
  const fakeApp = { skin: col, eyeStyle: 'sclera', hair: { color: '#4a2f7a' }, browColor: shade(col, -0.45), lashes: app.lashes };
  // eyes / brows / mouth reuse the human face (no nose)
  const blink = blinking(actor, t);
  const eyes = expr.eyes;
  for (const sd of [-1, 1]) {
    const x = sd * 48, y = -10;
    const sx = 30, sy = 35;
    if (eyes === 'happy' || eyes === 'closed') { c.beginPath(); if (eyes === 'happy') c.arc(x, y + 8, 20, Math.PI * 1.1, Math.PI * 1.9); else c.arc(x, y - 4, 20, Math.PI * 0.15, Math.PI * 0.85); c.lineWidth = 7; c.strokeStyle = OL; c.lineCap = 'round'; c.stroke(); continue; }
    if (eyes === 'squint') { line(c, [[x - sd * 22, y - 18], [x + sd * 16, y], [x - sd * 22, y + 18]], 7); continue; }
    const k = eyes === 'wide' || eyes === 'shock' ? 1.18 : 1;
    ell(c, x, y, sx * k, sy * k, '#fff', 5);
    const pr = eyes === 'shock' ? 0.3 : 0.5;
    ell(c, x + look * 9, y + 4, sx * pr, sy * pr, '#231816', 0); ell(c, x + look * 9 - 5, y - 4, 5, 5, '#fff', 0);
    if (eyes === 'half') { c.save(); c.beginPath(); c.ellipse(x, y, sx, sy, 0, 0, Math.PI * 2); c.clip(); c.fillStyle = col; c.fillRect(x - sx, y - sy, sx * 2, sy * 1.05); c.restore(); line(c, [[x - sx, y + 2], [x + sx, y + 2]], 5); }
    else if (blink > 0) { c.save(); c.beginPath(); c.ellipse(x, y, sx, sy, 0, 0, Math.PI * 2); c.clip(); c.fillStyle = col; c.fillRect(x - sx, y - sy, sx * 2, sy * 2 * blink); c.restore(); }
  }
  const by = -58 - expr.brows * 16;
  for (const sd of [-1, 1]) { let inner = 0, outer = 0; if (expr.browsTilt === 'angry') { inner = 12; outer = -5; } if (expr.browsTilt === 'sad') { inner = -10; outer = 5; } line(c, [[sd * 30, by + inner], [sd * 66, by + outer]], 8, shade(col, -0.5)); }
  drawMouth(c, R, 0, 52, expr.mouth, talkOpen(actor, t));
  if (expr.sweat) { c.save(); c.translate(120, -60 + Math.sin(t * 3) * 3); c.beginPath(); c.moveTo(0, -18); c.quadraticCurveTo(12, 0, 0, 7); c.quadraticCurveTo(-12, 0, 0, -18); fillStroke(c, '#9fe0ff', 4); c.restore(); }
  if (expr.tears) { const tt = (t * 0.9) % 1; ell(c, -48, 20 + tt * 50, 6, 9, '#7fd0ff', 3); ell(c, 48, 20 + ((tt + 0.5) % 1) * 50, 6, 9, '#7fd0ff', 3); }
  c.restore();
  // lightning antenna
  c.save(); c.translate(0, -bh - 2); c.rotate(Math.sin(t * 3 + s) * 0.12);
  line(c, [[0, 0], [0, -34]], 7, OL);
  poly(c, [[-4, -30], [20, -30], [6, -58], [28, -58], [-6, -100], [2, -68], [-18, -68]], app.trim || '#ffd23f', 5);
  c.restore();
  c.restore();
  // hands on top
  for (const hd of hands) ell(c, hd[0], hd[1], 17, 17, col, 5);
}
