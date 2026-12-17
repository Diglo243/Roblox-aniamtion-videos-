// fable2d — word-by-word captions in the reference style: white heavy sans, thin dark outline + soft
// shadow, keywords in gold, quotes in italics; the clause builds up word by word and clears per group.
import { W, clamp, ease, mixc } from './core.js';

export function makeCaptions(words, style = {}) {
  const st = { size: 70, y: 300, maxW: 800, lh: 1.14, color: '#FFFFFF', hl: '#FFC531', upper: false, mode: 'top', ...style };
  if (st.mode === 'bottom-caps') Object.assign(st, { upper: true, y: style.y || 1560, hl: style.hl || '#F2453A', size: style.size || 58 });
  const groups = [];
  words.forEach((w, i) => { if (!groups.length || w.brk) groups.push([]); groups[groups.length - 1].push(i); });
  const layouts = new Map();
  function layout(ctx, g) {
    if (layouts.has(g)) return layouts.get(g);
    const lines = [[]]; let lw = 0;
    const sp = (it) => { ctx.font = `${it ? 'italic ' : ''}800 ${st.size}px Poppins`; return ctx.measureText(' ').width; };
    for (const i of g) {
      const w = words[i], s = st.upper ? w.text.toUpperCase() : w.text;
      ctx.font = `${w.it ? 'italic ' : ''}800 ${st.size}px Poppins`;
      const ww = ctx.measureText(s).width, gap = lines[lines.length - 1].length ? sp(w.it) : 0;
      if (lw + gap + ww > st.maxW && lines[lines.length - 1].length) { lines.push([]); lw = 0; }
      const L = lines[lines.length - 1]; L.push({ i, s, w: ww, x: lw + (L.length ? sp(w.it) : 0) }); lw = L[L.length - 1].x + ww; L.width = lw;
    }
    layouts.set(g, lines); return lines;
  }
  return function draw(ctx, t) {
    let gi = -1;
    for (let k = 0; k < groups.length; k++) if (t >= words[groups[k][0]].t0 - 0.06) gi = k;
    if (gi < 0) return;
    const g = groups[gi], last = words[g[g.length - 1]];
    const next = groups[gi + 1] ? words[groups[gi + 1][0]].t0 - 0.06 : Infinity;
    const holdEnd = Math.min(next, Math.max(last.t1 + 1.6, next === Infinity ? last.t1 + 2.5 : 0));
    if (t > holdEnd) return;
    const lines = layout(ctx, g);
    ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    const lh = st.size * st.lh, y0 = st.mode === 'bottom-caps' ? st.y : st.y;
    lines.forEach((L, li) => {
      const x0 = W / 2 - L.width / 2, y = y0 + li * lh;
      for (const it of L) {
        const w = words[it.i];
        const k = clamp((t - (w.t0 - 0.06)) / 0.14); if (k <= 0) continue;
        const kk = ease.out(k), col = mixc('#8a8a8a', w.hl ? st.hl : st.color, kk);
        ctx.font = `${w.it ? 'italic ' : ''}800 ${st.size}px Poppins`;
        ctx.save(); ctx.globalAlpha = 0.35 + 0.65 * kk;
        const cx = x0 + it.x + it.w / 2, sc = 0.92 + 0.08 * kk;
        ctx.translate(cx, y); ctx.scale(sc, sc);
        ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = st.size * 0.16; ctx.shadowOffsetY = st.size * 0.07;
        ctx.lineJoin = 'round'; ctx.lineWidth = st.size * 0.13; ctx.strokeStyle = '#141418';
        ctx.strokeText(it.s, -it.w / 2, 0);
        ctx.shadowColor = 'transparent';
        ctx.fillStyle = col; ctx.fillText(it.s, -it.w / 2, 0);
        ctx.restore();
      }
    });
  };
}
