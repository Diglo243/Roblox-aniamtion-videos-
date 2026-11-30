// « Pourquoi tu n'arrives pas à dormir avant minuit » — 2D shot-by-shot direction (see SCRIPT_TOURNAGE.md)
'use strict';
module.exports = ({ S, cast, mascot, at }) => {
  const { lea, nadia, karim, noe, iris } = cast;
  const shots = [], sfx = [];
  const SFX_LOW = -10; // all effects pushed well under the voice-over
  const fx = (name, t, gain = -20, dur) => sfx.push({ name, t, gain: gain + SFX_LOW, ...(dur ? { dur } : {}) });
  const shot = (t0, draw, cam) => shots.push({ t0, draw, cam });
  const MEL = '#9B6BE0';
  const melLabel = (x, y) => S.txt(x, y, 'mélatonine', 50, '#FFFFFF');

  // 1 — Léa wide awake in bed at 1 a.m.
  {
  const t = at('Si', { from: 0 });
  shot(t, (T, lt) => S.bedroom(T, { clock: [1, 0] }) +
    S.sittingInBed(lea, T, { x: 540, y: 1330, s: 1.45, emo: 'anxious', blanket: '#F27C8A' }) +
    S.pop(T, 0.9, 870, 960, 1, S.bolt()) + S.pop(T, 1.2, 210, 960, 1, S.bolt(), -15),
    { z0: 1.18, z1: 1.0, ease: 'pop', cy: 900 });
  fx('pop', t + 0.02, -18); fx('tick', t + 0.2, -22, 2.5);

  }
  // 2 — "ce n'est pas de la paresse" + red cross
  {
  const t = at('ce'); const tPar = at('paresse');
  shot(t, (T, lt) => S.bgCircle('#4A2E7A') +
    S.pop(T, t + 0.05, 540, 760, 1, S.badge('PARESSE', { bg: '#F2A93B', size: 96 })) +
    S.pop(T, tPar + 0.25, 540, 760, 1, S.cross(1.05)) +
    S.head(lea, T, { x: 820, y: 1020, s: 0.75, emo: 'bored' }), { punches: [{ t: tPar + 0.25, amt: 0.06 }] });
  fx('pop', t + 0.05, -18); fx('impact', tPar + 0.25, -16); fx('boing', tPar + 0.3, -22);

  }
  // 3 — Maman Nadia: "au lit, 22 h !"
  {
  const t = at('Chaque'); const tDit = at('dit'); const tVd = at('vingt-deux');
  shot(t, (T, lt) => S.living(T) +
    S.char(nadia, T, { x: 330, y: 1560, s: 1.35, emo: T > tDit ? 'angry' : 'neutral', pose: T > tDit ? 'point' : 'idle', seed: 1 }) +
    S.char(lea, T, { x: 790, y: 1560, s: 1.35, emo: 'bored', seed: 2 }) +
    S.pop(T, tDit, 380, 720, 1, S.bubble('Au lit !', { size: 64 })) +
    S.pop(T, tVd, 800, 560, 0.9, S.wallClock(10, 0, 0, 0, 105) + S.badge('22:00', { bg: '#3E5C9A', size: 54 }).replace(/^/, '<g transform="translate(0 165)">') + '</g>'),
    { z0: 1.0, z1: 1.06 });
  fx('pop', tDit, -18); fx('ding', tVd, -22);

  }
  // 4 — lying in bed, staring at the ceiling
  {
  const t = at('Léa');
  shot(t, (T, lt) => S.bedroom(T) + S.lyingInBed(lea, T, { x: 540, y: 1530, s: 1.12, emo: 'neutral', blanket: '#F27C8A' }) +
    S.pop(T, t + 0.6, 330, 1110, 1, S.txt(0, 0, '. . .', 90, '#FFFFFF')),
    { z0: 1.0, z1: 1.12, cy: 1400 });
  fx('crickets', t, -26, 2.5);

  }
  // 5 — Neuro is fully awake
  {
  const t = at('et'); const tCer = at('cerveau'); const tPle = at('pleine');
  shot(t, (T, lt) => S.bgCircle('#2A2350', { light: 0.12 }) +
    (T >= t + 0.05 ? S.G(540, 900, S.popScale(T - t - 0.05), 0, S.brain(T, { x: 0, y: 0, s: 1.6, emo: 'happy', color: mascot.color })) : '') +
    S.pop(T, tCer + 0.2, 210, 640, 1, S.bolt(), -12 + S.vib(T, 6)) + S.pop(T, tCer + 0.35, 880, 700, 1, S.bolt(), 14 + S.vib(T + 1, 6)) +
    S.pop(T, tPle, 540, 380, 1.1, S.battery(1, '#43D17A')),
    { punches: [{ t: tCer, amt: 0.05 }] });
  fx('pop', t + 0.05, -18); fx('slide_up', tCer, -18); fx('zap', tCer + 0.2, -26); fx('ding', tPle, -20);

  }
  // 6 — the culprit: melatonin
  {
  const t = at('Le'); const tMel = at('mélatonine');
  shot(t, (T, lt) => S.sunburst('#232A5C', T) +
    (T < tMel ? S.pop(T, t + 0.3, 540, 820, 1, S.question('#FFD23F', 300), S.wob(T, 6, 1.2)) : '') +
    S.pop(T, tMel, 540, 820, 1.7, S.drop('happy', MEL)) + (T >= tMel + 0.1 ? melLabel(540, 1110) : ''),
    { punches: [{ t: tMel, amt: 0.07 }] });
  fx('pop', t + 0.3, -20); fx('sparkle', tMel, -20);

  }
  // 7 — the hormone that tells your body it's time to sleep
  {
  const t = at("l'hormone"); const tCorps = at('corps'); const tDor = at('dormir');
  shot(t, (T, lt) => {
    const k = S.easeInOut((T - tCorps) / 0.6);
    const sleepy = T >= tCorps + 0.6;
    return S.bgCircle('#3B4A8C') + S.head(lea, T, { x: 540, y: 980, s: 1.7, emo: sleepy ? 'sleep' : 'neutral' }) +
      (k < 1 ? S.G(S.lerp(860, 600, Math.max(0, k)), S.lerp(520, 800, Math.max(0, k)), (1 - 0.6 * Math.max(0, k)) * (T >= t ? 1 : 0), 0, S.drop('happy', MEL)) : '') +
      (T >= tDor ? S.G(760, 640, 1, 0, S.zz(T)) : '');
  }, { z0: 1.0, z1: 1.08 });
  fx('whoosh', tCorps, -22); fx('snore', tDor, -24);

  }
  // 8 — a child: melatonin arrives early in the evening
  {
  const t = at('Chez'); const tArr = at('arrive');
  shot(t, (T, lt) => S.bedroom(T, { clock: [8, 0] }) + S.lyingInBed(noe, T, { x: 540, y: 1530, s: 1.12, emo: T > tArr + 0.4 ? 'sleep' : 'happy', blanket: '#5BBF6A' }) +
    S.pop(T, t + 0.1, 250, 860, 1, S.badge('20:00', { bg: '#3E5C9A', size: 54 })) +
    S.pop(T, tArr, 760, 1000, 0.8, S.drop('happy', MEL)) + (T > tArr + 0.4 ? S.G(420, 1180, 1, 0, S.zz(T)) : ''),
    { z0: 1.0, z1: 1.05 });
  fx('ding', t + 0.1, -22); fx('pop', tArr, -18);

  }
  // 9 — teens: it arrives later (clock spinning, drop dragging its feet)
  {
  const t = at('Mais'); const t9e = at('tard');
  shot(t, (T, lt) => {
    const k = S.clamp(lt / 2.6), mins = 22 * 60 + k * 120;
    return S.bedroom(T) + S.lyingInBed(lea, T, { x: 540, y: 1530, s: 1.12, emo: 'bored', blanket: '#F27C8A' }) +
      S.wallClock(Math.floor(mins / 60) % 24, Math.floor(mins % 60), 250, 650, 95) +
      S.G(S.lerp(1240, 860, S.clamp((T - t9e) / 1.2)), 900 + Math.abs(S.wob(T, 14, 1.6)), 0.75, S.wob(T, 6, 1.6), S.drop('sad', MEL));
  });
  fx('tick', t, -20, 2.8);

  }
  // 10 — up to two hours later
  {
  const t = at('parfois'); const tDeux = at('deux');
  shot(t, (T, lt) => S.bgCircle('#1F2A55') + S.pop(T, t + 0.05, 540, 600, 1, S.drop('sad', MEL)) +
    S.pop(T, tDeux, 540, 950, 1, S.bigText('+2 H', 260)), { shakes: [{ t: tDeux, dur: 0.35, amp: 16 }] });
  fx('pop', t + 0.05, -20); fx('impact', tDeux, -15);

  }
  // 11 — the researcher (Brown University)
  {
  const t = at('La'); const tBrown = at('Brown');
  shot(t, (T, lt) => S.lab(T) + S.char(iris, T, { x: 540, y: 1600, s: 1.5, emo: 'happy', pose: 'wave', seed: 3 }) +
    S.pop(T, tBrown, 540, 560, 1, S.banner('BROWN UNIVERSITY', { size: 62 })) +
    S.pop(T, t + 0.4, 880, 430, 0.9, S.sparkle()) + S.pop(T, t + 0.6, 200, 520, 0.8, S.sparkle()),
    { z0: 1.0, z1: 1.05 });
  fx('pop', t, -22); fx('ding', tBrown, -18);

  }
  // 12 — the internal clock shifts
  {
  const t = at("l'horloge"); const tDec = at('décale');
  shot(t, (T, lt) => {
    const k = S.easeInOut((T - tDec) / 0.6);
    return S.bgCircle('#E7E3F7', { light: 0.4 }) +
      S.pop(T, t, 300, 760, 1, S.wallClock(9, 0, 0, 0, 130)) + S.pop(T, t + 0.15, 300, 1000, 0.9, S.badge('enfant', { bg: '#5BBF6A', size: 52 })) +
      S.head(noe, T, { x: 300, y: 450, s: 0.7, emo: 'sleep' }) +
      S.G(780 + 60 * Math.max(0, k), 760, 1, 0, S.wallClock(9 + 2 * Math.max(0, k), 0, 0, 0, 130)) + S.pop(T, t + 0.3, 780, 1000, 0.9, S.badge('ado', { bg: '#F2652B', size: 52 })) +
      S.head(lea, T, { x: 780, y: 450, s: 0.7, emo: 'bored' }) +
      (T >= tDec ? S.pop(T, tDec, 560, 1110, 0.9, S.arrow(260)) : '');
  });
  fx('pop', t, -22); fx('slide_down', tDec, -18);

  }
  // 13 — result: falls asleep late
  {
  const t = at('Résultat'); const tEnd = at("s'endort");
  shot(t, (T, lt) => S.bedroom(T, { clock: [1, 0] }) + S.lyingInBed(lea, T, { x: 540, y: 1530, s: 1.12, emo: T > tEnd ? 'sleep' : 'bored', blanket: '#F27C8A' }) +
    (T > tEnd ? S.G(420, 1180, 1, 0, S.zz(T)) : ''), { z0: 1.0, z1: 1.06 });
  fx('snore', tEnd + 0.2, -24);

  }
  // 14 — the alarm rings at 7
  {
  const t = at('mais'); const tSept = at('sept');
  shot(t, (T, lt) => S.bgCircle('#D94A55', { light: 0.18 }) +
    S.G(540, 700 + (T >= tSept ? S.vib(T, 10) : 0), T >= tSept ? 1.15 * S.popScale(T - tSept) : 0.9, T >= tSept ? S.vib(T, 4) : 0, S.digitalClock(T >= tSept ? '07:00' : '06:59')) +
    S.head(lea, T, { x: 540, y: 1520, s: 1.0, emo: T >= tSept ? 'shock' : 'sleep' }),
    { shakes: [{ t: tSept, dur: 1.2, amp: 18 }], punches: [{ t: tSept, amt: 0.1 }] });
  fx('alarm', tSept, -20, 1.6);

  }
  // 15 — teens need 8 to 10 hours
  {
  const t = at('Alors'); const tHuit = at('huit');
  shot(t, (T, lt) => S.bgCircle('#2E3A6E', { light: 0.1 }) +
    S.txt(540, 360, 'heures de sommeil', 60, '#FFFFFF') +
    S.barChart(T, tHuit, [{ v: 0.9, col: '#7FD6FF', label: 'besoin', top: '8-10 h' }, { v: 0.5, col: '#EE4B55', label: 'réel', top: '6 h', topCol: '#FFFFFF', delay: 0.35 }], { y: 980, h: 480 }) +
    S.head(lea, T, { x: 900, y: 1520, s: 0.7, emo: 'sad' }));
  fx('slide_up', tHuit, -20); fx('ding', tHuit + 0.4, -22);

  }
  // 16 — screens at night
  {
  const t = at('Et');
  shot(t, (T, lt) => {
    const glow = 0.75 + 0.25 * Math.sin(T * 9);
    const [hx, hy] = S.hand(lea, { x: 540, y: 1450, s: 1.45, pose: 'point' }, 'R');
    return S.bedroom(T) + S.sittingInBed(lea, T, { x: 540, y: 1330, s: 1.45, emo: 'happy', pose: 'point', blanket: '#F27C8A' }) +
      `<rect width="1080" height="1920" fill="#7FD6FF" opacity="${(0.10 * glow).toFixed(3)}"/>` +
      S.G(hx - 10, hy - 40, 0.6, -10, S.phone(glow));
  }, { z0: 1.0, z1: 1.1, cy: 900 });
  fx('buzz', t + 0.3, -22);

  }
  // 17 — screen light pushes melatonin back
  {
  const t = at('leur'); const tRet = at('retarde');
  shot(t, (T, lt) => {
    const k = S.easeOut((T - tRet) / 0.5);
    let rays = '';
    for (let i = 0; i < 5; i++) { const y = 700 + i * 70, x0 = 380; rays += `<path d="M${x0} ${y} L${x0 + 260 + S.vib(T + i, 20)} ${y + (i - 2) * 30}" stroke="#7FD6FF" stroke-width="16" stroke-linecap="round" opacity=".9"/>`; }
    return S.bgCircle('#1E2348', { light: 0.1 }) + S.G(260, 840, 1.2, -6, S.phone(1)) + (T >= tRet ? rays : '') +
      S.G(780 + 120 * Math.max(0, k), 840, 1.2, 10 * Math.max(0, k), S.drop(T >= tRet ? 'angry' : 'happy', MEL)) + melLabel(780 + 120 * Math.max(0, k), 1120);
  }, { shakes: [{ t: tRet, dur: 0.5, amp: 10 }] });
  fx('zap', tRet, -18);

  }
  // 18 — "next time they call you lazy…"
  {
  const t = at('Donc'); const tFlem = at('flemmard');
  shot(t, (T, lt) => S.living(T, { day: true }) +
    S.char(karim, T, { x: 330, y: 1580, s: 1.35, emo: 'angry', pose: 'point', seed: 4 }) +
    S.char(lea, T, { x: 790, y: 1580, s: 1.35, emo: 'bored', seed: 5 }) +
    S.pop(T, tFlem, 380, 700, 1, S.bubble('Flemmard !', { size: 64 })),
    { punches: [{ t: tFlem, amt: 0.06 }] });
  fx('pop', tFlem, -18);

  }
  // 19 — "…show them this video"
  {
  const t = at('montre-leur');
  shot(t, (T, lt) => {
    const leaPose = { x: 720, y: 1580, s: 1.35, pose: 'point', flip: true };
    const [hx, hy] = S.hand(lea, leaPose, 'R');
    return S.living(T, { day: true }) +
      S.char(karim, T, { x: 280, y: 1580, s: 1.35, emo: 'shock', seed: 4 }) +
      S.char(lea, T, { ...leaPose, emo: 'happy', seed: 5 }) +
      S.pop(T, t + 0.1, hx - 10, hy - 30, 0.75, S.phone(0.6), 8) +
      S.pop(T, t + 0.3, 620, 620, 1, S.sparkle()) + S.pop(T, t + 0.45, 920, 560, 0.8, S.sparkle());
  }, { z0: 1.0, z1: 1.08 });
  fx('whoosh', t, -22); fx('sparkle', t + 0.3, -20);

  }
  return {
    shots, sfx,
    keywords: ['matin', 'paresse', 'vingt-deux', 'pleine', 'mélatonine', 'adolescence', 'deux', 'Brown', 'décale', 'sept', 'huit',
      'écrans', 'flemmard', 'vidéo'],
  };
};
