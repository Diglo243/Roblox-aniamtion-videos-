// Flat 2D cartoon engine ("Pourquoi c'est en ... ?" style): thick dark-brown outlines, round heads,
// dot eyes, pink cheeks, warm paper palette, puppet animation (blink, talk, arm poses), still camera
// with slow push-in. Same interface as the 3D engine: setupShot(spec, cast) / renderAt(t) / grab(q).
// World = the 1080x1920 frame at zoom 1; floor line FLOOR; characters are drawn from their feet.
const C = document.getElementById('c');
const g = C.getContext('2d');
const W = 1080, H = 1920, FLOOR = 1420;
const OL = '#3a2a22';            // outline colour
const LW = 9;                    // outline width (world px)
let SPEC = null, CAST = {}, T = 0;

// ------------------------------------------------------------------ utils
function rng(seed) { let s = (seed * 9301 + 49297) % 233280 || 1; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }
function hash(str) { let h = 7; for (const ch of String(str)) h = (h * 31 + ch.charCodeAt(0)) % 100003; return h; }
const lerp = (a, b, t) => a + (b - a) * t;
const ease = (t) => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
function shade(hex, k) {   // k<0 darker, k>0 lighter
  const n = parseInt(hex.slice(1), 16); let r = n >> 16, gg = (n >> 8) & 255, b = n & 255;
  const f = (c) => Math.round(k < 0 ? c * (1 + k) : c + (255 - c) * k);
  return '#' + [f(r), f(gg), f(b)].map(v => Math.max(0, Math.min(255, v)).toString(16).padStart(2, '0')).join('');
}
function fs(fill, lw = LW, stroke = OL) { if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); } }
function rr(x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
function ell(x, y, rx, ry, rot = 0) { g.beginPath(); g.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, Math.PI * 2); }
function circ(x, y, r) { ell(x, y, r, r); }
function text(str, x, y, size, color = OL, weight = 800, align = 'center', font = 'Poppins') {
  g.font = `${weight} ${size}px ${font}`; g.textAlign = align; g.textBaseline = 'middle'; g.fillStyle = color; g.fillText(str, x, y);
}
function fitText(str, x, y, size, maxW, color, weight = 800) {
  g.font = `${weight} ${size}px Poppins`; const w = g.measureText(str).width; const s = w > maxW ? size * maxW / w : size;
  text(str, x, y, s, color, weight);
}
function line(pts, lw, col) { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) g.lineTo(p[0], p[1]); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(); }
// thick limb with outline
function limb(pts, w, col) { line(pts, w + LW * 2, OL); line(pts, w, col); }

// ------------------------------------------------------------------ paper grain
const GRAIN = document.createElement('canvas'); GRAIN.width = 540; GRAIN.height = 960;
(() => {
  const gc = GRAIN.getContext('2d'); const id = gc.createImageData(540, 960); const r = rng(11);
  for (let i = 0; i < id.data.length; i += 4) { const v = 120 + r() * 135; id.data[i] = v; id.data[i + 1] = v * 0.97; id.data[i + 2] = v * 0.9; id.data[i + 3] = 255; }
  gc.putImageData(id, 0, 0);
  const r2 = rng(5);  // soft blotches
  for (let i = 0; i < 90; i++) { gc.fillStyle = `rgba(${r2() < .5 ? '255,240,220' : '90,70,50'},0.05)`; gc.beginPath(); gc.arc(r2() * 540, r2() * 960, 20 + r2() * 90, 0, 7); gc.fill(); }
})();

// ------------------------------------------------------------------ characters
const SKIN = { light: '#f3c9a0', tan: '#e2a873', brown: '#b9794a', dark: '#7a4a2c', baby: '#eba66e' };
const DEFAULT_LOOK = { skin: '#f0c29a', shirt: '#4caf50', pants: '#2f4a6e', shoes: '#f2f2f2', hair: { style: 'short', color: '#6b4226' }, age: 'adult' };

function look(id) {
  const c = CAST[id] || {};
  const a = Object.assign({}, DEFAULT_LOOK, c.appearance || c.look || {});
  a.hair = Object.assign({}, DEFAULT_LOOK.hair, (c.appearance || c.look || {}).hair || {});
  if (a.skin in SKIN) a.skin = SKIN[a.skin];
  return a;
}

const POSES = {   // [shoulderAngle, elbowBend] per arm (degrees from straight down, + = outward / up-outward)
  down: [[10, 4], [10, 4]], relaxed: [[14, -10], [14, -10]],
  wave: [[10, 4], [150, 25]], point: [[10, 4], [88, 0]], pointl: [[88, 0], [10, 4]],
  hips: [[40, -95], [40, -95]], hold: [[-8, -78], [-8, -78]], holdlow: [[-4, -40], [-4, -40]],
  cheer: [[150, 15], [150, 15]], phone: [[10, 4], [-5, -150]], shrug: [[50, 95], [50, 95]],
  think: [[10, 4], [-12, -150]], cross: [[-20, -100], [-25, -95]], facepalm: [[10, 4], [-15, -160]],
  armsup: [[165, 0], [165, 0]], reach: [[70, 10], [70, 10]], hug: [[-30, -60], [-30, -60]],
  mic: [[10, 4], [-15, -140]], fist: [[10, 4], [120, 70]], wipe: [[10, 4], [-10, -165]],
};
const EXPR = {
  neutral: { eyes: 'open', brow: 0, mouth: 'flat' }, happy: { eyes: 'open', brow: 0, mouth: 'smile' },
  joy: { eyes: 'happy', brow: 4, mouth: 'grin' }, laugh: { eyes: 'happy', brow: 6, mouth: 'grin' },
  sad: { eyes: 'open', brow: -1, mouth: 'sad' }, cry: { eyes: 'closed', brow: -1, mouth: 'sadopen', tears: true },
  tearful: { eyes: 'open', brow: -1, mouth: 'sad', tears: true },
  angry: { eyes: 'open', brow: 1, mouth: 'sad', v: true }, annoyed: { eyes: 'half', brow: 0, mouth: 'flat' },
  unimpressed: { eyes: 'half', brow: 0, mouth: 'flat' }, sleep: { eyes: 'closed', brow: 0, mouth: 'small' },
  calm: { eyes: 'closed', brow: 0, mouth: 'smile' }, proud: { eyes: 'closed', brow: 2, mouth: 'smile' },
  surprised: { eyes: 'wide', brow: 8, mouth: 'o' }, shock: { eyes: 'wide', brow: 10, mouth: 'O' },
  smirk: { eyes: 'half', brow: 0, mouth: 'smirk' }, determined: { eyes: 'open', brow: 1, mouth: 'flat', v: true },
  worried: { eyes: 'open', brow: -1, mouth: 'wavy' }, love: { eyes: 'open', brow: 2, mouth: 'smile', blush: 1.6 },
};

function drawHead(a, ex, t, seed, talk, hs) {
  // head-local coordinates: centre (0,0), half-width 150, half-height 140 (scaled by hs)
  g.save(); g.scale(hs, hs);
  const hw = 150, hh = 142, skin = a.skin, hc = a.hair.color, st = a.hair.style;
  if (a.veil) { g.save(); g.globalAlpha = 0.55; g.beginPath(); g.moveTo(-120, -150); g.quadraticCurveTo(-260, 120, -230, 380); g.lineTo(230, 380); g.quadraticCurveTo(260, 120, 120, -150); g.closePath(); g.fillStyle = '#ffffff'; g.fill(); g.restore(); circ(0, -150, 30); fs('#ffffff', 5); }
  backHair(st, hc);
  // ears
  ell(-hw + 4, 10, 26, 32); fs(skin); ell(hw - 4, 10, 26, 32); fs(skin);
  // head (bean: slightly wider at the cheeks)
  g.beginPath();
  g.moveTo(0, -hh);
  g.bezierCurveTo(hw * 0.95, -hh, hw * 1.04, -hh * 0.35, hw, hh * 0.25);
  g.bezierCurveTo(hw * 0.96, hh * 0.85, hw * 0.55, hh, 0, hh);
  g.bezierCurveTo(-hw * 0.55, hh, -hw * 0.96, hh * 0.85, -hw, hh * 0.25);
  g.bezierCurveTo(-hw * 1.04, -hh * 0.35, -hw * 0.95, -hh, 0, -hh);
  fs(skin);
  if (a.beard) {  // stubble: darker jaw + fine dots
    g.save(); g.beginPath(); g.moveTo(-hw * 0.98, 30); g.bezierCurveTo(-hw * 0.9, hh * 0.95, hw * 0.9, hh * 0.95, hw * 0.98, 30); g.quadraticCurveTo(60, 70, 0, 62); g.quadraticCurveTo(-60, 70, -hw * 0.98, 30); g.closePath();
    g.globalAlpha = 0.22; g.fillStyle = '#6b4226'; g.fill(); g.clip(); g.globalAlpha = 0.45; const r = rng(seed + 3);
    for (let i = 0; i < 90; i++) { circ((r() - .5) * hw * 1.9, 40 + r() * hh * 0.9, 2.2); g.fillStyle = '#4a2e1a'; g.fill(); }
    g.restore();
  }
  // face
  const blinkP = 3.1 + (seed % 7) * 0.23, bt = (t + (seed % 13) * 0.37) % blinkP;
  let eyes = ex.eyes; if ((eyes === 'open' || eyes === 'half' || eyes === 'wide') && bt < 0.11) eyes = 'closed';
  const ey = 14, ex0 = 56;
  for (const s of [-1, 1]) {
    const x = s * ex0;
    if (eyes === 'open' || eyes === 'wide' || eyes === 'half') {
      const rx = eyes === 'wide' ? 22 : 19, ry = eyes === 'wide' ? 29 : 26;
      ell(x, ey, rx, ry); fs(OL, 0);
      circ(x + 6, ey - 9, 6.5); fs('#fff', 0);
      if (eyes === 'half') { g.beginPath(); g.rect(x - 30, ey - 40, 60, 38); g.fillStyle = skin; g.fill(); line([[x - 26, ey - 3], [x + 26, ey - 3]], 9, OL); }
      if (a.lashes) line([[x + s * 16, ey - 20], [x + s * 30, ey - 30]], 6, OL);
    } else if (eyes === 'closed') {
      g.beginPath(); g.arc(x, ey - 4, 20, 0.15 * Math.PI, 0.85 * Math.PI); g.lineWidth = 8; g.strokeStyle = OL; g.stroke();
    } else if (eyes === 'happy') {
      g.beginPath(); g.arc(x, ey + 10, 20, 1.15 * Math.PI, 1.85 * Math.PI); g.lineWidth = 8; g.strokeStyle = OL; g.stroke();
    }
    // brows
    const by = ey - 46 - ex.brow * 2;
    if (ex.v) line([[x - s * 24, by - 6], [x + s * 18, by + 12]], 10, shade(hc, -0.25));
    else if (ex.brow < 0) line([[x - s * 22, by - 2 + 10], [x + s * 20, by - 10 + 10]].map(p => [p[0], p[1]]), 10, shade(hc, -0.25));
    else if (eyes !== 'half') { g.beginPath(); g.arc(x, by + 22, 26, 1.3 * Math.PI, 1.7 * Math.PI); g.lineWidth = 9; g.strokeStyle = shade(hc, -0.25); g.stroke(); }
    else line([[x - 24, by + 22], [x + 24, by + 22 + (s * 2)]], 11, OL);
    // cheeks
    g.save(); g.globalAlpha = 0.42 * (ex.blush || 1); ell(s * 98, 66, 30, 19); g.fillStyle = '#f2728a'; g.fill(); g.restore();
    if (ex.tears) { const k = (t * 1.6 + (s > 0 ? 0.5 : 0)) % 1; ell(x + s * 12, ey + 30 + k * 70, 8, 12); g.globalAlpha = 1 - k; fs('#7cc8f2', 0); g.globalAlpha = 1; }
  }
  if (a.glasses) { for (const s of [-1, 1]) { ell(s * ex0, ey, 38, 34); g.lineWidth = 7; g.strokeStyle = OL; g.stroke(); } line([[-20, ey - 4], [20, ey - 4]], 6, OL); }
  // nose
  g.beginPath(); g.arc(0, 50, 9, 0.1 * Math.PI, 0.9 * Math.PI); g.lineWidth = 6; g.strokeStyle = shade(skin, -0.35); g.stroke();
  // mouth
  let m = ex.mouth;
  if (talk) { const ph = Math.floor((t + seed * 0.1) * 8.5) % 3; m = ph === 0 ? 'o' : ph === 1 ? 'flat' : 'talk'; }
  const my = 92;
  g.lineWidth = 7.5; g.strokeStyle = OL; g.lineCap = 'round';
  if (m === 'flat') line([[-20, my], [20, my]], 7.5, OL);
  else if (m === 'small') line([[-10, my], [10, my]], 7, OL);
  else if (m === 'smile') { g.beginPath(); g.arc(0, my - 18, 26, 0.22 * Math.PI, 0.78 * Math.PI); g.stroke(); }
  else if (m === 'smirk') { g.beginPath(); g.moveTo(-20, my); g.quadraticCurveTo(10, my + 6, 26, my - 10); g.stroke(); }
  else if (m === 'sad') { g.beginPath(); g.arc(0, my + 22, 24, 1.22 * Math.PI, 1.78 * Math.PI); g.stroke(); }
  else if (m === 'wavy') { g.beginPath(); g.moveTo(-22, my); g.quadraticCurveTo(-11, my - 8, 0, my); g.quadraticCurveTo(11, my + 8, 22, my); g.stroke(); }
  else if (m === 'grin' || m === 'open') { g.beginPath(); g.moveTo(-32, my - 8); g.quadraticCurveTo(0, my - 2, 32, my - 8); g.quadraticCurveTo(26, my + 36, 0, my + 36); g.quadraticCurveTo(-26, my + 36, -32, my - 8); fs('#7a2e2e', 6); ell(0, my + 25, 13, 7); g.fillStyle = '#f08a8a'; g.fill(); }
  else if (m === 'talk') { ell(0, my + 4, 17, 11); fs('#7a2e2e', 6); }
  else if (m === 'sadopen') { ell(0, my + 6, 20, 13); fs('#7a2e2e', 6); }
  else if (m === 'o') { ell(0, my, 11, 14); fs('#7a2e2e', 6); }
  else if (m === 'O') { ell(0, my + 6, 20, 26); fs('#7a2e2e', 7); }
  frontHair(st, hc, a);
  if (a.hat) drawHat(a.hat, a);
  g.restore();
}

function backHair(st, hc) {
  if (st === 'bob' || st === 'long' || st === 'braid' || st === 'ponytail_long') {
    // two side curtains hanging past the jaw (open in the middle, so neck and shoulders stay visible)
    const len = st === 'long' ? 250 : st === 'bob' ? 150 : 110, w = st === 'long' ? 182 : 178;
    g.beginPath(); g.moveTo(-w + 8, -30); g.bezierCurveTo(-w - 20, -215, w + 20, -215, w - 8, -30);
    g.lineTo(w, len - 20); g.quadraticCurveTo(w, len, w - 20, len); g.lineTo(112, len); g.quadraticCurveTo(100, 140, 80, 100);
    g.lineTo(-80, 100); g.quadraticCurveTo(-100, 140, -112, len); g.lineTo(-w + 20, len); g.quadraticCurveTo(-w, len, -w, len - 20); g.closePath(); fs(hc);
  }
  if (st === 'buns') { circ(-150, -40, 58); fs(hc); circ(150, -40, 58); fs(hc); }
  if (st === 'ponytail') { g.beginPath(); g.moveTo(110, -90); g.bezierCurveTo(260, -140, 270, 40, 200, 120); g.bezierCurveTo(230, 20, 190, -40, 110, -30); g.closePath(); fs(hc); }
  if (st === 'braid') { for (let i = 0; i < 6; i++) { ell(150 + Math.sin(i) * 6, 30 + i * 52, 30, 34); fs(hc); } }
  if (st === 'bun_top') { circ(0, -170, 58); fs(hc); }
  if (st === 'afro') { for (let i = 0; i < 14; i++) { const a = Math.PI * (1.0 + i / 13); circ(Math.cos(a) * 150, -20 + Math.sin(a) * 150, 62); fs(hc); } }
}
function frontHair(st, hc, a) {
  const cap = (yEdge, fringe) => {
    const c = (-150 - 0.25 * yEdge) / 0.75;   // control height so the crown sits just over the head outline
    g.beginPath(); g.moveTo(-160, yEdge);
    g.bezierCurveTo(-172, c, 172, c, 160, yEdge);
    if (fringe === 'side') { g.quadraticCurveTo(130, -95, 40, -88); g.quadraticCurveTo(-60, -80, -100, -40); g.quadraticCurveTo(-130, -20, -160, yEdge); }
    else if (fringe === 'part') { g.quadraticCurveTo(150, -80, 70, -96); g.quadraticCurveTo(20, -104, 10, -86); g.quadraticCurveTo(-40, -108, -110, -86); g.quadraticCurveTo(-150, -60, -160, yEdge); }
    else { g.quadraticCurveTo(0, -105, -160, yEdge); }
    g.closePath(); fs(hc);
  };
  switch (st) {
    case 'short': cap(-30, 'flat'); for (const [x0, y0] of [[-60, -120], [10, -130], [70, -112]]) { g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo(x0 + 20, y0 - 14, x0 + 44, y0 - 4); g.lineWidth = 5; g.strokeStyle = shade(hc, -0.3); g.stroke(); } break;
    case 'buzz': cap(-50, 'flat'); break;
    case 'side': cap(-10, 'side'); break;
    case 'bob': case 'long': case 'braid': case 'ponytail': case 'buns': case 'ponytail_long': cap(10, 'part'); break;
    case 'bun_top': cap(-20, 'part'); break;
    case 'curly': { cap(-30, 'flat'); for (let i = 0; i < 9; i++) { circ(-140 + i * 35, -110 - Math.sin(i / 8 * Math.PI) * 45, 34); fs(hc, 7); } break; }
    case 'afro': cap(-40, 'flat'); break;
    case 'bald': { g.beginPath(); g.moveTo(-152, -20); g.quadraticCurveTo(-160, -70, -120, -90); g.lineTo(-130, 10); g.closePath(); fs(hc, 7); g.beginPath(); g.moveTo(152, -20); g.quadraticCurveTo(160, -70, 120, -90); g.lineTo(130, 10); g.closePath(); fs(hc, 7); break; }
    case 'none': default: break;
  }
}
function drawHat(kind, a) {
  const col = a.hatColor || '#ff7a1a';
  if (kind === 'beanie' || kind === 'babyhat') {
    g.beginPath(); g.moveTo(-160, -20); g.bezierCurveTo(-175, -190, 175, -190, 160, -20); g.closePath(); fs(col);
    rr(-172, -60, 344, 62, 28); fs(shade(col, -0.08));
    if (kind === 'babyhat' && a.bow !== false) {   // bow on the side
      const bc = a.bowColor || '#f3e6cf'; g.save(); g.translate(-70, -130);
      for (const s of [-1, 1]) { g.beginPath(); g.moveTo(0, 0); g.lineTo(s * 80, -50); g.lineTo(s * 85, 45); g.closePath(); fs(bc); line([[0, 0], [s * 60, -22]], 4, shade(bc, -0.4)); }
      circ(0, 0, 24); fs(shade(bc, -0.15)); g.restore();
    }
  } else if (kind === 'cap') {
    g.beginPath(); g.moveTo(-158, -40); g.bezierCurveTo(-165, -190, 165, -190, 158, -40); g.closePath(); fs(col);
    g.beginPath(); g.moveTo(-60, -45); g.quadraticCurveTo(120, -70, 230, -30); g.quadraticCurveTo(120, -10, -60, -35); fs(shade(col, -0.15));
  } else if (kind === 'panama') {
    ell(0, -80, 250, 40); fs(col); g.beginPath(); g.moveTo(-120, -80); g.bezierCurveTo(-120, -230, 120, -230, 120, -80); g.closePath(); fs(col); rr(-122, -120, 244, 30, 4); fs('#333');
  } else if (kind === 'party') {
    g.beginPath(); g.moveTo(-70, -120); g.lineTo(0, -330); g.lineTo(70, -120); g.closePath(); fs(a.hatColor || '#ff5d7a'); circ(0, -335, 22); fs('#ffd23f');
  } else if (kind === 'bun') {
    circ(0, -165, 50); fs(a.hair.color);
  } else if (kind === 'straw') {
    ell(0, -90, 240, 46); fs('#f3d98a'); g.beginPath(); g.moveTo(-130, -90); g.bezierCurveTo(-130, -240, 130, -240, 130, -90); g.closePath(); fs('#f3d98a'); rr(-132, -130, 264, 30, 4); fs('#3a6fb0');
  } else if (kind === 'sunglasses') {
    for (const s of [-1, 1]) { rr(s * 56 - 36, -10, 72, 44, 14); fs('#222'); } line([[-20, 0], [20, 0]], 7, OL);
  }
}

function armPts(side, sh, el, L1, L2, sx, sy) {
  const a = sh * Math.PI / 180, b = (sh + el) * Math.PI / 180;
  const ex = sx + side * Math.sin(a) * L1, ey = sy + Math.cos(a) * L1;
  return [[sx, sy], [ex, ey], [ex + side * Math.sin(b) * L2, ey + Math.cos(b) * L2]];
}

function drawCharacter(act, t) {
  const a = look(act.id);
  const seed = hash(act.id);
  const kid = a.age === 'kid' || act.kid, baby = a.age === 'baby' || act.baby;
  if (baby) return drawBaby(act, a, t, seed);
  const bs = (kid ? 0.66 : 1) * (a.height || 1), hs = kid ? 0.86 : 1;
  const ex = Object.assign({}, EXPR[act.emotion || act.expr || 'neutral'] || EXPR.neutral);
  let pose = POSES[act.pose || act.action] ? JSON.parse(JSON.stringify(POSES[act.pose || act.action])) : JSON.parse(JSON.stringify(POSES.down));
  const act_ = act.action || '';
  let bob = Math.sin(t * 2.2 + seed) * 2.5, legSw = 0, jump = 0;
  if (act_ === 'walk' || act_ === 'run') { const sp = act_ === 'run' ? 11 : 7; legSw = Math.sin(t * sp) * (act_ === 'run' ? 26 : 16); bob = Math.abs(Math.sin(t * sp)) * -10; pose = [[-legSw * 0.8 + 8, -10], [legSw * 0.8 + 8, -10]]; }
  if (act_ === 'jump') jump = -Math.abs(Math.sin(t * 5)) * 70;
  if (act_ === 'wave' || act.pose === 'wave') pose[1][1] = 25 + Math.sin(t * 9) * 22;
  if (act_ === 'cheer' || act.pose === 'cheer') { pose[0][0] += Math.sin(t * 8) * 10; pose[1][0] += Math.sin(t * 8 + 1) * 10; jump = -Math.abs(Math.sin(t * 4)) * 30; }
  if (act_ === 'shrug') { const k = (Math.sin(t * 3) + 1) / 2; pose = [[30 + 25 * k, 70 + 30 * k], [30 + 25 * k, 70 + 30 * k]]; }
  if (act_ === 'gesture') { pose[1][0] = 40 + Math.sin(t * 3.4) * 25; pose[1][1] = -60 + Math.sin(t * 2.1) * 30; }
  if (act_ === 'nod') bob += Math.sin(t * 7) * 6;
  // gentle arm sway
  const sway = Math.sin(t * 1.7 + seed) * 2;
  const x = act.x ?? 540, y = (act.y ?? FLOOR) + jump, sc = act.scale ?? 1;
  g.save(); g.translate(x, y); if (act.rot) g.rotate(act.rot * Math.PI / 180); g.scale(sc * (act.flip ? -1 : 1), sc);
  // ground shadow
  if (!act.noShadow && !act.sit) { g.save(); g.globalAlpha = 0.18; ell(0, -jump / sc + 4, 120 * bs, 16 * bs); g.fillStyle = '#3a2a22'; g.fill(); g.restore(); }
  g.scale(bs, bs);
  const hipY = -300, shY = -640 + bob;
  // legs
  if (!act.sit && act.legs !== false) {
    for (const s of [-1, 1]) {
      const sw = s * legSw;
      g.save(); g.translate(s * 46, hipY); g.rotate(sw * Math.PI / 180);
      rr(-27, -10, 54, 300, 22); fs(a.pants);
      if (a.socks) { rr(-27, 240, 54, 40, 8); fs(a.socks); }
      // shoe
      g.beginPath(); g.moveTo(-40, 300); g.quadraticCurveTo(-42, 268, -8, 268); g.lineTo(18, 268); g.quadraticCurveTo(48, 270, 50, 300); g.closePath(); fs(a.shoes);
      g.restore();
    }
  }
  // skirt / dress
  // torso (shirt)
  const shirt = a.shirt;
  g.beginPath();
  g.moveTo(-108, shY + 18); g.quadraticCurveTo(-112, shY - 6, -80, shY - 6); g.lineTo(80, shY - 6); g.quadraticCurveTo(112, shY - 6, 108, shY + 18);
  g.lineTo(a.dress ? 150 : 118, hipY + (a.dress ? 70 : 12)); g.quadraticCurveTo(0, hipY + (a.dress ? 90 : 26), a.dress ? -150 : -118, hipY + (a.dress ? 70 : 12)); g.closePath();
  fs(shirt);
  // shirt details
  if (a.collar !== false) { g.beginPath(); g.moveTo(-42, shY - 4); g.lineTo(0, shY + 46); g.lineTo(42, shY - 4); fs(a.collarColor || shade(shirt, 0.25), 7); }
  if (a.zip) line([[0, shY + 30], [0, hipY]], 8, shade(shirt, -0.3));
  if (a.buttons) for (let i = 0; i < 4; i++) { circ(0, shY + 80 + i * 70, 8); fs('#fff', 4); }
  if (a.pocket) { rr(-70, hipY - 120, 140, 80, 20); fs(shade(shirt, -0.06), 6); }
  if (a.print === 'palm') { for (const [px, py] of [[-55, 90], [50, 140], [-30, 230], [60, 260]]) { line([[px, shY + py], [px, shY + py + 34]], 5, '#c9e07a'); for (const k of [-1, 1]) line([[px, shY + py], [px + k * 18, shY + py + 8]], 5, '#c9e07a'); } }
  if (a.print === 'heart') { g.save(); g.translate(0, shY + 150); g.beginPath(); g.moveTo(0, 30); g.bezierCurveTo(-60, -10, -30, -50, 0, -20); g.bezierCurveTo(30, -50, 60, -10, 0, 30); fs('#ff5d7a', 6); g.restore(); }
  if (a.print === 'stripes') for (let i = 0; i < 4; i++) line([[-110, shY + 90 + i * 70], [110, shY + 90 + i * 70]], 14, shade(shirt, 0.35));
  if (a.tie) { g.beginPath(); g.moveTo(-14, shY + 12); g.lineTo(14, shY + 12); g.lineTo(22, shY + 190); g.lineTo(0, shY + 220); g.lineTo(-22, shY + 190); g.closePath(); fs(a.tie, 6); }
  if (a.apron) { rr(-80, shY + 120, 160, 260, 20); fs(a.apron, 6); }
  // held item between hands (drawn before arms for 'hold')
  const P = pose;
  const L1 = 150, L2 = 135;
  const armsP = [armPts(-1, P[0][0] + sway, P[0][1], L1, L2, -96, shY + 52), armPts(1, P[1][0] - sway, P[1][1], L1, L2, 96, shY + 52)];
  if (act.hold && (act.pose === 'hold' || act.pose === 'holdlow' || act.pose === 'hug')) { const hx = (armsP[0][2][0] + armsP[1][2][0]) / 2, hy = (armsP[0][2][1] + armsP[1][2][1]) / 2; g.save(); g.translate(hx, hy); g.scale(1 / bs, 1 / bs); drawProp(Object.assign({ x: 0, y: 0 }, typeof act.hold === 'string' ? { kind: act.hold } : act.hold), t); g.restore(); }
  // arms
  for (let i = 0; i < 2; i++) {
    const pts = armsP[i];
    limb(pts, 40, a.sleeves === 'short' ? a.skin : shirt);
    if (a.sleeves === 'short') { limb([pts[0], [lerp(pts[0][0], pts[1][0], .5), lerp(pts[0][1], pts[1][1], .5)]], 52, shirt); }
    circ(pts[2][0], pts[2][1], 27); fs(a.skin);
  }
  // single-hand items
  if (act.handItem) { const p = armsP[1][2]; g.save(); g.translate(p[0], p[1]); g.scale(1 / bs, 1 / bs); drawProp(Object.assign({ x: 0, y: 0 }, typeof act.handItem === 'string' ? { kind: act.handItem } : act.handItem), t); g.restore(); }
  if (a.watch) { const p = armsP[0]; const wx = lerp(p[1][0], p[2][0], .75), wy = lerp(p[1][1], p[2][1], .75); rr(wx - 26, wy - 14, 52, 28, 8); fs('#6b4b2e', 5); circ(wx, wy, 15); fs('#fff', 4); }
  // head
  g.save(); g.translate(0, shY - 150 * hs + 14); if (act_ === 'shake') g.rotate(Math.sin(t * 10) * 0.07); if (act.tilt) g.rotate(act.tilt * Math.PI / 180);
  drawHead(a, ex, t, seed, !!act.talk, hs);
  g.restore();
  g.restore();
}

function drawBaby(act, a, t, seed) {
  const ex = EXPR[act.emotion || act.expr || 'unimpressed'] || EXPR.unimpressed;
  const x = act.x ?? 540, y = act.y ?? FLOOR, sc = act.scale ?? 1;
  const sw = a.swaddle || a.shirt || '#ff8a2a';
  g.save(); g.translate(x, y); g.scale(sc, sc);
  if (act.lying) g.rotate(-Math.PI / 2 * (act.lying === 'right' ? -1 : 1) * 0.92);
  const breath = 1 + Math.sin(t * 2.4 + seed) * 0.012;
  // swaddle body
  g.save(); g.scale(breath, 1 / breath);
  g.beginPath(); g.moveTo(-200, -260); g.bezierCurveTo(-260, -40, -170, 30, 0, 30); g.bezierCurveTo(170, 30, 260, -40, 200, -260); g.quadraticCurveTo(0, -330, -200, -260); fs(sw);
  g.beginPath(); g.moveTo(-200, -260); g.quadraticCurveTo(-60, -150, 160, -120); g.lineWidth = 7; g.strokeStyle = shade(sw, -0.3); g.stroke();
  rr(-130, -110, 200, 52, 10); g.save(); g.rotate(0.06); fs(shade(sw, 0.18), 6); g.restore();
  g.restore();
  // little hands on top of the swaddle (holding the card bar)
  if (act.hands !== false) for (const s of [-1, 1]) { ell(s * 150, -255, 34, 28); fs(a.skin); }
  // head
  g.save(); g.translate(0, -400);
  const ba = Object.assign({}, a, { hair: { style: 'none', color: a.hair.color }, hat: a.hat === undefined ? 'babyhat' : a.hat, hatColor: a.hatColor || sw });
  drawHead(ba, ex, t, seed, !!act.talk, 0.92);
  g.restore();
  g.restore();
}

// ------------------------------------------------------------------ props
function drawProp(p, t) {
  const k = p.kind, x = p.x ?? 540, y = p.y ?? FLOOR, s = p.scale ?? 1;
  g.save(); g.translate(x, y); g.scale(s, s); if (p.rot) g.rotate(p.rot * Math.PI / 180);
  switch (k) {
    case 'datecard': {   // centred on (x,y)
      const w = 300, h = 220;
      g.save(); g.globalAlpha = 0.85; rr(-w / 2 - 12, -h / 2 - 12, w + 24, h + 24, 20); fs('rgba(255,255,255,0.35)', 3, '#ffffff'); g.restore();
      rr(-w / 2, -h / 2, w, h, 16); fs(p.color || '#f39a3c', 8);
      rr(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 10); fs('#fbf4e6', 0);
      const day = String(p.day ?? '12'), mon = String(p.month ?? 'AOÛT');
      g.font = '800 128px Poppins'; g.textAlign = 'left'; g.textBaseline = 'alphabetic'; g.fillStyle = '#2f3247';
      const dw = Math.min(g.measureText(day).width, 180); g.fillText(day, -w / 2 + 34, 34, 180);
      if (p.icon !== false) { // moon + waves / sun
        g.save(); g.translate(-w / 2 + 50 + dw + 40, -40);
        if (p.icon === 'sun') { circ(0, 0, 16); fs('#f7b733', 4); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; line([[Math.cos(a) * 24, Math.sin(a) * 24], [Math.cos(a) * 32, Math.sin(a) * 32]], 4, '#f7b733'); } }
        else { g.beginPath(); g.arc(0, 0, 16, 0.6, 5.2); g.lineWidth = 4; g.strokeStyle = '#2f3247'; g.stroke(); for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(-26, 32 + i * 16); g.bezierCurveTo(-12, 24 + i * 16, 0, 40 + i * 16, 22, 30 + i * 16); g.stroke(); } }
        g.restore();
      }
      fitText(mon, -10, 78, 54, w - 60, '#2f3247', 800);
      break;
    }
    case 'crib': {   // hospital bassinet: transparent tub on a trolley; (x,y) = floor centre
      const tw = 760, th = 430, top = -900;
      // trolley
      for (const s of [-1, 1]) { rr(s * 300 - 14, top + th, 28, 900 - th - 40, 10); fs('#cfd3d8', 7); circ(s * 300, -22, 22); fs('#555', 6); }
      rr(-330, -180, 660, 26, 10); fs('#cfd3d8', 7);
      rr(-250, -170, 220, 80, 16); fs('#f2e8f0', 6); rr(30, -170, 220, 80, 16); fs('#f4ead8', 6);
      rr(-350, top + th - 10, 700, 34, 12); fs('#d9dde2', 7);
      if (p.part !== 'front') { g.save(); g.globalAlpha = 0.25; rr(-tw / 2, top, tw, th, 50); g.fillStyle = '#dfe9f0'; g.fill(); g.restore(); }
      break;
    }
    case 'crib_front': {   // transparent front wall, drawn over the baby
      const tw = 760, th = 430, top = -900;
      g.save(); g.globalAlpha = 0.28; g.beginPath(); g.moveTo(-tw / 2, top); g.lineTo(tw / 2, top); g.lineTo(tw / 2 - 40, top + th); g.lineTo(-tw / 2 + 40, top + th); g.closePath(); g.fillStyle = '#eef6fb'; g.fill(); g.restore();
      g.beginPath(); g.moveTo(-tw / 2, top); g.lineTo(-tw / 2 + 40, top + th); g.lineTo(tw / 2 - 40, top + th); g.lineTo(tw / 2, top); g.lineWidth = 7; g.strokeStyle = 'rgba(70,60,60,0.55)'; g.stroke();
      line([[-tw / 2 + 30, top + 40], [-tw / 2 + 60, top + th - 30]], 10, 'rgba(255,255,255,0.6)');
      if (p.card) { g.save(); g.translate(0, top + th * 0.42); g.scale(0.9, 0.9); drawProp(Object.assign({ kind: 'datecard', x: 0, y: 0 }, p.card), t); g.restore(); }
      break;
    }
    case 'bar': { rr(-p.w / 2, -16, p.w, 32, 16); fs(p.color || '#f39a3c', 7); break; }
    case 'cake': {
      ell(0, 0, 170, 30); fs('#f4f4f4'); rr(-130, -150, 260, 150, 30); fs(p.color || '#5b3420');
      g.beginPath(); g.moveTo(-130, -110); for (let i = 0; i <= 8; i++) g.quadraticCurveTo(-130 + i * 32.5 - 16, -80, -130 + i * 32.5, -110); g.lineTo(130, -150); g.lineTo(-130, -150); g.closePath(); fs(p.icing || '#8a5434', 6);
      if (p.tiers === 2) { rr(-90, -250, 180, 100, 26); fs(p.color || '#5b3420'); }
      const n = p.candles ?? 5, topY = p.tiers === 2 ? -250 : -150, span = p.tiers === 2 ? 140 : 200;
      for (let i = 0; i < n; i++) { const cx = -span / 2 + (n === 1 ? span / 2 : i * span / (n - 1)); rr(cx - 8, topY - 70, 16, 70, 4); fs(['#7ec8f2', '#f7b733', '#f27aa5', '#8fd18f'][i % 4], 5); if (!p.out) { const f = 1 + Math.sin(t * 20 + i) * 0.15; ell(cx, topY - 92, 11 * f, 20 * f); fs('#ffb020', 4); ell(cx, topY - 88, 5, 9); g.fillStyle = '#fff6b0'; g.fill(); } }
      if (p.label) fitText(p.label, 0, -60, 34, 240, '#fff', 800);
      break;
    }
    case 'table': {
      const w = p.w || 700, h = p.h || 300, col = p.color || '#ffffff';
      rr(-w / 2, -h, w, h, 14); fs(col);
      if (p.check) { g.save(); g.beginPath(); g.rect(-w / 2, -h, w, h); g.clip(); g.fillStyle = p.check; for (let i = 0; i < w / 50; i++) for (let j = 0; j < h / 50; j++) if ((i + j) % 2 === 0) g.fillRect(-w / 2 + i * 50, -h + j * 50, 50, 50); g.restore(); rr(-w / 2, -h, w, h, 14); fs(null); }
      if (p.stripes) { g.save(); g.beginPath(); g.rect(-w / 2, -h, w, h); g.clip(); g.fillStyle = p.stripes; for (let i = 0; i < w / 60; i += 2) g.fillRect(-w / 2 + i * 60, -h, 60, h); g.restore(); rr(-w / 2, -h, w, h, 14); fs(null); }
      rr(-w / 2 - 10, -h - 20, w + 20, 34, 12); fs(shade(col, -0.08));
      break;
    }
    case 'desk': {
      const w = p.w || 420; rr(-w / 2, -260, w, 40, 10); fs('#c9955e'); rr(-w / 2 + 20, -220, w - 40, 220, 6); fs('#e2b680'); rr(-60, -170, 120, 60, 10); fs('#d4a46c', 6); circ(0, -140, 9); fs('#7a5432', 4); break;
    }
    case 'suitcase': {
      rr(-110, -360, 220, 330, 24); fs(p.color || '#3cb54a'); for (const i of [-1, 1]) line([[i * 45, -340], [i * 45, -50]], 10, shade(p.color || '#3cb54a', -0.2));
      line([[-50, -360], [-50, -470], [50, -470], [50, -360]], 14, '#333'); circ(-70, -18, 18); fs('#333', 5); circ(70, -18, 18); fs('#333', 5); break;
    }
    case 'phone': {   // big phone, centred
      const w = p.w || 360, h = p.h || 700;
      rr(-w / 2, -h / 2, w, h, 54); fs('#1f2230', 10); rr(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36, 40); fs(p.screen || '#1c2a5a', 0);
      rr(-50, -h / 2 + 30, 100, 26, 13); fs('#111', 0);
      if (p.cracked) { const cx = w * 0.12, cy = -h * 0.1; for (const [a, b] of [[-w / 2 + 20, -h / 2 + 60], [w / 2 - 20, -h / 2 + 140], [w / 2 - 20, h / 4], [-w / 2 + 20, h / 3], [-60, h / 2 - 20], [cx + 40, -h / 2 + 20]]) line([[cx, cy], [(cx + a) / 2 + 18, (cy + b) / 2 - 12], [a, b]], 4, 'rgba(255,255,255,.85)'); }
      if (p.time) { text(p.time, 0, -h / 2 + 190, 96, '#fff', 800); if (p.date) text(p.date, 0, -h / 2 + 260, 28, '#f7c948', 700); }
      if (p.lines) p.lines.forEach((l, i) => fitText(l, 0, -40 + i * 60, 34, w - 80, '#fff', 700));
      if (p.msgs) p.msgs.forEach((m, i) => { const mine = m.me; const bw = w - 120; rr(mine ? -w / 2 + 80 : -w / 2 + 40, -h / 2 + 140 + i * 120, bw, 90, 26); fs(mine ? '#4f8cff' : '#e9ecf2', 0); fitText(m.t, mine ? 40 : 0, -h / 2 + 185 + i * 120, 30, bw - 40, mine ? '#fff' : '#222', 600); });
      if (p.notif) { rr(-w / 2 + 30, -h / 2 + 320, w - 60, 110, 24); fs('rgba(255,255,255,0.92)', 0); fitText(p.notif, 0, -h / 2 + 375, 30, w - 110, '#222', 700); }
      break;
    }
    case 'hand_phone': {   // hand coming from bottom holding a phone, phone centred at (0,0)
      const sk = p.skin || '#f0c29a';
      limb([[260, 900], [150, 340]], 150, p.sleeve || '#ff7a1a');
      drawProp(Object.assign({}, p, { kind: 'phone', x: 0, y: 0, scale: 1 }), t);
      ell(150, 260, 90, 110); fs(sk); for (let i = 0; i < 3; i++) { ell(-185, 60 + i * 70, 40, 28); fs(sk); }
      break;
    }
    case 'sign': {   // chalkboard sign / title card
      const w = p.w || 560, h = p.h || 200;
      rr(-w / 2, -h / 2, w, h, 12); fs(p.color || '#2f5d4a', 12, p.border || '#2a2a22');
      const L = String(p.text || '').split('\n'), lh = (p.size || 80) * 1.15;
      L.forEach((t, i) => fitText(t, 0, 4 + (i - (L.length - 1) / 2) * lh, p.size || 80, w - 60, p.textColor || '#f5f1e6', 800));
      break;
    }
    case 'poster': {   // paper card with title + big number (LOYER 720 €)
      const w = p.w || 520, h = p.h || 680;
      rr(-w / 2, -h / 2, w, h, 14); fs('#fdfaf3', 8);
      if (p.title) fitText(p.title, 0, -h / 2 + 110, 64, w - 80, p.titleColor || '#e0533b', 800);
      if (p.text) fitText(p.text, 0, -h / 2 + 260, 96, w - 80, '#2a2a2a', 800);
      for (let i = 0; i < 3; i++) rr(-w / 2 + 70, -h / 2 + 380 + i * 60, w - 140, 14, 7), fs('#a8c4e6', 0);
      break;
    }
    case 'frame': { rr(-90, -110, 180, 220, 10); fs(p.color || '#f1b86a', 9); rr(-70, -90, 140, 180, 6); fs(p.inner || '#ffe9cc', 5); circ(0, -10, 40); fs('#f39a3c', 5); break; }
    case 'clock': { circ(0, 0, 60); fs('#fff', 9); const a = t * 0.3; line([[0, 0], [0, -40]], 8, OL); line([[0, 0], [Math.cos(a) * 30, Math.sin(a) * 30]], 6, OL); break; }
    case 'plant': { rr(-60, -120, 120, 120, 14); fs(p.pot || '#e07b4f'); for (let i = 0; i < 5; i++) { g.save(); g.translate(0, -120); g.rotate((i - 2) * 0.35 + Math.sin(t * 1.5 + i) * 0.03); ell(0, -80, 26, 80); fs('#5fae5b', 6); g.restore(); } break; }
    case 'lavender': { rr(-50, -130, 100, 130, 22); fs('#f5efe4'); for (let i = 0; i < 5; i++) { const xx = -30 + i * 15; line([[xx * 0.3, -130], [xx, -320]], 5, '#5d8a4e'); for (let j = 0; j < 5; j++) { ell(xx, -260 - j * 16, 10, 12); fs('#a58bd6', 0); } } break; }
    case 'balloon': { line([[0, 0], [Math.sin(t) * 10, -300]], 4, '#555'); ell(Math.sin(t) * 10, -400, 80, 100); fs(p.color || '#ff5d7a'); ell(Math.sin(t) * 10 - 25, -440, 16, 26); g.fillStyle = 'rgba(255,255,255,.5)'; g.fill(); break; }
    case 'gift': { rr(-90, -170, 180, 170, 10); fs(p.color || '#ff5d7a'); rr(-20, -170, 40, 170, 0); fs('#ffd23f', 6); for (const s of [-1, 1]) { ell(s * 30, -190, 34, 22); fs('#ffd23f', 6); } break; }
    case 'speaker': { rr(-170, -560, 340, 560, 30); fs('#2b2b33'); circ(0, -400, 60); fs('#555', 8); const pl = 1 + Math.abs(Math.sin(t * 9)) * 0.08; circ(0, -180, 110 * pl); fs('#555', 10); circ(0, -180, 40); fs('#888', 6); break; }
    case 'sofa': { const c = p.color || '#4f6b9a'; rr(-380, -360, 760, 230, 50); fs(c); rr(-420, -230, 840, 200, 40); fs(shade(c, 0.1)); for (const s of [-1, 1]) { rr(s * 400 - 60, -280, 120, 260, 50); fs(shade(c, -0.08)); } break; }
    case 'bed': { const c = p.color || '#ffffff'; rr(-420, -420, 60, 420, 20); fs('#c9955e'); rr(-380, -240, 820, 200, 30); fs(c); rr(-360, -320, 220, 100, 40); fs('#fff'); rr(-140, -260, 560, 160, 30); fs(p.blanket || '#9ad0c2'); break; }
    case 'fan': { line([[0, 0], [0, -300]], 16, '#ddd'); circ(0, -380, 110); fs('#eef1f4', 8); g.save(); g.translate(0, -380); g.rotate(t * 12); for (let i = 0; i < 3; i++) { g.rotate(Math.PI * 2 / 3); ell(0, -50, 30, 50); fs('#cfd6dd', 5); } g.restore(); break; }
    case 'note': { g.save(); g.rotate(-0.2); circ(0, 0, 24); fs(p.color || '#ff5d7a', 6); line([[22, 0], [22, -80], [55, -64]], 8, OL); g.restore(); break; }
    case 'bag': { rr(-120, -220, 240, 220, 26); fs(p.color || '#2f7f8f'); rr(-90, -180, 180, 80, 14); fs(shade(p.color || '#2f7f8f', 0.12), 6); line([[-60, -220], [-60, -280], [60, -280], [60, -220]], 12, OL); break; }
    case 'book': { rr(-80, -110, 160, 220, 10); fs(p.color || '#d94a4a'); rr(-50, -70, 100, 40, 6); fs('#fff', 5); break; }
    case 'microphone': { rr(-12, 0, 24, 110, 8); fs('#333', 6); circ(0, -16, 30); fs('#bbb', 6); break; }
    case 'cup': { rr(-40, -90, 80, 90, 10); fs(p.color || '#f4d03f', 6); ell(0, -90, 40, 10); fs('#fff6d6', 5); break; }
    case 'tv': { rr(-300, -380, 600, 360, 20); fs('#222', 10); rr(-280, -360, 560, 320, 10); fs(p.screen || '#4fa3e0', 0); line([[-60, -20], [-80, 40]], 10, OL); line([[60, -20], [80, 40]], 10, OL); break; }
    case 'console': { rr(-120, -50, 240, 100, 50); fs('#3c3c46'); circ(-60, 0, 18); fs('#222', 5); for (let i = 0; i < 4; i++) { circ(55 + (i % 2) * 30 - 15, -15 + Math.floor(i / 2) * 30, 10); fs(['#ff5d7a', '#4fc3f7', '#ffd23f', '#7bd389'][i], 4); } break; }
    case 'money': { rr(-90, -45, 180, 90, 8); fs('#7bc96f', 7); circ(0, 0, 26); fs('#a8e09c', 5); text('€', 0, 2, 38, '#2e7d32', 800); break; }
    case 'heart': { g.beginPath(); g.moveTo(0, 40); g.bezierCurveTo(-80, -10, -40, -70, 0, -30); g.bezierCurveTo(40, -70, 80, -10, 0, 40); fs(p.color || '#ff5d7a', 7); break; }
    case 'star': { g.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 24 : 60, a = -Math.PI / 2 + i * Math.PI / 5; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); fs(p.color || '#ffd23f', 7); break; }
    case 'symbol': { text(p.text || '!', 0, 0, p.size || 120, p.color || '#e0533b', 800); break; }
    case 'bubble': { const w = p.w || 520, h = p.h || 170; rr(-w / 2, -h / 2, w, h, 60); fs('#fff', 8); g.beginPath(); g.moveTo(-30, h / 2 - 4); g.lineTo(-60, h / 2 + 60); g.lineTo(20, h / 2 - 4); fs('#fff', 0); line([[-30, h / 2], [-60, h / 2 + 60], [20, h / 2]], 8, OL); fitText(p.text || '', 0, 2, p.size || 56, w - 60, OL, 800); break; }
    default: if (MORE[k]) MORE[k](p, t); break;
  }
  g.restore();
}

// ------------------------------------------------------------------ extra props (series sets)
const PAL = ['#ff5d7a', '#4fc3f7', '#ffd23f', '#7bd389', '#a58bd6', '#ff7a1a', '#3a6fb0', '#e0533b'];
const HAIRS = ['#2a1a10', '#4a2e1a', '#6b4226', '#8a5a2b', '#e0b35a', '#1f140c', '#a0522d'];
const SKINS = ['#f3c9a0', '#e2a873', '#b9794a', '#7a4a2c', '#f0c29a'];
const MORE = {
  swing(p, t) {   // A-frame swing; the seat swings (set p.still to stop it)
    for (const s of [-1, 1]) { line([[s * 260, 0], [s * 200, -900]], 22, '#c0392b'); line([[s * 260, 0], [s * 200, -900]], 10, '#e0533b'); }
    line([[-230, -900], [230, -900]], 24, '#c0392b');
    const a = p.still ? 0 : Math.sin(t * 2.6) * 0.35; g.save(); g.translate(0, -890); g.rotate(a);
    line([[-80, 0], [-80, 620]], 6, '#555'); line([[80, 0], [80, 620]], 6, '#555'); rr(-110, 610, 220, 30, 8); fs('#f7c948', 6); g.restore();
  },
  carton(p, t) { rr(-150, -220, 300, 220, 6); fs('#c9955e'); line([[-150, -170], [150, -170]], 6, '#a8743f'); rr(-40, -220, 80, 60, 0); fs('#e2c08a', 5); if (p.text) fitText(p.text, 0, -90, 40, 260, '#6b4426', 800); },
  robot(p, t) { if (p.broken) { g.save(); g.rotate(0.5); } rr(-60, -170, 120, 110, 16); fs('#8fb8de'); circ(-25, -120, 14); fs('#fff', 4); circ(25, -120, 14); fs('#fff', 4); line([[0, -170], [0, -210]], 6, OL); circ(0, -215, 10); fs('#e0533b', 4); if (p.broken) g.restore(); rr(-70, -60, 140, 60, 12); fs('#5a86b8'); if (p.broken) { line([[-20, -160], [10, -110], [-10, -80]], 6, OL); } },
  bike(p, t) {   // side-view bicycle, wheels on the ground (p.old: rusty, bent, no brakes)
    const col = p.color || (p.old ? '#9a6b4f' : '#e0533b'), sp = p.still ? 0 : t * 6;
    for (const x of [-210, 210]) { circ(x, -130, 130); fs(null, 16); circ(x, -130, 118); fs(null, 6, '#888'); for (let i = 0; i < 6; i++) { const a = sp + i * Math.PI / 3; line([[x, -130], [x + Math.cos(a) * 115, -130 + Math.sin(a) * 115]], 3, '#999'); } circ(x, -130, 14); fs('#666', 4); }
    line([[-210, -130], [-40, -130], [150, -330], [-80, -330], [-210, -130]], 18, col); line([[-40, -130], [-110, -380]], 18, col); line([[210, -130], [140, -420]], 18, col);
    rr(-170, -410, 130, 34, 16); fs('#333', 6); line([[140, -420], [200, -450], [240, -430]], 14, '#333');
    if (p.old) { for (const [x, y] of [[40, -250], [-120, -200], [180, -300]]) { circ(x, y, 12); fs('#7a4a2c', 0); } }
  },
  photo(p, t) {   // polaroid; p.blur smears it, p.empty leaves it blank, p.kids = shirt colours
    const w = p.w || 300, h = p.h || 360; g.save(); g.rotate(p.rot || 0); rr(-w / 2, -h / 2, w, h, 8); fs('#fdfdf8', 8);
    rr(-w / 2 + 22, -h / 2 + 22, w - 44, h - 110, 4); fs(p.empty ? '#d9d9d2' : '#bfe3f2', 5);
    if (!p.empty) { g.save(); rr(-w / 2 + 22, -h / 2 + 22, w - 44, h - 110, 4); g.clip(); if (p.blur) g.filter = 'blur(7px)'; const ks = p.kids || ['#f27aa5']; ks.forEach((c, i) => { const x = (i - (ks.length - 1) / 2) * (w - 80) / Math.max(ks.length, 1.6), big = p.front === i ? 1.9 : 1; ell(x, -h / 2 + 200 + 40 * big, 46 * big, 60 * big); g.fillStyle = c; g.fill(); circ(x, -h / 2 + 130 + 10 * big, 32 * big); g.fillStyle = '#f0c29a'; g.fill(); }); g.filter = 'none'; g.restore(); }
    if (p.label) fitText(p.label, 0, h / 2 - 45, 34, w - 40, OL, 800); g.restore();
  },
  album(p, t) {   // open photo album, grid of tiny photos
    const w = 880, h = 600; rr(-w / 2, -h / 2, w, h, 20); fs(p.color || '#c0476b', 10); rr(-w / 2 + 24, -h / 2 + 24, w / 2 - 34, h - 48, 8); fs('#fbf6ec', 5); rr(10, -h / 2 + 24, w / 2 - 34, h - 48, 8); fs('#fbf6ec', 5);
    const n = p.n ?? 12, r = rng(3);
    for (let i = 0; i < n; i++) { const side = i % 2, k = Math.floor(i / 2), x = (side ? 50 : -w / 2 + 64) + (k % 3) * 120, y = -h / 2 + 60 + Math.floor(k / 3) * 160; g.save(); g.translate(x + 50, y + 65); g.rotate((r() - 0.5) * 0.2); rr(-50, -65, 100, 130, 4); fs('#fff', 4); rr(-40, -55, 80, 80, 2); fs(['#f7c4cf', '#bfe3f2', '#ffe1a8'][i % 3], 3); circ(0, -25, 14); fs('#f0c29a', 3); g.restore(); }
    if (p.label) { rr(-200, h / 2 - 20, 400, 80, 14); fs('#fffaf0', 6); fitText(p.label, 0, h / 2 + 22, 44, 380, OL, 800); }
  },
  camera(p, t) { rr(-120, -80, 240, 160, 20); fs('#2b2b33', 8); rr(-70, -110, 70, 40, 8); fs('#2b2b33', 7); circ(20, 0, 58); fs('#555', 8); circ(20, 0, 34); fs('#9fc3e6', 6); circ(30, -10, 10); g.fillStyle = 'rgba(255,255,255,.7)'; g.fill(); rr(70, -70, 30, 18, 4); fs('#ffd23f', 4); },
  biscuits(p, t) {   // packet of supermarket cookies with a single candle stuck in
    g.save(); g.rotate(-0.05); rr(-200, -150, 400, 150, 22); fs('#3a6fb0', 8); rr(-160, -125, 320, 70, 12); fs('#ffd23f', 5); fitText('BISCUITS', 0, -88, 44, 300, '#3a2a22', 800);
    for (let i = 0; i < 3; i++) { circ(-120 + i * 120, -15, 30); fs('#c98b4e', 4); } g.restore();
    rr(-8, -240, 16, 90, 4); fs('#f27aa5', 5); const f = 1 + Math.sin(t * 20) * 0.15; ell(0, -262, 11 * f, 20 * f); fs('#ffb020', 4);
  },
  stool(p, t) { rr(-80, -230, 160, 34, 10); fs('#c98b4e'); line([[-60, -200], [-80, 0]], 14, '#8a5a3a'); line([[60, -200], [80, 0]], 14, '#8a5a3a'); line([[-70, -80], [70, -80]], 10, '#8a5a3a'); },
  chair(p, t) { rr(-90, -470, 24, 470, 8); fs('#a5703f'); rr(-90, -230, 190, 34, 10); fs('#c98b4e'); line([[90, -200], [90, 0]], 18, '#8a5a3a'); line([[-80, -200], [-80, 0]], 18, '#8a5a3a'); },
  pizza(p, t) {   // pizza box; p.left = fraction of the pizza still there (0 = empty box with crumbs)
    rr(-260, -30, 520, 60, 8); fs('#d9b27c', 8); const L = p.left ?? 1;
    if (L > 0) { g.beginPath(); g.moveTo(0, -40); g.arc(0, -40, 200, -Math.PI / 2, -Math.PI / 2 + L * Math.PI * 2); g.closePath(); fs('#e3a64a', 8); g.save(); g.clip(); circ(0, -40, 168); g.fillStyle = '#d8452f'; g.fill(); for (let i = 0; i < 6; i++) { circ(Math.cos(i * 1.1) * 100, -40 + Math.sin(i * 1.1) * 100, 22); g.fillStyle = '#a8322a'; g.fill(); } g.restore(); }
    else for (let i = 0; i < 7; i++) { circ(-150 + i * 50, -40 + (i % 2) * 20, 6); fs('#c98b4e', 0); }
  },
  keychains(p, t) {   // souvenir-shop rack of name keyrings
    const names = p.names || ['LUCAS', 'LÉA', 'HUGO', 'EMMA', 'NOAH', 'JADE', 'LOUIS', 'CHLOÉ', 'TOM'], cols = ['#8fc1ea', '#f7c4cf', '#ffd23f', '#a7dca0'];
    rr(-330, -520, 660, 1040, 20); fs('#f5efe4', 10); line([[0, -520], [0, -600]], 12, OL);
    names.forEach((n, i) => { const x = -200 + (i % 3) * 200, y = -400 + Math.floor(i / 3) * 300, sw = Math.sin(t * 2 + i) * 0.05; g.save(); g.translate(x, y); g.rotate(sw); circ(0, 0, 14); fs(null, 6, '#999'); line([[0, 14], [0, 50]], 5, '#999'); rr(-80, 50, 160, 160, 26); fs(cols[i % 4], 7); fitText(n, 0, 132, 40, 140, OL, 800); g.restore(); });
  },
  diploma(p, t) {   // rolled-flat diploma; p.typo circles the misspelt name in red
    const w = p.w || 640, h = p.h || 460; rr(-w / 2, -h / 2, w, h, 10); fs('#fffaf0', 8); rr(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40, 6); fs(null, 4, '#d9b46a');
    fitText(p.title || 'DIPLÔME', 0, -h / 2 + 85, 60, w - 100, '#2f4a8a', 800); fitText(p.name || 'Xyhlrhiane', 0, 0, 52, w - 140, OL, 700);
    for (let i = 0; i < 2; i++) line([[-w / 2 + 80, 70 + i * 40], [w / 2 - 80, 70 + i * 40]], 4, '#ddd');
    circ(w / 2 - 80, h / 2 - 80, 46); fs('#e0533b', 6);
    if (p.typo) { ell(0, 0, w * 0.36, 52); fs(null, 7, '#e0533b'); text('?!', w / 2 - 60, -60, 60, '#e0533b', 800); }
  },
  spoon(p, t) { line([[0, 40], [0, 220]], 22, '#b8c2cc'); line([[0, 40], [0, 220]], 10, '#dfe6ec'); ell(0, -20, 50, 70); fs('#dfe6ec', 8); if (p.food) { ell(0, -24, 34, 44); fs(p.food, 0); } },
  scissors(p, t) {   // school scissors with round tips; p.bent shows them failing to cut
    for (const s of [-1, 1]) { g.save(); g.rotate(s * (p.bent ? 0.05 : 0.18)); line([[0, 0], [s * 10, -260]], 22, '#b8c2cc'); g.restore(); }
    for (const s of [-1, 1]) { ell(s * 60, 90, 52, 44); fs(null, 22, p.color || '#3a6fb0'); }
    circ(0, 0, 12); fs('#555', 4);
  },
  paper(p, t) { const w = p.w || 420, h = p.h || 300; g.save(); g.rotate(p.rot || 0); rr(-w / 2, -h / 2, w, h, 4); fs('#fff', 6); if (p.torn) { g.beginPath(); g.moveTo(-w / 2 + 40, -h / 2); for (let i = 0; i < 8; i++) g.lineTo(-w / 2 + 60 + i * 20 + (i % 2) * 30, -h / 2 + i * 40); g.lineWidth = 6; g.strokeStyle = OL; g.stroke(); } if (p.text) fitText(p.text, 0, 0, 50, w - 40, p.textColor || '#2f4a8a', 700); g.restore(); },
  guitar(p, t) {   // acoustic guitar body; p.flip mirrors it (left-handed)
    g.save(); if (p.flip) g.scale(-1, 1); g.rotate(-0.5);
    rr(-22, -640, 44, 420, 10); fs('#6b4426', 7); rr(-34, -720, 68, 100, 14); fs('#3a2414', 7);
    ell(0, -120, 150, 130); fs('#e0a04a', 9); ell(0, 40, 190, 170); fs('#e0a04a', 9); circ(0, -60, 50); fs('#3a2414', 6); rr(-60, 70, 120, 26, 6); fs('#3a2414', 5);
    for (let i = 0; i < 4; i++) line([[-15 + i * 10, -700], [-15 + i * 10, 80]], 2, '#eee');
    g.restore();
  },
  racket(p, t) { g.save(); g.rotate(p.rot || -0.3); line([[0, 0], [0, 260]], 26, '#3a2a22'); line([[0, 0], [0, 260]], 14, p.grip || '#e0533b'); ell(0, -170, 120, 160); fs(null, 18, p.color || '#3a6fb0'); g.save(); ell(0, -170, 112, 152); g.clip(); for (let i = -6; i <= 6; i++) { line([[i * 20, -340], [i * 20, 0]], 2, '#ddd'); line([[-130, -170 + i * 26], [130, -170 + i * 26]], 2, '#ddd'); } g.restore(); g.restore(); },
  tball(p, t) { circ(0, 0, p.r || 34); fs('#d7ef3a', 6); g.beginPath(); g.arc(-(p.r || 34) * 0.9, 0, (p.r || 34) * 0.8, -0.9, 0.9); g.lineWidth = 4; g.strokeStyle = '#fff'; g.stroke(); },
  trophy(p, t) { rr(-90, -40, 180, 40, 6); fs('#6b4426', 7); rr(-26, -130, 52, 90, 6); fs('#f2c14e', 7); g.beginPath(); g.moveTo(-130, -380); g.lineTo(130, -380); g.quadraticCurveTo(120, -140, 0, -130); g.quadraticCurveTo(-120, -140, -130, -380); fs('#f2c14e', 8); for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 140, -300, 50, s > 0 ? -1.6 : 1.6 - Math.PI, s > 0 ? 1.4 : -1.4 - Math.PI, s < 0); g.lineWidth = 16; g.strokeStyle = '#d9a62e'; g.stroke(); } ell(-50, -300, 14, 40); g.fillStyle = 'rgba(255,255,255,.6)'; g.fill(); if (p.label) fitText(p.label, 0, -20, 26, 160, '#fff', 800); },
  podium(p, t) { const cols = ['#c0c7d0', '#f2c14e', '#d9935b'], hs = [260, 380, 180]; for (let i = 0; i < 3; i++) { rr(-450 + i * 300, -hs[i], 300, hs[i], 6); fs(cols[i], 9); text(String([2, 1, 3][i]), -300 + i * 300, -hs[i] + 90, 100, '#fff', 800); } },
  spiral(p, t) { const w = p.w || 520, h = p.h || 680; rr(-w / 2, -h / 2, w, h, 10); fs('#fff', 8); for (let i = 0; i < 9; i++) line([[-w / 2 + 40, -h / 2 + 100 + i * 64], [w / 2 - 30, -h / 2 + 100 + i * 64]], 3, '#a8c4e6'); line([[-w / 2 + 80, -h / 2], [-w / 2 + 80, h / 2]], 3, '#f2a0a0'); for (let i = 0; i < 12; i++) { g.beginPath(); g.ellipse(-w / 2, -h / 2 + 40 + i * 54, 26, 14, 0, 0, Math.PI * 2); g.lineWidth = 7; g.strokeStyle = '#8a8f9a'; g.stroke(); } if (p.text) fitText(p.text, 20, -40, 54, w - 120, '#2f4a8a', 700); },
  schooldesk(p, t) {   // amphitheatre chair with a writing tablet on the RIGHT side
    rr(-140, -260, 280, 40, 10); fs('#c98b4e'); rr(-140, -560, 36, 320, 10); fs('#a5703f'); line([[-120, -220], [-120, 0]], 16, '#555'); line([[120, -220], [120, 0]], 16, '#555');
    rr(60, -400, 260, 40, 10); fs('#e3c48e', 8); line([[160, -360], [130, -240]], 14, '#555');
  },
  ring(p, t) { circ(0, 0, 40); fs(null, 12, '#f2c14e'); drawProp({ kind: 'star', x: 0, y: -46, scale: 0.35, color: '#bfe8ff' }, t); },
  crowd(p, t) {   // backs of heads + colourful shoulders, seen from behind (concert audience)
    const w = p.w || 1400, rows = p.rows || 3, r = rng(p.seed || 7), hs = p.size || 70;
    for (let row = 0; row < rows; row++) {
      const yy = -row * hs * 0.9, n = Math.ceil(w / (hs * 1.25)) + 1;
      for (let i = 0; i < n; i++) {
        const xx = -w / 2 + i * hs * 1.25 + (row % 2) * hs * 0.6 + Math.sin(t * 3 + i + row) * 3;
        const bob = p.jump ? Math.abs(Math.sin(t * 5 + i * 1.7)) * 14 : Math.sin(t * 2 + i) * 2;
        rr(xx - hs * 0.62, yy + hs * 0.55 - bob, hs * 1.24, hs * 1.6, hs * 0.4); fs(PAL[(i * 3 + row) % PAL.length], 6);
        if (p.hands && r() < 0.35) { const hx = xx + (r() - .5) * 40; limb([[hx, yy + hs * 0.6 - bob], [hx + (r() - .5) * 30, yy - hs * 1.3 - bob + Math.sin(t * 6 + i) * 10]], 22, SKINS[i % 5]); circ(hx, yy - hs * 1.35 - bob, 16); fs(SKINS[i % 5], 5); }
        circ(xx, yy - bob, hs * 0.62); fs(HAIRS[Math.floor(r() * HAIRS.length)], 6);
      }
    }
  },
  car(p, t) {   // blue van, side view, roof rack with bikes, open trunk
    const c = p.color || '#5b86c5';
    if (p.bikes !== false) for (let i = 0; i < 2; i++) { const bx = -150 + i * 120; circ(bx - 60, -760, 60); fs(null, 9, '#333'); circ(bx + 60, -760, 60); fs(null, 9, '#333'); line([[bx - 60, -760], [bx, -820], [bx + 60, -760]], 9, i ? '#f7c948' : '#4f86c6'); }
    rr(-420, -700, 760, 30, 8); fs('#333');
    rr(-440, -670, 800, 560, 40); fs(c);
    for (let i = 0; i < 3; i++) { rr(-400 + i * 230, -630, 200, 200, 16); fs('#2c3e66', 7); }
    if (p.trunk !== false) { g.beginPath(); g.moveTo(360, -660); g.lineTo(520, -900); g.lineTo(600, -860); g.lineTo(420, -620); fs(shade(c, -0.1)); }
    rr(-460, -180, 840, 60, 20); fs(shade(c, -0.25));
    for (const wx of [-260, 220]) { circ(wx, -110, 100); fs('#2b2b2b'); circ(wx, -110, 45); fs('#bbb', 6); }
  },
  barbecue(p, t) {
    for (const s of [-1, 1]) line([[s * 20, -160], [s * 90, 0]], 10, '#333');
    g.beginPath(); g.arc(0, -200, 110, 0, Math.PI); fs('#2b2b2b'); rr(-120, -215, 240, 24, 8); fs('#555');
    if (p.lit) { for (let i = 0; i < 4; i++) { const k = (t * 0.5 + i / 4) % 1; g.globalAlpha = 0.5 * (1 - k); circ(Math.sin(t * 2 + i) * 30, -240 - k * 300, 30 + k * 40); fs('#ddd', 0); g.globalAlpha = 1; } for (let i = -2; i <= 2; i++) { ell(i * 40, -222, 16, 10 + Math.sin(t * 15 + i) * 4); fs('#ff9a3c', 0); } }
  },
  lifebuoy(p, t) { circ(0, 0, 90); fs('#fff'); for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(0, 0, 90, i * Math.PI / 2, i * Math.PI / 2 + 0.6); g.arc(0, 0, 45, i * Math.PI / 2 + 0.6, i * Math.PI / 2, true); fs(p.color || '#e0533b', 0); } circ(0, 0, 45); fs('#3aa0d8', 7); circ(0, 0, 90); fs(null, 7); },
  ball(p, t) { circ(0, 0, 50); fs('#fff'); g.beginPath(); g.arc(0, 0, 50, -0.5, 1.2); g.lineTo(0, 0); fs('#e0533b', 5); g.beginPath(); g.arc(0, 0, 50, 2.2, 3.6); g.lineTo(0, 0); fs('#3a6fb0', 5); },
  towel(p, t) { const w = p.w || 360, h = p.h || 900; rr(-w / 2, -h, w, h, 10); fs('#fff'); g.save(); rr(-w / 2, -h, w, h, 10); g.clip(); for (let i = 0; i < 12; i++) { g.fillStyle = p.color || '#3a6fb0'; g.fillRect(-w / 2, -h + i * (h / 11) * 1.0, w, h / 22); } g.restore(); rr(-w / 2, -h, w, h, 10); fs(null, 8); },
  plate(p, t) { circ(0, 0, 70); fs('#fff'); circ(0, 0, 50); fs(p.food || '#f2c14e', 5); },
  calendar(p, t) {   // wall calendar: picture + month grid, days highlighted / circled
    const w = 560, h = 720; rr(-w / 2, -h / 2, w, h, 14); fs('#fbfaf6', 8);
    rr(-w / 2 + 20, -h / 2 + 20, w - 40, 200, 8); fs('#bfe3f2', 5); rr(-150, -h / 2 + 110, 300, 110, 4); fs('#f2d7a8', 5); circ(170, -h / 2 + 90, 50); fs('#7cc06a', 5);
    const start = p.start ?? 1, ndays = p.days ?? 30, hl = p.highlight || [];
    for (let d = 1; d <= ndays; d++) {
      const i = d - 1 + start, cx = -w / 2 + 60 + (i % 7) * 73, cy = -h / 2 + 270 + Math.floor(i / 7) * 80;
      if ((i % 7) >= 5) { rr(cx - 34, cy - 36, 68, 72, 4); fs('#fbe7a8', 0); }
      text(String(d), cx, cy, 34, d === p.circle ? '#fff' : OL, 800);
      if (d === p.circle) { circ(cx, cy, 30); fs('#2f6f6a', 0); text(String(d), cx, cy, 34, '#fff', 800); }
    }
  },
  daycard(p, t) {   // tear-off calendar page: DIMANCHE / 20 / FÊTE DES PÈRES
    const w = p.w || 520, h = p.h || 620; rr(-w / 2, -h / 2, w, h, 26); fs('#fdf8ef', 8);
    g.save(); rr(-w / 2, -h / 2, w, 140, 26); g.clip(); g.fillStyle = p.color || '#e23a4b'; g.fillRect(-w / 2, -h / 2, w, 140); g.restore(); line([[-w / 2, -h / 2 + 140], [w / 2, -h / 2 + 140]], 8, OL);
    fitText(p.top || 'DIMANCHE', 0, -h / 2 + 72, 66, w - 60, '#fff', 800);
    text(String(p.day ?? '21'), 0, 40, 230, OL, 800);
    if (p.bottom) fitText(p.bottom, 0, h / 2 - 80, 44, w - 70, '#3a6fb0', 800);
  },
  tags(p, t) {   // stacked coloured labels (ANNIVERSAIRE / FÊTE DE LA MUSIQUE / ...)
    const items = p.items || [], w = p.w || 640, cols = ['#f7c4cf', '#ffd23f', '#8fc1ea', '#a7dca0'];
    items.forEach((s, i) => { rr(-w / 2, i * 150, w, 120, 18); fs(cols[i % 4], 8); fitText(s, 0, i * 150 + 62, 48, w - 50, OL, 800); });
  },
  form(p, t) {   // registration form
    const w = p.w || 620, h = p.h || 760; rr(-w / 2, -h / 2, w, h, 14); fs('#fdfaf3', 8);
    fitText(p.title || 'FÊTE DE LA MUSIQUE', 0, -h / 2 + 80, 46, w - 60, OL, 800); fitText(p.sub || "Formulaire d'inscription", 0, -h / 2 + 140, 28, w - 60, '#888', 600);
    text(p.label || 'Nom du groupe :', -w / 2 + 50, -h / 2 + 240, 36, OL, 700, 'left');
    rr(-w / 2 + 40, -h / 2 + 280, w - 80, 90, 10); fs('#fff1c2', 6, '#e0a43a');
    const s = p.value || '', n = p.typing ? Math.min(s.length, Math.floor(t * 9)) : s.length; g.font = '600 40px Poppins'; g.textAlign = 'left'; g.fillStyle = '#2f4a8a'; g.fillText(s.slice(0, n), -w / 2 + 64, -h / 2 + 327);
    for (let i = 0; i < 4; i++) line([[-w / 2 + 40, -h / 2 + 450 + i * 70], [w / 2 - 40, -h / 2 + 450 + i * 70]], 4, '#ddd');
  },
  idcard(p, t) { rr(-150, -95, 300, 190, 16); fs('#e9f1fb', 7); rr(-130, -70, 100, 130, 8); fs('#f3c9a0', 5); text('Née le', 50, -40, 26, OL, 700); text(p.date || '21 juin', 50, 0, 30, '#e0533b', 800); for (let i = 0; i < 2; i++) line([[0, 40 + i * 24], [120, 40 + i * 24]], 5, '#a8c4e6'); },
  shot(p, t) { g.beginPath(); g.moveTo(-32, -90); g.lineTo(32, -90); g.lineTo(24, 0); g.lineTo(-24, 0); g.closePath(); fs('rgba(255,255,255,0.5)', 6); g.beginPath(); g.moveTo(-28, -60); g.lineTo(28, -60); g.lineTo(24, -4); g.lineTo(-24, -4); g.closePath(); fs('#f2b33d', 0); },
  trombone(p, t) { line([[-260, 0], [200, 0]], 18, '#d9a62e'); line([[-260, 40], [120, 40]], 14, '#d9a62e'); line([[-260, 0], [-260, 40]], 14, '#d9a62e'); g.beginPath(); g.moveTo(200, -10); g.lineTo(300, -60); g.lineTo(300, 60); g.lineTo(200, 10); fs('#e8b93a', 6); },
  accordion(p, t) { const k = 1 + Math.sin(t * 4) * 0.12; rr(-70, -110, 30, 220, 6); fs('#c0392b', 6); rr(40, -110, 30, 220, 6); fs('#c0392b', 6); for (let i = 0; i < 6; i++) { rr(-40 + i * 14 * k, -100, 12 * k, 200, 2); fs(i % 2 ? '#fff' : '#e74c3c', 4); } },
  caddie(p, t) { g.beginPath(); g.moveTo(-200, -360); g.lineTo(220, -360); g.lineTo(180, -120); g.lineTo(-160, -120); g.closePath(); fs('rgba(200,210,220,0.6)', 8); for (let i = 1; i < 6; i++) line([[-200 + i * 70, -360], [-170 + i * 60, -120]], 4, '#999'); line([[-200, -360], [-260, -420]], 10, '#555'); line([[-160, -120], [-180, -40], [200, -40]], 10, '#777'); circ(-150, -20, 22); fs('#333', 5); circ(170, -20, 22); fs('#333', 5); for (let i = 0; i < (p.items ?? 4); i++) { rr(-150 + i * 80, -440 + (i % 2) * 30, 70, 100, 8); fs(PAL[i % PAL.length], 6); } },
  sharpener(p, t) { rr(-50, -40, 100, 80, 12); fs(p.color || '#7b3fe4', 7); circ(0, 0, 18); fs('#333', 5); },
  headphones(p, t) { rr(-110, -110, 220, 220, 20); fs(p.box === false ? null : '#e9e4f7', p.box === false ? 0 : 7); g.beginPath(); g.arc(0, 10, 70, Math.PI, 0); g.lineWidth = 18; g.strokeStyle = '#7b3fe4'; g.stroke(); rr(-95, 0, 44, 70, 14); fs('#7b3fe4', 6); rr(51, 0, 44, 70, 14); fs('#7b3fe4', 6); },
  receipt(p, t) { const w = 300, h = p.h || 620; rr(-w / 2, -h / 2, w, h, 4); fs('#fff', 6); (p.lines || ['COLLE', 'CAHIERS', 'CASQUE AUDIO']).forEach((s, i) => { const y = -h / 2 + 90 + i * 70; if (p.hl === i) { rr(-w / 2 + 20, y - 24, w - 40, 48, 4); fs('#fff1a8', 0); } text(s, -w / 2 + 30, y, 26, OL, 800, 'left'); line([[w / 2 - 70, y], [w / 2 - 30, y]], 6, '#bbb'); }); for (let i = 0; i < 4; i++) line([[-w / 2 + 30, h / 2 - 180 + i * 34], [w / 2 - 30 - (i % 2) * 60, h / 2 - 180 + i * 34]], 6, '#ddd'); },
  invite(p, t) { rr(-120, -70, 240, 140, 10); fs('#ffd23f', 6); fitText(p.text || 'Viens à', 0, -20, 30, 200, OL, 800); fitText(p.text2 || 'ma fête !', 0, 22, 30, 200, OL, 800); },
  video_post(p, t) { const w = 380, h = 700; rr(-w / 2, -h / 2, w, h, 50); fs('#fdfaf3', 10); rr(-w / 2 + 30, -h / 2 + 70, w - 60, 330, 16); fs('#3b2a5e', 0); g.beginPath(); g.moveTo(-100, -h / 2 + 400); g.lineTo(-40, -h / 2 + 90); g.lineTo(20, -h / 2 + 400); g.closePath(); g.fillStyle = 'rgba(200,170,255,0.4)'; g.fill(); circ(-40, -h / 2 + 300, 14); fs('#ff7a1a', 0); rr(-50, -h / 2 + 315, 20, 60, 6); fs('#ff7a1a', 0); g.beginPath(); g.moveTo(40, -h / 2 + 180); g.lineTo(110, -h / 2 + 235); g.lineTo(40, -h / 2 + 290); fs('#fff', 0); (p.lines || []).forEach((s, i) => fitText(s, 0, -h / 2 + 460 + i * 46, 34, w - 70, OL, 700)); },
  counter(p, t) { rr(-140, -60, 280, 120, 12); fs('#222', 0); text(String(p.text ?? '150'), 0, 4, 84, '#ff4d4d', 800); },
  stage(p, t) { const w = p.w || 900; rr(-w / 2, -260, w, 260, 6); fs('#8a5a3a'); for (let i = 0; i < w / 120; i++) line([[-w / 2 + i * 120, -260], [-w / 2 + i * 120, 0]], 5, '#6b4630'); rr(-w / 2 - 20, -280, w + 40, 30, 6); fs('#a5703f'); },
  rentree(p, t) { rr(-170, -110, 340, 220, 16); fs('#2b2b33', 8); text('MA', 0, -60, 30, '#fff', 800); text('RENTRÉE', 0, 0, 64, '#fff', 800); text(p.sub || 'EN CP', 0, 60, 28, '#fff', 700); drawProp({ kind: 'star', x: 160, y: 60, scale: 0.4 }, t); },
  cahier(p, t) { rr(-90, -120, 180, 240, 10); fs(p.color || '#d94a4a'); rr(-60, -80, 120, 50, 6); fs('#fff', 5); if (p.signed) { g.beginPath(); g.moveTo(-50, 50); g.bezierCurveTo(-20, 0, 0, 90, 50, 30); g.lineWidth = 5; g.strokeStyle = '#2f4a8a'; g.stroke(); } },
  bigclock(p, t) { circ(0, 0, 170); fs('#fff', 14); circ(0, 0, 150); fs(null, 4); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; line([[Math.sin(a) * 130, -Math.cos(a) * 130], [Math.sin(a) * 145, -Math.cos(a) * 145]], 8, OL); } const hA = (p.h ?? 12) / 12 * Math.PI * 2, mA = (p.m ?? 0) / 60 * Math.PI * 2; line([[0, 0], [Math.sin(hA) * 80, -Math.cos(hA) * 80]], 14, OL); line([[0, 0], [Math.sin(mA) * 120, -Math.cos(mA) * 120]], 9, OL); circ(0, 0, 12); fs(OL, 0); },
  map(p, t) { rr(-260, -300, 520, 600, 10); fs('#f6efe0', 8); rr(-120, -280, 240, 50, 6); fs('#2f6f6a', 0); text('LA FRANCE', 0, -254, 30, '#fff', 800); g.beginPath(); g.moveTo(-40, -200); g.lineTo(80, -170); g.lineTo(170, -60); g.lineTo(140, 80); g.lineTo(150, 200); g.lineTo(20, 220); g.lineTo(-120, 180); g.lineTo(-150, 40); g.lineTo(-200, -40); g.lineTo(-120, -110); g.closePath(); fs('#9fd38a', 7); for (let i = 0; i < 9; i++) drawProp({ kind: 'note', x: -100 + (i * 53) % 240, y: -120 + (i * 97) % 300, scale: 0.4, color: PAL[i % 8] }, t); },
  arm(p, t) {   // arm entering the frame from an edge: from -> hand, optional held item
    const sk = p.skin || '#f0c29a', a = p.from || [900, 2000], b = p.to || [600, 1300];
    limb([a, b], p.thick || 120, p.sleeve || '#7b3fe4'); circ(b[0], b[1], (p.thick || 120) * 0.55); fs(sk);
    if (p.item) drawProp(Object.assign({ x: b[0] + (p.dx || 0), y: b[1] + (p.dy || -40) }, p.item), t);
  },
  wisteria(p, t) { const w = p.w || 1200; for (let i = 0; i < w / 60; i++) for (let j = 0; j < 4; j++) { circ(-w / 2 + i * 60 + (j % 2) * 30, j * 28 + Math.sin(i) * 10, 20); fs(j % 2 ? '#a58bd6' : '#8f73c8', 3); } },
  parasol(p, t) { line([[0, 0], [0, -500]], 14, '#ddd'); g.beginPath(); g.moveTo(-300, -460); g.quadraticCurveTo(0, -640, 300, -460); g.closePath(); fs('#f4f4f4'); },
  deckchair(p, t) { g.beginPath(); g.moveTo(-160, 0); g.lineTo(-120, -620); g.lineTo(120, -620); g.lineTo(160, 0); g.closePath(); fs('#fff', 8); g.save(); g.clip(); for (let i = 0; i < 6; i++) { g.fillStyle = '#4f86c6'; g.fillRect(-160 + i * 60, -620, 30, 640); } g.restore(); },
};

// ------------------------------------------------------------------ environments
function dots(x0, y0, x1, y1, step, r, col, seed = 1) {
  g.fillStyle = col; const rnd = rng(seed);
  for (let y = y0, row = 0; y < y1; y += step, row++) for (let x = x0 + (row % 2) * step / 2; x < x1; x += step) { g.beginPath(); g.arc(x + (rnd() - .5) * 4, y, r, 0, 7); g.fill(); }
}
function wall(col, y1 = FLOOR - 40) { const gr = g.createLinearGradient(0, -400, 0, y1); gr.addColorStop(0, shade(col, 0.12)); gr.addColorStop(1, shade(col, -0.04)); g.fillStyle = gr; g.fillRect(-1200, -1200, 3480, y1 + 1200); }
function floorWood(col = '#b98a5e', y0 = FLOOR - 40) {
  g.fillStyle = col; g.fillRect(-1200, y0, 3480, 2400);
  g.strokeStyle = shade(col, -0.15); g.lineWidth = 4;
  for (let i = 0; i < 14; i++) { const y = y0 + 30 + i * i * 9; g.beginPath(); g.moveTo(-1200, y); g.lineTo(2280, y); g.stroke(); }
  rr(-1200, y0 - 30, 3480, 34, 0); fs(shade(col, 0.35), 6);
}
function floorTiles(c1, c2, y0 = FLOOR - 40, size = 160) {
  g.fillStyle = c1; g.fillRect(-1200, y0, 3480, 2400);
  g.fillStyle = c2; for (let i = -10; i < 30; i++) for (let j = 0; j < 14; j++) if ((i + j) % 2 === 0) g.fillRect(-1200 + i * size + 1200 % size, y0 + j * size * 0.6, size, size * 0.6);
  rr(-1200, y0 - 24, 3480, 28, 0); fs(shade(c1, 0.2), 6);
}
function windowFrame(x, y, w, h, night, opts = {}) {
  rr(x - 18, y - 18, w + 36, h + 36, 10); fs(opts.frame || '#f6efe2');
  g.save(); rr(x, y, w, h, 4); g.clip();
  if (night) nightSky(x, y, w, h, opts); else { const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, '#9fd3f0'); gr.addColorStop(1, '#e6f4fb'); g.fillStyle = gr; g.fillRect(x, y, w, h); for (let i = 0; i < 3; i++) { ell(x + w * (0.2 + i * 0.35), y + h * 0.8, w * 0.22, h * 0.18); fs('#8cc66a', 0); } }
  g.restore();
  rr(x, y, w, h, 4); fs(null, 8);
  line([[x + w / 2, y], [x + w / 2, y + h]], 14, opts.frame || '#f6efe2'); line([[x, y + h / 2], [x + w, y + h / 2]], 14, opts.frame || '#f6efe2');
  rr(x - 40, y + h + 10, w + 80, 34, 8); fs(opts.frame || '#f6efe2');
}
function nightSky(x, y, w, h, opts = {}) {
  const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, '#16244f'); gr.addColorStop(1, '#2b3d72'); g.fillStyle = gr; g.fillRect(x, y, w, h);
  const r = rng(77);
  for (let i = 0; i < Math.round(w * h / 9000); i++) { const sx = x + r() * w, sy = y + r() * h * 0.7, tw = 0.5 + 0.5 * Math.sin(T * 3 + i); g.globalAlpha = 0.4 + 0.6 * tw; circ(sx, sy, 2 + r() * 3); g.fillStyle = '#fff6d8'; g.fill(); }
  g.globalAlpha = 1;
  if (opts.moon !== false) { const mx = x + w * (opts.moonX ?? 0.3), my = y + h * (opts.moonY ?? 0.18); g.save(); g.shadowColor = 'rgba(255,240,190,.7)'; g.shadowBlur = 40; circ(mx, my, 60); g.fillStyle = '#f6e7b0'; g.fill(); g.restore(); circ(mx - 18, my - 10, 12); g.fillStyle = '#e6d396'; g.fill(); circ(mx + 20, my + 18, 8); g.fill(); }
  if (opts.shooting) { const k = (T * 0.6) % 1; const sx = x + w * (0.9 - k * 0.6), sy = y + h * (0.1 + k * 0.25); const gr2 = g.createLinearGradient(sx, sy, sx + 160, sy - 70); gr2.addColorStop(0, 'rgba(255,255,255,0.95)'); gr2.addColorStop(1, 'rgba(255,255,255,0)'); line([[sx, sy], [sx + 160, sy - 70]], 5, gr2); }
  if (opts.town !== false) { const r2 = rng(3); for (let i = 0; i < 14; i++) { const bw = 80 + r2() * 90, bh = 120 + r2() * 200, bx = x + i * (w / 12) - 40; g.fillStyle = '#1b2547'; g.fillRect(bx, y + h - bh, bw, bh); for (let wy = y + h - bh + 25; wy < y + h - 20; wy += 45) for (let wx = bx + 15; wx < bx + bw - 20; wx += 35) if (r2() < 0.45) { g.fillStyle = '#f7d774'; g.fillRect(wx, wy, 16, 20); } } }
}
function bunting(y, cols = ['#ff7a1a', '#ffd23f', '#4fc3f7', '#ff5d7a', '#7bd389', '#a58bd6'], x0 = -300, x1 = 1380, sag = 60) {
  g.beginPath(); g.moveTo(x0, y); g.quadraticCurveTo((x0 + x1) / 2, y + sag * 2, x1, y); g.lineWidth = 4; g.strokeStyle = OL; g.stroke();
  const n = Math.round((x1 - x0) / 70);
  for (let i = 0; i < n; i++) { const u = (i + 0.5) / n, px = x0 + (x1 - x0) * u, py = y + sag * 4 * u * (1 - u); g.beginPath(); g.moveTo(px - 26, py); g.lineTo(px + 26, py); g.lineTo(px, py + 56); g.closePath(); fs(cols[i % cols.length], 5); }
}
function stringLights(y, x0 = -300, x1 = 1380) {
  g.beginPath(); g.moveTo(x0, y); g.quadraticCurveTo((x0 + x1) / 2, y + 110, x1, y); g.lineWidth = 3; g.strokeStyle = '#333'; g.stroke();
  for (let i = 0; i < 22; i++) { const u = (i + .5) / 22, px = x0 + (x1 - x0) * u, py = y + 220 * u * (1 - u) + 12; const on = 0.7 + 0.3 * Math.sin(T * 4 + i * 1.7); g.save(); g.shadowColor = '#ffd36b'; g.shadowBlur = 18 * on; ell(px, py, 10, 14); g.fillStyle = ['#ffd36b', '#ff8a5b', '#8be0ff', '#b6ff8a'][i % 4]; g.fill(); g.restore(); }
}

const ENVS = {
  maternity(o) {   // peach polka-dot hospital room
    wall(o.wall || '#f3c39a'); dots(-400, -400, 1500, FLOOR - 60, 70, 4, 'rgba(160,100,70,0.18)', 4);
    if (o.window !== false) windowFrame(o.winX ?? -60, 160, 420, 520, o.night ?? (SPEC.time === 'night'), { town: true, moonX: 0.35 });
    if (o.door !== false) { rr(o.doorX ?? 620, 380, 380, 1000, 8); fs('#e9d3b2'); rr((o.doorX ?? 620) + 40, 430, 300, 420, 8); fs('#f3e2c8', 6); }
    if (o.board) { g.save(); g.translate(o.boardX ?? 330, 160); rr(-170, -90, 340, 180, 14); fs('#fbfaf6', 8); fitText(o.board, 0, 6, 92, 300, '#2f6f6a', 700); g.restore(); }
    floorWood(o.floor || '#9a6a45');
  },
  hospital(o) {   // pale hospital room with bed (v3)
    wall('#efe6d2'); dots(-400, -400, 1500, FLOOR - 400, 80, 7, 'rgba(120,170,140,0.25)', 2);
    rr(-1200, FLOOR - 420, 3480, 380, 0); fs('#e6d2ad', 0);
    windowFrame(o.winX ?? 300, 120, 400, 420, false); if (o.board) { g.save(); g.translate(250, 110); rr(-150, -80, 300, 160, 14); fs('#fbfaf6', 8); fitText(o.board, 0, 6, 80, 260, '#2f6f6a', 700); g.restore(); }
    rr(700, 300, 360, 1100, 8); fs('#dfe7ec'); rr(740, 380, 120, 300, 30); fs('#bcd3df', 6);
    floorTiles('#cfd6d6', '#dde3e2');
  },
  livingroom(o) {
    wall(o.wall || '#eadcc2'); rr(-1200, FLOOR - 520, 3480, 480, 0); fs(o.wainscot || '#d8c6a6', 0); line([[-1200, FLOOR - 520], [2280, FLOOR - 520]], 10, shade(o.wainscot || '#d8c6a6', -0.2));
    windowFrame(o.winX ?? 360, 200, 380, 460, o.night ?? (SPEC.time === 'night'), { town: false });
    drawProp({ kind: 'frame', x: 130, y: 420 }, T); drawProp({ kind: 'clock', x: 920, y: 280 }, T);
    rr(820, 480, 220, 26, 6); fs('#a26b3f'); for (let i = 0; i < 6; i++) { rr(830 + i * 32, 400, 26, 80, 4); fs(['#e0533b', '#4fa3e0', '#ffd23f', '#7bd389', '#a58bd6', '#ff7a1a'][i], 4); }
    if (o.bunting) bunting(80);
    floorWood(o.floor || '#c79b6c');
  },
  kitchen(o) {
    wall(o.wall || '#dfeadb'); for (let i = 0; i < 4; i++) { rr(-100 + i * 330, 120, 300, 260, 10); fs('#f6f1e4'); rr(-100 + i * 330 + 130, 300, 40, 14, 7); fs('#b0a58e', 4); }
    rr(-1200, FLOOR - 560, 3480, 140, 0); g.fillStyle = '#fff'; g.fill(); for (let i = 0; i < 40; i++) { line([[-1200 + i * 90, FLOOR - 560], [-1200 + i * 90, FLOOR - 420]], 3, '#cfd8d8'); }
    windowFrame(380, 420, 320, 300, o.night ?? (SPEC.time === 'night'), { town: false });
    if (o.bunting !== false) bunting(40);
    rr(-1200, FLOOR - 420, 3480, 380, 0); fs('#a8c6b0', 0);
    floorTiles('#e6c9b5', '#d4ad94');
  },
  night_window(o) {   // looking out of a window at night (full frame)
    g.fillStyle = '#f3e7d3'; g.fillRect(-1200, -1200, 3480, 4400);
    g.save(); rr(80, 60, 920, 1360, 6); g.clip(); nightSky(80, 60, 920, 1360, { shooting: o.shooting ?? true, moonX: 0.32, moonY: 0.15 }); g.restore();
    rr(80, 60, 920, 1360, 6); fs(null, 10);
    line([[540, 60], [540, 1420]], 18, '#f6efe2');
    for (const s of [0, 1]) { g.beginPath(); const cx = s ? 1080 : 0; g.moveTo(cx, -100); g.quadraticCurveTo(cx + (s ? -160 : 160), 600, cx + (s ? -90 : 90), 1450); g.lineTo(cx, 1450); g.closePath(); fs('#fbf6ee'); }
    rr(40, 1420, 1000, 50, 8); fs('#f6efe2');
    rr(200, 1560, 680, 260, 20); fs('#f4f4f4'); for (let i = 0; i < 12; i++) line([[230 + i * 54, 1580], [230 + i * 54, 1800]], 8, '#d8d8d8');
    if (o.towel !== false) { rr(420, 1500, 230, 360, 8); fs('#fff'); for (let i = 0; i < 5; i++) { rr(420, 1530 + i * 60, 230, 26, 0); fs(i % 2 ? '#4fa3e0' : '#f7d33c', 0); } rr(420, 1500, 230, 360, 8); fs(null, 7); }
  },
  night_sky(o) { g.save(); nightSky(-200, -200, 1480, 2400, { shooting: true, moonX: 0.3, moonY: 0.18 }); g.restore(); },
  night_town(o) {
    nightSky(-200, -200, 1480, 1800, { town: false, moonX: 0.7, moonY: 0.2, shooting: true });
    const r = rng(9); for (let i = 0; i < 6; i++) { const bx = -100 + i * 230, bh = 380 + r() * 160; g.beginPath(); g.moveTo(bx, 1920); g.lineTo(bx, FLOOR - bh + 200); g.lineTo(bx + 110, FLOOR - bh + 60); g.lineTo(bx + 220, FLOOR - bh + 200); g.lineTo(bx + 220, 1920); g.closePath(); fs('#4a4f73'); g.beginPath(); g.moveTo(bx - 20, FLOOR - bh + 210); g.lineTo(bx + 110, FLOOR - bh + 50); g.lineTo(bx + 240, FLOOR - bh + 210); fs('#6b4a5a'); rr(bx + 70, FLOOR - bh + 300, 80, 90, 6); fs(r() < .6 ? '#f7d774' : '#2b3358', 6); }
  },
  classroom(o) {
    wall(o.wall || '#f1e7c9'); rr(-1200, FLOOR - 500, 3480, 460, 0); fs('#e3d3ae', 0);
    rr(60, 120, 960, 480, 12); fs('#2f5d4a', 16, '#8a6a46');
    g.save(); g.globalAlpha = 0.5; for (let r2 = 0; r2 < 2; r2++) { g.beginPath(); for (let x = 120; x < 960; x += 10) g.lineTo(x, 200 + r2 * 40 + Math.sin(x / 22) * 10); g.lineWidth = 5; g.strokeStyle = '#e6efe9'; g.stroke(); } g.restore();
    if (o.board) fitText(o.board, 540, 430, o.boardSize || 110, 860, '#f5f1e6', 800);
    if (o.board2) fitText(o.board2, 540, 540, 54, 860, '#cfe3d6', 700);
    rr(80, 650, 160, 220, 10); fs('#ffd23f'); text('A', 160, 760, 120, OL, 800);
    rr(860, 650, 170, 120, 10); fs('#9ad0f2'); text('1 2 3', 945, 710, 38, OL, 800);
    floorTiles(o.floor1 || '#d9c9a8', o.floor2 || '#c9b48c');
  },
  street(o) {   // town square / fête de la musique
    const night = o.night ?? (SPEC.time === 'night');
    if (night) nightSky(-300, -300, 1700, 900, { town: false, moon: true, moonX: 0.8, moonY: 0.4 }); else { g.fillStyle = '#bfe3f2'; g.fillRect(-1200, -1200, 3480, 2000); }
    const cols = ['#d9cde3', '#f0dcc0', '#c9d8e8', '#ead2cf'];
    for (let i = 0; i < 5; i++) { const bx = -260 + i * 330; rr(bx, 300 - (i % 2) * 80, 330, 1200, 0); fs(cols[i % 4], 6); for (let r2 = 0; r2 < 3; r2++) for (let c = 0; c < 2; c++) { rr(bx + 60 + c * 140, 400 - (i % 2) * 80 + r2 * 220, 90, 140, 6); fs(night ? '#f7d774' : '#2d3e6e', 6); } }
    rr(-1200, FLOOR - 260, 3480, 220, 0); fs('#7fb069', 0); for (let i = 0; i < 9; i++) { circ(-200 + i * 180, FLOOR - 250, 110); fs('#6aa85a', 6); }
    if (o.stalls !== false) for (let i = 0; i < 3; i++) { const sx = -100 + i * 450; for (let j = 0; j < 6; j++) { rr(sx + j * 50, FLOOR - 380, 50, 70, 0); fs(j % 2 ? '#fff' : '#e0533b', 4); } }
    if (night) stringLights(o.lightsY ?? 120); bunting(o.buntingY ?? 40);
    g.fillStyle = '#6b6f80'; g.fillRect(-1200, FLOOR - 40, 3480, 2400); for (let i = 0; i < 12; i++) { rr(-200 + i * 180, FLOOR + 200, 90, 16, 8); fs('#e9e9e9', 0); }
    rr(-1200, FLOOR - 60, 3480, 40, 0); fs('#a8aab8', 6);
  },
  school_gate(o) {
    g.fillStyle = '#cfe9f5'; g.fillRect(-1200, -1200, 3480, 2200);
    rr(80, 260, 920, 900, 6); fs('#f2d7a8'); rr(380, 120, 320, 200, 6); fs('#e9c48a'); g.beginPath(); g.moveTo(340, 130); g.lineTo(540, 20); g.lineTo(740, 130); fs('#c96b4f'); drawProp({ kind: 'clock', x: 540, y: 210, scale: 0.7 }, T);
    for (let r2 = 0; r2 < 3; r2++) for (let c = 0; c < 5; c++) { rr(130 + c * 175, 360 + r2 * 220, 110, 150, 6); fs('#9fc8e6', 6); }
    for (const tx of [-60, 1100]) { rr(tx - 24, 700, 48, 700, 10); fs('#8a5a3a'); circ(tx, 640, 200); fs('#7cc06a'); }
    for (let i = -6; i < 24; i++) rr(i * 60, 980, 14, 440, 6), fs('#3b3b3b', 0);
    rr(-1200, 980, 3480, 20, 0); fs('#3b3b3b', 0);
    g.fillStyle = '#e8dcc6'; g.fillRect(-1200, FLOOR - 40, 3480, 2400); rr(-1200, FLOOR - 50, 3480, 20, 0); fs('#d0c0a4', 0);
    if (o.leaves !== false) { const r = rng(4); for (let i = 0; i < 30; i++) { ell(r() * 1080, FLOOR + r() * 450, 12, 6, r() * 3); fs('#d9a441', 0); } }
  },
  bedroom(o) {
    wall(o.wall || '#d9d2ec'); windowFrame(160, 220, 360, 420, o.night ?? (SPEC.time === 'night'), { town: true });
    rr(700, 260, 240, 300, 8); fs('#ffd23f', 8); circ(820, 380, 60); fs('#ff7a1a', 6);
    drawProp({ kind: 'bed', x: 560, y: FLOOR + 40, scale: 1 }, T);
    floorWood(o.floor || '#c79b6c');
  },
  shop(o) {
    wall('#f4f1ea'); for (let s = 0; s < 4; s++) { rr(-100, 200 + s * 260, 1300, 26, 6); fs('#cfc6b4'); for (let i = 0; i < 16; i++) { rr(-80 + i * 80, 120 + s * 260, 60, 80, 8); fs(['#ff5d7a', '#4fc3f7', '#ffd23f', '#7bd389', '#a58bd6', '#ff7a1a'][(i + s) % 6], 5); } }
    floorTiles('#e8e3d8', '#d8d1c2');
  },
  bar(o) {
    g.fillStyle = '#a5503a'; g.fillRect(-1200, -1200, 3480, 2700);
    for (let y = -200; y < FLOOR; y += 60) for (let x = -400 + ((y / 60) % 2) * 60; x < 1500; x += 120) { rr(x, y, 112, 52, 4); fs('#b8604a', 3, '#8a3f2d'); }
    for (let s = 0; s < 3; s++) { rr(-100, 260 + s * 220, 1300, 22, 4); fs('#6b4630'); for (let i = 0; i < 14; i++) { rr(-60 + i * 85, 120 + s * 220, 40, 140, 10); fs(['#2f7f4f', '#3a5fa8', '#c9a227', '#a83a3a'][(i + s) % 4], 5); } }
    rr(-1200, FLOOR - 500, 3480, 520, 0); fs('#5a3a26', 8); for (let i = 0; i < 12; i++) rr(-100 + i * 120, FLOOR - 440, 100, 160, 8), fs('#6e4a33', 5);
    g.fillStyle = '#3a2a22'; g.fillRect(-1200, FLOOR, 3480, 2400);
  },
  plain(o) { g.fillStyle = o.color || '#f4e3cc'; g.fillRect(-1200, -1200, 3480, 4400); if (o.dots !== false) dots(-400, -400, 1500, 2400, 80, 5, 'rgba(160,100,70,0.12)', 6); },
  bokeh(o) {   // blurred colourful background for dream / memory moments
    g.fillStyle = o.color || '#f4dccf'; g.fillRect(-1200, -1200, 3480, 4400); const r = rng(21);
    for (let i = 0; i < 70; i++) { g.globalAlpha = 0.18 + r() * 0.25; circ(r() * 1300 - 100, r() * 2100 - 100 + Math.sin(T + i) * 8, 20 + r() * 60); g.fillStyle = ['#ff8aa5', '#8bd0ff', '#ffd36b', '#a58bd6', '#9be09b'][i % 5]; g.fill(); }
    g.globalAlpha = 1;
  },
};

Object.assign(ENVS, {
  maternity_out(o) {   // hospital facade at night with the MATERNITÉ sign
    const night = o.night ?? true;
    if (night) nightSky(-300, -300, 1700, 900, { town: false, moonX: 0.75, moonY: 0.3, moon: true }); else { g.fillStyle = '#bfe3f2'; g.fillRect(-1200, -1200, 3480, 2000); }
    rr(0, 120, 1080, 2000, 0); fs('#ece3d2', 8); rr(140, 40, 800, 130, 16); fs('#2f8f5b', 8); fitText(o.sign || 'MATERNITÉ', 540, 106, 86, 740, '#fff', 800);
    for (let r2 = 0; r2 < 5; r2++) for (let c = 0; c < 4; c++) { rr(90 + c * 250, 250 + r2 * 280, 150, 200, 6); fs((r2 + c) % 3 ? (night ? '#f7d774' : '#9fc8e6') : '#2d3e6e', 7); line([[165 + c * 250, 250 + r2 * 280], [165 + c * 250, 450 + r2 * 280]], 6, '#ece3d2'); }
  },
  driveway(o) {   // summer street: houses with red roofs, trees, gravel
    g.fillStyle = '#d8eef6'; g.fillRect(-1200, -1200, 3480, 2400);
    for (let i = 0; i < 7; i++) { circ(-200 + i * 230, 260 + (i % 2) * 40, 170); fs('#6aa85a', 7); }
    const hs = [['#f6d9a0', 600, 380], ['#f3c4c4', -150, 520], ['#efe4c8', 1000, 470]];
    for (const [c, x, w] of hs) { rr(x, 450, w, 1000, 0); fs(c, 8); g.beginPath(); g.moveTo(x - 40, 460); g.lineTo(x + w / 2, 260); g.lineTo(x + w + 40, 460); g.closePath(); fs('#d0553b'); for (let k = 0; k < 2; k++) { rr(x + 50 + k * (w - 170), 560, 110, 140, 6); fs('#9fc8e6', 6); } }
    rr(-1200, FLOOR - 220, 3480, 30, 0); fs('#ddd', 5); for (let i = 0; i < 30; i++) rr(-200 + i * 50, FLOOR - 330, 14, 120, 4), fs('#f4f4f4', 4);
    g.fillStyle = '#e8e0d0'; g.fillRect(-1200, FLOOR - 190, 3480, 2400); dots(-300, FLOOR - 160, 1400, 2400, 60, 7, 'rgba(150,130,110,0.35)', 3);
  },
  pool(o) {   // garden party at grandma's: pink house, wisteria, pool at the bottom
    g.fillStyle = '#f2cfd0'; g.fillRect(-1200, -1200, 3480, 2400); rr(-1200, -1200, 3480, 1300, 0); fs('#f2cfd0', 0);
    g.fillStyle = '#c85a4a'; g.fillRect(-1200, -40, 3480, 70);
    for (let i = 0; i < 4; i++) { rr(-60 + i * 300, 180, 200, 260, 8); fs('#cfe6ef', 7); }
    drawProp({ kind: 'wisteria', x: 540, y: 120, w: 1500 }, T);
    if (o.parasol !== false) drawProp({ kind: 'parasol', x: 820, y: 1000 }, T);
    rr(-1200, 900, 3480, 500, 0); fs('#e9dcc6', 0);
    rr(-1200, o.poolY ?? 1420, 3480, 1200, 0); fs('#3aa0d8', 8); for (let i = 0; i < 8; i++) { g.beginPath(); g.moveTo(-100 + i * 180, (o.poolY ?? 1420) + 80 + (i % 3) * 120); g.quadraticCurveTo(-60 + i * 180 + Math.sin(T * 2 + i) * 10, (o.poolY ?? 1420) + 60 + (i % 3) * 120, -10 + i * 180, (o.poolY ?? 1420) + 80 + (i % 3) * 120); g.lineWidth = 6; g.strokeStyle = '#8fd0f2'; g.stroke(); }
    drawProp({ kind: 'lifebuoy', x: 200, y: (o.poolY ?? 1420) + 200 + Math.sin(T * 2) * 6, scale: 0.9 }, T); drawProp({ kind: 'ball', x: 800, y: (o.poolY ?? 1420) + 120 + Math.sin(T * 2 + 1) * 6 }, T);
  },
  terrace(o) {   // seen from above: wooden planks (night tint)
    g.fillStyle = '#b5885c'; g.fillRect(-1200, -1200, 3480, 4400); for (let i = -20; i < 40; i++) line([[-1200 + i * 120, -1200], [-1200 + i * 120, 3200]], 5, '#8f6540');
    for (let i = 0; i < 30; i++) for (let j = -10; j < 40; j++) if ((i + j) % 5 === 0) line([[-1200 + i * 120, j * 180], [-1080 + i * 120, j * 180]], 4, '#8f6540');
    if (o.night) { g.fillStyle = 'rgba(30,40,90,0.28)'; g.fillRect(-1200, -1200, 3480, 4400); }
  },
  backyard_night(o) {   // garden terrace at night: fence, string lights, barbecue
    nightSky(-300, -300, 1700, 1300, { town: false, moon: false, shooting: true });
    for (let i = 0; i < 10; i++) { rr(-200 + i * 160, 700, 150, 700, 6); fs('#7a5a44', 6); }
    for (let i = 0; i < 4; i++) { circ(100 + i * 300, 640, 120); fs('#24324f', 0); }
    stringLights(620);
    g.fillStyle = '#9a7048'; g.fillRect(-1200, FLOOR - 60, 3480, 2400); for (let i = 0; i < 30; i++) line([[-1200, FLOOR - 60 + i * 50], [2280, FLOOR - 60 + i * 50]], 4, '#7a5636');
    g.fillStyle = 'rgba(30,40,90,0.2)'; g.fillRect(-1200, -1200, 3480, 4400);
  },
  kebab(o) {
    nightSky(-300, -400, 1700, 700, { town: false, moon: false }); bunting(-20);
    rr(-100, 100, 1280, 2000, 0); fs('#f3e3c0', 8);
    rr(-100, 100, 1280, 190, 0); fs('#c8283a', 8); text(o.sign || 'KEBAB', 540, 196, 140, '#fff', 800);
    for (let i = 0; i < 16; i++) { g.beginPath(); g.arc(-60 + i * 80, 300, 40, 0, Math.PI); fs(i % 2 ? '#fff' : '#2f8f5b', 5); }
    rr(40, 420, 560, 760, 10); fs('#ffe6a8', 8); rr(150, 470, 180, 620, 30); fs('#9a5a2a', 7); for (let i = 0; i < 8; i++) line([[160, 520 + i * 70], [320, 520 + i * 70]], 6, '#6b3a1a'); rr(400, 480, 120, 260, 8); fs('#2f6f4a', 6); text('MENU', 460, 520, 30, '#fff', 800);
    rr(660, 420, 360, 960, 8); fs('#8a5a3a', 8); rr(700, 480, 280, 300, 8); fs('#fff6dc', 6); rr(730, 560, 220, 90, 10); fs('#2f8f5b', 0); text('OUVERT', 840, 605, 40, '#fff', 800);
    rr(-100, FLOOR - 220, 1280, 180, 0); fs('#c8283a', 6); for (let i = 0; i < 9; i++) rr(-60 + i * 140, FLOOR - 190, 110, 120, 6), fs('#e8505f', 5);
    g.fillStyle = '#6b6f80'; g.fillRect(-1200, FLOOR - 40, 3480, 2400); for (let i = 0; i < 12; i++) { rr(-200 + i * 180, FLOOR + 260, 90, 16, 8); fs('#e9e9e9', 0); }
  },
  mairie(o) {
    wall('#efe3c4'); for (let i = 0; i < 4; i++) { rr(-40 + i * 300, 80, 240, 300, 10); fs('#c99a5e', 8); for (let k = 0; k < 4; k++) { rr(-20 + i * 300 + (k % 2) * 110, 100 + Math.floor(k / 2) * 140, 90, 110, 4); fs(['#f7c4cf', '#9ad0f2', '#fff', '#ffd23f'][k], 4); } }
    rr(-1200, 760, 3480, 640, 0); fs('#e2cfa6', 0); for (let i = 0; i < 6; i++) rr(-100 + i * 260, 820, 220, 560, 6), fs('#d6bf92', 5);
    g.fillStyle = '#b48a5a'; g.fillRect(-1200, FLOOR - 40, 3480, 2400);
  },
  counter_front(o) {   // the mairie counter seen from the visitor (desk front with tiles)
    ENVS.mairie(o); rr(-1200, 1180, 3480, 900, 0); fs('#e9d3b0', 8); for (let i = 0; i < 18; i++) for (let j = 0; j < 6; j++) rr(-200 + i * 110, 1240 + j * 110, 96, 96, 6), fs('#dcc29a', 4);
  },
  cantine(o) {
    wall('#e9eef0'); for (let i = 0; i < 6; i++) { rr(-80 + i * 220, 60, 180, 300, 6); fs('#cfe6ef', 7); }
    rr(-1200, 640, 3480, 70, 10); fs('#fff', 6);
    if (o.kids !== false) for (let i = 0; i < 14; i++) { circ(-60 + i * 90, 600, 36); fs(HAIRS[i % 7], 5); rr(-90 + i * 90, 630, 60, 30, 8); fs(PAL[i % 8], 4); }
    g.fillStyle = '#d8c3a0'; g.fillRect(-1200, 700, 3480, 2400); for (let i = 0; i < 20; i++) line([[-1200, 760 + i * 60], [2280, 760 + i * 60]], 3, '#c4ad88');
  },
  diner(o) {   // white brick wall, pendant lamp, checker floor (home / kitchen)
    g.fillStyle = '#f3f0ea'; g.fillRect(-1200, -1200, 3480, 2700); for (let y = -200; y < FLOOR; y += 50) for (let x = -400 + ((y / 50) % 2) * 50; x < 1500; x += 100) { rr(x, y, 96, 46, 3); fs(null, 2, '#e2ddd3'); }
    line([[540, -100], [540, 260]], 6, '#555'); g.beginPath(); g.arc(540, 330, 110, Math.PI, 0); g.closePath(); fs('#f4e4b0', 7);
    floorTiles('#efe2c8', '#8a6a4a', FLOOR - 40, 140);
  },
  livingroom_xmas(o) {   // family living room in winter: patterned rug, wrapping paper
    ENVS.livingroom(Object.assign({ night: true }, o));
    g.fillStyle = '#2f3f7a'; g.fillRect(-1200, FLOOR - 40, 3480, 2400); const r = rng(5);
    for (let i = 0; i < 18; i++) for (let j = 0; j < 8; j++) { g.save(); g.translate(-200 + i * 90 + (j % 2) * 45, FLOOR + 20 + j * 70); g.rotate(Math.PI / 4); g.fillStyle = (i + j) % 3 ? '#e0533b' : '#f2efe6'; g.fillRect(-14, -14, 28, 28); g.restore(); }
    for (let i = 0; i < 9; i++) { rr(r() * 1080 - 60, FLOOR + 80 + r() * 400, 110, 60, 10); fs(PAL[i % 8], 5); }
  },
  concert(o) {   // town square at night with a stage
    ENVS.street(Object.assign({ night: true, stalls: false }, o));
    g.save(); g.globalAlpha = 0.25; for (const sx of [250, 830]) { g.beginPath(); g.moveTo(sx, 200); g.lineTo(sx - 200, 1300); g.lineTo(sx + 200, 1300); g.closePath(); g.fillStyle = '#ffd6f0'; g.fill(); } g.restore();
  },
});

// ------------------------------------------------------------------ fx
function fx(kind, t) {
  const r = rng(hash(kind) + 3);
  if (kind === 'notes') for (let i = 0; i < 8; i++) { const k = (t * 0.25 + r()) % 1; drawProp({ kind: 'note', x: 100 + r() * 880 + Math.sin(t * 2 + i) * 30, y: 1500 - k * 1400, scale: 0.9, color: ['#ff5d7a', '#4fc3f7', '#ffd23f', '#7bd389'][i % 4] }, t); }
  if (kind === 'confetti') for (let i = 0; i < 70; i++) { const k = (t * 0.3 + r()) % 1; g.save(); g.translate(r() * 1080 + Math.sin(t * 3 + i) * 30, -100 + k * 2100); g.rotate(t * 4 + i); g.fillStyle = ['#ff5d7a', '#4fc3f7', '#ffd23f', '#7bd389', '#a58bd6'][i % 5]; g.fillRect(-12, -7, 24, 14); g.restore(); }
  if (kind === 'hearts') for (let i = 0; i < 8; i++) { const k = (t * 0.3 + r()) % 1; g.globalAlpha = 1 - k; drawProp({ kind: 'heart', x: 200 + r() * 680, y: 1200 - k * 700, scale: 0.7 }, t); g.globalAlpha = 1; }
  if (kind === 'zzz') for (let i = 0; i < 3; i++) { const k = (t * 0.4 + i / 3) % 1; g.globalAlpha = 1 - k; text('z', 700 + k * 120, 500 - k * 300, 60 + i * 20, '#4f6b9a', 800); g.globalAlpha = 1; }
  if (kind === 'sparkle') for (let i = 0; i < 12; i++) { const s = Math.abs(Math.sin(t * 3 + i * 1.3)); drawProp({ kind: 'star', x: r() * 1080, y: 200 + r() * 1300, scale: 0.35 * s }, t); }
  if (kind === 'rain') { g.strokeStyle = 'rgba(180,200,230,0.6)'; g.lineWidth = 4; for (let i = 0; i < 120; i++) { const k = (t * 1.6 + r()) % 1, x = r() * 1200; g.beginPath(); g.moveTo(x, k * 2000 - 100); g.lineTo(x - 12, k * 2000 - 50); g.stroke(); } }
  if (kind === 'leaves') for (let i = 0; i < 16; i++) { const k = (t * 0.15 + r()) % 1; g.save(); g.translate(r() * 1080 + Math.sin(t + i) * 60, k * 2000 - 100); g.rotate(t * 2 + i); ell(0, 0, 14, 7); fs('#d9a441', 3); g.restore(); }
}

// ------------------------------------------------------------------ shot
window.setupShot = function setupShot(spec, cast) { SPEC = spec; CAST = cast || {}; return true; };

Object.assign(ENVS, {
  tennis(o) {   // outdoor tennis court seen from the baseline, green surround
    wall('#bfe3f2'); rr(-1200, 360, 3480, 400, 0); fs('#8cc48a', 0);
    for (let i = 0; i < 5; i++) circ(-40 + i * 300, 420, 160), fs('#6fae6b', 8);
    rr(-1200, 700, 3480, 1400, 0); fs(o.surface || '#c8704a', 0);
    line([[60, 760], [1020, 760]], 10, '#fff'); line([[60, 760], [-200, 1920]], 10, '#fff'); line([[1020, 760], [1280, 1920]], 10, '#fff'); line([[540, 900], [540, 1500]], 8, '#fff'); line([[150, 1100], [930, 1100]], 8, '#fff');
    rr(-100, 850, 1280, 130, 0); g.save(); g.globalAlpha = 0.45; g.fillStyle = '#222'; for (let i = 0; i < 64; i++) g.fillRect(-100 + i * 20, 850, 3, 130); for (let j = 0; j < 7; j++) g.fillRect(-100, 850 + j * 20, 1280, 3); g.restore(); rr(-100, 840, 1280, 16, 4); fs('#fff', 4);
  },
});
function camAt(t) {
  const c = SPEC.camera || {}; const d = SPEC.duration || 2;
  const k = c.ease === false ? Math.min(1, t / d) : ease(t / d) * 0.5 + Math.min(1, t / d) * 0.5;
  const z0 = (c.zoom ?? [1, 1.05])[0], z1 = (c.zoom ?? [1, 1.05])[1] ?? z0;
  const a = c.at || [540, 960], b = c.to || a;
  let x = lerp(a[0], b[0], k), y = lerp(a[1], b[1], k);
  if (c.shake) { x += Math.sin(t * 40) * c.shake; y += Math.cos(t * 33) * c.shake; }
  return { x, y, z: lerp(z0, z1, k) };
}

window.renderAt = function renderAt(t) {
  T = t + (SPEC.timeOffset || 0);
  const tt = T;
  g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  const cam = camAt(t);
  g.setTransform(cam.z, 0, 0, cam.z, W / 2 - cam.x * cam.z, H / 2 - cam.y * cam.z);
  (ENVS[SPEC.env] || ENVS.plain)(SPEC.envOpts || {});
  const items = [];
  for (const p of SPEC.props || []) items.push({ z: p.z ?? 5, f: () => drawProp(p, tt) });
  for (const a of SPEC.actors || []) items.push({ z: a.z ?? 10, f: () => drawCharacter(a, tt) });
  items.sort((a, b) => a.z - b.z).forEach(i => i.f());
  for (const f of SPEC.fx || []) fx(f, tt);
  // screen-space layers
  g.setTransform(1, 0, 0, 1, 0, 0);
  for (const p of SPEC.overlay || []) drawProp(p, tt);
  if (SPEC.blur) { g.filter = `blur(${SPEC.blur}px)`; g.drawImage(C, 0, 0); g.filter = 'none'; }
  // flash / fade
  if (SPEC.fadeIn && t < SPEC.fadeIn) { g.fillStyle = `rgba(0,0,0,${1 - t / SPEC.fadeIn})`; g.fillRect(0, 0, W, H); }
  if (SPEC.flash && t < 0.18) { g.fillStyle = `rgba(255,255,255,${0.8 * (1 - t / 0.18)})`; g.fillRect(0, 0, W, H); }
  // paper grain + warm wash + soft vignette (the reference's printed-paper look)
  g.globalCompositeOperation = 'overlay'; g.globalAlpha = 0.16; g.drawImage(GRAIN, 0, 0, W, H); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  g.fillStyle = 'rgba(255,214,160,0.05)'; g.fillRect(0, 0, W, H);
  const vg = g.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75); vg.addColorStop(0, 'rgba(60,30,10,0)'); vg.addColorStop(1, 'rgba(60,30,10,0.18)'); g.fillStyle = vg; g.fillRect(0, 0, W, H);
};
window.grab = function grab(q = 0.9) { return C.toDataURL('image/jpeg', q); };
document.fonts.load('800 40px Poppins').then(() => document.fonts.load('700 40px Poppins')).then(() => { window.engineReady = true; });
