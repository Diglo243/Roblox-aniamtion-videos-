// Usage:
//   node render.js video01.js preview 0.5 5 12      -> PNG stills at given times (scratch dir)
//   node render.js video01.js video out.mp4 voice.mp3 -> full MP4 (1080x1920, 30 fps)
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');

const [, , videoJs, mode, ...rest] = process.argv;
const FPS = 30;

(async () => {
  fs.writeFileSync(path.join(__dirname, 'data.js'), 'const DATA = ' + fs.readFileSync(path.join(__dirname, 'words.json')) + ';');
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => { console.error('PAGE ERROR', e.message); process.exit(1); });
  await page.goto('file://' + path.join(__dirname, 'scene.html'));
  await page.addScriptTag({ path: path.join(__dirname, videoJs) });
  await page.evaluate(async () => {
    await Promise.all([600, 700, 800].map(w => document.fonts.load(`${w} 40px Inter`)));
    await new Promise(r => (LOGO.complete ? r() : (LOGO.onload = r)));
  });
  const duration = await page.evaluate(() => DURATION);

  const grab = async t => {
    const url = await page.evaluate(t => { renderAt(t); return document.getElementById('c').toDataURL('image/jpeg', 0.93); }, t);
    return Buffer.from(url.split(',')[1], 'base64');
  };

  if (mode === 'preview') {
    const out = process.env.PREVIEW_DIR || '.';
    for (const t of rest.map(Number)) fs.writeFileSync(path.join(out, `t${t.toFixed(2)}.jpg`), await grab(t));
  } else {
    const [outFile, voice] = rest;
    const silent = outFile.replace(/\.mp4$/, '.silent.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n = Math.round(duration * FPS);
    for (let f = 0; f < n; f++) {
      const buf = await grab(f / FPS);
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 150 === 0) console.log(`frame ${f}/${n}`);
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
    // voice + very quiet ambient pad (soft A-minor drone with slow swell)
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', silent, '-i', voice,
      '-f', 'lavfi', '-i', `aevalsrc='0.5*(sin(2*PI*110*t)+0.6*sin(2*PI*164.81*t)+0.5*sin(2*PI*220*t)+0.35*sin(2*PI*261.63*t))*(0.6+0.4*sin(2*PI*0.07*t))':s=44100:d=${duration}`,
      '-filter_complex', `[1:a]aresample=44100,apad[v];[2:a]lowpass=f=900,volume=-30dB,afade=t=in:d=2,afade=t=out:st=${duration - 2.5}:d=2.5[p];[v][p]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]`,
      '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', String(duration), '-movflags', '+faststart', outFile], { stdio: 'inherit' });
    fs.unlinkSync(silent);
    console.log('done', outFile);
  }
  await browser.close();
})();
