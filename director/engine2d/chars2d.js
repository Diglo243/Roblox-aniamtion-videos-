// Flat cartoon characters: big round head, blush, dot eyes, thick dark outline, simple jacket/jeans bodies.
// Drawn in local units (1 = 1 world unit), origin at the feet, canvas y down (up is -y).
import { INK, clamp, lerp, shade } from './core2d.js';

const SKIN_LINE = 0.09;

// ------------------------------------------------------------------ poses --
// arm: [shoulder angle from straight down (+ = away from the body), elbow bend (+ = further out/up)]
// leg: hip swing (+ = forward/outward), knee
function poseFor(action, t, ph, a) {
  const P = { L: [0.18, 0.12], R: [0.18, 0.12], legL: 0, legR: 0, bob: Math.sin(t * 2.2 + ph) * 0.03, lean: 0, low: 0, sit: false, kneel: false, mouth: 0, headTilt: 0, headDy: 0, shake: 0 };
  const s = Math.sin(t * 9 + ph), s2 = Math.sin(t * 4.5 + ph);
  switch (action) {
    case 'talk': case 'sit_talk': P.R = [0.75 + 0.25 * Math.sin(t * 3 + ph), 1.3 + 0.35 * Math.sin(t * 4.3 + ph)]; P.L = [0.25, 0.3 + 0.2 * Math.sin(t * 2.6 + ph)]; P.mouth = 1; break;
    case 'walk': case 'sneak': P.legL = 0.32 * s; P.legR = -0.32 * s; P.L = [0.15 - 0.3 * s, 0.25]; P.R = [0.15 + 0.3 * s, 0.25]; P.bob = Math.abs(s) * 0.12; break;
    case 'run': { const r = Math.sin(t * 16 + ph); P.legL = 0.6 * r; P.legR = -0.6 * r; P.L = [0.5 - 0.5 * r, 1.4]; P.R = [0.5 + 0.5 * r, 1.4]; P.bob = Math.abs(r) * 0.25; P.lean = 0.08; break; }
    case 'wave': P.R = [2.5, 0.4 + 0.45 * Math.sin(t * 10 + ph)]; P.mouth = 0; break;
    case 'point': case 'point_cam': P.R = [1.5, 0.05]; break;
    case 'celebrate': case 'jump': { const j = Math.abs(Math.sin(t * 5 + ph)); P.L = [2.6 + 0.2 * s, 0.2]; P.R = [2.6 - 0.2 * s, 0.2]; P.bob = j * (action === 'jump' ? 0.9 : 0.4); P.legL = P.legR = 0; break; }
    case 'dance': P.L = [1.4 + 1.0 * Math.sin(t * 5 + ph), 0.8]; P.R = [1.4 - 1.0 * Math.sin(t * 5 + ph), 0.8]; P.lean = 0.1 * Math.sin(t * 5 + ph); P.bob = Math.abs(Math.sin(t * 5 + ph)) * 0.25; P.legL = 0.15 * Math.sin(t * 5 + ph); P.legR = -P.legL; break;
    case 'cry': P.L = [0.45, 2.6]; P.R = [0.45, 2.6]; P.shake = 0.03 * Math.sin(t * 30); P.headDy = 0.05; break;
    case 'sad': case 'sit_sad': P.L = [0.08, 0.05]; P.R = [0.08, 0.05]; P.headDy = 0.12; P.lean = 0; break;
    case 'shocked': P.L = [1.0, 1.4]; P.R = [1.0, 1.4]; P.bob = 0.05; break;
    case 'scared': P.L = [0.6, 2.3]; P.R = [0.6, 2.3]; P.shake = 0.04 * Math.sin(t * 40); break;
    case 'angry': P.L = [0.75, -1.5]; P.R = [0.75, -1.5]; P.shake = 0.02 * Math.sin(t * 25); break;
    case 'think': P.R = [0.35, 2.75]; P.L = [0.5, -1.3]; P.headTilt = 0.06; break;
    case 'phone': P.R = [0.3, 2.9]; break;
    case 'text': P.R = [0.2, 2.0]; P.L = [0.2, 2.0]; P.headDy = 0.1; break;
    case 'hug': case 'carry': case 'carry_armful': P.L = [0.55, 1.55]; P.R = [0.55, 1.55]; break;
    case 'give': P.R = [1.15, 0.35]; break;
    case 'hold_up': P.R = [2.3, 0.15]; break;
    case 'look_down': P.headDy = 0.16; P.L = [0.12, 0.1]; P.R = [0.12, 0.1]; break;
    case 'laugh': P.L = [0.5, 1.6]; P.R = [0.5, 1.6]; P.bob = Math.abs(Math.sin(t * 12 + ph)) * 0.08; P.headTilt = -0.05; P.mouth = 2; break;
    case 'sit': case 'sit_work': P.sit = true; P.L = [0.2, 0.9]; P.R = [0.2, 0.9]; break;
    case 'kneel': case 'dig': P.kneel = true; P.L = [0.6, 0.9]; P.R = [0.4, 1.2]; break;
    case 'look_around': P.headTilt = 0.08 * Math.sin(t * 2 + ph); break;
    case 'push': case 'punch': P.R = [1.4, 0.1]; P.L = [1.0, 0.8]; break;
    case 'eat': P.R = [0.3, 2.6]; P.mouth = 1; break;
    case 'drive': P.L = [0.9, 1.2]; P.R = [0.9, 1.2]; P.sit = true; break;
    default: break;
  }
  if (action.startsWith('sit')) P.sit = true;
  return P;
}

// ------------------------------------------------------------------ helpers --
function limb(ctx, pts, w, color) {
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y));
  ctx.strokeStyle = INK; ctx.lineWidth = w + SKIN_LINE * 2; ctx.stroke();
  ctx.strokeStyle = color; ctx.lineWidth = w; ctx.stroke();
}
function blob(ctx, fill, path, lw = SKIN_LINE) { path(); ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); }
const ell = (ctx, x, y, rx, ry, rot = 0) => { ctx.beginPath(); ctx.ellipse(x, y, Math.max(0.001, rx), Math.max(0.001, ry), rot, 0, Math.PI * 2); };
const circ = (ctx, x, y, r) => ell(ctx, x, y, r, r);

// ------------------------------------------------------------------ face --
function eyes(ctx, fx, y, kind, blink) {
  ctx.lineCap = 'round';
  for (const sx of [-1, 1]) {
    const x = fx + sx * 0.42;
    if (blink && !['joy', 'laugh', 'sleep', 'cry'].includes(kind)) { ctx.beginPath(); ctx.moveTo(x - 0.13, y); ctx.lineTo(x + 0.13, y); ctx.strokeStyle = INK; ctx.lineWidth = 0.07; ctx.stroke(); continue; }
    switch (kind) {
      case 'joy': case 'laugh': ctx.beginPath(); ctx.arc(x, y + 0.06, 0.15, Math.PI * 1.1, Math.PI * 1.9); ctx.strokeStyle = INK; ctx.lineWidth = 0.08; ctx.stroke(); break;
      case 'sleep': case 'cry': ctx.beginPath(); ctx.arc(x, y - 0.06, 0.15, Math.PI * 0.15, Math.PI * 0.85); ctx.strokeStyle = INK; ctx.lineWidth = 0.08; ctx.stroke(); break;
      case 'love': { ctx.save(); ctx.translate(x, y); ctx.fillStyle = '#e8433a'; ctx.beginPath(); ctx.moveTo(0, 0.14); ctx.bezierCurveTo(-0.28, -0.04, -0.12, -0.28, 0, -0.1); ctx.bezierCurveTo(0.12, -0.28, 0.28, -0.04, 0, 0.14); ctx.fill(); ctx.restore(); break; }
      case 'shocked': case 'scream': case 'scared': ell(ctx, x, y, 0.17, 0.2); ctx.fillStyle = '#ffffff'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 0.05; ctx.stroke(); circ(ctx, x, y + 0.02, 0.08); ctx.fillStyle = INK; ctx.fill(); break;
      case 'tired': case 'smug': case 'evil': {
        ell(ctx, x, y + 0.03, 0.13, 0.17); ctx.fillStyle = '#2a1e1e'; ctx.fill();
        ctx.fillStyle = 'rgba(0,0,0,0)'; ctx.beginPath(); ctx.rect(x - 0.2, y - 0.25, 0.4, kind === 'tired' ? 0.25 : 0.2); ctx.save(); ctx.clip(); ctx.restore();
        ctx.beginPath(); ctx.moveTo(x - 0.18, y - (kind === 'tired' ? 0.0 : 0.03)); ctx.lineTo(x + 0.18, y - (kind === 'tired' ? 0.0 : 0.06) * (kind === 'smug' ? sx : 1)); ctx.strokeStyle = INK; ctx.lineWidth = 0.07; ctx.stroke();
        break;
      }
      default: ell(ctx, x, y, 0.13, 0.19); ctx.fillStyle = '#2a1e1e'; ctx.fill(); circ(ctx, x + 0.04, y - 0.07, 0.05); ctx.fillStyle = '#ffffff'; ctx.fill();
    }
  }
}
function brows(ctx, fx, y, kind) {
  const k = { angry: 1, sad: -1, cry: -1, scared: -1, think: 0.4, smug: 0.5, evil: 1 }[kind] ?? 0;
  if (kind === 'shocked' || kind === 'scream') y -= 0.08;
  ctx.lineCap = 'round'; ctx.strokeStyle = INK; ctx.lineWidth = 0.065;
  for (const sx of [-1, 1]) {
    const x = fx + sx * 0.42; ctx.beginPath();
    ctx.moveTo(x - 0.16 * sx, y + (k > 0 ? 0.08 * k : 0) + (k < 0 ? -0.05 * k * 0 : 0) + (k < 0 ? -0.06 : 0));
    ctx.quadraticCurveTo(x, y - 0.05, x + 0.16 * sx, y + (k < 0 ? 0.1 * -k : 0) + (k > 0 ? -0.04 : 0));
    ctx.stroke();
  }
}
function mouth(ctx, fx, y, kind, open) {
  ctx.lineCap = 'round'; ctx.strokeStyle = INK; ctx.lineWidth = 0.07;
  const big = (w, h) => { ctx.beginPath(); ctx.moveTo(fx - w, y - 0.02); ctx.quadraticCurveTo(fx, y - 0.02 + h * 0.15, fx + w, y - 0.02); ctx.quadraticCurveTo(fx, y + h, fx - w, y - 0.02); ctx.fillStyle = '#7a2626'; ctx.fill(); ctx.stroke(); ell(ctx, fx, y + h * 0.62, w * 0.45, h * 0.2); ctx.fillStyle = '#e8737a'; ctx.fill(); };
  if (open > 0.05 && !['joy', 'laugh', 'scream', 'shocked'].includes(kind)) { ell(ctx, fx, y + 0.03, 0.13, 0.04 + 0.11 * open); ctx.fillStyle = '#7a2626'; ctx.fill(); ctx.stroke(); return; }
  switch (kind) {
    case 'joy': case 'laugh': big(0.26, 0.34); break;
    case 'scream': ell(ctx, fx, y + 0.08, 0.2, 0.26); ctx.fillStyle = '#7a2626'; ctx.fill(); ctx.stroke(); break;
    case 'shocked': ell(ctx, fx, y + 0.05, 0.11, 0.15); ctx.fillStyle = '#7a2626'; ctx.fill(); ctx.stroke(); break;
    case 'sad': case 'cry': ctx.beginPath(); ctx.arc(fx, y + 0.17, 0.15, Math.PI * 1.2, Math.PI * 1.8); ctx.stroke(); break;
    case 'angry': ctx.beginPath(); ctx.arc(fx, y + 0.2, 0.17, Math.PI * 1.25, Math.PI * 1.75); ctx.stroke(); break;
    case 'scared': ctx.beginPath(); ctx.moveTo(fx - 0.18, y + 0.04); for (let i = 1; i <= 4; i++) ctx.lineTo(fx - 0.18 + i * 0.09, y + (i % 2 ? -0.03 : 0.04)); ctx.stroke(); break;
    case 'tired': case 'neutral': case 'think': ctx.beginPath(); ctx.moveTo(fx - 0.1, y + 0.03); ctx.lineTo(fx + 0.1, y + 0.03); ctx.stroke(); break;
    case 'smug': case 'evil': ctx.beginPath(); ctx.moveTo(fx - 0.14, y + 0.05); ctx.quadraticCurveTo(fx + 0.05, y + 0.08, fx + 0.17, y - 0.04); ctx.stroke(); break;
    case 'sleep': ell(ctx, fx, y + 0.04, 0.06, 0.05); ctx.stroke(); break;
    default: ctx.beginPath(); ctx.arc(fx, y - 0.06, 0.15, Math.PI * 0.2, Math.PI * 0.8); ctx.stroke();
  }
}

// ------------------------------------------------------------------ hair --
function hairBack(ctx, hs, hc, hx, hy, back) {
  const c = hc;
  switch (hs) {
    case 'buns': case 'pigtails': for (const sx of [-1, 1]) { blob(ctx, c, () => circ(ctx, hx + sx * 1.02, hy - 0.7, 0.5)); } break;
    case 'bun': blob(ctx, c, () => circ(ctx, hx, hy - 1.32, 0.5)); break;
    case 'long': case 'braid': blob(ctx, c, () => { ctx.beginPath(); ctx.roundRect(hx - 1.3, hy - 0.9, 2.6, back ? 2.6 : 2.2, 0.8); }); break;
    case 'bob': blob(ctx, c, () => { ctx.beginPath(); ctx.roundRect(hx - 1.32, hy - 0.8, 2.64, 1.75, 0.7); }); break;
    case 'ponytail': blob(ctx, c, () => ell(ctx, hx + 1.05, hy + 0.15, 0.38, 0.85, -0.3)); break;
    case 'afro': blob(ctx, c, () => circ(ctx, hx, hy - 0.25, 1.55)); break;
    case 'curly': for (let i = 0; i < 7; i++) { const a = Math.PI * (1.05 + i * 0.15); blob(ctx, c, () => circ(ctx, hx + Math.cos(a) * 1.12, hy + Math.sin(a) * 1.02, 0.42)); } break;
    default: break;
  }
}
function hairFront(ctx, hs, hc, hx, hy, fx) {
  if (hs === 'bald') { blob(ctx, hc, () => { ctx.beginPath(); ctx.ellipse(hx - 1.08, hy + 0.05, 0.22, 0.45, 0, 0, 7); }); blob(ctx, hc, () => { ctx.beginPath(); ctx.ellipse(hx + 1.08, hy + 0.05, 0.22, 0.45, 0, 0, 7); }); return; }
  if (hs === 'baby') { ctx.beginPath(); ctx.moveTo(hx + fx, hy - 1.05); ctx.quadraticCurveTo(hx + fx + 0.35, hy - 1.45, hx + fx + 0.05, hy - 1.4); ctx.strokeStyle = shade(hc, -0.1); ctx.lineWidth = 0.12; ctx.lineCap = 'round'; ctx.stroke(); return; }
  const rx = 1.24, ry = 1.14;
  const fringeY = hs === 'bun' ? hy - 0.72 : hy - 0.42;
  blob(ctx, hc, () => {
    ctx.beginPath();
    ctx.ellipse(hx, hy, rx, ry, 0, Math.PI * 1.0, Math.PI * 2.0);
    if (hs === 'spiky') { for (let i = 0; i <= 6; i++) ctx.lineTo(hx + rx - i * rx / 3, (i % 2 ? fringeY - 0.25 : fringeY + 0.05)); }
    else if (hs === 'bun' || hs === 'fade' || hs === 'buzz') { ctx.quadraticCurveTo(hx + fx * 0.3, fringeY - 0.25, hx - rx, hy); }
    else {
      // side-parted fringe
      ctx.lineTo(hx + rx, hy + 0.15);
      ctx.quadraticCurveTo(hx + 0.75, fringeY - 0.05, hx + 0.1 + fx * 0.4, fringeY - 0.3);
      ctx.quadraticCurveTo(hx - 0.5, fringeY + 0.15, hx - rx, hy + 0.25);
    }
    ctx.closePath();
  });
  if (hs === 'long' || hs === 'bob' || hs === 'braid') for (const sx of [-1, 1]) blob(ctx, hc, () => { ctx.beginPath(); ctx.roundRect(hx + sx * 1.13 - 0.2, hy - 0.2, 0.4, hs === 'bob' ? 1.05 : 1.6, 0.18); });
  if (hs === 'braid') { for (let i = 0; i < 4; i++) blob(ctx, hc, () => ell(ctx, hx + 1.0, hy + 1.5 + i * 0.42, 0.26, 0.24)); }
  if (hs === 'buns' || hs === 'pigtails') for (const sx of [-1, 1]) blob(ctx, '#e8433a', () => ell(ctx, hx + sx * 0.78, hy - 0.62, 0.12, 0.18, sx * 0.6));
}

// ------------------------------------------------------------------ body --
function torso(ctx, a, y0, y1, back) {
  const top = a.top || '#ff7a1a', type = a.topType || 'jacket';
  const wTop = (a.build === 'wide' ? 1.95 : 1.65), wBot = (a.build === 'wide' ? 2.05 : 1.8);
  const path = () => { ctx.beginPath(); ctx.moveTo(-wTop / 2 + 0.2, y1); ctx.quadraticCurveTo(-wTop / 2, y1, -wTop / 2 - 0.02, y1 + 0.3); ctx.lineTo(-wBot / 2, y0 - 0.05); ctx.quadraticCurveTo(0, y0 + 0.08, wBot / 2, y0 - 0.05); ctx.lineTo(wTop / 2 + 0.02, y1 + 0.3); ctx.quadraticCurveTo(wTop / 2, y1, wTop / 2 - 0.2, y1); ctx.closePath(); };
  if (type === 'dress' || type === 'onesie') {
    const bot = type === 'dress' ? y0 + 0.75 : y0;
    blob(ctx, top, () => { ctx.beginPath(); ctx.moveTo(-wTop / 2 + 0.15, y1); ctx.lineTo(wTop / 2 - 0.15, y1); ctx.lineTo(wBot / 2 + (type === 'dress' ? 0.35 : 0), bot); ctx.quadraticCurveTo(0, bot + 0.1, -wBot / 2 - (type === 'dress' ? 0.35 : 0), bot); ctx.closePath(); });
    if (!back && type === 'onesie') { for (let i = 0; i < 3; i++) { circ(ctx, 0, y1 + 0.45 + i * 0.4, 0.07); ctx.fillStyle = '#ffffff'; ctx.fill(); } }
    if (!back && type === 'dress') { ctx.beginPath(); ctx.moveTo(-0.35, y1); ctx.lineTo(0, y1 + 0.38); ctx.lineTo(0.35, y1); ctx.strokeStyle = INK; ctx.lineWidth = 0.06; ctx.stroke(); }
    return;
  }
  blob(ctx, top, path);
  if (back) { if (type === 'hoodie') blob(ctx, shade(top, -0.08), () => { ctx.beginPath(); ctx.ellipse(0, y1 + 0.35, 0.65, 0.45, 0, 0, Math.PI * 2); }); return; }
  ctx.strokeStyle = INK; ctx.lineWidth = 0.06; ctx.lineCap = 'round';
  if (type === 'jacket' || type === 'cardigan') {
    blob(ctx, a.inner || '#ffffff', () => { ctx.beginPath(); ctx.moveTo(-0.28, y1); ctx.lineTo(0.28, y1); ctx.lineTo(0.16, y0 + 0.05); ctx.lineTo(-0.16, y0 + 0.05); ctx.closePath(); }, 0.06);
    if (type === 'jacket') { for (const sx of [-1, 1]) blob(ctx, a.collar || '#ffffff', () => { ctx.beginPath(); ctx.moveTo(sx * 0.05, y1 - 0.02); ctx.lineTo(sx * 0.6, y1 - 0.05); ctx.lineTo(sx * 0.3, y1 + 0.38); ctx.closePath(); }, 0.06); }
    for (const sx of [-1, 1]) { ctx.beginPath(); ctx.roundRect(sx * 0.62 - 0.22, y0 - 0.65, 0.44, 0.34, 0.06); ctx.stroke(); }
    if (type === 'cardigan') for (let i = 0; i < 3; i++) { circ(ctx, 0.26, y1 + 0.45 + i * 0.42, 0.05); ctx.fillStyle = INK; ctx.fill(); }
  } else if (type === 'hoodie') {
    ctx.beginPath(); ctx.moveTo(-0.55, y1 + 0.05); ctx.quadraticCurveTo(0, y1 + 0.55, 0.55, y1 + 0.05); ctx.stroke();
    for (const sx of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sx * 0.18, y1 + 0.3); ctx.lineTo(sx * 0.18, y1 + 0.75); ctx.stroke(); }
    ctx.beginPath(); ctx.roundRect(-0.6, y0 - 0.72, 1.2, 0.45, 0.12); ctx.stroke();
  } else if (type === 'shirt' || type === 'plaid') {
    for (const sx of [-1, 1]) blob(ctx, top, () => { ctx.beginPath(); ctx.moveTo(sx * 0.02, y1); ctx.lineTo(sx * 0.45, y1 - 0.02); ctx.lineTo(sx * 0.28, y1 + 0.3); ctx.closePath(); }, 0.06);
    ctx.beginPath(); ctx.moveTo(0, y1 + 0.2); ctx.lineTo(0, y0); ctx.stroke(); for (let i = 0; i < 3; i++) { circ(ctx, 0.12, y1 + 0.5 + i * 0.42, 0.045); ctx.fillStyle = INK; ctx.fill(); }
    if (type === 'plaid') { ctx.save(); path(); ctx.clip(); ctx.strokeStyle = 'rgba(0,0,0,0.13)'; ctx.lineWidth = 0.1; for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(i * 0.45, y1); ctx.lineTo(i * 0.45, y0); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-1, y1 + 0.3 + (i + 3) * 0.32); ctx.lineTo(1, y1 + 0.3 + (i + 3) * 0.32); ctx.stroke(); } ctx.restore(); }
  } else if (type === 'apron') {
    blob(ctx, a.inner || '#ffffff', () => { ctx.beginPath(); ctx.roundRect(-0.55, y1 + 0.3, 1.1, y0 - y1 - 0.25, 0.1); }, 0.06);
  } else { // t-shirt with a small round collar / design
    ctx.beginPath(); ctx.arc(0, y1 - 0.02, 0.34, Math.PI * 0.1, Math.PI * 0.9); ctx.stroke();
    if (a.design === 'heart') { ctx.save(); ctx.translate(0, y1 + 0.8); ctx.fillStyle = '#ff6b8a'; ctx.beginPath(); ctx.moveTo(0, 0.2); ctx.bezierCurveTo(-0.38, -0.05, -0.17, -0.38, 0, -0.14); ctx.bezierCurveTo(0.17, -0.38, 0.38, -0.05, 0, 0.2); ctx.fill(); ctx.restore(); }
    if (a.design === 'stripes') { ctx.save(); path(); ctx.clip(); ctx.fillStyle = 'rgba(255,255,255,0.7)'; for (let i = 0; i < 5; i++) ctx.fillRect(-1.2, y1 + 0.25 + i * 0.4, 2.4, 0.18); ctx.restore(); }
  }
}

// ------------------------------------------------------------------ props in hand --
export function drawHandProp(ctx, kind, x, y, t, side = 1) {
  ctx.save(); ctx.translate(x, y); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const B = (fill, f, lw = 0.06) => blob(ctx, fill, f, lw);
  switch (kind) {
    case 'phone': B('#2a2a33', () => { ctx.beginPath(); ctx.roundRect(-0.22, -0.42, 0.44, 0.78, 0.08); }); ctx.fillStyle = '#9fd3ff'; ctx.fillRect(-0.16, -0.34, 0.32, 0.58); break;
    case 'mic': B('#333', () => { ctx.beginPath(); ctx.roundRect(-0.09, -0.15, 0.18, 0.75, 0.06); }); B('#9a9aa6', () => circ(ctx, 0, -0.3, 0.25)); break;
    case 'trombone': B('#f4c430', () => { ctx.beginPath(); ctx.roundRect(-0.1, -1.6, 0.2, 2.2, 0.08); }); B('#f4c430', () => { ctx.beginPath(); ctx.moveTo(-0.15, -1.6); ctx.lineTo(-0.6, -2.4); ctx.lineTo(0.6, -2.4); ctx.lineTo(0.15, -1.6); ctx.closePath(); }); B('#f4c430', () => { ctx.beginPath(); ctx.roundRect(0.25, -1.2, 0.16, 1.6, 0.06); }); break;
    case 'accordion': B('#c62828', () => { ctx.beginPath(); ctx.roundRect(-0.9, -0.75, 1.8, 1.3, 0.12); }); ctx.fillStyle = '#f4f1ea'; for (let i = 0; i < 6; i++) ctx.fillRect(-0.55 + i * 0.2, -0.65, 0.08, 1.1); B('#222', () => { ctx.beginPath(); ctx.roundRect(-1.0, -0.8, 0.3, 1.4, 0.06); }); B('#222', () => { ctx.beginPath(); ctx.roundRect(0.7, -0.8, 0.3, 1.4, 0.06); }); break;
    case 'slate': B('#c89b5a', () => { ctx.beginPath(); ctx.roundRect(-1.25, -0.85, 2.5, 1.6, 0.08); }); ctx.fillStyle = '#20342e'; ctx.fillRect(-1.1, -0.72, 2.2, 1.34); ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.font = '800 0.22px Poppins'; ctx.fillText('MA', 0, -0.4); ctx.font = '800 0.42px Poppins'; ctx.fillText('RENTRÉE', 0, 0.06); ctx.font = '800 0.2px Poppins'; ctx.fillText('EN CP', 0, 0.38); break;
    case 'cahier': B('#e8433a', () => { ctx.beginPath(); ctx.roundRect(-0.45, -0.6, 0.9, 1.15, 0.05); }); ctx.fillStyle = '#fff'; ctx.fillRect(-0.3, -0.35, 0.6, 0.28); break;
    case 'sharpener': B('#7b3fe4', () => { ctx.beginPath(); ctx.roundRect(-0.25, -0.2, 0.5, 0.35, 0.06); }); break;
    case 'headphones': ctx.beginPath(); ctx.arc(0, 0, 0.5, Math.PI, 0); ctx.strokeStyle = INK; ctx.lineWidth = 0.22; ctx.stroke(); ctx.strokeStyle = '#7b3fe4'; ctx.lineWidth = 0.12; ctx.stroke(); for (const sx of [-1, 1]) B('#7b3fe4', () => { ctx.beginPath(); ctx.roundRect(sx * 0.5 - 0.17, -0.1, 0.34, 0.45, 0.1); }); break;
    case 'card': B('#2f6db0', () => { ctx.beginPath(); ctx.roundRect(-0.4, -0.27, 0.8, 0.52, 0.06); }); ctx.fillStyle = '#ffd54f'; ctx.fillRect(-0.3, -0.15, 0.18, 0.14); break;
    case 'idcard': B('#e3eef8', () => { ctx.beginPath(); ctx.roundRect(-0.5, -0.33, 1.0, 0.66, 0.06); }); ctx.fillStyle = '#1e3a8a'; ctx.fillRect(-0.5, -0.33, 1, 0.14); ctx.fillStyle = '#c7a77a'; ctx.fillRect(-0.4, -0.12, 0.3, 0.38); ctx.fillStyle = '#999'; for (let i = 0; i < 3; i++) ctx.fillRect(0, -0.08 + i * 0.12, 0.38, 0.05); break;
    case 'receipt': B('#ffffff', () => { ctx.beginPath(); ctx.rect(-0.35, -1.0, 0.7, 1.4); }); ctx.fillStyle = '#999'; for (let i = 0; i < 7; i++) ctx.fillRect(-0.25, -0.85 + i * 0.18, i % 3 ? 0.5 : 0.3, 0.05); break;
    case 'shot': case 'beer': B('#ffd27a', () => { ctx.beginPath(); ctx.moveTo(-0.2, -0.35); ctx.lineTo(0.2, -0.35); ctx.lineTo(0.16, 0.25); ctx.lineTo(-0.16, 0.25); ctx.closePath(); }); break;
    case 'flyer': B('#ffd23f', () => { ctx.beginPath(); ctx.rect(-0.45, -0.32, 0.9, 0.64); }); ctx.fillStyle = INK; ctx.fillRect(-0.3, -0.15, 0.6, 0.06); ctx.fillRect(-0.3, 0.02, 0.45, 0.05); break;
    case 'gateau': case 'cake': B('#fff3e6', () => { ctx.beginPath(); ctx.roundRect(-0.8, -0.55, 1.6, 0.8, 0.15); }); B('#f48fb1', () => { ctx.beginPath(); ctx.roundRect(-0.85, -0.62, 1.7, 0.25, 0.12); }); for (let i = 0; i < 5; i++) { B('#64b5f6', () => { ctx.beginPath(); ctx.rect(-0.6 + i * 0.3, -1.0, 0.08, 0.38); }, 0.03); circ(ctx, -0.56 + i * 0.3, -1.08, 0.07); ctx.fillStyle = '#ffcc33'; ctx.fill(); } break;
    case 'bouquet': for (let i = 0; i < 5; i++) B(['#ff8a80', '#ffd23f', '#f48fb1', '#b39ddb', '#ff8a80'][i], () => circ(ctx, Math.cos(i * 1.3) * 0.3, -0.5 + Math.sin(i * 1.3) * 0.2, 0.22)); break;
    case 'suitcase_hand': case 'suitcase': ctx.translate(0.5 * side, 0); B('#3fbf5f', () => { ctx.beginPath(); ctx.roundRect(-0.75, 0.35, 1.5, 2.0, 0.2); }); ctx.strokeStyle = shade('#3fbf5f', -0.2); ctx.lineWidth = 0.1; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-0.4 + i * 0.4, 0.5); ctx.lineTo(-0.4 + i * 0.4, 2.2); ctx.stroke(); } ctx.strokeStyle = INK; ctx.lineWidth = 0.1; ctx.beginPath(); ctx.moveTo(-0.3, 0.35); ctx.lineTo(-0.3, 0); ctx.lineTo(0.3, 0); ctx.lineTo(0.3, 0.35); ctx.stroke(); B('#ffd23f', () => { ctx.beginPath(); ctx.ellipse(0, 1.35, 0.6, 0.6, 0, 0, 7); ctx.ellipse(0, 1.35, 0.28, 0.28, 0, 0, 7, true); }); break;
    case 'clipboard': B('#a5713f', () => { ctx.beginPath(); ctx.roundRect(-0.4, -0.55, 0.8, 1.05, 0.06); }); ctx.fillStyle = '#fff'; ctx.fillRect(-0.3, -0.42, 0.6, 0.82); ctx.fillStyle = '#aaa'; for (let i = 0; i < 5; i++) ctx.fillRect(-0.22, -0.3 + i * 0.14, 0.44, 0.04); break;
    case 'gift': B('#e8433a', () => { ctx.beginPath(); ctx.rect(-0.45, -0.45, 0.9, 0.8); }); ctx.fillStyle = '#ffd23f'; ctx.fillRect(-0.08, -0.45, 0.16, 0.8); break;
    case 'book': B('#3d7bd9', () => { ctx.beginPath(); ctx.rect(-0.35, -0.45, 0.7, 0.9); }); break;
    case 'guitar': B('#c26a2a', () => ell(ctx, 0, 0.3, 0.6, 0.55)); B('#5a3a20', () => { ctx.beginPath(); ctx.rect(-0.08, -1.3, 0.16, 1.4); }); break;
    default: if (kind) B('#cccccc', () => { ctx.beginPath(); ctx.rect(-0.25, -0.25, 0.5, 0.5); });
  }
  ctx.restore();
}
const BIG_FRONT = new Set(['accordion', 'slate', 'gateau', 'cake', 'carry']);

// ------------------------------------------------------------------ character --
// a: appearance ; o: { action, emotion, t, phase, view: 'front'|'back', turn (-1..1), talking, blink, prop, prop2, backpack }
export function drawCharacter(ctx, a, o) {
  const t = o.t, P = poseFor(o.action || 'idle', t, o.phase || 0, a);
  if (o.prop && BIG_FRONT.has(o.prop)) { P.L = [0.45, 1.6]; P.R = [0.45, 1.6]; }
  const back = o.view === 'back';
  const fx = clamp(o.turn || 0, -1, 1) * 0.32;
  const baby = !!a.baby;
  const legLen = baby ? 0.75 : 1.55, hipY = -(legLen + 0.2);
  let lift = P.bob; if (P.sit) lift -= baby ? 0.3 : 0.75; if (P.kneel) lift -= 0.85;
  ctx.save(); ctx.translate(P.shake, -lift);
  if (P.lean) ctx.rotate(P.lean);
  const torsoTop = hipY - (baby ? 1.35 : 1.95), headCY = torsoTop - 1.05 + (P.headDy || 0);
  const skin = a.skin || '#f2c9a0', pants = a.pants || '#2e3a5c', shoes = a.shoes || '#ffffff';
  const sleeve = a.sleeveColor || a.top || '#ff7a1a';
  // --- backpack (behind) ---
  if (o.backpack && !back) blob(ctx, o.backpack, () => { ctx.beginPath(); ctx.roundRect(-1.0, torsoTop + 0.15, 2.0, 1.8, 0.35); });
  // --- legs ---
  if (!baby || true) {
    const legs = [[-0.38, P.legL], [0.38, P.legR]];
    for (const [lx, sw] of legs) {
      if (P.sit) { blob(ctx, pants, () => { ctx.beginPath(); ctx.roundRect(lx - 0.32, hipY - 0.05, 0.64, 0.65, 0.2); }); blob(ctx, pants, () => { ctx.beginPath(); ctx.roundRect(lx - 0.28, hipY + 0.45, 0.56, legLen * 0.62, 0.15); }); blob(ctx, shoes, () => ell(ctx, lx, hipY + 0.5 + legLen * 0.62, 0.38, 0.2)); continue; }
      if (P.kneel) { blob(ctx, pants, () => { ctx.beginPath(); ctx.roundRect(lx - 0.32, hipY - 0.05, 0.64, 0.95, 0.25); }); continue; }
      const kx = lx + Math.sin(sw) * legLen * 0.5, ky = hipY + Math.cos(sw) * legLen * 0.5;
      const fxx = kx + Math.sin(sw * 0.6) * legLen * 0.5, fy = ky + Math.cos(sw * 0.6) * legLen * 0.5;
      limb(ctx, [[lx, hipY], [kx, ky], [fxx, fy - 0.12]], baby ? 0.55 : 0.6, a.topType === 'onesie' ? (a.top || '#ff9a3c') : pants);
      blob(ctx, shoes, () => { ctx.beginPath(); ctx.ellipse(fxx + (lx < 0 ? -0.06 : 0.06), fy - 0.05, baby ? 0.3 : 0.4, 0.2, 0, 0, Math.PI * 2); });
    }
  }
  // --- arms (back layer when seen from the back: drawn after torso) ---
  const shoulderY = torsoTop + 0.32, shoulderX = (a.build === 'wide' ? 0.92 : 0.8) * (baby ? 0.8 : 1);
  const L1 = baby ? 0.6 : 0.95, L2 = baby ? 0.55 : 0.85;
  const armPts = (side, [a1, a2]) => {
    const sx = side * shoulderX; const e = [sx + side * Math.sin(a1) * L1, shoulderY + Math.cos(a1) * L1];
    const h = [e[0] + side * Math.sin(a1 + a2) * L2, e[1] + Math.cos(a1 + a2) * L2]; return [[sx, shoulderY], e, h];
  };
  const drawArm = (side, ang) => { const pts = armPts(side, ang); limb(ctx, pts, baby ? 0.4 : 0.46, a.sleeves === 'short' ? skin : sleeve); if (a.sleeves === 'short') limb(ctx, [pts[0], [lerp(pts[0][0], pts[1][0], 0.55), lerp(pts[0][1], pts[1][1], 0.55)]], 0.5, sleeve); blob(ctx, skin, () => circ(ctx, pts[2][0], pts[2][1], baby ? 0.2 : 0.26)); return pts[2]; };
  // torso
  torso(ctx, a, hipY + 0.05, torsoTop, back);
  // neck shadow
  if (!back) { ctx.fillStyle = shade(skin, -0.15); ctx.beginPath(); ctx.ellipse(0, torsoTop + 0.02, 0.32, 0.12, 0, 0, Math.PI * 2); ctx.fill(); }
  // backpack straps / bag from the back
  if (o.backpack) { if (back) blob(ctx, o.backpack, () => { ctx.beginPath(); ctx.roundRect(-0.85, torsoTop + 0.3, 1.7, 1.6, 0.35); }); else for (const sx of [-1, 1]) { ctx.fillStyle = shade(o.backpack, -0.15); ctx.fillRect(sx * 0.58 - 0.1, torsoTop + 0.05, 0.2, 1.3); } }
  const front = (P.R[0] > 1.6 && P.R[1] > 2.0) || (o.action === 'cry' || o.action === 'think' || o.action === 'phone');
  let hR = null, hL = null;
  if (!front) { hL = drawArm(-1, P.L); hR = drawArm(1, P.R); }
  // --- head ---
  const hx = fx * 0.35, hy = headCY;
  ctx.save(); if (P.headTilt) { ctx.translate(hx, hy + 0.9); ctx.rotate(P.headTilt); ctx.translate(-hx, -(hy + 0.9)); }
  const hs = (a.hair && a.hair.style) || 'short', hc = (a.hair && a.hair.color) || '#5a3a22';
  const HR = baby ? 1.12 : 1.18, HRY = baby ? 1.05 : 1.08;
  if (!back) hairBack(ctx, hs, hc, hx, hy, false);
  else if (hs === 'buns' || hs === 'bun' || hs === 'ponytail') hairBack(ctx, hs, hc, hx, hy, true);
  // ears
  for (const sx of [-1, 1]) blob(ctx, skin, () => ell(ctx, hx + sx * HR * 0.98, hy + 0.12, 0.2, 0.26));
  if (a.earrings && !back) for (const sx of [-1, 1]) blob(ctx, '#ffd23f', () => circ(ctx, hx + sx * HR * 0.98, hy + 0.48, 0.09), 0.04);
  blob(ctx, skin, () => ell(ctx, hx, hy, HR, HRY));
  if (back) {
    if (hs !== 'bald' && hs !== 'baby') blob(ctx, hc, () => { ctx.beginPath(); ctx.ellipse(hx, hy - 0.05, HR + 0.05, HRY + 0.02, 0, Math.PI * 0.92, Math.PI * 2.08); ctx.closePath(); });
    if (hs === 'long' || hs === 'braid') blob(ctx, hc, () => { ctx.beginPath(); ctx.roundRect(hx - 1.2, hy - 0.2, 2.4, 1.9, 0.6); });
  } else {
    // face
    const emo = o.emotion || 'neutral';
    const fxx = hx + fx;
    if (a.beard === 'stubble') { ctx.fillStyle = 'rgba(70,45,30,0.28)'; ctx.beginPath(); ctx.ellipse(fxx, hy + 0.5, 0.85, 0.5, 0, 0, Math.PI); ctx.ellipse(fxx, hy + 0.3, 0.92, 0.35, 0, 0, Math.PI); ctx.fill(); }
    if (a.beard === 'full') blob(ctx, hc, () => { ctx.beginPath(); ctx.ellipse(fxx, hy + 0.35, 0.95, 0.72, 0, 0, Math.PI); ctx.closePath(); });
    ctx.fillStyle = 'rgba(255,120,130,0.42)'; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.ellipse(fxx + sx * 0.72, hy + 0.3, 0.23, 0.13, 0, 0, Math.PI * 2); ctx.fill(); }
    if (emo === 'love' || emo === 'shy' || o.blushBig) { ctx.fillStyle = 'rgba(255,80,90,0.55)'; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.ellipse(fxx + sx * 0.66, hy + 0.3, 0.34, 0.2, 0, 0, Math.PI * 2); ctx.fill(); } }
    eyes(ctx, fxx, hy - 0.02, emo === 'happy' ? 'neutral' : emo, o.blink);
    brows(ctx, fxx, hy - 0.4, emo);
    if (!baby) { ctx.beginPath(); ctx.arc(fxx + 0.02, hy + 0.16, 0.08, Math.PI * 0.15, Math.PI * 0.85); ctx.strokeStyle = shade(skin, -0.35); ctx.lineWidth = 0.05; ctx.stroke(); }
    const open = o.talking ? clamp(0.5 + 0.5 * Math.sin(t * 17 + (o.phase || 0)) * Math.sin(t * 7.3), 0, 1) : 0;
    mouth(ctx, fxx, hy + 0.47, emo === 'happy' ? 'happy' : emo, P.mouth === 2 ? 0 : open);
    if (a.mustache) blob(ctx, hc, () => { ctx.beginPath(); ctx.ellipse(fxx - 0.18, hy + 0.36, 0.2, 0.08, 0.2, 0, 7); ctx.ellipse(fxx + 0.18, hy + 0.36, 0.2, 0.08, -0.2, 0, 7); }, 0.04);
    if (emo === 'cry' || o.action === 'cry') { ctx.fillStyle = '#7cc7ff'; for (const sx of [-1, 1]) { const k = (t * 1.6 + (sx > 0 ? 0.5 : 0)) % 1; ctx.beginPath(); ctx.ellipse(fxx + sx * 0.45, hy + 0.2 + k * 0.7, 0.09, 0.15, 0, 0, 7); ctx.fill(); } }
    hairFront(ctx, hs, hc, hx, hy, fx);
    if (a.glasses) { ctx.strokeStyle = a.glassesColor || INK; ctx.lineWidth = 0.08; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.roundRect(fxx + sx * 0.42 - 0.27, hy - 0.24, 0.54, 0.44, 0.14); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(fxx - 0.15, hy - 0.05); ctx.lineTo(fxx + 0.15, hy - 0.05); ctx.stroke(); }
  }
  if (a.headband) { blob(ctx, a.headband, () => { ctx.beginPath(); ctx.ellipse(hx, hy - 0.05, HR + 0.03, HRY * 0.95, 0, Math.PI * 1.08, Math.PI * 1.92); ctx.ellipse(hx, hy + 0.15, HR - 0.05, HRY * 0.85, 0, Math.PI * 1.92, Math.PI * 1.08, true); ctx.closePath(); }); if (a.bow) for (const sx of [-1, 1]) blob(ctx, a.bow, () => { ctx.beginPath(); ctx.moveTo(hx + 0.55, hy - 0.95); ctx.lineTo(hx + 0.55 + sx * 0.45, hy - 1.25); ctx.lineTo(hx + 0.55 + sx * 0.45, hy - 0.65); ctx.closePath(); }); }
  if (a.hat === 'cap') blob(ctx, a.hatColor || '#3d7bd9', () => { ctx.beginPath(); ctx.ellipse(hx, hy - 0.35, HR + 0.05, 0.85, 0, Math.PI, 0); ctx.lineTo(hx + HR + (back ? 0 : 0.55), hy - 0.32); ctx.lineTo(hx - HR, hy - 0.32); ctx.closePath(); });
  if (a.hat === 'sunhat' || a.hat === 'panama') { blob(ctx, a.hatColor || '#f4ead0', () => ell(ctx, hx, hy - 0.75, 1.75, 0.32)); blob(ctx, a.hatColor || '#f4ead0', () => { ctx.beginPath(); ctx.ellipse(hx, hy - 0.8, 1.05, 0.75, 0, Math.PI, 0); ctx.closePath(); }); ctx.fillStyle = a.hatBand || '#3b3b3b'; ctx.fillRect(hx - 1.03, hy - 1.05, 2.06, 0.22); }
  if (a.hat === 'chef') blob(ctx, '#ffffff', () => { ctx.beginPath(); ctx.roundRect(hx - 0.9, hy - 1.9, 1.8, 1.1, 0.4); });
  ctx.restore();
  if (front) { hL = drawArm(-1, P.L); hR = drawArm(1, P.R); }
  // --- props ---
  if (o.prop) {
    if (BIG_FRONT.has(o.prop)) drawHandProp(ctx, o.prop, 0, (hL[1] + hR[1]) / 2 - 0.1, t);
    else if (o.prop === 'suitcase_hand' || o.prop === 'suitcase') drawHandProp(ctx, o.prop, hR[0] + 0.2, hR[1] - 0.05, t, 1);
    else drawHandProp(ctx, o.prop, hR[0], hR[1] - 0.15, t);
  }
  if (o.prop2) drawHandProp(ctx, o.prop2, hL[0], hL[1] - 0.15, t, -1);
  ctx.restore();
  return { headY: headCY - lift, headR: HR };
}

// simplified crowd person (head + shoulders), used by crowd_wall
export function drawCrowdPerson(ctx, r, t, ph, cheer) {
  const skin = r.pick(['#f5cfa9', '#eab98f', '#d6995f', '#a86b3f', '#7a4a2a']), top = r.pick(['#e8433a', '#3d7bd9', '#ffd23f', '#7bd389', '#b39ddb', '#ff9f5a', '#ffffff', '#3b3b4a', '#f48fb1']);
  const hc = r.pick(['#2b1b10', '#4a2c17', '#111111', '#d8a54a', '#7a4a20']); const hs = r.pick(['short', 'bob', 'buns', 'curly', 'long', 'short']);
  const bob = cheer ? Math.abs(Math.sin(t * 6 + ph)) * 0.35 : Math.sin(t * 2 + ph) * 0.05;
  ctx.save(); ctx.translate(0, -bob);
  if (cheer && r() < 0.5) { const s = r() < 0.5 ? -1 : 1; limb(ctx, [[s * 0.8, -2.6], [s * 1.2, -3.6], [s * 1.0, -4.5]], 0.42, top); blob(ctx, skin, () => circ(ctx, s * 1.0, -4.6, 0.24)); }
  blob(ctx, top, () => { ctx.beginPath(); ctx.roundRect(-1.0, -2.9, 2.0, 2.9, 0.45); });
  hairBack(ctx, hs, hc, 0, -3.9, false);
  blob(ctx, skin, () => ell(ctx, 0, -3.9, 1.0, 0.92));
  ctx.fillStyle = '#2a1e1e'; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sx * 0.35, -3.9, 0.1, 0.15, 0, 0, 7); ctx.fill(); }
  ctx.beginPath(); ctx.arc(0, -3.72, 0.14, Math.PI * 0.2, Math.PI * 0.8); ctx.strokeStyle = INK; ctx.lineWidth = 0.06; ctx.stroke();
  hairFront(ctx, hs, hc, 0, -3.9, 0);
  ctx.restore();
}

// cat (Pixel)
export function drawCat(ctx, t, color = '#f0a050') {
  const tail = Math.sin(t * 4) * 0.4;
  ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(0.7, -0.5); ctx.quadraticCurveTo(1.5, -0.8 + tail * 0.3, 1.3, -1.6 + tail); ctx.strokeStyle = INK; ctx.lineWidth = 0.34; ctx.stroke(); ctx.strokeStyle = color; ctx.lineWidth = 0.2; ctx.stroke();
  blob(ctx, color, () => ell(ctx, 0, -0.6, 0.85, 0.62));
  for (const sx of [-1, 1]) blob(ctx, color, () => { ctx.beginPath(); ctx.moveTo(sx * 0.25, -1.6); ctx.lineTo(sx * 0.62, -2.05); ctx.lineTo(sx * 0.72, -1.45); ctx.closePath(); });
  blob(ctx, color, () => ell(ctx, 0, -1.45, 0.72, 0.58));
  ctx.fillStyle = '#2a1e1e'; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sx * 0.27, -1.5, 0.08, 0.13, 0, 0, 7); ctx.fill(); }
  ctx.fillStyle = '#ff8a9a'; ctx.beginPath(); ctx.moveTo(-0.07, -1.33); ctx.lineTo(0.07, -1.33); ctx.lineTo(0, -1.25); ctx.fill();
}
