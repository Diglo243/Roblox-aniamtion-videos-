// Shot renderer for the edu3d pipeline: builds one shot from a JSON spec and renders deterministic frames.
// Page API (driven by edu3d/render.js through Playwright):
//   await setupShot(shot)   build world + subjects + camera rig
//   renderAt(t)             render the frame at shot-local time t (s)
//   grab(q)                 JPEG data URL of the canvas
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import { buildWorld, Particles } from './world.js';
import { createAnimal, anchors, SPECIES } from './animals.js';
import { CameraRig } from './camera.js';
import { Post } from './post.js';
import { clamp, lerp, smooth, easeInOut, rng, hash } from './lib.js';

const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920);
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const post = new Post(renderer, W, H, +(Q.get('msaa') ?? 4));

let S = null;
const gltfCache = new Map();
async function loadModel(url) {
  if (!gltfCache.has(url)) gltfCache.set(url, await new GLTFLoader().loadAsync(url));
  return gltfCache.get(url);
}

// external GLB animal wrapped in the same interface as procedural animals
async function modelAnimal(sub) {
  const gltf = await loadModel(sub.model);
  const obj = SkeletonUtils.clone(gltf.scene);
  const group = new THREE.Group(); group.add(obj);
  obj.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  const box = new THREE.Box3().setFromObject(obj); const size = box.getSize(new THREE.Vector3());
  const ref = SPECIES[sub.species]; const targetH = sub.height || (ref ? (ref.leg || ref.len * 0.4) + (ref.R || 0.3) * 2 : 1.2);
  const k = targetH / Math.max(size.y, 1e-3); obj.scale.setScalar(k); obj.position.y = -box.min.y * k;
  if (sub.modelYaw) obj.rotation.y = sub.modelYaw;
  const mixer = new THREE.AnimationMixer(obj);
  const pick = (act) => {
    const names = gltf.animations.map(a => a.name);
    const want = { run: ['gallop', 'run', 'sprint'], charge: ['gallop', 'run'], walk: ['walk'], eat: ['eat', 'graze'], roar: ['roar', 'attack', 'howl'], attack: ['attack', 'bite', 'jump'], sleep: ['sleep', 'death', 'lie'], idle: ['idle', 'idle_2', 'stand'] }[act] || [act, 'idle'];
    for (const w of want) { const i = names.findIndex(n => n.toLowerCase().includes(w)); if (i >= 0) return gltf.animations[i]; }
    return gltf.animations[0];
  };
  const clip = pick(sub.action || 'idle'); const action = clip ? mixer.clipAction(clip) : null; if (action) action.play();
  const dims = { height: size.y * k, length: Math.max(size.x, size.z) * k, width: Math.min(size.x, size.z) * k };
  return {
    group, dims, kind: 'model', species: sub.species, headR: dims.height * 0.15,
    update(t) { if (action) mixer.setTime(t); },
    locomotion(act) { return { walk: 1.4, run: 8, charge: 8, trot: 3, stalk: 0.6 }[act] || 0; },
    anchorsFn() { const b = new THREE.Box3().setFromObject(group); const c = b.getCenter(new THREE.Vector3()); const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(group.quaternion); const head = c.clone().addScaledVector(fwd, dims.length * 0.38); head.y = b.max.y - dims.height * 0.15; return { head, eye: head, mouth: head, body: c, feet: new THREE.Vector3(c.x, b.min.y, c.z), top: new THREE.Vector3(c.x, b.max.y, c.z), tail: c.clone().addScaledVector(fwd, -dims.length * 0.45) }; },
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
  const world = buildWorld(scene, env);
  const camera = new THREE.PerspectiveCamera(shot.camera?.fov || 38, W / H, 0.08, 2500);
  const subjects = [];
  const r = rng(String(shot.seed ?? shot.id));
  const addSubject = async (sub, idx) => {
    const a = sub.model ? await modelAnimal(sub) : createAnimal(sub.species, String(sub.seed ?? (sub.species + idx)), sub.overrides || {});
    const sc = sub.scale || 1; a.group.scale.setScalar(sc);
    a.dims = { height: a.dims.height * sc, length: a.dims.length * sc, width: a.dims.width * sc };
    a.headR = (a.sp && a.sp.head ? a.sp.head[0] : a.headR || a.dims.height * 0.14) * sc;
    if (a.sp && a.sp.kind === 'fish') a.headR = a.sp.R * sc * 0.9;
    if (a.sp && a.sp.kind === 'bird') a.headR = a.sp.R * 0.7 * sc;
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
      await addSubject({ species: h.species, action: hr() < 0.8 ? (h.action || 'idle') : (h.alt || 'eat'), pos: [(h.center?.[0] || 0) + Math.cos(ang) * d, (h.center?.[1] || 0) + Math.sin(ang) * d], heading: (h.heading ?? hr() * 6.28) + hr.range(-0.3, 0.3), scale: (h.scale || 1) * hr.range(0.85, 1.1), speedMul: hr.range(0.9, 1.1), seed: 'h' + i }, 100 + i);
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
    else { const surf = w.water ? w.water.heightAt(pos.x, pos.z, t) : 0; y = sub.y ?? (surf - a.dims.height * (a.dims.length > 5 ? 0.28 : 0.3)); if (sub.action === 'breach' || sub.action === 'jump') { const p = (at % 3) / 3; y = surf - a.dims.height + Math.sin(p * Math.PI) * a.dims.length * 0.9; } }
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
  const shake = (focus && focus.a._shake ? focus.a._shake * 0.5 : 0) + (S.fx.has('shake') ? 0.35 * Math.max(0, Math.sin(t * 3)) : 0) + (S.fx.has('stomp') && focus ? Math.max(0, Math.sin(at * 2 * Math.PI * 0.55)) ** 8 * 0.6 : 0);
  const p = rig.pose(t, anc, focus ? focus.a : { dims: { height: 1, length: 1, width: 1 } }, heading, { shake });
  // transitions (in / out): whip pan or zoom punch with motion blur
  let whipYaw = 0, zoomBlur = 0, whip = 0, flash = 0;
  const ti = shot.trans_in, to = shot.trans_out;
  if (ti && ti.kind !== 'cut') {
    const n = (ti.frames || 6) / 30, k = 1 - clamp(t / n, 0, 1), e = k * k;
    if (ti.kind === 'whip') { whipYaw = (ti.dir || 1) * 0.55 * e; whip = e * 1.2 * (ti.dir || 1); }
    if (ti.kind === 'zoom') { p.fov *= 1 - 0.35 * e; zoomBlur = e * 1.3; }
    if (ti.kind === 'flash') { flash = e * 0.9; zoomBlur = e * 0.4; }
    if (ti.kind === 'fade') { post.u.fade.value = e; }
  }
  if (to && to.kind !== 'cut') {
    const n = (to.frames || 6) / 30, k = clamp((t - (dur - n)) / n, 0, 1), e = k * k;
    if (to.kind === 'whip') { whipYaw += -(to.dir || 1) * 0.55 * e; whip += -e * 1.2 * (to.dir || 1); }
    if (to.kind === 'zoom') { p.fov *= 1 - 0.3 * e; zoomBlur = Math.max(zoomBlur, e * 1.3); }
    if (to.kind === 'flash') flash = Math.max(flash, e * 0.9);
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
  const rad = clamp(p.ext * 1.4, 6, 45);
  world.setShadowFocus(anc.body, rad);
  post.render(S.scene, S.camera);
};

window.grab = (q = 0.92) => canvas.toDataURL('image/jpeg', q);
window.engineReady = true;
