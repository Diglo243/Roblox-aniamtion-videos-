// node render.js <projet> <sortie> [--stills t1,t2,...] [--jobs N] — rendu image par image, segments en parallèle
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path'); const { spawn } = require('child_process');
const [proj, out] = process.argv.slice(2), opt = n => { const i = process.argv.indexOf('--' + n); return i > 0 ? process.argv[i + 1] : null; };
const FPS = 30, JOBS = +(opt('jobs') || 4), MIME = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2' };
// base.txt : nom d'un autre projet dont on reprend les scènes avec une nouvelle voix (même script)
const bt = path.join(proj, 'base.txt'), BASE = fs.existsSync(bt) ? path.join(proj, '..', fs.readFileSync(bt, 'utf8').trim()) : null;
const base = BASE ? JSON.parse(fs.readFileSync(path.join(BASE, 'words.json'))) : null, dur = BASE ? +require('child_process').execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path.join(proj, 'input/voiceover.mp3')]) + .35 : 0;
(async () => {
  const srv = http.createServer((q, r) => { const u = q.url === '/scenes.js' ? path.join(BASE || proj, 'scenes.js') : path.join(__dirname, path.normalize(q.url)); fs.readFile(u, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': MIME[path.extname(u)] || 'text/plain' }); r.end(d); }); }).listen(0, '127.0.0.1'); await new Promise(r => srv.on('listening', r));
  const words = JSON.parse(fs.readFileSync(path.join(proj, 'words.json'))), script = fs.readFileSync(path.join(proj, 'input/script.txt'), 'utf8'), br = await chromium.launch();
  const open = async () => { const p = await br.newPage(); p.on('pageerror', e => { console.error('PAGE', e.message); process.exitCode = 1; }); p.on('console', m => m.type() === 'error' && !/favicon|404/.test(m.text()) && console.error('PAGE', m.text())); await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`); await p.evaluate(([w, s, b, d]) => init(w, {}, s, b, d), [words, script, base, dur]); return p; };
  fs.mkdirSync(out, { recursive: true }); const st = opt('stills');
  if (st) { const ts = st.split(',').map(Number); await Promise.all([...Array(JOBS).keys()].map(async j => { const p = await open(); for (let i = j; i < ts.length; i += JOBS) fs.writeFileSync(path.join(out, `s${String(i).padStart(3, '0')}.jpg`), Buffer.from(await p.evaluate(t => grab(t, .88), ts[i]), 'base64')); })); }
  else {
    const p0 = await open(), N = Math.round(await p0.evaluate(() => RD) * FPS); fs.writeFileSync(path.join(out, 'events.json'), JSON.stringify(await p0.evaluate(() => scan()))); await p0.close(); const t0 = Date.now();
    await Promise.all([...Array(JOBS).keys()].map(async j => {
      const a = Math.floor(N * j / JOBS), b = Math.floor(N * (j + 1) / JOBS), p = await open();
      const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '' + FPS, '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', path.join(out, `seg${j}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let i = Math.max(0, a - 15); i < a; i++) await p.evaluate(t => frame(t), i / FPS); // enregistre les tampons en cours
      for (let i = a; i < b; i++) if (!ff.stdin.write(Buffer.from(await p.evaluate(t => grab(t), i / FPS), 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      ff.stdin.end(); await new Promise(r => ff.on('close', r));
    })); fs.writeFileSync(path.join(out, 'segs.txt'), [...Array(JOBS).keys()].map(j => `file 'seg${j}.mp4'`).join('\n')); console.log(N, 'images', (Date.now() - t0) / 1000 | 0, 's');
  }
  await br.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
