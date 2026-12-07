// National flags (francophone Africa) as flat SVG, for the « Pourquoi c'est horrible de naître <pays> » videos.
// flagSVG(code, x, y, w, h) draws the flag in the box; used for wall flags and for flag-coloured t-shirts.
const f = (n) => (Math.round(n * 10) / 10).toString();
function star(cx, cy, R, fill) { const r = R * 0.4; let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r : R; d += (i ? 'L' : 'M') + f(cx + Math.cos(a) * rr) + ',' + f(cy + Math.sin(a) * rr); } return `<path d="${d}Z" fill="${fill}"/>`; }
const rect = (x, y, w, h, c) => `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" fill="${c}"/>`;
const vert = (cs) => (x, y, w, h) => cs.map((c, i) => rect(x + i * w / cs.length, y, w / cs.length + 0.5, h, c)).join('');
const horz = (cs) => (x, y, w, h) => cs.map((c, i) => rect(x, y + i * h / cs.length, w, h / cs.length + 0.5, c)).join('');

export const FLAGS = {
  // RDC: sky blue, red diagonal band edged in yellow, yellow star top-left
  cd: { name: 'RDC', colors: ['#007fff', '#ce1021', '#f7d618'], draw: (x, y, w, h) => rect(x, y, w, h, '#007fff') +
    `<path d="M${f(x)},${f(y + h * 0.78)}L${f(x + w * 0.82)},${f(y)}L${f(x + w)},${f(y)}L${f(x + w)},${f(y + h * 0.22)}L${f(x + w * 0.18)},${f(y + h)}L${f(x)},${f(y + h)}Z" fill="#f7d618"/>` +
    `<path d="M${f(x)},${f(y + h * 0.88)}L${f(x + w * 0.9)},${f(y)}L${f(x + w)},${f(y)}L${f(x + w)},${f(y + h * 0.12)}L${f(x + w * 0.1)},${f(y + h)}L${f(x)},${f(y + h)}Z" fill="#ce1021"/>` + star(x + w * 0.17, y + h * 0.24, h * 0.17, '#f7d618') },
  // Congo-Brazzaville: green / yellow / red diagonal
  cg: { name: 'Congo', colors: ['#009543', '#fbde4a', '#dc241f'], draw: (x, y, w, h) => rect(x, y, w, h, '#fbde4a') + `<path d="M${f(x)},${f(y)}H${f(x + w * 0.68)}L${f(x)},${f(y + h)}Z" fill="#009543"/><path d="M${f(x + w)},${f(y)}V${f(y + h)}H${f(x + w * 0.32)}Z" fill="#dc241f"/>` },
  fr: { name: 'France', colors: ['#0055a4', '#ffffff', '#ef4135'], draw: vert(['#0055a4', '#ffffff', '#ef4135']) },
  ci: { name: "Côte d'Ivoire", colors: ['#f77f00', '#ffffff', '#009e60'], draw: vert(['#f77f00', '#ffffff', '#009e60']) },
  cm: { name: 'Cameroun', colors: ['#007a5e', '#ce1126', '#fcd116'], draw: (x, y, w, h) => vert(['#007a5e', '#ce1126', '#fcd116'])(x, y, w, h) + star(x + w / 2, y + h / 2, h * 0.16, '#fcd116') },
  sn: { name: 'Sénégal', colors: ['#00853f', '#fdef42', '#e31b23'], draw: (x, y, w, h) => vert(['#00853f', '#fdef42', '#e31b23'])(x, y, w, h) + star(x + w / 2, y + h / 2, h * 0.16, '#00853f') },
  gn: { name: 'Guinée', colors: ['#ce1126', '#fcd116', '#009460'], draw: vert(['#ce1126', '#fcd116', '#009460']) },
  ml: { name: 'Mali', colors: ['#14b53a', '#fcd116', '#ce1126'], draw: vert(['#14b53a', '#fcd116', '#ce1126']) },
  bf: { name: 'Burkina Faso', colors: ['#ef2b2d', '#009e49', '#fcd116'], draw: (x, y, w, h) => horz(['#ef2b2d', '#009e49'])(x, y, w, h) + star(x + w / 2, y + h / 2, h * 0.17, '#fcd116') },
  bj: { name: 'Bénin', colors: ['#008751', '#fcd116', '#e8112d'], draw: (x, y, w, h) => rect(x, y, w * 0.4, h, '#008751') + rect(x + w * 0.4, y, w * 0.6, h / 2, '#fcd116') + rect(x + w * 0.4, y + h / 2, w * 0.6, h / 2, '#e8112d') },
  // Algérie: green | white halves, red crescent + star in the centre
  ma: { name: 'Maroc', colors: ['#c1272d', '#006233'], draw: (x, y, w, h) => { const cx = x + w / 2, cy = y + h / 2 + h * 0.02, r = h * 0.26; let d = ''; for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * 4 * Math.PI / 5; d += (i ? 'L' : 'M') + f(cx + Math.cos(a) * r) + ',' + f(cy + Math.sin(a) * r); } return rect(x, y, w, h, '#c1272d') + `<path d="${d}Z" fill="none" stroke="#006233" stroke-width="${f(h * 0.045)}" stroke-linejoin="miter"/>`; } },
  dz: { name: 'Algérie', colors: ['#006233', '#ffffff', '#d21034'], draw: (x, y, w, h) => { const cx = x + w / 2, cy = y + h / 2, R = h * 0.25, r = R * 0.78, ix = cx + R * 0.22; const circ = (X, Y, Rr) => `M${f(X - Rr)},${f(Y)}a${f(Rr)},${f(Rr)} 0 1,0 ${f(2 * Rr)},0a${f(Rr)},${f(Rr)} 0 1,0 ${f(-2 * Rr)},0Z`; return rect(x, y, w / 2 + 0.5, h, '#006233') + rect(x + w / 2, y, w / 2, h, '#ffffff') + `<path d="${circ(cx, cy, R)}${circ(ix, cy, r)}" fill="#d21034" fill-rule="evenodd"/>` + star(cx + R * 0.5, cy, R * 0.4, '#d21034'); } },
  tg: { name: 'Togo', colors: ['#006a4e', '#ffce00', '#d21034'], draw: (x, y, w, h) => horz(['#006a4e', '#ffce00', '#006a4e', '#ffce00', '#006a4e'])(x, y, w, h) + rect(x, y, w * 0.4, h * 0.6, '#d21034') + star(x + w * 0.2, y + h * 0.3, h * 0.13, '#ffffff') },
};
export function flagSVG(code, x, y, w, h) { const F = FLAGS[code]; return F ? F.draw(x, y, w, h) : ''; }
