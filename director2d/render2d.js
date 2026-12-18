#!/usr/bin/env node
// Renders a whole timeline to H.264 with N parallel Chromium pages (each renders a contiguous frame range).
// usage: node director2d/render2d.js <timeline.json> <out.mp4> [--workers N] [--from s] [--to s]
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { spawn, spawnSync } = require('child_process');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const [tlp, outp] = args;
const WORKERS = parseInt(opt('--workers', '4'), 10);
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg' };
function serve() { return new Promise(res => { const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }); srv.listen(0, '127.0.0.1', () => res(srv)); }); }

(async () => {
  const tl = JSON.parse(fs.readFileSync(tlp, 'utf8'));
  const fps = tl.fps || 30;
  const f0 = Math.round(parseFloat(opt('--from', '0')) * fps);
  const f1 = Math.min(Math.round(tl.duration * fps), Math.round(parseFloat(opt('--to', String(tl.duration))) * fps));
  const n = f1 - f0;
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'r2d-'));
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/director2d/engine/index.html`;
  const browser = await chromium.launch();
  const per = Math.ceil(n / WORKERS);
  let done = 0; const t0 = Date.now();
  const parts = [];
  async function worker(w) {
    const a = f0 + w * per, b = Math.min(f1, a + per); if (a >= b) return;
    const seg = path.join(tmp, `seg${w}.mp4`); parts.push([w, seg]);
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    page.on('pageerror', e => console.error(`[w${w}] pageerror`, e.message));
    await page.goto(url);
    await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
    await page.evaluate(tl => window.setupTimeline(tl), tl);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', String(fps), seg], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = a; f < b; f++) {
      const d = await page.evaluate(t => { window.renderAt(t); return window.grab(0.94); }, f / fps);
      const buf = Buffer.from(d.split(',')[1], 'base64');
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      done++;
      if (done % 150 === 0) { const el = (Date.now() - t0) / 1000; console.log(`[render2d] ${done}/${n} frames  ${(done / el).toFixed(1)} fps  eta ${((n - done) / (done / el)).toFixed(0)}s`); }
    }
    ff.stdin.end();
    await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg failed'))));
    await page.close();
  }
  await Promise.all(Array.from({ length: WORKERS }, (_, i) => worker(i)));
  await browser.close(); srv.close();
  parts.sort((x, y) => x[0] - y[0]);
  const list = path.join(tmp, 'list.txt');
  fs.writeFileSync(list, parts.map(p => `file '${p[1]}'`).join('\n'));
  const r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', outp], { stdio: 'inherit' });
  if (r.status !== 0) process.exit(1);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`[render2d] ${n} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s -> ${outp}`);
})().catch(e => { console.error(e); process.exit(1); });
