// Flat 2D vector character builder ("psycho-facts" TikTok style):
// big rounded head, thick dark outline, flat fills, pink blush, puffed shoulders,
// tube limbs, sneakers. Every character is a parametric SVG so it can be posed,
// given any expression and rendered at any size without an external generator.
'use strict';

const OL = '#1E2B2B';          // outline colour
const SW = 7;                  // outline width (character space: 400 x 700)
const BLUSH = '#F49AA6';

const shade = (hex, f) => {    // f < 0 darker, f > 0 lighter
  const n = parseInt(hex.slice(1), 16);
  let r = n >> 16, g = (n >> 8) & 255, b = n & 255;
  const t = f < 0 ? 0 : 255, p = Math.abs(f);
  r = Math.round((t - r) * p + r); g = Math.round((t - g) * p + g); b = Math.round((t - b) * p + b);
  return '#' + ((1 << 24) + (r << 16) + (g << 8) + b).toString(16).slice(1);
};

// outlined tube along a path (limbs)
const tube = (d, color, w = 26) =>
  `<path d="${d}" fill="none" stroke="${OL}" stroke-width="${w + SW * 2}" stroke-linecap="round" stroke-linejoin="round"/>` +
  `<path d="${d}" fill="none" stroke="${color}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;

const P = (fill, d, extra = '') => `<path d="${d}" fill="${fill}" stroke="${OL}" stroke-width="${SW}" stroke-linejoin="round" ${extra}/>`;
const C = (fill, cx, cy, r, extra = '') => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}" stroke="${OL}" stroke-width="${SW}" ${extra}/>`;

// ---------------------------------------------------------------- arms
const ARMS = {
  idle:  { L: 'M125 280 Q108 335 112 392', R: 'M275 280 Q292 335 288 392', hl: [112, 396], hr: [288, 396] },
  wave:  { L: 'M125 280 Q108 335 112 392', R: 'M275 280 Q352 262 348 168', hl: [112, 396], hr: [348, 160] },
  point: { L: 'M125 280 Q108 335 112 392', R: 'M275 280 Q320 300 368 296', hl: [112, 396], hr: [374, 295] },
  cheer: { L: 'M125 280 Q48 262 52 168',   R: 'M275 280 Q352 262 348 168', hl: [52, 160],  hr: [348, 160] },
  think: { L: 'M125 280 Q108 335 112 392', R: 'M275 280 Q330 330 280 262', hl: [112, 396], hr: [276, 254], front: true },
};

// ---------------------------------------------------------------- face
function extras(emo) {
  if (emo === 'anxious') return P('#8FD3F4', 'M306 96 Q320 118 306 128 Q292 118 306 96 Z', 'stroke-width="4"');
  if (emo === 'angry') return `<g transform="translate(300 88)" stroke="#E5484D" stroke-width="7" stroke-linecap="round" fill="none">` +
    `<path d="M-14 -4 Q-4 -4 -4 -14 M4 -14 Q4 -4 14 -4 M14 4 Q4 4 4 14 M-4 14 Q-4 4 -14 4"/></g>`;
  return '';
}
function browsOnly(c, emo) { return face({ ...c, glasses: null }, emo, true); }
function face(c, emo, onlyBrows = false) {
  const eyeY = 168, ex = [160, 240];
  const pupil = c.eyes || '#3A2214';
  let s = '';
  // blush
  s += `<ellipse cx="128" cy="205" rx="17" ry="10" fill="${BLUSH}" opacity=".85"/>` +
       `<ellipse cx="272" cy="205" rx="17" ry="10" fill="${BLUSH}" opacity=".85"/>`;
  const pr = emo === 'shock' ? 6 : emo === 'angry' ? 9 : 11;
  const lookY = emo === 'sad' || emo === 'cry' ? 3 : 0;
  for (const x of ex) {
    if (emo === 'sleep' || c._blink) { // closed eyes
      s += `<path d="M${x - 18} ${eyeY + 2} Q${x} ${eyeY + 14} ${x + 18} ${eyeY + 2}" fill="none" stroke="${OL}" stroke-width="6" stroke-linecap="round"/>`;
      continue;
    }
    s += C('#fff', x, eyeY, 22, 'stroke-width="5.5"');
    s += `<circle cx="${x + 2}" cy="${eyeY + 2 + lookY}" r="${pr}" fill="${pupil}"/>`;
    s += `<circle cx="${x + 5}" cy="${eyeY - 3 + lookY}" r="${pr > 7 ? 3.8 : 2.2}" fill="#fff"/>`;
    if (emo === 'bored') // heavy upper eyelid
      s += `<path d="M${x - 23} ${eyeY} A23 23 0 0 1 ${x + 23} ${eyeY} Z" fill="${c.skin}" stroke="${OL}" stroke-width="5.5"/>`;
    if (emo === 'cry') // water line in the eyes
      s += `<path d="M${x - 20} ${eyeY + 6} Q${x} ${eyeY + 11} ${x + 20} ${eyeY + 6} A21 21 0 0 1 ${x - 20} ${eyeY + 6} Z" fill="#8FD3F4" opacity=".9"/>`;
  }
  // brows
  const bw = 'stroke="' + OL + '" stroke-width="7" stroke-linecap="round" fill="none"';
  const brows = {
    neutral: ['M140 134 Q158 126 176 132', 'M224 132 Q242 126 260 134'],
    happy:   ['M140 132 Q158 122 176 130', 'M224 130 Q242 122 260 132'],
    sad:     ['M140 138 Q160 136 176 126', 'M224 126 Q240 136 260 138'],
    cry:     ['M140 138 Q160 136 176 126', 'M224 126 Q240 136 260 138'],
    angry:   ['M140 128 Q160 132 178 144', 'M222 144 Q240 132 260 128'],
    shock:   ['M140 124 Q158 112 176 120', 'M224 120 Q242 112 260 124'],
    anxious: ['M140 136 Q160 134 176 124', 'M224 124 Q240 134 260 136'],
    bored:   ['M140 138 Q158 134 176 138', 'M224 138 Q242 134 260 138'],
    sleep:   ['M140 134 Q158 130 176 134', 'M224 134 Q242 130 260 134'],
  }[emo] || [];
  const browSvg = c.browColor === null ? '' : brows.map(d => `<path d="${d}" ${bw} stroke="${c.browColor || OL}"/>`).join('');
  if (onlyBrows) return browSvg + extras(emo);
  if (!c._noBrows) s += browSvg;
  // mouth
  const M = {
    neutral: `<path d="M186 212 Q200 220 214 212" ${bw} stroke-width="6"/>`,
    happy:   P('#8E2C3A', 'M176 205 Q200 240 224 205 Z', 'stroke-width="6"') +
             `<path d="M188 222 Q200 216 212 222 Q206 230 200 230 Q194 230 188 222 Z" fill="#F27A8A"/>`,
    sad:     `<path d="M184 220 Q200 208 216 220" ${bw} stroke-width="6"/>`,
    cry:     P('#8E2C3A', 'M180 224 Q182 206 200 206 Q218 206 220 224 Q200 216 180 224 Z', 'stroke-width="6"'),
    angry:   P('#fff', 'M180 210 L220 210 Q222 226 200 226 Q178 226 180 210 Z', 'stroke-width="6"') +
             `<path d="M181 218 L219 218 M193 210 L193 225 M207 210 L207 225" stroke="${OL}" stroke-width="3"/>`,
    shock:   P('#8E2C3A', 'M200 202 C214 202 216 232 200 232 C184 232 186 202 200 202 Z', 'stroke-width="6"'),
    anxious: `<path d="M182 216 L189 210 L196 216 L203 210 L210 216 L217 210" ${bw} stroke-width="5"/>`,
    bored:   `<path d="M188 215 L212 215" ${bw} stroke-width="6"/>`,
    sleep:   P('#8E2C3A', 'M193 212 C193 204 207 204 207 212 C207 220 193 220 193 212 Z', 'stroke-width="5"'),
  };
  s += M[emo] || M.neutral;
  // extras (cry tears stay on the face; marks drawn above the hair via extras())
  if (emo === 'cry')
    s += ex.map(x => `<path d="M${x} ${eyeY + 20} Q${x - 4} ${eyeY + 50} ${x - 2} ${eyeY + 78}" fill="none" stroke="#5BB8E8" stroke-width="9" stroke-linecap="round" opacity=".95"/>`).join('');
  if (false)
    s += P('#8FD3F4', 'M300 100 Q312 120 300 128 Q288 120 300 100 Z', 'stroke-width="4"');
  if (false)
    s += `<g transform="translate(306 92)" stroke="#E5484D" stroke-width="7" stroke-linecap="round" fill="none">` +
         `<path d="M-14 -4 Q-4 -4 -4 -14 M4 -14 Q4 -4 14 -4 M14 4 Q4 4 4 14 M-4 14 Q-4 4 -14 4"/></g>`;
  if (c.glasses) {
    const g = c.glasses;
    s += ex.map(x => g === 'round'
      ? `<circle cx="${x}" cy="${eyeY}" r="31" fill="none" stroke="${OL}" stroke-width="6"/>`
      : `<rect x="${x - 32}" y="${eyeY - 24}" width="64" height="48" rx="12" fill="none" stroke="${OL}" stroke-width="6"/>`).join('') +
      `<path d="M${g === 'round' ? 191 : 192} ${eyeY - 4} Q200 ${eyeY - 10} ${g === 'round' ? 209 : 208} ${eyeY - 4}" fill="none" stroke="${OL}" stroke-width="6"/>`;
  }
  return s;
}

// ---------------------------------------------------------------- hair
// back: drawn behind the head ; front: drawn over it
const HAIR = {
  long_side: c => ({
    back: P(c.hair.color, 'M88 170 Q86 112 124 98 L276 98 Q314 112 312 170 L318 340 Q318 352 304 352 L262 352 Q252 352 252 340 L252 250 L148 250 L148 340 Q148 352 136 352 L96 352 Q82 352 82 340 Z'),
    front: P(c.hair.color, 'M96 200 C84 22 316 22 304 200 C300 150 290 124 262 108 C226 128 166 130 116 116 C104 140 98 166 96 200 Z') +
      '',
  }),
  bun: c => ({
    back: C(c.hair.color, 200, 40, 38) + `<path d="M170 68 Q200 80 230 68" fill="none" stroke="${c.hair.tie || '#7B5CD6'}" stroke-width="12" stroke-linecap="round"/>`,
    front: P(c.hair.color, 'M96 204 C86 24 314 24 304 204 C300 160 290 132 266 120 Q236 110 200 112 Q164 110 134 120 C110 132 100 160 96 204 Z') +
      `<path d="M150 84 Q175 96 200 86 Q225 96 250 84" fill="none" stroke="${shade(c.hair.color, -.25)}" stroke-width="5" stroke-linecap="round"/>`,
  }),
  curly: c => {
    const pts = [[112, 140], [122, 108], [146, 86], [176, 74], [208, 70], [240, 76], [266, 90], [286, 112], [294, 142], [150, 86], [196, 78], [244, 84]];
    const r = [24, 26, 27, 27, 27, 27, 26, 25, 22, 0, 0, 0];
    let s = '';
    pts.slice(0, 9).forEach(([x, y], i) => { s += C(c.hair.color, x, y, r[i], 'stroke-width="6"'); });
    s += `<path d="M104 150 Q110 96 200 92 Q290 96 298 150 Q300 128 286 118 Q250 104 200 108 Q150 104 116 118 Q102 128 104 150 Z" fill="${c.hair.color}"/>`;
    pts.slice(9).forEach(([x, y]) => { s += `<path d="M${x - 12} ${y + 4} q12 -14 24 0" fill="none" stroke="${shade(c.hair.color, .18)}" stroke-width="5" stroke-linecap="round"/>`; });
    return { back: '', front: s };
  },
  short_dad: c => ({
    back: '',
    front: P(c.hair.color, 'M98 170 C94 86 150 62 200 62 C250 62 306 86 302 170 L290 150 C286 124 270 108 236 104 Q200 112 164 104 C130 108 114 124 110 150 Z') +
      (c.hair.sides ? `<path d="M100 166 L110 150 L112 178 Z M300 166 L290 150 L288 178 Z" fill="${c.hair.sides}"/>` : ''),
  }),
  messy: c => ({
    back: '',
    front: P(c.hair.color, 'M98 178 C92 120 112 86 140 74 L134 50 L168 66 L184 36 L208 62 L236 40 L244 70 L276 58 L272 86 C300 104 308 140 302 178 C292 140 274 122 250 118 L238 134 L222 116 L200 132 L184 114 L164 130 L150 116 C122 122 104 144 98 178 Z'),
  }),
};

// ---------------------------------------------------------------- torso / outfits
function torso(c) {
  const o = c.outfit, col = o.color;
  let s = '';
  if (o.type === 'labcoat') {
    s += P(o.inner || '#7B5CD6', 'M150 248 L250 248 L250 400 L150 400 Z');
    s += P('#FFFFFF', 'M122 262 Q122 246 140 246 L176 246 L200 310 L224 246 L260 246 Q278 246 278 262 L282 430 L208 430 L200 330 L192 430 L118 430 Z');
    s += P('#FFFFFF', 'M222 360 h36 v30 h-36 Z', 'stroke-width="5"') + `<path d="M226 368 h28" stroke="${OL}" stroke-width="4"/>`;
    s += P('#F2C14E', 'M144 352 h30 v22 h-30 Z', 'stroke-width="4"');
  } else if (o.type === 'dress') {
    s += P(col, 'M124 270 Q124 248 146 248 L254 248 Q276 248 276 270 L298 438 Q300 448 288 448 L112 448 Q100 448 102 438 Z');
    s += `<path d="M110 412 L290 412" stroke="${shade(col, -.18)}" stroke-width="8"/>`;
    s += P(o.collar || '#FFFFFF', 'M168 248 Q200 284 232 248 Z', 'stroke-width="5"');
  } else { // hoodie / sweater / tee
    s += P(col, 'M122 270 Q122 248 146 248 L254 248 Q278 248 278 270 L278 400 Q278 414 264 414 L136 414 Q122 414 122 400 Z');
    if (o.type === 'hoodie') {
      s += P(shade(col, -.12), 'M150 250 Q200 300 250 250 Q240 284 200 288 Q160 284 150 250 Z', 'stroke-width="5"');
      s += `<path d="M186 286 L184 326 M214 286 L216 326" stroke="${o.strings || '#FFFFFF'}" stroke-width="5" stroke-linecap="round"/>`;
      s += P(shade(col, -.08), 'M156 360 L244 360 L256 404 L144 404 Z', 'stroke-width="5"');
    } else if (o.type === 'sweater') {
      s += P(o.collar || '#FFFFFF', 'M168 248 L200 282 L232 248 Z', 'stroke-width="5"');
      s += `<path d="M130 398 L270 398" stroke="${shade(col, -.2)}" stroke-width="8"/>`;
    } else if (o.type === 'tee') {
      s += `<path d="M172 250 Q200 270 228 250" fill="none" stroke="${OL}" stroke-width="5"/>`;
      if (o.logo === 'star')
        s += P(o.logoColor || '#FFD23F', 'M200 300 L210 322 L234 324 L216 340 L222 364 L200 351 L178 364 L184 340 L166 324 L190 322 Z', 'stroke-width="4"');
    }
  }
  return s;
}

function legs(c) {
  const p = c.pants, sh = c.shoes;
  let s = '';
  const lx = [174, 226], top = 404, foot = 528;
  if (c.outfit.type !== 'dress' && c.outfit.type !== 'labcoat')
    s += P(p.color, 'M130 396 L270 396 L270 440 L130 440 Z');
  for (const x of lx) s += tube(`M${x} ${top} L${x} ${foot - 6}`, p.short && c.outfit.type !== 'labcoat' ? c.skin : (c.outfit.type === 'dress' ? (p.color) : p.color), 30);
  if (p.short) for (const x of lx) s += P(p.color, `M${x - 26} 400 L${x + 26} 400 L${x + 24} 466 L${x - 24} 466 Z`, 'stroke-width="6"');
  // shoes (pointing outward)
  const shoe = (x, dir) => {
    const t = `translate(${x} ${foot}) scale(${dir} 1)`;
    return `<g transform="${t}">` +
      P(sh.color, 'M-22 -14 Q-22 -26 -8 -26 L8 -26 Q30 -24 34 -6 L34 4 L-22 4 Z', 'stroke-width="6"') +
      P(sh.sole || '#FFFFFF', 'M-24 0 L36 0 Q38 12 28 12 L-20 12 Q-26 12 -24 0 Z', 'stroke-width="6"') + '</g>';
  };
  s += shoe(lx[0], -1) + shoe(lx[1], 1);
  return s;
}

function arms(c, pose, front) {
  const a = ARMS[pose] || ARMS.idle;
  const sleeve = c.outfit.type === 'labcoat' ? '#FFFFFF' : c.outfit.color;
  const short = c.outfit.sleeves === 'short';
  let s = '';
  const list = front === undefined ? [[a.L, a.hl], [a.R, a.hr]] : front ? (a.front ? [[a.R, a.hr]] : []) : (a.front ? [[a.L, a.hl]] : [[a.L, a.hl], [a.R, a.hr]]);
  if (front) { let f = ''; for (const [d, h] of list) f += tube(d, c.outfit.sleeves === 'short' ? c.skin : (c.outfit.type === 'labcoat' ? '#FFFFFF' : c.outfit.color), 28) + C(c.skin, h[0], h[1], 16, 'stroke-width="6"'); return f; }
  for (const [d, h] of list) {
    if (short) {
      s += tube(d, c.skin, 24);
    } else s += tube(d, sleeve, 28);
    s += C(c.skin, h[0], h[1], 16, 'stroke-width="6"');
  }
  // puffed shoulders
  s += C(sleeve, 128, 276, 28) + C(sleeve, 272, 276, 28);
  return s;
}

function head(c, emo) {
  const hair = HAIR[c.hair.style](c);
  let s = '';
  s += hair.back;
  s += C(c.skin, 98, 182, 18) + C(c.skin, 302, 182, 18);           // ears
  s += P(c.skin, 'M100 150 Q100 80 170 78 L230 78 Q300 80 300 150 L300 200 Q300 254 236 256 L164 256 Q100 254 100 200 Z');
  if (c.beard) s += P(c.beard, 'M100 186 Q104 262 200 266 Q296 262 300 186 Q290 236 252 234 Q230 226 200 228 Q170 226 148 234 Q110 236 100 186 Z', 'stroke-width="6"');
  if (c.earrings) s += C(c.earrings, 98, 212, 9, 'stroke-width="4" fill="none" stroke="' + c.earrings + '"') + C(c.earrings, 302, 212, 9, 'stroke-width="4" fill="none" stroke="' + c.earrings + '"');
  s += face({ ...c, _noBrows: true }, emo);
  if (c.beard) s += P(c.beard, 'M168 202 Q184 192 200 200 Q216 192 232 202 Q216 210 200 206 Q184 210 168 202 Z', 'stroke-width="5"');
  s += hair.front;
  s += browsOnly(c, emo);
  if (c.clip) s += P(c.clip, 'M250 92 l7 14 l15 2 l-11 10 l3 15 l-14 -7 l-14 7 l3 -15 l-11 -10 l15 -2 Z', 'stroke-width="4"');
  if (c.headband) s += `<path d="M104 138 Q200 64 296 138" fill="none" stroke="${OL}" stroke-width="20" stroke-linecap="round"/><path d="M104 138 Q200 64 296 138" fill="none" stroke="${c.headband}" stroke-width="9" stroke-linecap="round"/>`;
  return s;
}

// full body, in a 400 x 560 box, feet on y ~ 540
function body(c, { emo = 'neutral', pose = 'idle' } = {}) {
  return legs(c) + arms(c, pose, false) + torso(c) + `<g>${head(c, emo)}</g>` + arms(c, pose, true);
}

// ---------------------------------------------------------------- mascot : the brain
function brain(emo = 'happy', color = '#F7A6C1') {
  const d = shade(color, -.18);
  let s = '';
  s += tube('M86 230 Q50 226 40 196', color, 18) + C(color, 38, 190, 14, 'stroke-width="6"');
  s += tube('M314 230 Q350 226 360 196', color, 18) + C(color, 362, 190, 14, 'stroke-width="6"');
  s += tube('M170 318 L166 370', color, 16) + tube('M230 318 L234 370', color, 16);
  s += P(color, 'M200 96 C150 70 92 96 90 148 C62 168 66 222 96 240 C98 292 150 320 200 304 C250 320 302 292 304 240 C334 222 338 168 310 148 C308 96 250 70 200 96 Z');
  s += `<g fill="none" stroke="${d}" stroke-width="6" stroke-linecap="round">` +
       '<path d="M200 100 L200 300"/><path d="M128 128 Q150 140 140 166 Q128 186 150 200"/><path d="M272 128 Q250 140 260 166 Q272 186 250 200"/>' +
       '<path d="M104 210 Q128 214 132 240"/><path d="M296 210 Q272 214 268 240"/><path d="M150 268 Q170 262 176 284"/><path d="M250 268 Q230 262 224 284"/></g>';
  const fc = { skin: color, eyes: '#2B1B12', browColor: null };
  s += `<g transform="translate(0 22)">${face(fc, emo)}${extras(emo)}</g>`;
  return s;
}

module.exports = { body, head, brain, face, OL, shade, ARMS, P, C, tube };
