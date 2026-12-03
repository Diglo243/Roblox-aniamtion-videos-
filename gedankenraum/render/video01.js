// Video 01: "Ängstlich vs. vermeidend". Shot list timed on the voice-over (see words.json).
'use strict';
const DURATION = 58.6;
const J = PEOPLE.jonas, L = PEOPLE.lena;

// start time of the nth occurrence of a word token in the voice-over
function T(tok, nth = 1) {
  let n = 0;
  for (const w of DATA.words) if (w.w === tok && ++n === nth) return w.s;
  throw new Error('word not found: ' + tok);
}

// draw a full 1080x1920 scene scaled into a rounded panel; returns content->screen mapper
function panel(ctx, px, py, pw, ph, sc, fx, fy, fn) {
  ctx.save(); rr(ctx, px, py, pw, ph, 18); ctx.clip();
  ctx.translate(px + pw / 2, py + ph / 2); ctx.scale(sc, sc); ctx.translate(-fx, -fy);
  fn(); ctx.restore();
  ctx.save(); ctx.strokeStyle = 'rgba(200,185,255,0.18)'; ctx.lineWidth = 2; rr(ctx, px, py, pw, ph, 18); ctx.stroke(); ctx.restore();
  return (x, y) => [px + pw / 2 + (x - fx) * sc, py + ph / 2 + (y - fy) * sc];
}
function splitBg(ctx, t) {
  ctx.fillStyle = '#140F26'; ctx.fillRect(0, 0, W, H);
  glow(ctx, W / 2, H / 2, 900, '#6B5BB5', 0.12);
  dust(ctx, t, { n: 30, alpha: 0.6 });
}

// café scene (table, pendant, window, shelf) with one person
function cafe(ctx, t, P, o = {}) {
  room(ctx, { floorY: 1150 });
  windowBox(ctx, 60, 470, 170, 560, 'sunset', t, { night: o.night ?? 0 });
  shelf(ctx, 760, 760);
  if (o.clock) wallClock(ctx, 880, 560, 46, t, o.clockSpeed ?? 0.05);
  pendant(ctx, 540, 300, t);
  const ty = 1150;
  const b = bust(ctx, P, 540, ty, t, o);
  woodTable(ctx, ty);
  bustHands(ctx, P, 540, ty, o);
  cup(ctx, 700, 1290, 1.1, t, o.cupColor ?? '#F4F1FA');
  return b;
}

function standingRoom(ctx, t, o = {}) {
  room(ctx, { floorY: 1440, floorGlowX: o.glowX ?? 540 });
  if (o.frame !== false) frameMoon(ctx, o.frameX ?? 400, o.frameY ?? 600, 280, 160);
  if (o.lampX != null) floorLamp(ctx, o.lampX, 1440, t);
}

const LOGO = new Image();
LOGO.src = 'pp.svg';
function logoScene(ctx, t, k, o = {}) {
  ctx.fillStyle = '#1B1530'; ctx.fillRect(0, 0, W, H);
  const s = o.size ?? 1080, y = o.y ?? (H - s) / 2;
  ctx.save(); ctx.filter = `brightness(${lerp(0.45, 1, k)})`;
  ctx.drawImage(LOGO, (W - s) / 2, y, s, s); ctx.restore();
  glow(ctx, W / 2 + s * 0.08, y + s * 0.42, s * 0.25, C.warm, 0.25 * k);
  dust(ctx, t, { n: 30, alpha: 0.7 });
}

// ---------------- shots ----------------
const SHOTS = [
  { // 1. split: he texts three times / she puts the phone away
    a: 0, b: 4.05, zoom: [1, 1.02], draw(ctx, t) {
      splitBg(ctx, t);
      panel(ctx, 30, 500, 500, 1120, 0.62, 540, 1080, () => {
        cafe(ctx, t, J, { dy: 16 });
        phone(ctx, 540, 1235, 1.3, { lit: 1, rot: 0.1 });
      });
      panel(ctx, 550, 500, 500, 1120, 0.62, 540, 1080, () => {
        cafe(ctx, t, L, { cupColor: '#E7D2C4' });
        const k = smooth(2.75, 3.15, t);
        phone(ctx, 540, 1235, 1.3, { lit: 1 - k, rot: -0.1 + k * 1.4 });
      });
      ['Hey…', 'Bist du noch wach?', 'Können wir reden?'].forEach((m, i) =>
        bubble(ctx, 280, 1330 + i * 96, m, (t - 0.35 - i * 0.55) / 0.35, { fs: 28 }));
    },
  },
  { // 2. attachment labels
    a: 4.05, b: 7.7, zoom: [1, 1.05], focus: [540, 1000], draw(ctx, t) {
      standingRoom(ctx, t, { lampX: 950, frameX: 400 });
      const j = standing(ctx, J, 350, 1440, t, { face: 1, reach: 0.45 * smooth(4.7, 5.4, t) });
      const l = standing(ctx, L, 720, 1440, t, { face: -1, ph: 1.3 });
      label(ctx, 'Ängstliche Bindung', 250, 470, j.headX - 10, j.headY - 80, (t - T('ängstliche')) / 0.5, { bend: -40 });
      label(ctx, 'Vermeidende Bindung', 810, 470, l.headX + 10, l.headY - 80, (t - T('vermeidende.')) / 0.5, { bend: 40 });
    },
  },
  { // 3. he wants to talk right away, tonight
    a: 7.7, b: 12.85, zoom: [1, 1.07], focus: [540, 900], draw(ctx, t) {
      const night = smooth(T('Abend,') - 0.4, T('Abend,') + 0.8, t);
      cafe(ctx, t, J, { s: 1.03, dy: 20, clock: true, clockSpeed: 6, night });
      bubble(ctx, 540, 470, 'Können wir heute noch reden?', (t - T('bevor')) / 0.35, { fs: 32 });
      label(ctx, 'Sofort.', 880, 690, null, null, (t - T('sofort')) / 0.3, { fs: 34 });
    },
  },
  { // 4. she needs calm, distance, time
    a: 12.85, b: 17.05, zoom: [1.04, 1], focus: [540, 1000], draw(ctx, t) {
      const lean = smooth(13.1, 14.2, t);
      cafe(ctx, t, L, { s: 1 - 0.07 * lean, dy: -40 * lean, cupColor: '#E7D2C4' });
      paperTag(ctx, 360, 1430, 'Ruhe', -0.08, (t - T('Ruhe.')) / 0.4);
      paperTag(ctx, 720, 1520, 'Abstand', 0.06, (t - T('Abstand.')) / 0.4);
      paperTag(ctx, 500, 1680, 'Zeit für sich', -0.03, (t - T('Zeit')) / 0.4);
    },
  },
  { // 5. he seeks closeness, she withdraws -> the trap
    a: 17.05, b: 24.1, zoom: [1, 1.1], focus: [560, 1000], draw(ctx, t) {
      standingRoom(ctx, t, { lampX: 980, frameX: 380 });
      const jx = lerp(280, 420, smooth(T('sucht') - 0.3, T('sucht') + 0.7, t));
      const lx = lerp(700, 840, smooth(T('zieht') - 0.2, T('zieht') + 0.8, t));
      const fall = smooth(T('Falle:') - 0.3, T('Falle:') + 0.3, t);
      const j = standing(ctx, J, jx, 1440, t, { face: 1, reach: 0.35 * smooth(17.6, 18.4, t) });
      const l = standing(ctx, L, lx, 1440, t, { face: -1, ph: 1.3, shrug: smooth(20, 20.6, t) * 0.8 });
      link(ctx, j.handX + 10, j.handY, lx - 70, l.chestY, t, smooth(17.5, 18.3, t), 0.15 + 0.5 * fall);
      bolts(ctx, j.headX, j.headY - 120, t, fall);
      bolts(ctx, l.headX, l.headY - 120, t, fall);
    },
  },
  { // 6. the more he pushes, the further she goes
    a: 24.1, b: 30.0, zoom: [1.08, 1.12], focus: [600, 1020], draw(ctx, t) {
      standingRoom(ctx, t, { lampX: 1040, frameX: 420, glowX: 600 });
      const d1 = T('drängt,'), w1 = T('weiter', 1), w2 = T('weiter', 2), d2 = T('drängt');
      const jx = 260 + 150 * smooth(d1 - 0.2, d1 + 0.6, t) + 150 * smooth(d2 - 0.2, d2 + 0.6, t);
      const lx = 620 + 140 * smooth(w1, w1 + 0.9, t) + 120 * smooth(w2, w2 + 0.9, t);
      const j = standing(ctx, J, jx, 1440, t, { face: 1, reach: 0.45 });
      const l = standing(ctx, L, lx, 1440, t, { face: -1, ph: 1.3, shrug: 0.9 });
      link(ctx, j.handX + 10, j.handY, lx - 70, l.chestY, t, 1, 0.65 + 0.35 * smooth(26, 29, t));
      bolts(ctx, j.headX, j.headY - 120, t, 1);
      bolts(ctx, l.headX, l.headY - 120, t, 1);
    },
  },
  { // 7. what's underneath: fear of abandonment / of losing oneself
    a: 30.0, b: 35.55, zoom: [1, 1.03], draw(ctx, t) {
      splitBg(ctx, t);
      let bj, bl;
      const mj = panel(ctx, 30, 500, 500, 1120, 0.62, 540, 1080, () => { bj = cafe(ctx, t, J); });
      const ml = panel(ctx, 550, 500, 500, 1120, 0.62, 540, 1080, () => { bl = cafe(ctx, t, L, { cupColor: '#E7D2C4' }); });
      const [jx, jy] = mj(bj.chestX, bj.chestY), [lx, ly] = ml(bl.chestX, bl.chestY);
      chestLight(ctx, jx, jy, t, (t - T('Angst,', 1) + 0.3) / 0.9, 'Angst, verlassen\nzu werden', 1500);
      chestLight(ctx, lx, ly, t, (t - T('Angst,', 2) + 0.3) / 0.9, 'Angst, sich selbst\nzu verlieren', 1500);
    },
  },
  { // 8. nobody is broken -> Gedankenraum head lights up
    a: 35.55, b: 37.4, zoom: [1, 1.12], focus: [540, 900], draw(ctx, t) {
      logoScene(ctx, t, smooth(35.7, 36.6, t));
    },
  },
  { // 9. he learns to calm himself
    a: 37.4, b: 41.45, zoom: [1.02, 1.08], focus: [540, 1050], draw(ctx, t) {
      room(ctx, { floorY: 1440 });
      windowBox(ctx, 720, 380, 240, 400, 'blinds', t);
      rays(ctx, 760, 380, { angle: -0.45, alpha: 1 });
      frameMoon(ctx, 120, 600, 160, 110);
      const seatY = bed(ctx, 470, 1440, 760);
      phone(ctx, 260, seatY + 2, 1, { rot: 1.5708 });
      const calm = smooth(T('beruhigen,') - 0.3, T('beruhigen,') + 0.8, t);
      glow(ctx, 600, 1000, 360, '#9C8BE6', 0.25 * calm);
      const j = seated(ctx, J, 600, seatY + 6, 1440, t, { face: -1, chest: calm, breath: 3 + 5 * calm, breathSpeed: 2.1 - 0.8 * calm });
      label(ctx, 'Erst mal durchatmen', 330, 700, j.chestX - 40, j.chestY - 20, (t - T('beruhigen,')) / 0.6, { bend: -30 });
      label(ctx, 'Keine Antwort nötig', 250, 1540, 260, seatY + 30, (t - T('Antwort.') + 0.4) / 0.6, { fs: 30, bend: 0 });
      dust(ctx, t);
    },
  },
  { // 10-11. she sits closer, says she needs a moment; then: not who is right
    a: 41.45, b: 52.6, zoom: [1.08, 0.98], focus: [560, 1080], draw(ctx, t) {
      room(ctx, { floorY: 1440, floorGlowX: 560 });
      frameMoon(ctx, 420, 560, 280, 160);
      floorLamp(ctx, 120, 1440, t);
      const seatY = sofa(ctx, 580, 1440, 700);
      const lx = lerp(850, 780, smooth(41.8, 43.2, t));
      const recht = T('recht'), geg = T('gegeneinander');
      const angry = smooth(recht - 0.4, recht, t) * (1 - smooth(geg + 0.4, geg + 1.2, t));
      const j = seated(ctx, J, 330, seatY, 1440, t, { face: 1, shrug: angry });
      const l = seated(ctx, L, lx, seatY, 1440, t, { face: -1, ph: 1.3, tint: 0.35 * angry });
      const out = 1 - smooth(47.1, 47.5, t);
      bubble(ctx, l.headX + 40, l.headY - 200, 'Ich brauche kurz Zeit.', (t - T('„Ich')) / 0.35, { fs: 32, alpha: out });
      bubble(ctx, l.headX + 40, l.headY - 96, 'Aber danach reden wir.', (t - T('Aber')) / 0.35, { fs: 32, alpha: out });
      const strike = smooth(geg - 0.2, geg + 0.5, t), fade = 1 - smooth(geg + 0.9, geg + 1.5, t);
      bubble(ctx, j.headX - 30, j.headY - 110, 'Ich hab recht!', (t - recht + 0.5) / 0.35, { fs: 32, color: '#C23F4A', strike, alpha: fade });
      bubble(ctx, l.headX + 30, l.headY - 110, 'Nein, ich!', (t - recht) / 0.35, { fs: 32, color: '#C23F4A', strike, alpha: fade });
      bolts(ctx, j.headX, j.headY - 60, t, angry * 0.9, 0.9);
      bolts(ctx, l.headX, l.headY - 60, t, angry * 0.9, 0.9);
      dust(ctx, t, { n: 30 });
    },
  },
  { // 12. together, against the problem
    a: 52.6, b: 55.15, zoom: [1, 1.06], focus: [600, 1050], draw(ctx, t) {
      standingRoom(ctx, t, { lampX: 110, frameX: 440, glowX: 600 });
      const g = T('Gegen'), z = T('zusammen.');
      const j = standing(ctx, J, 290, 1440, t, { face: 1, reach: 0.4 * smooth(g, g + 0.5, t) });
      const l = standing(ctx, L, 510, 1440, t, { face: 1, ph: 1.3, reach: 0.4 * smooth(g + 0.1, g + 0.6, t) });
      glow(ctx, 400, 1000, 420, C.warm, 0.18 * smooth(z, z + 0.6, t));
      problemBox(ctx, 820, 1440, (t - g + 0.25) / 0.4, t);
    },
  },
  { // 13. end card
    a: 55.15, b: DURATION, zoom: [1, 1.04], focus: [540, 960], draw(ctx, t) {
      logoScene(ctx, t, 1, { size: 760, y: 520 });
      const k = smooth(55.5, 56.2, t);
      ctx.save(); ctx.globalAlpha = k; ctx.textAlign = 'center';
      ctx.font = `800 84px ${FONT}`; ctx.fillStyle = '#FFFFFF'; ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 16;
      ctx.fillText('Gedankenraum', W / 2, 1420);
      ctx.font = `600 40px ${FONT}`; ctx.fillStyle = '#C9BBFF'; ctx.fillText('@gedankenraum', W / 2, 1490);
      ctx.restore();
    },
  },
];

// ---------------- frame renderer ----------------
const XF = 0.32; // crossfade length
const bufA = document.createElement('canvas'), bufB = document.createElement('canvas');
bufA.width = bufB.width = W; bufA.height = bufB.height = H;

function drawShot(ctx, sh, t) {
  ctx.save();
  const k = clamp((t - sh.a) / (sh.b - sh.a)), z = lerp(sh.zoom[0], sh.zoom[1], k);
  const [fx, fy] = sh.focus ?? [W / 2, H / 2];
  ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx, -fy);
  sh.draw(ctx, t);
  ctx.restore();
  vignette(ctx);
}

function renderAt(t) {
  const cv = document.getElementById('c'), ctx = cv.getContext('2d');
  let i = SHOTS.findIndex(s => t >= s.a && t < s.b);
  if (i < 0) i = SHOTS.length - 1;
  const cur = SHOTS[i], prev = SHOTS[i - 1];
  const ca = bufA.getContext('2d');
  drawShot(ca, cur, t);
  if (prev && t < cur.a + XF) {
    const cb = bufB.getContext('2d');
    drawShot(cb, prev, t);
    ctx.globalAlpha = 1; ctx.drawImage(bufB, 0, 0);
    ctx.globalAlpha = smooth(cur.a, cur.a + XF, t); ctx.drawImage(bufA, 0, 0); ctx.globalAlpha = 1;
  } else ctx.drawImage(bufA, 0, 0);
  captions(ctx, t, DATA);
}
