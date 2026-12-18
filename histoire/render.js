#!/usr/bin/env node
// Renders a timeline (histoire/engine) frame by frame in headless Chromium, in parallel chunks.
// usage: node histoire/render.js <timeline.json> <outDir> [--workers N] [--stills] [--frames a,b,c]
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { spawn } = require('child_process');
const { chromium } = require('playwright');
const serve = require('./serve');

const args = process.argv.slice(2);
const tlPath = args[0], outDir = args[1];
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const WORKERS = parseInt(opt('--workers', String(Math.max(1, require('os').cpus().length))), 10);
const STILLS = args.includes('--stills');
const FRAMES = opt('--frames', null);
const FPS = 30, CHUNK = 90;

async function main() {
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  fs.mkdirSync(outDir, { recursive: true });
  const eh = crypto.createHash('sha1');
  const engDir = path.join(__dirname, 'engine');
  for (const f of fs.readdirSync(engDir).sort()) eh.update(fs.readFileSync(path.join(engDir, f)));
  const ENGINE = eh.digest('hex').slice(0, 12);
  const total = Math.round(tl.duration * FPS);
  let jobs = [];
  if (STILLS || FRAMES) {
    const fr = FRAMES ? FRAMES.split(',').map(Number) : tl.shots.map(s => Math.min(total - 1, Math.round((s.t0 + (s.t1 - s.t0) * 0.6) * FPS)));
    jobs = fr.map((f, i) => ({ still: true, f, name: `still_${String(i).padStart(3, '0')}_${f}.jpg` }));
  } else {
    for (let a = 0; a < total; a += CHUNK) {
      const b = Math.min(total, a + CHUNK), t0 = a / FPS, t1 = b / FPS;
      const key = JSON.stringify({
        ENGINE, cast: tl.cast, extras: tl.extras, cap: tl.capStyle,
        shots: tl.shots.filter(s => s.t1 > t0 - 0.01 && s.t0 < t1 + 0.01),
        caps: (tl.captions || []).filter(c => c.t1 > t0 && c.t0 < t1),
        amp: tl.amp.slice(Math.floor(t0 * tl.amp_fps), Math.ceil(t1 * tl.amp_fps) + 1),
      });
      const h = crypto.createHash('sha1').update(key).digest('hex').slice(0, 16);
      const name = `chunk_${String(a / CHUNK).padStart(4, '0')}`;
      const done = fs.existsSync(path.join(outDir, name + '.mp4')) && fs.existsSync(path.join(outDir, name + '.key')) && fs.readFileSync(path.join(outDir, name + '.key'), 'utf8') === h;
      jobs.push({ a, b, name, h, done });
    }
    // remove stale chunks beyond the end
    for (const f of fs.readdirSync(outDir)) if (/^chunk_\d+\.(mp4|key)$/.test(f) && parseInt(f.slice(6, 10), 10) * CHUNK >= total) fs.unlinkSync(path.join(outDir, f));
  }
  const todo = jobs.filter(j => !j.done);
  console.log(`[render] ${todo.length}/${jobs.length} jobs, ${total} frames, ${WORKERS} workers`);
  if (todo.length) {
    const srv = await serve();
    const url = `http://127.0.0.1:${srv.address().port}/histoire/engine/index.html`;
    const browser = await chromium.launch();
    const queue = todo.slice(); let n = 0; const t0 = Date.now();
    async function worker(wi) {
      const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
      page.on('pageerror', e => console.error(`[w${wi}] pageerror`, e.message));
      page.on('console', m => { if (m.type() === 'error') console.error(`[w${wi}]`, m.text()); });
      await page.goto(url);
      await page.waitForFunction(() => window.engineReady === true);
      await page.evaluate(async () => { await document.fonts.ready; for (const f of ['700 40px Oswald', '800 40px Montserrat']) await document.fonts.load(f); });
      await page.evaluate((t) => window.setup(t), tl);
      while (queue.length) {
        const j = queue.shift();
        if (j.still) {
          const d = await page.evaluate((f) => { window.renderFrame(f); return window.grab(0.88); }, j.f);
          fs.writeFileSync(path.join(outDir, j.name), Buffer.from(d.split(',')[1], 'base64'));
        } else {
          const out = path.join(outDir, j.name + '.mp4');
          const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
          for (let f = j.a; f < j.b; f++) {
            const d = await page.evaluate((i) => { window.renderFrame(i); return window.grab(0.94); }, f);
            const buf = Buffer.from(d.split(',')[1], 'base64');
            if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
          }
          ff.stdin.end();
          await new Promise((r, x) => ff.on('close', c => c === 0 ? r() : x(new Error('ffmpeg failed ' + j.name))));
          fs.writeFileSync(path.join(outDir, j.name + '.key'), j.h);
        }
        n++;
        if (!j.still || n % 10 === 0 || n === todo.length) console.log(`[render] ${n}/${todo.length} ${j.name} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
      }
      await page.close();
    }
    await Promise.all(Array.from({ length: Math.min(WORKERS, todo.length) }, (_, i) => worker(i)));
    await browser.close(); srv.close();
  }
  if (!STILLS && !FRAMES) fs.writeFileSync(path.join(outDir, 'concat.txt'), jobs.map(j => `file '${j.name}.mp4'`).join('\n') + '\n');
}
main().catch(e => { console.error(e); process.exit(1); });
