// Mix v3 : voix off au premier plan, UN bruitage doux par phrase, musique douce avec ducking, -14 LUFS.
// Usage : node scripts/mix.mjs scene.json align.json video_silent.mp4 out.mp4 [--sfx-gain 0.12] [--stem sfx.wav]
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawnSync } from 'node:child_process';

const args = process.argv.slice(2);
const [scenePath, alignPath, silent, outPath] = args;
const opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args[i + 1]; };
const GAIN = +opt('sfx-gain', 0.12), STEM = opt('stem', null);
const SK = path.join(path.dirname(new URL(import.meta.url).pathname), '..');
const src = fs.readFileSync(path.join(SK, 'scripts/render.mjs'), 'utf8');
const sfxCues = new Function(src.slice(src.indexOf('function sfxCues(spec)'), src.indexOf('const shootPng')) + '; return sfxCues;')();

const spec = JSON.parse(fs.readFileSync(scenePath, 'utf8'));
const dir = path.dirname(path.resolve(scenePath));
const total = spec.shots.at(-1).end;

// début de chaque phrase dite (ponctuation forte dans l'alignement mot à mot)
const words = JSON.parse(fs.readFileSync(alignPath, 'utf8')).words;
const sent = [words[0].start];
words.forEach((w, i) => { if (/[.?!:…]/.test((w.punct || '') + w.word.slice(-1)) && words[i + 1]) sent.push(words[i + 1].start); });

// pour chaque phrase : le bruitage automatique le plus parlant qui tombe dedans, sinon un swish doux
const auto = sfxCues(spec).filter(c => c.t < total);
const rank = c => ({ whoosh: 0, swish: 1, ding: 2, riser: 3, pop: 4, click: 5, impact: 6 }[c.sound] ?? 9);
const cues = [];
sent.forEach((s, i) => {
  const e = sent[i + 1] ?? total;
  const inside = auto.filter(c => c.t >= s - 0.3 && c.t < e - 0.2).sort((a, b) => rank(a) - rank(b) || a.t - b.t);
  const c = inside[0] || { t: s, sound: 'swish' };
  if (cues.length && c.t - cues.at(-1).t < 1.2) return;
  cues.push({ t: c.t, sound: c.sound === 'impact' ? 'pop' : c.sound });
});

const inputs = ['-i', silent, '-i', path.resolve(dir, spec.audio)];
const filt = ['[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][vosc]'];
let n = 2;
if (spec.music) {
  inputs.push('-i', path.resolve(dir, spec.music)); const k = n++;
  filt.push(`[${k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=${spec.musicVolume ?? 0.22}[mu0]`);
  filt.push('[mu0][vosc]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=500[mu]');
} else filt.push('[vosc]anullsink');
const parts = [], bySound = {};
for (const c of cues) (bySound[c.sound] = bySound[c.sound] || []).push(c);
for (const [snd, list] of Object.entries(bySound)) {
  inputs.push('-i', path.join(SK, 'assets/sfx', snd + '.wav')); const k = n++;
  const labels = list.map((_, i) => `[s${k}_${i}]`);
  // filtre passe-bas doux : rien d'aigu ni de strident
  filt.push(`[${k}:a]aresample=48000,aformat=channel_layouts=stereo,lowpass=f=6000,asplit=${list.length}${labels.join('')}`);
  list.forEach((c, i) => { const ms = Math.max(0, Math.round(c.t * 1000)); filt.push(`${labels[i]}adelay=${ms}|${ms}[d${k}_${i}]`); parts.push(`[d${k}_${i}]`); });
}
filt.push(`${parts.join('')}amix=inputs=${parts.length}:duration=longest:normalize=0,volume=${GAIN}${STEM ? ',asplit=2[fx][stem]' : '[fx]'}`);
filt.push(`[vo][fx]${spec.music ? '[mu]' : ''}amix=inputs=${spec.music ? 3 : 2}:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]`);
const maps = ['-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', String(total), '-movflags', '+faststart', outPath];
if (STEM) maps.push('-map', '[stem]', '-t', String(total), STEM);
const r = spawnSync('ffmpeg', ['-y', '-v', 'error', ...inputs, '-filter_complex', filt.join(';'), ...maps], { stdio: 'inherit' });
console.log(r.status === 0 ? `wrote ${outPath} : ${sent.length} phrases, ${cues.length} bruitages` : 'ffmpeg failed');
process.exit(r.status);
