#!/usr/bin/env node
// Renders a 2D timeline to H.264 with headless Chromium (canvas 2D), frames split across workers.
// usage: node director2d/render.js <timeline.json> <out.mp4> [--workers N] [--stills t1,t2,...  (writes <out>_<t>.jpg)]
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const tlPath = args[0], out = args[1];
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const WORKERS = parseInt(opt('--workers', String(Math.max(1, Math.min(4, os.cpus().length)))), 10);
const STILLS = opt('--stills', null);
const FPS = 30;
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json' };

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

async function main() {
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/director2d/engine/index.html`;
  const browser = await chromium.launch();
  async function newPage(wi) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    page.on('pageerror', e => console.error(`[w${wi}] pageerror`, e.message));
    page.on('console', m => { if (m.type() === 'error') console.error(`[w${wi}]`, m.text()); });
    await page.goto(url);
    await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
    await page.evaluate((t) => window.loadTimeline(t), tl);
    return page;
  }
  if (STILLS) {
    const page = await newPage(0);
    for (const ts of STILLS.split(',')) {
      const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.9); }, parseFloat(ts));
      fs.writeFileSync(`${out}_${ts}.jpg`, Buffer.from(d.split(',')[1], 'base64'));
    }
    await browser.close(); srv.close(); return;
  }
  const N = Math.round(tl.duration * FPS);
  const per = Math.ceil(N / WORKERS);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'r2d-'));
  const t0 = Date.now(); let done = 0;
  await Promise.all([...Array(WORKERS).keys()].map(async (wi) => {
    const a = wi * per, b = Math.min(N, a + per);
    if (a >= b) return;
    const page = await newPage(wi);
    const seg = path.join(tmp, `seg${wi}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), seg], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = a; i < b; i++) {
      const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.92); }, i / FPS);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (++done % 300 === 0) console.log(`[render2d] ${done}/${N} frames, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
    }
    ff.stdin.end();
    await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg failed'))));
  }));
  const list = path.join(tmp, 'list.txt');
  fs.writeFileSync(list, [...Array(WORKERS).keys()].map(i => path.join(tmp, `seg${i}.mp4`)).filter(fs.existsSync).map(f => `file '${f}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', out]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`[render2d] ${N} frames in ${((Date.now() - t0) / 1000).toFixed(0)} s -> ${out}`);
  await browser.close(); srv.close();
}
main().catch(e => { console.error(e); process.exit(1); });
