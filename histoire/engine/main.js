// Timeline renderer: shots, camera & parallax, actors, transitions, header, captions, intro roulette.
'use strict';
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
let TL = null;            // timeline
let CAST = {};            // id -> look
window.CUSTOM = window.CUSTOM || {};

function amp(t) { if (!TL || !TL.amp) return 0; const i = Math.floor(t * TL.amp_fps); return TL.amp[clamp(i, 0, TL.amp.length - 1)] || 0; }

// ---------- camera ----------
function camAt(cam, lt, dur) {
  const c = cam || {};
  const from = Object.assign({ z: 1, x: 0, y: 0 }, c.from || {}), to = Object.assign({}, from, c.to || { z: from.z * 1.06 });
  if (c.keys) { // [[t,{z,x,y}],...]
    let a = c.keys[0], b = c.keys[c.keys.length - 1];
    for (let i = 0; i < c.keys.length - 1; i++) if (lt >= c.keys[i][0] && lt <= c.keys[i + 1][0]) { a = c.keys[i]; b = c.keys[i + 1]; break; }
    const k = a === b ? 1 : prog(lt, a[0], b[0] - a[0], c.ease || 'io'); const A = Object.assign({ z: 1, x: 0, y: 0 }, a[1]), B = Object.assign({}, A, b[1]);
    if (lt < c.keys[0][0]) return A;
    return { z: lerp(A.z, B.z, k), x: lerp(A.x, B.x, k), y: lerp(A.y, B.y, k) };
  }
  const k = prog(lt, c.t0 || 0, c.d || dur, c.ease || 'io');
  return { z: lerp(from.z, to.z, k), x: lerp(from.x, to.x, k), y: lerp(from.y, to.y, k) };
}
function makeLayer(cam) {
  return (d, fn) => {
    ctx.save();
    const z = 1 + (cam.z - 1) * (0.3 + 0.7 * d);
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2 - cam.x * (0.25 + 0.75 * d), -H / 2 - cam.y * (0.25 + 0.75 * d));
    fn(); ctx.restore();
  };
}

// ---------- actors ----------
function actorState(a, lt, gt) {
  const st = Object.assign({ x: 540, y: 1500, s: 1, face: 'neutral', action: 'idle', turn: 0 }, a);
  let actStart = 0;
  for (const [tt, ch] of (a.acts || [])) if (lt >= tt) { if (ch.action && ch.action !== st.action) actStart = tt; Object.assign(st, ch); }
  st.at = lt - actStart;
  if (a.path && a.path.length) {
    const P = a.path; let i = 0; while (i < P.length - 1 && lt > P[i + 1][0]) i++;
    const A = P[i], B = P[Math.min(i + 1, P.length - 1)];
    const k = A === B || lt <= A[0] ? (lt <= A[0] ? 0 : 1) : prog(lt, A[0], B[0] - A[0], a.pathEase || 'lin');
    st.x = lerp(A[1], B[1], k); st.y = lerp(A[2] ?? st.y, B[2] ?? st.y, k);
    const moving = lt > A[0] && lt < B[0] && (B[1] !== A[1] || (B[2] ?? 0) !== (A[2] ?? 0));
    if (moving && !(a.acts || []).some(([tt, ch]) => ch.action && tt <= lt && tt >= A[0])) {
      st.action = a.moveAction || 'walk'; st.at = lt;
      if (B[1] !== A[1] && a.autoTurn !== false) { st.turn = B[1] > A[1] ? 0.55 : -0.55; st.lookX = st.turn; }
    }
  }
  if (a.enter) {
    const e = typeof a.enter === 'string' ? { type: a.enter } : a.enter, t0 = e.t0 || 0, d = e.d || 0.35;
    if (lt < t0) return null;
    const k = prog(lt, t0, d, e.type === 'pop' ? 'back' : 'out3');
    if (e.type === 'pop') st.s *= k;
    if (e.type === 'left') st.x = lerp(-300, st.x, k);
    if (e.type === 'right') st.x = lerp(W + 300, st.x, k);
    if (e.type === 'up') st.y = lerp(st.y + 700, st.y, k);
    if (e.type === 'down') st.y = lerp(st.y - 1400, st.y, prog(lt, t0, d, 'back'));
    if (e.type === 'fade') st.alpha = k;
  }
  if (a.exit) { const e = a.exit; if (lt > e.t0) { const k = prog(lt, e.t0, e.d || 0.35, 'in'); if (e.type === 'fade') st.alpha = 1 - k; if (e.type === 'left') st.x = lerp(st.x, -350, k); if (e.type === 'right') st.x = lerp(st.x, W + 350, k); if (e.type === 'down') st.y = lerp(st.y, st.y + 900, k); } }
  if (a.talk) { const on = a.talk === true || (lt >= a.talk[0] && lt <= a.talk[1]); st.talk = on ? clamp(amp(gt) * 1.25, 0, 1) : 0; } else st.talk = st.talk === true ? clamp(amp(gt) * 1.25, 0, 1) : 0;
  st.blink = a.noBlink ? 0 : blinkAt(gt, (a.seed || 0) + (a.id || '').length * 7);
  st.t = gt; st.seed = a.seed || (a.id || '').length;
  return st;
}
function drawActors(list, lt, gt) {
  const states = [];
  for (const a of list || []) { const st = actorState(a, lt, gt); if (st) states.push([a, st]); }
  states.sort((p, q) => (p[0].z || 0) - (q[0].z || 0) || p[1].y - q[1].y);
  for (const [a, st] of states) {
    const look = CAST[a.id] || a.look; if (!look) continue;
    ctx.save(); if (a.filter) ctx.filter = a.filter;
    if (a.silhouette) ctx.filter = 'brightness(0)';
    drawChar(ctx, look, st); ctx.restore();
  }
}
function drawCrowd(p, gt) {
  const looks = (p.looks || TL.extras || []).map(id => CAST[id]).filter(Boolean);
  drawCrowdFaces(ctx, p.rows, gt, looks);
}

// ---------- roulette intro ----------
function drawRoulette(s, lt, gt) {
  const o = s.roulette, cw = 300, gap = 40, step = cw + gap;
  const N = o.cards.length, spin = o.spin || 3.0, total = (o.turns || 2) * N * step + o.winner * step;
  const k = clamp(lt / spin, 0, 1), off = total * (1 - Math.pow(1 - k, 3));
  text(ctx, o.title1 || 'ROULETTE', 540, 300, { size: 52, font: F_UI, weight: 800, color: '#ffffff', spacing: 2 });
  text(ctx, o.title2 || "DE L'HISTOIRE", 540, 360, { size: 52, font: F_UI, weight: 800, color: '#e0262b', spacing: 2 });
  const cy = 900;
  for (let i = -3; i <= 3; i++) {
    const pos = off / step, base = Math.floor(pos) + i, frac = pos - Math.floor(pos);
    const idx = ((base % N) + N) % N, x = 540 + (i - frac) * step;
    const dist = Math.abs(x - 540) / step, lit = clamp(1 - dist * 1.2, 0, 1), won = k >= 1 && idx === o.winner && Math.abs(x - 540) < 5;
    ctx.save(); ctx.translate(x, cy); const sc = 0.86 + 0.14 * lit; ctx.scale(sc, sc);
    rr(ctx, -cw / 2, -260, cw, 520, 18); ctx.fillStyle = won ? '#3a0c0e' : '#151112'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = won ? '#e0262b' : '#3a2d2c'; ctx.stroke();
    ctx.save(); rr(ctx, -cw / 2, -260, cw, 520, 18); ctx.clip();
    ctx.filter = `brightness(${0.32 + 0.68 * lit}) saturate(${0.4 + 0.6 * lit})`;
    const look = CAST[o.cards[idx]]; if (look) drawChar(ctx, look, { x: 0, y: 250, s: 0.62, face: idx === o.winner ? 'smug' : (o.faces?.[idx] || 'stern'), t: gt, action: 'idle', blink: blinkAt(gt, idx * 9), noShadow: true });
    ctx.filter = 'none'; ctx.restore();
    drawPill(ctx, idx === o.winner && k >= 1 ? o.name : '???', 0, -300, { size: 22, bg: won ? '#c8262b' : '#1d1a19' });
    ctx.restore();
  }
  ctx.fillStyle = 'rgba(0,0,0,0.0)';
  // needle
  ctx.save(); ctx.shadowColor = '#f2c94c'; ctx.shadowBlur = 24; limb(ctx, [[540, 560], [540, 1220]], 8, '#f2c94c', 0); ctx.restore();
  poly(ctx, [[510, 540], [570, 540], [540, 590]], '#f2c94c', 4);
  drawPill(ctx, o.question || 'QUI DIRIGE TA VIE ?', 540, 1215, { size: 26, bg: '#1d1a19' });
  // dots
  if (!o.noDots) for (let i = 0; i < N; i++) circle(ctx, 540 - (N - 1) * 18 + i * 36, 1400, 8, i === Math.round(off / step) % N ? '#e0262b' : '#4a3d3c', 0);
}
function drawReveal(s, lt, gt) {
  const o = s.reveal, look = CAST[o.id];
  // target lock phase then title
  const lock = o.lock || 0.9;
  if (lt < lock) {
    const k = prog(lt, 0, 0.35, 'out3');
    rr(ctx, 540 - 230, 420, 460, 900, 24); ctx.fillStyle = '#2a0709'; ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = '#e0262b'; ctx.stroke();
    ctx.save(); rr(ctx, 540 - 230, 420, 460, 900, 24); ctx.clip(); drawChar(ctx, look, { x: 540, y: 1300, s: 1.05, face: 'evil', redEyes: true, t: gt, action: 'idle', blink: 0, noShadow: true }); ctx.restore();
    const r = lerp(420, 190, k), rot = lt * 3;
    ctx.save(); ctx.translate(540, 700); ctx.rotate(rot); ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.stroke(); ctx.strokeStyle = '#e0262b'; ctx.lineWidth = 6;
    for (let i = 0; i < 4; i++) { ctx.rotate(Math.PI / 2); ctx.beginPath(); ctx.moveTo(r - 50, 0); ctx.lineTo(r + 40, 0); ctx.stroke(); } ctx.restore();
    drawPill(ctx, o.name, 540, 380, { size: 30 });
    if (lt > lock - 0.25) { ctx.fillStyle = `rgba(255,40,40,${prog(lt, lock - 0.25, 0.25, 'in') * 0.7})`; ctx.fillRect(0, 0, W, H); }
    return;
  }
  const t2 = lt - lock;
  const k = prog(t2, 0, 0.4, 'back');
  if (o.flag) { ctx.save(); popScale(ctx, 540, (o.flagY || 270) + 60, prog(t2, 0.5, 0.3, 'back')); if (o.flag === true || o.flag === 'ussr') ussrFlag(ctx, 440, o.flagY || 270, 200, gt); else flagTri(ctx, 450, o.flagY || 270, 180, FLAGS[o.flag], gt, false); ctx.restore(); }
  ctx.save(); popScale(ctx, 540, 1200, k);
  drawChar(ctx, look, { x: 540, y: o.y || 1480, s: o.s || 1.45, face: 'evil', redEyes: true, t: gt, action: o.action || 'idle', blink: 0, at: t2 });
  ctx.restore();
  const tk = prog(t2, 0.15, 0.3, 'back');
  ctx.save(); popScale(ctx, 540, (o.nameY || 470) + 50, tk);
  text(ctx, o.first, 540, o.nameY || 470, { size: 78, color: '#fff', stroke: 10, shadow: 8 });
  text(ctx, o.last, 540, (o.nameY || 470) + 92, { size: fitSize(ctx, o.last, 900, 96), color: '#e0262b', stroke: 10, shadow: 8 });
  ctx.restore();
  if (t2 > 0.45) { const a = prog(t2, 0.45, 0.25, 'out'); ctx.save(); ctx.globalAlpha = a; text(ctx, o.from, 540, (o.nameY || 470) + 166, { size: 30, font: F_UI, weight: 800, color: '#fff', stroke: 7, spacing: 4 }); ctx.restore(); }
}

// ---------- overlays ----------
function drawHeader(h, lt) {
  if (!h) return;
  const y = 196;
  drawPill(ctx, h.series, 540, y, { size: 22, bg: 'rgba(24,19,18,0.92)', spacing: 2 });
  let yy = y + 50;
  for (const c of [h.date, h.place]) { if (!c) continue; drawPill(ctx, c, 540, yy, { size: 17, bg: 'rgba(24,19,18,0.85)', spacing: 2 }); yy += 40; }
}
function drawCaption(gt) {
  const C = TL.captions || []; const st = TL.capStyle || {};
  const g = C.find(c => gt >= c.t0 && gt < c.t1); if (!g) return;
  const lt = gt - g.t0, size0 = st.size || 64, y = st.y || 1572;
  const sc = lt < 0.07 ? lerp(0.82, 1.07, lt / 0.07) : lt < 0.14 ? lerp(1.07, 1, (lt - 0.07) / 0.07) : 1;
  const words = g.words.map(w => ({ s: w.w.toUpperCase(), red: w.red, t0: w.t0 }));
  font(ctx, size0, F_CAP, 700); const sp = ctx.measureText(' ').width;
  let total = words.reduce((a, w) => a + ctx.measureText(w.s).width, 0) + sp * (words.length - 1);
  const maxW = st.maxW || 860, size = total > maxW ? size0 * maxW / total : size0; total = Math.min(total, maxW);
  ctx.save(); ctx.translate(540, y); ctx.scale(sc, sc);
  font(ctx, size, F_CAP, 700); let x = -total / 2; const spS = ctx.measureText(' ').width;
  for (const w of words) {
    const ww = ctx.measureText(w.s).width;
    text(ctx, w.s, x + ww / 2, 0, { size, color: w.red ? (st.red || '#ff3b3f') : '#ffffff', stroke: st.stroke || 9, shadow: 5 });
    x += ww + spS;
  }
  ctx.restore();
}
function vignette(strength = 0.35, col = '0,0,0') { const g = ctx.createRadialGradient(540, 900, 500, 540, 960, 1250); g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},${strength})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }

function applyFx(s, lt, phase) {
  for (const f of s.fx || []) {
    const t0 = f.t || 0;
    if (phase === 'post') {
      if (f.type === 'flash' && lt >= t0 && lt < t0 + 0.3) { ctx.fillStyle = `rgba(255,255,255,${0.85 * (1 - (lt - t0) / 0.3)})`; ctx.fillRect(0, 0, W, H); }
      if (f.type === 'redflash' && lt >= t0 && lt < t0 + 0.45) { ctx.fillStyle = `rgba(220,30,30,${0.5 * (1 - (lt - t0) / 0.45)})`; ctx.fillRect(0, 0, W, H); }
      if (f.type === 'tint') { ctx.fillStyle = f.color; ctx.fillRect(0, 0, W, H); }
      if (f.type === 'vignette') vignette(f.strength || 0.55, f.col || '0,0,0');
      if (f.type === 'darken' && lt >= t0) { ctx.fillStyle = `rgba(0,0,0,${(f.to || 0.6) * prog(lt, t0, f.d || 0.6, 'io')})`; ctx.fillRect(0, 0, W, H); }
      if (f.type === 'spot') { const g = ctx.createRadialGradient(f.x, f.y, f.r * 0.6, f.x, f.y, f.r * 1.6); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${f.a || 0.75})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
    }
  }
}
function shakeAt(s, lt) {
  let dx = 0, dy = 0;
  for (const f of s.fx || []) if (f.type === 'shake' && lt >= (f.t || 0) && lt < (f.t || 0) + (f.d || 0.4)) { const a = (f.amp || 18) * (1 - (lt - (f.t || 0)) / (f.d || 0.4)); dx += noise1(lt * 40, 1) * a; dy += noise1(lt * 40, 2) * a; }
  return [dx, dy];
}

// ---------- frame ----------
function renderShot(s, lt, gt) {
  const dur = s.t1 - s.t0;
  const cam = camAt(s.cam, lt, dur);
  // transition-in camera tweaks
  const tr = s.trans || 'cut'; let extraZ = 1, tx = 0, ty = 0;
  if (tr === 'punch') extraZ = lerp(1.16, 1, prog(lt, 0, 0.22, 'out3'));
  if (tr === 'zoomout') extraZ = lerp(1.35, 1, prog(lt, 0, 0.35, 'out3'));
  if (tr === 'whip') tx = lerp(420, 0, prog(lt, 0, 0.2, 'out3'));
  if (tr === 'whipL') tx = lerp(-420, 0, prog(lt, 0, 0.2, 'out3'));
  if (tr === 'drop') ty = lerp(-260, 0, prog(lt, 0, 0.3, 'back'));
  if (tr === 'rise') ty = lerp(300, 0, prog(lt, 0, 0.25, 'out3'));
  const [sx, sy] = shakeAt(s, lt);
  if (s.handheld !== false) { tx += noise1(gt * 0.7, 5) * 4; ty += noise1(gt * 0.6, 6) * 4; }
  cam.z *= extraZ; cam.x -= tx + sx; cam.y -= ty + sy; cam.y += (s.lift ?? TL.lift ?? 0);
  const layer = makeLayer(cam);
  ctx.save();
  if ((tr === 'whip' || tr === 'whipL') && lt < 0.2) ctx.filter = `blur(${(1 - lt / 0.2) * 14}px)`;
  const scene = SCENES[s.bg] || SCENES.dark;
  scene(ctx, Object.assign({ t0: s.t0 }, s.bgOpts || {}), gt, layer);
  layer(s.propDepth ?? 1, () => {
    drawPropsFor(ctx, s.propsBack, lt);
    for (const c of s.crowds || []) drawCrowd(c, gt);
    drawActors(s.actors, lt, gt);
    drawPropsFor(ctx, s.props, lt);
  });
  if (s.roulette) drawRoulette(s, lt, gt);
  if (s.reveal) drawReveal(s, lt, gt);
  ctx.filter = 'none';
  drawPropsFor(ctx, s.overlay, lt);  // screen-space (counters, titles)
  ctx.restore();
  applyFx(s, lt, 'post');
  if (tr === 'fade' && lt < 0.3) { ctx.fillStyle = `rgba(10,6,6,${0.6 * (1 - lt / 0.3)})`; ctx.fillRect(0, 0, W, H); }
  if (tr === 'flash' && lt < 0.18) { ctx.fillStyle = `rgba(255,255,255,${0.9 * (1 - lt / 0.18)})`; ctx.fillRect(0, 0, W, H); }
  if (tr === 'glitch' && lt < 0.22) {
    const R = rng(Math.floor(lt * 60) + 3);
    for (let i = 0; i < 9; i++) { const y = R() * H, h = 30 + R() * 140, dx = (R() - 0.5) * 120; ctx.drawImage(canvas, 0, y, W, h, dx, y, W, h); }
    ctx.fillStyle = `rgba(230,30,40,${0.25 * (1 - lt / 0.22)})`; ctx.fillRect(0, 0, W, H);
  }
}

window.setup = (tl) => { TL = tl; CAST = tl.cast; return true; };
window.renderFrame = (i) => {
  const gt = i / FPS;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = 'none'; ctx.globalAlpha = 1;
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  let s = TL.shots.find(x => gt >= x.t0 && gt < x.t1) || TL.shots[TL.shots.length - 1];
  renderShot(s, gt - s.t0, gt);
  vignette(s.vig ?? 0.32);
  if (!s.noHeader) drawHeader(s.header, gt - s.t0);
  if (!s.noCaption) drawCaption(gt);
};
window.grab = (q = 0.92) => canvas.toDataURL('image/jpeg', q);
window.engineReady = true;
