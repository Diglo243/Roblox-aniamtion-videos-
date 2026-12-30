// node render.js <projet> <sortie> [--stills image1,image2,...] [--lang en|fr] [--jobs N] [--engine bite|claw] — rendu image par image, segments en parallèle
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path'); const { spawn } = require('child_process');
const [proj, out] = process.argv.slice(2), opt = n => { const i = process.argv.indexOf('--' + n); return i > 0 ? process.argv[i + 1] : null; };
const JOBS = +(opt('jobs') || 4), MIME = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2' }, OV = opt('lang') ? { lang: opt('lang') } : {};
(async () => {
  const srv = http.createServer((q, r) => { const u = q.url === '/episode.js' ? path.join(proj, 'episode.js') : path.join(__dirname, '..', path.normalize(q.url)); fs.readFile(u, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': MIME[path.extname(u)] || 'text/plain' }); r.end(d); }); }).listen(0, '127.0.0.1'); await new Promise(r => srv.on('listening', r));
  const br = await chromium.launch(), open = async () => { const p = await br.newPage(); p.on('pageerror', e => { console.error('PAGE', e.message); process.exitCode = 1; }); await p.goto(`http://127.0.0.1:${srv.address().port}/${opt('engine') || 'bite'}/index.html`); p.N = await p.evaluate(o => init(o), OV); return p; };
  fs.mkdirSync(out, { recursive: true }); const st = opt('stills');
  if (st) { const ts = st.split(',').map(Number); await Promise.all([...Array(JOBS).keys()].map(async j => { const p = await open(); for (let i = j; i < ts.length; i += JOBS) fs.writeFileSync(path.join(out, `s${String(i).padStart(3, '0')}.jpg`), Buffer.from(await p.evaluate(t => grab(t, .88), ts[i]), 'base64')); })); }
  else {
    const p0 = await open(), N = p0.N; fs.writeFileSync(path.join(out, 'events.json'), JSON.stringify(await p0.evaluate(() => events()))); await p0.close(); const t0 = Date.now();
    await Promise.all([...Array(JOBS).keys()].map(async j => {
      const a = Math.floor(N * j / JOBS), b = Math.floor(N * (j + 1) / JOBS), p = await open(), ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '30', '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', path.join(out, `seg${j}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let i = a; i < b; i++) if (!ff.stdin.write(Buffer.from(await p.evaluate(t => grab(t), i), 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      ff.stdin.end(); await new Promise((r, x) => ff.on('close', k => k ? x(Error('ffmpeg ' + k)) : r()));
    })); fs.writeFileSync(path.join(out, 'segs.txt'), [...Array(JOBS).keys()].map(j => `file 'seg${j}.mp4'`).join('\n')); console.log(N, 'images', (Date.now() - t0) / 1000 | 0, 's');
  }
  await br.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
