// Character sheet + vertical cards for a 2D cast file.
// usage: node director/engine2d/sheet.js assets/formats/riche/cast.json [--title "..."]
// -> <cast dir>/sheet.png (+ sheet_bande.png / sheet_format.png) and <cast dir>/cards/<id>.png
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { drawCharacter, drawCat, proportions, DEFS, INK } from './character.js';
import { svgToPng, close } from './svg2png.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const args = process.argv.slice(2);
const castPath = args[0];
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const TITLE = opt('--title', 'LES PERSONNAGES');
const outDir = path.dirname(path.resolve(castPath));
const cast = JSON.parse(fs.readFileSync(castPath, 'utf8'));
const ids = Object.keys(cast).filter(k => !k.startsWith('_'));
const font = (f) => fs.readFileSync(path.join(ROOT, 'assets/fonts', f)).toString('base64');
const FONTS = `<style>@font-face{font-family:LG;src:url(data:font/ttf;base64,${font('LuckiestGuy-Regular.ttf')})}@font-face{font-family:PP;src:url(data:font/ttf;base64,${font('Poppins-800.ttf')})}</style>`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const BG = '#fbf3e4', CARD = '#ffffff', ACC = '#7b3fe4', YEL = '#ffd23f';

function title(x, y, txt, size, fill = YEL, anchor = 'start') {
  return `<text x="${x}" y="${y}" font-family="LG" font-size="${size}" fill="${fill}" stroke="${INK}" stroke-width="${size / 9}" paint-order="stroke" text-anchor="${anchor}" letter-spacing="1">${esc(txt)}</text>`;
}
function wrap(txt, max) { const out = []; let cur = ''; for (const w of txt.split(' ')) { if ((cur + ' ' + w).trim().length > max) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } return out.concat(cur); }
function body(txt, x, y, size, max, fill = '#3b3149', lh = 1.4, anchor = 'start') { return wrap(txt, max).map((l, i) => `<text x="${x}" y="${y + i * size * lh}" font-family="PP" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${esc(l)}</text>`).join(''); }
function panel(x, y, w, h, fill = CARD, r = 26) { return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${INK}" stroke-width="4"/>`; }
function floor(x, y, w) { return `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w * 0.16}" fill="#000" opacity="0.10"/>`; }

// a character fitted in a box (feet on the box bottom)
function fig(c, bx, by, bw, bh, o = {}) {
  if (c.kind === 'cat') { const s = Math.min(bw / 120, bh / 160) * 0.85; return floor(bx + bw / 2, by + bh - 14, bw * 0.3) + `<g transform="translate(${bx + bw / 2},${by + bh - 14})">${drawCat({ scale: s, t: o.t || 0 })}</g>`; }
  const p = proportions(c.app);
  const s = Math.min((bh - 30) / (p.height + (c.app.crown || c.app.partyHat ? 30 : 8) + (o.pose === 'wave' || o.pose === 'cheer' ? 0 : 0)), (bw - 10) / (p.tw + p.armW * 2.2 + 6)) * (o.k || 1);
  return floor(bx + bw / 2, by + bh - 14, bw * 0.32) + drawCharacter(c.app, { x: bx + bw / 2, y: by + bh - 14, scale: s, t: 0.25, still: true, blink: 0, ...o });
}
// head close-up with a given expression
function headShot(c, bx, by, bw, bh, expr) {
  const p = proportions(c.app);
  const s = bw / (p.hrx * 2 * 1.5);
  const cx = bx + bw / 2, cy = by + bh * 0.55;
  const id = 'hs' + Math.random().toString(36).slice(2, 8);
  return `<clipPath id="${id}"><rect x="${bx}" y="${by}" width="${bw}" height="${bh}" rx="18"/></clipPath><rect x="${bx}" y="${by}" width="${bw}" height="${bh}" rx="18" fill="#fff4dc"/>` +
    `<g clip-path="url(#${id})">${drawCharacter(c.app, { x: cx, y: cy - p.headY * s, scale: s, expr, t: 0.25, still: true, blink: 0 })}</g><rect x="${bx}" y="${by}" width="${bw}" height="${bh}" rx="18" fill="none" stroke="${INK}" stroke-width="3"/>`;
}
const EXPRS = [['joy', 'joie'], ['shocked', 'choc'], ['cry', 'pleurs'], ['angry', 'colère'], ['smug', 'malin'], ['love', 'amour']];
const POSES = [['wave', 'salut', 'happy'], ['hands_face', 'panique', 'shocked'], ['cry', 'pleure', 'cry'], ['sit', 'assis', 'neutral']];

function row(id, y, W) {
  const c = cast[id], RH = 560;
  let s = panel(30, y, W - 60, RH - 30);
  s += title(64, y + 78, c.name.toUpperCase(), 58, c.group === 'bande' ? YEL : '#ff7a1a');
  s += `<text x="66" y="${y + 122}" font-family="PP" font-size="26" fill="${ACC}">${esc(c.role || '')}</text>`;
  s += body(c.tagline || '', 66, y + 172, 25, 34);
  let x = 520;
  s += `<rect x="${x}" y="${y + 24}" width="300" height="${RH - 78}" rx="20" fill="#eaf4ff"/>` + fig(c, x, y + 24, 300, RH - 78);
  x += 320;
  if (c.kind === 'cat') return s + `<text x="${x + 20}" y="${y + 280}" font-family="PP" font-size="30" fill="#3b3149">Animations : queue qui ondule, clignement.</text>`;
  s += `<rect x="${x}" y="${y + 24}" width="210" height="${RH - 78}" rx="20" fill="#f1ecff"/>` + fig(c, x, y + 24, 210, RH - 78, { view: 'back' }) + `<text x="${x + 105}" y="${y + 58}" font-family="PP" font-size="22" fill="#6b5f7a" text-anchor="middle">dos</text>`;
  x += 230;
  for (const [pose, lbl, expr] of POSES) {
    s += `<rect x="${x}" y="${y + 24}" width="200" height="${RH - 78}" rx="20" fill="#fff6e6"/>` + fig(c, x, y + 24, 200, RH - 78, { pose, expr, t: pose === 'wave' ? 0.1 : 0.25, k: pose === 'wave' ? 0.8 : 0.92 }) + `<text x="${x + 100}" y="${y + 58}" font-family="PP" font-size="22" fill="#6b5f7a" text-anchor="middle">${lbl}</text>`;
    x += 215;
  }
  x += 10;
  EXPRS.forEach(([e, lbl], i) => {
    const hx = x + (i % 3) * 172, hy = y + 24 + Math.floor(i / 3) * 245;
    s += headShot(c, hx, hy, 160, 200, e) + `<text x="${hx + 80}" y="${hy + 230}" font-family="PP" font-size="22" fill="#6b5f7a" text-anchor="middle">${lbl}</text>`;
  });
  return s;
}

function sheet(list, sub) {
  const W = 520 + 320 + 230 + 4 * 215 + 10 + 3 * 172 + 50, RH = 560, H = 250 + list.length * RH;
  let s = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${FONTS}${DEFS}<rect width="${W}" height="${H}" fill="${BG}"/>`;
  s += title(W / 2, 120, TITLE, 110, YEL, 'middle') + `<text x="${W / 2}" y="190" font-family="PP" font-size="38" fill="#3b3149" text-anchor="middle">${esc(sub)}</text>`;
  list.forEach((id, i) => { s += row(id, 240 + i * RH, W); });
  return [s + '</svg>', W, H];
}

function card(id) {
  const c = cast[id];
  let s = `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">${FONTS}${DEFS}<rect width="1080" height="1920" fill="${BG}"/>`;
  s += `<circle cx="540" cy="900" r="430" fill="#ffe7a8"/>` + title(540, 170, c.name.toUpperCase(), 120, YEL, 'middle');
  s += `<text x="540" y="240" font-family="PP" font-size="40" fill="${ACC}" text-anchor="middle">${esc(c.role || '')}</text>`;
  s += body(c.tagline || '', 540, 310, 38, 44, '#3b3149', 1.35, 'middle');
  s += fig(c, 140, 420, 800, 1060, { pose: c.kind ? undefined : 'wave', expr: 'happy', t: 0.1 });
  if (!c.kind) EXPRS.slice(0, 5).forEach(([e], i) => { s += headShot(c, 40 + i * 204, 1560, 184, 230, e); });
  return s + '</svg>';
}

const groups = {};
for (const id of ids) (groups[cast[id].group || 'all'] ||= []).push(id);
const gi = cast._groups || {};
fs.mkdirSync(path.join(outDir, 'cards'), { recursive: true });
for (const [g, list] of Object.entries(groups)) {
  const [svg, W, H] = sheet(list, gi[g] || '');
  await svgToPng(svg, W, H, path.join(outDir, `sheet_${g}.png`));
  console.log('sheet', g, W, H);
}
for (const id of ids) await svgToPng(card(id), 1080, 1920, path.join(outDir, 'cards', `${id}.png`));
await close();
console.log('cards', ids.length);
