/* Aperçu muet du style « cahier » — sert aussi de modèle pour un nouveau projet. */
'use strict';
const DUR = 11, B = i => i * 640;
const TITLE = { l1: 'Mon nouveau style', l2: 'signé Pixel', out: 2.5 };
const CAM = [[0, 0], [3.0, B(1), .01, 'page'], [6.9, B(3), .01], [8.9, B(4), .01, 'page']]; // [t, x, durée, 'page' = page tournée]
const PORTALS = [{ a: 4.6, b: 5.5, dir: 1, inn: 2 }, { a: 6.9, b: 7.8, dir: -1, inn: 2 }], INNER = [[5.5, 6.9, 2]];
const ZM = [[.6, 1.07, 230, 720], [2.4, 1, 288, 760], [3.8, 1.08, 200, 720], [4.35, 1, 288, 760, .2], [5.9, 1.06, 288, 640], [6.6, 1, 288, 512, .25], [8.0, 1.06, 380, 760], [8.7, 1, 288, 760, .2], [9.7, 1.08, 288, 720]];
const NIGHT = [[0, 0]], SHAKE = [], SFX = [[3.0, 'pan', 0], [4.6, 'dive', 1], [6.9, 'dive', -1], [8.9, 'pan', 0], [10.1, 'boom', 0]];
const SC = [], scene = (i, back, front, inner) => SC[i] = { back, front, inner }; const sky = () => {};
const jig = (a, b, h = 22) => T > a && T < b ? Math.abs(Math.sin((T - a) * 7.5)) * h : 0;
function hero() {
  if (T < 3) nino({ mark: true, x: 200, face: T < .7 ? 'smile' : T < 1.6 ? 'star' : 'joy', arms: T < 1.2 ? ['down', 'chin'] : ['hips', 'up'], look: .6, lookY: -.5, hop: jig(1.6, 2.4) });
  else if (T < 6.5) nino({ mark: true, x: B(1) + 200, face: T < 3.9 ? 'neutral' : 'worry', arms: ['down', 'chin'], look: .7 });
  else if (T < 8.9) nino({ mark: true, x: B(3) + 170, face: T < 8.2 ? 'smile' : 'shock', arms: T < 8.2 ? ['down', 'fwd'] : ['head', 'head'], look: .8 });
  else nino({ mark: true, x: B(4) + 200, face: 'happy', arms: ['up', [84, 4]], hop: jig(9.4, 11) });
}
scene(0, () => { sketch(.5, 1.0, () => at(400, 420, () => I.speech(108, 74, -60, 150)), {}); if (T > 1.5) pop(1.5, 9, 400, 415, () => pawPrint(), { s: 1.7 }); pixel(430, 915, 1.15, { flip: true, look: 1, happy: T > 1.6 }); });
scene(1, () => { pixel(465, 915, .9, { pose: 'sleep' }); sketch(3.45, .7, () => at(400, 430, () => I.house('#7b3fe4'), 0, 2.1), {}); note(4.0, 9, 445, 480, 'trop cher !', 450, 610); });
scene(2, () => { for (let i = 0; i < 12; i++) { const a = T * 1.4 + i * .52; at(288 + Math.cos(a) * 200, 480 + Math.sin(a) * 90, i % 2 ? I.bill : I.doc, a, .8); } nino({ x: 288, face: 'shock', arms: ['head', 'head'], sweat: true }); pixel(470, 915, .8, { look: -1 }); }, null, true);
scene(3, () => { gomme(8.0, .8, 330, 640, 160, 290, () => lila({ x: 410, face: T < 8 ? 'joy' : 'worry', arms: ['fwd', 'wave2'] })); pixel(70, 915, .6, { look: 1 }); });
POSE.wave2 = [66, -66];
scene(4, () => { lila({ x: 372, face: 'happy', arms: [[84, 4], 'up'], hop: jig(9.5, 11) }); pixel(500, 915, .8, { flip: true, happy: true }); confetti(9.4, 11, 288, 60, 560, 700, 40); sketch(9.4, .5, () => at(288, 430, () => I.heart(2)), {}); });
