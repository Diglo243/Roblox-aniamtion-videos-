// Renders the 2D cast: one card per character, expression sheets, head icons, line-up.
// usage: node director/flat2d/render_cast2d.js [outDir]
'use strict';
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const K = require('./characters2d');

const ROOT = path.resolve(__dirname, '../..');
const OUT = path.resolve(process.argv[2] || path.join(ROOT, 'assets/cast2d'));
const cast = JSON.parse(fs.readFileSync(path.join(ROOT, 'assets/cast2d/cast2d.json'), 'utf8'));
const font = n => fs.readFileSync(path.join(ROOT, `assets/fonts/Poppins-${n}.ttf`)).toString('base64');
const FONTS = `@font-face{font-family:P;font-weight:800;src:url(data:font/ttf;base64,${font(800)})}
@font-face{font-family:P;font-weight:700;src:url(data:font/ttf;base64,${font(700)})}`;
const EMOS = ['neutral', 'happy', 'sad', 'cry', 'angry', 'shock', 'anxious', 'bored'];
const EMO_FR = { neutral: 'neutre', happy: 'joie', sad: 'triste', cry: 'pleurs', angry: 'colère', shock: 'choc', anxious: 'stress', bored: 'blasé' };

// caption-style text: white (or yellow) Poppins, thick dark outline
const label = (x, y, txt, size, color = '#fff') =>
  `<text x="${x}" y="${y}" text-anchor="middle" font-family="P" font-weight="800" font-size="${size}" ` +
  `stroke="${K.OL}" stroke-width="${size * 0.22}" stroke-linejoin="round" paint-order="stroke" fill="${color}">${txt}</text>`;

const bgBlob = (w, h, col) =>
  `<rect width="${w}" height="${h}" fill="${col}"/>` +
  `<circle cx="${w / 2}" cy="${h * 0.46}" r="${w * 0.46}" fill="${K.shade(col, 0.35)}"/>`;

const charG = (c, opts, x, y, s) => {
  const sc = s * (c.scale || 1);
  // feet at local y = 540 -> anchor there
  return `<g transform="translate(${x} ${y}) scale(${sc}) translate(-200 -540)">${K.body(c, opts)}</g>`;
};
const headG = (c, emo, x, y, s) =>
  `<g transform="translate(${x} ${y}) scale(${s}) translate(-200 -170)">${K.head(c, emo)}</g>`;
const brainG = (emo, x, y, s, col) =>
  `<g transform="translate(${x} ${y}) scale(${s}) translate(-200 -230)">${K.brain(emo, col)}</g>`;

function card(id, c) {
  const W = 1080, H = 1920;
  let s = bgBlob(W, H, c.bg);
  if (id === 'mascot') s += brainG('happy', W / 2, 900, 2.4, c.color);
  else s += charG(c, { emo: 'happy', pose: 'wave' }, W / 2, 1420, 2.2);
  s += label(W / 2, 1600, c.name, 120, '#FFE45C') + label(W / 2, 1710, c.role.toLowerCase(), 60);
  return { W, H, svg: s };
}

function expressions(id, c) {
  const W = 1600, H = 1000;
  let s = `<rect width="${W}" height="${H}" fill="${c.bg}"/>`;
  s += label(W / 2, 90, `${c.name} — expressions`, 64);
  EMOS.forEach((e, i) => {
    const x = 200 + (i % 4) * 400, y = 300 + Math.floor(i / 4) * 420;
    s += `<circle cx="${x}" cy="${y}" r="165" fill="${K.shade(c.bg, 0.4)}"/>`;
    s += id === 'mascot' ? brainG(e, x, y + 20, 0.9, c.color) : headG(c, e, x, y, 1.05);
    s += label(x, y + 215, EMO_FR[e], 46);
  });
  return { W, H, svg: s };
}

function poses(id, c) {
  const W = 1600, H = 900;
  let s = `<rect width="${W}" height="${H}" fill="${c.bg}"/>`;
  s += label(W / 2, 90, `${c.name} — poses`, 64);
  const P = [['idle', 'neutral', 'debout'], ['wave', 'happy', 'salut'], ['point', 'angry', 'montre'], ['cheer', 'happy', 'victoire'], ['think', 'anxious', 'réfléchit']];
  P.forEach(([pose, emo, fr], i) => {
    const x = 170 + i * 315;
    s += charG(c, { pose, emo }, x, 760, 0.95);
    s += label(x, 850, fr, 44);
  });
  return { W, H, svg: s };
}

function lineup() {
  const W = 1920, H = 1080;
  let s = bgBlob(W, H, '#F7EFD9').replace(/r="[\d.]+"/, `r="${H * 0.62}"`);
  const ids = ['karim', 'nadia', 'lea', 'yanis', 'noe', 'iris'];
  ids.forEach((id, i) => {
    const c = cast.characters[id], x = 200 + i * 304;
    s += charG(c, { emo: 'happy', pose: 'idle' }, x, 880, 1.25);
    s += label(x, 970, c.name.replace(/^(Papa|Maman|Dr) /, ''), 46, '#FFE45C');
  });
  s += brainG('happy', W / 2, 150, 0.45, cast.mascot.color);
  return { W, H, svg: s };
}

function heads() {
  const ids = Object.keys(cast.characters);
  const W = 260 * ids.length + 40, H = 340;
  let s = `<rect width="${W}" height="${H}" fill="#2A2350"/>`;
  ids.forEach((id, i) => {
    const c = cast.characters[id], x = 150 + i * 260;
    s += headG(c, 'neutral', x, 150, 0.85) + label(x, 315, c.name, 34);
  });
  return { W, H, svg: s };
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const shot = async ({ W, H, svg }, file) => {
    await page.setViewportSize({ width: W, height: H });
    await page.setContent(`<html><head><style>${FONTS} html,body{margin:0}</style></head><body>` +
      `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${svg}</svg></body></html>`);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(OUT, file) });
    console.log('wrote', file);
  };
  const all = { ...cast.characters, mascot: cast.mascot };
  for (const [id, c] of Object.entries(all)) {
    await shot(card(id, c), `card_${id}.png`);
    await shot(expressions(id, c), `expressions_${id}.png`);
    if (id !== 'mascot') await shot(poses(id, c), `poses_${id}.png`);
  }
  await shot(lineup(), 'lineup.png');
  await shot(heads(), 'heads.png');
  await browser.close();
})();
