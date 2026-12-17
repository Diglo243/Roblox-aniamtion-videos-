// rig.js — flat cartoon character, drawn from vector primitives and an articulated skeleton.
// Style matched on the references: oversized round head, thick dark outline, black dot eyes with a
// white highlight, eyelashes for girls, small "c" nose, pink blush, capsule arms with round hands,
// rounded torso, short straight legs, rounded shoes.
'use strict';
(function () {
  const { INK, LW, rad, shade, rr, fs, ell, circ, line, poly, clamp, lerp } = C2D;

  const HEAD = { rx: 128, ry: 118 };
  const SKIN = { light: '#f6cfa8', medium: '#e9b384', tan: '#cf9466', brown: '#a8693f', dark: '#6e4024', pale: '#fbe0c6' };

  // ---- expressions --------------------------------------------------------
  // eyes: dot | wide | happy | closed | x | half | angry | sad | star | cry
  // brows: [inner raise, outer raise] in units (positive = up)
  const EXPR = {
    neutral:  { eyes: 'dot', brows: [0, 0], mouth: 'smile_s' },
    happy:    { eyes: 'dot', brows: [3, 3], mouth: 'smile' },
    joy:      { eyes: 'happy', brows: [6, 6], mouth: 'grin' },
    laugh:    { eyes: 'happy', brows: [6, 6], mouth: 'laugh' },
    proud:    { eyes: 'closed', brows: [4, 6], mouth: 'smile', blush: 1 },
    smug:     { eyes: 'half', brows: [-2, 6], mouth: 'smirk' },
    sad:      { eyes: 'dot', brows: [10, -6], mouth: 'frown', eyeS: .9 },
    cry:      { eyes: 'cry', brows: [10, -6], mouth: 'wail', tears: 1 },
    shock:    { eyes: 'wide', brows: [16, 16], mouth: 'O' },
    surprise: { eyes: 'wide', brows: [12, 12], mouth: 'o' },
    worried:  { eyes: 'dot', brows: [12, -4], mouth: 'wavy', sweat: 1 },
    angry:    { eyes: 'angry', brows: [-12, 6], mouth: 'frown' },
    furious:  { eyes: 'angry', brows: [-14, 8], mouth: 'teeth', red: 1 },
    pain:     { eyes: 'x', brows: [8, -4], mouth: 'teeth' },
    annoyed:  { eyes: 'half', brows: [-4, 2], mouth: 'flat' },
    confused: { eyes: 'dot', brows: [12, -2], browAsym: 1, mouth: 'wavy' },
    embarrassed: { eyes: 'dot', brows: [10, -2], mouth: 'wavy', blush: 2, sweat: 1 },
    determined: { eyes: 'dot', brows: [-6, 4], mouth: 'flat' },
    sleepy:   { eyes: 'closed', brows: [0, -2], mouth: 'o' },
    disgust:  { eyes: 'half', brows: [-6, 4], mouth: 'tongue' },
    focus:    { eyes: 'half', brows: [-4, 2], mouth: 'tongue_side' },
    love:     { eyes: 'happy', brows: [6, 6], mouth: 'smile', blush: 2 },
    talk:     { eyes: 'dot', brows: [4, 4], mouth: 'talk' },
    scared:   { eyes: 'wide', brows: [14, -2], mouth: 'teeth', sweat: 1 },
  };

  // ---- hair ---------------------------------------------------------------
  function hairBack(ctx, h, col, look) {
    const { rx, ry } = HEAD, s = h.style;
    if (s === 'bob' || s === 'bob_long') {
      const bot = s === 'bob' ? 70 : 150;
      ctx.beginPath();
      ctx.moveTo(-rx - 18, bot); ctx.lineTo(-rx - 22, -10);
      ctx.ellipse(0, -6, rx + 22, ry + 16, 0, Math.PI, Math.PI * 2);
      ctx.lineTo(rx + 18, bot); ctx.quadraticCurveTo(rx + 10, bot + 14, rx - 10, bot + 8);
      ctx.lineTo(-rx + 10, bot + 8); ctx.quadraticCurveTo(-rx - 10, bot + 14, -rx - 18, bot);
      fs(ctx, col);
    } else if (s === 'long') {
      ctx.beginPath();
      ctx.moveTo(-rx - 14, 230); ctx.lineTo(-rx - 20, 0);
      ctx.ellipse(0, -6, rx + 20, ry + 14, 0, Math.PI, Math.PI * 2);
      ctx.lineTo(rx + 14, 230); ctx.quadraticCurveTo(0, 250, -rx - 14, 230);
      fs(ctx, col);
    } else if (s === 'buns') {
      circ(ctx, -rx - 8, -48, 48, col); circ(ctx, rx + 8, -48, 48, col);
    } else if (s === 'ponytail') {
      ctx.beginPath();
      ctx.moveTo(50, -ry + 10);
      ctx.bezierCurveTo(200 + look * -30, -ry - 40, 230, 40, 150, 150);
      ctx.bezierCurveTo(170, 40, 130, -40, 60, -40);
      ctx.closePath(); fs(ctx, col);
      // scrunchie
    } else if (s === 'bun_top') {
      circ(ctx, 0 - look * 10, -ry - 30, 48, col);
    } else if (s === 'braids') {
      for (const sx of [-1, 1]) {
        for (let i = 0; i < 5; i++) ell(ctx, sx * (rx - 4), 20 + i * 44, 26, 28, col);
      }
    } else if (s === 'curly_long') {
      ctx.beginPath();
      for (let i = 0; i <= 14; i++) {
        const a = Math.PI * (0.85 + i / 14 * 1.3);
        const x = Math.cos(a) * (rx + 40), y = Math.sin(a) * (ry + 30) + 20;
        if (i === 0) ctx.moveTo(x, y); else ctx.arc(x, y, 34, a + Math.PI, a + Math.PI * 2);
      }
      ctx.lineTo(rx + 20, 150); ctx.lineTo(-rx - 20, 150); ctx.closePath(); fs(ctx, col);
    }
  }

  function hairFront(ctx, h, col, look) {
    const { rx, ry } = HEAD, s = h.style, lx = look * 22;
    if (s === 'bald' || s === 'none') return;
    if (s === 'bald_sides') {
      for (const sx of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sx * (rx - 14), -10, 26, 46, sx * 0.25, 0, Math.PI * 2); fs(ctx, col); }
      return;
    }
    ctx.save();
    ctx.beginPath();
    const R = rx + 6, Ry = ry + 6;
    // outer silhouette
    if (s === 'curly' || s === 'curly_long') {
      const n = 11;
      ctx.moveTo(-R, 10);
      for (let i = 0; i <= n; i++) {
        const a = Math.PI + Math.PI * i / n;
        const x = Math.cos(a) * (R + 6), y = Math.sin(a) * (Ry + 10) - 6;
        ctx.arc(x, y, 24, a - 1.6, a + 1.6);
      }
      ctx.lineTo(R, 10);
    } else if (s === 'spiky') {
      ctx.moveTo(-R, 0);
      ctx.ellipse(0, 0, R, Ry, 0, Math.PI, Math.PI * 1.25);
      const pts = [[-60, -ry - 44], [-30, -ry + 2], [0, -ry - 52], [30, -ry + 2], [64, -ry - 40], [80, -ry + 14]];
      for (const p of pts) ctx.lineTo(p[0] + lx * .4, p[1]);
      ctx.ellipse(0, 0, R, Ry, 0, Math.PI * 1.72, Math.PI * 2);
    } else {
      ctx.moveTo(-R, 10);
      ctx.ellipse(0, 0, R, Ry, 0, Math.PI, Math.PI * 2);
    }
    // fringe edge (from right temple back to left temple)
    const part = h.part !== undefined ? h.part : 0;
    if (s === 'bob' || s === 'bob_long' || s === 'long' || s === 'curly_long') {
      ctx.lineTo(R, 40);
      ctx.quadraticCurveTo(rx - 14, -10, rx - 30, -28);
      ctx.quadraticCurveTo(40 + lx, -40, -10 + part + lx, -78);
      ctx.quadraticCurveTo(-60 + lx, -30, -rx + 24, -20);
      ctx.quadraticCurveTo(-rx + 10, 0, -R, 40);
    } else if (s === 'buns' || s === 'bun_top' || s === 'ponytail' || s === 'braids') {
      ctx.lineTo(R, 4);
      ctx.quadraticCurveTo(rx - 10, -50, 60 + lx, -62);
      ctx.quadraticCurveTo(10 + lx, -68, part + lx, -88);
      ctx.quadraticCurveTo(-10 + lx, -68, -60 + lx, -62);
      ctx.quadraticCurveTo(-rx + 10, -50, -R, 4);
    } else if (s === 'swept') { // boy, side-swept fringe
      ctx.lineTo(R, -6);
      ctx.quadraticCurveTo(rx - 6, -48, 70 + lx, -50);
      ctx.quadraticCurveTo(0 + lx, -40, -50 + lx, -66);
      ctx.quadraticCurveTo(-rx + 10, -64, -R, -6);
    } else if (s === 'curly' ) {
      ctx.lineTo(R, -4);
      for (let i = 0; i <= 6; i++) {
        const x = R - (2 * R) * i / 6, y = -56 + Math.sin(i * 1.3) * 4;
        ctx.quadraticCurveTo(x + R / 6, y + 22, x, y);
      }
      ctx.lineTo(-R, -4);
    } else { // short / spiky / cap default
      ctx.lineTo(R, -6);
      ctx.quadraticCurveTo(rx, -50, 80 + lx, -56);
      ctx.quadraticCurveTo(lx, -46, -80 + lx, -56);
      ctx.quadraticCurveTo(-rx, -50, -R, -6);
    }
    ctx.closePath(); fs(ctx, col);
    // shine strokes
    ctx.globalAlpha = .35;
    line(ctx, [-40 + lx, -ry + 18, -10 + lx, -ry + 8], 7, '#ffffff');
    ctx.globalAlpha = 1;
    if (s === 'bob' || s === 'bob_long' || s === 'long') { // hair strands
      ctx.globalAlpha = .35;
      line(ctx, [-10 + lx, -78, -40 + lx, -ry + 8], 3, shade(col, -.4));
      line(ctx, [-10 + lx, -78, 30 + lx, -ry + 6], 3, shade(col, -.4));
      ctx.globalAlpha = 1;
    }
    if (s === 'ponytail') { // hair tie
      ctx.save(); ctx.translate(70, -ry + 18); ctx.rotate(.6); ctx.beginPath(); rr(ctx, -16, -12, 32, 24, 8); fs(ctx, h.tie || '#e85d8a', 4); ctx.restore();
    }
    ctx.restore();
  }

  // ---- face ---------------------------------------------------------------
  function eye(ctx, x, y, type, s, blink, side, opts) {
    const g = opts.gender === 'f';
    if (blink > .85 && (type === 'dot' || type === 'wide' || type === 'sad' || type === 'angry')) type = 'closed_line';
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    switch (type) {
      case 'dot': case 'sad': case 'angry': case 'half': {
        const ry = 19 * (1 - blink * .9);
        ell(ctx, 0, 0, 15.5, ry, INK, 0);
        if (opts.eyeColor) { ell(ctx, 0, 1, 11, ry * .7, opts.eyeColor, 0); ell(ctx, 0, 1, 6, ry * .4, INK, 0); }
        circ(ctx, 5, -7, 5.5, '#fff', 0);
        if (type === 'half') { ctx.beginPath(); ctx.rect(-22, -26, 44, 22); ctx.fillStyle = opts.skin; ctx.fill(); line(ctx, [-18, -3, 18, -3], 4.5); }
        if (type === 'angry') { poly(ctx, [-20 * -side, -26, 20 * -side, -26, 20 * -side, -4, -20 * -side, -16], opts.skin, 0); line(ctx, [20 * -side, -4, -20 * -side, -16], 4.5); }
        if (g && type !== 'half') { // lashes on the outer side
          line(ctx, [side * 12, -12, side * 22, -20], 3.5); line(ctx, [side * 15, -6, side * 25, -10], 3.5);
        }
        break;
      }
      case 'wide':
        ell(ctx, 0, 0, 22, 25, '#fff', 4);
        ell(ctx, 0, 2, 11, 13, INK, 0); circ(ctx, 4, -3, 4, '#fff', 0);
        if (g) { line(ctx, [side * 18, -16, side * 28, -24], 3.5); }
        break;
      case 'happy':
        ctx.beginPath(); ctx.arc(0, 6, 15, Math.PI * 1.1, Math.PI * 1.9); fs(ctx, null, 5); break;
      case 'closed':
        ctx.beginPath(); ctx.arc(0, -6, 15, Math.PI * .1, Math.PI * .9); fs(ctx, null, 5); break;
      case 'closed_line':
        line(ctx, [-14, 0, 14, 0], 5); if (g) line(ctx, [side * 14, 0, side * 22, -6], 3.5); break;
      case 'x':
        line(ctx, [-14, -12, 12 * 1, 0, -14, 12], 5); if (side > 0) { ctx.scale(-1, 1); ctx.clearRect; } break;
      case 'cry':
        ctx.beginPath(); ctx.arc(0, -4, 15, Math.PI * .05, Math.PI * .95); fs(ctx, null, 5);
        break;
      case 'star':
        ctx.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 9 : 22, a = -Math.PI / 2 + i * Math.PI / 5; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); fs(ctx, '#ffd23f', 3.5); break;
    }
    ctx.restore();
  }

  function mouth(ctx, x, y, type, open, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const dark = '#6b2a2a', tongue = '#ef7f86';
    switch (type) {
      case 'smile_s': ctx.beginPath(); ctx.arc(0, -16, 22, Math.PI * .28, Math.PI * .72); fs(ctx, null, 5); break;
      case 'smile': ctx.beginPath(); ctx.arc(0, -22, 30, Math.PI * .25, Math.PI * .75); fs(ctx, null, 5); break;
      case 'smirk': ctx.beginPath(); ctx.moveTo(-18, 2); ctx.quadraticCurveTo(6, 10, 22, -6); fs(ctx, null, 5); break;
      case 'grin': case 'laugh': {
        const h = type === 'laugh' ? 34 : 24, w = type === 'laugh' ? 32 : 26;
        ctx.beginPath(); ctx.moveTo(-w, -4); ctx.quadraticCurveTo(0, 0, w, -4); ctx.quadraticCurveTo(w * .8, h, 0, h); ctx.quadraticCurveTo(-w * .8, h, -w, -4); ctx.closePath();
        fs(ctx, dark, 0); ctx.save(); ctx.clip(); ell(ctx, 0, h, w * .6, h * .45, tongue, 0); ctx.restore(); fs(ctx, null, 4.5); break;
      }
      case 'o': ell(ctx, 0, 6, 10, 12, dark, 4.5); break;
      case 'O': ctx.save(); ell(ctx, 0, 10, 17, 23, dark, 0); ctx.clip(); ell(ctx, 0, 30, 12, 10, tongue, 0); ctx.restore(); ell(ctx, 0, 10, 17, 23, null, 4.5); break;
      case 'flat': line(ctx, [-16, 4, 16, 4], 5); break;
      case 'frown': ctx.beginPath(); ctx.arc(0, 26, 22, Math.PI * 1.25, Math.PI * 1.75); fs(ctx, null, 5); break;
      case 'wail': ctx.beginPath(); ctx.moveTo(-22, 16); ctx.quadraticCurveTo(0, -12, 22, 16); ctx.quadraticCurveTo(0, 10, -22, 16); fs(ctx, dark, 4.5); break;
      case 'wavy': ctx.beginPath(); ctx.moveTo(-20, 6); ctx.quadraticCurveTo(-10, -2, 0, 6); ctx.quadraticCurveTo(10, 14, 20, 6); fs(ctx, null, 4.5); break;
      case 'teeth': ctx.beginPath(); rr(ctx, -24, -4, 48, 22, 9); fs(ctx, '#fff', 4.5); line(ctx, [-22, 7, 22, 7], 3); line(ctx, [-8, -3, -8, 17], 3); line(ctx, [8, -3, 8, 17], 3); break;
      case 'tongue': ctx.beginPath(); ctx.arc(0, -16, 22, Math.PI * .28, Math.PI * .72); fs(ctx, null, 5); ell(ctx, 4, 10, 9, 11, tongue, 4); break;
      case 'tongue_side': line(ctx, [-16, 4, 16, 4], 5); ell(ctx, 16, 10, 8, 9, tongue, 4); break;
      case 'talk': {
        const o = clamp(open, 0, 1);
        if (o < .15) { ctx.beginPath(); ctx.arc(0, -16, 22, Math.PI * .28, Math.PI * .72); fs(ctx, null, 5); }
        else { ctx.save(); ell(ctx, 0, 6 + o * 4, 15 + o * 4, 5 + o * 13, dark, 0); ctx.clip(); ell(ctx, 0, 18 + o * 10, 12, 8, tongue, 0); ctx.restore(); ell(ctx, 0, 6 + o * 4, 15 + o * 4, 5 + o * 13, null, 4.5); }
        break;
      }
    }
    ctx.restore();
  }

  function face(ctx, ap, P, ex, t) {
    const lx = P.lookX * 26, ly = P.lookY * 14;
    const skin = ap.skinCol;
    const es = (ex.eyeS || 1) * (ap.kid ? 1.08 : 1);
    const blink = P.blink;
    const ey = 14 + ly, edx = 46;
    // blush
    const bl = 0.5 + (ex.blush || 0) * .25;
    ctx.globalAlpha = clamp(bl, 0, 1);
    ell(ctx, -78 + lx * .8, 52 + ly, 24 + (ex.blush || 0) * 4, 13, '#f39a9a', 0);
    ell(ctx, 78 + lx * .8, 52 + ly, 24 + (ex.blush || 0) * 4, 13, '#f39a9a', 0);
    ctx.globalAlpha = 1;
    if (ap.burn) { ctx.globalAlpha = .45 * ap.burn; ell(ctx, 0, 10, HEAD.rx - 6, HEAD.ry - 10, '#ff4a3a', 0); ctx.globalAlpha = 1; }
    if (ap.freckles) { ctx.fillStyle = ap.freckles === true ? '#c9774a' : ap.freckles; const fr = [[-64, 34], [-84, 44], [-70, 52], [-96, 30], [-56, 48], [64, 34], [84, 44], [70, 52], [96, 30], [56, 48], [-16, 30], [16, 30]];
      for (const [fx, fy] of fr) { ctx.beginPath(); ctx.arc(fx + lx * .8, fy + ly, 4.2, 0, 7); ctx.fill(); } }
    if (ex.red) { ctx.globalAlpha = .25; ell(ctx, 0, -30, 110, 60, '#e23b3b', 0); ctx.globalAlpha = 1; }
    // stubble / beard
    if (ap.beard === 'stubble') {
      ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, HEAD.rx - 2, HEAD.ry - 2, 0, 0, Math.PI * 2); ctx.clip();
      ctx.globalAlpha = .28; ctx.beginPath(); ctx.ellipse(lx * .6, 92, 105, 70, 0, 0, Math.PI * 2); ctx.fillStyle = shade(skin, -.45); ctx.fill();
      ctx.globalAlpha = .5; const r = C2D.rng(7); for (let i = 0; i < 40; i++) { const a = r() * Math.PI, rr2 = 40 + r() * 55; circ(ctx, lx * .6 + Math.cos(a) * rr2 * 1.3, 70 + Math.sin(a) * rr2 * .55, 1.8, shade(skin, -.55), 0); }
      ctx.restore(); ctx.globalAlpha = 1;
    } else if (ap.beard === 'full') {
      ctx.beginPath(); ctx.moveTo(-HEAD.rx + 8, 0); ctx.quadraticCurveTo(-HEAD.rx + 10, 120, lx, 150); ctx.quadraticCurveTo(HEAD.rx - 10, 120, HEAD.rx - 8, 0);
      ctx.quadraticCurveTo(60, 56, lx, 54); ctx.quadraticCurveTo(-60, 56, -HEAD.rx + 8, 0); fs(ctx, ap.hairCol);
    }
    // brows
    const bc = ap.browCol || shade(ap.hairCol, -.15);
    const b = ex.brows || [0, 0];
    for (const side of [-1, 1]) {
      const asym = ex.browAsym && side > 0 ? 10 : 0;
      const ix = side * 26 + lx, ox = side * 64 + lx, by = ey - 42;
      line(ctx, [ix, by - b[0] - asym, (ix + ox) / 2, by - (b[0] + b[1]) / 2 - 5 - asym, ox, by - b[1] - asym], ap.gender === 'f' ? 5 : 7, bc);
    }
    // eyes
    for (const side of [-1, 1]) eye(ctx, side * edx + lx, ey, ex.eyes === 'x' ? 'xx' : ex.eyes, es, blink, side, { gender: ap.gender, skin, eyeColor: ap.eyeColor });
    if (ex.eyes === 'x') { // > <
      line(ctx, [-edx - 14 + lx, ey - 12, -edx + 12 + lx, ey, -edx - 14 + lx, ey + 12], 5);
      line(ctx, [edx + 14 + lx, ey - 12, edx - 12 + lx, ey, edx + 14 + lx, ey + 12], 5);
    }
    // nose
    ctx.beginPath(); ctx.moveTo(-4 + lx * 1.15, 36 + ly); ctx.quadraticCurveTo(8 + lx * 1.15, 40 + ly, 0 + lx * 1.15, 50 + ly); fs(ctx, null, 4);
    if (ap.mustache) { ctx.beginPath(); ctx.moveTo(lx, 56); ctx.quadraticCurveTo(lx - 30, 48, lx - 44, 70); ctx.quadraticCurveTo(lx - 20, 62, lx, 66); ctx.quadraticCurveTo(lx + 20, 62, lx + 44, 70); ctx.quadraticCurveTo(lx + 30, 48, lx, 56); fs(ctx, ap.hairCol, 4); }
    if (ap.redNose) { circ(ctx, lx * 1.15 + 2, 44 + ly, 17, '#ff4a4a', 4); ell(ctx, lx * 1.15 - 4, 38 + ly, 6, 4, 'rgba(255,255,255,.7)', 0); }
    // mouth
    const mt = P.mouth || ex.mouth;
    mouth(ctx, lx * 1.05, 76 + ly + (ap.mustache ? 6 : 0), mt === 'talk' || (P.talking && !['grin', 'laugh', 'O', 'wail', 'teeth'].includes(mt)) ? 'talk' : mt, P.mouthOpen, ap.kid ? .9 : 1);
    // tears / sweat
    if (ex.tears) {
      for (const side of [-1, 1]) {
        const ph = (t * 1.6 + (side > 0 ? .5 : 0)) % 1;
        ctx.globalAlpha = .9;
        ctx.beginPath(); ctx.moveTo(side * edx + lx - 8, ey + 8); ctx.quadraticCurveTo(side * edx + lx - 16, ey + 60, side * edx + lx - 6, ey + 80); ctx.lineTo(side * edx + lx + 8, ey + 80); ctx.quadraticCurveTo(side * edx + lx + 2, ey + 40, side * edx + lx + 8, ey + 8); fs(ctx, '#8fd3ff', 3);
        ell(ctx, side * edx + lx, ey + 30 + ph * 90, 7, 10, '#8fd3ff', 3);
        ctx.globalAlpha = 1;
      }
    }
    if (ex.sweat) {
      const yy = -60 + ((t * .8) % 1) * 30;
      ctx.beginPath(); ctx.moveTo(108, yy - 26); ctx.quadraticCurveTo(122, yy, 108, yy + 6); ctx.quadraticCurveTo(94, yy, 108, yy - 26); fs(ctx, '#8fd3ff', 3.5);
    }
  }

  // ---- body pieces -----------------------------------------------------------
  function torsoPath(ctx, top, bot, wt, wb) {
    ctx.beginPath();
    ctx.moveTo(-wt + 50, top);
    ctx.lineTo(wt - 50, top); ctx.quadraticCurveTo(wt, top, wt + 2, top + 50);
    ctx.lineTo(wb, bot - 16); ctx.quadraticCurveTo(wb, bot, wb - 16, bot);
    ctx.lineTo(-wb + 16, bot); ctx.quadraticCurveTo(-wb, bot, -wb, bot - 16);
    ctx.lineTo(-wt - 2, top + 50); ctx.quadraticCurveTo(-wt, top, -wt + 50, top);
    ctx.closePath();
  }

  function drawTorso(ctx, ap, P) {
    const top = -432, bot = ap.top.style === 'dress' ? -120 : -192, wt = 100, wb = ap.top.style === 'dress' ? 128 : 106;
    const col = ap.top.color;
    if (ap.top.style === 'hoodie') { // hood behind the neck
      ctx.beginPath(); ctx.ellipse(0, top + 8, 84, 34, 0, Math.PI, Math.PI * 2); fs(ctx, shade(col, -.12));
    }
    torsoPath(ctx, top, bot, wt, wb); fs(ctx, col);
    // shading band
    ctx.save(); torsoPath(ctx, top, bot, wt, wb); ctx.clip();
    ctx.globalAlpha = .12; ctx.fillStyle = '#000'; ctx.fillRect(52, top - 10, 80, bot - top + 20); ctx.globalAlpha = 1;
    const st = ap.top.style, acc = ap.top.accent || shade(col, -.25);
    if (st === 'vneck') { poly(ctx, [-40, top - 2, 40, top - 2, 0, top + 52], ap.top.inner || '#f4ead8', 4); }
    else if (st === 'tee' || st === 'sweater' || st === 'dress') { ctx.beginPath(); ctx.ellipse(0, top + 2, 50, 26, 0, 0, Math.PI); fs(ctx, shade(col, -.18), 4); }
    else if (st === 'hoodie') {
      ctx.beginPath(); ctx.ellipse(0, top + 4, 60, 30, 0, 0, Math.PI); fs(ctx, shade(col, -.15), 4);
      line(ctx, [-18, top + 30, -22, top + 92], 4, '#f4f0e8'); line(ctx, [18, top + 30, 22, top + 92], 4, '#f4f0e8');
      ctx.beginPath(); rr(ctx, -66, bot - 78, 132, 60, [26, 26, 8, 8]); fs(ctx, shade(col, -.06), 4);
    } else if (st === 'shirt' || st === 'polo') {
      poly(ctx, [-44, top - 2, 0, top + 30, -14, top + 46, -46, top + 22], '#fff', 4);
      poly(ctx, [44, top - 2, 0, top + 30, 14, top + 46, 46, top + 22], '#fff', 4);
      if (st === 'shirt') for (let i = 0; i < 4; i++) circ(ctx, 0, top + 70 + i * 46, 4.5, shade(col, -.35), 0);
      if (ap.top.check) { ctx.globalAlpha = .18; for (let x = -100; x < 110; x += 34) { ctx.fillStyle = '#000'; ctx.fillRect(x, top, 12, bot - top); } for (let y = top; y < bot; y += 34) ctx.fillRect(-110, y, 220, 12); ctx.globalAlpha = 1; }
    } else if (st === 'jacket' || st === 'blazer' || st === 'coat') {
      const inner = ap.top.inner || '#ffffff';
      poly(ctx, [-34, top - 2, 34, top - 2, 26, bot, -26, bot], inner, 4);
      line(ctx, [-34, top, -24, bot], 4); line(ctx, [34, top, 24, bot], 4);
      if (st === 'blazer') { poly(ctx, [-34, top - 2, -60, top + 4, -26, top + 90], shade(col, -.15), 4); poly(ctx, [34, top - 2, 60, top + 4, 26, top + 90], shade(col, -.15), 4); }
      if (ap.top.tie) poly(ctx, [-8, top + 10, 8, top + 10, 12, top + 120, 0, top + 136, -12, top + 120], ap.top.tie, 3.5);
    } else if (st === 'apron') {
      ctx.beginPath(); ctx.ellipse(0, top + 2, 50, 26, 0, 0, Math.PI); fs(ctx, shade(col, -.18), 4);
      ctx.beginPath(); rr(ctx, -62, top + 60, 124, bot - top - 50, 12); fs(ctx, ap.top.inner || '#fff', 4);
    } else if (st === 'overalls') {
      ctx.beginPath(); ctx.ellipse(0, top + 2, 50, 26, 0, 0, Math.PI); fs(ctx, shade(col, -.18), 4);
      ctx.beginPath(); rr(ctx, -64, top + 70, 128, bot - top - 60, 10); fs(ctx, ap.top.inner || '#4a76c4', 4);
      line(ctx, [-60, top + 74, -76, top], 12, ap.top.inner || '#4a76c4');
      line(ctx, [60, top + 74, 76, top], 12, ap.top.inner || '#4a76c4');
    }
    if (ap.top.logo) { // small chest logo
      const L = ap.top.logo;
      if (L === 'star') { ctx.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 10 : 24, a = -Math.PI / 2 + i * Math.PI / 5; ctx.lineTo(-40 + Math.cos(a) * r, top + 100 + Math.sin(a) * r); } ctx.closePath(); fs(ctx, '#ffd23f', 4); }
      else if (L === 'heart') { ctx.save(); ctx.translate(0, top + 110); ctx.beginPath(); ctx.moveTo(0, 18); ctx.bezierCurveTo(-34, -4, -18, -30, 0, -12); ctx.bezierCurveTo(18, -30, 34, -4, 0, 18); fs(ctx, '#ff6b8a', 4); ctx.restore(); }
      else if (L === 'stripe') { ctx.fillStyle = acc; ctx.fillRect(-120, top + 110, 240, 30); }
      else if (L === 'badge') { ctx.beginPath(); rr(ctx, 26, top + 70, 52, 30, 5); fs(ctx, '#fff', 3.5); }
    }
    ctx.restore();
    torsoPath(ctx, top, bot, wt, wb); fs(ctx, null);
    if (ap.top.belt) { ctx.beginPath(); rr(ctx, -wb, bot - 26, wb * 2, 22, 4); fs(ctx, ap.top.belt, 4); }
  }

  // polyline limb with true outline (ink pass then fill pass)
  function limb(ctx, pts, w, fill) {
    ctx.beginPath(); ctx.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) ctx.lineTo(pts[i], pts[i + 1]);
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.lineWidth = w + LW * 2; ctx.strokeStyle = INK; ctx.stroke();
    ctx.lineWidth = w; ctx.strokeStyle = fill; ctx.stroke();
  }

  function armGeom(side, a, e) { // side: -1 = character's right (screen left), +1 = left
    const sx = side * 90, sy = -404, L1 = 102, L2 = 96;
    const ex = sx + side * Math.sin(rad(a)) * L1, ey = sy + Math.cos(rad(a)) * L1;
    const b = a - e;
    const hx = ex + side * Math.sin(rad(b)) * L2, hy = ey + Math.cos(rad(b)) * L2;
    return { sx, sy, ex, ey, hx, hy, ang: Math.atan2(hy - ey, hx - ex) };
  }

  function drawArm(ctx, ap, side, a, e, hand, prop, propDraw, t) {
    const g = armGeom(side, a, e);
    const sleeve = ap.top.sleeve || 'long';
    const col = ap.top.armColor || ap.top.color;
    const W = 44;
    if (prop && prop.behind) propDraw(ctx, prop, g, side, t);
    if (sleeve === 'long') {
      limb(ctx, [g.sx, g.sy, g.ex, g.ey, g.hx, g.hy], W, col);
      // cuff
    } else {
      limb(ctx, [g.sx, g.sy, g.ex, g.ey, g.hx, g.hy], W - 6, ap.skinCol);
      const mx = lerp(g.sx, g.ex, sleeve === 'short' ? .7 : 0.0), my = lerp(g.sy, g.ey, sleeve === 'short' ? .7 : 0.0);
      if (sleeve === 'short') limb(ctx, [g.sx, g.sy, mx, my], W + 4, col);
    }
    // shading line on the inside of the arm
    // hand
    const hr = 25;
    if (hand === 'point') {
      ctx.save(); ctx.translate(g.hx, g.hy); ctx.rotate(g.ang);
      capsule(ctx, 6, 0, 46, 0, 15, ap.skinCol, 4.5); ctx.restore();
    } else if (hand === 'thumb') {
      ctx.save(); ctx.translate(g.hx, g.hy); ctx.rotate(-Math.PI / 2);
      capsule(ctx, 4, -side * 2, 38, -side * 2, 15, ap.skinCol, 4.5); ctx.restore();
    }
    circ(ctx, g.hx, g.hy, hr, (side > 0 ? ap.handL : ap.handR) || ap.skinCol, LW);
    if ((side > 0 ? ap.inkL : ap.inkR)) { ctx.globalAlpha = .85; ell(ctx, g.hx + side * 8, g.hy + 6, 16, 12, '#3a5fc8', 0); ctx.globalAlpha = 1; }
    if (prop && !prop.behind) propDraw(ctx, prop, g, side, t);
    return g;
  }
  function capsule(ctx, x1, y1, x2, y2, w, fill, lw) { C2D.capsule(ctx, x1, y1, x2, y2, w, fill, lw); }

  function drawLegs(ctx, ap, P) {
    const pc = ap.bottom.color, st = ap.bottom.style || 'pants';
    const shoe = ap.shoes || '#f3f1ec';
    const hipY = -200, sit = P.sit || 0;
    for (const side of [-1, 1]) {
      const lift = side < 0 ? P.liftR : P.liftL;
      const hx = side * 36 + (P.spread || 0) * side, fx = side * 38 + (P.spread || 0) * side * 1.6 + (side < 0 ? P.stepR : P.stepL);
      const fy = -lift;
      const legCol = (st === 'pants') ? pc : ap.skinCol;
      if (sit > .5) {
        // knees towards camera: short thighs + shins
        limb(ctx, [hx, hipY, fx * 1.1, hipY + 60, fx * 1.1, fy - 14], 42, legCol);
      } else {
        limb(ctx, [hx, hipY, fx, fy - 18], 42, legCol);
      }
      if (st === 'shorts') limb(ctx, [hx, hipY, lerp(hx, fx, .3), lerp(hipY, fy, .3)], 50, pc);
      if (st === 'skirt' && false) {}
      // shoe
      ctx.beginPath(); const sw = 34, sh = 24;
      ctx.moveTo(fx - sw, fy); ctx.quadraticCurveTo(fx - sw, fy - sh * 1.3, fx, fy - sh * 1.3); ctx.quadraticCurveTo(fx + sw, fy - sh * 1.3, fx + sw, fy); ctx.closePath();
      fs(ctx, shoe);
      if (ap.shoeSole) line(ctx, [fx - sw + 3, fy - 6, fx + sw - 3, fy - 6], 4, ap.shoeSole);
    }
    if (st === 'skirt' || ap.top.style === 'dress') {
      if (st === 'skirt') { poly(ctx, [-104, hipY - 12, 104, hipY - 12, 128, hipY + 70, -128, hipY + 70], pc); }
    }
    // hips / waist block for pants
    if (st === 'pants' || st === 'shorts') { ctx.beginPath(); rr(ctx, -78, hipY - 22, 156, 44, [6, 6, 18, 18]); fs(ctx, pc); line(ctx, [0, hipY + 4, 0, hipY + 22], 4); }
  }

  // ---- full character ------------------------------------------------------
  // P: pose (see anim.js). ap: appearance (resolved). Draws at origin = feet centre.
  function drawCharacter(ctx, ap, P, t, propDraw) {
    const ex = Object.assign({}, EXPR[P.expr] || EXPR.neutral, P.exprOv || {});
    ctx.save();
    ctx.translate(0, P.dy || 0);
    ctx.rotate(rad(P.lean || 0));
    const bs = (ap.kid ? .74 : (ap.bodyScale || 1)) * (ap.tall || 1);
    const hs = ap.kid ? .9 : 1;
    ctx.save();
    ctx.scale(bs * (ap.wide || 1), bs * (P.squash || 1));
    ctx.translate(0, (P.sit || 0) * 120);
    // shadow
    ctx.globalAlpha = .12; ell(ctx, 0, -2 - (P.sit || 0) * 120, 130, 18, '#000', 0); ctx.globalAlpha = 1;
    // chest prop behind arms (guitar etc) is drawn after torso
    if (P.armOrder === 'behind') { drawArmsPass(); }
    drawLegs(ctx, ap, P);
    drawTorso(ctx, ap, P);
    if (P.chestProp) propDraw(ctx, P.chestProp, null, 0, t);
    ctx.restore();
    // head
    const neckY = (-432 + (P.sit || 0) * 120) * bs * (P.squash || 1);
    ctx.save();
    ctx.translate(0, neckY - 110 * hs + 12);
    ctx.translate(0, P.headDy || 0);
    ctx.rotate(rad(P.headTilt || 0));
    ctx.scale(hs, hs);
    const look = P.lookX;
    hairBack(ctx, ap.hair, ap.hairCol, look);
    // ears
    if (!['long', 'bob', 'bob_long', 'curly_long'].includes(ap.hair.style)) {
      for (const s of [-1, 1]) { ell(ctx, s * (HEAD.rx - 2) - look * 8, 14, 18, 26, ap.skinCol); ell(ctx, s * (HEAD.rx - 2) - look * 8, 14, 7, 12, shade(ap.skinCol, -.12), 0); }
      if (ap.earrings) for (const s of [-1, 1]) circ(ctx, s * (HEAD.rx - 2) - look * 8, 44, 10, ap.earrings, 4);
    }
    if (P.back) {
      ell(ctx, 0, 0, HEAD.rx, HEAD.ry, ap.skinCol);
      if (ap.hair.style !== 'bald' && ap.hair.style !== 'bald_sides') { ctx.beginPath(); ctx.ellipse(0, -4, HEAD.rx + 6, HEAD.ry + 6, 0, Math.PI * .97, Math.PI * 2.03); ctx.quadraticCurveTo(0, HEAD.ry * .95, -HEAD.rx - 6, 10); fs(ctx, ap.hairCol); }
      else hairFront(ctx, ap.hair, ap.hairCol, 0);
      if (ap.hair.style === 'bun_top' || ap.hair.style === 'ponytail') circ(ctx, 0, -20, 46, ap.hairCol);
    } else {
    ell(ctx, 0, 0, HEAD.rx, HEAD.ry, ap.skinCol);
    face(ctx, ap, P, ex, t);
    hairFront(ctx, ap.hair, ap.hairCol, look);
    if (ap.messyHair) { // wind-wrecked hair: spiky tufts sticking out of the top
      for (let i = 0; i < 9; i++) { const a = Math.PI * (1.08 + i * .105), r0 = HEAD.rx + 2, len = 50 + (i * 37 % 4) * 14, bend = (i % 2 ? 1 : -1) * .3;
        const x0 = Math.cos(a) * r0, y0 = Math.sin(a) * (HEAD.ry + 2) - 4, x1 = Math.cos(a + bend) * (r0 + len), y1 = Math.sin(a + bend) * (HEAD.ry + len) - 4;
        ctx.beginPath(); ctx.moveTo(x0 - 34, y0 + 14); ctx.quadraticCurveTo((x0 + x1) / 2 + 30, (y0 + y1) / 2, x1, y1); ctx.quadraticCurveTo((x0 + x1) / 2 - 20, (y0 + y1) / 2 + 16, x0 + 34, y0 + 14); ctx.closePath(); fs(ctx, ap.hairCol, 4); } }
    if (ap.glasses && !P.back) {
      const lx = look * 26, gy = 14;
      ctx.lineWidth = 5;
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(s * 46 + lx, gy, 34, 30, 0, 0, Math.PI * 2); ctx.globalAlpha = .18; ctx.fillStyle = '#bfe6ff'; ctx.fill(); ctx.globalAlpha = 1; ctx.strokeStyle = ap.glasses; ctx.stroke(); }
      line(ctx, [-12 + lx, gy - 6, 12 + lx, gy - 6], 5, ap.glasses);
    }
    }
    if (ap.hat) drawHat(ctx, ap.hat, look);
    ctx.restore();
    // arms (in front of torso and of the hair ends)
    drawArmsPass();
    ctx.restore();

    function drawArmsPass() {
      if (drawArmsPass.done) return; drawArmsPass.done = true;
      ctx.save(); ctx.scale(bs * (ap.wide || 1), bs * (P.squash || 1)); ctx.translate(0, (P.sit || 0) * 120);
      const order = P.armFront === 'R' ? [1, -1] : [-1, 1];
      for (const side of order) {
        const isR = side < 0;
        drawArm(ctx, ap, side, isR ? P.aR : P.aL, isR ? P.eR : P.eL, isR ? P.handR : P.handL, isR ? P.propR : P.propL, propDraw, t);
      }
      ctx.restore();
    }
  }

  function drawHat(ctx, hat, look) {
    const { rx, ry } = HEAD, lx = look * 10;
    if (hat.type === 'cap') {
      ctx.beginPath(); ctx.ellipse(lx, -ry + 40, rx + 4, ry * .62, 0, Math.PI, Math.PI * 2); ctx.closePath(); fs(ctx, hat.color);
      ctx.beginPath(); ctx.ellipse(lx + 50, -ry + 44, 80, 16, 0, 0, Math.PI * 2); fs(ctx, shade(hat.color, -.15));
    } else if (hat.type === 'beanie') {
      ctx.beginPath(); ctx.ellipse(lx, -ry + 50, rx + 8, ry * .78, 0, Math.PI, Math.PI * 2); ctx.closePath(); fs(ctx, hat.color);
      ctx.beginPath(); rr(ctx, -rx - 10 + lx, -ry + 30, rx * 2 + 20, 36, 14); fs(ctx, shade(hat.color, -.12));
    } else if (hat.type === 'beret') {
      ctx.beginPath(); ctx.ellipse(lx - 10, -ry + 14, rx + 30, 46, -.12, 0, Math.PI * 2); fs(ctx, hat.color);
      circ(ctx, lx - 10, -ry - 32, 9, hat.color);
    } else if (hat.type === 'santa') {
      ctx.beginPath(); ctx.moveTo(-rx + 6 + lx, -ry + 50); ctx.quadraticCurveTo(lx - 10, -ry - 120, rx + 60 + lx, -ry - 20); ctx.lineTo(rx - 6 + lx, -ry + 50); ctx.closePath(); fs(ctx, hat.color || '#e8433b');
      circ(ctx, rx + 64 + lx, -ry - 18, 26, '#fff');
      ctx.beginPath(); rr(ctx, -rx - 10 + lx, -ry + 26, rx * 2 + 20, 42, 20); fs(ctx, '#fff');
    } else if (hat.type === 'chef') {
      ctx.beginPath(); rr(ctx, -rx + 20 + lx, -ry - 40, rx * 2 - 40, 80, 10); fs(ctx, '#fff');
      for (const dx of [-60, 0, 60]) circ(ctx, dx + lx, -ry - 60, 46, '#fff');
    }
  }

  function resolveAppearance(a) {
    const ap = JSON.parse(JSON.stringify(a));
    ap.skinCol = SKIN[ap.skin] || ap.skin || SKIN.light;
    ap.hair = ap.hair || { style: 'short' };
    ap.hairCol = ap.hair.color || '#5a3825';
    ap.top = ap.top || { style: 'tee', color: '#4caf50' };
    ap.bottom = ap.bottom || { style: 'pants', color: '#3d4a73' };
    return ap;
  }

  window.RIG = { drawCharacter, resolveAppearance, armGeom, HEAD, EXPR, SKIN };
})();
