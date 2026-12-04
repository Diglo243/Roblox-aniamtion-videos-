// « Pourquoi tu fais des bêtises quand tes potes regardent » — 2D shot-by-shot direction (see SCRIPT_TOURNAGE.md)
'use strict';
module.exports = ({ S, cast, mascot, at }) => {
  const { yanis, karim, iris } = cast;
  // the two friends: original variants of the cast style
  const pote1 = { ...yanis, skin: '#F3C9A8', hair: { style: 'short_dad', color: '#6B3E22' }, outfit: { type: 'hoodie', color: '#E5484D', strings: '#fff' }, pants: { color: '#3D5A99' }, shoes: { color: '#FFFFFF' } };
  const pote2 = { ...yanis, skin: '#C98B5E', hair: { style: 'messy', color: '#2A1E1A' }, outfit: { type: 'hoodie', color: '#7B5CD6', strings: '#fff' }, pants: { color: '#2B2B33' }, shoes: { color: '#3DDC84' } };
  const shots = [], sfx = [];
  const SFX_LOW = -10; // effects stay well under the voice-over
  const fx = (name, t, gain = -20, dur) => sfx.push({ name, t, gain: gain + SFX_LOW, ...(dur ? { dur } : {}) });
  const shot = (t0, draw, cam) => shots.push({ t0, draw, cam });
  const helmet = S.bikeHelmet(), shades = S.sunglasses();

  // 1 — alone, Yanis is the most careful boy in the world
  {
    const t = at('Seul', { from: 0 }); const tPru = at('prudent');
    shot(t, (T) => S.street(T) + S.G(880, 900, 1, 0, S.trafficLight('red', 0.9)) +
      S.char(yanis, T, { x: 460, y: 1460, s: 1.45, emo: 'happy', extra: helmet }) +
      S.pop(T, tPru, 460, 640 + S.wob(T, 6, 1), 1, S.halo()),
      { z0: 1.15, z1: 1.0, ease: 'pop', cy: 950 });
    fx('pop', t, -18); fx('sparkle', tPru, -20);
  }
  // 2 — but as soon as his friends are watching
  {
    const t = at('Mais'); const tPot = at('potes');
    shot(t, (T) => S.street(T) +
      S.char(yanis, T, { x: 540, y: 1460, s: 1.3, emo: 'neutral', extra: helmet }) + S.G(540, 730, 1, 0, S.halo()) +
      (T >= tPot ? S.G(220, 1460, S.popScale(T - tPot), 0, S.char(pote1, T, { x: 0, y: 0, s: 1.2, emo: 'bored', seed: 2 })) : '') +
      (T >= tPot + 0.25 ? S.G(860, 1460, S.popScale(T - tPot - 0.25), 0, S.char(pote2, T, { x: 0, y: 0, s: 1.2, emo: 'bored', seed: 3 })) : ''));
    fx('pop', tPot, -18); fx('pop', tPot + 0.25, -18);
  }
  // 3 — he becomes someone else
  {
    const t = at('il');
    shot(t, (T, lt) => {
      const k = S.clamp(lt / 0.7);
      return S.street(T) +
        S.char(pote1, T, { x: 200, y: 1460, s: 1.15, emo: 'happy', seed: 2 }) + S.char(pote2, T, { x: 880, y: 1460, s: 1.15, emo: 'happy', pose: 'cheer', seed: 3 }) +
        S.char(yanis, T, { x: 540, y: 1460, s: 1.4, emo: 'happy', pose: 'cheer', extra: shades }) +
        (k < 1 ? S.G(540 + 80 * k, 640 + 920 * k * k, 1, 200 * k, S.halo()) : S.G(620, 1560, 1, 0, S.halo().replace(/#FFD23F/, '#C9A400')));
    }, { punches: [{ t: t + 0.05, amt: 0.07 }] });
    fx('slide_down', t, -18); fx('impact', t + 0.7, -22);
  }
  // 4 — the psychologist from Temple University
  {
    const t = at('Le'); const tTem = at('Temple');
    shot(t, (T) => S.lab(T) + S.char(iris, T, { x: 540, y: 1450, s: 1.5, emo: 'happy', pose: 'wave', seed: 3 }) +
      S.pop(T, tTem, 540, 560, 1, S.banner('TEMPLE UNIVERSITY', { size: 62 })) +
      S.pop(T, t + 0.4, 880, 430, 0.9, S.sparkle()) + S.pop(T, t + 0.6, 200, 520, 0.8, S.sparkle()), { z0: 1.0, z1: 1.05 });
    fx('pop', t, -22); fx('ding', tTem, -18);
  }
  // 5 — a driving game
  {
    const t = at('a'); const tJeu = at('jeu');
    shot(t, (T) => S.bgCircle('#3B4A8C') + S.pop(T, t + 0.05, 540, 700, 1.15, S.gameScreen(T)) +
      S.head(yanis, T, { x: 540, y: 1520, s: 0.95, emo: 'happy' }) + S.pop(T, tJeu, 830, 1000, 1, S.badge('JEU', { bg: '#3DDC84', size: 60 })), { z0: 1.0, z1: 1.06 });
    fx('pop', t + 0.05, -20); fx('engine', tJeu, -28, 1.8);
  }
  // 6 — alone, they braked at the amber light
  {
    const t = at('Seuls'); const tOr = at('orange');
    shot(t, (T) => S.bgCircle('#2E3A6E', { light: 0.1 }) + S.G(330, 760, 1, 0, S.trafficLight(T >= tOr ? 'orange' : 'green', 1.05)) +
      S.head(yanis, T, { x: 760, y: 740, s: 1.0, emo: 'neutral' }) + S.pop(T, tOr + 0.15, 760, 1010, 1, S.badge('STOP', { bg: '#E5484D', size: 64 })),
      { punches: [{ t: tOr, amt: 0.06 }] });
    fx('ding', tOr, -18);
  }
  // 7 — but with their friends watching
  {
    const t = at('Mais');
    shot(t, (T) => S.bgCircle('#4A2E7A') + S.head(yanis, T, { x: 540, y: 900, s: 1.25, emo: 'anxious' }) +
      S.pop(T, t + 0.1, 230, 700, 1, S.head(pote1, T, { x: 0, y: 0, s: 0.8, emo: 'happy', seed: 2 })) +
      S.pop(T, t + 0.3, 850, 700, 1, S.head(pote2, T, { x: 0, y: 0, s: 0.8, emo: 'happy', seed: 3 })) +
      S.pop(T, t + 0.6, 250, 420, 1, S.bubble('Vas-y !', { size: 56, tail: 'bl' })) + S.pop(T, t + 0.9, 830, 420, 1, S.bubble('Fonce !', { size: 56, tail: 'br' })));
    fx('pop', t + 0.1, -20); fx('pop', t + 0.3, -20); fx('pop', t + 0.6, -20); fx('pop', t + 0.9, -20);
  }
  // 8 — 50 % more risks
  {
    const t = at('ils'); const tCin = at('cinquante'); const tRis = at('risques');
    shot(t, (T) => S.bgCircle('#7A1F3D', { light: 0.12 }) + S.pop(T, tCin, 400, 760, 1, S.bigText('+50 %', 200)) +
      S.G(860, 680, 1, 0, S.gauge(0.3 + 0.65 * S.easeOut((T - tRis) / 0.8))),
      { shakes: [{ t: tCin, dur: 0.35, amp: 14 }] });
    fx('impact', tCin, -15); fx('slide_up', tRis, -18);
  }
  // 9 — adults: no difference
  {
    const t = at('Chez'); const tAuc = at('Aucune');
    shot(t, (T) => S.bgCircle('#E7E3F7', { light: 0.4 }) + S.pop(T, t, 280, 700, 0.8, S.gauge(0.35, 'SEUL')) +
      S.pop(T, t + 0.2, 800, 700, 0.8, S.gauge(0.35, 'AMIS')) + S.pop(T, tAuc, 540, 700, 1, S.equals()) +
      S.head(karim, T, { x: 540, y: 1520, s: 0.95, emo: 'bored' }));
    fx('pop', t, -20); fx('pop', t + 0.2, -20); fx('boing', tAuc, -18);
  }
  // 10 — in the MRI
  {
    const t = at('À');
    shot(t, (T) => S.lab(T) + S.G(540, 900, 1, 0, S.mri(S.head(yanis, T, { x: -60, y: 20, s: 0.55, emo: 'neutral' }))),
      { z0: 1.0, z1: 1.1, cy: 900 });
    fx('ding', t, -22);
  }
  // 11 — with friends, the reward circuit lights up
  {
    const t = at('avec'); const tRec = at('récompense');
    shot(t, (T) => {
      let coins = '';
      if (T >= tRec) for (let i = 0; i < 9; i++) { const k = ((T - tRec) * 0.7 + i / 9) % 1; coins += S.G(140 + i * 100, -60 + k * 1500, 1, k * 200, S.coin()); }
      const glow = T >= tRec ? 0.5 + 0.5 * Math.sin(T * 8) : 0;
      return S.bgCircle('#2A2350', { light: 0.12 }) + coins +
        (glow ? `<circle cx="540" cy="860" r="${330 + 30 * glow}" fill="#FFE45C" opacity="${(0.25 + 0.2 * glow).toFixed(2)}"/>` : '') +
        S.brain(T, { x: 540, y: 880, s: 1.6, emo: T >= tRec ? 'happy' : 'neutral', color: mascot.color });
    }, { punches: [{ t: tRec, amt: 0.06 }] });
    fx('sparkle', tRec, -20); fx('cash', tRec + 0.3, -24);
  }
  // 12 — the brain's brake isn't finished
  {
    const t = at('Et'); const tCor = at('cortex');
    shot(t, (T) => S.bgCircle('#3B4A8C') + S.brain(T, { x: 540, y: 760, s: 1.3, emo: 'anxious', color: mascot.color }) +
      S.pop(T, t + 0.1, 540, 500, 1, S.hardHat()) +
      S.pop(T, tCor, 540, 1020, 0.9, S.worksSign()) + S.pop(T, tCor + 0.3, 230, 1060, 1, S.cone()) + S.pop(T, tCor + 0.45, 850, 1060, 1, S.cone()));
    fx('pop', t + 0.1, -20); fx('knock', tCor, -24); fx('pop', tCor + 0.3, -22); fx('pop', tCor + 0.45, -22);
  }
  // 13 — it matures until about 25
  {
    const t = at('il'); const tVin = at('vingt-cinq');
    shot(t, (T, lt) => S.bgCircle('#2E3A6E', { light: 0.1 }) + S.G(540, 760, 1, 0, S.loadingBar(S.clamp(lt / 2.0) * 0.92)) +
      S.pop(T, tVin, 540, 480, 1, S.badge('25 ANS', { bg: '#F2652B', size: 80 })) +
      S.brain(T, { x: 540, y: 1520, s: 0.7, emo: 'happy', color: mascot.color }));
    fx('slide_up', t, -22); fx('ding', tVin, -18);
  }
  // 14 — next time someone says "t'es pas cap"
  {
    const t = at('Donc'); const tCap = at('cap');
    shot(t, (T) => S.street(T) +
      S.char(pote1, T, { x: 210, y: 1460, s: 1.2, emo: 'happy', pose: 'point', seed: 2 }) +
      S.char(pote2, T, { x: 870, y: 1460, s: 1.2, emo: 'happy', pose: 'point', flip: true, seed: 3 }) +
      S.char(yanis, T, { x: 540, y: 1460, s: 1.3, emo: 'anxious' }) +
      S.pop(T, tCap - 0.4, 400, 460, 1, S.bubble("T'es pas cap !", { size: 60 })),
      { punches: [{ t: tCap, amt: 0.06 }] });
    fx('pop', tCap - 0.4, -18);
  }
  // 15 — it's your brain they're testing
  {
    const t = at('souviens-toi');
    shot(t, (T) => S.street(T) + S.char(yanis, T, { x: 540, y: 1460, s: 1.45, emo: 'happy', pose: 'think', extra: helmet }) +
      S.pop(T, t + 0.3, 540, 340, 1, S.brain(T, { x: 0, y: 0, s: 0.75, emo: 'happy', color: mascot.color })) +
      S.pop(T, t + 0.5, 250, 420, 1, S.sparkle()) + S.pop(T, t + 0.65, 830, 400, 0.8, S.sparkle()),
      { z0: 1.0, z1: 1.08, cy: 850 });
    fx('whoosh', t, -22); fx('sparkle', t + 0.3, -20);
  }

  return {
    shots, sfx,
    keywords: ['prudent', 'potes', 'Temple', 'conduite', 'orange', 'cinquante', 'adultes', "l'IRM", 'récompense', 'cortex', 'vingt-cinq', 'cap', 'cerveau'],
  };
};
