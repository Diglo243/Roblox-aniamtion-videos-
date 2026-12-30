/* Les objets. Repère écran, pointe à x=0, vers la gauche ; axe y=0. q = écrasement 0..1. sil = silhouette (Path2D), draw, chip = couleurs d'éclats,
   a = angle de contact (mâchoire haute), rod = tige métallique jusqu'à x=-rod, snd = matière pour le son. */
'use strict';
const ell2 = (x, y, a, b) => { const p = new Path2D(); p.ellipse(x, y, a, b, 0, 0, 7); return p; };
const ITEMS = {
  marshmallow: { en: 'MARSHMALLOW', fr: 'CHAMALLOW', a: 14, snd: 'soft', chip: ['#ffe3ee', '#ffc3d8', '#fff'], in: '#fff', wood: 158,
    sil: q => { const n = 26 * q; return new Path2D(`M-140 -47Q-158 -47 -158 -30V30Q-158 48 -140 48C-120 48 -112 ${48 - n} -92 ${46 - n}C-60 ${44 - n * .7} -30 ${48 - n * .3} -14 48Q0 46 0 30V-30Q0 -48 -14 -48C-30 ${-48 + n * .3} -60 ${-44 + n * .7} -92 ${-46 + n}C-112 ${-48 + n} -120 -47 -140 -47Z`); },
    draw(s, q) { P(s, '#fff0f6', 0); inside(s, () => { L('M-160 -20C-110 -18 -100 -10 -60 -16S0 -20 4 -20M-160 14C-110 14 -100 6 -60 12S0 16 4 16M-160 44H4', 12, '#ffb7d0'); L('M-130 -38H-30', 6, '#fff'); }); } },
  carrot: { en: 'CARROT', fr: 'CAROTTE', a: 11, snd: 'crisp', chip: ['#ff9a3c', '#ffc27a', '#f07a12'], in: '#ffc27a', grip: 38,
    sil: () => new Path2D('M-420 -40C-300 -42 -160 -40 -90 -34C-40 -28 0 -16 0 0C0 16 -40 27 -90 32C-160 40 -300 40 -420 38Z'),
    draw(s) { P(s, G(-40, 40, '#ffa23a', '#f97e17', '#e0660b'), 0); inside(s, () => { L('M-240 -28C-150 -30 -100 -26 -46 -20', 5, '#ffd29a', .8); L('M-330 -18q-7 10 0 20M-300 6q-7 10 0 18M-276 12q-6 8 0 16M-245 -16q-8 10 0 20M-200 -6q-8 10 0 20M-172 6q-7 10 0 18M-150 12q-5 8 0 14M-104 -14q-8 10 0 20M-60 6q-7 8 0 16', 3.5, '#b84e08'); }); } },
  finger: { en: 'HUMAN FINGER', fr: 'DOIGT HUMAIN', a: 13, snd: 'flesh', gore: 1, chip: ['#d3182f', '#b01226', '#e8334a'], in: '#b01226', grip: 38,
    sil: q => new Path2D(`M-420 -38C-330 -34 -290 -30 -240 -30C-200 -46 -170 -34 -130 -30C-100 ${-36 + 8 * q} -40 -34 -20 -26C6 -14 6 16 -16 24C-50 34 -90 ${26 - 8 * q} -130 30C-190 46 -230 40 -290 38C-340 38 -380 40 -420 40Z`),
    draw(s, q) {
      P(s, G(-40, 42, '#fbc4a0', '#ef9a74', '#e2835e'), 0); inside(s, () => {
        c.fillStyle = RG(-30, -4, 40, '#ff7d6899', '#ff7d6800'); c.fillRect(-90, -50, 100, 100); if (q > .15) { c.globalAlpha = ramp(q, .15, .7); c.fillStyle = RG(-95, 0, 62, '#e5202fdd', '#e5202f77', '#e5202f00'); c.fillRect(-170, -60, 150, 120); c.globalAlpha = 1; }
        L('M-420 14C-330 -2 -260 20 -150 10', 5, '#b78f9c', .8); L('M-196 -32q12 14 4 30M-184 -34q12 14 4 30M-172 -32q12 14 4 30M-106 -26q8 10 2 20M-96 -26q8 10 2 20M-190 24l-5 12', 4, '#c26a48');
        for (let i = 0; i < 38; i++) { const x = -225 - rnd(i, 3) * 190, y = -26 + rnd(i, 4) * 46; L(`M${x} ${y}q9 1 11 9`, 2.6, '#6b3b22'); } if (c.fillText) L('M-226 22l10 14M-236 26l10 13M-260 26l10 12', 2.6, '#6b3b22');
      });
      P('M-74 -33C-50 -36 -26 -33 -14 -24C-6 -16 -14 -13 -26 -14C-46 -14 -66 -16 -72 -22C-76 -26 -78 -30 -74 -33Z', '#ffe6df', 4);
    } },
  icicle: { en: 'ICICLE', fr: 'STALACTITE', a: 9, snd: 'glass', chip: ['#e9fbff', '#bdeeff', '#fff'], in: '#e9fbff', grip: 38,
    sil: () => new Path2D('M-420 -34C-360 -30 -320 -34 -280 -30C-230 -34 -190 -24 -150 -24C-110 -18 -60 -10 0 0C-50 14 -100 14 -140 22C-190 20 -230 32 -280 30C-330 36 -380 32 -420 34Z'),
    draw(s) { P(s, G(-32, 32, '#d6f6ff', '#93dcfa', '#5fb9ec'), 0); inside(s, () => { L('M-420 -16C-330 -10 -280 -20 -200 -12S-100 -8 -60 -4M-400 10C-320 6 -260 16 -170 8M-300 22C-260 18 -230 24 -200 20', 4, '#fff', .85); L('M-360 0C-300 4 -260 -4 -220 2', 3, '#4aa6de', .7); }); } },
  walnut: { en: 'WALNUT', fr: 'NOIX', a: 17, snd: 'shell', chip: ['#c98a45', '#f1d19a', '#8a5520'], in: '#f1d19a', rod: 170,
    sil: () => ell2(-93, 0, 93, 58),
    draw(s) { P(s, G(-58, 58, '#d79a52', '#b87a34', '#8a5520'), 0); inside(s, () => { L('M-186 0C-140 10 -90 -6 0 6', 5, '#5f360f'); for (let i = 0; i < 26; i++) { const x = -175 + rnd(i, 1) * 165, y = -48 + rnd(i, 2) * 96, a = rnd(i, 5) * 6; L(`M${x} ${y}q${Math.cos(a) * 12} ${Math.sin(a) * 12} ${Math.cos(a + .9) * 24} ${Math.sin(a + .9) * 20}`, 3, '#7b4a18'); } L('M-140 -42Q-95 -56 -50 -40', 5, '#f0c383', .7); }); } },
  femur: { en: 'COW FEMUR', fr: 'FÉMUR DE VACHE', a: 13, snd: 'bone', chip: ['#fff4d6', '#e4cf9f', '#a33a35'], in: '#a5333a', grip: 28,
    sil: () => new Path2D('M-420 -28L-70 -26C-56 -28 -54 -42 -30 -42C-4 -42 4 -22 -4 -10C-10 -2 -8 4 -2 14C6 34 -12 44 -30 42C-52 40 -56 28 -72 26L-420 28Z'),
    draw(s) { P(s, G(-42, 42, '#fbf0d2', '#ead9ae', '#cdb583'), 0); inside(s, () => { c.fillStyle = RG(-338, 6, 34, '#ef8f7ccc', '#ef8f7ccc', '#ef8f7c00'); c.fillRect(-380, -40, 80, 80); for (let i = 0; i < 26; i++) { const x = -330 + rnd(i, 7) * 250, y = -18 + rnd(i, 8) * 36; L(`M${x} ${y}h${8 + rnd(i, 9) * 16}`, 2.6, '#bda06a'); } }); } },
  shell: { en: 'TURTLE SHELL', fr: 'CARAPACE', a: 16, snd: 'shell', chip: ['#6aa53a', '#d8cf8c', '#3f7a2a'], in: '#d8cf8c', rod: 215,
    sil: () => new Path2D('M-232 36C-226 -20 -180 -50 -118 -50C-50 -50 -6 -18 0 36C-60 54 -170 54 -232 36Z'),
    draw(s) { P(s, '#d8cf8c', 0); const t = 'M-232 36C-226 -20 -180 -50 -118 -50C-50 -50 -6 -18 0 36Z'; P(t, G(-50, 40, '#86bf4a', '#5b9c37', '#3f7a2a'), 5); inside(t, () => { L('M-226 4C-160 -14 -80 -14 -4 4M-180 -40Q-194 0 -188 40M-122 -52Q-132 0 -126 40M-62 -44Q-54 0 -58 40', 5, '#24501c'); L('M-168 14l12 -8l12 8M-104 12l12 -8l12 8M-44 14l12 -8l12 8', 4, '#a5d86a'); L('M-146 -40H-90', 6, '#c8ef8c', .8); }); } },
  brick: { en: 'BRICK', fr: 'BRIQUE', a: 17, snd: 'stone', chip: ['#b8432c', '#7d2a1c', '#d9684a'], in: '#d9684a', rod: 235,
    sil: () => rr(-244, -46, 244, 94, 6),
    draw(s) { P(s, G(-46, 48, '#d25638', '#b8432c', '#96331f'), 0); inside(s, () => { L('M-240 -40H0', 6, '#ea8260', .7); for (let i = 0; i < 40; i++) E(-240 + rnd(i, 1) * 236, -40 + rnd(i, 2) * 82, 1.5 + rnd(i, 3) * 2.5, 1.5 + rnd(i, 3) * 2, i % 2 ? '#e88a68' : '#7d2a1c', 0); }); [-192, -125, -58].forEach(x => E(x, 2, 21, 23, '#541610', 5)); } },
  ball: { en: 'BOWLING BALL', fr: 'BOULE DE BOWLING', a: 20, snd: 'stone', chip: ['#5a35c0', '#a98df0', '#c9b8ff'], in: '#a98df0', rod: 130,
    sil: () => ell2(-72, 0, 71, 71),
    draw(s) { P(s, RG(-50, -22, 105, '#7a4fe6', '#5530bd', '#2f1a78'), 0); inside(s, () => { L('M-150 -34C-110 -46 -90 -24 -50 -36S0 -40 10 -34M-150 -4C-110 -16 -90 8 -50 -4S0 -10 10 -4M-150 28C-110 16 -90 40 -50 28S0 22 10 28M-130 56C-100 44 -80 64 -40 54', 5, '#8f6cf2', .7); }); [[-116, -4], [-98, -22], [-96, 4]].forEach(([x, y]) => E(x, y, 8, 9, '#0c0a22', 0)); L('M-62 -52L-34 -42', 8, '#e6dcff', .9); } },
  pipe: { en: 'STEEL PIPE', fr: 'TUYAU EN ACIER', a: 12, snd: 'metal', chip: ['#c9d3e2', '#8794ab', '#fff'], in: '#dfe7f2', grip: 36,
    sil: q => new Path2D(`M-420 -38H-170C-140 -38 -130 ${-38 + 12 * q} -100 ${-38 + 13 * q}S-50 -38 -16 -38C4 -38 4 38 -16 38C-50 38 -70 ${38 - 13 * q} -100 ${38 - 13 * q}S-140 38 -170 38H-420Z`),
    draw(s) { P(s, G(-38, 38, '#8f9cb4', '#d6deea', '#9aa7bd', '#5d6a84'), 0); inside(s, () => { L('M-420 -22H-30', 6, '#f4f8ff', .75); L('M-420 24H-30', 3, '#48536c', .5); L('M-232 -38q-10 38 0 76M-220 -38q-10 38 0 76M-208 -38q-10 38 0 76', 4, '#48536c'); }); E(-16, 0, 15, 38, '#3d4964', 5); E(-14, 0, 8, 28, '#151b33', 0); } }
};
/* pince chirurgicale + tige */
function forceps(it, dx) {
  c.save(); c.translate(dx, 0); const m = () => GX(0, -60, 0, 60, '#eef2f8', '#b9c2d2', '#7d889e');
  if (it.rod) { P(new Path2D(`M-460 -13H${-it.rod}V13H-460Z`), G(-13, 13, '#6f7b93', '#aab4c6', '#56617a'), 5); P('M-460 -40L-318 -38C-296 -36 -280 -22 -274 -11C-300 -9 -340 -8 -460 -9Z', m(), 5); P('M-460 40L-318 38C-296 36 -280 22 -274 11C-300 9 -340 8 -460 9Z', m(), 5); L('M-312 -13v-10M-305 -13v-10M-298 -13v-10M-291 -13v-9M-284 -13v-8M-312 13v10M-305 13v10M-298 13v10M-291 13v9M-284 13v8', 2.6); L('M-440 -28H-330', 4, '#fff', .8); }
  else { if (it.wood) P(new Path2D(`M-460 -7H${-it.wood}V7H-460Z`), '#c99a4c', 5); const g = it.grip || 34; for (const s of [-1, 1]) { c.save(); c.scale(1, s); c.translate(0, g - 34); P('M-460 62C-380 68 -330 66 -310 60C-280 54 -256 44 -248 34C-300 33 -380 34 -460 30Z', s < 0 ? '#e4e9f1' : '#7f8aa0', 5); L('M-296 37v11M-288 37v10M-280 37v9M-272 37v8M-264 37v6', 2.6); L('M-440 54H-330', 4, '#fff', .6); c.restore(); } }
  c.restore();
}
/* fissures : n traits en zigzag depuis les bords haut/bas de la zone de morsure */
const CR = [...Array(7).keys()].map(i => { const top = i % 2, x = -112 + i * 15; return { x, top, z: [...Array(6).keys()].map(k => (rnd(i, k + 20) - .5) * 18) }; });
function drawItem(it, x, y, o) {
  c.save(); c.translate(x, y); o.fromForceps !== false && forceps(it, 0); const s = it.sil(o.q || 0), broken = o.broken;
  const zig = [-60, -44, -30, -14, 2, 16, 32, 46, 60].map((yy, i) => [(i % 2 ? -134 : -112) + rnd(i, 61) * 8, yy]);
  c.save(); if (broken) { const z = new Path2D('M-470 -90H-120' + zig.map(([a, b]) => `L${a} ${b}`).join('') + 'L-120 90H-470Z'); c.clip(z); }
  it.draw(s, o.q || 0);
  if (o.crack > 0 && !it.gore && it.snd !== 'soft') inside(s, () => CR.forEach((k, i) => { const g = clamp(o.crack * 1.5 - i * .1) * 62; if (g <= 0) return; let yy = k.top ? -60 : 60, d = 'M' + k.x + ' ' + yy; k.z.forEach((z, j) => { d += `L${k.x + z} ${yy + (k.top ? 1 : -1) * g * (j + 1) / 5.2}`; }); L(d, 4, it.snd === 'metal' ? '#3a4560' : '#2a0f12'); }));
  P(s, null, 5.5); c.restore();
  if (broken) inside(s, () => { const d = 'M' + zig.map(p => p.join(' ')).join('L'); c.save(); c.translate(-5, 0); L(d, 13, it.in); c.restore(); L(d, 5); });
  if (o.after) o.after(); c.restore();
}
