// Timeline player: renderAt(T) draws one frame of the whole video.
'use strict';
(() => {
const C = window.CORE, { W, H, FPS, E } = C;
let TL = null, cv, ctx;
const TEXT_TYPES = new Set(['banner', 'title', 'label', 'badge', 'bubble', 'button', 'stamp', 'ftitle']);

function drawItem(c, it, t) {
  const ap = C.appear(it, t); if (!ap) return;
  ap.f = (t - (it.at || 0)) * FPS;
  c.save();
  c.globalAlpha = ap.a * (it.alpha ?? 1);
  const x = (it.x ?? W / 2) + ap.dx, y = (it.y ?? 0) + ap.dy;
  if (it.type === 'banner' || it.type === 'button') {
    const bx = it.x ?? W / 2, by = it.y; c.translate(bx + ap.dx, by + ap.dy); c.scale(ap.s, ap.s); c.translate(-bx, -by);
    if (it.type === 'banner') window.TEXT.banner(c, it, ap); else window.TEXT.button(c, it, t);
    c.restore(); return;
  }
  // scale about the item's anchor
  c.translate(x, y); const s = (it.s ?? 1) * ap.s; c.scale(s * (it.flip ? -1 : 1), s);
  if (it.rot) c.rotate(it.rot * Math.PI / 180);
  if (it.sway) c.rotate(Math.sin(t * 2.6) * it.sway * Math.PI / 180);
  const loc = Object.assign({}, it, { x: 0, y: 0, _t: t - (it.at || 0) });
  if (it.type === 'char') window.CHARS.drawChar(c, it, t + (it.seed || 0));
  else if (it.type === 'chibi') window.FLAT.chibi(c, it, t);
  else if (it.type === 'ftitle') window.FLAT.ftitle(c, loc);
  else if (it.type === 'prop') { const fn = window.PROPS[it.name]; if (fn) fn(c, loc); else console.error('no prop ' + it.name); }
  else if (it.type === 'title') window.TEXT.title(c, loc);
  else if (it.type === 'label') window.TEXT.label(c, loc);
  else if (it.type === 'badge') window.TEXT.badge(c, loc);
  else if (it.type === 'bubble') window.TEXT.bubble(c, loc);
  else if (it.type === 'stamp') window.TEXT.stamp(c, loc);
  c.restore();
}

function renderAt(T) {
  if (!TL) return;
  let shot = TL.shots[TL.shots.length - 1];
  for (const s of TL.shots) if (T >= s.t0 && T < s.t1) { shot = s; break; }
  const t = T - shot.t0;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = '#DDE7EE'; ctx.fillRect(0, 0, W, H);
  const cam = C.camAt(shot.cam, t);
  ctx.save();
  ctx.translate(W / 2, H / 2); ctx.scale(cam.z, cam.z); ctx.translate(-cam.x, -cam.y);
  const bg = window.SCENES[shot.bg]; if (bg) bg(ctx, Object.assign({ _t: t }, shot.bgOpts || {}));
  for (const it of shot.items) if (!(it.screen ?? TEXT_TYPES.has(it.type))) drawItem(ctx, it, t);
  ctx.restore();
  for (const it of shot.items) if (it.screen ?? TEXT_TYPES.has(it.type)) drawItem(ctx, it, t);
  // flash on shot start (optional)
  const flat = TL.style === 'flat';
  if (shot.confetti) window.FLAT.confetti(ctx, t);
  if (shot.flash && t < 4 / FPS) { ctx.fillStyle = `rgba(255,255,255,${0.6 * (1 - t * FPS / 4)})`; ctx.fillRect(0, 0, W, H); }
  if (shot.fade && t < shot.fade) { ctx.fillStyle = `rgba(255,255,255,${1 - E.inOut(t / shot.fade)})`; ctx.fillRect(0, 0, W, H); }
  if (!flat) ctx.drawImage(C.HATCH, 0, 0);
  let cap = null; for (const k of TL.captions) if (T >= k.t0 && T < k.t1) { cap = k; break; }
  if (flat) window.FLAT.caption2(ctx, cap, T); else window.TEXT.caption(ctx, cap, T);
}

window.loadTimeline = (tl) => { TL = tl; };
window.renderAt = renderAt;
window.grab = (q) => cv.toDataURL('image/jpeg', q);
window.addEventListener('load', async () => {
  cv = document.getElementById('c'); ctx = cv.getContext('2d');
  await document.fonts.load('900 60px Montserrat'); await document.fonts.load('800 60px Montserrat');
  C.buildHatch();
  window.engineReady = true;
});
})();
