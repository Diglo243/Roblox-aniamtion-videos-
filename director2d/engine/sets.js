// Backgrounds ("sets"). World space: floor line at y = 0, wall above (negative y), floor below.
// Each set covers x in [-1100, 1100], y in [-1800, 1300] so the camera can move freely.
'use strict';
const X0 = -1100, X1 = 1100, YT = -1800, YB = 1300;

function wallpaper(c, col, pat, patCol) {
  c.fillStyle = col; c.fillRect(X0, YT, X1 - X0, -YT);
  c.fillStyle = patCol || shade(col, -0.05);
  if (pat === 'stripes') for (let x = X0; x < X1; x += 90) c.fillRect(x, YT, 34, -YT);
  if (pat === 'dots') for (let y = YT + 40; y < 0; y += 110) for (let x = X0 + ((y / 110) % 2 ? 55 : 0); x < X1; x += 110) { c.beginPath(); c.arc(x, y, 9, 0, 7); c.fill(); }
  if (pat === 'diamonds') for (let y = YT + 40; y < 0; y += 120) for (let x = X0 + ((Math.round(y / 120)) % 2 ? 60 : 0); x < X1; x += 120) { c.beginPath(); c.moveTo(x, y - 14); c.lineTo(x + 10, y); c.lineTo(x, y + 14); c.lineTo(x - 10, y); c.fill(); }
}
function woodFloor(c, col = '#dba56c') {
  c.fillStyle = col; c.fillRect(X0, 0, X1 - X0, YB);
  c.strokeStyle = shade(col, -0.14); c.lineWidth = 4;
  for (let y = 60; y < YB; y += 80) { c.beginPath(); c.moveTo(X0, y); c.lineTo(X1, y); c.stroke(); for (let x = X0 + (y / 80 % 2) * 120; x < X1; x += 240) { c.beginPath(); c.moveTo(x, y - 80); c.lineTo(x, y); c.stroke(); } }
}
function tileFloor(c, a = '#dfe7ee', b = '#cfd9e3') {
  for (let y = 0; y < YB; y += 120) for (let x = X0; x < X1; x += 120) { c.fillStyle = ((x + y) / 120) % 2 ? a : b; c.fillRect(x, y, 120, 120); }
}
function baseboard(c, col = '#ffffff') { c.fillStyle = col; c.fillRect(X0, -34, X1 - X0, 34); line(c, [[X0, -34], [X1, -34]], 5); line(c, [[X0, 0], [X1, 0]], 5); }
function windowFrame(c, x, y, w, h, night, opts = {}) {
  rect(c, x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 14, opts.frame || '#ffffff', 6);
  c.save(); c.beginPath(); rrPath(c, x - w / 2, y - h / 2, w, h, 6); c.clip();
  if (night) {
    c.fillStyle = vgrad(c, y - h / 2, y + h / 2, '#1d2a5e', '#3a3f86'); c.fillRect(x - w / 2, y - h / 2, w, h);
    for (let i = 0; i < 14; i++) { const sx = x - w / 2 + w * hash(i * 3.3), sy = y - h / 2 + h * hash(i * 5.1) * 0.8; c.fillStyle = '#fff6c8'; c.beginPath(); c.arc(sx, sy, 3 + 2 * hash(i), 0, 7); c.fill(); }
    if (opts.moon !== false) { ell(c, x + w * 0.2, y - h * 0.22, 46, 46, '#fff3b0', 0); c.fillStyle = '#25306a'; c.beginPath(); c.arc(x + w * 0.2 + 24, y - h * 0.22 - 14, 42, 0, 7); c.fill(); }
    if (opts.city) { c.fillStyle = '#2a2f66'; for (let i = 0; i < 6; i++) c.fillRect(x - w / 2 + i * w / 6, y + h / 2 - 80 - 90 * hash(i + 2), w / 6 - 8, 400); c.fillStyle = '#ffd86b'; for (let i = 0; i < 12; i++) c.fillRect(x - w / 2 + 20 + (i % 6) * w / 6, y + h / 2 - 40 - 40 * Math.floor(i / 6), 14, 18); }
  } else {
    c.fillStyle = vgrad(c, y - h / 2, y + h / 2, '#8fd6ff', '#d4f1ff'); c.fillRect(x - w / 2, y - h / 2, w, h);
    ell(c, x - w * 0.15, y - h * 0.15, 70, 34, '#ffffff', 0); ell(c, x + w * 0.05, y - h * 0.2, 50, 26, '#ffffff', 0);
    c.fillStyle = '#7fd08a'; c.beginPath(); c.ellipse(x, y + h / 2 + 30, w * 0.8, 110, 0, 0, 7); c.fill();
  }
  c.restore();
  line(c, [[x, y - h / 2], [x, y + h / 2]], 10, opts.frame || '#ffffff'); line(c, [[x - w / 2, y], [x + w / 2, y]], 10, opts.frame || '#ffffff');
  rect(c, x - w / 2, y - h / 2, w, h, 6, null, 6);
  rect(c, x - w / 2 - 34, y + h / 2 + 10, w + 68, 26, 8, opts.frame || '#ffffff', 5);
  if (opts.curtains) for (const s of [-1, 1]) { blob(c, [[x + s * (w / 2 + 10), y - h / 2 - 50], [x + s * (w / 2 - 70), y - h / 2 - 40], [x + s * (w / 2 - 40), y], [x + s * (w / 2 - 80), y + h / 2 + 40], [x + s * (w / 2 + 40), y + h / 2 + 50], [x + s * (w / 2 + 50), y - h / 2 - 40]], opts.curtains, 6); }
}
function frame(c, x, y, w, h, inner, col = '#e0a85e') { rect(c, x - w / 2, y - h / 2, w, h, 8, col, 6); rect(c, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 4, inner || '#bfe6ff', 4);
  c.save(); c.beginPath(); rrPath(c, x - w / 2 + 16, y - h / 2 + 16, w - 32, h - 32, 4); c.clip(); c.fillStyle = '#86cf8f'; c.beginPath(); c.ellipse(x, y + h / 2, w * 0.6, h * 0.35, 0, 0, 7); c.fill(); ell(c, x + w * 0.15, y - h * 0.12, w * 0.1, w * 0.1, '#ffd23f', 0); c.restore(); }
function clock(c, x, y, r, t) { ell(c, x, y, r, r, '#ffffff', 7); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(c, [[x + Math.cos(a) * r * 0.78, y + Math.sin(a) * r * 0.78], [x + Math.cos(a) * r * 0.88, y + Math.sin(a) * r * 0.88]], 4); }
  const a1 = -Math.PI / 2 + t * 0.02, a2 = -Math.PI / 2 + t * 0.5; line(c, [[x, y], [x + Math.cos(a1) * r * 0.45, y + Math.sin(a1) * r * 0.45]], 7); line(c, [[x, y], [x + Math.cos(a2) * r * 0.7, y + Math.sin(a2) * r * 0.7]], 5, '#e04848'); }
function shelf(c, x, y, w) { rect(c, x - w / 2, y, w, 22, 6, '#c98d57', 5); const cols = ['#ff7a7a', '#7ab8ff', '#ffd23f', '#7ee06a', '#b28cff', '#ff9e5e']; let xx = x - w / 2 + 20; let i = 0; while (xx < x + w / 2 - 50) { const bw = 30 + 14 * hash(i + x), bh = 80 + 40 * hash(i * 2 + x); rect(c, xx, y - bh, bw, bh, 5, cols[i % 6], 4); xx += bw + 4; i++; } }

const SETS = {
  hospital(c, o, t) {
    wallpaper(c, '#cdeee2', 'stripes', '#c2e8da');
    c.fillStyle = '#bfe3d5'; c.fillRect(X0, -330, X1 - X0, 296); line(c, [[X0, -330], [X1, -330]], 5);
    tileFloor(c, '#e3ecf2', '#d3dee8'); baseboard(c, '#a9cfc2');
    windowFrame(c, 280, -780, 360, 380, o.night, { curtains: '#f7d6e0' });
    // door + sign
    rect(c, -880, -720, 300, 720, 12, '#f3f6fa', 6); ell(c, -620, -360, 14, 14, '#c0c8d6', 4); rect(c, -840, -660, 220, 260, 10, '#dce8f6', 4);
    rect(c, -560, -960, 420, 110, 20, '#ff9ec4', 6); text(c, 'MATERNITÉ', -350, -905, 62, '#ffffff', { weight: 900, outline: 8 });
    // calendar on the wall
    c.save(); c.translate(-240, -480); drawCalendar(c, { w: 210, month: 'FÉVRIER', day: o.calDay || 29, mark: o.calMark, markAt: o.calMarkAt }, t); c.restore();
    clock(c, 720, -900, 70, t);
    // IV pole
    line(c, [[760, 0], [760, -640]], 9, '#9aa7b8'); line(c, [[700, -640], [820, -640]], 9, '#9aa7b8'); rect(c, 690, -630, 60, 100, 18, '#d8f1ff', 5);
    c.save(); c.translate(-700, 0); drawFurniture(c, 'plant', {}, t); c.restore();
  },
  living(c, o, t) {
    wallpaper(c, o.wall || '#f7e4c6', 'diamonds', shade(o.wall || '#f7e4c6', -0.06));
    woodFloor(c, '#d9a066'); baseboard(c, '#fff4e2');
    windowFrame(c, -420, -760, 340, 400, o.night, { curtains: '#ff9e7a', city: o.night });
    frame(c, 140, -900, 200, 160); frame(c, 380, -760, 150, 190, '#ffd8e8', '#b97f4c');
    shelf(c, 300, -470, 420);
    clock(c, -60, -950, 60, t);
    c.save(); c.translate(-830, 0); drawFurniture(c, 'plant', {}, t); c.restore();
    if (o.cal) { c.save(); c.translate(o.calX || 690, -560); drawCalendar(c, { w: 200, month: 'FÉVRIER', day: o.cal, mark: o.calMark, markAt: o.calMarkAt }, t); c.restore(); }
    if (o.party) {
      drawGarland(c, -1000, 0, -1120, 70, t); drawGarland(c, 0, 1000, -1120, 70, t);
      drawGarland(c, -800, 800, -1020, 50, t);
      drawBalloon(c, -760, -900, '#ff5d8f', t, 1); drawBalloon(c, -660, -980, '#ffd23f', t, 2); drawBalloon(c, 760, -930, '#5ec8ff', t, 3); drawBalloon(c, 660, -1000, '#7b3fe4', t, 4);
      if (o.banner) { rect(c, -330, -1000, 660, 120, 24, '#ffffff', 6); text(c, o.banner, 0, -940, 64, '#ff5d8f', { weight: 900 }); }
    }
  },
  playground(c, o, t) {
    c.fillStyle = vgrad(c, YT, -700, '#9fdcff', '#d6f2ff'); c.fillRect(X0, YT, X1 - X0, 1200);
    // school building
    rect(c, -1050, -1150, 2100, 1150, 0, '#f1d9b5', 6);
    c.fillStyle = '#e4c79d'; c.fillRect(-1050, -1150, 2100, 60);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 7; i++) { const x = -900 + i * 300, y = -1000 + r * 320; if (r === 1 && i === 3) continue; windowFrame(c, x, y, 170, 190, false, { frame: '#e9f4ff' }); }
    rect(c, -120, -420, 240, 420, 12, '#5aa37a', 6); rect(c, -100, -390, 90, 140, 6, '#bfe6d0', 4); rect(c, 10, -390, 90, 140, 6, '#bfe6d0', 4);
    rect(c, -170, -500, 340, 70, 14, '#3e6fb5', 6); text(c, o.sign || 'ÉCOLE', 0, -465, 46, '#ffffff', { weight: 900 });
    // ground
    c.fillStyle = '#b4b0aa'; c.fillRect(X0, 0, X1 - X0, YB); line(c, [[X0, 0], [X1, 0]], 6);
    c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 6;
    for (let i = 0; i < 5; i++) { c.strokeRect(-640, 220 + i * 110, 120, 110); }
    c.beginPath(); c.arc(560, 420, 60, 0, 7); c.strokeStyle = '#ffe27a'; c.stroke(); for (let i = 0; i < 10; i++) { const a = i / 10 * 7; line(c, [[560 + Math.cos(a) * 80, 420 + Math.sin(a) * 80], [560 + Math.cos(a) * 110, 420 + Math.sin(a) * 110]], 6, '#ffe27a'); }
    // trees
    for (const tx of [-700, 720]) { rect(c, tx - 30, -560, 60, 560, 20, '#a77a52', 6); blob(c, [[tx - 220, -560], [tx - 160, -800], [tx, -880], [tx + 170, -790], [tx + 220, -560], [tx, -470]], o.autumn ? '#f2b04a' : '#6cc27a'); }
    for (let i = 0; i < 18; i++) { c.save(); c.translate(-900 + 1800 * hash(i * 2.2), 60 + 600 * hash(i * 4.1)); c.rotate(hash(i) * 6); ell(c, 0, 0, 12, 7, ['#e98a3a', '#d9662f', '#f2b04a'][i % 3], 0); c.restore(); }
  },
  bedroom(c, o, t) {
    wallpaper(c, o.wall || '#ddd3f3', 'dots', shade(o.wall || '#ddd3f3', -0.06));
    woodFloor(c, '#c99567'); baseboard(c, '#f3eefe');
    windowFrame(c, 80, -800, 320, 340, o.night !== false, { curtains: o.curtain || '#ffd166', city: true });
    // posters
    rect(c, -720, -1000, 230, 300, 8, o.poster1 || '#ff7a7a', 6); text(c, '★', -605, -850, 120, '#ffd23f', { outline: 8 });
    rect(c, 430, -1010, 220, 280, 8, o.poster2 || '#5ec8ff', 6); ell(c, 540, -870, 60, 60, '#ffffff', 5);
    // string lights
    c.beginPath(); c.moveTo(-1000, -1150); c.quadraticCurveTo(0, -1000, 1000, -1150); c.lineWidth = 4; c.strokeStyle = OL; c.stroke();
    for (let i = 0; i < 16; i++) { const u = i / 15; const x = lerp(-1000, 1000, u); const y = (1 - u) * (1 - u) * -1150 + 2 * u * (1 - u) * -1000 + u * u * -1150; ell(c, x, y + 18, 11, 15, ['#ffd23f', '#ff8fb8', '#7fd0ff'][i % 3], 4); }
    // bed right
    if (!o.noBed) { rect(c, 420, -380, 640, 120, 30, '#ffffff', 6); rect(c, 380, -300, 700, 300, 30, o.duvet || '#8e6bd8', 6); rect(c, 380, -420, 40, 420, 14, '#b77d4e', 6); }
    c.save(); c.translate(-560, 0); drawFurniture(c, 'desk', { w: 420 }, t); c.restore();
    rect(c, -720, -360, 30, 130, 6, '#7a6a5a', 4); poly(c, [[-760, -380], [-650, -380], [-680, -440], [-730, -440]], '#ffd23f', 5);
  },
  office(c, o, t) {
    if (o.flag) { // national flag as the wall: same screen-space banner as the 'flag' set, then the office floor
      SETS.flag(c, { country: o.flag, floor: false, dim: o.night ? 'rgba(20,15,60,0.32)' : 'rgba(255,255,255,0.12)' }, t);
      woodFloor(c, '#c9a27a'); baseboard(c, '#ffffff');
      c.save(); c.translate(800, 0); drawFurniture(c, 'plant', {}, t); c.restore();
      return;
    }
    wallpaper(c, o.wall || '#d6ecf7', 'stripes', shade(o.wall || '#d6ecf7', -0.04));
    woodFloor(c, '#c9a27a'); baseboard(c, '#ffffff');
    windowFrame(c, 520, -800, 300, 360, o.night, { curtains: '#a8d8b9' });
    if (o.flag) { rect(c, -800, -1010, 330, 230, 8, '#ffffff', 6); drawWavingFlag(c, o.flag, -785, -995, 300, 200, t, 5, 20); }
    else for (const [x, y] of [[-760, -900], [-560, -900]]) { rect(c, x - 80, y - 60, 160, 120, 6, '#e0a85e', 6); rect(c, x - 62, y - 44, 124, 88, 3, '#fffaf0', 3); ell(c, x, y + 20, 14, 14, '#ffd23f', 3); }
    shelf(c, -650, -560, 380); shelf(c, -650, -330, 380);
    c.save(); c.translate(800, 0); drawFurniture(c, 'plant', {}, t); c.restore();
    clock(c, 180, -1000, 60, t);
  },
  plain(c, o, t) {
    const col = o.color || '#ffd8a8';
    c.fillStyle = col; c.fillRect(X0, YT, X1 - X0, YB - YT);
    const g = c.createRadialGradient(0, -200, 50, 0, -200, 1100); g.addColorStop(0, 'rgba(255,255,255,0.35)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(X0, YT, X1 - X0, YB - YT);
    if (o.pattern === 'dots') { c.fillStyle = shade(col, -0.06); for (let y = YT; y < YB; y += 120) for (let x = X0 + ((y / 120) % 2 ? 60 : 0); x < X1; x += 120) { c.beginPath(); c.arc(x, y, 12, 0, 7); c.fill(); } }
    if (o.floor) { c.fillStyle = shade(col, -0.18); c.fillRect(X0, 0, X1 - X0, YB); line(c, [[X0, 0], [X1, 0]], 6); }
  },
  calendarInsert(c, o, t) {
    SETS.plain(c, { color: o.color || '#ffcf8a', pattern: 'dots' }, t);
    c.save(); c.translate(0, 330); drawCalendar(c, { w: 820, month: o.month || 'FÉVRIER', grid: true, days: o.days || 28, ghost: o.ghost, highlight: o.highlight, mark: o.mark, markAt: o.markAt, headColor: o.head || '#ff6b6b' }, t); c.restore();
  },
  phoneInsert(c, o, t) {
    SETS.plain(c, { color: o.color || '#cdb8ff', pattern: 'dots' }, t);
    drawPhoneInsert(c, o, t);
  },
  // ---- brand sets (DA v2) -------------------------------------------------
  // classroom: green chalkboard, clock, pale wall
  classroom(c, o, t) {
    wallpaper(c, o.wall || '#f3e6c9', 'stripes', shade(o.wall || '#f3e6c9', -0.035));
    woodFloor(c, '#c99567'); baseboard(c, '#ffffff');
    const bx = o.boardX === undefined ? 0 : o.boardX;
    rect(c, bx - 380, -980, 760, 440, 14, '#b77d4e', 7); rect(c, bx - 350, -950, 700, 380, 8, '#2f6b4f', 5);
    c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 6; c.lineCap = 'round';
    for (const [x0, y0, x1] of [[-280, -880, -40], [40, -880, 260], [-280, -800, 120]]) { c.beginPath(); c.moveTo(bx + x0, y0); for (let x = x0; x <= x1; x += 20) c.lineTo(bx + x, y0 + Math.sin(x * 0.15) * 6); c.stroke(); }
    text(c, o.boardText || '7 × 8 = ?', bx + 150, -680, 60, 'rgba(255,255,255,0.9)', { weight: 700 });
    rect(c, bx - 200, -560, 400, 20, 6, '#b77d4e', 4);
    clock(c, bx + 560, -1020, 70, t);
  },
  // flat pastel colour + a big lighter disc behind the subject
  disc(c, o, t) {
    const col = o.color || '#cfe6ff';
    c.fillStyle = col; c.fillRect(X0, YT, X1 - X0, YB - YT);
    const r = o.r || 640, cx = o.cx || 0, cy = o.cy === undefined ? -430 : o.cy;
    c.fillStyle = o.disc || shade(col, 0.42); c.beginPath(); c.arc(cx, cy, r * (1 + 0.006 * Math.sin(t * 2)), 0, 7); c.fill();
    if (o.floor) { c.fillStyle = shade(col, -0.1); c.fillRect(X0, 0, X1 - X0, YB); }
  },
  // full-screen waving national flag (o.country), softened so characters stay readable
  flag(c, o, t) {
    // drawn in SCREEN space so the whole flag (star included) reads in every framing:
    // a big waving banner across the top 55% of the frame, deep blue gradient below.
    c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
    const SW = 1080, SH = 1920, country = o.country || 'cd';
    const base = country === 'fr' ? '#16306e' : country === 'cg' ? '#0d3b25' : '#0b3f8a';
    c.fillStyle = vgrad(c, 0, SH, shade(base, 0.25), shade(base, -0.35)); c.fillRect(0, 0, SW, SH);
    const k = 1 + 0.02 * Math.sin(t * 0.5), w = 1420 * k, h = w * 0.68;
    drawWavingFlag(c, country, -60, -40 + (o.top || 0), w, h, t, o.amp || 26, 60);
    // soft fade of the banner's lower edge into the background
    const g = c.createLinearGradient(0, h - 380, 0, h - 10); g.addColorStop(0, 'rgba(11,30,80,0)'); g.addColorStop(1, shade(base, 0.05)); c.fillStyle = g; c.fillRect(0, h - 380, SW, 380 + 200);
    c.fillStyle = o.dim || 'rgba(255,255,255,0.10)'; c.fillRect(0, 0, SW, SH);
    const v = c.createRadialGradient(SW / 2, SH * 0.55, 300, SW / 2, SH * 0.55, 1300); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(10,5,40,0.45)'); c.fillStyle = v; c.fillRect(0, 0, SW, SH);
    c.restore();
    if (o.floor !== false) { c.fillStyle = 'rgba(5,10,40,0.35)'; c.beginPath(); c.ellipse(0, 20, 760, 80, 0, 0, 7); c.fill(); }
  },
  // dark background with slowly turning rays (dramatic / mysterious)
  burst(c, o, t) {
    const col = o.color || '#23205a', ray = o.ray || shade(col, 0.12);
    c.fillStyle = col; c.fillRect(X0, YT, X1 - X0, YB - YT);
    const cx = o.cx || 0, cy = o.cy === undefined ? -420 : o.cy, n = 18, a0 = t * 0.12;
    c.fillStyle = ray;
    for (let i = 0; i < n; i++) { const a = a0 + i / n * Math.PI * 2, b = a + Math.PI / n; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(a) * 4000, cy + Math.sin(a) * 4000); c.lineTo(cx + Math.cos(b) * 4000, cy + Math.sin(b) * 4000); c.closePath(); c.fill(); }
    const g = c.createRadialGradient(cx, cy, 50, cx, cy, 1300); g.addColorStop(0, 'rgba(255,255,255,0.16)'); g.addColorStop(1, 'rgba(0,0,0,0.25)'); c.fillStyle = g; c.fillRect(X0, YT, X1 - X0, YB - YT);
  },
  // dark stage with a spotlight cone on the subject
  spot(c, o, t) {
    const col = o.color || '#2c2550';
    c.fillStyle = col; c.fillRect(X0, YT, X1 - X0, -YT);
    c.fillStyle = shade(col, 0.18); c.fillRect(X0, 0, X1 - X0, YB); line(c, [[X0, 0], [X1, 0]], 5);
    if (o.curtains) { for (const sd of [-1, 1]) { c.fillStyle = o.curtains; c.fillRect(sd < 0 ? X0 : 480, YT, 620, -YT); c.fillStyle = shade(o.curtains, -0.18); for (let x = 0; x < 620; x += 90) c.fillRect((sd < 0 ? X0 : 480) + x, YT, 26, -YT); } }
    const k = 0.92 + 0.08 * Math.sin(t * 1.7);
    c.fillStyle = `rgba(255,246,200,${0.16 * k})`;
    c.beginPath(); c.moveTo((o.x || 0) - 70, YT); c.lineTo((o.x || 0) + 70, YT); c.lineTo((o.x || 0) + 300, 0); c.lineTo((o.x || 0) - 300, 0); c.closePath(); c.fill();
    c.fillStyle = `rgba(255,246,200,${0.22 * k})`; c.beginPath(); c.ellipse(o.x || 0, 10, 300, 46, 0, 0, 7); c.fill();
  },
  // research lab: tiled wall, flasks on a shelf, monitor with a graph
  lab(c, o, t) {
    const col = o.wall || '#e4edf7';
    c.fillStyle = col; c.fillRect(X0, YT, X1 - X0, -YT);
    c.strokeStyle = shade(col, -0.06); c.lineWidth = 4;
    for (let y = -80; y > YT; y -= 110) { c.beginPath(); c.moveTo(X0, y); c.lineTo(X1, y); c.stroke(); }
    c.fillStyle = o.floor || '#bfc8d6'; c.fillRect(X0, 0, X1 - X0, YB); line(c, [[X0, 0], [X1, 0]], 5);
    // shelf + flasks (left)
    const sx = o.shelfX === undefined ? -330 : o.shelfX, sy = o.shelfY || -660;
    rect(c, sx - 190, sy, 380, 22, 6, '#ffffff', 5);
    ['#7b3fe4', '#5ec8ff', '#ff5d8f', '#7ee06a'].forEach((fc, i) => {
      const x = sx - 135 + i * 90;
      c.beginPath(); c.moveTo(x - 14, sy - 110); c.lineTo(x + 14, sy - 110); c.lineTo(x + 14, sy - 70); c.lineTo(x + 36, sy - 4); c.lineTo(x - 36, sy - 4); c.lineTo(x - 14, sy - 70); c.closePath();
      fillStroke(c, '#ffffff', 5);
      c.save(); c.clip(); c.fillStyle = fc; c.fillRect(x - 40, sy - 48 + Math.sin(t * 2 + i) * 3, 80, 60); c.restore();
      c.beginPath(); c.moveTo(x - 14, sy - 110); c.lineTo(x + 14, sy - 110); c.lineTo(x + 14, sy - 70); c.lineTo(x + 36, sy - 4); c.lineTo(x - 36, sy - 4); c.lineTo(x - 14, sy - 70); c.closePath(); fillStroke(c, null, 5);
    });
    // monitor (right)
    const mx = o.monitorX === undefined ? 330 : o.monitorX, my = o.monitorY || -720;
    rect(c, mx - 170, my - 110, 340, 220, 16, '#2b3346', 6); rect(c, mx - 150, my - 92, 300, 184, 8, '#1f8f7a', 0);
    const pts = []; for (let i = 0; i <= 10; i++) pts.push([mx - 130 + i * 26, my + 40 - 60 * Math.abs(Math.sin(i * 1.3 + t * 1.5)) - i * 4]);
    line(c, pts, 6, '#b8ffe6');
    rect(c, mx - 30, my + 110, 60, 50, 4, '#2b3346', 5); rect(c, mx - 90, my + 158, 180, 20, 8, '#2b3346', 5);
  },
};
function drawSet(c, name, opts, t) { (SETS[name] || SETS.plain)(c, opts || {}, t); }
