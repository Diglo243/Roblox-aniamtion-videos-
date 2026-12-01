// Flat-vector decors and props in the reference style (thick dark outline, pastel flats, one soft shade).
// World space: the frame is 1080x1920; decors cover x -300..1380, y -300..2220 so the camera can move.
import { INK, shade, mix } from './character.js';

const f = (n) => (Math.round(n * 10) / 10).toString();
const SW = 5;
export const R = (x, y, w, h, fill, o = {}) => `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="${o.r ?? 0}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${o.sw ?? SW}"`}${o.op !== undefined ? ` opacity="${o.op}"` : ''}${o.extra || ''}/>`;
export const Ci = (x, y, r, fill, o = {}) => `<circle cx="${f(x)}" cy="${f(y)}" r="${f(r)}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${o.sw ?? SW}"`}${o.op !== undefined ? ` opacity="${o.op}"` : ''}/>`;
export const El = (x, y, rx, ry, fill, o = {}) => `<ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(rx)}" ry="${f(ry)}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${o.sw ?? SW}"`}${o.op !== undefined ? ` opacity="${o.op}"` : ''}${o.extra || ''}/>`;
export const Pa = (d, fill, o = {}) => `<path d="${d}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${o.sw ?? SW}" stroke-linejoin="round" stroke-linecap="round"`}${o.op !== undefined ? ` opacity="${o.op}"` : ''}${o.extra || ''}/>`;
export const Li = (d, c = INK, w = SW, o = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${o}/>`;
export const Tx = (x, y, s, size, fill, o = {}) => `<text x="${f(x)}" y="${f(y)}" font-family="${o.font || 'CAP'}" font-size="${size}" fill="${fill}" text-anchor="${o.anchor || 'middle'}"${o.stroke ? ` stroke="${o.stroke}" stroke-width="${o.sw || 6}" paint-order="stroke" stroke-linejoin="round"` : ''}${o.extra || ''}>${s}</text>`;
const g = (tr, s) => `<g transform="${tr}">${s}</g>`;

// ------------------------------------------------------------------ generic room shell
function room({ wall = '#f4ecdf', wall2 = null, floor = '#e7dccb', floorLine = '#cdbfaa', horizon = 1100, boards = true, skirting = '#d9cbb5', dark = 0 }) {
  let s = R(-300, -300, 1680, horizon + 300, wall, { stroke: false });
  if (wall2) s += R(-300, horizon - 420, 1680, 420, wall2, { stroke: false }) + Li(`M-300,${horizon - 420}H1380`, INK, 4);
  s += R(-300, horizon, 1680, 2400, floor, { stroke: false });
  if (boards) {
    for (let i = -14; i <= 14; i++) s += Li(`M${540 + i * 72},${horizon}L${540 + i * 280},${horizon + 1300}`, floorLine, 3);
    for (const y of [120, 280, 520, 860]) s += Li(`M-300,${horizon + y}H1380`, mix(floor, floorLine, 0.5), 2);
  }
  s += R(-300, horizon - 22, 1680, 26, skirting);
  if (dark) s += R(-300, -300, 1680, 2600, '#1b1440', { stroke: false, op: dark });
  return s;
}
function windowFrame(x, y, w, h, sky, inside = '', curtains = null) {
  let s = R(x, y, w, h, sky, { r: 8 });
  s += `<clipPath id="wc${x}${y}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#wc${x}${y})">${inside}</g>`;
  s += R(x, y, w, h, 'none', { r: 8, sw: 7 }) + Li(`M${x + w / 2},${y}V${y + h}`, INK, 6) + R(x - 20, y + h - 6, w + 40, 26, '#ffffff', { r: 6 });
  if (curtains) for (const [cx, sg] of [[x - 30, 1], [x + w + 30, -1]]) s += Pa(`M${cx},${y - 30}Q${cx + sg * 70},${y + h * 0.5} ${cx + sg * 10},${y + h + 40}L${cx + sg * 120},${y + h + 40}Q${cx + sg * 140},${y + h * 0.5} ${cx + sg * 115},${y - 30}Z`, curtains);
  if (curtains) s += R(x - 70, y - 48, w + 140, 22, '#d8b27a', { r: 11 });
  return s;
}
const frame = (x, y, w, h, inner) => R(x, y, w, h, '#d8b27a', { r: 4 }) + R(x + 12, y + 12, w - 24, h - 24, inner, { sw: 3 });
const plant = (x, y, k = 1) => g(`translate(${x},${y}) scale(${k})`, [[-40, -150, -0.5], [0, -190, 0], [40, -150, 0.5], [-20, -120, -0.3], [25, -125, 0.3]].map(([dx, dy, a]) => Pa(`M0,-40Q${dx * 0.3},${dy * 0.6} ${dx},${dy}Q${dx * 0.9 + 12},${dy * 0.5} 0,-40Z`, '#4caf6a', { sw: 4 })).join('') + Pa('M-45,-50H45L35,40H-35Z', '#e07a4f', { sw: 5 }));

// ------------------------------------------------------------------ props
export function phone(o = {}) { // centred, ~70x130 at scale 1; o.screen: svg drawn inside (0..60, 0..110)
  const sc = o.color || '#1d1a26';
  return R(-36, -66, 72, 132, sc, { r: 12, sw: 4 }) + R(-29, -56, 58, 108, o.screenColor || '#8fd8ff', { r: 5, sw: 2.5 }) + (o.screen ? g('translate(-29,-56)', o.screen) : '') + Ci(0, 58, 3.5, '#555', { stroke: false }) + (o.rec ? Ci(18, -45, 6, '#ff3b3b', { sw: 2 }) : '');
}
export function selfieStick(len = 200, o = {}) { return Li(`M0,0L0,${-len}`, INK, 9) + Li(`M0,0L0,${-len}`, '#8a8f99', 5) + g(`translate(0,${-len - 50})`, phone(o)); }
export function ringLight(x, y, h = 520, k = 1, on = 1) {
  let s = Li(`M${x},${y}V${y - h}`, INK, 12) + Li(`M${x},${y}V${y - h}`, '#9aa3b5', 6);
  s += Li(`M${x - 70},${y}L${x},${y - 90}L${x + 70},${y}`, INK, 8);
  s += Ci(x, y - h - 90 * k, 95 * k, 'none', { sw: 30 * k, stroke: INK }) + Ci(x, y - h - 90 * k, 95 * k, 'none', { sw: 20 * k, stroke: on ? '#fffbe6' : '#8a8f99' });
  if (on) s += Ci(x, y - h - 90 * k, 150 * k, '#fff7c2', { stroke: false, op: 0.22 });
  s += g(`translate(${x},${y - h - 90 * k}) scale(${0.7 * k})`, phone({ rec: true }));
  return s;
}
export function tripodCam(x, y, k = 1, rec = true, t = 0) {
  let s = Li(`M${x},${y - 260 * k}L${x - 90 * k},${y}M${x},${y - 260 * k}L${x + 90 * k},${y}M${x},${y - 260 * k}L${x},${y}`, INK, 9 * k) + Li(`M${x},${y - 260 * k}L${x - 90 * k},${y}M${x},${y - 260 * k}L${x + 90 * k},${y}`, '#6b7080', 4 * k);
  s += R(x - 85 * k, y - 360 * k, 170 * k, 110 * k, '#2b2f3a', { r: 14 * k }) + El(x + 105 * k, y - 305 * k, 36 * k, 42 * k, '#3a3f4d') + El(x + 112 * k, y - 305 * k, 20 * k, 26 * k, '#7fd3ff', { sw: 3 });
  s += R(x - 60 * k, y - 385 * k, 70 * k, 28 * k, '#3a3f4d', { r: 6 });
  if (rec && (t * 2) % 2 < 1.4) s += Ci(x - 55 * k, y - 330 * k, 11 * k, '#ff3b3b', { sw: 3 }) + Tx(x - 10 * k, y - 318 * k, 'REC', 30 * k, '#ff3b3b', { font: 'CAP' });
  return s;
}
export function clap(x, y, k = 1, label = 'PRISE 7', open = 0) {
  let s = R(x - 130 * k, y - 120 * k, 260 * k, 200 * k, '#1d1a26', { r: 6 }) + Tx(x, y + 10 * k, label, 52 * k, '#ffffff') + Li(`M${x - 110 * k},${y - 40 * k}H${x + 110 * k}`, '#ffffff', 3);
  const top = `${R(-130 * k, -48 * k, 260 * k, 44 * k, '#1d1a26', { r: 4 })}${[0, 1, 2, 3, 4].map(i => Pa(`M${f(-110 * k + i * 55 * k)},${f(-48 * k)}l${f(30 * k)},0l${f(-20 * k)},${f(44 * k)}l${f(-30 * k)},0Z`, '#ffffff', { stroke: false })).join('')}`;
  s += g(`translate(${x - 0},${y - 120 * k}) rotate(${-open * 25},${-130 * k},0)`, top);
  return s;
}
export function cake(x, y, k = 1, candlesLit = true, t = 0) {
  let s = El(x, y, 230 * k, 40 * k, '#ffffff') + R(x - 190 * k, y - 170 * k, 380 * k, 170 * k, '#f7a8c4', { r: 18 }) + R(x - 140 * k, y - 300 * k, 280 * k, 135 * k, '#ffe08a', { r: 16 }) + R(x - 90 * k, y - 400 * k, 180 * k, 105 * k, '#a5dff5', { r: 14 });
  for (const [yy, w] of [[-170, 190], [-300, 140], [-400, 90]]) { let d = `M${f(x - w * k)},${f(y + yy * k + 8)}`; for (let i = 0; i <= 8; i++) d += `Q${f(x - w * k + (i + 0.5) * w * k / 4)},${f(y + (yy + 38) * k)} ${f(x - w * k + (i + 1) * w * k / 4)},${f(y + yy * k + 8)}`; s += Pa(d.split('Q').slice(0, 9).join('Q'), '#ffffff', { sw: 4 }); }
  for (const dx of [-60, -20, 20, 60]) { s += R(x + dx * k - 7 * k, y - 470 * k, 14 * k, 70 * k, dx % 40 ? '#ff6b9a' : '#7b3fe4', { sw: 3, r: 4 }); if (candlesLit) s += Pa(`M${f(x + dx * k)},${f(y - 470 * k)}q-10,-14 0,-${f(30 + Math.sin(t * 20 + dx) * 4)}q10,16 0,${f(30)}Z`, '#ffb020', { sw: 3 }); }
  for (let i = 0; i < 10; i++) s += Ci(x - 160 * k + i * 36 * k, y - 80 * k, 7 * k, ['#7b3fe4', '#ff7a1a', '#3dc9a5'][i % 3], { sw: 2 });
  return s;
}
export function likeHeart(x, y, k = 1, op = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, `<g opacity="${op}">${Ci(0, 0, 34, '#ff3b5c', { sw: 4 })}${Pa('M0,14C-22,0 -14,-18 0,-7C14,-18 22,0 0,14Z', '#ffffff', { stroke: false })}</g>`); }
export function realHeart(x, y, k = 1, op = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, `<g opacity="${op}">${Pa('M0,24C-38,0 -22,-30 0,-12C22,-30 38,0 0,24Z', '#ff6b9a', { sw: 4.5 })}${El(-12, -10, 6, 4, '#ffffff', { stroke: false, op: 0.7 })}</g>`); }
export function counterBubble(x, y, value, k = 1, label = '') {
  const txt = typeof value === 'number' ? value.toLocaleString('fr-FR').replace(/ | /g, ' ') : value;
  const w = Math.max(260, 150 + (txt + (label ? ' ' + label : '')).length * 37);
  return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-w / 2, -60, w, 120, '#ffffff', { r: 60, sw: 6 }) + Pa('M-20,58L0,95L20,58Z', '#ffffff', { sw: 6 }) + R(-18, 50, 36, 14, '#ffffff', { stroke: false }) + likeHeart(-w / 2 + 62, 0, 1.05) + Tx(-w / 2 + 112, 22, txt + (label ? ' ' + label : ''), 64, '#1d1a26', { anchor: 'start' }));
}
export function liveBadge(x, y, k = 1, t = 0) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-95, -38, 190, 76, '#ff2d55', { r: 16, sw: 5 }) + Ci(-55, 0, 12, (t * 2) % 2 < 1.2 ? '#ffffff' : '#ffb3c1', { stroke: false }) + Tx(18, 20, 'LIVE', 50, '#ffffff')); }
export function wifiIcon(x, y, k = 1, barred = false) {
  let s = [90, 62, 34].map(r => Li(`M${-r},${-r * 0.2}A${r},${r} 0 0 1 ${r},${-r * 0.2}`, '#ffffff', 16)).join('') + Ci(0, 22, 13, '#ffffff', { stroke: false });
  s = [90, 62, 34].map(r => Li(`M${-r},${-r * 0.2}A${r},${r} 0 0 1 ${r},${-r * 0.2}`, INK, 26)).join('') + Ci(0, 22, 19, INK, { stroke: false }) + s;
  return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Ci(0, -10, 150, '#3d8bff', { sw: 7 }) + g('translate(0,-10)', s) + (barred ? Li('M-105,-115L105,95', INK, 30) + Li('M-105,-115L105,95', '#ff2d55', 18) : ''));
}
export function signalIcon(x, y, k = 1, barred = false) {
  let s = [0, 1, 2, 3].map(i => R(-78 + i * 42, 40 - i * 34, 30, 30 + i * 34, '#ffffff', { r: 6, sw: 6 })).join('');
  return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Ci(0, -10, 150, '#22b07d', { sw: 7 }) + g('translate(0,-20)', s) + (barred ? Li('M-105,-115L105,95', INK, 30) + Li('M-105,-115L105,95', '#ff2d55', 18) : ''));
}
export function liveIcon(x, y, k = 1, barred = false) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Ci(0, -10, 150, '#ff2d55', { sw: 7 }) + R(-95, -48, 190, 76, '#ffffff', { r: 16, sw: 5 }) + Tx(0, 2, 'LIVE', 52, '#ff2d55') + (barred ? Li('M-105,-115L105,95', INK, 30) + Li('M-105,-115L105,95', '#1d1a26', 18) : '')); }
export function boardGame(x, y, k = 1, t = 0) {
  let s = R(-150, -100, 300, 200, '#c0392b', { r: 10, sw: 6 }) + R(-150, -100, 300, 200, '#ffffff', { r: 10, stroke: false, op: 0.0 }) + R(-120, -70, 240, 140, '#f3d27a', { r: 8, sw: 4 });
  s += Tx(0, -5, 'JEU DE', 40, '#c0392b') + Tx(0, 45, 'L\'OIE', 56, '#7b3fe4');
  for (let i = 0; i < 4; i++) s += El(-110 + i * 70, -80, 26, 6, '#e8e1d5', { stroke: false, op: 0.7 });
  return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, s);
}
export function dust(x, y, t, n = 10, spread = 160) { let s = ''; for (let i = 0; i < n; i++) { const a = (t * 0.6 + i / n) % 1; s += Ci(x + Math.sin(i * 7.1) * spread * (0.4 + a), y - a * 160 - (i % 3) * 20, 7 + (i % 3) * 3, '#e8dcc6', { sw: 2.5, op: 1 - a }); } return s; }
export function candle(x, y, k = 1, t = 0) {
  const fl = 1 + Math.sin(t * 17) * 0.08 + Math.sin(t * 7) * 0.05;
  return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Ci(0, -150, 140 * fl, '#ffcf66', { stroke: false, op: 0.18 }) + Ci(0, -150, 70 * fl, '#ffd98a', { stroke: false, op: 0.3 }) + El(0, 0, 50, 14, '#d0b48c') + R(-22, -110, 44, 110, '#fff4dc', { r: 6, sw: 4 }) + Pa(`M0,-112q-18,-22 0,-${f(52 * fl)}q18,24 0,${f(52 * fl)}Z`, '#ffb020', { sw: 4 }) + Pa(`M0,-115q-7,-10 0,-24q7,10 0,24Z`, '#fff1b0', { stroke: false }));
}
export function plate(x, y, k = 1, pasta = true) {
  let s = El(0, 0, 110, 34, '#ffffff', { sw: 4 }) + El(0, -3, 76, 22, '#f4efe6', { sw: 2 });
  if (pasta) { s += El(0, -16, 62, 22, '#ffd27a', { sw: 3 }); for (let i = 0; i < 5; i++) s += Li(`M${-45 + i * 20},${-22 + (i % 2) * 6}q10,-10 20,0`, '#e5a83a', 3); s += Ci(-10, -30, 12, '#e0533a', { sw: 2 }); }
  return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, s);
}
export function catCushion(x, y, k = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, El(0, 0, 170, 52, '#7b3fe4') + El(0, -10, 130, 30, '#9b6bf0', { stroke: false })); }
export function thermometer(x, y, k = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)}) rotate(-35)`, R(-9, -70, 18, 90, '#ffffff', { r: 9, sw: 4 }) + Ci(0, 26, 15, '#ff3b3b', { sw: 4 }) + R(-4, -30, 8, 50, '#ff3b3b', { stroke: false })); }
export function storyRing(x, y, r, k = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Ci(0, 0, r, 'none', { sw: r * 0.16, stroke: '#ff7a1a' }) + Ci(0, 0, r, 'none', { sw: r * 0.08, stroke: '#e5368a' })); }
export function tear(x, y, k = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Pa('M0,-20Q14,0 0,12Q-14,0 0,-20Z', '#6ec6ff', { sw: 3 })); }
export function lightning(x, y, k = 1) { return g(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Pa('M0,0L-60,160H-10L-50,330L70,120H15L50,0Z', '#fff36b', { sw: 6 })); }
export function rain(t, dark = false, n = 90) { let s = ''; for (let i = 0; i < n; i++) { const x = (i * 137) % 1500 - 200, y = ((t * 1900 + i * 263) % 2400) - 300; s += Li(`M${x},${y}l-14,60`, dark ? '#9fb4ff' : '#bcd6ff', 4, ' opacity="0.65"'); } return s; }
export function flowers(x, y) { return [-24, 0, 24].map((dx, i) => Li(`M${x + dx * 0.3},${y}L${x + dx},${y - 50}`, '#3c9a52', 5) + Ci(x + dx, y - 58, 16, ['#ff6b9a', '#ffd23f', '#ff7a1a'][i], { sw: 3.5 })).join(''); }

// ------------------------------------------------------------------ decors
export const DECORS = {
  // maternity: pastel blue room, bed with flowers, window on the city
  maternite(t) {
    let s = room({ wall: '#dff0f5', wall2: '#cbe6ee', floor: '#e9e4ef', floorLine: '#d3cbe0' });
    s += windowFrame(120, 230, 560, 520, '#bfe6ff', [0, 1, 2, 3].map(i => R(150 + i * 130, 480 - i * 40, 100, 400, ['#9fb4d6', '#b8c6e6', '#8ea5cc', '#a9b9db'][i], { sw: 4 })).join(''), '#f7d6e3');
    s += frame(780, 330, 200, 160, '#ffe7a8') + realHeart(880, 410, 1.2);
    s += R(820, 620, 200, 240, '#ffffff', { r: 12 }) + R(840, 650, 160, 70, '#e3f2ff', { sw: 3 }) + Ci(920, 780, 18, '#7fd3ff', { sw: 3 });
    s += Li('M60,1100V820', INK, 8) + Ci(60, 800, 26, '#ffffff', { sw: 4 });
    s += El(540, 1700, 640, 120, '#ffffff', { op: 0.0, stroke: false });
    return s;
  },
  bed() { // foreground hospital bed (drawn over the room)
    return R(-120, 1080, 900, 300, '#ffffff', { r: 30 }) + R(-120, 1050, 900, 90, '#a5dff5', { r: 30 }) + R(-150, 860, 70, 560, '#cfd8e3', { r: 18 }) + R(-60, 980, 260, 110, '#ffffff', { r: 50, sw: 4 }) + R(-120, 1360, 40, 120, '#9aa3b5') + R(700, 1360, 40, 120, '#9aa3b5');
  },
  crib(t) {
    let s = R(-300, -300, 1680, 2600, '#fde9f1', { stroke: false });
    for (let i = 0; i < 9; i++) s += Ci(-200 + i * 180, 160 + (i % 2) * 120, 26, '#ffd0e2', { stroke: false });
    s += R(-300, 1250, 1680, 1200, '#f7c6d8', { stroke: false }) + Li('M-300,1250H1380', INK, 4);
    // mobile
    s += Li('M540,-300V160', INK, 5) + Li('M380,170H700', INK, 5) + [[380, '#ffd23f'], [540, '#7fd3ff'], [700, '#ff9ab8']].map(([x, c]) => Li(`M${x},170V${240}`, INK, 3) + `<path d="${starD(x, 280, 38, 16)}" fill="${c}" stroke="${INK}" stroke-width="4"/>`).join('');
    return s;
  },
  cribFront() { let s = R(110, 1180, 860, 50, '#ffffff', { r: 20 }) + R(110, 1500, 860, 60, '#ffffff', { r: 20 }); for (let i = 0; i < 12; i++) s += R(140 + i * 70, 1220, 26, 290, '#ffffff', { r: 12, sw: 4 }); return s + R(70, 1140, 60, 560, '#ffffff', { r: 20 }) + R(950, 1140, 60, 560, '#ffffff', { r: 20 }); },
  // living room turned into a studio (sponsor banner, softbox)
  salon_studio(t) {
    let s = room({ wall: '#fff1e0', wall2: '#ffe0c2', floor: '#e2cfb7', floorLine: '#c9b296' });
    s += R(160, 240, 760, 300, '#ffffff', { r: 20, sw: 6 }) + Tx(540, 360, 'COUCHES', 110, '#3d8bff', { stroke: INK, sw: 10 }) + Tx(540, 480, 'DOUDOU®', 90, '#ff7a1a', { stroke: INK, sw: 9 });
    for (let i = 0; i < 5; i++) s += Ci(220 + i * 160, 600, 30, ['#ffd23f', '#7fd3ff', '#ff9ab8'][i % 3], { sw: 4 });
    s += plant(-60, 1080, 1.4) + plant(1140, 1080, 1.4);
    s += El(540, 1400, 640, 150, '#cfe8ff', { sw: 5 }) + El(540, 1400, 540, 110, 'none', { stroke: '#b4d8fb', sw: 6 });
    return s;
  },
  // party room (birthday): bunting, balloons, gift pile
  fete(t, o = {}) {
    let s = room({ wall: o.wall || '#ffe9f2', wall2: o.wall2 || '#ffd6e6', floor: '#eedcc8', floorLine: '#d6c0a4' });
    let b = 'M-300,180'; for (let i = 0; i < 12; i++) b += `Q${-230 + i * 140},250 ${-160 + i * 140},180`;
    s += Li(b, INK, 4);
    for (let i = 0; i < 12; i++) s += Pa(`M${-280 + i * 140},${195}l50,0l-25,70Z`, ['#ffd23f', '#3dc9a5', '#7b3fe4', '#ff7a1a', '#ff6b9a'][i % 5], { sw: 3.5 });
    s += R(260, 330, 560, 150, '#ffffff', { r: 20, sw: 6 }) + Tx(540, 430, o.banner || 'JOYEUX ANNIV', 72, o.bannerColor || '#ff6b9a', { stroke: INK, sw: 7 });
    for (const [x, y, c] of [[60, 520, '#ff9ab8'], [140, 640, '#7fd3ff'], [-10, 700, '#ffd23f'], [1000, 560, '#3dc9a5'], [940, 690, '#ff7a1a']]) s += Li(`M${x},${y + 60}L${x + 15},1000`, INK, 2.5) + El(x, y, 52, 62, c, { sw: 4.5 }) + El(x - 16, y - 20, 10, 16, '#ffffff', { stroke: false, op: 0.5 });
    return s;
  },
  table(y = 1250, w = 900, col = '#ffffff') { return R(540 - w / 2, y, w, 60, col, { r: 14 }) + R(540 - w / 2 + 20, y + 50, w - 40, 260, mix(col, '#ff9ab8', 0.25), { r: 4 }) + Li(`M${540 - w / 2 + 40},${y + 60}v240M${540 + w / 2 - 40},${y + 60}v240`, INK, 4); },
  // school yard with building and windows
  cour(t) {
    let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false });
    s += R(-300, 250, 1680, 760, '#e8704a') + R(-300, 230, 1680, 40, '#b95634');
    for (let r = 0; r < 2; r++) for (let i = 0; i < 9; i++) s += R(-230 + i * 180, 330 + r * 260, 120, 160, '#fff3c4', { r: 6 }) + Li(`M${-170 + i * 180},${330 + r * 260}v160`, INK, 4);
    s += R(380, 760, 320, 250, '#2e4a7a', { r: 8 }) + Li('M540,760V1010', INK, 5) + R(400, 690, 280, 70, '#1f2a52', { r: 8 }) + Tx(540, 742, 'ÉCOLE', 54, '#ffffff');
    s += Ci(540, 170, 50, '#ffffff', { sw: 6 }) + Li('M540,170V138M540,170H566', INK, 5);
    s += R(-300, 1010, 1680, 1400, '#c9b79c', { stroke: false }) + Li('M-300,1010H1380', INK, 5);
    s += El(540, 1500, 380, 90, 'none', { stroke: '#ffffff', sw: 7, op: 0.8 }) + Li('M-300,1300H1380', '#ffffff', 7, ' opacity="0.7"');
    return s;
  },
  // pastel bedroom
  chambre(t, o = {}) {
    let s = room({ wall: '#e8f3e4', wall2: '#d3ead0', floor: '#e6d3bd', floorLine: '#ccb393', dark: o.dark || 0 });
    s += windowFrame(560, 250, 420, 440, o.night ? '#2a2f6b' : '#bfe6ff', o.night ? [0, 1, 2, 3, 4].map(i => Ci(600 + i * 80, 320 + (i % 2) * 120, 5, '#fff7c2', { stroke: false })).join('') : Ci(660, 330, 50, '#fff3a0', { sw: 4 }), '#9fd3a8');
    s += frame(130, 300, 220, 170, '#ffd6a8') + `<path d="${starD(240, 385, 50, 22)}" fill="#ffd23f" stroke="${INK}" stroke-width="4"/>` + frame(170, 520, 150, 120, '#c9e7ff');
    s += R(-200, 820, 560, 320, '#7b3fe4', { r: 20 }) + R(-200, 780, 560, 90, '#ffffff', { r: 20 }) + R(-230, 700, 60, 460, '#a07850', { r: 10 });
    s += El(560, 1450, 560, 130, '#ffd27a', { sw: 5 });
    return s;
  },
  // modern living room (sofa + lamp)
  salon(t, o = {}) {
    let s = room({ wall: o.wall || '#f3e6ff', wall2: o.wall2 || '#e6d3fb', floor: '#e2cfb7', floorLine: '#c9b296', dark: o.dark || 0 });
    s += frame(140, 280, 240, 190, '#ffd6e6') + realHeart(260, 375, 1.3) + frame(440, 240, 200, 260, '#c9f0e4') + frame(700, 300, 240, 180, '#ffe7a8');
    s += R(60, 760, 960, 260, o.sofa || '#5b6ee1', { r: 50 }) + R(10, 860, 140, 280, o.sofa || '#5b6ee1', { r: 40 }) + R(930, 860, 140, 280, o.sofa || '#5b6ee1', { r: 40 }) + R(120, 960, 840, 160, shade(o.sofa || '#5b6ee1', 1.12), { r: 26 });
    s += Li('M1150,1100V560', INK, 8) + Pa('M1080,560L1220,560L1190,440L1110,440Z', o.lampOn === false ? '#9aa3b5' : '#ffd27a');
    if (o.dark && o.lampOn !== false) s += Ci(1150, 520, 200, '#ffd98a', { stroke: false, op: 0.15 });
    return s;
  },
  // city park (trees, benches) for the girlfriend scene
  parc(t) {
    let s = R(-300, -300, 1680, 2600, '#ffe7d1', { stroke: false });
    for (let i = 0; i < 9; i++) s += R(-260 + i * 190, 280 - (i % 3) * 60, 160, 600, ['#efd9b8', '#e8cfa8', '#f3e0c4'][i % 3], { sw: 4 }) + [0, 1, 2, 3, 4].map(r => R(-235 + i * 190, 320 - (i % 3) * 60 + r * 100, 40, 60, '#9fc4e8', { sw: 2.5 }) + R(-165 + i * 190, 320 - (i % 3) * 60 + r * 100, 40, 60, '#9fc4e8', { sw: 2.5 })).join('');
    for (let i = 0; i < 8; i++) s += Ci(-240 + i * 220, 860, 120, ['#7fcf8a', '#69c07a', '#8bd696'][i % 3], { sw: 5 });
    s += R(-300, 900, 1680, 1500, '#9fdc8f', { stroke: false }) + Li('M-300,900H1380', INK, 5);
    s += Pa('M300,900L780,900L1180,2300L-100,2300Z', '#f0dcb4', { sw: 5 });
    s += R(780, 960, 260, 26, '#a0703f', { r: 8 }) + R(780, 1000, 260, 26, '#a0703f', { r: 8 }) + Li('M800,1030v60M1020,1030v60', INK, 6);
    return s;
  },
  // night street under a storm (house windows switch off at t_off)
  rue_nuit(t, o = {}) {
    let s = R(-300, -300, 1680, 2600, '#1f1d4a', { stroke: false });
    for (let i = 0; i < 8; i++) Ci(0, 0, 0, '');
    s += Pa('M-300,300Q100,180 400,260T1380,220V-300H-300Z', '#2c2a63', { stroke: false });
    for (const [x, y, r] of [[200, 200, 120], [700, 140, 160], [1000, 260, 110]]) s += El(x, y, r * 1.4, r * 0.6, '#3e3c7a', { sw: 5 });
    const off = o.off !== undefined && t > o.off;
    for (let i = 0; i < 5; i++) {
      const x = -260 + i * 330, h = 420 + (i % 2) * 120, y = 1000 - h;
      s += R(x, y, 280, h, ['#5a5f8f', '#6b5f9a', '#4f6a8f'][i % 3]) + Pa(`M${x - 20},${y}L${x + 140},${y - 110}L${x + 300},${y}Z`, '#3a3566');
      for (let r = 0; r < 2; r++) for (let c = 0; c < 2; c++) { const lit = !off || ((i + r + c) % 7 === 9); s += R(x + 40 + c * 120, y + 60 + r * 150, 80, 100, lit ? '#ffd27a' : '#20224a', { sw: 4 }); if (lit) s += R(x + 20 + c * 120, y + 40 + r * 150, 120, 140, '#ffd27a', { stroke: false, op: 0.12 }); }
    }
    s += R(-300, 1000, 1680, 1400, '#2b2d4f', { stroke: false }) + Li('M-300,1000H1380', INK, 5) + R(-300, 1000, 1680, 90, '#4a4c70') + [0, 1, 2, 3, 4, 5].map(i => R(-250 + i * 280, 1500, 160, 22, '#ffd27a', { stroke: false, op: 0.6 })).join('');
    for (const x of [100, 900]) s += Li(`M${x},1000V560`, INK, 12) + Li(`M${x},1000V560`, '#555a7a', 6) + R(x - 30, 520, 60, 50, off ? '#3a3d5f' : '#fff1b0', { r: 8 });
    return s;
  },
  // warm kitchen at night, lit by a candle
  cuisine(t) {
    let s = room({ wall: '#f6e3c8', wall2: '#ecd0a8', floor: '#d9bfa0', floorLine: '#bf9f7d' });
    s += R(-300, 260, 1680, 70, '#b2794a') + [0, 1, 2, 3].map(i => R(-200 + i * 400, 380, 300, 300, '#e9b97f', { r: 10 }) + Ci(-50 + i * 400, 640, 10, INK, { stroke: false })).join('');
    s += windowFrame(400, 330, 280, 300, '#2a2f6b', [0, 1, 2].map(i => Ci(440 + i * 90, 380 + (i % 2) * 80, 5, '#fff7c2', { stroke: false })).join(''), null);
    s += R(-300, -300, 1680, 2600, '#2a1838', { stroke: false, op: 0.38 });
    return s;
  },
  kitchenTable() { return El(540, 1330, 640, 120, '#c98b55') + El(540, 1320, 600, 100, '#d99a62', { stroke: false }) + R(140, 1380, 50, 500, '#9a6a3d', { r: 8 }) + R(890, 1380, 50, 500, '#9a6a3d', { r: 8 }); },
  // phone screen UI filling the frame (inner scene drawn by caller)
  phoneUI(t, o = {}) {
    let s = R(-300, -300, 1680, 2600, '#2b2340', { stroke: false });
    s += R(110, 160, 860, 1600, '#1d1a26', { r: 90, sw: 8 }) + R(140, 200, 800, 1520, '#fde9f1', { r: 60, sw: 4 });
    s += R(440, 190, 200, 40, '#1d1a26', { r: 20, stroke: false });
    return s;
  },
};
export function starD(cx, cy, R0, r0) { let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r0 : R0; d += (i ? 'L' : 'M') + f(cx + Math.cos(a) * rr) + ',' + f(cy + Math.sin(a) * rr); } return d + 'Z'; }

// ------------------------------------------------------------------ props (twin video)
export function guitar(x, y, k = 1, rot = -25) {
  const body = Pa('M-40,-60C-90,-70 -100,0 -70,20C-110,50 -90,120 -20,110C40,105 60,60 30,30C60,0 40,-60 -40,-60Z', '#d9822b', { sw: 5 });
  return G(`translate(${f(x)},${f(y)}) rotate(${rot}) scale(${f(k)})`, body + Ci(-25, 20, 22, '#5a3218', { sw: 4 }) + R(-10, -230, 22, 190, '#7a4a26', { r: 4, sw: 4 }) + R(-18, -270, 38, 50, '#5a3218', { r: 8, sw: 4 }) + R(-45, 70, 50, 12, '#5a3218', { r: 3, sw: 3 }) + Li('M-5,-225V80M5,-225V80', '#f4efe6', 1.5));
}
const G = (tr, s) => `<g transform="${tr}">${s}</g>`;
export function mic(k = 1) { return G(`scale(${k})`, R(-8, -10, 16, 70, '#2b2f3a', { r: 6, sw: 3 }) + Ci(0, -24, 20, '#9aa3b5', { sw: 4 }) + Li('M-12,-30h24M-12,-20h24', '#5a6070', 2)); }
export function trophy(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Pa('M-70,-160H70Q70,-60 0,-40Q-70,-60 -70,-160Z', '#ffcf33', { sw: 6 }) + Li('M-70,-140Q-120,-140 -100,-95Q-90,-75 -55,-75M70,-140Q120,-140 100,-95Q90,-75 55,-75', INK, 14) + Li('M-70,-140Q-120,-140 -100,-95Q-90,-75 -55,-75M70,-140Q120,-140 100,-95Q90,-75 55,-75', '#ffcf33', 7) + R(-14, -42, 28, 50, '#e0a81e', { sw: 5 }) + R(-55, 6, 110, 34, '#7a4a26', { r: 6, sw: 5 }) + `<path d="${starD(0, -110, 26, 11)}" fill="#fff3a0" stroke="${INK}" stroke-width="3"/>`); }
export function medal(x, y, k = 1, label = '') { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Pa('M-30,-110L-10,-20H10L30,-110Z', '#3d8bff', { sw: 4 }) + Ci(0, 10, 38, '#c8ccd6', { sw: 5 }) + Ci(0, 10, 24, 'none', { sw: 3, stroke: '#9aa3b5' }) + (label ? Tx(0, 22, label, 30, INK, { font: 'CAP' }) : '')); }
export function paper(x, y, k = 1, lines = [], o = {}) { // sheet of paper with handwritten lines (array of [text,size,color])
  let s = R(-150, -200, 300, 400, o.color || '#ffffff', { r: 6, sw: 5 }) + (o.ruled ? [0, 1, 2, 3, 4, 5, 6].map(i => Li(`M-120,${-120 + i * 45}H120`, '#bcd6ff', 2)).join('') : '');
  lines.forEach(([t, sz, c, yy], i) => { s += Tx(0, yy ?? (-130 + i * 70), t, sz || 40, c || INK, { font: o.font || 'CAP' }); });
  if (o.draw) s += o.draw;
  return G(`translate(${f(x)},${f(y)}) rotate(${o.rot || 0}) scale(${f(k)})`, s);
}
export const castleDrawing = `<path d="M-90,120V-10H-60V-40H-30V-10H30V-40H60V-10H90V120Z" fill="#c9b8ff" stroke="#7b3fe4" stroke-width="5"/><path d="M-20,120V60Q0,40 20,60V120Z" fill="#7b3fe4"/><path d="M-75,-40L-45,-90L-15,-40Z" fill="#ff6b9a" stroke="#c0392b" stroke-width="4"/><path d="M45,-40L75,-90L105,-40Z" fill="#ff6b9a" stroke="#c0392b" stroke-width="4"/><circle cx="90" cy="-150" r="28" fill="#ffd23f"/>`;
export const stickDrawing = `<circle cx="0" cy="-60" r="34" fill="none" stroke="#555" stroke-width="5"/><path d="M0,-26V60M0,60L-40,130M0,60L40,130M0,0L-55,20M0,0L50,-30" fill="none" stroke="#555" stroke-width="5" stroke-linecap="round"/><circle cx="-12" cy="-66" r="4" fill="#555"/><circle cx="12" cy="-66" r="4" fill="#555"/>`;
export function fridge(x, y, k = 1, inner = '') { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-170, -720, 340, 720, '#eef3f7', { r: 26, sw: 6 }) + Li('M-170,-470H170', INK, 5) + R(130, -640, 16, 110, '#9aa3b5', { r: 8, sw: 3 }) + R(130, -400, 16, 160, '#9aa3b5', { r: 8, sw: 3 }) + inner); }
export function bin(x, y, k = 1, inner = '') { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, inner + Pa('M-110,-230H110L90,0H-90Z', '#7a8394', { sw: 6 }) + R(-125, -250, 250, 30, '#5e6676', { r: 10, sw: 5 }) + Li('M-50,-200L-40,-20M0,-200V-20M50,-200L40,-20', '#5e6676', 5)); }
export function speech(x, y, txt, k = 1, o = {}) { const w = Math.max(200, txt.length * (o.size || 54) * 0.62 + 80), h = (o.size || 54) * 1.9; return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-w / 2, -h / 2, w, h, o.fill || '#ffffff', { r: h / 2, sw: 6 }) + Pa(`M${o.tail ?? -30},${h / 2 - 4}L${(o.tail ?? -30) - 30},${h / 2 + 45}L${(o.tail ?? -30) + 30},${h / 2 - 4}Z`, o.fill || '#ffffff', { sw: 6 }) + R((o.tail ?? -30) - 26, h / 2 - 12, 60, 14, o.fill || '#ffffff', { stroke: false }) + Tx(0, (o.size || 54) * 0.36, txt, o.size || 54, o.color || INK)); }
export function halo(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, El(0, 0, 60, 16, 'none', { sw: 14, stroke: INK }) + El(0, 0, 60, 16, 'none', { sw: 8, stroke: '#ffe066' })); }
export function sparkles(x, y, t, n = 6, r = 140, c = '#ffd23f') { let s = ''; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + t * 0.8, sc = 0.6 + 0.5 * Math.abs(Math.sin(t * 4 + i)); s += `<path d="${starD(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.7, 18 * sc, 7 * sc)}" fill="${c}" stroke="${INK}" stroke-width="3"/>`; } return s; }
export function notes(x, y, t, n = 5) { let s = ''; for (let i = 0; i < n; i++) { const a = (t * 0.5 + i / n) % 1; s += Tx(x + Math.sin(a * 6 + i) * 60 + (i % 2) * 40, y - a * 380, i % 2 ? '♪' : '♫', 80, ['#7b3fe4', '#ff7a1a', '#3dc9a5'][i % 3], { font: 'sans-serif', stroke: INK, sw: 5, extra: ` opacity="${(1 - a).toFixed(2)}"` }); } return s; }
export function confetti(t, n = 70, area = [-100, 1180]) { let s = ''; for (let i = 0; i < n; i++) { const x = area[0] + ((i * 151) % (area[1] - area[0])), y = ((t * 520 + i * 197) % 2100) - 200, r = (t * 4 + i) % 6.28; s += `<rect x="${f(x)}" y="${f(y)}" width="22" height="12" rx="3" fill="${['#ffd23f', '#ff6b9a', '#3dc9a5', '#7b3fe4', '#ff7a1a', '#3d8bff'][i % 6]}" transform="rotate(${f(r * 57)},${f(x)},${f(y)})"/>`; } return s; }
export function spotlight(x, topY, botY, w, op = 0.35) { return Pa(`M${x - 40},${topY}L${x + 40},${topY}L${x + w},${botY}L${x - w},${botY}Z`, '#fff6c8', { stroke: false, op }) + El(x, botY, w, w * 0.18, '#fff6c8', { stroke: false, op: op * 0.9 }); }
export function car(x, y, k = 1, o = {}) { // side view, facing left
  const c = o.color || '#e53950';
  return G(`translate(${f(x)},${f(y)}) scale(${f(k * (o.flip ? -1 : 1))},${f(k)})`, Pa('M-300,-60Q-300,-130 -230,-140L-150,-150Q-100,-250 0,-250H120Q190,-250 230,-150L290,-140Q320,-130 320,-60V-20H-300Z', c, { sw: 6 }) + Pa('M-120,-155Q-80,-230 -5,-230V-155Z', '#bfe6ff', { sw: 5 }) + Pa('M20,-230H110Q160,-230 190,-155H20Z', '#bfe6ff', { sw: 5 }) + (o.inside || '') + Ci(-170, -20, 62, '#2b2f3a', { sw: 6 }) + Ci(-170, -20, 26, '#9aa3b5', { sw: 4 }) + Ci(190, -20, 62, '#2b2f3a', { sw: 6 }) + Ci(190, -20, 26, '#9aa3b5', { sw: 4 }) + R(-310, -90, 40, 26, '#fff3a0', { r: 8, sw: 4 }) + R(290, -90, 34, 26, '#ff6b6b', { r: 8, sw: 4 }));
}
export function ball(x, y, k = 1, rot = 0) { return G(`translate(${f(x)},${f(y)}) rotate(${rot}) scale(${f(k)})`, Ci(0, 0, 44, '#ffffff', { sw: 5 }) + `<path d="${starD(0, 0, 18, 14).replace(/L/g, 'L')}" fill="#2b2421"/>` + Li('M-30,-30L-14,-10M30,-30L14,-10M0,44V20M-42,10L-18,6M42,10L18,6', INK, 3)); }

// ------------------------------------------------------------------ decors (twin video)
Object.assign(DECORS, {
  classe(t) {
    let s = room({ wall: '#fff4d6', wall2: '#ffe7b0', floor: '#e6d3bd', floorLine: '#ccb393' });
    s += R(160, 220, 760, 420, '#2e6b4f', { r: 10, sw: 8 }) + R(140, 640, 800, 24, '#a0703f', { r: 6 }) + Tx(540, 380, '2 + 2 = 4', 80, '#ffffff', { font: 'LG' }) + Tx(540, 520, 'Bonjour !', 60, '#ffffff', { font: 'LG' });
    let b = 'M-300,150'; for (let i = 0; i < 12; i++) b += `Q${-230 + i * 140},210 ${-160 + i * 140},150`;
    s += Li(b, INK, 4) + [...Array(12)].map((_, i) => Pa(`M${-280 + i * 140},162l50,0l-25,60Z`, ['#ffd23f', '#3dc9a5', '#7b3fe4', '#ff7a1a', '#ff6b9a'][i % 5], { sw: 3 })).join('');
    s += Ci(1010, 300, 60, '#ffffff', { sw: 6 }) + Li('M1010,300V262M1010,300H1036', INK, 5);
    return s;
  },
  desk(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-170, -20, 340, 36, '#f0c060', { r: 6 }) + R(-150, 14, 300, 120, '#e0a840', { r: 4, sw: 4 }) + Li('M-140,130v140M140,130v140', INK, 8)); },
  foot(t) {
    let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false });
    for (const [x, w] of [[-200, 420], [300, 520], [880, 460]]) s += El(x, 240, w * 0.5, 70, '#ffffff', { sw: 5 });
    s += R(-300, 640, 1680, 330, '#9aa3b5') + [0, 1, 2, 3].map(r => [...Array(14)].map((_, i) => Ci(-260 + i * 120 + (r % 2) * 60, 690 + r * 70, 22, TOPS2[(i + r) % 6], { sw: 3 })).join('')).join('');
    s += R(-300, 960, 1680, 1500, '#5cc46b', { stroke: false }) + Li('M-300,960H1380', INK, 5);
    for (let i = 0; i < 6; i++) s += R(-300, 1060 + i * 220, 1680, 110, '#52b862', { stroke: false });
    s += Li('M-300,1500H1380', '#ffffff', 8, ' opacity="0.85"') + El(540, 1500, 260, 70, 'none', { stroke: '#ffffff', sw: 8, op: 0.85 });
    return s;
  },
  goal(x, y, k = 1) { let s = R(-300, -320, 600, 320, 'none', { sw: 0, stroke: false }); for (let i = 0; i <= 12; i++) s += Li(`M${-280 + i * 46.6},-300V0`, '#ffffff', 2.5, ' opacity="0.8"'); for (let j = 0; j <= 6; j++) s += Li(`M-280,${-300 + j * 50}H280`, '#ffffff', 2.5, ' opacity="0.8"'); s += Li('M-300,0V-320H300V0', INK, 22) + Li('M-300,0V-320H300V0', '#ffffff', 14); return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, s); },
  garage(t, o = {}) {
    let s = R(-300, -300, 1680, 2600, '#d9d2c6', { stroke: false });
    s += R(-300, 1180, 1680, 1300, '#a9a39a', { stroke: false }) + Li('M-300,1180H1380', INK, 5);
    s += R(-160, 160, 320, 160, '#c7bfb2', { sw: 4 }) + R(860, 300, 360, 700, '#b0a798', { sw: 4 });
    for (let i = 0; i < 6; i++) s += R(900, 340 + i * 110, 280, 14, '#8d7b62', { sw: 3 });
    s += Li('M-300,1180L-60,700H1140L1380,1180', '#bdb4a6', 0);
    // garage door at left (closed, panels)
    s += R(-300, 380, 260, 800, '#e7e1d6', { sw: 6 }) + [0, 1, 2, 3, 4, 5].map(i => Li(`M-300,${510 + i * 120}H-40`, '#bdb4a6', 4)).join('');
    if (o.dent) s += Pa('M-40,780L-90,830L-50,880L-100,930L-40,980', 'none', { sw: 6 });
    s += Ci(540, 120, 40, '#fff3a0', { sw: 5 }) + Li('M540,-300V80', INK, 4);
    return s;
  },
  scene(t, o = {}) { // party hall with a stage
    let s = R(-300, -300, 1680, 2600, '#3b2a5c', { stroke: false });
    s += R(-300, 120, 1680, 60, '#8e2f3f') + [...Array(10)].map((_, i) => Pa(`M${-300 + i * 180},180Q${-210 + i * 180},420 ${-120 + i * 180},180Z`, '#a73a4f', { sw: 4 })).join('');
    s += Pa('M-300,180Q-120,700 -200,1000H-300Z', '#b23b52', { sw: 5 }) + Pa('M1380,180Q1200,700 1280,1000H1380Z', '#b23b52', { sw: 5 });
    s += R(140, 230, 800, 140, '#ffffff', { r: 30, sw: 6 }) + Tx(540, 330, o.banner || 'JOYEUX 18 ANS', 80, '#ff7a1a', { stroke: INK, sw: 8 });
    s += [...Array(14)].map((_, i) => Ci(-220 + i * 120, 420 + (i % 2) * 30, 14, ['#ffd23f', '#ff6b9a', '#3dc9a5'][i % 3], { sw: 3 })).join('');
    s += R(-300, 900, 1680, 110, '#7a4a26') + R(-300, 880, 1680, 40, '#a0703f');
    s += R(-300, 1010, 1680, 1400, '#4a3570', { stroke: false });
    return s;
  },
  creche(t) {
    let s = room({ wall: '#e9f7ff', wall2: '#cdeefe', floor: '#d6f0c8', floorLine: '#b8dca6', boards: false });
    for (let i = 0; i < 6; i++) s += Ci(-100 + i * 240, 300, 70, ['#ffd23f', '#ff6b9a', '#3dc9a5', '#7b3fe4', '#ff7a1a', '#3d8bff'][i], { sw: 5 }) + Tx(-100 + i * 240, 330, 'ABCDEF'[i], 80, '#ffffff', { font: 'LG' });
    s += R(700, 700, 360, 380, '#ffd27a', { r: 10 }) + Li('M700,890H1060', INK, 5) + Ci(780, 820, 30, '#ff6b6b', { sw: 4 }) + R(860, 790, 70, 70, '#3d8bff', { r: 8, sw: 4 }) + Ci(990, 820, 26, '#3dc9a5', { sw: 4 });
    for (const [x, y, c] of [[150, 1380, '#ff6b6b'], [300, 1450, '#3d8bff'], [880, 1420, '#ffd23f']]) s += R(x - 30, y - 60, 60, 60, c, { r: 8, sw: 4 }) + Tx(x, y - 15, 'A', 40, '#ffffff', { font: 'LG' });
    return s;
  },
});
const TOPS2 = ['#ff6b6b', '#3dc9a5', '#ffd23f', '#5b6ee1', '#ff9ab8', '#ff7a1a'];

// ------------------------------------------------------------------ props & decors (petit dernier)
export function bush(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, [[-80, -40, 70], [0, -70, 85], [80, -40, 70], [-40, -10, 60], [40, -10, 60]].map(([dx, dy, r]) => Ci(dx, dy, r, '#4caf6a', { sw: 5 })).join('') + Ci(-20, -60, 10, '#ff6b6b', { stroke: false }) + Ci(50, -30, 8, '#ff6b6b', { stroke: false })); }
export function bike(x, y, k = 1, rot = 0) {
  const rust = '#b5651d';
  return G(`translate(${f(x)},${f(y)}) rotate(${rot}) scale(${f(k)})`, Ci(-110, 0, 70, 'none', { sw: 10 }) + Ci(110, 0, 70, 'none', { sw: 10 }) + Ci(-110, 0, 70, 'none', { sw: 4, stroke: '#9aa3b5' }) + Ci(110, 0, 70, 'none', { sw: 4, stroke: '#9aa3b5' }) +
    Li('M-110,0L-20,-90L80,-90L110,0M-20,-90L0,0L80,-90M0,0L-110,0', INK, 14) + Li('M-110,0L-20,-90L80,-90L110,0M-20,-90L0,0L80,-90M0,0L-110,0', rust, 8) +
    R(-50, -120, 70, 18, '#2b2421', { r: 8, stroke: false }) + Li('M80,-90L70,-150L40,-160', INK, 8) + [[-60, -60, '#ff6b9a'], [30, -70, '#3dc9a5'], [50, -40, '#ffd23f']].map(([a, b, c]) => R(a, b, 34, 20, c, { r: 4, sw: 2.5 })).join(''));
}
export function crack(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Li('M0,0L-60,-80L-90,-200M0,0L80,-60L200,-90M0,0L30,90L10,220M0,0L-90,40L-230,70M-60,-80L-130,-60M80,-60L100,-150M30,90L110,140', '#ffffff', 9) + Li('M0,0L-60,-80L-90,-200M0,0L80,-60L200,-90M0,0L30,90L10,220M0,0L-90,40L-230,70M-60,-80L-130,-60M80,-60L100,-150M30,90L110,140', INK, 3)); }
export function vaseBroken(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Pa('M-70,0L-50,-50L-10,-40L-30,0Z', '#3d8bff', { sw: 4 }) + Pa('M10,0L20,-70L60,-30L50,0Z', '#3d8bff', { sw: 4 }) + Pa('M-120,0L-100,-25L-80,0Z', '#3d8bff', { sw: 3 }) + Pa('M80,0L95,-20L120,0Z', '#3d8bff', { sw: 3 }) + flowers(-5, 0)); }
export function suitcase(x, y, k = 1, col = '#7b3fe4') { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-110, -230, 220, 230, col, { r: 20, sw: 6 }) + R(-40, -270, 80, 46, 'none', { r: 12, sw: 10 }) + Li('M-60,-230V0M60,-230V0', shade(col, 0.75), 6) + Ci(-80, 8, 14, '#2b2421', { sw: 3 }) + Ci(80, 8, 14, '#2b2421', { sw: 3 }) + R(-30, -150, 60, 40, '#ffd23f', { r: 6, sw: 3 })); }
export function snow(t, n = 40) { let s = ''; for (let i = 0; i < n; i++) { const x = (i * 211) % 1400 - 160, y = ((t * 260 + i * 331) % 2300) - 250; s += Tx(x, y, '❄', 46, '#ffffff', { font: 'sans-serif', stroke: '#7fb6ff', sw: 3 }); } return s; }
export function postcard(x, y, k = 1, inner = '', txt = 'Bisous de la colo !') { return G(`translate(${f(x)},${f(y)}) scale(${f(k)}) rotate(-5)`, R(-260, -170, 520, 340, '#fffaf0', { r: 10, sw: 6 }) + `<clipPath id="pcl"><rect x="-240" y="-150" width="280" height="300" rx="6"/></clipPath><rect x="-240" y="-150" width="280" height="300" rx="6" fill="#bfe6ff" stroke="${INK}" stroke-width="3"/><g clip-path="url(#pcl)">${inner}</g>` + Tx(150, -40, txt.split(' ').slice(0, 2).join(' '), 34, '#e5368a', { font: 'LG' }) + Tx(150, 10, txt.split(' ').slice(2).join(' '), 34, '#e5368a', { font: 'LG' }) + R(160, -150, 70, 80, '#ff6b6b', { r: 4, sw: 3 }) + Li('M70,60H230M70,100H230', '#9aa3b5', 3)); }
export function tag(x, y, txt, k = 1, crossed = true, col = '#ffffff') { const w = txt.length * 30 + 60; return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-w / 2, -40, w, 80, col, { r: 14, sw: 5 }) + Tx(0, 18, txt, 48, INK) + (crossed ? Li(`M${-w / 2 - 10},10L${w / 2 + 10},-10`, '#ff3b3b', 9) : '')); }
export function clockFace(x, y, r, t, speed = 1) { const a = t * speed * 6.283, b = a / 12; return Ci(x, y, r, '#ffffff', { sw: 6 }) + Li(`M${x},${y}L${f(x + Math.sin(a) * r * 0.8)},${f(y - Math.cos(a) * r * 0.8)}`, INK, 5) + Li(`M${x},${y}L${f(x + Math.sin(b) * r * 0.5)},${f(y - Math.cos(b) * r * 0.5)}`, INK, 8) + Ci(x, y, 7, INK, { stroke: false }); }

Object.assign(DECORS, {
  aire(t) {
    let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false });
    for (const [x, w] of [[-100, 380], [500, 460], [1050, 380]]) s += El(x, 230, w * 0.5, 60, '#ffffff', { sw: 5 });
    s += Pa('M-300,820Q100,700 500,780T1380,760V980H-300Z', '#8bd696', { sw: 5 });
    s += R(-300, 960, 1680, 300, '#6b7080', { stroke: false }) + Li('M-300,960H1380', INK, 5) + [0, 1, 2, 3, 4, 5].map(i => R(-260 + i * 300, 1100, 160, 18, '#ffffff', { stroke: false })).join('');
    s += R(-300, 1260, 1680, 1200, '#d9d2c6', { stroke: false }) + Li('M-300,1260H1380', INK, 5);
    s += Li('M920,1260V700', INK, 12) + Li('M920,1260V700', '#9aa3b5', 6) + R(780, 560, 280, 160, '#2e7d4f', { r: 14, sw: 6 }) + Tx(920, 660, 'AIRE', 72, '#ffffff');
    s += R(60, 1000, 220, 200, '#ffffff', { r: 8 }) + R(60, 980, 220, 50, '#ff6b6b', { r: 8 }) + Tx(170, 1130, 'WC', 60, '#3d8bff');
    return s;
  },
  autoroute(t) {
    let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false });
    s += Pa('M-300,900Q200,760 600,840T1380,800V1100H-300Z', '#8bd696', { sw: 5 });
    s += Pa('M440,1000L640,1000L1300,2300L-220,2300Z', '#6b7080', { sw: 5 });
    for (let i = 0; i < 6; i++) { const a = ((t * 1.5 + i / 6) % 1); const y = 1000 + a * a * 1300, w = 6 + a * 30; s += R(540 - w / 2, y, w, 40 + a * 160, '#ffffff', { stroke: false }); }
    s += Li('M180,1100V620', INK, 12) + R(20, 480, 320, 170, '#3d6fb0', { r: 14, sw: 6 }) + Tx(180, 555, 'PARIS', 56, '#ffffff') + Tx(180, 620, '300 km', 50, '#ffffff');
    return s;
  },
  carInside(t) { // front view through the windshield
    let s = R(-300, -300, 1680, 2600, '#bfe6ff', { stroke: false }) + R(-300, 900, 1680, 300, '#8bd696', { stroke: false }) + Pa('M440,900L640,900L1000,1400L80,1400Z', '#6b7080', { stroke: false });
    s += Pa('M-300,-300H1380V2300H-300Z M60,380Q540,280 1020,380L1080,1180H0Z', '#4a5068', { extra: ' fill-rule="evenodd"' });
    return s;
  },
  dashboard() { return R(-300, 1180, 1680, 1200, '#3a3f52') + R(-300, 1150, 1680, 60, '#2b2f3a') + Ci(300, 1350, 150, '#2b2f3a', { sw: 8 }) + Ci(300, 1350, 120, 'none', { sw: 14, stroke: '#1d1a26' }) + R(620, 1260, 260, 120, '#1d1a26', { r: 16, sw: 4 }) + Tx(750, 1340, '0 km/h', 44, '#7fd3ff'); },
  gare(t) {
    let s = R(-300, -300, 1680, 2600, '#e9e4d8', { stroke: false });
    for (let i = 0; i < 7; i++) s += Pa(`M${-300 + i * 260},-300L${-170 + i * 260},250L${-40 + i * 260},-300Z`, '#d6cfbf', { stroke: false });
    s += Li('M-300,250H1380', INK, 5) + R(-300, 250, 1680, 40, '#b0a798');
    // train
    s += R(-300, 420, 1680, 520, '#3d6fb0', { r: 30 }) + R(-300, 820, 1680, 60, '#ffd23f', { stroke: false }) + [...Array(6)].map((_, i) => R(-240 + i * 280, 500, 200, 200, '#bfe6ff', { r: 20, sw: 5 })).join('') + R(1000, 500, 140, 380, '#2e4a7a', { r: 10, sw: 5 });
    s += R(-300, 940, 1680, 60, '#555a70') + R(-300, 1000, 1680, 1400, '#c9c2b4', { stroke: false }) + Li('M-300,1000H1380', INK, 5) + R(-300, 1030, 1680, 30, '#ffd23f', { stroke: false });
    s += Li('M120,250V120', INK, 8) + clockFace(120, 120, 60, 0.35, 0) + R(700, 300, 260, 100, '#1f2a52', { r: 12, sw: 5 }) + Tx(830, 368, 'QUAI 3', 50, '#ffffff');
    return s;
  },
  couloir(t) {
    let s = room({ wall: '#e6f0ff', wall2: '#d3e2fb', floor: '#e2cfb7', floorLine: '#c9b296' });
    s += R(700, 360, 300, 740, '#f4efe6', { r: 8, sw: 6 }) + Ci(730, 760, 14, '#ffd23f', { sw: 3 }) + R(740, 420, 220, 90, '#3d8bff', { r: 12, sw: 4 }) + Tx(850, 482, 'SDB', 56, '#ffffff');
    s += frame(120, 330, 220, 170, '#ffd6e6') + realHeart(230, 415, 1.2);
    return s;
  },
  douche(t) {
    let s = R(-300, -300, 1680, 2600, '#cfe8ff', { stroke: false });
    for (let r = 0; r < 14; r++) for (let c = 0; c < 10; c++) s += R(-300 + c * 170, -300 + r * 170, 170, 170, 'none', { sw: 3, stroke: '#a9cdee' });
    s += Li('M540,-300V200', INK, 12) + Li('M540,-300V200', '#c8ccd6', 6) + Pa('M440,200H640L600,260H480Z', '#c8ccd6', { sw: 5 });
    s += R(-300, 1300, 1680, 1100, '#e8f2fb', { stroke: false }) + Li('M-300,1300H1380', INK, 5);
    return s;
  },
});

// photo album: pages with a grid of photos; photos[i] = { svg, blur } drawn in 200x150 slots
export function album(x, y, k = 1, photos = [], o = {}) {
  let s = R(-500, -340, 1000, 680, '#7b3fe4', { r: 24, sw: 7 }) + R(-470, -310, 460, 620, '#fffaf0', { r: 10, sw: 4 }) + R(10, -310, 460, 620, '#fffaf0', { r: 10, sw: 4 }) + Li('M0,-330V330', INK, 6);
  const slots = []; for (const px of [-470, 10]) for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) slots.push([px + 20 + c * 220, -290 + r * 200]);
  slots.forEach(([sx, sy], i) => {
    const ph = photos[i]; if (!ph) return;
    const id = `alb${i}${o.id || ''}`;
    s += `<clipPath id="${id}c"><rect x="${sx}" y="${sy}" width="200" height="160" rx="6"/></clipPath>` + R(sx - 8, sy - 8, 216, 176, '#ffffff', { r: 6, sw: 3 }) +
      (ph.blur ? `<filter id="${id}f" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${f(ph.blur)}"/></filter>` : '') +
      `<g clip-path="url(#${id}c)"><rect x="${sx}" y="${sy}" width="200" height="160" fill="${ph.bg || '#bfe6ff'}"/><g${ph.blur ? ` filter="url(#${id}f)"` : ''} transform="translate(${sx},${sy})">${ph.svg || ''}</g></g>` + R(sx, sy, 200, 160, 'none', { r: 6, sw: 3 });
  });
  return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, s);
}

// ------------------------------------------------------------------ national flag pinned on the wall (country videos)
import { flagSVG, FLAGS } from './flags.js';
export { FLAGS };
export function wallFlag(x, y, w, code, t = 0) {
  const h = w * 0.66, id = 'wf' + code + Math.round(x) + Math.round(y);
  let wave = ''; for (let i = 0; i < 6; i++) wave += `<rect x="${f(x + i * w / 6)}" y="${f(y)}" width="${f(w / 6 + 1)}" height="${f(h)}" fill="#000" opacity="${(0.06 + 0.06 * Math.sin(i * 1.3 + t * 2)).toFixed(3)}"/>`;
  return `<clipPath id="${id}"><rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" rx="6"/></clipPath>` + R(x + 10, y + 12, w, h, '#000', { stroke: false, op: 0.15, r: 6 }) +
    `<g clip-path="url(#${id})">${flagSVG(code, x, y, w, h)}${wave}</g>` + R(x, y, w, h, 'none', { r: 6, sw: 6 }) + Ci(x + 14, y + 14, 9, '#c8ccd6', { sw: 3 }) + Ci(x + w - 14, y + 14, 9, '#c8ccd6', { sw: 3 });
}

// ------------------------------------------------------------------ props & decors (naître Congolais)
export function speaker(x, y, k = 1, t = 0) { const b = 1 + 0.05 * Math.abs(Math.sin(t * 12)); return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, R(-120, -380, 240, 380, '#2b2f3a', { r: 18, sw: 6 }) + Ci(0, -270, 62 * b, '#4a5068', { sw: 5 }) + Ci(0, -270, 26, '#1d1a26', { stroke: false }) + Ci(0, -110, 88 * b, '#4a5068', { sw: 5 }) + Ci(0, -110, 36, '#1d1a26', { stroke: false }) + Ci(80, -350, 8, '#3dc9a5', { stroke: false })); }
export function fufu(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, El(0, 0, 110, 32, '#ffffff', { sw: 4 }) + El(-30, -26, 46, 34, '#f4efe6', { sw: 4 }) + El(30, -22, 42, 30, '#fbf7ee', { sw: 4 })); }
export function pondu(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, Pa('M-100,-30H100Q90,40 0,44Q-90,40 -100,-30Z', '#c0392b', { sw: 5 }) + El(0, -30, 100, 24, '#3c7a2e', { sw: 4 }) + Li('M-60,-34q10,-8 20,0M0,-30q10,-8 20,0M40,-36q10,-8 20,0', '#5fa64a', 4)); }
export function fish(x, y, k = 1) { return G(`translate(${f(x)},${f(y)}) scale(${f(k)})`, El(0, 0, 110, 30, '#ffffff', { sw: 4 }) + Pa('M-70,-14Q-10,-50 50,-14Q-10,22 -70,-14Z', '#c98b55', { sw: 4 }) + Pa('M50,-14L85,-36V8Z', '#c98b55', { sw: 4 }) + Ci(-50, -18, 4, INK, { stroke: false })); }
export function globe(x, y, r, t = 0) { const id = 'gl' + Math.round(x); let s = `<clipPath id="${id}"><circle cx="${f(x)}" cy="${f(y)}" r="${f(r)}"/></clipPath>` + Ci(x, y, r, '#4fb3e8', { sw: 6 }) + `<g clip-path="url(#${id})">`; for (let i = -2; i < 4; i++) { const cx = x + (((t * 0.25 + i * 0.45) % 1.8) - 0.9) * r * 2.2; s += El(cx, y - r * 0.2 + (i % 2) * r * 0.5, r * 0.32, r * 0.42, '#5cc46b', { sw: 4 }); } s += `</g>` + Li(`M${f(x)},${f(y + r)}V${f(y + r + 60)}M${f(x - 70)},${f(y + r + 60)}H${f(x + 70)}`, INK, 10); return s; }
export function plane(x, y, k = 1, rot = 0) { return G(`translate(${f(x)},${f(y)}) rotate(${rot}) scale(${f(k)})`, Pa('M-90,-12H70Q100,-12 100,0Q100,12 70,12H-90Z', '#ffffff', { sw: 5 }) + Pa('M-10,-10L-50,-70H-20L30,-10Z', '#3d8bff', { sw: 4 }) + Pa('M-10,10L-50,70H-20L30,10Z', '#3d8bff', { sw: 4 }) + Pa('M-80,-10L-100,-40H-80L-60,-10Z', '#3d8bff', { sw: 4 })); }
export function bunting(y, colors, t = 0) { let b = `M-300,${y}`; for (let i = 0; i < 12; i++) b += `Q${-230 + i * 140},${y + 70} ${-160 + i * 140},${y}`; let s = Li(b, INK, 4); for (let i = 0; i < 12; i++) s += Pa(`M${-280 + i * 140},${y + 15}l50,0l-25,${f(64 + Math.sin(t * 3 + i) * 4)}Z`, colors[i % colors.length], { sw: 3.5 }); return s; }
Object.assign(DECORS, {
  aeroport(t) {
    let s = R(-300, -300, 1680, 2600, '#e9eef5', { stroke: false });
    s += R(-300, 120, 1680, 620, '#bfe6ff', { sw: 5 }) + [...Array(8)].map((_, i) => Li(`M${-300 + i * 240},120V740`, '#9aa3b5', 8)).join('') + Li('M-300,430H1380', '#9aa3b5', 6);
    s += plane(820, 300, 1.4, -8);
    s += R(140, 790, 800, 230, '#1d1a26', { r: 16, sw: 6 }) + Tx(540, 850, 'DÉPARTS', 44, '#ffd23f');
    [['PARIS', '14:30'], ['MONTRÉAL', '15:10'], ['BRUXELLES', '16:05']].forEach(([c, h], i) => { s += Tx(260, 905 + i * 44, c, 34, '#ffffff', { anchor: 'start' }) + Tx(820, 905 + i * 44, h, 34, '#3dc9a5', { anchor: 'end' }); });
    s += R(-300, 1080, 1680, 1400, '#d9dde6', { stroke: false }) + Li('M-300,1080H1380', INK, 5) + [...Array(10)].map((_, i) => Li(`M${540 + (i - 5) * 80},1080L${540 + (i - 5) * 320},2300`, '#c5cad6', 3)).join('');
    return s;
  },
});
