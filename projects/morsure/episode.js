/* « Bite Test » : 7 mâchoires × 10 objets. Chaque cran = [image de début, image de la morsure ou de la casse] à 30 i/s. */
const EP = {
  lang: 'en', loop: 2887, end: 2894,
  items: ['marshmallow', 'carrot', 'finger', 'icicle', 'walnut', 'femur', 'shell', 'brick', 'ball', 'pipe'],
  names: { en: { human: 'Human', dog: 'Dog', hyena: 'Hyena', shark: 'Great White', hippo: 'Hippo', croc: 'Crocodile', trex: 'T. Rex' }, fr: { human: 'Humain', dog: 'Chien', hyena: 'Hyène', shark: 'Requin blanc', hippo: 'Hippo', croc: 'Crocodile', trex: 'T. Rex' } },
  champs: [
    { id: 'human', fail: 1, rungs: [[0, 18], [30, 50], [63, 117], [137, 169], [182, 260]] },
    { id: 'dog', fail: 1, rungs: [[308, 342], [355, 372], [384, 423], [443, 465], [478, 512], [525, 605]] },
    { id: 'hyena', fail: 1, rungs: [[652, 686], [699, 716], [729, 767], [787, 810], [822, 846], [859, 894], [907, 988]] },
    { id: 'shark', fail: 1, rungs: [[1035, 1069], [1082, 1098], [1110, 1143], [1163, 1182], [1195, 1219], [1231, 1256], [1269, 1306], [1318, 1401]] },
    { id: 'hippo', fail: 1, rungs: [[1448, 1482], [1494, 1510], [1523, 1555], [1576, 1595], [1608, 1628], [1641, 1666], [1679, 1705], [1717, 1754], [1767, 1851]] },
    { id: 'croc', fail: 1, rungs: [[1898, 1932], [1945, 1961], [1973, 2006], [2026, 2045], [2058, 2078], [2091, 2113], [2125, 2151], [2164, 2190], [2203, 2242], [2254, 2340]] },
    { id: 'trex', fail: 0, rungs: [[2387, 2421], [2434, 2449], [2462, 2494], [2515, 2534], [2547, 2567], [2580, 2601], [2614, 2636], [2649, 2671], [2684, 2707], [2720, 2814]] }
  ]
};
