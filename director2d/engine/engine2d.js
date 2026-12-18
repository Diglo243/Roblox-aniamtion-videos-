// engine2d.js — renders a resolved timeline (timeline.json) at any time t, deterministically.
'use strict';
(function () {
  const { W, H, INK, clamp, lerp, smooth, EASE, rad, keyAt, rr, fs, box, ell, circ, line, poly, otext, textW, hash, rng, shade } = C2D;
  const canvas = document.getElementById('c');
  const ctx = canvas.getContext('2d');
  const off = [mk(), mk()], bgc = mk();
  function mk() { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; }
  let TL = null, CAST = {};

  function setup(tl) {
    TL = tl; CAST = {};
    for (const [k, v] of Object.entries(tl.cast || {})) CAST[k] = v;
  }
  function apFor(item) {
    const base = CAST[item.id] || {};
    const merged = Object.assign({}, base, item.ap || {});
    if (item.ap && item.ap.top) merged.top = Object.assign({}, base.top || {}, item.ap.top);
    if (item.ap && item.ap.bottom) merged.bottom = Object.assign({}, base.bottom || {}, item.ap.bottom);
    if (item.ap && item.ap.hair) merged.hair = Object.assign({}, base.hair || {}, item.ap.hair);
    return RIG.resolveAppearance(merged);
  }

  // ---------- camera ----------
  function camAt(shot, t) {
    const keys = shot.cam && shot.cam.length ? shot.cam : [{ t: 0, x: 0, y: -560, z: 1 }];
    const c = Object.assign({ roll: 0 }, keyAt(keys, t, ['x', 'y', 'z', 'roll']));
    // handheld drift (very light, as in the references' slow pushes)
    const sd = shot.seed || 1;
    c.x += Math.sin(t * .9 + sd) * 3; c.y += Math.cos(t * .7 + sd) * 3;
    for (const p of shot.punch || []) { const k = (t - p.t) / (p.dur || .35); if (k >= 0 && k < 1) c.z *= 1 + (p.amt || .12) * Math.sin(k * Math.PI) ** .6 * (1 - k * .3); }
    for (const sh of shot.shake || []) { const k = (t - sh.t) / (sh.dur || .4); if (k >= 0 && k < 1) { const a = (sh.amp || 18) * (1 - k); c.x += Math.sin(t * 71) * a / c.z; c.y += Math.cos(t * 53) * a / c.z; c.roll += Math.sin(t * 40) * a * .02; } }
    return c;
  }
  function applyCam(g, c) { g.setTransform(1, 0, 0, 1, 0, 0); g.translate(W / 2, H / 2); g.rotate(rad(c.roll || 0)); g.scale(c.z, c.z); g.translate(-c.x, -c.y); }
  function worldToScreen(c, x, y) { const dx = (x - c.x) * c.z, dy = (y - c.y) * c.z, r = rad(c.roll || 0); return [W / 2 + dx * Math.cos(r) - dy * Math.sin(r), H / 2 + dx * Math.sin(r) + dy * Math.cos(r)]; }

  // ---------- props ----------
  function specOf(p) { return typeof p === 'string' ? { name: p } : p; }
  function propDraw(g, prop, geo, side, t) {
    const sp = specOf(prop); const fn = PROPS[sp.name]; if (!fn) return;
    g.save();
    if (geo) {
      g.translate(geo.hx, geo.hy);
      if (sp.orient === 'arm') g.rotate(geo.ang - Math.PI / 2);
      g.translate((sp.dx || 0) * (side || 1), sp.dy || 0);
      if (sp.mirror && side > 0) g.scale(-1, 1);
    }
    const s = sp.s || 1; g.scale(s, s);
    fn(g, sp, t);
    g.restore();
  }
  function paramAt(pk, t) { // [[t,v],...] linear
    if (!Array.isArray(pk)) return pk;
    if (t <= pk[0][0]) return pk[0][1];
    for (let i = 1; i < pk.length; i++) if (t < pk[i][0]) { const a = pk[i - 1], b = pk[i]; return lerp(a[1], b[1], EASE[(b[2]) || 'inout']((t - a[0]) / (b[0] - a[0]))); }
    return pk[pk.length - 1][1];
  }
  function drawWorldProp(g, it, t) {
    if (it.t0 !== undefined && t < it.t0) return; if (it.t1 !== undefined && t > it.t1) return;
    const k = it.keys ? keyAt(it.keys, t, ['x', 'y', 's', 'rot', 'alpha']) : {};
    const x = k.x !== undefined ? k.x : (it.x || 0), y = k.y !== undefined ? k.y : (it.y || 0);
    const s = (k.s !== undefined ? k.s : (it.s || 1)) * (it.pop !== undefined ? EASE.back(clamp((t - it.pop) / .3, 0, 1)) : 1);
    const rot = k.rot !== undefined ? k.rot : (it.rot || 0), alpha = k.alpha !== undefined ? k.alpha : (it.alpha !== undefined ? it.alpha : 1);
    if (alpha <= 0 || s <= 0) return;
    const sp = Object.assign({}, it); delete sp.s; delete sp.rot; delete sp.x; delete sp.y;
    for (const [pn, pv] of Object.entries(it.pk || {})) sp[pn] = paramAt(pv, t);
    g.save(); g.globalAlpha *= alpha; g.translate(x, y); g.rotate(rad(rot)); g.scale(s * (it.flip ? -1 : 1), s);
    const fn = PROPS[it.name]; if (fn) fn(g, sp, t);
    g.restore();
  }

  // ---------- symbols above heads ----------
  function drawSym(g, sym, age, x, y, sc) {
    const k = EASE.back(clamp(age / .25, 0, 1)), fade = clamp((1.1 - age) / .2, 0, 1);
    g.save(); g.translate(x, y - age * 20); g.scale(k * sc, k * sc); g.globalAlpha *= fade;
    if (sym === '!') { otext(g, '!', 0, 0, 160, '#ff4d4d', { weight: 900, outline: 14 }); }
    else if (sym === '!!') { otext(g, '!!', 0, 0, 150, '#ff4d4d', { weight: 900, outline: 14 }); }
    else if (sym === '?') { otext(g, '?', 0, 0, 160, '#ffd23f', { weight: 900, outline: 14 }); }
    else if (sym === '?!') { otext(g, '?!', 0, 0, 150, '#ffd23f', { weight: 900, outline: 14 }); }
    else if (sym === 'anger') { for (let i = 0; i < 4; i++) { g.save(); g.rotate(i * Math.PI / 2); g.beginPath(); g.moveTo(10, 10); g.quadraticCurveTo(14, 40, 40, 44); g.lineWidth = 20; g.strokeStyle = INK; g.stroke(); g.lineWidth = 10; g.strokeStyle = '#ff4d4d'; g.stroke(); g.restore(); } }
    else if (sym === 'sweat') { for (const dx of [-30, 30]) { g.beginPath(); g.moveTo(dx, -40); g.quadraticCurveTo(dx + 26, 10, dx, 16); g.quadraticCurveTo(dx - 26, 10, dx, -40); fs(g, '#8fd3ff', 5); } }
    else if (sym === 'idea') { circ(g, 0, 0, 50, '#ffe66b', 6); g.beginPath(); rr(g, -22, 44, 44, 30, 6); fs(g, '#b9c3cf', 5); for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; line(g, [Math.cos(a) * 70, Math.sin(a) * 70, Math.cos(a) * 95, Math.sin(a) * 95], 8, '#ffd23f'); } }
    else if (sym === 'heart') { g.beginPath(); g.moveTo(0, 40); g.bezierCurveTo(-80, -10, -40, -70, 0, -30); g.bezierCurveTo(40, -70, 80, -10, 0, 40); fs(g, '#ff5d7a', 6); }
    else if (sym === 'stars') { for (let i = 0; i < 3; i++) { const a = age * 6 + i * 2.1; g.save(); g.translate(Math.cos(a) * 90, Math.sin(a) * 26); g.beginPath(); for (let j = 0; j < 10; j++) { const r = j % 2 ? 12 : 28, b = -Math.PI / 2 + j * Math.PI / 5; g.lineTo(Math.cos(b) * r, Math.sin(b) * r); } g.closePath(); fs(g, '#ffd23f', 5); g.restore(); } }
    else if (sym === 'notes') { for (let i = 0; i < 2; i++) { g.save(); g.translate(i * 70 - 35, Math.sin(age * 6 + i) * 14); circ(g, -12, 30, 16, INK, 0); line(g, [2, 30, 2, -30, 28, -20], 7); g.restore(); } }
    else if (sym === 'zzz') { otext(g, 'Z', 0, 0, 70, '#8fb9ff', { weight: 900, outline: 10 }); otext(g, 'z', 50, -50, 50, '#8fb9ff', { weight: 900, outline: 8 }); }
    else if (sym === 'pow') { burst(g, 0, 0, 110, '#ffd23f'); otext(g, 'POC', 0, 0, 64, '#ff4d4d', { weight: 900, outline: 10 }); }
    g.restore();
  }
  function burst(g, x, y, r, col) { g.beginPath(); for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, R = i % 2 ? r * .62 : r; g.lineTo(x + Math.cos(a) * R, y + Math.sin(a) * R); } g.closePath(); fs(g, col, 6); }

  // ---------- one shot ----------
  function drawShot(g, shot, t) {
    const cam = camAt(shot, t);
    const set = SETS[shot.set && shot.set.name] || SETS.plain;
    const so = shot.set || {};
    // depth of field: background drawn apart and blurred on close shots (as in the references)
    let blur = shot.dof !== undefined ? shot.dof : clamp((cam.z - 1.35) * 7, 0, 9);
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#fff'; g.fillRect(0, 0, W, H);
    if (blur > .3) {
      const b = bgc.getContext('2d'); b.setTransform(1, 0, 0, 1, 0, 0); b.clearRect(0, 0, W, H);
      applyCam(b, cam); set.back(b, so, t);
      g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = `blur(${blur.toFixed(1)}px)`; g.drawImage(bgc, -20, -20, W + 40, H + 40); g.filter = 'none'; g.restore();
    } else { applyCam(g, cam); set.back(g, so, t); }
    applyCam(g, cam);
    // depth-sorted items
    const items = [];
    for (const it of shot.items || []) items.push(it);
    if (set.front) items.push({ kind: 'setfront', z: so.frontZ !== undefined ? so.frontZ : 900 });
    const heads = {};
    items.sort((a, b) => (a.z !== undefined ? a.z : (a.y || 0)) - (b.z !== undefined ? b.z : (b.y || 0)));
    for (const it of items) {
      if (it.kind === 'setfront') { set.front(g, so, t); continue; }
      if (it.kind === 'prop') { drawWorldProp(g, it, t); continue; }
      if (it.kind === 'actor') {
        const ap = apFor(it);
        const st = ANIM.actorAt(it, t, hash(String(it.id).length * 13 + (it.x || 0)) * 10);
        if (st.alpha <= 0 || st.s <= 0) continue;
        g.save(); g.globalAlpha *= st.alpha; g.translate(st.x, st.y); g.scale(st.s * (st.flip ? -1 : 1), st.s);
        RIG.drawCharacter(g, ap, st.pose, t, (gg, prop, geo, side, tt) => {
          const sp = specOf(prop); if (sp.snip === undefined && sp.name === 'scissors' && st.pose.snip !== undefined) sp.snip = true; propDraw(gg, sp, geo, side, tt);
        });
        g.restore();
        const bsz = (ap.kid ? .74 : (ap.bodyScale || 1)) * (ap.tall || 1), hh = ap.kid ? .9 : 1;
        const headY = st.y + (-(432 * bsz + 98 * hh) - 120 * hh + (st.pose.dy || 0)) * st.s;
        heads[it.id] = { x: st.x, y: headY, s: st.s };
        for (const sy of st.syms) drawSym(g, sy.sym, sy.age, st.x + 125 * st.s * (sy.sym === 'sweat' ? .2 : 1) * (ap.kid ? .9 : 1), headY + 40 * st.s, st.s * (ap.kid ? .9 : 1));
      }
    }
    // screen-space overlays
    g.setTransform(1, 0, 0, 1, 0, 0);
    for (const u of shot.ui || []) drawUI(g, u, t, cam, heads);
    for (const f of shot.fx || []) drawFX(g, f, t);
  }

  // ---------- UI (tags, bubbles, cards) ----------
  function popK(u, t) { const a = EASE.back(clamp((t - (u.t0 || 0)) / .28, 0, 1)); const b = u.t1 !== undefined ? clamp((u.t1 - t) / .15, 0, 1) : 1; return Math.min(a, b); }
  function drawUI(g, u, t, cam, heads) {
    if (u.t0 !== undefined && t < u.t0) return; if (u.t1 !== undefined && t > u.t1) return;
    const k = popK(u, t); if (k <= 0) return;
    let x = u.x !== undefined ? u.x : W / 2, y = u.y !== undefined ? u.y : 300;
    if (u.world) { const p = worldToScreen(cam, u.world[0], u.world[1]); x = p[0]; y = p[1]; }
    if (u.actor && heads[u.actor]) { const h = heads[u.actor]; const p = worldToScreen(cam, h.x + (u.ox || 0), h.y + (u.oy || -60)); x = p[0]; y = p[1]; }
    g.save(); g.translate(x, y); g.scale(k * (u.s || 1), k * (u.s || 1)); if (u.rot) g.rotate(rad(u.rot));
    if (u.kind === 'tag') { // r1-style tag: white plate, yellow outlined caps
      const size = u.size || 64; const w = textW(g, u.text, size, 900) + 80, h = size * 1.45;
      g.save(); g.rotate(rad(u.tilt !== undefined ? u.tilt : -3)); g.beginPath(); rr(g, -w / 2 + 8, -h / 2 + 10, w, h, 18); g.fillStyle = 'rgba(0,0,0,.18)'; g.fill();
      g.beginPath(); rr(g, -w / 2, -h / 2, w, h, 18); fs(g, u.bg || '#fffaf0', 6);
      otext(g, u.text, 0, 4, size, u.color || '#ffcf3a', { weight: 900, outline: 10 }); g.restore();
    } else if (u.kind === 'bubble') {
      const size = u.size || 54, lines = String(u.text).split('\n');
      const w = Math.max(...lines.map(l => textW(g, l, size, 800))) + 70, h = lines.length * size * 1.2 + 44;
      const tail = u.tail || 'down';
      g.beginPath(); rr(g, -w / 2, -h - 40, w, h, 34); fs(g, '#fff', 6);
      g.beginPath(); const tx = u.tailX || 0; g.moveTo(tx - 26, -44); g.lineTo(tx + (u.tailDir || -1) * 30, 4); g.lineTo(tx + 30, -44); g.fillStyle = '#fff'; g.fill();
      g.beginPath(); g.moveTo(tx - 26, -40); g.lineTo(tx + (u.tailDir || -1) * 30, 4); g.lineTo(tx + 30, -40); g.lineWidth = 6; g.strokeStyle = INK; g.stroke();
      g.fillStyle = '#fff'; g.fillRect(tx - 23, -48, 50, 10);
      lines.forEach((l, i) => otext(g, l, 0, -h - 40 + 22 + size * .6 + i * size * 1.2, size, u.color || '#24201f', { weight: 800 }));
    } else if (u.kind === 'prop') {
      const fn = PROPS[u.name]; const sp = Object.assign({}, u); for (const [pn, pv] of Object.entries(u.pk || {})) sp[pn] = paramAt(pv, t); delete sp.s; delete sp.rot;
      if (fn) fn(g, sp, t);
    } else if (u.kind === 'text') {
      otext(g, u.text, 0, 0, u.size || 90, u.color || '#fff', { weight: 900, outline: u.outline || 14, ocol: u.ocol });
    } else if (u.kind === 'arrow') {
      const L = u.len || 160; const bob = Math.sin(t * 8) * 10; g.rotate(rad(u.dir || 90)); g.translate(-bob, 0);
      poly(g, [-L, -18, -50, -18, -50, -46, 0, 0, -50, 46, -50, 18, -L, 18], u.color || '#ff4d4d', 7);
    } else if (u.kind === 'circle') {
      const p = clamp((t - (u.t0 || 0)) / .35, 0, 1); g.beginPath(); g.ellipse(0, 0, u.rx || 140, u.ry || 110, -.1, -Math.PI / 2, -Math.PI / 2 + p * Math.PI * 2.1); g.lineWidth = 12; g.strokeStyle = u.color || '#ff4d4d'; g.lineCap = 'round'; g.stroke();
    } else if (u.kind === 'sym') { drawSym(g, u.sym, t - u.t0, 0, 0, 1); }
    g.restore();
  }

  // ---------- full-screen effects ----------
  function drawFX(g, f, t) {
    if (f.t0 !== undefined && t < f.t0) return; if (f.t1 !== undefined && t > f.t1) return;
    const age = t - (f.t0 || 0);
    if (f.kind === 'flash') { const a = clamp(1 - age / (f.dur || .25), 0, 1) * (f.amt || .8); g.fillStyle = `rgba(255,255,255,${a})`; g.fillRect(0, 0, W, H); }
    else if (f.kind === 'lines') { // manga speed lines
      const r = rng(Math.floor(t * 15) + 3); g.save(); g.translate(f.x || W / 2, f.y || H * .45); g.fillStyle = f.color || 'rgba(255,255,255,.85)';
      for (let i = 0; i < 46; i++) { const a = r() * Math.PI * 2, r0 = 380 + r() * 220, w = 6 + r() * 14; g.beginPath(); g.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); g.lineTo(Math.cos(a + w / 900) * 1500, Math.sin(a + w / 900) * 1500); g.lineTo(Math.cos(a - w / 900) * 1500, Math.sin(a - w / 900) * 1500); g.closePath(); g.fill(); }
      g.restore(); }
    else if (f.kind === 'vignette') { const gr = g.createRadialGradient(W / 2, H / 2, H * .25, W / 2, H / 2, H * .75); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, f.color || 'rgba(0,0,0,.55)'); g.fillStyle = gr; g.fillRect(0, 0, W, H); }
    else if (f.kind === 'tint') { g.fillStyle = f.color || 'rgba(40,60,160,.25)'; g.fillRect(0, 0, W, H); }
    else if (f.kind === 'confetti' || f.kind === 'notes' || f.kind === 'hearts') {
      const r = rng(f.seed || 5); const n = f.n || 40;
      for (let i = 0; i < n; i++) { const x0 = r() * W, sp = 300 + r() * 400, y = ((r() * H + age * sp) % (H + 200)) - 100, x = x0 + Math.sin(age * 2 + i) * 40, rot = age * 3 + i;
        g.save(); g.translate(x, f.kind === 'notes' ? H - y : y); g.rotate(rot);
        if (f.kind === 'confetti') { g.fillStyle = ['#ff7a6b', '#ffd23f', '#58b368', '#4fa3e0', '#a77bd8'][i % 5]; g.fillRect(-10, -16, 20, 32); }
        else if (f.kind === 'notes') { g.rotate(-rot); g.globalAlpha = .9; circ(g, -10, 24, 14, '#fff', 4); line(g, [3, 24, 3, -26, 24, -18], 6, '#fff'); }
        else { g.rotate(-rot); g.beginPath(); g.moveTo(0, 22); g.bezierCurveTo(-40, -6, -20, -36, 0, -14); g.bezierCurveTo(20, -36, 40, -6, 0, 22); fs(g, '#ff5d7a', 4); }
        g.restore(); } }
    else if (f.kind === 'snow') { const r = rng(f.seed || 11); const n = f.n || 60; g.save(); g.globalAlpha = f.alpha || .9;
      for (let i = 0; i < n; i++) { const x0 = r() * W, sp = 80 + r() * 120, sz = 6 + r() * 10, y = ((r() * H + t * sp) % (H + 40)) - 20, x = x0 + Math.sin(t * 1.3 + i) * 30;
        g.beginPath(); g.arc(x, y, sz, 0, 7); g.fillStyle = '#fff'; g.fill(); } g.restore(); }
    else if (f.kind === 'rain') { const r = rng(f.seed || 13); const n = f.n || 90; g.save(); g.strokeStyle = 'rgba(200,225,255,.75)'; g.lineWidth = 5; g.lineCap = 'round';
      for (let i = 0; i < n; i++) { const x0 = r() * W, sp = 1400 + r() * 600, y = ((r() * H + t * sp) % (H + 80)) - 40; const sl = f.slant || 0, xx = sl ? ((x0 + t * sl * 30) % (W + 200)) - 100 : x0; g.beginPath(); g.moveTo(xx, y); g.lineTo(xx - 14 - sl, y + 60 - sl * .3); g.stroke(); } g.restore(); }
    else if (f.kind === 'bokeh') { const r = rng(9); g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 22; i++) { const x = r() * W, y = r() * H * .6, rr2 = 30 + r() * 60; g.fillStyle = ['rgba(255,210,90,.18)', 'rgba(255,120,140,.15)', 'rgba(120,200,255,.15)'][i % 3]; g.beginPath(); g.arc(x + Math.sin(t + i) * 10, y, rr2, 0, 7); g.fill(); } g.restore(); }
    else if (f.kind === 'card') { // full-screen colored card behind UI (used for graphic beats)
      g.fillStyle = f.color || '#2a3a6e'; g.globalAlpha = clamp(age / .15, 0, 1); g.fillRect(0, 0, W, H); g.globalAlpha = 1; }
  }

  // ---------- subtitles ----------
  function drawSubs(g, t) {
    const S = TL.subs; if (!S) return;
    const st = S.style || {};
    const grp = S.groups.find(q => t >= q.start && t < q.end); if (!grp) return;
    const words = grp.words.filter(w => !st.progressive || t >= w.start - .02);
    if (!words.length) return;
    const size = st.size || 62, y = (st.y || .6) * H, upper = st.upper;
    const age = t - grp.start, k = st.pop ? (.82 + .18 * EASE.back(clamp(age / .12, 0, 1))) : 1;
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.translate(W / 2, y); g.scale(k, k);
    g.font = `${st.weight || 700} ${size}px Poppins`; g.textBaseline = 'middle';
    const txt = words.map(w => upper ? w.w.toUpperCase() : w.w);
    const sp = g.measureText(' ').width;
    const widths = txt.map(s => g.measureText(s).width);
    let total = widths.reduce((a, b) => a + b, 0) + sp * (txt.length - 1);
    let x = -total / 2;
    txt.forEach((s, i) => {
      const hl = st.highlight && words[i].hl;
      g.textAlign = 'left';
      if (st.outline) { g.lineWidth = st.outline; g.strokeStyle = INK; g.lineJoin = 'round'; g.strokeText(s, x, 0); }
      if (st.shadow) { g.shadowColor = 'rgba(0,0,0,.75)'; g.shadowBlur = st.shadow; g.shadowOffsetY = 3; }
      g.fillStyle = hl ? (st.hlColor || '#ffcf3a') : (st.color || '#fff'); g.fillText(s, x, 0);
      g.shadowColor = 'transparent'; g.shadowBlur = 0; g.shadowOffsetY = 0;
      x += widths[i] + sp;
    });
    g.restore();
  }

  // ---------- frame ----------
  function shotIndexAt(t) { const S = TL.shots; for (let i = S.length - 1; i >= 0; i--) if (t >= S[i].start) return i; return 0; }
  function renderAt(t) {
    const i = shotIndexAt(t), sh = TL.shots[i], lt = t - sh.start;
    const tr = sh.trans || { type: 'cut' };
    const td = tr.dur || (tr.type === 'fade' ? .2 : tr.type === 'whip' ? .22 : .25);
    const A = off[0].getContext('2d');
    drawShot(A, sh, lt);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    if (i > 0 && tr.type !== 'cut' && lt < td) {
      const pv = TL.shots[i - 1], B = off[1].getContext('2d');
      drawShot(B, pv, t - pv.start);
      const k = EASE.inout(lt / td);
      if (tr.type === 'fade') { ctx.drawImage(off[1], 0, 0); ctx.globalAlpha = k; ctx.drawImage(off[0], 0, 0); ctx.globalAlpha = 1; }
      else if (tr.type === 'whip') { const d = tr.dir || -1; ctx.filter = `blur(${(Math.sin(k * Math.PI) * 16).toFixed(1)}px)`; ctx.drawImage(off[1], d * k * W, 0); ctx.drawImage(off[0], d * (k - 1) * W, 0); ctx.filter = 'none'; }
      else if (tr.type === 'zoom') { ctx.drawImage(off[0], 0, 0); ctx.save(); ctx.globalAlpha = 1 - k; ctx.translate(W / 2, H / 2); ctx.scale(1 + k * .6, 1 + k * .6); ctx.drawImage(off[1], -W / 2, -H / 2); ctx.restore(); }
      else if (tr.type === 'pop') { ctx.drawImage(off[1], 0, 0); ctx.save(); ctx.translate(W / 2, H / 2); const s = .7 + .3 * EASE.back(k); ctx.scale(s, s); ctx.globalAlpha = clamp(k * 2, 0, 1); ctx.drawImage(off[0], -W / 2, -H / 2); ctx.restore(); }
      else ctx.drawImage(off[0], 0, 0);
    } else ctx.drawImage(off[0], 0, 0);
    drawSubs(ctx, t);
  }

  window.IMGS = window.IMGS || {};
  window.setupTimeline = (tl) => { setup(tl); const srcs = new Set(); (function walk(o) { if (o && typeof o === 'object') { for (const k in o) { if (k === 'src' && typeof o[k] === 'string') srcs.add(o[k]); else walk(o[k]); } } })(tl);
    return Promise.all([...srcs].map(src => new Promise(res => { if (IMGS[src]) return res(); const im = new Image(); im.onload = () => { IMGS[src] = im; res(); }; im.onerror = () => { console.error('image failed ' + src); res(); }; im.src = src; }))); };
  window.renderAt = renderAt;
  window.grab = (q) => canvas.toDataURL('image/jpeg', q || .92);
  // single-shot preview helpers
  window.renderShotPreview = (shot, t) => { const A = off[0].getContext('2d'); drawShot(A, shot, t); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(off[0], 0, 0); };
  (function w() { if (window.fontsOk) window.engineReady = true; else setTimeout(w, 30); })();
})();
