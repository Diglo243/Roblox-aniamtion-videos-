// Cinematic camera grammar: framing by shot size + named camera moves, all eased (never linear),
// with handheld micro-motion, impact shakes, terrain / water avoidance.
import * as THREE from 'three';
import { clamp, lerp, smooth, smoother, easeInOut, easeOut, easeIn, easeOutExpo, noise1 } from './lib.js';

const DEG = Math.PI / 180;
// fraction of the frame HEIGHT covered by the framed extent
export function framedExtent(size, a, viewAngle = 0.66) {
  const d = a.dims, headR = a.headR || Math.max(0.12, d.height * 0.14);
  // projected width of the body seen from this azimuth, converted to the frame height it needs in 9:16
  const projW = Math.abs(Math.sin(viewAngle)) * d.length + Math.abs(Math.cos(viewAngle)) * d.width;
  const len = projW * (16 / 9) / 1.25;
  switch (size) {
    case 'xclose': return headR * 2.6;
    case 'close': return Math.max(headR * 5.0, d.height * 0.42);
    case 'medium_close': return Math.max(d.height * 0.85, headR * 7);
    case 'medium': return Math.max(d.height * 1.35, len * 1.25);
    case 'wide': return Math.max(d.height * 3.4, len * 2.0, 5);
    case 'extreme_wide': return Math.max(d.height * 9, len * 5, 20);
    default: return Math.max(d.height * 1.35, len * 1.25);
  }
}
const SIZE_ORDER = ['xclose', 'close', 'medium_close', 'medium', 'wide', 'extreme_wide'];
export function sizeStep(size, k) { const i = SIZE_ORDER.indexOf(size); return SIZE_ORDER[clamp((i < 0 ? 3 : i) + k, 0, SIZE_ORDER.length - 1)]; }

function distFor(extent, fov) { return extent / (2 * Math.tan(fov * DEG / 2)); }

export class CameraRig {
  constructor(camera, spec, world, duration) {
    this.cam = camera; this.spec = spec; this.world = world; this.dur = duration;
    this.fov0 = spec.fov || 38; this.shakeE = 0;
    this.seed = spec.seed || 1;
  }
  // a: focus animal (with anchors fn), anc: anchors at this frame, heading: subject heading (rad)
  pose(t, anc, a, heading, extra = {}) {
    const s = this.spec, u = clamp(t / this.dur, 0, 1);
    const move = s.move || 'push_in';
    const side = s.side ?? 1;
    const angleDeg = { front: 8, three_quarter: 38, side: 88, back: 165, rear_three_quarter: 140 }[s.angle || 'three_quarter'] ?? 38;
    let az = heading + side * angleDeg * DEG; // camera azimuth around subject (0 = in front of the animal)
    let elev = { eye: 6, low: -6, ground: -14, high: 26, top: 72 }[(this.world && this.world.underwater && s.elev === 'ground') ? 'low' : (s.elev || 'eye')] ?? 6;
    let fov = this.fov0;
    let size = s.size || 'medium';
    let targetKey = s.target || (size === 'xclose' ? 'eye' : size === 'close' ? 'head' : 'body');
    let ext = framedExtent(size, a, angleDeg * DEG);
    let distMul = 1, tgtLerp = null, lat = 0, rise = 0, fovMul = 1, roll = 0;
    const E = s.ease === 'out' ? easeOut : s.ease === 'smooth' ? smoother : easeInOut;
    switch (move) {
      case 'push_in': distMul = lerp(1.32, 0.86, E(u)); break;
      case 'slow_push': distMul = lerp(1.12, 0.94, E(u)); break;
      case 'pull_out': case 'reveal': {
        const e = E(u); const ext2 = framedExtent(s.toSize || sizeStep(size, 2), a, angleDeg * DEG);
        ext = lerp(ext, ext2, e); elev = lerp(elev, s.toElev ?? (elev + 18), e);
        tgtLerp = { from: targetKey, to: 'body', k: smooth(u * 1.4) }; break; }
      case 'crash_zoom': {
        const at = s.crashAt ?? 0.3; const k = easeOutExpo(clamp((u - at) / (0.22 / Math.max(this.dur, 0.5)), 0, 1));
        distMul = lerp(1.05, 1.0, u); fovMul = lerp(1, s.crashTo || 0.42, k);
        if (u > at && u < at + 0.12) this.shakeE = Math.max(this.shakeE, 0.6 * (1 - (u - at) / 0.12));
        break; }
      case 'truck_left': case 'truck_right': case 'truck': { const dir = move === 'truck_left' ? -1 : move === 'truck_right' ? 1 : side; lat = lerp(-0.42, 0.42, E(u)) * dir; break; }
      case 'orbit': az += (s.orbitDeg ?? 55) * DEG * side * (E(u) - 0.5); distMul = lerp(1.05, 0.95, u); break;
      case 'crane_up': elev = lerp(elev - 10, elev + 28, E(u)); rise = 0; distMul = lerp(0.95, 1.12, E(u)); break;
      case 'crane_down': elev = lerp(elev + 32, elev, E(u)); distMul = lerp(1.2, 1.0, E(u)); break;
      case 'tilt_up': case 'tilt_reveal': tgtLerp = { from: 'feet', to: 'head', k: E(u) }; elev = lerp(-4, -10, u); break;
      case 'low_angle': elev = -12; distMul = lerp(1.1, 0.9, E(u)); break;
      case 'top_down': elev = 78; az += 30 * DEG * (u - 0.5) * side; distMul = lerp(1.15, 0.95, E(u)); break;
      case 'dolly_zoom': { const k = E(u); fovMul = lerp(1.25, 0.6, k); distMul = 1 / fovMul * 1.0; break; }
      case 'tracking': case 'follow': distMul = lerp(1.0, 0.92, u); lat = Math.sin(u * Math.PI) * 0.06; break;
      case 'follow_behind': az = heading + Math.PI + side * 15 * DEG; elev = 12; distMul = lerp(1.0, 0.9, u); break;
      case 'drift': default: distMul = lerp(1.04, 0.97, E(u)); lat = lerp(-0.05, 0.05, E(u)) * side; break;
    }
    fov = this.fov0 * fovMul;
    // framing distance uses the BASE fov for crash zooms (that is the point: the image magnifies) and dolly zoom
    const baseFov = (move === 'crash_zoom' || move === 'dolly_zoom') ? this.fov0 : fov;
    // measured from the body surface facing the lens, not its centre (a long animal seen from the front reaches ~half its length towards us)
    const depth = a && a.dims ? (Math.abs(Math.cos(angleDeg * DEG)) * a.dims.length + Math.abs(Math.sin(angleDeg * DEG)) * a.dims.width) * 0.5 : 0;
    const dist = distFor(ext, baseFov) * distMul * (s.distMul || 1) + depth * (targetKey === 'body' ? 0.9 : 0);
    let target = anc[targetKey] ? anc[targetKey].clone() : anc.body.clone();
    if (tgtLerp) target = (anc[tgtLerp.from] || anc.body).clone().lerp(anc[tgtLerp.to] || anc.body, tgtLerp.k);
    if (s.targetOffset) target.add(new THREE.Vector3(...s.targetOffset));
    // keep the subject slightly above frame centre so captions (lower third) never cover it
    const frameShift = (s.frameY ?? 0.1) * ext;
    const pos = new THREE.Vector3(
      Math.sin(az) * Math.cos(elev * DEG), Math.sin(elev * DEG), Math.cos(az) * Math.cos(elev * DEG)).multiplyScalar(dist).add(target);
    pos.y += rise;
    // lateral move perpendicular to view
    const fwd = target.clone().sub(pos).normalize(); const right = new THREE.Vector3().crossVectors(fwd, new THREE.Vector3(0, 1, 0)).normalize();
    pos.addScaledVector(right, lat * dist);
    const look = target.clone(); look.y -= frameShift; look.addScaledVector(right, lat * dist * 0.2); // 0 = subject locked at centre, 1 = pure parallel truck (subject slides out)
    // handheld micro motion + shakes
    const hh = (s.handheld ?? 0.35) * dist * 0.006 + 0.002;
    const sh = (this.shakeE + (extra.shake || 0)) * dist * 0.02;
    pos.x += noise1(t * 0.6, this.seed) * hh + noise1(t * 22, this.seed + 3) * sh;
    pos.y += noise1(t * 0.5, this.seed + 1) * hh * 0.7 + noise1(t * 25, this.seed + 4) * sh;
    pos.z += noise1(t * 0.55, this.seed + 2) * hh;
    look.x += noise1(t * 0.45, this.seed + 7) * hh * 0.6 + noise1(t * 21, this.seed + 8) * sh * 0.5;
    look.y += noise1(t * 0.4, this.seed + 9) * hh * 0.6 + noise1(t * 24, this.seed + 10) * sh * 0.5;
    this.shakeE *= 0.9;
    // never inside the subject: push the lens out of its footprint (ellipse along its heading, below its back)
    const dm = a && a.dims;
    if (dm && anc.body && anc.top) {
      const hx = Math.sin(heading || 0), hz = Math.cos(heading || 0), cx = anc.body.x, cz = anc.body.z;
      const ea = dm.length * 0.62 + 0.25, eb = Math.max(dm.width, dm.length * 0.3) * 0.62 + 0.25;
      const inside = (q) => { const dx = q.x - cx, dz = q.z - cz, u = dx * hx + dz * hz, v = -dx * hz + dz * hx; return (u * u) / (ea * ea) + (v * v) / (eb * eb) < 1; };
      if (pos.y < anc.top.y + 0.3 && inside(pos)) {
        const dir = new THREE.Vector3(pos.x - cx, 0, pos.z - cz); if (dir.lengthSq() < 1e-6) dir.set(Math.sin(az), 0, Math.cos(az)); dir.normalize();
        for (let k = 0; k < 60 && inside(pos); k++) pos.addScaledVector(dir, Math.max(ea, eb) * 0.05);
      }
    }
    // terrain / water avoidance
    const w = this.world; const gy = w.height(pos.x, pos.z);
    const minY = (w.underwater ? gy + 0.4 : gy + Math.max(0.25, dist * 0.02));
    if (pos.y < minY) pos.y = minY;
    if (w.water && !w.underwater && !s.underwaterCam) { const wl = w.water.level + 0.45; if (pos.y < wl) pos.y = wl; }
    if (w.underwater && pos.y > 14) pos.y = 14;
    roll = (s.dutch || 0) * DEG + noise1(t * 0.35, this.seed + 11) * 0.004 * (s.handheld ?? 0.35);
    return { pos, look, fov, roll, dist, size, ext };
  }
  apply(p, whipYaw = 0) {
    const c = this.cam;
    c.fov = p.fov; c.updateProjectionMatrix();
    c.position.copy(p.pos); c.up.set(0, 1, 0); c.lookAt(p.look);
    if (whipYaw) c.rotateY(whipYaw);
    if (p.roll) c.rotateZ(p.roll);
  }
}
