/* Typographie animée — trois directions pour une chaîne de psychologie. Coordonnées 1080×1920. */
'use strict';
const W = 1080, H = 1920, TAU = Math.PI * 2; let c, T = 0, TH = 'seance', WORDS, PH;
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k, ramp = (t, a, b) => clamp((t - a) / (b - a)), out = k => 1 - Math.pow(1 - k, 4), io = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
const rnd = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const kf = (K, t) => { let v = K[0][1]; for (let i = 1; i < K.length; i++) { if (t < K[i][0]) break; v = lerp(v, K[i][1], io(clamp((t - K[i][0]) / (K[i][2] || .8)))); } return v; };
/* phrases : [n° du premier mot, lignes] ; ligne = [nb de mots, style, effet] ; style 'k' = mot-clé pleine largeur */
const SCRIPT = [
  [[5, ''], [1, 'k'], [2, ''], [1, 'm']],
  [[4, ''], [2, ''], [1, 'k', 'hollow'], [2, ''], [2, 'm', 'spread']],
  [[2, ''], [3, ''], [3, 'k', 'echo']],
  [[3, ''], [1, 'm'], [1, 'k', 'grow']],
  [[3, ''], [2, ''], [1, 'k', 'hollow']],
  [[2, ''], [2, 'm'], [2, 'm'], [2, 'm']],
  [[3, ''], [2, ''], [2, ''], [1, 'k'], [2, ''], [2, 'm', 'call']]
];
/* la relation : distance entre les deux (0 = ensemble, 1 = séparés) */
const GAP = [[0, .12], [2.5, .95, 2.6], [5.4, .1, .7], [7.8, .04, 1], [9.5, .14], [11.4, .05], [14.2, .45, .8], [16.2, .18, 1.2]];
async function init(theme, words) {
  TH = theme; WORDS = words; const cv = document.getElementById('c'); c = cv.getContext('2d');
  await Promise.all(['90px Instru', 'italic 90px Instru', '90px Bloc', '90px Rond', '90px Mono'].map(f => document.fonts.load(f, 'AÉa'))); let i = 0;
  PH = SCRIPT.map(ls => ({ lines: ls.map(([n, st, fx]) => { const w = WORDS.slice(i, i + n); i += n; return { w, st, fx }; }) })); PH.forEach((p, k) => { p.a = p.lines[0].w[0][1]; p.b = k + 1 < PH.length ? 0 : 99; }); PH.forEach((p, k) => { if (k + 1 < PH.length) p.b = PH[k + 1].a - .05; });
  makeGrain();
}
let GR; function makeGrain() { GR = [0, 1, 2].map(k => { const o = new OffscreenCanvas(540, 960), x = o.getContext('2d'), d = x.createImageData(540, 960); for (let i = 0; i < d.data.length; i += 4) { const v = rnd(i * .37 + k * 91) * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return o; }); }
const grain = (a, op = 'overlay') => { c.save(); c.globalCompositeOperation = op; c.globalAlpha = a; c.drawImage(GR[Math.floor(T * 12) % 3], 0, 0, W, H); c.restore(); };
/* profil humain regardant vers la droite, origine = base du cou, hauteur ≈ 1 */
const FACE = new Path2D('M-.62 .62C-.60 .30 -.40 .20 -.20 .13C-.15 .10 -.155 0 -.19 -.10C-.30 -.18 -.385 -.33 -.375 -.50C-.36 -.72 -.20 -.86 .02 -.86C.17 -.86 .265 -.79 .285 -.68C.295 -.62 .272 -.585 .278 -.55C.285 -.515 .335 -.46 .355 -.42C.362 -.395 .335 -.385 .312 -.378C.302 -.36 .318 -.345 .33 -.325C.335 -.308 .318 -.298 .306 -.292C.318 -.284 .328 -.268 .318 -.25C.302 -.23 .288 -.222 .292 -.198C.298 -.16 .292 -.118 .245 -.10C.18 -.085 .115 -.10 .075 -.07C.055 -.02 .06 .06 .10 .12C.26 .19 .44 .26 .50 .62Z');
/* cheveux : 1 = chignon et nuque, 2 = coupe courte */
const HAIR = [null, new Path2D('M-.30 -.72C-.34 -.92 -.58 -.94 -.64 -.76C-.68 -.60 -.54 -.48 -.38 -.52C-.44 -.36 -.36 -.16 -.22 -.10L-.10 -.40Z'), new Path2D('M.29 -.70C.30 -.86 .16 -.95 -.02 -.94C-.26 -.95 -.42 -.80 -.40 -.56C-.40 -.42 -.34 -.30 -.28 -.24L0 -.60Z')];
const face = (x, y, s, dir, fill, hair) => { c.save(); c.translate(x, y); c.scale(s * dir, s); c.fillStyle = fill; c.fill(FACE); if (hair) c.fill(HAIR[hair]); c.restore(); };

/* ---------- mise en page ---------- */
const THEMES = {
  seance: { font: k => `${k ? 'italic ' : ''}#px Instru`, base: 102, mid: 186, max: 380, lh: .95, y: 660, up: false, col: '#f3e9dc', key: '#ffb98a', w: 900 },
  encre: { font: () => '#px Bloc', base: 104, mid: 232, max: 400, lh: .93, y: 700, up: true, col: '#fff', key: '#fff', w: 940 },
  venn: { font: () => '#px Rond', base: 88, mid: 164, max: 330, lh: 1.02, y: 960, up: false, col: '#1b1433', key: '#1b1433', w: 930 }
};
const f = (S, k, z) => S.font(k).replace('#', z);
function layout(p) {
  const S = THEMES[TH]; if (p.L) return p.L; let y = 0; const L = p.lines.map(l => {
    const key = l.st === 'k', tx = l.w.map(w => { let s = w[0].toLowerCase(); return S.up ? s.toUpperCase() : s; }), big = key || l.st === 'm'; let z = key ? 200 : l.st === 'm' ? S.mid : S.base; if (!S.up && l === p.lines[0]) tx[0] = tx[0][0].toUpperCase() + tx[0].slice(1);
    c.font = f(S, big, z); let wd = c.measureText(tx.join(' ')).width; if (key) { z = Math.min(S.max, z * S.w / wd); } else if (wd > S.w) z *= S.w / wd; c.font = f(S, big, z); const sp = c.measureText(' ').width, ws = tx.map(t => c.measureText(t).width); wd = ws.reduce((a, b) => a + b, 0) + sp * (tx.length - 1);
    let x = W / 2 - wd / 2; const xs = ws.map(w => { const q = x + w / 2; x += w + sp; return q; }); y += z * S.lh * (S.up ? .5 : .5); const yy = y; y += z * S.lh * .5 + (S.up ? 10 : 6); return { ...l, tx, z, xs, ws, yy, big, key };
  }); L.forEach(l => { l.yy -= y / 2; }); return p.L = L;
}
const layoutH = p => { const L = layout(p), a = L[0], b = L[L.length - 1]; return b.yy + b.z / 2 - a.yy + a.z / 2; };
function word(l, i, S, o) {
  const t0 = l.w[i][1], q = ramp(T, t0 - .04, t0 + (TH === 'seance' ? .5 : .26)); if (q <= 0) return; const e = out(q), s = l.tx[i], age = T - t0; c.save(); c.font = f(S, l.big, l.z); c.textAlign = 'center'; c.textBaseline = 'middle'; c.translate(l.xs[i], l.yy);
  c.fillStyle = l.key || l.st === 'm' ? o.key : o.col; let a = 1;
  if (TH === 'seance') { a = q; c.translate(0, 26 * (1 - e)); if (q < 1) c.filter = `blur(${((1 - q) * 14).toFixed(1)}px)`; else if (l.big) { c.shadowColor = 'rgba(255,150,90,.55)'; c.shadowBlur = 46; } }
  else if (TH === 'encre') { const k = lerp(1.22, 1, e); c.scale(k, k); a = Math.min(1, q * 2); }
  else { c.beginPath(); c.rect(-l.ws[i], -l.z * .62, l.ws[i] * 2, l.z * 1.24); c.clip(); c.translate(0, l.z * 1.15 * (1 - e)); }
  c.globalAlpha *= a; const fx = l.fx, up = S.up ? l.z * .04 : 0;
  if (fx === 'spread') { const g = io(ramp(age, .15, 2.2)); if (i === l.w.length - 1) { const ch = [...s]; const n = ch.length; let x = -l.ws[i] / 2; ch.forEach((h, k) => { const w = c.measureText(h).width; const dr = (k - (n - 1) / 2) * 46 * g; c.save(); c.globalAlpha *= 1 - g * .75 * (k / n); c.fillText(h, x + w / 2 + dr + g * k * 18, up); c.restore(); x += w; }); c.restore(); return; } }
  if (fx === 'grow') { const g = 1 + .16 * out(ramp(age, 0, 1.8)); c.scale(g, g); }
  if (fx === 'hollow') { const g = io(ramp(age, .55, 1.3)); c.save(); c.globalAlpha *= 1 - g; c.fillText(s, 0, up); c.restore(); c.strokeStyle = c.fillStyle; c.lineWidth = 3.5; c.shadowBlur = 0; c.globalAlpha *= g; c.strokeText(s, 0, up); c.restore(); return; }
  c.fillText(s, 0, up); c.restore();
}
function text(o) {
  const S = THEMES[TH]; for (const p of PH) { if (T < p.a - .05 || T > p.b + .22) continue; const L = layout(p), x = ramp(T, p.b - .04, p.b + .22); c.save(); c.translate(0, o.y || S.y); if (x > 0) { c.globalAlpha = 1 - x; if (TH === 'seance') c.filter = `blur(${(x * 16).toFixed(1)}px)`; else c.translate(0, -90 * x * x); }
    const life = T - p.a, z = 1 + .022 * life / 3; c.translate(W / 2, 0); c.scale(z, z); c.translate(-W / 2, 0);
    L.forEach(l => { if (l.fx === 'echo') { const n = l.w.length - 1, ag = T - l.w[n][1]; for (let r = 1; r < 7; r++) { const k = out(ramp(ag, .05 + r * .07, .4 + r * .07)); if (k > 0) { c.save(); c.globalAlpha *= k * .5 * (1 - r / 8); c.font = f(S, l.big, l.z); c.textAlign = 'center'; c.textBaseline = 'middle'; c.strokeStyle = o.key; c.lineWidth = 2.6; c.strokeText(l.tx.join(' '), W / 2, l.yy + r * l.z * .78 * k); c.restore(); } } } l.w.forEach((_, i) => word(l, i, S, o)); }); c.restore(); }
}
const called = () => T - 17.24;

/* ---------- 1. SÉANCE : clair-obscur, deux silhouettes, lumière chaude ---------- */
function seance() {
  const g = kf(GAP, T), br = Math.sin(T * 1.1) * 6; c.fillStyle = '#0d0a12'; c.fillRect(0, 0, W, H);
  const glow = (x, y, r, col) => { const q = c.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = q; c.fillRect(0, 0, W, H); };
  c.globalCompositeOperation = 'screen'; const warm = 1 - g * .75; glow(W / 2, 1400, 760, `rgba(226,104,58,${(.78 * warm + .06).toFixed(3)})`); glow(W / 2, 1450, 330, `rgba(255,196,130,${(.8 * warm).toFixed(3)})`); glow(W / 2 - 90 - 400 * g, 1420, 560, `rgba(196,74,70,${(.5 * g).toFixed(3)})`); glow(W / 2 + 90 + 400 * g, 1420, 560, `rgba(52,82,176,${(.75 * g).toFixed(3)})`); c.globalCompositeOperation = 'source-over';
  const d = lerp(235, 430, g), s = 560; for (const [dir, rim] of [[1, '#ff9a5e'], [-1, g > .4 ? '#7d9dff' : '#ffc08a']]) { const x = W / 2 - dir * d; c.save(); c.shadowColor = rim; c.shadowBlur = 30; face(x, 1690 + br * dir, s, dir, '#0a070d', dir > 0 ? 2 : 1); c.restore(); face(x - dir * 3, 1692 + br * dir, s, dir, '#0a070d', dir > 0 ? 2 : 1); }
  const k = c.createLinearGradient(0, 1600, 0, H); k.addColorStop(0, 'rgba(10,7,13,0)'); k.addColorStop(1, '#0a070d'); c.fillStyle = k; c.fillRect(0, 1600, W, 320);
  if (called() > 0) for (let i = 0; i < 4; i++) { const q = (called() * 1.1 + i / 4) % 1; c.strokeStyle = `rgba(255,190,130,${(.6 * (1 - q)).toFixed(3)})`; c.lineWidth = 3; c.beginPath(); c.arc(W / 2 - 60, 1470, 40 + q * 330, -.7, .7); c.stroke(); }
  for (let i = 0; i < 40; i++) { const y = (1900 - (T * (14 + 26 * rnd(i)) + rnd(i + 50) * 1500) % 1500); c.fillStyle = `rgba(255,205,160,${(.12 + .3 * rnd(i + 9)).toFixed(2)})`; c.beginPath(); c.arc(rnd(i + 20) * W + Math.sin(T * .5 + i) * 24, y, 1.4 + rnd(i + 3) * 2.6, 0, TAU); c.fill(); }
  text({ col: '#f3e9dc', key: '#ffc298' }); const v = c.createRadialGradient(W / 2, 1000, 600, W / 2, 1000, 1250); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.6)'); c.fillStyle = v; c.fillRect(0, 0, W, H); grain(.16);
}
/* ---------- 2. ENCRE : test de Rorschach, deux visages dans la tache ---------- */
let O1, O2;
function encre() {
  const X = 540, Y = 960; if (!O1) { O1 = new OffscreenCanvas(X, Y); O2 = new OffscreenCanvas(X, Y); } const o = O1.getContext('2d'), g = kf(GAP, T), keep = c; o.setTransform(1, 0, 0, 1, 0, 0); o.filter = 'none'; o.fillStyle = '#fff'; o.fillRect(0, 0, X, Y);
  PH.forEach(layout); c = o; const ph = PH.findIndex(p => T < p.b), age = T - (PH[ph] || PH[6]).a, bleed = out(ramp(age, 0, 1.1)), draw = () => {
    face(270 - lerp(112, 200, g), 806, 270, 1, '#000'); o.fillStyle = '#000'; const L = PH[ph < 0 ? 6 : ph], hh = layoutH(L) / 4 + 34; o.beginPath(); o.ellipse(270, 350, 262, hh * 1.22, 0, 0, TAU); o.fill(); o.beginPath(); o.roundRect(28, 350 - hh, 242, hh * 2, 60); o.fill();
    for (let i = 0; i < 46; i++) { const sd = i + ph * 60, a = rnd(sd) * TAU, r = 60 + rnd(sd + 7) * 230, wob = Math.sin(T * 1.3 + i) * 5; const x = 270 - Math.abs(Math.cos(a)) * r * (.7 + g * .4) - g * 20, y = 360 + Math.sin(a) * r * .95 + wob, z = (4 + Math.pow(rnd(sd + 3), 3) * 46) * bleed; o.beginPath(); o.ellipse(x, y, z, z * (1 + rnd(sd + 5) * .8), a, 0, TAU); o.fill(); }
    o.beginPath(); o.ellipse(270, 950, 110 * (1 - g), 60, 0, 0, TAU); o.fill(); };
  
  draw(); o.translate(X, 0); o.scale(-1, 1); draw(); c = keep; const p = O2.getContext('2d'); p.filter = 'blur(7px)'; p.drawImage(O1, 0, 0); p.filter = 'none';
  c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); c.save(); c.filter = 'grayscale(1) contrast(14)'; c.drawImage(O2, 0, 0, W, H); c.restore();
  c.save(); c.globalCompositeOperation = 'lighten'; c.fillStyle = '#15121a'; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'multiply'; c.fillStyle = '#f1ebdf'; c.fillRect(0, 0, W, H); c.restore(); grain(.1, 'multiply');
  c.save(); c.globalCompositeOperation = 'difference'; text({ col: '#fff', key: '#fff' }); c.restore();
  // fiche du psychologue + trait rouge
  c.font = '30px Mono'; c.fillStyle = '#c8321f'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('PLANCHE ' + ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII'][ph < 0 ? 6 : ph], 76, 176); c.fillRect(76, 204, 150 * out(ramp(age, 0, .5)), 5); c.textAlign = 'right'; c.fillStyle = 'rgba(21,18,26,.75)'; c.fillText('que voyez-vous ?', W - 76, 176);
}
/* ---------- 3. VENN : deux cercles, une relation ---------- */
function venn() {
  const g = kf(GAP, T), beat = 1 + Math.sin(T * 2.2) * .008; c.fillStyle = '#f6ecdc'; c.fillRect(0, 0, W, H); const r = 400 * beat, d = lerp(120, 470, g), p4 = T > 7.7 && T < 11.3 ? io(ramp(T, 8.2, 9.3)) * (1 - io(ramp(T, 10.6, 11.3))) : 0, y = 960, wv = Math.sin(T * .9) * 26;
  c.globalCompositeOperation = 'multiply'; for (const [x, yy, rr, col] of [[W / 2 - d, y - wv, r * (1 + p4 * .42), '#ff9474'], [W / 2 + d, y + wv, r * (1 - p4 * .2), '#adc6ff']]) { c.fillStyle = col; c.beginPath(); c.arc(x, yy, rr, 0, TAU); c.fill(); } c.globalCompositeOperation = 'source-over';
  if (T > 5.5 && T < 7.7) for (let i = 0; i < 7; i++) { const q = (T * .9 + i / 7) % 1, s = i % 2 ? 1 : -1; c.fillStyle = s > 0 ? '#ff6b4e' : '#4d78e0'; c.beginPath(); c.arc(W / 2 + s * lerp(-300, 300, q), 500 - Math.sin(q * Math.PI) * 150, 15, 0, TAU); c.fill(); }
  if (called() > 0) for (let i = 0; i < 4; i++) { const q = (called() * .9 + i / 4) % 1; c.strokeStyle = `rgba(255,107,78,${(1 - q).toFixed(3)})`; c.lineWidth = 9 * (1 - q) + 1; c.beginPath(); c.arc(W / 2 - d, y - wv, r + q * 420, 0, TAU); c.stroke(); }
  text({ col: '#1b1433', key: '#1b1433' }); grain(.07, 'multiply');
}
function frame(t) { T = t; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over'; ({ seance, encre, venn })[TH](); }
async function grab(t, q) { frame(t); const b = await new Promise(r => document.getElementById('c').toBlob(r, 'image/jpeg', q || .95)), u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }
