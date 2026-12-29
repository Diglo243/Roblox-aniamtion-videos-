'use strict';
let BG, BGI, CAP, cv; const io2 = k => k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
let STY = {};
async function init(cap, sty) {
  STY = sty || {}; setTheme(STY.theme);
  CAP = cap; cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d', { willReadFrequently: false });
  await Promise.all(['900 40px Poppins', '800 40px Rubik', '700 40px Rubik', '400 40px Patrick'].map(f => document.fonts.load(f, 'AÉ€')));
  BG = new Image(); BG.src = CAHIER ? 'assets/cahier.jpg' : 'assets/parchment.jpg'; await BG.decode(); BGI = new Image(); BGI.src = CAHIER ? 'assets/cahier_inner.jpg' : 'assets/inner.jpg'; await BGI.decode();
}
function shakeXY() { let x = 0, y = 0; for (const [t, a, d] of SHAKE) { const q = (T - t) / d; if (q > 0 && q < 1) { x += Math.sin(T * 95) * a * (1 - q); y += Math.cos(T * 81) * a * (1 - q); } } return [x, y]; }
/* caméra : zooms sur les temps forts [t, zoom, foyer x, foyer y, durée] */
function camZ(t) {
  let z = [1, 288, 760]; for (let i = 0; i < ZM.length; i++) { const [k, zz, fx, fy, d] = ZM[i]; if (t < k) break; const e = io(ramp(t, k, k + (d || .7))); z = [lerp(z[0], zz, e), lerp(z[1], fx, e), lerp(z[2], fy, e)]; } return z;
}
function bgImg(inner) { if (inner) { c.fillStyle = CAHIER ? '#ffe9a8' : '#ecd9cf'; c.fillRect(-340, -100, 1256, 1224); c.drawImage(BGI, -340, -100, 1256, 1224); } else c.drawImage(BG, 0, 0, 576, 1024); }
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
  T = t; OPN = 0; LWK = 1; hand = null; sk = null; meas = null;
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.fillStyle = CAHIER ? '#f6f3ea' : '#cdb894'; c.fillRect(0, 0, 1080, 1920);
  const cam = kf(CAM, t, .5), [sx, sy] = shakeXY(); c.setTransform(K, 0, 0, K, sx * K, sy * K);
  const po = PORTALS.find(q => t >= q.a - .24 && t < q.b + .24), ins = INNER.find(([a, b]) => t >= a && t < b);
  const flip = CAHIER && PAGES.find(q => t >= q && t < q + .5);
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
  if (flip !== undefined && flip !== false && !po) pageTurn(flip, t);
  c.setTransform(K, 0, 0, K, 0, 0);
  // carton titre
  if (CAHIER) { label(t); drawHand(); caption(t); stamp(t); return; }
  if (t < TITLE.out + .45) { c.save(); c.globalAlpha = 1 - ramp(t, TITLE.out, TITLE.out + .45); c.translate(288, 226); c.rotate(-.018); c.font = '700 30px Rubik'; const w = Math.max(c.measureText(TITLE.l1).width, c.measureText(TITLE.l2).width) + 44;
    c.fillStyle = 'rgba(60,45,30,.35)'; c.beginPath(); c.roundRect(-w / 2 + 1, -53, w, 114, 12); c.fill(); c.fillStyle = '#eceae5'; c.strokeStyle = '#38332f'; c.lineWidth = 3.4; c.beginPath(); c.roundRect(-w / 2, -57, w, 114, 12); c.fill(); c.stroke();
    c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#26231f'; c.fillText(TITLE.l1, 0, -17); c.fillStyle = '#c93347'; c.fillText(TITLE.l2, 0, 19); c.restore(); }
  drawHand();
  // sous-titre mot à mot
  let w = null; for (const k of CAP) if (t >= k[1] - .03) w = [k[0].toUpperCase(), k[1]]; if (w) {
    const s = lerp(.84, 1, outc(ramp(t, w[1] - .03, w[1] + .07))); c.save(); c.translate(288, 563); c.scale(s, s); c.font = '800 46px Rubik'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    const tw = c.measureText(w[0]).width; if (tw > 500) c.scale(500 / tw, 500 / tw); c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 8; c.shadowOffsetY = 7; c.strokeStyle = '#0e0b06'; c.lineWidth = 11; c.strokeText(w[0], 0, 0); c.shadowColor = 'transparent'; c.fillStyle = '#ffe34d'; c.fillText(w[0], 0, 0); c.restore();
  }
}
async function grab(t, q) { frame(t); const b = await new Promise(r => cv.toBlob(r, 'image/jpeg', q || .95)); const u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }

/* ===== STYLE CAHIER : page tournée, étiquette, surligneur, tampon ===== */
/* pages tournées : entrées de CAM dont le 4e champ vaut 'page' (coupe franche dessous) */
const PAGES = typeof CAM !== 'undefined' ? CAM.filter(k => k[3] === 'page').map(k => k[0]) : [];
function pageTurn(t0, t) {
  const e = io2(ramp(t, t0, t0 + .5)), s = Math.cos(e * Math.PI / 2), keep = hand; if (s < .01) return; T = t0 - .001; OPN = 0;
  c.save(); c.setTransform(K, 0, 0, K, 0, 0); const sh = c.createLinearGradient(576 * s, 0, 576 * s + 130, 0); sh.addColorStop(0, `rgba(29,24,56,${.34 * s + .05})`); sh.addColorStop(1, 'rgba(29,24,56,0)'); c.fillStyle = sh; c.fillRect(576 * s, 0, 140, 1024);
  c.transform(s, -.16 * Math.sin(e * Math.PI), 0, 1, 0, 0); c.beginPath(); c.rect(0, 0, 576, 1024); c.clip(); const ins = INNER.find(([a, b]) => T >= a && T < b); zoomed(() => ins ? paintInner(ins[2]) : paintOuter(kf(CAM, T, .5)));
  const g = c.createLinearGradient(0, 0, 576, 0); g.addColorStop(0, 'rgba(29,24,56,0)'); g.addColorStop(1, `rgba(29,24,56,${.3 * e})`); c.fillStyle = g; c.fillRect(0, 0, 576, 1024); c.strokeStyle = INK; c.lineWidth = 3; c.strokeRect(0, 0, 576, 1024); c.restore(); T = t; hand = keep;
}
/* étiquette de cahier scotchée */
function label(t) {
  if (t > TITLE.out + .35) return; const e = io(ramp(t, TITLE.out, TITLE.out + .35)); c.save(); c.translate(288, 222 - 420 * e); c.rotate(-.025 - e * .3); c.font = '900 31px Poppins'; const w = Math.max(c.measureText(TITLE.l1).width, c.measureText(TITLE.l2).width) + 62; if (w > 500) c.scale(500 / w, 500 / w);
  c.fillStyle = 'rgba(29,24,56,.18)'; c.beginPath(); c.roundRect(-w / 2 + 6, -56, w, 126, 16); c.fill(); c.fillStyle = '#fff'; c.strokeStyle = VIOLET; c.lineWidth = 5; c.beginPath(); c.roundRect(-w / 2, -62, w, 126, 16); c.fill(); c.stroke(); c.lineWidth = 1.8; c.beginPath(); c.roundRect(-w / 2 + 8, -54, w - 16, 110, 10); c.stroke();
  c.fillStyle = 'rgba(255,210,63,.82)'; for (const q of [-1, 1]) { c.save(); c.translate(q * (w / 2 - 6), -58); c.rotate(q * .7); c.fillRect(-34, -11, 68, 22); c.restore(); }
  c.textAlign = 'center'; c.textBaseline = 'middle'; const w2 = c.measureText(TITLE.l2).width; c.fillStyle = JAUNE; c.fillRect(-w2 / 2 - 8, 14, (w2 + 16) * outc(ramp(t, .25, .7)), 28); c.fillStyle = INK; c.fillText(TITLE.l1, 0, -20); c.fillStyle = VIOLET; c.fillText(TITLE.l2, 0, 22); c.restore();
}
/* sous-titres : minuscules, autocollant blanc ; mots forts passés au surligneur */
const petits = new Set('pourquoi certaines certains toujours pendant personne lorsque quelque quelques parce comme encore depuis vraiment simplement'.split(' '));
const fort = w => typeof KEYS !== 'undefined' ? KEYS.has(w) : w.replace(/[^\p{L}]/gu, '').length >= 7 && !petits.has(w);
function caption(t) {
  let w = null, n = 0; CAP.forEach((k, i) => { if (t >= k[1] - .03) { w = k; n = i; } }); if (!w) return; const s = w[0].toLowerCase(), f = fort(s.replace(/ \?$/, '')), q = ramp(t, w[1] - .03, w[1] + .1), tl = (rnd(n) - .5) * .07;
  c.save(); c.translate(288, 563); c.rotate(tl); c.scale(lerp(1.18, 1, outc(q)), lerp(1.18, 1, outc(q))); c.font = `900 ${f ? 56 : 48}px Poppins`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; const tw = c.measureText(s).width; if (tw > 480) c.scale(480 / tw, 480 / tw);
  if (f) { const col = [ORANGE, VIOLET, JAUNE][n % 3], k = outc(ramp(t, w[1] - .02, w[1] + .16)), L = (tw + 44) * k; c.fillStyle = col; c.beginPath(); c.moveTo(-tw / 2 - 22, -27); c.lineTo(-tw / 2 - 22 + L, -33); c.lineTo(-tw / 2 - 28 + L, 32); c.lineTo(-tw / 2 - 16, 35); c.closePath(); c.fill(); c.fillStyle = col === JAUNE ? INK : '#fff'; if (col !== JAUNE) { c.strokeStyle = INK; c.lineWidth = 7; c.strokeText(s, 0, 2); } c.fillText(s, 0, 2); }
  else { c.strokeStyle = '#fff'; c.lineWidth = 15; c.shadowColor = 'rgba(29,24,56,.35)'; c.shadowBlur = 7; c.shadowOffsetY = 5; c.strokeText(s, 0, 2); c.shadowColor = 'transparent'; c.fillStyle = INK; c.fillText(s, 0, 2); } c.restore();
}
/* dernière seconde : Pixel tamponne la page de sa patte */
function stamp(t) { const q = ramp(t, DUR - 1.0, DUR - .82); if (q <= 0) return; T = t; at(462, 226, () => { c.globalAlpha *= Math.min(1, q * 2) * .92; circ(0, 0, 50, { stroke: VIOLET, w: 6 }); pawPrint(); }, .22, lerp(2.4, 1, q * q)); }
