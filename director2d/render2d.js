#!/usr/bin/env node
// Renders a 2D timeline (JSON) to H.264 at 30 fps with headless Chromium, frame by frame (deterministic).
// usage: node director2d/render2d.js <timeline.json> <out.mp4> [--workers N] [--stills t1,t2,... --stillDir dir]
const http = require('http');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { spawn, spawnSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const tlPath = args[0], outPath = args[1];
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const WORKERS = parseInt(opt('--workers', String(Math.max(1, Math.min(6, os.cpus().length)))), 10);
const STILLS = opt('--stills', null);
const FPS = 30;
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.json': 'application/json' };

function serve() {
  return new Promise((res) => {
    const srv = http.createServer((req, resp) => {
      const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
      if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { resp.writeHead(404); return resp.end(); }
      resp.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' });
      fs.createReadStream(p).pipe(resp);
    });
    srv.listen(0, '127.0.0.1', () => res(srv));
  });
}

async function openPage(browser, url, tl) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.error('pageerror', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error(m.text()); });
  await page.goto(url);
  await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
  await page.evaluate((t) => window.loadTimeline(t), tl);
  return page;
}

async function main() {
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/director2d/engine/index.html`;
  const browser = await chromium.launch();
  if (STILLS) {
    const dir = opt('--stillDir', path.dirname(outPath)); fs.mkdirSync(dir, { recursive: true });
    const page = await openPage(browser, url, tl);
    for (const ts of STILLS.split(',')) {
      const t = parseFloat(ts);
      const d = await page.evaluate((tt) => { window.renderAt(tt); return window.grab(0.9); }, t);
      fs.writeFileSync(path.join(dir, `still_${t.toFixed(2)}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
    }
    await browser.close(); srv.close(); return;
  }
  const total = Math.round(tl.duration * FPS);
  const n = Math.min(WORKERS, total);
  const chunk = Math.ceil(total / n);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'r2d-'));
  const t0 = Date.now(); let done = 0;
  async function worker(w) {
    const f0 = w * chunk, f1 = Math.min(total, f0 + chunk); if (f0 >= f1) return null;
    const page = await openPage(browser, url, tl);
    const out = path.join(tmp, `part${String(w).padStart(2, '0')}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = f0; f < f1; f++) {
      const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.94); }, f / FPS);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      done++;
      if (done % 150 === 0) console.log(`[render2d] ${done}/${total} frames, ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end();
    await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg failed'))));
    await page.close();
    return out;
  }
  const parts = (await Promise.all(Array.from({ length: n }, (_, i) => worker(i)))).filter(Boolean);
  fs.writeFileSync(path.join(tmp, 'list.txt'), parts.map(p => `file '${p}'`).join('\n'));
  spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), '-c', 'copy', outPath], { stdio: 'inherit' });
  console.log(`[render2d] done ${total} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s -> ${outPath}`);
  await browser.close(); srv.close();
}
main().catch(e => { console.error(e); process.exit(1); });
