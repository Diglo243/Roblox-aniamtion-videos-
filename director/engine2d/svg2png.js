// svg2png: render SVG strings to PNG with the pre-installed Chromium (Playwright).
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
let browser;
export async function svgToPng(svg, w, h, out, scale = 1) {
  browser = browser || await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: scale });
  await page.setContent(`<html><body style="margin:0">${svg}</body></html>`);
  await page.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } });
  await page.close();
}
export async function close() { if (browser) await browser.close(); browser = null; }
