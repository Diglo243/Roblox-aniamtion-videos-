// Recap 2D — ninja-manga cast: original chibi interpretations (headbands, whiskers, flak vests, cloaks…).
'use strict';

Object.assign(CAST, {
  naruto: { female: false, skin: '#F2C394', hair: { style: 'spiky', color: '#F7CF35' }, top: { type: 'long', color: '#F07A1E', jacket: '#1E1E26' }, pants: '#F07A1E',
    shoes: '#2F56B8', jaw: 'm', brows: '#D9A21E', eye: '#2B7BD8', whiskers: true, headband: '#2C4E9A' },
  naruto_kid: { base: 'naruto', kid: true, headband: null, goggles: true },
  naruto_hokage: { base: 'naruto', cape: '#F4F2EC', capeFlames: '#D8342C' },
  minato: { base: 'naruto', whiskers: false, top: { type: 'long', color: '#2E4A8A', flak: '#5E7A4A' }, pants: '#2E4A8A', shoes: '#2E4A8A', cape: '#F4F2EC', capeFlames: '#D8342C' },
  kushina: { female: true, skin: '#F2C8A0', hair: { style: 'long', color: '#C8302C' }, top: { type: 'long', color: '#EFE6D2' }, pants: '#3A6A3A', shoes: '#2A2A30',
    jaw: 'f', brows: '#A82A26', eye: '#6A4A8A', lips: '#B0504A' },
  sasuke: { female: false, skin: '#F1CDA8', hair: { style: 'duck', color: '#1E2234' }, top: { type: 'tee', color: '#2E3E7A' }, pants: '#E8E4DA', shoes: '#2E3E7A',
    jaw: 'm', brows: '#1E2234', eye: '#1A1A1A', headband: '#2C4E9A' },
  sakura: { female: true, skin: '#F4CFAE', hair: { style: 'long', color: '#F49AC1' }, top: { type: 'tank', color: '#D8343C' }, pants: '#3A3A42', shoes: '#2E3E7A',
    jaw: 'f', brows: '#D97AA2', eye: '#3FA35A', lips: '#C0574F', headband: '#C8342C' },
  iruka: { female: false, skin: '#D9A27A', hair: { style: 'pony', color: '#2A1E19' }, top: { type: 'long', color: '#2E4A8A', flak: '#5E7A4A' }, pants: '#2E4A8A', shoes: '#2E4A8A',
    jaw: 'm', brows: '#2A1E19', noseScar: true, headband: '#2C4E9A' },
  jiraiya: { female: false, skin: '#EBB98E', hair: { style: 'wildlong', color: '#F2F0EA' }, top: { type: 'long', color: '#4E7A4A', flak: '#C8342C' }, pants: '#4E7A4A', shoes: '#7A5A3A',
    jaw: 'm', brows: '#E8E4DA', redLines: true, big: true, headband: '#8A8F96' },
  pain: { female: false, skin: '#EADBCF', hair: { style: 'spiky', color: '#E8762A' }, top: { type: 'long', color: '#16141C', clouds: '#C8342C' }, pants: '#16141C', shoes: '#2A2A30',
    jaw: 'm', brows: null, eye: '#9A8AC8', rings: true, piercings: true, villain: true, headband: '#5A5F66' },
  villager_m: { female: false, skin: '#E3B08A', hair: { style: 'short', color: '#4A2F1B' }, top: { type: 'tee', color: '#7A5A3A' }, pants: '#3A3A42', shoes: '#2A2A30', jaw: 'm', brows: '#3A2410' },
  villager_f: { female: true, skin: '#EDC09A', hair: { style: 'bun', color: '#2A1E19' }, top: { type: 'dress', color: '#4E7AA8', color2: '#F2E6C8' }, pants: '#EDC09A', shoes: '#6A3B2B', jaw: 'f', brows: '#2A1E19', lips: '#9C4A44' },
  villager_o: { female: false, skin: '#E9B88A', hair: { style: 'oldman', color: '#D9D6D0' }, top: { type: 'long', color: '#8A6A9A' }, pants: '#4A3A5A', shoes: '#3A2A1E', mustache: '#ECEAE4', jaw: 'm', brows: '#ECEAE4', old: true },
  kid_a: { base: 'villager_m', kid: true, hair: { style: 'buzz', color: '#3A2A1E' }, top: { type: 'tee', color: '#3DA35A' }, pants: '#3E5A88' },
  kid_b: { base: 'villager_f', kid: true, hair: { style: 'pony', color: '#6A3A1E' }, top: { type: 'tee', color: '#E8436A' }, pants: '#3E5A88', shoes: '#FFFFFF' },
});
ANIME_HAIR.add('duck');

const _nb = window.extraBehind, _nf = window.extraFront, _nfe = window.faceExtra, _nte = window.torsoExtra, _nhf = window.hairExtraFront;

window.extraBehind = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  _nb(c, ch, o, col, OUTC, lw, t, back, sil);
  if (ch.capeFlames && !sil) { for (let i = 0; i < 7; i++) { const x = -240 + i * 80 + Math.sin(t * 2 + i) * 6; c.beginPath(); c.moveTo(x - 40, -122); c.quadraticCurveTo(x - 10, -200, x + 10 * Math.sin(i), -260 - (i % 2) * 40); c.quadraticCurveTo(x + 20, -190, x + 40, -122); c.closePath(); c.fillStyle = ch.capeFlames; c.fill(); } }
  if ((ch.hair || {}).style === 'duck') { // spikes sticking out at the back
    const pts = crown(c, 0, -900, 150, 255, 6, Math.PI * 1.05, Math.PI * 1.95, 0.15);
    spikePath(c, [[-150, -860], ...pts, [150, -860]]); fillStroke(c, col(ch.hair.color), lw, OUTC);
  }
};

window.hairExtraFront = (c, ch, col, OUTC, lw, t) => {
  if (ch.hair.style === 'duck') { // long side bangs framing the face
    const hc = col(ch.hair.color);
    c.beginPath(); c.moveTo(-186, -760); c.lineTo(-170, -900); c.lineTo(-120, -880); c.lineTo(-95, -950); c.lineTo(-40, -905); c.lineTo(10, -965); c.lineTo(40, -900); c.lineTo(100, -950);
    c.lineTo(125, -880); c.lineTo(172, -900); c.lineTo(186, -760); c.lineTo(150, -800); c.bezierCurveTo(222, -1095, -222, -1095, -150, -800); c.closePath(); fillStroke(c, hc, lw, OUTC);
    for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 150, -930); c.quadraticCurveTo(sg * 200, -820, sg * 168, -720); c.quadraticCurveTo(sg * 150, -800, sg * 120, -880); c.closePath(); fillStroke(c, hc, lw, OUTC); }
    c.beginPath(); c.moveTo(-70, -1030); c.quadraticCurveTo(0, -1058, 80, -1025); c.lineWidth = 11; c.strokeStyle = rgba('#8FA8FF', 0.22); c.stroke();
    return true;
  }
  return _nhf(c, ch, col, OUTC, lw, t);
};

window.torsoExtra = (c, ch, back) => {
  _nte(c, ch, back);
  const tp = ch.top;
  if (tp.jacket) { c.fillStyle = tp.jacket; c.fillRect(-150, -660, 300, 70); if (!back) { c.fillStyle = '#F4F2EC'; c.fillRect(-6, -590, 12, 220); ell(c, 0, -600, 40, 22); c.fillStyle = tp.jacket; c.fill(); } }
  if (tp.flak && !back) { // flak vest
    poly(c, [[-130, -650], [-40, -650], [-30, -380], [-112, -380]]); c.fillStyle = tp.flak; c.fill(); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
    poly(c, [[130, -650], [40, -650], [30, -380], [112, -380]]); c.fill(); c.stroke();
    for (const sg of [-1, 1]) { rr(c, sg * 85 - 32, -560, 64, 60, 8); c.fillStyle = shade(tp.flak, -0.15); c.fill(); c.stroke(); }
    c.beginPath(); c.moveTo(-90, -650); c.quadraticCurveTo(0, -700, 90, -650); c.lineWidth = 22; c.strokeStyle = tp.flak; c.stroke();
  }
  if (tp.clouds) { for (const [x, y] of [[-70, -590], [60, -480], [-50, -420]]) { for (const [dx, dy, r] of [[0, 0, 24], [26, -8, 28], [52, 0, 22]]) { ell(c, x + dx, y + dy, r, r * 0.8); c.fillStyle = tp.clouds; c.fill(); } } c.fillStyle = tp.color; c.fillRect(-90, -670, 180, 50); }
};

window.faceExtra = (c, ch, o, t) => {
  _nfe(c, ch, o, t);
  const lx = (o.look || 0) * 26; c.lineCap = 'round';
  if (ch.whiskers) { c.strokeStyle = 'rgba(70,40,30,0.75)'; c.lineWidth = 6; c.beginPath(); for (const sg of [-1, 1]) for (let k = 0; k < 3; k++) { c.moveTo(sg * 100 + lx, -790 + k * 22); c.lineTo(sg * 150 + lx, -796 + k * 26); } c.stroke(); }
  if (ch.noseScar) { c.beginPath(); c.moveTo(-60 + lx, -792); c.lineTo(60 + lx, -786); c.lineWidth = 9; c.strokeStyle = 'rgba(120,50,30,0.7)'; c.stroke(); }
  if (ch.redLines) { c.strokeStyle = '#D23A3A'; c.lineWidth = 8; c.beginPath(); for (const sg of [-1, 1]) { c.moveTo(sg * 64 + lx, -790); c.lineTo(sg * 70 + lx, -720); } c.stroke(); }
  if (ch.rings) { c.strokeStyle = 'rgba(40,20,60,0.75)'; c.lineWidth = 3; for (const sg of [-1, 1]) for (const r of [8, 16, 24]) { c.beginPath(); c.arc(sg * 64 + lx * 1.5, -831, r, 0, Math.PI * 2); c.stroke(); } }
  if (ch.piercings) { c.fillStyle = '#8A9098'; for (const [x, y] of [[-12, -810], [12, -810], [-14, -780], [14, -780], [-20, -690], [20, -690], [-150, -880], [150, -880]]) { ell(c, x + lx, y, 7, 7); c.fill(); } }
};

window.extraFront = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  _nf(c, ch, o, col, OUTC, lw, t, back, sil);
  if (ch.headband && !back) { // forehead protector
    rr(c, -184, -990, 368, 52, 16); fillStroke(c, col(ch.headband), 7, OUTC);
    rr(c, -78, -1000, 156, 72, 12); fillStroke(c, sil ? col('#000000') : '#C9D1D8', 7, OUTC);
    if (!sil) { c.beginPath(); for (let a = 0; a < Math.PI * 3; a += 0.2) { const r = 4 + a * 6; c.lineTo(Math.cos(a) * r, -964 + Math.sin(a) * r); } c.lineWidth = 5; c.strokeStyle = '#4A525A'; c.stroke(); c.fillStyle = 'rgba(255,255,255,0.45)'; c.fillRect(-66, -990, 30, 8); }
  }
  if (ch.goggles && !back && !sil) { rr(c, -184, -1000, 368, 40, 14); fillStroke(c, '#3A6A4A', 6, OUTC); for (const sg of [-1, 1]) { ell(c, sg * 60, -982, 44, 34); fillStroke(c, 'rgba(160,220,255,0.85)', 6, OUTC); } }
};

// --- clan / Itachi arc (original chibi interpretations) ---
Object.assign(CAST, {
  itachi: { female: false, skin: '#F1D2B4', hair: { style: 'longtie', color: '#17151D' }, top: { type: 'long', color: '#16141C', clouds: '#C8342C' }, pants: '#16141C', shoes: '#2A2A30',
    jaw: 'm', brows: '#17151D', eye: '#C8202A', sharingan: true, tearLines: true, headband: '#2C4E9A', scratch: true },
  itachi_kid: { base: 'itachi', kid: true, top: { type: 'tee', color: '#2A2A3A' }, pants: '#3A3A48', headband: null, eye: '#1A1A1A', sharingan: false, tearLines: false },
  itachi_anbu: { base: 'itachi', top: { type: 'long', color: '#2A2A30', flak: '#B8BCC2' }, pants: '#2A2A30', headband: null },
  sasuke_kid: { base: 'sasuke', kid: true, headband: null, top: { type: 'tee', color: '#2A3A6A' }, pants: '#E8E4DA' },
  clan_m: { female: false, skin: '#F1D2B4', hair: { style: 'short', color: '#17151D' }, top: { type: 'long', color: '#2A2A3A' }, pants: '#3A3A48', shoes: '#2A2A30', jaw: 'm', brows: '#17151D', eye: '#1A1A1A' },
  clan_f: { female: true, skin: '#F1D2B4', hair: { style: 'long', color: '#17151D' }, top: { type: 'long', color: '#3A2A3A' }, pants: '#3A3A48', shoes: '#2A2A30', jaw: 'f', brows: '#17151D', lips: '#9C4A44' },
  elder: { base: 'villager_o', top: { type: 'long', color: '#4A4A52' }, mustache: null, bandage: true, villain: true },
  anbu: { base: 'clan_m', top: { type: 'long', color: '#2A2A30', flak: '#B8BCC2' }, animalMask: true, faceCover: true },
  obito: { base: 'clan_m', top: { type: 'long', color: '#16141C', clouds: '#C8342C' }, pants: '#16141C', spiralMask: true, faceCover: true },
});
ANIME_HAIR.add('longtie');
{
  const pb = window.extraBehind, pf = window.extraFront, pfe = window.faceExtra, phf = window.hairExtraFront;
  window.hairExtraFront = (c, ch, col, OUTC, lw, t) => {
    if (ch.hair.style === 'longtie') { // centre-parted long bangs framing the face
      const hc = col(ch.hair.color);
      c.beginPath(); c.moveTo(-190, -740); c.bezierCurveTo(-225, -1100, 225, -1100, 190, -740); c.lineTo(150, -760); c.quadraticCurveTo(140, -900, 30, -940); c.lineTo(0, -900);
      c.lineTo(-30, -940); c.quadraticCurveTo(-140, -900, -150, -760); c.closePath(); fillStroke(c, hc, lw, OUTC);
      for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 160, -880); c.quadraticCurveTo(sg * 205, -780, sg * 175, -680); c.lineTo(sg * 150, -700); c.quadraticCurveTo(sg * 160, -800, sg * 130, -870); c.closePath(); fillStroke(c, hc, lw, OUTC); }
      return true;
    }
    return phf(c, ch, col, OUTC, lw, t);
  };
  window.faceExtra = (c, ch, o, t) => {
    pfe(c, ch, o, t);
    const lx = (o.look || 0) * 26, E = EXPR[o.expr || 'neutral'] || EXPR.neutral;
    if (ch.sharingan && E.lid !== 'closed') { c.fillStyle = '#100808'; for (const sg of [-1, 1]) for (let k = 0; k < 3; k++) { const a = t * 2 + k * 2.09; ell(c, sg * 64 + lx * 1.5 + Math.cos(a) * 15, -831 + Math.sin(a) * 15, 5, 5); c.fill(); } }
    if (ch.tearLines) { c.strokeStyle = 'rgba(90,50,40,0.55)'; c.lineWidth = 5; c.beginPath(); for (const sg of [-1, 1]) { c.moveTo(sg * 40 + lx, -790); c.quadraticCurveTo(sg * 52 + lx, -770, sg * 50 + lx, -748); } c.stroke(); }
    if (ch.bandage) { c.fillStyle = '#ECE6D8'; c.save(); c.translate(lx, 0); c.rotate(-0.25); rr(c, -120, -900, 200, 56, 10); c.fill(); c.restore(); }
  };
  window.extraFront = (c, ch, o, col, OUTC, lw, t, back, sil) => {
    pf(c, ch, o, col, OUTC, lw, t, back, sil);
    const lx = (o.look || 0) * 26;
    if (!back && !sil) {
      if (ch.animalMask) { ell(c, lx, -800, 150, 170); fillStroke(c, '#F4F2EC', 7); c.strokeStyle = '#C8342C'; c.lineWidth = 7; c.beginPath(); for (const sg of [-1, 1]) { c.moveTo(sg * 30 + lx, -900); c.quadraticCurveTo(sg * 90 + lx, -880, sg * 110 + lx, -830); } c.stroke(); for (const sg of [-1, 1]) { ell(c, sg * 60 + lx, -830, 26, 12); c.fillStyle = '#16141C'; c.fill(); } }
      if (ch.spiralMask) { ell(c, lx, -810, 165, 190); fillStroke(c, '#E8862A', 7); c.strokeStyle = '#A8501A'; c.lineWidth = 6; c.beginPath(); for (let a = 0; a < Math.PI * 7; a += 0.2) { const r = 6 + a * 7; c.lineTo(lx + 64 + Math.cos(a) * r, -835 + Math.sin(a) * r); } c.stroke(); ell(c, lx + 64, -835, 16, 16); c.fillStyle = '#16141C'; c.fill(); }
    }
    if (ch.scratch && ch.headband && !back && !sil) { c.beginPath(); c.moveTo(-64, -962); c.lineTo(64, -962); c.lineWidth = 7; c.strokeStyle = '#2A2A2A'; c.stroke(); }
  };
}
