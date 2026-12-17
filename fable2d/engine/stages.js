// fable2d — theatre backdrops (side-view stage, floor at FLOOR, dark band at the bottom like the references).
import { W, H, FLOOR, shade, rgba, mixc, lerp, rng, hash } from './core.js';
import { ellipse, circle, rrect, shape, glow } from './draw.js';

const S = Math.sin, PI = Math.PI;
export const STAGES = {};

function floor(ctx, top, band, bottom = '#141217') {
  ctx.fillStyle = top; ctx.fillRect(0, FLOOR, W, 140);
  const g = ctx.createLinearGradient(0, FLOOR, 0, FLOOR + 30); g.addColorStop(0, 'rgba(255,255,255,0.10)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g; ctx.fillRect(0, FLOOR, W, 30);
  ctx.fillStyle = band; ctx.fillRect(0, FLOOR + 140, W, 40);
  const b = ctx.createLinearGradient(0, FLOOR + 180, 0, H); b.addColorStop(0, bottom); b.addColorStop(1, '#09090b');
  ctx.fillStyle = b; ctx.fillRect(0, FLOOR + 180, W, H - FLOOR - 180);
}
function topShade(ctx, a = 0.55) {
  const g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, 700);
}

// Circus tent interior: muted red/cream stripes, bunting, sand ring.
STAGES.circus = (ctx, t, o = {}) => {
  const a = '#9E4A3F', b = '#D8C4A0';
  ctx.fillStyle = '#3a1814'; ctx.fillRect(0, 0, W, FLOOR);
  for (let i = -1; i < 12; i++) {
    ctx.fillStyle = i % 2 ? a : b;
    ctx.beginPath(); ctx.moveTo(540 + (i * 110 - 540) * 0.55, 0); ctx.lineTo(540 + ((i + 1) * 110 - 540) * 0.55, 0);
    ctx.lineTo((i + 1) * 110, FLOOR); ctx.lineTo(i * 110, FLOOR); ctx.fill();
  }
  // soft shading towards top & edges (tent volume)
  topShade(ctx, 0.62);
  const sx = ctx.createLinearGradient(0, 0, W, 0); sx.addColorStop(0, 'rgba(20,10,10,0.35)'); sx.addColorStop(0.5, 'rgba(0,0,0,0)'); sx.addColorStop(1, 'rgba(20,10,10,0.35)');
  ctx.fillStyle = sx; ctx.fillRect(0, 0, W, FLOOR);
  // bunting
  for (const [y0, sag, ph] of [[640, 70, 0], [760, 50, 1.7]]) {
    ctx.strokeStyle = '#3a2a22'; ctx.lineWidth = 3; ctx.beginPath();
    for (let x = -20; x <= W + 20; x += 20) ctx.lineTo(x, y0 + S(x / W * PI) * sag); ctx.stroke();
    const cols = ['#E2B33C', '#3E7FB8', '#C8473D', '#5C9C5A'];
    for (let i = 0; i < 13; i++) {
      const x = 30 + i * 85, y = y0 + S(x / W * PI) * sag, sw = S(t * 2 + i + ph) * 0.12;
      ctx.save(); ctx.translate(x, y); ctx.rotate(sw);
      shape(ctx, c => { c.moveTo(-22, 0); c.lineTo(22, 0); c.lineTo(0, 44); c.closePath(); }, shade(cols[i % 4], -0.1), null, 3); ctx.restore();
    }
  }
  // spot light on the ring
  glow(ctx, 540, FLOOR - 200, 620, '#FFE3B0', 0.22);
  floor(ctx, '#9C7A55', '#6E5238', '#2a1d16');
  // ring curb
  ctx.save(); ctx.beginPath(); ctx.ellipse(540, FLOOR + 74, 620, 62, 0, 0, PI * 2); ctx.lineWidth = 16; ctx.strokeStyle = '#B8463A'; ctx.stroke();
  ctx.setLineDash([46, 46]); ctx.strokeStyle = '#EDE2C8'; ctx.stroke(); ctx.restore();
};

// Dark moral stage (pivot): deep blue-grey wall, dark floor, central spotlight; o.warm 0..1 turns it golden.
STAGES.dark = (ctx, t, o = {}) => {
  const warm = o.warm || 0;
  const g = ctx.createLinearGradient(0, 0, 0, FLOOR);
  g.addColorStop(0, mixc('#151821', '#2a1f12', warm)); g.addColorStop(1, mixc('#2C3240', '#6B4A22', warm));
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, FLOOR);
  // faint vertical wall lines
  ctx.strokeStyle = 'rgba(255,255,255,0.025)'; ctx.lineWidth = 2;
  for (let x = 60; x < W; x += 120) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, FLOOR); ctx.stroke(); }
  glow(ctx, 540, FLOOR - 260, 640, mixc('#9FB0D8', '#FFD27A', warm), 0.16 + warm * 0.2);
  floor(ctx, mixc('#3A2C2A', '#6A4A2C', warm), mixc('#2A201F', '#4A3320', warm), '#121014');
};

// Open sky (for outdoor epilogues): pale sky, distant hills.
STAGES.field = (ctx, t, o = {}) => {
  const g = ctx.createLinearGradient(0, 0, 0, FLOOR); g.addColorStop(0, o.sky1 || '#7F97B4'); g.addColorStop(1, o.sky2 || '#D9DEE2');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, FLOOR);
  circle(ctx, 860, 520, 70, '#EFE3C2', false);
  ctx.fillStyle = '#5E8C5A'; ctx.beginPath(); ctx.moveTo(0, FLOOR);
  for (let x = 0; x <= W; x += 30) ctx.lineTo(x, FLOOR - 230 - S(x / 140) * 30 - S(x / 57) * 12); ctx.lineTo(W, FLOOR); ctx.fill();
  topShade(ctx, 0.25);
  floor(ctx, '#6E8F4E', '#4E6B37', '#1d2416');
};

export function drawStage(ctx, t, st) { (STAGES[st.name] || STAGES.dark)(ctx, t, st.opts || {}); }

// Back yard at dusk: cold blue sky, house wall with door (x≈180) on the left, dark trees, dirt ground.
STAGES.yard = (ctx, t, o = {}) => {
  const g = ctx.createLinearGradient(0, 0, 0, FLOOR); g.addColorStop(0, '#2C3850'); g.addColorStop(1, '#8C93A2');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, FLOOR);
  circle(ctx, 960, 860, 46, '#E9E2CB', false); glow(ctx, 960, 860, 170, '#E9E2CB', 0.18);
  // distant trees
  ctx.fillStyle = '#3C4A55';
  for (let i = 0; i < 12; i++) { const x = i * 100 + 20, r = 70 + (i * 37 % 40); ctx.beginPath(); ctx.arc(x, FLOOR - 250 - (i * 53 % 60), r, 0, PI * 2); ctx.fill(); }
  ctx.fillRect(0, FLOOR - 260, W, 260);
  // house
  ctx.save();
  shape(ctx, c => { c.rect(-20, 700, 300, FLOOR - 700); }, '#7A6A62', '#3e322e', 4);
  for (let y = 740; y < FLOOR; y += 46) { ctx.strokeStyle = 'rgba(0,0,0,0.12)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-20, y); ctx.lineTo(280, y); ctx.stroke(); }
  shape(ctx, c => { c.moveTo(-40, 720); c.lineTo(130, 590); c.lineTo(310, 720); c.closePath(); }, '#43363A', null, 4);
  rrect(ctx, 120, FLOOR - 250, 120, 250, 6, '#4A3428', null, 4);
  circle(ctx, 222, FLOOR - 125, 6, '#D9B44A', false);
  rrect(ctx, 20, 900, 80, 90, 4, o.window ?? '#F2C66D', '#3e322e', 4);
  glow(ctx, 60, 945, 150, '#F2C66D', 0.25);
  ctx.strokeStyle = '#3e322e'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(60, 900); ctx.lineTo(60, 990); ctx.moveTo(20, 945); ctx.lineTo(100, 945); ctx.stroke();
  ctx.restore();
  topShade(ctx, 0.45);
  floor(ctx, '#6B5C49', '#4A3F33', '#1c1813');
  // grass tufts
  ctx.strokeStyle = '#55603F'; ctx.lineWidth = 3;
  for (let x = 300; x < W; x += 37) { ctx.beginPath(); ctx.moveTo(x, FLOOR + 4); ctx.lineTo(x - 5, FLOOR - 12 - (x % 5) * 2); ctx.moveTo(x, FLOOR + 4); ctx.lineTo(x + 5, FLOOR - 10); ctx.stroke(); }
};
