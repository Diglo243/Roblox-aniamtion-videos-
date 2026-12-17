// fable2d — the Director: a timeline of entities (characters/props), acts, signs, camera, light and sound,
// all keyed to the voice-over's word timings. render(ctx, t) is a pure function of t (deterministic frames).
import { W, H, FLOOR, Track, clamp, lerp, prog, env, ease, hash, noise, rgba } from './core.js';
import { TYPES } from './actors.js';
import './actors2.js';
import { FX } from './fx.js';
import { drawStage } from './stages.js';
import { makeCaptions } from './captions.js';

const norm = s => s.toLowerCase().normalize('NFC').replace(/[«»"“”.,!?;:…()\-–—]/g, '').replace(/’/g, "'").trim();

class Entity {
  constructor(D, id, type, o) {
    if (!TYPES[type]) throw new Error('unknown type ' + type);
    this.D = D; this.id = id; this.type = type; this.T = TYPES[type]; this.order = D.ents.length;
    this.base = { x: 540, y: FLOOR, s: 1, flip: 1, alpha: 1, rot: 0, z: 0, lookX: 0, lookY: 0, att: o.attach ? 1 : 0, ...this.T.defaults, ...o };
    this.tracks = {}; this.acts = []; this.exprs = [{ t: -99, v: this.base.expr || 'neutral' }]; this.talks = [];
    this.enterAt = null; this.exitAt = null; this.seed = hash(id) % 1000;
  }
  tr(k) { return this.tracks[k] || (this.tracks[k] = new Track(this.base[k])); }
  to(t0, t1, props, e = 'inOut') { for (const [k, v] of Object.entries(props)) this.tr(k).add(t0, t1, v, e); return this; }
  set(t, props) { return this.to(t - 0.001, t, props, 'linear'); }
  act(t0, t1, name, o = {}) { if (name !== 'idle' && !this.T.poses[name]) throw new Error(`${this.type} has no act ${name}`); this.acts.push({ t0, t1, name, o }); this.acts.sort((a, b) => a.t0 - b.t0); return this; }
  expr(t, v) { this.exprs.push({ t, v }); this.exprs.sort((a, b) => a.t - b.t); return this; }
  talk(t0, t1) { this.talks.push([t0, t1]); return this; }
  look(t, x, y = 0, d = 0.25) { return this.to(t, t + d, { lookX: x, lookY: y }); }
  face(t, dir, d = 0.18) { return this.to(t, t + d, { flip: dir }, 'inOut'); }
  enter(t, how = 'pop', d = 0.3) { this.enterAt = { t, how, d }; if (how === 'pop') this.D.sfx(t, 'pop', -26); return this; }
  exit(t, how = 'fade', d = 0.3) { this.exitAt = { t, how, d }; return this; }
  // walk to x between t0 and t1 (turns to face the direction first)
  walk(t0, t1, x, o = {}) {
    const from = this.tr('x').at(t0), dir = x >= from ? 1 : -1;
    if (o.face !== false) this.face(t0, dir * (this.base.flipSign || 1));
    this.to(t0, t1, { x }, o.ease || 'linear'); return this.act(t0, t1, o.run ? 'run' : 'walk', o);
  }
  poseAt(t, blend = true) {
    const P = this.T.poses, idle = this.T.idle || {};
    let cur = null; for (const a of this.acts) if (a.t0 <= t) cur = a;
    let name = 'idle', ph = t + this.seed, o = {}, start = -99, dur = 1;
    if (cur && t < cur.t1) { name = cur.name; ph = t - cur.t0; o = cur.o; start = cur.t0; dur = cur.t1 - cur.t0; }
    else if (cur) start = cur.t1;
    const pose = { ...idle, ...(P.idle ? P.idle(t + this.seed) : {}), ...(name !== 'idle' ? P[name](ph, dur, o) : {}) };
    if (blend && t - start < 0.22 && start > -90) {
      const prev = this.poseAt(start - 0.001, false), k = ease.inOut((t - start) / 0.22);
      for (const key in pose) if (key in prev) pose[key] = lerp(prev[key], pose[key], k);
    }
    return pose;
  }
  state(t) {
    const st = { ...this.base };
    for (const [k, tr] of Object.entries(this.tracks)) st[k] = tr.at(t);
    st.visible = true; st.appear = 1;
    if (this.enterAt) {
      const { t: te, how, d } = this.enterAt;
      if (t < te) st.visible = false;
      else if (how === 'pop') st.appear = ease.outBig(clamp((t - te) / d));
      else if (how === 'fade') st.alpha *= clamp((t - te) / d);
    }
    if (this.exitAt) {
      const { t: tx, how, d } = this.exitAt;
      if (t >= tx + d) st.visible = false;
      else if (t > tx) { const k = (t - tx) / d; if (how === 'pop') st.appear *= 1 - ease.in(k); else st.alpha *= 1 - k; }
    }
    for (const e of this.exprs) if (e.t <= t) st.expr = e.v;
    st.talk = 0;
    for (const [a, b] of this.talks) if (t >= a && t <= b) st.talk = clamp(0.25 + 0.75 * Math.abs(noise(t * 9, this.seed))) * Math.min(1, (t - a) / 0.08, (b - t) / 0.08);
    const bp = 3.1 + (this.seed % 7) * 0.23, bt = (t + this.seed * 0.37) % bp;
    st.blink = bt < 0.14 ? Math.sin(bt / 0.14 * Math.PI) : 0;
    st.look = [st.lookX, st.lookY];
    return st;
  }
}

export class Director {
  constructor(tm) {
    this.words = tm.words; this.duration = tm.duration;
    this.ents = []; this.byId = {}; this.fxs = []; this.sfxs = []; this.tints = []; this.dips = []; this.shakes = [];
    this.stages = []; this.stageTr = {}; this.cam = { zoom: new Track(1), cx: new Track(540), cy: new Track(960) };
    this.minis = {}; this.captionStyle = {}; this.fadeInDur = 0.35; this.fadeOutDur = 0.6;
    this.W = W; this.H = H; this.FLOOR = FLOOR;
  }
  // ── word timing helpers ──
  find(key, n = 1) {
    if (typeof key === 'number') return this.words[key];
    const k = norm(key); let c = 0;
    for (const w of this.words) if (norm(w.text) === k && ++c === n) return w;
    throw new Error(`word not found in voice-over: "${key}" #${n}`);
  }
  at(key, n = 1) { return this.find(key, n).t0; }
  end(key, n = 1) { return this.find(key, n).t1; }
  // ── building ──
  actor(id, type, o = {}) { const e = new Entity(this, id, type, o); this.ents.push(e); this.byId[id] = e; return e; }
  fx(type, t0, t1, o = {}) { if (!FX[type]) throw new Error('unknown fx ' + type); this.fxs.push({ type, t0, t1, o });
    const auto = { mark: 'pop', label: 'pop', check: 'ding', cross: 'pop', counter: 'pop', impact: 'boom', bubble: 'pop', thought: 'sparkle', ring: 'whoosh' }[type];
    if (auto && !o.silent) this.sfx(t0, auto, o.gain ?? -24);
    if (type === 'counter' && o.steps && !o.silent) for (const [dt] of o.steps) if (dt > 0) this.sfx(t0 + dt, 'pop', -24);
    return this; }
  stage(t, name, opts = {}) { this.stages.push({ t, name, opts }); this.stages.sort((a, b) => a.t - b.t); return this; }
  stageTo(t0, t1, props, e = 'inOut') { for (const [k, v] of Object.entries(props)) (this.stageTr[k] || (this.stageTr[k] = new Track(0))).add(t0, t1, v, e); return this; }
  camTo(t0, t1, o, e = 'inOut') { for (const k of ['zoom', 'cx', 'cy']) if (o[k] != null) this.cam[k].add(t0, t1, o[k], e); return this; }
  tint(t0, t1, color, a = 0.3, fi = 0.25, fo = 0.35) { this.tints.push({ t0, t1, color, a, fi, fo }); return this; }
  dip(t, d = 0.45, color = '#000000') { this.dips.push({ t, d, color }); this.sfx(t - d * 0.4, 'whoosh', -26); return this; }
  shake(t0, t1, amp = 10) { this.shakes.push({ t0, t1, amp }); return this; }
  sfx(t, name, gain = -24, extra = {}) { this.sfxs.push({ t: Math.max(0, t), name, gain, ...extra }); return this; }
  mini(name, fn) { this.minis[name] = fn; return this; }
  captions(style) { this.captionStyle = style; return this; }

  // ── rendering ──
  geoOf(e, st, p) { return e.T.geo(st, p); }
  anchor(id, name, t) {
    const e = this.byId[id]; if (!e) return null;
    const st = this.resolved?.get(id) || e.state(t), p = e.poseAt(t), g = e.T.geo(st, p), a = e.T.anchors(st, p, g)[name] || [0, 0];
    const k = st.s * st.appear;
    return [st.x + a[0] * k * st.flip, st.y + a[1] * k];
  }
  drawActor(ctx, type, st, actName = 'idle', ph = 0, t = 0) { // used by minis (thought bubbles etc.)
    const T = TYPES[type], full = { x: 0, y: 0, s: 1, flip: 1, alpha: 1, appear: 1, rot: 0, look: [0, 0], blink: 0, talk: 0, expr: 'neutral', ...T.defaults, ...st };
    const P = T.poses; const p = { ...(T.idle || {}), ...(P.idle ? P.idle(ph) : {}), ...(actName !== 'idle' ? P[actName](ph, 1, {}) : {}) };
    ctx.save(); ctx.translate(full.x, full.y); ctx.scale(full.s * full.flip, full.s); T.draw(ctx, full, p, T.geo(full, p), t, () => null); ctx.restore();
  }
  drawMini(name, lt, o) { const f = this.minis[name]; if (f) f(this.ctx, lt, this, o); }

  render(ctx, t) {
    this.ctx = ctx;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    // camera
    const z = this.cam.zoom.at(t); let cx = this.cam.cx.at(t), cy = this.cam.cy.at(t);
    cx = clamp(cx, W / (2 * z), W - W / (2 * z)); cy = clamp(cy, H / (2 * z), H - H / (2 * z));
    let sx = 0, sy = 0;
    for (const s of this.shakes) if (t >= s.t0 && t <= s.t1) { const k = 1 - (t - s.t0) / (s.t1 - s.t0); sx += noise(t * 30, 1) * s.amp * k; sy += noise(t * 30, 2) * s.amp * k; }
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx + sx, -cy + sy);
    // stage
    let stg = null; for (const s of this.stages) if (s.t <= t) stg = s;
    if (stg) { const opts = { ...stg.opts }; for (const [k, tr] of Object.entries(this.stageTr)) opts[k] = tr.at(t); drawStage(ctx, t, { name: stg.name, opts }); }
    // entity states (with attachments resolved)
    this.resolved = new Map();
    const states = this.ents.map(e => [e, e.state(t)]);
    for (const [e, st] of states) this.resolved.set(e.id, st);
    for (const [e, st] of states) if (st.attach && st.att > 0) {
      const a = this.anchor(st.attach.id, st.attach.anchor, t);
      if (a) { st.x = lerp(st.x, a[0] + (st.attach.dx || 0), st.att); st.y = lerp(st.y, a[1] + (st.attach.dy || 0), st.att); }
    }
    const A = (ref) => (ref ? (Array.isArray(ref) ? ref : this.anchor(ref.id, ref.anchor, t)) : null);
    const order = states.filter(([e, st]) => st.visible && st.alpha > 0.001).sort((a, b) => (a[1].z - b[1].z) || (a[0].order - b[0].order));
    this.drawFx(ctx, t, true);
    for (const [e, st] of order) {
      const p = e.poseAt(t), g = e.T.geo(st, p);
      ctx.save(); ctx.globalAlpha = st.alpha * st.appear;
      if (e.T.world) { e.T.draw(ctx, st, p, g, t, A); ctx.restore(); continue; }
      ctx.translate(st.x, st.y); ctx.rotate(st.rot || 0); ctx.scale(st.s * st.appear * st.flip, st.s * st.appear);
      e.T.draw(ctx, st, p, g, t, A);
      ctx.restore();
    }
    this.drawFx(ctx, t, false);
    ctx.restore();
    this.drawScreen(ctx, t);
  }
  drawFx(ctx, t, under) {
    for (const f of this.fxs) {
      if (t < f.t0 || t > f.t1 || !!f.o.under !== under) continue;
      const o = f.o, lt = t - f.t0, d = f.t1 - f.t0;
      let pos = o.at || [540, 900];
      if (o.follow) { const a = this.anchor(o.follow, o.anchor || 'head', t); if (a) pos = a; }
      const a = env(t, f.t0, f.t1, o.fadeIn ?? 0.12, o.fadeOut ?? 0.2);
      const pop = o.noPop ? 1 : ease.outBig(clamp(lt / 0.28));
      ctx.save(); ctx.globalAlpha = a; ctx.translate(pos[0] + (o.dx || 0), pos[1] + (o.dy || 0)); ctx.scale(pop * (o.scale || 1), pop * (o.scale || 1));
      FX[f.type](ctx, lt, d, o, this); ctx.restore();
    }
  }
  drawScreen(ctx, t) {
    // light / tints (screen space)
    for (const ti of this.tints) { const a = env(t, ti.t0, ti.t1, ti.fi, ti.fo) * ti.a; if (a > 0) { ctx.fillStyle = rgba(ti.color, a); ctx.fillRect(0, 0, W, H); } }
    const vg = ctx.createRadialGradient(W / 2, H * 0.48, H * 0.3, W / 2, H * 0.5, H * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.35)');
    ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
    // dips to dark between parts (captions stay readable on top, like the references)
    let black = 0;
    for (const d of this.dips) black = Math.max(black, 1 - clamp(Math.abs(t - d.t) / (d.d / 2)));
    if (black > 0) { ctx.fillStyle = `rgba(0,0,0,${Math.min(1, black * 0.9)})`; ctx.fillRect(0, 0, W, H); }
    // captions
    if (!this.cap) this.cap = makeCaptions(this.words, this.captionStyle);
    this.cap(ctx, t);
    // opening / closing fades
    const f = Math.max(1 - clamp(t / this.fadeInDur), clamp((t - (this.duration - this.fadeOutDur)) / this.fadeOutDur));
    if (f > 0) { ctx.fillStyle = `rgba(0,0,0,${f})`; ctx.fillRect(0, 0, W, H); }
  }
}
