// fable2d — more cast: dog, extra human poses, yard / symbolic props, invisible anchor points.
import { lerp, clamp, shade, mixc, rgba, FLOOR } from './core.js';
import { ellipse, circle, rrect, limb, chain, eye, mouth, shape, glow, text, OL } from './draw.js';
import { TYPES } from './actors.js';

const S = Math.sin, C = Math.cos, PI = Math.PI;

// ───────────────────────────── DOG (side view, facing right) ─────────────────────────────
TYPES.dog = {
  defaults: { color: '#C98A4B', ear: '#7E4F2A', collar: '#C8362F', expr: 'neutral' },
  idle: { by: 0, br: 0, l0: 0, l1: 0, l2: 0, l3: 0, lkf: 1, lkb: 1, hd: 0, tail: 0.3, wag: 0, ear: 0, mo: 0, jx: 0 },
  poses: {
    idle: (ph) => ({ by: S(ph * 2.6) * 1.5, tail: 0.25 + S(ph * 1.1) * 0.1, wag: 0.15, ear: S(ph * 1.7) * 0.05, hd: S(ph * 0.8) * 0.04 }),
    walk: (ph, d, o) => { const f = 2 * PI * 2.0 * (o.speed || 1) * ph, a = 0.45; return { l0: S(f) * a, l3: S(f) * a, l1: -S(f) * a, l2: -S(f) * a, by: -Math.abs(S(f)) * 4, tail: 0.3, wag: 0.4, ear: S(f) * 0.15, hd: S(f) * 0.03 }; },
    run: (ph, d, o) => { const f = 2 * PI * 3.2 * ph, a = 0.8; return { l0: S(f) * a, l1: S(f + 0.6) * a, l2: -S(f) * a, l3: -S(f + 0.6) * a, by: -Math.abs(S(f)) * 12, br: S(f) * 0.08, tail: 0.6, ear: -0.5 + S(f) * 0.2, hd: -0.05 }; },
    sit: (ph) => ({ br: -0.42, by: 6, lkb: 0.35, l2: 0.6, l3: 0.6, l0: -0.05, l1: -0.05, hd: 0.2 + S(ph * 0.9) * 0.03, tail: -0.2, wag: 0.12 }),
    lie: (ph) => ({ lkf: 0.25, lkb: 0.25, l0: 1.3, l1: 1.3, l2: -1.0, l3: -1.0, by: 2 + S(ph * 1.8) * 1.2, hd: 0.5, tail: -0.6, ear: 0.2 }),
    cower: (ph) => ({ lkf: 0.6, lkb: 0.5, br: 0.1, by: 4, hd: 0.45, tail: -1, ear: 0.6, jx: S(ph * 40) * 2.2, l0: 0.2, l2: -0.3 }),
    bark: (ph) => { const b = Math.max(0, S(ph * 9)); return { hd: -0.28 - b * 0.12, mo: b, l0: 0.35, l1: 0.3, l2: -0.3, l3: -0.25, br: -0.05 - b * 0.04, tail: 0.9, wag: 0, ear: -0.35, by: -b * 3, jx: b * 4 }; },
    guard: (ph) => ({ hd: -0.12, l0: 0.3, l1: 0.25, l2: -0.35, l3: -0.3, tail: 0.85, wag: 0, ear: -0.4, by: 2, mo: Math.max(0, S(ph * 3)) * 0.2 }),
    sniff: (ph) => ({ hd: 0.85 + S(ph * 12) * 0.05, br: 0.12, l0: -0.1, tail: 0.1, wag: 0.1, ear: 0.3 }),
    lookUp: (ph) => ({ hd: -0.45, tail: 0.2 + S(ph * 6) * 0.3 * 0, wag: 0.2, ear: 0.1, by: S(ph * 2.4) * 1.5 }),
    wag: (ph) => ({ hd: -0.2, tail: 0.9, wag: 1, ear: S(ph * 6) * 0.15, by: Math.abs(S(ph * 6)) * -3 }),
    whimper: (ph) => ({ hd: 0.4 + S(ph * 5) * 0.04, tail: -0.9, ear: 0.6, lkf: 0.8, lkb: 0.8, by: 3 + S(ph * 2) * 1, jx: S(ph * 25) * 1 }),
  },
  geo(st, p) {
    const legLf = 50 * p.lkf, legLb = 50 * p.lkb, bodyY = -Math.max(legLf, legLb) * 0.5 - Math.min(legLf, legLb) * 0.5 - 34 + p.by;
    const neck = [58, bodyY - 20];
    const head = [neck[0] + 20 * C(p.hd) + 26 * S(p.hd) * 0.4 + 6, neck[1] - 28 * C(p.hd) + 30 * S(p.hd)];
    return { legLf, legLb, bodyY, neck, head, hr: 34 };
  },
  anchors(st, p, g) { return { head: [g.head[0], g.head[1] - g.hr], top: [g.head[0], g.head[1] - g.hr - 12], center: [0, g.bodyY], eye: [g.head[0] + 10, g.head[1] - 8], mouth: [g.head[0] + 46, g.head[1] + 10], neck: [g.neck[0] - 6, g.neck[1] + 10], backFoot: [-40, -6], frontFoot: [44, -6] }; },
  draw(ctx, st, p, g, t) {
    const col = st.color, ol = shade(col, -0.45), dk = shade(col, -0.14), lt = shade(col, 0.35);
    ctx.translate(p.jx, 0);
    const hipY = g.bodyY + 14;
    const leg = (x, a, L, c) => { const fx = x + S(a) * L, fy = Math.min(hipY + C(a) * L, -6); limb(ctx, [[x, hipY], [fx, fy]], 17, c, ol, 3); ellipse(ctx, fx + 6, fy + 1, 12, 7, c, ol, 3); };
    // tail
    const tw = p.wag * S(t * 18) * 0.45;
    const th = lerp(2.6, 4.25, (clamp(p.tail, -1, 1) + 1) / 2) + tw;
    const tp = chain(-68, g.bodyY - 10, [th, th + 0.25, th + 0.45], [20, 18, 15]);
    limb(ctx, tp, [11, 9, 7, 5], col, ol, 3);
    // far legs
    leg(-40 + 10, p.l1, g.legLb + 10, dk); leg(44 + 10, p.l2, g.legLf + 10, dk);
    leg(-40, p.l3, g.legLb + 10, col); leg(44, p.l0, g.legLf + 10, col);
    // body
    ctx.save(); ctx.translate(0, g.bodyY); ctx.rotate(p.br);
    ellipse(ctx, 0, 0, 74, 36, col, ol, OL);
    ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, 74, 36, 0, 0, PI * 2); ctx.clip(); ellipse(ctx, 8, 30, 60, 16, lt, false); ctx.restore();
    ctx.restore();
    // neck + collar
    limb(ctx, [[46, g.bodyY - 6], g.neck, [g.head[0] - 8, g.head[1] + 8]], 34, col, ol, OL);
    limb(ctx, [[g.neck[0] - 12, g.neck[1] + 6], [g.neck[0] + 12, g.neck[1] - 4]], 9, st.collar, shade(st.collar, -0.4), 2);
    circle(ctx, g.neck[0] + 4, g.neck[1] + 10, 6, '#E8C24A', '#8a6a1a', 2);
    // head
    const [hx, hy] = g.head;
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(p.hd * 0.6);
    circle(ctx, 0, 0, g.hr, col, ol, OL);
    // snout + jaw
    const mo = Math.max(p.mo, st.talk || 0);
    shape(ctx, c => { c.moveTo(14, 2); c.quadraticCurveTo(52, 2, 54, 14 + mo * 4); c.quadraticCurveTo(52, 22 + mo * 10, 22, 22 + mo * 12); c.closePath(); }, lt, ol, OL);
    if (mo > 0.05) ellipse(ctx, 36, 18 + mo * 8, 13, 3 + mo * 6, '#6b1f24', ol, 2);
    ellipse(ctx, 54, 6, 8, 6, '#2a1d1a', false);
    // eye
    eye(ctx, 12, -8, 8.5, { expr: st.expr, look: st.look, blink: st.blink, skin: col, ol: '#2a1d1a' });
    // floppy ear
    ctx.save(); ctx.translate(-10, -22); ctx.rotate(0.35 + p.ear);
    shape(ctx, c => { c.moveTo(-6, 0); c.quadraticCurveTo(-26, 26, -16, 52); c.quadraticCurveTo(-4, 58, 4, 44); c.quadraticCurveTo(10, 18, 8, 0); c.closePath(); }, st.ear, shade(st.ear, -0.4), OL);
    ctx.restore();
    ctx.restore();
  },
};

// ───────────────────────────── extra human poses ─────────────────────────────
Object.assign(TYPES.human.poses, {
  shout: (ph) => ({ lean: 0.16 + Math.max(0, S(ph * 7)) * 0.05, au: 1.75 + S(ph * 7) * 0.25, al: 0.15, bu: 0.3, bl: 0.9, hd: -0.12, jx: S(ph * 7) * 2 }),
  shield: (ph) => ({ au: 1.45, al: 0.05, bu: 1.25, bl: 0.05, lean: -0.03, la: 0.2, lb: -0.2, by: S(ph * 2.4) * 1.5, hd: S(ph * 1.2) * 0.03 }),
  think: (ph) => ({ au: 0.9, al: 2.0, bu: 0.3, bl: 1.3, hd: 0.08 + S(ph * 1.2) * 0.05, by: S(ph * 2.4) * 1.2 }),
  cross: (ph) => ({ au: 0.95, al: 1.9, bu: 0.85, bl: 1.95, hd: -0.05 + S(ph * 1) * 0.02, by: S(ph * 2.2) * 1.2 }),
  kick: (ph) => { const k = Math.sin(clamp(ph / 0.5) * PI); return { la: 1.2 * k, ka: 0.3 * (1 - k), lean: -0.12 * k, au: 0.5, bu: -0.5 }; },
  cling: (ph) => ({ lean: 0.18, au: 1.4, al: 0.6, bu: 1.3, bl: 0.7, hd: 0.15, by: 4 + S(ph * 2) * 1.5, jx: S(ph * 20) * 1 }),
  reach: (ph) => ({ au: 1.65 + S(ph * 2) * 0.05, al: 0, lean: 0.12, la: 0.25, lb: -0.25, hd: -0.05 }),
  tiny: (ph) => ({ lean: 0.1, hd: 0.35, au: 0.6, al: 1.6, bu: 0.5, bl: 1.6, by: 8 }),
});

// ───────────────────────────── props ─────────────────────────────
TYPES.point = { defaults: {}, idle: {}, poses: {}, geo: () => ({}), anchors: () => ({ head: [0, 0], top: [0, 0], center: [0, 0] }), draw() {} };

TYPES.doghouse = {
  defaults: { color: '#8F4E36', roof: '#4E3A33' }, idle: {}, poses: {}, geo: () => ({}),
  anchors: () => ({ top: [0, -200], door: [0, -40], head: [0, -210] }),
  draw(ctx, st) {
    ellipse(ctx, 0, 2, 130, 12, 'rgba(0,0,0,0.25)', false);
    rrect(ctx, -110, -150, 220, 150, 6, st.color, null, OL);
    for (let y = -125; y < 0; y += 28) { ctx.strokeStyle = shade(st.color, -0.25); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-108, y); ctx.lineTo(108, y); ctx.stroke(); }
    shape(ctx, c => { c.moveTo(-135, -140); c.lineTo(0, -225); c.lineTo(135, -140); c.lineTo(122, -128); c.lineTo(0, -205); c.lineTo(-122, -128); c.closePath(); }, st.roof, null, OL);
    shape(ctx, c => { c.moveTo(-48, 0); c.lineTo(-48, -70); c.arc(0, -70, 48, PI, 0); c.lineTo(48, 0); c.closePath(); }, '#1d1512', '#120c0a', OL);
    // broken board
    rrect(ctx, 62, -105, 40, 10, 2, shade(st.color, -0.15), null, 2);
  },
};

TYPES.bowl = {
  defaults: { color: '#B8C4CF', full: 0 }, idle: {}, poses: {}, geo: () => ({}),
  anchors: () => ({ top: [0, -60], head: [0, -70], center: [0, -20] }),
  draw(ctx, st) {
    ellipse(ctx, 0, 0, 52, 8, 'rgba(0,0,0,0.25)', false);
    if (st.full > 0) for (let i = 0; i < 7; i++) circle(ctx, -28 + i * 9.5, -30 - (i % 2) * 6 - st.full * 6, 9, '#9C6A3A', '#5d3a1d', 2);
    shape(ctx, c => { c.moveTo(-50, -32); c.lineTo(50, -32); c.lineTo(38, 0); c.lineTo(-38, 0); c.closePath(); }, st.color, null, OL);
    ellipse(ctx, 0, -32, 50, 9, shade(st.color, -0.3), null, 3);
    text(ctx, 'DOG', 0, -14, { size: 16, color: shade(st.color, -0.45), outline: 0, shadow: false });
  },
};

TYPES.fence = {
  defaults: { color: '#9A7550', w: 320, h: 170 }, idle: {}, poses: {}, geo: () => ({}), anchors: () => ({}),
  draw(ctx, st) {
    const n = Math.round(st.w / 46);
    rrect(ctx, -10, -st.h * 0.72, st.w + 20, 16, 3, shade(st.color, -0.12), null, 3);
    rrect(ctx, -10, -st.h * 0.3, st.w + 20, 16, 3, shade(st.color, -0.12), null, 3);
    for (let i = 0; i < n; i++) {
      const x = i * 46, hh = st.h + (i % 3) * 8;
      shape(ctx, c => { c.moveTo(x, 0); c.lineTo(x, -hh + 14); c.lineTo(x + 19, -hh); c.lineTo(x + 38, -hh + 14); c.lineTo(x + 38, 0); c.closePath(); }, st.color, null, OL);
    }
  },
};

// symbolic door: dark (familiar pain) or bright (freedom); `light` 0..1 opens/brightens it
TYPES.door = {
  defaults: { color: '#3a2a2a', light: 0, glowColor: '#FFE7A6', label: '', labelColor: '#C9302C' }, idle: {}, poses: {}, geo: () => ({}),
  anchors: () => ({ top: [0, -330], center: [0, -150], head: [0, -340] }),
  draw(ctx, st, p, g, t) {
    if (st.light > 0) glow(ctx, 0, -150, 320 * (0.8 + 0.2 * st.light), st.glowColor, 0.45 * st.light);
    rrect(ctx, -92, -300, 184, 300, 10, shade(st.color, -0.2), null, OL);
    const inner = st.light > 0 ? mixc('#2a2420', st.glowColor, st.light) : '#120d0d';
    rrect(ctx, -76, -284, 152, 284, 8, inner, '#000', 3);
    if (st.light > 0) { ctx.globalAlpha *= st.light * 0.6; for (let i = 0; i < 5; i++) { ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.beginPath(); ctx.moveTo(-60 + i * 30, -280); ctx.lineTo(-40 + i * 30, -280); ctx.lineTo(-10 + i * 45, 0); ctx.lineTo(-40 + i * 45, 0); ctx.fill(); } ctx.globalAlpha /= st.light * 0.6 || 1; }
    circle(ctx, 52, -140, 8, '#D9B44A', '#6b5418', 2);
    if (st.label) {
      ctx.font = '800 30px Poppins'; const w = ctx.measureText(st.label).width + 34;
      rrect(ctx, -w / 2, -360, w, 48, 8, st.labelColor, shade(st.labelColor, -0.4), 3);
      text(ctx, st.label, 0, -334, { size: 30, color: '#fff', outline: 0, shadow: false });
    }
  },
};
