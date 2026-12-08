#!/usr/bin/env node
// Renders a Recap-2D timeline (timeline.json) to video with headless Chromium (Canvas 2D), in parallel chunks.
// usage: node director/recap2d/render.js <timeline.json> <out.mp4> [--workers N] [--stills dir]
const fs = require('fs'), path = require('path');
const { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const serve = require('./serve.js');

const args = process.argv.slice(2);
const [tlPath, outPath] = args;
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const WORKERS = parseInt(opt('--workers', String(Math.max(1, Math.min(4, require('os').cpus().length)))), 10);
const STILLS = opt('--stills', null);
const FRAMES = opt('--frames', null); // e.g. 0.08,0.5,0.95 -> several stills per shot (motion check)
const FPS = 30;

(async () => {
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const nFrames = Math.round(tl.duration * FPS);
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/director/recap2d/index.html`;
  const browser = await chromium.launch();
  const open = async () => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    page.on('pageerror', e => console.error('pageerror', e.message));
    await page.goto(url); await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
    await page.evaluate((d) => window.setup(d), tl);
    return page;
  };
  if (STILLS) {
    fs.mkdirSync(STILLS, { recursive: true });
    const page = await open();
    for (const s of tl.shots) {
      const fr = FRAMES ? FRAMES.split(',').map(Number) : [null];
      for (let j = 0; j < fr.length; j++) {
        const T = s.t0 + (fr[j] == null ? Math.min(s.dur * 0.75, s.dur - 0.05) : Math.min(s.dur * fr[j], s.dur - 0.04));
        const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.85); }, T);
        fs.writeFileSync(path.join(STILLS, `shot_${String(s.id).padStart(2, '0')}${FRAMES ? '_' + j : ''}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
      }
    }
    await browser.close(); srv.close(); return;
  }
  const tmp = outPath + '.parts'; fs.mkdirSync(tmp, { recursive: true });
  const per = Math.ceil(nFrames / WORKERS); const t0 = Date.now(); let done = 0;
  await Promise.all(Array.from({ length: WORKERS }, async (_, wi) => {
    const a = wi * per, b = Math.min(nFrames, a + per); if (a >= b) return;
    const page = await open();
    const out = path.join(tmp, `part_${wi}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = a; i < b; i++) {
      const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.93); }, i / FPS);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (++done % 300 === 0) console.log(`[render2d] ${done}/${nFrames} frames  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end(); await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg failed'))));
    await page.close();
  }));
  await browser.close(); srv.close();
  const list = path.join(tmp, 'list.txt');
  fs.writeFileSync(list, fs.readdirSync(tmp).filter(f => f.endsWith('.mp4')).sort((x, y) => parseInt(x.split('_')[1]) - parseInt(y.split('_')[1])).map(f => `file '${path.join(tmp, f)}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', outPath]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`[render2d] done ${nFrames} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s -> ${outPath}`);
})().catch(e => { console.error(e); process.exit(1); });
