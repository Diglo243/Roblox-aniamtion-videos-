// « L'éléphant et la corde » — mise en scène, phrase par phrase, calée sur la voix off.
// Every clause triggers a visible change on the single theatre stage (see fable2d/STYLE.md).
export default function direct(D) {
  const at = (w, n) => D.at(w, n), end = (w, n) => D.end(w, n);
  const F = D.FLOOR;
  D.captions({ size: 70, y: 300, maxW: 820 });

  // ══════════════ PART 1 — the circus ══════════════
  D.stage(0, 'circus');
  D.camTo(0, 0.01, { zoom: 1.32, cx: 420, cy: 1230 }, 'linear');
  D.camTo(0.01, at('tire'), { zoom: 1.2, cx: 430, cy: 1180 }, 'sine');

  const STAKE_X = 200;
  const el = D.actor('el', 'elephant', { x: -260, s: 0.78, age: 0, expr: 'happy', z: 2 });
  const tr = D.actor('trainer', 'human', { x: -420, color: '#C8443A', hat: 'top', belt: '#2a2a2a', z: 3 });
  const stake = D.actor('stake', 'stake', { x: STAKE_X, z: 1 });
  const rope = D.actor('rope', 'rope', { from: { id: 'el', anchor: 'backFoot' }, to: { id: 'stake', anchor: 'knot' }, tension: 0, z: 4 });

  // « Quand un éléphant est encore bébé »  → the baby trots in, the trainer follows
  el.walk(0, at('bébé') + 0.2, 470, { speed: 1.3 });
  D.fx('particles', at('bébé'), at('bébé') + 1.4, { follow: 'el', anchor: 'head', kind: 'heart', n: 3, spread: 90, dy: -20, silent: true });
  tr.walk(0.3, at('on'), 90);
  // « on l'attache à un petit piquet »  → trainer hammers a stake into the sand
  tr.act(at('on'), end('piquet,'), 'hammer');
  stake.enter(at("l'attache") + 0.15, 'pop', 0.35);
  for (const k of [0, 0.45, 0.9]) D.sfx(at("l'attache") + 0.2 + k, 'knock', -22);
  D.fx('dust', at("l'attache") + 0.2, at("l'attache") + 1.2, { at: [STAKE_X, F], seed: 'st1', silent: true });
  D.fx('ring', at('petit'), at('avec') + 0.3, { at: [STAKE_X, F - 40], r: 75, color: '#FFC531' });
  // « avec une simple corde »  → rope appears, the baby looks back at it, puzzled
  rope.enter(at('simple') - 0.1, 'fade', 0.4);
  el.look(at('simple'), -1, 0.4).expr(at('simple'), 'neutral');
  D.fx('mark', at('corde.'), at('corde.') + 1.0, { follow: 'el', anchor: 'head', text: '?', dy: -40 });
  tr.walk(end('corde.') - 0.2, at('tire') + 1.5, -200);

  // « Il tire de toutes ses forces pour se libérer »
  const pull1 = [at('tire') - 0.1, end('libérer.')];
  el.look(pull1[0], 0.6, 0).expr(pull1[0], 'effort').act(pull1[0], pull1[1], 'pull');
  rope.to(pull1[0], pull1[0] + 0.25, { tension: 1 });
  D.fx('sweat', at('toutes'), pull1[1], { follow: 'el', anchor: 'head', dy: 10, silent: true });
  D.fx('effort', at('toutes'), pull1[1], { follow: 'el', anchor: 'eye', silent: true });
  D.camTo(at('tire'), end('libérer.'), { zoom: 1.28, cx: 380, cy: 1180 });
  D.shake(at('forces') - 0.1, at('forces') + 0.4, 6);
  // breath
  rope.to(pull1[1], pull1[1] + 0.3, { tension: 0.2 });
  el.expr(pull1[1], 'tired');
  // « Il tire encore. »
  const pull2 = [at('tire', 2) - 0.1, end('encore', 2) + 0.1];
  el.act(pull2[0], pull2[1], 'pull').expr(pull2[0], 'effort');
  rope.to(pull2[0], pull2[0] + 0.2, { tension: 1 }).to(pull2[1], pull2[1] + 0.3, { tension: 0.25 });
  D.fx('dust', pull2[0] + 0.2, pull2[0] + 1.0, { follow: 'el', anchor: 'frontFoot', seed: 'p2', silent: true });
  el.expr(pull2[1], 'tired');
  // « Et encore. »  → biggest effort, the stake does not even flinch
  const pull3 = [at('et') - 0.1, end('encore', 3) + 0.4];
  el.act(pull3[0], pull3[1], 'pull').expr(pull3[0], 'effort');
  rope.to(pull3[0], pull3[0] + 0.2, { tension: 1 });
  D.fx('dust', pull3[0] + 0.1, pull3[0] + 1.1, { follow: 'el', anchor: 'frontFoot', seed: 'p3', n: 14, silent: true });
  D.fx('sweat', pull3[0], pull3[1], { follow: 'el', anchor: 'head', dy: 10, silent: true });
  D.shake(pull3[0], pull3[1], 9);
  D.camTo(pull3[0], pull3[1], { zoom: 1.4, cx: 360, cy: 1220 });

  // « Mais il est trop petit. »  → he stumbles back, exhausted
  el.act(at('mais') - 0.1, at('mais') + 1.2, 'stumble').expr(at('mais'), 'scared');
  rope.to(at('mais') - 0.1, at('mais') + 0.2, { tension: 0.1 });
  D.sfx(at('mais'), 'boom', -30);
  D.camTo(at('mais'), at('trop'), { zoom: 1.12, cx: 430, cy: 1150 });
  D.fx('words', at('trop'), at('le') - 0.1, { follow: 'el', anchor: 'top', dy: -70, text: 'trop petit…', size: 46, color: '#ffffff' });
  el.expr(at('petit', 2), 'sad');
  // « Le piquet ne bouge pas. »  → close on the stake: perfectly still
  D.camTo(at('le') - 0.2, at('ne'), { zoom: 1.75, cx: STAKE_X + 60, cy: F - 170 });
  D.fx('ring', at('ne'), at('alors') - 0.1, { at: [STAKE_X, F - 40], r: 70, color: '#E8423A' });
  D.fx('check', at('bouge'), at('alors') - 0.1, { at: [STAKE_X + 95, F - 170], size: 30, silent: true });
  // « Alors un jour, il arrête d'essayer. »  → he lies down, the light drops
  D.camTo(at('alors'), at('jour,'), { zoom: 1.12, cx: 430, cy: 1150 });
  el.act(at('arrête') - 0.2, at('les') + 0.5, 'lie').expr(at('arrête'), 'sad');
  D.tint(at('arrête'), at('les') + 0.4, '#0b1430', 0.35, 0.6, 0.4);
  D.fx('words', at('arrête'), at('les'), { follow: 'el', anchor: 'top', dy: -60, text: '…', size: 70, silent: true });

  // « Les années passent. L'éléphant grandit. »  → year counter, day/night flicker, he grows
  const y0 = at('les');
  D.fx('counter', y0, at('il', 5) - 0.2, { at: [540, 960], text: '1 AN', steps: [[0, '1 AN'], [0.55, '3 ANS'], [1.1, '5 ANS'], [1.7, '8 ANS'], [2.3, '10 ANS']], size: 96 });
  for (let i = 0; i < 4; i++) D.tint(y0 + i * 0.55, y0 + i * 0.55 + 0.28, '#0a1030', 0.35, 0.1, 0.12);
  D.camTo(y0, at('énorme.'), { zoom: 1.0, cx: 540, cy: 960 });
  el.expr(y0 + 0.4, 'neutral');
  el.to(at('grandit.') - 0.8, end('grandit.') + 0.4, { age: 1, s: 0.98, x: 480 }, 'inOut');
  D.fx('particles', at('grandit.') - 0.6, end('grandit.') + 0.5, { follow: 'el', anchor: 'center', kind: 'spark', n: 8, spread: 360, rise: 220, silent: true });
  D.sfx(at('grandit.') - 0.6, 'riser', -26);
  // « Il devient énorme. »  → one last growth burst, trunk raised proudly
  el.to(at('énorme.'), at('énorme.') + 0.35, { s: 1.12 }, 'outBig');
  D.shake(at('énorme.'), at('énorme.') + 0.5, 10); D.sfx(at('énorme.'), 'boom', -24);
  el.act(at('énorme.'), at('il', 6) - 0.1, 'raise').expr(at('énorme.'), 'happy');

  // « Il pourrait arracher un arbre avec sa trompe. »  → he actually does it
  const tree = D.actor('tree', 'tree', { x: 930, s: 0.82, z: 5, attach: { id: 'el', anchor: 'trunk', dy: 100 }, att: 0 });
  tree.enter(at('il', 6), 'pop', 0.35);
  el.act(at('arracher') - 0.3, end('trompe.') + 0.2, 'lift').expr(at('arracher'), 'determined');
  tree.to(at('arracher'), at('arbre'), { att: 1, roots: 1 }, 'back');
  D.fx('dust', at('arracher'), at('arracher') + 1.0, { at: [930, F], seed: 'tr', n: 14, spread: 1.5, silent: true });
  D.sfx(at('arracher'), 'crack', -22); D.shake(at('arracher'), at('arracher') + 0.5, 8);
  D.fx('impact', at('arbre') - 0.1, at('arbre') + 0.7, { at: [880, 760], text: 'HOP', size: 80, gain: -30 });
  tree.exit(end('trompe.') + 0.15, 'pop', 0.3);
  D.fx('dust', end('trompe.') + 0.15, end('trompe.') + 0.9, { follow: 'el', anchor: 'trunk', seed: 'poof', color: '#ffffff', n: 12, silent: true });

  // « Mais il est toujours attaché au même petit piquet, avec la même petite corde. »
  el.expr(at('mais', 2), 'neutral').look(at('mais', 2), -1, 0.5);
  D.camTo(at('mais', 2), at('même'), { zoom: 1.6, cx: STAKE_X + 120, cy: F - 200 });
  D.fx('ring', at('même'), at('avec', 3), { at: [STAKE_X, F - 40], r: 72, color: '#E8423A' });
  D.fx('label', at('petit', 3), end('corde.', 2), { at: [STAKE_X + 10, F - 260], text: 'LE MÊME PIQUET', size: 30 });
  D.fx('ring', at('même', 2), end('corde.', 2), { at: [STAKE_X + 85, F - 45], r: 40, sx: 2.6, color: '#FFC531' });
  D.fx('label', at('petite'), end('corde.', 2), { at: [STAKE_X + 120, F - 330], text: 'LA MÊME CORDE', size: 30 });
  D.camTo(end('corde.', 2) - 0.3, at('homme'), { zoom: 1.0, cx: 540, cy: 960 });
  el.look(end('corde.', 2), 0, 0);

  // « Un jour, un homme passe et demande au dresseur : »
  const man = D.actor('man', 'human', { x: 1240, color: '#3C78C8', hat: 'cap', hatColor: '#E3A23B', z: 6 });
  man.walk(at('un', 5) - 0.3, at('demande') - 0.1, 930);
  tr.set(at('un', 5), { x: -150 }); tr.walk(at('un', 5), at('dresseur') + 0.2, 70);
  man.look(at('demande'), 0.4, -0.3).talk(at('demande'), end('dresseur')).act(at('demande'), end('dresseur'), 'talk');
  // « Pourquoi il ne s'échappe pas ? »
  man.act(at('pourquoi') - 0.1, end('pas', 2), 'point').talk(at('pourquoi'), end('pas', 2)).expr(at('pourquoi'), 'surprised');
  D.fx('bubble', at('pourquoi'), at('le', 2) + 0.2, { follow: 'man', anchor: 'top', dy: -90, dx: -40, text: '?', tail: 1, size: 56 });
  tr.face(at('pourquoi'), 1);
  // « Le dresseur sourit : »
  tr.expr(at('sourit'), 'happy'); man.expr(at('sourit'), 'neutral');
  D.camTo(at('le', 2), at('sourit'), { zoom: 1.25, cx: 330, cy: 1150 });
  // « Parce qu'il a essayé quand il était petit. »  → memory bubble: the baby pulling
  tr.talk(at('parce'), end('petit', 4)).act(at('parce'), end('impossible.'), 'talk');
  D.mini('babyPull', (ctx, lt, R) => {
    ctx.save(); ctx.translate(30, 70);
    ctx.strokeStyle = '#8a7350'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-92, -14); ctx.lineTo(-30, -10); ctx.stroke();
    R.drawActor(ctx, 'stake', { x: -100, s: 0.5 }, 'idle', lt);
    R.drawActor(ctx, 'elephant', { x: 10, s: 0.42, age: 0, expr: 'effort' }, 'pull', lt, lt);
    ctx.restore();
  });
  D.camTo(at('parce') - 0.2, at('essayé'), { zoom: 1.05, cx: 520, cy: 1000 });
  D.fx('thought', at('essayé') - 0.2, end('petit', 4) + 0.5, { follow: 'el', anchor: 'top', dy: -190, w: 320, h: 220, content: 'babyPull', tint: 'rgba(240,215,160,0.55)', tail: -1 });
  el.expr(at('essayé'), 'sad');
  // « Et il est convaincu que c'est toujours impossible. »
  D.fx('thought', at('convaincu') - 0.2, at('ce') - 0.1, { follow: 'el', anchor: 'top', dy: -190, w: 380, h: 200, text: 'IMPOSSIBLE', color: '#D8322C', size: 50, tail: -1 });
  D.fx('cross', at('impossible.'), at('ce') - 0.1, { follow: 'el', anchor: 'top', dy: -190, size: 70, silent: true });
  tr.expr(end('impossible.'), 'neutral');

  // « Ce n'est pas la corde qui le retient. C'est son souvenir. »
  D.camTo(at('ce') - 0.2, at('corde', 3), { zoom: 1.6, cx: STAKE_X + 140, cy: F - 220 });
  D.fx('ring', at('corde', 3), at("c'est", 2) - 0.05, { at: [STAKE_X + 85, F - 45], r: 40, sx: 2.6, color: '#ffffff' });
  D.fx('cross', at('retient.') - 0.1, at("c'est", 2) - 0.05, { at: [STAKE_X + 85, F - 45], size: 46 });
  D.camTo(at("c'est", 2), at('souvenir.'), { zoom: 1.45, cx: 560, cy: 1050 });
  D.fx('glow', at('son'), end('souvenir.') + 0.6, { follow: 'el', anchor: 'eye', r: 220, color: '#FFE08A', a: 0.5, silent: true });
  D.fx('thought', at('son') - 0.1, end('souvenir.') + 0.6, { follow: 'el', anchor: 'top', dy: -170, w: 300, h: 200, content: 'babyPull', tint: 'rgba(240,215,160,0.55)', tail: -1 });
  D.tint(at('son'), end('souvenir.') + 0.6, '#0b0f20', 0.28, 0.4, 0.3);

  // ══════════════ PART 2 — the viewer ══════════════
  const P2 = at('dans') - 0.3;
  D.dip(P2, 0.7);
  for (const e of [el, tr, man, stake, rope]) e.exit(P2, 'fade', 0.01);
  D.stage(P2, 'dark');
  D.camTo(P2, P2 + 0.01, { zoom: 1.5, cx: 520, cy: 1240 }, 'linear');
  D.camTo(P2 + 0.01, at('tire', 3), { zoom: 1.38, cx: 500, cy: 1220 }, 'sine');
  const you = D.actor('you', 'human', { x: 600, s: 1.0, age: 0, color: '#F2F2F2', z: 3 });
  you.enter(P2, 'fade', 0.2);
  const stake2 = D.actor('stake2', 'stake', { x: 380, z: 1 });
  const rope2 = D.actor('rope2', 'rope', { from: { id: 'you', anchor: 'backFoot' }, to: { id: 'stake2', anchor: 'knot' }, tension: 0, z: 2 });
  // « Dans la vie, on t'attache aussi à des petits piquets. »
  stake2.enter(at("t'attache"), 'pop', 0.35); D.sfx(at("t'attache"), 'knock', -22);
  rope2.enter(at('aussi'), 'fade', 0.35);
  you.look(at("t'attache"), -1, 0.6).expr(at('aussi'), 'surprised');
  D.fx('mark', at('petits'), at('tu') - 0.2, { follow: 'you', anchor: 'top', text: '!', dy: -30 });
  // the three voices, stacking red tags; he flinches each time
  const tags = [['tu', 1, 'PAS FAIT POUR ÇA', 1010], ["c'est", 3, 'TROP DUR POUR TOI', 930], ['tu', 2, 'TU VAS ÉCHOUER', 850]];
  const SNAP = at('juste') + 0.25;
  for (const [w, n, txt, y] of tags) {
    const t = at(w, n);
    D.fx('label', t, SNAP, { at: [380, y], text: txt, size: 32, fadeOut: 0.05 });
    you.act(t, t + 0.9, 'flinch').expr(t, 'scared');
    D.shake(t, t + 0.3, 6);
  }
  D.tint(at('échouer.'), at('échouer.') + 0.7, '#E8423A', 0.18, 0.08, 0.5);
  you.expr(end('échouer.'), 'sad');
  // « Et un jour, tu arrêtes d'essayer. »
  you.act(at('arrêtes') - 0.25, at('mais', 3) + 0.1, 'sit');
  D.tint(at('arrêtes'), at('mais', 3) + 0.3, '#05070f', 0.35, 0.5, 0.4);
  // « Mais tu n'es plus l'enfant que tu étais. »  → he stands and grows up
  you.expr(at('mais', 3) + 0.2, 'neutral');
  you.to(at("l'enfant") - 0.2, end('étais.') + 0.3, { age: 1, s: 1.18 }, 'inOut');
  D.fx('particles', at("l'enfant"), end('étais.') + 0.6, { follow: 'you', anchor: 'center', kind: 'spark', n: 7, spread: 220, rise: 200, silent: true });
  D.sfx(at("l'enfant") - 0.2, 'riser', -26);
  D.stageTo(at("l'enfant"), end('étais.'), { warm: 0.3 });
  you.expr(end('étais.'), 'determined');

  // « Alors tire. Juste une fois. »  → he pulls… and the rope snaps
  you.face(at('alors', 2), 1).look(at('alors', 2), 0.5, 0);
  you.act(at('tire', 3), SNAP, 'pull').expr(at('tire', 3), 'effort');
  rope2.to(at('tire', 3), at('tire', 3) + 0.25, { tension: 1 });
  D.fx('sweat', at('tire', 3) + 0.3, SNAP, { follow: 'you', anchor: 'head', silent: true });
  D.camTo(at('tire', 3), SNAP, { zoom: 1.5, cx: 500, cy: 1230 }, 'in');
  D.shake(at('juste'), SNAP, 12);
  rope2.set(0, { snap: SNAP });
  D.sfx(SNAP, 'snap', -16); D.sfx(SNAP, 'boom', -22);
  D.tint(SNAP, SNAP + 0.3, '#ffffff', 0.4, 0.02, 0.25);
  D.shake(SNAP, SNAP + 0.5, 16);
  tags.forEach(([w, n, txt, y], i) => D.fx('words', SNAP, SNAP + 0.01, { at: [380, y], text: '', silent: true }));
  // tags fall away
  for (const [w, n, txt, y] of tags) D.fx('dust', SNAP, SNAP + 0.8, { at: [380, y], color: '#C9302C', seed: txt, n: 10, scale: 0.8, silent: true });
  you.act(SNAP, SNAP + 0.9, 'run', { speed: 1.2 }).to(SNAP, SNAP + 0.9, { x: 700 }, 'out');
  you.expr(SNAP + 0.3, 'happy');
  D.stageTo(SNAP, SNAP + 1.2, { warm: 0.75 });
  D.fx('rays', SNAP + 0.2, D.duration, { follow: 'you', anchor: 'center', r: 620, color: '#FFD66B', noPop: true, silent: true, a: 0.25, under: true });
  D.fx('glow', SNAP + 0.2, D.duration, { follow: 'you', anchor: 'center', r: 420, color: '#FFE08A', a: 0.3, noPop: true, silent: true, under: true });
  D.sfx(SNAP + 0.3, 'sparkle', -24);

  // « Tu pourrais découvrir que cette corde a toujours été trop faible pour toi. »
  you.face(at('tu', 6) - 0.15, -1).look(at('tu', 6), 0.6, 0.6).expr(at('tu', 6), 'surprised');
  you.act(at('découvrir') - 0.1, at('trop', 3) - 0.15, 'point');
  D.fx('mark', at('découvrir'), at('corde', 4) + 0.4, { follow: 'you', anchor: 'top', text: '!', dy: -20 });
  you.face(at('trop', 3) - 0.2, 1).expr(at('trop', 3), 'happy');
  D.camTo(at('découvrir'), at('corde', 4), { zoom: 1.5, cx: 520, cy: 1240 });
  D.fx('ring', at('corde', 4), at('trop', 3), { at: [470, F - 25], r: 45, sx: 2.2, color: '#ffffff' });
  you.act(at('trop', 3), D.duration, 'cheer').look(at('trop', 3), 0.3, -0.5);
  D.camTo(at('trop', 3), D.duration, { zoom: 1.3, cx: 620, cy: 1180 }, 'sine');
  D.fx('particles', at('trop', 3), D.duration, { follow: 'you', anchor: 'head', kind: 'spark', n: 8, spread: 300, rise: 260, silent: true });
}
