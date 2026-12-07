// Characters: big round head, huge googly eyes, lilac cheeks, simple body. Always facing camera.
'use strict';
(() => {
const { ink, box, circ, ell, line, rrect, shade, INK, FPS } = window.CORE;

const SKINS = { a: '#7A4A33', b: '#9A6542', c: '#C68E5E', d: '#E2B48A', e: '#5E3826' };
const DEF = { skin: 'b', shirt: '#4AA69F', pants: '#2E3A66', shoes: '#4A2F22', hair: 'short', hairColor: '#1E1714' };

// Pose = arm angles in degrees (0 = hanging down, + = outward). Named poses:
const POSES = {
  idle: [8, 8], wave: [8, 150], point: [8, 95], pointL: [95, 8], shrug: [55, 55], hold: [8, 50], holdUp: [8, 120],
  phone: [8, 140], cheer: [150, 150], hug: [60, 60], sad: [4, 4],
};

function eyes(ctx, ex, ey, expr, t, seed, look) {
  // blink every ~3 s for 4 frames
  const period = 2.6 + (seed % 7) * 0.25, ph = (t + seed * 0.37) % period;
  const blink = ph < 4 / FPS || expr === 'sleep';
  const lx = (look || 0) * 6;
  for (const sx of [-1, 1]) {
    const x = ex * sx;
    if (blink) { ctx.beginPath(); ctx.arc(x, ey + 2, 20, 0.15 * Math.PI, 0.85 * Math.PI); ink(ctx, null, 5); continue; }
    if (expr === 'tired') {
      circ(ctx, x, ey, 22, '#fff', 4.5);
      ctx.save(); ctx.beginPath(); ctx.arc(x, ey, 22, 0, Math.PI * 2); ctx.clip();
      ctx.fillStyle = shade('#9A6542', 0); circ(ctx, x + lx, ey + 6, 9.5, INK, 0);
      ctx.fillStyle = window.__skin || '#9A6542'; ctx.fillRect(x - 24, ey - 24, 48, 22); ctx.restore();
      line(ctx, x - 22, ey - 2, x + 22, ey - 2, 5);
      ctx.beginPath(); ctx.arc(x, ey, 22, 0, Math.PI * 2); ink(ctx, null, 4.5);
      continue;
    }
    const r = expr === 'shock' ? 25 : 22;
    circ(ctx, x, ey, r, '#fff', 4.5);
    const pr = expr === 'shock' ? 7 : 9.5;
    circ(ctx, x + lx, ey + (expr === 'sad' ? 4 : 1), pr, INK, 0);
    circ(ctx, x + lx + 3, ey - 3, 2.6, '#fff', 0);
  }
}

function brows(ctx, expr, ex, ey) {
  const y = ey - 36;
  for (const sx of [-1, 1]) {
    let a = 0, dy = 0;
    if (expr === 'sad' || expr === 'worried' || expr === 'tired') a = -0.32 * sx;
    if (expr === 'angry') a = 0.35 * sx;
    if (expr === 'shock') dy = -8;
    if (expr === 'happy' || expr === 'neutral' || expr === 'sleep') continue;
    const x = ex * sx, c = Math.cos(a) * 15, s = Math.sin(a) * 15;
    line(ctx, x - c, y + dy - s, x + c, y + dy + s, 5);
  }
}

function mouth(ctx, expr, talk) {
  const y = -228;
  if (talk) { ell(ctx, 0, y + 2, 10, 8 + talk * 6, '#5A1E1E', 4); return; }
  ctx.beginPath();
  if (expr === 'happy') ctx.arc(0, y - 10, 18, 0.18 * Math.PI, 0.82 * Math.PI);
  else if (expr === 'sad' || expr === 'tired' || expr === 'worried') ctx.arc(0, y + 14, 14, 1.2 * Math.PI, 1.8 * Math.PI);
  else if (expr === 'shock') { ell(ctx, 0, y, 10, 13, '#5A1E1E', 4); return; }
  else if (expr === 'angry') { line(ctx, -14, y + 2, 14, y - 2, 5); return; }
  else ctx.arc(0, y - 8, 13, 0.25 * Math.PI, 0.75 * Math.PI);
  ink(ctx, null, 5);
}

function hairBack(ctx, st, col) {
  if (st === 'long') { rrect(ctx, -82, -300, 164, 150, 50); ink(ctx, col); }
  if (st === 'pony') { ell(ctx, 74, -250, 18, 46, col); }
}
function hairFront(ctx, st, col) {
  ctx.save();
  if (st === 'short' || st === 'long' || st === 'pony') {
    ctx.beginPath(); ctx.arc(0, -275, 76, Math.PI * 1.03, Math.PI * 1.97);
    ctx.quadraticCurveTo(40, -322, 0, -318); ctx.quadraticCurveTo(-50, -322, -75, -282); ctx.closePath(); ink(ctx, col, 5);
  } else if (st === 'bun') {
    circ(ctx, 0, -366, 28, col, 5);
    ctx.beginPath(); ctx.arc(0, -275, 76, Math.PI * 1.05, Math.PI * 1.95); ctx.quadraticCurveTo(0, -330, -73, -290); ctx.closePath(); ink(ctx, col, 5);
  } else if (st === 'bald') {
    for (const sx of [-1, 1]) { ell(ctx, 70 * sx, -270, 12, 26, col, 4); }
  } else if (st === 'curly') {
    for (let i = 0; i < 9; i++) { const a = Math.PI * (1.0 + i / 8); circ(ctx, Math.cos(a) * 70, -282 + Math.sin(a) * 62, 22, col, 4); }
  } else if (st === 'cap') {
    ctx.beginPath(); ctx.arc(0, -282, 74, Math.PI, 0); ctx.closePath(); ink(ctx, col, 5);
    rrect(ctx, -10, -292, 110, 18, 8); ink(ctx, shade(col, -0.2), 5);
  } else if (st === 'beanie') {
    ctx.beginPath(); ctx.arc(0, -282, 76, Math.PI, 0); ctx.closePath(); ink(ctx, col, 5);
    rrect(ctx, -80, -300, 160, 28, 10); ink(ctx, shade(col, -0.15), 5);
    circ(ctx, 0, -362, 14, shade(col, 0.2), 4);
  }
  ctx.restore();
}

function arm(ctx, sx, ang, skin, sleeve, held) {
  ctx.save(); ctx.translate(sx * 56, -188); ctx.rotate(sx * ang * Math.PI / 180);
  rrect(ctx, -11, 0, 22, 98, 11); ink(ctx, skin, 5);
  rrect(ctx, -14, -4, 28, 34, 10); ink(ctx, sleeve, 5);
  circ(ctx, 0, 104, 14, skin, 5);
  if (held) { ctx.translate(0, 104); ctx.rotate(-sx * ang * Math.PI / 180); held(ctx); }
  ctx.restore();
}

const HELD = {
  phone: (ctx) => { rrect(ctx, -16, -52, 32, 56, 6); ink(ctx, '#2B2B33', 4); rrect(ctx, -11, -46, 22, 40, 3); ink(ctx, '#7FB4E6', 0); },
  bag: (ctx) => { rrect(ctx, -32, 6, 64, 70, 8); ink(ctx, '#E9D7B0', 5); line(ctx, -14, 6, -14, -8, 4); line(ctx, 14, 6, 14, -8, 4); },
  sign: (ctx) => { rrect(ctx, -60, -110, 120, 80, 6); ink(ctx, '#E9D7B0', 5); line(ctx, 0, -30, 0, 0, 6); },
  cup: (ctx) => { ctx.beginPath(); ctx.moveTo(-18, -20); ctx.lineTo(18, -20); ctx.lineTo(13, 22); ctx.lineTo(-13, 22); ctx.closePath(); ink(ctx, '#F4F1EA', 4); },
  briefcase: (ctx) => { rrect(ctx, -36, 8, 72, 52, 6); ink(ctx, '#6B4A2E', 5); rrect(ctx, -12, -2, 24, 12, 4); ink(ctx, null, 4); },
};

// draw character with feet at (0,0); height ≈ 400 px at scale 1
function drawChar(ctx, o, t) {
  const p = Object.assign({}, DEF, o.look || {});
  const skin = SKINS[p.skin] || p.skin; window.__skin = skin;
  const expr = o.expr || 'neutral';
  const pose = Array.isArray(o.pose) ? o.pose : (POSES[o.pose || 'idle'] || POSES.idle);
  const seed = o.seed || 1;
  const bob = o.talk ? Math.abs(Math.sin(t * 9)) * 4 : 0;
  const grey = o.grey;
  const shirt = grey ? '#A9A9AE' : p.shirt, pants = grey ? '#7C7C84' : p.pants;
  ctx.save(); ctx.translate(0, -bob);
  // legs + shoes
  for (const sx of [-1, 1]) { rrect(ctx, sx * 28 - 14, -96, 28, 86, 8); ink(ctx, pants, 5); ell(ctx, sx * 30, -8, 28, 13, grey ? '#55555C' : p.shoes, 5); }
  // arms behind? no — draw body then arms on top like reference
  hairBack(ctx, p.hair, p.hairColor);
  rrect(ctx, -60, -205, 120, 120, 22); ink(ctx, shirt, 5);
  if (p.vest) { rrect(ctx, -60, -205, 120, 120, 22); ink(ctx, p.vest, 5); line(ctx, -60, -140, 60, -140, 8, '#E8E8E8'); }
  if (p.design === 'stripe') { line(ctx, -54, -160, 54, -160, 10, shade(shirt, -0.25)); }
  const hl = o.hold ? HELD[o.hold] : null;
  arm(ctx, -1, pose[0], grey ? '#B8B8BC' : skin, shade(shirt, -0.06), null);
  arm(ctx, 1, pose[1], grey ? '#B8B8BC' : skin, shade(shirt, -0.06), hl);
  // neck + head
  rrect(ctx, -16, -222, 32, 26, 6); ink(ctx, grey ? '#B8B8BC' : skin, 5);
  for (const sx of [-1, 1]) circ(ctx, sx * 76, -268, 14, grey ? '#B8B8BC' : skin, 5);
  circ(ctx, 0, -275, 76, grey ? '#C4C4C8' : skin, 5.5);
  for (const sx of [-1, 1]) { ctx.globalAlpha = 0.55; circ(ctx, sx * 46, -244, 13, '#9C8CC4', 0); ctx.globalAlpha = 1; }
  eyes(ctx, 30, -282, expr, t, seed, o.lookDir);
  brows(ctx, expr, 30, -282);
  mouth(ctx, expr, o.talk ? (Math.sin(t * 18) * 0.5 + 0.5) : 0);
  hairFront(ctx, p.hair, grey ? '#6E6E74' : p.hairColor);
  if (p.glasses) { for (const sx of [-1, 1]) { ctx.beginPath(); ctx.arc(sx * 30, -282, 27, 0, Math.PI * 2); ink(ctx, null, 5); } line(ctx, -3, -284, 3, -284, 5); }
  if (p.hardhat) { ctx.beginPath(); ctx.arc(0, -300, 80, Math.PI, 0); ctx.closePath(); ink(ctx, '#F2C542', 5); rrect(ctx, -96, -306, 192, 16, 8); ink(ctx, '#E0B030', 5); }
  if (o.symbol === 'zz') { ctx.font = '900 46px Montserrat'; ctx.fillStyle = INK; ctx.fillText('Z', 80, -360); ctx.font = '900 34px Montserrat'; ctx.fillText('z', 115, -400); }
  if (o.symbol === 'q') { ctx.font = '900 80px Montserrat'; ctx.lineWidth = 10; ctx.strokeStyle = INK; ctx.strokeText('?', 70, -360); ctx.fillStyle = '#F2C542'; ctx.fillText('?', 70, -360); }
  if (o.symbol === 'sweat') { ctx.beginPath(); ctx.moveTo(78, -330); ctx.quadraticCurveTo(92, -300, 78, -292); ctx.quadraticCurveTo(64, -300, 78, -330); ink(ctx, '#8FC8F0', 4); }
  if (o.symbol === 'tear') { for (const sx of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sx * 30, -258); ctx.quadraticCurveTo(sx * 40, -232, sx * 30, -226); ctx.quadraticCurveTo(sx * 20, -232, sx * 30, -258); ink(ctx, '#8FC8F0', 3); } }
  ctx.restore();
}

window.CHARS = { drawChar, SKINS, POSES };
})();
