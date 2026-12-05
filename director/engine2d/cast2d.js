// Flat-cartoon looks for the « naître en … » series: our own designs in the style of the reference videos
// (big round heads, thin limbs, pastel clothes). Explicit looks by id, else converted from the 3D appearance.
const HERO = { skin: '#eab98f', hair: { style: 'buns', color: '#5a3420' }, top: '#ff8a1f', topType: 'jacket', inner: '#ffffff', collar: '#ffffff', pants: '#2f4a7a', shoes: '#ffffff' };
export const CAST2D = {
  bebe: { skin: '#eab98f', hair: { style: 'baby', color: '#5a3420' }, top: '#ff9a3c', topType: 'onesie', sleeveColor: '#ff9a3c', shoes: '#ff9a3c', baby: true, headband: '#ff9a3c', bow: '#fff3e0', scale: 0.5 },
  enfant: { ...HERO, scale: 0.72 },
  ado: { ...HERO, scale: 0.88 },
  lila: { ...HERO, scale: 1.0 },
  papa_bruno: { skin: '#eab98f', hair: { style: 'short', color: '#6b4226' }, beard: 'stubble', top: '#3fbf4a', topType: 'shirt', pants: '#d8bb8c', shoes: '#ffffff', sleeves: 'short', build: 'wide', scale: 1.08 },
  maman_sofia: { skin: '#e6b086', hair: { style: 'bun', color: '#4a2a1a' }, top: '#e8742a', topType: 'cardigan', inner: '#fff3e0', pants: '#3a4a6a', shoes: '#ffffff', earrings: true, scale: 1.0 },
  mamie_rose: { skin: '#f2cfae', hair: { style: 'bun', color: '#ececec' }, glasses: true, top: '#f4f6ff', topType: 'dress', sleeves: 'short', sleeveColor: '#f4f6ff', shoes: '#c9a77a', earrings: true, scale: 0.95 },
  papi: { skin: '#e9b48a', hair: { style: 'bald', color: '#dcdcdc' }, glasses: true, mustache: true, top: '#ffffff', topType: 'shirt', pants: '#7a7a7a', shoes: '#5a3a22', scale: 1.0 },
  soeur: { skin: '#eab98f', hair: { style: 'braid', color: '#3b2314' }, top: '#2aa89a', topType: 'jacket', inner: '#ffffff', pants: '#2b3a68', shoes: '#ffffff', scale: 0.8 },
  soeur_ado: { skin: '#eab98f', hair: { style: 'braid', color: '#3b2314' }, top: '#2aa89a', topType: 'jacket', inner: '#ffffff', pants: '#2b3a68', shoes: '#ffffff', scale: 1.0 },
  maitresse: { skin: '#f2cfae', hair: { style: 'bun', color: '#b9b9b9' }, glasses: true, top: '#a1887f', topType: 'cardigan', inner: '#ffffff', pants: '#4e4e4e', shoes: '#5a3a22', scale: 1.0 },
  amie: { skin: '#f5cfa9', hair: { style: 'pigtails', color: '#b33a1a' }, top: '#f48fb1', topType: 'hoodie', pants: '#3949ab', shoes: '#ffffff', scale: 0.88 },
  crush: { skin: '#eab98f', hair: { style: 'short', color: '#4a2c17' }, hat: 'cap', hatColor: '#1e88e5', top: '#1e88e5', topType: 'tshirt', design: 'stripes', sleeves: 'short', pants: '#2b2b2b', shoes: '#ffffff', scale: 0.92 },
  chanteur: { skin: '#eab98f', hair: { style: 'short', color: '#2b1b10' }, glasses: true, glassesColor: '#111', top: '#262626', topType: 'jacket', inner: '#ffffff', collar: '#262626', pants: '#1f3a68', shoes: '#111111', scale: 1.0 },
  trombone: { skin: '#f5cfa9', hair: { style: 'bald', color: '#d9d9d9' }, mustache: true, top: '#5d7b9a', topType: 'shirt', pants: '#2b2b2b', shoes: '#5a3a22', scale: 1.0 },
  accordeon: { skin: '#e6b086', hair: { style: 'short', color: '#9a9a9a' }, beard: 'full', top: '#8d3a3a', topType: 'plaid', pants: '#2b2b2b', shoes: '#5a3a22', scale: 1.0 },
  bourre: { skin: '#d6995f', hair: { style: 'short', color: '#2b1b10' }, hat: 'cap', hatColor: '#e8433a', top: '#fdd835', topType: 'tshirt', sleeves: 'short', pants: '#3f51b5', shoes: '#ffffff', scale: 1.0 },
  patron: { skin: '#f5cfa9', hair: { style: 'bald', color: '#3e2723' }, mustache: true, top: '#4e5e70', topType: 'apron', inner: '#ffffff', pants: '#2b2b2b', shoes: '#111111', build: 'wide', scale: 1.0 },
  client: { skin: '#eab98f', hair: { style: 'short', color: '#8a8a8a' }, glasses: true, top: '#e8eef4', topType: 'shirt', pants: '#3a4a6a', shoes: '#5a3a22', scale: 1.0 },
  dame: { skin: '#f5cfa9', hair: { style: 'bob', color: '#b33a1a' }, glasses: true, top: '#5e6d7f', topType: 'cardigan', inner: '#ffffff', pants: '#2b2b2b', shoes: '#111111', scale: 1.0 },
  prof: { skin: '#7a4a2a', hair: { style: 'bun', color: '#111111' }, top: '#2e7d32', topType: 'cardigan', inner: '#ffffff', pants: '#2b2b2b', shoes: '#111111', earrings: true, scale: 1.0 },
};
const HAIR = { cap: 'short', side: 'short', mohawk: 'spiky', none: 'bald' };
export function look2d(id, c = {}) {
  if (CAST2D[id]) return c.app2d ? { ...CAST2D[id], ...c.app2d } : CAST2D[id];
  if (c.app2d && c.app2d.skin) return c.app2d;
  const a = c.appearance || {};
  const hs = a.hair?.style || (c.gender === 'f' ? 'long' : 'short');
  const d = a.shirtDesign || 'none';
  const out = {
    skin: a.skin || '#eab98f', hair: { style: HAIR[hs] || hs, color: a.hair?.color || '#3b2314' },
    top: a.shirt || '#3d7bd9', pants: a.pants || '#2b3a68', shoes: a.shoes || '#ffffff', sleeves: a.sleeves === 'long' ? 'long' : 'short',
    topType: a.dress ? 'dress' : d === 'hoodie' ? 'hoodie' : d === 'leather' ? 'jacket' : (a.sleeves === 'long' ? 'shirt' : 'tshirt'),
    design: d === 'stripe' ? 'stripes' : d === 'heart' ? 'heart' : undefined, inner: a.trim || '#ffffff',
    glasses: a.accessory === 'glasses' || a.accessory === 'sunglasses', mustache: !!a.mustache, scale: a.scale || 1,
  };
  if (hs === 'cap') { out.hat = 'cap'; out.hatColor = a.shirt; }
  if (out.topType === 'tshirt' || out.topType === 'dress') out.sleeves = 'short';
  return out;
}
