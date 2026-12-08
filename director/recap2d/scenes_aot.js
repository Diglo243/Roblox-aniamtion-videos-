// Recap 2D — walls, titans, rumbling (flat vector, same DA).
'use strict';

function wallBand(c, y, h, col, night) {
  c.fillStyle = col; c.fillRect(0, y, W, h);
  c.strokeStyle = 'rgba(0,0,0,0.15)'; c.lineWidth = 4;
  for (let r = 0; r < h; r += 60) { c.beginPath(); c.moveTo(0, y + r); c.lineTo(W, y + r); c.stroke(); for (let x = (r / 60) % 2 * 60; x < W; x += 120) { c.beginPath(); c.moveTo(x, y + r); c.lineTo(x, y + r + 60); c.stroke(); } }
  c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(0, y, W, 14);
}

Object.assign(BG, {
  walls(c, t, o) { // giant wall behind a medieval town
    const tod = o.tod || 'day', night = tod === 'night';
    const sky = night ? [[0, '#0B1029'], [1, '#2A3566']] : tod === 'sunset' ? [[0, '#3B2A6E'], [0.55, '#E2607E'], [1, '#FBB45C']] : [[0, '#6FB8E4'], [1, '#D6ECF8']];
    c.fillStyle = vgrad(c, 0, 1200, sky); c.fillRect(0, 0, W, H);
    if (tod === 'day') { cloud(c, 120, 180, 0.9, 'rgba(255,255,255,0.9)'); cloud(c, 760, 120, 0.7, 'rgba(255,255,255,0.85)'); }
    if (o.red) { c.fillStyle = 'rgba(200,50,20,0.35)'; c.fillRect(0, 0, W, H); }
    wallBand(c, 360, 860, night ? '#5A5466' : '#C9BBA2', night);
    if (o.breach) { // hole + rubble
      const k = easeOut(t / 0.5); c.fillStyle = night ? '#1A1A2A' : '#7FB0D0'; c.beginPath(); c.moveTo(380, 1220); c.lineTo(400, 1220 - 560 * k); c.lineTo(480, 1220 - 640 * k); c.lineTo(600, 1220 - 600 * k); c.lineTo(690, 1220 - 520 * k); c.lineTo(700, 1220); c.closePath(); c.fill();
      for (let i = 0; i < 16; i++) { const tt = t - hash(i) * 0.4; if (tt < 0) continue; const x = 380 + hash(i * 3) * 320 + (hash(i * 9) - 0.5) * tt * 400, y = 700 + hash(i * 5) * 300 + tt * tt * 1200; if (y > 1500) continue; rr(c, x, y, 40 + hash(i) * 60, 30 + hash(i * 2) * 40, 6); fillStroke(c, '#A8987E', 5); }
    }
    for (let i = 0; i < 8; i++) { const x = -30 + i * 145, h = 160 + hash(i * 7) * 120; c.fillStyle = night ? '#3A3550' : ['#E8D8BC', '#DCC8A6', '#F0E2C8'][i % 3]; c.fillRect(x, 1230 - h, 140, h + 200);
      poly(c, [[x - 12, 1236 - h], [x + 70, 1230 - h - 70], [x + 152, 1236 - h]]); c.fillStyle = night ? '#2A2030' : ['#8A4A2E', '#7A3E2A', '#9A5A3A'][i % 3]; c.fill();
      c.fillStyle = night ? '#F2C75C' : '#5A6A7A'; c.fillRect(x + 30, 1230 - h * 0.6, 26, 34); c.fillRect(x + 84, 1230 - h * 0.6, 26, 34); }
    c.fillStyle = night ? '#2A2A3A' : '#9C8A6A'; c.fillRect(0, 1380, W, H); c.fillStyle = 'rgba(0,0,0,0.15)'; c.fillRect(0, 1380, W, 16);
  },
  world(c, t, o) { // sea map: small island surrounded by hostile continents
    c.fillStyle = vgrad(c, 0, H, [[0, '#1B4E7E'], [1, '#0E2E52']]); c.fillRect(0, 0, W, H);
    c.strokeStyle = 'rgba(255,255,255,0.06)'; c.lineWidth = 2; for (let x = 0; x < W; x += 90) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } for (let y = 0; y < H; y += 90) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
    const red = clamp(t / 0.8, 0, 1);
    for (const [x, y, rx, ry] of [[80, 300, 300, 260], [1000, 420, 280, 340], [120, 1500, 320, 300], [980, 1500, 300, 280]]) { ell(c, x, y, rx, ry, 0.3); c.fillStyle = `rgb(${Math.round(lerp(110, 170, red))},${Math.round(lerp(140, 60, red))},${Math.round(lerp(90, 60, red))})`; c.fill(); }
    ell(c, 540, 950, 170, 120, -0.2); fillStroke(c, '#7FAE6A', 8, '#F4F0E6');
    c.font = '900 40px Poppins'; c.textAlign = 'center'; c.fillStyle = '#FFFFFF'; c.fillText('PARADIS', 540, 965);
    if (o.arrows) for (const [x, y] of [[300, 450], [820, 560], [330, 1380], [790, 1380]]) { const k = easeOut((t - 0.4) / 0.6); if (k <= 0) continue; c.strokeStyle = '#FF4D4D'; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.lineTo(lerp(x, 540, k * 0.55), lerp(y, 950, k * 0.55)); c.stroke(); }
  },
  rumble(c, t, o) { // dusty plain, marching giants
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#4A2A1E'], [0.6, '#C8703A'], [1, '#F2B46A']]); c.fillRect(0, 0, W, H);
    c.fillStyle = '#8A5A3A'; c.fillRect(0, 1250, W, H);
    for (let i = 0; i < 7; i++) cloud(c, (i * 190 - t * 30) % (W + 300), 1150 + (i % 2) * 50, 2.0, 'rgba(230,190,150,0.5)');
  },
});

Object.assign(PROPS, {
  titan(c, p, t) { // big naked giant; kind: smile | eren | colossal
    const s = p.s || 1, kind = p.kind || 'smile', rise = p.rise ? 500 * (1 - easeOut(t / 0.9)) : 0;
    c.save(); if (p.clipY != null) { c.beginPath(); c.rect(-W, -H, 3 * W, H + p.clipY); c.clip(); } c.translate(p.x, p.y + rise + Math.sin(t * 2) * 6); c.scale(s * (p.flip ? -1 : 1), s); if (p.alpha != null) c.globalAlpha = p.alpha;
    const sk = kind === 'colossal' ? '#B8463A' : kind === 'eren' ? '#C89A7A' : '#EAB898', dk = shade(sk, -0.18), sh = p.shadow;
    const C = (x) => sh ? '#140E12' : x;
    // body
    c.beginPath(); c.moveTo(-260, 0); c.quadraticCurveTo(-300, 300, -220, 700); c.lineTo(220, 700); c.quadraticCurveTo(300, 300, 260, 0); c.closePath(); fillStroke(c, C(sk), 12);
    for (const sg of [-1, 1]) { capsule(c, sg * 250, 40, sg * 360, 520, 130); fillStroke(c, C(sk), 12); }
    if (kind === 'colossal' && !sh) { c.strokeStyle = 'rgba(90,20,20,0.6)'; c.lineWidth = 8; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-200 + i * 50, 40); c.lineTo(-180 + i * 45, 600); c.stroke(); } }
    // head
    if (kind === 'eren') { c.beginPath(); c.moveTo(-250, -260); c.quadraticCurveTo(-300, 100, -230, 180); c.lineTo(230, 180); c.quadraticCurveTo(300, 100, 250, -260); c.closePath(); fillStroke(c, C('#2A1A12'), 12); }
    ell(c, 0, -170, 230, 250); fillStroke(c, C(sk), 12);
    if (kind === 'eren') { c.beginPath(); c.moveTo(-235, -220); c.bezierCurveTo(-240, -470, 240, -470, 235, -220); c.lineTo(160, -260); c.lineTo(80, -200); c.lineTo(0, -270); c.lineTo(-80, -200); c.lineTo(-160, -260); c.closePath(); fillStroke(c, C('#2A1A12'), 12); }
    if (kind === 'colossal' && !sh) { c.strokeStyle = 'rgba(90,20,20,0.6)'; c.lineWidth = 7; for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(-160 + i * 55, -380); c.lineTo(-150 + i * 50, 40); c.stroke(); } }
    if (sh) { for (const sg of [-1, 1]) { ell(c, sg * 80, -200, 30, 20); c.fillStyle = '#FF2B2B'; c.fill(); } c.restore(); return; }
    for (const sg of [-1, 1]) { ell(c, sg * 82, -200, 46, kind === 'smile' ? 30 : 36); fillStroke(c, '#FFFFFF', 7); ell(c, sg * 82, -198, 18, 18); c.fillStyle = kind === 'eren' ? '#2FA37A' : '#3A2A1A'; c.fill(); }
    if (kind === 'eren') { c.beginPath(); for (const sg of [-1, 1]) { c.moveTo(sg * 150, -260); c.lineTo(sg * 30, -230); } c.lineWidth = 12; c.strokeStyle = OUT; c.stroke(); }
    // mouth
    if (kind === 'smile') { c.beginPath(); c.moveTo(-170, -60); c.quadraticCurveTo(0, 60, 170, -60); c.quadraticCurveTo(0, 0, -170, -60); c.closePath(); fillStroke(c, '#FFFFFF', 8); c.strokeStyle = 'rgba(0,0,0,0.35)'; c.lineWidth = 3; for (let i = -6; i <= 6; i++) { c.beginPath(); c.moveTo(i * 24, -40 + Math.abs(i) * -2); c.lineTo(i * 24, 10 - Math.abs(i) * 6); c.stroke(); } }
    else { rr(c, -150, -80, 300, 90, 20); fillStroke(c, '#F4EEE2', 8); c.strokeStyle = 'rgba(0,0,0,0.4)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-150, -35); c.lineTo(150, -35); for (let i = -5; i <= 5; i++) { c.moveTo(i * 26, -80); c.lineTo(i * 26, 10); } c.stroke(); }
    if (kind !== 'smile') for (let i = 0; i < 5; i++) { const y = -450 - ((t * 200 + i * 80) % 400); ell(c, -100 + i * 50 + Math.sin(t + i) * 30, y, 70 + i * 10, 50); c.fillStyle = 'rgba(240,240,240,0.35)'; c.fill(); }
    c.restore();
  },
  titan_march(c, p, t) { // rows of giant silhouettes walking toward camera
    const rows = p.rows || 3, sp = p.speed || 0.06;
    for (let r = 0; r < rows; r++) {
      const sc = (0.17 + r * 0.1) * (1 + t * sp), feet = 1230 + r * 190 + t * 25 * (r + 1), n = 7 - r;
      for (let i = 0; i < n; i++) { const x = (i + 0.5) * W / n + Math.sin(t * 3 + i * 1.3 + r) * 12 + (r % 2) * 60 - 30, bob = Math.abs(Math.sin(t * 3 + i + r)) * 14;
        PROPS.titan(c, { x, y: feet - 700 * sc - bob, s: sc, kind: 'colossal', shadow: p.color ? r < rows - 1 : true }, t); }
      ell(c, 540, feet + 10, 760, 50); c.fillStyle = 'rgba(230,190,150,0.35)'; c.fill();
      if (r < rows - 1) { c.fillStyle = 'rgba(214,130,70,0.38)'; c.fillRect(0, 0, W, H); }
    }
  },
  wings(c, p, t) { // generic winged shield emblem
    const k = easeBack(t / 0.3), s = (p.s || 1) * k; c.save(); c.translate(p.x, p.y); c.scale(s, s);
    c.beginPath(); c.moveTo(-160, -200); c.lineTo(160, -200); c.lineTo(160, 60); c.quadraticCurveTo(0, 220, -160, 60); c.closePath(); fillStroke(c, '#E8E0CC', 10);
    for (const [sg, col] of [[-1, '#FFFFFF'], [1, '#2E5AA8']]) { c.beginPath(); c.moveTo(0, 120); for (let i = 0; i < 5; i++) { const a = -0.3 - i * 0.28; c.lineTo(sg * Math.cos(a) * (100 + i * 22) * -1 * -1, 0 + Math.sin(a) * (120 + i * 20)); c.lineTo(sg * Math.cos(a - 0.12) * (60 + i * 15), Math.sin(a - 0.12) * (80 + i * 14)); } c.closePath(); c.fillStyle = col; c.fill(); c.lineWidth = 6; c.strokeStyle = OUT; c.stroke(); }
    c.restore();
  },
});
