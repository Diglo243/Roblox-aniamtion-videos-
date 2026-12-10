#!/usr/bin/env python3
"""« Nuit » pipeline: direction.json (+ optional voiceover) -> final 1080x1920 TikTok video.

usage: python3 director/nuit/build.py projects/<p> [--stills t1,t2] [--workers N]

projects/<p>/direction.json  : { "sentences": [ {text, scene?, act?, ui?, lampOff?}, ... ] }
projects/<p>/input/voiceover.(mp3|wav) : used as-is if present together with input/timings.json
                                         (list of {w,t0,t1}); otherwise a French voice is synthesised
                                         locally with espeak-ng, sentence by sentence.
Time references inside a sentence: "on"/"off" = a word of the sentence (first match), a fraction 0..1
of the sentence, "end" (end of sentence), "scene" (end of the scene), or "+1.5" (seconds after on).
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 44100
GAP = 0.30          # silence between sentences
LEAD = 0.45         # silence before the first sentence
TAIL = 1.6          # after the last sentence (end card)


def sh(*a):
    subprocess.run(a, check=True)


def read_wav(p):
    with wave.open(p) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
    return x


def write_wav(p, x):
    x = np.clip(x, -1, 1)
    st = (np.stack([x, x], 1) * 32767).astype(np.int16) if x.ndim == 1 else (x * 32767).astype(np.int16)
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())


def words_of(text):
    return [w for w in re.findall(r"[\wÀ-ÿ'’\-]+", text) if re.search(r"\w", w)]


def tts_sentence(text, path):
    sh('espeak-ng', '-v', 'fr', '-s', '150', '-p', '42', '-g', '2', '-w', path, text)
    x = read_wav(path)
    env = np.abs(x) > 0.01
    idx = np.nonzero(env)[0]
    a, b = (idx[0], idx[-1]) if len(idx) else (0, len(x))
    return x[max(0, a - 400): b + 1200]


def word_times(text, t0, dur):
    """spread the sentence's words over its duration, weighted by syllable-ish length, with comma pauses"""
    ws = words_of(text)
    weights = []
    for w in ws:
        v = len(re.findall(r"[aeiouyàâéèêëîïôûùü]+", w.lower()))
        weights.append(max(1, v) + 0.15 * len(w))
    # comma pauses
    pauses = []
    for w in ws:
        m = re.search(re.escape(w) + r"\s*([,;:.!?…])", text)
        pauses.append(0.6 if m and m.group(1) in ',;:' else 0)
    tot = sum(weights) + sum(pauses)
    out, t = [], t0
    for w, k, p in zip(ws, weights, pauses):
        d = dur * k / tot
        out.append({'w': w, 't0': round(t, 3), 't1': round(t + d, 3)})
        t += d + dur * p / tot
    return out


def music_bed(dur, seed=3):
    """soft lo-fi piano + pad, continuous, very low under the voice (style of the references)"""
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    bpm = 72; beat = 60 / bpm
    chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
    f = lambda m: 440 * 2 ** ((m - 69) / 12)
    rng = np.random.default_rng(seed)
    bar = 4 * beat
    for bi in range(int(dur / bar) + 1):
        ch = chords[bi % 4]
        # pad
        s0, s1 = int(bi * bar * SR), min(n, int((bi + 1) * bar * SR + 0.5 * SR))
        if s0 >= n: break
        tt = t[s0:s1] - bi * bar
        envp = np.minimum(1, tt / 0.8) * np.exp(-tt * 0.15)
        for m in ch:
            out[s0:s1] += 0.035 * envp * (np.sin(2 * np.pi * f(m) * tt) + 0.3 * np.sin(2 * np.pi * f(m) * 2.003 * tt))
        out[s0:s1] += 0.05 * envp * np.sin(2 * np.pi * f(ch[0] - 12) * tt)
        # arpeggio piano notes
        for k in range(8):
            st = bi * bar + k * beat / 2
            if rng.random() < 0.25: continue
            m = ch[[0, 2, 1, 3, 2, 1, 3, 2][k]] + 12
            a = int(st * SR); b = min(n, a + int(1.6 * SR))
            if a >= n: break
            tt = t[a:b] - st
            e = np.exp(-tt * 3.2) * np.minimum(1, tt / 0.005)
            out[a:b] += 0.06 * e * (np.sin(2 * np.pi * f(m) * tt) + 0.4 * np.sin(4 * np.pi * f(m) * tt) * np.exp(-tt * 6))
    # simple lowpass + echo
    k = 0.18
    for i in range(1, n): out[i] = out[i - 1] + k * (out[i] - out[i - 1])
    d = int(0.33 * SR); out[d:] += 0.35 * out[:-d]
    out *= np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 1.2).clip(0)
    return out / (np.abs(out).max() + 1e-9)


def pop(dur=0.09, freq=880):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * freq * t * (1 + 0.6 * np.exp(-t * 40))) * np.exp(-t * 45)).astype(np.float32)


class Resolver:
    def __init__(self, s, words): self.s, self.words = s, words

    def t(self, ref, base=None, scene_end=None):
        s, ws = self.s, self.words
        if ref is None: return None
        if isinstance(ref, (int, float)): return s['t0'] + ref * (s['t1'] - s['t0'])
        if ref == 'end': return s['t1']
        if ref == 'start': return s['t0']
        if ref == 'scene': return scene_end
        if isinstance(ref, str) and ref.startswith('+'): return (base or s['t0']) + float(ref[1:])
        r = ref.lower()
        for w in ws:
            parts = [w['w'].lower()] + re.split(r"['’]", w['w'].lower())
            if any(x == r or x.startswith(r) for x in parts): return w['t0']
        raise SystemExit(f"word '{ref}' not found in: {s['text']}")


def build(pdir, stills=None, workers=None):
    d = json.load(open(os.path.join(pdir, 'direction.json')))
    work = os.path.join(pdir, 'work'); os.makedirs(work, exist_ok=True)
    sents = d['sentences']
    # ---- voice ----
    vo = None
    for ext in ('mp3', 'wav', 'm4a'):
        p = os.path.join(pdir, 'input', f'voiceover.{ext}')
        if os.path.exists(p): vo = p
    words, t = [], LEAD
    if vo and os.path.exists(os.path.join(pdir, 'input', 'timings.json')):
        sh('ffmpeg', '-y', '-loglevel', 'error', '-i', vo, '-ar', str(SR), '-ac', '1', os.path.join(work, 'vo.wav'))
        voice = read_wav(os.path.join(work, 'vo.wav'))
        per = json.load(open(os.path.join(pdir, 'input', 'timings.json')))   # one list of {w,t0,t1} per sentence
        assert len(per) == len(sents), f'timings.json has {len(per)} sentences, direction {len(sents)}'
        words = []
        for s, ws in zip(sents, per):
            s['t0'], s['t1'], s['words'] = ws[0]['t0'], ws[-1]['t1'], ws
            words += ws
        supplied = True
    else:
        chunks = [np.zeros(int(LEAD * SR), np.float32)]
        for k, s in enumerate(sents):
            x = tts_sentence(s.get('say', s['text']), os.path.join(work, f's{k:02d}.wav'))
            dur = len(x) / SR
            s['t0'], s['t1'] = t, t + dur
            s['words'] = word_times(s['text'], t, dur)
            words += s['words']
            chunks += [x, np.zeros(int((s.get('pause', GAP)) * SR), np.float32)]
            t += dur + s.get('pause', GAP)
        voice = np.concatenate(chunks)
        supplied = False
    # captions: a word stays on screen until the next one (short gaps only)
    for a, b in zip(words, words[1:]):
        if 0 < b['t0'] - a['t1'] < 0.45: a['t1'] = b['t0']
    duration = max(len(voice) / SR, sents[-1]['t1']) + TAIL
    # ---- scenes ----
    scenes = []
    for s in sents:
        if 'scene' in s:
            sc = dict(s['scene']); sc['t0'] = 0 if not scenes else s['t0'] - 0.05
            sc['chars'] = [dict(c, keys=[]) for c in sc.get('chars', [])]
            sc['ui'] = []; sc['lampOff'] = []
            if scenes: scenes[-1]['t1'] = sc['t0']
            scenes.append(sc)
        s['_scene'] = scenes[-1]
    scenes[-1]['t1'] = duration
    pops = []
    sfx_ev = []
    for i, sc in enumerate(scenes):
        if i: sfx_ev.append(('whoosh', sc['t0'] - 0.12, -21))
        for c in sc['chars']:
            for k in c['keys']:
                if 'x' in k: sfx_ev.append(('steps', k['t'], -26))
    overlay, dims = [], []
    for s in sents:
        sc, R = s['_scene'], Resolver(s, s['words'])
        se = sc['t1']
        for a in s.get('act', []):
            ch = next(c for c in sc['chars'] if c['id'] == a['id'])
            k = {kk: v for kk, v in a.items() if kk not in ('id', 'on', 'talk', 'heart')}
            k['t'] = R.t(a.get('on', 'start'))
            ch['keys'].append(k)
            if 'talk' in a:
                ch.setdefault('talk', []).append({'t0': k['t'], 't1': R.t(a['talk'], k['t'], se) if a['talk'] != True else s['t1']})
            if 'heart' in a:
                ch.setdefault('heart', []).append({'t0': k['t'], 't1': R.t(a['heart'], k['t'], se) if a['heart'] != True else se})
        for e in s.get('ui', []):
            e = json.loads(json.dumps(e))
            e['t0'] = R.t(e.pop('on', 'start'))
            off = e.pop('off', 'scene')
            e['t1'] = R.t(off, e['t0'], se)
            for st in e.get('steps', []) + e.get('active', []): st['t'] = R.t(st.pop('on'), e['t0'], se)
            for m in e.get('msgs', []):
                m['t'] = R.t(m.pop('on', 'start'), e['t0'], se)
                if 'seen' in m: m['seen'] = R.t(m['seen'], m['t'], se)
            if 'typing' in e:
                ty = e['typing']; ty['t0'] = R.t(ty.pop('on'), e['t0'], se); ty['t1'] = R.t(ty.pop('off'), ty['t0'], se)
                if 'sent' in ty: ty['sent'] = R.t(ty['sent'], ty['t0'], se)
            if 'stamp' in e: e['stamp']['t'] = R.t(e['stamp'].pop('on'), e['t0'], se)
            if 'drop' in e: e['drop'] = R.t(e['drop'], e['t0'], se)
            if 'tEnd' in e: e['tEnd'] = R.t(e['tEnd'], e['t0'], se)
            SFX = {'card': [('pop', -19)], 'tag': [('pop', -19)], 'bubble': [('pop', -21)], 'icon': [('pop', -23)],
                   'signs': [('whoosh', -24), ('pop', -21)], 'chart': [('whoosh', -24), ('riser', -26)], 'heart': [('ding', -20), ('sparkle', -25)],
                   'stamp': [('shutter', -16), ('knock', -20)], 'xmark': [('shutter', -17)], 'phone': [('whoosh', -20)],
                   'thought': [('sparkle', -26)], 'endcard': [('sparkle', -21), ('ding', -23)], 'title': [('whoosh', -22)]}
            for nm, g in SFX.get(e['type'], []): sfx_ev.append((nm, e['t0'], g))
            for m in e.get('msgs', []): sfx_ev.append(('pop', m['t'], -18 if m.get('from') == 'them' else -21))
            if 'stamp' in e: sfx_ev += [('shutter', e['stamp']['t'], -16), ('knock', e['stamp']['t'], -20)]
            for st in e.get('active', []): sfx_ev.append(('pop', st['t'], -22))
            for st in e.get('steps', []): sfx_ev.append(('pop', st['t'], -21))
            if e['type'] == 'endcard':
                e['t1'] = duration; overlay.append(e); dims.append({'t0': e['t0'], 't1': duration + 5, 'level': 0.55})
            else: sc['ui'].append(e)
        for fx in s.get('sfx', []):
            sfx_ev.append((fx['name'], R.t(fx.get('on', 'start')), fx.get('gain', -20)))
        for a in s.get('act', []):
            if 'heart' in a: sfx_ev.append(('heartbeat', R.t(a.get('on', 'start')), -20))
        for lo in s.get('lampOff', []):
            sfx_ev.append(('boom', R.t(lo['on']), -18))
            sc['lampOff'].append({'t0': R.t(lo['on']), 't1': R.t(lo.get('off', 'end'), R.t(lo['on']), se)})
    for sc in scenes:
        for c in sc['chars']: c['keys'].sort(key=lambda k: k['t'])
    tl = {'duration': round(duration, 3), 'words': words, 'scenes': scenes, 'overlay': overlay, 'dims': dims}
    for s in sents: s.pop('_scene', None)
    tlp = os.path.join(work, 'timeline.json'); json.dump(tl, open(tlp, 'w'), ensure_ascii=False, indent=1)
    render = ['node', os.path.join(ROOT, 'director/nuit/render.js'), tlp]
    if stills:
        sh(*render, os.path.join(work, 'stills'), '--stills', stills); return
    vid = os.path.join(work, 'video.mp4')
    if not (os.environ.get('NUIT_AUDIO_ONLY') and os.path.exists(vid)):
        sh(*render, vid, *(['--workers', str(workers)] if workers else []))
    # ---- audio mix ----
    n = int(duration * SR)
    v = np.zeros(n, np.float32); v[:min(n, len(voice))] = voice[:n]
    if not supplied:   # synthetic voice: normalise; a supplied voice-over is used exactly as delivered
        v *= 0.5 / (np.percentile(np.abs(v[v != 0]), 99.5) + 1e-9) if np.any(v) else 1
    m = music_bed(duration) * 10 ** (d['music_db'] / 20) if d.get('music_db', -27) is not None else 0
    fx = np.zeros(n, np.float32)
    sys.path.insert(0, os.path.join(ROOT, 'director')); import sfx as SX
    cache = {}
    off = d.get('sfx_offset_db', 0)
    for nm, t0, g in sfx_ev:
        if nm not in cache:
            x = SX.LIBRARY[nm]().astype(np.float32)
            cache[nm] = np.interp(np.arange(int(len(x) * SR / SX.SR)) * SX.SR / SR, np.arange(len(x)), x).astype(np.float32)
        p = cache[nm] * 10 ** ((g + off) / 20)
        a = int(max(0, t0) * SR); L = min(len(p), n - a)
        if L > 0: fx[a:a + L] += p[:L]
    write_wav(os.path.join(work, 'sfx.wav'), fx)
    write_wav(os.path.join(work, 'mix.wav'), v + m + fx)
    out = os.path.join(pdir, 'output'); os.makedirs(out, exist_ok=True)
    final = os.path.join(out, 'final_tiktok_video.mp4')
    sh('ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', os.path.join(work, 'mix.wav'), '-map', '0:v', '-map', '1:a',
       '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
       '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', final)
    print('[nuit] ->', final)


if __name__ == '__main__':
    a = sys.argv[1:]
    st = a[a.index('--stills') + 1] if '--stills' in a else None
    wk = int(a[a.index('--workers') + 1]) if '--workers' in a else None
    build(os.path.abspath(a[0]), st, wk)
