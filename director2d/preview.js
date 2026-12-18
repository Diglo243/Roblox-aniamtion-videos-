#!/usr/bin/env node
// Render still previews: node director2d/preview.js <timeline.json|shots.json> <outdir> [t ...]
// If the json has "shots" with start/end it is a timeline; each shot is previewed at its mid time
// (or at the given global times).
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
function serve() { return new Promise(res => { const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg' }[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }); srv.listen(0, '127.0.0.1', () => res(srv)); }); }
(async () => {
  const [tlp, out, ...ts] = process.argv.slice(2);
  const tl = JSON.parse(fs.readFileSync(tlp, 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  const srv = await serve();
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', e => console.error('pageerror', e.message)); pg.on('console', m => { if (m.type() === 'error') console.error(m.text()); });
  await pg.goto(`http://127.0.0.1:${srv.address().port}/director2d/engine/index.html`);
  await pg.waitForFunction(() => window.engineReady === true);
  await pg.evaluate(tl => window.setupTimeline(tl), tl);
  const times = ts.length ? ts.map(Number) : tl.shots.map(s => (s.start + s.end) / 2 + (s.previewOffset || 0));
  for (let i = 0; i < times.length; i++) {
    const d = await pg.evaluate(t => { window.renderAt(t); return window.grab(.85); }, times[i]);
    fs.writeFileSync(path.join(out, `p${String(i).padStart(3, '0')}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
  }
  await br.close(); srv.close();
})();
