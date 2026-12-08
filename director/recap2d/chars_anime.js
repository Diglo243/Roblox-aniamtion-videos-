// Recap 2D — anime/manga cast extension: original chibi interpretations (spiky hair, gi, tails, auras, halos…).
'use strict';

Object.assign(CAST, {
  goku: { female: false, skin: '#F1C08F', hair: { style: 'spiky', color: '#151217' }, top: { type: 'tee', color: '#F07A1E', gi: '#2F56B8' }, pants: '#F07A1E',
    shoes: '#2F56B8', jaw: 'm', brows: '#151217', eye: '#1A1A1A' },
  goku_ssj: { base: 'goku', hair: { style: 'spiky_ssj', color: '#FFD84A' }, brows: '#E0A91E', eye: '#2BB7A8', aura: '#FFD84A' },
  goku_kid: { base: 'goku', kid: true, top: { type: 'tee', color: '#2F56B8', gi: '#C8342C' }, pants: '#2F56B8', shoes: '#7A4B2E', tail: '#7A4B2E' },
  goku_baby: { base: 'goku_kid', top: { type: 'tee', color: '#F5F1E6' }, pants: '#F5F1E6', shoes: '#F1C08F', tail: '#7A4B2E', baby: true },
  grandpa: { female: false, skin: '#E9B88A', hair: { style: 'oldman', color: '#D9D6D0' }, top: { type: 'long', color: '#3E7A4E' }, pants: '#2E4E3A',
    shoes: '#3A2A1E', mustache: '#ECEAE4', goatee: '#ECEAE4', jaw: 'm', brows: '#ECEAE4', old: true },
  roshi: { female: false, skin: '#F0C49A', hair: { style: 'bald', color: '#F0C49A' }, top: { type: 'tee', color: '#F2C94C', flowers: true }, pants: '#E8DDC8',
    shoes: '#8B5A2B', mustache: '#F4F2EC', longBeard: '#F4F2EC', jaw: 'm', brows: '#F4F2EC', sun: true, shell: '#3E8E4E', old: true },
  raditz: { female: false, skin: '#E3B087', hair: { style: 'wildlong', color: '#120F14' }, top: { type: 'tank', color: '#1D1B24', armor: '#F2EEE4', pads: '#7A5A2E' }, pants: '#1D1B24',
    shoes: '#F2EEE4', jaw: 'm', brows: '#120F14', tail: '#3A2A1E', eye: '#141414' },
  gohan_kid: { base: 'goku', kid: true, hair: { style: 'spiky_kid', color: '#151217' }, top: { type: 'tee', color: '#7A3FB0', gi: '#C8342C' }, pants: '#7A3FB0', shoes: '#C8342C', tail: '#7A4B2E' },
  krilin: { base: 'goku', kid: true, hair: { style: 'bald', color: '#F1C08F' }, dots: true, noNose: true, top: { type: 'tee', color: '#F07A1E', gi: '#2F56B8' } },
  freezer: { female: false, skin: '#F3EEF4', hair: { style: 'dome', color: '#8B3FBF' }, top: { type: 'tank', color: '#F3EEF4', gem: '#8B3FBF' }, pants: '#F3EEF4',
    shoes: '#F3EEF4', jaw: 'f', brows: null, eye: '#C2185B', tail: '#F3EEF4', lips: '#5E2A7A', noEars: true, villain: true },
  cell: { female: false, skin: '#EADBD2', hair: { style: 'crest', color: '#1D2A1A' }, top: { type: 'tank', color: '#5FA35A', spots: '#1D2A1A' }, pants: '#5FA35A',
    shoes: '#F2EEE4', jaw: 'm', brows: null, eye: '#B0157A', wings: '#2C3D25', noEars: true, villain: true },
});
const ANIME_HAIR = new Set(['spiky', 'spiky_ssj', 'spiky_kid', 'wildlong', 'oldman', 'dome', 'crest']);
window.ANIME_HAIR = ANIME_HAIR;

function spikePath(c, pts) { c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); c.closePath(); }
function crown(c, cx, cy, rIn, rOut, n, a0, a1, wob = 0) {
  const pts = [];
  for (let i = 0; i <= n * 2; i++) { const a = a0 + (a1 - a0) * i / (n * 2), r = i % 2 ? rOut * (1 + Math.sin(i * 1.7) * wob) : rIn; pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); }
  return pts;
}

window.extraBehind = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  if (ch.aura && !sil) { // flickering flame-shaped energy aura
    for (let k = 0; k < 3; k++) {
      const pts = [], n = 40, rx = 330 - k * 55, ry = 640 - k * 80;
      for (let i = 0; i < n; i++) {
        const a = i / n * Math.PI * 2, up = Math.max(0, -Math.sin(a));
        const r = 1 + (i % 2 ? 0.22 * up * (1 + Math.sin(t * 20 + i + k)) * 0.8 : 0);
        pts.push([Math.cos(a) * rx * r, -520 + Math.sin(a) * ry * r * (1 + up * 0.15)]);
      }
      spikePath(c, pts); c.fillStyle = rgba(ch.aura, 0.14 + k * 0.1); c.fill();
    }
  }
  if (ch.wings) { for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 60, -640); c.quadraticCurveTo(sg * 330, -760, sg * 300, -300); c.quadraticCurveTo(sg * 200, -380, sg * 60, -420); c.closePath(); fillStroke(c, col(ch.wings), lw, OUTC); } }
  if (ch.shell) { ell(c, 0, -520, 175, 190); fillStroke(c, col(ch.shell), lw, OUTC); if (!sil) { c.strokeStyle = rgba('#000000', 0.25); c.lineWidth = 6; for (const r of [70, 130]) { c.beginPath(); c.arc(0, -520, r, 0, Math.PI * 2); c.stroke(); } } }
  if (ch.tail) { c.beginPath(); const s = Math.sin(t * 3) * 30; c.moveTo(-40, -400); c.bezierCurveTo(-260, -380 + s, -330, -620, -220 + s * 0.5, -700); c.lineWidth = 34; c.strokeStyle = OUTC; c.lineCap = 'round'; c.stroke(); c.lineWidth = 22; c.strokeStyle = col(ch.tail); c.stroke(); }
  const hs = (ch.hair || {}).style;
  if (hs === 'spiky' || hs === 'spiky_kid' || hs === 'spiky_ssj') { // spiky crown, behind the head
    const ssj = hs === 'spiky_ssj';
    const back = crown(c, 0, -900, 165, ssj ? 380 : hs === 'spiky_kid' ? 255 : 300, ssj ? 7 : 8, ssj ? Math.PI * 1.08 : Math.PI * 0.92, ssj ? Math.PI * 1.92 : Math.PI * 2.08, 0.1);
    spikePath(c, [[-150, -840], ...back, [150, -840]]); fillStroke(c, col(ch.hair.color), lw, OUTC);
  }
  if (hs === 'wildlong') { // huge mane down to the knees
    const pts = [[-170, -980]]; for (let i = 0; i <= 12; i++) { const y = -980 + i * 62, w = 190 + i * 16; pts.push([-w - (i % 2) * 50, y]); }
    pts.push([-160, -150], [-40, -230], [40, -150], [160, -230]); for (let i = 12; i >= 0; i--) { const y = -980 + i * 62, w = 190 + i * 16; pts.push([w + (i % 2) * 50, y]); }
    pts.push([170, -980]); spikePath(c, pts); fillStroke(c, col(ch.hair.color), lw, OUTC);
  }
};

window.torsoExtra = (c, ch, back) => {
  const tp = ch.top;
  if (tp.gi && !back) { // martial-arts gi: blue undershirt V + belt
    c.beginPath(); c.moveTo(-70, -652); c.lineTo(0, -520); c.lineTo(70, -652); c.closePath(); c.fillStyle = tp.gi; c.fill(); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
    c.beginPath(); c.moveTo(-70, -652); c.lineTo(40, -470); c.lineWidth = 7; c.stroke();
    c.fillStyle = tp.gi; c.fillRect(-140, -420, 280, 44); c.strokeRect(-140, -420, 280, 44);
    if (!ch.kid) { ell(c, -58, -580, 26, 26); c.fillStyle = '#F7F1E6'; c.fill(); c.font = '900 26px Poppins'; c.fillStyle = '#222'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('悟', -58, -579); c.textBaseline = 'alphabetic'; }
  }
  if (tp.gi && back) { c.fillStyle = tp.gi; c.fillRect(-140, -420, 280, 44); }
  if (tp.armor) { // space-warrior armour
    c.beginPath(); c.moveTo(-110, -650); c.lineTo(110, -650); c.lineTo(100, -430); c.quadraticCurveTo(0, -405, -100, -430); c.closePath(); c.fillStyle = tp.armor; c.fill(); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
    c.fillStyle = tp.pads; c.fillRect(-140, -440, 280, 40); c.strokeRect(-140, -440, 280, 40);
    c.beginPath(); c.moveTo(-40, -560); c.lineTo(40, -560); c.lineWidth = 5; c.strokeStyle = 'rgba(0,0,0,0.25)'; c.stroke();
  }
  if (tp.gem && !back) { ell(c, 0, -560, 70, 50); c.fillStyle = tp.gem; c.fill(); c.lineWidth = 6; c.strokeStyle = OUT; c.stroke(); ell(c, -20, -575, 18, 10); c.fillStyle = 'rgba(255,255,255,0.5)'; c.fill(); }
  if (tp.spots) { c.fillStyle = tp.spots; for (let i = 0; i < 26; i++) { ell(c, -120 + hash(i * 1.3) * 240, -640 + hash(i * 2.1) * 270, 9, 7); c.fill(); } }
  if (tp.flowers) { for (let i = 0; i < 9; i++) { const x = -110 + hash(i * 5.1) * 220, y = -620 + hash(i * 3.7) * 220; for (let k = 0; k < 5; k++) { ell(c, x + Math.cos(k * 1.26) * 14, y + Math.sin(k * 1.26) * 14, 10, 10); c.fillStyle = '#E8436A'; c.fill(); } } }
};

window.extraFront = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  if (ch.longBeard && !back) { c.beginPath(); c.moveTo(-110, -700); c.quadraticCurveTo(-120, -560, -20, -430); c.lineTo(0, -400); c.lineTo(20, -430); c.quadraticCurveTo(120, -560, 110, -700); c.quadraticCurveTo(0, -660, -110, -700); c.closePath(); fillStroke(c, col(ch.longBeard), lw, OUTC); }
  if (ch.goatee && !back) { c.beginPath(); c.moveTo(-36, -680); c.quadraticCurveTo(0, -560, 36, -680); c.closePath(); fillStroke(c, col(ch.goatee), 6, OUTC); }
  if (ch.dots && !back && !sil) { c.fillStyle = OUT; for (let i = 0; i < 6; i++) { ell(c, -40 + (i % 3) * 40, -985 + Math.floor(i / 3) * 34, 7, 7); c.fill(); } }
  if (o.halo) { const hy = ANIME_HAIR.has((ch.hair || {}).style) ? -1260 : -1130; ell(c, 0, hy, 130, 30); c.lineWidth = 16; c.strokeStyle = '#FFE36B'; c.shadowColor = '#FFE36B'; c.shadowBlur = 25; c.stroke(); c.shadowBlur = 0; }
};

window.faceExtra = (c, ch, o, t) => {
  if (ch.villain) { // dark eye shadows / markings
    for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 30, -885); c.lineTo(sg * 110, -870); c.lineWidth = 8; c.strokeStyle = 'rgba(60,0,60,0.55)'; c.stroke(); }
    if (ch.hair.style === 'crest') for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 64, -790); c.lineTo(sg * 64, -720); c.lineWidth = 9; c.strokeStyle = '#8E1B6A'; c.stroke(); }
  }
};

window.hairExtraFront = (c, ch, col, OUTC, lw, t) => {
  const hc = ch.hair, hcol = col(hc.color), st = hc.style;
  if (st === 'spiky' || st === 'spiky_kid' || st === 'spiky_ssj') {
    const ssj = st === 'spiky_ssj';
    const bang = ssj ? [[-175, -905], [-145, -872], [-90, -950], [-50, -870], [10, -960], [50, -875], [95, -955], [150, -872], [175, -912], [170, -1000], [-170, -1000]]
      : [[-178, -880], [-150, -862], [-105, -940], [-50, -868], [-5, -950], [50, -872], [100, -945], [150, -866], [178, -895], [175, -1010], [-175, -1010]];
    c.beginPath(); c.moveTo(bang[0][0], bang[0][1]); for (let i = 1; i < bang.length - 2; i++) c.lineTo(bang[i][0], bang[i][1]);
    c.bezierCurveTo(186, -1080, -186, -1080, bang[0][0], bang[0][1]); c.closePath(); fillStroke(c, hcol, lw, OUTC);
    c.beginPath(); c.moveTo(-60, -1040); c.quadraticCurveTo(0, -1070, 70, -1030); c.lineWidth = 12; c.strokeStyle = rgba('#FFFFFF', ssj ? 0.45 : 0.15); c.stroke();
    return true;
  }
  if (st === 'wildlong') {
    spikePath(c, [[-180, -870], [-150, -800], [-110, -910], [-40, -820], [0, -930], [60, -830], [110, -915], [160, -810], [182, -880], [200, -1000], [130, -1110], [40, -1060], [-30, -1130], [-110, -1070], [-200, -1050]]);
    fillStroke(c, hcol, lw, OUTC); return true;
  }
  if (st === 'oldman') { // bald top, white tufts at the sides
    for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 150, -950); c.quadraticCurveTo(sg * 215, -900, sg * 185, -800); c.quadraticCurveTo(sg * 170, -870, sg * 150, -950); c.closePath(); fillStroke(c, hcol, lw, OUTC); }
    c.beginPath(); c.moveTo(-60, -1035); c.quadraticCurveTo(0, -1060, 60, -1035); c.lineWidth = 10; c.strokeStyle = 'rgba(255,255,255,0.35)'; c.stroke(); return true;
  }
  if (st === 'dome') {
    c.beginPath(); c.moveTo(-150, -930); c.bezierCurveTo(-170, -1120, 170, -1120, 150, -930); c.quadraticCurveTo(0, -960, -150, -930); c.closePath(); fillStroke(c, hcol, lw, OUTC);
    ell(c, -50, -1040, 40, 20, -0.4); c.fillStyle = 'rgba(255,255,255,0.45)'; c.fill(); return true;
  }
  if (st === 'crest') {
    spikePath(c, [[-160, -900], [-250, -1150], [-90, -1010], [0, -1060], [90, -1010], [250, -1150], [160, -900], [90, -960], [0, -930], [-90, -960]]); fillStroke(c, hcol, lw, OUTC); return true;
  }
  return false;
};
