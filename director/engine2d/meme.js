// Helpers for the "Voici <prénom>" meme style (references/style2): round white heads,
// stick limbs, XD faces, sunburst inserts, round "thought" bubbles, party beams, chat screens.
// Use in a film: import { setStyle } from '../../director/engine2d/character.js'; setStyle('meme');
import { R, Ci, El, Pa, Li, Tx } from './scenery.js';

const INK = '#1d1a26';
const f = (n) => (+n).toFixed(1);
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;

// full-frame sunburst (insert shots: close-up of an object / a face on rays)
export function rays(t = 0, c1 = '#ffd23f', c2 = '#ffb21f', n = 18, cx = 540, cy = 960) {
  let s = `<rect width="1080" height="1920" fill="${c2}"/>`;
  const a0 = t * 12;
  for (let i = 0; i < n; i++) {
    const a = (a0 + i * 360 / n) * Math.PI / 180, b = a + Math.PI / n;
    s += `<path d="M${cx},${cy}L${f(cx + Math.cos(a) * 2400)},${f(cy + Math.sin(a) * 2400)}L${f(cx + Math.cos(b) * 2400)},${f(cy + Math.sin(b) * 2400)}Z" fill="${c1}"/>`;
  }
  return s + `<radialGradient id="rvig"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/></radialGradient><rect width="1080" height="1920" fill="url(#rvig)"/>`;
}

// round inset bubble (like the cake / tacos circles above the head)
export function insert(x, y, r, inner = '', o = {}) {
  const id = 'ins' + Math.round(x) + '_' + Math.round(y);
  return `<g transform="translate(${f(x)},${f(y)}) scale(${o.k ?? 1})">` + Ci(0, 8, r + 4, '#000', { stroke: false, op: 0.18 }) + Ci(0, 0, r + 14, '#ffffff', { sw: 6 }) +
    `<clipPath id="${id}"><circle r="${r}"/></clipPath>` + Ci(0, 0, r, o.bg || '#ffe3ec', { stroke: false }) + `<g clip-path="url(#${id})">${inner}</g>` + Ci(0, 0, r, 'none', { sw: 5 }) +
    (o.tail ? Ci(o.tail[0] * 0.55, o.tail[1] * 0.55 + r * 0.9, 16, '#fff', { sw: 5 }) + Ci(o.tail[0], o.tail[1] + r * 1.2, 9, '#fff', { sw: 4 }) : '') + '</g>';
}

// party: rotating coloured beams from the top + bunting + string lights
export function beams(t, n = 6, op = 0.2) {
  const cols = ['#fff6c8', '#c9b8ff', '#ffd1e0', '#bdf2ff'];
  let s = '';
  for (let i = 0; i < n; i++) {
    const x = 90 + i * 900 / (n - 1), a = Math.sin(t * 1.3 + i * 1.7) * 28;
    s += G(`rotate(${f(a)},${f(x)},-40)`, Pa(`M${f(x - 25)},-40L${f(x + 25)},-40L${f(x + 230)},2000L${f(x - 230)},2000Z`, cols[i % 4], { stroke: false, op }));
  }
  return s;
}
export function bunting(y = 70, sag = 60) {
  const cols = ['#ff6b6b', '#ffd23f', '#3dc9a5', '#3d8bff', '#b06bf0'];
  let s = Li(`M-20,${y}Q540,${y + sag * 2} 1100,${y}`, INK, 4);
  for (let i = 0; i < 11; i++) { const x = 20 + i * 100, yy = y + sag * 2 * (1 - Math.pow((x - 540) / 560, 2)) * 0.5; s += Pa(`M${x - 34},${f(yy)}L${x + 34},${f(yy)}L${x},${f(yy + 70)}Z`, cols[i % 5], { sw: 3.5 }); }
  return s;
}
export function stringLights(y, t = 0) {
  let s = Li(`M-20,${y}Q540,${y + 70} 1100,${y}`, '#3a3a3a', 3);
  for (let i = 0; i < 22; i++) { const x = 10 + i * 50, yy = y + 70 * (1 - Math.pow((x - 540) / 560, 2)) * 0.5, on = (Math.floor(t * 3) + i) % 3; s += Ci(x, yy + 8, 8, ['#ff6b9a', '#ffd23f', '#6ec6ff'][i % 3], { stroke: false, op: on ? 1 : 0.45 }); }
  return s;
}
export function balloon(x, y, col = '#3d8bff', k = 1, t = 0) {
  const dy = Math.sin(t * 2 + x) * 8;
  return G(`translate(${f(x)},${f(y + dy)}) scale(${k})`, Li('M0,95Q-15,160 5,240', '#555', 3) + El(0, 0, 70, 88, col, { sw: 5 }) + Pa('M-10,86L10,86L0,100Z', col, { sw: 3 }) + El(-25, -35, 14, 24, '#fff', { stroke: false, op: 0.45 }));
}

// big white title with yellow name, e.g. title('VOICI', 'MANON')
export function title(a, b, x = 540, y = 300, size = 96, rot = -4) {
  const t = (extra, inner) => `<text x="0" y="0" font-family="LG" font-size="${size}" text-anchor="middle" ${extra}>${inner}</text>`;
  return G(`translate(${f(x)},${f(y)}) rotate(${rot})`, G('translate(6,9)', t('fill="#000" opacity="0.3"', `${a} ${b}`)) +
    t(`fill="${INK}" stroke="${INK}" stroke-width="${size * 0.2}" stroke-linejoin="round"`, `${a} ${b}`) + t('', `<tspan fill="#ffffff">${a}</tspan> <tspan fill="#ffd23f">${b}</tspan>`));
}

// chat screen of a phone (full insert): msgs = [{me:true,txt:'...'}]; appear(i) -> 0..1
export function chat(x, y, k, name, msgs, appear = () => 1, o = {}) {
  let s = R(-230, -420, 460, 840, '#1d1a26', { r: 56, sw: 6 }) + R(-210, -395, 420, 790, o.bg || '#f2f4f8', { r: 40, stroke: false }) +
    R(-210, -395, 420, 110, o.bar || '#3d8bff', { r: 40, stroke: false }) + R(-210, -335, 420, 50, o.bar || '#3d8bff', { stroke: false }) +
    Ci(-150, -330, 30, '#ffffff', { sw: 3 }) + Tx(-105, -318, name, 38, '#ffffff', { anchor: 'start' }) + R(-50, -408, 100, 16, '#1d1a26', { r: 8, stroke: false });
  let yy = -240;
  msgs.forEach((m, i) => {
    const a = Math.max(0, Math.min(1, appear(i))); if (!a) return;
    const lines = wrap(m.txt, 18), h = 30 + lines.length * 40, w = Math.min(360, Math.max(...lines.map(l => l.length)) * 19 + 44);
    const bx = m.me ? 190 - w : -190;
    s += G(`translate(0,${f((1 - a) * 30)})`, `<g opacity="${a.toFixed(2)}">` + R(bx, yy, w, h, m.me ? (o.me || '#3dc9a5') : '#ffffff', { r: 24, sw: 3.5 }) +
      lines.map((l, j) => Tx(bx + 22, yy + 50 + j * 40, l, 32, m.me ? '#ffffff' : INK, { anchor: 'start' })).join('') + '</g>');
    yy += h + 22;
  });
  return G(`translate(${f(x)},${f(y)}) scale(${k})`, s);
}
function wrap(t, n) { const out = []; let cur = ''; for (const w of t.split(' ')) { if ((cur + ' ' + w).trim().length > n && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } if (cur) out.push(cur); return out; }

// numbered badge ("À 5 ans" chapter / counter) and a countdown timer
export function badge(x, y, txt, k = 1, col = '#ff3b5c') {
  const w = txt.length * 34 + 70;
  return G(`translate(${f(x)},${f(y)}) scale(${k}) rotate(-3)`, R(-w / 2 + 6, -44, w, 96, '#000', { r: 26, stroke: false, op: 0.25 }) + R(-w / 2, -52, w, 96, col, { r: 26, sw: 6 }) + Tx(0, 14, txt, 58, '#ffffff', { font: 'LG', stroke: INK, sw: 8 }));
}
export function timer(x, y, r, frac, k = 1, label = '') {
  const a = Math.max(0, Math.min(1, frac)) * 2 * Math.PI, ex = Math.sin(a) * r, ey = -Math.cos(a) * r;
  return G(`translate(${f(x)},${f(y)}) scale(${k})`, Ci(0, 0, r + 12, '#ffffff', { sw: 6 }) + (frac > 0 ? Pa(`M0,0L0,${-r}A${r},${r} 0 ${a > Math.PI ? 1 : 0} 1 ${f(ex)},${f(ey)}Z`, '#ff3b5c', { stroke: false }) : '') + R(-14, -r - 40, 28, 26, '#ffffff', { r: 4, sw: 4 }) + (label ? Tx(0, 18, label, r * 0.6, '#ffffff', { font: 'LG', stroke: INK, sw: 8 }) : ''));
}

// action lines around something that pops (shock / reveal)
export function burstLines(x, y, r0 = 120, r1 = 200, n = 12, t = 0) {
  let s = ''; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + 0.2, p = 1 + 0.08 * Math.sin(t * 20 + i); s += Li(`M${f(x + Math.cos(a) * r0 * p)},${f(y + Math.sin(a) * r0 * p)}L${f(x + Math.cos(a) * r1 * p)},${f(y + Math.sin(a) * r1 * p)}`, INK, 8); }
  return s;
}
