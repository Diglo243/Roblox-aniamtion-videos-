// 2D flat-vector cartoon characters in the style of the « naître riche » reference:
// big round head with ears, thick dark outline, dot eyes with highlights, pink blush,
// box torso, long rounded arms with round mitten hands, flat colours + one soft cel shadow.
// drawCharacter(app, opts) -> SVG <g> string, feet at (0,0), y up = negative.
//   app  : appearance { skin, age, gender, hair:{style,color}, top:{type,color,trim,detail},
//          bottom:{type,color}, shoes, accessory, crown, partyHat, bow, beard, hat, hatColor }
//   opts : { view:'front'|'back', expr, pose, t (seconds, for idle bob/blink/talk), talk, armL, armR, scale }

import { flagSVG } from './flags.js';
export const INK = '#2b2421';
export const SKINS = {
  porcelain: '#fde3d1', light: '#f7d2b6', peach: '#f2c09c', olive: '#d9a878', tan: '#c98d5e',
  caramel: '#b0703f', brown: '#8a5232', deep: '#5e3620', ebony: '#46281a',
};
const SW = 3.4; // outline width (at scale 1; a kid head is ~90 px wide)

// ---------------------------------------------------------------- colour helpers
function hex(c) { c = c.replace('#', ''); if (c.length === 3) c = c.split('').map(x => x + x).join(''); return [0, 2, 4].map(i => parseInt(c.slice(i, i + 2), 16)); }
function toHex(r) { return '#' + r.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join(''); }
export function shade(c, k) { return toHex(hex(c).map(v => v * k)); }
export function mix(a, b, t) { const A = hex(a), B = hex(b); return toHex(A.map((v, i) => v + (B[i] - v) * t)); }

// ---------------------------------------------------------------- proportions per age
const AGES = {
  baby:  { hrx: 47, hry: 43, tw: 54, th: 44, legH: 22, legW: 19, gap: 12, armW: 16, armL: 40, hand: 9.5, shoe: [14, 8] },
  kid:   { hrx: 46, hry: 42, tw: 62, th: 58, legH: 42, legW: 21, gap: 14, armW: 17, armL: 56, hand: 10, shoe: [15, 8.5] },
  teen:  { hrx: 44, hry: 41, tw: 70, th: 74, legH: 66, legW: 23, gap: 16, armW: 18, armL: 72, hand: 10.5, shoe: [16, 9] },
  adult: { hrx: 43, hry: 40, tw: 78, th: 90, legH: 92, legW: 25, gap: 18, armW: 19, armL: 86, hand: 11, shoe: [17, 9.5] },
  old:   { hrx: 43, hry: 40, tw: 76, th: 86, legH: 84, legW: 25, gap: 18, armW: 19, armL: 82, hand: 11, shoe: [17, 9.5] },
};
// « meme » style (2nd reference series): big round white heads, thin stick limbs, meme faces
let STYLE = 'classic';
export function setStyle(st) { STYLE = st; }
export function getStyle() { return STYLE; }
const AGES_MEME = {
  baby:  { hrx: 44, hry: 44, tw: 40, th: 40, legH: 22, legW: 8, gap: 9, armW: 7, armL: 38, hand: 6, shoe: [10, 6] },
  kid:   { hrx: 46, hry: 46, tw: 46, th: 56, legH: 58, legW: 8.5, gap: 11, armW: 7.5, armL: 62, hand: 6.5, shoe: [11, 6.5] },
  teen:  { hrx: 47, hry: 47, tw: 50, th: 70, legH: 86, legW: 9, gap: 12, armW: 8, armL: 78, hand: 7, shoe: [12, 7] },
  adult: { hrx: 48, hry: 48, tw: 54, th: 82, legH: 106, legW: 9.5, gap: 13, armW: 8.5, armL: 90, hand: 7.5, shoe: [13, 7.5] },
  old:   { hrx: 48, hry: 48, tw: 54, th: 80, legH: 98, legW: 9.5, gap: 13, armW: 8.5, armL: 86, hand: 7.5, shoe: [13, 7.5] },
};
export function proportions(app) {
  const p = { ...((STYLE === 'meme' ? AGES_MEME : AGES)[app.age] || (STYLE === 'meme' ? AGES_MEME : AGES).kid) };
  if (app.build === 'big') { p.tw *= 1.18; p.legW *= 1.1; p.gap *= 1.12; }
  if (app.build === 'slim') { p.tw *= 0.9; }
  if (app.tall) { p.legH *= app.tall; p.th *= Math.sqrt(app.tall); p.armL *= Math.sqrt(app.tall); }
  p.hip = -(p.legH + 4);
  p.top = p.hip - p.th;
  p.headY = p.top - p.hry * 0.78;
  p.height = -(p.headY - p.hry * 1.15);
  return p;
}

// ---------------------------------------------------------------- primitives
const f = (n) => (Math.round(n * 100) / 100).toString();
let UID = 0;
const uid = (s) => `${s}${++UID}`;
function rrect(x, y, w, h, r) { r = Math.min(r, w / 2, h / 2); return `M${f(x + r)},${f(y)}H${f(x + w - r)}A${f(r)},${f(r)} 0 0 1 ${f(x + w)},${f(y + r)}V${f(y + h - r)}A${f(r)},${f(r)} 0 0 1 ${f(x + w - r)},${f(y + h)}H${f(x + r)}A${f(r)},${f(r)} 0 0 1 ${f(x)},${f(y + h - r)}V${f(y + r)}A${f(r)},${f(r)} 0 0 1 ${f(x + r)},${f(y)}Z`; }
function trap(x, y, wt, wb, h, r) { // trapezoid centred on x (top width wt, bottom wb)
  const a = x - wt / 2, b = x + wt / 2, c = x + wb / 2, d = x - wb / 2;
  return `M${f(a + r)},${f(y)}H${f(b - r)}Q${f(b)},${f(y)} ${f(b + (c - b) * (r / h))},${f(y + r)}L${f(c - (c - b) * (r / h))},${f(y + h - r)}Q${f(c)},${f(y + h)} ${f(c - r)},${f(y + h)}H${f(d + r)}Q${f(d)},${f(y + h)} ${f(d + (a - d) * (r / h))},${f(y + h - r)}L${f(a - (a - d) * (r / h))},${f(y + r)}Q${f(a)},${f(y)} ${f(a + r)},${f(y)}Z`;
}
const P = (d, fill, o = {}) => `<path d="${d}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${f(o.sw ?? SW)}" stroke-linejoin="round" stroke-linecap="round"`}${o.op ? ` opacity="${o.op}"` : ''}${o.extra || ''}/>`;
const L = (d, color = INK, w = SW, extra = '') => `<path d="${d}" fill="none" stroke="${color}" stroke-width="${f(w)}" stroke-linecap="round" stroke-linejoin="round"${extra}/>`;
const C = (x, y, r, fill, o = {}) => `<circle cx="${f(x)}" cy="${f(y)}" r="${f(r)}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${f(o.sw ?? SW)}"`}${o.op ? ` opacity="${o.op}"` : ''}/>`;
const E = (x, y, rx, ry, fill, o = {}) => `<ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(rx)}" ry="${f(ry)}" fill="${fill}"${o.stroke === false ? '' : ` stroke="${o.stroke || INK}" stroke-width="${f(o.sw ?? SW)}"`}${o.op ? ` opacity="${o.op}"` : ''}${o.extra || ''}/>`;
// simpler, robust shading: draw shape, then the same shape clipped to a band on one side
function cel(d, fill, x0, x1, o = {}) {
  const id = uid('c');
  return `<clipPath id="${id}"><path d="${d}"/></clipPath>${P(d, fill, { stroke: false })}` +
    `<rect x="${f(x0)}" y="-3000" width="${f(x1 - x0)}" height="6000" fill="${shade(fill, o.k ?? 0.87)}" clip-path="url(#${id})"/>` +
    (o.hl ? `<rect x="${f(o.hl[0])}" y="-3000" width="${f(o.hl[1] - o.hl[0])}" height="6000" fill="#ffffff" opacity="0.13" clip-path="url(#${id})"/>` : '') +
    P(d, 'none', o);
}

// ---------------------------------------------------------------- head & face
function headPath(rx, ry) {
  // fuller cheeks, slightly flatter crown
  return `M0,${f(-ry)}C${f(rx * 0.6)},${f(-ry)} ${f(rx)},${f(-ry * 0.6)} ${f(rx)},${f(ry * 0.02)}` +
    `C${f(rx)},${f(ry * 0.62)} ${f(rx * 0.62)},${f(ry)} 0,${f(ry)}` +
    `C${f(-rx * 0.62)},${f(ry)} ${f(-rx)},${f(ry * 0.62)} ${f(-rx)},${f(ry * 0.02)}` +
    `C${f(-rx)},${f(-ry * 0.6)} ${f(-rx * 0.6)},${f(-ry)} 0,${f(-ry)}Z`;
}

const EXPR = {
  neutral: { eyes: 'dot', brow: 'soft', mouth: 'smile_small' },
  happy:   { eyes: 'dot', brow: 'soft', mouth: 'smile_open' },
  joy:     { eyes: 'arc', brow: 'up', mouth: 'grin' },
  laugh:   { eyes: 'arc', brow: 'up', mouth: 'laugh' },
  shocked: { eyes: 'wide', brow: 'raised', mouth: 'O' },
  scared:  { eyes: 'wide', brow: 'worried', mouth: 'wavy', sweat: true },
  sad:     { eyes: 'dot', brow: 'worried', mouth: 'frown' },
  cry:     { eyes: 'closed_sad', brow: 'worried', mouth: 'frown', tears: true },
  angry:   { eyes: 'dot', brow: 'angry', mouth: 'grit' },
  smug:    { eyes: 'half', brow: 'skeptic', mouth: 'smirk' },
  worried: { eyes: 'dot', brow: 'worried', mouth: 'flat', sweat: true },
  love:    { eyes: 'heart', brow: 'up', mouth: 'smile_open' },
  sleepy:  { eyes: 'closed', brow: 'soft', mouth: 'smile_small' },
  serious: { eyes: 'dot', brow: 'flat', mouth: 'flat' },
};
export const EXPRESSIONS = Object.keys(EXPR);

function face(p, app, ex, o) {
  const rx = p.hrx, ry = p.hry, out = [];
  const fem = app.gender === 'f';
  const ex2 = EXPR[ex] || EXPR.neutral;
  const blink = o.blink; // 0..1 (1 = closed)
  const ey = ry * 0.14, exs = rx * 0.36, ew = rx * 0.105, eh = ry * 0.15;
  const gaze = o.gaze || 0;
  // blush
  out.push(E(-rx * 0.6, ry * 0.42, rx * 0.17, ry * 0.1, '#ff7f8f', { stroke: false, op: 0.42, extra: ' filter="url(#blur3)"' }));
  out.push(E(rx * 0.6, ry * 0.42, rx * 0.17, ry * 0.1, '#ff7f8f', { stroke: false, op: 0.42, extra: ' filter="url(#blur3)"' }));
  // eyes
  const eyes = (blink > 0.6 && ['dot', 'wide', 'half'].includes(ex2.eyes)) ? 'closed' : ex2.eyes;
  for (const s of [-1, 1]) {
    const x = s * exs + gaze * rx * 0.06;
    if (app.accessory === 'sunglasses') continue;
    switch (eyes) {
      case 'dot': case 'wide': {
        const k = eyes === 'wide' ? 1.18 : 1;
        out.push(E(x, ey, ew * k, eh * k * (1 - (blink || 0) * 0.5), '#1d1715', { stroke: false }));
        out.push(C(x - ew * 0.32, ey - eh * 0.38, ew * 0.42 * k, '#fff', { stroke: false }));
        out.push(C(x + ew * 0.35, ey + eh * 0.3, ew * 0.18 * k, '#fff', { stroke: false }));
        if (eyes === 'wide') out.push(E(x, ey, ew * 1.75, eh * 1.55, 'none', { sw: 2.2 }));
        if (fem) out.push(L(`M${f(x + s * ew * 0.6)},${f(ey - eh * 0.75)}l${f(s * ew * 0.7)},${f(-eh * 0.35)}M${f(x + s * ew * 0.95)},${f(ey - eh * 0.35)}l${f(s * ew * 0.75)},${f(-eh * 0.1)}`, INK, 2.4));
        break;
      }
      case 'half':
        out.push(`<clipPath id="hc${s}${UID}"><rect x="${f(x - ew * 2)}" y="${f(ey - eh * 0.15)}" width="${f(ew * 4)}" height="${f(eh * 3)}"/></clipPath>`);
        out.push(`<g clip-path="url(#hc${s}${UID})">${E(x, ey, ew, eh, '#1d1715', { stroke: false })}${C(x - ew * 0.3, ey + eh * 0.15, ew * 0.3, '#fff', { stroke: false })}</g>`);
        out.push(L(`M${f(x - ew * 1.5)},${f(ey - eh * 0.15)}H${f(x + ew * 1.5)}`, INK, 3));
        break;
      case 'arc': out.push(L(`M${f(x - ew * 1.35)},${f(ey + eh * 0.35)}Q${f(x)},${f(ey - eh * 1.25)} ${f(x + ew * 1.35)},${f(ey + eh * 0.35)}`, '#1d1715', 3.6)); break;
      case 'closed': out.push(L(`M${f(x - ew * 1.3)},${f(ey)}Q${f(x)},${f(ey + eh * 0.9)} ${f(x + ew * 1.3)},${f(ey)}`, '#1d1715', 3.4)); break;
      case 'closed_sad': out.push(L(`M${f(x - ew * 1.35)},${f(ey + eh * 0.25)}Q${f(x)},${f(ey - eh * 0.9)} ${f(x + ew * 1.35)},${f(ey + eh * 0.25)}`, '#1d1715', 3.4)); break;
      case 'heart': out.push(P(`M${f(x)},${f(ey + eh * 1.0)}C${f(x - ew * 2.6)},${f(ey - eh * 0.3)} ${f(x - ew * 1.1)},${f(ey - eh * 1.6)} ${f(x)},${f(ey - eh * 0.45)}C${f(x + ew * 1.1)},${f(ey - eh * 1.6)} ${f(x + ew * 2.6)},${f(ey - eh * 0.3)} ${f(x)},${f(ey + eh * 1.0)}Z`, '#ff3b5c', { sw: 2 })); break;
    }
  }
  // brows
  const by = ey - eh * 1.75, bw = ew * 1.5;
  for (const s of [-1, 1]) {
    const x = s * exs;
    const col = shade(app.hair?.color && !['bald', 'hijab'].includes(app.hair.style) ? app.hair.color : '#5a3d2b', 0.6);
    let d;
    switch (ex2.brow) {
      case 'up': d = `M${f(x - bw)},${f(by + 1)}Q${f(x)},${f(by - 7)} ${f(x + bw)},${f(by + 1)}`; break;
      case 'raised': d = `M${f(x - bw)},${f(by - 4)}Q${f(x)},${f(by - 12)} ${f(x + bw)},${f(by - 4)}`; break;
      case 'worried': d = `M${f(x - s * bw)},${f(by + 3)}Q${f(x)},${f(by - 2)} ${f(x + s * bw)},${f(by - 6)}`; d = `M${f(x + s * bw)},${f(by + 4)}L${f(x - s * bw)},${f(by - 4)}`; d = `M${f(x - s * bw * 0.9)},${f(by - 5)}Q${f(x + s * bw * 0.2)},${f(by - 2)} ${f(x + s * bw)},${f(by + 4)}`; break;
      case 'angry': d = `M${f(x - s * bw)},${f(by - 5)}L${f(x + s * bw * 0.9)},${f(by + 5)}`; break;
      case 'skeptic': d = s < 0 ? `M${f(x - bw)},${f(by)}H${f(x + bw)}` : `M${f(x - bw)},${f(by - 2)}Q${f(x)},${f(by - 10)} ${f(x + bw)},${f(by - 3)}`; break;
      case 'flat': d = `M${f(x - bw)},${f(by)}H${f(x + bw)}`; break;
      default: d = `M${f(x - bw)},${f(by + 1)}Q${f(x)},${f(by - 4)} ${f(x + bw)},${f(by + 1)}`;
    }
    if (ex2.brow === 'worried') d = s < 0 ? `M${f(x - bw)},${f(by + 3)}Q${f(x)},${f(by - 1)} ${f(x + bw * 0.9)},${f(by - 6)}` : `M${f(x - bw * 0.9)},${f(by - 6)}Q${f(x)},${f(by - 1)} ${f(x + bw)},${f(by + 3)}`;
    out.push(L(d, col, 3.2));
  }
  // nose
  out.push(L(`M${f(-rx * 0.05)},${f(ry * 0.36)}Q${f(0)},${f(ry * 0.43)} ${f(rx * 0.06)},${f(ry * 0.36)}`, shade(app.skin, 0.55), 2.4));
  // mouth (talking overrides with an open shape that varies over time)
  const my = ry * 0.58, mw = rx * 0.2;
  let m = ex2.mouth;
  if (o.talk && !['O', 'laugh', 'grin'].includes(m)) m = o.talk > 0.5 ? 'talk_open' : 'talk_mid';
  const red = '#7c1f2a', tongue = '#ff8c9a';
  switch (m) {
    case 'smile_small': out.push(L(`M${f(-mw * 0.65)},${f(my - 2)}Q0,${f(my + 6)} ${f(mw * 0.65)},${f(my - 2)}`, '#5a1f1f', 3)); break;
    case 'smile_open': case 'talk_mid': case 'talk_open': case 'grin': case 'laugh': {
      const h = { smile_open: 13, talk_mid: 9, talk_open: 15, grin: 17, laugh: 21 }[m], w = { smile_open: 1, talk_mid: 0.8, talk_open: 0.85, grin: 1.15, laugh: 1.2 }[m] * mw;
      const id = uid('m');
      const d = m.startsWith('talk') ? `M${f(-w)},${f(my - 3)}Q0,${f(my - 5)} ${f(w)},${f(my - 3)}Q${f(w * 0.9)},${f(my + h)} 0,${f(my + h)}Q${f(-w * 0.9)},${f(my + h)} ${f(-w)},${f(my - 3)}Z`
        : `M${f(-w)},${f(my - 3)}Q0,${f(my + 1)} ${f(w)},${f(my - 3)}Q${f(w * 0.85)},${f(my + h)} 0,${f(my + h)}Q${f(-w * 0.85)},${f(my + h)} ${f(-w)},${f(my - 3)}Z`;
      out.push(`<clipPath id="${id}"><path d="${d}"/></clipPath>` + P(d, red, { stroke: false }) +
        `<g clip-path="url(#${id})">${E(0, my + h * 0.95, w * 0.7, h * 0.45, tongue, { stroke: false })}${m === 'grin' || m === 'laugh' ? `<rect x="${f(-w)}" y="${f(my - 4)}" width="${f(2 * w)}" height="${f(h * 0.22)}" fill="#fff"/>` : ''}</g>` + P(d, 'none', { sw: 2.6 }));
      break;
    }
    case 'O': out.push(E(0, my + 4, mw * 0.42, ry * 0.13, red, { sw: 2.6 })); out.push(E(0, my + 9, mw * 0.25, ry * 0.05, tongue, { stroke: false })); break;
    case 'frown': out.push(L(`M${f(-mw * 0.6)},${f(my + 5)}Q0,${f(my - 4)} ${f(mw * 0.6)},${f(my + 5)}`, '#5a1f1f', 3)); break;
    case 'flat': out.push(L(`M${f(-mw * 0.5)},${f(my + 1)}H${f(mw * 0.5)}`, '#5a1f1f', 3)); break;
    case 'wavy': out.push(L(`M${f(-mw * 0.7)},${f(my + 2)}q${f(mw * 0.23)},-5 ${f(mw * 0.46)},0t${f(mw * 0.47)},0t${f(mw * 0.47)},0`, '#5a1f1f', 2.8)); break;
    case 'smirk': out.push(L(`M${f(-mw * 0.55)},${f(my + 1)}Q${f(mw * 0.2)},${f(my + 6)} ${f(mw * 0.75)},${f(my - 5)}`, '#5a1f1f', 3)); break;
    case 'grit': { const d = rrect(-mw * 0.75, my - 3, mw * 1.5, 11, 4); out.push(P(d, '#fff', { sw: 2.6 })); out.push(L(`M${f(-mw * 0.75)},${f(my + 2.5)}H${f(mw * 0.75)}M${f(-mw * 0.25)},${f(my - 3)}V${f(my + 8)}M${f(mw * 0.25)},${f(my - 3)}V${f(my + 8)}`, INK, 1.6)); break; }
  }
  // tears / sweat
  if (ex2.tears || o.tears) {
    for (const s of [-1, 1]) {
      const x = s * exs; const len = ry * 0.85 * Math.min(1, 0.6 + (o.t || 0) % 1);
      out.push(P(`M${f(x - 4.5)},${f(ey + 4)}V${f(ey + len)}Q${f(x)},${f(ey + len + 7)} ${f(x + 4.5)},${f(ey + len)}V${f(ey + 4)}Z`, '#6ec6ff', { sw: 2.2 }));
      out.push(L(`M${f(x - 1)},${f(ey + 9)}V${f(ey + len - 4)}`, '#d6f0ff', 1.6));
    }
  }
  if (ex2.sweat) out.push(P(`M${f(rx * 0.72)},${f(-ry * 0.42)}q-8,13 0,17q8,-4 0,-17Z`, '#8fd8ff', { sw: 2 }));
  return out.join('');
}


// ---------------------------------------------------------------- meme face (2nd reference style)
function memeFace(p, app, ex, o) {
  const r = p.hrx, out = [];
  const blink = o.blink || 0, gaze = (o.gaze || 0) * r * 0.08;
  const ey = -r * 0.02, exs = r * 0.33, my = r * 0.38;
  const K = '#1d1715', RED = '#c8243a', TONGUE = '#ff8c9a';
  const blush = (op = 0.55) => { for (const sd of [-1, 1]) out.push(E(sd * r * 0.58, r * 0.3, r * 0.15, r * 0.085, '#ff9fb0', { stroke: false, op })); };
  const dot = (k = 1) => { for (const sd of [-1, 1]) { const x = sd * exs + gaze; if (blink > 0.6) out.push(L(`M${f(x - r * 0.08)},${f(ey)}H${f(x + r * 0.08)}`, K, 3)); else out.push(E(x, ey, r * 0.055 * k, r * 0.075 * k, K, { stroke: false })); } };
  const brows = (kind) => { for (const sd of [-1, 1]) { const x = sd * exs, by = ey - r * 0.22; let d;
    if (kind === 'angry') d = `M${f(x - sd * r * 0.14)},${f(by - r * 0.05)}L${f(x + sd * r * 0.12)},${f(by + r * 0.06)}`;
    else if (kind === 'worried') d = `M${f(x - sd * r * 0.13)},${f(by + r * 0.05)}L${f(x + sd * r * 0.12)},${f(by - r * 0.04)}`;
    else if (kind === 'up') d = `M${f(x - r * 0.12)},${f(by - r * 0.02)}Q${f(x)},${f(by - r * 0.1)} ${f(x + r * 0.12)},${f(by - r * 0.02)}`;
    else d = `M${f(x - r * 0.12)},${f(by)}H${f(x + r * 0.12)}`;
    out.push(L(d, K, 3.2)); } };
  const bigMouth = (w, h, teeth = true) => { const d = `M${f(-w)},${f(my - h * 0.15)}Q0,${f(my - h * 0.05)} ${f(w)},${f(my - h * 0.15)}Q${f(w * 0.95)},${f(my + h)} 0,${f(my + h)}Q${f(-w * 0.95)},${f(my + h)} ${f(-w)},${f(my - h * 0.15)}Z`, id = uid('mm');
    out.push(`<clipPath id="${id}"><path d="${d}"/></clipPath>` + P(d, RED, { stroke: false }) + `<g clip-path="url(#${id})">${E(0, my + h * 0.95, w * 0.62, h * 0.42, TONGUE, { stroke: false })}${teeth ? `<rect x="${f(-w)}" y="${f(my - h * 0.2)}" width="${f(2 * w)}" height="${f(h * 0.2)}" fill="#fff"/>` : ''}</g>` + P(d, 'none', { sw: 3 })); };
  const talk = o.talk || 0;
  switch (ex) {
    case 'laugh': case 'joy': {
      for (const sd of [-1, 1]) { const x = sd * exs; out.push(L(`M${f(x - sd * r * 0.1)},${f(ey - r * 0.08)}L${f(x + sd * r * 0.08)},${f(ey)}L${f(x - sd * r * 0.1)},${f(ey + r * 0.08)}`, K, 3.6)); }
      blush(0.7); bigMouth(r * 0.42, r * 0.46);
      if (ex === 'laugh') for (const sd of [-1, 1]) out.push(P(`M${f(sd * r * 0.5)},${f(ey - r * 0.04)}q${f(sd * r * 0.1)},${f(r * 0.12)} 0,${f(r * 0.18)}q${f(-sd * r * 0.1)},${f(-r * 0.06)} 0,${f(-r * 0.18)}Z`, '#6ec6ff', { sw: 2 }));
      break; }
    case 'happy': dot(1.05); blush(); if (talk > 0.3) bigMouth(r * 0.26, r * 0.26 * (0.6 + talk * 0.4), false); else bigMouth(r * 0.3, r * 0.26); break;
    case 'shocked': case 'scared':
      for (const sd of [-1, 1]) { const x = sd * exs; out.push(C(x, ey, r * 0.15, '#fff', { sw: 3 })); out.push(C(x + gaze * 0.4, ey, r * 0.045, K, { stroke: false })); }
      if (ex === 'scared') { out.push(L(`M${f(-r * 0.18)},${f(my + r * 0.06)}q${f(r * 0.06)},${f(-r * 0.06)} ${f(r * 0.12)},0t${f(r * 0.12)},0t${f(r * 0.12)},0`, K, 3)); out.push(P(`M${f(r * 0.72)},${f(-r * 0.4)}q-8,13 0,17q8,-4 0,-17Z`, '#8fd8ff', { sw: 2 })); }
      else out.push(E(0, my + r * 0.08, r * 0.1, r * 0.14, RED, { sw: 3 }));
      break;
    case 'sad': dot(); brows('worried'); out.push(L(`M${f(-r * 0.14)},${f(my + r * 0.08)}Q0,${f(my - r * 0.04)} ${f(r * 0.14)},${f(my + r * 0.08)}`, K, 3)); break;
    case 'cry':
      for (const sd of [-1, 1]) { const x = sd * exs; out.push(L(`M${f(x - r * 0.11)},${f(ey + r * 0.03)}Q${f(x)},${f(ey - r * 0.08)} ${f(x + r * 0.11)},${f(ey + r * 0.03)}`, K, 3.4));
        const len = r * (0.55 + 0.15 * Math.sin((o.t || 0) * 6)); out.push(P(`M${f(x - r * 0.05)},${f(ey + r * 0.05)}V${f(ey + len)}Q${f(x)},${f(ey + len + r * 0.08)} ${f(x + r * 0.05)},${f(ey + len)}V${f(ey + r * 0.05)}Z`, '#6ec6ff', { sw: 2 })); }
      brows('worried'); bigMouth(r * 0.24, r * 0.3, false); break;
    case 'angry': dot(); brows('angry'); { const d = rrect(-r * 0.2, my - r * 0.02, r * 0.4, r * 0.15, 4); out.push(P(d, '#fff', { sw: 3 })); out.push(L(`M${f(-r * 0.2)},${f(my + r * 0.055)}H${f(r * 0.2)}`, K, 1.8)); } break;
    case 'smug':
      for (const sd of [-1, 1]) { const x = sd * exs; out.push(E(x, ey + r * 0.02, r * 0.06, r * 0.05, K, { stroke: false })); out.push(L(`M${f(x - r * 0.13)},${f(ey - r * 0.01)}H${f(x + r * 0.13)}`, K, 3.4)); }
      out.push(L(`M${f(-r * 0.14)},${f(my + r * 0.04)}Q${f(r * 0.05)},${f(my + r * 0.09)} ${f(r * 0.18)},${f(my - r * 0.04)}`, K, 3)); break;
    case 'worried': dot(); brows('worried'); out.push(L(`M${f(-r * 0.12)},${f(my + r * 0.04)}q${f(r * 0.06)},${f(-r * 0.05)} ${f(r * 0.12)},0t${f(r * 0.12)},0`, K, 3)); out.push(P(`M${f(r * 0.7)},${f(-r * 0.4)}q-8,13 0,17q8,-4 0,-17Z`, '#8fd8ff', { sw: 2 })); break;
    case 'love':
      for (const sd of [-1, 1]) { const x = sd * exs, w = r * 0.1, h = r * 0.1; out.push(P(`M${f(x)},${f(ey + h)}C${f(x - w * 2.4)},${f(ey - h * 0.3)} ${f(x - w)},${f(ey - h * 1.6)} ${f(x)},${f(ey - h * 0.45)}C${f(x + w)},${f(ey - h * 1.6)} ${f(x + w * 2.4)},${f(ey - h * 0.3)} ${f(x)},${f(ey + h)}Z`, '#ff3b5c', { sw: 2 })); }
      blush(0.7); bigMouth(r * 0.26, r * 0.22, false); break;
    case 'sleepy': for (const sd of [-1, 1]) { const x = sd * exs; out.push(L(`M${f(x - r * 0.1)},${f(ey)}Q${f(x)},${f(ey + r * 0.08)} ${f(x + r * 0.1)},${f(ey)}`, K, 3.2)); } blush(0.4); out.push(L(`M${f(-r * 0.08)},${f(my + r * 0.02)}Q0,${f(my + r * 0.08)} ${f(r * 0.08)},${f(my + r * 0.02)}`, K, 3)); break;
    case 'serious': dot(); brows('flat'); out.push(L(`M${f(-r * 0.12)},${f(my + r * 0.04)}H${f(r * 0.12)}`, K, 3)); break;
    default: dot(); blush(0.4);
      if (talk > 0.3) bigMouth(r * 0.18, r * 0.2 * talk, false); else out.push(L(`M${f(-r * 0.12)},${f(my + r * 0.02)}Q0,${f(my + r * 0.1)} ${f(r * 0.12)},${f(my + r * 0.02)}`, K, 3));
  }
  if (talk > 0.3 && ['serious', 'angry', 'smug', 'worried', 'sad', 'shocked'].includes(ex)) { /* keep expression mouth */ }
  return out.join('');
}

// ---------------------------------------------------------------- hair
// Each style returns { back: svg behind the head, front: svg over the head }
function hair(p, app) {
  const rx = p.hrx, ry = p.hry, h = app.hair || { style: 'short', color: '#5a3d2b' };
  const c = h.color, dk = shade(c, 0.78), hl = mix(c, '#ffffff', 0.25);
  const R = rx * 1.06, T = -ry * 1.1;
  // generic cap down to a fringe line; fringe described as list of [x,y] points from right to left
  const cap = (fr, sideY = ry * 0.05, top = T, wide = R) => {
    let d = `M${f(-wide)},${f(sideY)}C${f(-wide)},${f(top * 0.6)} ${f(-wide * 0.58)},${f(top)} 0,${f(top)}C${f(wide * 0.58)},${f(top)} ${f(wide)},${f(top * 0.6)} ${f(wide)},${f(sideY)}`;
    for (const pt of fr) d += pt.length === 4 ? `Q${f(pt[0])},${f(pt[1])} ${f(pt[2])},${f(pt[3])}` : `L${f(pt[0])},${f(pt[1])}`;
    return d + 'Z';
  };
  const strands = (lines) => lines.map(d => L(d, dk, 2)).join('');
  let back = '', front = '';
  switch (h.style) {
    case 'bald': front = L(`M${f(-rx * 0.5)},${f(-ry * 0.8)}Q0,${f(-ry * 0.95)} ${f(rx * 0.5)},${f(-ry * 0.8)}`, shade(app.skin, 0.8), 2, ' opacity="0.6"'); break;
    case 'side_part': { // swept fringe (like the reference rich kid) — clean flat locks
      const d = cap([[rx * 1.0, ry * 0.18], [rx * 0.9, -ry * 0.3, rx * 0.62, -ry * 0.5], [rx * 0.3, -ry * 0.28, -rx * 0.12, -ry * 0.36], [-rx * 0.5, -ry * 0.38, -rx * 0.88, -ry * 0.08], [-rx * 1.0, ry * 0.18]]);
      front = cel(d, c, rx * 0.35, rx * 2, { k: 0.88 }) + strands([`M${f(-rx * 0.1)},${f(-ry * 1.02)}Q${f(rx * 0.1)},${f(-ry * 0.6)} ${f(-rx * 0.05)},${f(-ry * 0.38)}`, `M${f(rx * 0.32)},${f(-ry * 0.98)}Q${f(rx * 0.55)},${f(-ry * 0.7)} ${f(rx * 0.6)},${f(-ry * 0.52)}`, `M${f(-rx * 0.45)},${f(-ry * 0.9)}Q${f(-rx * 0.5)},${f(-ry * 0.55)} ${f(-rx * 0.7)},${f(-ry * 0.25)}`]) +
        P(`M${f(rx * 0.05)},${f(T + 2)}q4,-12 12,-14q-3,9 -2,16Z`, c, { sw: 2.6 });
      break;
    }
    case 'short': {
      const d = cap([[rx * 1.0, ry * 0.1], [rx * 0.95, -ry * 0.35, rx * 0.5, -ry * 0.45], [0, -ry * 0.5, -rx * 0.5, -ry * 0.45], [-rx * 0.95, -ry * 0.35, -rx * 1.0, ry * 0.1]], ry * 0.1, T * 0.98);
      front = cel(d, c, rx * 0.4, rx * 2) + strands([`M${f(-rx * 0.2)},${f(-ry * 0.95)}l${f(rx * 0.1)},${f(ry * 0.3)}`, `M${f(rx * 0.25)},${f(-ry * 0.95)}l${f(-rx * 0.05)},${f(ry * 0.32)}`]);
      break;
    }
    case 'buzz': { // very short fade: thin cap following the skull
      const d = cap([[rx * 1.0, -ry * 0.05], [rx * 0.9, -ry * 0.5, rx * 0.4, -ry * 0.62], [0, -ry * 0.66, -rx * 0.4, -ry * 0.62], [-rx * 0.9, -ry * 0.5, -rx * 1.0, -ry * 0.05]], -ry * 0.05, -ry * 1.05, rx * 1.02);
      front = cel(d, c, rx * 0.4, rx * 2);
      break;
    }
    case 'spiky': {
      let d = `M${f(-R)},${f(ry * 0.05)}`;
      const spikes = [[-R, -ry * 0.55], [-rx * 0.95, -ry * 1.25], [-rx * 0.55, -ry * 1.05], [-rx * 0.35, -ry * 1.55], [-rx * 0.05, -ry * 1.12], [rx * 0.25, -ry * 1.6], [rx * 0.45, -ry * 1.1], [rx * 0.85, -ry * 1.35], [rx * 0.8, -ry * 0.85], [R * 1.05, -ry * 0.8], [R, ry * 0.05]];
      for (const s of spikes) d += `L${f(s[0])},${f(s[1])}`;
      d += `L${f(rx * 0.9)},${f(-ry * 0.25)}L${f(rx * 0.55)},${f(-ry * 0.5)}L${f(rx * 0.3)},${f(-ry * 0.3)}L${f(0)},${f(-ry * 0.52)}L${f(-rx * 0.35)},${f(-ry * 0.3)}L${f(-rx * 0.6)},${f(-ry * 0.5)}L${f(-rx * 0.9)},${f(-ry * 0.25)}Z`;
      front = cel(d, c, rx * 0.35, rx * 2, { k: 0.86 });
      break;
    }
    case 'curly': case 'afro': {
      const big = h.style === 'afro' ? 1.32 : 1.12;
      let d = '';
      const n = 11; const pts = [];
      for (let i = 0; i <= n; i++) { const a = Math.PI * (1.05 + i * 0.9 / n); pts.push([Math.cos(a) * R * big, Math.sin(a) * ry * 1.12 * big + ry * 0.05]); }
      d = `M${f(-R * 0.98)},${f(ry * 0.12)}`;
      for (let i = 0; i < pts.length; i++) { const [x, y] = pts[i]; const [x2, y2] = pts[Math.min(pts.length - 1, i + 1)]; if (i === pts.length - 1) break; const mx = (x + x2) / 2, my = (y + y2) / 2; const nx = mx * 1.16, ny = my * 1.12 - 2; d += `L${f(x)},${f(y)}Q${f(nx)},${f(ny)} ${f(x2)},${f(y2)}`; }
      d += `L${f(R * 0.98)},${f(ry * 0.12)}`;
      // curly fringe
      const fr = 6; for (let i = 0; i <= fr; i++) { const x = R * 0.98 - i * (2 * R * 0.98) / fr; const y = -ry * (i % 2 ? 0.42 : 0.3) - (i > 0 && i < fr ? ry * 0.08 : -ry * 0.3); d += `Q${f(x + R * 0.16)},${f(y - ry * 0.2)} ${f(x)},${f(y)}`; }
      d += 'Z';
      front = cel(d, c, rx * 0.35, rx * 3, { k: 0.84 }) + [[-0.5, -0.75], [0.1, -0.95], [0.55, -0.7], [-0.15, -0.6]].map(([x, y]) => L(`M${f(x * rx)},${f(y * ry * big)}q5,-5 10,0`, hl, 2)).join('');
      break;
    }
    case 'bun': case 'bun_low': {
      const d = cap([[rx * 1.02, ry * 0.12], [rx * 0.9, -ry * 0.45, rx * 0.35, -ry * 0.62], [rx * 0.08, -ry * 0.72, 0, -ry * 0.86], [-rx * 0.08, -ry * 0.72, -rx * 0.35, -ry * 0.62], [-rx * 0.9, -ry * 0.45, -rx * 1.02, ry * 0.12]], ry * 0.12, T * 0.97);
      const by = h.style === 'bun' ? T - ry * 0.32 : -ry * 0.2;
      if (h.style === 'bun') front = C(0, by, ry * 0.36, c) + L(`M${f(-ry * 0.2)},${f(by - 4)}Q0,${f(by - 12)} ${f(ry * 0.2)},${f(by - 2)}`, dk, 2);
      else back = C(rx * 0.9, by, ry * 0.36, c);
      front += cel(d, c, rx * 0.4, rx * 2) + strands([`M0,${f(T + 2)}Q${f(-rx * 0.2)},${f(-ry * 0.8)} ${f(-rx * 0.5)},${f(-ry * 0.5)}`, `M0,${f(T + 2)}Q${f(rx * 0.2)},${f(-ry * 0.8)} ${f(rx * 0.5)},${f(-ry * 0.5)}`]);
      if (h.tie) front += rrect && P(rrect(-ry * 0.3, T - ry * 0.06, ry * 0.6, ry * 0.14, 4), h.tie, { sw: 2.2 });
      break;
    }
    case 'ponytail': {
      back = P(`M${f(rx * 0.55)},${f(-ry * 0.6)}Q${f(rx * 1.75)},${f(-ry * 0.3)} ${f(rx * 1.35)},${f(ry * 0.9)}Q${f(rx * 1.15)},${f(ry * 0.3)} ${f(rx * 0.7)},${f(-ry * 0.05)}Z`, c);
      const d = cap([[rx * 1.02, ry * 0.2], [rx * 0.85, -ry * 0.45, rx * 0.25, -ry * 0.5], [-rx * 0.3, -ry * 0.32, -rx * 0.75, -ry * 0.35], [-rx * 1.0, -ry * 0.1, -rx * 1.02, ry * 0.2]]);
      front = cel(d, c, rx * 0.4, rx * 2) + P(rrect(rx * 0.55, -ry * 0.82, 13, 16, 5), h.tie || '#ff5d8f', { sw: 2.2 }) + strands([`M${f(-rx * 0.3)},${f(-ry * 1.0)}Q${f(-rx * 0.1)},${f(-ry * 0.6)} ${f(-rx * 0.4)},${f(-ry * 0.38)}`]);
      break;
    }
    case 'long': case 'bob': {
      const len = h.style === 'long' ? ry * 1.6 : ry * 0.75;
      back = cel(`M${f(-R * 1.02)},${f(-ry * 0.2)}Q${f(-R * 1.12)},${f(len * 0.6)} ${f(-R * 0.95)},${f(len)}H${f(R * 0.95)}Q${f(R * 1.12)},${f(len * 0.6)} ${f(R * 1.02)},${f(-ry * 0.2)}Z`, c, rx * 0.3, rx * 3, { k: 0.85 });
      const d = cap([[R * 1.0, len * 0.55], [rx * 0.92, ry * 0.1], [rx * 0.8, -ry * 0.4, rx * 0.15, -ry * 0.45], [-rx * 0.45, -ry * 0.48, -rx * 0.85, -ry * 0.1], [-rx * 0.95, ry * 0.2], [-R, len * 0.55]], len * 0.55);
      front = cel(d, c, rx * 0.4, rx * 2) + strands([`M${f(rx * 0.1)},${f(T + 3)}Q${f(rx * 0.05)},${f(-ry * 0.7)} ${f(rx * 0.15)},${f(-ry * 0.47)}`, `M${f(-rx * 0.85)},${f(ry * 0.1)}Q${f(-rx * 0.95)},${f(len * 0.3)} ${f(-rx * 0.92)},${f(len * 0.5)}`, `M${f(rx * 0.85)},${f(ry * 0.1)}Q${f(rx * 0.95)},${f(len * 0.3)} ${f(rx * 0.92)},${f(len * 0.5)}`]);
      break;
    }
    case 'braids': { // box braids pulled back + two front braids
      back = [-1, 1].map(s => P(`M${f(s * rx * 0.75)},${f(-ry * 0.1)}L${f(s * rx * 1.08)},${f(ry * 1.6)}L${f(s * rx * 0.86)},${f(ry * 1.65)}L${f(s * rx * 0.55)},${f(ry * 0.05)}Z`, c)).join('');
      const d = cap([[rx * 1.02, ry * 0.15], [rx * 0.7, -ry * 0.6, 0, -ry * 0.62], [-rx * 0.7, -ry * 0.6, -rx * 1.02, ry * 0.15]], ry * 0.15);
      front = cel(d, c, rx * 0.4, rx * 2) + strands([-0.6, -0.3, 0, 0.3, 0.6].map(x => `M${f(x * rx)},${f(-ry * 1.05)}Q${f(x * rx * 1.15)},${f(-ry * 0.8)} ${f(x * rx * 1.2)},${f(-ry * 0.6)}`));
      for (const s of [-1, 1]) for (let i = 0; i < 4; i++) front += E(s * rx * 1.02, ry * (0.25 + i * 0.3), 6, 9, c, { sw: 2 });
      if (h.beads) for (const s of [-1, 1]) front += C(s * rx * 1.02, ry * 1.42, 5, h.beads, { sw: 2 });
      break;
    }
    case 'puffs': { // two afro puffs
      back = C(-rx * 0.85, -ry * 0.95, ry * 0.42, c) + C(rx * 0.85, -ry * 0.95, ry * 0.42, c);
      const d = cap([[rx * 1.0, ry * 0.05], [rx * 0.7, -ry * 0.62, 0, -ry * 0.66], [-rx * 0.7, -ry * 0.62, -rx * 1.0, ry * 0.05]], ry * 0.05, T * 0.96, rx * 1.03);
      front = cel(d, c, rx * 0.4, rx * 2) + strands([`M0,${f(T * 0.94)}V${f(-ry * 0.66)}`]);
      break;
    }
    case 'locs': { // short twists falling on forehead
      let d = cap([[rx * 1.02, ry * 0.25]], ry * 0.25, T * 1.02);
      d = d.replace('Z', '');
      for (let i = 0; i <= 7; i++) { const x = rx * 1.02 - i * rx * 2.04 / 7; d += `L${f(x)},${f(-ry * (0.25 + (i % 2) * 0.1))}`; }
      d += `L${f(-rx * 1.02)},${f(ry * 0.25)}Z`;
      front = cel(d, c, rx * 0.4, rx * 2) + strands([-0.7, -0.35, 0, 0.35, 0.7].map(x => `M${f(x * rx)},${f(-ry * 1.0)}V${f(-ry * 0.3)}`));
      break;
    }
    case 'hijab': {
      const col = h.color;
      back = P(`M${f(-R * 1.08)},${f(-ry * 0.3)}Q${f(-R * 1.25)},${f(ry * 1.2)} ${f(-rx * 0.7)},${f(ry * 1.55)}H${f(rx * 0.7)}Q${f(R * 1.25)},${f(ry * 1.2)} ${f(R * 1.08)},${f(-ry * 0.3)}Z`, col);
      front = cel(`M${f(-R * 1.1)},${f(ry * 0.6)}C${f(-R * 1.18)},${f(-ry * 0.9)} ${f(-rx * 0.6)},${f(-ry * 1.25)} 0,${f(-ry * 1.25)}C${f(rx * 0.6)},${f(-ry * 1.25)} ${f(R * 1.18)},${f(-ry * 0.9)} ${f(R * 1.1)},${f(ry * 0.6)}L${f(rx * 0.86)},${f(ry * 0.5)}C${f(rx * 0.92)},${f(-ry * 0.55)} ${f(rx * 0.5)},${f(-ry * 0.8)} 0,${f(-ry * 0.8)}C${f(-rx * 0.5)},${f(-ry * 0.8)} ${f(-rx * 0.92)},${f(-ry * 0.55)} ${f(-rx * 0.86)},${f(ry * 0.5)}Z`, col, rx * 0.4, rx * 2);
      break;
    }
    default: front = '';
  }
  return { back, front };
}

// hair seen from behind: the whole head is covered
function hairBack(p, app) {
  const rx = p.hrx, ry = p.hry, h = app.hair || {}, c = h.color || '#5a3d2b';
  if (h.style === 'bald') return '';
  const big = h.style === 'afro' ? 1.25 : (h.style === 'curly' ? 1.1 : 1.04);
  const bottom = { buzz: ry * 0.35, short: ry * 0.55, side_part: ry * 0.55, spiky: ry * 0.5, long: ry * 1.6, bob: ry * 0.8, ponytail: ry * 0.5, hijab: ry * 1.5 }[h.style] ?? ry * 0.55;
  const d = `M${f(-rx * big)},${f(bottom)}C${f(-rx * big * 1.04)},${f(-ry * 0.7 * big)} ${f(-rx * 0.6)},${f(-ry * 1.12 * big)} 0,${f(-ry * 1.12 * big)}C${f(rx * 0.6)},${f(-ry * 1.12 * big)} ${f(rx * big * 1.04)},${f(-ry * 0.7 * big)} ${f(rx * big)},${f(bottom)}Q0,${f(bottom + ry * 0.12)} ${f(-rx * big)},${f(bottom)}Z`;
  let s = cel(d, c, rx * 0.3, rx * 3, { k: 0.85 }) + L(`M${f(-rx * 0.2)},${f(-ry * 0.9)}Q0,${f(-ry * 0.2)} ${f(rx * 0.1)},${f(bottom * 0.8)}`, shade(c, 0.75), 2);
  if (h.style === 'bun') s += C(0, -ry * 1.35, ry * 0.36, c);
  if (h.style === 'puffs') s += C(-rx * 0.85, -ry * 0.95, ry * 0.42, c) + C(rx * 0.85, -ry * 0.95, ry * 0.42, c);
  if (h.style === 'ponytail') s += P(`M${f(-rx * 0.2)},${f(-ry * 0.1)}Q0,${f(ry * 1.4)} ${f(rx * 0.15)},${f(ry * 1.3)}Q${f(rx * 0.25)},${f(ry * 0.4)} ${f(rx * 0.2)},${f(-ry * 0.1)}Z`, c);
  return s;
}

// ---------------------------------------------------------------- accessories on the head
function headwear(p, app, opts2 = {}) {
  if (opts2.beard) { app = { ...app, accessory: 'none', crown: false, partyHat: false, bow: false, hat: null }; }
  else if (app.beard) app = { ...app, beard: false, _b: 1 };
  const rx = p.hrx, ry = p.hry; let s = '';
  if (app.accessory === 'sunglasses') {
    const ey = ry * 0.12;
    for (const sg of [-1, 1]) { s += P(rrect(sg * rx * 0.36 - rx * 0.27, ey - ry * 0.17, rx * 0.54, ry * 0.32, 9), '#16181d', { sw: 2.6 }); s += L(`M${f(sg * rx * 0.36 - rx * 0.16)},${f(ey - ry * 0.08)}l${f(rx * 0.12)},0`, '#ffffff', 2.2, ' opacity="0.55"'); }
    s += L(`M${f(-rx * 0.1)},${f(ey - ry * 0.08)}Q0,${f(ey - ry * 0.14)} ${f(rx * 0.1)},${f(ey - ry * 0.08)}`, INK, 3);
  }
  if (app.accessory === 'glasses') {
    const ey = ry * 0.14;
    for (const sg of [-1, 1]) s += C(sg * rx * 0.36, ey, rx * 0.21, '#ffffff', { sw: 2.6, op: 1 }).replace('fill="#ffffff"', 'fill="#ffffff" fill-opacity="0.18"');
    s += L(`M${f(-rx * 0.15)},${f(ey)}Q0,${f(ey - 5)} ${f(rx * 0.15)},${f(ey)}`, INK, 2.6);
  }
  if (app.crown) {
    const y = -ry * 1.08, w = rx * 0.62, hgt = ry * 0.36;
    const d = `M${f(-w)},${f(y)}L${f(-w * 1.05)},${f(y - hgt)}L${f(-w * 0.52)},${f(y - hgt * 0.45)}L0,${f(y - hgt * 1.15)}L${f(w * 0.52)},${f(y - hgt * 0.45)}L${f(w * 1.05)},${f(y - hgt)}L${f(w)},${f(y)}Z`;
    s += cel(d, '#ffcf33', w * 0.25, w * 2, { k: 0.85 });
    for (const [x, col] of [[-w * 0.55, '#e53950'], [0, '#3d8bff'], [w * 0.55, '#2fbf71']]) s += C(x, y - hgt * 0.22, 3.6, col, { sw: 1.6 });
    for (const x of [-w * 1.05, 0, w * 1.05]) s += C(x, y - hgt * (x === 0 ? 1.15 : 1) - 2, 3.2, '#ffcf33', { sw: 1.6 });
  }
  if (app.partyHat) {
    const col = app.partyHat === true ? '#ff5d8f' : app.partyHat;
    const d = `M${f(-rx * 0.38)},${f(-ry * 0.92)}L${f(rx * 0.05)},${f(-ry * 2.0)}L${f(rx * 0.42)},${f(-ry * 0.88)}Z`;
    s += cel(d, col, rx * 0.1, rx * 2) + L(`M${f(-rx * 0.25)},${f(-ry * 1.25)}L${f(rx * 0.32)},${f(-ry * 1.22)}M${f(-rx * 0.12)},${f(-ry * 1.6)}L${f(rx * 0.2)},${f(-ry * 1.58)}`, '#ffd23f', 4) + C(rx * 0.05, -ry * 2.02, 5, '#ffd23f', { sw: 2 });
  }
  if (app.bow) s += P(`M0,${f(-ry * 1.0)}l-14,-9v18Z`, app.bow, { sw: 2.2 }) + P(`M0,${f(-ry * 1.0)}l14,-9v18Z`, app.bow, { sw: 2.2 }) + C(0, -ry * 1.0, 4, app.bow, { sw: 2 });
  if (app.hat === 'cap') {
    const col = app.hatColor || '#3a6df0';
    const d = `M${f(-rx * 1.02)},${f(-ry * 0.32)}C${f(-rx * 1.02)},${f(-ry * 1.2)} ${f(rx * 1.02)},${f(-ry * 1.2)} ${f(rx * 1.02)},${f(-ry * 0.32)}Z`;
    s += cel(d, col, rx * 0.35, rx * 2) + P(`M${f(-rx * 1.0)},${f(-ry * 0.34)}Q0,${f(-ry * 0.5)} ${f(rx * 1.0)},${f(-ry * 0.34)}Q${f(rx * 1.05)},${f(-ry * 0.12)} ${f(rx * 0.7)},${f(-ry * 0.14)}Q0,${f(-ry * 0.3)} ${f(-rx * 0.7)},${f(-ry * 0.14)}Q${f(-rx * 1.05)},${f(-ry * 0.12)} ${f(-rx * 1.0)},${f(-ry * 0.34)}Z`, shade(col, 0.8), { sw: 2.8 }) + C(0, -ry * 1.0, 4, shade(col, 0.8), { sw: 2 });
  }
  if (app.hat === 'beanie') {
    const col = app.hatColor || '#4a4f5a';
    const d = `M${f(-rx * 1.05)},${f(-ry * 0.28)}C${f(-rx * 1.1)},${f(-ry * 1.4)} ${f(rx * 1.1)},${f(-ry * 1.4)} ${f(rx * 1.05)},${f(-ry * 0.28)}Z`;
    s += cel(d, col, rx * 0.35, rx * 2) + P(rrect(-rx * 1.1, -ry * 0.45, rx * 2.2, ry * 0.25, 8), shade(col, 0.88), { sw: 2.8 });
  }
  if (app.beard && opts2.beard) {
    const c = app.hair?.color || '#3e2a1e';
    s += cel(`M${f(-rx * 0.95)},${f(ry * 0.1)}Q${f(-rx * 0.9)},${f(ry * 1.05)} 0,${f(ry * 1.08)}Q${f(rx * 0.9)},${f(ry * 1.05)} ${f(rx * 0.95)},${f(ry * 0.1)}L${f(rx * 0.75)},${f(ry * 0.35)}Q${f(rx * 0.4)},${f(ry * 0.45)} ${f(rx * 0.28)},${f(ry * 0.62)}Q0,${f(ry * 0.48)} ${f(-rx * 0.28)},${f(ry * 0.62)}Q${f(-rx * 0.4)},${f(ry * 0.45)} ${f(-rx * 0.75)},${f(ry * 0.35)}Z`, c, rx * 0.35, rx * 2);
  }
  return s;
}

// ---------------------------------------------------------------- outfits
function torso(p, app) {
  const top = app.top || { type: 'tee', color: '#3a86ff' };
  const col = top.color, x = 0, y = p.top, w = p.tw, h = p.th;
  const wb = w * (top.type === 'dress' || top.type === 'apron' ? 1.18 : 1.02);
  const d = trap(x, y, w, wb, h, 10);
  let s = cel(d, col, w * 0.18, w * 2, { k: 0.86, hl: [-w * 0.5, -w * 0.32] });
  const trim = top.trim || '#ffffff';
  const clip = uid('t');
  let deco = '';
  switch (top.type) {
    case 'hoodie':
      deco += P(rrect(-w * 0.3, y + h * 0.55, w * 0.6, h * 0.26, 6), shade(col, 0.92), { sw: 2.4 });
      deco += L(`M${f(-w * 0.12)},${f(y + 6)}v${f(h * 0.28)}M${f(w * 0.12)},${f(y + 6)}v${f(h * 0.28)}`, '#ffffff', 2.4) + C(-w * 0.12, y + 6 + h * 0.3, 2.6, '#fff', { sw: 1.4 }) + C(w * 0.12, y + 6 + h * 0.3, 2.6, '#fff', { sw: 1.4 });
      deco += P(`M${f(-w * 0.42)},${f(y + 2)}Q0,${f(y + h * 0.22)} ${f(w * 0.42)},${f(y + 2)}`, 'none', { sw: 2.4 });
      break;
    case 'blazer': case 'suit': case 'tux': {
      const shirt = top.type === 'tux' ? '#ffffff' : (top.shirt || '#ffffff');
      const vDepth = top.type === 'tux' ? h * 0.62 : h * 0.55;
      deco += P(`M${f(-w * 0.2)},${f(y)}L0,${f(y + vDepth)}L${f(w * 0.2)},${f(y)}Z`, shirt, { sw: 2.4 });
      if (top.type === 'tux') deco += P(`M0,${f(y + 9)}l-11,-6v12Z`, INK, { sw: 1.5 }) + P(`M0,${f(y + 9)}l11,-6v12Z`, INK, { sw: 1.5 }) + C(0, y + 9, 3, INK, { stroke: false });
      else if (top.tie !== false) deco += P(`M${f(-4)},${f(y + 3)}H${f(4)}L${f(5.5)},${f(y + vDepth * 0.78)}L0,${f(y + vDepth * 0.95)}L${f(-5.5)},${f(y + vDepth * 0.78)}Z`, top.tie || trim, { sw: 2 });
      deco += L(`M0,${f(y + vDepth)}V${f(y + h - 2)}`, shade(col, 0.6), 2);
      deco += L(`M${f(-w * 0.2)},${f(y)}L${f(-w * 0.08)},${f(y + vDepth * 0.7)}M${f(w * 0.2)},${f(y)}L${f(w * 0.08)},${f(y + vDepth * 0.7)}`, shade(col, 0.6), 2);
      if (top.badge) deco += P(rrect(w * 0.18, y + h * 0.4, 12, 15, 2), '#ffffff', { sw: 1.8 }) + L(`M${f(w * 0.18 + 6)},${f(y + h * 0.4)}v-6`, '#e53950', 1.6);
      deco += L(`M${f(w * 0.2)},${f(y + h * 0.62)}h${f(w * 0.16)}`, shade(col, 0.6), 2.2);
      break;
    }
    case 'shirt': // white shirt, collar + buttons
      deco += P(`M${f(-w * 0.26)},${f(y)}L${f(-w * 0.05)},${f(y + 10)}L0,${f(y + 3)}Z`, mix(col, '#ffffff', 0.4), { sw: 2 }) + P(`M${f(w * 0.26)},${f(y)}L${f(w * 0.05)},${f(y + 10)}L0,${f(y + 3)}Z`, mix(col, '#ffffff', 0.4), { sw: 2 });
      for (let i = 0; i < 4; i++) deco += C(0, y + 16 + i * (h - 22) / 4, 2.4, shade(col, 0.55), { stroke: false });
      if (top.bowtie) deco += P(`M0,${f(y + 6)}l-10,-6v12Z`, top.bowtie, { sw: 1.6 }) + P(`M0,${f(y + 6)}l10,-6v12Z`, top.bowtie, { sw: 1.6 });
      break;
    case 'polo':
      deco += P(`M${f(-w * 0.24)},${f(y)}L0,${f(y + 14)}L${f(w * 0.24)},${f(y)}Z`, trim, { sw: 2.2 });
      for (let i = 0; i < 3; i++) deco += C(0, y + 22 + i * 10, 2.2, shade(col, 0.55), { stroke: false });
      deco += P(rrect(w * 0.12, y + h * 0.3, 14, 12, 2), 'none', { sw: 1.8 });
      break;
    case 'cardigan':
      deco += P(`M${f(-w * 0.14)},${f(y)}L0,${f(y + h * 0.3)}L${f(w * 0.14)},${f(y)}V${f(y + h)}H${f(-w * 0.14)}Z`, top.shirt || '#f4efe6', { sw: 2.2 });
      for (let i = 0; i < 3; i++) deco += C(w * 0.2, y + h * 0.4 + i * h * 0.18, 3, trim, { sw: 1.5 });
      break;
    case 'apron':
      deco += P(rrect(-w * 0.32, y + h * 0.12, w * 0.64, h * 0.95, 5), '#ffffff', { sw: 2.4 }) + P(rrect(-w * 0.15, y + h * 0.5, w * 0.3, h * 0.2, 3), 'none', { sw: 2 });
      deco += L(`M${f(-w * 0.24)},${f(y)}V${f(y + h * 0.12)}M${f(w * 0.24)},${f(y)}V${f(y + h * 0.12)}`, '#ffffff', 4);
      break;
    case 'emblem': case 'tee': case 'long': case 'dress':
      if (top.emblem === 'star') deco += C(0, y + h * 0.45, 12, top.emblemBg || '#ffffff', { sw: 2.2 }) + P(star(0, y + h * 0.45, 9, 4), top.emblemColor || col, { sw: 1.4 });
      if (top.emblem === 'heart') deco += P(`M0,${f(y + h * 0.58)}c-16,-10 -10,-24 0,-15c10,-9 16,5 0,15Z`, top.emblemColor || '#ff4d6d', { sw: 2 });
      if (top.emblem === 'bolt') deco += P(`M${f(5)},${f(y + h * 0.22)}L-9,${f(y + h * 0.5)}H0L-5,${f(y + h * 0.78)}L10,${f(y + h * 0.45)}H1Z`, top.emblemColor || '#ffd23f', { sw: 2 });
      if (top.plaid) for (let i = 0; i < 6; i++) deco += `<rect x="${f(-w + i * w * 0.4)}" y="${f(y - 10)}" width="${f(w * 0.12)}" height="${f(h + 20)}" fill="${top.plaid}" opacity="0.35" clip-path="url(#${clip})"/><rect x="${f(-w)}" y="${f(y + i * h * 0.22)}" width="${f(w * 2)}" height="${f(h * 0.08)}" fill="${top.plaid}" opacity="0.35" clip-path="url(#${clip})"/>`;
      if (top.stripes) for (let i = 0; i < 4; i++) deco += `<rect x="${f(-w)}" y="${f(y + h * 0.18 + i * h * 0.2)}" width="${f(w * 2)}" height="${f(h * 0.08)}" fill="${top.stripes}" clip-path="url(#${clip})"/>`;
      if (top.type !== 'dress') deco += P(`M${f(-w * 0.22)},${f(y + 1)}Q0,${f(y + h * 0.14)} ${f(w * 0.22)},${f(y + 1)}`, 'none', { sw: 2.2 });
      break;
  }
  if (top.flag) { // t-shirt in the colours of a national flag (country videos)
    deco = `<g clip-path="url(#${clip})">${flagSVG(top.flag, -wb * 0.6, y - 2, wb * 1.2, h + 4)}<rect x="${f(w * 0.18)}" y="${f(y - 10)}" width="${f(w)}" height="${f(h + 20)}" fill="#000" opacity="0.10"/></g>` +
      P(`M${f(-w * 0.22)},${f(y + 1)}Q0,${f(y + h * 0.14)} ${f(w * 0.22)},${f(y + 1)}`, 'none', { sw: 2.2 }) + P(d, 'none');
  }
  return `<clipPath id="${clip}"><path d="${d}"/></clipPath>` + s + deco;
}
function star(cx, cy, R, r) { let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r : R; d += (i ? 'L' : 'M') + f(cx + Math.cos(a) * rr) + ',' + f(cy + Math.sin(a) * rr); } return d + 'Z'; }

function legs(p, app, pose) {
  const b = app.bottom || { type: 'pants', color: '#2b3150' };
  const shoe = app.shoes || '#ffffff';
  let s = '';
  const sit = pose === 'sit';
  for (const side of [-1, 1]) {
    const x = side * p.gap;
    if (sit) {
      // seen from the front sitting: thighs foreshortened into rounded knees, shins down
      s += cel(rrect(x - p.legW * 0.62, p.hip - 2, p.legW * 1.24, p.legW * 1.2, p.legW * 0.6), b.color, x + p.legW * 0.1, x + p.legW, { k: 0.85 });
      s += cel(rrect(x - p.legW * 0.5, p.hip + p.legW * 0.9, p.legW, p.legH * 0.55, 6), b.type === 'shorts' ? app.skin : b.color, x + p.legW * 0.15, x + p.legW);
      s += E(x, p.hip + p.legW * 0.9 + p.legH * 0.55, p.shoe[0], p.shoe[1], shoe);
      continue;
    }
    const legTop = p.hip - 6, legBot = -p.shoe[1] * 0.6;
    const isShort = b.type === 'shorts' || b.type === 'skirt' || app.top?.type === 'dress';
    s += cel(rrect(x - p.legW / 2, legTop, p.legW, legBot - legTop, 5), isShort ? app.skin : b.color, x + p.legW * 0.12, x + p.legW, { k: 0.86 });
    if (b.type === 'shorts') s += cel(rrect(x - p.legW * 0.62, legTop, p.legW * 1.24, (legBot - legTop) * 0.45, 5), b.color, x + p.legW * 0.12, x + p.legW);
    if (b.socks) s += P(rrect(x - p.legW / 2, legBot - 10, p.legW, 9, 2), b.socks, { sw: 2 });
    s += cel(`M${f(x - p.shoe[0])},${f(-1)}Q${f(x - p.shoe[0] * 1.05)},${f(-p.shoe[1] * 2)} ${f(x)},${f(-p.shoe[1] * 2)}Q${f(x + p.shoe[0] * 1.15)},${f(-p.shoe[1] * 2)} ${f(x + p.shoe[0] * 1.1)},${f(-1)}Z`, shoe, x + 2, x + 40, { k: 0.88 });
  }
  if (!sit && b.type !== 'skirt' && app.top?.type !== 'dress' && app.top?.type !== 'apron') s += cel(rrect(-p.tw * 0.48, p.hip - 8, p.tw * 0.96, 14, 5), b.color, p.tw * 0.1, p.tw, { k: 0.86 });
  if (b.type === 'skirt') s += cel(trap(0, p.hip - 8, p.tw * 0.95, p.tw * 1.3, p.legH * 0.42, 6), b.color, p.tw * 0.1, p.tw);
  return s;
}

function arm(p, app, side, ang, opts = {}) {
  const top = app.top || {};
  const sx = side * (p.tw / 2 + p.armW * 0.12), sy = p.top + p.armW * 0.55;
  const sleeveCol = (top.type === 'tux' || top.type === 'blazer' || top.type === 'suit' || top.type === 'hoodie' || top.type === 'long' || top.type === 'cardigan' || top.sleeves === 'long') ? top.color : (top.type === 'apron' ? top.color : (top.sleeves === 'none' ? app.skin : top.color));
  const shortSleeve = ['tee', 'polo', 'emblem', 'dress'].includes(top.type) && top.sleeves !== 'long';
  const len = p.armL * (opts.len || 1);
  const bend = opts.bend || 0; // forearm angle relative (deg)
  let g = '';
  if (bend) {
    const l1 = len * 0.5, l2 = len * 0.52;
    g += cel(rrect(-p.armW / 2, -p.armW * 0.3, p.armW, l1 + p.armW * 0.5, p.armW / 2), sleeveCol, p.armW * 0.12, p.armW, { k: 0.86 });
    g += `<g transform="translate(0,${f(l1)}) rotate(${f(bend * side)})">` + cel(rrect(-p.armW / 2, -p.armW * 0.45, p.armW, l2, p.armW / 2), shortSleeve ? app.skin : sleeveCol, p.armW * 0.12, p.armW, { k: 0.86 }) + C(0, l2 - 2, p.hand, app.skin) + (opts.hold ? `<g transform="translate(0,${f(l2 - 2)}) rotate(${f((ang - bend) * side)})">${opts.hold}</g>` : '') + '</g>';
  } else {
    g += cel(rrect(-p.armW / 2, -p.armW * 0.3, p.armW, len, p.armW / 2), shortSleeve ? app.skin : sleeveCol, p.armW * 0.12, p.armW, { k: 0.86 });
    if (shortSleeve) g += cel(rrect(-p.armW * 0.62, -p.armW * 0.4, p.armW * 1.24, len * 0.38, p.armW * 0.45), sleeveCol, p.armW * 0.12, p.armW, { k: 0.86 });
    g += C(0, len - 1, p.hand, app.skin) + (opts.hold ? `<g transform="translate(0,${f(len)}) rotate(${f(ang * side)})">${opts.hold}</g>` : '');
  }
  return `<g transform="translate(${f(sx)},${f(sy)}) rotate(${f(-ang * side)})">${g}</g>`;
}

// ---------------------------------------------------------------- poses
// returns arm angles (deg, positive = away from body) + flags; t animates
export function poseArms(pose, t = 0) {
  const s = Math.sin;
  switch (pose) {
    case 'wave': return { L: 8, R: 138 + s(t * 9) * 14, bendR: 0 };
    case 'cheer': return { L: 150 + s(t * 8) * 8, R: 150 + s(t * 8 + 1) * 8 };
    case 'point': return { L: 6, R: 80 };
    case 'shrug': return { L: 35, R: 35, bendL: 70, bendR: 70 };
    case 'hands_face': return { L: -10, R: -10, bendL: 150, bendR: 150 };
    case 'facepalm': return { L: 6, R: -15, bendR: 155 };
    case 'cross': return { L: -20, R: -20, bendL: 95, bendR: 95 };
    case 'phone': return { L: 6, R: -12, bendR: 120 };
    case 'hold': return { L: -8, R: -8, bendL: 70, bendR: 70 };
    case 'sit': return { L: -6, R: -6, bendL: 50, bendR: 50 };
    case 'selfie': return { L: 6, R: 150, bendR: 30 };
    case 'hug': return { L: 40, R: 40, bendL: 110, bendR: 110 };
    case 'hold_up': return { L: 150, R: 150 };
    case 'present': return { L: 50, R: 50, bendL: 70, bendR: 70 };
    case 'reach': return { L: 6, R: 70 };
    case 'cry': return { L: 4, R: 4 };
    case 'run': return { L: 25 + s(t * 12) * 30, R: 25 - s(t * 12) * 30, bendL: 60, bendR: 60 };
    default: return { L: 6 + s(t * 2) * 1.5, R: 6 + s(t * 2 + 1) * 1.5 };
  }
}

// ---------------------------------------------------------------- pet (Pixel the cat)
export function drawCat(opts = {}) {
  const t = opts.t || 0, col = opts.color || '#ff9a3c', dk = shade(col, 0.82);
  let s = '';
  s += L(`M34,-30Q${f(62 + Math.sin(t * 3) * 6)},-46 ${f(52 + Math.sin(t * 3) * 8)},-78`, INK, 12) + L(`M34,-30Q${f(62 + Math.sin(t * 3) * 6)},-46 ${f(52 + Math.sin(t * 3) * 8)},-78`, col, 7);
  s += cel(rrect(-34, -52, 68, 50, 22), col, 8, 40);
  for (const x of [-20, 20]) s += E(x, -6, 10, 7, col);
  s += P(rrect(-30, -60, 60, 10, 5), '#7b3fe4', { sw: 2.4 }) + C(0, -48, 6, '#ffd23f', { sw: 2 });
  const hy = -88;
  s += P(`M-30,${hy - 14}L-34,${hy - 46}L-10,${hy - 30}Z`, col) + P(`M30,${hy - 14}L34,${hy - 46}L10,${hy - 30}Z`, col) + P(`M-27,${hy - 20}L-29,${hy - 38}L-15,${hy - 29}Z`, '#ffb3c1', { stroke: false });
  s += cel(`M0,${hy - 36}C30,${hy - 36} 40,${hy - 20} 40,${hy}C40,${hy + 24} 22,${hy + 32} 0,${hy + 32}C-22,${hy + 32} -40,${hy + 24} -40,${hy}C-40,${hy - 20} -30,${hy - 36} 0,${hy - 36}Z`, col, 10, 50);
  s += L(`M-8,${hy - 34}l3,10M8,${hy - 34}l-3,10`, dk, 3);
  for (const x of [-14, 14]) { s += E(x, hy + 2, 5, 7, '#1d1715', { stroke: false }) + C(x - 1.8, hy - 1, 2.2, '#fff', { stroke: false }); }
  s += P(`M-4,${hy + 10}h8l-4,4Z`, '#ff7f8f', { sw: 1.6 }) + L(`M0,${hy + 14}q-5,6 -9,2M0,${hy + 14}q5,6 9,2`, INK, 2.2);
  for (const sg of [-1, 1]) s += L(`M${sg * 20},${hy + 12}l${sg * 20},-3M${sg * 20},${hy + 16}l${sg * 20},3`, INK, 1.8);
  s += E(-24, hy + 12, 7, 4, '#ff7f8f', { stroke: false, op: 0.45 }) + E(24, hy + 12, 7, 4, '#ff7f8f', { stroke: false, op: 0.45 });
  return `<g transform="scale(${opts.scale || 1})">${s}</g>`;
}

// ---------------------------------------------------------------- character
export function drawCharacter(app, o = {}) {
  const MEME = STYLE === 'meme';
  if (MEME) app = { ...app, skin: '#ffffff', beard: false };
  const p = proportions(app);
  const t = o.t || 0;
  const pose = o.pose || 'idle';
  const view = o.view || 'front';
  const bob = pose === 'run' ? Math.abs(Math.sin(t * 12)) * -6 : Math.sin(t * 2.2) * 1.2;
  const breathe = 1 + Math.sin(t * 2.2) * 0.008;
  const a = poseArms(pose, t);
  if (o.armL !== undefined) a.L = o.armL; if (o.armR !== undefined) a.R = o.armR;
  const blink = o.blink ?? ((t % 3.7) > 3.55 ? 1 : 0);
  const expr = o.expr || (pose === 'cry' ? 'cry' : 'neutral');
  const talk = o.talk ? (0.5 + 0.5 * Math.sin(t * 22) * Math.sin(t * 7.3)) : 0;
  const hr = hair(p, app);
  const sit = pose === 'sit';
  let body = '';
  const hipShift = sit ? p.legH * 0.55 : 0;
  // back arm layer (arms are drawn behind the torso edges like the reference)
  const armL = arm(p, app, -1, a.L, { bend: a.bendL, hold: o.holdL });
  const armR = arm(p, app, 1, a.R, { bend: a.bendR, hold: o.holdR });
  body += `<g transform="translate(0,${f(sit ? -hipShift * 0 : 0)})">`;
  body += legs(p, app, pose);
  if (view === 'back') {
    body += armL + armR + torso(p, { ...app, top: { ...(app.top || {}), type: ['blazer', 'suit', 'tux'].includes(app.top?.type) ? 'long' : (app.top?.type === 'apron' ? 'dress' : 'long'), emblem: null, stripes: app.top?.stripes } });
  } else {
    body += torso(p, app) + armL + armR;
  }
  body += '</g>';
  const tilt = o.tilt ?? (pose === 'cry' ? Math.sin(t * 9) * 1.5 : 0);
  let head = `<g transform="translate(0,${f(p.headY)}) rotate(${f(tilt)})">`;
  if (view === 'back') {
    if (MEME) head += C(0, 0, p.hrx, '#ffffff', { sw: SW }) + hairBack(p, app);
    else head += C(-p.hrx * 0.98, p.hry * 0.12, p.hry * 0.22, app.skin) + C(p.hrx * 0.98, p.hry * 0.12, p.hry * 0.22, app.skin) + cel(headPath(p.hrx, p.hry), app.skin, p.hrx * 0.3, p.hrx * 2) + hairBack(p, app);
    if (app.crown || app.partyHat || app.hat || app.bow) head += headwear(p, { ...app, accessory: 'none', beard: false });
  } else {
    head += hr.back;
    if (MEME) {
      head += C(0, 0, p.hrx, '#ffffff', { sw: SW });
      head += headwear(p, app, { beard: true });
      head += memeFace(p, app, expr, { blink, talk, t, gaze: o.gaze });
    } else {
    head += C(-p.hrx * 0.98, p.hry * 0.12, p.hry * 0.22, app.skin) + C(p.hrx * 0.98, p.hry * 0.12, p.hry * 0.22, app.skin);
    head += L(`M${f(-p.hrx * 1.02)},${f(p.hry * 0.06)}q3,4 0,9M${f(p.hrx * 1.02)},${f(p.hry * 0.06)}q-3,4 0,9`, shade(app.skin, 0.7), 2);
    head += cel(headPath(p.hrx, p.hry), app.skin, p.hrx * 0.42, p.hrx * 2, { k: 0.93 });
    head += headwear(p, app, { beard: true });
    head += face(p, app, expr, { blink, talk, t, tears: o.tears, gaze: o.gaze });
    }
    head += hr.front + headwear(p, app);
  }
  head += '</g>';
  const fx = o.flip ? -1 : 1;
  const sitY = sit ? (p.legH * 0.45 + 4 - p.legW * 0.9 - p.shoe[1]) : 0;
  return `<g transform="translate(${f(o.x || 0)},${f((o.y || 0) + bob * (o.still ? 0 : 1))}) scale(${f(fx * (o.scale || 1))},${f((o.scale || 1) * breathe)}) translate(0,${f(sitY)})">${body}${head}</g>`;
}

export const DEFS = `<defs><filter id="blur3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter></defs>`;
