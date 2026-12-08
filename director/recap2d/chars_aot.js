// Recap 2D — "titans & walls" cast: original chibi interpretations (scout jackets, harness straps, green capes, red scarf…).
'use strict';

Object.assign(CAST, {
  eren: { female: false, skin: '#EFC49C', hair: { style: 'shaggy', color: '#4A2E1E' }, top: { type: 'long', color: '#9A6A3A', scout: true }, pants: '#F2EEE4',
    shoes: '#3A2A1E', jaw: 'm', brows: '#3A2214', eye: '#2FA37A', cape: '#2E5A3A' },
  eren_kid: { base: 'eren', kid: true, cape: null, top: { type: 'tee', color: '#E8E0CC' }, pants: '#6A5A4A', shoes: '#5A3A22' },
  eren_dark: { base: 'eren', hair: { style: 'pony', color: '#3E2618' }, top: { type: 'long', color: '#2A2A30' }, pants: '#2A2A30', cape: null, stubble: true },
  mikasa: { female: true, skin: '#F2D2B6', hair: { style: 'bob', color: '#16141C' }, top: { type: 'long', color: '#9A6A3A', scout: true }, pants: '#F2EEE4',
    shoes: '#3A2A1E', jaw: 'f', brows: '#16141C', eye: '#3A3A4A', lips: '#B0606A', scarf: '#C8302C', cape: '#2E5A3A' },
  mikasa_kid: { base: 'mikasa', kid: true, cape: null, top: { type: 'tee', color: '#F2EEE4' }, pants: '#5A6A8A' },
  armin: { female: false, skin: '#F4D2B2', hair: { style: 'bob', color: '#F2CF5A' }, top: { type: 'long', color: '#9A6A3A', scout: true }, pants: '#F2EEE4',
    shoes: '#3A2A1E', jaw: 'f', brows: '#D9A83A', eye: '#3A7AD8', cape: '#2E5A3A' },
  armin_kid: { base: 'armin', kid: true, cape: null, top: { type: 'tee', color: '#5A7AA8' }, pants: '#8A6A4A' },
  carla: { female: true, skin: '#EFC49C', hair: { style: 'pony', color: '#4A2E1E' }, top: { type: 'dress', color: '#C8B48A', color2: '#E8DCC0' }, pants: '#EFC49C',
    shoes: '#5A3A22', jaw: 'f', brows: '#3A2214', eye: '#B07A3A', lips: '#A85A4A' },
  grisha: { female: false, skin: '#E9BC92', hair: { style: 'pony', color: '#2E2420' }, top: { type: 'long', color: '#5A5A62' }, pants: '#3A3A42', shoes: '#2A2A2A',
    jaw: 'm', brows: '#2E2420', beard: '#2E2420', glasses: true },
  scout: { base: 'eren', hair: { style: 'short', color: '#6A4A2E' }, eye: '#4A2A18' },
});
ANIME_HAIR.add('bob');

const _ab = window.extraBehind, _af = window.extraFront, _afe = window.faceExtra, _ate = window.torsoExtra, _ahf = window.hairExtraFront;

window.hairExtraFront = (c, ch, col, OUTC, lw, t) => {
  if (ch.hair.style === 'bob') { // bowl cut: straight sides, blunt bangs
    c.beginPath(); c.moveTo(-195, -740); c.bezierCurveTo(-225, -1110, 225, -1110, 195, -740); c.lineTo(150, -740); c.lineTo(150, -870);
    for (let i = 0; i <= 6; i++) c.lineTo(150 - i * 50, -885 - (i % 2) * 22); c.lineTo(-150, -870); c.lineTo(-150, -740); c.closePath();
    fillStroke(c, col(ch.hair.color), lw, OUTC);
    c.beginPath(); c.moveTo(-70, -1030); c.quadraticCurveTo(0, -1055, 80, -1025); c.lineWidth = 11; c.strokeStyle = rgba('#FFFFFF', 0.18); c.stroke();
    return true;
  }
  return _ahf(c, ch, col, OUTC, lw, t);
};

window.torsoExtra = (c, ch, back) => {
  _ate(c, ch, back);
  if (ch.top.scout && !back) { // short jacket open on a white shirt + harness straps + wing patches
    poly(c, [[-56, -652], [56, -652], [46, -470], [-46, -470]]); c.fillStyle = '#F4F2EC'; c.fill(); c.lineWidth = 6; c.strokeStyle = OUT; c.stroke();
    c.fillStyle = '#F4F2EC'; c.fillRect(-100, -470, 200, 100);
    c.strokeStyle = '#3A2414'; c.lineWidth = 12; c.beginPath(); c.moveTo(-95, -640); c.lineTo(-40, -420); c.moveTo(95, -640); c.lineTo(40, -420); c.moveTo(-110, -500); c.lineTo(110, -500); c.stroke();
    for (const sg of [-1, 1]) { ell(c, sg * 78, -560, 22, 18); c.fillStyle = '#E8E4DA'; c.fill(); }
    c.fillStyle = '#3A2414'; c.fillRect(-120, -400, 240, 22);
  }
};

window.faceExtra = (c, ch, o, t) => {
  _afe(c, ch, o, t);
  const lx = (o.look || 0) * 26;
  if (ch.glasses) { c.lineWidth = 7; c.strokeStyle = '#2A2A2A'; for (const sg of [-1, 1]) { c.beginPath(); c.arc(sg * 64 + lx, -835, 52, 0, Math.PI * 2); c.stroke(); } c.beginPath(); c.moveTo(-12 + lx, -840); c.lineTo(12 + lx, -840); c.stroke(); }
  if (ch.stubble) { c.fillStyle = 'rgba(60,40,30,0.25)'; for (let i = 0; i < 40; i++) { ell(c, -90 + hash(i) * 180 + lx, -720 + hash(i * 3) * 60, 3, 3); c.fill(); } }
};

window.extraFront = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  _af(c, ch, o, col, OUTC, lw, t, back, sil);
  if (ch.scarf && !back) { // red scarf around the neck, tail fluttering
    rr(c, -120, -705, 240, 70, 30); fillStroke(c, col(ch.scarf), lw, OUTC);
    c.beginPath(); c.moveTo(60, -660); c.quadraticCurveTo(130 + Math.sin(t * 4) * 20, -560, 110 + Math.sin(t * 4 + 1) * 30, -470); c.lineTo(60, -480); c.quadraticCurveTo(70, -560, 20, -650); c.closePath(); fillStroke(c, col(ch.scarf), lw, OUTC);
  }
};
