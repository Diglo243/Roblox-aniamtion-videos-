// Profile pictures (1080x1080, safe for TikTok's round crop) and a profile background, from the 2D cast.
'use strict';
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const S = require('./scene2d');
const ROOT = path.resolve(__dirname, '../..'), OUT = path.join(ROOT, 'assets/profile');
const cf = JSON.parse(fs.readFileSync(path.join(ROOT, 'assets/cast2d/cast2d.json'), 'utf8')), c = cf.characters, m = cf.mascot;
const font = n => fs.readFileSync(path.join(ROOT, `assets/fonts/Poppins-${n}.ttf`)).toString('base64');
const FONTS = `@font-face{font-family:P;font-weight:800;src:url(data:font/ttf;base64,${font(800)})}`;
const sq = (bg, inner) => ({ W: 1080, H: 1080, svg: `<rect width="1080" height="1080" fill="${bg}"/><circle cx="540" cy="540" r="470" fill="${S.lerp ? '#ffffff' : ''}" opacity=".16"/>${inner}` });
const ray = (col) => { let s = ''; for (let i = 0; i < 16; i++) { const a0 = i * Math.PI / 8, a1 = a0 + Math.PI / 16; s += `<path d="M540 540 L${540 + 1200 * Math.cos(a0)} ${540 + 1200 * Math.sin(a0)} L${540 + 1200 * Math.cos(a1)} ${540 + 1200 * Math.sin(a1)} Z" fill="${col}" opacity=".10"/>`; } return s; };
const items = {
  'avatar_neuro.png': { W: 1080, H: 1080, svg: `<rect width="1080" height="1080" fill="#7B3FE4"/>${ray('#fff')}<circle cx="540" cy="540" r="400" fill="#9B6BF0"/>` + S.brain(0, { x: 540, y: 560, s: 1.75, emo: 'happy', color: m.color, bob: false }) + S.G(820, 260, 1.4, 0, S.sparkle()) + S.G(250, 300, 1, 0, S.sparkle()) },
  'avatar_famille.png': { W: 1080, H: 1080, svg: `<rect width="1080" height="1080" fill="#FFD23F"/>${ray('#fff')}` +
    S.head(c.karim, 0, { x: 300, y: 470, s: 1.05, emo: 'happy', blink: false }) + S.head(c.nadia, 0, { x: 780, y: 470, s: 1.05, emo: 'happy', blink: false }) +
    S.head(c.lea, 0, { x: 420, y: 760, s: 1.05, emo: 'happy', blink: false }) + S.head(c.yanis, 0, { x: 700, y: 770, s: 1.0, emo: 'happy', blink: false }) +
    S.brain(0, { x: 540, y: 235, s: 0.55, emo: 'happy', color: m.color, bob: false }) },
  'avatar_lea_neuro.png': { W: 1080, H: 1080, svg: `<rect width="1080" height="1080" fill="#3FB8AF"/>${ray('#fff')}` +
    S.head(c.lea, 0, { x: 480, y: 600, s: 2.0, emo: 'happy', blink: false }) + S.brain(0, { x: 800, y: 330, s: 0.75, emo: 'happy', color: m.color, bob: false }) },
  'fond_profil.png': { W: 1920, H: 1080, svg: `<rect width="1920" height="1080" fill="#2A2350"/>` +
    ['karim', 'nadia', 'lea', 'yanis', 'noe', 'iris'].map((id, i) => S.char(c[id], 0, { x: 230 + i * 292, y: 1000, s: 1.15, emo: 'happy', pose: i % 2 ? 'wave' : 'idle', breathe: false, blink: false })).join('') +
    S.brain(0, { x: 960, y: 170, s: 0.5, emo: 'happy', color: m.color, bob: false }) +
    [[180, 150], [1700, 180], [600, 90], [1380, 110]].map(([x, y]) => S.G(x, y, 1, 0, S.sparkle())).join('') },
};
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage();
  for (const [f, { W, H, svg }] of Object.entries(items)) {
    await p.setViewportSize({ width: W, height: H });
    await p.setContent(`<html><head><style>${FONTS} html,body{margin:0}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">${svg}</svg></body></html>`);
    await p.screenshot({ path: path.join(OUT, f) }); console.log('wrote', f);
  }
  await b.close();
})();
