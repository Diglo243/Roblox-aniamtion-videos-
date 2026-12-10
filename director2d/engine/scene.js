// Timeline runtime: shots, camera, depth sorting, transitions, screen effects, captions.
'use strict';
let TL = null, CAST = {}; let CUR_ZOOM = 1;
const main = document.getElementById('c');
const ctx = main.getContext('2d');
const bufA = document.createElement('canvas'); bufA.width = W; bufA.height = H;
const bufB = document.createElement('canvas'); bufB.width = W; bufB.height = H;
const bgBuf = document.createElement('canvas'); bgBuf.width = W; bgBuf.height = H;

function loadTimeline(tl) {
  TL = tl; CAST = {};
  let i = 0; for (const k of Object.keys(tl.cast)) { CAST[k] = tl.cast[k]; i++; }
  tl.shots.forEach((s, si) => (s.actors || []).forEach((a, ai) => { a._seed = (hashStr(a.id) % 97) / 7 + ai * 0.37 + si * 0.11; }));
}
function hashStr(s) { let h = 7; for (const ch of String(s)) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return h; }

function camAt(shot, lt) {
  let cam = shot.cam || [0, -150, 1];
  let v;
  if (Array.isArray(cam[0])) v = track(cam, lt, ease);
  else { const push = shot.push === undefined ? 0.05 : shot.push; const u = lt / Math.max(0.1, shot.t1 - shot.t0); v = [cam[0] + (shot.drift || 0) * u, cam[1], cam[2] * (1 + push * smooth(Math.min(1.2, u)))]; }
  let [x, y, z] = v;
  // DA v2: every cut lands with a small zoom "pop" (snappy edit like the references)
  const cp = shot.cutPop !== undefined ? shot.cutPop : (TL.cutPop || 0);
  if (cp && lt < 0.32) z *= 1 + cp * (1 - easeOut(lt / 0.32));
  for (const f of shot.fx || []) {
    if (f.type === 'punch' && lt >= f.at) { const k = (lt - f.at) / 0.35; if (k < 1) z *= 1 + (f.amt || 0.12) * Math.sin(Math.min(1, k * 2.5) * Math.PI * 0.5) * (1 - easeIn(k)); }
    if (f.type === 'shake' && lt >= f.from && lt < f.to) { const a = f.amt || 12; x += Math.sin(lt * 61) * a; y += Math.cos(lt * 53) * a; }
  }
  return [x, y, z];
}
function applyCam(c, cam) { c.setTransform(1, 0, 0, 1, 0, 0); c.translate(W / 2, H / 2); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1]); }

function actorPos(a, lt) {
  if (a.path) { const p = track(a.path, lt, a.pathEase === 'linear' ? (u) => u : smooth); return p; }
  return [a.x || 0, a.y || 0];
}
function walkState(a, lt) {
  if (!a.path) return { moving: 0, phase: 0 };
  const dt = 0.04; const p0 = actorPos(a, lt - dt), p1 = actorPos(a, lt + dt);
  const v = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / (2 * dt);
  let dist = 0; let prev = actorPos(a, 0);
  for (let u = 0.04; u <= lt; u += 0.04) { const q = actorPos(a, u); dist += Math.hypot(q[0] - prev[0], q[1] - prev[1]); prev = q; }
  return { moving: clamp01(v / 90), phase: dist / (55 * (a.s || 1)) * Math.PI, dir: Math.sign(p1[0] - p0[0]) };
}
function popScale(item, lt) {
  let k = 1;
  if (item.in !== undefined) { if (lt < item.in) return 0; k = backOut((lt - item.in) / 0.32); }
  if (item.out !== undefined && lt >= item.out) { k *= 1 - easeIn((lt - item.out) / 0.2); if (lt - item.out > 0.2) return 0; }
  return k;
}
function headPoint(a, app) { const A = AGES[app.age || 'adult']; const h = charHeight(app); return [0, -h + A.R * 0.9]; }

function drawItem(c, it, shot, lt) {
  const k = popScale(it, lt); if (k <= 0) return;
  c.save();
  let [x, y] = it.path ? track(it.path, lt, smooth) : [it.x || 0, it.y || 0];
  if (it.attach) { // follow an actor's head
    const a = (shot.actors || []).find(q => q.id === it.attach || q.key === it.attach);
    if (a) { const app = Object.assign({}, CAST[a.id] || {}, a.app || {}); const p = actorPos(a, lt); const s = a.s || 1; const hp = headPoint(a, app); x = p[0] + (hp[0] + (it.dx || 0)) * s; y = p[1] + (hp[1] + (it.dy || -260)) * s; }
  }
  if (it.float) y += Math.sin(lt * (it.floatSpeed || 3) + (it.seed || x * 0.01)) * it.float;
  c.translate(x, y); if (it.rot) c.rotate(it.rot);
  if (it.wob) c.rotate(Math.sin(lt * (it.wobSpeed || 4) + (it.seed || 0)) * it.wob);
  if (it.spin) c.rotate(lt * it.spin);
  let s = (it.s || 1) * k;
  // overlays (bubbles, texts, symbols) keep a constant on-screen size whatever the camera zoom
  if (['bubble', 'text', 'haha', 'sym', 'tag', 'battery', 'thought', 'gauge', 'num', 'flagcard', 'icon'].includes(it.type) && !it.world) s *= (it.type === 'sym' ? 1.4 : it.type === 'bubble' ? 1.4 : it.type === 'icon' ? 2.0 : 1) / CUR_ZOOM;
  c.scale(s * (it.flip ? -1 : 1), s);
  const t = lt - (it.in || 0);
  switch (it.type) {
    case 'cake': drawCake(c, Object.assign({}, it, { textProgress: it.writeAt !== undefined ? clamp01((lt - it.writeAt) / (it.writeDur || 1.4)) : 1, out: it.out_candles }), lt); break;
    case 'calendar': drawCalendar(c, Object.assign({}, it, { markAt: it.markAt }), lt); break;
    case 'bubble': drawBubble(c, it, t); break;
    case 'sym': drawSymbol(c, it.kind, t, it.size || 100, it.color); break;
    case 'rays': drawRays(c, t, it.r0, it.r1, it.n, it.color); break;
    case 'balloon': drawBalloon(c, 0, 0, it.color || '#ff5d8f', lt, it.seed || 0); break;
    case 'garland': drawGarland(c, it.x0 || -500, it.x1 || 500, 0, it.sag || 50, lt); break;
    case 'text': text(c, it.text, 0, 0, it.size || 90, it.color || '#fff', { outline: it.outline === undefined ? 12 : it.outline, weight: 900, rot: it.trot }); break;
    case 'haha': { const w = Math.sin(t * 12) * 0.08; c.rotate(w); text(c, it.text || 'HA HA !', 0, 0, it.size || 110, it.color || '#ffd23f', { outline: 14, weight: 900 }); break; }
    case 'gift': rect(c, -70, -140, 140, 140, 10, it.color || '#5ec8ff', 6); rect(c, -14, -140, 28, 140, 0, '#ffd23f', 5); ell(c, -30, -150, 30, 18, '#ffd23f', 5); ell(c, 30, -150, 30, 18, '#ffd23f', 5); break;
    case 'card': { c.font = '900 46px Poppins'; const cw = Math.max(220, c.measureText(it.text || '').width + 60); rect(c, -cw / 2, -150, cw, 150, 12, it.color || '#ffe36e', 6); text(c, it.text || '', 0, -75, 46, '#d94680', { weight: 900 }); break; }
    case 'bottle': rect(c, -32, -150, 64, 130, 20, '#e8f6ff', 6); rect(c, -32, -110, 64, 60, 0, '#ffd1e6', 0); rect(c, -32, -150, 64, 130, 20, null, 6); rect(c, -22, -180, 44, 34, 10, '#ff9ec4', 5); ell(c, 0, -190, 12, 14, '#ffc48a', 5); break;
    case 'tag': drawTag(c, it, t); break;
    case 'battery': drawBattery(c, it, t, lt); break;
    case 'bigclock': drawBigClock(c, it, t); break;
    case 'thought': drawThought(c, it, t); break;
    case 'phonebuzz': drawPhoneBuzz(c, it, t); break;
    case 'whiteboard': drawWhiteboard(c, it, t); break;
    case 'gauge': drawGauge(c, it, t, lt); break;
    case 'glass': drawGlass(c, it, t, lt); break;
    case 'crowdgrid': drawCrowdGrid(c, it, t, lt); break;
    case 'days': drawDays(c, it, t, lt); break;
    case 'backpack': drawBackpack(c, it); break;
    case 'door': drawDoor(c, it, t, lt); break;
    case 'timeline': drawTimeline(c, it, t, lt); break;
    case 'screen': drawScreen(c, it, t, lt); break;
    case 'chat': drawChat(c, it, t, lt); break;
    case 'num': drawNum(c, it, t); break;
    case 'flagpole': drawFlagPole(c, it, lt); break;
    case 'wallflag': drawWallFlag(c, it, lt); break;
    case 'icon': drawIcon(c, it.kind, t, it.size || 160, it.color); break;
    case 'flagcard': { const w = it.w || 300, h = w * 0.66; c.rotate(Math.sin(lt * 2) * 0.03); rect(c, -w / 2 - 10, -h / 2 - 10, w + 20, h + 20, 14, '#ffffff', 6); drawWavingFlag(c, it.country || 'cd', -w / 2, -h / 2, w, h, lt, 6, 24); break; }
    case 'bucket': rect(c, -60, -110, 120, 110, 14, it.color || '#2f6db5', 6); ell(c, 0, -110, 62, 16, shade(it.color || '#2f6db5', -0.3), 5); c.beginPath(); c.arc(0, -110, 60, Math.PI, 0); c.lineWidth = 6; c.strokeStyle = OL; c.stroke(); for (let i = 0; i < 3; i++) { const k = (lt * 0.5 + i / 3) % 1; ell(c, -30 + i * 30, -140 - k * 80, 12 * (1 - k * 0.5), 12 * (1 - k * 0.5), 'rgba(255,255,255,0.8)', 3); } break;
    case 'suitcase': rect(c, -90, -150, 180, 150, 18, it.color || '#ff7a1a', 6); rect(c, -36, -186, 72, 40, 12, null, 6); line(c, [[-50, -150], [-50, 0]], 5); line(c, [[50, -150], [50, 0]], 5); ell(c, -60, 4, 12, 12, '#2b2b3a', 4); ell(c, 60, 4, 12, 12, '#2b2b3a', 4); break;
    case 'pacifier': ell(c, 0, 0, 40, 30, '#7fd0ff', 5); ell(c, 0, 0, 16, 16, '#ffffff', 4); break;
    default: drawFurniture(c, it.type, it, lt);
  }
  c.restore();
}

function drawActor(c, a, shot, lt) {
  const k = popScale(a, lt); if (k <= 0) return;
  const app = Object.assign({}, CAST[a.id] || {}, a.app || {});
  const p = actorPos(a, lt); const wk = walkState(a, lt);
  c.save(); c.translate(p[0], p[1]);
  if (a.tremble && inWindows(a.tremble, lt)) c.translate(Math.sin(lt * 70) * 5, Math.cos(lt * 57) * 3); if (a.rot) c.rotate(a.rot);
  const s = (a.s || 1) * k; c.scale(s * (a.flip ? -1 : 1), s);
  // auto look direction while walking
  const a2 = Object.assign({}, a);
  if (wk.moving > 0.2 && a.look === undefined) a2.look = wk.dir * 0.6 * (a.flip ? -1 : 1);
  drawCharacter(c, a2, app, lt, { walk: wk });
  c.restore();
}

function renderShot(c, shot, lt) {
  const cam = camAt(shot, lt); CUR_ZOOM = cam[2];
  // background (optionally blurred: depth of field on close-ups)
  const blur = shot.blur || 0;
  if (blur > 0) {
    const b = bgBuf.getContext('2d'); applyCam(b, cam); drawSet(b, shot.set, shot.setOpts, lt); b.setTransform(1, 0, 0, 1, 0, 0);
    c.setTransform(1, 0, 0, 1, 0, 0); c.filter = `blur(${blur}px)`; c.drawImage(bgBuf, -20, -20, W + 40, H + 40); c.filter = 'none';
    applyCam(c, cam);
  } else { applyCam(c, cam); drawSet(c, shot.set, shot.setOpts, lt); }
  // depth sorted items
  const items = [];
  for (const a of shot.actors || []) items.push({ z: a.z !== undefined ? a.z : actorPos(a, lt)[1], f: () => drawActor(c, a, shot, lt) });
  for (const it of shot.props || []) items.push({ z: it.z !== undefined ? it.z : (it.attach ? 1e5 : (it.y || 0)), f: () => drawItem(c, it, shot, lt) });
  items.sort((p, q) => p.z - q.z);
  for (const it of items) it.f();
  for (const f of shot.fx || []) if (f.type === 'ring' && lt >= f.at && lt < f.at + 0.45) { // impact shockwave
    const k = (lt - f.at) / 0.45; c.save(); c.globalAlpha = 1 - k; c.lineWidth = 22 * (1 - k) + 4; c.strokeStyle = f.color || '#ffffff';
    c.beginPath(); c.arc(f.x || 0, f.y || -300, 60 + (f.r || 420) * easeOut(k), 0, Math.PI * 2); c.stroke(); c.restore(); }
  for (const f of shot.fx || []) if (f.type === 'confetti' && lt >= (f.from || 0)) drawConfetti(c, lt - (f.from || 0) + 2, f.seed || 1, [cam[0] - 700, cam[1] - 1100, 1400, 2200], f.n || 80);
  // screen space fx
  c.setTransform(1, 0, 0, 1, 0, 0);
  for (const f of shot.fx || []) {
    if (f.type === 'memory' && lt >= (f.from || 0)) { // flashback look: warm tint + rounded white frame
      c.fillStyle = 'rgba(255,214,150,0.22)'; c.fillRect(0, 0, W, H);
      c.save(); c.lineWidth = 40; c.strokeStyle = '#fffaf0'; c.beginPath(); rrPath(c, 20, 20, W - 40, H - 40, 50); c.stroke(); c.lineWidth = 6; c.strokeStyle = OL; c.beginPath(); rrPath(c, 40, 40, W - 80, H - 80, 36); c.stroke(); c.restore(); }
    if (f.type === 'flash' && lt >= f.at && lt < f.at + 0.25) { c.fillStyle = `rgba(255,255,255,${0.8 * (1 - (lt - f.at) / 0.25)})`; c.fillRect(0, 0, W, H); }
    if (f.type === 'vignette') { const g = c.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, f.color || 'rgba(40,10,60,0.45)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
    if (f.type === 'speedlines' && lt >= (f.from || 0) && lt < (f.to || 99)) { c.save(); c.translate(W / 2, H * 0.4); for (let i = 0; i < 40; i++) { const a = hash(i * 3.7 + Math.floor(lt * 12)) * Math.PI * 2; const r0 = 520 + 200 * hash(i + Math.floor(lt * 12)); c.strokeStyle = 'rgba(255,255,255,0.75)'; c.lineWidth = 6 + 6 * hash(i * 2); c.beginPath(); c.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); c.lineTo(Math.cos(a) * 1400, Math.sin(a) * 1400); c.stroke(); } c.restore(); }
  }
  // gentle global grade: warm soft vignette like the references
  const g = c.createRadialGradient(W / 2, H * 0.45, H * 0.35, W / 2, H * 0.45, H * 0.8); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(60,30,20,0.12)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
}

function drawCaption(c, T) {
  if (!TL.captions) return;
  const cap = TL.captions.find(q => T >= q.t0 && T < q.t1); if (!cap) return;
  const st = TL.captionStyle || {};
  const k = 0.86 + 0.14 * easeOut((T - cap.t0) / 0.09);
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.save(); c.translate(W / 2, H * (st.y || 0.635)); c.scale(k, k);
  const size = st.size || 68;
  c.font = `800 ${size}px Poppins`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  // keywords are wrapped in *stars* and drawn in the highlight colour
  const segs = cap.text.split('*'); const plain = segs.join('');
  const total = c.measureText(plain).width; let x = -total / 2;
  c.textAlign = 'left';
  segs.forEach((sg, i) => {
    if (!sg) return; const w = c.measureText(sg).width;
    c.fillStyle = 'rgba(0,0,0,0.35)'; c.fillText(sg, x + 3, 6);
    c.lineWidth = st.outline || 9; c.strokeStyle = st.outlineColor || '#1d1512'; c.strokeText(sg, x, 0);
    c.fillStyle = i % 2 ? (st.hl || '#ffd23f') : (st.color || '#ffffff'); c.fillText(sg, x, 0);
    x += w;
  });
  c.restore();
}

function shotIndexAt(T) { const S = TL.shots; for (let i = 0; i < S.length; i++) if (T < S[i].t1) return i; return S.length - 1; }

function renderAt(T) {
  const i = shotIndexAt(T); const shot = TL.shots[i];
  const lt = T - shot.t0;
  const tr = shot.trans || 'fade';
  const td = shot.transDur || (tr === 'whip' ? 0.22 : tr === 'fade' ? 0.16 : 0);
  const a = bufA.getContext('2d');
  renderShot(a, shot, lt);
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  if (i > 0 && td > 0 && lt < td) {
    const prev = TL.shots[i - 1]; const b = bufB.getContext('2d');
    renderShot(b, prev, T - prev.t0);
    const u = ease(lt / td);
    if (tr === 'whip') {
      ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
      ctx.filter = `blur(${Math.round(18 * Math.sin(u * Math.PI))}px)`;
      ctx.drawImage(bufB, -u * W, 0); ctx.drawImage(bufA, W - u * W, 0); ctx.filter = 'none';
    } else {
      ctx.globalAlpha = 1; ctx.drawImage(bufB, 0, 0); ctx.globalAlpha = u; ctx.drawImage(bufA, 0, 0); ctx.globalAlpha = 1;
    }
  } else ctx.drawImage(bufA, 0, 0);
  drawCaption(ctx, T);
}
function grab(q) { return main.toDataURL('image/jpeg', q || 0.92); }
window.loadTimeline = loadTimeline; window.renderAt = renderAt; window.grab = grab;
