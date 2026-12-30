/* Moteur « Bite Test » — outils de dessin. Espace : 576×1024 (rendu ×1.875 = 1080×1920). */
'use strict';
const W = 576, H = 1024, K = 1080 / W, NAVY = '#0b0e29', BLOOD = '#d3182f', BLOOD2 = '#9d0f22';
let c;
const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, lerp = (a, b, k) => a + (b - a) * k;
const ramp = (x, a, b) => clamp((x - a) / (b - a)), smooth = k => k * k * (3 - 2 * k), outk = k => 1 - (1 - k) ** 3;
const rnd = (i, j = 0) => { const s = Math.sin(i * 127.1 + j * 311.7 + 13.7) * 43758.5453; return s - Math.floor(s); };
const cache = new Map(), PP = s => { if (typeof s !== 'string') return s; let p = cache.get(s); if (!p) cache.set(s, p = new Path2D(s)); return p; };
const D2R = Math.PI / 180;
/* tracé rempli + contour encre */
function P(s, fill, w = 8, stroke = NAVY) { const p = PP(s); if (fill) { c.fillStyle = fill; c.fill(p); } if (w) { c.lineWidth = w; c.strokeStyle = stroke; c.lineJoin = c.lineCap = 'round'; c.stroke(p); } }
const L = (s, w = 8, col = NAVY, a = 1) => { c.globalAlpha = a; P(s, null, w, col); c.globalAlpha = 1; };
function E(x, y, rx, ry, fill, w = 8, rot = 0, stroke = NAVY) { const p = new Path2D(); p.ellipse(x, y, rx, ry, rot, 0, 7); P(p, fill, w, stroke); }
const G = (y0, y1, ...cols) => { const g = c.createLinearGradient(0, y0, 0, y1); cols.forEach((k, i) => g.addColorStop(i / (cols.length - 1), k)); return g; };
const GX = (x0, y0, x1, y1, ...cols) => { const g = c.createLinearGradient(x0, y0, x1, y1); cols.forEach((k, i) => g.addColorStop(i / (cols.length - 1), k)); return g; };
const RG = (x, y, r, ...cols) => { const g = c.createRadialGradient(x, y, 0, x, y, r); cols.forEach((k, i) => g.addColorStop(i / (cols.length - 1), k)); return g; };
const inside = (path, fn) => { c.save(); c.clip(PP(path)); fn(); c.restore(); };
const at = (x, y, fn, r = 0, s = 1) => { c.save(); c.translate(x, y); r && c.rotate(r); s !== 1 && c.scale(s, s); fn(); c.restore(); };
const rr = (x, y, w, h, r) => { const p = new Path2D(); p.roundRect(x, y, w, h, r); return p; };
function T(s, x, y, size, col, o = {}) { c.save(); c.translate(x, y); o.r && c.rotate(o.r); c.scale(o.s || 1, o.s || 1); c.font = `900 ${size}px Archivo`; c.fontStretch = 'semi-expanded'; c.wordSpacing = size * .1 + 'px'; c.textAlign = o.align || 'center'; c.textBaseline = 'middle'; const m = c.measureText(s).width; if (o.max && m > o.max) c.scale(o.max / m, o.max / m); c.lineJoin = 'round'; c.strokeStyle = NAVY; c.lineWidth = o.w || size * .26; o.shadow && c.strokeText(s, 0, o.shadow); c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); c.restore(); }
/* dent d'icône (progression, radio) dans une boîte 22×30 centrée */
const ICON = 'M-10.5 -8C-11 -16 -4 -16 0 -13C4 -16 11 -16 10.5 -8C10 1 8 7 6.5 14C5 17 3 16 2.6 11C2 6 1 4 0 4C-1 4 -2 6 -2.6 11C-3 16 -5 17 -6.5 14C-8 7 -10 1 -10.5 -8Z';
