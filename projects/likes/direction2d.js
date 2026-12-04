// « Pourquoi tu regardes tes likes 50 fois par jour » — 2D shot-by-shot direction (see SCRIPT_TOURNAGE.md)
'use strict';
module.exports = ({ S, cast, mascot, at }) => {
  const { lea, iris } = cast;
  const shots = [], sfx = [];
  const SFX_LOW = -10; // effects stay well under the voice-over
  const fx = (name, t, gain = -20, dur) => sfx.push({ name, t, gain: gain + SFX_LOW, ...(dur ? { dur } : {}) });
  const shot = (t0, draw, cam) => shots.push({ t0, draw, cam });
  const NB = mascot.color;
  const phoneBig = (inner) => S.P('#2B2B33', 'M-250 -420 Q-250 -460 -210 -460 H210 Q250 -460 250 -420 V420 Q250 460 210 460 H-210 Q-250 460 -250 420 Z', 'stroke-width="10"') +
    `<rect x="-225" y="-430" width="450" height="840" rx="16" fill="#F4F6F8"/>` + inner;

  // 1 — Léa posts a photo
  {
    const t = at('Léa', { from: 0 }); const tPh = at('photo');
    shot(t, (T) => {
      const [hx, hy] = S.hand(lea, { x: 540, y: 1450, s: 1.45, pose: 'point' }, 'R');
      return S.bedroom(T, { night: false }) + S.sittingInBed(lea, T, { x: 540, y: 1330, s: 1.45, emo: 'happy', pose: 'point', blanket: '#F27C8A' }) +
        S.G(hx - 10, hy - 40, 0.6, -10, S.phone(0.5)) + (T >= tPh && T < tPh + 0.25 ? S.flash(1 - (T - tPh) / 0.25) : '');
    }, { z0: 1.15, z1: 1.0, ease: 'pop', cy: 950 });
    fx('shutter', tPh, -16);
  }
  // 2 — every thirty seconds she checks
  {
    const t = at('Et'); const tTr = at('trente');
    shot(t, (T, lt) => S.bgCircle('#3B4A8C') + S.wallClock(Math.floor(lt * 3) % 12, Math.floor(lt * 180) % 60, 540, 520, 160) +
      S.pop(T, tTr, 540, 790, 1, S.badge('30 s', { bg: '#F2652B', size: 64 })) +
      S.head(lea, T, { x: 430, y: 1530, s: 0.95, emo: 'anxious', r: Math.floor(lt * 2.5) % 2 ? -8 : 8 }) +
      S.G(780, 1500, 0.65, Math.floor(lt * 2.5) % 2 ? 10 : -6, S.phone(0.6)));
    fx('tick', t, -18, 2.6);
  }
  // 3 — one like, two likes, ten likes
  {
    const t = at('Un'); const t1 = at('like'); const t2 = at('deux'); const t10 = at('dix');
    shot(t, (T) => {
      const n = T >= t10 ? 10 : T >= t2 ? 2 : T >= t1 ? 1 : 0;
      const last = T >= t10 ? t10 : T >= t2 ? t2 : t1;
      return S.bgCircle('#4A2E7A') + S.G(540, 900, 1, 0, phoneBig(S.G(0, -40, 1.2, 0, S.photoCard(n)))) +
        (n ? S.pop(T, last, 760, 480, 1.3, S.heart() + S.txt(0, 18, String(n), 40, '#FFFFFF', { noStroke: true })) : '');
    }, { punches: [{ t: t1, amt: 0.03 }, { t: t2, amt: 0.04 }, { t: t10, amt: 0.07 }] });
    fx('ding', t1, -20); fx('ding', t2, -18); fx('ding', t10, -16);
  }
  // 4 — a little jolt of pleasure each time
  {
    const t = at('Et'); const tDe = at('décharge');
    shot(t, (T) => S.sunburst('#4A2E7A', T) +
      S.G(540, 880 - Math.abs(S.wob(T, 50, 1.4)), S.popScale(T - t), 0, S.brain(T, { x: 0, y: 0, s: 1.5, emo: 'happy', color: NB, bob: false })) +
      S.pop(T, tDe, 210, 620, 1, S.bolt(), S.vib(T, 8)) + S.pop(T, tDe + 0.15, 870, 660, 1, S.bolt(), 10 + S.vib(T + 1, 8)) +
      S.pop(T, tDe + 0.3, 250, 1060, 1, S.sparkle()) + S.pop(T, tDe + 0.4, 840, 1080, 1, S.sparkle()));
    fx('pop', t, -20); fx('zap', tDe, -22); fx('sparkle', tDe + 0.3, -20);
  }
  // 5 — it's not in her head… well, actually it is
  {
    const t = at('Ce'); const tJu = at('justement');
    shot(t, (T) => S.bgCircle('#2E3A6E', { light: 0.1 }) + S.head(lea, T, { x: 600, y: 1400, s: 1.3, emo: T >= tJu ? 'happy' : 'neutral' }) +
      S.pop(T, t + 0.2, 400, 720, 1, S.thoughtBubble(T >= tJu ? S.brain(T, { x: 0, y: 20, s: 0.55, emo: 'happy', color: NB }) : S.question('#FFD23F', 220))),
      { punches: [{ t: tJu, amt: 0.05 }] });
    fx('pop', t + 0.2, -20); fx('boing', tJu, -18);
  }
  // 6 — researchers at UCLA
  {
    const t = at('Des'); const tU = at('UCLA');
    shot(t, (T) => S.lab(T) + S.char(iris, T, { x: 540, y: 1450, s: 1.5, emo: 'happy', pose: 'wave', seed: 3 }) +
      S.pop(T, tU, 540, 560, 1, S.banner('UCLA', { size: 80 })) +
      S.pop(T, t + 0.4, 880, 430, 0.9, S.sparkle()) + S.pop(T, t + 0.6, 200, 520, 0.8, S.sparkle()), { z0: 1.0, z1: 1.05 });
    fx('pop', t, -22); fx('ding', tU, -18);
  }
  // 7 — teens in an MRI looking at photos on a fake photo app
  {
    const t = at('ont'); const tPh = at('photos'); const tFa = at('faux');
    shot(t, (T) => {
      let grid = '';
      if (T >= tPh) for (let i = 0; i < 6; i++) grid += S.G(-150 + (i % 3) * 150, -70 + Math.floor(i / 3) * 170, 0.42, 0, S.photoCard([12, 340, 5, 89, 1200, 7][i], { kind: i === 4 ? 'danger' : 'sun' }));
      return S.lab(T) + S.G(540, 1050, 0.9, 0, S.mri(S.head(lea, T, { x: -60, y: 20, s: 0.55, emo: 'neutral' }))) +
        (T >= tPh ? S.G(540, 430, S.popScale(T - tPh), 0, S.P('#2B2B33', 'M-260 -230 H260 V230 H-260 Z', 'stroke-width="10"') + `<rect x="-240" y="-210" width="480" height="420" fill="#F4F6F8"/>` + grid) : '') +
        S.pop(T, tFa, 820, 230, 1, S.badge('FAUX', { bg: '#E5484D', size: 50 }), -8);
    }, { z0: 1.0, z1: 1.06 });
    fx('ding', t, -22); fx('pop', tPh, -18); fx('pop', tFa, -20);
  }
  // 8 — when their photo got lots of likes
  {
    const t = at('Quand'); const tBe = at('beaucoup');
    shot(t, (T) => {
      const n = T < tBe ? 3 : Math.min(1200, Math.round(3 + Math.pow(S.clamp((T - tBe) / 1.0), 2) * 1197));
      let hearts = '';
      if (T >= tBe) for (let i = 0; i < 10; i++) { const k = ((T - tBe) * 0.9 + i / 10) % 1; hearts += S.G(100 + i * 95, -80 + k * 1500, 0.8, S.wob(T + i, 15, 1), S.heart()); }
      return S.bgCircle('#7A1F3D', { light: 0.12 }) + hearts + S.G(540, 830, 1.9, 0, S.photoCard(n.toLocaleString('fr-FR')));
    });
    fx('pop', tBe, -20); fx('ding', tBe + 0.3, -22); fx('ding', tBe + 0.6, -20);
  }
  // 9 — the nucleus accumbens lights up
  {
    const t = at('le'); const tNo = at('noyau'); const tAl = at("s'allumait");
    shot(t, (T) => {
      const glow = T >= tNo ? 0.5 + 0.5 * Math.sin(T * 8) : 0;
      return S.bgCircle('#2A2350', { light: 0.12 }) +
        (glow ? `<circle cx="540" cy="800" r="${(T >= tAl ? 420 : 340) + 30 * glow}" fill="#FFE45C" opacity="${(0.18 + 0.15 * glow).toFixed(2)}"/>` : '') +
        S.brain(T, { x: 540, y: 820, s: 1.7, emo: T >= tAl ? 'happy' : 'neutral', color: NB }) +
        (glow ? `<circle cx="540" cy="640" r="${(T >= tAl ? 46 : 30) + 10 * glow}" fill="#FFE45C" stroke="#1E2B2B" stroke-width="6" opacity="${(0.75 + 0.25 * glow).toFixed(2)}"/>` : '') +
        S.pop(T, tNo + 0.1, 540, 360, 1, S.badge('noyau accumbens', { bg: '#F2A93B', size: 54 }));
    }, { punches: [{ t: tAl, amt: 0.07 }] });
    fx('sparkle', tNo, -20); fx('slide_up', tAl, -18);
  }
  // 10 — same circuit as chocolate or winning money
  {
    const t = at('même') - 0.18; const tCh = at('chocolat'); const tAr = at("l'argent");
    shot(t, (T) => S.bgCircle('#3B4A8C') + S.brain(T, { x: 540, y: 700, s: 1.1, emo: 'happy', color: NB }) +
      S.pop(T, tCh, 250, 1000, 0.9, S.chocolate(), -8) + S.pop(T, tAr, 830, 1000, 1, S.bills()) +
      (T >= tCh ? S.G(370, 860, 0.5, -45, S.arrow(200)) : '') + (T >= tAr ? S.G(710, 860, 0.5, -135, S.arrow(200)) : ''));
    fx('pop', tCh, -18); fx('cash', tAr, -20);
  }
  // 11 — teens liked a photo more easily if it already had lots of likes
  {
    const t = at('Et'); const tDe = at('déjà');
    shot(t, (T) => {
      const k = S.easeInOut((T - tDe) / 0.5);
      const pick = Math.max(0, k);
      return S.bgCircle('#E7E3F7', { light: 0.4 }) +
        S.pop(T, t + 0.05, 290, 780, 1.1, S.photoCard('3')) +
        S.pop(T, t + 0.25, 790, 780, 1.1 * (1 + 0.15 * pick), S.photoCard('1 200')) +
        (T >= t + 0.6 ? S.G(S.lerp(540, 760, pick), S.lerp(1250, 1000, pick), 1, -10, S.finger()) : '');
    });
    fx('pop', t + 0.05, -20); fx('pop', t + 0.25, -20); fx('ding', tDe + 0.4, -18);
  }
  // 12 — even when it showed something risky
  {
    const t = at('Même'); const tRi = at('risqué');
    shot(t, (T) => S.bgCircle('#7A1F3D', { light: 0.12 }) + S.G(540, 820, 1.9, 0, S.photoCard(T >= tRi + 0.2 ? '1 201' : '1 200', { kind: 'danger' })) +
      S.pop(T, tRi + 0.2, 300, 1100, 1.4, S.heart()), { shakes: [{ t: tRi, dur: 0.4, amp: 14 }] });
    fx('buzz', tRi, -22); fx('pop', tRi + 0.2, -18);
  }
  // 13 — you never know when the likes will drop
  {
    const t = at('Le'); const tJa = at('jamais');
    shot(t, (T) => S.bgCircle('#4A2E7A') + S.G(540, 860, 0.8, S.wob(T, 3, 1.2), phoneBig(S.G(0, -40, 1.2, 0, S.photoCard('?')))) +
      [[200, 420], [880, 520], [170, 1120], [900, 1180]].map(([x, y], i) => S.pop(T, tJa + i * 0.18, x, y, 0.7, S.question('#FFD23F', 220), S.wob(T + i, 10, 1.5))).join(''));
    [0, 1, 2, 3].forEach(i => fx('pop', tJa + i * 0.18, -22));
  }
  // 14 — exactly what makes a slot machine addictive
  {
    const t = at('Et'); const tAd = at('addictive');
    shot(t, (T) => S.sunburst('#232A5C', T) + S.G(540, 860, 1.25, 0, S.slotMachine(T, tAd - 0.5)) +
      (T >= tAd ? [0, 1, 2, 3, 4, 5].map(i => { const k = S.clamp((T - tAd) / 1.0); return S.G(540 + (i - 2.5) * 130 * k, 1300 + k * 200 - Math.sin(k * Math.PI) * 300, 1, k * 300, S.coin()); }).join('') : ''),
      { punches: [{ t: tAd, amt: 0.07 }] });
    fx('tick', t, -24, 2.0); fx('cash', tAd, -16);
  }
  // 15 — next time your phone buzzes
  {
    const t = at('Alors'); const tVi = at('vibre');
    shot(t, (T) => S.bedroom(T) + S.sittingInBed(lea, T, { x: 460, y: 1330, s: 1.4, emo: T >= tVi ? 'shock' : 'bored', blanket: '#F27C8A' }) +
      S.P('#9C5B33', 'M800 1180 H1000 V1460 H800 Z') + S.G(900 + (T >= tVi ? S.vib(T, 12) : 0), 1110, 0.5, 90 + (T >= tVi ? S.vib(T + 2, 8) : 0), S.phone(T >= tVi ? 1 : 0)),
      { z0: 1.0, z1: 1.08, cy: 1000 });
    fx('buzz', tVi, -16);
  }
  // 16 — ask yourself who controls whom
  {
    const t = at('demande-toi'); const tCo = at('contrôle');
    shot(t, (T) => {
      const sw = S.wob(T, 10, 0.9);
      const pose = { x: 540, y: 1450, s: 1.25, pose: 'cheer' };
      const [lx, ly] = S.hand(lea, pose, 'L'), [rx, ry] = S.hand(lea, pose, 'R');
      const cy = 600;
      const str = (x1, y1, x2, y2) => `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="#F4F1EA" stroke-width="5"/>`;
      return S.bgCircle('#2A2350', { light: 0.12 }) +
        S.G(540, 280, 0.7, sw * 0.5, S.phoneFace(T)) + S.G(540, cy, 1, sw * 0.4, S.puppetCross()) +
        str(540 - 180, cy, lx, ly + sw) + str(540 + 180, cy, rx, ry - sw) + str(540, cy + 120, 540, pose.y - 450 * 1.25) +
        S.char(lea, T, { ...pose, emo: 'bored', extra: '' }) +
        S.pop(T, tCo, 850, 1040, 0.9, S.sparkle());
    }, { punches: [{ t: tCo, amt: 0.06 }] });
    fx('slide_down', t, -20); fx('pop', tCo, -18);
  }

  return {
    shots, sfx,
    keywords: ['trente', 'dix', 'plaisir', 'justement', 'UCLA', 'IRM', 'accumbens', 'chocolat', "l'argent", 'déjà', 'risqué', 'jamais', 'machine', 'vibre', 'contrôle'],
  };
};
