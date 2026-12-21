// props.js — objects, drawn in the same flat outlined style. Each prop: (ctx, spec, t) at its own origin.
// Hand-held props are drawn with the origin at the centre of the hand (grip point).
'use strict';
(function () {
  const { INK, LW, rr, fs, box, ell, circ, line, poly, otext, shade, rad, hash, rng, clamp, EASE } = C2D;
  const P = {};

  // ---------- writing & school ----------
  P.pencil = (ctx, s) => { // grip at origin, tip pointing down-ish
    ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 200));
    const c = s.color || '#ffcf3a';
    ctx.beginPath(); rr(ctx, -9, -70, 18, 100, 3); fs(ctx, c, 4);
    poly(ctx, [-9, 30, 9, 30, 0, 56], '#f6d7a8', 4); poly(ctx, [-3.5, 47, 3.5, 47, 0, 56], s.lead || '#333', 0);
    ctx.beginPath(); rr(ctx, -9, -86, 18, 18, 4); fs(ctx, '#f29ab0', 4);
    ctx.restore();
  };
  P.crayon = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 200)); const c = s.color || '#2f8f4e';
    ctx.beginPath(); rr(ctx, -11, -50, 22, 80, 4); fs(ctx, c, 4); poly(ctx, [-11, 30, 11, 30, 0, 52], c, 4);
    ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.fillRect(-11, -20, 22, 16); ctx.restore(); };
  P.fountainPen = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 200));
    ctx.beginPath(); rr(ctx, -10, -80, 20, 96, 8); fs(ctx, s.color || '#2a4fa8', 4);
    ctx.beginPath(); rr(ctx, -12, -80, 24, 30, 8); fs(ctx, shade(s.color || '#2a4fa8', -.3), 4);
    poly(ctx, [-9, 16, 9, 16, 0, 50], '#e8c24a', 4); line(ctx, [0, 30, 0, 48], 2.5);
    ctx.restore(); };
  P.notebook = (ctx, s) => { // cahier, centred
    const w = s.w || 200, h = s.h || 260;
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 10); fs(ctx, s.color || '#4fa3e0');
    ctx.beginPath(); rr(ctx, -w / 2 + 22, -h / 2 + 40, w - 44, 70, 6); fs(ctx, '#fff', 4);
    if (s.text) { const n = s.textN !== undefined ? Math.round(s.textN * s.text.length) : s.text.length; otext(ctx, s.text.slice(0, n), 0, -h / 2 + 75, s.ts || 28, s.tc || '#e23b3b', { weight: 800, font: s.font || 'Poppins' }); }
    for (let i = 0; i < 4; i++) line(ctx, [-w / 2 + 34, -h / 2 + 140 + i * 24, w / 2 - 34, -h / 2 + 140 + i * 24], 3, 'rgba(0,0,0,.18)');
    ctx.restore();
  };
  P.paper = (ctx, s, t) => { // sheet; content: blank | lines | snowman | potato | smudge | dictation
    const w = s.w || 220, h = s.h || 290, k = s.content || 'blank';
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot)); if (s.blur) ctx.filter = `blur(${s.blur}px)`;
    if (k === 'torn') {
      ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(w / 2, -h / 2); ctx.lineTo(w / 2, h / 2);
      const r = rng(5); for (let x = w / 2; x > -w / 2; x -= 18) ctx.lineTo(x, h / 2 - r() * 22);
      ctx.closePath(); fs(ctx, '#fff');
    } else { ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 6); fs(ctx, s.bg || '#fff'); }
    if (k === 'lines' || k === 'dictation' || k === 'smudge') {
      ctx.save(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 6); ctx.clip();
      line(ctx, [-w / 2 + 30, -h / 2, -w / 2 + 30, h / 2], 2.5, '#f08a8a');
      const n = Math.floor((h - 50) / 26);
      for (let i = 0; i < n; i++) line(ctx, [-w / 2 + 6, -h / 2 + 40 + i * 26, w / 2 - 6, -h / 2 + 40 + i * 26], 1.5, '#9cc8ef');
      const prog = s.progress !== undefined ? s.progress : 1;
      const r = rng(11); ctx.globalAlpha = 1;
      for (let i = 0; i < n; i++) {
        let x = -w / 2 + 40; const y = -h / 2 + 34 + i * 26;
        if ((i + 1) / n > prog + 1 / n) break;
        const lineEnd = (i + 1) / n <= prog ? w / 2 - 14 : -w / 2 + 40 + (w - 54) * ((prog * n) % 1);
        while (x < lineEnd) { const ww = 14 + r() * 26; ctx.beginPath(); ctx.moveTo(x, y); for (let q = 0; q < ww; q += 6) ctx.lineTo(x + q, y - 3 - Math.abs(Math.sin(q * .7 + i)) * 7); ctx.lineWidth = 2.6; ctx.strokeStyle = '#1f3f9e'; ctx.stroke(); x += ww + 8; }
      }
      if (k === 'smudge' || s.smudge) { // smeared ink
        ctx.globalAlpha = .55 * (s.smudge !== undefined ? s.smudge : 1);
        for (let i = 0; i < n; i++) { ctx.beginPath(); ctx.ellipse(10, -h / 2 + 36 + i * 26, w * .48, 13, 0, 0, Math.PI * 2); ctx.fillStyle = '#3a5fc8'; ctx.fill(); }
        ctx.globalAlpha = 1;
      }
      ctx.restore(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 6); fs(ctx, null);
    }
    if (k === 'snowman' || k === 'potato') {
      ctx.save(); ctx.translate(0, 20);
      if (k === 'snowman') { circ(ctx, 0, 50, 58, '#f4fbff', 4); circ(ctx, 0, -40, 40, '#f4fbff', 4); }
      else { ctx.beginPath(); const r = rng(3); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, R = 70 + r() * 22; ctx.lineTo(Math.cos(a) * R * .85, Math.sin(a) * R + 10); } ctx.closePath(); fs(ctx, '#f4fbff', 4);
        circ(ctx, -20, -10, 5, INK, 0); circ(ctx, 14, -14, 5, INK, 0); poly(ctx, [-2, 4, 26, 12, -2, 16], '#ff9a3c', 3); line(ctx, [-30, 30, -10, 40, 20, 34], 3); }
      if (k === 'snowman') { circ(ctx, -12, -46, 4, INK, 0); circ(ctx, 12, -46, 4, INK, 0); poly(ctx, [0, -38, 24, -34, 0, -30], '#ff9a3c', 3); }
      ctx.restore();
    }
    if (s.stamp) { ctx.save(); ctx.rotate(-.25); const k2 = s.stampK !== undefined ? s.stampK : 1; ctx.scale(1 + (1 - k2) * 1.5, 1 + (1 - k2) * 1.5); ctx.globalAlpha = clamp(k2 * 1.4, 0, 1);
      ctx.beginPath(); rr(ctx, -w * .44, -30, w * .88, 60, 8); ctx.lineWidth = 6; ctx.strokeStyle = '#e02f2f'; ctx.stroke();
      otext(ctx, s.stamp, 0, 2, s.stampSize || 34, '#e02f2f', { weight: 900 }); ctx.restore(); }
    if (s.title) otext(ctx, s.title, 0, -h / 2 + 22, 20, '#333', { weight: 700 });
    if (s.grade) otext(ctx, s.grade, w / 2 - 36, -h / 2 + 26, 30, '#e02f2f', { weight: 900 });
    ctx.restore();
  };
  P.scissors = (ctx, s, t) => { // blades point up
    ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 180));
    const o = s.snip ? (.15 + Math.abs(Math.sin(t * 9)) * .35) : (s.open || .25);
    for (const d of [-1, 1]) {
      ctx.save(); ctx.rotate(d * o);
      poly(ctx, [-6, 0, 6, 0, 3, 90, -1, 94], '#d9dee6', 4);
      ctx.beginPath(); ctx.ellipse(d * 12, -26, 18, 24, d * .3, 0, Math.PI * 2); fs(ctx, s.color || '#2f9e5c', 4);
      ell(ctx, d * 12, -26, 8, 12, '#fff', 3, d * .3);
      ctx.restore();
    }
    circ(ctx, 0, 0, 6, '#9aa3ad', 3);
    ctx.restore();
  };
  P.board = (ctx, s) => { // chalk board with text
    const w = s.w || 520, h = s.h || 300;
    ctx.beginPath(); rr(ctx, -w / 2 - 16, -h / 2 - 16, w + 32, h + 32, 10); fs(ctx, '#b07a4a');
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 4); fs(ctx, s.color || '#2f6b4f', 4);
    if (s.text) { const L = String(s.text).split('\n'), ts = s.ts || 56; L.forEach((l, i) => otext(ctx, l, 0, (s.ty || 0) + (i - (L.length - 1) / 2) * ts * 1.25, ts, '#f6f6ef', { weight: 700 })); }
  };
  P.desk = (ctx, s) => { // school desk seen from the front (front panel)
    const w = s.w || 300, h = s.h || 150, c = s.color || '#e0a96b';
    ctx.beginPath(); rr(ctx, -w / 2 - 12, -h - 22, w + 24, 26, 6); fs(ctx, shade(c, .15));
    ctx.beginPath(); rr(ctx, -w / 2, -h, w, h, [0, 0, 8, 8]); fs(ctx, c);
    ctx.beginPath(); rr(ctx, -w / 2 + 24, -h + 20, w - 48, h - 50, 6); fs(ctx, shade(c, -.12), 4);
    if (s.legs !== false) { ctx.beginPath(); rr(ctx, -w / 2 + 10, -4, 18, 70, 4); fs(ctx, '#8a8f99'); ctx.beginPath(); rr(ctx, w / 2 - 28, -4, 18, 70, 4); fs(ctx, '#8a8f99'); }
  };
  P.deskTop = (ctx, s) => { // desk surface seen from slightly above (for close shots of writing)
    const w = s.w || 900, h = s.h || 260, c = s.color || '#e0a96b';
    ctx.beginPath(); rr(ctx, -w / 2, 0, w, h, 10); fs(ctx, c);
    ctx.beginPath(); rr(ctx, -w / 2, h - 26, w, 26 + 400, 6); fs(ctx, shade(c, -.15));
  };
  P.table = (ctx, s) => { // long table front
    const w = s.w || 900, h = s.h || 170, c = s.color || '#e8edf2';
    ctx.beginPath(); rr(ctx, -w / 2, -h, w, 32, 8); fs(ctx, s.top || '#cfd8e3');
    ctx.beginPath(); rr(ctx, -w / 2 + 10, -h + 30, w - 20, h - 30, [0, 0, 8, 8]); fs(ctx, c);
    if (s.cloth) { ctx.save(); ctx.beginPath(); rr(ctx, -w / 2 + 10, -h + 30, w - 20, h - 30, 8); ctx.clip(); ctx.globalAlpha = .22; ctx.fillStyle = s.cloth; for (let x = -w / 2; x < w / 2; x += 40) ctx.fillRect(x, -h, 20, h); for (let y = -h; y < 0; y += 40) ctx.fillRect(-w / 2, y, w, 20); ctx.restore(); }
  };
  P.tray = (ctx, s) => { // cantine tray seen from the front-top
    ctx.beginPath(); rr(ctx, -110, -26, 220, 40, 10); fs(ctx, s.color || '#f2a65a');
    ell(ctx, -40, -34, 52, 16, '#fff', 4); ell(ctx, -40, -38, 34, 9, '#e8c46a', 0);
    if (s.compote !== false) { ctx.save(); ctx.translate(58, -30); P.compote(ctx, {}); ctx.restore(); }
  };
  P.compote = (ctx, s) => {
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    poly(ctx, [-24, -34, 24, -34, 18, 6, -18, 6], '#fff', 4);
    ctx.fillStyle = '#e8c46a'; ctx.fillRect(-20, -30, 40, 10);
    ctx.beginPath(); rr(ctx, -28, -42, 56, 12, 4); fs(ctx, '#ffd23f', 4);
    otext(ctx, 'POMME', 0, -12, 11, '#2f8f4e', { weight: 800 });
    ctx.restore();
  };
  P.splat = (ctx, s, t) => { // compote splash on clothes
    const k = s.k !== undefined ? s.k : 1;
    ctx.save(); ctx.scale(k, k);
    ctx.beginPath(); const r = rng(s.seed || 4);
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, R = (i % 2 ? 34 : 56) * (s.size || 1) * (.8 + r() * .4); ctx.lineTo(Math.cos(a) * R, Math.sin(a) * R * .8); }
    ctx.closePath(); fs(ctx, s.color || '#e7c65a', 4);
    ctx.restore();
  };
  P.spoon = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 215)); line(ctx, [0, -10, 0, 60], 9, '#cfd6de'); ell(ctx, 0, 70, 13, 17, '#cfd6de', 4); ctx.restore(); };

  // ---------- music ----------
  P.guitar = (ctx, s) => { // chest prop: drawn over the torso. lefty flips the neck to the other side
    ctx.save(); const d = s.lefty ? 1 : -1; // neck towards screen side d
    ctx.translate(0, -290); ctx.rotate(d * -0.42); if (s.upside) ctx.scale(1, -1);
    ctx.beginPath(); rr(ctx, d > 0 ? 40 : -300, -14, 260, 28, 6); fs(ctx, '#8b5a2b');
    for (let i = 0; i < 6; i++) line(ctx, [d > 0 ? 60 + i * 38 : -60 - i * 38, -14, d > 0 ? 60 + i * 38 : -60 - i * 38, 14], 2.5, '#d9c08a');
    ctx.beginPath(); rr(ctx, d > 0 ? 290 : -340, -22, 50, 44, 10); fs(ctx, '#5c3a1b');
    // body
    ctx.beginPath(); ctx.ellipse(-d * 20, 0, 96, 84, 0, 0, Math.PI * 2); fs(ctx, s.color || '#e06b2d');
    ctx.beginPath(); ctx.ellipse(d * 60, 0, 70, 64, 0, 0, Math.PI * 2); fs(ctx, s.color || '#e06b2d');
    ctx.beginPath(); ctx.ellipse(-d * 20, 0, 92, 80, 0, 0, Math.PI * 2); ctx.fillStyle = s.color || '#e06b2d'; ctx.fill();
    circ(ctx, d * 30, 0, 26, '#3a2414', 4);
    ctx.beginPath(); rr(ctx, -d * 70 - 8, -30, 16, 60, 4); fs(ctx, '#3a2414', 3);
    for (let i = -2; i <= 2; i++) line(ctx, [-d * 70, i * 6, d * 300, i * 5], 1.5, '#f1f1f1');
    ctx.restore();
  };
  // an arm entering the frame for close inserts (sleeve + hand), holding an optional prop
  P.armTop = (ctx, s, t) => {
    const x0 = s.x0 || 300, y0 = s.y0 || 700;  // shoulder side, relative to the hand (origin = hand)
    ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(0, 0);
    ctx.lineWidth = 120 + LW * 2; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 120; ctx.strokeStyle = s.sleeve || '#2fb59a'; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(x0 * .25, y0 * .25); ctx.lineWidth = 104 + LW * 2; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 104; ctx.strokeStyle = s.skin || '#f6cfa8'; ctx.stroke();
    circ(ctx, 0, 0, 66, s.skin || '#f6cfa8', 6);
    if (s.ink) { ctx.save(); ctx.beginPath(); ctx.arc(0, 0, 63, 0, 7); ctx.clip(); ctx.globalAlpha = Math.min(1, s.ink); ctx.beginPath(); ctx.ellipse(-30, 20, 60, 50, .4, 0, 7); ctx.fillStyle = '#3a5fc8'; ctx.fill(); ctx.restore(); }
    if (s.hold && P[s.hold]) { ctx.save(); ctx.translate(s.hdx || 0, s.hdy || 0); ctx.scale(s.hs || 2.4, s.hs || 2.4); P[s.hold](ctx, Object.assign({}, s.holdSpec || {}), t); ctx.restore(); circ(ctx, 0, 0, 66, s.skin || '#f6cfa8', 0); line(ctx, [-40, -10, -20, -30], 5); }
  };
  P.amp = (ctx, s) => { ctx.beginPath(); rr(ctx, -90, -170, 180, 170, 12); fs(ctx, '#2b2b30'); circ(ctx, 0, -80, 56, '#4a4a52'); circ(ctx, 0, -80, 22, '#2b2b30'); };
  P.mic = (ctx, s) => { line(ctx, [0, 0, 0, -420], 10, '#55555c'); ell(ctx, 0, -440, 22, 30, '#33333a'); ell(ctx, 0, 4, 60, 12, '#55555c'); };

  // ---------- office ----------
  P.computer = (ctx, s) => { // monitor on a desk, origin = desk surface centre
    ctx.beginPath(); rr(ctx, -20, -90, 40, 90, 4); fs(ctx, '#9aa3ad');
    ctx.beginPath(); rr(ctx, -60, -12, 120, 16, 6); fs(ctx, '#9aa3ad');
    ctx.beginPath(); rr(ctx, -170, -320, 340, 240, 14); fs(ctx, '#3b3f48');
    ctx.beginPath(); rr(ctx, -152, -302, 304, 200, 6); fs(ctx, s.screen || '#9fd3f0', 4);
    if (s.screenText) otext(ctx, s.screenText, 0, -202, 30, '#1d3b6a', { weight: 800 });
    else { line(ctx, [-120, -260, 60, -260], 10, 'rgba(255,255,255,.7)'); line(ctx, [-120, -230, 100, -230], 10, 'rgba(255,255,255,.7)'); line(ctx, [-120, -200, 20, -200], 10, 'rgba(255,255,255,.7)'); }
  };
  P.keyboard = (ctx, s) => { ctx.beginPath(); rr(ctx, -130, -20, 260, 30, 8); fs(ctx, '#e9ecf1'); for (let i = 0; i < 9; i++) line(ctx, [-110 + i * 27, -10, -100 + i * 27, -10], 5, '#b5bcc6'); };
  P.mouse = (ctx, s, t) => { // computer mouse seen from the top-front, origin centre
    const sc = s.scale || 1; ctx.save(); ctx.scale(sc, sc); if (s.rot) ctx.rotate(rad(s.rot));
    if (s.cable !== false) { ctx.beginPath(); ctx.moveTo(0, -46); ctx.bezierCurveTo(0, -90, s.cableDir || 60, -100, (s.cableDir || 60) * 1.6, -150); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(0, 0, 36, 50, 0, 0, Math.PI * 2); fs(ctx, s.color || '#f3f4f7');
    line(ctx, [0, -48, 0, -8], 4); line(ctx, [-34, -8, 34, -8], 4);
    ell(ctx, 0, -28, 5, 9, '#b5bcc6', 3);
    if (s.label) { ctx.save(); ctx.rotate(rad(s.labelRot || -6)); ctx.beginPath(); rr(ctx, -54, 2, 108, 40, 6); fs(ctx, s.labelColor || '#fff9c2', 4);
      const lines = s.label.split('\n'); lines.forEach((l, i) => otext(ctx, l, 0, 22 + (i - (lines.length - 1) / 2) * 15, 12, '#333', { weight: 800 })); ctx.restore(); }
    if (s.label2) { const k2 = s.label2K !== undefined ? s.label2K : 1; if (k2 > 0) { ctx.save(); ctx.rotate(rad(8)); ctx.scale(.6 + .4 * EASE.back(k2), .6 + .4 * EASE.back(k2)); ctx.beginPath(); rr(ctx, -62, -6, 124, 52, 6); fs(ctx, '#cfe8ff', 4); const l2 = s.label2.split('\n'); l2.forEach((l, i) => otext(ctx, l, 0, 20 + (i - (l2.length - 1) / 2) * 15, 12, '#1d3b6a', { weight: 800 })); ctx.restore(); } }
    ctx.restore();
  };
  P.mousepad = (ctx, s) => { ctx.beginPath(); rr(ctx, -80, -60, 160, 120, 16); fs(ctx, s.color || '#7b5fd6', 4); };
  P.label = (ctx, s) => { // sticky label
    const w = s.w || 260, h = s.h || 90; ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 10); fs(ctx, s.color || '#fff9c2');
    const lines = (s.text || '').split('\n'); lines.forEach((l, i) => otext(ctx, l, 0, (i - (lines.length - 1) / 2) * (s.ts || 26) * 1.15, s.ts || 26, s.tc || '#2b2b2b', { weight: 800 }));
    ctx.restore();
  };
  P.officeDesk = (ctx, s) => {
    const w = s.w || 640, c = s.color || '#f3f1ec';
    ctx.beginPath(); rr(ctx, -w / 2, -150, w, 28, 6); fs(ctx, s.top || '#c9a27a');
    ctx.beginPath(); rr(ctx, -w / 2 + 20, -124, w - 40, 124, [0, 0, 8, 8]); fs(ctx, c);
    for (let i = 0; i < 2; i++) { ctx.beginPath(); rr(ctx, w / 2 - 170, -110 + i * 54, 130, 44, 6); fs(ctx, shade(c, -.05), 4); circ(ctx, w / 2 - 105, -88 + i * 54, 6, '#9aa3ad', 3); }
  };
  P.plant = (ctx, s) => { ctx.save(); ctx.scale(s.scale || 1, s.scale || 1);
    for (const [a, l] of [[-.6, 110], [-.2, 140], [.25, 130], [.6, 100], [0, 90]]) { ctx.save(); ctx.rotate(a); ctx.beginPath(); ctx.ellipse(0, -l / 2 - 40, 22, l / 2, 0, 0, Math.PI * 2); fs(ctx, '#58b368', 4); ctx.restore(); }
    poly(ctx, [-50, -50, 50, -50, 40, 30, -40, 30], s.pot || '#e0855a'); ctx.restore(); };
  P.mug = (ctx, s) => { ctx.beginPath(); rr(ctx, -26, -60, 52, 60, 8); fs(ctx, s.color || '#ff7a6b'); ctx.beginPath(); ctx.arc(30, -32, 16, -1.3, 1.3); fs(ctx, null, 7); };

  // ---------- kitchen / home ----------
  P.fridge = (ctx, s) => { // origin bottom centre
    const w = 300, h = 640;
    ctx.beginPath(); rr(ctx, -w / 2, -h, w, h, 24); fs(ctx, s.color || '#eef3f7');
    line(ctx, [-w / 2, -h + 230, w / 2, -h + 230], 5);
    ctx.beginPath(); rr(ctx, w / 2 - 40, -h + 120, 16, 80, 8); fs(ctx, '#b9c3cf', 4);
    ctx.beginPath(); rr(ctx, w / 2 - 40, -h + 270, 16, 120, 8); fs(ctx, '#b9c3cf', 4);
    // magnets
    circ(ctx, -90, -h + 60, 12, '#ff6b6b', 3); circ(ctx, -40, -h + 160, 12, '#4fa3e0', 3); circ(ctx, 60, -h + 80, 12, '#ffd23f', 3);
  };
  P.cake = (ctx, s, t) => {
    const sc = s.scale || 1; ctx.save(); ctx.scale(sc, sc);
    if (s.squash) { const k = s.squash; ctx.scale(1 + k * .9, 1 - k * .6); }
    ell(ctx, 0, 4, 150, 26, '#fff', 4);
    ctx.beginPath(); rr(ctx, -120, -130, 240, 134, 18); fs(ctx, s.color || '#ffb6c8');
    ctx.beginPath(); ctx.moveTo(-120, -110); for (let x = -120; x <= 120; x += 30) ctx.quadraticCurveTo(x + 15, -70, x + 30, -110); ctx.lineTo(120, -130); ctx.lineTo(-120, -130); ctx.closePath(); fs(ctx, '#fff4f7', 4);
    ell(ctx, 0, -130, 120, 22, '#fff4f7');
    if (s.text) otext(ctx, s.text, 0, -48, 26, '#e0457b', { weight: 800 });
    if (!s.squash && s.candles !== false) { for (const x of [-50, 0, 50]) { ctx.beginPath(); rr(ctx, x - 7, -200, 14, 66, 3); fs(ctx, '#7ec8f0', 4); const f = 1 + Math.sin(t * 20 + x) * .12; ell(ctx, x, -214, 9 * f, 16 * f, '#ffcf3a', 3); } }
    if (s.squash) { // cream splashes + crumbs flying out
      const k = s.squash, r = rng(9);
      for (let i = 0; i < 14; i++) { const a = Math.PI * (1.05 + r() * .9), d = (120 + r() * 220) * k; ell(ctx, Math.cos(a) * d * 1.3, -60 + Math.sin(a) * d * .9, (10 + r() * 14), (10 + r() * 14) * 1.6, i % 3 ? '#fff4f7' : (s.color || '#ffb6c8'), 4); } }
    ctx.restore();
  };
  P.knife = (ctx, s) => { // bread knife, grip at origin, blade along +y (down) after rot
    ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 0));
    ctx.beginPath(); rr(ctx, -12, -50, 24, 70, 8); fs(ctx, s.handle || '#e85d5d', 4);
    ctx.beginPath(); ctx.moveTo(-10, 20); ctx.lineTo(-10, 170); for (let y = 170; y > 20; y -= 14) { ctx.lineTo(14, y - 4); ctx.lineTo(10, y - 14); } ctx.closePath(); fs(ctx, '#dfe5ec', 4);
    if (s.tag) { ctx.beginPath(); rr(ctx, -14, -38, 28, 46, 4); fs(ctx, '#fff', 3); otext(ctx, s.tag, 0, -15, 20, '#e85d5d', { weight: 900 }); }
    ctx.restore();
  };
  P.plate = (ctx, s) => { ell(ctx, 0, 0, 70, 20, '#fff', 4); ell(ctx, 0, -3, 44, 11, '#f1f1f1', 3); };
  P.frame = (ctx, s) => { const w = s.w || 160, h = s.h || 120; ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 6); fs(ctx, s.color || '#c68b59'); ctx.beginPath(); rr(ctx, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 3); fs(ctx, s.inner || '#bfe3f7', 4); };

  // ---------- big story objects / graphics ----------
  P.calendar = (ctx, s) => { // tear-off calendar card, origin centre
    const w = s.w || 360, h = s.h || 400;
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 26); fs(ctx, '#fff');
    ctx.save(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 26); ctx.clip(); ctx.fillStyle = s.color || '#e8433b'; ctx.fillRect(-w / 2, -h / 2, w, h * .26); ctx.restore();
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 26); fs(ctx, null);
    line(ctx, [-w / 2, -h / 2 + h * .26, w / 2, -h / 2 + h * .26], 5);
    for (const x of [-w / 4, w / 4]) { ctx.beginPath(); rr(ctx, x - 10, -h / 2 - 24, 20, 48, 8); fs(ctx, '#9aa3ad', 4); }
    otext(ctx, s.top || 'AOÛT', 0, -h / 2 + h * .14, 52, '#fff', { weight: 800 });
    otext(ctx, s.day || '13', 0, h * .1, 170, '#2b2b2b', { weight: 800 });
    if (s.sub) otext(ctx, s.sub, 0, h / 2 - 44, 26, s.color || '#e8433b', { weight: 800 });
  };
  P.parchment = (ctx, s, t) => { // Leonardo's notebook page: mirrored handwriting + sketches
    const w = s.w || 460, h = s.h || 560;
    const fk = s.flipK || 0; ctx.save(); ctx.scale(Math.cos(fk * Math.PI) || .001, 1); const flipped = fk > .5;
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 10); fs(ctx, '#f1deb0');
    ctx.save(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 10); ctx.clip();
    ctx.globalAlpha = .25; ctx.fillStyle = '#c79a52'; ctx.fillRect(-w / 2, -h / 2, w, 20); ctx.globalAlpha = 1;
    const prog = s.progress !== undefined ? s.progress : 1;
    ctx.save(); if (!flipped) ctx.scale(-1, 1);
    const lines = ['Il sole non si', 'muove mai. La', 'luna è densa', 'e grave come', 'la terra.', 'Ogni azione', 'fatta dalla', 'natura è fatta'];
    lines.forEach((l, i) => { if (i / lines.length < prog) otext(ctx, l, -w / 2 + 40, -h / 2 + 60 + i * 52, 34, '#5a3b1c', { weight: 600, align: 'left', font: 'serif' }); });
    ctx.restore();
    // sketch of a flying machine
    ctx.globalAlpha = .7; ctx.beginPath(); ctx.moveTo(-120, h / 2 - 90); ctx.quadraticCurveTo(0, h / 2 - 170, 120, h / 2 - 90); ctx.lineWidth = 3; ctx.strokeStyle = '#5a3b1c'; ctx.stroke();
    for (let i = -3; i <= 3; i++) line(ctx, [i * 34, h / 2 - 120 - (3 - Math.abs(i)) * 10, i * 30, h / 2 - 60], 2, '#5a3b1c');
    ctx.globalAlpha = 1; ctx.restore();
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 10); fs(ctx, null);
    ctx.restore();
  };
  P.mirror = (ctx, s) => { const w = s.w || 300, h = s.h || 400; ctx.beginPath(); ctx.ellipse(0, 0, w / 2 + 18, h / 2 + 18, 0, 0, Math.PI * 2); fs(ctx, '#d9a45b'); ctx.beginPath(); ctx.ellipse(0, 0, w / 2, h / 2, 0, 0, Math.PI * 2); fs(ctx, '#cfeefc', 4); ctx.globalAlpha = .6; line(ctx, [-w / 4, -h / 4, -w / 8, -h / 3], 10, '#fff'); ctx.globalAlpha = 1; };
  P.quill = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : 200)); ctx.beginPath(); ctx.moveTo(0, 50); ctx.quadraticCurveTo(-30, -40, 6, -110); ctx.quadraticCurveTo(26, -40, 0, 50); fs(ctx, '#f6f1e6', 4); line(ctx, [0, 50, 2, -100], 3); ctx.restore(); };
  P.peopleGrid = (ctx, s, t) => { // 10 little figures, one highlighted (1 in 10)
    const n = 10, cols = 5, sp = 150;
    for (let i = 0; i < n; i++) {
      const k = clamp((t - (s.t0 || 0) - i * .06) / .25, 0, 1); if (k <= 0) continue;
      const x = (i % cols - (cols - 1) / 2) * sp, y = Math.floor(i / cols) * 230 - 115;
      const hl = i === (s.highlight !== undefined ? s.highlight : 7) && t > (s.hlAt || 0);
      ctx.save(); ctx.translate(x, y); const sc = EASE.back(k) * (hl ? 1 + .1 * Math.sin(t * 6) : 1); ctx.scale(sc, sc);
      const col = hl ? (s.hlColor || '#ff8a2a') : '#c9ced6';
      circ(ctx, 0, -60, 34, col); ctx.beginPath(); rr(ctx, -42, -22, 84, 100, [34, 34, 12, 12]); fs(ctx, col);
      if (hl) { line(ctx, [42, 0, 64, -40], 14, INK); line(ctx, [42, 0, 64, -40], 6, col); }
      ctx.restore();
    }
  };
  P.trophy = (ctx, s) => { poly(ctx, [-60, -200, 60, -200, 40, -90, -40, -90], '#ffcf3a'); ctx.beginPath(); rr(ctx, -14, -92, 28, 50, 4); fs(ctx, '#ffcf3a'); ctx.beginPath(); rr(ctx, -50, -44, 100, 44, 8); fs(ctx, '#8b5a2b'); };
  P.bigText = (ctx, s, t) => { // animated word art
    const k = s.t0 !== undefined ? EASE.back(clamp((t - s.t0) / .3, 0, 1)) : 1; if (k <= 0) return;
    ctx.save(); ctx.scale(k, k); if (s.rot) ctx.rotate(rad(s.rot));
    otext(ctx, s.text, 0, 0, s.size || 120, s.color || '#ffd23f', { weight: 900, outline: s.outline || 18, ocol: s.ocol || INK });
    ctx.restore();
  };
  P.inkStain = (ctx, s) => { ctx.globalAlpha = s.alpha || .9; P.splat(ctx, { color: '#2f56c4', size: s.size || .6, seed: 8, k: s.k }); ctx.globalAlpha = 1; };
  P.chair = (ctx, s) => { ctx.beginPath(); rr(ctx, -80, -300, 160, 200, 16); fs(ctx, s.color || '#4fa3e0'); ctx.beginPath(); rr(ctx, -90, -110, 180, 30, 8); fs(ctx, shade(s.color || '#4fa3e0', -.1)); line(ctx, [-70, -80, -70, 0], 10, '#7d838c'); line(ctx, [70, -80, 70, 0], 10, '#7d838c'); };
  P.easel = (ctx, s) => { line(ctx, [-100, 0, 0, -560], 16, '#8b5a2b'); line(ctx, [100, 0, 0, -560], 16, '#8b5a2b'); };
  P.window = (ctx, s) => { const w = s.w || 300, h = s.h || 360; ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 8); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, -w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 4); fs(ctx, s.sky || '#a8dcf7', 4); line(ctx, [0, -h / 2, 0, h / 2], 8, '#fff'); line(ctx, [-w / 2, 0, w / 2, 0], 8, '#fff'); };


  // ---------- "le plus grand" props ----------
  P.armoire = (ctx, s) => { // tall school cupboard, origin bottom centre; s.book: show a book lying on top
    const w = s.w || 380, h = s.h || 980;
    ctx.beginPath(); rr(ctx, -w / 2, -h, w, h, 12); fs(ctx, s.color || '#c68b59');
    ctx.beginPath(); rr(ctx, -w / 2 + 20, -h + 20, w - 40, h * .42, 6); fs(ctx, '#f3e3c8', 4);
    const r = rng(4); let cx = -w / 2 + 34;
    for (let row = 0; row < 2; row++) { cx = -w / 2 + 34; const by = -h + 20 + (row + 1) * h * .21 - 4; line(ctx, [-w / 2 + 20, by, w / 2 - 20, by], 5);
      while (cx < w / 2 - 60) { const bh = h * .14 + r() * 30, bw = 26 + r() * 16; ctx.beginPath(); rr(ctx, cx, by - bh, bw, bh, 3); fs(ctx, ['#ff7a6b', '#4fa3e0', '#ffd23f', '#58b368', '#a77bd8'][Math.floor(r() * 5)], 4); cx += bw + 4; } }
    for (const sx of [-1, 1]) { ctx.beginPath(); rr(ctx, sx > 0 ? 4 : -w / 2 + 20, -h * .54, w / 2 - 24, h * .5, 6); fs(ctx, shade(s.color || '#c68b59', -.08), 4); circ(ctx, sx * 26, -h * .3, 10, '#fff', 4); }
    if (s.book !== false) { ctx.save(); ctx.translate(s.bookX || 40, -h); ctx.rotate(rad(-4)); ctx.beginPath(); rr(ctx, -80, -46, 160, 46, 6); fs(ctx, s.bookColor || '#e8433b'); line(ctx, [-64, -24, 64, -24], 4, '#ffd23f'); ctx.restore(); }
  };
  P.book = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -70, -50, 140, 100, 8); fs(ctx, s.color || '#e8433b'); ctx.beginPath(); rr(ctx, -54, -36, 108, 22, 4); fs(ctx, '#ffd23f', 3); line(ctx, [-70, 40, 70, 40], 6, '#fff'); ctx.restore(); };
  P.ball = (ctx, s) => { const r = s.r || 60; ctx.save(); ctx.rotate(rad(s.rot || 0)); circ(ctx, 0, 0, r, '#fff');
    poly(ctx, [0, -r * .32, r * .3, -r * .1, r * .19, r * .26, -r * .19, r * .26, -r * .3, -r * .1], INK, 0);
    for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * Math.PI * 2 / 5; line(ctx, [Math.cos(a) * r * .33, Math.sin(a) * r * .33, Math.cos(a) * r * .8, Math.sin(a) * r * .8], 4); }
    ctx.restore(); };
  P.goal = (ctx, s) => { // front view of a goal, origin bottom centre
    const w = s.w || 1300, h = s.h || 640;
    ctx.save(); ctx.globalAlpha = .55; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 3;
    for (let x = -w / 2; x <= w / 2; x += 50) { ctx.beginPath(); ctx.moveTo(x, -h); ctx.lineTo(x * .9, -20); ctx.stroke(); }
    for (let y = -h; y < 0; y += 50) { ctx.beginPath(); ctx.moveTo(-w / 2, y); ctx.lineTo(w / 2, y); ctx.stroke(); }
    ctx.restore();
    ctx.beginPath(); rr(ctx, -w / 2 - 18, -h - 18, 36, h + 18, 8); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, w / 2 - 18, -h - 18, 36, h + 18, 8); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, -w / 2 - 18, -h - 18, w + 36, 36, 8); fs(ctx, '#fff');
  };
  P.camera = (ctx, s) => { // photographer's camera on a tripod, origin floor centre
    line(ctx, [0, -420, -90, 0], 10, '#55555c'); line(ctx, [0, -420, 90, 0], 10, '#55555c'); line(ctx, [0, -420, 0, -10], 10, '#55555c');
    ctx.beginPath(); rr(ctx, -90, -540, 180, 120, 16); fs(ctx, '#33333a'); circ(ctx, s.lens || 0, -480, 44, '#5a5a66'); circ(ctx, s.lens || 0, -480, 24, '#8fd0ff', 4);
    ctx.beginPath(); rr(ctx, -60, -570, 60, 34, 6); fs(ctx, '#33333a');
  };
  P.bench = (ctx, s) => { const w = s.w || 900; ctx.beginPath(); rr(ctx, -w / 2, -150, w, 34, 8); fs(ctx, s.color || '#c68b59'); for (const x of [-w / 2 + 60, w / 2 - 60]) { ctx.beginPath(); rr(ctx, x - 14, -118, 28, 118, 4); fs(ctx, shade(s.color || '#c68b59', -.15)); } };
  P.sign = (ctx, s) => { // hand-held cardboard sign, origin = grip (bottom centre)
    const w = s.w || 320, h = s.h || 200;
    ctx.save(); ctx.rotate(rad(s.rot || 0)); line(ctx, [0, 0, 0, -60], 12, '#a8774a');
    ctx.beginPath(); rr(ctx, -w / 2, -60 - h, w, h, 10); fs(ctx, s.color || '#f6efe0', 6);
    const L = String(s.text || '').split('\n'); L.forEach((l, i) => otext(ctx, l, 0, -60 - h / 2 + (i - (L.length - 1) / 2) * (s.ts || 56) * 1.05, s.ts || 56, s.tc || '#e8433b', { weight: 800, outline: 0 }));
    ctx.restore(); };
  P.toise = (ctx, s) => { // height chart on the wall, origin bottom centre; marks climb with s.progress
    const h = s.h || 1300;
    ctx.beginPath(); rr(ctx, -70, -h, 140, h, 10); fs(ctx, '#fff4d6');
    for (let y = 0; y < h; y += 50) line(ctx, [-70, -y, y % 200 === 0 ? -20 : -45, -y], 4);
    const marks = s.marks || [300, 420, 560, 720, 900, 1080], n = (s.progress !== undefined ? s.progress : 1) * marks.length;
    marks.forEach((m, i) => { if (i >= n) return; const k = clamp(n - i, 0, 1); line(ctx, [-60, -m, -60 + 130 * k, -m], 7, '#e8433b'); if (k > .9 && s.labels) otext(ctx, s.labels[i] || '', 120, -m, 34, '#e8433b', { weight: 800, outline: 5 }); });
  };
  P.doorway = (ctx, s) => { const w = s.w || 340, h = s.h || 760; // door frame, origin bottom centre
    if (s.beamOnly) { ctx.beginPath(); rr(ctx, -w / 2 - 34, -h - 34, w + 68, 34, 6); fs(ctx, s.color || '#f6f1e6'); return; }
    ctx.beginPath(); rr(ctx, -w / 2 - 34, -h - 34, w + 68, h + 34, 8); fs(ctx, s.color || '#f6f1e6');
    ctx.beginPath(); rr(ctx, -w / 2, -h, w, h, 4); fs(ctx, s.inside || '#6b8fb0', 4); };
  P.locker = (ctx, s) => { const n = s.n || 4, w = 150, h = s.h || 820; for (let i = 0; i < n; i++) { const x = (i - n / 2) * w; ctx.beginPath(); rr(ctx, x, -h, w - 8, h, 6); fs(ctx, s.colors ? s.colors[i % s.colors.length] : '#4fa3e0'); for (let k = 0; k < 4; k++) line(ctx, [x + 30, -h + 40 + k * 18, x + w - 38, -h + 40 + k * 18], 4); ctx.beginPath(); rr(ctx, x + w - 40, -h / 2, 14, 50, 4); fs(ctx, '#e8e8e8', 3); } };


  // ---------- "prénom" props ----------
  P.namelist = (ctx, s) => { // roll-call sheet, origin centre; s.names, s.hl (index highlighted), s.hlK
    const w = s.w || 360, h = s.h || 460, names = s.names || [];
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 8); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, 60, [8, 8, 0, 0]); fs(ctx, '#4fa3e0');
    otext(ctx, s.title || 'APPEL', 0, -h / 2 + 31, 30, '#fff', { weight: 800, outline: 0 });
    names.forEach((n, i) => { const y = -h / 2 + 100 + i * 52;
      if (i === s.hl) { ctx.globalAlpha = s.hlK !== undefined ? s.hlK : 1; ctx.fillStyle = '#ffe66b'; ctx.fillRect(-w / 2 + 14, y - 22, w - 28, 44); ctx.globalAlpha = 1; }
      ctx.save(); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.font = `700 ${i === s.hl ? 32 : 28}px Poppins`; ctx.fillStyle = i === s.hl ? '#e8433b' : '#2a3a6e'; ctx.fillText(n, -w / 2 + 34, y); ctx.restore();
      line(ctx, [-w / 2 + 20, y + 24, w / 2 - 20, y + 24], 2, '#cfe0f2'); });
    ctx.restore(); };
  P.writeLine = (ctx, s) => { // a handwriting line (CP exercise), origin centre; text written with progress s.textN
    const w = s.w || 900, txt = s.text || '', n = s.textN !== undefined ? Math.round(s.textN * txt.length) : txt.length;
    ctx.beginPath(); rr(ctx, -w / 2, -70, w, 140, 10); fs(ctx, '#fff', 4);
    line(ctx, [-w / 2 + 20, 30, w / 2 - 20, 30], 3, '#9cc8ef'); ctx.setLineDash([12, 10]); line(ctx, [-w / 2 + 20, -20, w / 2 - 20, -20], 2, '#9cc8ef'); ctx.setLineDash([]);
    ctx.save(); ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.font = `700 ${s.ts || 78}px Poppins`; ctx.fillStyle = s.tc || '#1f3f9e';
    if (s.spacing) { let x = -w / 2 + 30; for (const c of txt.slice(0, n)) { ctx.fillText(c, x, 28); x += ctx.measureText(c).width + s.spacing; } } else ctx.fillText(txt.slice(0, n), -w / 2 + 30, 28);
    ctx.restore(); };
  P.cup = (ctx, s) => { // take-away cup with a name written on it, origin bottom centre
    const sc = s.k !== undefined ? s.k : 1;
    poly(ctx, [-70, -260, 70, -260, 55, 0, -55, 0], '#ffffff', 6);
    ctx.beginPath(); rr(ctx, -84, -290, 168, 36, 10); fs(ctx, s.lid || '#5a3825');
    ctx.beginPath(); rr(ctx, -66, -170, 132, 70, 6); fs(ctx, s.sleeve || '#c68b59', 4);
    if (s.text) { ctx.save(); ctx.translate(0, -215); ctx.rotate(rad(-6)); otext(ctx, s.text, 0, 0, s.ts || 34, '#2b2b30', { weight: 800, outline: 0 }); ctx.restore(); }
  };
  P.phone = (ctx, s) => { // smartphone, origin centre
    const w = s.w || 260, h = s.h || 500;
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 36); fs(ctx, '#2b2b30');
    ctx.beginPath(); rr(ctx, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 26); fs(ctx, s.screen || '#e8f4ff', 0);
    if (s.face) { circ(ctx, 0, -40, 70, 'rgba(0,0,0,0)', 6); ctx.beginPath(); ctx.arc(0, -40, 70, 0, Math.PI * 2); ctx.lineWidth = 6; ctx.strokeStyle = s.faceCol || '#e8433b'; ctx.stroke();
      circ(ctx, -24, -54, 7, s.faceCol || '#e8433b', 0); circ(ctx, 24, -54, 7, s.faceCol || '#e8433b', 0); line(ctx, [-26, -6, 0, -18, 26, -6], 6, s.faceCol || '#e8433b'); }
    const L = String(s.text || '').split('\n'); L.forEach((l, i) => otext(ctx, l, 0, (s.ty !== undefined ? s.ty : 80) + i * (s.ts ? s.ts * 1.2 : 40), s.ts || 30, s.tc || '#e8433b', { weight: 800, outline: 0 }));
    ctx.beginPath(); rr(ctx, -40, -h / 2 + 22, 80, 14, 7); fs(ctx, '#2b2b30', 0);
    ctx.restore(); };
  P.passport = (ctx, s) => { // closed passport or open page with name
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    if (!s.open) { ctx.beginPath(); rr(ctx, -80, -110, 160, 220, 10); fs(ctx, '#7a1f2e'); circ(ctx, 0, -10, 34, null, 0); ctx.beginPath(); ctx.arc(0, -10, 34, 0, Math.PI * 2); ctx.lineWidth = 4; ctx.strokeStyle = '#e8c24a'; ctx.stroke(); otext(ctx, 'PASSEPORT', 0, 70, 20, '#e8c24a', { weight: 800, outline: 0 }); }
    else { ctx.beginPath(); rr(ctx, -260, -150, 520, 300, 12); fs(ctx, '#7a1f2e'); ctx.beginPath(); rr(ctx, -244, -136, 488, 272, 8); fs(ctx, '#f3e9d6', 4);
      ctx.beginPath(); rr(ctx, -220, -100, 140, 170, 6); fs(ctx, '#cfe0f2', 4); circ(ctx, -150, -40, 34, '#f6cfa8', 4); ctx.beginPath(); ctx.ellipse(-150, -62, 38, 20, 0, Math.PI, 0); fs(ctx, '#6b3e26', 4);
      ctx.save(); ctx.textAlign = 'left'; ctx.font = '600 20px Poppins'; ctx.fillStyle = '#8a7a66'; ctx.fillText('Nom / Prénom', -50, -70); ctx.font = `800 ${s.ts || 40}px Poppins`; ctx.fillStyle = '#2b2b30'; ctx.fillText(s.text || '', -50, -22);
      for (let i = 0; i < 3; i++) line(ctx, [-50, 20 + i * 34, 210, 20 + i * 34], 3, '#d8ccb6'); ctx.restore(); }
    ctx.restore(); };
  P.ticket = (ctx, s) => { // boarding pass, origin centre
    ctx.save(); if (s.rot) ctx.rotate(rad(s.rot));
    ctx.beginPath(); rr(ctx, -230, -100, 460, 200, 14); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, -230, -100, 460, 50, [14, 14, 0, 0]); fs(ctx, '#4fa3e0');
    otext(ctx, 'CARTE D\'EMBARQUEMENT', 0, -75, 22, '#fff', { weight: 800, outline: 0 });
    ctx.save(); ctx.textAlign = 'left'; ctx.font = `800 ${s.ts || 36}px Poppins`; ctx.fillStyle = '#2b2b30'; ctx.fillText(s.text || '', -200, -4); ctx.font = '700 26px Poppins'; ctx.fillStyle = '#7d838c'; ctx.fillText('PARIS  ✈  ' + (s.dest || 'MONTRÉAL'), -200, 50); ctx.restore();
    ctx.setLineDash([8, 8]); line(ctx, [120, -46, 120, 96], 3, '#9aa3ad'); ctx.setLineDash([]);
    for (let i = 0; i < 8; i++) line(ctx, [140 + i * 9, -20, 140 + i * 9, 60], i % 3 ? 3 : 6);
    ctx.restore(); };
  P.laptop = (ctx, s) => { // laptop on a table, origin = bottom centre
    ctx.beginPath(); rr(ctx, -230, -330, 460, 300, 16); fs(ctx, '#3a3f4a');
    ctx.beginPath(); rr(ctx, -212, -312, 424, 264, 8); fs(ctx, s.screen || '#f4f8ff', 0);
    ctx.beginPath(); rr(ctx, -270, -32, 540, 32, 10); fs(ctx, '#c9ced6');
    if (s.title) { ctx.beginPath(); rr(ctx, -212, -312, 424, 50, [8, 8, 0, 0]); fs(ctx, '#4fa3e0', 0); otext(ctx, s.title, 0, -287, 24, '#fff', { weight: 800, outline: 0 }); }
    const L = String(s.text || '').split('\n'); L.forEach((l, i) => otext(ctx, l, 0, -210 + i * 46, s.ts || 34, s.tc || '#2b2b30', { weight: 800, outline: 0 }));
    if (s.err) { ctx.beginPath(); rr(ctx, -190, -118, 380, 60, 14); fs(ctx, '#e8433b', 4); otext(ctx, s.err, 0, -88, 28, '#fff', { weight: 800, outline: 0 }); }
    if (s.badge) { ctx.beginPath(); rr(ctx, -90, -110, 180, 50, 25); fs(ctx, '#58b368', 4); otext(ctx, s.badge, 0, -85, 26, '#fff', { weight: 800, outline: 0 }); }
  };
  P.stamp = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -22, -120, 44, 80, 14); fs(ctx, '#8b5a2b'); ctx.beginPath(); rr(ctx, -60, -44, 120, 44, 8); fs(ctx, '#e02f2f'); ctx.restore(); };


  // ---------- "29 février" props ----------
  P.baby = (ctx, s) => { // swaddled baby, origin centre
    ctx.save(); ctx.rotate(rad(s.rot || 0));
    ctx.beginPath(); ctx.ellipse(10, 20, 120, 70, 0, 0, Math.PI * 2); fs(ctx, s.color || '#bfe3f7');
    circ(ctx, -80, -10, 56, '#f6cfa8'); ctx.beginPath(); ctx.ellipse(-80, -40, 58, 30, 0, Math.PI, 0); fs(ctx, '#6b3e26');
    if (s.cry) { line(ctx, [-104, -14, -90, -8], 4); line(ctx, [-70, -14, -56, -8], 4); ell(ctx, -80, 16, 14, 10, '#7a2e2e', 3); }
    else { circ(ctx, -98, -10, 5, INK, 0); circ(ctx, -62, -10, 5, INK, 0); ctx.beginPath(); ctx.arc(-80, 8, 10, .2, Math.PI - .2); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke(); }
    ell(ctx, -112, 4, 10, 7, 'rgba(255,120,140,.5)', 0); ell(ctx, -48, 4, 10, 7, 'rgba(255,120,140,.5)', 0);
    line(ctx, [-20, 0, 40, 60], 5, shade(s.color || '#bfe3f7', -.15));
    ctx.restore(); };
  P.balloons = (ctx, s, t) => { // bunch of balloons, origin = bottom of strings
    const cols = s.colors || ['#ff7a6b', '#ffd23f', '#4fa3e0', '#58b368', '#a77bd8'], n = s.n || 3;
    for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * .35, sw = Math.sin(t * 2 + i) * 8, bx = Math.sin(a) * 260 + sw, by = -Math.cos(a) * 380 - (i % 2) * 40;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(bx * .4, by * .5, bx, by + 70); ctx.lineWidth = 3; ctx.strokeStyle = INK; ctx.stroke();
      ell(ctx, bx, by, 62, 74, cols[i % cols.length], 5); poly(ctx, [bx - 10, by + 80, bx + 10, by + 80, bx, by + 70], cols[i % cols.length], 3); ell(ctx, bx - 22, by - 24, 12, 18, 'rgba(255,255,255,.6)', 0); } };
  P.gift = (ctx, s) => { const w = s.w || 160, c = s.color || '#e8433b'; ctx.beginPath(); rr(ctx, -w / 2, -w * .8, w, w * .8, 8); fs(ctx, c); ctx.beginPath(); rr(ctx, -w / 2 - 10, -w * .95, w + 20, w * .2, 6); fs(ctx, c);
    ctx.fillStyle = s.ribbon || '#ffd23f'; ctx.fillRect(-12, -w * .95, 24, w * .95); ctx.strokeRect(-12, -w * .95, 24, w * .95);
    ell(ctx, -26, -w * .98, 26, 16, s.ribbon || '#ffd23f', 4); ell(ctx, 26, -w * .98, 26, 16, s.ribbon || '#ffd23f', 4); };
  P.febCal = (ctx, s, t) => { // February month grid; 29 missing (or present when s.leap); s.hl = highlighted day
    const cw = 110, ch = 96, w = cw * 7 + 40, h = ch * 5 + 170;
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 24); fs(ctx, '#fff');
    ctx.save(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 24); ctx.clip(); ctx.fillStyle = s.color || '#4fa3e0'; ctx.fillRect(-w / 2, -h / 2, w, 110); ctx.restore(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 24); fs(ctx, null);
    otext(ctx, (s.title || 'FÉVRIER') + (s.year ? '  ' + s.year : ''), 0, -h / 2 + 56, 54, '#fff', { weight: 800, outline: 6 });
    const x0 = -w / 2 + 20 + cw / 2, y0 = -h / 2 + 130 + ch / 2, start = s.start || 3;
    for (let d = 1; d <= 29; d++) { const i = d - 1 + start, cx = x0 + (i % 7) * cw, cy = y0 + Math.floor(i / 7) * ch;
      if (d === 29) { if (s.leap) { ctx.beginPath(); rr(ctx, cx - cw / 2 + 6, cy - ch / 2 + 6, cw - 12, ch - 12, 12); fs(ctx, '#ffd23f', 4); otext(ctx, '29', cx, cy, 44, '#e8433b', { weight: 800, outline: 0 }); }
        else { ctx.setLineDash([10, 8]); ctx.beginPath(); rr(ctx, cx - cw / 2 + 6, cy - ch / 2 + 6, cw - 12, ch - 12, 12); ctx.lineWidth = 4; ctx.strokeStyle = '#e8433b'; ctx.stroke(); ctx.setLineDash([]); otext(ctx, '?', cx, cy, 52, '#e8433b', { weight: 800, outline: 0 }); }
        continue; }
      if (d === s.hl) { ctx.beginPath(); rr(ctx, cx - cw / 2 + 6, cy - ch / 2 + 6, cw - 12, ch - 12, 12); fs(ctx, '#ffd23f', 4); }
      otext(ctx, String(d), cx, cy, 40, '#2b2b30', { weight: 700, outline: 0 }); }
  };
  P.orbit = (ctx, s, t) => { // sun + earth going round; s.k = fraction of the year (0..1+)
    const R = s.r || 380, k = s.k !== undefined ? s.k : (t * .2) % 1;
    ctx.save(); ctx.setLineDash([16, 14]); ctx.beginPath(); ctx.ellipse(0, 0, R, R * .72, 0, 0, Math.PI * 2); ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(255,255,255,.7)'; ctx.stroke(); ctx.restore();
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(ctx, [Math.cos(a) * 120, Math.sin(a) * 120, Math.cos(a) * 160, Math.sin(a) * 160], 10, '#ffb52e'); }
    circ(ctx, 0, 0, 110, '#ffd23f', 6); circ(ctx, -34, -20, 10, INK, 0); circ(ctx, 34, -20, 10, INK, 0); ctx.beginPath(); ctx.arc(0, 14, 30, .2, Math.PI - .2); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
    const a = -Math.PI / 2 + k * Math.PI * 2, ex = Math.cos(a) * R, ey = Math.sin(a) * R * .72;
    ctx.save(); ctx.translate(ex, ey); circ(ctx, 0, 0, 62, '#4fa3e0', 6); ell(ctx, -16, -12, 26, 18, '#58b368', 0); ell(ctx, 22, 18, 18, 14, '#58b368', 0); ctx.restore();
  };
  P.seasons = (ctx, s, t) => { // season wheel, rotated by s.rot (deg); a fixed arrow on top
    const R = s.r || 300, L = [['PRINTEMPS', '#7fd17a'], ['ÉTÉ', '#ffd23f'], ['AUTOMNE', '#ff9a3c'], ['HIVER', '#8fd0ff']];
    ctx.save(); ctx.rotate(rad(s.rot || 0));
    L.forEach(([n, c], i) => { const a0 = -Math.PI / 2 - Math.PI / 4 + i * Math.PI / 2; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, a0, a0 + Math.PI / 2); ctx.closePath(); fs(ctx, c, 6);
      ctx.save(); const am = a0 + Math.PI / 4; ctx.translate(Math.cos(am) * R * .6, Math.sin(am) * R * .6); ctx.rotate(am + Math.PI / 2); otext(ctx, n, 0, 0, 40, '#fff', { weight: 800, outline: 6 }); ctx.restore(); });
    ctx.restore(); circ(ctx, 0, 0, 30, '#fff', 6);
    poly(ctx, [-40, -R - 70, 40, -R - 70, 0, -R + 10], '#e8433b', 6);
  };


  // ---------- "décembre" props ----------
  P.xmasTree = (ctx, s, t) => { // origin bottom centre
    ctx.beginPath(); rr(ctx, -40, -90, 80, 90, 6); fs(ctx, '#8b5a2b');
    ctx.beginPath(); rr(ctx, -110, -60, 220, 60, 10); fs(ctx, '#e8433b');
    for (let i = 0; i < 3; i++) { const y = -90 - i * 200, w = 360 - i * 90; poly(ctx, [-w, y, w, y, 0, y - 300], i % 2 ? '#4fae5a' : '#3e9c4c', 6); }
    const cols = ['#ffd23f', '#e8433b', '#4fa3e0', '#ffffff', '#a77bd8'], r = rng(7);
    for (let i = 0; i < 16; i++) { const lvl = i % 3, y = -130 - lvl * 200 - r() * 120, w = (360 - lvl * 90) * (1 - ((-y - 90 - lvl * 200) / 300)) * .85; const x = (r() * 2 - 1) * w; const on = .6 + .4 * Math.sin(t * 4 + i); ctx.globalAlpha = on; circ(ctx, x, y, 18, cols[i % 5], 4); ctx.globalAlpha = 1; }
    poly(ctx, [0, -800, 22, -760, 66, -760, 30, -732, 44, -688, 0, -714, -44, -688, -30, -732, -66, -760, -22, -760], '#ffd23f', 5);
  };
  P.toy = (ctx, s) => { // little robot toy, origin bottom centre
    ctx.save(); ctx.scale(s.k || 1, s.k || 1);
    ctx.beginPath(); rr(ctx, -60, -150, 120, 110, 16); fs(ctx, s.color || '#4fa3e0'); ctx.beginPath(); rr(ctx, -50, -250, 100, 90, 18); fs(ctx, '#c9ced6');
    circ(ctx, -20, -208, 12, '#ffd23f', 4); circ(ctx, 20, -208, 12, '#ffd23f', 4); line(ctx, [0, -250, 0, -280], 5); circ(ctx, 0, -286, 10, '#e8433b', 4);
    ctx.beginPath(); rr(ctx, -50, -40, 36, 40, 8); fs(ctx, '#55555c'); ctx.beginPath(); rr(ctx, 14, -40, 36, 40, 8); fs(ctx, '#55555c'); ctx.restore(); };
  P.giftTag = (ctx, s) => { // big gift with a hanging label, origin bottom centre
    P.gift(ctx, { w: s.w || 260, color: s.color || '#58b368', ribbon: s.ribbon || '#e8433b' });
    const w = s.w || 260; line(ctx, [20, -w * .95, 120, -w * .6], 4);
    ctx.save(); ctx.translate(120 + (s.lx || 0), -w * .6 + (s.ly || 0)); ctx.rotate(rad(-8));
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(40, -40); ctx.lineTo(420, -40); ctx.lineTo(420, 120); ctx.lineTo(40, 120); ctx.lineTo(0, 80); ctx.closePath(); fs(ctx, '#fff8e6');
    const L = String(s.text || '').split('\n'); L.forEach((l, i) => otext(ctx, l, 230, 0 + i * 48, s.ts || 36, '#e8433b', { weight: 800, outline: 0 }));
    ctx.restore(); };
  P.chocoBox = (ctx, s) => { ctx.beginPath(); rr(ctx, -150, -90, 300, 90, 10); fs(ctx, '#7a3b2e'); ctx.beginPath(); rr(ctx, -130, -76, 260, 62, 6); fs(ctx, '#ffd23f', 4);
    for (let i = 0; i < 4; i++) circ(ctx, -96 + i * 64, -45, 20, '#5a3825', 3); otext(ctx, s.text || '', 0, -120, 30, '#7a3b2e', { weight: 800, outline: 0 }); };
  P.envelope = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -120, -80, 240, 160, 10); fs(ctx, s.color || '#fff'); line(ctx, [-120, -80, 0, 10, 120, -80], 4); circ(ctx, 0, 10, 18, '#e8433b', 3); ctx.restore(); };
  P.barChart = (ctx, s, t) => { // months Jan..Dec, bar heights s.vals (0..1), grow with s.k
    const v = s.vals || [1, .92, .84, .76, .68, .6, .52, .46, .4, .34, .28, .22], L = 'JFMAMJJASOND', bw = 62, H = s.h || 520, k = s.k !== undefined ? s.k : 1;
    line(ctx, [-6 * bw - 20, 0, 6 * bw + 20, 0], 6, '#fff');
    v.forEach((x, i) => { const h = H * x * clamp(k * 1.4 - i * .03, 0, 1), cx = -6 * bw + i * bw + bw / 2; if (h > 0) { ctx.beginPath(); rr(ctx, cx - bw * .38, -h, bw * .76, h, 8); fs(ctx, i === (s.hl !== undefined ? s.hl : 11) ? '#e8433b' : (s.color || '#58b368'), 4); }
      otext(ctx, L[i], cx, 36, 30, '#fff', { weight: 800, outline: 0 }); });
  };
  P.stopwatch = (ctx, s) => { circ(ctx, 0, 0, 90, '#fff', 6); ctx.beginPath(); rr(ctx, -16, -130, 32, 40, 6); fs(ctx, '#55555c'); const a = (s.a || 0) * Math.PI * 2; line(ctx, [0, 0, Math.sin(a) * 66, -Math.cos(a) * 66], 7, '#e8433b'); circ(ctx, 0, 0, 10, INK, 0); };


  // ---------- "roux" props ----------
  P.paintPot = (ctx, s) => { ctx.beginPath(); rr(ctx, -80, -150, 160, 150, 12); fs(ctx, '#c9ced6'); ell(ctx, 0, -150, 80, 20, s.color || '#ff7a2a');
    ctx.beginPath(); ctx.moveTo(-60, -150); ctx.quadraticCurveTo(-70, -90, -50, -70); ctx.quadraticCurveTo(-36, -100, -30, -150); ctx.closePath(); fs(ctx, s.color || '#ff7a2a', 4);
    line(ctx, [60, -160, 130, -300], 12, '#c68b59'); ctx.beginPath(); rr(ctx, 110, -340, 50, 60, 8); fs(ctx, s.color || '#ff7a2a'); };
  P.carrot = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); poly(ctx, [-60, -200, 60, -200, 0, 200], '#ff8a2a', 6);
    for (const y of [-120, -40, 40]) line(ctx, [-30 + (y + 200) / 400 * 25, y, -6, y + 6], 4);
    for (const a of [-.4, 0, .4]) { ctx.save(); ctx.translate(0, -200); ctx.rotate(a); ell(ctx, 0, -60, 22, 60, '#58b368', 4); ctx.restore(); } ctx.restore(); };
  P.sun = (ctx, s, t) => { const R = s.r || 150; ctx.save(); ctx.rotate(t * .4); for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); poly(ctx, [-24, -R - 20, 24, -R - 20, 0, -R - 90], '#ffb52e', 5); } ctx.restore();
    circ(ctx, 0, 0, R, '#ffd23f', 6); if (s.face !== false) { circ(ctx, -R * .3, -R * .15, R * .08, INK, 0); circ(ctx, R * .3, -R * .15, R * .08, INK, 0); ctx.beginPath(); ctx.arc(0, R * .12, R * .3, .2, Math.PI - .2); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.stroke(); } };
  P.tree = (ctx, s) => { ctx.beginPath(); rr(ctx, -50, -500, 100, 500, 14); fs(ctx, '#8b5a2b'); for (const [x, y, r] of [[-180, -620, 200], [180, -620, 200], [0, -800, 240], [-60, -560, 180], [90, -540, 170]]) circ(ctx, x, y, r, '#58b368', 6);
    ctx.globalAlpha = .18; ell(ctx, 0, 10, 420, 60, '#000', 0); ctx.globalAlpha = 1; };
  P.sunscreen = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -50, -180, 100, 180, 20); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, -50, -110, 100, 60, 0); fs(ctx, '#ff8a2a', 0); line(ctx, [-50, -110, 50, -110], 4); line(ctx, [-50, -50, 50, -50], 4);
    otext(ctx, s.text || 'SPF 50', 0, -80, 24, '#fff', { weight: 800, outline: 0 }); ctx.beginPath(); rr(ctx, -30, -220, 60, 44, 10); fs(ctx, '#4fa3e0'); ctx.restore(); };
  P.tomato = (ctx, s) => { circ(ctx, 0, 0, s.r || 130, '#e8433b'); ell(ctx, -40, -50, 26, 16, 'rgba(255,255,255,.55)', 0);
    for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * Math.PI * 2 / 5; poly(ctx, [0, -(s.r || 130) + 6, Math.cos(a) * 60, -(s.r || 130) + 6 + Math.sin(a) * 30 + 20, Math.cos(a + .3) * 20, -(s.r || 130) + 20], '#58b368', 4); } };
  P.dna = (ctx, s, t) => { const H = s.h || 900, ph = t * 2; for (let y = -H / 2; y <= H / 2; y += 50) { const a = y / 110 + ph, x1 = Math.sin(a) * 150, x2 = -x1, z = Math.cos(a);
      line(ctx, [x1, y, x2, y], 6, z > 0 ? '#ffd23f' : '#c9a227'); circ(ctx, x1, y, 22, z > 0 ? '#ff8a2a' : '#c46a22', 4); circ(ctx, x2, y, 22, z > 0 ? '#4fa3e0' : '#2f6fa8', 4); }
    if (s.hl !== undefined) { const y = s.hl; ctx.beginPath(); rr(ctx, -210, y - 40, 420, 80, 20); ctx.lineWidth = 8; ctx.strokeStyle = '#e8433b'; ctx.stroke(); } };
  P.dyeBox = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -110, -300, 220, 300, 14); fs(ctx, '#ff8a2a');
    circ(ctx, 0, -190, 70, '#f6cfa8', 5); ctx.beginPath(); ctx.ellipse(0, -215, 80, 50, 0, Math.PI, 0); fs(ctx, '#c4561f', 5);
    ctx.beginPath(); rr(ctx, -96, -96, 192, 80, 10); fs(ctx, '#fff', 4); otext(ctx, 'TEINTURE', 0, -74, 26, '#c4561f', { weight: 800, outline: 0 }); otext(ctx, 'ROUSSE', 0, -42, 30, '#c4561f', { weight: 900, outline: 0 }); ctx.restore(); };

  // ---------- "petit dernier" props ----------
  P.schoolbag = (ctx, s) => { // cartable, origin = handle (top centre); s.text = name on the flap, s.sticker 0..1 (label sliding over it)
    ctx.save(); ctx.rotate(rad(s.rot || 0)); const c = s.color || '#e8433b';
    ctx.beginPath(); ctx.arc(0, 20, 34, Math.PI, 0); ctx.lineWidth = 12; ctx.strokeStyle = INK; ctx.stroke();
    ctx.beginPath(); rr(ctx, -150, 20, 300, 230, 22); fs(ctx, c);
    ctx.beginPath(); rr(ctx, -150, 20, 300, 130, [22, 22, 30, 30]); fs(ctx, shade(c, -.12));
    ctx.beginPath(); rr(ctx, -22, 130, 44, 46, 8); fs(ctx, '#ffd23f', 4);
    if (s.text) { ctx.beginPath(); rr(ctx, -110, 44, 220, 64, 10); fs(ctx, '#fff', 4); otext(ctx, s.text, 0, 77, s.ts || 40, '#2a4fa8', { weight: 900, outline: 0 }); }
    if (s.sticker) { const k = clamp(s.sticker, 0, 1); ctx.save(); ctx.translate(lerpN(260, 0, k), 76); ctx.rotate(rad(-4)); ctx.beginPath(); rr(ctx, -118, -38, 236, 76, 10); fs(ctx, '#fff9c2', 4);
      otext(ctx, s.sticker2 || 'MOI', 0, 0, 40, '#e8433b', { weight: 900, outline: 0 }); ctx.restore(); }
    ctx.restore(); };
  const lerpN = (a, b, k) => a + (b - a) * k;
  P.tshirt = (ctx, s) => { // hand-me-down tee, origin centre; s.names = owner tags (crossed out except last), s.n how many shown
    ctx.save(); ctx.rotate(rad(s.rot || 0)); const c = s.color || '#4fa3e0';
    poly(ctx, [-90, -170, -180, -120, -230, -10, -160, 20, -130, -40, -130, 190, 130, 190, 130, -40, 160, 20, 230, -10, 180, -120, 90, -170, 40, -140, -40, -140], c, 6);
    ctx.beginPath(); ctx.arc(0, -160, 44, 0, Math.PI); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
    ctx.globalAlpha = .35; ell(ctx, -50, 60, 40, 26, shade(c, -.35), 0); ell(ctx, 60, 130, 26, 18, shade(c, -.35), 0); ctx.globalAlpha = 1;
    const N = s.names || [], n = s.n !== undefined ? s.n : N.length;
    N.slice(0, n).forEach((nm, i) => { const y = -90 + i * 62; ctx.beginPath(); rr(ctx, -95, y - 24, 190, 50, 8); fs(ctx, '#fff', 4);
      otext(ctx, nm, 0, y + 1, 30, '#2b2b2b', { weight: 800, outline: 0 }); if (i < N.length - 1 && i < n - 1) line(ctx, [-80, y + 2, 80, y + 2], 6, '#e8433b'); });
    ctx.restore(); };
  P.car = (ctx, s) => { // cartoon car, origin bottom centre
    ctx.save(); const k = s.k || 1; ctx.scale(k, k); const c = s.color || '#e8433b';
    ctx.beginPath(); ctx.moveTo(-150, -190); ctx.lineTo(120, -190); ctx.lineTo(190, -110); ctx.lineTo(-200, -110); ctx.closePath(); fs(ctx, c);
    poly(ctx, [-130, -175, -20, -175, -20, -115, -170, -115], '#bfe3f7', 4); poly(ctx, [0, -175, 110, -175, 160, -115, 0, -115], '#bfe3f7', 4);
    ctx.beginPath(); rr(ctx, -290, -120, 580, 90, 30); fs(ctx, c);
    ell(ctx, 270, -86, 16, 12, '#ffd23f', 4); ell(ctx, -275, -86, 12, 12, '#ff7a6b', 4);
    for (const x of [-170, 170]) { circ(ctx, x, -30, 58, '#2b2b30'); circ(ctx, x, -30, 24, '#c9ced6', 4); }
    ctx.restore(); };
  P.album = (ctx, s) => { // open photo album, origin centre; s.n = photos on the pages (3 or 50), s.k = how many shown (0..1), s.title
    const w = 860, h = 560; ctx.beginPath(); rr(ctx, -w / 2 - 20, -h / 2 - 20, w + 40, h + 40, 18); fs(ctx, s.color || '#8b5a2b');
    ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w / 2 - 6, h, 8); fs(ctx, '#fff8e6', 4); ctx.beginPath(); rr(ctx, 6, -h / 2, w / 2 - 6, h, 8); fs(ctx, '#fff8e6', 4);
    const n = s.n || 3, shown = Math.round(n * (s.k !== undefined ? s.k : 1));
    let cols, ph, pw; if (n <= 4) { cols = 1; pw = 260; ph = 170; } else { cols = 5; pw = 66; ph = 52; }
    const cells = []; if (n <= 4) { cells.push([-215, -120], [-215, 110], [215, -120]); } else { for (let i = 0; i < n; i++) { const pg = i < 25 ? -1 : 1, j = i % 25; cells.push([pg * 215 + ((j % 5) - 2) * 78, -210 + Math.floor(j / 5) * 100]); } }
    const r = rng(s.seed || 4);
    for (let i = 0; i < shown && i < cells.length; i++) { const [x, y] = cells[i]; ctx.save(); ctx.translate(x, y); ctx.rotate(rad((r() - .5) * 8));
      ctx.beginPath(); rr(ctx, -pw / 2 - 8, -ph / 2 - 8, pw + 16, ph + 16, 4); fs(ctx, '#fff', 3); ctx.fillStyle = ['#bfe3f7', '#ffe0c7', '#d7f0c8', '#f7d6e8'][i % 4]; ctx.fillRect(-pw / 2, -ph / 2, pw, ph);
      const R = Math.min(pw, ph) * .22; circ(ctx, 0, R * .3, R, '#f6cfa8', n > 4 ? 2 : 3); ctx.restore(); }
    if (s.title) otext(ctx, s.title, 0, -h / 2 - 60, 44, '#fff', { weight: 900 });
  };
  P.box = (ctx, s) => { // cardboard box with label, origin bottom centre
    const w = s.w || 300, h = s.h || 220; ctx.save(); ctx.rotate(rad(s.rot || 0));
    ctx.beginPath(); rr(ctx, -w / 2, -h, w, h, 6); fs(ctx, '#c9965a'); poly(ctx, [-w / 2, -h, -w / 2 - 30, -h - 60, -10, -h - 40, 0, -h], '#b98549', 4); poly(ctx, [w / 2, -h, w / 2 + 30, -h - 60, 10, -h - 40, 0, -h], '#b98549', 4);
    line(ctx, [0, -h, 0, 0], 4, shade('#c9965a', -.2)); if (s.text) { ctx.beginPath(); rr(ctx, -w * .38, -h * .62, w * .76, h * .34, 6); fs(ctx, '#fff', 3); otext(ctx, s.text, 0, -h * .45, s.ts || 30, '#2b2b2b', { weight: 900, outline: 0 }); }
    ctx.restore(); };
  P.gavel = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : -30)); line(ctx, [0, 0, 0, -160], 16, '#8b5a2b'); ctx.beginPath(); rr(ctx, -80, -210, 160, 70, 16); fs(ctx, '#a8774a'); line(ctx, [-50, -210, -50, -140], 4); line(ctx, [50, -210, 50, -140], 4); ctx.restore(); };
  P.stairs = (ctx, s, t) => { // birth-order podium: 3 steps, labels
    const L = s.labels || ['AÎNÉ', 'CADET', 'PETIT DERNIER'];
    [[-300, 360], [0, 240], [300, 120]].forEach(([x, h], i) => { ctx.beginPath(); rr(ctx, x - 140, -h, 280, h, 10); fs(ctx, ['#4fa3e0', '#58b368', '#ff8a2a'][i]); otext(ctx, L[i], x, -h / 2, i === 2 ? 30 : 38, '#fff', { weight: 900 }); });
  };

  // ---------- "Paris" props ----------
  P.eiffel = (ctx, s, t) => { // Eiffel tower, origin bottom centre, ~1500 tall at s=1
    const c = s.color || '#8a6a4a', k = s.k || 1; ctx.save(); ctx.scale(k, k);
    const L = (pts, w) => line(ctx, pts, w, c);
    poly(ctx, [-420, 0, -300, 0, -120, -560, -60, -1100, -20, -1420, 20, -1420, 60, -1100, 120, -560, 300, 0, 420, 0, 210, -520, 90, -1100, 30, -1440, -30, -1440, -90, -1100, -210, -520], c, 6);
    ctx.beginPath(); ctx.moveTo(-250, 0); ctx.quadraticCurveTo(0, -380, 250, 0); ctx.lineTo(170, 0); ctx.quadraticCurveTo(0, -260, -170, 0); ctx.closePath(); fs(ctx, s.bg || '#bfe6fb', 4);
    ctx.beginPath(); rr(ctx, -270, -600, 540, 50, 8); fs(ctx, shade(c, -.15)); ctx.beginPath(); rr(ctx, -140, -1120, 280, 40, 8); fs(ctx, shade(c, -.15));
    for (let y = -520; y > -1080; y -= 80) { const w = 210 - (y + 520) / -560 * 110; L([-w * .9, y, w * .9, y - 70], 4); L([w * .9, y, -w * .9, y - 70], 4); }
    line(ctx, [0, -1440, 0, -1560], 10, c);
    if (s.lights) { for (let i = 0; i < 14; i++) { const a = Math.sin(t * 9 + i * 2.3) > .4; if (a) circ(ctx, Math.sin(i * 7.1) * (60 + i * 14), -200 - i * 85, 9, '#fff6b0', 0); } }
    ctx.restore(); };
  P.suitcase = (ctx, s) => { // rolling suitcase, origin = handle grip
    ctx.save(); ctx.rotate(rad(s.rot || 0)); line(ctx, [-40, 0, -40, 160], 10, '#55555c'); line(ctx, [40, 0, 40, 160], 10, '#55555c'); line(ctx, [-50, 0, 50, 0], 14, '#33333a');
    ctx.beginPath(); rr(ctx, -110, 150, 220, 300, 24); fs(ctx, s.color || '#4fa3e0'); for (const x of [-50, 0, 50]) line(ctx, [x, 170, x, 430], 4, shade(s.color || '#4fa3e0', -.25));
    circ(ctx, -70, 465, 18, '#2b2b30', 3); circ(ctx, 70, 465, 18, '#2b2b30', 3); ctx.restore(); };
  P.sandwich = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0));
    ctx.beginPath(); ctx.ellipse(0, 0, 260, 80, 0, 0, Math.PI * 2); fs(ctx, '#e8b46a'); ctx.beginPath(); ctx.moveTo(-250, 0); for (let x = -250; x <= 250; x += 50) ctx.lineTo(x + 25, 30); ctx.lineTo(250, 0); ctx.lineWidth = 16; ctx.strokeStyle = '#58b368'; ctx.stroke();
    ctx.beginPath(); rr(ctx, -230, 14, 460, 22, 10); fs(ctx, '#ff7a8a', 3); for (const x of [-180, -60, 60, 180]) line(ctx, [x - 30, -40, x + 30, -60], 5, '#c98a3a'); ctx.restore(); };
  P.coffee = (ctx, s) => { // espresso cup, origin bottom centre
    ctx.beginPath(); ctx.ellipse(0, 0, 170, 30, 0, 0, Math.PI * 2); fs(ctx, '#fff'); ctx.beginPath(); ctx.moveTo(-110, -200); ctx.lineTo(110, -200); ctx.quadraticCurveTo(110, -10, 0, -10); ctx.quadraticCurveTo(-110, -10, -110, -200); ctx.closePath(); fs(ctx, '#fff');
    ctx.beginPath(); ctx.arc(130, -130, 46, -Math.PI / 2, Math.PI / 2); ctx.lineWidth = 18; ctx.strokeStyle = INK; ctx.stroke(); ell(ctx, 0, -200, 110, 22, '#6b3e26', 5);
    for (const x of [-40, 30]) { ctx.beginPath(); ctx.moveTo(x, -240); ctx.quadraticCurveTo(x + 30, -290, x, -330); ctx.quadraticCurveTo(x - 30, -370, x, -410); ctx.lineWidth = 8; ctx.strokeStyle = 'rgba(255,255,255,.8)'; ctx.stroke(); } };
  P.dossier = (ctx, s) => { // stack of documents, origin centre
    ctx.save(); ctx.rotate(rad(s.rot || 0)); const L = s.labels || ['FICHE DE PAIE', 'FICHE DE PAIE', 'FICHE DE PAIE', 'GARANT', 'DOSSIER'], n = s.n !== undefined ? s.n : L.length;
    for (let i = 0; i < Math.min(n, L.length); i++) { ctx.save(); ctx.translate(((i * 37) % 5 - 2) * 14, -i * 46); ctx.rotate(rad(((i * 53) % 7 - 3) * 1.6));
      ctx.beginPath(); rr(ctx, -200, -130, 400, 260, 8); fs(ctx, i === L.length - 1 ? '#f6d488' : '#fff', 5); otext(ctx, L[i], 0, -80, 30, '#2b2b2b', { weight: 800, outline: 0 });
      for (let j = 0; j < 4; j++) line(ctx, [-150, -30 + j * 34, 150 - (j % 2) * 60, -30 + j * 34], 5, '#c9ced6'); ctx.restore(); }
    ctx.restore(); };
  P.crowd = (ctx, s, t) => { // queue / crowd of people, simple silhouettes; origin floor centre; s.n, s.w, s.rows
    const n = s.n || 12, w = s.w || 1400, rows = s.rows || 2, r = rng(s.seed || 7), cols = ['#e8433b', '#4fa3e0', '#58b368', '#a77bd8', '#ffd23f', '#ff7a6b', '#3d4a73', '#8b5a2b'];
    const skins = ['#f6cfa8', '#e0ad84', '#c58a5e', '#8d5a3b'], hair = ['#1d140e', '#6b3e26', '#d9a441', '#3b2a20', '#9a9a9a'];
    for (let ro = rows - 1; ro >= 0; ro--) for (let i = 0; i < Math.ceil(n / rows); i++) {
      const x = -w / 2 + (i + .5 + (ro % 2) * .5) * w / Math.ceil(n / rows) + (r() - .5) * 40, y = -ro * 70, h = 330 + r() * 80, bob = Math.sin(t * 5 + i + ro) * 4;
      ctx.save(); ctx.translate(x, y + bob); ctx.beginPath(); rr(ctx, -70, -h, 140, h, [50, 50, 10, 10]); fs(ctx, cols[Math.floor(r() * cols.length)]);
      circ(ctx, 0, -h - 60, 62, skins[Math.floor(r() * skins.length)]); ctx.beginPath(); ctx.arc(0, -h - 70, 62, Math.PI * 1.05, Math.PI * 1.95); ctx.lineTo(0, -h - 90); ctx.closePath(); fs(ctx, hair[Math.floor(r() * hair.length)], 0);
      ctx.beginPath(); ctx.arc(0, -h - 60, 62, 0, Math.PI * 2); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
      if (s.phones && r() < .5) { ctx.beginPath(); rr(ctx, 20, -h - 120, 44, 76, 8); fs(ctx, '#2b2b30', 4); }
      circ(ctx, -20, -h - 56, 6, INK, 0); circ(ctx, 20, -h - 56, 6, INK, 0); ctx.restore(); }
  };
  P.metroTrain = (ctx, s, t) => { // side view, origin bottom centre (2200 wide)
    const c = s.color || '#e9ecef'; ctx.beginPath(); rr(ctx, -1100, -560, 2200, 520, 60); fs(ctx, c); ctx.fillStyle = s.stripe || '#2a4fa8'; ctx.fillRect(-1096, -230, 2192, 60);
    for (let i = 0; i < 4; i++) { const x = -900 + i * 600; ctx.beginPath(); rr(ctx, x - 90, -500, 180, 400, 10); fs(ctx, '#9aa3ad', 5); line(ctx, [x, -500, x, -100], 4);
      ctx.beginPath(); rr(ctx, x + 130, -480, 300, 170, 14); fs(ctx, s.full ? '#d9a07a' : '#bfe6fb', 4);
      if (s.full) { ctx.save(); ctx.beginPath(); rr(ctx, x + 130, -480, 300, 170, 14); ctx.clip(); for (let j = 0; j < 5; j++) circ(ctx, x + 150 + j * 62, -380 + (j % 2) * 20, 44, ['#f6cfa8', '#c58a5e', '#e0ad84'][j % 3], 4); ctx.restore(); } }
    for (const x of [-800, -500, 500, 800]) circ(ctx, x, -30, 46, '#2b2b30', 4);
    otext(ctx, s.line || 'M', -1020, -470, 46, '#fff', { weight: 900, outline: 6, ocol: '#2a4fa8' }); };
  P.cityWindow = (ctx, s) => { ctx.beginPath(); rr(ctx, -150, -190, 300, 380, 8); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, -130, -170, 260, 340, 4); fs(ctx, '#b0573a', 4);
    ctx.strokeStyle = '#8f432c'; ctx.lineWidth = 4; for (let y = -150, r = 0; y < 170; y += 40, r++) { ctx.beginPath(); ctx.moveTo(-130, y); ctx.lineTo(130, y); ctx.stroke(); for (let x = -130 + (r % 2) * 40; x < 130; x += 80) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 40); ctx.stroke(); } }
    line(ctx, [0, -170, 0, 170], 10, '#fff'); line(ctx, [-130, 0, 130, 0], 10, '#fff'); };

  // ---------- "Marseille" props ----------
  P.palm = (ctx, s, t) => { const k = s.k || 1; ctx.save(); ctx.scale(k, k);
    ctx.beginPath(); ctx.moveTo(-30, 0); ctx.quadraticCurveTo(-10, -400, 40, -760); ctx.lineTo(80, -760); ctx.quadraticCurveTo(30, -400, 30, 0); ctx.closePath(); fs(ctx, '#a8774a');
    for (let y = -100; y > -720; y -= 70) line(ctx, [-20 + (y / -760) * 40, y, 24 + (y / -760) * 50, y - 10], 4);
    const sw = Math.sin(t * 1.5) * .05; ctx.save(); ctx.translate(60, -770);
    for (const a of [-2.6, -2.0, -1.4, -.9, -.3, .3]) { ctx.save(); ctx.rotate(a + sw); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(160, -70, 320, 40); ctx.quadraticCurveTo(160, 10, 0, 0); fs(ctx, '#3e9c4c', 5); ctx.restore(); }
    circ(ctx, 0, 10, 22, '#8b5a2b', 4); circ(ctx, 30, 20, 20, '#8b5a2b', 4); ctx.restore(); ctx.restore(); };
  P.boat = (ctx, s, t) => { const k = s.k || 1, bob = Math.sin(t * 2 + (s.ph || 0)) * 8; ctx.save(); ctx.scale(k, k); ctx.translate(0, bob);
    poly(ctx, [-200, -80, 200, -80, 150, 0, -160, 0], s.color || '#fff', 5); ctx.fillStyle = s.stripe || '#2a4fa8'; ctx.fillRect(-185, -60, 360, 16);
    line(ctx, [0, -80, 0, -420], 8); poly(ctx, [8, -400, 8, -110, 170, -110], s.sail || '#fff', 5); ctx.restore(); };
  P.fan = (ctx, s, t) => { // standing fan, origin bottom
    line(ctx, [0, 0, 0, -420], 14, '#c9ced6'); ell(ctx, 0, 0, 110, 24, '#c9ced6', 5);
    ctx.save(); ctx.translate(0, -520); circ(ctx, 0, 0, 120, 'rgba(255,255,255,.6)', 6); ctx.rotate(t * (s.speed || 14));
    for (let i = 0; i < 3; i++) { ctx.rotate(Math.PI * 2 / 3); ell(ctx, 0, -60, 34, 56, '#4fa3e0', 4); } circ(ctx, 0, 0, 22, '#55555c', 4); ctx.restore();
    ctx.beginPath(); ctx.arc(0, -520, 120, 0, Math.PI * 2); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
    for (let a = 0; a < Math.PI * 2; a += Math.PI / 8) line(ctx, [0, -520, Math.cos(a) * 120, -520 + Math.sin(a) * 120], 2, '#9aa3ad'); };
  P.thermo = (ctx, s) => { // big thermometer, origin bottom; s.v 0..1, s.text
    const H = 700, v = s.v !== undefined ? s.v : .9; ctx.beginPath(); rr(ctx, -50, -H, 100, H, 50); fs(ctx, '#fff'); circ(ctx, 0, 0, 90, '#e8433b');
    ctx.beginPath(); rr(ctx, -26, -H * v, 52, H * v, 26); fs(ctx, '#e8433b', 0); for (let y = -120; y > -H + 40; y -= 80) line(ctx, [50, y, 90, y], 5);
    if (s.text) otext(ctx, s.text, 230, -H * v, 110, '#e8433b', { weight: 900, outline: 12, ocol: '#fff' }); };
  P.scooter = (ctx, s, t) => { // origin bottom centre, faces right
    const k = s.k || 1; ctx.save(); ctx.scale(s.flip ? -k : k, k);
    circ(ctx, -170, -60, 60, '#2b2b30'); circ(ctx, 170, -60, 60, '#2b2b30'); circ(ctx, -170, -60, 22, '#c9ced6', 4); circ(ctx, 170, -60, 22, '#c9ced6', 4);
    ctx.beginPath(); ctx.moveTo(-240, -110); ctx.quadraticCurveTo(-240, -240, -80, -230); ctx.lineTo(60, -150); ctx.lineTo(110, -150); ctx.lineTo(150, -330); ctx.lineTo(190, -330); ctx.lineTo(170, -110); ctx.closePath(); fs(ctx, s.color || '#e8433b');
    line(ctx, [150, -330, 110, -380], 10); line(ctx, [90, -380, 140, -380], 12); ctx.beginPath(); rr(ctx, -200, -270, 200, 40, 16); fs(ctx, '#2b2b30');
    if (s.rider !== false) { ctx.beginPath(); rr(ctx, -110, -560, 120, 310, 40); fs(ctx, s.jacket || '#2a4fa8'); line(ctx, [0, -480, 110, -380], 22, s.jacket || '#2a4fa8'); circ(ctx, -50, -630, 78, s.helmet || '#ffd23f'); ctx.beginPath(); rr(ctx, -30, -660, 100, 50, 14); fs(ctx, '#2b3340', 4); }
    if (s.lines) { for (let i = 0; i < 4; i++) line(ctx, [-300 - i * 30, -150 - i * 70, -460 - i * 30, -150 - i * 70], 8, 'rgba(255,255,255,.8)'); }
    ctx.restore(); };
  P.bus = (ctx, s) => { const k = s.k || 1; ctx.save(); ctx.scale(k, k); const c = s.color || '#2fb59a';
    ctx.beginPath(); rr(ctx, -700, -620, 1400, 560, 50); fs(ctx, c); for (let i = 0; i < 5; i++) { ctx.beginPath(); rr(ctx, -640 + i * 260, -560, 220, 200, 16); fs(ctx, '#bfe6fb', 4); }
    ctx.beginPath(); rr(ctx, 520, -330, 140, 260, 10); fs(ctx, '#9aa3ad', 4); ctx.beginPath(); rr(ctx, -660, -660, 360, 60, 12); fs(ctx, '#1d2433'); otext(ctx, s.line || '83', -480, -630, 40, '#ffb02e', { weight: 800, outline: 0 });
    circ(ctx, -450, -50, 70, '#2b2b30'); circ(ctx, 450, -50, 70, '#2b2b30'); circ(ctx, -450, -50, 26, '#c9ced6', 4); circ(ctx, 450, -50, 26, '#c9ced6', 4); ctx.restore(); };
  P.parasol = (ctx, s) => { const k = s.k || 1, c = s.color || '#e8433b'; ctx.save(); ctx.scale(k, k); line(ctx, [0, 0, 0, -560], 10, '#c9ced6');
    ctx.beginPath(); ctx.moveTo(-300, -500); ctx.quadraticCurveTo(0, -760, 300, -500); ctx.closePath(); fs(ctx, c);
    for (const x of [-150, 0, 150]) { ctx.beginPath(); ctx.moveTo(0, -630); ctx.quadraticCurveTo(x * .6, -560, x, -500); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke(); }
    ctx.restore(); };
  P.towel = (ctx, s) => { const w = s.w || 420, h = s.h || 160, c = s.color || '#4fa3e0'; ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 12); fs(ctx, c);
    ctx.fillStyle = s.stripe || '#fff'; for (let x = -w / 2 + 40; x < w / 2; x += 80) ctx.fillRect(x, -h / 2 + 6, 30, h - 12); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 12); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore(); };
  P.beachBall = (ctx, s, t) => { ctx.save(); ctx.rotate(t * (s.spin || 2)); const R = s.r || 80; const cols = ['#e8433b', '#fff', '#4fa3e0', '#fff', '#ffd23f', '#fff'];
    for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, i * Math.PI / 3, (i + 1) * Math.PI / 3); ctx.closePath(); ctx.fillStyle = cols[i]; ctx.fill(); }
    ctx.beginPath(); ctx.arc(0, 0, R, 0, Math.PI * 2); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore(); };
  P.beachBag = (ctx, s) => { ctx.beginPath(); ctx.arc(0, 30, 50, Math.PI, 0); ctx.lineWidth = 10; ctx.strokeStyle = INK; ctx.stroke(); poly(ctx, [-120, 30, 120, 30, 100, 230, -100, 230], s.color || '#ff7a6b', 5);
    ctx.fillStyle = '#fff'; ctx.fillRect(-110, 90, 220, 26); ctx.beginPath(); rr(ctx, -110, 90, 220, 26, 0); ctx.lineWidth = 3; ctx.stroke(); };
  P.shades = (ctx, s) => { ctx.save(); ctx.rotate(rad(s.rot || 0)); ell(ctx, -80, 0, 70, 48, '#2b2b30', 5); ell(ctx, 80, 0, 70, 48, '#2b2b30', 5); line(ctx, [-12, -10, 12, -10], 8); ell(ctx, -100, -16, 16, 8, 'rgba(255,255,255,.5)', 0); ctx.restore(); };
  P.carOpen = (ctx, s) => { // convertible seen from the side, origin bottom centre, faces right (hero sits inside)
    const k = s.k || 1, c = s.color || '#ffd23f'; ctx.save(); ctx.scale(s.flip ? -k : k, k);
    ctx.beginPath(); rr(ctx, -330, -200, 660, 150, 50); fs(ctx, c); line(ctx, [160, -200, 230, -320], 8, '#9aa3ad'); ell(ctx, 300, -150, 18, 14, '#fff6b0', 4);
    for (const x of [-200, 200]) { circ(ctx, x, -50, 62, '#2b2b30'); circ(ctx, x, -50, 24, '#c9ced6', 4); } ctx.restore(); };

  P.carSide = (ctx, s) => { // side-view car with a seated driver between layers; origin = ground under the car centre, faces right
    // layer 'back' (behind the driver) or 'front' (body, door, pillars); driver sits at x≈0
    const c = s.color || '#ffd23f', k = s.k || 1; ctx.save(); ctx.scale(s.flip ? -k : k, k);
    if (s.layer === 'back') {
      ctx.beginPath(); rr(ctx, -470, -890, 640, 610, 30); fs(ctx, shade(c, -.35), 0);
      ctx.beginPath(); rr(ctx, -250, -760, 150, 580, 40); fs(ctx, '#3d4a73', 5);
      ctx.restore(); return; }
    const W = '#bfe6fb';
    // pillars + roof
    ctx.lineJoin = 'round';
    ctx.beginPath(); ctx.moveTo(-520, -330); ctx.lineTo(-430, -880); ctx.lineTo(120, -880); ctx.lineTo(330, -330); ctx.closePath(); ctx.lineWidth = 34; ctx.strokeStyle = c; ctx.stroke(); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
    ctx.globalAlpha = .18; ctx.beginPath(); ctx.moveTo(-500, -340); ctx.lineTo(-420, -865); ctx.lineTo(110, -865); ctx.lineTo(310, -340); ctx.closePath(); ctx.fillStyle = W; ctx.fill(); ctx.globalAlpha = 1;
    line(ctx, [-300, -880, -300, -330], 24, c); line(ctx, [-300, -880, -300, -330], 5);
    // body
    ctx.beginPath(); ctx.moveTo(-620, -20); ctx.lineTo(-620, -300); ctx.quadraticCurveTo(-610, -350, -540, -350); ctx.lineTo(340, -350); ctx.quadraticCurveTo(420, -350, 470, -300); ctx.lineTo(600, -290);
    ctx.quadraticCurveTo(660, -280, 660, -220); ctx.lineTo(660, -20); ctx.closePath(); fs(ctx, c, 6);
    line(ctx, [-300, -340, -300, -40], 5); line(ctx, [300, -340, 300, -40], 5); ctx.beginPath(); rr(ctx, 180, -270, 70, 20, 8); fs(ctx, '#55555c', 3);
    ell(ctx, 640, -230, 20, 16, '#fff6b0', 4); ctx.beginPath(); rr(ctx, -640, -260, 30, 50, 6); fs(ctx, '#e8433b', 3);
    for (const x of [-400, 430]) { circ(ctx, x, -40, 82, '#2b2b30'); circ(ctx, x, -40, 32, '#c9ced6', 5); }
    ctx.restore(); };

  // ---------- "Lyon" props ----------
  P.bike = (ctx, s) => { // bicycle side view, origin ground centre, faces right; rider sits at x≈-40
    const k = s.k || 1, c = s.color || '#e8433b'; ctx.save(); ctx.scale(s.flip ? -k : k, k);
    for (const x of [-260, 260]) { circ(ctx, x, -150, 150, 'rgba(0,0,0,0)', 0); ctx.beginPath(); ctx.arc(x, -150, 150, 0, Math.PI * 2); ctx.lineWidth = 16; ctx.strokeStyle = '#2b2b30'; ctx.stroke(); ctx.lineWidth = 3; for (let a = 0; a < 6; a++) { ctx.beginPath(); ctx.moveTo(x, -150); ctx.lineTo(x + Math.cos(a) * 140, -150 + Math.sin(a) * 140); ctx.strokeStyle = '#9aa3ad'; ctx.stroke(); } circ(ctx, x, -150, 14, '#55555c', 3); }
    ctx.lineJoin = 'round'; const fr = [[-260, -150], [-40, -170], [180, -360], [-90, -380], [-40, -170]]; ctx.beginPath(); ctx.moveTo(-260, -150); ctx.lineTo(-90, -380); ctx.lineTo(180, -360); ctx.lineTo(-40, -170); ctx.closePath(); ctx.lineWidth = 22; ctx.strokeStyle = c; ctx.stroke(); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke();
    line(ctx, [180, -360, 260, -150], 18, c); line(ctx, [180, -360, 200, -450], 14, '#55555c'); line(ctx, [170, -450, 250, -460], 14, '#2b2b30');
    line(ctx, [-90, -380, -100, -430], 12, '#55555c'); ctx.beginPath(); rr(ctx, -170, -460, 150, 34, 16); fs(ctx, '#2b2b30', 4); circ(ctx, -40, -170, 30, '#9aa3ad', 4);
    ctx.restore(); };
  P.tinyRoom = (ctx, s) => { // top-down-ish tiny bedroom: two walls squeeze a bed
    const w = s.w || 640; ctx.fillStyle = '#e9dcc4'; ctx.fillRect(-w / 2, -560, w, 760); ctx.beginPath(); rr(ctx, -w / 2 - 80, -640, 80, 920, 6); fs(ctx, '#c9b28a'); ctx.beginPath(); rr(ctx, w / 2, -640, 80, 920, 6); fs(ctx, '#c9b28a');
    ctx.beginPath(); rr(ctx, -w / 2 + 6, -420, w - 12, 560, 26); fs(ctx, '#4fa3e0'); ctx.beginPath(); rr(ctx, -w / 2 + 40, -400, w - 80, 120, 30); fs(ctx, '#fff'); ctx.beginPath(); rr(ctx, -w / 2 + 6, -230, w - 12, 370, [0, 0, 26, 26]); fs(ctx, '#ffd23f');
    for (const x of [-w / 2 - 10, w / 2 + 10]) { ctx.save(); ctx.translate(x, -100); ctx.rotate(x < 0 ? .3 : -.3); line(ctx, [0, -30, 0, 30], 6, '#e8433b'); ctx.restore(); } };
  P.waterBottle = (ctx, s) => { // plastic water bottle, origin bottom centre; s.rot
    ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -55, -300, 110, 300, 30); fs(ctx, 'rgba(170,220,250,.9)');
    ctx.fillStyle = 'rgba(80,170,230,.55)'; ctx.fillRect(-50, -170, 100, 165); ctx.beginPath(); rr(ctx, -56, -210, 112, 70, 6); fs(ctx, s.label || '#2a4fa8', 4);
    ctx.beginPath(); rr(ctx, -26, -350, 52, 60, 8); fs(ctx, '#4fa3e0', 4); for (let i = 0; i < 3; i++) circ(ctx, -20 + i * 22, -260 - i * 12, 6, 'rgba(255,255,255,.8)', 0);
    if (s.drops) for (let i = 0; i < 4; i++) { const x = -80 + i * 55; ell(ctx, x, -20 + (i % 2) * 40, 9, 14, '#bfe6fb', 3); } ctx.restore(); };
  P.drink = (ctx, s) => { // glass on a terrace, origin bottom; s.color
    ctx.beginPath(); ctx.moveTo(-60, -240); ctx.lineTo(60, -240); ctx.lineTo(44, 0); ctx.lineTo(-44, 0); ctx.closePath(); fs(ctx, 'rgba(230,245,255,.85)');
    ctx.beginPath(); ctx.moveTo(-54, -180); ctx.lineTo(54, -180); ctx.lineTo(44, -4); ctx.lineTo(-44, -4); ctx.closePath(); fs(ctx, s.color || '#ff9a3c', 0);
    circ(ctx, 50, -230, 30, '#ffd23f', 4); line(ctx, [10, -320, 30, -180], 8, '#e8433b'); };
  P.trainBoard = (ctx, s, t) => { // departures board, origin centre; s.rows [[time, dest, status]], s.hi row index highlighted, s.blink
    const rows = s.rows || [['07:42', 'PARIS', 'À L\'HEURE']]; const w = 1000, h = 150 + rows.length * 120; ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 20); fs(ctx, '#1d2433', 6);
    otext(ctx, s.title || 'DÉPARTS', 0, -h / 2 + 70, 52, '#ffb02e', { weight: 900, outline: 0 });
    rows.forEach(([tm, dest, st], i) => { const y = -h / 2 + 170 + i * 120; const hi = i === (s.hi || 0); if (hi) { ctx.fillStyle = 'rgba(255,255,255,.08)'; ctx.fillRect(-w / 2 + 20, y - 50, w - 40, 100); }
      otext(ctx, tm, -w / 2 + 110, y, 44, '#ffd23f', { weight: 800, outline: 0 }); otext(ctx, dest, -60, y, 44, '#fff', { weight: 800, outline: 0 });
      const red = /RETARD|SUPPR|\+/.test(st); const on = !hi || !s.blink || Math.floor(t * 1.6) % 3 !== 2;
      if (on) otext(ctx, st, w / 2 - 170, y, st.length > 8 ? 36 : 44, red ? '#ff5a4a' : '#58d36a', { weight: 900, outline: 0 }); }); };
  P.planet = (ctx, s, t) => { // ringed planet, origin centre
    const R = s.r || 260; ctx.save(); ctx.rotate(-.35); ctx.beginPath(); ctx.ellipse(0, 0, R * 1.7, R * .42, 0, Math.PI, Math.PI * 2); ctx.lineWidth = 34; ctx.strokeStyle = '#ffd23f'; ctx.stroke(); ctx.restore();
    circ(ctx, 0, 0, R, s.color || '#a46be0', 7); ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R - 4, 0, 7); ctx.clip(); ctx.fillStyle = 'rgba(255,255,255,.18)'; for (const y of [-120, 0, 110]) ctx.fillRect(-R, y, R * 2, 40); ctx.restore();
    circ(ctx, -80, -70, 40, 'rgba(0,0,0,.15)', 0); circ(ctx, 90, 60, 28, 'rgba(0,0,0,.15)', 0);
    ctx.save(); ctx.rotate(-.35); ctx.beginPath(); ctx.ellipse(0, 0, R * 1.7, R * .42, 0, 0, Math.PI); ctx.lineWidth = 34; ctx.strokeStyle = '#ffd23f'; ctx.stroke(); ctx.restore(); };
  P.shopBag = (ctx, s) => { // grocery bag, origin = handle top centre
    ctx.beginPath(); ctx.arc(0, 40, 50, Math.PI, 0); ctx.lineWidth = 10; ctx.strokeStyle = INK; ctx.stroke();
    line(ctx, [-30, 60, -50, -10], 10, '#e9c46a'); circ(ctx, 50, 20, 40, '#e8433b'); line(ctx, [10, 50, 30, -60], 18, '#58b368');
    poly(ctx, [-110, 40, 110, 40, 95, 300, -95, 300], s.color || '#c9a26b', 5); otext(ctx, s.text || '', 0, 170, 40, '#fff', { weight: 900, outline: 0 }); };
  P.bedSide = (ctx, s) => { // side-view single bed, origin bottom centre, 700 wide
    ctx.beginPath(); rr(ctx, -360, -260, 40, 260, 8); fs(ctx, '#a8774a'); ctx.beginPath(); rr(ctx, 320, -180, 40, 180, 8); fs(ctx, '#a8774a');
    ctx.beginPath(); rr(ctx, -330, -190, 660, 110, 14); fs(ctx, '#f3f1ec'); ctx.beginPath(); rr(ctx, -310, -250, 170, 70, 30); fs(ctx, '#fff');
    ctx.beginPath(); rr(ctx, -150, -215, 480, 140, [30, 10, 10, 30]); fs(ctx, s.color || '#4fa3e0'); };
  P.fish = (ctx, s, t) => { // little fish, origin centre; s.color, s.flip
    ctx.save(); ctx.scale(s.flip ? -1 : 1, 1); const w = Math.sin(t * 6 + (s.ph || 0)) * .2;
    ctx.save(); ctx.translate(-90, 0); ctx.rotate(w); poly(ctx, [0, 0, -70, -50, -70, 50], s.color || '#ff9a3c', 5); ctx.restore();
    ell(ctx, 0, 0, 110, 66, s.color || '#ff9a3c', 5); circ(ctx, 50, -14, 14, '#fff', 4); circ(ctx, 54, -14, 6, INK, 0); ctx.beginPath(); ctx.arc(80, 14, 14, 0, Math.PI); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke();
    if (s.shades) { ctx.beginPath(); rr(ctx, 26, -34, 60, 34, 10); fs(ctx, '#2b2b30', 4); } ctx.restore(); };
  P.speaker = (ctx, s, t) => { // portable speaker blasting music, origin bottom centre
    const p = 1 + Math.sin(t * 14) * .06; ctx.beginPath(); rr(ctx, -120, -170, 240, 170, 30); fs(ctx, s.color || '#e8433b');
    circ(ctx, -55, -85, 46 * p, '#2b2b30'); circ(ctx, 55, -85, 46 * p, '#2b2b30'); circ(ctx, -55, -85, 16, '#55555c', 0); circ(ctx, 55, -85, 16, '#55555c', 0);
    for (let i = 0; i < 3; i++) { const ph = (t * 1.2 + i / 3) % 1; ctx.globalAlpha = 1 - ph; otext(ctx, i % 2 ? '♫' : '♪', -100 + i * 100, -230 - ph * 260, 80, '#2b2b30', { weight: 900, outline: 0 }); } ctx.globalAlpha = 1; };
  P.tram = (ctx, s) => { // modern tramway, side view, origin bottom centre (~2400 wide); s.full shows packed passengers
    const W = 2400, c = s.color || '#f3f1ec'; ctx.beginPath(); rr(ctx, -W / 2, -760, W, 700, 80); fs(ctx, c, 6); ctx.fillStyle = s.stripe || '#2fb59a'; ctx.fillRect(-W / 2 + 10, -200, W - 20, 60);
    for (let i = 0; i < 7; i++) { const x = -W / 2 + 80 + i * 330; ctx.beginPath(); rr(ctx, x, -660, 260, 330, 20); fs(ctx, '#bfe6fb', 5);
      if (s.full) { const r = rng(i + 4); for (let j = 0; j < 3; j++) { const hx = x + 50 + j * 80, hy = -470 + r() * 30; circ(ctx, hx, hy, 42, ['#f2c9a0', '#c98e62', '#8d5a3b', '#f6d5b5'][(i + j) % 4], 4); ctx.beginPath(); ctx.arc(hx, hy - 6, 44, Math.PI, 0); fs(ctx, ['#3b2a20', '#1d140e', '#e0b25a', '#6b3e26'][(i * 2 + j) % 4], 4); } } }
    ctx.beginPath(); rr(ctx, -W / 2 + 40, -300, 200, 30, 8); fs(ctx, '#2b2b30', 0); otext(ctx, s.line || 'LIGNE 1', -W / 2 + 280, -720, 40, '#2fb59a', { weight: 900, outline: 0 });
    for (const x of [-900, -300, 300, 900]) { circ(ctx, x, -50, 50, '#2b2b30'); circ(ctx, x, -50, 18, '#c9ced6', 4); } line(ctx, [-W / 2 + 200, -760, -W / 2 + 200, -900], 8); line(ctx, [-W / 2 + 120, -900, -W / 2 + 280, -900], 8); };
  P.roadworks = (ctx, s) => { // red/white barrier + cones + sign, origin bottom centre; s.text
    for (const x of [-360, 360]) { line(ctx, [x, 0, x, -260], 14, '#55555c'); }
    ctx.save(); ctx.beginPath(); rr(ctx, -420, -300, 840, 90, 8); ctx.clip(); ctx.fillStyle = '#fff'; ctx.fillRect(-420, -300, 840, 90); ctx.fillStyle = '#e8433b'; for (let x = -460; x < 440; x += 120) { ctx.beginPath(); ctx.moveTo(x, -210); ctx.lineTo(x + 60, -300); ctx.lineTo(x + 120, -300); ctx.lineTo(x + 60, -210); ctx.fill(); } ctx.restore(); ctx.beginPath(); rr(ctx, -420, -300, 840, 90, 8); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
    for (const x of [-560, 560]) { poly(ctx, [x - 70, 0, x + 70, 0, x + 20, -220, x - 20, -220], '#ff7a2a', 5); ctx.fillStyle = '#fff'; ctx.fillRect(x - 42, -120, 84, 30); }
    if (s.text) { ctx.beginPath(); rr(ctx, -300, -620, 600, 230, 14); fs(ctx, '#ffd23f', 6); line(ctx, [0, -390, 0, -300], 14, '#55555c'); otext(ctx, s.text, 0, -505, s.ts || 70, '#2b2b2b', { weight: 900, outline: 0 }); } };
  P.umbrella = (ctx, s) => { // umbrella, origin = handle (held), canopy above
    ctx.save(); ctx.translate(0, -(s.lift !== undefined ? s.lift : 200)); line(ctx, [0, 200, 0, -330], 10, '#2b2b30'); ctx.beginPath(); ctx.arc(14, 200, 14, 0, Math.PI); ctx.lineWidth = 10; ctx.strokeStyle = '#2b2b30'; ctx.stroke();
    const iv = s.inv || 0, ey = -330 - 250 * iv, cy = -560 + 420 * iv, sy = -370 + 40 * iv, ex = 260 + 40 * iv;
    ctx.beginPath(); ctx.moveTo(-ex, ey); ctx.quadraticCurveTo(0, cy, ex, ey); for (let i = 0; i < 5; i++) { const x = ex - i * 2 * ex / 5; ctx.quadraticCurveTo(x - ex / 5, ey - 40 + 80 * iv, x - 2 * ex / 5, ey); } ctx.closePath(); fs(ctx, s.color || '#e8433b');
    if (iv > .5) for (const x of [-ex, -ex / 2, ex / 2, ex]) line(ctx, [0, -330, x * .9, ey + 10], 4, '#2b2b30');
    ctx.restore(); };
  P.bill = (ctx, s) => { // restaurant bill, origin centre
    ctx.save(); ctx.rotate(rad(s.rot || 0)); const items = s.items || [['PLAT', '24 €'], ['DESSERT', '11 €'], ['BOISSON', '7 €']];
    ctx.beginPath(); ctx.moveTo(-230, -360); ctx.lineTo(230, -360); ctx.lineTo(230, 330); for (let x = 230; x > -230; x -= 46) { ctx.lineTo(x - 23, 360); ctx.lineTo(x - 46, 330); } ctx.closePath(); fs(ctx, '#fff', 6);
    otext(ctx, s.title || 'ADDITION', 0, -300, 48, '#2b2b2b', { weight: 900, outline: 0 }); line(ctx, [-190, -250, 190, -250], 4, '#c9ced6');
    const n = s.n !== undefined ? s.n : items.length; items.slice(0, n).forEach(([a, b], i) => { ctx.textAlign = 'left'; otext(ctx, a, -110, -180 + i * 80, 36, '#2b2b2b', { weight: 700, outline: 0 }); otext(ctx, b, 130, -180 + i * 80, 36, '#2b2b2b', { weight: 800, outline: 0 }); });
    if (s.total && (s.showTotal === undefined || s.showTotal > .5)) { const ty = Math.max(90, -180 + items.length * 80 - 20); line(ctx, [-190, ty, 190, ty], 5, '#2b2b2b'); otext(ctx, s.totalLabel || 'TOTAL', -80, ty + 70, 46, '#2b2b2b', { weight: 900, outline: 0 }); otext(ctx, s.total, 100, ty + 70, 60, '#e8433b', { weight: 900, outline: 0 }); }
    ctx.restore(); };
  P.quenelle = (ctx, s) => { // plate with quenelles in sauce, origin centre
    ell(ctx, 0, 0, 330, 120, '#fff', 6); ell(ctx, 0, 0, 250, 86, '#f1ede4', 3); ell(ctx, 0, 6, 220, 70, '#e08a4a', 0);
    for (const [x, r] of [[-90, -.2], [90, .15]]) { ctx.save(); ctx.translate(x, -14); ctx.rotate(r); ell(ctx, 0, 0, 90, 40, '#f4d9a8', 5); ell(ctx, -20, -12, 30, 10, 'rgba(255,255,255,.6)', 0); ctx.restore(); }
    for (const [x, y] of [[-20, 30], [30, -40], [150, 20]]) circ(ctx, x, y, 8, '#58b368', 3); };
  P.rainWindow = (ctx, s, t) => { // window with grey sky and rain, origin centre
    const w = s.w || 520, h = s.h || 640; ctx.beginPath(); rr(ctx, -w / 2 - 26, -h / 2 - 26, w + 52, h + 52, 12); fs(ctx, '#fff');
    ctx.save(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 6); ctx.clip(); ctx.fillStyle = '#8e99a8'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ell(ctx, -100, -h / 2 + 80, 180, 60, '#6f7a89', 0); ell(ctx, 140, -h / 2 + 120, 160, 50, '#6f7a89', 0);
    const r = rng(5); ctx.strokeStyle = 'rgba(220,235,255,.85)'; ctx.lineWidth = 5; for (let i = 0; i < 40; i++) { const x = -w / 2 + r() * w, sp = 600 + r() * 300, y = ((r() * h + t * sp) % (h + 60)) - h / 2 - 30; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 8, y + 40); ctx.stroke(); }
    for (let i = 0; i < 9; i++) ell(ctx, -w / 2 + r() * w, -h / 2 + r() * h, 9, 13, 'rgba(255,255,255,.55)', 0);
    ctx.restore(); line(ctx, [0, -h / 2, 0, h / 2], 18, '#fff'); line(ctx, [-w / 2, 0, w / 2, 0], 18, '#fff'); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 6); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke(); };
  P.beachPhone = (ctx, s, t) => { // phone showing a sunny beach photo, origin centre
    const w = 560, h = 1000; ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, 50); fs(ctx, '#2b2b30');
    ctx.save(); ctx.beginPath(); rr(ctx, -w / 2 + 20, -h / 2 + 20, w - 40, h - 40, 36); ctx.clip();
    ctx.fillStyle = '#8fd3f5'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.save(); ctx.translate(140, -300); PROPS.sun(ctx, { r: 70, face: false }, t); ctx.restore();
    ctx.fillStyle = '#2fa7d8'; ctx.fillRect(-w / 2, -60, w, 200); ctx.fillStyle = '#f3d9a0'; ctx.fillRect(-w / 2, 140, w, 400);
    ctx.save(); ctx.translate(-120, 330); PROPS.parasol(ctx, { k: .5, color: '#e8433b' }); ctx.restore(); ctx.save(); ctx.translate(140, 330); PROPS.towel(ctx, { w: 200, h: 70, color: '#ffd23f' }); ctx.restore();
    ctx.restore(); ctx.beginPath(); rr(ctx, -60, -h / 2 + 32, 120, 18, 9); fs(ctx, '#2b2b30', 0);
    if (s.caption) { ctx.beginPath(); rr(ctx, -w / 2 + 40, h / 2 - 170, w - 80, 110, 30); fs(ctx, '#fff', 4); otext(ctx, s.caption, 0, h / 2 - 115, 36, '#2b2b2b', { weight: 800, outline: 0 }); } };


  P.gates = (ctx, s, t) => { // row of metro turnstiles, origin bottom centre (~1500 wide); s.n, s.open (index of open gate)
    const n = s.n || 4, gap = 380, x0 = -(n - 1) * gap / 2;
    for (let i = 0; i < n; i++) { const x = x0 + i * gap; ctx.beginPath(); rr(ctx, x - 70, -380, 140, 380, 18); fs(ctx, '#c9ced6', 6); ctx.beginPath(); rr(ctx, x - 70, -380, 140, 50, [18, 18, 0, 0]); fs(ctx, '#55555c', 6);
      circ(ctx, x, -300, 16, s.open === i ? '#58b368' : '#e8433b', 4);
      const o = s.open === i ? (s.swing || 0) : 0; ctx.save(); ctx.translate(x + 70, -220); ctx.rotate(-o * Math.PI / 2); ctx.beginPath(); rr(ctx, 0, -60, 130, 120, 14); fs(ctx, 'rgba(160,210,240,.8)', 5); ctx.restore(); }
  };
  P.toilet = (ctx, s) => { // toilet, side-ish front view, origin bottom centre
    ctx.beginPath(); rr(ctx, -110, -560, 220, 230, 24); fs(ctx, '#fff', 6); ctx.beginPath(); rr(ctx, -40, -540, 80, 26, 10); fs(ctx, '#c9ced6', 4);
    ctx.beginPath(); ctx.moveTo(-90, -330); ctx.lineTo(90, -330); ctx.quadraticCurveTo(80, -120, 50, 0); ctx.lineTo(-50, 0); ctx.quadraticCurveTo(-80, -120, -90, -330); ctx.closePath(); fs(ctx, '#fff', 6);
    ell(ctx, 0, -330, 170, 40, '#f3f1ec', 6); ell(ctx, 0, -330, 120, 24, '#bfe6fb', 4); };
  P.alarmClock = (ctx, s, t) => { // ringing alarm clock, origin centre; s.time, s.ring
    const r = s.ring === false ? 0 : 1, w = Math.sin(t * 60) * .12 * r; ctx.save(); ctx.rotate(w);
    for (const sx of [-1, 1]) { circ(ctx, sx * 120, -170, 60, '#ffd23f', 6); line(ctx, [sx * 80, 160, sx * 120, 230], 14); }
    circ(ctx, 0, 0, 200, '#e8433b', 7); circ(ctx, 0, 0, 160, '#fff', 6); line(ctx, [0, 0, 0, -110], 12); line(ctx, [0, 0, 80, 20], 10); circ(ctx, 0, 0, 14, INK, 0);
    if (s.time) otext(ctx, s.time, 0, 80, 44, '#2b2b2b', { weight: 900, outline: 0 });
    ctx.restore();
    if (r) for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) { const a = -.6 + k * .6; line(ctx, [sx * (250) * Math.cos(a), 250 * Math.sin(a), sx * 320 * Math.cos(a), 320 * Math.sin(a)], 10, '#2b2b30'); }
  };

  P.mapPins = (ctx, s, t) => { // map of towns with pins, origin centre; s.pins=[[x,y,label,color]], s.n (pins shown, animatable)
    ctx.beginPath(); rr(ctx, -420, -520, 840, 1040, 30); fs(ctx, '#e7f3d8', 7);
    ctx.save(); ctx.beginPath(); rr(ctx, -420, -520, 840, 1040, 30); ctx.clip();
    ctx.strokeStyle = '#8fd3f5'; ctx.lineWidth = 40; ctx.beginPath(); ctx.moveTo(-460, -200); ctx.bezierCurveTo(-100, -350, 0, 100, 460, -80); ctx.stroke();
    ctx.strokeStyle = '#fff'; ctx.lineWidth = 16; for (const [a, b, c, d] of [[-420, 300, 420, 120], [-200, -520, -60, 520], [180, -520, 260, 520]]) { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke(); }
    for (const [x, y, r] of [[-280, 380, 70], [300, 330, 90], [-300, -380, 80], [320, -400, 60]]) circ(ctx, x, y, r, '#b9e0a0', 0);
    ctx.restore(); ctx.beginPath(); rr(ctx, -420, -520, 840, 1040, 30); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.stroke();
    const pins = s.pins || [], n = s.n !== undefined ? s.n : pins.length;
    pins.forEach(([x, y, lab, c], i) => { const k = clamp(n - i, 0, 1); if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(-40, -50, -46, -80, -46, -100); ctx.arc(0, -100, 46, Math.PI, 0); ctx.bezierCurveTo(46, -80, 40, -50, 0, 0); fs(ctx, c || '#e8433b', 5); circ(ctx, 0, -100, 16, '#fff', 0);
      if (lab) { otext(ctx, lab, 0, 46, 34, '#2b2b2b', { weight: 900, outline: 6, ocol: '#fff' }); } ctx.restore(); });
  };
  P.idCard = (ctx, s) => { // identity card with a car as the photo, origin centre
    ctx.save(); ctx.rotate(rad(s.rot || 0)); ctx.beginPath(); rr(ctx, -380, -240, 760, 480, 30); fs(ctx, '#dfefff', 7); ctx.beginPath(); rr(ctx, -380, -240, 760, 90, [30, 30, 0, 0]); fs(ctx, '#2a4fa8', 7);
    otext(ctx, s.title || "CARTE D'IDENTITÉ", 0, -195, 44, '#fff', { weight: 900, outline: 0 });
    ctx.beginPath(); rr(ctx, -340, -110, 300, 310, 16); fs(ctx, '#fff', 5); ctx.save(); ctx.translate(-190, 120); ctx.scale(.42, .42); PROPS.car(ctx, { color: s.color || '#e8433b' }); ctx.restore();
    for (let i = 0; i < 4; i++) { ctx.beginPath(); rr(ctx, 20, -90 + i * 70, i % 2 ? 220 : 300, 26, 13); fs(ctx, '#a9c1dc', 0); }
    ctx.restore(); };
  P.cinemaFront = (ctx, s, t) => { // cinema facade with marquee, origin bottom centre (~1300 wide)
    ctx.beginPath(); rr(ctx, -650, -1300, 1300, 1300, 10); fs(ctx, '#7b3fa0', 7); ctx.beginPath(); rr(ctx, -560, -1220, 1120, 260, 20); fs(ctx, '#2b2b30', 6);
    for (let i = 0; i < 16; i++) { const x = -530 + i * 70; circ(ctx, x, -1190, 12, (Math.floor(t * 6) + i) % 2 ? '#ffd23f' : '#fff3b0', 0); circ(ctx, x, -990, 12, (Math.floor(t * 6) + i + 1) % 2 ? '#ffd23f' : '#fff3b0', 0); }
    otext(ctx, s.text || 'CINÉMA', 0, -1090, 120, '#ffd23f', { weight: 900, outline: 0 });
    ctx.beginPath(); rr(ctx, -260, -620, 520, 620, [20, 20, 0, 0]); fs(ctx, '#bfe6fb', 6); line(ctx, [0, -620, 0, 0], 6);
    for (const x of [-500, 500]) { ctx.beginPath(); rr(ctx, x - 110, -820, 220, 330, 10); fs(ctx, '#fff', 5); ctx.beginPath(); rr(ctx, x - 90, -800, 180, 290, 6); fs(ctx, x < 0 ? '#e8433b' : '#4fa3e0', 0); circ(ctx, x, -680, 50, '#ffd23f', 4); } };
  P.deskFlag = (ctx, s) => { // tiny desk flag, origin bottom centre
    ctx.beginPath(); rr(ctx, -40, -20, 80, 20, 6); fs(ctx, '#55555c', 4); line(ctx, [0, -20, 0, -200], 8, '#55555c');
    const c = s.colors || ['#2a4fa8', '#fff', '#e8433b']; c.forEach((col, i) => { ctx.fillStyle = col; ctx.fillRect(4 + i * 40, -200, 40, 90); }); ctx.beginPath(); ctx.rect(4, -200, 120, 90); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke(); };

  P.tvScreen = (ctx, s, t) => { // streaming-style TV: title, season, episode list; origin centre; s.title, s.season, s.ep (highlighted episode)
    ctx.beginPath(); rr(ctx, -470, -320, 940, 600, 26); fs(ctx, '#2b2b30', 7); ctx.beginPath(); rr(ctx, -440, -290, 880, 540, 12); fs(ctx, '#14141a', 0);
    line(ctx, [-120, 280, -160, 380], 14); line(ctx, [120, 280, 160, 380], 14); line(ctx, [-220, 380, 220, 380], 14);
    otext(ctx, s.title || 'TON TRAJET', 0, -220, 66, '#e8433b', { weight: 900, outline: 0 }); otext(ctx, s.season || 'SAISON 1', 0, -150, 40, '#fff', { weight: 800, outline: 0 });
    const n = 10, ep = s.ep !== undefined ? s.ep : 10; for (let i = 0; i < n; i++) { const x = -390 + (i % 5) * 160, y = -80 + Math.floor(i / 5) * 160; ctx.beginPath(); rr(ctx, x, y, 140, 120, 10); fs(ctx, i < ep ? '#e8433b' : '#3a3a44', 3);
      otext(ctx, 'ÉP. ' + (i + 1), x + 70, y + 62, 30, '#fff', { weight: 800, outline: 0 }); } };
  P.baguette = (ctx, s) => { // baguette, origin = grip centre
    ctx.save(); ctx.rotate(rad(s.rot !== undefined ? s.rot : -60)); ctx.beginPath(); rr(ctx, -40, -260, 80, 520, 40); fs(ctx, '#e0a85a', 6);
    for (let i = -1; i <= 1; i++) line(ctx, [-24, i * 150 - 40, 24, i * 150 + 20], 6, '#b87a35'); ctx.restore(); };

  P.photo = (ctx, s) => { // photo (cover-fit) in a w*h box, origin centre; s.src, s.fx/s.fy focus (0..1), s.zoom, s.r corner radius, s.border, s.label (small caption)
    const im = window.IMGS && IMGS[s.src]; const w = s.w || 1080, h = s.h || 1920;
    ctx.save(); ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, s.r || 0); ctx.clip();
    if (im) { const k = Math.max(w / im.width, h / im.height) * (s.zoom || 1), dw = im.width * k, dh = im.height * k;
      let x = -(s.fx !== undefined ? s.fx : .5) * dw, y = -(s.fy !== undefined ? s.fy : .5) * dh;
      x = clamp(x, w / 2 - dw, -w / 2); y = clamp(y, h / 2 - dh, -h / 2); ctx.drawImage(im, x, y, dw, dh); }
    else { ctx.fillStyle = '#333'; ctx.fillRect(-w / 2, -h / 2, w, h); }
    if (s.shade) { const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, 'rgba(0,0,0,.35)'); g.addColorStop(.35, 'rgba(0,0,0,0)'); g.addColorStop(.6, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h); }
    ctx.restore();
    if (s.border) { ctx.beginPath(); rr(ctx, -w / 2, -h / 2, w, h, s.r || 0); ctx.lineWidth = s.border; ctx.strokeStyle = s.bc || '#fff'; ctx.stroke(); }
    if (s.label) { ctx.save(); ctx.globalAlpha = .75; otext(ctx, s.label, w / 2 - 190, h / 2 - 120, 26, '#fff', { weight: 700, outline: 4 }); ctx.restore(); } };

  P.fries = (ctx, s) => { // barquette de frites, origin bottom centre
    const r = rng(7); for (let i = 0; i < 16; i++) { const x = -110 + r() * 220, h = 120 + r() * 90, a = (r() - .5) * .5; ctx.save(); ctx.translate(x, -140); ctx.rotate(a); ctx.beginPath(); rr(ctx, -13, -h, 26, h, 5); fs(ctx, '#ffd23f', 4); ctx.restore(); }
    poly(ctx, [-150, -170, 150, -170, 110, 0, -110, 0], '#fff', 6); ctx.save(); ctx.beginPath(); ctx.moveTo(-150, -170); ctx.lineTo(150, -170); ctx.lineTo(110, 0); ctx.lineTo(-110, 0); ctx.closePath(); ctx.clip();
    ctx.fillStyle = '#e8433b'; for (let x = -160; x < 160; x += 60) ctx.fillRect(x, -180, 30, 190); ctx.restore(); poly(ctx, [-150, -170, 150, -170, 110, 0, -110, 0], null, 6);
    if (s.mayo !== false) { ell(ctx, 40, -180, 50, 26, '#fff7d6', 4); } };
  P.carbonnade = (ctx, s, t) => { // assiette de carbonnade flamande + frites, origin centre
    ell(ctx, 0, 0, 340, 120, '#fff', 6); ell(ctx, 0, 0, 260, 88, '#f1ede4', 3); ell(ctx, -60, 6, 170, 62, '#6b3a1e', 0);
    for (const [x, y] of [[-140, -10], [-70, 20], [-10, -20], [-100, -40], [20, 20]]) { ctx.beginPath(); rr(ctx, x - 30, y - 22, 60, 44, 12); fs(ctx, '#8a4a26', 4); }
    for (let i = 0; i < 7; i++) { ctx.save(); ctx.translate(110 + (i % 3) * 30, -30 + i * 9); ctx.rotate(-.5 + i * .12); ctx.beginPath(); rr(ctx, -60, -10, 120, 20, 5); fs(ctx, '#ffd23f', 3); ctx.restore(); }
    ctx.globalAlpha = .55; for (const x of [-120, -40, 40]) { const o = Math.sin(t * 3 + x) * 12; ctx.beginPath(); ctx.moveTo(x, -80); ctx.quadraticCurveTo(x + 30 + o, -150, x, -210); ctx.quadraticCurveTo(x - 30 - o, -270, x, -330); ctx.lineWidth = 12; ctx.strokeStyle = '#fff'; ctx.lineCap = 'round'; ctx.stroke(); } ctx.globalAlpha = 1; };
  P.parkSign = (ctx, s) => { // panneau P + bandeau COMPLET, origin bottom (pole)
    line(ctx, [0, 0, 0, -520], 16, '#7a7f88'); ctx.beginPath(); rr(ctx, -150, -820, 300, 300, 24); fs(ctx, '#2a62c8', 6);
    otext(ctx, 'P', 0, -660, 230, '#fff', { weight: 900, outline: 0 });
    if (s.full === undefined || s.full > .5) { ctx.save(); ctx.translate(0, -600); ctx.rotate(-.18); ctx.beginPath(); rr(ctx, -210, -50, 420, 100, 12); fs(ctx, '#e8433b', 6); otext(ctx, s.text || 'COMPLET', 0, 2, 64, '#fff', { weight: 900, outline: 0 }); ctx.restore(); } };

  P.roadSign = (ctx, s) => { // panneau d'autoroute bleu, origin bottom centre; s.lines [[text, km]], s.badge
    const w = s.w || 760, L = s.lines || [['PARIS', '25']], h = 120 + L.length * 110; for (const x of [-w / 2 + 80, w / 2 - 80]) line(ctx, [x, 0, x, -700], 18, '#7a7f88');
    ctx.beginPath(); rr(ctx, -w / 2, -700 - h, w, h, 18); fs(ctx, '#2a5bd7', 6); ctx.beginPath(); rr(ctx, -w / 2 + 16, -684 - h, w - 32, h - 32, 12); ctx.lineWidth = 5; ctx.strokeStyle = '#fff'; ctx.stroke();
    if (s.badge) { ctx.beginPath(); rr(ctx, -w / 2 + 40, -700 - h + 40, 150, 80, 10); fs(ctx, '#e8433b', 4); otext(ctx, s.badge, -w / 2 + 115, -700 - h + 80, 52, '#fff', { weight: 900, outline: 0 }); }
    L.forEach(([a, b], i) => { const y = -700 - h + (s.badge ? 170 : 100) + i * 110 - (s.badge ? 40 : 0); otext(ctx, a, -w / 2 + (s.badge ? 220 : 60), y, 70, '#fff', { weight: 900, outline: 0, align: 'left' }); otext(ctx, b, w / 2 - 60, y, 70, '#fff', { weight: 900, outline: 0, align: 'right' }); }); };

  P.laundry = (ctx, s, t) => { // étendoir: two poles, a line, wet clothes dripping; origin bottom centre
    const w = s.w || 900; for (const x of [-w / 2, w / 2]) line(ctx, [x, 0, x, -720], 16, '#7a7f88');
    ctx.beginPath(); ctx.moveTo(-w / 2, -690); ctx.quadraticCurveTo(0, -620, w / 2, -690); ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.stroke();
    const items = [[-290, '#4fa3e0', 'tee'], [-60, '#e8433b', 'sock'], [130, '#ffd23f', 'tee'], [320, '#58b368', 'pants']];
    for (const [x, c, k] of items) { const y = -690 + 70 * (1 - (2 * x / w) ** 2); ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(t * 1.5 + x) * .03);
      if (k === 'tee') poly(ctx, [-90, 0, 90, 0, 130, 60, 90, 90, 80, 50, 80, 230, -80, 230, -80, 50, -90, 90, -130, 60], c, 5);
      else if (k === 'pants') poly(ctx, [-70, 0, 70, 0, 80, 260, 20, 260, 0, 90, -20, 260, -80, 260], c, 5);
      else poly(ctx, [-25, 0, 25, 0, 25, 110, 70, 140, 60, 170, -25, 150], c, 5);
      for (const cx of [-30, 30]) circ(ctx, cx, 4, 10, '#c9a36a', 3);
      ctx.fillStyle = 'rgba(30,60,120,.18)'; ctx.fillRect(-60, 120, 120, 90);
      for (let i = 0; i < 3; i++) { const ph = ((t * .9 + i * .33 + x * .01) % 1), dy = 240 + ph * 380; ctx.globalAlpha = 1 - ph; ell(ctx, -40 + i * 40, dy, 9, 14, '#6fc3f0', 3); ctx.globalAlpha = 1; }
      ctx.restore(); } };
  P.galette = (ctx, s) => { // galette complète sur assiette, origin centre
    ell(ctx, 0, 0, 330, 120, '#fff', 6); ell(ctx, 0, 0, 260, 90, '#f1ede4', 3);
    poly(ctx, [-170, -40, 170, -40, 200, 40, -200, 40], '#b9783a', 5); ctx.fillStyle = 'rgba(90,50,20,.35)'; for (const [x, y] of [[-120, -10], [-40, 20], [60, -20], [140, 10], [0, -5]]) { ctx.beginPath(); ctx.arc(x, y, 7, 0, 7); ctx.fill(); }
    ell(ctx, 0, -4, 110, 34, '#f2c6a0', 0); ell(ctx, 0, -4, 70, 26, '#fff', 3); circ(ctx, 0, -6, 18, '#ffb52e', 3); };
  window.PROPS = P;
})();
