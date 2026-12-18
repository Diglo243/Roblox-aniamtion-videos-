// « Le chien fidèle » — mise en scène phrase par phrase, calée sur les mots de la voix off (version française).
export default function direct(D) {
  const at = (w, n) => D.at(w, n), end = (w, n) => D.end(w, n);
  const F = D.FLOOR;
  D.captions({ size: 68, y: 300, maxW: 840 });

  // ══════════════ TEIL 1 — der Hof ══════════════
  D.stage(0, 'yard');
  D.camTo(0, 0.01, { zoom: 1.28, cx: 470, cy: 1210 }, 'linear');
  D.camTo(0.01, at('chaque'), { zoom: 1.2, cx: 500, cy: 1180 }, 'sine');

  const house = D.actor('dh', 'doghouse', { x: 640, s: 0.85, z: 2 });
  const bowl = D.actor('bowl', 'bowl', { x: 830, s: 0.9, z: 3 });
  const fence = D.actor('fence', 'fence', { x: 860, w: 280, z: 8 });
  const nb = D.actor('nb', 'human', { x: 975, y: F + 130, color: '#5B8C5A', hat: 'cap', hatColor: '#7A4A2A', flip: -1, z: 7 });
  const man = D.actor('man', 'human', { x: 180, s: 1.15, color: '#5D6170', legs: '#2b2b33', z: 4, expr: 'angry' });
  const dog = D.actor('dog', 'dog', { x: 560, s: 1.25, z: 5, expr: 'neutral' });

  // « Ein Hund lebte bei einem Mann, »
  dog.act(0, at('homme') + 0.1, 'lie');
  man.enter(at('homme') - 0.35, 'fade', 0.3).walk(at('homme') - 0.25, at('maltraitait.') + 0.2, 340);
  dog.act(at('homme') + 0.1, at('maltraitait.') - 0.1, 'wag').look(at('homme'), -1, -0.3).expr(at('homme'), 'happy');
  dog.face(at('homme') + 0.1, -1);
  // « der ihn schlecht behandelte. »
  man.act(at('maltraitait.') - 0.15, end('maltraitait.') + 0.3, 'shout').talk(at('maltraitait.'), end('maltraitait.'));
  D.fx('bubble', at('maltraitait.'), end('maltraitait.') + 0.3, { follow: 'man', anchor: 'top', dy: -60, dx: 70, text: '#@!', color: '#D8322C', tail: -1, size: 44 });
  dog.act(at('maltraitait.'), at('chaque'), 'cower').expr(at('maltraitait.'), 'scared');
  D.tint(at('maltraitait.'), end('maltraitait.') + 0.3, '#B3261E', 0.16, 0.08, 0.3);

  // « Jeden Tag schrie dieser Mann ihn an. »
  D.fx('counter', at('chaque'), at('privait') - 0.15, { at: [540, 880], text: 'JOUR 1', steps: [[0, 'JOUR 1'], [0.55, 'JOUR 2'], [1.1, 'JOUR 3'], [1.65, 'JOUR 4']], size: 84 });
  for (let i = 0; i < 3; i++) D.tint(at('chaque') + 0.45 + i * 0.55, at('chaque') + 0.65 + i * 0.55, '#0a1024', 0.35, 0.06, 0.08);
  man.act(at('criait') - 0.15, end('dessus.') + 0.25, 'shout').talk(at('criait'), end('dessus.'));
  D.fx('bubble', at('criait'), end('dessus.') + 0.25, { follow: 'man', anchor: 'top', dy: -60, dx: 70, text: '!!!', color: '#D8322C', tail: -1, size: 50 });
  dog.act(at('chaque'), at('il') - 0.05, 'cower');
  D.fx('sweat', at('criait'), end('dessus.'), { follow: 'dog', anchor: 'head', silent: true });
  D.shake(at('criait'), at('criait') + 0.4, 6);

  // « Manchmal ließ er ihn sogar hungern. »  → empty bowl
  man.act(at('il'), at('et'), 'cross').face(at('il'), -1).expr(at('il'), 'neutral');
  dog.face(at('il'), 1).expr(at('il'), 'sad').walk(at('il'), at('parfois') + 0.1, 725);
  dog.act(at('parfois') + 0.1, at('et') + 0.2, 'sniff');
  D.camTo(at('il'), at('parfois'), { zoom: 1.4, cx: 720, cy: 1230 });
  D.fx('ring', at('nourriture.'), at('et') + 0.2, { at: [830, F - 20], r: 62, sx: 1.2, color: '#E8423A' });
  D.fx('label', at('nourriture.') + 0.15, at('et') + 0.2, { at: [830, F - 150], text: 'VIDE', size: 28, color: '#5d6170' });
  D.fx('words', at('nourriture.') + 0.25, at('et') + 0.3, { follow: 'dog', anchor: 'center', dy: -10, dx: -10, text: 'grrr…', size: 30, color: '#e8d8c0', silent: true });

  // « Et pourtant, dès que quelqu'un s'approchait de son maître, »
  D.camTo(at('et'), at('dès'), { zoom: 1.22, cx: 560, cy: 1180 });
  man.face(at('et'), 1).act(at('et') + 0.2, at('un', 3), 'cross');
  dog.expr(at('pourtant,'), 'neutral').act(at('pourtant,'), at('dès') + 0.3, 'idle').look(at('pourtant,'), 0.5, -0.2);
  const st = D.actor('stranger', 'human', { x: 1260, color: '#3C78C8', hat: 'cap', hatColor: '#E3A23B', z: 9 });
  st.walk(at('dès') - 0.1, at('maître,'), 800);
  dog.face(at("s'approchait"), -1).look(at("s'approchait"), 1, 0).expr(at("s'approchait"), 'surprised');
  D.fx('mark', at('maître,'), at('chien', 2) + 0.3, { follow: 'dog', anchor: 'top', text: '!', dy: -20 });
  // « le chien se plaçait devant lui pour le protéger. »
  dog.expr(at('chien', 2), 'determined').walk(at('chien', 2) - 0.05, at('devant') - 0.05, 470, { run: true });
  dog.face(at('devant') - 0.05, 1);
  dog.act(at('devant'), at('protéger.') - 0.05, 'guard');
  D.fx('arrow', at('devant'), at('protéger.') + 0.3, { at: [620, F - 210], to: [-90, 0], color: '#FFC531', silent: true });
  dog.act(at('protéger.') - 0.05, end('protéger.') + 0.5, 'bark').expr(at('protéger.'), 'angry').talk(at('protéger.'), end('protéger.') + 0.5);
  D.fx('bubble', at('protéger.'), end('protéger.') + 0.6, { follow: 'dog', anchor: 'top', dy: -50, dx: 70, text: 'WOUF !', tail: -1, size: 40 });
  D.shake(at('protéger.'), at('protéger.') + 0.3, 5);
  st.act(at('protéger.') + 0.15, end('protéger.') + 0.5, 'flinch').expr(at('protéger.') + 0.15, 'scared');
  D.fx('mark', at('protéger.') + 0.2, end('protéger.') + 0.6, { follow: 'stranger', anchor: 'top', text: '!', dy: -20 });
  st.walk(end('protéger.') + 0.4, at('assisté'), 1300, { run: true });
  D.fx('glow', at('protéger.'), at('voisin'), { follow: 'dog', anchor: 'center', r: 190, color: '#FFE08A', a: 0.4, under: true, silent: true });
  man.expr(at('protéger.'), 'neutral');

  // « Un jour, un voisin a assisté à cette scène. »  → par-dessus la clôture
  dog.expr(at('jour,', 2), 'neutral').act(at('jour,', 2), at('comprenait') - 0.1, 'guard');
  D.camTo(at('jour,', 2), at('voisin'), { zoom: 1.18, cx: 640, cy: 1170 });
  nb.enter(at('voisin') - 0.35, 'fade', 0.15).to(at('voisin') - 0.35, at('voisin') + 0.15, { y: F }, 'back');
  nb.look(at('voisin'), 0.6, 0.3).expr(at('voisin'), 'surprised');
  D.fx('mark', at('voisin') + 0.1, at('scène.') + 0.4, { follow: 'nb', anchor: 'top', text: '!', dy: -20 });
  // « Il ne comprenait pas pourquoi cet animal défendait »
  nb.act(at('comprenait') - 0.1, at('animal') + 0.3, 'shrug').expr(at('comprenait'), 'sad');
  D.fx('mark', at('comprenait'), at('question') - 0.1, { follow: 'nb', anchor: 'top', text: '?', dy: -20 });
  dog.act(at('défendait') - 0.1, end('défendait') + 0.1, 'bark');
  // « quelqu'un qui lui faisait autant de mal. »  → la souffrance s'empile au-dessus du chien
  const tags1 = [[at('faisait'), 'CRIS', 1030], [at('autant'), 'FAIM', 965], [at('mal.'), 'SOUFFRANCE', 900]];
  for (const [t, txt, y] of tags1) D.fx('label', t, at('pourquoi', 2), { at: [470, y], text: txt, size: 30 });
  dog.act(at('faisait'), at('posé') - 0.1, 'whimper').expr(at('faisait'), 'sad');
  // « Il s'est alors posé une question : »
  nb.act(at('posé') - 0.1, at('mais'), 'think').expr(at('posé'), 'neutral');
  D.fx('thought', at('question') - 0.15, at('pourquoi', 2) + 0.4, { follow: 'nb', anchor: 'top', dy: -170, dx: -110, w: 200, h: 150, text: '?', size: 90, color: '#FFB224', tail: 1 });
  // « Pourquoi protéger celui qui te fait souffrir ? »
  D.camTo(at('pourquoi', 2) - 0.2, at('souffrir'), { zoom: 1.5, cx: 430, cy: 1220 });
  man.act(at('souffrir') - 0.2, at('mais') + 0.2, 'shout').expr(at('souffrir') - 0.2, 'angry');
  D.fx('ring', at('protéger', 2), at('mais'), { follow: 'dog', anchor: 'center', r: 110, color: '#FFC531', silent: true });
  D.fx('ring', at('souffrir'), at('mais'), { follow: 'man', anchor: 'center', dy: -30, r: 150, sx: 0.7, color: '#E8423A' });
  D.tint(at('souffrir'), at('mais') + 0.2, '#B3261E', 0.14, 0.15, 0.3);

  // ══════════════ TEIL 1b — der Hund ══════════════
  // « Mais le chien ne pouvait pas répondre. »
  D.camTo(at('mais'), at('pouvait'), { zoom: 1.7, cx: 520, cy: 1270 });
  dog.act(at('mais'), at('connaissait') - 0.2, 'sit').look(at('mais'), 1, -0.2).expr(at('mais'), 'sad');
  D.fx('bubble', at('répondre.'), at('connaissait'), { follow: 'dog', anchor: 'top', dy: -40, dx: 60, text: '…', tail: -1, size: 46 });
  man.expr(at('mais'), 'neutral').act(at('mais'), at('pour', 2), 'cross');
  // « Il ne connaissait aucune autre maison. »
  D.camTo(at('connaissait') - 0.2, at('maison.'), { zoom: 1.3, cx: 590, cy: 1200 });
  dog.walk(at('connaissait') - 0.1, at('maison.'), 640);
  dog.act(at('maison.'), at('pour', 2) - 0.2, 'lie');
  D.fx('ring', at('maison.') - 0.1, at('appris'), { at: [640, F - 100], r: 150, sx: 1.1, color: '#FFC531' });
  // « Il n'avait jamais appris ce que signifiait être aimé. »
  D.mini('heartQ', (ctx, lt) => {
    const k = 1 + Math.sin(lt * 5) * 0.06, g = Math.min(1, lt / 1.6);
    ctx.save(); ctx.translate(-30, 0); ctx.scale(k, k);
    ctx.beginPath(); ctx.moveTo(0, 30); ctx.bezierCurveTo(-70, -15, -35, -70, 0, -32); ctx.bezierCurveTo(35, -70, 70, -15, 0, 30);
    const c = ['#F2567A', '#9b8f93'][0]; ctx.fillStyle = g < 1 ? c : c; ctx.globalAlpha *= 1 - g * 0.6; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = '#7a2a3a'; ctx.stroke(); ctx.restore();
    ctx.font = '800 64px Poppins'; ctx.fillStyle = '#FFB224'; ctx.strokeStyle = '#1d1d22'; ctx.lineWidth = 6; ctx.textAlign = 'center'; ctx.strokeText('?', 55, 22); ctx.fillText('?', 55, 22);
  });
  D.fx('thought', at('appris') - 0.2, at('pour', 2) - 0.1, { follow: 'dog', anchor: 'top', dy: -170, dx: 40, w: 250, h: 170, content: 'heartQ', tail: -1 });
  D.tint(at('jamais'), at('pour', 2), '#0b1430', 0.3, 0.5, 0.4);

  // « Pour lui, cet homme représentait tout ce qu'il connaissait. »
  D.camTo(at('pour', 2), at('tout'), { zoom: 1.25, cx: 470, cy: 1170 });
  dog.act(at('pour', 2), at('alors', 2) - 0.1, 'sit').face(at('pour', 2), -1).look(at('pour', 2), 0.8, -0.6).expr(at('pour', 2), 'neutral');
  D.fx('glow', at('homme', 3) - 0.2, at('alors', 2), { follow: 'man', anchor: 'center', dy: -40, r: 260, color: '#FFD27A', a: 0.45, under: true, silent: true });
  D.fx('rays', at('tout'), at('alors', 2), { follow: 'man', anchor: 'center', dy: -40, r: 330, color: '#FFD66B', a: 0.25, under: true, noPop: true, silent: true });
  // « C'était son seul repère, sa seule présence et sa seule source de nourriture. »
  const tags2 = [['repère,', 'REPÈRE', 1010], ['présence', 'PRÉSENCE', 945], ['source', 'NOURRITURE', 880]];
  for (const [w, txt, y] of tags2) D.fx('label', at(w), at('alors', 2), { at: [340, y], text: txt, size: 30, color: '#2F5D8A' });
  man.act(at('source') - 0.1, at('source') + 0.8, 'point');
  bowl.to(at('nourriture.', 2), at('nourriture.', 2) + 0.3, { full: 1 }, 'back');
  D.fx('dust', at('nourriture.', 2), at('nourriture.', 2) + 0.6, { at: [830, F - 30], seed: 'food', n: 6, color: '#C99A5A', scale: 0.5, silent: true });

  // « Alors, il continuait de lui rester fidèle. »
  man.face(at('alors', 2), -1).act(at('alors', 2), at('et', 3), 'cross').expr(at('alors', 2), 'neutral');
  dog.walk(at('alors', 2), at('rester'), 450).act(at('rester'), at('et', 3), 'sit').look(at('rester'), 0.8, -0.7);
  D.fx('particles', at('fidèle.'), at('coûtait'), { follow: 'dog', anchor: 'head', kind: 'heart', n: 3, spread: 60, silent: true });
  // « Même lorsque cette fidélité lui coûtait son bonheur. »
  dog.to(at('fidélité'), end('bonheur.'), { color: '#9C9690', ear: '#6A625C' }).expr(at('bonheur.'), 'sad');
  D.fx('particles', at('coûtait'), at('bonheur.') + 0.8, { follow: 'dog', anchor: 'center', kind: 'spark', n: 7, spread: 160, rise: 330, speed: 0.45, silent: true });
  D.fx('label', at('bonheur.'), at('et', 3), { at: [450, 960], text: 'BONHEUR', size: 30, color: '#8a8a8a' });
  D.fx('cross', end('bonheur.'), at('et', 3), { at: [450, 960], size: 46 });

  // « Et c'est là que cette histoire devient inquiétante. »
  D.camTo(at('et', 3), end('inquiétante.'), { zoom: 1.55, cx: 400, cy: 1210 }, 'sine');
  D.tint(at('et', 3), at('parce') + 0.2, '#05060c', 0.45, 1.2, 0.2);
  man.look(at('histoire'), 1, 0.4).expr(at('histoire'), 'angry');
  dog.act(at('et', 3), at('parce'), 'whimper');
  D.sfx(at('histoire') - 0.2, 'heartbeat', -30);

  // ══════════════ PARTIE 2 — les humains ══════════════
  const P2 = at('parce') - 0.15;
  D.dip(P2, 0.6);
  for (const e of [house, bowl, fence, nb, man, dog, st]) e.exit(P2, 'fade', 0.01);
  D.stage(P2, 'dark');
  D.camTo(P2, P2 + 0.01, { zoom: 1.55, cx: 480, cy: 1250 }, 'linear');
  D.camTo(P2 + 0.01, at('elles'), { zoom: 1.42, cx: 560, cy: 1230 }, 'sine');
  const B = D.actor('B', 'human', { x: 330, s: 1.18, color: '#8E2F2F', z: 3, expr: 'angry' });
  const A = D.actor('A', 'human', { x: 540, color: '#F2F2F2', z: 4, flip: 1 });
  B.enter(P2, 'fade', 0.2); A.enter(P2, 'fade', 0.2);
  // « Parce que les êtres humains font parfois exactement la même chose. »
  A.act(at('exactement') - 0.1, at('défendent') + 0.6, 'shield').expr(at('exactement'), 'determined');
  D.fx('thought', at('même', 2) - 0.2, at('défendent'), { follow: 'A', anchor: 'top', dy: -150, dx: 150, w: 230, h: 160, content: 'dogGuard', tail: -1 });
  D.mini('dogGuard', (ctx, lt, R) => { ctx.save(); ctx.translate(0, 60); R.drawActor(ctx, 'dog', { x: 0, s: 0.75, expr: 'angry' }, 'guard', lt, lt); ctx.restore(); });
  // « Certaines personnes défendent ceux qui les humilient. »
  B.act(at('défendent') + 0.2, at('humilient.') + 0.15, 'shout').talk(at('défendent') + 0.3, at('humilient.') + 0.05);
  D.fx('bubble', at('défendent') + 0.3, at('humilient.') + 0.05, { follow: 'B', anchor: 'top', dy: -60, dx: -40, text: '#@!', color: '#D8322C', tail: 1, size: 44 });
  A.act(at('humilient.') - 0.1, at('elles'), 'flinch').expr(at('humilient.'), 'scared');
  D.fx('label', at('humilient.') + 0.08, at('non'), { at: [440, 1040], text: 'HUMILIATION', size: 30 });
  // « Elles trouvent des excuses à ceux qui les manipulent. »
  const C = D.actor('C', 'human', { x: 1250, color: '#3C8C8C', z: 5 });
  C.walk(at('elles') - 0.6, at('excuses'), 850);
  A.face(at('elles'), 1).act(at('trouvent'), at('manipulent.') - 0.2, 'talk').talk(at('trouvent'), at('manipulent.') - 0.2).expr(at('trouvent'), 'happy');
  D.fx('bubble', at('excuses') - 0.1, at('manipulent.'), { follow: 'A', anchor: 'top', dy: -70, dx: 110, text: 'Il ne le pense pas…', tail: -1, size: 30 });
  C.expr(at('excuses'), 'surprised');
  const strings = D.actor('str', 'rope', { from: { id: 'B', anchor: 'hand' }, to: { id: 'A', anchor: 'top' }, tension: 1, width: 2.5, color: '#E6E6E6', noKnots: true, z: 6 });
  strings.enter(at('manipulent.') - 0.2, 'fade', 0.3).exit(at('non'), 'fade', 0.3);
  B.act(at('manipulent.') - 0.2, at('non'), 'reach').expr(at('manipulent.'), 'smug');
  D.fx('label', at('manipulent.'), at('non'), { at: [440, 980], text: 'MANIPULATION', size: 30 });
  // « Elles protègent même ceux qui leur font du mal. »
  C.act(at('protègent') - 0.1, end('mal.', 2), 'point').expr(at('protègent'), 'angry');
  A.act(at('même', 3), at('non') + 0.3, 'shield').expr(at('même', 3), 'determined');
  D.fx('label', at('mal.', 2), at('non'), { at: [440, 920], text: 'SOUFFRANCE', size: 30 });
  D.fx('mark', at('mal.', 2), at('non'), { follow: 'C', anchor: 'top', text: '?', dy: -20 });
  C.walk(at('non'), at('mais', 2), 1300);
  // « Non pas parce qu'elles aiment souffrir, »
  D.fx('words', at('aiment'), at('mais', 2), { at: [540, 1000], text: 'aimer souffrir', size: 54, color: '#ffffff' });
  D.fx('cross', at('souffrir', 2), at('mais', 2), { at: [540, 1000], size: 70 });
  A.expr(at('non'), 'sad');
  // « mais parce qu'elles finissent par confondre l'attachement avec l'amour. »
  const leash = D.actor('leash', 'rope', { from: { id: 'A', anchor: 'center' }, to: { id: 'B', anchor: 'hand' }, tension: 0.2, width: 7, color: '#B9A07A', z: 5 });
  leash.enter(at("l'attachement") - 0.1, 'fade', 0.3);
  B.act(at("l'attachement") - 0.1, D.duration, 'reach').expr(at("l'attachement"), 'neutral');
  const pB = D.actor('pB', 'point', { x: 380, y: 1000 }), pL = D.actor('pL', 'point', { x: 700, y: 1000 });
  D.fx('label', at("l'attachement"), at('elles', 3), { follow: 'pB', anchor: 'center', text: 'ATTACHEMENT', size: 32, color: '#7A6A55' });
  D.fx('label', at("l'amour"), at('elles', 3), { follow: 'pL', anchor: 'center', text: 'AMOUR', size: 32, color: '#D2486A' });
  const SW = end("l'amour") - 0.35;
  pB.to(SW, SW + 0.55, { x: 700 }); pL.to(SW, SW + 0.55, { x: 380 });
  pB.to(SW, SW + 0.27, { y: 940 }, 'out'); pB.to(SW + 0.27, SW + 0.55, { y: 1000 }, 'in');
  pL.to(SW, SW + 0.27, { y: 1060 }, 'out'); pL.to(SW + 0.27, SW + 0.55, { y: 1000 }, 'in');
  D.sfx(SW, 'whoosh', -28);
  D.fx('mark', SW + 0.4, at('elles', 3), { follow: 'A', anchor: 'top', text: '?', dy: -20 });
  // « Elles ont tellement peur de perdre quelqu'un »
  B.face(at('elles', 3), -1).walk(at('ont'), at('peur'), 260, { face: false });
  A.face(at('elles', 3), -1).walk(at('tellement'), at('peur') + 0.1, 400);
  A.act(at('peur') + 0.1, at('oublient'), 'cling').expr(at('peur'), 'scared');
  D.fx('sweat', at('peur'), at('oublient'), { follow: 'A', anchor: 'head', silent: true });
  D.sfx(at('peur'), 'heartbeat', -30);
  D.camTo(at('peur'), at('perdre'), { zoom: 1.4, cx: 360, cy: 1210 });
  // « qu'elles oublient tout ce qu'elles perdent en restant. »
  A.to(at('oublient'), end('restant.'), { color: '#8C8C8C', s: 0.88 }).expr(at('oublient'), 'sad');
  A.act(at('oublient'), at('elles', 4), 'sad');
  D.fx('particles', at('perdent'), at('elles', 4) + 0.4, { follow: 'A', anchor: 'center', kind: 'spark', n: 7, spread: 150, rise: 330, speed: 0.45, silent: true });
  D.camTo(at('en'), at('elles', 4), { zoom: 1.18, cx: 530, cy: 1190 });
  // « Elles préfèrent supporter une souffrance familière plutôt que d'affronter une liberté qu'elles ne connaissent pas. »
  const dark = D.actor('darkDoor', 'door', { x: 200, color: '#3a2626', label: 'SOUFFRANCE', z: 1 });
  const bright = D.actor('brightDoor', 'door', { x: 860, color: '#6B5A3C', label: 'LIBERTÉ', labelColor: '#2F9E5B', light: 0, z: 1 });
  dark.enter(at('souffrance') - 0.1, 'pop', 0.35);
  bright.enter(at('liberté') - 0.15, 'pop', 0.35).to(at('liberté'), at('liberté') + 0.6, { light: 1 });
  D.sfx(at('liberté'), 'sparkle', -28);
  A.face(at('liberté') - 0.05, 1).look(at('liberté'), 0.6, -0.2).expr(at('liberté'), 'surprised');
  A.face(at('connaissent') - 0.2, -1).walk(at('connaissent'), at('mais', 3) + 0.1, 360, { face: false }).expr(at('connaissent'), 'sad');
  leash.to(at('liberté'), at('liberté') + 0.2, { tension: 0.8 }).to(at('connaissent'), at('mais', 3), { tension: 0.1 });

  // ══════════════ PARTIE 3 — retiens bien ══════════════
  // « Mais retiens bien ceci : »
  D.camTo(at('mais', 3), at('ceci'), { zoom: 1.45, cx: 400, cy: 1200 });
  A.face(at('retiens'), 1).look(at('retiens'), 0, -0.1);
  D.fx('mark', at('ceci'), at('être', 2), { follow: 'A', anchor: 'top', text: '!', dy: -20 });
  D.stageTo(at('mais', 3), at('être', 2), { warm: 0.25 });
  // « Être fidèle à quelqu'un ne signifie pas devoir tout accepter. »
  D.camTo(at('être', 2), at('accepter.'), { zoom: 1.18, cx: 530, cy: 1190 });
  D.fx('label', at('fidèle', 2), at('et', 4), { at: [420, 960], text: 'FIDÉLITÉ', size: 32, color: '#2F9E5B' });
  D.fx('label', at('tout', 3), at('et', 4), { at: [700, 960], text: 'TOUT ACCEPTER', size: 32 });
  D.fx('cross', at('accepter.') + 0.2, at('et', 4), { at: [700, 960], size: 50 });
  A.act(at('tout', 3), at('et', 4), 'shrug').expr(at('tout', 3), 'determined');
  // « Et aimer une personne ne signifie pas devoir se perdre pour elle. »
  D.fx('label', at('aimer'), at('alors,', 3), { at: [420, 960], text: 'AIMER', size: 32, color: '#D2486A' });
  D.fx('label', at('devoir', 2), at('alors,', 3), { at: [700, 960], text: 'SE PERDRE', size: 32 });
  D.fx('cross', at('perdre', 2), at('alors,', 3), { at: [700, 960], size: 50 });
  A.to(at('devoir', 2), at('perdre', 2) + 0.5, { color: '#F2F2F2', s: 1.0 }).expr(at('devoir', 2), 'determined');
  D.fx('glow', at('devoir', 2), at('alors,', 3), { follow: 'A', anchor: 'center', r: 220, color: '#FFE08A', a: 0.45, under: true, silent: true });
  D.fx('particles', at('perdre', 2), at('alors,', 3), { follow: 'A', anchor: 'center', kind: 'spark', n: 6, spread: 160, rise: 200, silent: true });

  // « Alors, pose-toi cette question : »
  D.camTo(at('alors,', 3), at('question', 2), { zoom: 1.16, cx: 530, cy: 1180 });
  D.fx('mark', at('question', 2) - 0.1, D.duration, { follow: 'A', anchor: 'top', text: '?', dy: -20, size: 90 });
  // « Est-ce que tu restes parce que cette personne te rend heureux… »
  A.face(at('restes') - 0.1, -1).look(at('restes'), 0.6, -0.2).expr(at('restes'), 'neutral');
  D.fx('particles', at('heureux'), at('ou') + 0.3, { follow: 'A', anchor: 'head', kind: 'heart', n: 2, spread: 60, silent: true });
  D.fx('glow', at('personne', 2), at('ou'), { follow: 'B', anchor: 'center', r: 200, color: '#F2567A', a: 0.25, under: true, silent: true });
  // « Ou simplement parce que tu as peur de découvrir ta vie sans elle ? »
  A.face(at('ou'), 1).expr(at('peur', 2), 'scared');
  bright.to(at('vie'), at('sans'), { light: 1.25 });
  D.fx('rays', at('découvrir') - 0.2, D.duration, { follow: 'brightDoor', anchor: 'center', r: 520, color: '#FFD66B', a: 0.22, under: true, noPop: true, silent: true });
  A.walk(at('découvrir') - 0.1, at('sans') + 0.2, 560, { face: false });
  leash.to(at('découvrir'), at('sans') + 0.2, { tension: 1 });
  A.look(at('sans'), -1, 0).expr(at('sans'), 'sad');
  D.camTo(at('découvrir'), D.duration, { zoom: 1.2, cx: 540, cy: 1190 }, 'sine');
}
