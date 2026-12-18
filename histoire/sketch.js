// Dev tool: run a drawing snippet in the engine page and save a PNG.  node histoire/sketch.js snippet.js out.png
const fs = require('fs'); const { chromium } = require('playwright'); const serve = require('./serve');
(async () => {
  const srv = await serve(); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('pageerror', e.message)); p.on('console', m => console.log('[page]', m.text()));
  await p.goto(`http://127.0.0.1:${srv.address().port}/histoire/engine/index.html`);
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(async () => { for (const f of ['700 40px Oswald', '800 40px Montserrat']) await document.fonts.load(f); });
  await p.evaluate(fs.readFileSync(process.argv[2], 'utf8'));
  await p.locator('#c').screenshot({ path: process.argv[3] });
  await b.close(); srv.close();
})();
