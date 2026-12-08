// Recap 2D — pirate-manga cast: original chibi interpretations (straw hat, scars, bubble helmet, horns…).
// Hooks from chars_anime.js are wrapped, not replaced.
'use strict';

Object.assign(CAST, {
  luffy: { female: false, skin: '#F1C08F', hair: { style: 'shaggy', color: '#141216' }, top: { type: 'tank', color: '#D8312B', vest: true, sash: '#F2C230' },
    pants: '#3F6DB8', shorts: true, shoes: '#B98A55', jaw: 'm', brows: '#141216', eye: '#1A1A1A', hat: 'straw', scarEye: true },
  luffy_nohat: { base: 'luffy', hat: null },
  luffy_kid: { base: 'luffy', kid: true, hat: null, top: { type: 'tank', color: '#F2F2EE' }, pants: '#3F6DB8' },
  luffy_kid_hat: { base: 'luffy_kid', hat: 'straw' },
  luffy_g5: { base: 'luffy', hat: null, hair: { style: 'shaggy', color: '#F7F5EF' }, puff: '#FFFFFF', brows: '#E8E4DA', eye: '#D9343A',
    top: { type: 'tank', color: '#F7F5EF', vest: true, sash: '#E8E4DA' }, pants: '#F7F5EF', aura: '#FFFFFF' },
  shanks: { female: false, skin: '#EDBE92', hair: { style: 'shaggy', color: '#B8262B' }, top: { type: 'long', color: '#F3F0E8' }, pants: '#2E2C36',
    shoes: '#B98A55', jaw: 'm', brows: '#B8262B', cape: '#1C1B22', scars3: true, oneArm: false },
  shanks_onearm: { base: 'shanks', oneArm: true },
  nami: { female: true, skin: '#F2C29A', hair: { style: 'long', color: '#EE7A2B' }, top: { type: 'tee', color: '#F4F4F2', stripes: '#4A78C8' }, pants: '#3D5FA0',
    shoes: '#E9A13B', jaw: 'f', brows: '#C85A1A', eye: '#7A4A20', lips: '#C0574F' },
  nami_hat: { base: 'nami', hat: 'straw' },
  robin: { female: true, skin: '#E6B58C', hair: { style: 'long', color: '#17151D' }, top: { type: 'long', color: '#6E3BA0' }, pants: '#2A2438',
    shoes: '#1E1A24', jaw: 'f', brows: '#17151D', eye: '#2E4FA0', lips: '#8E3E4E' },
  ace: { female: false, skin: '#EFBC8C', hair: { style: 'shaggy', color: '#141216' }, top: { type: 'bare', color: '#EFBC8C' }, pants: '#26232A', shorts: true,
    shoes: '#3A2A1E', jaw: 'm', brows: '#141216', hat: 'cowboy', freckles: true, beads: '#C8342C' },
  kaido: { female: false, skin: '#E2AE84', hair: { style: 'wildlong', color: '#15121A' }, top: { type: 'tank', color: '#3A2A5E' }, pants: '#ECE6D8',
    shoes: '#3A2A1E', jaw: 'm', brows: '#15121A', eye: '#6A1A1A', mustache: '#15121A', longBeard: '#15121A', horns: '#EEE6D2', villain: true, big: true },
  noble: { female: false, skin: '#F2D2B4', hair: { style: 'slick', color: '#EDE7D4' }, top: { type: 'long', color: '#F7F7F2' }, pants: '#F7F7F2',
    shoes: '#C9A64A', jaw: 'm', brows: '#D8D0B8', mustache: '#EDE7D4', bubble: true },
  arlong: { female: false, skin: '#78ABD3', hair: { style: 'slick', color: '#1C1C22' }, top: { type: 'tee', color: '#F2D24C', flowers: true }, pants: '#3A6A3A',
    shoes: '#2A2A2A', jaw: 'm', brows: '#1C1C22', eye: '#1A1A1A', saw: true, noNose: true, villain: true },
  marine: { female: false, skin: '#E0AC86', hair: { style: 'cap', color: '#2A2A2A', cap: '#F2F2F2' }, top: { type: 'long', color: '#F2F2F2' }, pants: '#2E4A8A', shoes: '#111', jaw: 'm', brows: '#222' },
});
ANIME_HAIR.add('shaggy');

function strawHat(c, OUTC, lw, kind) {
  const cow = kind === 'cowboy', base = cow ? '#E3832A' : '#F2D27A', band = cow ? '#2A1C15' : '#D23A2E';
  // brim
  c.beginPath();
  if (cow) { c.moveTo(-290, -1000); c.quadraticCurveTo(-250, -940, 0, -945); c.quadraticCurveTo(250, -940, 290, -1000); c.quadraticCurveTo(200, -985, 0, -990); c.quadraticCurveTo(-200, -985, -290, -1000); }
  else c.ellipse(0, -985, 268, 60, 0, 0, Math.PI * 2);
  fillStroke(c, base, lw, OUTC);
  // crown
  c.beginPath(); c.moveTo(-152, -990);
  if (cow) { c.bezierCurveTo(-170, -1170, -40, -1150, 0, -1120); c.bezierCurveTo(40, -1150, 170, -1170, 152, -990); }
  else c.bezierCurveTo(-165, -1160, 165, -1160, 152, -990);
  c.quadraticCurveTo(0, -970, -152, -990); c.closePath(); fillStroke(c, base, lw, OUTC);
  c.save(); c.clip(); c.fillStyle = band; c.fillRect(-170, -1030, 340, 40); c.restore();
  if (!cow) { c.strokeStyle = 'rgba(150,100,30,0.35)'; c.lineWidth = 3; for (let k = 1; k < 4; k++) { c.beginPath(); c.ellipse(0, -985, 268 - k * 30, 60 - k * 7, 0, 0.15, Math.PI - 0.15); c.stroke(); } }
  c.beginPath(); c.moveTo(-60, -1110); c.quadraticCurveTo(0, -1128, 60, -1108); c.lineWidth = 9; c.strokeStyle = 'rgba(255,255,255,0.35)'; c.stroke();
}
window.strawHat = strawHat;

const _eb = window.extraBehind, _ef = window.extraFront, _fe = window.faceExtra, _te = window.torsoExtra, _hf = window.hairExtraFront;

window.extraBehind = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  if (ch.puff && !sil) { // white cloud-like hair puff + steam ring
    for (let i = 0; i < 12; i++) { const a = Math.PI * (0.8 + i / 11 * 1.4), r = 210 + Math.sin(t * 4 + i) * 10; ell(c, Math.cos(a) * r, -900 + Math.sin(a) * r * 0.95, 90, 80); fillStroke(c, '#FFFFFF', lw, OUTC); }
    for (let i = 0; i < 12; i++) { const a = Math.PI * (0.8 + i / 11 * 1.4), r = 210 + Math.sin(t * 4 + i) * 10; ell(c, Math.cos(a) * r, -900 + Math.sin(a) * r * 0.95, 80, 70); c.fillStyle = '#FFFFFF'; c.fill(); }
  }
  if (ch.cape) { c.beginPath(); c.moveTo(-150, -660); c.quadraticCurveTo(-250, -400, -260 + Math.sin(t * 2) * 10, -120); c.lineTo(260 + Math.sin(t * 2 + 1) * 10, -120); c.quadraticCurveTo(250, -400, 150, -660); c.closePath(); fillStroke(c, col(ch.cape), lw, OUTC); }
  _eb(c, ch, o, col, OUTC, lw, t, back, sil);
  if ((ch.hair || {}).style === 'shaggy') { // messy tufts behind the head
    const pts = crown(c, 0, -880, 160, 225, 9, Math.PI * 0.82, Math.PI * 2.18, 0.12);
    spikePath(c, [[-150, -800], ...pts, [150, -800]]); fillStroke(c, col(ch.hair.color), lw, OUTC);
  }
};

window.hairExtraFront = (c, ch, col, OUTC, lw, t) => {
  if (ch.hair.style === 'shaggy') {
    const bang = [[-186, -790], [-168, -880], [-134, -845], [-112, -925], [-62, -878], [-28, -938], [22, -884], [62, -940], [108, -880], [138, -928], [170, -855], [186, -790]];
    c.beginPath(); c.moveTo(bang[0][0], bang[0][1]); for (let i = 1; i < bang.length; i++) c.lineTo(bang[i][0], bang[i][1]);
    c.bezierCurveTo(222, -1095, -222, -1095, bang[0][0], bang[0][1]); c.closePath(); fillStroke(c, col(ch.hair.color), lw, OUTC);
    c.beginPath(); c.moveTo(-70, -1030); c.quadraticCurveTo(0, -1058, 80, -1025); c.lineWidth = 11; c.strokeStyle = rgba('#FFFFFF', ch.puff ? 0.5 : 0.14); c.stroke();
    return true;
  }
  return _hf(c, ch, col, OUTC, lw, t);
};

window.torsoExtra = (c, ch, back) => {
  _te(c, ch, back);
  const tp = ch.top;
  if (tp.vest && !back) { // open vest showing the chest
    poly(c, [[-56, -652], [56, -652], [40, -360], [-40, -360]]); c.fillStyle = ch.skin; c.fill();
    c.lineWidth = 7; c.strokeStyle = OUT; c.beginPath(); c.moveTo(-56, -652); c.lineTo(-40, -360); c.moveTo(56, -652); c.lineTo(40, -360); c.stroke();
    c.fillStyle = '#F2C94C'; for (let k = 0; k < 3; k++) { ell(c, -70, -590 + k * 70, 9, 9); c.fill(); }
  }
  if (tp.type === 'bare' && !back) { c.strokeStyle = 'rgba(90,40,20,0.35)'; c.lineWidth = 6; c.beginPath(); c.moveTo(-80, -560); c.quadraticCurveTo(-40, -530, -4, -560); c.moveTo(80, -560); c.quadraticCurveTo(40, -530, 4, -560); c.moveTo(0, -520); c.lineTo(0, -420); c.stroke(); }
  if (tp.sash) { rr(c, -110, -418, 220, 46, 10); c.fillStyle = tp.sash; c.fill(); c.lineWidth = 6; c.strokeStyle = OUT; c.stroke(); }
};

window.faceExtra = (c, ch, o, t) => {
  _fe(c, ch, o, t);
  const lx = (o.look || 0) * 26;
  c.lineCap = 'round';
  if (ch.scarEye) { const x = -64 + lx; c.beginPath(); c.moveTo(x - 30, -772); c.quadraticCurveTo(x, -760, x + 30, -774); c.lineWidth = 6; c.strokeStyle = 'rgba(110,40,30,0.8)'; c.stroke(); c.beginPath(); for (const k of [-15, 0, 15]) { c.moveTo(x + k, -782); c.lineTo(x + k + 2, -756); } c.lineWidth = 4; c.stroke(); }
  if (ch.scars3) { c.strokeStyle = 'rgba(120,40,30,0.75)'; c.lineWidth = 7; c.beginPath(); for (const k of [-24, 0, 24]) { c.moveTo(40 + k + lx, -915); c.lineTo(90 + k + lx, -760); } c.stroke(); }
  if (ch.freckles) { c.fillStyle = 'rgba(150,70,40,0.55)'; for (const sg of [-1, 1]) for (let i = 0; i < 5; i++) { ell(c, sg * (95 + (i % 3) * 18) + lx, -775 + Math.floor(i / 3) * 18 + (i % 2) * 6, 5, 5); c.fill(); } }
  if (ch.saw) { const x = 10 + lx; poly(c, [[x - 20, -820], [x + 250, -800], [x + 250, -782], [x - 20, -770]]); c.fillStyle = shade(ch.skin, -0.1); c.fill(); c.lineWidth = 7; c.strokeStyle = OUT; c.stroke();
    c.beginPath(); for (let k = 0; k < 7; k++) { const xx = x + 20 + k * 32; c.moveTo(xx, -802 + k * 0.4); c.lineTo(xx + 14, -830); c.lineTo(xx + 28, -800); } c.fillStyle = '#F2EEE4'; c.fill(); c.lineWidth = 4; c.stroke(); }
};

window.extraFront = (c, ch, o, col, OUTC, lw, t, back, sil) => {
  _ef(c, ch, o, col, OUTC, lw, t, back, sil);
  if (ch.beads && !back && !sil) { for (let i = 0; i < 9; i++) { const a = Math.PI * (0.15 + i / 8 * 0.7); ell(c, Math.cos(a) * 95, -650 + Math.sin(a) * 60, 15, 15); fillStroke(c, ch.beads, 4, OUTC); } }
  if (ch.horns) for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 90, -1010); c.quadraticCurveTo(sg * 230, -1060, sg * 270, -1230); c.quadraticCurveTo(sg * 200, -1100, sg * 150, -980); c.closePath(); fillStroke(c, col(ch.horns), lw, OUTC); }
  if (ch.hat && !o.noHat) strawHat(c, OUTC, lw, ch.hat);
  if (ch.bubble && !sil) { ell(c, 0, -860, 265, 275); c.fillStyle = 'rgba(200,230,255,0.16)'; c.fill(); c.lineWidth = 8; c.strokeStyle = 'rgba(235,248,255,0.9)'; c.stroke();
    c.beginPath(); c.arc(0, -860, 230, Math.PI * 1.15, Math.PI * 1.45); c.lineWidth = 14; c.strokeStyle = 'rgba(255,255,255,0.7)'; c.stroke(); ell(c, 0, -600, 170, 34); c.lineWidth = 12; c.strokeStyle = '#C9A64A'; c.stroke(); }
};
