'use strict';
let BG, BGI, CAP, cv; const io2 = k => k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
async function init(cap) {
  CAP = cap; cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d', { willReadFrequently: false });
  await Promise.all(['800 40px Rubik', '700 40px Rubik', '400 40px Patrick'].map(f => document.fonts.load(f, 'AÉ€')));
  BG = new Image(); BG.src = 'assets/parchment.jpg'; await BG.decode(); BGI = new Image(); BGI.src = 'assets/inner.jpg'; await BGI.decode();
}
function shakeXY() { let x = 0, y = 0; for (const [t, a, d] of SHAKE) { const q = (T - t) / d; if (q > 0 && q < 1) { x += Math.sin(T * 95) * a * (1 - q); y += Math.cos(T * 81) * a * (1 - q); } } return [x, y]; }
/* caméra : zooms sur les temps forts [t, zoom, foyer x, foyer y, durée] */
function camZ(t) {
  let z = [1, 288, 760]; for (let i = 0; i < ZM.length; i++) { const [k, zz, fx, fy, d] = ZM[i]; if (t < k) break; const e = io(ramp(t, k, k + (d || .7))); z = [lerp(z[0], zz, e), lerp(z[1], fx, e), lerp(z[2], fy, e)]; } return z;
}
function bgImg(inner) { if (inner) { c.fillStyle = '#ecd9cf'; c.fillRect(-340, -100, 1256, 1224); c.drawImage(BGI, -340, -100, 1256, 1224); } else c.drawImage(BG, 0, 0, 576, 1024); }
function paintOuter(cam) {
  bgImg(false); const vis = SC.map((s, i) => [s, B(i) - cam]).filter(([s, x]) => s && !s.inner && x > -700 && x < 700);
  for (const [s, x] of vis) if (s.back) at(x, 0, s.back);
  at(-cam, 0, () => hero());
  for (const [s, x] of vis) if (s.front) at(x, 0, s.front);
  const n = kf(NIGHT, T, .4); if (n > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = n; const g = c.createLinearGradient(0, 0, 0, 1024); g.addColorStop(0, '#6f78b4'); g.addColorStop(.6, '#7b80b6'); g.addColorStop(1, '#8b7f9e'); c.fillStyle = g; c.fillRect(-40, -40, 660, 1110); c.restore(); }
  sky();
}
function paintInner(j) { bgImg(true); const s = SC[j]; s.back && s.back(); s.front && s.front(); }
const zoomed = fn => { const [z, fx, fy] = camZ(T); c.save(); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy); fn(); c.restore(); };
function frame(t) {
  T = t; LWK = 1; hand = null; sk = null; meas = null;
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.fillStyle = '#cdb894'; c.fillRect(0, 0, 1080, 1920);
  const cam = kf(CAM, t, .5), [sx, sy] = shakeXY(); c.setTransform(K, 0, 0, K, sx * K, sy * K);
  const po = PORTALS.find(q => t >= q.a - .24 && t < q.b + .24), ins = INNER.find(([a, b]) => t >= a && t < b);
  if (!po || (ins && !(t >= po.a - .001 && t < po.b))) zoomed(() => ins ? paintInner(ins[2]) : paintOuter(cam));
  if (po && !(ins && !(t >= po.a - .001 && t < po.b))) {
    // position de la fenêtre dans la scène extérieure
    let w; if (po.win) w = po.win(); else { meas = { len: 0 }; at(0, 0, () => hero()); meas = null; w = { x: HEADPOS[0] - cam, y: HEADPOS[1], r: HEADPOS[2] }; }
    const lin = ramp(t, po.a, po.b), e = po.dir > 0 ? io2(lin) : 1 - io2(lin), k = w.r ? w.r / 600 : w.w / 576, Z = Math.exp(e * Math.log(1 / k)), X = lerp(w.x, 288, e), Y = lerp(w.y, 512, e);
    const open = po.dir > 0 ? back(ramp(t, po.a - .24, po.a)) : 1 - io(ramp(t, po.b, po.b + .22));
    c.save(); c.translate(X, Y); c.scale(Z, Z); c.translate(-w.x, -w.y);
    if (t < po.a || t >= po.b) { c.restore(); c.save(); const [z, fx, fy] = camZ(t); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy); }
    LWK = Math.pow(Z, -.45); paintOuter(cam); LWK = 1;
    if (open > .01) {
      c.save(); c.beginPath(); if (w.r) c.arc(w.x, w.y, w.r * open, 0, TAU); else c.roundRect(w.x - w.w / 2, w.y - w.h / 2 * open, w.w, w.h * open, 8); c.clip();
      c.translate(w.x, w.y); c.scale(k, k); c.translate(-288, -512); hand = null; paintInner(po.inn); hand = null; c.restore();
      LWK = Math.pow(Z, -.45); if (w.r) circ(w.x, w.y, w.r * open, { w: 5.2, seed: 4 }); else rr(w.x - w.w / 2, w.y - w.h / 2 * open, w.w, w.h * open, 8, { w: 3.4, seed: 2 }); LWK = 1;
    }
    c.restore();
  }
  c.setTransform(K, 0, 0, K, 0, 0);
  // carton titre
  if (t < TITLE.out + .45) { c.save(); c.globalAlpha = 1 - ramp(t, TITLE.out, TITLE.out + .45); c.translate(288, 226); c.rotate(-.018); c.font = '700 30px Rubik'; const w = Math.max(c.measureText(TITLE.l1).width, c.measureText(TITLE.l2).width) + 44;
    c.fillStyle = 'rgba(60,45,30,.35)'; c.beginPath(); c.roundRect(-w / 2 + 1, -53, w, 114, 12); c.fill(); c.fillStyle = '#eceae5'; c.strokeStyle = '#38332f'; c.lineWidth = 3.4; c.beginPath(); c.roundRect(-w / 2, -57, w, 114, 12); c.fill(); c.stroke();
    c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#26231f'; c.fillText(TITLE.l1, 0, -17); c.fillStyle = '#c93347'; c.fillText(TITLE.l2, 0, 19); c.restore(); }
  drawHand();
  // sous-titre mot à mot
  let w = null; for (const k of CAP) if (t >= k[1] - .03) w = k; if (w) {
    const s = lerp(.84, 1, outc(ramp(t, w[1] - .03, w[1] + .07))); c.save(); c.translate(288, 563); c.scale(s, s); c.font = '800 46px Rubik'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    const tw = c.measureText(w[0]).width; if (tw > 500) c.scale(500 / tw, 500 / tw); c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 8; c.shadowOffsetY = 7; c.strokeStyle = '#0e0b06'; c.lineWidth = 11; c.strokeText(w[0], 0, 0); c.shadowColor = 'transparent'; c.fillStyle = '#ffe34d'; c.fillText(w[0], 0, 0); c.restore();
  }
}
async function grab(t, q) { frame(t); const b = await new Promise(r => cv.toBlob(r, 'image/jpeg', q || .95)); const u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }
