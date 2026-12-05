// 2D flat-cartoon page: same window API as the 3D engine (setupShot / renderAt / grab / engineReady), same
// shot specs, camera paths and actor positions, drawn with Canvas2D in the style of the reference videos.
import { W, H, INK, FONT, clamp, lerp, smooth, easeOutBack, rng, shade, Cam, Scene, billboard, groundDecal, drawBox, fitText } from './core2d.js';
import { drawCharacter, drawCat } from './chars2d.js';
import { buildSet, worldProp } from './sets2d.js';
import { look2d } from './cast2d.js';

const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
const INTERIOR = new Set(['maternite', 'fenetre_nuit', 'salon_fete', 'classe', 'cuisine', 'caisse', 'entree', 'bar', 'mairie', 'cantine', 'examen', 'phone2', 'insert']);
const ACTION_FACE = {
  idle: 'neutral', talk: 'neutral', walk: 'neutral', run: 'neutral', cry: 'cry', sad: 'sad', shocked: 'shocked', angry: 'angry', scared: 'scared', jump: 'joy',
  celebrate: 'joy', dance: 'joy', wave: 'happy', point: 'neutral', think: 'think', phone: 'neutral', text: 'neutral', hug: 'happy', punch: 'angry', push: 'angry',
  fall: 'shocked', lie: 'tired', sleep: 'sleep', sit: 'neutral', sit_work: 'think', sit_sad: 'sad', sit_talk: 'neutral', eat: 'happy', laugh: 'joy', look_around: 'scared',
  dig: 'neutral', hold_up: 'neutral', carry_armful: 'happy', point_cam: 'happy', look_down: 'neutral', carry: 'neutral', kneel: 'sad', sneak: 'smug', give: 'happy',
};
const TALKING = new Set(['talk', 'sit_talk', 'phone', 'laugh', 'scream']);
const EMO = { happy: 'happy', joy: 'joy', neutral: 'neutral', proud: 'smug', smug: 'smug', excited: 'joy', bored: 'tired', confused: 'think', tired: 'tired', disgust: 'angry', surprised: 'shocked' };
const PASTEL = ['#ff8a80', '#ffd23f', '#7bd389', '#64b5f6', '#b39ddb', '#ffab76', '#f48fb1'];
let S = null;
const cam = new Cam();
const noise = (t, s) => Math.sin(t * 1.3 + s) * 0.5 + Math.sin(t * 2.7 + s * 1.7) * 0.3 + Math.sin(t * 5.1 + s * 0.3) * 0.2;
const hash = (s) => { let h = 0; for (const c of String(s)) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h); };

function placeActors(spec) {
  const n = spec.actors.filter(a => !a.extra).length;
  return spec.actors.map((a, i) => {
    let x = 0, z = 0, ry = 0;
    if (n === 2 && spec.close) { x = i === 0 ? -1.35 : 1.35; ry = i === 0 ? 1.25 : -1.25; }
    else if (n === 2) { x = i === 0 ? -2 : 2; ry = i === 0 ? 0.75 : -0.75; }
    else if (n >= 3) { const span = Math.min(3.2, 10 / n); x = (i - (n - 1) / 2) * span; z = -Math.abs(i - (n - 1) / 2) * 0.8; ry = -(i - (n - 1) / 2) * 0.25; }
    if (a.pos) { x = a.pos[0]; z = a.pos[1]; }
    if (a.facing !== undefined) ry = a.facing;
    return { x, z, ry };
  });
}
// a seat already exists under a sitting actor (sofa, bench, chair) -> no stool needed
function hasSeat(spec, x, z) {
  const o = spec.envOpts || {};
  if (spec.env === 'cantine') return true;
  if (o.sofa && spec.env === 'salon_fete' && z < -1.5) return true;
  if (o.pupils && (spec.env === 'classe') && z > 4) return true;
  if (spec.env === 'cuisine' && o.table !== false) { const tz = o.tableZ ?? 2.2; if (Math.abs(Math.abs(x) - 6.5) < 1.6 && Math.abs(z - tz) < 1.8) return true; }
  if (spec.env === 'piscine' && o.lounger && Math.abs(x) < 2.5 && Math.abs(z + 2) < 4) return true;
  for (const wp of spec.worldProps || []) if ((wp.kind === 'chair' || wp.kind === 'sofa') && Math.hypot((wp.pos?.[0] ?? 0) - x, (wp.pos?.[1] ?? 0) - z) < 2.2) return true;
  return false;
}

window.setupShot = async function setupShot(spec, cast) {
  await document.fonts.ready;
  spec = JSON.parse(JSON.stringify(spec)); cast = cast || {};
  const night = (spec.time || 'day') === 'night';
  const scene = new Scene();
  const b = buildSet(scene, spec.env, night, spec.envOpts || {});
  for (const wp of spec.worldProps || []) worldProp(b, wp);
  const r = rng('shot|' + (spec.parentId || spec.id));
  const places = placeActors(spec);
  const actors = [];
  spec.actors = spec.actors || [];
  spec.actors.forEach((a, i) => {
    const app = look2d(a.id, cast[a.id]);
    const sc = (a.scale || 1) * (app.scale || 1);
    const A = { spec: a, app, sc, base: places[i], phase: r() * 6.28, action: a.action || 'idle', head: null };
    if (A.action.startsWith('sit') && !hasSeat(spec, A.base.x, A.base.z)) {
      const { x, z } = A.base; const sw = 2.2 * Math.max(0.8, sc), sz = z - 0.4;
      scene.add([x, 1, sz], (c, cm) => { for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) drawBox(c, cm, x + dx * sw * 0.36, 0, sz + dz * sw * 0.36, 0.28, 1.75, 0.28, '#8a5a34'); drawBox(c, cm, x, 1.75, sz, sw, 0.3, sw, '#c08a52'); }, 0.2);
    }
    scene.add((t) => { const p = A.pos || [A.base.x, 0, A.base.z]; return [p[0], p[1] + 2, p[2]]; }, (c, cm, t) => drawActor(A, c, cm), A.action === 'lie' ? 0.5 : 0);
    actors.push(A);
  });
  for (const pet of spec.pets || []) {
    const p = [pet.pos?.[0] ?? 3.2, pet.y || 0, pet.pos?.[1] ?? 1.5]; const ph = r() * 6;
    scene.add([p[0], p[1] + 1, p[2]], (c, cm, t) => billboard(c, cm, [p[0], p[1] + Math.abs(Math.sin(t * 6 + ph)) * 0.12, p[2]], (cc) => { const s = (pet.scale || 1) * 1.15; cc.scale(s * (Math.sin(pet.facing ?? -0.5) > 0 ? -1 : 1), s); shadow(cc, 1.0); drawCat(cc, t, pet.color || '#f0a050'); }));
  }
  S = { spec, scene, actors, night, dur: spec.duration, adur: spec.parentDur || spec.duration, toff: spec.timeOffset || 0, seed: hash(spec.parentId || spec.id) % 100, parts: makeParts(spec, r), interior: INTERIOR.has(spec.env) };
  return { ok: true };
};

function shadow(c, w) { c.fillStyle = 'rgba(40,20,20,0.18)'; c.beginPath(); c.ellipse(0, 0, w, w * 0.22, 0, 0, Math.PI * 2); c.fill(); }

// ------------------------------------------------------------------ actors --
function lerpSpec(A, v, dflt, t) {
  if (v === undefined) return dflt; if (!Array.isArray(v)) return v;
  const w = A.spec.animAt || [0, 1]; const k = smooth(clamp((t / S.adur - w[0]) / Math.max(0.01, w[1] - w[0]), 0, 1));
  return lerp(v[0], v[1], A.spec.animEase === 'pop' ? easeOutBack(k) : k);
}
function updateActor(A, t) {
  const a = A.spec; let { x, z, ry } = A.base; let y = 0;
  const act = A.action;
  if ((act === 'walk' || act === 'run' || act === 'sneak') && a.move !== 'none') {
    const speed = (a.speed ?? 1) * (act === 'run' ? 9 : act === 'walk' ? 3.6 : 2) * (S.interior ? 0.35 : 1);
    const dir = a.dir ?? ry; const d = speed * t - speed * S.adur * 0.5;
    x += Math.sin(dir) * d; z += Math.cos(dir) * d; ry = dir;
  }
  const fl = lerpSpec(A, a.float, 0, t); if (fl) y = fl + (fl > 0.5 ? Math.sin(t * 1.3 + A.phase) * 0.4 : 0);
  if (act.startsWith('sit') || act === 'drive') y += 2 - (A.app.baby ? 0.65 : 1.0) * A.sc;
  A.pos = [x, y, z]; A.ry = ry; A.t = t;
  A.hidden = a.vanishAt !== undefined && t / S.adur >= a.vanishAt;
}
function drawActor(A, c, cm) {
  if (A.hidden || !A.pos) return;
  const a = A.spec, t = A.t, [x, y, z] = A.pos;
  const emo0 = a.emotion || ACTION_FACE[A.action] || 'neutral';
  const emotion = EMO[emo0] || emo0;
  const o = { action: A.action, emotion, t, phase: A.phase, talking: a.talk ?? TALKING.has(A.action), blink: ((t + A.phase) % 3.7) < 0.12, prop: a.prop, prop2: a.prop2, backpack: a.backpack };
  const hsc = lerpSpec(A, a.head, 1, t);
  if (A.action === 'lie' || A.action === 'sleep') {
    o.action = 'idle'; o.view = 'front';
    groundDecal(c, cm, [x, 0.35, z + 0.5], (cc) => { cc.scale(A.sc, A.sc); const res = drawCharacter(cc, A.app, o); A.headLocal = res.headY; });
    const hd = A.headLocal ?? -4.75;
    A.head = [x - Math.sin(A.ry) * (-hd) * A.sc, 1.2, z + 0.5 - Math.cos(A.ry) * (-hd) * A.sc]; A.hs = A.sc;
    return;
  }
  const f = [Math.sin(A.ry), 0, Math.cos(A.ry)];
  const toC = [cm.p[0] - x, 0, cm.p[2] - z]; const L = Math.hypot(toC[0], toC[2]) || 1;
  const fd = (f[0] * toC[0] + f[2] * toC[2]) / L;
  o.view = fd < -0.25 ? 'back' : 'front';
  o.turn = clamp(f[0] * cm.r[0] + f[2] * cm.r[2], -1, 1) * (o.view === 'back' ? -1 : 1);
  const mirror = o.view === 'front' && o.turn < -0.35 && (A.action === 'point' || A.action === 'give' || A.action === 'walk');
  let res = null;
  billboard(c, cm, [x, y, z], (cc) => {
    if (y < 0.3 || A.action.startsWith('sit')) { if (y < 0.3) shadow(cc, 1.3 * A.sc); }
    cc.scale(A.sc * (mirror ? -1 : 1), A.sc);
    if (hsc !== 1) { /* bigger head: scale the whole figure around the neck is overkill; enlarge figure slightly */ cc.scale(1 + (hsc - 1) * 0.35, 1 + (hsc - 1) * 0.35); }
    res = drawCharacter(cc, A.app, o);
  });
  const hy = res ? -res.headY * A.sc : 4.7 * A.sc;
  A.head = [x, y + hy, z]; A.hs = hsc * A.sc;
}

// ------------------------------------------------------------------ overlays --
const SYM = {
  '?': (c) => txt(c, '?', '#ffd60a'), '!': (c) => txt(c, '!', '#ff3b30'), '!?': (c) => txt(c, '!?', '#ff9500', 0.8), zzz: (c) => txt(c, 'Zz', '#9fd3ff', 0.75), $: (c) => txt(c, '$', '#34c759'), note: (c) => txt(c, '♪', '#af52de', 1.1),
  heart: (c) => { c.beginPath(); c.moveTo(0, 0.45); c.bezierCurveTo(-0.95, -0.1, -0.45, -0.85, 0, -0.35); c.bezierCurveTo(0.45, -0.85, 0.95, -0.1, 0, 0.45); fs(c, '#ff2d55'); },
  sweat: (c) => { c.beginPath(); c.moveTo(0, -0.55); c.quadraticCurveTo(0.45, 0.1, 0, 0.45); c.quadraticCurveTo(-0.45, 0.1, 0, -0.55); fs(c, '#5ac8fa'); },
  anger: (c) => { c.strokeStyle = '#ff1f1f'; c.lineWidth = 0.13; c.lineCap = 'round'; for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2); c.beginPath(); c.moveTo(0.12, -0.45); c.quadraticCurveTo(0.12, -0.12, 0.45, -0.12); c.stroke(); c.restore(); } },
  idea: (c) => { c.beginPath(); c.arc(0, -0.15, 0.4, 0, 7); fs(c, '#ffe14d'); c.beginPath(); c.rect(-0.18, 0.22, 0.36, 0.25); fs(c, '#bbbbbb'); },
  star: (c) => { c.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 0.22 : 0.5, a = -Math.PI / 2 + i * Math.PI / 5; c.lineTo(r * Math.cos(a), r * Math.sin(a)); } c.closePath(); fs(c, '#ffd60a'); },
  clock: (c) => { c.beginPath(); c.arc(0, 0, 0.48, 0, 7); fs(c, '#ffffff'); c.strokeStyle = INK; c.lineWidth = 0.07; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -0.32); c.moveTo(0, 0); c.lineTo(0.22, 0.06); c.stroke(); },
};
function fs(c, fill) { c.fillStyle = fill; c.fill(); c.strokeStyle = INK; c.lineWidth = 0.07; c.lineJoin = 'round'; c.stroke(); }
function txt(c, s, col, k = 1) { c.font = `800 ${1.1 * k}px ${FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 0.14; c.strokeStyle = INK; c.lineJoin = 'round'; c.strokeText(s, 0, 0.05); c.fillStyle = col; c.fillText(s, 0, 0.05); }

function drawBubble(A, t) {
  const a = A.spec; if (!a.bubble || !A.head) return;
  const bs = a.bubbleAt ?? 0.1, k = clamp((t / S.adur - bs) / 0.12, 0, 1); if (k <= 0.01) return;
  let text = a.bubble;
  if (a.bubbleType) { const n = Math.max(1, Math.round(text.length * clamp((t / S.adur - bs) / 0.45, 0, 1))); text = text.slice(0, n); }
  const hs0 = A.hs || 1; const sz = (a.bubbleSize || 2.7) * Math.max(1, hs0 * 0.6);
  const side = a.bubbleSide ?? 0;
  const P = [A.head[0] + side * 1.6 * hs0, A.head[1] + 1.9 * hs0 + (a.bubbleDy || 0), A.head[2] + 0.5];
  const [sx, sy, z] = cam.proj(P); if (z < 0.3) return;
  const s = cam.scale(z) * easeOutBack(k);
  const w = sz * s, h = Math.max(sz * 0.25 * s, 10);
  ctx.save(); ctx.translate(sx, sy);
  const lw = Math.max(3, h * 0.07);
  ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, h * 0.45);
  ctx.moveTo(-h * 0.25, h / 2 - 1); ctx.lineTo(-h * 0.05, h / 2 + h * 0.35); ctx.lineTo(h * 0.2, h / 2 - 1);
  ctx.fillStyle = '#ffffff'; ctx.strokeStyle = INK; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); ctx.fill();
  ctx.fillStyle = '#2a2020'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const lines = text.split('|'); const fsz = fitText(ctx, lines.reduce((m, l) => l.length > m.length ? l : m, ''), w * 0.86, Math.min(h * 0.56 / lines.length * 1.1, h * 0.6), 700);
  ctx.font = `700 ${fsz}px ${FONT}`; lines.forEach((l, i) => ctx.fillText(l, 0, (i - (lines.length - 1) / 2) * fsz * 1.08 + fsz * 0.06));
  ctx.restore();
}
function drawSymbol(A, t) {
  const kind = A.spec.symbol; if (!kind || !A.head || !SYM[kind]) return;
  const pop = easeOutBack(clamp((t - 0.1) / 0.35, 0, 1)); if (pop <= 0.01) return;
  billboard(ctx, cam, [A.head[0] + 1.0 * (A.hs || 1), A.head[1] + 1.5 * (A.hs || 1) + Math.sin(t * 4) * 0.12, A.head[2]], (c) => { c.scale(1.6 * pop, 1.6 * pop); SYM[kind](c); });
}

// ------------------------------------------------------------------ particles (screen space) --
function makeParts(spec, r) {
  const ps = [];
  for (const k of spec.fx || []) {
    const n = { confetti: 90, sparkles: 26, hearts: 16, stars: 18, smoke: 10, snow: 70 }[k]; if (!n) continue;
    for (let i = 0; i < n; i++) ps.push({ k, x: r() * W, y: r() * H, v: r.range(0.6, 1.2), a: r() * 6, c: PASTEL[i % 7], s: r.range(0.7, 1.3) });
  }
  return ps;
}
function drawParts(t) {
  for (const p of S.parts) {
    ctx.save();
    if (p.k === 'confetti') { const y = (p.y + t * 420 * p.v) % (H + 60) - 30, x = p.x + Math.sin(t * 2 + p.a) * 30; ctx.translate(x, y); ctx.rotate(p.a + t * 4 * p.v); ctx.scale(1, Math.cos(t * 6 * p.v + p.a)); ctx.fillStyle = p.c; ctx.fillRect(-11 * p.s, -6 * p.s, 22 * p.s, 12 * p.s); }
    else if (p.k === 'snow') { const y = (p.y + t * 160 * p.v) % (H + 20); ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.arc(p.x + Math.sin(t + p.a) * 20, y, 6 * p.s, 0, 7); ctx.fill(); }
    else if (p.k === 'sparkles' || p.k === 'stars') { const tw = Math.max(0, Math.sin(t * 5 * p.v + p.a)); if (tw < 0.05) { ctx.restore(); continue; } ctx.translate(p.x, p.y * 0.8); ctx.scale(tw * p.s, tw * p.s); ctx.fillStyle = p.k === 'stars' ? '#ffd60a' : '#fff6b0'; ctx.beginPath(); for (let i = 0; i < 8; i++) { const r = i % 2 ? 7 : 26, a = i * Math.PI / 4; ctx.lineTo(r * Math.cos(a), r * Math.sin(a)); } ctx.closePath(); ctx.fill(); }
    else if (p.k === 'hearts') { const y = H - ((p.y + t * 260 * p.v) % (H + 100)); ctx.translate(p.x + Math.sin(t * 2 + p.a) * 25, y); ctx.scale(40 * p.s, 40 * p.s); SYM.heart(ctx); }
    else if (p.k === 'smoke') { const k = (t * 0.35 * p.v + p.a / 6) % 1; ctx.globalAlpha = 0.28 * (1 - k); ctx.fillStyle = '#f4f0f8'; ctx.beginPath(); ctx.arc(p.x, H * 0.85 - k * 700, 60 + 140 * k * p.s, 0, 7); ctx.fill(); }
    ctx.restore();
  }
}
function overlays(t) {
  const fx = S.spec.fx || [];
  if (fx.includes('rays')) { ctx.save(); ctx.translate(W / 2, H * 0.45); ctx.rotate(t * 0.15); ctx.fillStyle = 'rgba(255,240,180,0.22)'; for (let i = 0; i < 12; i++) { ctx.rotate(Math.PI / 6); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-120, -2000); ctx.lineTo(120, -2000); ctx.fill(); } ctx.restore(); }
  if (fx.includes('speed')) { const r = rng('spd' + Math.floor(t * 20)); ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineCap = 'round'; for (let i = 0; i < 40; i++) { const a = r() * Math.PI * 2, r0 = r.range(500, 700); ctx.lineWidth = r.range(3, 8); ctx.beginPath(); ctx.moveTo(W / 2 + Math.cos(a) * r0, H / 2 + Math.sin(a) * r0 * 1.6); ctx.lineTo(W / 2 + Math.cos(a) * 1400, H / 2 + Math.sin(a) * 2200); ctx.stroke(); } }
  if (fx.includes('red') || fx.includes('dark')) { const g = ctx.createRadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.7); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, fx.includes('red') ? 'rgba(200,0,0,0.6)' : 'rgba(0,0,20,0.7)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  if (fx.includes('flash')) { const a = Math.max(0, 1 - t / 0.25); if (a > 0) { ctx.fillStyle = `rgba(255,255,255,${a})`; ctx.fillRect(0, 0, W, H); } }
  const fin = S.spec.fadeIn ? Math.max(0, 1 - t / S.spec.fadeIn) : 0;
  const fout = S.spec.fadeOut ? clamp((t - (S.dur - S.spec.fadeOut)) / S.spec.fadeOut, 0, 1) : 0;
  const bl = Math.max(fin, fout); if (bl > 0) { ctx.fillStyle = `rgba(0,0,0,${bl})`; ctx.fillRect(0, 0, W, H); }
}

// ------------------------------------------------------------------ camera --
function camPose(t) {
  const c = S.spec.camera || {}; const u = clamp((t + S.toff) / Math.max(0.01, S.adur), 0, 1); const k = c.ease === 'linear' ? u : smooth(u);
  const from = c.from || [0, 8, 30], to = c.to || from, l0 = c.lookFrom || c.look || [0, 4, 0], l1 = c.lookTo || l0;
  const pos = [0, 1, 2].map(i => lerp(from[i], to[i], k)), look = [0, 1, 2].map(i => lerp(l0[i], l1[i], k));
  return { pos, look, fov: lerp(c.fov ?? 46, c.fovTo ?? c.fov ?? 46, k), roll: c.roll || 0 };
}

window.renderAt = function renderAt(t) {
  const { spec } = S; const ta = t + S.toff; const fx = spec.fx || [];
  for (const A of S.actors) updateActor(A, ta);
  const p = camPose(t);
  const shake = (fx.includes('shake') ? 0.35 * Math.max(0.15, 1 - t / 0.9) : 0) + (spec.camera?.handheld ?? 0.05);
  const hx = noise(t * (fx.includes('shake') ? 9 : 1), S.seed) * shake, hy = noise(t * (fx.includes('shake') ? 11 : 1.2), S.seed + 3) * shake;
  let fov = p.fov; if (fx.includes('punch')) fov *= 1 - 0.14 * Math.exp(-Math.pow((t - 0.05) / 0.25, 2));
  cam.set([p.pos[0] + hx, p.pos[1] + hy, p.pos[2]], [p.look[0] + hx * 0.5, p.look[1] + hy * 0.5, p.look[2]], fov, p.roll);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1;
  S.scene.render(ctx, cam, ta);
  for (const A of S.actors) drawSymbol(A, ta);
  for (const A of S.actors) drawBubble(A, ta);
  drawParts(ta);
  overlays(t);
  return true;
};
window.grab = function grab(q = 0.9) { return canvas.toDataURL('image/jpeg', q); };
window.engineReady = true;
