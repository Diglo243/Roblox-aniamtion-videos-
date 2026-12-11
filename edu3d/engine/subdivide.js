// Loop subdivision for (skinned) glTF meshes: turns faceted low-poly models into smooth, rounded ones.
// Skin indices/weights of new edge vertices merge both parents' influences (top 4, renormalised), so the
// subdivided mesh still deforms with the original skeleton. Boundary (open) edges stay put: no cracks
// between the separate material parts of a model.
import * as THREE from 'three';

function weld(geo) {
  const p = geo.attributes.position, idxIn = geo.index ? geo.index.array : null;
  geo.computeBoundingBox(); const tol = (geo.boundingBox.getSize(new THREE.Vector3()).length() || 1) * 1e-5, inv = 1 / tol;
  const map = new Map(), remap = new Int32Array(p.count), keep = [];
  for (let i = 0; i < p.count; i++) {
    const k = `${Math.round(p.getX(i) * inv)},${Math.round(p.getY(i) * inv)},${Math.round(p.getZ(i) * inv)}`;
    let j = map.get(k); if (j === undefined) { j = keep.length; map.set(k, j); keep.push(i); } remap[i] = j;
  }
  const tri = []; const n = idxIn ? idxIn.length : p.count;
  for (let t = 0; t < n; t += 3) {
    const a = remap[idxIn ? idxIn[t] : t], b = remap[idxIn ? idxIn[t + 1] : t + 1], c = remap[idxIn ? idxIn[t + 2] : t + 2];
    if (a !== b && b !== c && a !== c) tri.push(a, b, c);
  }
  return { keep, tri };
}

export function loopSubdivide(geo, levels = 1) {
  let { keep, tri } = weld(geo);
  const P = geo.attributes.position, SI = geo.attributes.skinIndex, SW = geo.attributes.skinWeight;
  let pos = keep.map(i => [P.getX(i), P.getY(i), P.getZ(i)]);
  let skin = SI ? keep.map(i => { const m = new Map(); for (let k = 0; k < 4; k++) { const w = SW.getComponent(i, k); if (w > 0) m.set(SI.getComponent(i, k), (m.get(SI.getComponent(i, k)) || 0) + w); } return m; }) : null;
  for (let L = 0; L < levels; L++) {
    const nv = pos.length, edges = new Map(), neigh = Array.from({ length: nv }, () => new Set());
    const ek = (a, b) => a < b ? a * nv + b : b * nv + a;
    for (let t = 0; t < tri.length; t += 3) for (let e = 0; e < 3; e++) {
      const a = tri[t + e], b = tri[t + (e + 1) % 3], c = tri[t + (e + 2) % 3]; const k = ek(a, b);
      let E = edges.get(k); if (!E) { E = { a, b, opp: [] }; edges.set(k, E); } E.opp.push(c);
      neigh[a].add(b); neigh[b].add(a);
    }
    const boundary = new Uint8Array(nv);
    for (const E of edges.values()) if (E.opp.length !== 2) { boundary[E.a] = 1; boundary[E.b] = 1; }
    const npos = pos.map((v, i) => {
      if (boundary[i]) return v.slice();
      const N = [...neigh[i]], n = N.length; if (!n) return v.slice();
      const beta = n === 3 ? 3 / 16 : 3 / (8 * n); const o = [v[0] * (1 - n * beta), v[1] * (1 - n * beta), v[2] * (1 - n * beta)];
      for (const j of N) { o[0] += pos[j][0] * beta; o[1] += pos[j][1] * beta; o[2] += pos[j][2] * beta; }
      return o;
    });
    const nskin = skin ? skin.slice() : null;
    for (const E of edges.values()) {
      const A = pos[E.a], B = pos[E.b]; let v;
      if (E.opp.length === 2) { const C = pos[E.opp[0]], D = pos[E.opp[1]]; v = [0, 1, 2].map(k => 0.375 * (A[k] + B[k]) + 0.125 * (C[k] + D[k])); }
      else v = [0, 1, 2].map(k => 0.5 * (A[k] + B[k]));
      E.id = npos.length; npos.push(v);
      if (nskin) { const m = new Map(); for (const src of [skin[E.a], skin[E.b]]) for (const [j, w] of src) m.set(j, (m.get(j) || 0) + w * 0.5); nskin.push(m); }
    }
    const ntri = [];
    for (let t = 0; t < tri.length; t += 3) {
      const a = tri[t], b = tri[t + 1], c = tri[t + 2];
      const ab = edges.get(ek(a, b)).id, bc = edges.get(ek(b, c)).id, ca = edges.get(ek(c, a)).id;
      ntri.push(a, ab, ca, b, bc, ab, c, ca, bc, ab, bc, ca);
    }
    pos = npos; tri = ntri; skin = nskin;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos.flat(), 3));
  if (skin) {
    const si = new Uint16Array(pos.length * 4), sw = new Float32Array(pos.length * 4);
    skin.forEach((m, i) => { const top = [...m.entries()].sort((x, y) => y[1] - x[1]).slice(0, 4); const s = top.reduce((u, x) => u + x[1], 0) || 1; top.forEach(([j, w], k) => { si[i * 4 + k] = j; sw[i * 4 + k] = w / s; }); });
    g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4));
  }
  g.setIndex(tri); g.computeVertexNormals(); g.userData.smoothed = true;
  for (const gr of geo.groups || []) void gr; // single-material primitives only (glTF primitives are split per material)
  return g;
}
