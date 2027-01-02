/* « Which Claws Are the Sharpest? » : suite de la vidéo la plus vue. 6 bêtes × 10 objets ; finale : le dragon ne résiste pas au point laser. */
const EP = {
  items: ['cheese', 'cake', 'pineapple', 'basketball', 'suitcase', 'fridge', 'piano', 'vending', 'concrete', 'diamond'],
  champs: [{ id: 'kitty', stop: 4 }, { id: 'owl', stop: 5 }, { id: 'lion', stop: 6 }, { id: 'polar', stop: 7 }, { id: 'trex', stop: 8 }, { id: 'dragon' }]
};
const DOT = [[34, 120, 700], [46, 200, 712], [56, 150, 704], [66, 262, 716], [76, 96, 706], [88, 300, 712], [98, 180, 700], [110, 180, 700]], dotAt = g => { let i = 0; while (i < DOT.length - 2 && g >= DOT[i + 1][0]) i++; const [a, x, y] = DOT[i], [b, X, Y] = DOT[i + 1], k = outk(ramp(g, b - 6, b)); return [lerp(x, X, k) + 2 * Math.sin(g * 1.7), lerp(y, Y, k) + 1.5 * Math.cos(g * 2.1)]; };
const FIN = {
  len: 126, laser: 1, hits: [54, 74, 96],
  title: g => g >= 44 ? 'LASER DOT' : null, mouth: g => g < 44 ? 3 : 7 + 4 * Math.abs(Math.sin(g * .3)),
  hand(g) { const up = { x: 372, y: 560, r: .7 }, h = FIN.hits.find(q => g < q + 7), [x] = dotAt(h === undefined ? g : h - 7); if (h === undefined) return { x: 380 + 4 * Math.sin(g), y: 585, r: .5 }; const k = g < h - 6 ? 0 : g < h ? ((g - h + 6) / 6) ** 1.6 : 1 - outk((g - h) / 7), dn = { x: x + 104, y: 690, r: -.22 }; return { x: lerp(up.x + 5 * Math.sin(g * .9), dn.x, k), y: lerp(up.y, dn.y, k) - 66 * Math.sin(Math.PI * k), r: lerp(up.r, dn.r, k) }; },
  draw(f, g) { for (let i = 0; i < 6; i++) if (g > 16) at(62 + i * 52, 728 - (i % 2) * 7, () => P('M0 9L-15 -7L-8 -17H8L15 -7Z', '#a5ecff', 4), rnd(i, 1) * 2 - 1, outk(ramp(g, 16 + i, 24 + i)) * (.8 + .5 * rnd(i, 2))); },
  over(f, g) { if (g < 34) return; const [x, y] = dotAt(g), s = 1 + .18 * Math.sin(g * 1.1); L(`M-40 250L${x} ${y}`, 9, '#3dff6a', .28); L(`M-40 250L${x} ${y}`, 3.5, '#c9ffd6', .8); c.fillStyle = RG(x, y, 88 * s, 'rgba(61,255,106,.95)', 'rgba(61,255,106,.35)', 'rgba(61,255,106,0)'); c.fillRect(x - 95, y - 95, 190, 190); E(x, y, 23 * s, 17 * s, '#3dff6a', 4.5); E(x, y, 11, 8, '#fff', 0); for (const h of FIN.hits) if (g >= h && g < h + 6) { const k = (g - h) / 6, [X] = dotAt(h - 7); for (let i = 0; i < 7; i++) { const a = 3.3 + i * .44; L(`M${X + Math.cos(a) * (30 + 46 * k)} ${718 + Math.sin(a) * (20 + 40 * k)}L${X + Math.cos(a) * (46 + 62 * k)} ${718 + Math.sin(a) * (30 + 56 * k)}`, 6, '#fff', 1 - k); } } }
};
