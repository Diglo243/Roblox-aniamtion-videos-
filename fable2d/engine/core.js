// fable2d — core: constants, easing, colours, tween tracks, deterministic randomness.
export const W = 1080, H = 1920, FLOOR = 1420;

export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const ease = {
  linear: x => x,
  in: x => x * x,
  out: x => 1 - (1 - x) * (1 - x),
  inOut: x => (x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2),
  sine: x => -(Math.cos(Math.PI * x) - 1) / 2,
  back: x => { const c = 1.70158, c3 = c + 1; return 1 + c3 * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); },
  outBig: x => { const c = 2.6, c3 = c + 1; return 1 + c3 * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); },
  elastic: x => (x === 0 || x === 1 ? x : Math.pow(2, -10 * x) * Math.sin((x * 10 - 0.75) * (2 * Math.PI) / 3) + 1),
  bounce: x => {
    const n = 7.5625, d = 2.75;
    if (x < 1 / d) return n * x * x;
    if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
    if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
    return n * (x -= 2.625 / d) * x + 0.984375;
  },
};
// eased 0..1 progress of t inside [t0,t1]
export const prog = (t, t0, t1, e = 'inOut') => (t1 <= t0 ? (t >= t0 ? 1 : 0) : (ease[e] || ease.inOut)(clamp((t - t0) / (t1 - t0))));
// envelope: rises over `a` after t0, falls over `r` before t1
export const env = (t, t0, t1, a = 0.25, r = 0.25) => Math.min(prog(t, t0, t0 + a, 'out'), 1 - prog(t, t1 - r, t1, 'in'));

export function hash(s) { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
export function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
// smooth deterministic noise in [-1,1]
export function noise(x, seed = 0) {
  const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f);
  const r = n => (rng(hash(seed + ':' + n))() * 2 - 1);
  return lerp(r(i), r(i + 1), u);
}

const hex2 = h => { h = h.replace('#', ''); if (h.length === 3) h = h.split('').map(c => c + c).join(''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
const rgb2hex = c => '#' + c.map(v => clamp(Math.round(v), 0, 255).toString(16).padStart(2, '0')).join('');
export const mixc = (a, b, k) => { const A = hex2(a), B = hex2(b); return rgb2hex(A.map((v, i) => lerp(v, B[i], k))); };
export const shade = (c, k) => (k < 0 ? mixc(c, '#000000', -k) : mixc(c, '#ffffff', k));
export const rgba = (c, a) => { const [r, g, b] = hex2(c); return `rgba(${r},${g},${b},${a})`; };
const isColor = v => typeof v === 'string' && v[0] === '#';
export const lerpAny = (a, b, k) => (typeof a === 'number' && typeof b === 'number' ? lerp(a, b, k) : isColor(a) && isColor(b) ? mixc(a, b, k) : (k < 1 ? a : b));

// A property track: initial value + ordered tween segments.
export class Track {
  constructor(v0) { this.v0 = v0; this.segs = []; }
  add(t0, t1, v, e = 'inOut') { this.segs.push({ t0, t1: Math.max(t1, t0 + 1e-4), v, e }); this.segs.sort((a, b) => a.t0 - b.t0); }
  at(t) {
    let v = this.v0;
    for (const s of this.segs) {
      if (t >= s.t1) { v = s.v; continue; }
      if (t > s.t0) v = lerpAny(v, s.v, (ease[s.e] || ease.inOut)((t - s.t0) / (s.t1 - s.t0)));
      break;
    }
    return v;
  }
}
