#!/usr/bin/env node
// Renders a « nuit » timeline.json to an H.264 video (no audio) with parallel headless Chromium pages.
// usage: node director/nuit/render.js <timeline.json> <out.mp4> [--workers N] [--stills t1,t2,...]
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const [tlPath, outPath] = args;
const WORKERS = parseInt(opt('--workers', String(Math.max(1, Math.min(4, os.cpus().length)))), 10);
const STILLS = opt('--stills', null);
const FPS = 30;
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2' };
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
  page.on('pageerror', e => console.error('[nuit] pageerror', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('[nuit]', m.text()); });
  await page.goto(url);
  await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
  await page.evaluate((x) => window.setup(x), tl);
  return page;
}
async function main() {
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/director/nuit/index.html`;
  const browser = await chromium.launch();
  if (STILLS) {
    const page = await openPage(browser, url, tl);
    fs.mkdirSync(outPath, { recursive: true });
    for (const ts of STILLS.split(',')) {
      const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.9); }, parseFloat(ts));
      fs.writeFileSync(path.join(outPath, `still_${ts}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
    }
    await browser.close(); srv.close(); return;
  }
  const total = Math.round(tl.duration * FPS);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'nuit-'));
  const chunk = Math.ceil(total / WORKERS); const t0 = Date.now(); let done = 0;
  async function worker(wi) {
    const a = wi * chunk, b = Math.min(total, a + chunk); if (a >= b) return;
    const page = await openPage(browser, url, tl);
    const out = path.join(tmp, `part${wi}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = a; i < b; i++) {
      const d = await page.evaluate((t) => { window.renderAt(t); return window.grab(0.94); }, i / FPS);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (++done % 150 === 0) console.log(`[nuit] ${done}/${total} frames  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end(); await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg ' + c))));
    await page.close();
  }
  await Promise.all(Array.from({ length: WORKERS }, (_, i) => worker(i)));
  const list = path.join(tmp, 'list.txt');
  fs.writeFileSync(list, Array.from({ length: WORKERS }, (_, i) => path.join(tmp, `part${i}.mp4`)).filter(fs.existsSync).map(p => `file '${p}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', outPath]);
  fs.rmSync(tmp, { recursive: true, force: true });
  await browser.close(); srv.close();
  console.log(`[nuit] done ${total} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s -> ${outPath}`);
}
main().catch(e => { console.error(e); process.exit(1); });
