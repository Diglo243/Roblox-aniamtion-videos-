// Render a 2D film (projects/<p>/film.mjs) on top of its voice-over, in the reference style:
// word-aligned shots, Ken Burns camera, white flash at each chapter, 2-word karaoke captions.
// usage: node director/engine2d/render_film.js projects/<p> [--from 0 --to 63] [--stills 0.5,3.2] [--fast]
import fs from 'fs';
import path from 'path';
import { spawn, spawnSync } from 'child_process';
import { fileURLToPath, pathToFileURL } from 'url';
import { createRequire } from 'module';
import { DEFS } from './character.js';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const args = process.argv.slice(2);
const proj = path.resolve(args[0]);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const W = 1080, H = 1920, FPS = 30;
const work = path.join(proj, 'work'); fs.mkdirSync(work, { recursive: true });
const voice = ['mp3', 'wav', 'm4a'].map(e => path.join(proj, 'input', 'voiceover.' + e)).find(fs.existsSync);
const scriptTxt = path.join(proj, 'input', 'script.txt');

// ---- 1. word timings (director/audio_align.py), cached
const alignP = path.join(work, 'align.json');
if (!fs.existsSync(alignP) || fs.statSync(alignP).mtimeMs < fs.statSync(voice).mtimeMs) {
  const py = `import sys,json;sys.path.insert(0,${JSON.stringify(path.join(ROOT, 'director'))});import audio_align as a;r=a.analyze(${JSON.stringify(voice)},open(${JSON.stringify(scriptTxt)},encoding='utf-8').read());json.dump(r,open(${JSON.stringify(alignP)},'w'),ensure_ascii=False)`;
  const r = spawnSync('python3', ['-c', py], { stdio: 'inherit' }); if (r.status) process.exit(1);
}
// real French ASR (sherpa-onnx) when its model is installed: exact word timings, no drift
const ASR_MODEL = process.env.ASR_FR_MODEL || path.join(require('os').homedir(), '.cache/asr/fr-zipformer');
if (fs.existsSync(ASR_MODEL) && !JSON.parse(fs.readFileSync(alignP, 'utf8')).method.startsWith('asr')) {
  const asrP = path.join(work, 'asr.json');
  if (!fs.existsSync(asrP)) spawnSync('python3', [path.join(ROOT, 'director/asr/transcribe_fr.py'), ASR_MODEL, voice, asrP], { stdio: 'inherit' });
  spawnSync('python3', [path.join(ROOT, 'director/asr/align_asr.py'), asrP, voice, scriptTxt, alignP], { stdio: 'inherit' });
}
const AL = JSON.parse(fs.readFileSync(alignP, 'utf8'));
console.log('[align]', AL.method);
const WORDS = AL.words; const DUR = AL.duration;
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9']/g, '');

// ---- 2. film
const film = (await import(pathToFileURL(path.join(proj, 'film.mjs')).href)).default;
let cursor = 0;
function findPhrase(ph) {
  const toks = ph.split(/\s+/).map(norm);
  for (let i = cursor; i < WORDS.length; i++) if (toks.every((tk, k) => WORDS[i + k] && norm(WORDS[i + k].word) === tk)) { cursor = i + toks.length; return i; }
  throw new Error('phrase not found in script: ' + ph);
}
const shots = film.shots.map((s, i) => { const wi = i === 0 ? 0 : findPhrase(s.at); return { ...s, wi, start: i === 0 ? 0 : Math.max(0, WORDS[wi].start - (s.lead ?? 0.06)) }; });
shots.forEach((s, i) => { s.end = i + 1 < shots.length ? shots[i + 1].start : DUR; s.dur = s.end - s.start; });
// word time helper for shots: time (local) at which a phrase is spoken inside this shot
function wordT(shot, ph, which = 'start') { const save = cursor; cursor = shot.wi; try { const i = findPhrase(ph); return (which === 'end' ? WORDS[i + ph.split(/\s+/).length - 1].end : WORDS[i].start) - shot.start; } finally { cursor = save; } }
for (const s of shots) s.w = (ph, which) => wordT(s, ph, which);

// ---- 3. captions: 2 words at a time inside each phrase, spoken word in yellow, pop-in
const groups = []; { let cur = [];
  WORDS.forEach((w, i) => { cur.push(i); const brk = /[.,!?;:]/.test(w.punct || ''); if (cur.length === 2 || brk || i === WORDS.length - 1) { groups.push(cur); cur = []; } }); }
groups.forEach((g, k) => { const s = WORDS[g[0]].start, e = WORDS[g[g.length - 1]].end; const nx = groups[k + 1] ? WORDS[groups[k + 1][0]].start : DUR; groups[k].t0 = s; groups[k].t1 = nx - e > 0.5 ? e + 0.3 : nx; });
const up = (w) => w.toUpperCase().replace(/[.,!?;:…]+$/g, '').replace(/&/g, '&amp;');
function caption(t) {
  const g = groups.find(g => t >= g.t0 - 0.02 && t < g.t1); if (!g) return '';
  const since = t - g.t0, pop = since < 0.1 ? 0.78 + 0.22 * Math.sin(Math.min(1, since / 0.1) * Math.PI / 2) * 1.04 : 1;
  const ws = g.map(i => WORDS[i]);
  const plain = ws.map(w => up(w.display || w.word)).join(' ');
  const len = plain.length, size = len > 15 ? Math.round(92 * 15 / len) : 92;
  const cur = ws.findLastIndex(w => w.start <= t + 0.02);
  const col = ws.map((w, k) => `<tspan fill="${k === cur ? '#ffd23f' : '#ffffff'}">${up(w.display || w.word)}</tspan>`).join(' ');
  const base = `font-family="${film.captionFont || 'CAP'}" font-size="${size}" text-anchor="middle" letter-spacing="1.5"`;
  const y = film.captionY || 1400;
  return `<g transform="translate(540,${y}) scale(${pop.toFixed(3)})"><text ${base} x="7" y="9" fill="#000" fill-opacity="0.35" stroke="#000" stroke-opacity="0.35" stroke-width="20" stroke-linejoin="round">${plain}</text>` +
    `<text ${base} stroke="#1d1a26" stroke-width="19" stroke-linejoin="round" fill="#1d1a26">${plain}</text><text ${base}>${col}</text></g>`;
}

// ---- 4. camera + transitions
const ease = { io: (x) => x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2, out: (x) => 1 - Math.pow(1 - x, 3), lin: (x) => x, crash: (x) => 1 - Math.pow(1 - Math.min(1, x * 2.2), 4) };
function camT(cam, u, dur) {
  const c = cam || {}; const a = c.from || [540, 960, 1], b = c.to || a; const e = (ease[c.ease || 'io'])(Math.max(0, Math.min(1, u / Math.max(0.01, c.dur || dur))));
  const cx = a[0] + (b[0] - a[0]) * e, cy = a[1] + (b[1] - a[1]) * e, z = a[2] + (b[2] - a[2]) * e;
  const sh = c.shake ? Math.sin(u * 61) * c.shake * Math.max(0, 1 - u / 0.5) : 0;
  return `translate(${540 + sh},${960 + sh * 0.6}) scale(${z.toFixed(4)}) translate(${-cx},${-cy})`;
}
function frame(t) {
  const i = shots.findIndex(s => t >= s.start && t < s.end); const s = shots[Math.max(0, i)]; const u = t - s.start;
  const world = s.draw(u, s, t);
  let ov = '';
  if (s.trans === 'white' || s.trans === 'flash') { const a = Math.max(0, 1 - u / 0.28); if (a > 0) ov += `<rect width="${W}" height="${H}" fill="${s.trans === 'flash' ? '#f4f7ff' : '#ffffff'}" opacity="${a.toFixed(3)}"/>`; }
  const nx = shots[i + 1]; if (nx && (nx.trans === 'white') && s.end - t < 0.12) ov += `<rect width="${W}" height="${H}" fill="#fff" opacity="${(1 - (s.end - t) / 0.12).toFixed(3)}"/>`;
  if (s.overlay) ov = s.overlay(u, s, t) + ov;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${DEFS}<g transform="${camT(s.cam, u, s.dur)}">${world}</g>${ov}${caption(t)}</svg>`;
}

// ---- 5. render
const font = (f) => fs.readFileSync(path.join(ROOT, 'assets/fonts', f)).toString('base64');
const browser = await chromium.launch();
async function newPage() {
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.setContent(`<html><head><style>@font-face{font-family:CAP;src:url(data:font/ttf;base64,${font('Poppins-900.ttf')})}@font-face{font-family:LG;src:url(data:font/ttf;base64,${font('LuckiestGuy-Regular.ttf')})}body{margin:0;background:#000}</style></head><body><div id="s"></div></body></html>`);
  await page.evaluate(() => document.fonts.ready);
  return page;
}
const stills = opt('--stills', null);
if (stills) {
  const page = await newPage();
  for (const ts of stills.split(',').map(Number)) {
    await page.evaluate((svg) => { document.getElementById('s').innerHTML = svg; }, frame(ts));
    await page.waitForTimeout(30);
    await page.screenshot({ path: path.join(work, `still_${ts.toFixed(2)}.jpg`), type: 'jpeg', quality: 85 });
  }
  console.log('shots:', shots.map((s, k) => `${k + 1}:${s.start.toFixed(2)}`).join(' '));
  await browser.close(); process.exit(0);
}
const t0 = parseFloat(opt('--from', '0')), t1 = Math.min(DUR, parseFloat(opt('--to', String(DUR))));
const nF = Math.round((t1 - t0) * FPS);
const WORKERS = Math.max(1, Math.min(4, require('os').cpus().length));
const segs = [];
const per = Math.ceil(nF / WORKERS);
await Promise.all(Array.from({ length: WORKERS }, async (_, wi) => {
  const a = wi * per, b = Math.min(nF, a + per); if (a >= b) return;
  const out = path.join(work, `seg_${wi}.mp4`); segs[wi] = out;
  const page = await newPage();
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let k = a; k < b; k++) {
    await page.evaluate((svg) => { document.getElementById('s').innerHTML = svg; }, frame(t0 + k / FPS));
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (wi === 0 && k % 60 === 0) console.log(`[render] ${Math.round(100 * (k - a) / (b - a))}%`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await page.close();
}));
await browser.close();
fs.writeFileSync(path.join(work, 'segs.txt'), segs.filter(Boolean).map(s => `file '${s}'`).join('\n'));
// sound bed (low-level effects under the voice)
let bed = null;
if (film.sfx && film.sfx.length) {
  const ev = []; for (const e of film.sfx) { const sh = shots[e.shot - 1]; const at = sh.start + (typeof e.at === 'string' ? sh.w(e.at) : (e.at || 0)); ev.push({ name: e.name, t: at - t0, gain: e.gain }); }
  bed = path.join(work, 'sfx.wav');
  const py = `import sys,json;sys.path.insert(0,${JSON.stringify(path.join(ROOT, 'director'))});import sfx;sfx.render_bed(json.loads(sys.argv[1]),${t1 - t0},${JSON.stringify(bed)})`;
  spawnSync('python3', ['-c', py, JSON.stringify(ev.filter(e => e.t >= 0))], { stdio: 'inherit' });
}
const outDir = path.join(proj, 'output'); fs.mkdirSync(outDir, { recursive: true });
const final = path.join(outDir, 'final_tiktok_video.mp4');
const aIn = ['-ss', String(t0), '-t', String(t1 - t0), '-i', voice];
const mix = bed ? ['-i', bed, '-filter_complex', '[1:a]aresample=48000,volume=1.0[v];[2:a]aresample=48000[b];[v][b]amix=inputs=2:duration=first:normalize=0[a]', '-map', '0:v', '-map', '[a]'] : ['-map', '0:v', '-map', '1:a'];
const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(work, 'segs.txt'), ...aIn, ...mix, '-c:v', 'libx264', '-profile:v', 'high', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', final], { stdio: 'inherit' });
if (r.status) process.exit(1);
console.log('done', final);
