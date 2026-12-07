// Backgrounds: flat elevation views (no perspective), like a theatre stage. World = 1080 x 1920.
'use strict';
(() => {
const { ink, rrect, box, circ, ell, poly, line, shade, INK, rng, W, H } = window.CORE;
const P = () => window.PROPS;
const GROUND = 1500; // y of the floor line in most scenes

function sky(c, top, bot) { const g = c.createLinearGradient(0, 0, 0, GROUND); g.addColorStop(0, top); g.addColorStop(1, bot); c.fillStyle = g; c.fillRect(-400, -400, W + 800, GROUND + 400); }
function cloud(c, x, y, s = 1) { c.save(); c.translate(x, y); c.scale(s, s); c.beginPath(); c.moveTo(-90, 20); c.quadraticCurveTo(-95, -20, -50, -22); c.quadraticCurveTo(-30, -60, 15, -45); c.quadraticCurveTo(60, -65, 80, -20); c.quadraticCurveTo(110, -10, 100, 20); c.closePath(); ink(c, '#FAFAFA', 5); c.restore(); }
function stars(c, n, seed, ymax = GROUND) { const R = rng(seed); for (let i = 0; i < n; i++) { const x = R() * W, y = R() * ymax * 0.7, s = 4 + R() * 7; c.fillStyle = '#FFE9A0'; c.beginPath(); for (let k = 0; k < 10; k++) { const a = k * Math.PI / 5 - Math.PI / 2, r = k % 2 ? s * 0.45 : s; c.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); } c.fill(); } }
function moon(c, x, y) { c.beginPath(); c.arc(x, y, 46, 0.6, Math.PI * 2 - 0.6, false); c.arc(x + 26, y - 4, 38, Math.PI * 2 - 0.9, 0.9, true); c.closePath(); ink(c, '#FFE9A0', 5); }

function city(c, night, seed = 5) {
  const R = rng(seed), cols = night ? ['#3B4262', '#454C6E', '#353B58', '#4B4A6A'] : ['#F2A7A0', '#A8C8E8', '#F5C97A', '#B9A3DC', '#9ED4B4', '#F4B38A'];
  // far skyline
  for (let x = -40; x < W + 40; x += 110 + R() * 40) { const h = 380 + R() * 380; box(c, x, GROUND - 240 - h, 120, h + 10, night ? '#2B3150' : '#C9D3DE', 0, 4); }
  // front row
  let x = -30;
  while (x < W) {
    const w = 150 + R() * 70, h = 360 + R() * 300, col = cols[Math.floor(R() * cols.length)];
    box(c, x, GROUND - 230 - h, w, h + 6, col, 3, 5);
    for (let yy = GROUND - 200 - h; yy < GROUND - 300; yy += 90) for (let xx = x + 22; xx < x + w - 45; xx += 52) {
      const lit = night && R() < 0.35; box(c, xx, yy, 32, 50, night ? (lit ? '#F7D77A' : '#262B44') : '#EAF3FA', 2, 3.5);
    }
    x += w - 4;
  }
}
function road(c, night) {
  box(c, -60, GROUND - 230, W + 120, 240, night ? '#5C5E6B' : '#B9B9C0', 0, 6); // sidewalk
  for (let x = 0; x < W; x += 160) line(c, x, GROUND - 230, x, GROUND + 10, 3, night ? '#4C4E5A' : '#A5A5AC');
  box(c, -60, GROUND, W + 120, H - GROUND + 400, night ? '#3E3F48' : '#6C6D74', 0, 6);
  for (let x = 30; x < W; x += 200) box(c, x, GROUND + 150, 110, 20, '#F4F4F4', 3, 0);
}

const S = {};
S.street_day = (c) => { sky(c, '#A9CBE1', '#CFE2EF'); cloud(c, 220, 260, 1.2); cloud(c, 820, 420); city(c, false, 3); road(c, false); };
S.street_night = (c, o) => { sky(c, '#1B2140', '#3A4370'); stars(c, 70, 9); moon(c, 860, 230); city(c, true, 4); road(c, true); };
S.night_sky = (c) => { sky(c, '#141A33', '#273158'); c.fillRect(-400, GROUND, W + 800, H); c.fillStyle = '#273158'; c.fillRect(-400, GROUND - 2, W + 800, H); stars(c, 140, 21, H * 1.3); };
S.bridge = (c) => { S.street_night(c); c.save(); c.translate(W / 2, GROUND - 230); P().bridge(c, {}); c.restore(); };

S.interior = (c, o = {}) => {
  const wall = o.wall || '#DEEEDB', floor = o.floor || '#BF8D63';
  c.fillStyle = wall; c.fillRect(-400, -400, W + 800, GROUND + 400);
  box(c, -60, GROUND - 30, W + 120, 30, shade(wall, -0.12), 0, 5);
  box(c, -60, GROUND, W + 120, H - GROUND + 400, floor, 0, 6);
  for (let x = -40; x < W + 60; x += 150) line(c, x, GROUND, x + (x - W / 2) * 0.35, H + 200, 4);
  if (o.window !== false) {
    const wx = o.wx ?? W / 2;
    box(c, wx - 170, 380, 340, 400, '#A9CBE1', 4); line(c, wx, 380, wx, 780, 6);
    if (o.curtains !== false) { box(c, wx - 220, 360, 70, 450, '#F4C950', 4); box(c, wx + 150, 360, 70, 450, '#F4C950', 4); box(c, wx - 240, 340, 480, 30, '#7A5233', 6); }
  }
  if (o.frame) { box(c, 90, 620, 140, 110, '#7A5233', 4); box(c, 110, 640, 100, 70, '#F4F1EA', 2, 4); }
};
S.shelter = (c) => {
  S.interior(c, { wall: '#E6E1D3', floor: '#9C9C9C', window: false });
  for (const x of [230, 850]) { // bunk beds
    c.save(); c.translate(x, GROUND - 10);
    line(c, -170, 0, -170, -560, 10); line(c, 170, 0, 170, -560, 10);
    box(c, -175, -120, 350, 50, '#5A7FB8', 8); box(c, -175, -440, 350, 50, '#5A7FB8', 8);
    box(c, -160, -160, 100, 40, '#fff', 14, 4); box(c, -160, -480, 100, 40, '#fff', 14, 4);
    c.restore();
  }
};
S.station = (c) => {
  c.fillStyle = '#E8DCC4'; c.fillRect(-400, -400, W + 800, GROUND + 400);
  for (let y = 80; y < GROUND; y += 90) line(c, -60, y, W + 60, y, 2, '#D6C8AC');
  for (let x = 0; x < W; x += 260) { box(c, x + 40, 120, 180, 520, '#BFD8EA', 60, 6); line(c, x + 130, 120, x + 130, 640, 5); }
  box(c, -60, GROUND - 20, W + 120, 30, '#8C8C98', 0, 5);
  box(c, -60, GROUND, W + 120, H - GROUND + 400, '#A3A3AD', 0, 6);
  box(c, -60, GROUND + 40, W + 120, 30, '#F2C542', 0, 0);
};
S.beach = (c) => { sky(c, '#9CC8E6', '#CFE6F2'); cloud(c, 250, 300, 1.1); c.fillStyle = '#5DA9D6'; c.fillRect(-400, 1050, W + 800, 300); line(c, -60, 1050, W + 60, 1050, 6); c.fillStyle = '#F2D59A'; c.fillRect(-400, 1300, W + 800, H); line(c, -60, 1300, W + 60, 1300, 6); circ(c, 860, 260, 70, '#F7D046', 6); };
S.chalk = (c) => { S.interior(c, { wall: '#EFE6D2', floor: '#BF8D63', window: false }); };

// ---- pyramid (7 floors) ----------------------------------------------------------------------
// The pyramid lives in its own tall world: floor k (1..7) centre at PYR.floorY(k).
const PYR = { base: 3000, fh: 380, bw: 1000, tw: 330, x: W / 2 };
PYR.floorY = (k) => PYR.base - (k - 0.5) * PYR.fh;
PYR.width = (y) => { const top = PYR.base - 7 * PYR.fh; const u = (PYR.base - y) / (PYR.base - top); return PYR.bw + (PYR.tw - PYR.bw) * u; };
const FLOOR_COL = ['#B08A62', '#C9845F', '#D9C9A8', '#B9BCC6', '#9FD07A', '#BFD3E6', '#F2D25A'];

function miniFloor(c, k, y0, y1) {
  const cx = PYR.x, w = PYR.width((y0 + y1) / 2), g = y1 - 8;
  const pr = P();
  const at = (x, s, fn, o = {}) => { c.save(); c.translate(cx + x * w / 2, g); c.scale(s, s); fn(c, o); c.restore(); };
  const fig = (x, col) => at(x, 0.24, (cc) => window.CHARS.drawChar(cc, { look: { shirt: col, hair: 'short' }, seed: k * 7 + x * 10 }, 0));
  if (k === 1) { at(-0.62, 0.42, pr.tent, { color: '#9A9AA6' }); at(-0.2, 0.32, pr.boxes); at(0.18, 0.4, pr.fire, { _t: 0 }); fig(0.5, '#E0763A'); fig(0.68, '#5A7FB8'); }
  if (k === 2) { at(-0.5, 0.3, pr.building, { w: 380, h: 760, color: '#D8CFC2' }); fig(0.1, '#4AA69F'); at(0.48, 0.3, pr.car, { color: '#9A9AA6' }); }
  if (k === 3) { at(-0.5, 0.3, pr.house, { color: '#E8D6B0' }); at(0.1, 0.32, pr.car, { color: '#5EA0E0' }); fig(0.6, '#F99B42'); }
  if (k === 4) { at(-0.45, 0.42, pr.house, { color: '#F1E6CF', roof: '#5E6E8A' }); at(0.25, 0.34, pr.car, { color: '#E0453A' }); fig(0.65, '#8E6BC4'); }
  if (k === 5) { at(-0.35, 0.48, pr.house, { color: '#FFFFFF', roof: '#3E4A5E' }); at(0.35, 0.32, pr.car, { color: '#2A2A30' }); fig(0.7, '#2E3A66'); }
  if (k === 6) { // villa with columns
    c.save(); c.translate(cx - 60, g); box(c, -160, -230, 320, 230, '#F7F4EC', 2, 5); poly(c, [[-180, -230], [0, -300], [180, -230]], '#F7F4EC', 5);
    for (let i = -2; i <= 2; i++) line(c, i * 60, -220, i * 60, -10, 6); c.restore(); fig(0.62, '#2A2A30');
  }
  if (k === 7) {
    c.save(); c.translate(cx, g); box(c, -120, -200, 240, 200, '#F7F4EC', 2, 5); for (const s of [-1, 1]) { box(c, s * 140 - 30, -260, 60, 260, '#F7F4EC', 2, 5); poly(c, [[s * 140 - 40, -260], [s * 140, -310], [s * 140 + 40, -260]], '#C8473A', 5); } c.restore();
    c.save(); c.translate(cx + 30, y0 + 70); c.scale(0.6, 0.6); poly(c, [[-120, 0], [100, -6], [130, 6], [100, 18], [-110, 14]], '#fff', 5); poly(c, [[-10, 4], [-60, 50], [-20, 50], [30, 8]], '#fff', 5); c.restore();
  }
}

S.pyramid = (c, o = {}) => {
  const top = PYR.base - 7 * PYR.fh;
  sky(c, '#A9CBE1', '#D6E6F0'); c.fillStyle = '#D6E6F0'; c.fillRect(-400, GROUND, W + 800, PYR.base + 800);
  // sky gradient for the tall world
  const g = c.createLinearGradient(0, top - 600, 0, PYR.base); g.addColorStop(0, '#9CC2DE'); g.addColorStop(1, '#DCEAF2');
  c.fillStyle = g; c.fillRect(-400, top - 900, W + 800, PYR.base - top + 1800);
  stars(c, 0, 1);
  for (let i = 0; i < 7; i++) { const a = -0.9 + i * 0.3; const sx = PYR.x + Math.cos(a - Math.PI / 2) * 0 + (i - 3) * 70, sy = top - 80 - Math.abs(i - 3) * -18 - 60; c.save(); c.translate(sx, sy); c.fillStyle = '#F2C542'; c.beginPath(); for (let k = 0; k < 10; k++) { const aa = k * Math.PI / 5 - Math.PI / 2, r = k % 2 ? 7 : 16; c.lineTo(Math.cos(aa) * r, Math.sin(aa) * r); } c.closePath(); ink(c, '#F2C542', 3); c.restore(); }
  box(c, -400, PYR.base, W + 800, 900, '#B08A62', 0, 0);
  for (let k = 1; k <= 7; k++) {
    const y1 = PYR.base - (k - 1) * PYR.fh, y0 = y1 - PYR.fh;
    const w1 = PYR.width(y1), w0 = PYR.width(y0);
    const hi = o.highlight && o.highlight !== k;
    poly(c, [[PYR.x - w1 / 2, y1], [PYR.x - w0 / 2, y0], [PYR.x + w0 / 2, y0], [PYR.x + w1 / 2, y1]], FLOOR_COL[k - 1], 7);
    c.save(); c.beginPath(); c.moveTo(PYR.x - w1 / 2, y1); c.lineTo(PYR.x - w0 / 2, y0); c.lineTo(PYR.x + w0 / 2, y0); c.lineTo(PYR.x + w1 / 2, y1); c.closePath(); c.clip();
    miniFloor(c, k, y0, y1);
    if (hi) { c.fillStyle = 'rgba(40,40,50,0.35)'; c.fillRect(0, y0, W, PYR.fh); }
    c.restore();
    // number bubble on the right edge
    const nx = PYR.x + (w0 + w1) / 4 + 34, ny = (y0 + y1) / 2;
    circ(c, nx, ny, 26, '#fff', 5); c.font = '900 30px Montserrat'; c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(k), nx, ny + 2);
    if (o.tags && o.tags[k - 1]) { const tx = PYR.x, ty = y0 + 46; c.font = '800 30px Montserrat'; const tw = c.measureText(o.tags[k - 1]).width + 34; rrect(c, tx - tw / 2, ty - 22, tw, 44, 8); ink(c, k === o.highlight ? '#C8372D' : '#27365E', 4); c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(o.tags[k - 1], tx, ty + 2); }
    if (o.checks && o.checks.includes(k)) { c.save(); c.translate(nx, ny + 50); P().check(c, {}); c.restore(); }
  }
};
S.PYR = PYR;

window.SCENES = S;
})();
