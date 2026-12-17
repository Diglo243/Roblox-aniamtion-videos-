// fable2d — character & prop library. Each type: defaults, poses (procedural acts), geo/anchors, draw.
// Local space: origin at the feet, facing +x (right), y up = negative. Units = px at scale 1.
import { lerp, clamp, noise, shade, mixc, rgba, FLOOR } from './core.js';
import { ellipse, circle, rrect, limb, chain, eye, mouth, shape, glow, OL } from './draw.js';

const S = Math.sin, C = Math.cos, PI = Math.PI;
const ease_out = x => 1 - (1 - x) * (1 - x);
export const TYPES = {};

// ───────────────────────────── ELEPHANT ─────────────────────────────
const EL_IDLE = { by: 0, br: 0, l0: 0, l1: 0, l2: 0, l3: 0, lk: 1, hr: 0, tr: 0, tc: 0.3, ts: 0, ear: 0, tail: 0, jx: 0 };
TYPES.elephant = {
  defaults: { color: '#9DAABB', age: 1, expr: 'neutral' },
  idle: EL_IDLE,
  poses: {
    idle: (ph) => ({ by: S(ph * 2.1) * 2.5, ear: S(ph * 1.4) * 0.07, tail: S(ph * 2.3) * 0.35, ts: S(ph * 0.9) * 0.1, tc: 0.3 + S(ph * 0.7) * 0.08 }),
    walk: (ph, d, o) => { const f = (o.speed || 1) * 2 * PI * 1.5 * ph, a = 0.32; return { l0: S(f) * a, l3: S(f) * a, l1: -S(f) * a, l2: -S(f) * a, by: -Math.abs(S(f)) * 6, ear: S(f) * 0.08, tail: S(f * 0.5) * 0.4, ts: S(f + 1) * 0.18, tc: 0.35 }; },
    pull: (ph, d, o) => { const surge = 0.6 + 0.4 * S(ph * 6.5); return { br: 0.07 * surge, l0: 0.32 * surge, l1: 0.25 * surge, l2: -0.42 * surge, l3: -0.35 * surge, jx: S(ph * 31) * 4 * surge, by: 4, tr: 0.55 + 0.1 * S(ph * 6.5), tc: -0.2, ear: -0.15 * surge, tail: 0.6, hr: -0.05 }; },
    lie: (ph) => ({ lk: 0.22, hr: 0.28, tr: 0, tc: 0.05 + S(ph * 0.6) * 0.04, ear: -0.12, by: S(ph * 1.6) * 2, tail: -0.3 }),
    sad: (ph) => ({ hr: 0.16, tc: 0.08, ear: -0.12, by: 3 + S(ph * 1.6) * 2, tail: -0.2 }),
    raise: (ph) => ({ tr: 1, tc: -0.65 + S(ph * 3) * 0.08, hr: -0.15, ear: S(ph * 4) * 0.12, by: -2 }),
    lift: (ph) => ({ tr: 1, tc: -0.25, hr: -0.18, ear: 0.1, br: -0.05, l0: 0.15, l2: -0.1, by: -3 + S(ph * 5) * 2 }),
    stumble: (ph) => { const k = Math.exp(-ph * 4); return { br: -0.12 * k, jx: -26 * k, by: 6 * k, l0: 0.3 * k, tr: 0.3 * k }; },
    shake: (ph) => ({ hr: S(ph * 16) * 0.1, ear: S(ph * 16) * 0.2, tc: 0.2 }),
    nod: (ph) => ({ hr: Math.max(0, S(ph * 9)) * 0.12, tc: 0.3 }),
  },
  geo(st, p) {
    const a = st.age, hk = lerp(1.38, 1, a);
    const rx = lerp(130, 195, a), ry = lerp(100, 132, a), legL = lerp(95, 150, a) * p.lk, legW = lerp(48, 62, a);
    const bodyY = -legL - ry * 0.55 + p.by;
    const hr = 92 * hk * lerp(0.95, 1, a);
    const head = [rx * 0.8, bodyY - ry * 0.38 + p.hr * 70];
    // trunk
    const n = 7, L = lerp(120, 200, a) / n, ang = [], wid = [];
    let a0 = lerp(1.38, -0.95, p.tr) + p.hr * 0.6;
    for (let i = 0; i < n; i++) { ang.push(a0 - i * (p.tc * 0.2 + p.tr * 0.12) + S(i * 0.7 + p.ts * 6) * p.ts * 0.3); wid.push(lerp(legW * 0.9, legW * 0.42, i / n)); }
    wid.push(legW * 0.4);
    const tb = [head[0] + hr * 0.72, head[1] + hr * 0.3];
    const trunk = chain(tb[0], tb[1], ang, ang.map(() => L));
    return { rx, ry, legL, legW, bodyY, hr, head, trunk, wid, eye: [head[0] + hr * 0.3, head[1] - hr * 0.22] };
  },
  anchors(st, p, g) {
    const tip = g.trunk[g.trunk.length - 1];
    return { head: [g.head[0], g.head[1] - g.hr], top: [0, g.bodyY - g.ry - 10], trunk: tip, backFoot: [-g.rx * 0.5 + p.jx, -18], frontFoot: [g.rx * 0.5, -18], center: [0, g.bodyY], eye: g.eye };
  },
  draw(ctx, st, p, g, t) {
    const col = st.color, dk = shade(col, -0.13), ol = shade(col, -0.45), legC = shade(col, -0.08);
    ctx.translate(p.jx, 0);
    const hip = g.bodyY + g.ry * 0.35;
    const leg = (x, aDeg, c) => {
      const L = g.legL + g.ry * 0.25, fx = x + S(aDeg) * L, fy = hip + C(aDeg) * L;
      limb(ctx, [[x, hip], [fx, Math.min(fy, -g.legW * 0.3)]], g.legW, c, ol);
      for (let k = -1; k <= 1; k++) ellipse(ctx, fx + g.legW * 0.32 + k * 1, Math.min(fy, -g.legW * 0.3) + g.legW * 0.32 - Math.abs(k) * 3, g.legW * 0.1, g.legW * 0.08, '#EDE6D8', false);
    };
    // far legs, tail
    leg(-g.rx * 0.45 + 16, p.l1, dk); leg(g.rx * 0.5 + 16, p.l2, dk);
    const tb = [-g.rx * 0.96, g.bodyY - g.ry * 0.15];
    const tp = chain(tb[0], tb[1], [2.0 + p.tail * 0.5, 1.75 + p.tail, 1.6 + p.tail * 1.2], [24, 22, 18].map(v => v * lerp(0.7, 1, st.age)));
    limb(ctx, tp, 7, col, ol, 3); ellipse(ctx, tp[3][0], tp[3][1] + 6, 7, 11, ol, false);
    leg(-g.rx * 0.5, p.l3, legC); leg(g.rx * 0.45, p.l0, legC);
    // body
    ctx.save(); ctx.translate(0, g.bodyY); ctx.rotate(p.br);
    ellipse(ctx, 0, 0, g.rx, g.ry, col, ol, OL + 1);
    ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, g.rx, g.ry, 0, 0, PI * 2); ctx.clip();
    ellipse(ctx, -g.rx * 0.1, g.ry * 0.95, g.rx * 1.05, g.ry * 0.45, dk, false); ctx.restore();
    ctx.restore();
    // trunk (behind head)
    limb(ctx, g.trunk, g.wid, col, ol, OL);
    const tip = g.trunk[g.trunk.length - 1];
    ellipse(ctx, tip[0], tip[1], g.wid[g.wid.length - 1] * 0.55, g.wid[g.wid.length - 1] * 0.45, shade(col, -0.2), ol, 3);
    // head
    circle(ctx, g.head[0], g.head[1], g.hr, col, ol, OL + 1);
    // tusk (adult)
    if (st.age > 0.6) { ctx.globalAlpha *= clamp((st.age - 0.6) * 3); shape(ctx, c => { const x = g.head[0] + g.hr * 0.55, y = g.head[1] + g.hr * 0.62; c.moveTo(x, y); c.quadraticCurveTo(x + 34, y + 14, x + 46, y - 8); c.quadraticCurveTo(x + 28, y + 4, x + 6, y - 10); c.closePath(); }, '#F4EEDF', '#9C9384', 3); ctx.globalAlpha = st.alpha * st.appear; }
    mouth(ctx, g.head[0] + g.hr * 0.42, g.head[1] + g.hr * 0.55, g.hr * 0.34, st.expr, st.talk, ol);
    // ear (over head back)
    ctx.save(); ctx.translate(g.head[0] - g.hr * 0.42, g.head[1] + g.hr * 0.05); ctx.rotate(p.ear - 0.08);
    ellipse(ctx, -g.hr * 0.12, 0, g.hr * 0.62, g.hr * 0.86, mixc(col, '#7f8fa3', 0.4), ol, OL);
    ellipse(ctx, -g.hr * 0.08, g.hr * 0.05, g.hr * 0.42, g.hr * 0.64, '#E4AEB0', false);
    ctx.restore();
    // cheek + eye
    ellipse(ctx, g.head[0] + g.hr * 0.5, g.head[1] + g.hr * 0.25, g.hr * 0.16, g.hr * 0.1, rgba('#F08A8A', 0.45), false);
    eye(ctx, g.eye[0], g.eye[1], g.hr * lerp(0.19, 0.15, st.age), { expr: st.expr, look: st.look, blink: st.blink, skin: col, ol: '#2b2f38' });
  },
};

// ───────────────────────────── HUMAN (stick figure, black round head) ─────────────────────────────
const HU_IDLE = { lean: 0, by: 0, la: 0, lb: 0, ka: 0, kb: 0, au: 0.12, al: 0.05, bu: -0.1, bl: 0.05, hd: 0, sit: 0, jx: 0 };
TYPES.human = {
  defaults: { color: '#F2F2F2', age: 1, expr: 'neutral', hat: null, legs: '#26262c' },
  idle: HU_IDLE,
  poses: {
    idle: (ph) => ({ by: S(ph * 2.4) * 1.6, au: 0.12 + S(ph * 1.3) * 0.04, bu: -0.1 - S(ph * 1.3) * 0.04, hd: S(ph * 0.8) * 0.03 }),
    walk: (ph, d, o) => { const f = 2 * PI * 1.8 * (o.speed || 1) * ph, a = 0.42; return { la: S(f) * a, lb: -S(f) * a, ka: Math.max(0, -S(f)) * 0.5, kb: Math.max(0, S(f)) * 0.5, au: -S(f) * 0.45, bu: S(f) * 0.45, al: 0.25, bl: 0.25, by: -Math.abs(C(f)) * 5, lean: 0.05 }; },
    run: (ph, d, o) => { const f = 2 * PI * 2.6 * (o.speed || 1) * ph, a = 0.75; return { la: S(f) * a, lb: -S(f) * a, ka: Math.max(0, -S(f)) * 1.1, kb: Math.max(0, S(f)) * 1.1, au: -S(f) * 0.9, bu: S(f) * 0.9, al: 1.3, bl: 1.3, by: -Math.abs(C(f)) * 12, lean: 0.2 }; },
    point: (ph) => ({ au: 1.95 + S(ph * 3) * 0.03, al: 0, bu: -0.1, hd: -0.06, lean: 0.03 }),
    talk: (ph) => ({ au: 0.7 + S(ph * 5) * 0.25, al: 0.9 + S(ph * 4) * 0.2, hd: S(ph * 3.3) * 0.05, by: S(ph * 2.4) * 1.5 }),
    shrug: (ph) => ({ au: 0.7, al: -1.2, bu: -0.7, bl: 1.2, hd: 0.15 + S(ph * 2) * 0.03, by: -3 }),
    pull: (ph, d, o) => { const s = 0.65 + 0.35 * S(ph * 6.5); return { lean: 0.42 * s, la: 0.65 * s, ka: 0.9 * s, lb: -0.55 * s, kb: 0, au: 1.35, al: 0.2, bu: 1.2, bl: 0.3, jx: S(ph * 30) * 2.5 * s, by: 10 * s, hd: -0.1 }; },
    sit: (ph) => ({ sit: 1, la: 1.45, lb: 1.35, ka: 1.3, kb: 1.2, au: 0.4, al: 0.6, bu: 0.3, bl: 0.6, hd: 0.32 + S(ph * 1.2) * 0.03, lean: 0.12, by: S(ph * 2) * 1.2 }),
    sad: (ph) => ({ hd: 0.38, lean: 0.07, by: 4 + S(ph * 2) * 1.2, au: 0.02, bu: -0.02 }),
    flinch: (ph) => { const k = Math.min(1, ph * 8) * Math.max(0.55, Math.exp(-ph * 1.5)); return { lean: -0.22 * k, au: 2.3 * k, al: 1.2 * k, bu: 2.0 * k, bl: 1.1 * k, hd: -0.12 * k, jx: -10 * k, lb: -0.2 * k }; },
    cheer: (ph) => ({ au: 2.75 + S(ph * 8) * 0.12, al: 0.1, bu: 2.6 - S(ph * 8) * 0.12, bl: 0.1, by: -Math.abs(S(ph * 6)) * 22, hd: -0.12 }),
    lookUp: (ph) => ({ hd: -0.3, by: S(ph * 2.4) * 1.5 }),
    hammer: (ph) => { const sw = Math.abs(S(ph * 7)); return { lean: 0.38, au: 0.5 + sw * 1.9, al: 0.3, bu: 0.6, bl: 0.5, la: 0.35, ka: 0.6, lb: -0.25, by: 10, hd: 0.2 }; },
    crouch: (ph) => ({ lean: 0.3, la: 0.9, ka: 1.6, lb: 0.3, kb: 1.4, by: 0, au: 0.9, al: 0.2, hd: 0.25 }),
    stride: (ph, d, o) => TYPES.human.poses.walk(ph, d, { speed: 1.25 }),
  },
  geo(st, p) {
    const a = st.age;
    const legL = lerp(62, 96, a), bodyH = lerp(70, 104, a), hr = lerp(40, 37, a), bw = lerp(50, 58, a);
    const hipY = -legL * (1 - p.sit * 0.82) + p.by;
    const shY = hipY - bodyH * 0.9;
    const head = [S(p.lean) * (bodyH + hr) + S(p.hd) * 6, shY - hr * 0.95 + Math.abs(p.hd) * 6];
    return { legL, bodyH, hr, bw, hipY, shY, head };
  },
  anchors(st, p, g) {
    const hand = [S(p.lean) * g.bodyH * 0.8 + S(p.au) * 50 + S(p.au + p.al) * 42, g.shY + 18 + C(p.au) * 50 + C(p.au + p.al) * 42];
    return { head: [g.head[0], g.head[1] - g.hr], top: [g.head[0], g.head[1] - g.hr - 10], hand, backFoot: [-10, -8], frontFoot: [10, -8], center: [0, (g.hipY + g.shY) / 2], eye: g.head };
  },
  draw(ctx, st, p, g, t) {
    const col = st.color, ol = shade(col, -0.45), lc = st.legs;
    ctx.translate(p.jx, 0);
    const leg = (x, a, k) => {
      const kx = x + S(a) * g.legL * 0.52, ky = g.hipY + C(a) * g.legL * 0.52;
      const fx = kx + S(a - k) * g.legL * 0.5, fy = Math.min(ky + C(a - k) * g.legL * 0.5, -2);
      limb(ctx, [[x, g.hipY], [kx, ky], [fx, fy]], 13, lc, shade(lc, -0.4), 2);
      ellipse(ctx, fx + 7, fy + 1, 13, 6, lc, false);
    };
    const arm = (u, l, c) => {
      const sx = S(p.lean) * g.bodyH * 0.8, sy = g.shY + 18;
      const ex = sx + S(u) * 48, ey = sy + C(u) * 48, hx = ex + S(u + l) * 42, hy = ey + C(u + l) * 42;
      limb(ctx, [[sx, sy], [ex, ey], [hx, hy]], 15, c, ol, 3);
      circle(ctx, hx, hy, 8.5, c, ol, 3);
    };
    leg(-6, p.lb, p.kb); arm(p.bu, p.bl, shade(col, -0.12));
    leg(6, p.la, p.ka);
    // body capsule (leans from hips)
    ctx.save(); ctx.translate(0, g.hipY + 8); ctx.rotate(p.lean);
    rrect(ctx, -g.bw / 2, -g.bodyH - 6, g.bw, g.bodyH + 12, g.bw * 0.48, col, ol, OL);
    if (st.belt) rrect(ctx, -g.bw / 2, -16, g.bw, 12, 4, st.belt, false);
    ctx.restore();
    arm(p.au, p.al, col);
    // head
    const [hx, hy] = g.head;
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(p.hd);
    circle(ctx, 0, 0, g.hr, '#1E1E24', '#0d0d10', 3);
    const lk = st.look || [0, 0];
    const ex = { expr: st.expr, look: [0, lk[1]], blink: st.blink, skin: '#1E1E24', ol: '#0d0d10', brow: false };
    const er = g.hr * 0.2, ox = 6 + lk[0] * 7;
    eye(ctx, ox - g.hr * 0.05, -g.hr * 0.12, er, { ...ex, side: -1 });
    eye(ctx, ox + g.hr * 0.48, -g.hr * 0.12, er, ex);
    if (st.talk > 0.05 || ['happy', 'sad', 'scared', 'surprised'].includes(st.expr)) mouth(ctx, ox + g.hr * 0.25, g.hr * 0.42, g.hr * 0.38, st.expr, st.talk, '#ffffff');
    if (st.hat === 'top') { rrect(ctx, -g.hr * 1.0, -g.hr * 0.95, g.hr * 2.0, 12, 6, '#1a1a1f', '#000', 2); rrect(ctx, -g.hr * 0.66, -g.hr * 2.05, g.hr * 1.32, g.hr * 1.15, 6, '#1a1a1f', '#000', 2); rrect(ctx, -g.hr * 0.66, -g.hr * 1.2, g.hr * 1.32, 11, 2, '#C8362F', false); }
    if (st.hat === 'cap') { shape(ctx, c => { c.arc(0, -g.hr * 0.35, g.hr * 0.98, PI, 0); c.lineTo(g.hr * 1.6, -g.hr * 0.3); c.lineTo(g.hr * 0.9, -g.hr * 0.25); c.closePath(); }, st.hatColor || '#2F6FD0', null, 3); }
    ctx.restore();
  },
};

// ───────────────────────────── PROPS ─────────────────────────────
TYPES.stake = {
  defaults: { color: '#8B5A2E', wobble: 0 },
  idle: {}, poses: {},
  geo: () => ({}),
  anchors: () => ({ top: [0, -58], knot: [0, -40], head: [0, -80] }),
  draw(ctx, st, p, g, t) {
    ctx.rotate(st.wobble * S(t * 30) * 0.08);
    ellipse(ctx, 0, 0, 34, 8, 'rgba(0,0,0,0.25)', false);
    rrect(ctx, -13, -72, 26, 84, 6, st.color, null, OL);
    rrect(ctx, -17, -78, 34, 14, 6, shade(st.color, 0.12), null, OL);
    ctx.strokeStyle = shade(st.color, -0.3); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-4, -60); ctx.lineTo(-2, -10); ctx.stroke();
  },
};

TYPES.tree = {
  defaults: { color: '#4F9A52', trunk: '#7A5230', roots: 0 },
  idle: { sw: 0 }, poses: { idle: ph => ({ sw: S(ph * 1.3) * 0.02 }) },
  geo: () => ({}),
  anchors: () => ({ top: [0, -330], grip: [0, -120], head: [0, -340] }),
  draw(ctx, st, p) {
    ctx.rotate(p.sw);
    if (st.roots > 0) { ctx.globalAlpha *= st.roots; limb(ctx, [[0, 0], [-30, 22], [-52, 30]], 10, st.trunk); limb(ctx, [[0, 0], [26, 24], [48, 26]], 10, st.trunk); limb(ctx, [[0, 0], [4, 30]], 10, st.trunk); ctx.globalAlpha = st.alpha * st.appear; }
    shape(ctx, c => { c.moveTo(-22, 0); c.lineTo(-14, -200); c.lineTo(14, -200); c.lineTo(22, 0); c.closePath(); }, st.trunk, null, OL);
    const g = st.color;
    for (const [x, y, r, k] of [[-62, -230, 70, -0.08], [62, -235, 72, -0.08], [0, -300, 88, 0], [-30, -250, 60, 0.06], [35, -260, 58, 0.06]]) circle(ctx, x, y, r, shade(g, k), shade(g, -0.35), OL);
  },
};

// Rope between two entity anchors. tension 0 (slack) … 1 (taut, vibrating). snap = time it breaks.
TYPES.rope = {
  defaults: { color: '#CFAE72', tension: 0, snap: null, from: null, to: null },
  idle: {}, poses: {}, geo: () => ({}), anchors: () => ({}),
  world: true,
  draw(ctx, st, p, g, t, A) {
    const a = A(st.from), b = A(st.to); if (!a || !b) return;
    const ol = shade(st.color, -0.45);
    const tight = st.tension, vib = tight > 0.6 ? S(t * 60) * 3 * tight : 0;
    const sag = lerp(70, 2, tight);
    const RW = st.width || 9; const draw = (pts) => { limb(ctx, pts, RW, st.color, ol, RW > 5 ? 3 : 1.5); };
    const curve = (p0, p1, sg, n = 14) => Array.from({ length: n + 1 }, (_, i) => { const k = i / n; return [lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k) + S(k * PI) * sg + S(k * PI) * vib]; });
    if (st.snap == null || t < st.snap) { draw(curve(a, b, sag)); if (!st.noKnots) { circle(ctx, a[0], a[1], RW, st.color, ol, 3); circle(ctx, b[0], b[1], RW, st.color, ol, 3); } return; }
    const k = clamp((t - st.snap) / 0.6), mid = [lerp(a[0], b[0], 0.5), lerp(a[1], b[1], 0.5)];
    for (const [anc, dir] of [[a, -1], [b, 1]]) {
      const kk = clamp((t - st.snap) / 0.35, 0, 1);
      const end = [anc[0] + (mid[0] - anc[0]) * lerp(1, 0.55, kk) + S(t * 14 + dir) * 10 * (1 - k), Math.min(lerp(mid[1], FLOOR - 6, ease_out(k)), FLOOR - 6)];
      draw(curve(anc, end, 10 * k, 8));
      // frayed end
      ctx.strokeStyle = ol; ctx.lineWidth = 2; for (let i = -1; i <= 1; i++) { ctx.beginPath(); ctx.moveTo(end[0], end[1]); ctx.lineTo(end[0] + i * 7, end[1] + 10); ctx.stroke(); }
      circle(ctx, anc[0], anc[1], 9, st.color, ol, 3);
    }
  },
};

export function idlePose(type) { return { ...(TYPES[type].idle || {}) }; }
