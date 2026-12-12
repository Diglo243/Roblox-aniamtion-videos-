// Props, inserts and graphic elements. Each prop: {type, x, y, s, rot, ...params}; drawn around (x, y).
import { INK, LW, FLOOR, rr, fillStroke, box, circle, ellipse, poly, line, text, fitText, shade } from './draw.js';
import { drawCharacter } from './characters.js';
import { SETS } from './sets.js';

function phone(c, p, t) {
  const W = 400, H = 780;
  box(c, -W / 2, -H / 2, W, H, '#262a35', 56, 7);
  box(c, -W / 2 + 20, -H / 2 + 22, W - 40, H - 44, p.screenColor || (p.screen === 'call' ? '#3a2f4a' : p.screen === 'chat' ? '#ffffff' : '#1d2640'), 40, 0);
  rr(c, -50, -H / 2 + 34, 100, 22, 11); c.fillStyle = '#111'; c.fill();
  const sc = p.screen || 'lock';
  if (sc === 'lock') {
    text(c, p.time || '7:42', 0, -170, 130, '#ffffff');
    text(c, p.date || 'samedi 23 novembre', 0, -80, 30, '#c9d1e6', 700);
    if (p.big) text(c, p.big, 0, 40, 90, '#ffffff');
    if (p.sub) text(c, p.sub, 0, 130, 44, '#ff6b6b');
  } else if (sc === 'call') {
    text(c, p.status || 'Appel en cours', 0, -250, 30, '#d6cfe6', 700);
    text(c, p.timer || '0:45', 0, -205, 30, '#d6cfe6', 700);
    circle(c, 0, -70, 90, '#8c7fb0', 5);
    if (p.avatar) { c.save(); c.beginPath(); c.arc(0, -70, 86, 0, 7); c.clip(); drawCharacter(c, p.avatar, { x: 0, y: 150, s: 0.5, emo: 'neutral', noShadow: true }, t); c.restore(); }
    else text(c, '?', 0, -66, 110, '#fff');
    fitText(c, p.name || 'Inconnu', 0, 80, 74, 320, '#ffffff');
    for (const [x, col] of [[-110, '#58506b'], [0, '#58506b'], [110, '#e03131']]) circle(c, x, 260, 40, col, 5);
  } else if (sc === 'chat') {
    box(c, -W / 2 + 20, -H / 2 + 22, W - 40, 110, '#f1f3f5', 0, 0);
    circle(c, -120, -H / 2 + 80, 26, '#e64980', 4);
    text(c, p.name || 'Léa', -80, -H / 2 + 80, 32, INK, 800, 'left');
    (p.lines || ['Salut']).forEach((m, i) => {
      const mine = typeof m === 'object' && m.me; const s = typeof m === 'object' ? m.text : m;
      c.font = '800 34px Poppins'; const w = Math.min(280, c.measureText(s).width + 50);
      const x = mine ? W / 2 - 40 - w : -W / 2 + 40, y = -170 + i * 100;
      box(c, x, y, w, 72, mine ? '#4dabf7' : '#e9ecef', 30, 4);
      fitText(c, s, x + w / 2, y + 37, 34, w - 30, mine ? '#fff' : INK, 800);
    });
  } else if (sc === 'text') {
    (p.lines || []).forEach((s, i) => fitText(c, s, 0, -120 + i * 90, 60, 320, '#ffffff'));
  }
}

function polaroid(c, p, t, cast) {
  box(c, -150, -190, 300, 380, '#fbfaf6', 6, 5);
  box(c, -126, -166, 252, 260, p.bg || '#8fb3de', 2, 4);
  const ch = cast[p.who];
  if (ch) { c.save(); rr(c, -126, -166, 252, 260, 2); c.clip(); drawCharacter(c, ch, { x: 0, y: 330, s: 0.78, emo: p.emo || 'neutral', noShadow: true }, t); c.restore(); rr(c, -126, -166, 252, 260, 2); fillStroke(c, null, 4); }
  fitText(c, (p.label || (ch ? ch.name : '') || '').toUpperCase(), 0, 140, 46, 250);
  circle(c, 0, -196, 14, '#e03131', 4);
  if (p.circled) { c.save(); c.globalAlpha = Math.min(1, p._k ?? 1); c.beginPath(); c.ellipse(0, -30, 190, 230, 0.05, 0, Math.PI * 2 * (p._circleK ?? 1)); c.lineWidth = 9; c.strokeStyle = '#e03131'; c.stroke(); c.restore(); }
  if (p.crossed) { line(c, -130, -160, 130, 120, 12, '#e03131'); line(c, 130, -160, -130, 120, 12, '#e03131'); }
}

function bubble(c, p) {
  const s = p.text || '...';
  c.font = `900 ${p.size || 44}px Poppins`;
  const w = Math.max(160, c.measureText(s).width + 70), h = (p.size || 44) + 48;
  const tail = p.tail ?? -1;
  if (p.think) {
    for (const [dx, dy, r] of [[tail * 30, h / 2 + 30, 14], [tail * 50, h / 2 + 62, 9]]) circle(c, dx, dy, r, '#ffffff', 4);
    rr(c, -w / 2, -h / 2, w, h, h / 2); fillStroke(c, '#ffffff', 5);
  } else {
    rr(c, -w / 2, -h / 2, w, h, 26); fillStroke(c, p.bg || '#ffffff', 5);
    poly(c, [[tail * 20 - 18, h / 2 - 3], [tail * 20 + 18, h / 2 - 3], [tail * 56, h / 2 + 46]], p.bg || '#ffffff', 5);
    c.fillStyle = p.bg || '#ffffff'; c.fillRect(tail * 20 - 14, h / 2 - 9, 28, 10);
  }
  text(c, s, 0, 2, p.size || 44, p.fg || INK);
}

function door(c, p, t) {
  const w = 230, h = 400;
  if (p.glow !== false) { c.save(); c.shadowColor = p.color || '#ffb347'; c.shadowBlur = 70 + Math.sin(t * 3) * 10; rr(c, -w / 2, -h, w, h, 0); c.beginPath(); c.moveTo(-w / 2, 0); c.lineTo(-w / 2, -h + w / 2); c.arc(0, -h + w / 2, w / 2, Math.PI, 0); c.lineTo(w / 2, 0); c.closePath(); c.fillStyle = p.color || '#ffb347'; c.fill(); c.restore(); }
  c.beginPath(); c.moveTo(-w / 2, 0); c.lineTo(-w / 2, -h + w / 2); c.arc(0, -h + w / 2, w / 2, Math.PI, 0); c.lineTo(w / 2, 0); c.closePath(); fillStroke(c, p.color || '#ffb347', 5);
  if (p.icon === 'restart') { c.beginPath(); c.arc(0, -h + 120, 40, -0.3, Math.PI * 1.6); c.lineWidth = 9; c.strokeStyle = INK; c.stroke(); poly(c, [[34, -h + 70], [60, -h + 106], [22, -h + 110]], INK, 0); }
  if (p.icon === 'sun') { circle(c, 0, -h + 120, 26, '#ffffff', 4); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; line(c, Math.cos(a) * 38, -h + 120 + Math.sin(a) * 38, Math.cos(a) * 52, -h + 120 + Math.sin(a) * 52, 5); } }
  if (p.label) fitText(c, p.label, 0, -h + 220, 36, w - 30);
  if (p.sub) fitText(c, p.sub, 0, -h + 262, 20, w - 40, INK, 700);
}

export const PROPS = {
  phone, polaroid, bubble, door,
  think: (c, p) => bubble(c, Object.assign({ think: true }, p)),
  clock: (c, p) => { SETS._clock(c, 0, 0, 170, [p.h ?? 10, p.m ?? 42]); if (p.label) { box(c, -150, 200, 300, 90, '#1d1d24', 12, 0); text(c, p.label, 0, 246, 64, '#ffd43b'); } },
  calendar: (c, p) => { box(c, -150, -170, 300, 340, '#f6f6f2', 14, 6); rr(c, -150, -170, 300, 80, 14); fillStroke(c, '#e03131', 6); text(c, p.top || '', 0, -130, 40, '#fff'); fitText(c, p.label || '2009', 0, 20, 110, 260); },
  table_front: (c, p) => { box(c, -600, -30, 1200, 50, p.color || '#c92a2a', 6); box(c, -600, 20, 1200, 230, shade(p.color || '#c92a2a', -0.12), 0); for (const x of (p.plates || [])) { ellipse(c, x, -34, 70, 16, '#ffffff', 4); } },
  desk_front: (c, p) => { box(c, -(p.w || 300) / 2, -30, p.w || 300, 40, p.color || '#c08552', 6); box(c, -(p.w || 300) / 2 + 20, 10, (p.w || 300) - 40, 230, shade(p.color || '#c08552', -0.1), 4); },
  highchair: (c, p) => { line(c, -90, 0, -60, -330, 12, '#f1f3f5'); line(c, 90, 0, 60, -330, 12, '#f1f3f5'); box(c, -110, -340, 220, 30, '#f8f9fa', 12); box(c, -80, -520, 160, 190, '#f08c3a', 30); },
  highchair_tray: (c, p) => { box(c, -130, -330, 260, 34, '#f8f9fa', 14); if (p.bowl !== false) { c.beginPath(); c.arc(0, -334, 46, 0, Math.PI); c.closePath(); fillStroke(c, '#f2c94c', 5); } },
  money: (c, p) => { for (let i = 0; i < (p.n || 3); i++) { box(c, -120 + i * 8, -30 - i * 22, 240, 110, '#8ce99a', 8); circle(c, i * 8, 25 - i * 22, 26, '#b2f2bb', 4); } if (p.label) { box(c, -160, 70, 320, 80, '#ffd43b', 10); fitText(c, p.label, 0, 110, 50, 290); } },
  usb: (c, p) => { box(c, -50, -140, 100, 220, p.color || '#1f1f24', 16); box(c, -34, -200, 68, 64, '#c9ced6', 6); box(c, -18, -186, 12, 16, INK, 2, 0); box(c, 6, -186, 12, 16, INK, 2, 0); },
  cake: (c, p) => { box(c, -130, -110, 260, 110, '#ffc9de', 16); box(c, -130, -60, 260, 20, '#e64980', 0, 0); for (const x of [-60, 0, 60]) { line(c, x, -110, x, -160, 8, '#4dabf7'); ellipse(c, x, -174, 9, 14, '#ffd43b', 3); } },
  glass: (c, p) => { poly(c, [[-50, -200], [50, -200], [12, -110], [-12, -110]], '#f8e7a1'); line(c, 0, -110, 0, -30, 6); box(c, -40, -34, 80, 14, '#f1f3f5', 6, 4); },
  box: (c, p) => { box(c, -150, -170, 300, 170, '#c8955f', 6); line(c, -150, -120, 150, -120, 4); if (p.label) fitText(c, p.label, 0, -60, 44, 260); },
  building: (c, p) => { box(c, -90, -240, 180, 240, '#e9dcc4', 4); for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) box(c, -66 + i * 48, -216 + j * 54, 32, 38, '#4f7fd0', 2, 3); },
  heart: (c, p) => { c.beginPath(); c.moveTo(0, 40); c.bezierCurveTo(-70, -10, -40, -70, 0, -30); c.bezierCurveTo(40, -70, 70, -10, 0, 40); fillStroke(c, p.color || '#ff4d6d'); if (p.broken) { c.beginPath(); c.moveTo(0, -30); c.lineTo(-10, -5); c.lineTo(8, 8); c.lineTo(0, 38); c.lineWidth = 6; c.strokeStyle = INK; c.stroke(); } },
  mark: (c, p) => { text(c, p.char || '!', 0, 0, p.size || 120, p.color || '#e03131'); },
  icon: (c, p) => { box(c, -60, -60, 120, 120, p.bg || '#ffffff', 26); text(c, p.char || '?', 0, 4, 70, p.color || INK); },
  ring: (c, p) => { c.beginPath(); c.ellipse(0, 0, p.rx || 150, p.ry || 190, 0.05, 0, Math.PI * 2 * (p._circleK ?? 1)); c.lineWidth = 10; c.strokeStyle = p.color || '#e03131'; c.stroke(); },
  cross: (c, p) => { line(c, -100, -100, 100, 100, 16, '#e03131'); line(c, 100, -100, -100, 100, 16, '#e03131'); },
  arrow: (c, p) => { poly(c, [[-90, -22], [40, -22], [40, -55], [100, 0], [40, 55], [40, 22], [-90, 22]], p.color || '#ffd43b'); },
  bus: (c, p) => { box(c, -360, -260, 720, 240, p.color || '#f1f3f5', 26); for (let i = 0; i < 5; i++) box(c, -320 + i * 130, -230, 100, 90, '#8fc1ec', 8, 4); box(c, -360, -110, 720, 30, '#2f9e44', 0, 4); circle(c, -220, -20, 44, '#333'); circle(c, 220, -20, 44, '#333'); },
  car: (c, p) => { box(c, -220, -130, 440, 100, p.color || '#e03131', 30); poly(c, [[-130, -130], [-80, -210], [90, -210], [140, -130]], p.color || '#e03131'); box(c, -70, -195, 70, 55, '#8fc1ec', 6, 4); box(c, 15, -195, 80, 55, '#8fc1ec', 6, 4); circle(c, -130, -30, 40, '#333'); circle(c, 130, -30, 40, '#333'); },
  zzz: (c, p, t) => { for (let i = 0; i < 3; i++) { const k = (t * 0.6 + i / 3) % 1; c.save(); c.globalAlpha = 1 - k; text(c, 'Z', i * 26 + k * 30, -k * 120 - i * 10, 40 + i * 10, '#ffffff'); c.restore(); } },
  laptop: (c, p) => { box(c, -130, -170, 260, 170, '#2b2f3a', 10); box(c, -116, -156, 232, 142, p.screen || '#2b6ad6', 4, 0); if (p.label) fitText(c, p.label, 0, -86, 38, 200, '#fff'); box(c, -160, -6, 320, 20, '#9aa3b2', 6); },
  sign: (c, p) => { line(c, 0, 0, 0, -260, 12); box(c, -170, -380, 340, 130, p.bg || '#ffffff', 12); fitText(c, p.text || '', 0, -315, 50, 300, p.fg || INK); },
  string: (c, p) => { c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo((p.dx || 0) / 2, (p.dy || 0) / 2 + 40, p.dx || 0, p.dy || 0); c.lineWidth = 6; c.strokeStyle = '#e03131'; c.stroke(); },
  frame: (c, p, t, cast) => { box(c, -170, -150, 340, 300, '#fff8e6', 6, 6); box(c, -146, -126, 292, 200, '#6d6875', 2, 4); (p.who || []).forEach((id, i, a) => { const ch = cast[id]; if (ch) { c.save(); rr(c, -146, -126, 292, 200, 2); c.clip(); drawCharacter(c, ch, { x: (i - (a.length - 1) / 2) * 90, y: 230, s: 0.55, emo: p.emo || 'neutral', noShadow: true }, t); c.restore(); } }); if (p.caption) fitText(c, p.caption, 0, 112, 26, 300, INK, 800); },
  hand: (c, p) => { box(c, -50, -900, 100, 860, p.sleeve || '#2b2b33', 20); circle(c, 0, -10, 52, p.skin || '#f3c9a6'); if (p.bracelet) box(c, -54, -90, 108, 30, p.bracelet, 8); },
  chart: (c, p) => { box(c, -220, -170, 440, 300, '#20283b', 14); c.beginPath(); c.moveTo(-190, 90); c.bezierCurveTo(-60, 70, 20, -30, 190, -130); c.lineWidth = 9; c.strokeStyle = p.color || '#51cf66'; c.stroke(); },
};

export function drawProp(c, p, t, cast) {
  const fn = PROPS[p.type];
  if (fn) fn(c, p, t, cast);
}
