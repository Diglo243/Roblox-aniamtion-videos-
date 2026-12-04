// 2D "psycho-facts" scene kit: backgrounds, props, pop/idle animation, camera, captions.
// Everything returns SVG strings in a 1080 x 1920 frame.
'use strict';
const K = require('./characters2d');
const { OL, shade, P, C } = K;

const W = 1080, H = 1920;
const T = (x, y, s = 1, r = 0) => `translate(${x.toFixed(1)} ${y.toFixed(1)})` + (r ? ` rotate(${r.toFixed(2)})` : '') + (s !== 1 ? ` scale(${s.toFixed(4)})` : '');
const G = (x, y, s, r, inner) => `<g transform="${T(x, y, s, r)}">${inner}</g>`;
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const easeOut = k => 1 - Math.pow(1 - clamp(k), 3);
const easeInOut = k => { k = clamp(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };

// "pop" entrance of the reference: element appears oversized for ~2 frames then settles (overshoot)
function popScale(dt) {
  if (dt < 0) return 0;
  if (dt < 0.05) return 1.6;
  if (dt < 0.15) return lerp(1.6, 0.94, (dt - 0.05) / 0.1);
  if (dt < 0.23) return lerp(0.94, 1, (dt - 0.15) / 0.08);
  return 1;
}
// pop an element whose inner drawing is centred on (0,0)
const pop = (t, t0, x, y, s, inner, r = 0) => t < t0 ? '' : G(x, y, s * popScale(t - t0), r, inner);
const wob = (t, amp = 3, f = 1.3, ph = 0) => amp * Math.sin(2 * Math.PI * f * t + ph);
const vib = (t, amp = 4) => amp * Math.sin(t * 61) * Math.cos(t * 37);

// ------------------------------------------------------------------ text helpers
const txt = (x, y, s, size, color = '#fff', o = {}) =>
  `<text x="${x}" y="${y}" text-anchor="${o.anchor || 'middle'}" font-family="P" font-weight="${o.weight || 800}" font-size="${size}" ` +
  (o.noStroke ? '' : `stroke="${o.stroke || OL}" stroke-width="${o.sw || size * 0.2}" stroke-linejoin="round" paint-order="stroke" `) +
  `fill="${color}"${o.ls ? ` letter-spacing="${o.ls}"` : ''}>${s}</text>`;

// ------------------------------------------------------------------ characters
function blinkAt(t, seed = 0) { const p = (t + seed * 0.77) % 3.3; return p > 3.18; }
// standing character, feet at (x,y)
function char(c, t, { x, y, s = 1, emo = 'neutral', pose = 'idle', flip = false, seed = 0, breathe = true, blink = true, extra = '' }) {
  const cc = { ...c, _blink: blink && emo !== 'sleep' && blinkAt(t, seed) };
  const sc = s * (c.scale || 1);
  const by = breathe ? 1 + 0.012 * Math.sin(2 * Math.PI * 0.55 * t + seed) : 1;
  return `<g transform="translate(${x} ${y}) scale(${flip ? -sc : sc} ${sc * by}) translate(-200 -540)">${K.body(cc, { emo, pose })}${extra}</g>`;
}
// floating head centred on (x,y)
function head(c, t, { x, y, s = 1, emo = 'neutral', seed = 0, blink = true, r = 0 }) {
  const cc = { ...c, _blink: blink && emo !== 'sleep' && blinkAt(t, seed) };
  return `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s}) translate(-200 -170)">${K.head(cc, emo)}</g>`;
}
function brain(t, { x, y, s = 1, emo = 'happy', color = '#F7A6C1', bob = true }) {
  const dy = bob ? wob(t, 8, 0.8) : 0;
  return `<g transform="translate(${x} ${y + dy}) scale(${s}) translate(-200 -230)">${K.brain(emo, color)}</g>`;
}
// hand position (frame coords) of a standing character
function hand(c, { x, y, s = 1, pose = 'idle', flip = false }, side = 'R') {
  const a = K.ARMS[pose] || K.ARMS.idle; const h = side === 'R' ? a.hr : a.hl;
  const sc = s * (c.scale || 1);
  return [x + (flip ? -1 : 1) * (h[0] - 200) * sc, y + (h[1] - 540) * sc];
}

// ------------------------------------------------------------------ backgrounds
const rect = (fill, x = 0, y = 0, w = W, h = H) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}"/>`;
function bgCircle(col, { r = 560, cy = 860, light = 0.22 } = {}) {
  return rect(col) + `<circle cx="${W / 2}" cy="${cy}" r="${r}" fill="${shade(col, light)}"/>`;
}
function sunburst(col, t = 0, { cy = 820, n = 14, light = 0.08 } = {}) {
  let s = rect(col);
  const rot = t * 6, R = 2400, b = shade(col, light);
  for (let i = 0; i < n; i++) {
    const a0 = (i * 2 * Math.PI / n) + rot * Math.PI / 180, a1 = a0 + Math.PI / n;
    s += `<path d="M${W / 2} ${cy} L${W / 2 + R * Math.cos(a0)} ${cy + R * Math.sin(a0)} L${W / 2 + R * Math.cos(a1)} ${cy + R * Math.sin(a1)} Z" fill="${b}"/>`;
  }
  return s + `<circle cx="${W / 2}" cy="${cy}" r="520" fill="${shade(col, 0.1)}" opacity=".55"/>`;
}
function stripes(col, col2, w = 60, y1 = H) {
  let s = rect(col, 0, 0, W, y1);
  for (let x = 0; x < W; x += w * 2) s += rect(col2, x, 0, w, y1);
  return s;
}
function windowNight(x, y, w = 260, h = 300, { day = false, moon = true } = {}) {
  const sky = day ? '#9FD8F5' : '#262A5E';
  let s = `<g transform="translate(${x - w / 2} ${y - h / 2})">` + P(sky, `M0 0 H${w} V${h} H0 Z`);
  if (day) s += `<circle cx="${w * .7}" cy="${h * .3}" r="${w * .12}" fill="#FFE066"/>` + P('#fff', `M${w * .15} ${h * .62} q20 -30 50 -10 q25 -25 50 5 q20 0 20 20 h-120 Z`, 'stroke-width="5"');
  else {
    if (moon) s += `<circle cx="${w * .72}" cy="${h * .3}" r="${w * .11}" fill="#FFE98A"/>`;
    [[.2, .2], [.4, .12], [.3, .45], [.15, .7], [.6, .6], [.85, .8], [.55, .85]].forEach(([a, b], i) =>
      s += `<path d="M${a * w} ${b * h - 7} L${a * w + 2} ${b * h - 2} L${a * w + 7} ${b * h} L${a * w + 2} ${b * h + 2} L${a * w} ${b * h + 7} L${a * w - 2} ${b * h + 2} L${a * w - 7} ${b * h} L${a * w - 2} ${b * h - 2} Z" fill="#fff" opacity="${.6 + (i % 3) * .15}"/>`);
  }
  s += `<path d="M${w / 2} 0 V${h} M0 ${h / 2} H${w}" stroke="${OL}" stroke-width="12"/><path d="M${w / 2} 0 V${h} M0 ${h / 2} H${w}" stroke="#F4F1EA" stroke-width="5"/>`;
  s += `<rect x="0" y="0" width="${w}" height="${h}" fill="none" stroke="${OL}" stroke-width="16"/><rect x="0" y="0" width="${w}" height="${h}" fill="none" stroke="#F4F1EA" stroke-width="7"/>`;
  return s + '</g>';
}
function frame(x, y, w = 150, h = 120, kind = 'mountain') {
  let s = `<g transform="translate(${x - w / 2} ${y - h / 2})">` + P('#C98A4B', `M0 0 H${w} V${h} H0 Z`) + P('#BFE7F2', `M14 14 H${w - 14} V${h - 14} H14 Z`, 'stroke-width="4"');
  if (kind === 'mountain') s += `<path d="M18 ${h - 18} L${w * .4} ${h * .38} L${w * .58} ${h * .62} L${w * .7} ${h * .48} L${w - 18} ${h - 18} Z" fill="#5BBF6A" stroke="${OL}" stroke-width="4" stroke-linejoin="round"/>`;
  if (kind === 'sun') s += `<circle cx="${w / 2}" cy="${h / 2}" r="${h * .22}" fill="#FFD23F" stroke="${OL}" stroke-width="4"/>`;
  return s + '</g>';
}
function lamp(x, y = 0, len = 120, on = true) {
  return (on ? `<path d="M${x - 40} ${y + len + 46} L${x - 220} ${y + 1500} L${x + 220} ${y + 1500} L${x + 40} ${y + len + 46} Z" fill="#FFF6D8" opacity=".18"/>` : '') +
    `<path d="M${x} ${y} V${y + len}" stroke="${OL}" stroke-width="6"/>` + P('#F27C5B', `M${x - 46} ${y + len + 46} L${x - 22} ${y + len} L${x + 22} ${y + len} L${x + 46} ${y + len + 46} Z`, 'stroke-width="6"');
}
function bedroom(t, { clock = null, night = true } = {}) {
  let s = stripes(night ? '#3E3678' : '#CFE3F7', night ? '#433B80' : '#D7E8F9', 46, 1460);
  s += rect(night ? '#2C2558' : '#B9784A', 0, 1460, W, H - 1460) + `<path d="M0 1460 H${W}" stroke="${OL}" stroke-width="8"/>`;
  s += windowNight(780, 470, 270, 310, { day: !night });
  s += frame(250, 400, 150, 130, 'sun');
  if (clock) s += wallClock(clock[0], clock[1], 250, 650, 80);
  return s;
}
function living(t, { day = false } = {}) {
  let s = stripes('#F6E2BE', '#F1D8AC', 38, 1380);
  s += rect('#B8784B', 0, 1380, W, H - 1380);
  for (let y = 1440; y < H; y += 90) s += `<path d="M0 ${y} H${W}" stroke="${shade('#B8784B', -.12)}" stroke-width="4"/>`;
  s += `<path d="M0 1380 H${W}" stroke="${OL}" stroke-width="8"/>`;
  s += frame(250, 470, 170, 130) + windowNight(800, 470, 250, 290, { day });
  s += lamp(300, 0, 150, !day) + lamp(780, 0, 90, !day);
  return s;
}
function lab(t) {
  let s = rect('#E4EEF6', 0, 0, W, 1360) + rect('#C3CDD6', 0, 1360, W, H - 1360) + `<path d="M0 1360 H${W}" stroke="${OL}" stroke-width="8"/>`;
  for (let y = 80; y < 1360; y += 110) s += `<path d="M0 ${y} H${W}" stroke="#D5E2EC" stroke-width="4"/>`;
  // shelf with flasks
  s += P('#FFFFFF', 'M70 330 H470 V350 H70 Z', 'stroke-width="6"');
  ['#7B5CD6', '#3FB8AF', '#F27C8A', '#5BBF6A'].forEach((c, i) => {
    const x = 120 + i * 95;
    s += P('#fff', `M${x - 14} 200 h28 v40 l30 80 q4 10 -8 10 h-72 q-12 0 -8 -10 l30 -80 Z`, 'stroke-width="5"') +
      `<path d="M${x - 33} 290 l-6 16 q-3 8 7 8 h64 q10 0 7 -8 l-6 -16 Z" fill="${c}"/>`;
  });
  // monitor
  s += P('#2B2B33', 'M640 160 H960 V360 H640 Z') + `<rect x="660" y="180" width="280" height="160" fill="#BFF3E0"/>` +
    `<path d="M680 300 L740 250 L790 280 L850 220 L920 240" fill="none" stroke="#2FA889" stroke-width="8" stroke-linejoin="round"/>` + P('#2B2B33', 'M760 360 H840 V390 H760 Z', 'stroke-width="5"');
  return s;
}

// ------------------------------------------------------------------ props (centred on 0,0)
function wallClock(h, m, x, y, r = 90) {
  const ah = ((h % 12) + m / 60) * 30 - 90, am = m * 6 - 90;
  let s = C('#FFFFFF', 0, 0, r, 'stroke-width="9"');
  for (let i = 0; i < 12; i++) { const a = i * 30 * Math.PI / 180; s += `<path d="M${Math.cos(a) * r * .78} ${Math.sin(a) * r * .78} L${Math.cos(a) * r * .9} ${Math.sin(a) * r * .9}" stroke="${OL}" stroke-width="${i % 3 ? 4 : 7}" stroke-linecap="round"/>`; }
  const hand_ = (a, L, w, col) => `<path d="M0 0 L${Math.cos(a * Math.PI / 180) * L} ${Math.sin(a * Math.PI / 180) * L}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`;
  s += hand_(ah, r * .5, 10, OL) + hand_(am, r * .72, 7, '#E5484D') + `<circle r="9" fill="${OL}"/>`;
  return G(x, y, 1, 0, s);
}
function digitalClock(text, { red = true } = {}) {
  return P('#E5484D', 'M-190 -110 Q-190 -150 -150 -150 H150 Q190 -150 190 -110 V90 Q190 130 150 130 H-150 Q-190 130 -190 90 Z', 'stroke-width="10"') +
    P('#1F2433', 'M-150 -100 H150 V80 H-150 Z', 'stroke-width="6"') +
    `<text x="0" y="40" text-anchor="middle" font-family="P" font-weight="800" font-size="120" fill="${red ? '#FF5A5F' : '#5BFFB0'}">${text}</text>` +
    P('#FFD23F', 'M-150 -150 L-120 -200 L-80 -150 Z', 'stroke-width="7"') + P('#FFD23F', 'M150 -150 L120 -200 L80 -150 Z', 'stroke-width="7"') +
    P('#2B2B33', 'M-150 130 L-170 175 L-130 175 L-120 130 Z', 'stroke-width="6"') + P('#2B2B33', 'M150 130 L170 175 L130 175 L120 130 Z', 'stroke-width="6"');
}
function battery(level, col) {
  const w = 220, h = 110, f = Math.max(0, Math.min(1, level));
  return P('#FFFFFF', `M${-w / 2} ${-h / 2} H${w / 2} V${h / 2} H${-w / 2} Z`, 'stroke-width="10" rx="14"') + P(OL, `M${w / 2} -24 H${w / 2 + 22} V24 H${w / 2} Z`, 'stroke-width="4"') +
    `<rect x="${-w / 2 + 14}" y="${-h / 2 + 14}" width="${(w - 28) * f}" height="${h - 28}" rx="6" fill="${col}"/>`;
}
const bolt = (col = '#FFD23F') => P(col, 'M10 -60 L-28 6 L-2 6 L-14 60 L30 -10 L4 -10 Z', 'stroke-width="6"');
const zz = (t, size = 70) => [0, 1, 2].map(i => { const k = ((t * 0.6 + i / 3) % 1); return `<g opacity="${(1 - k).toFixed(2)}">${txt(i * 30 + k * 60, -k * 160, 'Z', size * (0.7 + i * 0.2), '#FFFFFF')}</g>`; }).join('');
function drop(emo = 'happy', col = '#9B6BE0', t = 0) {
  let s = P(col, 'M0 -120 C30 -70 90 -10 90 40 C90 95 50 130 0 130 C-50 130 -90 95 -90 40 C-90 -10 -30 -70 0 -120 Z', 'stroke-width="9"');
  s += `<path d="M-50 30 Q-52 -10 -26 -40" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".7"/>`;
  const eyes = emo === 'sleep' ? `<path d="M-38 40 q14 12 28 0 M10 40 q14 12 28 0" fill="none" stroke="${OL}" stroke-width="7" stroke-linecap="round"/>`
    : `<circle cx="-24" cy="40" r="16" fill="#fff" stroke="${OL}" stroke-width="5"/><circle cx="24" cy="40" r="16" fill="#fff" stroke="${OL}" stroke-width="5"/><circle cx="-22" cy="42" r="8" fill="${OL}"/><circle cx="26" cy="42" r="8" fill="${OL}"/>`;
  const brows = emo === 'angry' ? `<path d="M-42 12 L-10 24 M42 12 L10 24" stroke="${OL}" stroke-width="7" stroke-linecap="round"/>` : '';
  const mouth = emo === 'angry' ? `<path d="M-14 86 Q0 74 14 86" fill="none" stroke="${OL}" stroke-width="6" stroke-linecap="round"/>`
    : emo === 'sad' ? `<path d="M-12 86 Q0 76 12 86" fill="none" stroke="${OL}" stroke-width="6" stroke-linecap="round"/>`
      : `<path d="M-16 74 Q0 92 16 74" fill="none" stroke="${OL}" stroke-width="6" stroke-linecap="round"/>`;
  return s + eyes + brows + mouth + `<ellipse cx="-50" cy="70" rx="13" ry="8" fill="#F49AA6"/><ellipse cx="50" cy="70" rx="13" ry="8" fill="#F49AA6"/>`;
}
function badge(text, { bg = '#F2652B', fg = '#FFFFFF', size = 70, pad = 40 } = {}) {
  const w = text.length * size * 0.62 + pad * 2, h = size * 1.5;
  return P(bg, `M${-w / 2 + h / 2} ${-h / 2} H${w / 2 - h / 2} A${h / 2} ${h / 2} 0 0 1 ${w / 2 - h / 2} ${h / 2} H${-w / 2 + h / 2} A${h / 2} ${h / 2} 0 0 1 ${-w / 2 + h / 2} ${-h / 2} Z`, 'stroke-width="9"') +
    txt(0, size * 0.36, text, size, fg, { noStroke: true });
}
const bigText = (s, size = 220, col = '#FFE45C') => txt(0, size * 0.35, s, size, col, { sw: size * 0.13 });
const cross = (s = 1) => `<g transform="scale(${s})"><path d="M-150 -150 L150 150 M150 -150 L-150 150" stroke="${OL}" stroke-width="92" stroke-linecap="round"/><path d="M-150 -150 L150 150 M150 -150 L-150 150" stroke="#EE4B55" stroke-width="62" stroke-linecap="round"/></g>`;
function banner(text, { size = 72, bg = '#B3123A' } = {}) {
  const w = text.length * size * 0.66 + 90, h = size * 1.7;
  return P(bg, `M${-w / 2} ${-h / 2} H${w / 2} V${h / 2} L0 ${h / 2 + 50} L${-w / 2} ${h / 2} Z`, 'stroke-width="9"') + txt(0, size * 0.36, text, size, '#FFFFFF', { noStroke: true });
}
function bubble(text, { size = 58, tail = 'bl', bg = '#FFFFFF', fg = OL } = {}) {
  const w = Math.max(220, text.length * size * 0.6 + 80), h = size * 1.9;
  const tx = tail === 'bl' ? -w / 2 + 70 : w / 2 - 70, dir = tail === 'bl' ? -1 : 1;
  const tailD = `M${tx - 30} ${h / 2 - 10} L${tx + dir * 20} ${h / 2 + 55} L${tx + 30} ${h / 2 - 10} Z`;
  return P(bg, tailD, 'stroke-width="8"') +
    `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="34" fill="${bg}" stroke="${OL}" stroke-width="8"/>` +
    `<path d="M${tx - 26} ${h / 2 - 6} L${tx + 26} ${h / 2 - 6}" stroke="${bg}" stroke-width="12"/>` +
    txt(0, size * 0.36, text, size, fg, { noStroke: true });
}
const question = (col = '#FFD23F', size = 200) => txt(0, size * 0.35, '?', size, col, { sw: size * 0.12 });
const sparkle = (col = '#FFE45C', r = 26) => `<path d="M0 ${-r} Q${r * .18} ${-r * .18} ${r} 0 Q${r * .18} ${r * .18} 0 ${r} Q${-r * .18} ${r * .18} ${-r} 0 Q${-r * .18} ${-r * .18} 0 ${-r} Z" fill="${col}"/>`;
function phone(glow = 0) {
  return (glow ? `<circle r="${260}" fill="#7FD6FF" opacity="${0.22 * glow}"/><circle r="170" fill="#9BE2FF" opacity="${0.28 * glow}"/>` : '') +
    P('#2B2B33', 'M-70 -130 Q-70 -150 -50 -150 H50 Q70 -150 70 -130 V130 Q70 150 50 150 H-50 Q-70 150 -70 130 Z', 'stroke-width="8"') +
    `<rect x="-56" y="-124" width="112" height="236" rx="8" fill="#8FD8FF"/>` +
    `<rect x="-42" y="-100" width="84" height="22" rx="8" fill="#fff" opacity=".9"/><rect x="-42" y="-66" width="60" height="22" rx="8" fill="#fff" opacity=".7"/><rect x="-42" y="-32" width="84" height="60" rx="10" fill="#F27C8A"/>`;
}
const arrow = (len = 200, col = '#FFD23F') => P(col, `M${-len / 2} -22 H${len / 2 - 50} V-55 L${len / 2} 0 L${len / 2 - 50} 55 V22 H${-len / 2} Z`, 'stroke-width="8"');
function bed(w = 760, { blanket = '#F27C8A', frame_ = '#9C5B33' } = {}) { // mattress top at y=0, centred
  return P(frame_, `M${-w / 2} -60 H${-w / 2 + 40} V140 H${-w / 2} Z`) + P(frame_, `M${w / 2 - 40} -10 H${w / 2} V140 H${w / 2 - 40} Z`) +
    P('#FFFFFF', `M${-w / 2 + 40} 0 H${w / 2 - 40} V70 H${-w / 2 + 40} Z`) + P(frame_, `M${-w / 2 + 40} 70 H${w / 2 - 40} V100 H${-w / 2 + 40} Z`, 'stroke-width="6"');
}
const blanketD = (x0, x1, top, bottom, r = 40) => `M${x0} ${bottom} V${top + r} Q${x0} ${top} ${x0 + r} ${top} H${x1 - r} Q${x1} ${top} ${x1} ${top + r} V${bottom} Z`;
// character lying in bed (head left on the pillow), bed centred at x, mattress top y
function lyingInBed(c, t, { x = 540, y = 1300, s = 0.95, emo = 'neutral', blanket = '#F27C8A', seed = 0 } = {}) {
  // reference look: head upright on the pillow, body hidden under the blanket
  const w = 800, hx = x - w / 2 + 170, hy = y - 120;
  let out = G(x, y, 1, 0, bed(w));
  out += G(hx, y - 30, 1, 0, P('#FFFFFF', 'M-130 -50 Q-130 -70 -110 -70 H110 Q130 -70 130 -50 V20 Q130 34 110 34 H-110 Q-130 34 -130 20 Z', 'stroke-width="7"'));
  out += head(c, t, { x: hx, y: hy + 2 * Math.sin(2 * Math.PI * 0.4 * t), s, emo, seed, blink: emo !== 'sleep' });
  const by = 4 * Math.sin(2 * Math.PI * 0.4 * t), top = y - 110 + by;
  out += P(blanket, `M${hx + 60} ${y + 40} V${top + 40} Q${hx + 60} ${top} ${hx + 100} ${top - 10} Q${x + 60} ${top - 70 + by} ${x + w / 2 - 70} ${top} Q${x + w / 2 - 30} ${top + 10} ${x + w / 2 - 30} ${top + 50} V${y + 40} Z`, 'stroke-width="8"') +
    `<path d="M${hx + 64} ${top + 70} Q${x + 60} ${top + 10} ${x + w / 2 - 34} ${top + 70}" fill="none" stroke="${shade(blanket, .3)}" stroke-width="18"/>`;
  return out;
}
// character sitting up in bed, facing camera (blanket over the legs)
function sittingInBed(c, t, { x = 540, y = 1330, s = 1.4, emo = 'neutral', pose = 'idle', blanket = '#F27C8A', seed = 0, extra = '' } = {}) {
  const w = 820;
  let out = G(x, y + 10, 1, 0, P('#9C5B33', `M${-w / 2 + 40} -330 Q${-w / 2 + 40} -380 ${-w / 2 + 90} -380 H${w / 2 - 90} Q${w / 2 - 40} -380 ${w / 2 - 40} -330 V100 H${-w / 2 + 40} Z`));
  out += G(x, y - 250, 1, 0, P('#FFFFFF', 'M-160 -50 Q-160 -70 -140 -70 H140 Q160 -70 160 -50 V30 Q160 50 140 50 H-140 Q-160 50 -160 30 Z', 'stroke-width="7"'));
  out += char(c, t, { x, y: y + 120, s, emo, pose, seed, extra });
  out += P(blanket, blanketD(x - w / 2, x + w / 2, y - 40, y + 150), 'stroke-width="9"') + `<path d="M${x - w / 2} ${y + 10} H${x + w / 2}" stroke="${shade(blanket, .3)}" stroke-width="18"/>`;
  out += P('#9C5B33', `M${x - w / 2 - 20} ${y + 120} H${x + w / 2 + 20} V${y + 200} H${x - w / 2 - 20} Z`);
  return out;
}
function barChart(t, t0, bars, { x = 540, y = 1250, w = 640, h = 560 } = {}) { // bars: [{v (0..1), col, label}]
  let s = `<path d="M${x - w / 2} ${y - h} V${y} H${x + w / 2}" fill="none" stroke="${OL}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`;
  const bw = w / (bars.length * 2 + 1);
  bars.forEach((b, i) => {
    const k = easeOut((t - t0 - (b.delay || 0)) / 0.45);
    if (k <= 0) return;
    const bh = b.v * h * k, bx = x - w / 2 + bw * (1 + i * 2);
    s += P(b.col, `M${bx} ${y} V${y - bh} H${bx + bw} V${y} Z`, 'stroke-width="8"');
    if (b.label) s += txt(bx + bw / 2, y + 80, b.label, 56, '#FFFFFF');
    if (b.top && k > 0.95) s += txt(bx + bw / 2, y - bh - 30, b.top, 64, b.topCol || '#FFE45C');
  });
  return s;
}

// ------------------------------------------------------------------ camera
// cam: {z0, z1, cx, cy, ease} over the shot + punches [{t, amt}] + shakes [{t, dur, amp}]
function camera(t, lt, dur, cam = {}, inner) {
  const k = cam.ease === 'in' ? easeInOut(lt / dur) : (cam.ease === 'pop' ? easeOut(lt / 0.35) : lt / dur);
  let z = lerp(cam.z0 || 1, cam.z1 || cam.z0 || 1, clamp(k));
  for (const p of cam.punches || []) { const d = t - p.t; if (d >= 0 && d < 0.5) z *= 1 + (p.amt || 0.08) * Math.exp(-d * 9); }
  let sx = 0, sy = 0;
  for (const sh of cam.shakes || []) { const d = t - sh.t; if (d >= 0 && d < sh.dur) { const a = (sh.amp || 14) * (1 - d / sh.dur); sx += a * Math.sin(d * 83); sy += a * Math.cos(d * 71); } }
  const cx = cam.cx || W / 2, cy = cam.cy || H / 2;
  return `<g transform="translate(${(cx + sx).toFixed(1)} ${(cy + sy).toFixed(1)}) scale(${z.toFixed(4)}) translate(${-cx} ${-cy})">${inner}</g>`;
}

// ------------------------------------------------------------------ captions (reference style)
// 1-2 words at a time, sentence case kept, punctuation dropped, white with a thick dark outline,
// whole group in yellow when it holds a keyword. Hard cuts (no animation), like the reference.
function captionGroups(words, keywords = [], { maxWords = 2, maxChars = 15 } = {}) {
  const norm = w => w.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9'-]/g, '');
  const kw = new Set(keywords.map(norm));
  const groups = [];
  let cur = null;
  words.forEach((w, i) => {
    const disp = (w.display || w.word).replace(/[.,;:!?…«»"]/g, '');
    if (!cur || cur.words.length >= maxWords || (cur.text + ' ' + disp).length > maxChars || cur.brk) {
      cur = { words: [], text: '', start: w.start, end: w.end, yellow: false, brk: false };
      groups.push(cur);
    }
    cur.words.push(w); cur.text = cur.text ? cur.text + ' ' + disp : disp; cur.end = w.end;
    if (kw.has(norm(disp))) cur.yellow = true;
    if (/[.,;:!?]/.test(w.punct || '')) cur.brk = true;
  });
  groups.forEach((g, i) => { const nx = groups[i + 1]; g.show = nx ? Math.min(nx.start, g.end + 0.6) : g.end + 0.6; });
  return groups;
}
function captionSvg(groups, t, { y = 1238, size = 78 } = {}) {
  const g = groups.find(g => t >= g.start && t < g.show);
  if (!g) return '';
  const col = g.yellow ? '#FFE45C' : '#FFFFFF';
  return `<g>` +
    `<text x="${W / 2}" y="${y + 6}" text-anchor="middle" font-family="P" font-weight="800" font-size="${size}" stroke="#000" stroke-opacity=".35" stroke-width="${size * 0.26}" stroke-linejoin="round" fill="#000" fill-opacity=".35">${g.text}</text>` +
    `<text x="${W / 2}" y="${y}" text-anchor="middle" font-family="P" font-weight="800" font-size="${size}" stroke="${OL}" stroke-width="${size * 0.2}" stroke-linejoin="round" paint-order="stroke" fill="${col}">${g.text}</text></g>`;
}


// ------------------------------------------------------------------ kit 2 (street, game, MRI, building site…)
function street(t, { day = true } = {}) {
  let s = rect(day ? '#BFE6F7' : '#2A2350', 0, 0, W, 1250);
  // buildings
  [[60, 520, 260, '#F2A93B'], [330, 380, 230, '#E5867A'], [570, 600, 220, '#7FB4E8'], [800, 450, 260, '#9C88D6']].forEach(([x, y, w, c]) => {
    s += P(c, `M${x} ${y} H${x + w} V1250 H${x} Z`, 'stroke-width="7"');
    for (let yy = y + 50; yy < 1180; yy += 120) for (let xx = x + 35; xx < x + w - 50; xx += 80)
      s += `<rect x="${xx}" y="${yy}" width="44" height="60" rx="6" fill="${day ? '#E8F6FF' : '#FFE98A'}" stroke="${OL}" stroke-width="4"/>`;
  });
  if (day) s += G(880, 200, 1, 0, `<circle r="70" fill="#FFE066"/>`) + G(260, 200, 1, 0, P('#fff', 'M-90 20 q10 -50 60 -35 q20 -40 70 -15 q50 -5 50 50 Z', 'stroke-width="6"'));
  s += rect('#D8D2C4', 0, 1250, W, 230) + `<path d="M0 1250 H${W}" stroke="${OL}" stroke-width="8"/>`;
  s += rect('#55565E', 0, 1480, W, H - 1480) + `<path d="M0 1480 H${W}" stroke="${OL}" stroke-width="8"/>`;
  for (let x = 30; x < W; x += 140) s += `<rect x="${x}" y="1560" width="90" height="300" fill="#F4F1EA"/>`;
  return s;
}
function trafficLight(state = 'red', s_ = 1) {
  const on = { red: '#FF4D4D', orange: '#FFA62B', green: '#3DDC84' }, off = '#3A3A44';
  return `<g transform="scale(${s_})">` + P('#2B2B33', 'M-14 120 H14 V560 H-14 Z', 'stroke-width="6"') +
    P('#2B2B33', 'M-70 -160 Q-70 -190 -40 -190 H40 Q70 -190 70 -160 V120 Q70 150 40 150 H-40 Q-70 150 -70 120 Z') +
    ['red', 'orange', 'green'].map((k, i) => C(state === k ? on[k] : off, 0, -110 + i * 105, 40, 'stroke-width="6"') +
      (state === k ? `<circle cx="0" cy="${-110 + i * 105}" r="70" fill="${on[k]}" opacity=".25"/>` : '')).join('') + '</g>';
}
function gauge(level, label = 'RISQUE') { // vertical gauge, level 0..1 (green -> red)
  const h = 520, f = clamp(level);
  const col = f < .5 ? '#3DDC84' : f < .75 ? '#FFA62B' : '#FF4D4D';
  return P('#FFFFFF', `M-60 ${-h / 2} Q-60 ${-h / 2 - 60} 0 ${-h / 2 - 60} Q60 ${-h / 2 - 60} 60 ${-h / 2} V${h / 2} Q60 ${h / 2 + 60} 0 ${h / 2 + 60} Q-60 ${h / 2 + 60} -60 ${h / 2} Z`, 'stroke-width="10"') +
    `<rect x="-40" y="${h / 2 + 40 - (h + 80) * f}" width="80" height="${(h + 80) * f}" rx="36" fill="${col}"/>` +
    txt(0, h / 2 + 140, label, 46, '#FFFFFF');
}
function gameScreen(t) { // arcade driving game on a TV
  let s = P('#2B2B33', 'M-330 -230 H330 V230 H-330 Z', 'stroke-width="10"') + `<rect x="-300" y="-200" width="600" height="400" fill="#9FD8F5"/>`;
  s += `<path d="M-300 200 L-60 -60 H60 L300 200 Z" fill="#55565E"/>`;
  for (let i = 0; i < 5; i++) { const k = ((t * 1.5 + i / 5) % 1), y = -60 + k * 260, w = 6 + k * 18; s += `<rect x="${-w / 2}" y="${y}" width="${w}" height="${10 + k * 40}" fill="#fff"/>`; }
  s += `<rect x="-300" y="-200" width="600" height="140" fill="#9FD8F5"/><rect x="-300" y="-70" width="600" height="14" fill="#5BBF6A"/>`;
  s += G(0, 140, 1, 0, P('#E5484D', 'M-70 0 Q-70 -40 -40 -45 L-25 -75 H25 L40 -45 Q70 -40 70 0 V25 H-70 Z', 'stroke-width="6"') + C(OL, -45, 28, 14, 'stroke-width="2"') + C(OL, 45, 28, 14, 'stroke-width="2"'));
  return s + P('#2B2B33', 'M-60 230 H60 L80 270 H-80 Z', 'stroke-width="6"');
}
function mri(inner = '') { // MRI ring, something lying inside (inner drawn centred)
  return P('#FFFFFF', 'M-380 120 H380 V170 H-380 Z', 'stroke-width="8"') + P('#BFE6F7', 'M-460 80 H200 V120 H-460 Z', 'stroke-width="7"') + inner +
    `<circle r="300" fill="none" stroke="${OL}" stroke-width="150"/><circle r="300" fill="none" stroke="#F4F6F8" stroke-width="134"/>` +
    `<circle r="230" fill="none" stroke="${OL}" stroke-width="8"/>` + `<rect x="-60" y="-372" width="120" height="30" rx="10" fill="#3E7BF2"/>` + txt(0, -349, 'IRM', 24, '#fff', { noStroke: true });
}
const coin = () => C('#FFD23F', 0, 0, 30, 'stroke-width="6"') + `<circle r="16" fill="none" stroke="#E8A900" stroke-width="5"/>`;
const cone = () => P('#FF7A1A', 'M-40 60 L-12 -60 H12 L40 60 Z', 'stroke-width="6"') + `<path d="M-30 20 H30 M-21 -20 H21" stroke="#fff" stroke-width="12"/>` + P('#FF7A1A', 'M-55 60 H55 V78 H-55 Z', 'stroke-width="6"');
function worksSign(text = 'EN TRAVAUX') {
  return P('#2B2B33', 'M-80 60 V200 M80 60 V200', 'stroke-width="10"') + P('#FFD23F', 'M-210 -70 H210 V70 H-210 Z', 'stroke-width="9"') +
    `<path d="M-210 -70 H210 V70 H-210 Z" fill="none" stroke="${OL}" stroke-width="9"/>` + txt(0, 20, text, 62, OL, { noStroke: true });
}
const hardHat = () => P('#FFD23F', 'M-120 20 Q-120 -90 0 -90 Q120 -90 120 20 Z', 'stroke-width="8"') + P('#FFD23F', 'M-150 20 H150 V45 H-150 Z', 'stroke-width="8"') + `<path d="M0 -90 V20" stroke="${OL}" stroke-width="6"/>`;
function loadingBar(f, w = 600) {
  return P('#FFFFFF', `M${-w / 2} -45 H${w / 2} V45 H${-w / 2} Z`, 'stroke-width="9"') + `<rect x="${-w / 2 + 14}" y="-31" width="${(w - 28) * clamp(f)}" height="62" rx="10" fill="#3DDC84"/>` +
    txt(0, 120, `${Math.round(clamp(f) * 100)} %`, 60, '#FFFFFF');
}
const halo = () => `<ellipse rx="90" ry="26" fill="none" stroke="${OL}" stroke-width="22"/><ellipse rx="90" ry="26" fill="none" stroke="#FFD23F" stroke-width="12"/>`;
const equals = () => P('#FFFFFF', 'M-90 -55 H90 V-15 H-90 Z M-90 15 H90 V55 H-90 Z', 'stroke-width="8"');
// accessories drawn in character space (head centre ~ (200,170)) — pass as char({extra})
const bikeHelmet = (col = '#3E7BF2') => P(col, 'M88 140 Q86 40 200 34 Q314 40 312 140 Q260 118 200 118 Q140 118 88 140 Z', 'stroke-width="7"') +
  `<path d="M150 60 L170 110 M200 50 V112 M250 60 L230 110" stroke="${shade(col, .35)}" stroke-width="9" stroke-linecap="round"/>`;
const sunglasses = () => P('#1F1F28', 'M128 150 H190 Q192 196 158 196 Q126 196 128 150 Z M210 150 H272 Q274 196 240 196 Q208 196 210 150 Z', 'stroke-width="6"') +
  `<path d="M186 160 Q200 152 214 160 M128 154 L98 148 M272 154 L302 148" stroke="${OL}" stroke-width="7" fill="none"/><path d="M140 162 l14 -6" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`;


// ------------------------------------------------------------------ kit 3 (social media, slot machine…)
const heart = (col = '#EE4B55', r = 1) => `<g transform="scale(${r})">` + P(col, 'M0 40 C-60 0 -70 -40 -40 -55 C-20 -65 0 -50 0 -35 C0 -50 20 -65 40 -55 C70 -40 60 0 0 40 Z', 'stroke-width="7"') + '</g>';
function photoCard(count, { w = 300, kind = 'sun', likeCol = '#EE4B55' } = {}) { // invented photo app post
  const h = w * 1.25;
  let s = P('#FFFFFF', `M${-w / 2} ${-h / 2} H${w / 2} V${h / 2} H${-w / 2} Z`, 'stroke-width="8"');
  const ih = h - 90;
  s += `<rect x="${-w / 2 + 14}" y="${-h / 2 + 14}" width="${w - 28}" height="${ih - 14}" fill="${kind === 'danger' ? '#FFE3A3' : '#BFE6F7'}"/>`;
  if (kind === 'sun') s += `<circle cx="${w * .2}" cy="${-h * .25}" r="${w * .1}" fill="#FFD23F"/><path d="M${-w / 2 + 14} ${-h / 2 + ih} L${-w * .15} ${-h * .05} L${w * .05} ${h * .1} L${w * .2} 0 L${w / 2 - 14} ${-h / 2 + ih} Z" fill="#5BBF6A"/>`;
  if (kind === 'danger') s += G(0, -h * .1, w / 300, 0, P('#FFD23F', 'M0 -90 L95 75 H-95 Z', 'stroke-width="9"') + txt(0, 50, '!', 120, OL, { noStroke: true })) + txt(0, h * .2, 'DANGER', w * .14, '#E5484D', { noStroke: true });
  s += G(-w / 2 + 50, h / 2 - 42, 0.42, 0, heart(likeCol)) + `<text x="${-w / 2 + 84}" y="${h / 2 - 28}" font-family="P" font-weight="800" font-size="${w * .13}" fill="${OL}">${count}</text>`;
  return s;
}
const flash = (k) => `<rect width="${W}" height="${H}" fill="#FFFFFF" opacity="${clamp(k).toFixed(2)}"/>`;
const chocolate = () => P('#7A4A2A', 'M-110 -150 H110 V150 H-110 Z', 'stroke-width="8"') +
  [0, 1, 2].map(r => [0, 1].map(c => `<rect x="${-95 + c * 100}" y="${-135 + r * 98}" width="90" height="88" rx="8" fill="#93603A" stroke="${OL}" stroke-width="4"/>`).join('')).join('') +
  P('#E5484D', 'M-118 40 H118 V150 H-118 Z', 'stroke-width="8"') + txt(0, 112, 'CHOCO', 44, '#FFFFFF', { noStroke: true });
const bills = () => [2, 1, 0].map(i => G(i * 14, -i * 18, 1, -6 + i * 6, P('#7BCB7B', 'M-140 -75 H140 V75 H-140 Z', 'stroke-width="7"') +
  C('#A6E0A6', 0, 0, 42, 'stroke-width="5"') + txt(0, 20, '€', 54, '#2F7A3A', { noStroke: true }))).join('');
const finger = (col = '#F3C9A8') => P(col, 'M-30 160 V0 Q-30 -26 -6 -26 Q18 -26 18 0 V60 Q50 50 60 80 Q80 76 86 104 Q110 100 112 130 V200 Q112 250 60 260 H0 Q-50 250 -60 200 L-90 120 Q-100 95 -75 90 Q-55 88 -30 120 Z', 'stroke-width="8"');
function slotMachine(t, tStop, symbols = ['❤', '❤', '❤']) {
  let s = P('#E5484D', 'M-260 -280 Q-260 -330 -210 -330 H210 Q260 -330 260 -280 V280 H-260 Z', 'stroke-width="10"') +
    P('#FFD23F', 'M-230 -300 H230 V-220 H-230 Z', 'stroke-width="8"') + txt(0, -245, 'JACKPOT', 54, '#E5484D', { noStroke: true }) +
    P('#2B2B33', 'M-280 280 H280 V340 H-280 Z', 'stroke-width="8"') + P('#3A3A44', 'M260 -60 H300 V40 H260 Z', 'stroke-width="7"') +
    `<path d="M300 -10 L340 -160" stroke="${OL}" stroke-width="16" stroke-linecap="round"/>` + C('#E5484D', 340, -170, 30);
  const pool = ['❤', '7', '★', '❤', '🍒'];
  for (let i = 0; i < 3; i++) {
    const x = -150 + i * 150, stop = t >= tStop + i * 0.25;
    s += P('#FFFFFF', `M${x - 62} -170 H${x + 62} V90 H${x - 62} Z`, 'stroke-width="7"');
    const sym = stop ? symbols[i] : pool[Math.floor(t * 14 + i * 3) % pool.length];
    const off = stop ? 0 : ((t * 14 + i) % 1) * 60 - 30;
    s += `<text x="${x}" y="${-15 + off}" text-anchor="middle" font-family="P" font-weight="800" font-size="110" fill="${sym === '❤' ? '#EE4B55' : sym === '7' ? '#3E5C9A' : '#F2A93B'}">${sym === '❤' ? '♥' : sym === '🍒' ? '●' : sym}</text>`;
  }
  return s + P('#FFD23F', 'M-120 150 H120 V210 H-120 Z', 'stroke-width="7"');
}
function phoneFace(t, emo = 'smug') { // phone character (for the puppet ending)
  let s = P('#2B2B33', 'M-120 -220 Q-120 -250 -90 -250 H90 Q120 -250 120 -220 V220 Q120 250 90 250 H-90 Q-120 250 -120 220 Z', 'stroke-width="9"') +
    `<rect x="-98" y="-222" width="196" height="420" rx="12" fill="#8FD8FF"/>`;
  s += `<circle cx="-40" cy="-40" r="26" fill="#fff" stroke="${OL}" stroke-width="6"/><circle cx="40" cy="-40" r="26" fill="#fff" stroke="${OL}" stroke-width="6"/>` +
    `<circle cx="-34" cy="-36" r="12" fill="${OL}"/><circle cx="46" cy="-36" r="12" fill="${OL}"/>` +
    `<path d="M-70 -86 L-14 -70 M70 -86 L14 -70" stroke="${OL}" stroke-width="9" stroke-linecap="round"/>` +
    `<path d="M-50 40 Q0 70 56 30" fill="none" stroke="${OL}" stroke-width="9" stroke-linecap="round"/>`;
  return s;
}
const puppetCross = () => P('#9C5B33', 'M-180 -18 H180 V18 H-180 Z', 'stroke-width="7"') + P('#9C5B33', 'M-18 -120 H18 V120 H-18 Z', 'stroke-width="7"');
function thoughtBubble(inner, r = 160) {
  return C('#FFFFFF', -r * .55, r * 1.25, r * .16, 'stroke-width="6"') + C('#FFFFFF', -r * .85, r * 1.6, r * .09, 'stroke-width="5"') +
    C('#FFFFFF', 0, 0, r, 'stroke-width="8"') + inner;
}

module.exports = {
  W, H, T, G, clamp, lerp, easeOut, easeInOut, popScale, pop, wob, vib, txt,
  char, head, brain, hand, blinkAt,
  rect, bgCircle, sunburst, stripes, windowNight, frame, lamp, bedroom, living, lab,
  wallClock, digitalClock, battery, bolt, zz, drop, badge, bigText, cross, banner, bubble, question, sparkle, phone, arrow,
  bed, lyingInBed, sittingInBed, barChart, camera, captionGroups, captionSvg,
  street, trafficLight, gauge, gameScreen, mri, coin, cone, worksSign, hardHat, loadingBar, halo, equals, bikeHelmet, sunglasses,
  heart, photoCard, flash, chocolate, bills, finger, slotMachine, phoneFace, puppetCross, thoughtBubble, P, C,
};
