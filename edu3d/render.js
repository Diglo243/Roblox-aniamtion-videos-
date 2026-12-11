#!/usr/bin/env node
// Renders every procedural 3D shot of an edu3d shot list into H.264 segments with headless Chromium
// (WebGL / SwiftShader, deterministic frame-by-frame at exactly 30 fps), in parallel, with a cache.
// usage: node edu3d/render.js <shots.json> <outDir> [--workers N] [--only id,id] [--stills] [--scale 0.5]
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const sbPath = args[0], outDir = args[1];
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const WORKERS = parseInt(opt('--workers', String(Math.max(1, Math.min(4, require('os').cpus().length)))), 10);
const ONLY = opt('--only', null);
const STILLS = args.includes('--stills');
const SCALE = parseFloat(opt('--scale', '1'));
const FPS = 30;
const W = Math.round(1080 * SCALE / 2) * 2, H = Math.round(1920 * SCALE / 2) * 2;

const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json', '.bin': 'application/octet-stream', '.png': 'image/png', '.jpg': 'image/jpeg' };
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
  const sb = JSON.parse(fs.readFileSync(sbPath, 'utf8'));
  fs.mkdirSync(outDir, { recursive: true });
  const eh = crypto.createHash('sha1');
  for (const f of fs.readdirSync(path.join(__dirname, 'engine')).sort()) eh.update(fs.readFileSync(path.join(__dirname, 'engine', f)));
  const ENGINE = eh.digest('hex').slice(0, 12);
  const key = (s) => JSON.stringify({ engine: ENGINE, scale: SCALE, shot: s });
  let shots = sb.shots.filter(s => (s.source || 'engine') === 'engine');
  if (ONLY) { const set = new Set(ONLY.split(',')); shots = shots.filter(x => set.has(String(x.id))); }
  const todo = shots.filter(s => {
    if (STILLS) return true;
    const f = path.join(outDir, `${s.id}.mp4`), h = path.join(outDir, `${s.id}.json`);
    return !(fs.existsSync(f) && fs.existsSync(h) && fs.existsSync(path.join(outDir, `${s.id}.track.json`)) && fs.readFileSync(h, 'utf8') === key(s));
  });
  console.log(`[render] ${todo.length}/${shots.length} 3D shots to render at ${W}x${H} with ${WORKERS} workers`);
  if (!todo.length) return;
  const srv = await serve();
  const url = `http://127.0.0.1:${srv.address().port}/edu3d/engine/index.html?w=${W}&h=${H}`;
  // one browser per worker: each gets its own GPU process, so SwiftShader rendering really runs in parallel
  const launch = () => chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-sandbox'] });
  const browsers = [];
  const queue = todo.slice().sort((a, b) => b.frames - a.frames);
  let done = 0; const t0 = Date.now(); let failed = null;
  async function worker(wi) {
    const browser = await launch(); browsers.push(browser);
    const page = await browser.newPage({ viewport: { width: W, height: H } });
    page.on('pageerror', e => console.error(`[w${wi}] pageerror`, e.message));
    page.on('console', m => { if (m.type() === 'error') console.error(`[w${wi}]`, m.text()); });
    await page.goto(url);
    await page.waitForFunction(() => window.engineReady === true, null, { timeout: 60000 });
    while (queue.length && !failed) {
      const shot = queue.shift();
      try {
        await page.evaluate((s) => window.setupShot(s), shot);
        if (STILLS) {
          const times = shot.stillTimes || [0.1, shot.duration * 0.5, Math.max(0, shot.duration - 0.12)];
          for (const [k, tt] of times.entries()) {
            await page.evaluate((t) => window.renderAt(t), tt);
            const d = await page.evaluate(() => window.grab(0.85));
            fs.writeFileSync(path.join(outDir, `${shot.id}_${k}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
          }
        } else {
          const out = path.join(outDir, `${shot.id}.mp4`);
          const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
            '-vf', `scale=1080:1920:flags=lanczos`, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
          const track = [];
          for (let i = 0; i < shot.frames; i++) {
            const [d, tr] = await page.evaluate((t) => { const tr = window.renderAt(t); return [window.grab(0.93), tr]; }, i / FPS);
            track.push(tr);
            const buf = Buffer.from(d.split(',')[1], 'base64');
            if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
          }
          ff.stdin.end();
          await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg failed ' + shot.id))));
          fs.writeFileSync(path.join(outDir, `${shot.id}.track.json`), JSON.stringify(track));
          fs.writeFileSync(path.join(outDir, `${shot.id}.json`), key(shot));
        }
      } catch (e) { failed = e; console.error(`[render] shot ${shot.id} failed:`, e.message); break; }
      done++;
      console.log(`[render] ${done}/${todo.length} shot ${shot.id} ${shot.subjects?.[0]?.species || ''}/${shot.camera?.move} ${shot.frames}f  elapsed ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    await page.close();
  }
  await Promise.all(Array.from({ length: Math.min(WORKERS, todo.length) }, (_, i) => worker(i)));
  for (const b of browsers) await b.close();
  srv.close();
  if (failed) process.exit(1);
}
main().catch(e => { console.error(e); process.exit(1); });
