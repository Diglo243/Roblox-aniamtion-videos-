// « Der treue Hund » — Inszenierung Satz für Satz, auf die Wörter der Sprecherstimme getaktet.
export default function direct(D) {
  const at = (w, n) => D.at(w, n), end = (w, n) => D.end(w, n);
  const F = D.FLOOR;
  D.captions({ size: 68, y: 300, maxW: 840 });

  // ══════════════ TEIL 1 — der Hof ══════════════
  D.stage(0, 'yard');
  D.camTo(0, 0.01, { zoom: 1.28, cx: 470, cy: 1210 }, 'linear');
  D.camTo(0.01, at('jeden'), { zoom: 1.2, cx: 500, cy: 1180 }, 'sine');

  const house = D.actor('dh', 'doghouse', { x: 640, s: 0.85, z: 2 });
  const bowl = D.actor('bowl', 'bowl', { x: 830, s: 0.9, z: 3 });
  const fence = D.actor('fence', 'fence', { x: 860, w: 280, z: 8 });
  const nb = D.actor('nb', 'human', { x: 975, y: F + 130, color: '#5B8C5A', hat: 'cap', hatColor: '#7A4A2A', flip: -1, z: 7 });
  const man = D.actor('man', 'human', { x: 180, s: 1.15, color: '#5D6170', legs: '#2b2b33', z: 4, expr: 'angry' });
  const dog = D.actor('dog', 'dog', { x: 560, s: 1.25, z: 5, expr: 'neutral' });

  // « Ein Hund lebte bei einem Mann, »
  dog.act(0, at('mann') + 0.1, 'lie');
  man.enter(at('mann') - 0.2, 'fade', 0.3).walk(at('mann') - 0.1, at('der') + 0.3, 340);
  dog.act(at('mann') + 0.1, at('schlecht') - 0.1, 'wag').look(at('mann'), -1, -0.3).expr(at('mann'), 'happy');
  dog.face(at('mann') + 0.1, -1);
  // « der ihn schlecht behandelte. »
  man.act(at('schlecht') - 0.15, end('behandelte.') + 0.2, 'shout').talk(at('schlecht'), end('behandelte.'));
  D.fx('bubble', at('schlecht'), end('behandelte.') + 0.2, { follow: 'man', anchor: 'top', dy: -60, dx: 70, text: '#@!', color: '#D8322C', tail: -1, size: 44 });
  dog.act(at('schlecht'), at('jeden'), 'cower').expr(at('schlecht'), 'scared');
  D.tint(at('behandelte.'), end('behandelte.') + 0.3, '#B3261E', 0.16, 0.08, 0.3);

  // « Jeden Tag schrie dieser Mann ihn an. »
  D.fx('counter', at('jeden'), at('manchmal') - 0.1, { at: [540, 880], text: 'TAG 1', steps: [[0, 'TAG 1'], [0.5, 'TAG 2'], [1.0, 'TAG 3'], [1.5, 'TAG 4']], size: 84 });
  for (let i = 0; i < 3; i++) D.tint(at('jeden') + 0.42 + i * 0.5, at('jeden') + 0.62 + i * 0.5, '#0a1024', 0.35, 0.06, 0.08);
  man.act(at('schrie') - 0.1, end('an.') + 0.2, 'shout').talk(at('schrie'), end('an.'));
  D.fx('bubble', at('schrie'), end('an.') + 0.2, { follow: 'man', anchor: 'top', dy: -60, dx: 70, text: '!!!', color: '#D8322C', tail: -1, size: 50 });
  dog.act(at('jeden'), at('manchmal'), 'cower');
  D.fx('sweat', at('schrie'), end('an.'), { follow: 'dog', anchor: 'head', silent: true });
  D.shake(at('schrie'), at('schrie') + 0.4, 6);

  // « Manchmal ließ er ihn sogar hungern. »  → empty bowl
  man.act(at('manchmal'), at('und'), 'cross').face(at('manchmal'), -1).expr(at('manchmal'), 'neutral');
  dog.face(at('manchmal'), 1).expr(at('manchmal'), 'sad').walk(at('manchmal'), at('sogar'), 725);
  dog.act(at('sogar'), at('und') - 0.05, 'sniff');
  D.camTo(at('manchmal'), at('sogar'), { zoom: 1.4, cx: 720, cy: 1230 });
  D.fx('ring', at('hungern.'), at('und'), { at: [830, F - 20], r: 62, sx: 1.2, color: '#E8423A' });
  D.fx('label', at('hungern.') + 0.15, at('und'), { at: [830, F - 150], text: 'LEER', size: 28, color: '#5d6170' });
  D.fx('words', at('hungern.') + 0.2, at('und') + 0.2, { follow: 'dog', anchor: 'center', dy: -10, dx: -10, text: 'grrr…', size: 30, color: '#e8d8c0', silent: true });

  // « Und trotzdem stellte sich der Hund jedes Mal vor seinen Besitzer, »
  D.camTo(at('und'), at('vor'), { zoom: 1.22, cx: 540, cy: 1180 });
  man.face(at('und'), 1).act(at('und'), at('sobald'), 'cross');
  dog.expr(at('trotzdem'), 'determined').walk(at('trotzdem'), at('mal') + 0.1, 470, { run: true });
  dog.face(at('mal') + 0.1, 1);
  dog.act(at('vor'), at('näherte,') - 0.1, 'guard');
  D.fx('arrow', at('vor'), end('besitzer,') + 0.3, { at: [610, F - 210], to: [-90, 0], color: '#FFC531', silent: true });
  // « sobald sich ihm jemand näherte, um ihn zu beschützen. »
  const st = D.actor('stranger', 'human', { x: 1260, color: '#3C78C8', hat: 'cap', hatColor: '#E3A23B', z: 9 });
  st.walk(at('sobald') - 0.2, at('näherte,'), 760);
  dog.act(at('näherte,') - 0.05, end('beschützen.'), 'bark').expr(at('näherte,'), 'angry').talk(at('näherte,'), end('beschützen.'));
  D.fx('bubble', at('näherte,') + 0.1, at('um') + 0.6, { follow: 'dog', anchor: 'top', dy: -50, dx: 70, text: 'WUFF!', tail: -1, size: 40 });
  D.shake(at('näherte,'), at('näherte,') + 0.3, 5);
  st.act(at('näherte,') + 0.15, at('um') + 0.4, 'flinch').expr(at('näherte,') + 0.15, 'scared');
  D.fx('mark', at('näherte,') + 0.2, at('beschützen.'), { follow: 'stranger', anchor: 'top', text: '!', dy: -20 });
  st.walk(at('beschützen.') - 0.2, at('beobachtete'), 1300, { run: true });
  D.fx('glow', at('beschützen.'), at('eines'), { follow: 'dog', anchor: 'center', r: 190, color: '#FFE08A', a: 0.4, under: true, silent: true });
  man.expr(at('beschützen.'), 'neutral');

  // « Eines Tages beobachtete ein Nachbar diese Szene. »  → over the fence
  dog.expr(at('eines'), 'neutral').act(at('eines'), at('er', 2) - 0.1, 'guard');
  D.camTo(at('eines'), at('nachbar'), { zoom: 1.18, cx: 640, cy: 1170 });
  nb.enter(at('nachbar') - 0.35, 'fade', 0.15).to(at('nachbar') - 0.35, at('nachbar') + 0.15, { y: F }, 'back');
  nb.look(at('nachbar'), 0.6, 0.3).expr(at('nachbar'), 'surprised');
  D.fx('mark', at('nachbar') + 0.1, at('szene.') + 0.4, { follow: 'nb', anchor: 'top', text: '!', dy: -20 });
  // « Er verstand nicht, warum dieses Tier jemanden verteidigte, »
  nb.act(at('verstand') - 0.1, at('tier') + 0.3, 'shrug').expr(at('verstand'), 'sad');
  D.fx('mark', at('verstand'), at('frage:') - 0.1, { follow: 'nb', anchor: 'top', text: '?', dy: -20 });
  dog.act(at('verteidigte,') - 0.2, end('verteidigte,'), 'bark');
  // « der ihm so viel Leid zufügte. »  → the suffering stacks up over the dog
  const tags1 = [['so', 'GESCHREI', 1030], ['viel', 'HUNGER', 965], ['leid', 'LEID', 900]];
  for (const [w, txt, y] of tags1) D.fx('label', at(w), at('warum', 2), { at: [470, y], text: txt, size: 30 });
  dog.act(at('so'), at('er', 3) - 0.1, 'whimper').expr(at('so'), 'sad');
  // « Er stellte sich eine Frage: »
  nb.act(at('stellte', 2) - 0.1, at('doch'), 'think').expr(at('stellte', 2), 'neutral');
  D.fx('thought', at('frage:') - 0.15, at('warum', 2) + 0.4, { follow: 'nb', anchor: 'top', dy: -170, dx: -110, w: 200, h: 150, text: '?', size: 90, color: '#FFB224', tail: 1 });
  // « Warum beschützt man jemanden, der einem wehtut? »
  D.camTo(at('warum', 2) - 0.2, at('wehtut?'), { zoom: 1.5, cx: 430, cy: 1220 });
  man.act(at('wehtut?') - 0.2, at('doch') + 0.2, 'shout').expr(at('wehtut?') - 0.2, 'angry');
  D.fx('ring', at('beschützt'), at('doch'), { follow: 'dog', anchor: 'center', r: 110, color: '#FFC531', silent: true });
  D.fx('ring', at('wehtut?'), at('doch'), { follow: 'man', anchor: 'center', dy: -30, r: 150, sx: 0.7, color: '#E8423A' });
  D.tint(at('wehtut?'), at('doch') + 0.2, '#B3261E', 0.14, 0.15, 0.3);

  // ══════════════ TEIL 1b — der Hund ══════════════
  // « Doch der Hund konnte nicht antworten. »
  D.camTo(at('doch'), at('nicht', 2), { zoom: 1.7, cx: 520, cy: 1270 });
  dog.act(at('doch'), at('er', 4), 'sit').look(at('doch'), 1, -0.2).expr(at('doch'), 'sad');
  D.fx('bubble', at('nicht', 2), at('er', 4) + 0.2, { follow: 'dog', anchor: 'top', dy: -40, dx: 60, text: '…', tail: -1, size: 46 });
  man.expr(at('doch'), 'neutral').act(at('doch'), at('für'), 'cross');
  // « Er kannte kein anderes Zuhause. »
  D.camTo(at('er', 4), at('zuhause.'), { zoom: 1.3, cx: 590, cy: 1200 });
  dog.walk(at('kannte') - 0.1, at('zuhause.'), 640);
  dog.act(at('zuhause.'), at('für') - 0.2, 'lie');
  D.fx('ring', at('zuhause.') - 0.1, at('hatte') + 0.4, { at: [640, F - 100], r: 150, sx: 1.1, color: '#FFC531' });
  // « Er hatte nie gelernt, was es bedeutet, geliebt zu werden. »
  D.mini('heartQ', (ctx, lt) => {
    const k = 1 + Math.sin(lt * 5) * 0.06, g = Math.min(1, lt / 1.6);
    ctx.save(); ctx.translate(-30, 0); ctx.scale(k, k);
    ctx.beginPath(); ctx.moveTo(0, 30); ctx.bezierCurveTo(-70, -15, -35, -70, 0, -32); ctx.bezierCurveTo(35, -70, 70, -15, 0, 30);
    const c = ['#F2567A', '#9b8f93'][0]; ctx.fillStyle = g < 1 ? c : c; ctx.globalAlpha *= 1 - g * 0.6; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = '#7a2a3a'; ctx.stroke(); ctx.restore();
    ctx.font = '800 64px Poppins'; ctx.fillStyle = '#FFB224'; ctx.strokeStyle = '#1d1d22'; ctx.lineWidth = 6; ctx.textAlign = 'center'; ctx.strokeText('?', 55, 22); ctx.fillText('?', 55, 22);
  });
  D.fx('thought', at('gelernt,') - 0.2, at('für') - 0.1, { follow: 'dog', anchor: 'top', dy: -170, dx: 40, w: 250, h: 170, content: 'heartQ', tail: -1 });
  D.tint(at('hatte'), at('für'), '#0b1430', 0.3, 0.5, 0.4);

  // « Für ihn war dieser Mann alles, was er kannte. »
  D.camTo(at('für'), at('alles,'), { zoom: 1.25, cx: 470, cy: 1170 });
  dog.act(at('für'), at('also') - 0.1, 'sit').face(at('für'), -1).look(at('für'), 0.8, -0.6).expr(at('für'), 'neutral');
  D.fx('glow', at('mann', 3) - 0.2, at('also'), { follow: 'man', anchor: 'center', dy: -40, r: 260, color: '#FFD27A', a: 0.45, under: true, silent: true });
  D.fx('rays', at('alles,'), at('also'), { follow: 'man', anchor: 'center', dy: -40, r: 330, color: '#FFD66B', a: 0.25, under: true, noPop: true, silent: true });
  // « Sein einziger Halt, seine einzige Gesellschaft und seine einzige Nahrungsquelle. »
  const tags2 = [['halt,', 'HALT', 1010], ['gesellschaft', 'GESELLSCHAFT', 945], ['nahrungsquelle.', 'NAHRUNG', 880]];
  for (const [w, txt, y] of tags2) D.fx('label', at(w), at('also'), { at: [340, y], text: txt, size: 30, color: '#2F5D8A' });
  man.act(at('nahrungsquelle.') - 0.1, at('nahrungsquelle.') + 0.6, 'point');
  bowl.to(at('nahrungsquelle.'), at('nahrungsquelle.') + 0.3, { full: 1 }, 'back');
  D.fx('dust', at('nahrungsquelle.'), at('nahrungsquelle.') + 0.6, { at: [830, F - 30], seed: 'food', n: 6, color: '#C99A5A', scale: 0.5, silent: true });

  // « Also blieb er ihm treu. »
  man.face(at('also'), -1).act(at('also'), at('und', 3), 'cross').expr(at('also'), 'neutral');
  dog.walk(at('also'), at('treu.'), 450).act(at('treu.'), at('und', 3), 'sit').look(at('treu.'), 0.8, -0.7);
  D.fx('particles', at('treu.'), at('kostete.'), { follow: 'dog', anchor: 'head', kind: 'heart', n: 3, spread: 60, silent: true });
  // « Selbst dann, wenn ihn diese Treue sein eigenes Glück kostete. »
  dog.to(at('treue'), end('kostete.'), { color: '#9C9690', ear: '#6A625C' }).expr(at('glück'), 'sad');
  D.fx('particles', at('eigenes'), at('kostete.') + 0.8, { follow: 'dog', anchor: 'center', kind: 'spark', n: 7, spread: 160, rise: 330, speed: 0.45, silent: true });
  D.fx('label', at('glück'), at('und', 3), { at: [450, 960], text: 'GLÜCK', size: 30, color: '#8a8a8a' });
  D.fx('cross', at('kostete.'), at('und', 3), { at: [450, 960], size: 46 });

  // « Und genau hier wird diese Geschichte beunruhigend. »
  D.camTo(at('und', 3), end('beunruhigend.'), { zoom: 1.55, cx: 400, cy: 1210 }, 'sine');
  D.tint(at('und', 3), at('denn') + 0.2, '#05060c', 0.45, 1.2, 0.2);
  man.look(at('geschichte'), 1, 0.4).expr(at('geschichte'), 'angry');
  dog.act(at('und', 3), at('denn'), 'whimper');
  D.sfx(at('geschichte') - 0.2, 'heartbeat', -30);

  // ══════════════ TEIL 2 — die Menschen ══════════════
  const P2 = at('denn') - 0.15;
  D.dip(P2, 0.6);
  for (const e of [house, bowl, fence, nb, man, dog, st]) e.exit(P2, 'fade', 0.01);
  D.stage(P2, 'dark');
  D.camTo(P2, P2 + 0.01, { zoom: 1.55, cx: 480, cy: 1250 }, 'linear');
  D.camTo(P2 + 0.01, at('sie', 2), { zoom: 1.42, cx: 560, cy: 1230 }, 'sine');
  const B = D.actor('B', 'human', { x: 330, s: 1.18, color: '#8E2F2F', z: 3, expr: 'angry' });
  const A = D.actor('A', 'human', { x: 540, color: '#F2F2F2', z: 4, flip: 1 });
  B.enter(P2, 'fade', 0.2); A.enter(P2, 'fade', 0.2);
  // « Denn Menschen tun manchmal genau dasselbe. »
  A.act(at('genau', 2) - 0.1, at('manche') + 1.4, 'shield').expr(at('genau', 2), 'determined');
  D.fx('thought', at('dasselbe.') - 0.3, at('manche') + 0.2, { follow: 'A', anchor: 'top', dy: -150, dx: 150, w: 230, h: 160, content: 'dogGuard', tail: -1 });
  D.mini('dogGuard', (ctx, lt, R) => { ctx.save(); ctx.translate(0, 60); R.drawActor(ctx, 'dog', { x: 0, s: 0.75, expr: 'angry' }, 'guard', lt, lt); ctx.restore(); });
  // « Manche verteidigen diejenigen, die sie demütigen. »
  B.act(at('die', 1) - 0.1, end('demütigen.') + 0.3, 'shout').talk(at('die', 1), end('demütigen.'));
  D.fx('bubble', at('die', 1), end('demütigen.') + 0.3, { follow: 'B', anchor: 'top', dy: -60, dx: -40, text: '#@!', color: '#D8322C', tail: 1, size: 44 });
  A.act(at('demütigen.') - 0.1, at('sie', 2), 'flinch').expr(at('demütigen.'), 'scared');
  D.fx('label', at('demütigen.'), at('nicht', 3), { at: [440, 1040], text: 'DEMÜTIGUNG', size: 30 });
  // « Sie finden Ausreden für Menschen, die sie manipulieren. »
  const C = D.actor('C', 'human', { x: 1250, color: '#3C8C8C', z: 5 });
  C.walk(at('sie', 2) - 0.6, at('ausreden'), 850);
  A.face(at('sie', 2), 1).act(at('finden'), end('menschen,', 2) + 0.1, 'talk').talk(at('finden'), end('menschen,', 2)).expr(at('finden'), 'happy');
  D.fx('bubble', at('ausreden') - 0.1, at('die', 2), { follow: 'A', anchor: 'top', dy: -70, dx: 110, text: 'Er meint es nicht so…', tail: -1, size: 30 });
  C.expr(at('ausreden'), 'surprised');
  const strings = D.actor('str', 'rope', { from: { id: 'B', anchor: 'hand' }, to: { id: 'A', anchor: 'top' }, tension: 1, width: 2.5, color: '#E6E6E6', noKnots: true, z: 6 });
  strings.enter(at('manipulieren.') - 0.2, 'fade', 0.3).exit(at('nicht', 3), 'fade', 0.3);
  B.act(at('manipulieren.') - 0.2, at('nicht', 3), 'reach').expr(at('manipulieren.'), 'smug');
  D.fx('label', at('manipulieren.'), at('nicht', 3), { at: [440, 980], text: 'MANIPULATION', size: 30 });
  // « Sie beschützen sogar diejenigen, die ihnen wehtun. »
  C.act(at('beschützen', 2) - 0.1, end('wehtun.'), 'point').expr(at('beschützen', 2), 'angry');
  A.act(at('sogar', 2), at('nicht', 3) + 0.3, 'shield').expr(at('sogar', 2), 'determined');
  D.fx('label', at('wehtun.'), at('nicht', 3), { at: [440, 920], text: 'SCHMERZ', size: 30 });
  D.fx('mark', at('wehtun.'), at('nicht', 3), { follow: 'C', anchor: 'top', text: '?', dy: -20 });
  C.walk(at('nicht', 3), at('sondern'), 1300);
  // « Nicht, weil sie gerne leiden, »
  D.fx('words', at('gerne'), at('sondern'), { at: [540, 1000], text: 'gerne leiden', size: 54, color: '#ffffff' });
  D.fx('cross', at('leiden,'), at('sondern'), { at: [540, 1000], size: 70 });
  A.expr(at('nicht', 3), 'sad');
  // « sondern weil sie irgendwann Bindung mit Liebe verwechseln. »
  const leash = D.actor('leash', 'rope', { from: { id: 'A', anchor: 'center' }, to: { id: 'B', anchor: 'hand' }, tension: 0.2, width: 7, color: '#B9A07A', z: 5 });
  leash.enter(at('bindung') - 0.1, 'fade', 0.3);
  B.act(at('bindung') - 0.1, D.duration, 'reach').expr(at('bindung'), 'neutral');
  const pB = D.actor('pB', 'point', { x: 380, y: 1000 }), pL = D.actor('pL', 'point', { x: 700, y: 1000 });
  D.fx('label', at('bindung'), at('sie', 7), { follow: 'pB', anchor: 'center', text: 'BINDUNG', size: 32, color: '#7A6A55' });
  D.fx('label', at('liebe'), at('sie', 7), { follow: 'pL', anchor: 'center', text: 'LIEBE', size: 32, color: '#D2486A' });
  pB.to(at('verwechseln.'), at('verwechseln.') + 0.55, { x: 700 }); pL.to(at('verwechseln.'), at('verwechseln.') + 0.55, { x: 380 });
  pB.to(at('verwechseln.'), at('verwechseln.') + 0.27, { y: 940 }, 'out'); pB.to(at('verwechseln.') + 0.27, at('verwechseln.') + 0.55, { y: 1000 }, 'in');
  pL.to(at('verwechseln.'), at('verwechseln.') + 0.27, { y: 1060 }, 'out'); pL.to(at('verwechseln.') + 0.27, at('verwechseln.') + 0.55, { y: 1000 }, 'in');
  D.sfx(at('verwechseln.'), 'whoosh', -28);
  D.fx('mark', at('verwechseln.') + 0.4, at('sie', 7), { follow: 'A', anchor: 'top', text: '?', dy: -20 });
  // « Sie haben so große Angst, jemanden zu verlieren, »
  B.face(at('sie', 7), -1).walk(at('haben'), at('angst,'), 260, { face: false });
  A.face(at('sie', 7), -1).walk(at('große'), at('angst,') + 0.1, 400);
  A.act(at('angst,') + 0.1, at('dass'), 'cling').expr(at('angst,'), 'scared');
  D.fx('sweat', at('angst,'), at('dass'), { follow: 'A', anchor: 'head', silent: true });
  D.sfx(at('angst,'), 'heartbeat', -30);
  D.camTo(at('angst,'), at('verlieren,'), { zoom: 1.4, cx: 360, cy: 1210 });
  // « dass sie vergessen, was sie verlieren, wenn sie bleiben. »
  A.to(at('vergessen,'), end('bleiben.'), { color: '#8C8C8C', s: 0.88 }).expr(at('vergessen,'), 'sad');
  A.act(at('dass'), at('sie', 11), 'sad');
  D.fx('particles', at('verlieren,', 2), at('sie', 11), { follow: 'A', anchor: 'center', kind: 'spark', n: 7, spread: 150, rise: 330, speed: 0.45, silent: true });
  D.camTo(at('wenn', 2), at('sie', 11), { zoom: 1.18, cx: 530, cy: 1190 });
  // « Sie ziehen einen vertrauten Schmerz einer Freiheit vor, die sie noch nicht kennen. »
  const dark = D.actor('darkDoor', 'door', { x: 200, color: '#3a2626', label: 'SCHMERZ', z: 1 });
  const bright = D.actor('brightDoor', 'door', { x: 860, color: '#6B5A3C', label: 'FREIHEIT', labelColor: '#2F9E5B', light: 0, z: 1 });
  dark.enter(at('vertrauten') - 0.1, 'pop', 0.35);
  bright.enter(at('freiheit') - 0.15, 'pop', 0.35).to(at('freiheit'), at('freiheit') + 0.6, { light: 1 });
  D.sfx(at('freiheit'), 'sparkle', -28);
  A.face(at('freiheit') - 0.05, 1).look(at('freiheit'), 0.6, -0.2).expr(at('freiheit'), 'surprised');
  A.face(at('kennen.') - 0.2, -1).walk(at('kennen.'), at('aber') + 0.1, 360, { face: false }).expr(at('kennen.'), 'sad');
  leash.to(at('freiheit'), at('freiheit') + 0.2, { tension: 0.8 }).to(at('kennen.'), at('aber'), { tension: 0.1 });

  // ══════════════ TEIL 3 — merke dir ══════════════
  // « Aber merke dir eines: »
  D.camTo(at('aber'), at('eines', 2), { zoom: 1.45, cx: 400, cy: 1200 });
  A.face(at('merke'), 1).look(at('merke'), 0, -0.1);
  D.fx('mark', at('eines', 2), at('jemandem'), { follow: 'A', anchor: 'top', text: '!', dy: -20 });
  D.stageTo(at('aber'), at('jemandem'), { warm: 0.25 });
  // « Jemandem treu zu sein bedeutet nicht, alles ertragen zu müssen. »
  D.camTo(at('jemandem'), at('ertragen'), { zoom: 1.18, cx: 530, cy: 1190 });
  D.fx('label', at('treu', 2), at('und', 4), { at: [420, 960], text: 'TREUE', size: 32, color: '#2F9E5B' });
  D.fx('label', at('alles', 2), at('und', 4), { at: [700, 960], text: 'ALLES ERTRAGEN', size: 32 });
  D.fx('cross', at('ertragen') + 0.2, at('und', 4), { at: [700, 960], size: 50 });
  A.act(at('alles', 2), at('und', 4), 'shrug').expr(at('alles', 2), 'determined');
  // « Und einen Menschen zu lieben bedeutet nicht, sich selbst für ihn aufgeben zu müssen. »
  D.fx('label', at('lieben'), at('stell'), { at: [420, 960], text: 'LIEBE', size: 32, color: '#D2486A' });
  D.fx('label', at('sich', 4), at('stell'), { at: [700, 960], text: 'SICH AUFGEBEN', size: 32 });
  D.fx('cross', at('aufgeben'), at('stell'), { at: [700, 960], size: 50 });
  A.to(at('sich', 4), at('aufgeben') + 0.4, { color: '#F2F2F2', s: 1.0 }).expr(at('sich', 4), 'determined');
  D.fx('glow', at('sich', 4), at('stell'), { follow: 'A', anchor: 'center', r: 220, color: '#FFE08A', a: 0.45, under: true, silent: true });
  D.fx('particles', at('selbst', 2), at('stell'), { follow: 'A', anchor: 'center', kind: 'spark', n: 6, spread: 160, rise: 200, silent: true });

  // « Stell dir also diese Frage: »
  D.camTo(at('stell'), at('frage:', 2), { zoom: 1.16, cx: 530, cy: 1180 });
  D.fx('mark', at('frage:', 2) - 0.1, D.duration, { follow: 'A', anchor: 'top', text: '?', dy: -20, size: 90 });
  // « Bleibst du, weil dieser Mensch dich glücklich macht, »
  A.face(at('bleibst') - 0.1, -1).look(at('bleibst'), 0.6, -0.2).expr(at('bleibst'), 'neutral');
  D.fx('particles', at('glücklich'), at('oder') + 0.3, { follow: 'A', anchor: 'head', kind: 'heart', n: 2, spread: 60, silent: true });
  D.fx('glow', at('mensch'), at('oder'), { follow: 'B', anchor: 'center', r: 200, color: '#F2567A', a: 0.25, under: true, silent: true });
  // « oder nur, weil du Angst davor hast, dein Leben ohne ihn kennenzulernen? »
  A.face(at('oder'), 1).expr(at('angst', 2), 'scared');
  bright.to(at('leben'), at('ohne'), { light: 1.25 });
  D.fx('rays', at('leben') - 0.2, D.duration, { follow: 'brightDoor', anchor: 'center', r: 520, color: '#FFD66B', a: 0.22, under: true, noPop: true, silent: true });
  A.walk(at('leben') - 0.1, at('ohne') + 0.2, 560, { face: false });
  leash.to(at('leben'), at('ohne') + 0.2, { tension: 1 });
  A.look(at('ohne'), -1, 0).expr(at('ohne'), 'sad');
  D.camTo(at('leben'), D.duration, { zoom: 1.2, cx: 540, cy: 1190 }, 'sine');
}
