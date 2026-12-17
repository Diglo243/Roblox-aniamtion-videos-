#!/usr/bin/env node
// Renders a fable2d project frame by frame in headless Chromium (Canvas 2D) -> silent H.264 video.
// usage: node fable2d/render.js projects2d/<name> [--workers 4] [--stills 1.2,5,9.5] [--from 0 --to 10]
const http = require('http'), fs = require('fs'), path = require('path');
const { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const proj = args[0].replace(/\/$/, '');
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const WORKERS = parseInt(opt('--workers', String(Math.min(4, require('os').cpus().length))), 10);
const STILLS = opt('--stills', null);
const FPS = 30;
const work = path.join(ROOT, proj, 'work');
fs.mkdirSync(work, { recursive: true });

const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json' };
const serve = () => new Promise(res => {
  const srv = http.createServer((req, resp) => {
    const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
    if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { resp.writeHead(404); return resp.end(); }
    resp.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream', 'Cache-Control': 'no-store' });
    fs.createReadStream(p).pipe(resp);
  });
  srv.listen(0, '127.0.0.1', () => res(srv));
});

async function openPage(browser, url, tag) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error(`[${tag}] pageerror`, e.message));
  page.on('console', m => { if (m.type() === 'error') console.error(`[${tag}]`, m.text()); });
  await page.goto(url);
  await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
  return page;
}

(async () => {
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/fable2d/engine/index.html?p=${encodeURIComponent(proj)}`;
  const browser = await chromium.launch();
  const p0 = await openPage(browser, url, 'meta');
  const meta = await p0.evaluate(() => window.meta);
  fs.writeFileSync(path.join(work, 'meta.json'), JSON.stringify(meta, null, 1));
  if (STILLS) {
    const dir = path.join(work, 'stills'); fs.mkdirSync(dir, { recursive: true });
    for (const s of STILLS.split(',')) {
      const t = parseFloat(s);
      const d = await p0.evaluate(t => { window.renderAt(t); return window.grab(0.85); }, t);
      fs.writeFileSync(path.join(dir, `t${t.toFixed(2)}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
    }
    console.log('[render] stills ->', dir);
    await browser.close(); srv.close(); return;
  }
  await p0.close();
  const from = parseFloat(opt('--from', '0')), to = parseFloat(opt('--to', String(meta.duration)));
  const f0 = Math.round(from * FPS), f1 = Math.round(to * FPS), N = f1 - f0;
  const per = Math.ceil(N / WORKERS), t0 = Date.now();
  let done = 0;
  const parts = [];
  await Promise.all(Array.from({ length: WORKERS }, async (_, w) => {
    const a = f0 + w * per, b = Math.min(f1, a + per); if (a >= b) return;
    const out = path.join(work, `part${w}.mp4`); parts[w] = out;
    const page = await openPage(browser, url, 'w' + w);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = a; f < b; f++) {
      const d = await page.evaluate(t => { window.renderAt(t); return window.grab(0.94); }, f / FPS);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (++done % 150 === 0) console.log(`[render] ${done}/${N} frames  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end(); await new Promise((r, j) => ff.on('close', c => (c === 0 ? r() : j(new Error('ffmpeg failed')))));
    await page.close();
  }));
  const list = path.join(work, 'parts.txt');
  fs.writeFileSync(list, parts.filter(Boolean).map(p => `file '${p}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', path.join(work, 'video.mp4')]);
  console.log(`[render] ${N} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s -> ${path.join(work, 'video.mp4')}`);
  await browser.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
