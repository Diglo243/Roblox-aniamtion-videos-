'use strict';
/* Moteur « facile » : plans en coupe franche avec entrée floue, zoom lent + parallaxe, titre à deux lignes, sous-titres jaunes. */
let K = 1.875, cv, main, world, WC, FGC = {}, BGC = {}, VIG, CAPG = [];
const mk = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return k; };
const using = (ctx, fn) => { const o = c; c = ctx; fn(); c = o; };
function decor(name) { // cache net, flou, avant-plan
  if (BGC[name]) return BGC[name]; const W = 666 * 2, H = 1114 * 2, a = mk(W, H), b = mk(W / 2, H / 2), f = mk(W / 2, H / 2), T0 = T; T = 0;
  using(a.getContext('2d'), () => { c.scale(2, 2); c.translate(45, 45); c.lineJoin = 'round'; DECOR[name].d(); });
  const bx = b.getContext('2d'); bx.filter = 'blur(6px)'; bx.drawImage(a, -10, -10, W / 2 + 20, H / 2 + 20);
  const tmp = mk(W / 2, H / 2); using(tmp.getContext('2d'), () => { c.translate(45, 45); DECOR[name].fg && DECOR[name].fg(); }); const fx = f.getContext('2d'); fx.filter = 'blur(7px)'; fx.drawImage(tmp, 0, 0); T = T0;
  return BGC[name] = { a, b, f };
}
function groupCaps(words, script) { // 1 à 3 mots, coupés à la ponctuation ; mots clés en pastille verte
  const tk = script.replace(/\[[^\]]*\]/g, ' ').replace(/’/g, "'").split(/\s+/).filter(Boolean), pn = []; for (const w of tk) /^[?!:;]$/.test(w) ? pn[pn.length - 1] += ' ' + w : pn.push(w);
  if (pn.length !== words.length) console.error('script/mots', pn.length, words.length);
  const g = []; let cur = null; words.forEach((w, i) => { const s = w[0].toUpperCase().replace(/ \?$/, ' ?'), key = KEYS.has(s.replace(/ \?$/, '')), nx = words[i + 1]; const it = { s, a: w[1], key };
    if (cur && (cur.w.length >= 3 || cur.len + s.length > 17)) cur = null; if (!cur) g.push(cur = { w: [], len: 0, a: w[1] }); cur.w.push(it); cur.len += s.length + 1; if (/[,.?!:;]$/.test(pn[i] || '') || !nx) cur = null; });
  g.forEach((q, i) => q.b = i + 1 < g.length ? Math.min(g[i + 1].a, q.w[q.w.length - 1].a + 1.3) : RD); return g;
}
/* autre voix sur les mêmes scènes : temps réel <-> temps des scènes, calé sur les mots clés */
let ANC = null, RD = 0;
const warp = (t, i = 0, j = 1) => { if (!ANC) return t; let k = 0; while (k + 2 < ANC.length && t >= ANC[k + 1][i]) k++; const a = ANC[k], b = ANC[k + 1]; return a[j] + (t - a[i]) * (b[j] - a[j]) / (b[i] - a[i]); };
function setWarp(words, base, dur) { RD = dur; ANC = [[0, 0]]; words.forEach((w, i) => { const l = ANC[ANC.length - 1], key = KEYS.has(w[0].toUpperCase().replace(/ \?$/, '')), s = base[i][1], gap = i && s - base[i - 1][1] > .5; if (s - l[1] > (key || gap ? .45 : 1.2) && w[1] - l[0] > .25) ANC.push([w[1], s]); }); ANC.push([RD, DUR]); }
async function init(words, sty, script, base, dur) {
  RD = DUR; if (base) setWarp(words, base, dur);
  cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; main = cv.getContext('2d'); WC = mk(1080, 1920); world = WC.getContext('2d'); c = main;
  await Promise.all(['900 30px Montserrat', '800 30px Montserrat'].map(f => document.fonts.load(f, 'AÉ€'))); CAPG = groupCaps(words, script);
  VIG = mk(270, 480); const v = VIG.getContext('2d'), g = v.createRadialGradient(135, 235, 120, 135, 240, 300); g.addColorStop(0, 'rgba(12,8,20,0)'); g.addColorStop(.6, 'rgba(12,8,20,.12)'); g.addColorStop(1, 'rgba(12,8,20,.55)'); v.fillStyle = g; v.fillRect(0, 0, 270, 480);
}
const shotAt = t => { let i = 0; while (i + 1 < SHOTS.length && t >= SHOTS[i + 1].a) i++; return i; };
function drawWorld(i) {
  const s = SHOTS[i], b = i + 1 < SHOTS.length ? SHOTS[i + 1].a : DUR, u = ramp(T, s.a, b), D = decor(s.bg), e = 1 - outc(ramp(T, s.a, s.a + .22)); let z = 1 + .045 * (i % 2 ? 1 - u : u) + e * .14; for (const [t, k] of s.zoom || []) z += k * back(ramp(T, t, t + .22)); const fx = s.fx || 288, fy = s.fy || 560, dx = Math.sin(i * 2.1) * 5 * (u - .5) * 2;
  c.setTransform(K, 0, 0, K, 0, 0); c.save(); c.translate(fx, fy); c.scale(z, z); c.translate(-fx + dx, -fy); c.drawImage(s.flou ? D.b : D.a, X0, Y0, 666, 1114); if (s.nuit) { c.fillStyle = `rgba(14,12,48,${s.nuit})`; c.fillRect(X0, Y0, 666, 1114); } c.lineJoin = 'round'; s.w && s.w(); c.restore();
  c.save(); const z2 = z * 1.05; c.translate(288, 700); c.scale(z2, z2); c.translate(-288 + dx * 3, -700); c.drawImage(D.f, X0, Y0 + 6, 666, 1114); c.restore(); if (s.nuit) { c.fillStyle = `rgba(14,12,48,${s.nuit * .45})`; c.fillRect(0, 0, 576, 1024); } c.drawImage(VIG, 0, 0, 576, 1024);
}
function frame(rt) {
  const t = warp(rt); T = t; const i = shotAt(t), s = SHOTS[i], q = t - s.a, bl = i && q < .15 ? (1 - q / .15) * 15 : 0; if (i) evt(s.a, 'whoosh');
  if (bl > .5) { using(world, () => drawWorld(i)); c.setTransform(1, 0, 0, 1, 0, 0); c.filter = `blur(${bl}px)`; c.drawImage(WC, -20, -36, 1120, 1992); c.filter = 'none'; } else drawWorld(i);
  let sx = 0, sy = 0; for (const [, [k, kind]] of EV) if (kind === 'slam') { const d = t - k; if (d > 0 && d < .22) { sx = Math.sin(d * 95) * 6 * (1 - d / .22); sy = Math.cos(d * 80) * 5 * (1 - d / .22); } }
  if (sx || sy) { c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(cv, sx * K, sy * K); }
  c.setTransform(K, 0, 0, K, 0, 0); c.lineJoin = 'round'; s.o && s.o(); hud(t); caption(rt);
  if (t < .12) { c.fillStyle = `rgba(255,255,255,${.5 * (1 - t / .12)})`; c.fillRect(0, 0, 576, 1024); }
}
function hud(t) {
  if (t < TITLE.out) { const k = pop(0, .3) * (1 + .012 * Math.sin(t * 5)); at(288, 0, () => { TITLE.l.forEach((s, j) => TX(s, 0, TITLE.y[j], TITLE.z[j], JAUNE, { sw: 17, sh: 6, max: 520 })); const w = TW(TITLE.sub, 24) + 34, y = TITLE.ys; R(-w / 2, y - 18 + 5, w, 42, 7, INK, 3); R(-w / 2, y - 22, w, 42, 7, ROUGE, 3.4); TX(TITLE.sub, 0, y, 24, '#fff'); }, .6 + .4 * k); return; }
  const w = TW(PILL, 21, 2) + 36; R(288 - w / 2, 127, w, 33, 16.5, NAVY, 2.6); TX(PILL, 289, 144.5, 20, JAUNE, { ls: 2 });
  let h = null; for (const k of HEAD) if (t >= k[0]) h = k; if (h) { const q = outc(ramp(t, h[0], h[0] + .2)); at(288, 200, () => { h[1] && TX(h[1], 0, -16, 27, '#fff', { sw: 9, sh: 3, max: 440 }); TX(h[2], 0, h[1] ? 21 : -4, 37, JAUNE, { sw: 11, sh: 4, max: 440 }); }, lerp(1.22, 1, q), (1 - q) * -.06); if (h[3]) { const a = pop(h[0] + .08), w2 = TW(h[3], 17) + 30; at(12 + w2 / 2, 279, () => { R(-w2 / 2, -16, w2, 33, 16.5, '#fff', 3); const m = h[3].match(/^(.*?)(\d+)$/), wa = TW(h[3], 17); TX(m[1], -wa / 2, 1, 17, INK, { al: 'left' }); TX(m[2], wa / 2, 1, 17, ROUGE, { al: 'right' }); }, a); } }
}
function caption(t) {
  const g = CAPG.find(q => t >= q.a - .03 && t < q.b - .03); if (!g) return; const z = 33, sp = 11, W = g.w.map(w => TW(w.s, w.key ? z - 1 : z) + (w.key ? 24 : 0)), tot = W.reduce((a, b) => a + b, 0) + sp * (g.w.length - 1), k = Math.min(1, 440 / tot), p = lerp(.8, 1, back(ramp(t, g.a - .03, g.a + .11)));
  c.save(); c.translate(274, 738); c.scale(k * p, k * p); let x = -tot / 2; g.w.forEach((w, i) => { const cx = x + W[i] / 2, said = t >= w.a - .03; if (w.key) { const q = said ? back(ramp(t, w.a - .03, w.a + .14)) : 0; at(cx, 0, () => { R(-W[i] / 2, -21 + 5, W[i], 43, 7, INK, 2.6); R(-W[i] / 2, -22, W[i], 43, 7, said ? VERT : '#fff', 3); TX(w.s, 0, .5, z - 1, INK); }, said ? lerp(.82, 1, q) : .82, said ? -.07 * (1 - q) : -.05); } else TX(w.s, cx, 0, z, said ? JAUNE : '#fff', { sw: 9.5, sh: 3 }); x += W[i] + sp; }); c.restore();
}
async function grab(t, q) { frame(t); const b = await new Promise(r => cv.toBlob(r, 'image/jpeg', q || .95)); const u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }
/* prépare les événements (tremblements + bruitages) avant le rendu : chaque segment parallèle les connaît tous */
function scan() { for (let t = 0; t < RD; t += .1) frame(t); return [...EV.values(), ...SFX].map(([t, k, d]) => [warp(t, 1, 0), k, d]); }
