// Flat illustrated sets (décors). Each draws the full 1080x1920 frame plus margins for camera moves.
// opts.night darkens the room and turns windows into starry skies.
import { INK, LW, FLOOR, rr, fillStroke, box, circle, ellipse, poly, line, text, fitText, shade, rand } from './draw.js';

const X0 = -500, X1 = 1580, Y0 = -500, Y1 = 2500;

function wall(c, col, stripes = true, top = Y0, bot = FLOOR) {
  c.fillStyle = col; c.fillRect(X0, top, X1 - X0, bot - top);
  if (stripes) {
    c.fillStyle = shade(col, -0.045);
    for (let x = X0; x < X1; x += 56) c.fillRect(x, top, 22, bot - top);
  }
}
function woodFloor(c, col = '#c08a5a', y = FLOOR) {
  c.fillStyle = col; c.fillRect(X0, y, X1 - X0, Y1 - y);
  c.strokeStyle = shade(col, -0.12); c.lineWidth = 3;
  for (let r = 0, yy = y + 70; yy < Y1; yy += 74, r++) {
    line(c, X0, yy, X1, yy, 3, shade(col, -0.12));
    for (let x = X0 + (r % 2) * 120; x < X1; x += 240) line(c, x, yy - 74, x, yy, 3, shade(col, -0.12));
  }
  // skirting board
  box(c, X0 - 10, y - 18, X1 - X0 + 20, 26, '#f3ead9', 0, 4);
}
function plainFloor(c, col, y = FLOOR) {
  c.fillStyle = col; c.fillRect(X0, y, X1 - X0, Y1 - y);
  line(c, X0, y, X1, y, 5);
}
function sky(c, night, top = Y0, bot = FLOOR) {
  const g = c.createLinearGradient(0, top, 0, bot);
  if (night) { g.addColorStop(0, '#141a33'); g.addColorStop(1, '#2a3360'); }
  else { g.addColorStop(0, '#9ec9f0'); g.addColorStop(1, '#d7ecfb'); }
  c.fillStyle = g; c.fillRect(X0, top, X1 - X0, bot - top);
}
function stars(c, x, y, w, h, n = 14, seed = 3) {
  const r = rand(seed);
  for (let i = 0; i < n; i++) { c.beginPath(); c.arc(x + r() * w, y + r() * h, 2 + r() * 2.5, 0, 7); c.fillStyle = '#fff6c9'; c.fill(); }
}
export function windowFrame(c, x, y, w, h, night, opts = {}) {
  c.save(); rr(c, x, y, w, h, 6); c.clip();
  const g = c.createLinearGradient(0, y, 0, y + h);
  if (night) { g.addColorStop(0, '#111a3a'); g.addColorStop(1, '#25305e'); } else { g.addColorStop(0, '#8cc4f2'); g.addColorStop(1, '#cfe8fb'); }
  c.fillStyle = g; c.fillRect(x, y, w, h);
  if (night) { stars(c, x, y, w, h * 0.6, 8, x | 0); circle(c, x + w * 0.75, y + h * 0.22, 22, '#fff3b0', 0); }
  else circle(c, x + w * 0.72, y + h * 0.25, 34, '#ffd84d', 0);
  if (opts.view === 'city') {
    for (const [bx, bw, bh] of [[0.05, 0.3, 0.35], [0.4, 0.28, 0.5], [0.72, 0.3, 0.3]]) {
      box(c, x + w * bx, y + h * (1 - bh), w * bw, h * bh + 10, night ? '#3b4570' : '#b9c4d8', 2, 3);
      poly(c, [[x + w * bx - 6, y + h * (1 - bh)], [x + w * (bx + bw / 2), y + h * (1 - bh) - 30], [x + w * (bx + bw) + 6, y + h * (1 - bh)]], night ? '#2c3458' : '#7d8db0', 3);
    }
  }
  c.restore();
  rr(c, x, y, w, h, 6); fillStroke(c, null, 8);
  line(c, x + w / 2, y, x + w / 2, y + h, 7); line(c, x, y + h / 2, x + w, y + h / 2, 7);
  box(c, x - 16, y + h - 4, w + 32, 18, '#f3ead9', 4, 4);
}
function curtains(c, x, y, w, h, col = '#b5523b') {
  box(c, x - 40, y - 30, w + 80, 18, '#5b3a29', 6, 4);
  poly(c, [[x - 30, y - 14], [x + 34, y - 14], [x + 20, y + h * 0.5], [x + 34, y + h], [x - 30, y + h]], col, 5);
  poly(c, [[x + w + 30, y - 14], [x + w - 34, y - 14], [x + w - 20, y + h * 0.5], [x + w - 34, y + h], [x + w + 30, y + h]], col, 5);
}
function door(c, x, y = FLOOR - 470, w = 190, h = 470, col = '#9a5b34') {
  box(c, x - 12, y - 12, w + 24, h + 12, shade(col, -0.25), 4);
  box(c, x, y, w, h, col, 4);
  box(c, x + 22, y + 26, w - 44, h * 0.38, shade(col, 0.08), 6, 4);
  box(c, x + 22, y + h * 0.48, w - 44, h * 0.44, shade(col, 0.08), 6, 4);
  circle(c, x + w - 26, y + h * 0.5, 10, '#f2c94c', 4);
}
function bed(c, x, w = 380, col = '#3f7d6b', sheet = '#7fa7e0') {
  box(c, x - 18, FLOOR - 250, 30, 270, '#8a5232', 6);
  box(c, x, FLOOR - 120, w, 110, col, 10);
  box(c, x + 10, FLOOR - 140, w * 0.55, 80, sheet, 14);
  box(c, x + 14, FLOOR - 190, 130, 60, '#ffffff', 22);
  box(c, x + w - 12, FLOOR - 160, 24, 180, '#8a5232', 6);
}
function desk(c, x, w = 330, col = '#b97a4a') {
  box(c, x, FLOOR - 210, w, 28, col, 6);
  box(c, x + 12, FLOOR - 182, 20, 182, shade(col, -0.15), 4);
  box(c, x + w - 32, FLOOR - 182, 20, 182, shade(col, -0.15), 4);
  box(c, x + w * 0.35, FLOOR - 182, w * 0.45, 120, shade(col, -0.05), 6);
  line(c, x + w * 0.5, FLOOR - 120, x + w * 0.65, FLOOR - 120, 6);
}
function lamp(c, x, y, on) {
  box(c, x - 8, y - 60, 16, 60, '#caa24a', 3, 4);
  box(c, x - 30, y + 2, 60, 12, '#caa24a', 4, 4);
  poly(c, [[x - 34, y - 60], [x + 34, y - 60], [x + 20, y - 110], [x - 20, y - 110]], on ? '#fff3b0' : '#f3ead9');
}
function calendar(c, x, y, label = '2009', s = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  box(c, -60, -70, 120, 140, '#f6f6f2', 8);
  rr(c, -60, -70, 120, 34, 8); fillStroke(c, '#e03131');
  text(c, label, 0, 4, 34); for (const yy of [32, 46]) line(c, -40, yy, 40, yy, 3, '#9aa3b2');
  c.restore();
}
function poster(c, x, y, w, h, col = '#2b4c9a', icon = 'ball') {
  box(c, x, y, w, h, col, 4);
  c.fillStyle = '#2f8f4e'; c.fillRect(x + 3, y + h * 0.72, w - 6, h * 0.28 - 3);
  if (icon === 'ball') { circle(c, x + w / 2, y + h * 0.38, w * 0.22, '#f1f3f5', 4); circle(c, x + w / 2, y + h * 0.38, w * 0.07, INK, 0); }
  rr(c, x, y, w, h, 4); fillStroke(c, null, 5);
}
function shelf(c, x, y, w = 260) {
  box(c, x, y, w, 16, '#b97a4a', 3, 4);
  const cols = ['#f2c94c', '#8fc1ec', '#f08c3a', '#51cf66', '#e64980'];
  for (let i = 0; i < Math.floor(w / 56); i++) box(c, x + 10 + i * 56, y - 58, 40, 58, cols[i % cols.length], 8, 4);
}
function ceilingLamps(c, n = 3, y = 0, col = '#58606e') {
  for (let i = 0; i < n; i++) {
    const x = 1080 * (i + 0.5) / n;
    line(c, x, Y0, x, y + 60, 4);
    poly(c, [[x - 70, y + 110], [x + 70, y + 110], [x + 44, y + 60], [x - 44, y + 60]], col);
    box(c, x - 50, y + 108, 100, 12, '#fff3c4', 6, 3);
  }
}
function bunting(c, y, cols = ['#e03131', '#ffd43b', '#4dabf7', '#51cf66'], x0 = X0, x1 = X1) {
  c.beginPath(); c.moveTo(x0, y); for (let x = x0; x <= x1; x += 40) c.lineTo(x, y + Math.sin((x - x0) / 260 * Math.PI) * 18);
  c.lineWidth = 4; c.strokeStyle = INK; c.stroke();
  let i = 0;
  for (let x = x0 + 20; x < x1; x += 90, i++) {
    const yy = y + Math.sin((x - x0) / 260 * Math.PI) * 18;
    poly(c, [[x - 26, yy], [x + 26, yy], [x, yy + 50]], cols[i % cols.length], 4);
  }
}
function fairyLights(c, y) {
  c.beginPath(); for (let x = X0; x <= X1; x += 20) c.lineTo(x, y + Math.sin(x / 300 * Math.PI) * 26); c.lineWidth = 3; c.strokeStyle = '#3a2e2a'; c.stroke();
  for (let x = X0 + 15; x < X1; x += 60) { const yy = y + Math.sin(x / 300 * Math.PI) * 26 + 10; c.save(); c.shadowColor = '#ffe066'; c.shadowBlur = 18; circle(c, x, yy, 7, '#ffe8a3', 0); c.restore(); }
}
function building(c, x, w, h, col, roof, winCol, night, seed) {
  const top = FLOOR - 60 - h;
  box(c, x, top, w, h + 60, col, 2, 5);
  poly(c, [[x - 12, top], [x + w / 2, top - 70], [x + w + 12, top]], roof, 5);
  const r = rand(seed);
  const cols = Math.max(2, Math.floor(w / 90)), rows = Math.max(2, Math.floor((h - 40) / 130));
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const wx = x + (i + 0.5) * w / cols - 26, wy = top + 40 + j * 130;
    const lit = night ? r() < 0.55 : r() < 0.12;
    box(c, wx, wy, 52, 78, lit ? '#ffe08a' : winCol, 3, 4);
    line(c, wx + 26, wy, wx + 26, wy + 78, 3);
  }
}
function street(c, o, night) {
  sky(c, night, Y0, FLOOR);
  if (night) stars(c, X0, Y0 + 300, X1 - X0, 600, 30, 9);
  const pal = [['#e9dcc4', '#5d6f95'], ['#d9c7a8', '#4e5f86'], ['#efe3cf', '#6a7aa0'], ['#cdbb9a', '#53648c']];
  let x = X0, i = 0;
  const widths = [300, 260, 340, 280, 300, 260, 320];
  while (x < X1) {
    const w = widths[i % widths.length], h = 620 + ((i * 137) % 260);
    const [col, roof] = pal[i % pal.length];
    building(c, x, w, h, night ? shade(col, -0.5) : col, night ? shade(roof, -0.4) : roof, night ? '#2e3b66' : '#4f7fd0', night, i * 7 + 1);
    x += w + 6; i++;
  }
  if (o.shops) {
    const sh = o.shops;
    sh.forEach((s, k) => {
      const sx = 40 + k * 520, w = 480;
      box(c, sx, FLOOR - 250, w, 250, s.color || '#2f6b4f', 2);
      box(c, sx + 20, FLOOR - 160, w - 40, 160, night ? '#e9cf7a' : '#cfe4f2', 2, 4);
      box(c, sx - 10, FLOOR - 300, w + 20, 60, s.sign || '#21523b', 3);
      fitText(c, s.name, sx + w / 2, FLOOR - 270, 42, w - 40, s.signText || '#ffd43b');
    });
  }
  // sidewalk + road
  c.fillStyle = night ? '#6b6f7c' : '#d4d6dc'; c.fillRect(X0, FLOOR, X1 - X0, 260);
  for (let xx = X0; xx < X1; xx += 220) line(c, xx, FLOOR, xx - 60, FLOOR + 260, 3, shade(night ? '#6b6f7c' : '#d4d6dc', -0.12));
  line(c, X0, FLOOR, X1, FLOOR, 5);
  c.fillStyle = night ? '#33363f' : '#4a4e58'; c.fillRect(X0, FLOOR + 260, X1 - X0, Y1);
  box(c, X0, FLOOR + 252, X1 - X0, 16, '#9aa0aa', 0, 4);
  for (let xx = X0; xx < X1; xx += 210) box(c, xx, FLOOR + 420, 110, 14, '#f1f3f5', 3, 0);
  if (o.lamps !== false) for (const lx of o.lampsX || [960]) {
    line(c, lx, FLOOR + 20, lx, FLOOR - 640, 12); circle(c, lx, FLOOR - 650, 22, night ? '#fff3b0' : '#5b616e');
  }
  if (o.busStop) {
    const bx = o.busStop.x ?? 380;
    box(c, bx, FLOOR - 400, 440, 22, '#2f9e44', 4);
    line(c, bx + 20, FLOOR - 380, bx + 20, FLOOR + 10, 10); line(c, bx + 420, FLOOR - 380, bx + 420, FLOOR + 10, 10);
    box(c, bx + 60, FLOOR - 120, 320, 22, '#2f9e44', 4);
    line(c, bx - 40, FLOOR + 10, bx - 40, FLOOR - 520, 9); circle(c, bx - 40, FLOOR - 560, 46, '#2f9e44'); text(c, 'BUS', bx - 40, FLOOR - 558, 30, '#fff');
  }
  if (o.kiosk) {
    const kx = o.kiosk.x ?? 160;
    box(c, kx, FLOOR - 700, 230, 720, '#2f6b4f', 26);
    poly(c, [[kx - 30, FLOOR - 690], [kx + 115, FLOOR - 760], [kx + 260, FLOOR - 690]], '#2f6b4f');
    circle(c, kx + 115, FLOOR - 780, 18, '#2f6b4f');
    box(c, kx + 30, FLOOR - 620, 170, 560, '#f3ead9', 4, 4);
    box(c, kx + 40, FLOOR - 600, 150, 120, '#e03131', 2, 0); text(c, o.kiosk.label || 'CINÉ', kx + 115, FLOOR - 540, 40, '#fff');
    box(c, kx + 40, FLOOR - 460, 150, 380, '#3d7fd9', 2, 0);
  }
}
function crowd(c, n, y, seed, dark) {
  const r = rand(seed), cols = ['#3f5d8a', '#6a4c93', '#2b8a3e', '#c2255c', '#5c7cfa', '#495057'];
  for (let i = 0; i < n; i++) {
    const x = X0 + 300 + r() * (X1 - X0 - 600), col = cols[i % cols.length], s = 0.8 + r() * 0.2;
    c.save(); c.translate(x, y); c.scale(s, s); c.globalAlpha = dark ? 0.55 : 0.75;
    rr(c, -60, -360, 120, 360, 40); fillStroke(c, shade(col, -0.35), 4);
    circle(c, 0, -420, 54, shade('#f3c9a6', -0.35), 4);
    c.restore();
  }
}

export const SETS = {
  bedroom(c, o, n) {
    wall(c, n ? '#8d8a90' : (o.wall || '#f1e6cf'));
    woodFloor(c, n ? '#7d5f45' : '#c99263');
    door(c, -60);
    windowFrame(c, 410, 520, 300, 400, n, { view: 'city' }); curtains(c, 410, 520, 300, 400, o.curtains || '#b5523b');
    bed(c, 130, 380, o.bedColor || '#3f7d6b');
    desk(c, 640, 360);
    lamp(c, 900, FLOOR - 212, n);
    if (o.calendar !== false) calendar(c, 830, 610, o.calendar || '2009');
    if (o.poster !== false) poster(c, 930, 540, 120, 170);
    if (o.computer) SETS._computer(c, 700, FLOOR - 212, o.computer, n);
  },
  _computer(c, x, y, screen, n) {
    box(c, x, y - 150, 190, 150, '#d9d4c7', 8);
    box(c, x + 16, y - 136, 158, 112, n ? '#2b6ad6' : '#3d7fd9', 4, 4);
    if (screen && screen !== true) fitText(c, String(screen), x + 95, y - 80, 34, 140, '#fff');
    box(c, x + 70, y - 2, 50, 10, '#b9b3a4', 2, 3);
  },
  kitchen(c, o, n) {
    wall(c, n ? '#565a6e' : (o.wall || '#f4e9d2'), false);
    // tiles
    c.fillStyle = n ? '#666a7a' : '#f7f1e3'; c.fillRect(X0, FLOOR - 430, X1 - X0, 430);
    for (let x = X0; x < X1; x += 90) line(c, x, FLOOR - 430, x, FLOOR, 2, shade(n ? '#666a7a' : '#f7f1e3', -0.1));
    for (let y = FLOOR - 430; y < FLOOR; y += 90) line(c, X0, y, X1, y, 2, shade(n ? '#666a7a' : '#f7f1e3', -0.1));
    box(c, X0, FLOOR - 440, X1 - X0, 14, '#e8a85a', 0, 3);
    plainFloor(c, n ? '#6d5743' : '#c99263');
    windowFrame(c, 110, 360, 330, 330, n); poly(c, [[110, 360], [80, 360], [70, 700], [110, 700]], '#e8768c', 4);
    shelf(c, 640, 560, 300);
    if (o.table) { box(c, 260, FLOOR - 190, 560, 26, '#b97a4a', 6); box(c, 290, FLOOR - 164, 22, 170, '#8a5232', 4); box(c, 770, FLOOR - 164, 22, 170, '#8a5232', 4); }
  },
  living(c, o, n) {
    wall(c, n ? '#5c6170' : (o.wall || '#dfe8d5'));
    woodFloor(c, n ? '#7a5a40' : '#c08a5a');
    // couch
    box(c, 220, FLOOR - 270, 640, 160, n ? '#5f3a33' : (o.couch || '#b4533f'), 30);
    box(c, 200, FLOOR - 140, 680, 120, shade(n ? '#5f3a33' : (o.couch || '#b4533f'), -0.1), 24);
    box(c, 180, FLOOR - 200, 70, 190, n ? '#5f3a33' : (o.couch || '#b4533f'), 26); box(c, 830, FLOOR - 200, 70, 190, n ? '#5f3a33' : (o.couch || '#b4533f'), 26);
    // picture
    box(c, 470, 560, 150, 120, '#fff8e6', 4); poly(c, [[490, 660], [530, 610], [565, 645], [585, 625], [605, 660]], '#69db7c', 3); circle(c, 585, 595, 12, '#ffd43b', 3);
    if (o.tv !== false) SETS._tv(c, o.tvX ?? -40, o.tv || 'football', n);
    if (o.flag) { box(c, 820, 480, 190, 120, '#c92a2a', 3); c.fillStyle = '#ffd43b'; c.fillRect(823, 520, 184, 40); fitText(c, o.flag, 915, 540, 30, 170, '#c92a2a'); rr(c, 820, 480, 190, 120, 3); fillStroke(c, null, 5); }
  },
  _tv(c, x, screen, n) {
    box(c, x + 40, FLOOR - 200, 330, 200, '#6b4226', 6);
    box(c, x, FLOOR - 470, 400, 280, '#2b2f3a', 14);
    box(c, x + 18, FLOOR - 452, 364, 244, '#2f9e44', 6, 4);
    if (screen === 'football') { line(c, x + 200, FLOOR - 452, x + 200, FLOOR - 208, 4, '#e9f7ec'); c.beginPath(); c.arc(x + 200, FLOOR - 330, 40, 0, 7); c.strokeStyle = '#e9f7ec'; c.lineWidth = 4; c.stroke(); }
    else { box(c, x + 18, FLOOR - 452, 364, 244, '#1c3f8f', 6, 4); fitText(c, String(screen), x + 200, FLOOR - 330, 48, 320, '#fff'); }
    line(c, x + 120, FLOOR - 470, x + 80, FLOOR - 540, 4); line(c, x + 280, FLOOR - 470, x + 320, FLOOR - 540, 4);
  },
  classroom(c, o, n) {
    wall(c, n ? '#5b5d66' : '#ece4d4', false);
    plainFloor(c, n ? '#5d4c3e' : '#a7825f');
    ceilingLamps(c, 3, 40);
    box(c, 150, 520, 640, 420, '#8a5232', 10);
    box(c, 170, 540, 600, 380, '#2f5d46', 4, 4);
    const lines = o.board || ['x² + 5x = ?'];
    lines.forEach((s, i) => fitText(c, s, 470, 640 + i * 90, i ? 44 : 64, 540, i ? '#d0dcd3' : '#f8f9fa'));
    SETS._clock(c, 930, 640, 80, o.clock || [10, 10]);
    // teacher desk
    if (o.desk) { box(c, 330, FLOOR - 230, 420, 36, '#c08552', 6); box(c, 350, FLOOR - 196, 380, 196, '#b5774a', 4); }
  },
  _clock(c, x, y, r, [h, m]) {
    circle(c, x, y, r, '#ffffff', 6);
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; line(c, x + Math.sin(a) * r * 0.8, y - Math.cos(a) * r * 0.8, x + Math.sin(a) * r * 0.92, y - Math.cos(a) * r * 0.92, 4); }
    const am = m / 60 * Math.PI * 2, ah = ((h % 12) + m / 60) / 12 * Math.PI * 2;
    line(c, x, y, x + Math.sin(ah) * r * 0.5, y - Math.cos(ah) * r * 0.5, 7);
    line(c, x, y, x + Math.sin(am) * r * 0.75, y - Math.cos(am) * r * 0.75, 5);
    circle(c, x, y, 6, INK, 0);
  },
  street(c, o, n) { street(c, o, n); },
  shops(c, o, n) { street(c, Object.assign({ shops: [{ name: 'TABAC · PRESSE', color: '#2f6b4f' }, { name: 'BOULANGERIE', color: '#c2702b', sign: '#e8590c', signText: '#fff' }] }, o), n); },
  party(c, o, n) {
    wall(c, o.wall || '#6d4a55', false);
    const g = c.createRadialGradient(540, 700, 100, 540, 700, 1100); g.addColorStop(0, 'rgba(255,220,180,0.25)'); g.addColorStop(1, 'rgba(0,0,0,0.25)'); c.fillStyle = g; c.fillRect(X0, Y0, X1 - X0, FLOOR - Y0);
    for (let x = -300; x < 1500; x += 260) { c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(x, 300, 120, FLOOR - 300); }
    fairyLights(c, 260);
    if (o.banner) { bunting(c, 520, ['#ffffff', '#ffd43b'], 120, 960); text(c, o.banner, 540, 460, 54, '#fff3d6'); }
    crowd(c, o.crowd ?? 10, FLOOR + 30, 4, true);
    plainFloor(c, '#4a3438');
  },
  board(c, o, n) {
    c.fillStyle = '#c9d2df'; c.fillRect(X0, Y0, X1 - X0, Y1 - Y0);
    box(c, -60, 330, 1200, 1300, '#8a5a32', 10, 6);
    box(c, -36, 354, 1152, 1252, '#c8955f', 4, 4);
    const r = rand(5); c.fillStyle = 'rgba(90,50,20,0.18)';
    for (let i = 0; i < 90; i++) { c.beginPath(); c.arc(-36 + r() * 1152, 354 + r() * 1252, 2 + r() * 3, 0, 7); c.fill(); }
    if (o.title) text(c, o.title, 540, 460, 74, INK);
  },
  void(c, o, n) {
    const g = c.createLinearGradient(0, Y0, 0, Y1); g.addColorStop(0, o.top || '#141a33'); g.addColorStop(1, o.bottom || '#1c2446');
    c.fillStyle = g; c.fillRect(X0, Y0, X1 - X0, Y1 - Y0);
    stars(c, X0, Y0, X1 - X0, FLOOR - Y0, 60, 2);
    const f = c.createRadialGradient(540, FLOOR + 40, 40, 540, FLOOR + 40, 700); f.addColorStop(0, 'rgba(120,150,255,0.28)'); f.addColorStop(1, 'rgba(120,150,255,0)');
    c.fillStyle = f; c.fillRect(X0, FLOOR - 400, X1 - X0, 900);
    c.fillStyle = 'rgba(10,14,30,0.55)'; c.fillRect(X0, FLOOR + 40, X1 - X0, Y1);
  },
  office(c, o, n) {
    wall(c, n ? '#232a45' : '#e7edf3', false);
    plainFloor(c, n ? '#2b3150' : '#9aa5b4');
    windowFrame(c, 120, 380, 360, 420, n, { view: 'city' });
    box(c, 600, 420, 400, 300, n ? '#1b2036' : '#20283b', 10);
    if (o.chart !== false) { c.beginPath(); c.moveTo(630, 680); c.bezierCurveTo(760, 660, 820, 560, 970, 450); c.lineWidth = 8; c.strokeStyle = '#51cf66'; c.stroke(); }
    if (o.screenText) fitText(c, o.screenText, 800, 470, 36, 340, '#fff');
    if (o.desk !== false) { box(c, 150, FLOOR - 220, 780, 30, n ? '#2f3a5e' : '#495a7a', 6); box(c, 180, FLOOR - 190, 24, 190, '#3b4660', 4); box(c, 870, FLOOR - 190, 24, 190, '#3b4660', 4); }
  },
  nursery(c, o, n) { // kindergarten / playroom
    wall(c, n ? '#4b5a70' : (o.wall || '#cfe7f7'), false);
    plainFloor(c, n ? '#3e6b3e' : (o.floor || '#7ccf6a'));
    bunting(c, 200);
    box(c, -10, 520, 100, 70, '#fff', 3); circle(c, 40, 555, 18, '#e03131', 0);
    const blocks = [['#e03131', 760], ['#4dabf7', 830], ['#ffd43b', 795]];
    box(c, 740, FLOOR + 40, 70, 70, '#e03131', 6); box(c, 810, FLOOR + 40, 70, 70, '#4dabf7', 6); box(c, 775, FLOOR - 30, 70, 70, '#ffd43b', 6);
    box(c, 120, FLOOR + 60, 90, 44, '#e03131', 14); circle(c, 140, FLOOR + 108, 12, INK, 0); circle(c, 190, FLOOR + 108, 12, INK, 0);
  },
  birthday(c, o, n) {
    wall(c, o.wall || '#f8d7e3', false);
    plainFloor(c, '#c99263');
    bunting(c, 160, ['#4dabf7', '#ffd43b', '#e03131', '#51cf66']);
    text(c, o.banner || 'JOYEUX ANNIV', 540, 520, 60, '#e64980');
    for (const [x, y, col] of [[120, 640, '#4dabf7'], [960, 600, '#51cf66'], [1010, 700, '#e03131']]) { line(c, x, y + 60, x + 10, y + 300, 3); ellipse(c, x, y, 46, 58, col); }
    box(c, 40, FLOOR - 210, 380, 26, '#ffffff', 6); line(c, 70, FLOOR - 184, 70, FLOOR, 8); line(c, 390, FLOOR - 184, 390, FLOOR, 8);
    box(c, 120, FLOOR - 320, 200, 110, '#ffc9de', 14); box(c, 120, FLOOR - 270, 200, 18, '#e64980', 0, 0);
    for (const x of [170, 220, 270]) { line(c, x, FLOOR - 320, x, FLOOR - 360, 6, '#4dabf7'); ellipse(c, x, FLOOR - 372, 7, 11, '#ffd43b', 3); }
  },
  dining(c, o, n) {
    wall(c, n ? '#5d5a66' : '#efe2c8', false);
    ceilingLamps(c, 1, 80, '#e8590c');
    plainFloor(c, n ? '#6b5240' : '#b7865a');
    // table drawn in front by prop 'table_front'
  },
  market(c, o, n) { // vide-grenier / brocante square
    street(c, { lamps: false }, n);
    for (const x of [-80, 260, 600, 940]) { line(c, x + 60, FLOOR + 10, x + 60, FLOOR - 230, 16, '#7a4a2f'); circle(c, x + 60, FLOOR - 330, 130, '#5aa24d'); }
    for (let i = 0; i < 4; i++) {
      const x = -60 + i * 300;
      poly(c, [[x, FLOOR - 160], [x + 260, FLOOR - 160], [x + 240, FLOOR - 210], [x + 20, FLOOR - 210]], i % 2 ? '#e03131' : '#f8f9fa');
      box(c, x + 10, FLOOR - 60, 240, 26, '#b97a4a', 4);
    }
    if (o.banner) { box(c, 150, FLOOR - 290, 780, 64, '#ffd43b', 6); text(c, o.banner, 540, FLOOR - 258, 40); }
  },
  hospital(c, o, n) {
    wall(c, n ? '#4f5f66' : '#e3f1f1', false);
    plainFloor(c, n ? '#5d6b70' : '#b9c9cc');
    windowFrame(c, 640, 420, 320, 380, n);
    box(c, 60, FLOOR - 200, 520, 120, '#ffffff', 16); box(c, 60, FLOOR - 260, 40, 260, '#adb5bd', 6); box(c, 540, FLOOR - 230, 40, 230, '#adb5bd', 6);
    box(c, 80, FLOOR - 240, 140, 60, '#ffffff', 20);
  },
  park(c, o, n) {
    sky(c, n, Y0, FLOOR - 100);
    if (n) stars(c, X0, Y0 + 300, X1 - X0, 500, 30, 4);
    c.fillStyle = n ? '#2e5a3a' : '#79c267'; c.fillRect(X0, FLOOR - 100, X1 - X0, Y1);
    line(c, X0, FLOOR - 100, X1, FLOOR - 100, 5);
    for (const x of [60, 980]) { line(c, x, FLOOR, x, FLOOR - 360, 22, '#7a4a2f'); circle(c, x, FLOOR - 470, 150, n ? '#2f6b3a' : '#4f9d45'); }
    box(c, 330, FLOOR - 70, 420, 24, '#b97a4a', 6); line(c, 360, FLOOR - 46, 360, FLOOR + 30, 10); line(c, 720, FLOOR - 46, 720, FLOOR + 30, 10);
  },
};

export function drawSet(c, name, opts, night) {
  const fn = SETS[name] || SETS.void;
  fn(c, opts || {}, !!night);
}
