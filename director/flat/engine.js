// Flat 2D "illustrated explainer" engine. Interface shared with the 3D engine (used by director/render.js):
//   window.setupShot(shot, cast) / window.renderAt(t) / window.grab(quality) / window.engineReady
// A shot is a whole scene: a set, actors whose state changes at given times, props and sticker
// labels that pop in on words, a camera with eased keyframes and a slow push-in drift.
import { INK, FLOOR, FEET, rr, fillStroke, box, text, fitText, ease, clamp, popScale, shade } from './draw.js';
import { drawCharacter, resolveLook } from './characters.js';
import { drawSet } from './sets.js';
import { drawProp } from './props.js';

const cv = document.getElementById('c');
const c = cv.getContext('2d');
const W = 1080, H = 1920;
let SHOT = null, CAST = {};

const TAG = {
  yellow: ['#ffd43b', INK], white: ['#f8f5ee', INK], black: ['#1f1d24', '#ffffff'], red: ['#e03131', '#ffffff'],
  pink: ['#ffb3c7', INK], green: ['#69db7c', INK], orange: ['#ff922b', INK], blue: ['#4dabf7', INK], navy: ['#1f2a4d', '#ffffff'],
};

function stateAt(a, t) {
  const st = Object.assign({ x: 540, y: FEET, s: 1, pose: 'idle', emo: 'neutral' }, a);
  delete st.changes;
  let walkPhase = null;
  for (const ch of a.changes || []) {
    if (t < ch.at) break;
    const prevX = st.x, prevY = st.y;
    Object.assign(st, ch);
    if ((ch.x != null && ch.x !== prevX) || (ch.y != null && ch.y !== prevY)) {
      const dur = ch.dur ?? Math.max(0.35, Math.abs((ch.x ?? prevX) - prevX) / 520);
      const k = clamp((t - ch.at) / dur);
      st.x = prevX + ((ch.x ?? prevX) - prevX) * ease.inout(k);
      st.y = prevY + ((ch.y ?? prevY) - prevY) * ease.inout(k);
      walkPhase = k < 1 && ch.walk !== false ? (t - ch.at) * 11 : null;
    }
  }
  if (walkPhase != null) st.walk = walkPhase; else delete st.walk;
  return st;
}

function camAt(t) {
  const keys = SHOT.cam && SHOT.cam.length ? SHOT.cam : [{ at: 0, z: 1, x: 540, y: 960 }];
  let cur = Object.assign({ z: 1, x: 540, y: 960 }, keys[0]);
  for (let i = 1; i < keys.length; i++) {
    const k = keys[i];
    if (t < k.at) break;
    const p = clamp((t - k.at) / (k.dur ?? 0.55));
    const e = k.cut ? 1 : ease.inout(p);
    cur = { z: cur.z + ((k.z ?? cur.z) - cur.z) * e, x: cur.x + ((k.x ?? cur.x) - cur.x) * e, y: cur.y + ((k.y ?? cur.y) - cur.y) * e };
  }
  const drift = SHOT.drift ?? 0.012;
  cur.z *= 1 + drift * t;
  // shake
  for (const f of SHOT.fx || []) {
    if (f.type === 'shake' && t >= f.at && t < f.at + (f.dur || 0.4)) {
      const a = (1 - (t - f.at) / (f.dur || 0.4)) * (f.amp || 14);
      cur.x += Math.sin(t * 91) * a; cur.y += Math.cos(t * 77) * a;
    }
  }
  return cur;
}

function drawTag(tg, t) {
  const k = popScale(t, tg.at || 0, tg.until);
  if (k <= 0) return;
  const [bg, fg] = TAG[tg.color || 'yellow'] || [tg.bg, tg.fg];
  const size = tg.size || 62;
  c.save();
  c.translate(tg.x ?? 540, tg.y ?? 420);
  c.rotate(((tg.rot ?? -2) * Math.PI) / 180);
  c.scale(k, k);
  c.font = `900 ${size}px Poppins`;
  const lines = String(tg.text).split('\n');
  const w = Math.max(...lines.map((l) => c.measureText(l).width)) + size * 0.7;
  const h = size * 1.18 * lines.length + size * 0.3;
  c.fillStyle = 'rgba(0,0,0,0.28)'; rr(c, -w / 2 + 7, -h / 2 + 9, w, h, 10); c.fill();
  rr(c, -w / 2, -h / 2, w, h, 10); fillStroke(c, bg || '#ffd43b', 6);
  lines.forEach((l, i) => text(c, l, 0, -h / 2 + size * 0.15 + size * 1.18 * (i + 0.5) + size * 0.06, size, fg || INK));
  c.restore();
}

function drawHud(hud) {
  if (!hud) return;
  c.save();
  const chip = (x, y, s, bg, fg) => {
    c.font = '900 34px Poppins'; const w = c.measureText(s).width + 40;
    rr(c, x, y, w, 62, 12); fillStroke(c, bg, 5); text(c, s, x + w / 2, y + 33, 34, fg); return x + w + 14;
  };
  let x = 70;
  if (hud.part) x = chip(x, 150, hud.part, '#ffd43b', INK);
  if (hud.date) chip(x, 150, hud.date, '#1f1d24', '#ffffff');
  x = 70;
  if (hud.money) x = chip(x, 226, hud.money, '#1f1d24', hud.moneyColor || '#69db7c');
  if (hud.steps) for (let i = 1; i <= hud.steps; i++) {
    const on = i === hud.step, done = i < hud.step;
    c.beginPath(); c.arc(x + 28, 257, 28, 0, 7); fillStroke(c, on ? '#e03131' : done ? '#f8f5ee' : '#6b6b73', 5);
    text(c, String(i), x + 28, 259, 30, on ? '#fff' : done ? INK : '#d0d0d6'); x += 66;
  }
  c.restore();
}

function vignette(strength = 0.42) {
  const g = c.createRadialGradient(W / 2, H * 0.46, H * 0.28, W / 2, H * 0.5, H * 0.78);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(20,10,10,${strength})`);
  c.fillStyle = g; c.fillRect(0, 0, W, H);
}

function propList(layer) { return (SHOT.props || []).filter((p) => (p.layer || 'back') === layer); }

function drawPropAt(p, t) {
  const k = popScale(t, p.at || 0, p.until, p.popDur || 0.28);
  if (k <= 0) return;
  c.save();
  let x = p.x ?? 540, y = p.y ?? 960;
  if (p.moveTo && t >= p.moveTo.at) { const m = clamp((t - p.moveTo.at) / (p.moveTo.dur || 0.5)); x += ((p.moveTo.x ?? x) - x) * ease.inout(m); y += ((p.moveTo.y ?? y) - y) * ease.inout(m); }
  c.translate(x, y);
  if (p.rot) c.rotate(p.rot * Math.PI / 180);
  if (p.bob) c.translate(0, Math.sin(t * 2.4) * p.bob);
  const s = (p.s || 1) * k; c.scale(s, s);
  if (p.circleAt != null) p._circleK = clamp((t - p.circleAt) / 0.45); else delete p._circleK;
  if (p.circleAt != null && t < p.circleAt) p._circleK = 0;
  const pp = Object.assign({}, p, p.circleAt != null && t >= p.circleAt ? { circled: true } : {}, p.crossAt != null && t >= p.crossAt ? { crossed: true } : {});
  drawProp(c, pp, t, CAST);
  c.restore();
}

function renderAt(t) {
  if (!SHOT) return;
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
  const cam = camAt(t);
  c.save();
  c.translate(W / 2, H / 2); c.scale(cam.z, cam.z); c.translate(-cam.x, -cam.y);
  drawSet(c, SHOT.set, SHOT.setOpts, SHOT.night);
  for (const p of propList('back')) drawPropAt(p, t);
  const actors = (SHOT.actors || []).map((a) => ({ a, st: stateAt(a, t) })).sort((u, v) => (u.st.z || 0) - (v.st.z || 0) || u.st.y - v.st.y);
  for (const { a, st } of actors) {
    const ch = CAST[a.id]; if (!ch) continue;
    const k = popScale(t, a.at || 0, a.until, 0.3);
    if (k <= 0) continue;
    if (k !== 1) { c.save(); c.translate(st.x, st.y); c.scale(k, k); c.translate(-st.x, -st.y); }
    if (st.alpha != null) c.globalAlpha = st.alpha;
    if (st.grey) c.filter = 'grayscale(1) sepia(0.25)';
    drawCharacter(c, ch, st, t);
    c.filter = 'none'; c.globalAlpha = 1;
    if (k !== 1) c.restore();
  }
  for (const p of propList('front')) drawPropAt(p, t);
  for (const tg of SHOT.tags || []) if (!tg.screen) drawTag(tg, t);
  c.restore();
  // night / mood overlays
  if (SHOT.tint) { c.fillStyle = SHOT.tint; c.fillRect(0, 0, W, H); }
  if (SHOT.grey) { c.save(); c.globalCompositeOperation = 'saturation'; c.fillStyle = `rgba(128,128,128,${SHOT.grey})`; c.fillRect(0, 0, W, H); c.restore(); }
  // inserts (screen space, dim background)
  const ins = propList('insert').filter((p) => t >= (p.at || 0) && (p.until == null || t < p.until + 0.16));
  if (ins.length) {
    const dk = Math.max(...ins.map((p) => clamp((t - (p.at || 0)) / 0.2) * (p.until != null && t > p.until ? 1 - clamp((t - p.until) / 0.16) : 1)));
    c.fillStyle = `rgba(10,12,24,${0.55 * dk})`; c.fillRect(0, 0, W, H);
    for (const p of ins) drawPropAt(p, t);
  }
  for (const tg of SHOT.tags || []) if (tg.screen) drawTag(tg, t);
  vignette(SHOT.vignette ?? 0.42);
  for (const f of SHOT.fx || []) {
    const d = f.dur || 0.35;
    if (t < f.at || t > f.at + d) continue;
    const k = 1 - (t - f.at) / d;
    if (f.type === 'flash') { c.fillStyle = `rgba(255,255,255,${k * 0.85})`; c.fillRect(0, 0, W, H); }
    if (f.type === 'red') { const g = c.createRadialGradient(W / 2, H / 2, H * 0.2, W / 2, H / 2, H * 0.7); g.addColorStop(0, 'rgba(224,49,49,0)'); g.addColorStop(1, `rgba(224,49,49,${0.6 * Math.sin(k * Math.PI)})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
    if (f.type === 'black') { c.fillStyle = `rgba(0,0,0,${f.in ? k : 1 - k})`; c.fillRect(0, 0, W, H); }
  }
  // fades at the very start / end of the scene
  const fi = SHOT.fadeIn || 0, fo = SHOT.fadeOut || 0;
  if (fi && t < fi) { c.fillStyle = `rgba(0,0,0,${1 - t / fi})`; c.fillRect(0, 0, W, H); }
  if (fo && t > SHOT.duration - fo) { c.fillStyle = `rgba(0,0,0,${(t - (SHOT.duration - fo)) / fo})`; c.fillRect(0, 0, W, H); }
  drawHud(SHOT.hud);
}

window.setupShot = (shot, cast) => {
  SHOT = shot;
  CAST = {};
  let i = 0;
  for (const [id, spec] of Object.entries(cast || {})) { CAST[id] = resolveLook(id, spec.look || spec.appearance || spec, i++); CAST[id].name = spec.name || id; }
};
window.renderAt = renderAt;
window.grab = (q) => cv.toDataURL('image/jpeg', q);
document.fonts.load('900 40px Poppins').then(() => document.fonts.load('800 40px Poppins')).then(() => document.fonts.load('700 40px Poppins')).then(() => { window.engineReady = true; });
