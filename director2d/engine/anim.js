// anim.js — turns an actor's timeline (moves, actions, expressions, looks, held props, speech)
// into a pose for any time t. Everything is a pure function of t (deterministic, frame-exact).
'use strict';
(function () {
  const { clamp, lerp, smooth, EASE, rad, hash } = C2D;
  const L1 = 102, L2 = 96, SH = { x: 90, y: -404 };

  // two-bone IK, hand target in body coordinates (feet origin), elbow bends outwards
  function ik(side, tx, ty) {
    const sx = side * SH.x, sy = SH.y;
    let dx = tx - sx, dy = ty - sy;
    let d = Math.hypot(dx, dy);
    const maxd = L1 + L2 - 1, mind = Math.abs(L1 - L2) + 20;
    if (d > maxd) { dx *= maxd / d; dy *= maxd / d; d = maxd; }
    if (d < mind) { const k = mind / Math.max(d, 1e-3); dx *= k; dy *= k; d = mind; }
    const th = Math.atan2(side * dx, dy);                      // 0 = straight down, + = outwards
    const al = Math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1));
    const a = th + al;
    const ex = sx + side * Math.sin(a) * L1, ey = sy + Math.cos(a) * L1;
    const b = Math.atan2(side * (tx - ex), ty - ey);
    return [a * 180 / Math.PI, (a - b) * 180 / Math.PI];
  }

  const S = (side) => side === 'L' ? 1 : -1;  // anatomical side -> screen sign
  function setArm(p, side, a, e) { if (side === 'L') { p.aL = a; p.eL = e; } else { p.aR = a; p.eR = e; } }
  function setIK(p, side, x, y) { const r = ik(S(side), x, y); setArm(p, side, r[0], r[1]); }
  const other = s => s === 'L' ? 'R' : 'L';
  const osc = (t, f, ph = 0) => Math.sin(t * f * Math.PI * 2 + ph);

  // ---- action library: (p, lt, A) mutate the pose; lt = time since the action started ----
  const ACT = {
    idle(p, lt) { },
    talk(p, lt, A) { const s = A.side || 'R'; setArm(p, s, 22 + osc(lt, .7) * 10, 70 + osc(lt, 1.3) * 25); p.talking = true; },
    explain(p, lt, A) { setArm(p, 'R', 30 + osc(lt, .8) * 12, 80 + osc(lt, 1.1) * 30); setArm(p, 'L', 30 + osc(lt, .8, 2) * 12, 80 + osc(lt, 1.2, 1) * 30); p.talking = true; },
    point(p, lt, A) { const s = A.side || 'R', k = EASE.back(lt / .25); setArm(p, s, lerp(8, A.up ? 125 : 88, k), lerp(5, 0, k)); if (s === 'L') p.handL = 'point'; else p.handR = 'point'; p.lookX = (A.look !== undefined ? A.look : S(s) * .6); },
    pointUp(p, lt, A) { const s = A.side || 'R', k = EASE.back(lt / .25); setArm(p, s, lerp(8, 165, k), lerp(5, 8, k)); if (s === 'L') p.handL = 'point'; else p.handR = 'point'; p.lookY = -.6; },
    raiseHand(p, lt, A) { const s = A.side || 'R', k = EASE.back(lt / .3); setArm(p, s, lerp(8, 168, k), lerp(5, 12, k) + osc(lt, 2) * 6 * k); p.dy -= k * 6; },
    wave(p, lt, A) { const s = A.side || 'R', k = EASE.out(lt / .25); setArm(p, s, lerp(8, 140, k), lerp(5, 40 + osc(lt, 2.4) * 28, k)); },
    armsUp(p, lt) { const k = EASE.back(lt / .25); setArm(p, 'R', lerp(8, 150, k) + osc(lt, 3) * 6, 20); setArm(p, 'L', lerp(8, 150, k) + osc(lt, 3, 1) * 6, 20); },
    cheer(p, lt) { ACT.armsUp(p, lt); p.dy -= Math.abs(Math.sin(lt * 7)) * 40; },
    hips(p, lt) { const k = smooth(lt / .25); setArm(p, 'R', lerp(8, 42, k), lerp(5, 70, k)); setArm(p, 'L', lerp(8, 42, k), lerp(5, 70, k)); },
    crossArms(p, lt) { const k = smooth(lt / .25); setIK(p, 'R', lerp(-110, 40, k), lerp(-200, -300, k)); setIK(p, 'L', lerp(110, -40, k), lerp(-200, -296, k)); p.armFront = 'L'; },
    holdFront(p, lt, A) { const y = A.y || -300, w = A.w || 46; setIK(p, 'R', -w, y + osc(lt, .5) * 3); setIK(p, 'L', w, y + osc(lt, .5) * 3); },
    holdUp(p, lt, A) { const s = A.side || 'R', k = EASE.back(lt / .3); setIK(p, s, S(s) * lerp(110, 150, k), lerp(-220, -520, k)); },
    show(p, lt, A) { const s = A.side || 'R', k = EASE.back(lt / .3); setIK(p, s, S(s) * lerp(110, 60, k), lerp(-220, -330, k)); },
    give(p, lt, A) { const s = A.side || 'R', k = EASE.out(lt / (A.dur0 || .4)); setIK(p, s, S(s) * lerp(80, 200, k), lerp(-230, -320, k)); p.lean += S(s) * 3 * k; },
    reach(p, lt, A) { const s = A.side || 'R', k = EASE.out(lt / .35); setIK(p, s, S(s) * lerp(100, A.x || 200, k), lerp(-220, A.y || -380, k)); },
    hand(p, lt, A) { // generic: move a hand to (x,y) in body coords
      const s = A.side || 'R', k = EASE.inout(lt / (A.in || .3));
      setIK(p, s, lerp(S(s) * 100, A.x, k) + (A.jx ? osc(lt, A.jf || 3) * A.jx : 0), lerp(-210, A.y, k) + (A.jy ? osc(lt, A.jf || 3, 1.3) * A.jy : 0));
      if (A.hand) { if (s === 'L') p.handL = A.hand; else p.handR = A.hand; }
    },
    hands(p, lt, A) { // both hands to targets
      const k = EASE.inout(lt / (A.in || .3));
      setIK(p, 'R', lerp(-100, A.rx, k) + (A.jx ? osc(lt, A.jf || 3) * A.jx : 0), lerp(-210, A.ry, k) + (A.jy ? osc(lt, A.jf || 3, 1) * A.jy : 0));
      setIK(p, 'L', lerp(100, A.lx, k) + (A.jx ? osc(lt, A.jf || 3, 2) * A.jx : 0), lerp(-210, A.ly, k) + (A.jy ? osc(lt, A.jf || 3, 3) * A.jy : 0));
    },
    write(p, lt, A) { const s = A.side || 'R', k = smooth(lt / .25), x0 = S(s) * (A.x !== undefined ? Math.abs(A.x) : 40), y0 = A.y || -262;
      setIK(p, s, lerp(S(s) * 100, x0 + osc(lt, 1.4) * 26 - S(s) * ((lt * 30) % 60), k), lerp(-210, y0 + Math.abs(osc(lt, 4)) * 8, k));
      setIK(p, other(s), -S(s) * 70, -250); p.lookY = .7; p.lookX = S(s) * .25; p.headTilt = S(s) * 4; },
    cut(p, lt, A) { const s = A.side || 'R'; setIK(p, s, S(s) * 40, -320); setIK(p, other(s), -S(s) * 30, -300); p.lookY = .6; p.snip = Math.abs(osc(lt, 2.5)); },
    tear(p, lt, A) { const k = EASE.out((lt - (A.at || .3)) / .25); const w = 30 + Math.max(0, k) * 60; setIK(p, 'R', -w, -320 - Math.max(0, k) * 20); setIK(p, 'L', w, -320 - Math.max(0, k) * 20); p.lookY = .5; },
    facepalm(p, lt, A) { const s = A.side || 'R', k = EASE.out(lt / .2); setIK(p, s, lerp(S(s) * 100, S(s) * 10, k), lerp(-210, -540, k)); p.headTilt = S(s) * 6 * k; p.lookY = .4; },
    think(p, lt, A) { const s = A.side || 'R', k = EASE.out(lt / .3); setIK(p, s, lerp(S(s) * 100, S(s) * 30, k), lerp(-210, -455, k)); setIK(p, other(s), -S(s) * 30, -300); p.lookY = -.5; p.lookX = -S(s) * .5; p.headTilt = -S(s) * 5; },
    cryHands(p, lt) { setIK(p, 'R', -45, -500 + osc(lt, 3) * 6); setIK(p, 'L', 45, -500 + osc(lt, 3, 1) * 6); p.dy += Math.abs(osc(lt, 3)) * 4; },
    laugh(p, lt) { setIK(p, 'R', -60, -250); setIK(p, 'L', 60, -250); p.dy += Math.abs(osc(lt, 4.5)) * 8; p.lean += osc(lt, 2.2) * 3; p.headTilt = osc(lt, 2.2) * 5; },
    shock(p, lt) { const k = EASE.back(lt / .18); setArm(p, 'R', lerp(8, 70, k), lerp(5, 120, k)); setArm(p, 'L', lerp(8, 70, k), lerp(5, 120, k)); p.dy -= Math.sin(clamp(lt / .3, 0, 1) * Math.PI) * 50; p.handR = p.handL = 'open'; },
    scared(p, lt) { setIK(p, 'R', -50, -430 + osc(lt, 8) * 5); setIK(p, 'L', 50, -430 + osc(lt, 8, 1) * 5); p.dy += 20; p.lean += osc(lt, 9) * 1.2; },
    shrug(p, lt) { const k = EASE.back(lt / .25); setArm(p, 'R', lerp(8, 55, k), lerp(5, 120, k)); setArm(p, 'L', lerp(8, 55, k), lerp(5, 120, k)); p.headTilt = 8 * k; p.headDy = 10 * k; },
    clap(p, lt) { const o = Math.abs(osc(lt, 2.6)) * 40; setIK(p, 'R', -10 - o, -330); setIK(p, 'L', 10 + o, -330); },
    eat(p, lt, A) { const s = A.side || 'R', ph = (lt * (A.f || 1.1)) % 1; const k = ph < .5 ? EASE.inout(ph * 2) : EASE.inout(2 - ph * 2);
      setIK(p, s, S(s) * lerp(80, 58, k), lerp(-250, -440, k)); p.mouth = k > .7 ? 'o' : null; p.lookY = .3; },
    elbow(p, lt, A) { const s = A.side || 'L', ph = (lt * (A.f || 1.1)) % 1; const k = ph < .5 ? EASE.inout(ph * 2) : EASE.inout(2 - ph * 2);
      setArm(p, s, 30 + k * 50, 150 - k * 10); p.lean += S(s) * k * 4; },
    strum(p, lt, A) { const s = A.side || 'R'; // strumming hand on the body of the guitar, fretting hand on the neck
      setIK(p, s, S(s) * 20 + osc(lt, 3) * 4, -270 + osc(lt, 3) * 18); setIK(p, other(s), -S(s) * 190, -350); p.lookY = .4; p.lookX = -S(s) * .3; },
    typing(p, lt) { setIK(p, 'R', -50 + osc(lt, 3) * 8, -268 + Math.abs(osc(lt, 5)) * 6); setIK(p, 'L', 50 + osc(lt, 3, 1) * 8, -268 + Math.abs(osc(lt, 5, 1)) * 6); p.lookY = .2; },
    mouse(p, lt, A) { const s = A.side || 'R'; setIK(p, s, S(s) * (110 + osc(lt, .8) * 10), -262 + osc(lt, 1.1) * 4); setIK(p, other(s), -S(s) * 40, -262); },
    press(p, lt, A) { const s = A.side || 'R', k = EASE.out(lt / .25); setIK(p, s, S(s) * lerp(100, A.x || 60, k), lerp(-210, A.y || -270, k) + (lt > .25 && lt < .5 ? 6 : 0)); p.lookY = .5; },
    slam(p, lt, A) { const ph = (lt * (A.f || 1.6)) % 1; const k = ph < .6 ? EASE.out(ph / .6) : 1 - EASE.in((ph - .6) / .4);
      setIK(p, 'R', -40, lerp(-280, -400, 1 - k)); setIK(p, 'L', 40, lerp(-280, -400, 1 - k)); p.lean = 0; p.dy += (1 - k) * -10; p.lookY = .6; },
    saw(p, lt, A) { const s = A.side || 'R'; setIK(p, s, S(s) * 40 + osc(lt, 2.2) * 50, -270); setIK(p, other(s), -S(s) * 70, -262); p.lookY = .6; p.dy += Math.abs(osc(lt, 2.2)) * 3; },
    hangUp(p, lt, A) { const s = A.side || 'R', k = EASE.inout(lt / .5); setIK(p, s, S(s) * lerp(60, 140, k), lerp(-320, -560, k)); setIK(p, other(s), -S(s) * 40, -300); p.lookY = -.4; p.lookX = S(s) * .6; },
    stretch(p, lt) { ACT.armsUp(p, lt); },
    nod(p, lt) { p.headDy = Math.abs(osc(lt, 2.2)) * 10; p.lookY = .2; },
    shakeHead(p, lt) { p.lookX = osc(lt, 2.4) * .7; p.headTilt = osc(lt, 2.4) * 3; },
    lookAround(p, lt) { p.lookX = osc(lt, .7) * .8; },
    jump(p, lt) { p.dy -= Math.abs(Math.sin(lt * 6)) * 60; setArm(p, 'R', 60, 20); setArm(p, 'L', 60, 20); },
    sit(p, lt) { p.sit = 1; },
    sneak(p, lt) { p.dy += 30; p.lean = 4; setIK(p, 'R', -80, -380); setIK(p, 'L', 90, -380); },
    proud(p, lt) { ACT.hips(p, lt); p.dy -= 4; p.headTilt = -4; },
    bow(p, lt) { p.lean = 0; p.headDy = 30 * smooth(lt / .3); p.lookY = .6; },
    present(p, lt, A) { const s = A.side || 'R', k = EASE.back(lt / .3); setArm(p, s, lerp(8, 60, k), lerp(5, 40, k)); p.lookX = S(s) * .5; p.handR = s === 'R' ? 'open' : p.handR; },
    pushDown(p, lt, A) { ACT.slam(p, lt, A); },
    rub(p, lt, A) { const s = A.side || 'L'; setIK(p, s, S(s) * 60 + osc(lt, 3) * 30, -260); p.lookY = .6; },
    dance(p, lt) { setArm(p, 'R', 60 + osc(lt, 2) * 40, 60); setArm(p, 'L', 60 - osc(lt, 2) * 40, 60); p.dy -= Math.abs(osc(lt, 2)) * 20; p.lean = osc(lt, 1) * 6; },
    fall(p, lt) { const k = EASE.in(lt / .4); p.lean = -80 * k; p.dy += 40 * k; setArm(p, 'R', 120, 20); setArm(p, 'L', 120, 20); },
    hide(p, lt) { ACT.scared(p, lt); },
    hug(p, lt) { setIK(p, 'R', -150, -330); setIK(p, 'L', 150, -330); },
  };

  // ---- gait ------------------------------------------------------------------
  function gait(p, phase, kind, dir, amt) {
    const run = kind === 'run';
    const sL = Math.sin(phase), sR = Math.sin(phase + Math.PI);
    const lift = run ? 46 : 26;
    p.liftL = Math.max(0, sL) * lift * amt; p.liftR = Math.max(0, sR) * lift * amt;
    p.stepL = sL * (run ? 14 : 8) * amt; p.stepR = sR * (run ? 14 : 8) * amt;
    p.dy -= Math.abs(Math.sin(phase)) * (run ? 18 : 9) * amt;
    p.lean += dir * (run ? 7 : 2) * amt;
    p.aR = lerp(p.aR, 10 + sL * (run ? 40 : 22), amt); p.eR = lerp(p.eR, run ? 70 : 12, amt);
    p.aL = lerp(p.aL, 10 + sR * (run ? 40 : 22), amt); p.eL = lerp(p.eL, run ? 70 : 12, amt);
  }

  // ---- resolve actor at time t ----------------------------------------------
  function basePose() {
    return { aR: 7, eR: 5, aL: 7, eL: 5, lean: 0, dy: 0, headTilt: 0, headDy: 0, lookX: 0, lookY: 0, liftL: 0, liftR: 0, stepL: 0, stepR: 0,
      sit: 0, squash: 1, blink: 0, mouthOpen: 0, talking: false, handR: 'fist', handL: 'fist', expr: 'neutral', mouth: null };
  }

  function lastBefore(evs, key, t) { let r = null; for (const e of evs) { if (e.t <= t && e[key] !== undefined) r = e; } return r; }

  function actorAt(A, t, seed) {
    const evs = A.track || [];
    const p = basePose();
    // position: base + moves
    let x = A.x || 0, y = A.y || 0, s = A.s || 1, moving = null, mvAmt = 0, dir = 0, dist = 0;
    for (const e of evs) {
      if (e.to === undefined) continue;
      const d = e.dur || .8, k0 = (t - e.t) / d;
      const tx = Array.isArray(e.to) ? e.to[0] : e.to, ty = Array.isArray(e.to) ? (e.to[1] !== undefined ? e.to[1] : y) : y;
      if (t < e.t) break;
      const ease = EASE[e.ease || (e.gait === 'slide' ? 'inout' : 'linear')];
      const k = ease(k0);
      const nx = lerp(x, tx, k), ny = lerp(y, ty, k);
      if (k0 < 1) { moving = e; dir = Math.sign(tx - x); dist = Math.hypot(nx - x, ny - y); mvAmt = clamp(Math.min(k0, 1 - k0) * 8, 0, 1); }
      x = nx; y = ny;
    }
    for (const e of evs) { if (e.s !== undefined && e.t <= t) { const k = EASE.inout((t - e.t) / (e.dur || .4)); s = lerp(s, e.s, k); } }
    // breathing + blink
    p.dy += Math.sin(t * 2.2 + seed) * 2.5;
    const bp = 2.6 + hash(seed) * 1.6, bt = (t + hash(seed + 1) * 3) % bp;
    p.blink = bt < .12 ? Math.sin(bt / .12 * Math.PI) : 0;
    // expression, look
    const ex = lastBefore(evs, 'expr', t); p.expr = ex ? ex.expr : (A.expr || 'neutral');
    const lk = evs.filter(e => e.look !== undefined && e.t <= t);
    let look = A.look || 0, lookY = A.lookY || 0;
    for (const e of lk) { const k = smooth((t - e.t) / .2); look = lerp(look, e.look, k); if (e.lookY !== undefined) lookY = lerp(lookY, e.lookY, k); }
    // action blending
    const acts = evs.filter(e => e.act !== undefined);
    let cur = { act: A.act || 'idle', t: -99 }, prev = null;
    for (const e of acts) { if (e.t <= t) { prev = cur; cur = e; } }
    if (cur.dur && t > cur.t + cur.dur) { prev = cur; cur = { act: cur.then || 'idle', t: cur.t + cur.dur }; }
    const pc = Object.assign(basePose(), { dy: 0 });
    (ACT[cur.act] || ACT.idle)(pc, t - cur.t, cur);
    let pose = pc;
    if (prev) {
      const pp = Object.assign(basePose(), { dy: 0 });
      (ACT[prev.act] || ACT.idle)(pp, t - prev.t, prev);
      const k = smooth((t - cur.t) / .22);
      pose = blend(pp, pc, k);
    }
    for (const k of ['aR', 'eR', 'aL', 'eL', 'lean', 'headTilt', 'headDy', 'liftL', 'liftR', 'stepL', 'stepR', 'sit', 'squash']) p[k] = pose[k];
    p.dy += pose.dy;
    for (const k of ['handR', 'handL', 'talking', 'mouth', 'armFront', 'snip']) if (pose[k]) p[k] = pose[k];
    p.lookX = pose.lookX !== 0 ? lerp(look, pose.lookX, .85) : look;
    p.lookY = pose.lookY !== 0 ? pose.lookY : lookY;
    if (moving) { const g = moving.gait || 'walk'; if (g !== 'slide') gait(p, dist / (g === 'run' ? 70 : 55) * Math.PI, g, dir, mvAmt); if (!lk.some(e => e.t >= moving.t)) p.lookX = lerp(p.lookX, dir * .7, mvAmt); }
    // sitting / back view (state flags that persist across actions)
    let sit = A.sit || 0; for (const e of evs) if (e.sit !== undefined && e.t <= t) sit = lerp(sit, e.sit, smooth((t - e.t) / .25));
    if (sit > 0) p.sit = Math.max(p.sit, sit);
    let back = A.back || false; for (const e of evs) if (e.back !== undefined && e.t <= t) back = e.back; p.back = back;
    // speech
    for (const e of evs) { if (e.talk !== undefined && t >= e.t && t < e.t + e.talk) { p.talking = true; } }
    if (p.talking) p.mouthOpen = Math.abs(Math.sin(t * 13 + seed) * Math.sin(t * 7.1 + seed * 2));
    // held props
    const holds = { L: A.holdL || null, R: A.holdR || null };
    for (const e of evs) { if (e.hold && e.t <= t) { if ('L' in e.hold) holds.L = e.hold.L; if ('R' in e.hold) holds.R = e.hold.R; } }
    p.propL = holds.L; p.propR = holds.R;
    let chest = A.chest || null; for (const e of evs) if (e.chest !== undefined && e.t <= t) chest = e.chest; p.chestProp = chest;
    // pop-in / exit
    let alpha = 1, popS = 1;
    if (A.enter === 'pop') { const k = (t - (A.enterAt || 0)) / .3; popS = k < 0 ? 0 : EASE.back(k); }
    for (const e of evs) if (e.alpha !== undefined && e.t <= t) alpha = lerp(alpha, e.alpha, smooth((t - e.t) / .4));
    if (A.until !== undefined && t > A.until) alpha = 0;
    if (A.from !== undefined && t < A.from) alpha = 0;
    // symbols
    const syms = evs.filter(e => e.sym && t >= e.t && t < e.t + (e.symDur || 1.1)).map(e => ({ sym: e.sym, age: t - e.t }));
    if (A.squashOn) for (const e of evs) if (e.squash !== undefined && e.t <= t) p.squash = lerp(1, e.squash, EASE.out((t - e.t) / .15));
    for (const e of evs) { if (e.hop !== undefined && t >= e.t && t < e.t + .35) p.dy -= Math.sin((t - e.t) / .35 * Math.PI) * e.hop; }
    for (const e of evs) { if (e.shiver !== undefined && t >= e.t && t < e.t + e.shiver) p.lean += Math.sin(t * 60) * 1.5; }
    return { x, y, s: s * popS, pose: p, alpha, syms, flip: A.flip };
  }

  function blend(a, b, k) {
    const o = Object.assign({}, b);
    for (const key of ['aR', 'eR', 'aL', 'eL', 'lean', 'headTilt', 'headDy', 'lookX', 'lookY', 'liftL', 'liftR', 'stepL', 'stepR', 'sit', 'squash', 'dy']) o[key] = lerp(a[key] || 0, b[key] || 0, k);
    if (k < .5) for (const key of ['handR', 'handL']) o[key] = a[key];
    return o;
  }

  window.ANIM = { actorAt, ACT, ik };
})();
