// Recap 2D — timeline: shots (bg + props + actors + fx), camera push-in, and the 3 text layers.
'use strict';

const cv = document.getElementById('cv');
const ctx = cv.getContext('2d');
let DATA = null;

window.setup = (d) => { DATA = d; };

function particles(c, kind, t, seed = 1) {
  if (kind === 'rain') { c.strokeStyle = 'rgba(190,210,255,0.45)'; c.lineWidth = 3; for (let i = 0; i < 120; i++) { const x = hash(seed + i) * (W + 200) - 100, y = ((hash(i * 7.1) * H + t * 1900) % (H + 100)) - 50; c.beginPath(); c.moveTo(x, y); c.lineTo(x - 12, y + 46); c.stroke(); } }
  if (kind === 'snow') { c.fillStyle = 'rgba(255,255,255,0.85)'; for (let i = 0; i < 90; i++) { const x = (hash(seed + i) * W + Math.sin(t + i) * 30), y = (hash(i * 3.7) * H + t * 120 * (0.6 + hash(i))) % H; ell(c, x, y, 4 + hash(i) * 4, 4 + hash(i) * 4); c.fill(); } }
  if (kind === 'money') { for (let i = 0; i < 26; i++) { const x = hash(seed + i) * W, y = ((hash(i * 5.3) * H * 1.2 + t * (380 + hash(i) * 200)) % (H + 200)) - 150; c.save(); c.translate(x + Math.sin(t * 3 + i) * 40, y); c.rotate(Math.sin(t * 2.5 + i * 2) * 0.9); rr(c, -42, -22, 84, 44, 6); fillStroke(c, '#5FC25B', 5, '#2C6A2A'); ell(c, 0, 0, 12, 12); c.fillStyle = '#3E8E3B'; c.fill(); c.restore(); } }
  if (kind === 'sparkle') { for (let i = 0; i < 26; i++) { const x = hash(seed + i) * W, y = hash(i * 2.9) * H * 0.85, a = Math.abs(Math.sin(t * 3 + i * 1.7)); c.save(); c.translate(x, y); c.rotate(i); c.globalAlpha = a; c.beginPath(); for (let k = 0; k < 8; k++) { const ang = k * Math.PI / 4, r = k % 2 ? 6 : 24; c.lineTo(Math.cos(ang) * r, Math.sin(ang) * r); } c.closePath(); c.fillStyle = '#FFF4B0'; c.fill(); c.restore(); } c.globalAlpha = 1; }
  if (kind === 'hearts') { for (let i = 0; i < 10; i++) { const x = (i % 2 ? 0.08 + hash(seed + i) * 0.22 : 0.7 + hash(seed + i) * 0.22) * W, y = H - ((hash(i * 4.4) * H + t * 220) % H); c.save(); c.translate(x + Math.sin(t * 2 + i) * 20, y); const s = 0.12 + hash(i) * 0.1; c.scale(s, s); c.beginPath(); c.moveTo(0, 210); c.bezierCurveTo(-320, -20, -200, -300, 0, -140); c.bezierCurveTo(200, -300, 320, -20, 0, 210); c.fillStyle = 'rgba(255,110,150,0.85)'; c.fill(); c.restore(); } }
  if (kind === 'embers') { for (let i = 0; i < 40; i++) { const x = hash(seed + i) * W + Math.sin(t + i) * 20, y = H - ((hash(i * 2.2) * H + t * 160) % H); ell(c, x, y, 4, 4); c.fillStyle = `rgba(255,${120 + hash(i) * 100 | 0},60,0.8)`; c.fill(); } }
  if (kind === 'shards') { const k = t; for (let i = 0; i < 22; i++) { const a = hash(i) * Math.PI * 2, r = k * (400 + hash(i * 3) * 500); c.save(); c.translate(540 + Math.cos(a) * r, 900 + Math.sin(a) * r + k * k * 300); c.rotate(i + k * 4); c.fillStyle = 'rgba(210,235,255,0.8)'; poly(c, [[0, -20], [16, 12], [-14, 10]]); c.fill(); c.restore(); } }
  if (kind === 'police') { const on = Math.floor(t * 5) % 2; c.fillStyle = on ? 'rgba(255,30,40,0.18)' : 'rgba(30,80,255,0.18)'; c.fillRect(0, 0, W, H); }
  if (kind === 'dust') { for (let i = 0; i < 30; i++) { const x = hash(seed + i) * W + Math.sin(t * 0.5 + i) * 40, y = hash(i * 9.1) * H + Math.cos(t * 0.4 + i) * 40; ell(c, x, y, 3, 3); c.fillStyle = 'rgba(255,240,200,0.35)'; c.fill(); } }
}

function symbol(c, s, x, y, t) { // floating bubble symbols ("!!!", "?", "#@!")
  const b = Math.sin(t * 5) * 6; c.save(); c.translate(x, y + b); const k = easeBack(t / 0.25); c.scale(k, k);
  c.font = '900 46px Poppins'; const w = c.measureText(s).width + 36; rr(c, -w / 2, -38, w, 64, 18); fillStroke(c, '#FFFFFF', 5);
  c.fillStyle = s === '?' ? '#7B3FE4' : '#E02424'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, 0, -4); c.restore(); c.textBaseline = 'alphabetic';
}

function drawShot(c, sh, t) {
  const d = sh.dur;
  const dflt = (sh.id || 0) % 3 === 0 ? { z0: 1.0, z1: 1.09 } : (sh.id || 0) % 3 === 1 ? { z0: 1.09, z1: 1.0 } : { z0: 1.05, z1: 1.05, px: ((sh.id || 0) % 2 ? -1 : 1) * 40 };
  const cam = Object.assign({ z0: 1.0, z1: 1.07, fx: 540, fy: 1000, px: 0, py: 0 }, sh.cam || dflt);
  const k = easeInOut(t / d) * 0.85 + (t / d) * 0.15;
  const z = lerp(cam.z0, cam.z1, k);
  c.save();
  let shx = 0, shy = 0;
  if (sh.shake && t >= (sh.shake.at || 0) && t < (sh.shake.at || 0) + (sh.shake.dur || 0.35)) { const a = (sh.shake.amp || 22) * (1 - (t - (sh.shake.at || 0)) / (sh.shake.dur || 0.35)); shx = Math.sin(t * 90) * a; shy = Math.cos(t * 77) * a; }
  c.translate(cam.fx + shx + cam.px * k, cam.fy + shy + cam.py * k); c.scale(z, z); c.translate(-cam.fx, -cam.fy);
  (BG[sh.bg] || BG.dark)(c, t, sh.bgo || {});
  for (const p of sh.props || []) if (!p.front && t >= (p.at || 0)) PROPS[p.type](c, p, t - (p.at || 0));
  for (const a of sh.actors || []) {
    if (t < (a.at || 0)) continue;
    const lt = t - (a.at || 0);
    const o = Object.assign({}, a, { t: lt });
    if (a.enter) { const e = easeOut(lt / 0.45); o.x = a.x + (a.enter === 'left' ? -700 : a.enter === 'right' ? 700 : 0) * (1 - e); o.y = a.y + (a.enter === 'up' ? 400 : 0) * (1 - e); if (e < 1 && a.enter !== 'up') o.stepping = true; }
    if (a.to) { // walk/move to another spot: {x, y, at, dur}
      const k = clamp((t - (a.to.at || 0)) / (a.to.dur || 0.8), 0, 1), e = easeInOut(k);
      o.x = lerp(o.x, a.to.x != null ? a.to.x : a.x, e); o.y = lerp(o.y, a.to.y != null ? a.to.y : a.y, e);
      if (k > 0 && k < 1 && !a.to.glide) o.stepping = true;
      if (a.to.x != null && k > 0 && k < 1 && a.to.face !== false) o.flip = a.to.x < a.x;
    }
    if (a.exprAt && t >= a.exprAt[0]) o.expr = a.exprAt[1];
    if (a.flipAt && t >= a.flipAt) o.flip = !a.flip;
    if (a.poseAt) { // smooth pose transition (0.22 s)
      const k = clamp((t - a.poseAt[0]) / 0.22, 0, 1);
      if (k > 0) { const P0 = POSES[a.pose || 'stand'], P1 = POSES[a.poseAt[1]]; o.pose = k < 0.5 ? a.pose : a.poseAt[1]; o.poseObj = { L: P0.L.map((v, i) => i < 2 ? lerp(v, P1.L[i], easeOut(k)) : (k < 0.5 ? v : P1.L[i])), R: P0.R.map((v, i) => i < 2 ? lerp(v, P1.R[i], easeOut(k)) : (k < 0.5 ? v : P1.R[i])) }; }
    }
    c.save();
    if (a.on) { // ride a prop: follow its motion
      const p = (sh.props || []).find(q => q.id === a.on);
      if (p) { const m = (PROP_MOTION[p.type] || (() => ({})))(p, t - (p.at || 0)); c.translate(p.x, p.y); c.translate(m.dx || 0, m.dy || 0); c.rotate(m.rot || 0); c.translate(-p.x, -p.y); }
    }
    drawPerson(c, a.c, o);
    if (a.sym && t >= (a.symAt || 0.15)) symbol(c, a.sym, o.x + (a.symDx || 0), o.y - 1130 * (a.scale || 1) * (a.c.includes('kid') ? 0.66 : 1), t - (a.symAt || 0.15));
    c.restore();
  }
  for (const p of sh.props || []) if (p.front && t >= (p.at || 0)) PROPS[p.type](c, p, t - (p.at || 0));
  c.restore();
  for (const f of sh.fx || []) particles(c, f, t, sh.id || 1);
  // vignette
  c.fillStyle = rgrad(c, 540, 960, 600, 1250, [[0, 'rgba(0,0,0,0)'], [1, `rgba(0,0,0,${sh.vig != null ? sh.vig : 0.42})`]]); c.fillRect(0, 0, W, H);
  if (sh.flash && t < 0.18) { c.fillStyle = `rgba(255,255,255,${0.8 * (1 - t / 0.18)})`; c.fillRect(0, 0, W, H); }
  if (sh.label) label(c, sh.label, t);
  if (sh.label2) label(c, sh.label2, t);
  if (sh.stamp) stamp(c, sh.stamp, t);
  if (sh.outro) outro(c, t, sh.outro);
}

const LABEL_COL = { info: '#FFFFFF', lieu: '#FFD21F', positif: '#3DDC6B', danger: '#FF4D6D', autre: '#A47BFF', rose: '#FF8FB8' };
function label(c, L, t) {
  const at = L.at || 0.08; if (t < at) return;
  const k = easeBack((t - at) / 0.28), y = (L.y || 0.29) * H + Math.sin(t * 2.2) * 5;
  c.save(); c.translate(540 + (L.x || 0), y); c.scale(k, k);
  c.font = `800 ${L.size || 44}px Poppins`; c.letterSpacing = '0px';
  const w = c.measureText(L.text).width + 44, h = (L.size || 44) + 30;
  rr(c, -w / 2, -h / 2, w, h, 14); c.fillStyle = 'rgba(15,16,22,0.93)'; c.fill(); c.lineWidth = 4; c.strokeStyle = LABEL_COL[L.kind || 'info']; c.stroke();
  c.fillStyle = L.kind && L.kind !== 'info' && L.tint ? LABEL_COL[L.kind] : '#FFFFFF'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(L.text, 0, 2);
  c.restore(); c.textBaseline = 'alphabetic';
}
function stamp(c, S, t) {
  const at = S.at || 0.25; if (t < at) return;
  const u = (t - at) / 0.16, sc = u < 1 ? lerp(1.9, 1, easeOut(u)) : 1, al = clamp(u * 2, 0, 1);
  const sh = u > 1 && u < 2.6 ? Math.sin(t * 80) * 6 * (2.6 - u) : 0;
  c.save(); c.globalAlpha = al; c.translate(540 + (S.x || 0) + sh, (S.y || 0.27) * H); c.rotate((S.rot != null ? S.rot : -5) * Math.PI / 180); c.scale(sc, sc);
  c.font = `900 ${S.size || 92}px Poppins`; const w = c.measureText(S.text).width + 56, h = (S.size || 92) + 34;
  c.shadowColor = 'rgba(0,0,0,0.45)'; c.shadowBlur = 18; c.shadowOffsetY = 8;
  rr(c, -w / 2, -h / 2, w, h, 12); c.fillStyle = '#FFFFFF'; c.fill(); c.shadowColor = 'transparent';
  c.lineWidth = 7; c.strokeStyle = '#D62828'; rr(c, -w / 2 + 9, -h / 2 + 9, w - 18, h - 18, 8); c.stroke();
  c.fillStyle = '#D62828'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(S.text, 0, 4);
  c.restore(); c.textBaseline = 'alphabetic';
}
function outro(c, t, O) {
  const l1 = (O && O.l1) || 'QUEL PERSONNAGE', l2 = (O && O.l2) || 'ENSUITE ?';
  const k = easeBack((t - 0.1) / 0.3); if (t < 0.1) return;
  c.save(); c.translate(540, 0.205 * H); c.scale(k, k);
  rr(c, -330, -88, 660, 176, 34); c.fillStyle = '#FFFFFF'; c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 24; c.fill(); c.shadowColor = 'transparent';
  poly(c, [[-200, 84], [-150, 84], [-215, 130]]); c.fill();
  // speech-bubble icon
  ell(c, -232, -26, 30, 24); c.fillStyle = '#1A1A22'; c.fill(); poly(c, [[-250, -6], [-262, 14], [-232, 0]]); c.fill();
  c.fillStyle = '#1A1A22'; c.font = '800 44px Poppins'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(l1, 20, -26); c.fillText(l2, 0, 32);
  c.restore();
  const k2 = easeBack((t - 0.45) / 0.3); if (t < 0.45) return;
  c.save(); c.translate(540, 0.885 * H); c.scale(k2 * (1 + Math.sin(t * 6) * 0.03), k2 * (1 + Math.sin(t * 6) * 0.03));
  rr(c, -190, -46, 380, 92, 46); c.fillStyle = '#E5243B'; c.fill(); c.lineWidth = 5; c.strokeStyle = '#FFFFFF'; c.stroke();
  c.fillStyle = '#FFFFFF'; c.font = '900 44px Poppins'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ABONNE-TOI', 0, 3);
  c.restore(); c.textBaseline = 'alphabetic';
}

function caption(c, T) {
  const g = DATA.captions.find(g => T >= g.t0 && T < g.t1); if (!g) return;
  const words = g.words.filter(w => w.t <= T + 0.02).map(w => w.w); if (!words.length) return;
  const txt = words.join(' ');
  let size = 80; c.font = `900 ${size}px Poppins`; c.letterSpacing = '-1px';
  let w = c.measureText(txt).width; if (w > 980) { size = Math.floor(size * 980 / w); c.font = `900 ${size}px Poppins`; }
  const y = 0.735 * H;
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  c.fillStyle = 'rgba(0,0,0,0.55)'; c.fillText(txt, 543, y + 7);
  c.lineWidth = 11; c.strokeStyle = '#2A1A06'; c.strokeText(txt, 540, y);
  c.fillStyle = '#FFD21F'; c.fillText(txt, 540, y);
  c.letterSpacing = '0px'; c.textBaseline = 'alphabetic';
}

window.renderAt = (T) => {
  const sh = DATA.shots.find(s => T >= s.t0 && T < s.t0 + s.dur) || DATA.shots[DATA.shots.length - 1];
  ctx.save(); ctx.clearRect(0, 0, W, H);
  drawShot(ctx, sh, T - sh.t0);
  caption(ctx, T);
  ctx.restore();
};
window.grab = (q) => cv.toDataURL('image/jpeg', q || 0.92);
window.engineReady = false;
document.fonts.load('900 80px Poppins').then(() => document.fonts.load('800 40px Poppins')).then(() => { window.engineReady = true; });
