// 2D video renderer: projects/<p>/direction2d.js + work/align.json + input/voiceover.* -> final_tiktok_video.mp4
// usage: node director/flat2d/render_video.js projects/<p> [--preview] [--workers N]
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const S = require('./scene2d');

const ROOT = path.resolve(__dirname, '../..');
const PROJ = path.resolve(process.argv[2]);
const PREVIEW = process.argv.includes('--preview');
const WORKERS = +(process.argv[process.argv.indexOf('--workers') + 1] || 4) || 4;
const FPS = 30;

const align = JSON.parse(fs.readFileSync(path.join(PROJ, 'work/align.json'), 'utf8'));
const words = align.words;
const castFile = JSON.parse(fs.readFileSync(path.join(ROOT, 'assets/cast2d/cast2d.json'), 'utf8'));
const cast = castFile.characters;

// at('mot', n) -> start time of the n-th occurrence (1-based) of a word, searched in order
let cursor = 0;
const norm = w => w.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9'-]/g, '');
function at(word, { from = null, end = false } = {}) {
  let i0 = from === null ? cursor : from;
  for (let i = i0; i < words.length; i++) if (norm(words[i].word) === norm(word)) { cursor = i + 1; return end ? words[i].end : words[i].start; }
  throw new Error(`cue not found: ${word} (after word #${i0})`);
}
const dir = require(path.join(PROJ, 'direction2d.js'))({ S, cast, mascot: castFile.mascot, words, at, duration: align.duration });
const shots = dir.shots;
shots.forEach((s, i) => { s.t1 = i + 1 < shots.length ? shots[i + 1].t0 : align.duration; });
const groups = S.captionGroups(words, dir.keywords || [], dir.captions || {});

function frameSvg(t) {
  const sh = shots.find(s => t >= s.t0 && t < s.t1) || shots[shots.length - 1];
  const lt = t - sh.t0;
  const scene = S.camera(t, lt, sh.t1 - sh.t0, sh.cam || {}, sh.draw(t, lt, sh));
  return scene + S.captionSvg(groups, t, dir.captionStyle || {});
}

const font = n => fs.readFileSync(path.join(ROOT, `assets/fonts/Poppins-${n}.ttf`)).toString('base64');
const HTML = `<html><head><style>@font-face{font-family:P;font-weight:800;src:url(data:font/ttf;base64,${font(800)})}
@font-face{font-family:P;font-weight:700;src:url(data:font/ttf;base64,${font(700)})} html,body{margin:0;background:#000}</style></head>
<body><svg id="s" xmlns="http://www.w3.org/2000/svg" width="${S.W}" height="${S.H}" viewBox="0 0 ${S.W} ${S.H}"></svg></body></html>`;

async function newPage(browser) {
  const page = await browser.newPage({ viewport: { width: S.W, height: S.H } });
  await page.setContent(HTML);
  await page.evaluate(() => { const t = document.createElementNS('http://www.w3.org/2000/svg', 'text'); t.setAttribute('font-family', 'P'); t.setAttribute('font-weight', '800'); t.textContent = 'a'; document.getElementById('s').appendChild(t); return document.fonts.ready; });
  return page;
}
async function draw(page, svg, file, type = 'jpeg') {
  await page.evaluate(s => { document.getElementById('s').innerHTML = s; }, svg);
  await page.screenshot({ path: file, type, ...(type === 'jpeg' ? { quality: 93 } : {}) });
}

(async () => {
  const work = path.join(PROJ, 'work');
  const browser = await chromium.launch();
  if (PREVIEW) { // one still per shot (middle) + contact sheet
    const dirp = path.join(work, 'preview'); fs.mkdirSync(dirp, { recursive: true });
    const page = await newPage(browser);
    for (let i = 0; i < shots.length; i++) {
      const s = shots[i], t = s.t0 + Math.min(s.t1 - s.t0 - 0.05, Math.max(0.6, (s.t1 - s.t0) * 0.7));
      await draw(page, frameSvg(t), path.join(dirp, `shot_${String(i + 1).padStart(2, '0')}.jpg`));
    }
    await browser.close();
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-pattern_type', 'glob', '-i', path.join(dirp, 'shot_*.jpg'), '-vf', 'scale=270:480,tile=7x3:padding=6:color=white', '-frames:v', '1', path.join(dirp, 'contact_sheet.jpg')]);
    console.log('preview ->', dirp);
    return;
  }
  const fdir = path.join(work, 'frames2d');
  fs.rmSync(fdir, { recursive: true, force: true }); fs.mkdirSync(fdir, { recursive: true });
  const N = Math.ceil(align.duration * FPS);
  let next = 0, done = 0; const t0 = Date.now();
  await Promise.all(Array.from({ length: WORKERS }, async () => {
    const page = await newPage(browser);
    while (next < N) {
      const f = next++;
      await draw(page, frameSvg(f / FPS), path.join(fdir, `f_${String(f).padStart(5, '0')}.jpg`));
      if (++done % 150 === 0) console.log(`  ${done}/${N} frames (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
    }
  }));
  await browser.close();

  // audio: voice-over untouched + music bed + SFX at low level
  const py = `import sys,json; sys.path.insert(0, ${JSON.stringify(path.join(ROOT, 'director'))}); import sfx
ev=json.load(open(sys.argv[1])); sfx.render_bed(ev, float(sys.argv[2]), sys.argv[3], -22.0)`;
  const evFile = path.join(work, 'sfx2d.json');
  const events = (dir.sfx || []).concat(dir.music ? [{ name: dir.music.name || 'lullaby', t: 0, dur: align.duration, gain: dir.music.gain || -30 }] : []);
  fs.writeFileSync(evFile, JSON.stringify(events));
  const bed = path.join(work, 'sfx2d_bed.wav');
  execFileSync('python3', ['-c', py, evFile, String(align.duration), bed]);
  const voice = fs.readdirSync(path.join(PROJ, 'input')).find(f => /^voiceover\./.test(f));
  const out = path.join(PROJ, 'output'); fs.mkdirSync(out, { recursive: true });
  const final = path.join(out, 'final_tiktok_video.mp4');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(fdir, 'f_%05d.jpg'),
    '-i', path.join(PROJ, 'input', voice), '-i', bed,
    '-filter_complex', '[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][key];[2:a]aformat=channel_layouts=stereo[fx];' +
      '[fx][key]sidechaincompress=threshold=0.02:ratio=6:attack=5:release=250[fxd];[vo][fxd]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]',
    '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', String(align.duration), final]);
  fs.mkdirSync(path.join(ROOT, 'output', path.basename(PROJ)), { recursive: true });
  fs.copyFileSync(final, path.join(ROOT, 'output', path.basename(PROJ), 'final_tiktok_video.mp4'));
  console.log('done ->', final, `(${((Date.now() - t0) / 1000).toFixed(0)} s)`);
})();
