/* Doodle engine — bonshommes dessinés sur parchemin. Espace de dessin : 576×1024 (rendu ×1.875 = 1080×1920). */
'use strict';
const W = 576, H = 1024, K = 1080 / W, GROUND = 915;
/* thème : 'cahier' (style de la chaîne) ou 'parchemin' (anciennes vidéos) */
let INK = '#1f1813', SKIN = '#ead8b8', CAHIER = false, OPN = 0;
const VIOLET = '#7b3fe4', ORANGE = '#ff7a1a', JAUNE = '#ffd23f';
function setTheme(t) { CAHIER = t === 'cahier'; if (CAHIER) { INK = '#1d1838'; SKIN = '#ffeccb'; return; }
  // style de référence : « toi » foulard rouge, l'ami foulard bleu, les autres reconnaissables à leur couvre-chef
  Object.assign(BANDE, { nino: ['#d3382f', 4], lila: ['#2f63c9', 9], max: ['#4f9a58', 3], zoe: ['#c45f94', 6], tom: ['#b98a2c', 8] });
  Object.assign(HATS, { nino: () => {}, lila: () => {}, max: PLUS.green, zoe: HATS.bun, tom: PLUS.beanie });
  pixel = () => {}; // pas de mascotte
  gomme = (t0, d, x, y, w, h, fn) => alpha(1 - ramp(T, t0, t0 + d), fn);
}
let GHOST = false; // silhouette en pointillés
let LWK = 1; // amincit les traits pendant une plongée
let c, T = 0, hand = null, meas = null, sk = null;
const TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ramp = (t, a, b) => clamp((t - a) / (b - a));
const io = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
const outc = k => 1 - Math.pow(1 - k, 3);
const back = k => k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.7 * Math.pow(k - 1, 3) + 1.7 * Math.pow(k - 1, 2);
const rnd = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const osc = (f, ph = 0) => Math.sin((T * f + ph) * TAU);
/* keyframes [[t,v],...] : transition de durée d démarrant à t */
function kf(keys, t, d = .45, ez = io) {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++) { const [k, n, dd] = keys[i]; if (t < k) break; v = lerp(v, n, ez(clamp((t - k) / (dd || d)))); }
  return v;
}
const step = (keys, t) => { let r = keys[0]; for (const k of keys) if (t >= k[0]) r = k; return r; };

/* ---------- tracé ---------- */
const cache = new Map(); const NS = 'http://www.w3.org/2000/svg'; let SVG = null;
function shade(hex, k) { const n = parseInt(hex.slice(1), 16), f = v => Math.round(clamp(k > 0 ? v + (255 - v) * k : v * (1 + k), 0, 255)); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; }
/* léger dégradé haut clair → bas foncé, comme les aplats des références */
function paint(g, col) {
  if (CAHIER) return col; // aplats francs, façon impression riso
  if (!/^#[0-9a-f]{6}$/i.test(col) || col === INK || col === SKIN) return col;
  if (!g.bb) { if (!SVG) { SVG = document.createElementNS(NS, 'svg'); SVG.style.cssText = 'position:absolute;width:0;height:0'; document.body.appendChild(SVG); } SVG.appendChild(g.el); const b = g.el.getBBox(); SVG.removeChild(g.el); g.bb = [b.y, b.height, b.width]; g.gr = {}; }
  if (g.bb[1] < 14 || g.bb[2] < 14) return col;
  if (!g.gr[col]) { const q = c.createLinearGradient(0, g.bb[0], 0, g.bb[0] + g.bb[1]); q.addColorStop(0, shade(col, .13)); q.addColorStop(.45, col); q.addColorStop(1, shade(col, -.14)); g.gr[col] = q; }
  return g.gr[col];
}
function geo(d) {
  let g = cache.get(d); if (g) return g;
  const e = document.createElementNS(NS, 'path'); e.setAttribute('d', d);
  g = { p2: new Path2D(d), el: e, len: e.getTotalLength() };
  if (cache.size > 6000) cache.clear();
  cache.set(d, g); return g;
}
function P(d, o = {}) {
  if (GHOST) o = o.stroke === null ? { ...o, fill: null } : { ...o, fill: null, stroke: '#7d6a4c', w: 3.4, dash: [9, 9] };
  const { fill, w = 4.6, a = 1 } = o; const stroke = o.stroke === undefined ? INK : o.stroke;
  const g = geo(d); const L = stroke ? g.len : 0;
  if (meas) { meas.len += L; return; }
  c.save(); c.lineCap = o.cap || 'round'; c.lineJoin = 'round'; c.globalAlpha *= a;
  let off = 0; if (CAHIER) { const q = (OPN++ % 97) + Math.floor(T * 8) * 13.7; c.translate((rnd(q) - .5) * 1.5, (rnd(q + 5) - .5) * 1.5); off = fill && stroke && L > 90 ? 3.2 * LWK * LWK : 0; }
  const fillIt = () => { if (off) { c.save(); c.translate(off, off); c.fill(g.p2); c.restore(); } else c.fill(g.p2); };
  if (sk) {
    const s0 = sk.pos, s1 = s0 + L; sk.pos = s1;
    if (sk.at < s0 || (!L && sk.at < s0 + .01 && sk.at < sk.total)) { c.restore(); return; }
    const done = sk.at >= s1;
    if (fill && done) { const ga = c.globalAlpha; c.globalAlpha = ga * clamp((sk.at - s1) / (sk.total * .06 + 1) + (sk.at >= sk.total ? 1 : 0)); c.fillStyle = paint(g, fill); fillIt(); c.globalAlpha = ga; }
    if (L) {
      c.strokeStyle = stroke; c.lineWidth = w * LWK;
      if (!done) {
        const l = sk.at - s0; c.setLineDash([l, L + 50]);
        const q = g.el.getPointAtLength(l), m = c.getTransform();
        sk.pen = [(m.a * q.x + m.c * q.y + m.e) / K, (m.b * q.x + m.d * q.y + m.f) / K];
      }
      c.stroke(g.p2);
    }
  } else {
    if (fill) { c.fillStyle = paint(g, fill); fillIt(); }
    if (stroke) { c.strokeStyle = stroke; c.lineWidth = w * LWK; if (o.dash) c.setLineDash(o.dash); c.stroke(g.p2); }
  }
  c.restore();
}
const f1 = v => Math.round(v * 10) / 10;
const line = (x1, y1, x2, y2, o) => P(`M${f1(x1)} ${f1(y1)}L${f1(x2)} ${f1(y2)}`, o);
const poly = (pts, o) => P('M' + pts.map(p => f1(p[0]) + ' ' + f1(p[1])).join('L') + 'Z', o);
/* cercle « à la main » : légère irrégularité + petit dépassement en haut */
function circ(x, y, r, o = {}, ry = r) {
  const s = o.seed || 1; let d = ''; const n = 14, pts = [];
  for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + i / n * TAU, k = 1 + (rnd(i * 3.7 + s) - .5) * .028; pts.push([x + Math.cos(a) * r * k, y + Math.sin(a) * ry * k]); }
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i + n - 1) % n], p1 = pts[i], p2 = pts[(i + 1) % n], p3 = pts[(i + 2) % n];
    if (!i) d = `M${f1(p1[0])} ${f1(p1[1])}`;
    d += `C${f1(p1[0] + (p2[0] - p0[0]) / 6)} ${f1(p1[1] + (p2[1] - p0[1]) / 6)} ${f1(p2[0] - (p3[0] - p1[0]) / 6)} ${f1(p2[1] - (p3[1] - p1[1]) / 6)} ${f1(p2[0])} ${f1(p2[1])}`;
  }
  P(d + 'Z', o);
}
const ell = (x, y, rx, ry, o) => circ(x, y, rx, o, ry);
function rr(x, y, w, h, r, o = {}) {
  const s = o.seed || (w * 1.3 + h), j = i => (rnd(s + i) - .5) * Math.min(3, w * .03); r = Math.min(r, w / 2, h / 2);
  const x0 = x + j(1), y0 = y + j(2), x1 = x + w + j(3), y1 = y + j(4), x2 = x + w + j(5), y2 = y + h + j(6), x3 = x + j(7), y3 = y + h + j(8);
  P(`M${f1(x0 + r)} ${f1(y0)}L${f1(x1 - r)} ${f1(y1)}Q${f1(x1)} ${f1(y1)} ${f1(x1)} ${f1(y1 + r)}L${f1(x2)} ${f1(y2 - r)}Q${f1(x2)} ${f1(y2)} ${f1(x2 - r)} ${f1(y2)}L${f1(x3 + r)} ${f1(y3)}Q${f1(x3)} ${f1(y3)} ${f1(x3)} ${f1(y3 - r)}L${f1(x0)} ${f1(y0 + r)}Q${f1(x0)} ${f1(y0)} ${f1(x0 + r)} ${f1(y0)}Z`, o);
}
function txt(s, x, y, size, col = INK, o = {}) {
  if (meas) return; if (sk && sk.at < sk.pos) return;
  c.save(); c.translate(x, y); if (o.r) c.rotate(o.r);
  c.font = `${o.wt || 400} ${size}px ${o.font || 'Patrick'}`; c.textAlign = o.al || 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  if (!o.font) { c.strokeStyle = col; c.lineWidth = size * .055; c.strokeText(s, 0, 0); }
  c.fillStyle = col; c.fillText(s, 0, 0); c.restore();
}
const at = (x, y, fn, r = 0, s = 1, sy = s) => { c.save(); c.translate(x, y); if (r) c.rotate(r); if (s !== 1 || sy !== 1) c.scale(s, sy); fn(); c.restore(); };
const alpha = (a, fn) => { if (a <= 0.004) return; c.save(); c.globalAlpha *= a; fn(); c.restore(); };
/* apparition élastique t0, disparition t1 */
const EV = new Map();
function pop(t0, t1, x, y, fn, o = {}) {
  if (T >= t0 && T < t0 + .2) EV.set('p' + t0, [t0, 'pop', 0]);
  if (T < t0 || T > t1 + .22) return;
  const s = back(ramp(T, t0, t0 + .34)) * (1 - io(ramp(T, t1, t1 + .2))) * (o.s || 1); if (s < .01) return;
  const sw = o.still ? 0 : osc(.45, rnd(t0 * 7) * 3) * .035;
  at(x, y + (o.still ? 0 : osc(.5, rnd(t0 * 5)) * 2.5), fn, (o.r || 0) + sw, s);
}
function sketch(t0, dur, fn, o = {}) {
  if (T >= t0 && T < t0 + .2) EV.set('s' + t0, [t0, 'pen', dur]);
  if (T < t0 - .22) return;
  const p = (T - t0) / dur;
  if (p >= 1) { fn(); if (T < t0 + dur + .3 && !o.nohand) { const q = sketch.last[t0]; if (q) setHand(q, outc(ramp(T, t0 + dur + .02, t0 + dur + .3)), o.from); } return; }
  meas = { len: 0 }; fn(); const total = meas.len; meas = null;
  sk = { at: Math.max(.5, p * total), total, pos: 0, pen: null }; if (p >= 0) fn(); else { c.save(); c.globalAlpha = 0; fn(); c.restore(); }
  const pen = sk.pen; sk = null;
  if (pen) sketch.last[t0] = pen;
  if (pen && !o.nohand) setHand(pen, p < 0 ? 1 - outc(ramp(T, t0 - .22, t0)) : 0, o.from);
}
sketch.last = {};
function setHand(pen, off, from) { hand = { x: pen[0], y: pen[1], off, from: from || 'r' }; }
function drawHand() {
  if (!hand) return; if (CAHIER) return drawPaw(); const { x, y, off, from } = hand; const b = from === 'b';
  c.save(); c.translate(x + (b ? 90 : 420) * off, y + (b ? 420 : 30) * off); if (b) c.rotate(.86); c.scale(.281, .281); c.translate(-110, -440);
  const SK = '#f8c79c', w = 14;
  c.shadowColor = 'rgba(50,30,10,.38)'; c.shadowBlur = 26; c.shadowOffsetX = 10; c.shadowOffsetY = 20;
  const pen = () => at(110, 440, () => {
    P('M-2 -4L38 -17L38 17L-2 6Z', { fill: '#15110f', w: 8 }); P('M36 -20L74 -24L74 24L36 20Z', { fill: '#fff', w: 10 });
    rr(74, -37, 380, 74, 8, { fill: '#f7f7f5', w, seed: 3 }); P('M440 -38L520 -38Q560 -30 560 0Q560 30 520 38L440 38Z', { fill: '#15110f', w: 10 });
    line(448, -30, 448, 30, { stroke: '#fff', w: 7 });
  }, -.715);
  for (const [a, e] of [[300, 408], [368, 418], [432, 408]]) ell(a, e, 34, 40, { fill: SK, w });
  P('M2600 587L1067 290L690 216C610 200 575 130 485 58C440 40 300 74 235 95C190 112 184 180 166 240C146 300 146 330 190 326L250 378C330 385 400 362 440 376C520 420 560 402 622 372L1067 460L2600 778Z', { fill: SK, w });
  c.shadowColor = 'transparent';
  P('M258 155C276 190 262 232 236 282', { w }); P('M270 192L345 196', { w });
  pen();
  P('M462 256C430 278 335 264 292 281C240 296 212 342 246 376C300 392 390 360 436 374', { fill: SK, w }); P('M470 262C500 300 480 350 440 366L380 340Z', { fill: SK, stroke: null });
  c.restore();
}
function burst(t0, x, y, R, col = INK, n = 14, dur = .45) {
  const k = ramp(T, t0, t0 + dur); if (k <= 0 || k >= 1) return; const e = outc(k);
  for (let i = 0; i < n; i++) { const a = i / n * TAU + rnd(i) * .2, r0 = R * (.75 + .5 * e), r1 = r0 + 18 * (1 - k) + 4; line(x + Math.cos(a) * r0, y + Math.sin(a) * r0, x + Math.cos(a) * r1, y + Math.sin(a) * r1, { stroke: col, w: 3.2, a: 1 - k }); }
}
function confetti(t0, t1, x, y, wd, ht, n = 36) {
  if (T < t0 || T > t1 + .5) return; const cols = ['#e04545', '#3f79d8', '#f3b63a', '#59b35a', '#c45fb5'];
  for (let i = 0; i < n; i++) { const st = t0 + rnd(i) * .8, q = T - st; if (q < 0) continue; const yy = ((q * (70 + 50 * rnd(i + 9))) % ht);
    alpha(clamp(q * 5) * clamp((t1 + .5 - T) * 3) * clamp((ht - yy) / 40), () => at(x + (rnd(i + 3) - .5) * wd + osc(.8, rnd(i)) * 6, y + yy, () => { c.fillStyle = cols[i % 5]; c.fillRect(-4, -2.5, 8, 5); }, q * 4 + i)); }
}

/* ---------- personnages ---------- */
const EY = {
  dot: (x, y) => ell(x, y, 5.4, 7.6, { fill: INK, stroke: null }), wide: (x, y) => ell(x, y, 7, 10, { fill: INK, stroke: null }),
  happy: (x, y) => P(`M${f1(x - 9)} ${f1(y + 4)}Q${f1(x)} ${f1(y - 11)} ${f1(x + 9)} ${f1(y + 4)}`, { w: 4 }),
  closed: (x, y) => P(`M${f1(x - 9)} ${f1(y)}Q${f1(x)} ${f1(y + 5)} ${f1(x + 9)} ${f1(y)}`, { w: 4 }),
  half: (x, y) => { ell(x, y + 2, 5.4, 6, { fill: INK, stroke: null }); P(`M${f1(x - 9)} ${f1(y - 4)}L${f1(x + 9)} ${f1(y - 3)}`, { w: 4 }); },
  star: (x, y) => star(x, y, 13), roll: (x, y) => { ell(x, y, 10, 11, { fill: '#fff', w: 3 }); ell(x + 2, y - 5, 4, 5, { fill: INK, stroke: null }); }
};
const MO = {
  flat: () => P('M-19 24Q0 26 19 23'), smile: () => P('M-21 18Q0 38 21 17'), frown: () => P('M-18 30Q0 14 18 30'),
  wavy: () => P('M-22 25Q-14 17 -8 25T6 25T21 23', { w: 4.2 }), smirk: () => P('M-14 25Q6 32 20 18'),
  grin: () => { P('M-29 12Q0 20 29 11Q26 43 0 43Q-26 43 -29 12Z', { fill: '#3b0f12', w: 4 }); P('M-14 38Q0 26 15 37Q8 42 0 42Q-8 42 -14 38Z', { fill: '#d9555a', stroke: null }); },
  oval: () => ell(0, 28, 9, 13, { fill: '#2a1210', w: 3 }), yell: () => { ell(0, 28, 17, 15, { fill: '#3b0f12', w: 4 }); P('M-10 37Q0 30 10 37Q0 44 -10 37Z', { fill: '#d9555a', stroke: null }); },
  teeth: () => { P('M-22 31Q0 16 22 31L18 38Q0 27 -19 38Z', { fill: '#fff', w: 4 }); P('M-10 23.5L-9 33M0 21.5L0 31M10 23.5L9 33M-20 34.5Q0 21 20 34', { w: 2 }); }
};
/* visage : yeux, bouche, sourcils [hauteur, inclinaison] */
const FACES = {
  neutral: ['dot', 'flat'], smile: ['dot', 'smile'], happy: ['happy', 'grin'], joy: ['dot', 'grin'], proud: ['happy', 'smile'],
  sad: ['dot', 'frown', [0, -5]], worry: ['dot', 'wavy', [-3, -5]], shock: ['wide', 'oval', [-10, 0]], angry: ['dot', 'teeth', [5, 9]], mad: ['dot', 'yell', [5, 8]],
  tired: ['half', 'flat', [2, -4]], dead: ['half', 'frown', [2, -5]], sleep: ['closed', 'flat'], sigh: ['closed', 'frown', [0, -5]], star: ['star', 'grin'], roll: ['roll', 'flat', [-6, 0]],
  yawn: ['closed', 'oval', [-4, -4]], fake: ['dot', 'grin', [-2, -6]], smirk: ['dot', 'smirk', [-2, 3]], cry: ['dot', 'frown', [0, -6]]
};
function head(x, y, r, name, o = {}) {
  at(x, y, () => {
    if (o.behind) o.behind();
    circ(0, 0, 54, { fill: o.col || SKIN, w: 5.2, seed: o.seed || 4 });
    const [e, m, b] = FACES[name] || FACES.neutral, lx = (o.look || 0) * 13, ly = (o.lookY || 0) * 8;
    const bk = (T + (o.seed || 0) * .37) % 2.9; const eye = (bk < .11 && ['dot', 'wide', 'half'].includes(e)) ? 'closed' : e;
    at(lx, ly, () => {
      EY[eye](-17, -4); EY[eye](17, -4);
      if (b) for (const s of [-1, 1]) line(s * 27, -21 + b[0] - b[1] * .9, s * 9, -21 + b[0] + b[1] * .9, { w: 3.8 });
      const talk = o.talk && Math.floor(T * 9) % 2; (MO[talk ? (m === 'frown' || m === 'wavy' ? 'oval' : 'yell') : m])();
      if (o.blush) for (const s of [-1, 1]) ell(s * 33, 12, 9, 5, { fill: '#e88a80', stroke: null, a: .55 });
      if (name === 'cry') for (const s of [-1, 1]) { const q = (T * 1.3 + (s > 0 ? .5 : 0)) % 1; drop(s * 19, 8 + q * 36, .6, 1 - q); }
    });
    if (o.sweat) { const q = (T * .9) % 1; drop(44, -26 + q * 26, .8, 1 - q); }
    if (o.hat) o.hat();
  }, o.tilt || 0, r / 54);
}
const drop = (x, y, s = 1, a = 1) => at(x, y, () => P('M0 -12Q9 2 6 7Q0 13 -6 7Q-9 2 0 -12Z', { fill: '#8cc4ea', stroke: '#3f7fb5', w: 2.4, a }), 0, s);
const POSE = { down: [42, 68], hips: [18, 48], head: [62, -62], up: [58, -76], cheer: [76, -58], chin: [16, -8], phone: [36, 18], fwd: [84, 6], thumb: [62, -16], type: [56, 40], hold: [30, 30], shrug: [78, 8], face: [24, -36], cross: [-12, 30], limp: [26, 84], point: [92, -22], knee: [34, 74] };
let HEADPOS = [0, 0, 54];
/* o: x,y,s,face,arms:[g,d] (noms de pose ou [x,y]), legs, walk(phase), scarf, dir, lean … → renvoie position monde des mains */
function fig(o) {
  const s = o.s || 1, y = o.y === undefined ? GROUND : o.y, sit = o.legs === 'sit', walk = o.walk || 0;
  const hh = sit ? 34 : 70, bob = walk ? Math.abs(Math.sin(o.phase)) * 5 : osc(.42, (o.seed || 0) * .2) * 1.6, hands = [];
  if (!o.noshadow) at(o.x, (o.shY || y) + 5, () => ell(0, 0, 57, 9, { fill: '#6d5636', stroke: null, a: .27 }), 0, s);
  at(o.x, y - (o.hop || 0), () => {
    const lean = o.lean || 0, nx = lean * 40, neck = -hh - 108 + bob, sh = neck + 15, sc = o.scarf || '#d3382f';
    // jambes
    if (sit) { P(`M0 ${-hh}Q-31 ${-hh - 2} -33 -2`); P(`M0 ${-hh}Q31 ${-hh - 2} 33 -2`); }
    else if (walk > .02) for (const q of [0, Math.PI]) { const a = Math.sin(o.phase + q) * 38 * walk, l = Math.max(0, Math.cos(o.phase + q)) * 18 * walk; P(`M0 ${f1(-hh + bob)}Q${f1(a * .4 + 9 * (o.dir || 1))} ${f1(-36 - l * .6)} ${f1(a)} ${f1(-l)}`); }
    else if (o.legs === 'kneel') { P(`M0 ${-hh}Q-20 -30 -34 -2`); P(`M0 ${-hh}Q30 -40 28 -2`); }
    else { P(`M0 ${f1(-hh + bob)}L-36 0`); P(`M0 ${f1(-hh + bob)}L36 0`); }
    P(`M0 ${f1(-hh + bob)}Q${f1(nx * .3)} ${f1(-hh - 55)} ${f1(nx)} ${f1(neck - 4)}`);
    // bras
    const arms = o.arms || ['down', 'down'];
    const arm = i => {
      const sd = i ? 1 : -1; let p = arms[i]; p = typeof p === 'string' ? POSE[p] : p; let hx = nx + sd * p[0], hy = sh + p[1];
      if (walk > .05 && arms[i] === 'down') { hx = nx + Math.sin(o.phase + (i ? 0 : Math.PI)) * 46; hy = sh + 58; }
      const dx = hx - nx, dy = hy - sh, d = Math.hypot(dx, dy), h = Math.sqrt(Math.max(0, 52 * 52 - d * d / 4)), px = -dy / (d || 1), py = dx / (d || 1);
      const sg = (px * sd + py * .7) > 0 ? 1 : -1, cx = nx + dx / 2 + px * sg * h * 1.45, cy = sh + dy / 2 + py * sg * h * 1.45;
      P(`M${f1(nx)} ${f1(sh)}Q${f1(cx)} ${f1(cy)} ${f1(hx)} ${f1(hy)}`); hands[i] = [o.x + hx * s, y - (o.hop || 0) + hy * s];
    };
    if (!o.armsFront) { arm(0); arm(1); }
    // foulard
    const sway = osc(.5, .2) * 3 - (o.vx || 0) * 26;
    P(`M${f1(nx - 27)} ${f1(neck + 4)}Q${f1(nx)} ${f1(neck + 9)} ${f1(nx + 24)} ${f1(neck + 3)}`, { stroke: sc, w: 8.5 }); P(`M${f1(nx + 17)} ${f1(neck + 6)}Q${f1(nx + 18)} ${f1(neck + 28)} ${f1(nx + 16 + sway)} ${f1(neck + 52 - Math.abs(sway) * .4)}`, { stroke: sc, w: 8 });
    if (o.tie) { P(`M${f1(nx - 6)} ${f1(neck + 12)}L${f1(nx + 6)} ${f1(neck + 12)}L${f1(nx + 10)} ${f1(neck + 58)}L${f1(nx)} ${f1(neck + 70)}L${f1(nx - 10)} ${f1(neck + 58)}Z`, { fill: '#e8912d', w: 3.5 }); }
    if (o.mark) HEADPOS = [o.x + (nx + lean * 8) * s, y - (o.hop || 0) + (neck - 54) * s, 54 * s];
    head(nx + lean * 8, neck - 54, 54, o.face, { look: o.look, lookY: o.lookY, talk: o.talk, hat: o.hat, seed: o.seed, sweat: o.sweat, blush: o.blush, tilt: (o.tilt || 0) + lean * .12, behind: o.behind });
    if (o.armsFront) { arm(0); arm(1); }
  }, 0, s * (o.sx || 1), s * (o.sy || 1));
  return hands;
}
const HATS = {
  cap: () => { P('M-46 -30Q-40 -74 2 -72Q42 -70 47 -30Q0 -46 -46 -30Z', { fill: '#4a8fd6' }); P('M42 -33Q74 -36 86 -22Q62 -14 38 -26Z', { fill: '#2f6cb0' }); circ(1, -74, 6, { fill: '#f3c33c', w: 3 }); },
  bun: () => { circ(2, -72, 21, { fill: '#a45f35' }); P('M-54 -8Q-56 -58 0 -58Q56 -58 54 -8Q36 -34 0 -36Q-36 -34 -54 -8Z', { fill: '#a45f35' }); },
  dad: () => { P('M-54 -10Q-60 -34 -44 -40Q-50 -10 -46 4ZM54 -10Q60 -34 44 -40Q50 -10 46 4Z', { fill: '#9b9690' }); circ(-17, -4, 14, { w: 3.4 }); circ(17, -4, 14, { w: 3.4 }); line(-3, -4, 3, -4, { w: 3.4 }); P('M-24 20Q-10 8 0 16Q10 8 24 20Q10 24 0 20Q-10 24 -24 20Z', { fill: '#9b9690', w: 3 }); },
  crown: () => { P('M-34 -46L-40 -86L-19 -66L0 -94L19 -66L40 -86L34 -46Q0 -56 -34 -46Z', { fill: '#f7cf3e' }); circ(0, -94, 5, { fill: '#d3382f', w: 3 }); circ(-40, -86, 5, { fill: '#3f79d8', w: 3 }); circ(40, -86, 5, { fill: '#3f79d8', w: 3 }); },
  shades: () => { P('M-36 -14L36 -14', { w: 5 }); for (const q of [-18, 18]) P(`M${q - 15} -14L${q + 15} -14Q${q + 15} 8 ${q} 8Q${q - 15} 8 ${q - 15} -14Z`, { fill: '#2a2a33' }); line(-24, -9, -18, 1, { stroke: '#fff', w: 2.6 }); line(12, -9, 18, 1, { stroke: '#fff', w: 2.6 }); },
  /* masque jaune souriant (« tout va bien ») */
  mask: () => { circ(0, 0, 58, { fill: '#ffd93b', w: 5.4, seed: 8 }); P('M-31 -8Q-21 -24 -11 -8M11 -8Q21 -24 31 -8', { w: 5 }); P('M-33 8Q0 16 33 8Q30 44 0 44Q-30 44 -33 8Z', { fill: '#5a1a1c', w: 4.6 }); P('M-14 39Q0 28 15 38Q0 47 -14 39Z', { fill: '#e2595f', stroke: null }); },
  beard: k => { P(`M-40 14Q-20 6 -14 14Q0 6 14 14Q20 6 40 14Q${44} ${40 + 46 * k} ${14 + 4 * Math.sin(T * 3)} ${50 + 118 * k}Q-2 ${60 + 124 * k} ${-14 + 4 * Math.sin(T * 3)} ${48 + 112 * k}Q-44 ${40 + 40 * k} -40 14Z`, { fill: '#f4f2ec', w: 4.4 }); P(`M-14 40Q-10 ${60 + 40 * k} -6 ${50 + 80 * k}M12 40Q12 ${60 + 30 * k} 6 ${50 + 70 * k}`, { stroke: '#bdb8ac', w: 3 }); P('M-14 24Q0 32 14 24'); },
  phones: () => { P('M-52 -6Q-56 -66 0 -66Q56 -66 52 -6', { w: 7 }); rr(-64, -14, 18, 34, 8, { fill: '#5aa9dd' }); rr(46, -14, 18, 34, 8, { fill: '#5aa9dd' }); }
};
const PLUS = {
  beanie: () => { P('M-52 -26Q-48 -72 0 -72Q48 -72 52 -26Z', { fill: '#f0b73a' }); rr(-57, -38, 114, 20, 6, { fill: '#ffe08a' }); circ(0, -80, 12, { fill: '#fffefb' }); },
  green: () => { P('M-46 -30Q-40 -74 2 -72Q42 -70 47 -30Q0 -46 -46 -30Z', { fill: '#5bb062' }); P('M42 -33Q74 -36 86 -22Q62 -14 38 -26Z', { fill: '#3f8d47' }); }
};
/* le Papier : la déclaration d'impôts sur pattes, poil à gratter récurrent */
function papier(x, y, s, o = {}) {
  const hop = o.hop || 0, hands = [];
  at(x, y + 4, () => ell(0, 0, 46, 8, { fill: '#6d5636', stroke: null, a: .27 }), 0, s);
  at(x, y - hop, () => {
    const wk = o.walk ? Math.sin(T * 17) * 9 : 0;
    P(`M-18 -34Q-20 -16 ${f1(-19 + wk)} -1L${f1(-29 + wk)} -1`); P(`M18 -34Q20 -16 ${f1(19 - wk)} -1L${f1(29 - wk)} -1`);
    const A = o.arms || [[-62, -58], [62, -58]]; const sx = [-48, 48];
    A.forEach((p, i) => { P(`M${sx[i]} -84Q${f1(sx[i] + (i ? 20 : -20))} ${f1((-84 + p[1]) / 2 + 14)} ${p[0]} ${p[1]}`); hands[i] = [x + p[0] * s, y - hop + p[1] * s]; });
    at(0, -98, () => {
      P('M-50 -66L28 -68L50 -46L49 66L-51 67Z', { fill: '#fdfcf8', w: 5 }); P('M28 -68L29 -45L50 -46Z', { fill: '#d9d4c8', w: 3.6 });
      txt(o.title || 'IMPÔTS', -8, -47, 23, '#c93040');
      for (const [a, b] of [[-38, 34], [-38, 20]]) { } P('M-38 44L36 43M-38 55L14 55', { stroke: '#aaa59b', w: 3 });
      const ey = o.face === 'sweet';
      for (const q of [-17, 17]) { ey ? EY.happy(q, -12) : ell(q, -12, 5.5, 7.5, { fill: INK, stroke: null }); if (!ey) line(q * 1.75, -31, q * .45, -21, { w: 4.2 }); }
      if (ey) P('M-15 7Q0 22 15 7'); else if (o.face === 'smirk') P('M-14 14Q4 20 18 6'); else { P('M-26 6Q0 12 26 5Q22 33 0 33Q-22 33 -26 6Z', { fill: '#3b0f12', w: 4 }); P('M-20 8L-13 17L-6 10L0 18L7 10L13 17L20 8Z', { fill: '#fff', stroke: null }); }
    }, o.tilt || osc(1.1) * .03);
  }, 0, s);
  return hands;
}

/* ---------- objets / icônes (centrés sur 0,0) ---------- */
const RED = '#d3382f';
function star(x, y, r, o = {}) { const p = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .45 : r; p.push([x + Math.cos(a) * q, y + Math.sin(a) * q]); } poly(p, { fill: '#ffd34a', stroke: '#d9922a', w: 3, ...o }); }
const I = {
  cloud(rx = 120, ry = 66, o = {}) { let d = ''; const n = 13; for (let i = 0; i <= n; i++) { const a = -2 + i / n * TAU, x = Math.cos(a) * rx, y = Math.sin(a) * ry; if (!i) { d = `M${f1(x)} ${f1(y)}`; continue; } const m = -2 + (i - .5) / n * TAU, g = 1.13 + rnd(i % n) * .06; d += `Q${f1(Math.cos(m) * rx * g)} ${f1(Math.sin(m) * ry * g)} ${f1(x)} ${f1(y)}`; } P(d + 'Z', { fill: '#fffefb', ...o }); },
  speech(rx = 90, ry = 54, tx = 30, ty = 86, o = {}) { P(`M${f1(tx * .3 - 14)} ${f1(ry * .95)}C${f1(-rx * 1.2)} ${f1(ry * .8)} ${f1(-rx * 1.15)} ${f1(-ry)} 0 ${-ry}C${f1(rx * 1.15)} ${-ry} ${f1(rx * 1.2)} ${f1(ry * .8)} ${f1(tx * .3 + 18)} ${f1(ry * .93)}L${tx} ${ty}Z`, { fill: '#fffefb', ...o }); },
  mini(fn) { I.cloud(44, 34); fn(); },
  house(col = '#c0453b') { rr(-28, -10, 56, 44, 2, { fill: '#f3e3bd' }); P('M-38 -8L0 -42L38 -8Z', { fill: col }); rr(-8, 8, 16, 26, 1, { fill: '#4a9a86', w: 3.4 }); },
  bolt() { P('M8 -38L-20 6L-2 6L-10 38L22 -10L3 -10Z', { fill: '#ffd34a' }); },
  shield() { P('M0 -38Q16 -26 32 -28Q34 18 0 38Q-34 18 -32 -28Q-16 -26 0 -38Z', { fill: '#a9c0d6' }); P('M0 -20L0 20M-17 -4L17 -4', { stroke: RED, w: 9 }); },
  tv() { P('M-14 -44L0 -26L16 -46', { w: 4 }); rr(-38, -27, 76, 54, 8, { fill: '#474c58' }); rr(-30, -20, 60, 40, 4, { fill: '#d8eaf6', w: 3 }); P('M-9 -13L15 0L-9 13Z', { fill: RED, w: 3 }); },
  wifi() { P('M-32 -10Q0 -38 32 -10M-20 4Q0 -14 20 4', { stroke: '#3f79d8', w: 7 }); circ(0, 18, 6, { fill: '#3f79d8', stroke: null }); },
  pump() { rr(-26, -34, 38, 68, 5, { fill: '#e0534a' }); rr(-18, -26, 22, 18, 2, { fill: '#d8eaf6', w: 3 }); P('M12 -16Q30 -20 28 0L28 16Q27 26 20 20L20 4L12 2', { w: 4.6 }); line(-32, 35, 18, 35, { w: 6 }); },
  wrench() { at(0, 0, () => { P('M-7 38L-7 -6Q-22 -14 -18 -32L-8 -20L4 -20L14 -32Q20 -14 7 -6L7 38Q0 44 -7 38Z', { fill: '#b9c0c6' }); }, .7); },
  parking() { rr(-28, -40, 56, 56, 6, { fill: '#2f6cc4' }); txt('P', 0, -11, 48, '#fff'); line(0, 17, 0, 44, { w: 6 }); },
  key() { circ(-18, 0, 15, { fill: '#f7cf3e' }); circ(-18, 0, 5, { fill: SKIN, w: 3 }); P('M-3 -4L34 -4L34 12L26 12L26 4L18 4L18 10L11 10L11 4L-3 4Z', { fill: '#f7cf3e', w: 3.6 }); },
  doc(t, col = '#fdfcf8') { rr(-28, -37, 56, 74, 3, { fill: col }); if (t) txt(t, 0, -20, 16, '#c93040'); P('M-17 -4L17 -5M-17 9L17 9M-17 22L6 22', { stroke: '#9b968c', w: 3.2 }); },
  bill(s = 1) { at(0, 0, () => { rr(-34, -18, 68, 36, 3, { fill: '#9fce8f', w: 3.8 }); circ(0, 0, 11, { fill: '#d4ebc7', w: 2.8 }); txt('€', 0, 1, 18, '#2f6b35'); }, 0, s); },
  coin(r = 17) { circ(0, 0, r, { fill: '#f7cf3e', w: 4 }); txt('€', 0, 1, r * 1.35, '#8a5a12'); },
  clock(h, m, r = 44) { circ(0, 0, r, { fill: '#fff', w: 5 }); for (let i = 0; i < 12; i++) { const a = i * TAU / 12; line(Math.sin(a) * r * .82, -Math.cos(a) * r * .82, Math.sin(a) * r * .72, -Math.cos(a) * r * .72, { w: 2.6 }); } line(0, 0, Math.sin(h) * r * .45, -Math.cos(h) * r * .45, { w: 5 }); line(0, 0, Math.sin(m) * r * .7, -Math.cos(m) * r * .7, { stroke: RED, w: 3.6 }); circ(0, 0, 3, { fill: INK, stroke: null }); },
  cal(t = '', big) { rr(-40, -36, 80, 78, 6, { fill: '#fdfcf8' }); P('M-39 -14L-39 -31Q-38 -36 -33 -36L33 -36Q39 -36 39 -31L39 -14Z', { fill: RED }); line(-20, -46, -20, -29, { w: 5 }); line(20, -46, 20, -29, { w: 5 }); if (big) txt(t, 0, 15, big); else for (let i = 0; i < 9; i++) P(`M${-26 + (i % 3) * 20} ${-3 + (i / 3 | 0) * 14}l12 0l0 7l-12 0Z`, { fill: '#d6cfc0', stroke: null }); },
  lock() { P('M-17 -6L-17 -24Q-16 -42 0 -42Q16 -42 17 -24L17 -6', { w: 7 }); rr(-28, -8, 56, 44, 6, { fill: '#f0b73a' }); circ(0, 10, 6, { fill: INK, stroke: null }); line(0, 12, 0, 24, { w: 5 }); },
  heart(r = 1) { at(0, 0, () => P('M0 28C-44 -2 -30 -34 -10 -28Q-2 -26 0 -14Q2 -26 10 -28C30 -34 44 -2 0 28Z', { fill: '#ec6464', stroke: '#b22c3a', w: 4 }), 0, r); },
  q(col = RED) { P('M-15 -16Q-16 -36 2 -36Q20 -35 18 -18Q16 -6 2 0L1 12', { stroke: col, w: 8 }); circ(1, 29, 5.5, { fill: col, stroke: null }); },
  ex(col = RED) { line(0, -34, 0, 10, { stroke: col, w: 8.5 }); circ(0, 28, 5.5, { fill: col, stroke: null }); },
  bag() { P('M-20 -22Q-18 -44 0 -44Q18 -44 20 -22', { w: 4 }); P('M-30 -24L30 -25L26 34L-27 34Z', { fill: '#f1ead9' }); P('M-14 -26Q-22 -52 -8 -50Q2 -46 -2 -26Z', { fill: '#6db35c', w: 3.6 }); P('M6 -26L14 -56L24 -52L20 -26Z', { fill: '#e0a556', w: 3.6 }); },
  ice() { P('M-16 0L0 42L16 0Z', { fill: '#e0a556' }); circ(-9, -12, 15, { fill: '#f3a6bd' }); circ(10, -12, 15, { fill: '#a8dcc4' }); circ(0, -28, 15, { fill: '#fff0c4' }); circ(2, -46, 5, { fill: RED, w: 3 }); },
  gift() { rr(-28, -12, 56, 44, 2, { fill: '#6aa6e0' }); rr(-33, -24, 66, 16, 2, { fill: '#6aa6e0' }); P('M-6 -24L6 -24L6 32L-6 32Z', { fill: '#f7cf3e', w: 3 }); P('M0 -24Q-28 -46 -20 -26ZM0 -24Q28 -46 20 -26Z', { fill: '#f7cf3e', w: 3.4 }); },
  pad() { P('M-24 -18Q0 -26 24 -18Q44 -14 40 16Q32 30 20 10L-20 10Q-32 30 -40 16Q-44 -14 -24 -18Z', { fill: '#6d7486' }); P('M-22 -8L-22 6M-29 -1L-15 -1', { stroke: '#fff', w: 4 }); circ(18, -5, 4, { fill: RED, stroke: null }); circ(27, 2, 4, { fill: '#f7cf3e', stroke: null }); },
  bulb() { P('M-10 22Q-9 10 -18 0Q-26 -28 0 -32Q26 -28 18 0Q9 10 10 22Z', { fill: '#ffe36b' }); P('M-9 24L9 24L7 34L-7 34Z', { fill: '#b9b4aa', w: 3.6 }); P('M-6 10L-3 -4L3 -4L6 10', { w: 2.4, stroke: '#d9922a' }); },
  thumb() { P('M-6 28L-6 -2Q6 -14 6 -30Q20 -32 18 -8L32 -8Q38 0 30 6Q36 14 28 18Q30 26 20 28Z', { fill: SKIN, w: 4 }); rr(-28, -4, 18, 34, 2, { fill: '#3f79d8', w: 4 }); },
  ball(col = '#e0534a') { P('M0 34Q-36 6 -26 -20Q-16 -40 0 -40Q16 -40 26 -20Q36 6 0 34Z', { fill: col }); P('M-14 -18Q-12 -28 -4 -30', { stroke: '#fff', w: 4 }); P('M0 34Q8 60 -4 84Q-10 100 0 118', { w: 2.6 }); },
  moon() { circ(0, 0, 32, { fill: '#fbf1b4' }); circ(8, -8, 7, { fill: '#e4d68f', stroke: null }); circ(-10, 10, 5, { fill: '#e4d68f', stroke: null }); },
  sun(r = 32) { for (let i = 0; i < 12; i++) { const a = i / 12 * TAU + T * .5, k = i % 2 ? 1.5 : 1.68; line(Math.cos(a) * r * 1.28, Math.sin(a) * r * 1.28, Math.cos(a) * r * k, Math.sin(a) * r * k, { stroke: '#e9a22e', w: 4 }); } circ(0, 0, r, { fill: '#ffd94f', stroke: '#e9a22e' }); },
  flag() { line(0, 40, 0, -44, { stroke: '#6b4a2c', w: 6 }); const w = i => Math.sin(T * 6 + i) * 3; for (let i = 0; i < 3; i++) P(`M${2 + i * 19} ${f1(-42 + w(i))}L${21 + i * 19} ${f1(-42 + w(i + 1))}L${21 + i * 19} ${f1(-4 + w(i + 1))}L${2 + i * 19} ${f1(-4 + w(i))}Z`, { fill: ['#2b4fb0', '#fff', RED][i], stroke: null }); P(`M2 ${f1(-42 + w(0))}L21 ${f1(-42 + w(1))}L40 ${f1(-42 + w(2))}L59 ${f1(-42 + w(3))}L59 ${f1(-4 + w(3))}L40 ${f1(-4 + w(2))}L21 ${f1(-4 + w(1))}L2 ${f1(-4 + w(0))}Z`, { w: 4 }); },
  phone(w = 24, h = 40, on = '#9fd0f0') { rr(-w / 2, -h / 2, w, h, 5, { fill: '#3a3f4c', w: 4 }); rr(-w / 2 + 4, -h / 2 + 5, w - 8, h - 10, 2, { fill: on, stroke: null }); },
  bench(w = 230) { line(-w / 2 + 18, 0, -w / 2 + 18, 48, { stroke: '#6b4a2c', w: 6 }); line(w / 2 - 18, 0, w / 2 - 18, 48, { stroke: '#6b4a2c', w: 6 }); for (const y of [-52, -30]) rr(-w / 2, y, w, 15, 3, { fill: '#c48a52' }); rr(-w / 2 - 6, -6, w + 12, 16, 3, { fill: '#c48a52' }); },
  cross(r = 40) { line(-r, -r, r, r, { stroke: RED, w: 9 }); line(r, -r, -r, r, { stroke: RED, w: 9 }); },
  table(w = 180, h = 78) { line(-w / 2 + 14, 0, -w / 2 + 8, h, { w: 6 }); line(w / 2 - 14, 0, w / 2 - 8, h, { w: 6 }); rr(-w / 2, -8, w, 14, 3, { fill: '#a8733f' }); },
  scarfHead(x, col, face) { at(x, 0, () => { head(0, 0, 25, face || 'proud', { seed: 7 }); P('M-14 30Q0 34 13 29M8 31L8 48', { stroke: col, w: 7 }); }); }
};

/* ---------- objets animés ---------- */
const eyes = (x, y, d = 12, o = {}) => { for (const q of [-d, d]) { ell(x + q, y, 5, 7, { fill: INK, stroke: null }); if (!o.sweet) line(x + q * 1.9, y - 17, x + q * .45, y - 10, { w: 3.6 }); } if (o.sweet) P(`M${x - 9} ${y + 11}Q${x} ${y + 19} ${x + 9} ${y + 11}`, { w: 3.6 }); else { P(`M${x - 15} ${y + 11}Q${x} ${y + 15} ${x + 15} ${y + 10}Q${x + 12} ${y + 27} ${x} ${y + 27}Q${x - 12} ${y + 27} ${x - 15} ${y + 11}Z`, { fill: '#3b0f12', w: 3.4 }); P(`M${x - 11} ${y + 13}L${x - 6} ${y + 19}L${x} ${y + 14}L${x + 6} ${y + 19}L${x + 11} ${y + 13}Z`, { fill: '#ffffff', stroke: null }); } };
/* enseigne vivante suspendue à deux ficelles : tombe, rebondit, balance */
function hang(t0, t1, x, y, fn, o = {}) {
  if (T < t0 || T > t1 + .4) return; const q = T - t0, fall = back(ramp(T, t0, t0 + .5)), up = io(ramp(T, t1, t1 + .35)), yy = lerp(-160, y, fall) - up * (y + 200), sw = Math.sin(q * 5.2) * .13 * Math.exp(-q * .9) + osc(.35, x * .01) * .02;
  c.save(); c.translate(x, -40); c.rotate(sw); const h = yy + 40; for (const k of [-1, 1]) line(k * (o.w || 22), -200, k * (o.w || 22), h - (o.h || 38), { stroke: '#6b4a2c', w: 2.8 }); at(0, h, fn, 0, o.s || 1); c.restore();
}
function dust(x, y, t0, dir = -1) { const k = ramp(T, t0, t0 + .5); if (k > 0 && k < 1) for (let i = 0; i < 4; i++) circ(x + dir * (10 + i * 9) * outc(k) * 1.8, y - 4 - rnd(i) * 16 * k, (4 + rnd(i + 3) * 5) * (1 - k * .5), { stroke: '#7d6a4c', w: 2.8, a: 1 - k }); }
Object.assign(I, {
  umbrella(k = 1, col = '#dc4a42', len = 96) { line(0, -70, 0, len, { w: 4 }); const w = 104 * k + 8, h = 66; P(`M${-w} 0Q${-w * .9} ${-h} 0 ${-h}Q${w * .9} ${-h} ${w} 0Q${w * .84} -13 ${w * .67} 0Q${w * .5} -13 ${w * .33} 0Q${w * .17} -13 0 0Q${-w * .17} -13 ${-w * .33} 0Q${-w * .5} -13 ${-w * .67} 0Q${-w * .84} -13 ${-w} 0Z`, { fill: col }); P(`M0 ${-h}Q${-w * .32} -46 ${-w * .33} -2M0 ${-h}Q${w * .32} -46 ${w * .33} -2`, { w: 3 }); },
  cart(items) { P('M-112 -92L-88 -88L-66 -26L58 -26', { w: 5.5 }); if (items) items(); P('M-84 -78L80 -78L60 -36L-68 -36Z', { fill: '#cfd6df', w: 5 }); P('M-52 -76L-44 -38M-18 -76L-16 -38M16 -76L12 -38M50 -76L40 -38M-78 -58L70 -58', { w: 2.8 }); for (const x of [-52, 46]) { circ(x, -11, 11, { fill: '#474c58' }); circ(x, -11, 3, { fill: '#fff', stroke: null }); } },
  apple() { circ(0, 0, 17, { fill: '#d9473f' }); P('M0 -16Q2 -26 9 -28', { w: 4 }); P('M2 -20Q14 -30 18 -20Q10 -14 2 -20Z', { fill: '#6db35c', w: 3 }); }, bread() { P('M-46 8Q-52 -8 -34 -12L34 -20Q50 -20 46 -4Q44 6 30 8L-34 14Q-44 16 -46 8Z', { fill: '#dba45a' }); P('M-24 -10L-18 6M-4 -13L2 4M16 -16L22 1', { w: 3 }); }, carrot() { P('M-8 -18Q0 -24 8 -18Q8 10 0 36Q-8 10 -8 -18Z', { fill: '#ee8a34' }); P('M0 -20Q-14 -34 -8 -42M0 -20Q0 -36 2 -44M0 -20Q12 -34 12 -40', { stroke: '#5da04e', w: 5 }); }, milk() { P('M-17 -20L0 -40L17 -20L17 34L-17 34Z', { fill: '#fdfcf8' }); P('M-17 -2L17 -2L17 16L-17 16Z', { fill: '#4f97dd', w: 3.4 }); },
  bird(ph = 0) { const f = Math.sin(T * 16 + ph) * 12; P(`M-26 ${f1(-f)}Q-12 ${f1(-14 - f * .3)} 0 0Q12 ${f1(-14 - f * .3)} 26 ${f1(-f)}`, { w: 4.6 }); },
  disco() { circ(0, 0, 40, { fill: '#c7d3e6' }); P('M-39 0Q0 10 39 0M-30 -26Q0 -16 30 -26M-30 26Q0 36 30 26M0 -40Q-20 0 0 40M0 -40Q20 0 0 40', { w: 2.8 }); for (let i = 0; i < 3; i++) star([-52, 50, 40][i], [-30, -36, 34][i], 8 + osc(2, i / 3) * 4); },
  sofa(col = '#6fa893') { rr(-128, -128, 256, 92, 20, { fill: col }); rr(-116, -66, 232, 42, 10, { fill: col }); for (const q of [-1, 1]) rr(q > 0 ? 104 : -148, -88, 44, 74, 16, { fill: col }); for (const q of [-1, 1]) line(q * 116, -12, q * 116, 0, { stroke: '#6b4a2c', w: 8 }); },
  lamp(on = 1) { line(0, -400, 0, -24, { w: 4 }); if (on) { c.save(); if (!meas) { const g = c.createLinearGradient(0, 0, 0, 480); g.addColorStop(0, 'rgba(255,240,150,.62)'); g.addColorStop(1, 'rgba(255,240,150,.1)'); c.fillStyle = g; c.beginPath(); c.moveTo(-34, 6); c.lineTo(34, 6); c.lineTo(190, 560); c.lineTo(-190, 560); c.fill(); } c.restore(); } circ(0, 6, 13, { fill: '#ffe36b', w: 3 }); P('M-22 -26L22 -26L50 6L-50 6Z', { fill: '#c9283e' }); },
  frame(fn, col = '#f3b9b4') { rr(-46, -54, 92, 112, 3, { fill: '#fdfcf8' }); rr(-37, -45, 74, 74, 2, { fill: col, w: 3.4 }); fn && fn(); },
  chk(col = '#d3382f') { P('M-15 -15L15 15M15 -15L-15 15', { stroke: col, w: 7 }); }
});

/* ---------- LA SIGNATURE : Pixel le chat, Nino, Lila ---------- */
/* la patte de Pixel tient le crayon (remplace la main) */
function drawPaw() {
  const { x, y, off, from } = hand, b = from === 'b', w = 5; c.save(); c.translate(x + (b ? 60 : 420) * off, y + (b ? 420 : 30) * off); if (b) c.rotate(.95);
  c.shadowColor = 'rgba(40,25,80,.28)'; c.shadowBlur = 16; c.shadowOffsetX = 6; c.shadowOffsetY = 12;
  P('M900 -8L140 -34Q104 -78 66 -72Q30 -62 34 -26Q36 8 76 14Q112 18 140 14L900 60Z', { fill: ORANGE, w }); c.shadowColor = 'transparent';
  for (const q of [190, 236, 282, 380, 426]) P(`M${q} ${f1(-31 + (q - 140) * .034)}Q${q + 14} -12 ${q + 4} 2L${q + 20} 3Q${q + 32} -12 ${q + 18} ${f1(-31 + (q - 122) * .034)}Z`, { fill: '#d9570a', stroke: null });
  at(0, 0, () => { P('M0 0L22 -9L22 9Z', { fill: '#ffe7c2', w: 4 }); P('M0 0L9 -4L9 4Z', { fill: INK, stroke: null }); rr(22, -10, 104, 20, 2, { fill: VIOLET, w: 4.4 }); line(24, -2, 124, -2, { stroke: '#a67bf0', w: 3 }); rr(126, -11, 13, 22, 2, { fill: '#d5d3de', w: 4 }); rr(139, -10, 17, 20, 6, { fill: '#ff9fb4', w: 4 }); }, -.76);
  P('M84 -66Q44 -78 34 -46Q30 -20 58 -16Q86 -16 96 -34', { fill: '#fff4e3', w }); P('M48 -62Q44 -52 50 -44M64 -68Q59 -57 64 -48', { w: 3.6 });
  c.restore();
}
/* Pixel : assis, queue qui bat. pose 'sit' | 'sleep' | 'peek' */
function pixel(x, y, s = 1, o = {}) {
  const f = o.flip ? -1 : 1; at(x, y, () => {
    if (o.pose === 'sleep') { ell(0, -22, 52, 24, { fill: ORANGE }); P('M44 -20Q70 -4 30 -2L-20 -3', { stroke: INK, w: 13 }); P('M44 -20Q70 -4 30 -2L-20 -3', { stroke: ORANGE, w: 6 }); }
    else if (o.pose !== 'peek') { const q = osc(.7) * 16; for (const [col, w] of [[INK, 15], [ORANGE, 7]]) P(`M30 -8Q${f1(66 + q)} -10 ${f1(58 + q)} -46Q${f1(54 + q)} -62 ${f1(68 + q * 1.3)} -72`, { stroke: col, w }); P('M-26 0Q-36 -56 0 -66Q38 -56 34 0Z', { fill: ORANGE }); P('M-10 0Q-14 -34 4 -38Q18 -30 16 0Z', { fill: '#fff4e3', stroke: null }); P('M24 -44l12 -4M27 -32l10 -2', { stroke: '#d9570a', w: 5 }); }
    const hy = o.pose === 'sleep' ? -34 : -78, hx = o.pose === 'sleep' ? -34 : 0; at(hx, hy + (o.pose === 'sleep' ? osc(.5) * 1.5 : 0), () => {
      P('M-30 -14L-28 -48L-8 -30ZM30 -14L28 -48L8 -30Z', { fill: ORANGE }); ell(0, 0, 36, 30, { fill: ORANGE }); P('M-6 -28L-4 -18M4 -28L4 -16', { stroke: '#d9570a', w: 5 }); const lk = (o.look || 0) * 4;
      if (o.pose === 'sleep' || (T + 1.3) % 3.4 < .12) P('M-20 -2Q-13 4 -7 -2M7 -2Q13 4 20 -2', { w: 3.4 }); else for (const q of [-13, 13]) { ell(q, -3, 8, 9, { fill: '#fff', w: 3 }); ell(q + lk, -2, 3.6, 6, { fill: INK, stroke: null }); }
      P('M-3 7L3 7L0 11Z', { fill: '#ff9fb4', w: 2.4 }); P(o.happy ? 'M-9 12Q-4 20 0 12Q4 20 9 12' : 'M-7 13Q-3 17 0 12Q3 17 7 13', { w: 2.8 }); P('M-22 8L-42 5M-22 12L-41 15M22 8L42 5M22 12L41 15', { w: 2.4 });
    }); if (o.pose !== 'peek' && o.pose !== 'sleep') { P('M-20 -50Q0 -42 22 -50', { stroke: VIOLET, w: 8 }); circ(1, -42, 6, { fill: JAUNE, w: 3 }); }
  }, 0, s * f, s);
}
const pawPrint = (col = VIOLET) => { ell(0, 10, 19, 15, { fill: col, stroke: null }); for (const [a, b, q] of [[-22, -8, 7.5], [-8, -19, 8], [9, -19, 8], [23, -8, 7.5]]) ell(a, b, q, q * 1.3, { fill: col, stroke: null }); };
/* coiffures signature, à passer en `hat` ; tenue = foulard */
Object.assign(HATS, {
  nino: () => { P('M-50 -20Q-62 -44 -44 -50Q-46 -78 -24 -68Q-16 -96 2 -74Q24 -96 28 -68Q52 -74 46 -48Q60 -40 50 -20Q36 -40 18 -36Q8 -50 -6 -36Q-20 -48 -30 -34Q-44 -36 -50 -20Z', { fill: ORANGE }); },
  lila: () => { P('M40 -40Q92 -60 88 -4Q86 26 70 34Q76 4 46 -14Z', { fill: '#3a2f5c' }); P('M-54 -4Q-60 -62 0 -62Q58 -62 54 -6Q40 -34 6 -38Q-26 -36 -54 -4Z', { fill: '#3a2f5c' }); circ(46, -36, 8, { fill: JAUNE, w: 3.4 }); for (const q of [-17, 17]) circ(q, -4, 15, { w: 3.6 }); line(-3, -4, 3, -4, { w: 3.6 }); }
});
const nino = o => fig({ scarf: VIOLET, seed: 4, ...o, hat: () => { HATS.nino(); o.hat && o.hat(); } });
const lila = o => fig({ scarf: JAUNE, seed: 9, ...o, hat: () => { HATS.lila(); o.hat && o.hat(); } });
/* flèche-annotation griffonnée façon correction de prof */
function note(t0, t1, x, y, label, tx, ty, col = ORANGE) { if (T < t0 || T > t1) return; const sy = y < ty ? ty - 44 : ty; sketch(t0, .3, () => { P(`M${tx} ${sy}Q${f1((tx + x) / 2 + 26)} ${f1((sy + y) / 2 - 10)} ${x} ${y}`, { stroke: col, w: 6 }); const a = Math.atan2(y - sy, x - tx); for (const q of [2.5, -2.5]) line(x, y, x + Math.cos(a + q) * 20, y + Math.sin(a + q) * 20, { stroke: col, w: 6 }); }, { nohand: true }); if (T > t0 + .12) txt(label, tx, ty - 22, 32, col, { r: -.06 }); }
/* disparition à la gomme : fn est effacé par bandes de t0 à t0+d */
function gomme(t0, d, x, y, w, h, fn) { const k = ramp(T, t0, t0 + d); if (k >= 1) return; if (k <= 0) return fn(); c.save(); c.beginPath(); c.rect(x - 60, y + h * k, w + 120, h * (1 - k) + 60); c.clip(); fn(); c.restore(); const gx = x + w / 2 + Math.sin(k * 26) * w * .5, gy = y + h * k; at(gx, gy, () => { rr(-34, -17, 68, 34, 8, { fill: '#ff9fb4' }); rr(-34, -17, 28, 34, 6, { fill: '#6aa6e0' }); }, -.4); for (let i = 0; i < 6; i++) { const q = (T * 2 + i / 6) % 1; ell(gx + (rnd(i) - .5) * 90, gy + 20 + q * 60, 5, 2.6, { fill: '#b9a9b6', stroke: null, a: 1 - q }); } }

/* la bande : Max (mèche blonde, rouge), Zoé (chignon rose, turquoise), Tom (bonnet, bleu) */
Object.assign(HATS, {
  max: () => { P('M-52 -14Q-62 -58 -20 -66Q30 -78 54 -42Q58 -26 52 -12Q42 -34 22 -38Q-2 -18 -34 -30Q-46 -28 -52 -14Z', { fill: '#ffd86b' }); },
  zoe: () => { circ(-22, -70, 19, { fill: '#ff8fb8' }); circ(24, -70, 19, { fill: '#ff8fb8' }); P('M-54 -6Q-58 -60 0 -60Q58 -60 54 -6Q38 -36 0 -30Q-38 -36 -54 -6Z', { fill: '#ff8fb8' }); },
  tom: () => { P('M-52 -24Q-48 -72 0 -72Q48 -72 52 -24Z', { fill: '#3f86e0' }); rr(-57, -38, 114, 21, 6, { fill: '#9cc6ff' }); circ(0, -80, 11, { fill: '#fff' }); }
});
const BANDE = { max: ['#e5484d', 3], zoe: ['#17b3a6', 6], tom: ['#3f86e0', 8], lila: [JAUNE, 9], nino: [VIOLET, 4] };
const perso = (n, o) => fig({ scarf: BANDE[n][0], seed: BANDE[n][1], ...o, hat: () => { HATS[n](); o.hat && o.hat(); } });
I.bird2 = () => { circ(0, 0, 22, { fill: '#9aa7bd' }); P('M20 -3L36 3L20 9Z', { fill: '#ee8a34', w: 3 }); circ(7, -6, 3.4, { fill: INK, stroke: null }); P('M-14 2Q-6 14 4 6', { w: 3 }); P('M-20 -4L-38 -10L-20 6M-4 22L-4 34M6 22L6 34', { w: 3.4 }); };
