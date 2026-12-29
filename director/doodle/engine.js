'use strict';
let BG, CAP, cv;
async function init(cap) {
  CAP = cap; cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d', { willReadFrequently: false });
  await Promise.all(['800 40px Rubik', '700 40px Rubik', '400 40px Patrick'].map(f => document.fonts.load(f, 'AÉ€')));
  BG = new Image(); BG.src = 'assets/parchment.jpg'; await BG.decode();
}
function shakeXY() { let x = 0, y = 0; for (const [t, a, d] of SHAKE) { const q = (T - t) / d; if (q > 0 && q < 1) { x += Math.sin(T * 95) * a * (1 - q); y += Math.cos(T * 81) * a * (1 - q); } } return [x, y]; }
function frame(t) {
  T = t; hand = null; sk = null; meas = null;
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.drawImage(BG, 0, 0, 1080, 1920);
  const pk = kf(PINK, t, .4); if (pk > 0) { c.globalAlpha = pk * .7; c.fillStyle = '#f0dad0'; c.fillRect(0, 0, 1080, 1920); c.globalAlpha = 1; }
  const cam = kf(CAM, t, .5), [sx, sy] = shakeXY(); c.setTransform(K, 0, 0, K, sx * K, sy * K);
  // très léger zoom de respiration autour des personnages
  const z = 1 + .012 * Math.sin(t * .8); c.translate(288, 760); c.scale(z, z); c.translate(-288, -760);
  const vis = SC.map((s, i) => [s, B(i) - cam]).filter(([, x]) => x > -640 && x < 640);
  for (const [s, x] of vis) if (s.back) at(x, 0, s.back);
  at(-cam, 0, () => hero());
  for (const [s, x] of vis) if (s.front) at(x, 0, s.front);
  const n = kf(NIGHT, t, .4); if (n > 0) { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'multiply'; c.globalAlpha = n; const g = c.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#6f78b4'); g.addColorStop(.6, '#7b80b6'); g.addColorStop(1, '#8b7f9e'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1920); c.restore(); }
  sky();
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
