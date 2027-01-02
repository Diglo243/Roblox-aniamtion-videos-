/* Vidéos muettes qui EXPLIQUENT : une question, une chaîne de causes → effets, une solution. Le projet (episode.js) définit :
   SCENES = [{ a, b, draw(t, k) }] (images absolues, t = image locale), IRIS = [{ f, x, y, d }] (passage en loupe vers la scène suivante), SND = [[image, nom, gain]…], END. */
'use strict';
const io = k => smooth(clamp(k)), pulse = (f, a, d) => f > a && f < a + d ? Math.sin(Math.PI * (f - a) / d) : 0, pop = (f, a, d = 9) => { const k = ramp(f, a, a + d); return k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2; };
const cam = (x, y, s, fn) => { c.save(); c.translate(288, 512); c.scale(s, s); c.translate(-x, -y); fn(); c.restore(); };
const kf = (f, ...K) => { let v = K[0].slice(1); for (let i = 1; i < K.length; i++) if (f >= K[i - 1][0]) { const k = io(ramp(f, K[i - 1][0], K[i][0])); v = K[i - 1].slice(1).map((q, j) => lerp(q, K[i][j + 1], k)); } return v; };
const face = (x, y, s, m, look = 0) => at(x, y, () => { // petits visages des gaz, cellules, organes
  const e = (q, fn) => at(q * 15, -4, fn); if (m === 'sleep') for (const q of [-1, 1]) e(q, () => L('M-7 0Q0 7 7 0', 4)); else if (m === 'happy') for (const q of [-1, 1]) e(q, () => L('M-7 3Q0 -8 7 3', 4)); else for (const q of [-1, 1]) e(q, () => { E(0, 0, 8, m === 'shock' ? 11 : 9, '#fff', 3); E(look * 3, 1, 4, 5, NAVY, 0); if (m === 'evil') L(`M${-q * 10} -7L${q * 10} -14`, 4.5); });
  if (m === 'evil') P('M-13 11Q0 15 13 9Q9 25 0 25Q-9 25 -13 11Z', '#3b0f22', 3.5); else if (m === 'shock') E(0, 17, 6, 8, '#3b0f22', 3); else if (m === 'sleep') L('M-5 15Q0 18 5 15', 3.5); else L('M-9 12Q0 21 9 12', 4);
}, 0, s);
const coche = (x, y, s) => at(x, y, () => { E(0, 0, 44, 44, '#2fbf71', 7); L('M-20 2L-6 17L22 -15', 13, '#fff'); }, 0, s), croix = (x, y, s) => at(x, y, () => { E(0, 0, 44, 44, '#f0344b', 7); L('M-16 -16L16 16M16 -16L-16 16', 13, '#fff'); }, 0, s);
const fleche = (x, y, r, s, k = 1) => at(x, y, () => { P(`M${-44 * k} -11H8V-30L48 0L8 30V11H${-44 * k}Z`, '#ffd23f', 6); }, r, s);
function paint(f) { const i = Math.max(0, SCENES.findIndex(s => f < s.b)), s = SCENES[i < 0 ? SCENES.length - 1 : i]; s.draw(f - s.a, f); }
function frame(f) {
  f = Math.round(f); c.setTransform(K, 0, 0, K, 0, 0); c.globalAlpha = 1; const r = IRIS.find(q => f >= q.f - q.d && f < q.f + 1);
  paint(f); if (r) { const s = SCENES.find(q => q.a === r.f), k = ramp(f, r.f - r.d, r.f), R = lerp(0, 760, k ** 2.2); if (s && R > 2) { const p = new Path2D(); p.arc(lerp(r.x, 288, k), lerp(r.y, 512, k), R, 0, 7); c.save(); c.clip(p); s.draw(f - s.a, f); c.restore(); c.setTransform(K, 0, 0, K, 0, 0); P(p, null, 12 * (1 - k) + 6, '#fff'); P(p, null, 5); } }
}
async function init(ov) { const cv = document.getElementById('c'); cv.width = 1080; cv.height = 1920; c = cv.getContext('2d'); await document.fonts.load('900 semi-expanded 40px Archivo', 'AÉ'); return END; }
const grab = (f, q = .94) => { frame(f); return document.getElementById('c').toDataURL('image/jpeg', q).split(',')[1]; };
const events = () => ({ dur: END / FPS, snd: SND.map(([f, n, g = 1, d = 0]) => [f / FPS, n, g, d / FPS]) });
