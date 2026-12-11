// Shot renderer for the edu3d pipeline: builds one shot from a JSON spec and renders deterministic frames.
// Page API (driven by edu3d/render.js through Playwright):
//   await setupShot(shot)   build world + subjects + camera rig
//   renderAt(t)             render the frame at shot-local time t (s)
//   grab(q)                 JPEG data URL of the canvas
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import { buildWorld, Particles, grassUniforms } from './world.js';
import { createAnimal, anchors, SPECIES } from './animals.js';
import { CameraRig } from './camera.js';
import { Post } from './post.js';
import { loopSubdivide } from './subdivide.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { clamp, lerp, smooth, easeInOut, rng, hash, STYLE, weldNormals } from './lib.js';

const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920);
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const post = new Post(renderer, W, H, +(Q.get('msaa') ?? 4));

let S = null;
// soft image-based ambient light (Blender-like bounce) for the smooth style
let ENV_TEX = null;
function envTexture() { if (!ENV_TEX) { const pm = new THREE.PMREMGenerator(renderer); ENV_TEX = pm.fromScene(new RoomEnvironment(), 0.04).texture; pm.dispose(); } return ENV_TEX; }
const gltfCache = new Map();
async function loadModel(url) {
  if (!gltfCache.has(url)) gltfCache.set(url, await new GLTFLoader().loadAsync(url));
  return gltfCache.get(url);
}

// smoothed copies of model geometries, shared by every clone of the same model
const SMOOTH = new Map();
function smoothCache(geo, levels) {
  const key = geo.uuid + '|' + levels; let g = SMOOTH.get(key);
  if (!g) { g = levels > 0 && geo.attributes.position.count < 60000 ? loopSubdivide(geo, levels) : geo.clone(); if (!levels) { g.computeVertexNormals(); weldNormals(g, 1e-4); } g.userData.shared = true; SMOOTH.set(key, g); }
  return g;
}

// external GLB animal wrapped in the same interface as procedural animals
async function modelAnimal(sub) {
  const gltf = await loadModel(sub.model);
  const obj = SkeletonUtils.clone(gltf.scene);
  const group = new THREE.Group(); group.add(obj);
  obj.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = true; o.receiveShadow = true;
    if (STYLE.smooth && !sub.keepFlat) {
      // faceted low-poly packs -> soft look: weld vertices, smooth normals, satin materials
      o.geometry = smoothCache(o.geometry, sub.subdivide ?? 2);
      const mats = Array.isArray(o.material) ? o.material : [o.material];
      o.material = mats.map(m0 => { const m = m0.clone(); m.flatShading = false; m.roughness = Math.min(m.roughness ?? 0.7, 0.68); m.metalness = 0; const isEye = /eye|black|pupil/i.test(m.name) && m.color && m.color.getHSL({}).l < 0.2; if (isEye) { m.roughness = 0.1; } else if (m.color) { const hsl = {}; m.color.getHSL(hsl); if (hsl.l < 0.22) m.color.setHSL(hsl.h, Math.min(1, hsl.s * 1.1), hsl.l * 0.5 + 0.11); } m.needsUpdate = true; return m; });
      if (o.material.length === 1) o.material = o.material[0];
    }
  });
  obj.updateMatrixWorld(true); const box = new THREE.Box3().setFromObject(obj, true); const size = box.getSize(new THREE.Vector3());
  const ref = SPECIES[sub.species]; const targetH = sub.height || (ref ? (ref.leg || ref.len * 0.4) + (ref.R || 0.3) * 2 : 1.2);
  const k = sub.length ? sub.length / Math.max(size.x, size.z, 1e-3) : targetH / Math.max(size.y, 1e-3); obj.scale.setScalar(k); obj.position.y = -box.min.y * k;
  if (sub.modelYaw) obj.rotation.y = sub.modelYaw;
  const mixer = new THREE.AnimationMixer(obj);
  const pick = (act) => {
    const names = gltf.animations.map(a => a.name);
    const want = { run: ['gallop', 'run', 'sprint', 'walk'], chase: ['gallop', 'run', 'walk'], flee: ['gallop', 'run'], charge: ['gallop', 'run'], trot: ['gallop', 'run', 'walk'], walk: ['walk'], stalk: ['walk'], eat: ['eat', 'graze', 'headlow', 'idle'], graze: ['eat', 'headlow'], drink: ['headlow', 'eat'], roar: ['roar', 'attack', 'howl'], howl: ['attack', 'idle_2'], trumpet: ['attack'], attack: ['attack', 'bite', 'jump'], pounce: ['gallop_jump', 'jump', 'attack'], jump: ['jump', 'gallop_jump'], fight: ['attack', 'hitreact'], sleep: ['sleep', 'death', 'lie'], rest: ['idle_2', 'idle'], die: ['death'], look: ['idle_2', 'idle'], alert: ['idle_2', 'idle'], swim: ['swim'], idle: ['idle', 'idle_2', 'stand', 'swim'] }[act] || [act, 'idle', 'swim'];
    // match whole name tokens ("eat" must not pick "Death"): Armature|TRex_Idle_2 -> [armature, trex, idle, 2]
    const toks = names.map(n => n.toLowerCase().split(/[|_.\s]+/));
    for (const w of want) {
      const parts = w.split('_');
      const i = toks.findIndex(t => t.some((x, j) => x.startsWith(parts[0]) && parts.every((p, k) => (t[j + k] || '').startsWith(p))));
      if (i >= 0) return gltf.animations[i];
    }
    return gltf.animations[0];
  };
  const clip = pick(sub.action || 'idle'); const action = clip ? mixer.clipAction(clip) : null;
  if (action && /death|jump_?to/i.test(clip.name)) { action.setLoop(THREE.LoopOnce, 1); action.clampWhenFinished = true; }
  if (action) action.play();
  const dims = { height: size.y * k, length: Math.max(size.x, size.z) * k, width: Math.min(size.x, size.z) * k };
  if (sub.modelYaw) obj.rotation.y = sub.modelYaw;
  // anchors are measured on the ANIMATED pose (some clips, e.g. the swimmers' Swim, move the mesh far from its bind pose)
  if (action) mixer.setTime(0.4);
  const fishy = (sub.kind || (ref && ref.kind)) === 'fish';
  group.updateMatrixWorld(true); const localBox = new THREE.Box3().setFromObject(obj, true);
  return {
    group, dims, kind: 'model', species: sub.species, headR: fishy ? dims.length * 0.1 : dims.height * 0.15, sp: { kind: sub.kind || (ref && ref.kind) || 'quad' },
    update(t) { if (action) mixer.setTime(t); },
    locomotion(act) { return { walk: 1.4, run: 8, charge: 8, trot: 3, stalk: 0.6 }[act] || 0; },
    anchorsFn() { // bind-pose box (precise, computed once) carried by the group transform
      group.updateMatrixWorld(true); // placeSubject just moved the group: never aim at last frame's position
      const L = localBox; const w = (x, y, z) => new THREE.Vector3(x, y, z).applyMatrix4(group.matrixWorld);
      const cx = (L.min.x + L.max.x) / 2, cz = (L.min.z + L.max.z) / 2, cy = (L.min.y + L.max.y) / 2, len = L.max.z - L.min.z, hh = L.max.y - L.min.y;
      if (fishy) { // swimmers: snout on the body axis (the dorsal fin makes max.y useless), no feet
        const head = w(cx, cy + hh * 0.08, L.min.z + len * 0.84), body = w(cx, cy, cz);
        return { head, eye: head, mouth: w(cx, cy - hh * 0.04, L.max.z - len * 0.12), body, feet: body.clone(), top: w(cx, L.max.y, cz), tail: w(cx, cy, L.min.z + len * 0.08) };
      }
      const head = w(cx, L.max.y - hh * 0.18, L.min.z + len * 0.86);
      return { head, eye: head, mouth: w(cx, L.max.y - hh * 0.25, L.max.z), body: w(cx, cy, cz), feet: w(cx, L.min.y, cz), top: w(cx, L.max.y, cz), tail: w(cx, cy, L.min.z) };
    },
  };
}

function timeWarp(spec, dur) {
  // piecewise speed ramp: rate 1 -> spec.rate between [from, to] (fractions), smooth ramps of 0.25 s
  if (!spec) return (t) => t;
  const a = spec.from * dur, b = spec.to * dur, r = spec.rate, ramp = 0.25;
  const speed = (t) => { const k = smooth((t - a) / ramp) * (1 - smooth((t - b) / ramp)); return lerp(1, r, k); };
  const N = 600, table = [0]; for (let i = 1; i <= N; i++) { const t0 = (i - 1) / N * dur, t1 = i / N * dur; table.push(table[i - 1] + (speed(t0) + speed(t1)) / 2 * (t1 - t0)); }
  return (t) => { const x = clamp(t / dur, 0, 1) * N; const i = Math.min(N - 1, Math.floor(x)); return lerp(table[i], table[i + 1], x - i) + Math.max(0, t - dur); };
}

window.setupShot = async (shot) => {
  if (S && S.scene) S.scene.traverse(o => { if (o.geometry && !o.geometry.userData.shared) o.geometry.dispose?.(); });
  const scene = new THREE.Scene();
  const env = { seed: 'env', ...shot.env };
  if (env.clearing === undefined) { // keep trees out of the way between the lens and big subjects / wide shots
    const big = Math.max(1, ...(shot.subjects || []).map(u => { const sp = SPECIES[u.species] || {}; return Math.max(u.length || 0, (u.height || 0) * 1.6, sp.len || 1); }));
    const k = { xclose: 0.6, close: 1, medium_close: 1.3, medium: 1.8, wide: 3.2, extreme_wide: 5 }[shot.camera?.size] ?? 1.8;
    env.clearing = clamp(big * k + 5, 9, 70);
  }
  if (env.grassScale === undefined && shot.subjects && shot.subjects.length) {
    const u = shot.subjects[0]; const sp = SPECIES[u.species] || {};
    const h = u.height || (u.length ? u.length * 0.35 : 0) || ((sp.leg || (sp.len || 1) * 0.4) + (sp.R || 0.3) * 2 * (sp.sy || 1));
    env.grassScale = clamp(h / 1.6, 0.3, 1) * (shot.camera?.target === 'feet' ? 0.45 : 1); // paws must stay visible
  }
  const world = buildWorld(scene, env);
  if (STYLE.smooth && !world.underwater) { scene.environment = envTexture(); scene.environmentIntensity = env.envLight ?? 0.3; }
  const camera = new THREE.PerspectiveCamera(shot.camera?.fov || 38, W / H, 0.08, 2500);
  const subjects = [];
  const r = rng(String(shot.seed ?? shot.id));
  const addSubject = async (sub, idx) => {
    const a = sub.model ? await modelAnimal(sub) : createAnimal(sub.species, String(sub.seed ?? (sub.species + idx)), sub.overrides || {});
    const sc = sub.scale || 1; a.group.scale.setScalar(sc);
    a.dims = { height: a.dims.height * sc, length: a.dims.length * sc, width: a.dims.width * sc };
    a.headR = (a.sp && a.sp.head ? a.sp.head[0] : a.headR || a.dims.height * 0.14) * sc;
    if (a.kind !== 'model' && a.sp && a.sp.kind === 'fish') a.headR = a.sp.R * sc * 0.9;
    if (a.kind !== 'model' && a.sp && a.sp.kind === 'bird') a.headR = a.sp.R * 0.7 * sc;
    scene.add(a.group);
    const heading = sub.heading ?? 0;
    const speed = sub.moving === false ? 0 : (a.locomotion ? a.locomotion(sub.action) : 0) * (sub.speedMul ?? 1) * sc ** 0.5;
    const dir = new THREE.Vector3(Math.sin(heading), 0, Math.cos(heading));
    const p0 = new THREE.Vector3(sub.pos?.[0] ?? 0, 0, sub.pos?.[1] ?? 0);
    const kind = a.sp ? a.sp.kind : 'quad';
    const aquatic = kind === 'fish' || kind === 'turtle';
    const flying = kind === 'bird' && !['perch', 'idle', 'sit', 'look', 'call', 'eat'].includes(sub.action);
    subjects.push({ a, sub, heading, speed, dir, p0, aquatic, flying, idx, phase: r() * 3 });
  };
  for (const [i, sub] of (shot.subjects || []).entries()) await addSubject(sub, i);
  if (shot.herd) {
    const h = shot.herd; const hr = rng('herd' + shot.id);
    for (let i = 0; i < (h.count || 6); i++) {
      const ang = hr() * Math.PI * 2, d = hr.range(h.minR ?? 4, h.radius || 14);
      await addSubject({ ...(h.model ? { model: h.model, height: h.height, length: h.length, kind: h.kind, modelYaw: h.modelYaw } : {}), species: h.species, action: hr() < 0.8 ? (h.action || 'idle') : (h.alt || 'eat'), pos: [(h.center?.[0] || 0) + Math.cos(ang) * d, (h.center?.[1] || 0) + Math.sin(ang) * d], heading: (h.heading ?? hr() * 6.28) + hr.range(-0.3, 0.3), scale: (h.scale || 1) * hr.range(0.85, 1.1), speedMul: hr.range(0.9, 1.1), seed: 'h' + i }, 100 + i);
    }
  }
  const focus = subjects[shot.focus || 0] || subjects[0];
  const dur = shot.duration || shot.frames / 30;
  const rig = new CameraRig(camera, { ...shot.camera, seed: hash(String(shot.id)) % 97 }, world, dur);
  // effects
  const fx = new Set(shot.fx || []);
  const extra = [];
  if (fx.has('dust') && focus) extra.push(new Particles(scene, 'dust', new THREE.Vector3(), 'dust' + shot.id, { scale: Math.max(1, focus.a.dims.height) }));
  if (fx.has('splash') && focus) extra.push(new Particles(scene, 'splash', new THREE.Vector3(), 'spl' + shot.id, { t0: (shot.splashAt ?? 0.3) * dur, scale: Math.max(1, focus.a.dims.length / 3), box: [2, 1, 2] }));
  if (fx.has('snow')) extra.push(new Particles(scene, 'snow', new THREE.Vector3(), 'snow' + shot.id));
  if (fx.has('rain')) extra.push(new Particles(scene, 'rain', new THREE.Vector3(), 'rain' + shot.id));
  if (fx.has('bubbles') && !world.underwater) extra.push(new Particles(scene, 'bubbles', new THREE.Vector3(), 'bub' + shot.id));
  S = { shot, scene, world, camera, subjects, focus, rig, dur, warp: timeWarp(shot.timewarp, dur), fx, extra };
  // grade
  const g = { sat: 1.14, contrast: 1.07, warm: env.time === 'golden' ? 1 : 0.15, vignette: 0.3, ...(shot.grade || {}) };
  post.u.sat.value = g.sat; post.u.contrast.value = g.contrast; post.u.warm.value = g.warm; post.u.vignette.value = g.vignette;
  post.u.tint.value.set(world.underwater ? '#e2f6ff' : '#ffffff');
  renderer.toneMappingExposure = (world.exposure || 1) * (g.exposure || 1);
  return { subjects: subjects.length, biome: world.biome };
};

function placeSubject(s, at, t) {
  const { a, sub } = s; const w = S.world;
  let pos;
  if (sub.path === 'circle') { const R = sub.radius || 6; const ang = (s.speed / R) * at + (sub.phase0 || 0); pos = new THREE.Vector3(s.p0.x + Math.cos(ang) * R, 0, s.p0.z + Math.sin(ang) * R); a.group.rotation.y = -ang; }
  else {
    // the path is centred on p0 at mid-shot so a moving subject stays in the area the camera frames
    const mid = S.warp(S.dur / 2);
    pos = s.p0.clone().addScaledVector(s.dir, s.speed * (at - mid));
    a.group.rotation.y = s.heading;
  }
  let y;
  const kind = a.sp ? a.sp.kind : 'quad';
  if (s.aquatic || kind === 'fish') {
    if (w.underwater) y = sub.y ?? 3;
    else { const surf = w.water ? w.water.heightAt(pos.x, pos.z, t) : 0; // procedural swimmers are centred on their origin, GLB models stand on it (bottom at y=0): only the back breaks the surface
      const sink = a.kind === 'model' ? 0.78 : (a.dims.length > 5 ? 0.28 : 0.3);
      y = sub.y ?? (surf - a.dims.height * sink);
      if (sub.action === 'breach' || sub.action === 'jump') { const p = (at % 3) / 3; y = surf - a.dims.height + Math.sin(p * Math.PI) * a.dims.length * (a.dims.length > 5 ? 0.38 : 0.9); } }
  } else if (s.flying) y = sub.y ?? 8 + Math.sin(t * 0.6 + s.phase) * 0.3;
  else { y = w.height(pos.x, pos.z); if (w.water && !w.underwater && y < w.water.level - 0.4 && kind !== 'penguin') y = Math.max(y, w.water.level - a.dims.height * 0.5); }
  pos.y = y + (sub.lift || 0);
  a.group.position.copy(pos);
  if (sub.pitch) a.group.rotation.x = sub.pitch;
}

window.renderAt = (t) => {
  if (!S) return;
  const { world, subjects, focus, rig, dur, shot, post: _ } = S;
  const at = S.warp(t); // animation time (slow motion aware)
  for (const s of subjects) {
    placeSubject(s, at, at);
    const ctx = { action: s.sub.action, actionT: at + (s.sub.actionOffset || 0), lookYaw: s.sub.lookYaw };
    if (s.sub.lookAtCam && s.a.head && S.camera) { // head turns towards the lens (expressive close-ups)
      const toCam = S.camera.position.clone().sub(s.a.group.position); const yaw = Math.atan2(toCam.x, toCam.z) - s.a.group.rotation.y;
      ctx.lookYaw = clamp(Math.atan2(Math.sin(yaw), Math.cos(yaw)), -0.7, 0.7) * smooth(at / 0.6);
    }
    s.a.update(at + s.phase * (s.idx >= 100 ? 1 : 0), ctx);
  }
  const anc = focus ? (focus.a.anchorsFn ? focus.a.anchorsFn() : anchors(focus.a)) : { body: new THREE.Vector3(0, 1, 0), head: new THREE.Vector3(0, 1.5, 0), eye: new THREE.Vector3(0, 1.5, 0), feet: new THREE.Vector3(), top: new THREE.Vector3(0, 2, 0) };
  const heading = focus ? focus.heading : 0;
  // at the surface (ocean, river) the water is opaque from above: aim at what breaks the surface, not at the submerged head
  if (world.water && !world.underwater && focus) { const lv = world.water.level + 0.12; for (const k in anc) if (anc[k] && anc[k].isVector3 && anc[k].y < lv) anc[k].y = lv; }
  const shake = (focus && focus.a._shake ? focus.a._shake * 0.5 : 0) + (S.fx.has('shake') ? 0.35 * Math.max(0, Math.sin(t * 3)) : 0) + (S.fx.has('stomp') && focus ? Math.max(0, Math.sin(at * 2 * Math.PI * 0.55)) ** 8 * 0.6 : 0);
  const p = rig.pose(t, anc, focus ? focus.a : { dims: { height: 1, length: 1, width: 1 } }, heading, { shake });
  // underwater haze follows the framing distance: a 12 m whale filmed from 40 m must not vanish in the murk
  if (world.underwater && S.scene.fog && S.scene.fog.isFogExp2) S.scene.fog.density = clamp(0.7 / Math.max(p.dist, 1), 0.007, 0.028);
  // transitions (in / out): whip pan or zoom punch with motion blur
  let whipYaw = 0, zoomBlur = 0, whip = 0, flash = 0;
  const ti = shot.trans_in, to = shot.trans_out;
  if (ti && ti.kind !== 'cut') {
    const n = (ti.frames || 6) / 30, k = 1 - clamp(t / n, 0, 1), e = k * k;
    if (ti.kind === 'whip') { whipYaw = (ti.dir || 1) * 0.55 * e; whip = e * 1.2 * (ti.dir || 1); }
    if (ti.kind === 'zoom') { p.fov *= 1 - 0.35 * e; zoomBlur = e * 1.3; }
    if (ti.kind === 'flash') { flash = e * 0.55; zoomBlur = e * 0.4; }
    if (ti.kind === 'fade') { post.u.fade.value = e; }
  }
  if (to && to.kind !== 'cut') {
    const n = (to.frames || 6) / 30, k = clamp((t - (dur - n)) / n, 0, 1), e = k * k;
    if (to.kind === 'whip') { whipYaw += -(to.dir || 1) * 0.55 * e; whip += -e * 1.2 * (to.dir || 1); }
    if (to.kind === 'zoom') { p.fov *= 1 - 0.3 * e; zoomBlur = Math.max(zoomBlur, e * 1.3); }
    if (to.kind === 'flash') flash = Math.max(flash, e * 0.55);
  }
  if (!(ti && ti.kind === 'fade')) post.u.fade.value = 0;
  rig.apply(p, whipYaw);
  // focus / depth of field from shot size
  const dofAmt = shot.dof ?? { xclose: 2.2, close: 1.6, medium_close: 0.9, medium: 0.45, wide: 0.0, extreme_wide: 0 }[p.size] ?? 0.3;
  post.u.dof.value = dofAmt; post.u.focus.value = S.camera.position.distanceTo(anc[shot.camera?.target || 'body'] || anc.body);
  post.u.zoomBlur.value = zoomBlur; post.u.whip.value = Math.abs(whip); post.u.flash.value = flash;
  let speedFx = 0; if (S.fx.has('speedlines')) speedFx = shot.timewarp ? 0.5 : 1;
  post.u.speed.value = speedFx; post.u.time.value = t;
  // world, particles, shadows
  world.update(at, anc.body);
  for (const e of S.extra) {
    if (e.kind === 'dust') e.update(at, new THREE.Vector3(anc.feet.x, world.height(anc.feet.x, anc.feet.z), anc.feet.z));
    else if (e.kind === 'splash') e.update(at, new THREE.Vector3(anc.body.x, world.water ? world.water.level : anc.body.y, anc.body.z));
    else e.update(at, anc.body);
  }
  { // keep grass out of the lens: clear radius grows with camera height, never reaching the subject
    const cp = S.camera.position, gh = cp.y - world.height(cp.x, cp.z), dSub = Math.hypot(cp.x - anc.body.x, cp.z - anc.body.z);
    grassUniforms.grassNear.value = clamp(Math.min(0.55 + gh * 0.5, dSub * 0.45), 0.35, 3.0);
  }
  const rad = clamp(p.ext * 1.4, 6, 45);
  world.setShadowFocus(anc.body, rad);
  post.render(S.scene, S.camera);
  // screen-space track of the focus subject (0..1 coords) for overlays that follow it (rings, marks, callouts)
  const pr = (v) => { const q = v.clone().project(S.camera); return [+((q.x + 1) / 2).toFixed(4), +((1 - q.y) / 2).toFixed(4)]; };
  const top = pr(anc.top), feet = pr(anc.feet);
  window.lastTrack = { head: pr(anc.head), body: pr(anc.body), top, feet, h: +Math.abs(feet[1] - top[1]).toFixed(4) };
  return window.lastTrack;
};

window.grab = (q = 0.92) => canvas.toDataURL('image/jpeg', q);
window.engineReady = true;
