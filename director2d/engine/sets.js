// sets.js — backgrounds. World coords: the wall stands above y = FLOOR (-120), floor below it.
// Each set: { back(ctx, o, t), front?(ctx, o, t) }. Drawn over x in [-1700, 1700].
'use strict';
(function () {
  const { INK, rr, fs, box, ell, circ, line, poly, otext, shade, rng, rad } = C2D;
  const FLOOR = -120, X0 = -1800, X1 = 1800, TOP = -2800, BOT = 1400;

  function wall(ctx, col, pattern, pcol) {
    ctx.fillStyle = col; ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (pattern === 'dots') { ctx.fillStyle = pcol; for (let y = TOP; y < FLOOR; y += 80) for (let x = X0 + ((y / 80) % 2) * 40; x < X1; x += 80) { ctx.beginPath(); ctx.arc(x, y, 7, 0, 7); ctx.fill(); } }
    if (pattern === 'stripes') { ctx.fillStyle = pcol; for (let x = X0; x < X1; x += 110) ctx.fillRect(x, TOP, 50, FLOOR - TOP); }
    if (pattern === 'tiles') { ctx.strokeStyle = pcol; ctx.lineWidth = 4; for (let y = FLOOR; y > TOP; y -= 110) { ctx.beginPath(); ctx.moveTo(X0, y); ctx.lineTo(X1, y); ctx.stroke(); } for (let x = X0; x < X1; x += 110) { ctx.beginPath(); ctx.moveTo(x, TOP); ctx.lineTo(x, FLOOR); ctx.stroke(); } }
    if (pattern === 'bricks') { ctx.strokeStyle = pcol; ctx.lineWidth = 4; let r = 0; for (let y = FLOOR; y > TOP; y -= 70, r++) { ctx.beginPath(); ctx.moveTo(X0, y); ctx.lineTo(X1, y); ctx.stroke(); for (let x = X0 + (r % 2) * 80; x < X1; x += 160) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 70); ctx.stroke(); } } }
    if (pattern === 'flowers') { const r = rng(3); for (let y = TOP + 40; y < FLOOR; y += 140) for (let x = X0 + ((y / 140) % 2) * 70; x < X1; x += 140) { ctx.globalAlpha = .5; for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; ell(ctx, x + Math.cos(a) * 10, y + Math.sin(a) * 10, 8, 8, pcol, 0); } circ(ctx, x, y, 5, '#fff', 0); ctx.globalAlpha = 1; } }
  }
  function wainscot(ctx, col, h = 260) { ctx.fillStyle = col; ctx.fillRect(X0, FLOOR - h, X1 - X0, h); line(ctx, [X0, FLOOR - h, X1, FLOOR - h], 6); ctx.fillStyle = shade(col, -.1); for (let x = X0 + 40; x < X1; x += 180) { ctx.beginPath(); rr(ctx, x, FLOOR - h + 30, 140, h - 60, 8); ctx.fill(); } }
  function baseboard(ctx, col = '#ffffff') { ctx.fillStyle = col; ctx.fillRect(X0, FLOOR - 26, X1 - X0, 26); line(ctx, [X0, FLOOR - 26, X1, FLOOR - 26], 5); line(ctx, [X0, FLOOR, X1, FLOOR], 6); }
  function floor(ctx, col, kind = 'planks', col2) {
    ctx.fillStyle = col; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR);
    ctx.strokeStyle = col2 || shade(col, -.14); ctx.lineWidth = 4;
    if (kind === 'planks') { let r = 0; for (let y = FLOOR + 50; y < BOT; y += 70, r++) { ctx.beginPath(); ctx.moveTo(X0, y); ctx.lineTo(X1, y); ctx.stroke(); for (let x = X0 + (r % 3) * 90; x < X1; x += 270) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 70); ctx.stroke(); } } }
    if (kind === 'check') { ctx.fillStyle = col2; for (let y = FLOOR, r = 0; y < BOT; y += 90, r++) for (let x = X0 + (r % 2) * 90; x < X1; x += 180) ctx.fillRect(x, y, 90, 90); }
    if (kind === 'tiles') { for (let y = FLOOR + 90; y < BOT; y += 90) { ctx.beginPath(); ctx.moveTo(X0, y); ctx.lineTo(X1, y); ctx.stroke(); } for (let x = X0; x < X1; x += 120) { ctx.beginPath(); ctx.moveTo(x, FLOOR); ctx.lineTo(x * 1.4, BOT); ctx.stroke(); } }
    if (kind === 'carpet') { }
  }
  function rug(ctx, x, y, rx, ry, cols) { cols.forEach((c, i) => ell(ctx, x, y, rx * (1 - i * .18), ry * (1 - i * .18), c, i ? 3 : 5)); }
  function windowW(ctx, x, y, w, h, sky = '#a8dcf7', night = false) {
    ctx.beginPath(); rr(ctx, x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 10); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, x - w / 2, y - h / 2, w, h, 4); fs(ctx, night ? '#26305e' : sky, 4);
    ctx.save(); ctx.beginPath(); rr(ctx, x - w / 2, y - h / 2, w, h, 4); ctx.clip();
    if (!night) { ell(ctx, x - w * .2, y - h * .2, 60, 26, '#fff', 0); ell(ctx, x - w * .1, y - h * .25, 40, 26, '#fff', 0); ell(ctx, x - w / 2 + 40, y + h / 2, w * .5, 90, '#8ccf7e', 4); ell(ctx, x + w / 2 - 30, y + h / 2 + 10, w * .45, 110, '#74bf6a', 4); }
    else { for (let i = 0; i < 10; i++) circ(ctx, x - w / 2 + ((i * 97) % w), y - h / 2 + ((i * 61) % h), 3, '#fff', 0); }
    ctx.restore();
    line(ctx, [x, y - h / 2, x, y + h / 2], 10, '#fff'); line(ctx, [x - w / 2, y, x + w / 2, y], 10, '#fff');
    ctx.beginPath(); rr(ctx, x - w / 2 - 30, y + h / 2 + 10, w + 60, 26, 6); fs(ctx, '#fff');
  }
  function poster(ctx, x, y, w, h, col, kind) {
    ctx.beginPath(); rr(ctx, x - w / 2, y - h / 2, w, h, 6); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, x - w / 2 + 12, y - h / 2 + 12, w - 24, h - 24, 4); fs(ctx, col, 3);
    if (kind === 'sun') { circ(ctx, x, y - 10, Math.min(w, h) * .2, '#ffd23f', 3); }
    if (kind === 'abc') { otext(ctx, 'Aa', x, y, h * .45, '#fff', { weight: 800, outline: 6 }); }
    if (kind === 'note') { circ(ctx, x - 10, y + 20, 18, INK, 0); line(ctx, [x + 6, y + 20, x + 6, y - 40, x + 30, y - 30], 7); }
    if (kind === 'map') { ell(ctx, x - 10, y, w * .25, h * .25, '#7cc47a', 3); ell(ctx, x + 30, y + 20, w * .12, h * .1, '#7cc47a', 3); }
    if (kind === 'chart') { for (let i = 0; i < 4; i++) { ctx.beginPath(); rr(ctx, x - w / 2 + 30 + i * (w - 60) / 4, y + h / 2 - 30 - (i + 1) * 20, (w - 60) / 5, (i + 1) * 20, 2); fs(ctx, ['#ff7a6b', '#ffd23f', '#58b368', '#4fa3e0'][i], 3); } }
  }
  function bunting(ctx, y, cols, sag = 40) {
    ctx.beginPath(); ctx.moveTo(X0, y); for (let x = X0; x < X1; x += 400) ctx.quadraticCurveTo(x + 200, y + sag, x + 400, y); ctx.lineWidth = 3; ctx.strokeStyle = INK; ctx.stroke();
    let i = 0; for (let x = X0 + 30; x < X1; x += 66, i++) { const lx = ((x - X0) % 400) / 400, yy = y + Math.sin(lx * Math.PI) * sag * .5 + 2; poly(ctx, [x - 22, yy, x + 22, yy, x, yy + 46], cols[i % cols.length], 3); }
  }
  function shelf(ctx, x, y, w, items) { ctx.beginPath(); rr(ctx, x - w / 2, y, w, 18, 4); fs(ctx, '#c68b59'); let cx = x - w / 2 + 20; const r = rng(Math.round(x)); for (const it of items) { if (it === 'book') { const h = 70 + r() * 30, ww = 22 + r() * 10; ctx.beginPath(); rr(ctx, cx, y - h, ww, h, 3); fs(ctx, ['#ff7a6b', '#4fa3e0', '#ffd23f', '#58b368', '#a77bd8'][Math.floor(r() * 5)], 4); cx += ww + 2; } else if (it === 'plant') { ctx.save(); ctx.translate(cx + 40, y - 30); ctx.scale(.5, .5); PROPS.plant(ctx, {}); ctx.restore(); cx += 90; } else if (it === 'jar') { ctx.beginPath(); rr(ctx, cx, y - 70, 50, 70, 10); fs(ctx, '#cfeefc', 4); cx += 64; } else cx += 30; } }
  function clock(ctx, x, y, t) { circ(ctx, x, y, 60, '#fff', 6); line(ctx, [x, y, x, y - 40], 6); const a = t * .5; line(ctx, [x, y, x + Math.sin(a) * 32, y - Math.cos(a) * 32], 5); circ(ctx, x, y, 6, INK, 0); }

  const S = {};
  // ---------------- classrooms ----------------
  S.classroom = { back(ctx, o, t) {
    wall(ctx, o.wall || '#f3ead4'); wainscot(ctx, o.wainscot || '#b8dbc8', 300);
    floor(ctx, '#d9a46c', 'planks'); baseboard(ctx);
    // board
    ctx.save(); ctx.translate(o.boardX || 0, -880); PROPS.board(ctx, { w: 820, h: 420, text: o.board || '', ts: o.boardSize || 72 }); ctx.restore();
    line(ctx, [-300, -660, 300, -660], 14, '#c68b59');
    for (const [x, c, k] of [[-760, '#ffb3c1', 'abc'], [760, '#bfe3f7', 'map'], [-1150, '#ffe08a', 'sun'], [1150, '#c8e6c9', 'chart']]) poster(ctx, x, -1000, 220, 260, c, k);
    windowW(ctx, -1450, -900, 300, 420); windowW(ctx, 1450, -900, 300, 420);
    clock(ctx, 560, -1300, 2);
    bunting(ctx, -1500, ['#ff7a6b', '#ffd23f', '#58b368', '#4fa3e0', '#a77bd8'], 50);
  } };
  S.kinder = { back(ctx, o, t) {
    wall(ctx, '#fff1c9', 'dots', '#ffe39a'); wainscot(ctx, '#ffc6a8', 280);
    floor(ctx, '#bfe3f7', 'check', '#a5d4ef'); baseboard(ctx);
    // alphabet strip
    const L = 'ABCDEFGHIJ'; for (let i = 0; i < L.length; i++) { const x = -1350 + i * 300; ctx.beginPath(); rr(ctx, x - 70, -1560, 140, 140, 14); fs(ctx, ['#ff7a6b', '#ffd23f', '#58b368', '#4fa3e0', '#a77bd8'][i % 5]); otext(ctx, L[i], x, -1490, 90, '#fff', { weight: 800, outline: 8 }); }
    ctx.save(); ctx.translate(0, -960); PROPS.board(ctx, { w: 700, h: 360, color: '#2f6b4f', text: o.board || '', ts: 70 }); ctx.restore();
    for (const [x, c, k] of [[-700, '#ffb3c1', 'sun'], [700, '#c8e6c9', 'abc']]) poster(ctx, x, -980, 240, 280, c, k);
    // cubbies
    for (const sx of [-1, 1]) { ctx.save(); ctx.translate(sx * 1250, FLOOR); ctx.beginPath(); rr(ctx, -260, -420, 520, 420, 12); fs(ctx, '#f6c48a'); for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { ctx.beginPath(); rr(ctx, -230 + i * 160, -390 + j * 190, 140, 160, 8); fs(ctx, ['#ff7a6b', '#4fa3e0', '#58b368'][(i + j) % 3], 4); } ctx.restore(); }
    rug(ctx, 0, 250, 700, 140, ['#ff9f80', '#ffd23f', '#7fd1ae', '#4fa3e0']);
  } };
  // ---------------- home ----------------
  S.kitchen = { back(ctx, o, t) {
    wall(ctx, '#fbe7b5', 'flowers', '#f4b66a');
    // tiles behind counter
    ctx.fillStyle = '#ffffff'; ctx.fillRect(-1800, -760, 3600, 400);
    ctx.strokeStyle = '#d8e4ec'; ctx.lineWidth = 3; for (let x = -1800; x < 1800; x += 70) { ctx.beginPath(); ctx.moveTo(x, -760); ctx.lineTo(x, -360); ctx.stroke(); } for (let y = -760; y < -360; y += 70) { ctx.beginPath(); ctx.moveTo(-1800, y); ctx.lineTo(1800, y); ctx.stroke(); }
    floor(ctx, '#f1e3cf', 'check', '#e2cdb2'); baseboard(ctx);
    // upper cabinets
    for (let i = 0; i < 4; i++) { const x = -1500 + i * 260; ctx.beginPath(); rr(ctx, x, -1360, 240, 420, 10); fs(ctx, '#9fd1c1'); circ(ctx, x + 200, -1000, 9, '#fff', 4); }
    for (let i = 0; i < 3; i++) { const x = 760 + i * 260; ctx.beginPath(); rr(ctx, x, -1360, 240, 420, 10); fs(ctx, '#9fd1c1'); circ(ctx, x + 40, -1000, 9, '#fff', 4); }
    // counter
    ctx.beginPath(); rr(ctx, -1800, -380, 3600, 40, 6); fs(ctx, '#e8d2b4'); ctx.beginPath(); rr(ctx, -1800, -340, 3600, 220, 0); fs(ctx, '#9fd1c1');
    for (let x = -1760; x < 1800; x += 260) { ctx.beginPath(); rr(ctx, x, -320, 230, 180, 8); fs(ctx, shade('#9fd1c1', -.06), 4); }
    windowW(ctx, -200, -1050, 420, 380);
    ctx.save(); ctx.translate(-1300, -380); PROPS.mug(ctx, { color: '#ff7a6b' }); ctx.translate(120, 0); PROPS.mug(ctx, { color: '#4fa3e0' }); ctx.restore();
    ctx.save(); ctx.translate(1300, -380); PROPS.plant(ctx, { scale: .6 }); ctx.restore();
  } };
  // ---------------- canteen ----------------
  S.cantine = { back(ctx, o, t) {
    wall(ctx, '#d7eef7', 'tiles', '#bfe0ee'); wainscot(ctx, '#7fc1d9', 220);
    floor(ctx, '#e9e4dc', 'check', '#d9d2c7'); baseboard(ctx, '#7fc1d9');
    // serving counter with menu
    ctx.beginPath(); rr(ctx, -1300, -560, 2600, 34, 6); fs(ctx, '#c9d3dc'); ctx.beginPath(); rr(ctx, -1300, -526, 2600, 300, 0); fs(ctx, '#b7c5d1');
    for (let i = 0; i < 6; i++) { ell(ctx, -1000 + i * 400, -575, 120, 22, '#dfe5ec'); ell(ctx, -1000 + i * 400, -582, 90, 12, ['#ffcf6b', '#9bd27b', '#f08a6b'][i % 3], 0); }
    ctx.beginPath(); rr(ctx, -360, -1500, 720, 380, 14); fs(ctx, '#3b5f52'); otext(ctx, 'MENU', 0, -1430, 70, '#ffd23f', { weight: 800 });
    for (let i = 0; i < 3; i++) line(ctx, [-260, -1340 + i * 60, 200 - i * 60, -1340 + i * 60], 12, 'rgba(255,255,255,.75)');
    windowW(ctx, -1100, -1250, 340, 360); windowW(ctx, 1100, -1250, 340, 360);
    clock(ctx, 620, -1500, 3);
  } };
  // ---------------- music ----------------
  S.musicroom = { back(ctx, o, t) {
    wall(ctx, '#e4d7f7', 'stripes', '#d9c8f2'); wainscot(ctx, '#a98fd8', 260);
    floor(ctx, '#d39a64', 'planks'); baseboard(ctx);
    for (let i = 0; i < 5; i++) { ctx.save(); ctx.translate(-1200 + i * 600, -1050); ctx.rotate(.15 * (i % 2 ? 1 : -1)); ctx.scale(.9, .9); PROPS.guitar(ctx, { color: ['#e06b2d', '#4fa3e0', '#e04b5a', '#ffd23f', '#58b368'][i] }); ctx.restore(); line(ctx, [-1200 + i * 600, -1450, -1200 + i * 600, -1350], 5); }
    poster(ctx, -300, -1600, 260, 200, '#ffb3c1', 'note'); poster(ctx, 300, -1600, 260, 200, '#bfe3f7', 'note');
    ctx.save(); ctx.translate(1300, FLOOR + 40); PROPS.amp(ctx, {}); ctx.restore();
  } };
  S.stage = { back(ctx, o, t) {
    ctx.fillStyle = '#2a2350'; ctx.fillRect(X0, TOP, X1 - X0, BOT - TOP);
    // back curtain + side curtains
    for (let x = X0; x < X1; x += 120) { ctx.fillStyle = (x / 120) % 2 ? '#7b2f4a' : '#8c3756'; ctx.fillRect(x, TOP, 120, FLOOR - TOP); }
    for (const sx of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sx * 1800, TOP); ctx.lineTo(sx * 900, TOP); ctx.quadraticCurveTo(sx * 1000, -900, sx * 1250, FLOOR); ctx.lineTo(sx * 1800, FLOOR); ctx.closePath(); fs(ctx, '#c23a3a', 6); }
    ctx.beginPath(); rr(ctx, X0, TOP, X1 - X0, 300 + 1000, 0); ctx.fillStyle = 'rgba(0,0,0,0)'; ctx.fill();
    // banner
    if (o.banner) { ctx.beginPath(); rr(ctx, -560, -1760, 1120, 160, 20); fs(ctx, '#ffd23f'); otext(ctx, o.banner, 0, -1680, 70, '#7b2f4a', { weight: 800 }); }
    // stage floor
    ctx.fillStyle = '#b97a48'; ctx.fillRect(X0, FLOOR, X1 - X0, 360); for (let y = FLOOR + 60; y < FLOOR + 360; y += 60) line(ctx, [X0, y, X1, y], 4, shade('#b97a48', -.15));
    line(ctx, [X0, FLOOR, X1, FLOOR], 6); ctx.fillStyle = '#6b4226'; ctx.fillRect(X0, FLOOR + 360, X1 - X0, 80); line(ctx, [X0, FLOOR + 360, X1, FLOOR + 360], 6);
    // spotlights
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (const sx of (o.spots || [-300, 300])) { const g = ctx.createRadialGradient(sx, FLOOR + 160, 10, sx, FLOOR + 160, 420); g.addColorStop(0, 'rgba(255,240,180,.35)'); g.addColorStop(1, 'rgba(255,240,180,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(sx - 60, TOP + 600); ctx.lineTo(sx + 60, TOP + 600); ctx.lineTo(sx + 380, FLOOR + 300); ctx.lineTo(sx - 380, FLOOR + 300); ctx.closePath(); ctx.fill(); }
    ctx.restore();
    // string lights
    ctx.beginPath(); ctx.moveTo(X0, -1500); for (let x = X0; x < X1; x += 300) ctx.quadraticCurveTo(x + 150, -1420, x + 300, -1500); ctx.lineWidth = 3; ctx.strokeStyle = INK; ctx.stroke();
    for (let x = X0 + 50, i = 0; x < X1; x += 100, i++) { const on = .6 + .4 * Math.sin(t * 4 + i); ctx.globalAlpha = on; circ(ctx, x, -1478 + Math.sin(((x - X0) % 300) / 300 * Math.PI) * 30, 14, ['#ffd23f', '#ff7a6b', '#7fd1ae', '#8fb9ff'][i % 4], 3); ctx.globalAlpha = 1; }
  }, front(ctx, o, t) { // audience heads
    if (o.audience === false) return;
    const r = rng(21); const y0 = o.audY || 560;
    for (let row = 0; row < 2; row++) for (let x = X0 + row * 70; x < X1; x += 140) {
      const bob = Math.sin(t * 3 + x * .01) * 6 * (o.audBob || 1);
      const cols = ['#5a3825', '#2b2b2b', '#c98b4a', '#8b5a2b', '#e0b070'];
      const y = y0 + row * 110 + bob;
      ell(ctx, x, y + 120, 90, 80, ['#4fa3e0', '#e06b2d', '#58b368', '#a77bd8', '#ffd23f'][Math.floor(r() * 5)], 5);
      circ(ctx, x, y, 66, ['#f6cfa8', '#e9b384', '#a8693f', '#cf9466'][Math.floor(r() * 4)], 5);
      ctx.beginPath(); ctx.ellipse(x, y - 14, 70, 56, 0, Math.PI, Math.PI * 2); fs(ctx, cols[Math.floor(r() * 5)], 5);
      if (o.phones && r() < .3) { ctx.beginPath(); rr(ctx, x + 40, y - 130 + bob, 40, 66, 8); fs(ctx, '#333', 4); }
    }
  } };
  // ---------------- office ----------------
  S.office = { back(ctx, o, t) {
    wall(ctx, o.wall || '#dff0e3'); wainscot(ctx, '#bcdcc6', 200);
    floor(ctx, '#b9c2cc', 'tiles'); baseboard(ctx);
    // big window with city
    ctx.save(); ctx.translate(0, -1150);
    ctx.beginPath(); rr(ctx, -900, -400, 1800, 700, 10); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, -880, -380, 1760, 660, 4); fs(ctx, o.night ? '#2a3466' : '#bfe6fb', 4);
    ctx.save(); ctx.beginPath(); rr(ctx, -880, -380, 1760, 660, 4); ctx.clip();
    const r = rng(2); for (let x = -880; x < 900; x += 150) { const h = 200 + r() * 300; ctx.beginPath(); rr(ctx, x, 280 - h, 130, h + 10, 4); fs(ctx, o.night ? '#3f4a7f' : ['#f4c9d6', '#d9d0f2', '#c8e6f5', '#f6dcb6'][Math.floor(r() * 4)], 3);
      for (let yy = 300 - h; yy < 260; yy += 50) for (let xx = x + 20; xx < x + 120; xx += 40) { ctx.fillStyle = o.night ? '#ffe08a' : 'rgba(255,255,255,.8)'; ctx.fillRect(xx, yy, 22, 26); } }
    ctx.restore();
    for (const x of [-300, 300]) line(ctx, [x, -380, x, 280], 14, '#fff');
    ctx.restore();
    shelf(ctx, -1350, -1200, 420, ['book', 'book', 'book', 'plant', 'book', 'jar']);
    shelf(ctx, 1350, -1200, 420, ['jar', 'book', 'book', 'plant', 'book']);
    // cork board
    ctx.beginPath(); rr(ctx, 1150, -900, 380, 300, 8); fs(ctx, '#d9a86c'); for (let i = 0; i < 5; i++) { ctx.beginPath(); rr(ctx, 1180 + (i % 3) * 110, -870 + Math.floor(i / 3) * 130, 90, 100, 4); fs(ctx, ['#fff9c2', '#bfe3f7', '#ffb3c1'][i % 3], 3); }
    ctx.save(); ctx.translate(-1500, FLOOR + 10); PROPS.plant(ctx, { scale: 1.3 }); ctx.restore();
  } };
  // ---------------- Renaissance workshop ----------------
  S.studio = { back(ctx, o, t) {
    wall(ctx, '#e8d3a8', 'bricks', '#cdb07e');
    floor(ctx, '#a8774a', 'planks'); baseboard(ctx, '#8b5a2b');
    // arched window
    ctx.beginPath(); ctx.moveTo(-260, -700); ctx.lineTo(-260, -1250); ctx.arc(0, -1250, 260, Math.PI, 0); ctx.lineTo(260, -700); ctx.closePath(); fs(ctx, '#8b5a2b', 6);
    ctx.beginPath(); ctx.moveTo(-220, -720); ctx.lineTo(-220, -1250); ctx.arc(0, -1250, 220, Math.PI, 0); ctx.lineTo(220, -720); ctx.closePath(); fs(ctx, '#f7c97a', 4);
    ell(ctx, 0, -900, 200, 60, '#9cc27a', 0);
    line(ctx, [0, -1470, 0, -720], 8, '#8b5a2b'); line(ctx, [-220, -1100, 220, -1100], 8, '#8b5a2b');
    shelf(ctx, -1000, -1100, 460, ['jar', 'book', 'book', 'jar', 'book']);
    shelf(ctx, 1000, -1100, 460, ['book', 'jar', 'book', 'book']);
    // drawings pinned
    for (const [x, y] of [[-1000, -1500], [1000, -1500], [-700, -800]]) { ctx.beginPath(); rr(ctx, x - 110, y - 80, 220, 160, 6); fs(ctx, '#f1deb0', 4); ctx.beginPath(); ctx.arc(x, y, 50, 0, Math.PI * 2); ctx.lineWidth = 3; ctx.strokeStyle = '#7a5a3a'; ctx.stroke(); }
    ctx.save(); ctx.translate(1150, FLOOR); PROPS.easel(ctx, {}); ctx.translate(0, -360); ctx.beginPath(); rr(ctx, -170, -200, 340, 260, 8); fs(ctx, '#f6efe0'); ell(ctx, 0, -70, 80, 100, '#c9a27a', 4); ctx.restore();
  } };
  // ---------------- plain / graphic cards ----------------
  S.plain = { back(ctx, o, t) {
    ctx.fillStyle = o.color || '#2a3a6e'; ctx.fillRect(X0, TOP, X1 - X0, BOT - TOP);
    if (o.rays) { ctx.save(); ctx.translate(0, o.cy || -560); ctx.rotate(t * .15); ctx.fillStyle = o.rays; for (let i = 0; i < 16; i++) { ctx.rotate(Math.PI / 8); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(2600, -260); ctx.lineTo(2600, 260); ctx.closePath(); ctx.globalAlpha = i % 2 ? .0 : .18; ctx.fill(); } ctx.restore(); ctx.globalAlpha = 1; }
    if (o.flag) { const fw = o.flagW || 360; ctx.fillStyle = '#2a4fa8'; ctx.fillRect(X0, TOP, X1 - X0, BOT - TOP); ctx.fillStyle = '#ffffff'; ctx.fillRect(-fw / 2, TOP, fw, BOT - TOP); ctx.fillStyle = '#e8433b'; ctx.fillRect(fw / 2, TOP, X1 - fw / 2, BOT - TOP); }
    if (o.dots) { ctx.fillStyle = o.dots; for (let y = TOP; y < BOT; y += 70) for (let x = X0 + ((y / 70) % 2) * 35; x < X1; x += 70) { ctx.beginPath(); ctx.arc(x, y, 6, 0, 7); ctx.fill(); } }
  } };
  // close-up desk surface, top-down (for writing inserts): papers on a wooden desk
  S.desktop = { back(ctx, o, t) {
    ctx.fillStyle = o.color || '#e0a96b'; ctx.fillRect(X0, TOP, X1 - X0, BOT - TOP);
    ctx.strokeStyle = shade(o.color || '#e0a96b', -.1); ctx.lineWidth = 5;
    for (let y = TOP; y < BOT; y += 130) { ctx.beginPath(); ctx.moveTo(X0, y); for (let x = X0; x < X1; x += 200) ctx.quadraticCurveTo(x + 100, y + 14, x + 200, y); ctx.stroke(); }
  } };

  // ---------------- schoolyard (class photo) ----------------
  S.schoolyard = { back(ctx, o, t) {
    ctx.fillStyle = '#bfe6fb'; ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    ell(ctx, -900, -2000, 180, 60, '#fff', 0); ell(ctx, 700, -2200, 220, 70, '#fff', 0);
    // school facade
    ctx.beginPath(); rr(ctx, -1800, -1700, 2500, 1600, 0); fs(ctx, '#f7e2b8');
    for (const x of [-1500, -1050, -600, -150, 300]) for (const y of [-1350, -800]) windowW(ctx, x, y, 240, 300);
    ctx.beginPath(); rr(ctx, -1800, -1760, 2500, 70, 6); fs(ctx, '#e06b5a');
    // the brick wall on the right ("à côté du mur")
    const wx = o.wallX !== undefined ? o.wallX : 700;
    ctx.fillStyle = '#c9634a'; ctx.fillRect(wx, TOP, X1 - wx, FLOOR - TOP);
    ctx.strokeStyle = '#a14a35'; ctx.lineWidth = 4; let r = 0;
    for (let y = FLOOR; y > TOP; y -= 70, r++) { ctx.beginPath(); ctx.moveTo(wx, y); ctx.lineTo(X1, y); ctx.stroke(); for (let x = wx + (r % 2) * 80; x < X1; x += 160) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 70); ctx.stroke(); } }
    line(ctx, [wx, TOP, wx, FLOOR], 8);
    floor(ctx, '#b9bec6', 'carpet'); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    ctx.globalAlpha = .5; for (const x of [-1200, -300, 600]) { ctx.beginPath(); ctx.ellipse(x, 300, 160, 40, 0, 0, Math.PI * 2); ctx.strokeStyle = '#fff'; ctx.lineWidth = 10; ctx.stroke(); } ctx.globalAlpha = 1;
  } };
  // ---------------- football pitch ----------------
  S.field = { back(ctx, o, t) {
    ctx.fillStyle = '#a8dcf7'; ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    ell(ctx, -700, -2100, 200, 60, '#fff', 0); ell(ctx, 900, -1900, 160, 50, '#fff', 0);
    for (let x = X0; x < X1; x += 260) ell(ctx, x, -560, 200, 260, x % 520 ? '#6fbf6a' : '#5fae5c', 4);
    // fence
    for (let x = X0; x < X1; x += 70) line(ctx, [x, -460, x, FLOOR], 5, '#7d838c'); line(ctx, [X0, -460, X1, -460], 6, '#7d838c'); line(ctx, [X0, -300, X1, -300], 4, '#7d838c');
    ctx.fillStyle = '#7cc86a'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR);
    for (let y = FLOOR, i = 0; y < BOT; y += 140, i++) { if (i % 2) { ctx.fillStyle = '#72bd60'; ctx.fillRect(X0, y, X1 - X0, 140); } }
    line(ctx, [X0, FLOOR + 60, X1, FLOOR + 60], 10, '#fff'); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
  } };
  // ---------------- high-school corridor ----------------
  S.hallway = { back(ctx, o, t) {
    wall(ctx, '#e8e4f7'); ctx.fillStyle = '#d6d0ee'; ctx.fillRect(X0, -1900, X1 - X0, 60);
    for (let x = -1500; x < 1800; x += 900) { ctx.beginPath(); rr(ctx, x - 120, -1840, 240, 30, 8); fs(ctx, '#fffbe0', 4); }
    floor(ctx, '#cfd6de', 'tiles'); baseboard(ctx, '#9aa6c4');
    const cols = ['#4fa3e0', '#58b368', '#ff7a6b', '#ffd23f', '#a77bd8'];
    for (const x0 of [-1600, -100]) { ctx.save(); ctx.translate(x0 + 300, FLOOR); PROPS.locker(ctx, { n: 6, colors: cols }); ctx.restore(); }
    ctx.beginPath(); rr(ctx, 1000, -1300, 420, 320, 8); fs(ctx, '#d9a86c'); for (let i = 0; i < 4; i++) { ctx.beginPath(); rr(ctx, 1030 + (i % 2) * 190, -1270 + Math.floor(i / 2) * 150, 170, 130, 4); fs(ctx, ['#fff9c2', '#bfe3f7', '#ffb3c1', '#c8f0c8'][i], 3); }
    if (o.sign) { ctx.beginPath(); rr(ctx, -300, -1700, 600, 130, 14); fs(ctx, '#2a3a6e'); otext(ctx, o.sign, 0, -1635, 64, '#fff', { weight: 800, outline: 0 }); }
  } };

  // ---------------- café ----------------
  S.cafe = { back(ctx, o, t) {
    wall(ctx, '#f3e0c8', 'bricks', '#e2c8a8'); floor(ctx, '#8b5a3c', 'planks'); baseboard(ctx, '#6b4226');
    // menu boards
    for (const [x, c] of [[-700, '#2f3a33'], [0, '#2f3a33'], [700, '#2f3a33']]) { ctx.beginPath(); rr(ctx, x - 300, -1700, 600, 420, 14); fs(ctx, c); for (let i = 0; i < 5; i++) line(ctx, [x - 240, -1600 + i * 64, x + 100 - (i % 2) * 80, -1600 + i * 64], 10, 'rgba(255,255,255,.7)'); for (let i = 0; i < 5; i++) otext(ctx, (2 + i * .5).toFixed(1) + '€', x + 200, -1600 + i * 64, 30, '#ffd23f', { weight: 800, outline: 0 }); }
    otext(ctx, o.sign || 'CAFÉ', 0, -1180, 80, '#7a3b2e', { weight: 900, outline: 0 });
    // shelves with mugs
    for (const x of [-1300, 1300]) { ctx.beginPath(); rr(ctx, x - 200, -900, 400, 16, 4); fs(ctx, '#c68b59'); for (let i = 0; i < 4; i++) { ctx.save(); ctx.translate(x - 150 + i * 100, -900); PROPS.mug(ctx, { color: ['#ff7a6b', '#4fa3e0', '#ffd23f', '#58b368'][i] }); ctx.restore(); } }
    // back counter + espresso machine
    ctx.beginPath(); rr(ctx, -1800, -560, 3600, 30, 4); fs(ctx, '#c68b59'); ctx.fillStyle = '#a8774a'; ctx.fillRect(-1800, -530, 3600, 410);
    ctx.save(); ctx.translate(-620, -560); ctx.beginPath(); rr(ctx, -220, -300, 440, 300, 20); fs(ctx, '#c9ced6'); ctx.beginPath(); rr(ctx, -180, -260, 360, 110, 10); fs(ctx, '#8f969f', 4); for (const dx of [-90, 90]) { ctx.beginPath(); rr(ctx, dx - 24, -140, 48, 60, 6); fs(ctx, '#55555c'); } circ(ctx, 0, -205, 30, '#e8433b', 4); ctx.restore();
  } };
  // ---------------- airport ----------------
  S.airport = { back(ctx, o, t) {
    wall(ctx, '#dfeaf5'); ctx.fillStyle = '#c3d6ea'; ctx.fillRect(X0, -2200, X1 - X0, 120);
    // big windows with a plane
    ctx.beginPath(); rr(ctx, -1700, -1900, 3400, 900, 10); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, -1680, -1880, 3360, 860, 4); fs(ctx, '#bfe6fb', 4);
    ctx.save(); ctx.beginPath(); rr(ctx, -1680, -1880, 3360, 860, 4); ctx.clip();
    ell(ctx, -900, -1650, 200, 50, '#fff', 0); ell(ctx, 800, -1700, 160, 46, '#fff', 0);
    ctx.save(); ctx.translate(300 + (t * 40) % 600, -1450); ctx.beginPath(); rr(ctx, -380, -50, 760, 100, 50); fs(ctx, '#fff'); poly(ctx, [-60, 0, 120, 0, -40, 200, -140, 200], '#e9ecf1', 5); poly(ctx, [-330, -40, -260, -40, -330, -170, -380, -170], '#4fa3e0', 5); for (let i = 0; i < 8; i++) circ(ctx, -200 + i * 60, -10, 12, '#4fa3e0', 3); ctx.restore();
    ctx.fillStyle = '#9aa3ad'; ctx.fillRect(-1680, -1120, 3360, 100);
    ctx.restore();
    for (let x = -1100; x <= 1100; x += 550) line(ctx, [x, -1880, x, -1020], 14, '#fff');
    // departures board
    ctx.beginPath(); rr(ctx, -520, -960, 1040, 300, 12); fs(ctx, '#1d2433');
    otext(ctx, 'DÉPARTS', -340, -915, 32, '#ffd23f', { weight: 800, outline: 0 });
    const D = ['MONTRÉAL  14:05', 'TOKYO  14:30', 'DAKAR  15:10']; D.forEach((d, i) => otext(ctx, d, 0, -855 + i * 60, 34, '#9fe3a0', { weight: 700, outline: 0 }));
    floor(ctx, '#e9ecef', 'tiles'); baseboard(ctx, '#9aa6c4');
  } };

  // ---------------- maternity room ----------------
  S.hospital = { back(ctx, o, t) {
    wall(ctx, '#e3f4f8', 'dots', '#cfeaf2'); wainscot(ctx, '#9fd6e0', 220);
    floor(ctx, '#e9e4dc', 'check', '#ddd6ca'); baseboard(ctx, '#9fd6e0');
    windowW(ctx, -900, -1150, 380, 420);
    ctx.save(); ctx.translate(900, -1200); ctx.beginPath(); rr(ctx, -200, -140, 400, 260, 16); fs(ctx, '#2b2b30'); ctx.beginPath(); rr(ctx, -180, -120, 360, 220, 8); fs(ctx, '#123', 0);
    ctx.beginPath(); for (let x = -170; x < 170; x += 4) { const ph = ((x + t * 260) % 160 + 160) % 160; ctx.lineTo(x, -10 - (ph > 60 && ph < 70 ? 70 : ph > 70 && ph < 78 ? -40 : 0)); } ctx.lineWidth = 5; ctx.strokeStyle = '#6dff8a'; ctx.stroke(); ctx.restore();
    // heart poster + bunting
    poster(ctx, 0, -1350, 300, 220, '#ffb3c1', 'sun'); bunting(ctx, -1650, ['#bfe3f7', '#ffb3c1', '#fff3b0'], 40);
    // bed
    ctx.save(); ctx.translate(o.bedX || 0, FLOOR + 60); ctx.beginPath(); rr(ctx, -520, -330, 60, 330, 10); fs(ctx, '#c9ced6'); ctx.beginPath(); rr(ctx, -500, -170, 1000, 110, 18); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, -520, -70, 1040, 40, 10); fs(ctx, '#9aa6c4'); ell(ctx, -360, -180, 120, 44, '#fff'); ctx.restore();
  } };

  // ---------------- Christmas living room ----------------
  S.xmas = { back(ctx, o, t) {
    wall(ctx, o.wall || '#f7e0d0', 'stripes', '#f2d2bf'); wainscot(ctx, '#c9634a', 240);
    floor(ctx, '#b97a48', 'planks'); baseboard(ctx);
    windowW(ctx, -900, -1150, 380, 440, '#9fb7e8');
    // fireplace
    ctx.save(); ctx.translate(o.fireX !== undefined ? o.fireX : 700, FLOOR); ctx.beginPath(); rr(ctx, -360, -560, 720, 560, 10); fs(ctx, '#d9d2c7'); ctx.beginPath(); rr(ctx, -400, -600, 800, 60, 10); fs(ctx, '#a8774a');
    ctx.beginPath(); rr(ctx, -220, -380, 440, 380, [140, 140, 0, 0]); fs(ctx, '#2b2b30'); for (let i = 0; i < 3; i++) { const f = 1 + Math.sin(t * 10 + i) * .1; ell(ctx, -80 + i * 80, -70 - 40 * f, 44, 80 * f, i % 2 ? '#ffd23f' : '#ff9a3c', 3); }
    for (const x of [-260, 0, 260]) { ctx.beginPath(); rr(ctx, x - 50, -560, 100, 150, [0, 0, 30, 30]); fs(ctx, '#e8433b'); ctx.beginPath(); rr(ctx, x - 56, -580, 112, 40, 10); fs(ctx, '#fff'); }
    ctx.restore();
    // garland
    ctx.beginPath(); ctx.moveTo(X0, -1500); for (let x = X0; x < X1; x += 300) ctx.quadraticCurveTo(x + 150, -1400, x + 300, -1500); ctx.lineWidth = 22; ctx.strokeStyle = '#3e9c4c'; ctx.stroke();
    for (let x = X0 + 75, i = 0; x < X1; x += 150, i++) circ(ctx, x, -1470 + ((i % 2) ? 20 : 0), 16, ['#e8433b', '#ffd23f', '#4fa3e0'][i % 3], 4);
    if (o.tree !== false) { ctx.save(); ctx.translate(o.treeX !== undefined ? o.treeX : -700, FLOOR + 20); PROPS.xmasTree(ctx, {}, t); ctx.restore(); }
  } };
  S.living = { back(ctx, o, t) { // salon familial
    wall(ctx, o.wall || '#dff0e8', 'stripes', o.stripe || '#d2e9de'); wainscot(ctx, '#f6efe0', 220);
    floor(ctx, '#c58b58', 'planks'); baseboard(ctx);
    windowW(ctx, o.winX !== undefined ? o.winX : -700, -1150, 420, 440);
    for (const [x, y, w, h, c] of [[200, -1250, 200, 150, '#ffd6a8'], [460, -1180, 150, 200, '#bfe3f7'], [700, -1270, 220, 160, '#f7d6e8']]) { ctx.save(); ctx.translate(x, y); PROPS.frame(ctx, { w, h, inner: c }); ctx.restore(); }
    if (o.sofa !== false) { ctx.save(); ctx.translate(o.sofaX !== undefined ? o.sofaX : 600, FLOOR + 60); const c = o.sofaC || '#e8433b';
      ctx.beginPath(); rr(ctx, -420, -420, 840, 260, 40); fs(ctx, shade(c, -.1)); ctx.beginPath(); rr(ctx, -470, -260, 940, 200, 30); fs(ctx, c);
      ctx.beginPath(); rr(ctx, -500, -320, 110, 280, 40); fs(ctx, c); ctx.beginPath(); rr(ctx, 390, -320, 110, 280, 40); fs(ctx, c); ctx.restore(); }
    ctx.save(); ctx.translate(-1250, FLOOR + 30); line(ctx, [0, 0, 0, -700], 10); poly(ctx, [-110, -700, 110, -700, 70, -880, -70, -880], '#ffd23f', 5); ctx.restore();
  } };
  function haussmann(ctx, x, w, h, col, night) { // Parisian building, base at FLOOR
    ctx.beginPath(); rr(ctx, x - w / 2, FLOOR - h, w, h, 4); fs(ctx, col || '#efe2c6');
    poly(ctx, [x - w / 2 - 10, FLOOR - h, x + w / 2 + 10, FLOOR - h, x + w / 2 - 30, FLOOR - h - 140, x - w / 2 + 30, FLOOR - h - 140], '#6f7f94', 5);
    for (let fy = FLOOR - h + 80; fy < FLOOR - 220; fy += 190) { for (let fx = x - w / 2 + 70; fx < x + w / 2 - 40; fx += 130) { ctx.beginPath(); rr(ctx, fx - 32, fy, 64, 120, 6); fs(ctx, night ? '#ffe28a' : '#9fc6e0', 4); } line(ctx, [x - w / 2 + 20, fy + 124, x + w / 2 - 20, fy + 124], 7, '#2b2b30'); }
    ctx.beginPath(); rr(ctx, x - w / 2, FLOOR - 200, w, 200, 0); fs(ctx, shade(col || '#efe2c6', -.08), 4);
  }
  S.paris = { back(ctx, o, t) { // street with Eiffel tower
    const night = !!o.night; ctx.fillStyle = night ? '#1f2a55' : (o.sky || '#a8dcf7'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (!night) { ell(ctx, -900, -1900, 220, 60, '#fff', 0); ell(ctx, 700, -2100, 180, 50, '#fff', 0); } else { const r = rng(5); for (let i = 0; i < 60; i++) circ(ctx, X0 + r() * 3600, TOP + r() * 1500, 4, '#fff', 0); }
    if (o.tower !== false) { ctx.save(); ctx.translate(o.towerX !== undefined ? o.towerX : 0, FLOOR - (o.towerY !== undefined ? o.towerY : 0)); PROPS.eiffel(ctx, { k: o.towerK || .55, lights: night, bg: night ? '#1f2a55' : '#a8dcf7' }, t); ctx.restore(); }
    haussmann(ctx, -1350, 620, 1050, '#efe2c6', night); haussmann(ctx, 1350, 620, 1150, '#e8d8b8', night);
    if (o.mid) { haussmann(ctx, -700, 520, 800, '#f3e8d2', night); haussmann(ctx, 700, 520, 880, '#efe2c6', night); }
    ctx.fillStyle = '#9aa3ad'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); ctx.fillStyle = '#b8bfc7'; ctx.fillRect(X0, FLOOR, X1 - X0, 120); line(ctx, [X0, FLOOR, X1, FLOOR], 6); line(ctx, [X0, FLOOR + 120, X1, FLOOR + 120], 5);
    for (const x of [-1000, 1000]) { line(ctx, [x, FLOOR + 60, x, FLOOR - 760], 14, '#2b3a33'); ell(ctx, x, FLOOR - 790, 50, 40, night ? '#ffe28a' : '#e8f0d0', 5); }
  } };
  S.gare = { back(ctx, o, t) { // train station hall
    wall(ctx, '#e9dcc4'); ctx.beginPath(); ctx.moveTo(-1500, FLOOR - 300); ctx.lineTo(-1500, -1500); ctx.quadraticCurveTo(0, -2700, 1500, -1500); ctx.lineTo(1500, FLOOR - 300); ctx.closePath(); fs(ctx, '#bfe6fb', 8);
    ctx.save(); ctx.clip(); ctx.strokeStyle = '#7d8a99'; ctx.lineWidth = 8; for (let x = -1500; x <= 1500; x += 250) { ctx.beginPath(); ctx.moveTo(x, FLOOR); ctx.lineTo(x, -2600); ctx.stroke(); } for (let y = -2400; y < FLOOR; y += 220) { ctx.beginPath(); ctx.moveTo(-1500, y); ctx.lineTo(1500, y); ctx.stroke(); } ctx.restore();
    circ(ctx, 0, -1700, 150, '#fff', 8); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(ctx, [Math.sin(a) * 120, -1700 - Math.cos(a) * 120, Math.sin(a) * 135, -1700 - Math.cos(a) * 135], 6); } line(ctx, [0, -1700, 0, -1800], 9); line(ctx, [0, -1700, 70, -1700], 9);
    ctx.beginPath(); rr(ctx, -500, -1440, 1000, 130, 14); fs(ctx, '#2a4fa8'); otext(ctx, o.sign || 'PARIS', 0, -1375, 80, '#fff', { weight: 900, outline: 0 });
    floor(ctx, '#d8d2c6', 'tiles'); baseboard(ctx, '#9aa6c4');
  } };
  S.metro = { back(ctx, o, t) { // platform with white bevelled tiles
    wall(ctx, '#f4f4f0', 'tiles', '#d8dde2'); ctx.beginPath(); ctx.moveTo(X0, -1700); ctx.quadraticCurveTo(0, -2500, X1, -1700); ctx.lineTo(X1, TOP); ctx.lineTo(X0, TOP); ctx.closePath(); fs(ctx, '#3a3f4a', 0);
    ctx.beginPath(); rr(ctx, -360, -1500, 720, 140, 14); fs(ctx, '#2a4fa8'); otext(ctx, o.sign || 'MÉTRO', 0, -1430, 72, '#fff', { weight: 900, outline: 0 });
    for (const x of [-1150, 1150]) { ctx.beginPath(); rr(ctx, x - 200, -1250, 400, 260, 8); fs(ctx, '#ffd23f'); otext(ctx, 'PUB', x, -1120, 60, '#e8433b', { weight: 900, outline: 0 }); }
    floor(ctx, '#9aa3ad', 'planks', '#8a939d'); ctx.fillStyle = '#ffd23f'; ctx.fillRect(X0, FLOOR + 20, X1 - X0, 24);
    if (o.clock) { ctx.beginPath(); rr(ctx, 520, -1500, 300, 110, 12); fs(ctx, '#1d2433'); otext(ctx, o.clock, 670, -1445, 52, '#ffb02e', { weight: 800, outline: 0 }); }
  } };
  S.wagon = { back(ctx, o, t) { // inside a metro car
    wall(ctx, '#dfe4ea'); for (let i = -2; i <= 2; i++) { ctx.beginPath(); rr(ctx, i * 700 - 260, -1500, 520, 380, 40); fs(ctx, '#2b3340', 6); }
    ctx.fillStyle = '#c9ced6'; ctx.fillRect(X0, -2100, X1 - X0, 120); for (const x of [-1050, -350, 350, 1050]) line(ctx, [x, -2000, x, FLOOR], 16, '#c9a227');
    line(ctx, [X0, -1950, X1, -1950], 14, '#c9a227'); floor(ctx, '#7d8a99', 'planks'); baseboard(ctx, '#9aa6c4');
  } };
  S.studio = { back(ctx, o, t) { // tiny Parisian studio
    wall(ctx, o.wall || '#f2e6d8', 'dots', '#ead9c4'); floor(ctx, '#b98a5a', 'planks'); baseboard(ctx);
    ctx.save(); ctx.translate(o.winX !== undefined ? o.winX : 0, -1150); PROPS.cityWindow(ctx, {}); ctx.restore();
    if (o.bed !== false) { ctx.save(); ctx.translate(-700, FLOOR + 40); ctx.beginPath(); rr(ctx, -380, -260, 760, 200, 20); fs(ctx, '#4fa3e0'); ctx.beginPath(); rr(ctx, -380, -300, 220, 90, 30); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, -400, -400, 40, 400, 10); fs(ctx, '#8b5a2b'); ctx.restore(); }
    ctx.save(); ctx.translate(750, FLOOR); ctx.beginPath(); rr(ctx, -260, -480, 520, 480, 10); fs(ctx, '#e9ecef'); ctx.beginPath(); rr(ctx, -260, -500, 520, 40, 6); fs(ctx, '#c9ced6'); circ(ctx, -120, -530, 40, '#55555c', 4); circ(ctx, 60, -530, 40, '#55555c', 4); ctx.restore();
  } };
  function seaSky(ctx, o, t, horizon) {
    ctx.fillStyle = o.sky || '#8fd3f5'; ctx.fillRect(X0, TOP, X1 - X0, horizon - TOP);
    if (o.sun !== false) { ctx.save(); ctx.translate(o.sunX !== undefined ? o.sunX : 900, o.sunY !== undefined ? o.sunY : -1900); PROPS.sun(ctx, { r: 130, face: false }, t); ctx.restore(); }
    ell(ctx, -1000, -2000, 200, 50, '#fff', 0);
    ctx.fillStyle = o.sea || '#2fa7d8'; ctx.fillRect(X0, horizon, X1 - X0, BOT - horizon);
    ctx.strokeStyle = 'rgba(255,255,255,.5)'; ctx.lineWidth = 6; for (let y = horizon + 40, i = 0; y < BOT; y += 90, i++) for (let x = X0 + (i % 2) * 120 + (t * 30) % 240; x < X1; x += 240) { ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 30, y - 14, x + 60, y); ctx.stroke(); }
  }
  S.port = { back(ctx, o, t) { // Vieux-Port
    seaSky(ctx, o, t, -700);
    ctx.beginPath(); ctx.moveTo(-1800, -700); ctx.quadraticCurveTo(-900, -1350, -300, -1000); ctx.quadraticCurveTo(200, -800, 600, -700); ctx.closePath(); fs(ctx, '#c9b28a', 5);
    ctx.save(); ctx.translate(-700, -1180); ctx.beginPath(); rr(ctx, -50, -200, 100, 200, 6); fs(ctx, '#efe2c6'); poly(ctx, [-50, -200, 50, -200, 0, -290], '#efe2c6', 5); circ(ctx, 0, -320, 26, '#ffd23f', 4); ctx.beginPath(); rr(ctx, -160, -80, 320, 80, 6); fs(ctx, '#efe2c6'); ctx.restore();
    for (let i = 0; i < 5; i++) { ctx.save(); ctx.translate(-1300 + i * 620, -520); PROPS.boat(ctx, { k: .55, ph: i, color: ['#fff', '#ffd23f', '#e8433b', '#fff', '#4fa3e0'][i], stripe: ['#e8433b', '#2a4fa8', '#fff', '#58b368', '#fff'][i] }, t); ctx.restore(); }
    ctx.fillStyle = '#d8c7a6'; ctx.fillRect(X0, FLOOR - 160, X1 - X0, BOT - FLOOR + 160); line(ctx, [X0, FLOOR - 160, X1, FLOOR - 160], 6);
    for (const x of (o.palms || [-1250, 1250])) { ctx.save(); ctx.translate(x, FLOOR - 140); PROPS.palm(ctx, { k: 1.0 }, t); ctx.restore(); }
  } };
  S.road = { back(ctx, o, t) { // sunny street with pastel buildings + road
    ctx.fillStyle = '#8fd3f5'; ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (o.sun) { ctx.save(); ctx.translate(800, -1900); PROPS.sun(ctx, { r: 130, face: false }, t); ctx.restore(); }
    const cols = ['#f6d7a8', '#f4b79a', '#fbe7b5', '#e9c9a8', '#f2d6c4'];
    if (o.highway) { ctx.beginPath(); ctx.moveTo(X0, -700); ctx.quadraticCurveTo(-600, -1100, 200, -760); ctx.quadraticCurveTo(900, -500, X1, -900); ctx.lineTo(X1, FLOOR); ctx.lineTo(X0, FLOOR); ctx.closePath(); fs(ctx, '#8cc46a', 5);
      ctx.beginPath(); ctx.moveTo(X0, -420); ctx.quadraticCurveTo(0, -620, X1, -400); ctx.lineTo(X1, FLOOR); ctx.lineTo(X0, FLOOR); ctx.closePath(); fs(ctx, '#6db25c', 5);
      for (const x of [-1400, -900, -250, 450, 1150]) { line(ctx, [x, -380, x, -520], 14, '#8b5a2b'); circ(ctx, x, -580, 90, '#4f9a48', 5); }
      ctx.fillStyle = '#c9ced6'; ctx.fillRect(X0, FLOOR - 140, X1 - X0, 40); line(ctx, [X0, FLOOR - 140, X1, FLOOR - 140], 5); for (let x = X0; x < X1; x += 200) line(ctx, [x, FLOOR - 100, x, FLOOR], 8, '#8a9099'); } else
    for (let i = 0; i < 6; i++) { const x = -1600 + i * 600, h = 900 + (i % 3) * 180; ctx.beginPath(); rr(ctx, x - 280, FLOOR - h, 560, h, 0); fs(ctx, cols[i % 5]);
      for (let fy = FLOOR - h + 80; fy < FLOOR - 200; fy += 180) for (let fx = x - 200; fx < x + 220; fx += 140) { ctx.beginPath(); rr(ctx, fx - 30, fy, 60, 100, 4); fs(ctx, '#6fa8c9', 4); ctx.fillStyle = '#3e9c4c'; ctx.fillRect(fx - 44, fy, 12, 100); ctx.fillRect(fx + 32, fy, 12, 100); } }
    ctx.fillStyle = '#b8bfc7'; ctx.fillRect(X0, FLOOR, X1 - X0, 120); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    ctx.fillStyle = '#5a5f6a'; ctx.fillRect(X0, FLOOR + 120, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR + 120, X1, FLOOR + 120], 6);
    ctx.fillStyle = '#fff'; for (let x = X0; x < X1; x += 300) ctx.fillRect(x, FLOOR + 560, 160, 22);
    if (o.stop) { ctx.save(); ctx.translate(o.stop, FLOOR + 60); line(ctx, [0, 0, 0, -700], 12, '#55555c'); ctx.beginPath(); rr(ctx, -110, -820, 220, 140, 14); fs(ctx, '#2fb59a'); otext(ctx, 'BUS', 0, -750, 56, '#fff', { weight: 900, outline: 0 }); ctx.restore(); }
  } };
  S.beach = { back(ctx, o, t) {
    seaSky(ctx, o, t, -900);
    ctx.fillStyle = '#f3d9a0'; ctx.beginPath(); ctx.moveTo(X0, -460); for (let x = X0; x <= X1; x += 200) ctx.lineTo(x, -460 + Math.sin(x / 300 + t) * 14); ctx.lineTo(X1, BOT); ctx.lineTo(X0, BOT); ctx.closePath(); fs(ctx, '#f3d9a0', 5);
    const r = rng(9); ctx.fillStyle = '#e4c584'; for (let i = 0; i < 120; i++) { ctx.beginPath(); ctx.arc(X0 + r() * 3600, -400 + r() * 1700, 5, 0, 7); ctx.fill(); }
  } };
  S.calanque = { back(ctx, o, t) {
    seaSky(ctx, Object.assign({ sea: '#26c6c6' }, o), t, -500);
    ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.fillRect(X0, -500, X1 - X0, 30);
    ctx.beginPath(); ctx.moveTo(X0, TOP + 600); ctx.lineTo(-900, -1700); ctx.lineTo(-700, -900); ctx.lineTo(-500, -400); ctx.lineTo(-600, BOT); ctx.lineTo(X0, BOT); ctx.closePath(); fs(ctx, '#e9e2d0', 6);
    ctx.beginPath(); ctx.moveTo(X1, TOP + 400); ctx.lineTo(1000, -1900); ctx.lineTo(700, -1000); ctx.lineTo(560, -400); ctx.lineTo(650, BOT); ctx.lineTo(X1, BOT); ctx.closePath(); fs(ctx, '#ddd4bd', 6);
    for (const [x, y] of [[-1200, -1500], [-1000, -1100], [1200, -1600], [1000, -1250], [-1300, -600], [1300, -500]]) { circ(ctx, x, y, 70, '#5a9e4c', 5); circ(ctx, x + 60, y + 20, 50, '#6db25c', 4); }
    if (o.path) { ctx.beginPath(); ctx.moveTo(-1700, BOT); ctx.quadraticCurveTo(-600, 300, -1300, -400); ctx.quadraticCurveTo(-1700, -1000, -1100, -1700); ctx.lineWidth = 90; ctx.strokeStyle = '#c9b28a'; ctx.stroke(); }
  } };
  S.banlieue = { back(ctx, o, t) { // residential towers & blocks; o.night, o.shop (supermarket facade at o.shopX), o.trees
    const night = !!o.night; ctx.fillStyle = night ? '#2b2f5c' : (o.sky || '#9fd8f5'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (night) { const r = rng(11); ctx.fillStyle = '#fff'; for (let i = 0; i < 40; i++) { ctx.beginPath(); ctx.arc(X0 + r() * 3600, TOP + r() * 1200, 4, 0, 7); ctx.fill(); } circ(ctx, 900, -2100, 110, '#fff4c2', 5); }
    else { ell(ctx, -900, -2100, 200, 50, '#fff', 0); ell(ctx, 700, -2250, 180, 46, '#fff', 0); }
    const B = [[-1500, 520, 2300, '#e9d8b8'], [-900, 700, 1500, '#f3c9a8'], [-150, 460, 2600, '#d8e2ea'], [600, 760, 1700, '#f2dfa0'], [1350, 520, 2200, '#e8c4c0']];
    for (const [x, w, h, c] of B) { ctx.beginPath(); rr(ctx, x - w / 2, FLOOR - h, w, h, 0); fs(ctx, night ? '#5a5f86' : c, 5);
      const cols = Math.floor((w - 60) / 110), r2 = rng(Math.abs(x) + 3);
      for (let y = FLOOR - h + 60; y < FLOOR - 200; y += 130) for (let i = 0; i < cols; i++) { const fx = x - w / 2 + 60 + i * 110; const lit = night ? r2() < .55 : false;
        ctx.beginPath(); rr(ctx, fx, y, 70, 80, 4); fs(ctx, night ? (lit ? '#ffe28a' : '#3a3f66') : '#a9dcf3', 3); if (!night && i % 2 === 0) { ctx.fillStyle = 'rgba(0,0,0,.12)'; ctx.fillRect(fx - 8, y + 80, 86, 14); } }
      ctx.beginPath(); rr(ctx, x - 70, FLOOR - 200, 140, 200, 6); fs(ctx, night ? '#2b2f4a' : '#8b6a4a', 4); }
    if (o.shop) { const sx = o.shopX !== undefined ? o.shopX : 0; ctx.beginPath(); rr(ctx, sx - 600, FLOOR - 560, 1200, 560, 0); fs(ctx, '#f3f1ec', 6); ctx.beginPath(); rr(ctx, sx - 620, FLOOR - 640, 1240, 130, 10); fs(ctx, '#e8433b', 6);
      otext(ctx, o.shop === true ? 'SUPERMARCHÉ' : o.shop, sx, FLOOR - 575, 80, '#fff', { weight: 900, outline: 0 }); ctx.beginPath(); rr(ctx, sx - 520, FLOOR - 460, 1040, 380, 6); fs(ctx, night ? '#ffe9a8' : '#bfe6fb', 5); line(ctx, [sx, FLOOR - 460, sx, FLOOR - 80], 6); }
    if (o.trees !== false) for (const x of [-1250, -450, 350, 1150]) { line(ctx, [x, FLOOR, x, FLOOR - 260], 26, '#7a5230'); circ(ctx, x, FLOOR - 340, 130, night ? '#2f5a46' : '#58b368'); circ(ctx, x - 80, FLOOR - 280, 90, night ? '#2f5a46' : '#4fa35c'); circ(ctx, x + 80, FLOOR - 280, 90, night ? '#2f5a46' : '#4fa35c'); }
    if (o.sign) { ctx.save(); ctx.translate(o.signX !== undefined ? o.signX : 700, FLOOR); line(ctx, [-160, 0, -160, -520], 14, '#9aa3ad'); line(ctx, [160, 0, 160, -520], 14, '#9aa3ad'); ctx.beginPath(); rr(ctx, -300, -760, 600, 280, 16); fs(ctx, '#fff', 6); ctx.beginPath(); rr(ctx, -280, -740, 560, 240, 10); ctx.lineWidth = 12; ctx.strokeStyle = '#e8433b'; ctx.stroke(); otext(ctx, o.sign, 0, -620, o.signSize || 60, '#2b2b2b', { weight: 900, outline: 0 }); ctx.restore(); }
    ctx.fillStyle = night ? '#4a4d66' : '#b9b6b0'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    if (night) for (const x of [-800, 800]) { line(ctx, [x, FLOOR + 40, x, FLOOR - 720], 14, '#2b3a33'); ell(ctx, x, FLOOR - 750, 50, 40, '#fff6b0', 5); ctx.fillStyle = 'rgba(255,240,170,.12)'; ctx.beginPath(); ctx.moveTo(x - 40, FLOOR - 740); ctx.lineTo(x - 300, FLOOR + 80); ctx.lineTo(x + 300, FLOOR + 80); ctx.lineTo(x + 40, FLOOR - 740); ctx.fill(); }
  } };
  S.nice = { back(ctx, o, t) { // Baie des Anges: mountains, turquoise sea, promenade (blue chairs, palms) or pebble beach (o.beach)
    const H = -1000; seaSky(ctx, Object.assign({ sea: '#2ec4c9', sunX: 950, sunY: -2050 }, o), t, H);
    ctx.beginPath(); ctx.moveTo(X0, H); ctx.lineTo(X0, H - 420); ctx.lineTo(-1300, H - 640); ctx.lineTo(-1000, H - 380); ctx.lineTo(-700, H - 560); ctx.lineTo(-350, H - 260); ctx.lineTo(-100, H - 120); ctx.lineTo(-100, H); ctx.closePath(); fs(ctx, '#7d93a8', 5);
    poly(ctx, [-1300, H - 640, -1210, H - 560, -1380, H - 570], '#fff', 0); poly(ctx, [-700, H - 560, -630, H - 500, -770, H - 500], '#fff', 0);
    ctx.beginPath(); ctx.moveTo(-1100, H); ctx.quadraticCurveTo(-800, H - 220, -450, H); ctx.closePath(); fs(ctx, '#5e9a62', 4);
    for (let i = 0; i < 6; i++) { const x = -1500 + i * 120; ctx.beginPath(); rr(ctx, x, H - 70 - (i % 3) * 30, 100, 70 + (i % 3) * 30, 0); fs(ctx, ['#f6d7a8', '#f4b79a', '#fbe7b5'][i % 3], 3); }
    ctx.fillStyle = '#7fe0dc'; ctx.fillRect(X0, -520, X1 - X0, 60);
    if (o.beach) { ctx.fillStyle = '#c9c2b6'; ctx.beginPath(); ctx.moveTo(X0, -460); for (let x = X0; x <= X1; x += 200) ctx.lineTo(x, -460 + Math.sin(x / 300 + t) * 12); ctx.lineTo(X1, BOT); ctx.lineTo(X0, BOT); ctx.closePath(); fs(ctx, '#c9c2b6', 5);
      const r = rng(13); for (let i = 0; i < 260; i++) { const x = X0 + r() * 3600, y = -420 + r() * 1700; ell(ctx, x, y, 14 + r() * 10, 9 + r() * 6, ['#b0a89a', '#ddd6ca', '#a39b8c'][i % 3], 0); } return; }
    // promenade: railing, pavement, palms, blue chairs
    ctx.fillStyle = '#e9e1cf'; ctx.fillRect(X0, -460, X1 - X0, FLOOR + 460); ctx.fillStyle = '#d6ccb5'; for (let x = X0; x < X1; x += 180) ctx.fillRect(x, -460, 6, FLOOR + 460);
    line(ctx, [X0, -560, X1, -560], 10, '#f3f1ec'); line(ctx, [X0, -470, X1, -470], 8, '#f3f1ec'); for (let x = X0; x < X1; x += 90) line(ctx, [x, -560, x, -470], 6, '#f3f1ec');
    ctx.fillStyle = '#9aa3ad'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    if (o.palms !== false) for (const x of [-1200, 1200, -400, 400]) { ctx.save(); ctx.translate(x, -420); PROPS.palm(ctx, { k: 1.25 }, t); ctx.restore(); }
    if (o.chairs !== false) for (const x of [-900, -700, 700, 900]) { ctx.save(); ctx.translate(x, -200); ctx.beginPath(); rr(ctx, -50, -170, 90, 150, 10); fs(ctx, '#2f7fd8', 5); ctx.beginPath(); rr(ctx, -70, -40, 130, 30, 8); fs(ctx, '#2f7fd8', 5); line(ctx, [-60, -10, -60, 60], 8); line(ctx, [50, -10, 50, 60], 8); ctx.restore(); }
  } };
  S.defense = { back(ctx, o, t) { // La Défense: glass towers, Grande Arche, esplanade
    ctx.fillStyle = o.sky || '#9fd8f5'; ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP); ell(ctx, -800, -2200, 200, 50, '#fff', 0); ell(ctx, 900, -2050, 160, 44, '#fff', 0);
    const T = [[-1450, 420, 2500, '#6fa8c9'], [-950, 360, 1900, '#8fbad3'], [950, 380, 2200, '#5f97b8'], [1450, 460, 2700, '#7fb0cc'], [-1750, 300, 1600, '#a3c6da'], [1750, 300, 1700, '#9cc0d6']];
    for (const [x, w, h, c] of T) { ctx.beginPath(); rr(ctx, x - w / 2, FLOOR - h, w, h, 0); fs(ctx, c, 5); ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 3;
      for (let y = FLOOR - h + 60; y < FLOOR; y += 60) { ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.lineTo(x + w / 2, y); ctx.stroke(); } for (let xx = x - w / 2 + 60; xx < x + w / 2; xx += 60) { ctx.beginPath(); ctx.moveTo(xx, FLOOR - h); ctx.lineTo(xx, FLOOR); ctx.stroke(); }
      ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.beginPath(); ctx.moveTo(x - w / 2 + 20, FLOOR - h + 40); ctx.lineTo(x - w / 2 + 90, FLOOR - h + 40); ctx.lineTo(x - w / 2 + 20, FLOOR - h + 400); ctx.fill(); }
    if (o.arche !== false) { const ax = o.archeX || 0, S = 1300; ctx.beginPath(); ctx.rect(ax - S / 2, FLOOR - S, S, S); ctx.rect(ax - S / 2 + 200, FLOOR - S + 200, S - 400, S - 200); fs(ctx, '#f3f1ec', 6); ctx.fill('evenodd');
      ctx.beginPath(); ctx.rect(ax - S / 2, FLOOR - S, S, S); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke(); ctx.beginPath(); ctx.rect(ax - S / 2 + 200, FLOOR - S + 200, S - 400, S - 200); ctx.stroke();
      ctx.fillStyle = '#9fd8f5'; ctx.fillRect(ax - S / 2 + 203, FLOOR - S + 203, S - 406, S - 206); ctx.strokeStyle = 'rgba(0,0,0,.12)'; ctx.lineWidth = 3; for (let y = FLOOR - S + 40; y < FLOOR - S + 200; y += 40) { ctx.beginPath(); ctx.moveTo(ax - S / 2, y); ctx.lineTo(ax + S / 2, y); ctx.stroke(); } }
    ctx.fillStyle = '#d9d4cb'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6); ctx.strokeStyle = 'rgba(0,0,0,.08)'; ctx.lineWidth = 4; for (let x = X0; x < X1; x += 200) { ctx.beginPath(); ctx.moveTo(x, FLOOR); ctx.lineTo(x * 1.6, BOT); ctx.stroke(); }
  } };
  S.market = { back(ctx, o, t) { // supermarket aisle with shelves; o.checkout draws a till counter in front
    wall(ctx, '#f3f1ec'); floor(ctx, '#e3e6ea', 'tiles', '#d3d8de'); ctx.beginPath(); rr(ctx, -700, -1720, 1400, 120, 12); fs(ctx, '#e8433b', 5); otext(ctx, o.sign || 'SUPERMARCHÉ', 0, -1660, 70, '#fff', { weight: 900, outline: 0 });
    const cols = ['#e8433b', '#ffd23f', '#4fa3e0', '#58b368', '#ff9a3c', '#a77bd8', '#f3f1ec']; const r = rng(21);
    for (const sx of [-1100, 0, 1100]) { ctx.beginPath(); rr(ctx, sx - 480, -1500, 960, 1500 + FLOOR, 6); fs(ctx, '#c9ced6', 5);
      for (let y = -1400; y < FLOOR - 60; y += 260) { line(ctx, [sx - 470, y + 200, sx + 470, y + 200], 12, '#9aa3ad'); for (let x = sx - 440; x < sx + 430; x += 90) { const h = 110 + r() * 70; ctx.beginPath(); rr(ctx, x, y + 194 - h, 74, h, 8); fs(ctx, cols[Math.floor(r() * 7)], 4); } } }
    if (o.checkout) { ctx.beginPath(); rr(ctx, -900, FLOOR - 380, 1800, 380, 10); fs(ctx, '#2a4fa8', 6); ctx.fillStyle = '#2b2b30'; ctx.fillRect(-880, FLOOR - 390, 1760, 40); ctx.beginPath(); rr(ctx, 450, FLOOR - 620, 260, 200, 12); fs(ctx, '#2b2b30', 5); otext(ctx, o.amount || '30,00 €', 580, FLOOR - 520, 46, '#58d36a', { weight: 900, outline: 0 }); }
  } };
  S.jardin = { back(ctx, o, t) { // suburban garden: house, fence, lawn, tree, flowers
    ctx.fillStyle = '#9fd8f5'; ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP); circ(ctx, 900, -2000, 130, '#ffd23f', 5); ell(ctx, -800, -2100, 200, 50, '#fff', 0);
    ctx.beginPath(); rr(ctx, -1500, FLOOR - 1200, 1300, 1200, 0); fs(ctx, '#f3e0c8', 6); poly(ctx, [-1600, FLOOR - 1200, -100, FLOOR - 1200, -850, FLOOR - 1700], '#c0573a', 6);
    for (const x of [-1250, -700]) { ctx.beginPath(); rr(ctx, x - 110, FLOOR - 1000, 220, 240, 6); fs(ctx, '#a9dcf3', 5); line(ctx, [x, FLOOR - 1000, x, FLOOR - 760], 6, '#fff'); ctx.fillStyle = '#3f7fb0'; ctx.fillRect(x - 160, FLOOR - 1000, 40, 240); ctx.fillRect(x + 120, FLOOR - 1000, 40, 240); }
    ctx.beginPath(); rr(ctx, -560, FLOOR - 460, 200, 460, 8); fs(ctx, '#8b5a3c', 5);
    for (let x = -100; x < X1; x += 90) { ctx.beginPath(); rr(ctx, x, FLOOR - 340, 60, 340, [30, 30, 0, 0]); fs(ctx, '#fff', 4); } line(ctx, [-100, FLOOR - 250, X1, FLOOR - 250], 14, '#fff');
    line(ctx, [900, FLOOR, 900, FLOOR - 500], 40, '#7a5230'); circ(ctx, 900, FLOOR - 700, 300, '#58b368', 6); circ(ctx, 700, FLOOR - 560, 180, '#4fa35c', 5); circ(ctx, 1100, FLOOR - 560, 180, '#4fa35c', 5);
    ctx.fillStyle = '#7cc46a'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    const r = rng(31); for (let i = 0; i < 40; i++) { const x = X0 + r() * 3600, y = FLOOR + 60 + r() * 900; circ(ctx, x, y, 14, ['#ff7a6b', '#ffd23f', '#fff', '#a77bd8'][i % 4], 3); circ(ctx, x, y, 5, '#ffb02e', 0); }
  } };
  S.nantes = { back(ctx, o, t) { // Nantes: tuffeau facades, château des ducs, yellow Titan crane, Loire quay; o.rain (grey), o.castle, o.crane
    const rain = !!o.rain; ctx.fillStyle = rain ? '#a9b2be' : (o.sky || '#9fd8f5'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (rain) { for (const [x, y, w] of [[-900, -2000, 450], [500, -2150, 520], [0, -1850, 360]]) ell(ctx, x, y, w, 130, '#8e98a6', 0); } else { circ(ctx, 950, -2100, 120, '#ffd23f', 5); ell(ctx, -800, -2150, 200, 50, '#fff', 0); }
    if (o.crane !== false) { ctx.save(); ctx.translate(o.craneX !== undefined ? o.craneX : 1150, -560); const Y = '#ffd23f'; ctx.beginPath(); rr(ctx, -70, -1300, 140, 1300, 0); fs(ctx, Y, 5);
      for (let y = -1250; y < 0; y += 110) { line(ctx, [-70, y, 70, y + 110], 6); line(ctx, [70, y, -70, y + 110], 6); }
      ctx.beginPath(); rr(ctx, -900, -1420, 1400, 110, 0); fs(ctx, Y, 5); for (let x = -880; x < 480; x += 110) line(ctx, [x, -1420, x + 110, -1310], 6); ctx.beginPath(); rr(ctx, -120, -1520, 240, 110, 10); fs(ctx, Y, 5); line(ctx, [-800, -1310, -800, -1000], 6); ctx.restore(); }
    if (o.castle !== false) { ctx.save(); ctx.translate(o.castleX !== undefined ? o.castleX : -900, -560); const C = '#efe6d2'; ctx.beginPath(); rr(ctx, -520, -560, 1040, 560, 0); fs(ctx, C, 6);
      for (let x = -500; x < 520; x += 80) { ctx.beginPath(); rr(ctx, x, -610, 50, 60, 0); fs(ctx, C, 5); }
      for (const tx of [-520, 520]) { ctx.beginPath(); rr(ctx, tx - 130, -760, 260, 760, 0); fs(ctx, C, 6); poly(ctx, [tx - 150, -760, tx + 150, -760, tx, -980], '#5a6a7e', 6); ctx.beginPath(); rr(ctx, tx - 30, -600, 60, 110, [30, 30, 0, 0]); fs(ctx, '#3a3f52', 4); }
      ctx.beginPath(); ctx.moveTo(-120, 0); ctx.lineTo(-120, -220); ctx.arc(0, -220, 120, Math.PI, 0); ctx.lineTo(120, 0); ctx.closePath(); fs(ctx, '#6b4a2e', 5); ctx.restore(); }
    if (o.bourse) { ctx.save(); ctx.translate(o.bourseX !== undefined ? o.bourseX : -700, -560); const C = '#f1e7cf';
      ctx.beginPath(); rr(ctx, -620, -640, 1240, 640, 0); fs(ctx, C, 6); poly(ctx, [-640, -640, 640, -640, 580, -760, -580, -760], '#5a6a7e', 6);
      ctx.beginPath(); rr(ctx, -170, -720, 340, 720, 0); fs(ctx, '#f6eedb', 6); poly(ctx, [-200, -720, 200, -720, 0, -860], '#f6eedb', 6); circ(ctx, 0, -770, 26, '#e8c24a', 4);
      for (const fy of [-560, -340]) for (let fx = -560; fx < 600; fx += 110) { if (Math.abs(fx) < 170) continue; ctx.beginPath(); rr(ctx, fx - 26, fy, 52, 120, [26, 26, 0, 0]); fs(ctx, '#a9dcf3', 3); }
      for (const fx of [-110, 0, 110]) { ctx.beginPath(); rr(ctx, fx - 30, -600, 60, 150, [30, 30, 0, 0]); fs(ctx, '#a9dcf3', 3); line(ctx, [fx - 55, -620, fx - 55, 0], 10, '#e3d6b8'); }
      ctx.beginPath(); rr(ctx, -60, -160, 120, 160, [60, 60, 0, 0]); fs(ctx, '#6b4a2e', 4); ctx.restore(); }
    // tuffeau facades with slate roofs
    const fac = ['#f3ecdc', '#ece2cb', '#f6efe0', '#e8dcc2'];
    for (let i = 0; i < 6; i++) { const x = (o.facX !== undefined ? o.facX : 150) + i * 300; if ((o.castle !== false || o.bourse) && x < -300 + (o.bourse ? (o.bourseX !== undefined ? o.bourseX + 700 : 0) + 280 : 0)) continue; const h = 820 + (i * 41 % 3) * 90; ctx.beginPath(); rr(ctx, x - 150, -560 - h, 300, h, 0); fs(ctx, fac[i % 4], 4);
      poly(ctx, [x - 160, -560 - h, x + 160, -560 - h, x + 110, -660 - h, x - 110, -660 - h], '#5a6a7e', 4);
      for (let fy = -500 - h; fy < -640; fy += 150) for (const fx of [x - 70, x + 70]) { ctx.beginPath(); rr(ctx, fx - 28, fy, 56, 96, 4); fs(ctx, rain ? '#8aa4bd' : '#a9dcf3', 3); line(ctx, [fx - 40, fy + 100, fx + 40, fy + 100], 6, '#2b2b30'); } }
    ctx.fillStyle = rain ? '#6f8597' : '#5aa6c9'; ctx.fillRect(X0, -560, X1 - X0, 260); ctx.strokeStyle = 'rgba(255,255,255,.45)'; ctx.lineWidth = 5; for (let x = X0 + (t * 40) % 200; x < X1; x += 200) { ctx.beginPath(); ctx.moveTo(x, -460); ctx.quadraticCurveTo(x + 30, -472, x + 60, -460); ctx.stroke(); }
    ctx.fillStyle = '#cfc8b8'; ctx.fillRect(X0, -300, X1 - X0, 180); line(ctx, [X0, -300, X1, -300], 6);
    ctx.fillStyle = rain ? '#8d95a0' : '#bdb6a8'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    if (rain) { ctx.fillStyle = 'rgba(255,255,255,.18)'; for (const x of [-700, 200, 900]) ell(ctx, x, FLOOR + 220, 260, 40, 'rgba(180,200,220,.5)', 0); }
  } };
  S.toulouse = { back(ctx, o, t) { // la Ville rose: pink-brick facades, arcades, sun; o.heat (orange sky), o.capitole, o.terrace
    const heat = !!o.heat; ctx.fillStyle = heat ? '#ffc27a' : (o.sky || '#8fd3f7'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (o.sun !== false) { const sx = o.sunX !== undefined ? o.sunX : 700, sy = -2100; ctx.save(); ctx.translate(sx, sy); ctx.rotate(t * .3); for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); line(ctx, [0, 190, 0, 260], 14, heat ? '#ff8a2a' : '#ffd23f'); } ctx.restore(); circ(ctx, sx, sy, 160, heat ? '#ff9a3c' : '#ffd23f', 6); }
    const cols = ['#e8907a', '#d9765f', '#f0a48c', '#cf6c58', '#e99c86', '#dc8270'];
    for (let i = 0; i < 12; i++) { const x = -1700 + i * 300, h = 900 + (i * 53 % 4) * 110; ctx.beginPath(); rr(ctx, x - 150, FLOOR - h, 300, h, 0); fs(ctx, cols[i % 6], 4);
      ctx.strokeStyle = 'rgba(140,50,35,.25)'; ctx.lineWidth = 3; for (let y = FLOOR - h + 30; y < FLOOR; y += 34) { ctx.beginPath(); ctx.moveTo(x - 148, y); ctx.lineTo(x + 148, y); ctx.stroke(); }
      ctx.beginPath(); rr(ctx, x - 150, FLOOR - h, 300, h, 0); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke(); poly(ctx, [x - 160, FLOOR - h, x + 160, FLOOR - h, x + 140, FLOOR - h - 40, x - 140, FLOOR - h - 40], '#a8452f', 4);
      for (let fy = FLOOR - h + 80; fy < FLOOR - 420; fy += 150) for (const fx of [x - 70, x + 70]) { ctx.beginPath(); rr(ctx, fx - 28, fy, 56, 96, [28, 28, 4, 4]); fs(ctx, heat ? '#ffe2b8' : '#a9dcf3', 3); ctx.fillStyle = '#3f7fb0'; ctx.fillRect(fx - 40, fy + 10, 10, 86); ctx.fillRect(fx + 30, fy + 10, 10, 86); }
      ctx.beginPath(); ctx.moveTo(x - 110, FLOOR); ctx.lineTo(x - 110, FLOOR - 220); ctx.arc(x, FLOOR - 220, 110, Math.PI, 0); ctx.lineTo(x + 110, FLOOR); ctx.closePath(); fs(ctx, '#7a3a2c', 4); }
    if (o.capitole) { const w = 1300; ctx.beginPath(); rr(ctx, -w / 2, FLOOR - 1300, w, 1300, 0); fs(ctx, '#e7a08a', 6); ctx.beginPath(); rr(ctx, -260, FLOOR - 1300, 520, 1300, 0); fs(ctx, '#f3ead9', 6);
      for (let i = 0; i < 8; i++) { const cx = -210 + i * 60; ctx.beginPath(); rr(ctx, cx - 14, FLOOR - 1180, 28, 700, 6); fs(ctx, '#fff', 4); }
      poly(ctx, [-300, FLOOR - 1300, 300, FLOOR - 1300, 0, FLOOR - 1480], '#f3ead9', 6); otext(ctx, 'CAPITOLE', 0, FLOOR - 1240, 46, '#a8452f', { weight: 900, outline: 0 });
      for (let i = -3; i <= 3; i++) { if (Math.abs(i) < 2) continue; for (let r = 0; r < 4; r++) { ctx.beginPath(); rr(ctx, i * 160 - 34, FLOOR - 1180 + r * 240, 68, 130, [34, 34, 4, 4]); fs(ctx, '#a9dcf3', 4); } } }
    ctx.fillStyle = '#d8c3a8'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    const r = rng(7); ctx.fillStyle = 'rgba(120,60,40,.1)'; for (let i = 0; i < 80; i++) { ctx.beginPath(); ctx.arc(X0 + r() * 3600, FLOOR + 40 + r() * 1200, 14, 0, 7); ctx.fill(); }
    if (o.terrace) for (const [x, c] of [[-1100, '#e8433b'], [-400, '#2fb59a'], [400, '#ffd23f'], [1100, '#4fa3e0']]) { ctx.save(); ctx.translate(x, FLOOR + 10); PROPS.parasol(ctx, { color: c, k: .9 }); ctx.restore(); ell(ctx, x, FLOOR - 160, 110, 22, '#fff', 4); line(ctx, [x, FLOOR - 150, x, FLOOR], 8); }
    if (heat) { ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 6; for (let i = 0; i < 8; i++) { const x = -1400 + i * 400, y = -1500 + Math.sin(t * 2 + i) * 30; ctx.beginPath(); ctx.moveTo(x, y); ctx.bezierCurveTo(x + 40, y - 60, x - 40, y - 120, x, y - 180); ctx.stroke(); } }
  } };
  S.lyon = { back(ctx, o, t) { // quais du Rhône / Saône with Fourvière and colourful facades
    const winter = !!o.winter; ctx.fillStyle = winter ? '#aab3c0' : (o.sky || '#9fd8f5'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (winter) { ell(ctx, -700, -2000, 400, 120, '#959fae', 0); ell(ctx, 600, -2200, 450, 130, '#959fae', 0); ell(ctx, 0, -1800, 300, 90, '#9ea8b6', 0); } else { ell(ctx, -900, -2100, 200, 50, '#fff', 0); ell(ctx, 800, -2300, 180, 46, '#fff', 0); }
    // Fourvière hill + basilica
    ctx.beginPath(); ctx.moveTo(X0, -900); ctx.quadraticCurveTo(-200, -1900, X1, -1000); ctx.lineTo(X1, FLOOR); ctx.lineTo(X0, FLOOR); ctx.closePath(); fs(ctx, winter ? '#7f9a78' : '#6db25c', 5);
    ctx.save(); ctx.translate(o.basX !== undefined ? o.basX : -250, -1640); const bc = '#f3efe4'; ctx.beginPath(); rr(ctx, -220, -160, 440, 160, 6); fs(ctx, bc);
    for (const x of [-200, 200]) { ctx.beginPath(); rr(ctx, x - 40, -320, 80, 320, 6); fs(ctx, bc); poly(ctx, [x - 46, -320, x + 46, -320, x, -380], bc, 5); }
    ctx.beginPath(); rr(ctx, -60, -260, 120, 100, 6); fs(ctx, bc); circ(ctx, 0, -300, 50, bc); line(ctx, [0, -350, 0, -420], 6); circ(ctx, 0, -440, 16, '#ffd23f', 4); ctx.restore();
    // facades (Vieux-Lyon colours)
    const cols = ['#f4b183', '#f7d08a', '#e88f7a', '#f2c6a0', '#e9a96a', '#f6dfa4', '#d9826a'];
    for (let i = 0; i < 12; i++) { const x = -1700 + i * 300, h = 520 + (i * 37 % 4) * 70; ctx.beginPath(); rr(ctx, x - 150, -560 - h, 300, h, 0); fs(ctx, cols[i % 7], 4);
      poly(ctx, [x - 160, -560 - h, x + 160, -560 - h, x + 120, -620 - h, x - 120, -620 - h], '#b5583e', 4);
      for (let fy = -500 - h; fy < -620; fy += 130) for (const fx of [x - 70, x + 70]) { ctx.beginPath(); rr(ctx, fx - 26, fy, 52, 80, 4); fs(ctx, winter ? '#8aa4bd' : '#9fd0ec', 3); ctx.fillStyle = '#5a9e7a'; ctx.fillRect(fx - 38, fy, 10, 80); ctx.fillRect(fx + 28, fy, 10, 80); } }
    // river + quay
    ctx.fillStyle = winter ? '#6f8fa8' : '#3f9fd0'; ctx.fillRect(X0, -560, X1 - X0, 260); ctx.strokeStyle = 'rgba(255,255,255,.45)'; ctx.lineWidth = 5; for (let x = X0 + (t * 40) % 200; x < X1; x += 200) { ctx.beginPath(); ctx.moveTo(x, -460); ctx.quadraticCurveTo(x + 30, -472, x + 60, -460); ctx.stroke(); }
    if (o.bridge !== false) { ctx.beginPath(); ctx.moveTo(-900, -560); ctx.lineTo(500, -560); ctx.lineTo(500, -520); for (let x = 500; x > -900; x -= 280) ctx.quadraticCurveTo(x - 140, -380, x - 280, -520); ctx.closePath(); fs(ctx, '#c9b28a', 5); }
    ctx.fillStyle = '#c9c2b4'; ctx.fillRect(X0, -300, X1 - X0, 180); line(ctx, [X0, -300, X1, -300], 6); for (let x = X0; x < X1; x += 120) line(ctx, [x, -300, x, -380], 6, '#55555c'); line(ctx, [X0, -380, X1, -380], 6, '#55555c');
    ctx.fillStyle = winter ? '#9aa1aa' : '#b8b0a2'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    const r = rng(4); ctx.fillStyle = 'rgba(0,0,0,.08)'; for (let i = 0; i < 80; i++) { ctx.beginPath(); ctx.arc(X0 + r() * 3600, FLOOR + 40 + r() * 1200, 14, 0, 7); ctx.fill(); }
    if (o.lamps !== false) for (const x of [-1100, 1100]) { line(ctx, [x, FLOOR + 40, x, FLOOR - 720], 14, '#2b3a33'); ell(ctx, x, FLOOR - 750, 50, 40, winter ? '#fff6b0' : '#e8f0d0', 5); }
  } };
  S.lille = { back(ctx, o, t) { // Grand-Place: Flemish stepped-gable facades, belfry, cobbles; o.rain (grey sky), o.night, o.belfry, o.belX
    const grey = !!o.rain, night = !!o.night; ctx.fillStyle = night ? '#2b2f5c' : grey ? '#9aa3b0' : (o.sky || '#9fd8f5'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (grey) { for (const [x, y, w] of [[-900, -2100, 460], [500, -2250, 520], [-100, -1850, 380], [1100, -1950, 380]]) { ell(ctx, x, y, w, 130, '#7f8896', 0); ell(ctx, x + w * .4, y - 60, w * .5, 110, '#7f8896', 0); } }
    else if (!night) { ell(ctx, -900, -2100, 200, 50, '#fff', 0); ell(ctx, 800, -2300, 180, 46, '#fff', 0); }
    if (o.belfry !== false) { ctx.save(); ctx.translate(o.belX !== undefined ? o.belX : 650, FLOOR - 1100); const bc = '#d98a5a';
      ctx.beginPath(); rr(ctx, -110, -1300, 220, 1300, 0); fs(ctx, bc); for (let y = -1200; y < -100; y += 160) { ctx.beginPath(); rr(ctx, -30, y, 60, 100, 30); fs(ctx, '#3d4a73', 4); }
      ctx.beginPath(); rr(ctx, -140, -1420, 280, 140, 6); fs(ctx, '#f3e3c9'); circ(ctx, 0, -1350, 52, '#fff', 5); line(ctx, [0, -1350, 0, -1385], 5); line(ctx, [0, -1350, 25, -1350], 5);
      poly(ctx, [-150, -1420, 150, -1420, 0, -1700], '#4f7f6a', 5); line(ctx, [0, -1700, 0, -1790], 6); circ(ctx, 0, -1800, 16, '#ffd23f', 4); ctx.restore(); }
    const cols = ['#c8553d', '#f2c14e', '#e8e0cf', '#d9826a', '#a7c4a0', '#f4b183', '#b5583e'];
    for (let i = 0; i < 12; i++) { const x = -1650 + i * 300, h = 640 + (i * 37 % 4) * 70, c = cols[i % 7], top = FLOOR - h;
      if (o.belfry !== false && Math.abs(x - (o.belX !== undefined ? o.belX : 650)) < 160 && h < 700) continue;
      ctx.beginPath(); ctx.moveTo(x - 150, FLOOR); ctx.lineTo(x - 150, top); const st = 4, sw = 150 / st, sh = 60; for (let k = 0; k < st; k++) { ctx.lineTo(x - 150 + k * sw, top - k * sh); ctx.lineTo(x - 150 + (k + 1) * sw, top - k * sh); ctx.lineTo(x - 150 + (k + 1) * sw, top - (k + 1) * sh); }
      for (let k = st - 1; k >= 0; k--) { ctx.lineTo(x + 150 - k * sw, top - (k + 1) * sh); ctx.lineTo(x + 150 - k * sw, top - k * sh); ctx.lineTo(x + 150 - (k + 1) * sw + sw, top - k * sh); } ctx.lineTo(x + 150, FLOOR); ctx.closePath(); fs(ctx, c, 4);
      circ(ctx, x, top - 120, 26, night ? '#ffe9a0' : '#9fd0ec', 3);
      for (let fy = top + 50; fy < FLOOR - 300; fy += 150) for (const fx of [x - 70, x + 70]) { ctx.beginPath(); rr(ctx, fx - 30, fy, 60, 96, 4); fs(ctx, night ? '#ffe9a0' : grey ? '#8aa4bd' : '#9fd0ec', 3); ctx.fillStyle = shade(c, -.25); ctx.fillRect(fx - 36, fy + 96, 72, 10); }
      ctx.beginPath(); rr(ctx, x - 130, FLOOR - 260, 260, 260, 0); fs(ctx, shade(c, -.12), 4); ctx.beginPath(); ctx.moveTo(x - 60, FLOOR); ctx.lineTo(x - 60, FLOOR - 160); ctx.arc(x, FLOOR - 160, 60, Math.PI, 0); ctx.lineTo(x + 60, FLOOR); fs(ctx, night ? '#ffd98a' : '#6b4a2a', 4);
      if (o.awnings !== false && i % 2) { poly(ctx, [x - 140, FLOOR - 300, x + 140, FLOOR - 300, x + 160, FLOOR - 220, x - 160, FLOOR - 220], ['#e8433b', '#2f7f5a', '#2a4fa8'][i % 3], 4); } }
    ctx.fillStyle = grey ? '#8d8a84' : '#b3a998'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    ctx.strokeStyle = 'rgba(0,0,0,.16)'; ctx.lineWidth = 4; for (let row = 0, y = FLOOR + 50; y < BOT; y += 50 + row * 6, row++) { line(ctx, [X0, y, X1, y], 4, 'rgba(0,0,0,.16)'); const w = 90 + row * 10; for (let x = X0 + (row % 2) * w / 2; x < X1; x += w) line(ctx, [x, y, x, y - 50 - (row - 1) * 6], 4, 'rgba(0,0,0,.16)'); }
    if (grey) { ctx.fillStyle = 'rgba(120,150,190,.35)'; for (const [x, y] of [[-700, FLOOR + 300], [300, FLOOR + 500], [900, FLOOR + 250]]) ell(ctx, x, y, 260, 40, 'rgba(120,150,190,.4)', 0); }
    if (o.lamps !== false) for (const x of [-1100, 1100]) { line(ctx, [x, FLOOR + 40, x, FLOOR - 720], 14, '#2b2b30'); ell(ctx, x, FLOOR - 750, 50, 40, night ? '#fff6b0' : '#e8f0d0', 5); }
  } };
  S.rennes = { back(ctx, o, t) { // Rennes: maisons à colombages (pans de bois), toits d'ardoise, pavés; o.rain, o.night, o.sun
    const grey = !!o.rain, night = !!o.night; ctx.fillStyle = night ? '#2b2f5c' : grey ? '#9aa3b0' : (o.sky || '#9fd8f5'); ctx.fillRect(X0, TOP, X1 - X0, FLOOR - TOP);
    if (grey) { for (const [x, y, w] of [[-900, -2100, 460], [500, -2250, 520], [-100, -1850, 380], [1100, -1950, 380]]) { ell(ctx, x, y, w, 130, '#7f8896', 0); ell(ctx, x + w * .4, y - 60, w * .5, 110, '#7f8896', 0); } }
    else if (!night) { ell(ctx, -900, -2100, 200, 50, '#fff', 0); ell(ctx, 800, -2300, 180, 46, '#fff', 0); }
    if (o.sun && !grey && !night) { ctx.save(); ctx.translate(o.sunX || 700, -1900); PROPS.sun(ctx, { r: 130, face: false }, t); ctx.restore(); }
    const cols = ['#f2c14e', '#e88f7a', '#a7c4e0', '#f4e3c3', '#c6a2d8', '#9fd0a8', '#f4b183'], beam = '#5a3825';
    for (let i = 0; i < 11; i++) { const x = -1650 + i * 330, h = 700 + (i * 37 % 4) * 80, c = cols[i % 7], top = FLOOR - h, w = 160;
      ctx.beginPath(); rr(ctx, x - w, top, 2 * w, h, 0); fs(ctx, c, 5);
      poly(ctx, [x - w - 20, top, x + w + 20, top, x, top - 260], night ? '#3a4152' : '#5d6675', 5); if (!night) { ctx.beginPath(); rr(ctx, x - 40, top - 170, 80, 90, 6); fs(ctx, c, 4); }
      ctx.lineCap = 'round'; for (let fy = top + 20; fy < FLOOR - 40; fy += 200) { line(ctx, [x - w, fy, x + w, fy], 12, beam); line(ctx, [x - w, fy + 180, x - w + 70, fy], 9, beam); line(ctx, [x + w, fy + 180, x + w - 70, fy], 9, beam); line(ctx, [x, fy, x, fy + 200], 10, beam); }
      line(ctx, [x - w, top, x - w, FLOOR], 12, beam); line(ctx, [x + w, top, x + w, FLOOR], 12, beam);
      for (let fy = top + 60; fy < FLOOR - 280; fy += 200) for (const fx of [x - 80, x + 80]) { ctx.beginPath(); rr(ctx, fx - 30, fy, 60, 90, 4); fs(ctx, night ? '#ffe9a0' : grey ? '#8aa4bd' : '#9fd0ec', 4); }
      ctx.beginPath(); ctx.moveTo(x - 55, FLOOR); ctx.lineTo(x - 55, FLOOR - 150); ctx.arc(x, FLOOR - 150, 55, Math.PI, 0); ctx.lineTo(x + 55, FLOOR); fs(ctx, night ? '#ffd98a' : '#6b4a2a', 4);
      if (o.awnings !== false && i % 3 === 1) poly(ctx, [x - 150, FLOOR - 240, x + 150, FLOOR - 240, x + 170, FLOOR - 170, x - 170, FLOOR - 170], ['#e8433b', '#2a4fa8', '#2f7f5a'][i % 3], 4); }
    ctx.fillStyle = grey ? '#8d8a84' : night ? '#55576a' : '#b3a998'; ctx.fillRect(X0, FLOOR, X1 - X0, BOT - FLOOR); line(ctx, [X0, FLOOR, X1, FLOOR], 6);
    for (let row = 0, y = FLOOR + 50; y < BOT; y += 50 + row * 6, row++) { line(ctx, [X0, y, X1, y], 4, 'rgba(0,0,0,.16)'); const w = 90 + row * 10; for (let x = X0 + (row % 2) * w / 2; x < X1; x += w) line(ctx, [x, y, x, y - 50 - (row - 1) * 6], 4, 'rgba(0,0,0,.16)'); }
    if (grey) for (const [x, y] of [[-700, FLOOR + 300], [300, FLOOR + 500], [900, FLOOR + 250]]) ell(ctx, x, y, 260, 40, 'rgba(120,150,190,.4)', 0);
    if (o.lamps !== false) for (const x of [-1100, 1100]) { line(ctx, [x, FLOOR + 40, x, FLOOR - 720], 14, '#2b2b30'); ell(ctx, x, FLOOR - 750, 50, 40, night ? '#fff6b0' : '#e8f0d0', 5); }
  } };
  S.slope = { back(ctx, o, t) { // steep street: draw tilted ground, use with camera roll for drama
    ctx.fillStyle = o.sky || '#9fd8f5'; ctx.fillRect(X0, TOP, X1 - X0, BOT - TOP);
    ctx.save(); ctx.rotate(rad(-(o.angle || 14)));
    const cols = ['#f4b183', '#f7d08a', '#e88f7a', '#f2c6a0', '#e9a96a'];
    for (let i = 0; i < 9; i++) { const x = -2200 + i * 520; ctx.beginPath(); rr(ctx, x - 250, FLOOR - 1500, 500, 1500, 0); fs(ctx, cols[i % 5], 4); for (let fy = FLOOR - 1400; fy < FLOOR - 200; fy += 200) for (const fx of [x - 120, x + 120]) { ctx.beginPath(); rr(ctx, fx - 40, fy, 80, 120, 4); fs(ctx, '#9fd0ec', 4); } }
    ctx.fillStyle = '#b8b0a2'; ctx.fillRect(X0 - 800, FLOOR, X1 - X0 + 1600, 140); line(ctx, [X0 - 800, FLOOR, X1 + 800, FLOOR], 6);
    ctx.fillStyle = '#6b707a'; ctx.fillRect(X0 - 800, FLOOR + 140, X1 - X0 + 1600, 2600); line(ctx, [X0 - 800, FLOOR + 140, X1 + 800, FLOOR + 140], 6);
    ctx.fillStyle = '#fff'; for (let x = X0 - 800; x < X1 + 800; x += 300) ctx.fillRect(x, FLOOR + 560, 160, 22);
    ctx.restore();
  } };
  S.fridgeWall = S.kitchen;

  window.SETS = S; window.SETS_FLOOR = FLOOR;
})();
