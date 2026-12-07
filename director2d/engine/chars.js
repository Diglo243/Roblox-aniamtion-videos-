// Characters, modelled on the reference series: big round head, huge round eyes, red cheeks,
// rectangular shirt, thin straight arms hanging along the body, thin legs, black shoes.
// Always facing camera. Feet at (0,0); an adult is ≈ 540 px tall at scale 1.
'use strict';
(() => {
const { ink, circ, ell, line, rrect, shade, INK, FPS } = window.CORE;

const SKINS = { a: '#6E4128', b: '#8A5634', c: '#B87A4E', d: '#E0B088', e: '#5A3420' };
const DEF = { skin: 'b', shirt: '#F08A70', pants: '#4B3F8C', shoes: '#1E1C1C', hair: 'short', hairColor: '#1A1412' };

// arm angles in degrees (0 = hanging along the body, + = raised outward)
const POSES = {
  idle: [0, 0], wave: [0, 150], point: [0, 90], pointL: [90, 0], shrug: [50, 50], hold: [0, 40], holdUp: [0, 120],
  phone: [0, 140], cheer: [150, 150], hug: [60, 60], sad: [0, 0],
};

const HY = -445, HRX = 94, HRY = 98; // head centre / radii

function eyes(ctx, expr, t, seed, look) {
  const period = 2.6 + (seed % 7) * 0.25, ph = (t + seed * 0.37) % period;
  const blink = ph < 4 / FPS || expr === 'sleep';
  const lx = (look || 0) * 6, ey = HY - 8;
  for (const sx of [-1, 1]) {
    const x = sx * 36;
    if (blink) { ctx.beginPath(); ctx.arc(x, ey + 2, 22, 0.15 * Math.PI, 0.85 * Math.PI); ink(ctx, null, 5); continue; }
    const r = expr === 'shock' ? 28 : 25;
    circ(ctx, x, ey, r, '#fff', 4.5);
    if (expr === 'tired') { // heavy lids
      ctx.save(); ctx.beginPath(); ctx.arc(x, ey, r, 0, Math.PI * 2); ctx.clip();
      circ(ctx, x + lx, ey + 6, 11, INK, 0);
      ctx.fillStyle = window.__skin; ctx.fillRect(x - r - 2, ey - r - 2, 2 * r + 4, r - 2); ctx.restore();
      line(ctx, x - r, ey - 3, x + r, ey - 3, 5);
      ctx.beginPath(); ctx.arc(x, ey, r, 0, Math.PI * 2); ink(ctx, null, 4.5);
      continue;
    }
    const pr = expr === 'shock' ? 8 : 11;
    circ(ctx, x + lx, ey + (expr === 'sad' ? 5 : 2), pr, INK, 0);
  }
}

function brows(ctx, expr) {
  const y = HY - 52;
  for (const sx of [-1, 1]) {
    let a = 0, dy = 0;
    if (expr === 'sad' || expr === 'worried' || expr === 'tired') a = -0.3 * sx;
    if (expr === 'angry') a = 0.38 * sx;
    if (expr === 'shock') dy = -10;
    if (expr === 'sleep') continue;
    const x = sx * 36, c = Math.cos(a) * 15, s = Math.sin(a) * 15;
    ctx.beginPath(); ctx.moveTo(x - c, y + dy - s); ctx.quadraticCurveTo(x, y + dy - 6, x + c, y + dy + s); ink(ctx, null, 5);
  }
}

function mouth(ctx, expr, talk) {
  const y = HY + 50;
  if (talk) { ell(ctx, 0, y + 2, 9, 6 + talk * 6, '#5A1E1E', 4); return; }
  ctx.beginPath();
  if (expr === 'happy') ctx.arc(0, y - 12, 18, 0.2 * Math.PI, 0.8 * Math.PI);
  else if (expr === 'sad' || expr === 'tired') ctx.arc(0, y + 12, 13, 1.22 * Math.PI, 1.78 * Math.PI);
  else if (expr === 'shock') { ell(ctx, 0, y + 2, 9, 12, '#5A1E1E', 4); return; }
  else if (expr === 'angry' || expr === 'worried') { ctx.moveTo(-12, y + 2); ctx.quadraticCurveTo(0, y - 3, 12, y + 2); }
  else { ctx.moveTo(-11, y); ctx.lineTo(11, y); }
  ink(ctx, null, 5);
}

function hairBack(ctx, st, col) {
  if (st === 'long') { // falls to the shoulders on both sides
    ctx.beginPath(); ctx.moveTo(-HRX - 14, HY - 10); ctx.quadraticCurveTo(-HRX - 22, HY - HRY - 18, 0, HY - HRY - 16);
    ctx.quadraticCurveTo(HRX + 22, HY - HRY - 18, HRX + 14, HY - 10); ctx.lineTo(HRX + 16, -300); ctx.lineTo(-HRX - 16, -300); ctx.closePath(); ink(ctx, col, 5);
  }
  if (st === 'pony') { ell(ctx, HRX + 6, HY - 20, 22, 58, col); }
}
function hairFront(ctx, st, col) {
  const top = HY - HRY;
  if (st === 'long' || st === 'pony' || st === 'bun') {
    // fringe with a middle parting
    ctx.beginPath(); ctx.moveTo(-HRX - 2, HY - 6); ctx.quadraticCurveTo(-HRX + 4, top - 6, 0, top - 6);
    ctx.quadraticCurveTo(HRX - 4, top - 6, HRX + 2, HY - 6); ctx.quadraticCurveTo(HRX - 30, top + 32, 4, top + 34);
    ctx.lineTo(-4, top + 34); ctx.quadraticCurveTo(-HRX + 30, top + 32, -HRX - 2, HY - 6); ctx.closePath(); ink(ctx, col, 5);
    if (st === 'bun') circ(ctx, 0, top - 22, 30, col, 5);
  } else if (st === 'short') {
    ctx.beginPath(); ctx.moveTo(-HRX - 3, HY - 2); ctx.quadraticCurveTo(-HRX - 4, top - 10, 0, top - 10);
    ctx.quadraticCurveTo(HRX + 4, top - 10, HRX + 3, HY - 2); ctx.quadraticCurveTo(HRX - 8, top + 30, 0, top + 26);
    ctx.quadraticCurveTo(-HRX + 8, top + 30, -HRX - 3, HY - 2); ctx.closePath(); ink(ctx, col, 5);
  } else if (st === 'bald') {
    for (const sx of [-1, 1]) ell(ctx, sx * (HRX - 6), HY - 10, 10, 26, col, 4);
  } else if (st === 'curly') {
    for (let i = 0; i < 9; i++) { const a = Math.PI * (1.0 + i / 8); circ(ctx, Math.cos(a) * (HRX - 8), HY - 12 + Math.sin(a) * (HRY - 10), 26, col, 4); }
  } else if (st === 'cap') {
    ctx.beginPath(); ctx.arc(0, HY - 14, HRX + 2, Math.PI, 0); ctx.closePath(); ink(ctx, col, 5);
    rrect(ctx, -6, HY - 26, 130, 22, 10); ink(ctx, shade(col, -0.2), 5);
  } else if (st === 'beanie') {
    ctx.beginPath(); ctx.arc(0, HY - 18, HRX + 2, Math.PI, 0); ctx.closePath(); ink(ctx, col, 5);
    rrect(ctx, -HRX - 6, HY - 40, 2 * HRX + 12, 32, 12); ink(ctx, shade(col, -0.15), 5);
    circ(ctx, 0, HY - HRY - 26, 16, shade(col, 0.2), 4);
  }
}

function arm(ctx, sx, ang, skin, held) {
  ctx.save(); ctx.translate(sx * 94, -340); ctx.rotate(-sx * ang * Math.PI / 180);
  rrect(ctx, -12, 0, 24, 150, 10); ink(ctx, skin, 5);
  circ(ctx, 0, 156, 17, skin, 5);
  if (held) { ctx.translate(0, 156); ctx.rotate(sx * ang * Math.PI / 180); held(ctx); }
  ctx.restore();
}

const HELD = {
  phone: (ctx) => { rrect(ctx, -18, -60, 36, 64, 6); ink(ctx, '#2B2B33', 4); rrect(ctx, -12, -53, 24, 46, 3); ink(ctx, '#7FB4E6', 0); },
  bag: (ctx) => { rrect(ctx, -36, 8, 72, 80, 8); ink(ctx, '#E9D7B0', 5); line(ctx, -16, 8, -16, -8, 4); line(ctx, 16, 8, 16, -8, 4); },
  sign: (ctx) => { rrect(ctx, -70, -130, 140, 90, 6); ink(ctx, '#E9D7B0', 5); line(ctx, 0, -40, 0, 0, 6); },
  cup: (ctx) => { ctx.beginPath(); ctx.moveTo(-20, -24); ctx.lineTo(20, -24); ctx.lineTo(15, 24); ctx.lineTo(-15, 24); ctx.closePath(); ink(ctx, '#F4F1EA', 4); },
  briefcase: (ctx) => { rrect(ctx, -40, 8, 80, 58, 6); ink(ctx, '#6B4A2E', 5); rrect(ctx, -14, -4, 28, 14, 4); ink(ctx, null, 4); },
  shovel: (ctx) => { line(ctx, 0, 60, 0, -200, 9, INK); line(ctx, 0, 60, 0, -200, 4, '#C99B64'); },
};

function drawChar(ctx, o, t) {
  const p = Object.assign({}, DEF, o.look || {});
  const grey = o.grey;
  const skin = grey ? '#BDBDC2' : (SKINS[p.skin] || p.skin); window.__skin = skin;
  const expr = o.expr || 'neutral';
  const pose = Array.isArray(o.pose) ? o.pose : (POSES[o.pose || 'idle'] || POSES.idle);
  const seed = o.seed || 1;
  const bob = o.talk ? Math.abs(Math.sin(t * 9)) * 4 : 0;
  const shirt = grey ? '#A9A9AE' : p.shirt, pants = grey ? '#7C7C84' : p.pants, hairCol = grey ? '#6E6E74' : p.hairColor;
  ctx.save(); ctx.translate(0, -bob);
  hairBack(ctx, p.hair, hairCol);
  // legs + shoes (shoes point outward)
  for (const sx of [-1, 1]) {
    rrect(ctx, sx * 36 - 20, -175, 40, 165, 4); ink(ctx, pants, 5);
    ell(ctx, sx * 46, -10, 36, 15, grey ? '#55555C' : p.shoes, 5);
  }
  // shirt
  rrect(ctx, -92, -352, 184, 182, 14); ink(ctx, shirt, 5);
  if (p.vest) { rrect(ctx, -92, -352, 184, 182, 14); ink(ctx, p.vest, 5); line(ctx, -92, -262, 92, -262, 10, '#E8E8E8'); }
  if (p.design === 'stripe') line(ctx, -86, -300, 86, -300, 12, shade(shirt, -0.25));
  const hl = o.hold ? HELD[o.hold] : null;
  arm(ctx, -1, pose[0], skin, null);
  arm(ctx, 1, pose[1], skin, hl);
  // head
  ell(ctx, 0, HY, HRX, HRY, skin, 5.5);
  for (const sx of [-1, 1]) { ctx.globalAlpha = 0.5; ell(ctx, sx * 60, HY + 30, 15, 10, '#D8565A', 0); ctx.globalAlpha = 1; }
  eyes(ctx, expr, t, seed, o.lookDir);
  brows(ctx, expr);
  mouth(ctx, expr, o.talk ? (Math.sin(t * 18) * 0.5 + 0.5) : 0);
  hairFront(ctx, p.hair, hairCol);
  if (p.glasses) { for (const sx of [-1, 1]) { ctx.beginPath(); ctx.arc(sx * 36, HY - 8, 31, 0, Math.PI * 2); ink(ctx, null, 5); } line(ctx, -5, HY - 10, 5, HY - 10, 5); }
  if (p.hardhat) { ctx.beginPath(); ctx.arc(0, HY - 30, HRX + 4, Math.PI, 0); ctx.closePath(); ink(ctx, '#F2C542', 5); rrect(ctx, -HRX - 20, HY - 36, 2 * HRX + 40, 18, 8); ink(ctx, '#E0B030', 5); }
  const sy = HY - HRY;
  if (o.symbol === 'zz') { ctx.font = '900 56px Montserrat'; ctx.fillStyle = INK; ctx.fillText('Z', 100, sy - 20); ctx.font = '900 40px Montserrat'; ctx.fillText('z', 140, sy - 66); }
  if (o.symbol === 'q') { ctx.font = '900 96px Montserrat'; ctx.textAlign = 'center'; ctx.lineWidth = 12; ctx.strokeStyle = INK; ctx.strokeText('?', 110, sy - 10); ctx.fillStyle = '#F2C542'; ctx.fillText('?', 110, sy - 10); }
  if (o.symbol === 'sweat') { const x = HRX + 6, y = sy + 30; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 18, y + 36, x, y + 46); ctx.quadraticCurveTo(x - 18, y + 36, x, y); ink(ctx, '#8FC8F0', 4); }
  if (o.symbol === 'tear') { for (const sx of [-1, 1]) { const x = sx * 40, y = HY + 18; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 12, y + 30, x, y + 36); ctx.quadraticCurveTo(x - 12, y + 30, x, y); ink(ctx, '#8FC8F0', 3); } }
  ctx.restore();
}

window.CHARS = { drawChar, SKINS, POSES };
})();
