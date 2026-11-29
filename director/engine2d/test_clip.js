// 4-second proof-of-concept clip in the reference style (1080x1920, 30 fps):
// shot 1 (0-2 s) wide nursery, slow push-in, the nanny talks, the baby looks up;
// shot 2 (2-4 s) hard cut closer, both laugh, hearts float up; 2-word karaoke captions.
// usage: node director/engine2d/test_clip.js assets/formats/riche/cast.json out.mp4
import fs from 'fs';
import path from 'path';
import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';
import { drawCharacter, DEFS, INK, shade } from './character.js';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const [castPath, out] = process.argv.slice(2);
const cast = JSON.parse(fs.readFileSync(castPath, 'utf8'));
const W = 1080, H = 1920, FPS = 30, DUR = 4;
const font = (f) => fs.readFileSync(path.join(ROOT, 'assets/fonts', f)).toString('base64');

// ---- decor: nursery (pale wall, big window on a garden, pink curtains, wooden floor in perspective, pink rug)
function nursery() {
  let s = `<rect width="1600" height="2400" x="-260" y="-240" fill="#f4ecdf"/>`;
  s += `<rect x="-260" y="1080" width="1600" height="1300" fill="#e7dccb"/>`;
  for (let i = -12; i <= 12; i++) s += `<line x1="${540 + i * 70}" y1="1080" x2="${540 + i * 260}" y2="2300" stroke="#cdbfaa" stroke-width="3"/>`;
  for (const y of [1180, 1320, 1520, 1800]) s += `<line x1="-260" y1="${y}" x2="1340" y2="${y}" stroke="#d6c9b5" stroke-width="2"/>`;
  s += `<rect x="-260" y="1062" width="1600" height="24" fill="#d9cbb5" stroke="${INK}" stroke-width="4"/>`;
  // window
  s += `<rect x="150" y="300" width="780" height="560" rx="10" fill="#bfe6ff" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="156" y="640" width="768" height="214" fill="#7fcf6b"/><ellipse cx="540" cy="700" rx="140" ry="26" fill="#9ad8ff" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M156,640 Q300,600 420,640 T700,630 T924,640" fill="#6cbf5a" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect x="610" y="470" width="220" height="140" fill="#ffffff" stroke="${INK}" stroke-width="4"/>` + [0, 1, 2].map(i => `<rect x="${630 + i * 66}" y="500" width="40" height="40" fill="#9ad8ff" stroke="${INK}" stroke-width="3"/>`).join('');
  s += `<path d="M600,470 L720,410 L840,470Z" fill="#9aa7c7" stroke="${INK}" stroke-width="4"/>`;
  s += `<line x1="540" y1="300" x2="540" y2="860" stroke="${INK}" stroke-width="6"/><rect x="130" y="850" width="820" height="26" rx="6" fill="#ffffff" stroke="${INK}" stroke-width="5"/>`;
  for (const [x, sgn] of [[120, 1], [960, -1]]) s += `<path d="M${x},270 Q${x + sgn * 80},560 ${x + sgn * 10},900 L${x + sgn * 130},900 Q${x + sgn * 150},560 ${x + sgn * 120},270Z" fill="#f7a8c4" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="80" y="255" width="920" height="22" rx="11" fill="#d8b27a" stroke="${INK}" stroke-width="4"/>`;
  // balloons + gifts
  for (const [x, y, c] of [[60, 420, '#ff8fb1'], [10, 520, '#9ad8ff'], [95, 560, '#c5e86c']]) s += `<line x1="${x}" y1="${y + 50}" x2="${x + 20}" y2="760" stroke="${INK}" stroke-width="2"/><ellipse cx="${x}" cy="${y}" rx="44" ry="52" fill="${c}" stroke="${INK}" stroke-width="4"/>`;
  for (const [x, y, w, c] of [[860, 960, 150, '#ff6b6b'], [930, 880, 110, '#ffd23f']]) s += `<rect x="${x}" y="${y}" width="${w}" height="${w * 0.75}" rx="6" fill="${c}" stroke="${INK}" stroke-width="4"/><rect x="${x + w / 2 - 10}" y="${y}" width="20" height="${w * 0.75}" fill="#ffffff" stroke="${INK}" stroke-width="3"/>`;
  // rug
  s += `<ellipse cx="540" cy="1460" rx="720" ry="200" fill="#f8c6d8" stroke="${INK}" stroke-width="5"/><ellipse cx="540" cy="1460" rx="620" ry="160" fill="none" stroke="#f3a9c4" stroke-width="6"/>`;
  return s;
}
function heart(x, y, sc, op) { return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${op}"><path d="M0,22 C-34,0 -20,-26 0,-10 C20,-26 34,0 0,22Z" fill="#ff6b9a" stroke="${INK}" stroke-width="4"/></g>`; }

// ---- captions: 2 words, uppercase, white with thick dark outline + drop shadow, spoken word in yellow
const WORDS = [['C\'EST', 0.15], ['AWA', 0.55], ['TA', 1.15], ['NOUNOU', 1.45], ['TU', 2.1], ['L\'ADORES', 2.4], ['DÉJÀ', 3.1]];
function caption(t) {
  let i = WORDS.findLastIndex(w => w[1] <= t); if (i < 0) return '';
  const g0 = i - (i % 2), pair = WORDS.slice(g0, g0 + 2);
  const since = t - WORDS[g0][1], pop = since < 0.12 ? 0.82 + 0.18 * (since / 0.12) * 1.1 : 1;
  const txt = pair.map(([w, at], k) => `<tspan fill="${at <= t ? (k === (i % 2) ? '#ffd23f' : '#ffffff') : '#ffffff'}">${w}</tspan>`).join(' ');
  const base = `font-family="CAP" font-size="92" text-anchor="middle" letter-spacing="2"`;
  return `<g transform="translate(540,1600) scale(${pop})"><text ${base} x="6" y="10" fill="#000" opacity="0.35" stroke="#000" stroke-width="22" stroke-linejoin="round">${pair.map(p => p[0]).join(' ')}</text>` +
    `<text ${base} x="0" y="0" stroke="#1d1a26" stroke-width="20" stroke-linejoin="round" fill="#1d1a26">${pair.map(p => p[0]).join(' ')}</text><text ${base} x="0" y="0">${txt}</text></g>`;
}

function frame(t) {
  const baby = cast.heros_bebe.app, nanny = cast.nounou.app;
  let cam, chars;
  if (t < 2) {
    const k = 1 + 0.06 * (t / 2); cam = `translate(540,1150) scale(${k}) translate(-540,-1150)`;
    chars = drawCharacter(baby, { x: 380, y: 1480, scale: 2.1, t, expr: t > 0.9 ? 'happy' : 'neutral', gaze: 1 }) +
      drawCharacter(nanny, { x: 720, y: 1500, scale: 2.05, t, talk: t > 0.1 && t < 1.9, expr: 'happy', pose: t > 1.0 ? 'wave' : 'idle' });
  } else {
    const u = t - 2, k = 1.45 + 0.05 * (u / 2); cam = `translate(540,1150) scale(${k}) translate(-540,-1080)`;
    chars = drawCharacter(baby, { x: 400, y: 1480, scale: 2.1, t, expr: 'laugh', pose: 'cheer' }) +
      drawCharacter(nanny, { x: 700, y: 1500, scale: 2.05, t, expr: 'laugh', tilt: Math.sin(t * 10) * 2 });
    for (let i = 0; i < 6; i++) { const a = (u * 0.5 + i / 6) % 1; chars += heart(330 + i * 90 + Math.sin(a * 6 + i) * 20, 1040 - a * 420, 0.9 + (i % 3) * 0.2, Math.min(1, (1 - a) * 2)); }
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${DEFS}<g transform="${cam}">${nursery()}${chars}</g>${caption(t)}</svg>`;
}

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H } });
await page.setContent(`<html><head><style>@font-face{font-family:CAP;src:url(data:font/ttf;base64,${font('Poppins-900.ttf')})}body{margin:0}</style></head><body><div id="s"></div></body></html>`);
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
for (let i = 0; i < DUR * FPS; i++) {
  await page.evaluate((svg) => { document.getElementById('s').innerHTML = svg; }, frame(i / FPS));
  if (i === 0) await page.evaluate(() => document.fonts.ready);
  const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
await browser.close();
console.log('ok', out);
