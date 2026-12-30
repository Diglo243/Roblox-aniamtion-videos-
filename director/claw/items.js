/* Les objets à griffer. Repère écran : posés en (0,0), vers le haut, ~250×250. sil = silhouette, draw = intérieur, in = [bord de coupe, cœur], chip = éclats */
'use strict';
const circ = (x, y, r, hole) => { const p = new Path2D(); p.arc(x, y, r, 0, Math.PI * 2); if (hole) { p.moveTo(x + hole, y); p.arc(x, y, hole, 0, Math.PI * 2, true); } p.closePath(); return p; };
const spk = (n, x, y, w, h, r, ...cols) => { for (let i = 0; i < n; i++) E(x + rnd(i, 1) * w, y + rnd(i, 2) * h, r * (.5 + rnd(i, 3)), r * (.5 + rnd(i, 3)), cols[i % cols.length], 0); };
const ITEMS = {
  leaf: { en: 'LEAF', snd: 'soft', in: ['#d9f7a0', '#8fd14f'], chip: ['#7cc93f', '#4f9a2c', '#b9e86e'], stand: 1,
    sil: new Path2D('M0 -28C-90 -40 -122 -110 -104 -168C-92 -210 -40 -232 4 -262C40 -232 96 -206 106 -164C122 -106 88 -40 0 -28Z'),
    draw(s) { P(s, G(-262, -28, '#a4e35a', '#4f9f33'), 0); inside(s, () => { L('M0 -28C6 -110 -4 -190 4 -256', 7, '#2f6d22'); L('M2 -70Q-50 -80 -84 -118M2 -72Q54 -84 86 -120M0 -124Q-46 -136 -82 -172M2 -126Q48 -138 84 -170M2 -178Q-26 -190 -46 -212M3 -178Q28 -190 48 -210', 5, '#2f6d22'); }); } },
  pillow: { en: 'PILLOW', snd: 'soft', in: ['#ffffff', '#f2f4ff'], chip: ['#ffffff', '#f2f4ff', '#dfe5ff'], feather: 1,
    sil: new Path2D('M-122 -8C-104 -60 -104 -160 -124 -226C-60 -206 60 -206 124 -226C104 -160 104 -60 122 -8C60 -20 -60 -20 -122 -8Z'),
    draw(s) { P(s, G(-226, 0, '#ff9ec4', '#e8608f'), 0); inside(s, () => { L('M-70 -230Q-52 -120 -70 10M0 -230V10M70 -230Q52 -120 70 10', 20, '#ffd3e3'); L('M-118 -214L-92 -186M118 -214L92 -186M-116 -18L-90 -44M116 -18L90 -44', 5, '#a83763'); }); } },
  melon: { en: 'WATERMELON', snd: 'crisp', in: ['#eafccf', '#f5344f'], chip: ['#f5344f', '#ff6b7e', '#1c1420'], juice: '#f5344f',
    sil: (() => { const p = new Path2D(); p.ellipse(0, -106, 126, 106, 0, 0, 7); return p; })(),
    draw(s) { P(s, RG(-40, -150, 210, '#8fe052', '#3f9f3a', '#1f6a2c'), 0); inside(s, () => { [-96, -50, 0, 50, 96].forEach((x, i) => L(`M${x * .4} -216q${x * .7 + 9} 26 ${x * .62 - 5} 54t${x * .1 + 8} 54t${-x * .2 - 6} 54t${-x * .5} 54`, 15, '#17562a')); L('M-84 -168Q-60 -194 -30 -200', 9, '#d8ffac', .8); }); } },
  phone: { en: 'YOUR PHONE', snd: 'glass', in: ['#cfd8ea', '#35e0a1'], chip: ['#bfe9ff', '#2a2f4a', '#35e0a1'],
    sil: rr(-70, -256, 140, 254, 22),
    draw(s) { P(s, '#1d2036', 0); const q = rr(-59, -244, 118, 230, 13); P(q, G(-244, -14, '#7b4dff', '#ff5fa2', '#ffb347'), 4); inside(q, () => { T('9:41', 0, -196, 34, '#fff', { w: 1 }); for (let i = 0; i < 12; i++) P(rr(-48 + (i % 4) * 25, -152 + Math.floor(i / 4) * 32, 20, 20, 6), ['#3ff0a5', '#ffe13a', '#4fb4ff', '#ff6b5a', '#fff'][i % 5], 0); P(rr(-50, -46, 100, 24, 10), '#ffffff55', 0); L('M-50 -14L20 -244', 26, '#fff', .14); }); E(0, -236, 5, 5, NAVY, 0); } },
  coconut: { en: 'COCONUT', snd: 'shell', in: ['#ffffff', '#f7fbff'], chip: ['#7b4a24', '#fff', '#a56a38'], juice: '#e4f4ff',
    sil: circ(0, -108, 108),
    draw(s) { P(s, RG(-34, -150, 190, '#a9713e', '#7b4a24', '#4a2a14'), 0); inside(s, () => { for (let i = 0; i < 70; i++) { const x = -110 + rnd(i, 1) * 220, y = -214 + rnd(i, 2) * 210, a = Math.atan2(y + 108, x) + 1.5; L(`M${x} ${y}q${Math.cos(a) * 10} ${Math.sin(a) * 10} ${Math.cos(a + .3) * 24} ${Math.sin(a + .3) * 24}`, 3, i % 2 ? '#c99257' : '#4a2a14'); } [[-26, -164], [22, -166], [-2, -128]].forEach(([x, y]) => E(x, y, 12, 13, '#2a160c', 0)); }); } },
  tire: { en: 'TIRE', snd: 'bone', in: ['#8f94a8', '#5a5f75'], chip: ['#2b2d40', '#4a4d63', '#8f94a8'],
    sil: circ(0, -122, 122, 56),
    draw(s) { P(s, RG(0, -122, 124, '#4a4d63', '#33364a', '#1f2132'), 0); inside(s, () => { for (let i = 0; i < 28; i++) { const a = i / 28 * 6.283; L(`M${Math.cos(a) * 104} ${-122 + Math.sin(a) * 104}L${Math.cos(a + .09) * 124} ${-122 + Math.sin(a + .09) * 124}`, 9, '#11121f'); } P(circ(0, -122, 98), null, 4, '#6d7189'); P(circ(0, -122, 66), null, 4, '#6d7189'); }); } },
  log: { en: 'TREE LOG', snd: 'bone', in: ['#ffe2ac', '#e8b56c'], chip: ['#e8b56c', '#7a4c2a', '#ffe2ac'],
    sil: new Path2D('M-100 -226C-100 -262 100 -262 100 -226C92 -160 96 -80 112 -4C40 8 -40 8 -112 -4C-96 -80 -92 -160 -100 -226Z'),
    draw(s) { P(s, GX(-110, 0, 110, 0, '#a36a3c', '#7a4c2a', '#54321b'), 0); inside(s, () => { L('M-74 -196Q-66 -100 -84 0M-44 -196Q-50 -120 -40 -70T-46 0M-8 -194Q0 -130 -8 -90T0 0M32 -196Q26 -110 40 -60T36 0M70 -198Q62 -110 78 0', 6, '#3f2413'); E(20, -86, 17, 24, '#54321b', 5, 0, '#3f2413'); E(0, -226, 100, 26, '#f0c07a', 6); [70, 44, 18].forEach(r => E(0, -226, r, r * .26, null, 4, 0, '#b57a3c')); }); } },
  door: { en: 'CAR DOOR', snd: 'metal', in: ['#ffffff', '#b9c3d6'], chip: ['#2f7bf6', '#dfe6f2', '#bfe9ff'],
    sil: new Path2D('M-120 -8C-126 -50 -126 -110 -122 -142C-100 -190 -70 -230 -46 -252C0 -258 70 -258 104 -252C120 -200 124 -120 120 -8C60 2 -60 2 -120 -8Z'),
    draw(s) { P(s, G(-250, 0, '#5b9bff', '#2f6fe8', '#1b479f'), 0); inside(s, () => { P('M-98 -146C-80 -182 -56 -214 -38 -234C10 -240 60 -240 90 -236C100 -206 104 -176 104 -146Z', G(-240, -146, '#d8f5ff', '#8fd0ee'), 5); L('M-40 -150L6 -236M-14 -150L32 -236', 9, '#fff', .55); L('M-122 -118H122', 5, '#1b479f'); P(rr(44, -104, 58, 17, 8), '#e6ebf5', 5); L('M-104 -30H106', 7, '#1b479f'); L('M-108 -132H100', 5, '#a9ccff', .8); }); } },
  granite: { en: 'GRANITE', snd: 'stone', in: ['#eceff5', '#a3aabb'], chip: ['#8a91a5', '#5d6378', '#d5d9e4'],
    sil: new Path2D('M-122 -4L-126 -170L-92 -232L-20 -246L78 -238L124 -186L120 -60L126 -6L40 0Z'),
    draw(s) { P(s, GX(-120, -240, 110, 0, '#c3c8d6', '#8a91a5', '#5d6378'), 0); inside(s, () => { spk(90, -126, -246, 250, 246, 4.5, '#5d6378', '#eceff5', '#3f4458', '#d59a9a'); L('M-126 -170L-40 -186L78 -238M-40 -186L-28 0', 5, '#474c61'); L('M-86 -222L-24 -236', 7, '#fff', .6); }); } },
  safe: { en: 'BANK SAFE', snd: 'metal', in: ['#ffffff', '#c7d0e2'], chip: ['#dfe6f2', '#8794ab', '#ffd23f'],
    sil: rr(-124, -248, 248, 246, 16),
    draw(s) { P(s, G(-248, 0, '#6d7690', '#4a526c', '#2e344b'), 0); const q = rr(-104, -228, 208, 206, 10); P(q, G(-228, -22, '#8791ad', '#5b6480'), 5); inside(q, () => L('M-90 -40L40 -230M-50 -30L90 -230', 16, '#fff', .12)); [[-90, -214], [90, -214], [-90, -36], [90, -36]].forEach(([x, y]) => E(x, y, 6, 6, '#d5dbe8', 4)); E(-26, -126, 46, 46, '#e6ebf5', 6); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; L(`M${-26 + Math.cos(a) * 34} ${-126 + Math.sin(a) * 34}L${-26 + Math.cos(a) * 42} ${-126 + Math.sin(a) * 42}`, 4); } E(-26, -126, 20, 20, '#ffd23f', 5); L('M-26 -126L-15 -138', 5); L('M62 -160V-92', 17); L('M62 -160V-92', 9, '#ffd23f'); P(rr(-128, -196, 13, 36, 4), '#a3abc0', 4); P(rr(-128, -88, 13, 36, 4), '#a3abc0', 4); } }
};
