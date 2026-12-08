// Recap 2D — flat vector backgrounds and props (world space 1080x1920, ground ≈ y 1560).
'use strict';
const GROUND = 1560;

function skyline(c, base, color, seed, minH, maxH, wmin, wmax, windows, winCol, t) {
  let x = -80, i = 0;
  while (x < W + 80) {
    const w = wmin + hash(seed + i * 1.7) * (wmax - wmin), h = minH + hash(seed + i * 3.3) * (maxH - minH);
    c.fillStyle = color; c.fillRect(x, base - h, w + 2, h + 2);
    if (hash(seed + i * 5.1) > 0.6) { c.fillRect(x + w * 0.4, base - h - 40, 6, 40); }
    if (windows) {
      for (let wy = base - h + 22; wy < base - 20; wy += 34) for (let wx = x + 12; wx < x + w - 16; wx += 26) {
        const k = hash(seed + wx * 0.13 + wy * 0.071);
        if (k > windows) { c.fillStyle = winCol; c.globalAlpha = 0.55 + 0.45 * hash(k * 99 + Math.floor((t || 0) * 0.5)); c.fillRect(wx, wy, 11, 15); c.globalAlpha = 1; }
      }
      c.fillStyle = color;
    }
    x += w + 6 + hash(seed + i) * 14; i++;
  }
}
function palm(c, x, base, h, col, sway = 0) {
  c.save(); c.translate(x, base); c.fillStyle = col; c.strokeStyle = col;
  c.beginPath(); c.moveTo(-9, 0); c.quadraticCurveTo(14 + sway, -h * 0.5, 4 + sway * 1.5, -h); c.lineTo(16 + sway * 1.5, -h); c.quadraticCurveTo(26 + sway, -h * 0.5, 9, 0); c.closePath(); c.fill();
  c.translate(10 + sway * 1.5, -h);
  for (let k = 0; k < 7; k++) { const a = -Math.PI + k * Math.PI / 6 + 0.05; c.save(); c.rotate(a); c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(h * 0.22, -h * 0.1, h * 0.42, h * 0.06); c.quadraticCurveTo(h * 0.22, -h * 0.02, 0, 6); c.fill(); c.restore(); }
  c.restore();
}
function road(c, y, night, t) {
  c.fillStyle = night ? '#2B2C36' : '#3C3D48'; c.fillRect(0, y, W, H - y);
  c.fillStyle = night ? '#383947' : '#555666'; c.fillRect(0, y, W, 26);
  c.fillStyle = '#E7C23A'; for (let x = -40; x < W; x += 150) c.fillRect(x, y + 150, 80, 12);
}
function house(c, x, base, w, h, col, lit) {
  c.fillStyle = col; c.fillRect(x, base - h, w, h);
  c.fillStyle = shade(col, -0.3); poly(c, [[x - 12, base - h], [x + w / 2, base - h - w * 0.38], [x + w + 12, base - h]]); c.fill();
  c.fillStyle = lit ? '#F7D774' : '#8FB7D9'; c.fillRect(x + w * 0.18, base - h * 0.72, w * 0.24, h * 0.3); c.fillRect(x + w * 0.58, base - h * 0.72, w * 0.24, h * 0.3);
  c.fillStyle = shade(col, -0.45); c.fillRect(x + w * 0.42, base - h * 0.45, w * 0.16, h * 0.45);
}
function houses(c, base, night, t) {
  const cols = ['#E8B07A', '#9FD3B5', '#F2A3A3', '#B7A6E8', '#F5D78E', '#8EC5E8'];
  for (let i = 0; i < 6; i++) house(c, -30 + i * 190, base, 170, 150 + hash(i) * 40, night ? shade(cols[i], -0.35) : cols[i], night);
}
function stars(c, n, seed, ymax, t) { c.fillStyle = '#FFFFFF'; for (let i = 0; i < n; i++) { c.globalAlpha = 0.35 + 0.5 * Math.abs(Math.sin(t * 1.5 + i)); ell(c, hash(seed + i) * W, hash(seed + i * 2.3) * ymax, 2.5, 2.5); c.fill(); } c.globalAlpha = 1; }
function moon(c, x, y) { ell(c, x, y, 140, 140); c.fillStyle = rgba('#F4EBC8', 0.08); c.fill(); ell(c, x, y, 62, 62); c.fillStyle = '#EFE6C6'; c.fill(); ell(c, x - 18, y - 10, 12, 12); c.fillStyle = 'rgba(0,0,0,0.06)'; c.fill(); }

const BG = {
  sunset_city(c, t, o) {
    c.fillStyle = vgrad(c, 0, 1250, [[0, '#2D2160'], [0.35, '#6B3A8E'], [0.7, '#D9507A'], [1, '#F7A04B']]); c.fillRect(0, 0, W, H);
    ell(c, 760, 1110, 150, 150); c.fillStyle = rgba('#FFD08A', 0.85); c.fill();
    skyline(c, 1260, '#5A2F78', 11, 220, 620, 70, 150, 0, null, t);
    skyline(c, 1290, '#3E2259', 23, 120, 380, 90, 170, 0, null, t);
    for (const [x, h] of [[60, 420], [250, 360], [880, 450], [1040, 380]]) palm(c, x, 1300, h, '#2A1840', Math.sin(t * 1.2 + x) * 6);
    if (o.houses !== false) houses(c, 1330, false, t);
    road(c, 1330, false, t);
  },
  night_city(c, t, o) {
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#0B1029'], [1, '#26305E']]); c.fillRect(0, 0, W, H);
    stars(c, 60, 3, 700, t); moon(c, 860, 200);
    skyline(c, 1260, '#1A2048', 31, 260, 700, 70, 150, 0.55, '#F2C75C', t);
    skyline(c, 1290, '#141836', 47, 150, 380, 90, 170, 0.75, '#E9B949', t);
    for (const [x, h] of [[40, 400], [1000, 430]]) palm(c, x, 1310, h, '#0C0F22', Math.sin(t + x) * 5);
    if (o.houses !== false) houses(c, 1330, true, t);
    road(c, 1330, true, t);
    if (o.lamp !== false) { c.fillStyle = '#20253F'; c.fillRect(940, 1000, 14, 340); ell(c, 947, 1000, 34, 14); c.fillStyle = '#F5D77A'; c.fill(); c.fillStyle = rgba('#F5D77A', 0.12); poly(c, [[947, 1000], [800, 1330], [1080, 1330]]); c.fill(); }
  },
  interior(c, t, o) {
    c.fillStyle = '#4B3226'; c.fillRect(0, 0, W, H);
    for (let x = 0; x < W; x += 90) { c.fillStyle = x % 180 ? '#523629' : '#47302A'; c.fillRect(x, 0, 90, 1380); c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(x, 0, 4, 1380); }
    c.fillStyle = '#2F1F18'; c.fillRect(0, 1380, W, H);
    c.fillStyle = '#3A271E'; c.fillRect(0, 1370, W, 18);
    if (o.window !== false) { rr(c, 120, 330, 300, 360, 10); fillStroke(c, '#1E2448', 14, '#2B1A12'); stars(c, 10, 9, 0, t); c.save(); rr(c, 120, 330, 300, 360, 10); c.clip(); stars(c, 14, 7, 2000, t); c.restore(); c.fillStyle = '#2B1A12'; c.fillRect(264, 330, 12, 360); c.fillRect(120, 500, 300, 12); }
    if (o.lamp !== false) { ell(c, 860, 1000, 260, 260); c.fillStyle = rgba('#F6C66A', 0.10); c.fill(); c.fillStyle = '#2B1A12'; c.fillRect(852, 1010, 16, 360); poly(c, [[790, 1010], [930, 1010], [900, 900], [820, 900]]); c.fillStyle = '#F2CE7E'; c.fill(); }
    if (o.couch) { rr(c, 300, 1180, 520, 220, 40); fillStroke(c, '#7A3B3B', 8); rr(c, 280, 1260, 560, 140, 40); fillStroke(c, '#8A4545', 8); }
  },
  cell(c, t, o) {
    c.fillStyle = vgrad(c, 0, 1450, [[0, '#4C525C'], [1, '#6E747E']]); c.fillRect(0, 0, W, H);
    c.strokeStyle = 'rgba(0,0,0,0.18)'; c.lineWidth = 4;
    for (let y = 60; y < 1450; y += 110) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); for (let x = (y / 110 % 2) * 110; x < W; x += 220) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 110); c.stroke(); } }
    // small window + beam
    rr(c, 640, 300, 220, 170, 8); c.fillStyle = o.night ? '#1A2246' : '#BFD7EA'; c.fill();
    c.fillStyle = '#2A2C33'; for (let x = 670; x < 860; x += 45) c.fillRect(x, 300, 12, 170);
    if (!o.night) { c.fillStyle = 'rgba(255,240,200,0.12)'; poly(c, [[640, 470], [860, 470], [700, 1500], [260, 1500]]); c.fill(); }
    // tally marks
    if (o.tally) { c.strokeStyle = 'rgba(25,20,20,0.7)'; c.lineWidth = 7; const n = Math.min(o.tally, Math.floor(o.tally * clamp(t / 1.2, 0.3, 1))); for (let i = 0; i < n; i++) { const g = Math.floor(i / 5), k = i % 5, x = 110 + g * 95 + k * 16, y = 330 + Math.floor(g / 5) * 120; c.beginPath(); if (k < 4) { c.moveTo(x, y); c.lineTo(x + 3, y + 80); } else { c.moveTo(x - 70, y + 70); c.lineTo(x + 6, y + 8); } c.stroke(); } }
    c.fillStyle = '#3B3E45'; c.fillRect(0, 1450, W, H);
    if (o.bed !== false) { c.fillStyle = '#2C2F36'; c.fillRect(60, 1180, 560, 30); c.fillRect(70, 1210, 16, 260); c.fillRect(594, 1210, 16, 260); rr(c, 60, 1120, 560, 70, 14); fillStroke(c, '#7E8C9A', 6); rr(c, 80, 1095, 150, 50, 20); fillStroke(c, '#DADDE2', 6); }
  },
  prison_ext(c, t, o) {
    const night = o.night;
    c.fillStyle = night ? vgrad(c, 0, 1200, [[0, '#0A0E24'], [1, '#232B52']]) : vgrad(c, 0, 1200, [[0, '#3A2A6E'], [0.6, '#E0627A'], [1, '#F8B05A']]); c.fillRect(0, 0, W, H);
    if (night) { stars(c, 40, 5, 600, t); moon(c, 220, 220); }
    // searchlight
    if (night) { c.save(); c.translate(860, 700); c.rotate(Math.sin(t * 0.9) * 0.5 + 0.35); c.fillStyle = 'rgba(255,248,210,0.18)'; poly(c, [[0, 0], [-160, 1200], [160, 1200]]); c.fill(); c.restore(); }
    // tower
    c.fillStyle = '#5C6068'; c.fillRect(800, 700, 120, 560); rr(c, 770, 640, 180, 90, 6); fillStroke(c, '#6E737C', 0); c.fillStyle = '#2B2E35'; c.fillRect(790, 660, 140, 40); poly(c, [[760, 640], [960, 640], [860, 590]]); c.fillStyle = '#474B53'; c.fill();
    // wall
    c.fillStyle = night ? '#5E636B' : '#9EA2A8'; c.fillRect(0, 980, W, 380);
    c.fillStyle = 'rgba(0,0,0,0.15)'; for (let x = 0; x < W; x += 120) c.fillRect(x, 980, 6, 380);
    c.strokeStyle = '#2B2D33'; c.lineWidth = 4; for (let x = 0; x < W; x += 40) { c.beginPath(); c.arc(x, 965, 14, 0, Math.PI * 2); c.stroke(); }
    c.beginPath(); c.moveTo(0, 965); c.lineTo(W, 965); c.stroke();
    // gate
    const open = clamp(o.open ? (t - 0.2) / 1.2 : 0, 0, 1) * 150;
    c.fillStyle = '#1D1F25'; c.fillRect(340, 1020, 400, 340);
    c.fillStyle = night ? '#F6D57E' : '#FBE2A8'; c.fillRect(540 - open, 1040, open * 2, 320);
    c.fillStyle = '#3A3D45'; c.fillRect(350 - open, 1030, 190, 330); c.fillRect(540 + open, 1030, 190, 330);
    c.fillStyle = '#2A2C33'; for (let k = 0; k < 5; k++) { c.fillRect(370 - open + k * 36, 1040, 10, 310); c.fillRect(560 + open + k * 36, 1040, 10, 310); }
    c.fillStyle = night ? '#3A3B43' : '#7C7A78'; c.fillRect(0, 1360, W, H);
    c.fillStyle = night ? '#44454E' : '#8E8C89'; poly(c, [[340, 1360], [740, 1360], [960, H], [120, H]]); c.fill();
  },
  gym(c, t, o) {
    c.fillStyle = vgrad(c, 0, H, [[0, '#1E1716'], [1, '#2F2320']]); c.fillRect(0, 0, W, H);
    ell(c, 540, 300, 380, 120); c.fillStyle = rgba('#F7D98A', 0.12); c.fill();
    c.fillStyle = 'rgba(255,230,160,0.07)'; poly(c, [[470, 200], [610, 200], [1000, 1500], [80, 1500]]); c.fill();
    c.fillStyle = '#111'; c.fillRect(535, 0, 10, 180); poly(c, [[470, 230], [610, 230], [570, 180], [510, 180]]); c.fillStyle = '#E8D28C'; c.fill();
    // ring posts and ropes
    c.fillStyle = '#C8C8C8'; c.fillRect(40, 900, 30, 520); c.fillRect(1010, 900, 30, 520);
    for (const [y, col] of [[960, '#D62828'], [1080, '#F2F2F2'], [1200, '#2F5FD0']]) { c.fillStyle = col; c.fillRect(55, y, 970, 18); }
    c.fillStyle = '#5B4A3A'; c.fillRect(0, 1420, W, H);
    c.fillStyle = '#6B5847'; c.fillRect(0, 1420, W, 30);
    // punching bag
    c.fillStyle = '#222'; c.fillRect(905, 380, 6, 200); rr(c, 850, 560, 120, 330, 50); fillStroke(c, '#8E2121', 8);
  },
  red(c, t) { c.fillStyle = rgrad(c, 540, 1000, 100, 1300, [[0, '#8C1A1A'], [0.55, '#4A0B0B'], [1, '#160303']]); c.fillRect(0, 0, W, H); },
  spotlight(c, t) {
    c.fillStyle = '#0B0B10'; c.fillRect(0, 0, W, H);
    c.fillStyle = vgrad(c, 0, 1550, [[0, 'rgba(255,245,210,0.02)'], [1, 'rgba(255,245,210,0.22)']]); poly(c, [[440, 0], [640, 0], [880, 1580], [200, 1580]]); c.fill();
    ell(c, 540, 1580, 340, 60); c.fillStyle = 'rgba(255,245,210,0.25)'; c.fill();
  },
  gold(c, t) {
    c.fillStyle = rgrad(c, 540, 900, 50, 1300, [[0, '#FFE08A'], [0.4, '#D9962C'], [1, '#4A2B07']]); c.fillRect(0, 0, W, H);
    c.save(); c.translate(540, 900); c.rotate(t * 0.15); c.fillStyle = 'rgba(255,255,255,0.08)'; for (let k = 0; k < 12; k++) { c.rotate(Math.PI / 6); poly(c, [[0, 0], [-90, -1600], [90, -1600]]); c.fill(); } c.restore();
  },
  dark(c) { c.fillStyle = vgrad(c, 0, H, [[0, '#0D1024'], [1, '#1B1F3A']]); c.fillRect(0, 0, W, H); },
  liberty(c, t) {
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#121826'], [1, '#3C4A63']]); c.fillRect(0, 0, W, H);
    skyline(c, 1260, '#283247', 71, 380, 900, 60, 130, 0.6, '#E7D7A0', t);
    skyline(c, 1300, '#1C2435', 83, 200, 500, 80, 150, 0.7, '#D9C58A', t);
    c.fillStyle = '#C9D3E0'; c.fillRect(0, 1320, W, H); c.fillStyle = '#AEB9C8'; c.fillRect(0, 1320, W, 18);
    c.fillStyle = '#8E99AA'; poly(c, [[380, 1320], [700, 1320], [900, H], [180, H]]); c.fill();
  },
  beach(c, t) {
    c.fillStyle = vgrad(c, 0, 1100, [[0, '#3B2A6E'], [0.55, '#E2607E'], [1, '#FBB45C']]); c.fillRect(0, 0, W, H);
    ell(c, 540, 1100, 170, 170); c.fillStyle = '#FFD27A'; c.fill();
    c.fillStyle = vgrad(c, 1100, 1450, [[0, '#7B4A8C'], [1, '#274D7E']]); c.fillRect(0, 1100, W, 360);
    c.fillStyle = 'rgba(255,210,122,0.5)'; for (let i = 0; i < 9; i++) { const w = 200 - i * 18; c.fillRect(540 - w / 2 + Math.sin(t * 2 + i) * 10, 1120 + i * 34, w, 8); }
    c.fillStyle = '#E8C48A'; c.beginPath(); c.moveTo(0, 1450); c.quadraticCurveTo(540, 1400, W, 1450); c.lineTo(W, H); c.lineTo(0, H); c.fill();
    palm(c, 70, 1470, 560, '#2A1840', Math.sin(t) * 8); palm(c, 1000, 1470, 480, '#2A1840', Math.sin(t + 1) * 8);
  },
  military(c, t) {
    c.fillStyle = vgrad(c, 0, 1300, [[0, '#7E6E4A'], [1, '#D8C08A']]); c.fillRect(0, 0, W, H);
    for (const [x, w] of [[-40, 420], [380, 360], [720, 420]]) { c.fillStyle = '#5A5F34'; poly(c, [[x, 1300], [x + w / 2, 1060], [x + w, 1300]]); c.fill(); c.fillStyle = '#3F4324'; poly(c, [[x + w / 2 - 50, 1300], [x + w / 2, 1180], [x + w / 2 + 50, 1300]]); c.fill(); }
    c.fillStyle = '#B49C66'; c.fillRect(0, 1300, W, H);
    for (let i = 0; i < 9; i++) { rr(c, i * 125 - 20, 1430, 130, 60, 26); fillStroke(c, '#9C8455', 6, '#6B5A38'); }
  },
  villa(c, t) {
    c.fillStyle = vgrad(c, 0, 1100, [[0, '#4A3A8E'], [0.6, '#E7708A'], [1, '#FBC06A']]); c.fillRect(0, 0, W, H);
    palm(c, 80, 1250, 520, '#3A2556', Math.sin(t) * 6); palm(c, 1010, 1250, 470, '#3A2556', Math.sin(t + 2) * 6);
    c.fillStyle = '#F4F1EC'; c.fillRect(200, 760, 700, 260); c.fillRect(120, 1000, 860, 250);
    c.fillStyle = '#DAD6CF'; c.fillRect(180, 740, 740, 30); c.fillRect(100, 985, 900, 30);
    c.fillStyle = '#9FD0E6'; for (let k = 0; k < 4; k++) c.fillRect(240 + k * 165, 800, 130, 170);
    c.fillStyle = '#F7D58A'; for (let k = 0; k < 5; k++) c.fillRect(160 + k * 165, 1050, 130, 180);
    c.fillStyle = '#5ED0E0'; rr(c, 60, 1290, 960, 140, 30); c.fill(); c.fillStyle = 'rgba(255,255,255,0.5)'; for (let k = 0; k < 6; k++) c.fillRect(120 + k * 150 + Math.sin(t * 2 + k) * 12, 1330 + (k % 2) * 40, 70, 6);
    c.fillStyle = '#E6DED0'; c.fillRect(0, 1250, W, 40); c.fillRect(0, 1430, W, H);
  },
  bank_night(c, t, o) {
    BG.night_city(c, t, { houses: false, lamp: false });
    c.fillStyle = '#D9D6CF'; c.fillRect(170, 760, 740, 570); poly(c, [[130, 760], [540, 560], [950, 760]]); c.fillStyle = '#E8E5DE'; c.fill();
    c.font = '900 58px Poppins'; c.fillStyle = '#5A5A62'; c.textAlign = 'center'; c.fillText(o.sign || 'BIJOUTERIE', 540, 730);
    c.fillStyle = '#BDB9B0'; for (let k = 0; k < 6; k++) c.fillRect(205 + k * 128, 800, 52, 530);
    c.fillStyle = '#1A1C24'; c.fillRect(470, 1080, 140, 250);
    if (o.alarm) { const on = Math.floor(t * 6) % 2; c.fillStyle = on ? 'rgba(230,40,40,0.28)' : 'rgba(40,90,230,0.22)'; c.fillRect(0, 0, W, H); }
  },
  road_night(c, t) {
    c.fillStyle = vgrad(c, 0, 1000, [[0, '#090C1E'], [1, '#2A2450']]); c.fillRect(0, 0, W, H); stars(c, 50, 13, 800, t);
    skyline(c, 1000, '#141733', 91, 80, 260, 80, 160, 0.8, '#E9B949', t);
    c.fillStyle = '#1F2029'; poly(c, [[440, 1000], [640, 1000], [W + 300, H], [-300, H]]); c.fill();
    c.fillStyle = '#0F1A12'; poly(c, [[0, 1000], [440, 1000], [-300, H], [0, H]]); c.fill(); poly(c, [[640, 1000], [W, 1000], [W, H], [W + 300, H]]); c.fill();
    c.fillStyle = '#E7C23A'; for (let k = 0; k < 8; k++) { const z = ((k / 8) + t * 0.9) % 1, y = 1000 + z * z * 920, w = 4 + z * 22, h = 10 + z * 90; c.fillRect(540 - w / 2, y, w, h); }
  },
  board(c, t) {
    c.fillStyle = '#7A5532'; c.fillRect(0, 0, W, H);
    c.fillStyle = '#A47A4C'; rr(c, 60, 260, 960, 1260, 18); c.fill();
    for (let i = 0; i < 90; i++) { ell(c, 80 + hash(i) * 920, 280 + hash(i * 3.3) * 1220, 3, 3); c.fillStyle = 'rgba(0,0,0,0.15)'; c.fill(); }
  },
  map(c, t, o) {
    c.fillStyle = '#2A6C9C'; c.fillRect(0, 0, W, H);
    c.strokeStyle = 'rgba(255,255,255,0.08)'; c.lineWidth = 3; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(0, 200 + i * 140 + Math.sin(t + i) * 8); c.lineTo(W, 200 + i * 140 + Math.sin(t + i) * 8); c.stroke(); }
    // land: panhandle + peninsula with an irregular coastline
    const coast = [[-40, 300], [760, 300], [790, 340], [770, 400], [800, 470], [790, 560], [820, 650], [850, 760], [880, 860], [900, 960], [930, 1060], [935, 1150], [905, 1240], [860, 1300], [800, 1340], [745, 1360], [700, 1330], [690, 1270], [650, 1230], [640, 1160], [600, 1100], [610, 1040], [570, 980], [560, 900], [520, 830], [500, 740], [450, 680], [430, 610], [380, 560], [320, 540], [270, 500], [200, 470], [140, 485], [60, 470], [-40, 480]];
    c.beginPath(); coast.forEach(([x, y], i) => { const jx = x + Math.sin(i * 2.7) * 8, jy = y + Math.cos(i * 1.9) * 6; i ? c.lineTo(jx, jy) : c.moveTo(jx, jy); }); c.closePath();
    fillStroke(c, '#E9DDB0', 10, '#B99D62');
    c.save(); c.clip();
    c.fillStyle = '#A9CF8E'; ell(c, 780, 1150, 120, 140, 0.2); c.fill(); ell(c, 300, 390, 260, 70); c.fill();
    ell(c, 760, 960, 62, 52); fillStroke(c, '#5C9CC8', 6, '#B99D62');
    c.restore();
    // state border + cities
    c.setLineDash([16, 12]); c.lineWidth = 5; c.strokeStyle = 'rgba(120,90,40,0.6)'; c.beginPath(); c.moveTo(-40, 330); c.lineTo(760, 330); c.stroke(); c.setLineDash([]);
    for (const [x, y] of [[180, 420], [560, 420], [700, 640], [610, 1010], [880, 1180]]) { ell(c, x, y, 9, 9); c.fillStyle = '#5A4630'; c.fill(); }
    // keys
    for (let i = 0; i < 8; i++) { ell(c, 720 - i * 62, 1410 + i * 30 + Math.sin(i) * 8, 30 - i * 2, 12, -0.45); fillStroke(c, '#E9DDB0', 6, '#B99D62'); }
    const pins = o.pins || [];
    for (const p of pins) { if (t < (p.at || 0)) continue; ell(c, p.x, p.y, 16, 16); fillStroke(c, p.col || '#E53935', 6, '#FFFFFF'); c.font = '800 34px Poppins'; c.textAlign = 'center'; c.fillStyle = '#FFFFFF'; c.strokeStyle = 'rgba(0,0,0,0.6)'; c.lineWidth = 8; c.strokeText(p.text, p.x, p.y - 32); c.fillText(p.text, p.x, p.y - 32); }
    if (o.spread) { const k = easeOut((t - 0.2) / 1.6); for (let i = 0; i < 14; i++) { const pts = [[180, 420], [560, 420], [700, 640], [610, 1010], [880, 1180], [820, 820], [400, 450], [760, 1300], [650, 1420], [880, 1000], [740, 520], [560, 880], [300, 460], [830, 1250]]; const [px, py] = pts[i]; if (i / 14 > k) continue; ell(c, px, py, 46, 46); c.fillStyle = 'rgba(220,30,30,0.35)'; c.fill(); ell(c, px, py, 14, 14); c.fillStyle = '#D62828'; c.fill(); } }
    if (o.route) { const k = clamp(t / 1.2, 0, 1); c.setLineDash([22, 18]); c.lineWidth = 9; c.strokeStyle = '#E53935'; c.beginPath(); c.moveTo(o.route[0][0], o.route[0][1]); c.lineTo(lerp(o.route[0][0], o.route[1][0], k), lerp(o.route[0][1], o.route[1][1], k)); c.stroke(); c.setLineDash([]); }
  },
};

// ---------------- props ----------------
const PROPS = {
  frame(c, p, t) { // portrait frame with silhouette + candles
    c.save(); c.translate(p.x, p.y); c.scale(p.s || 1, p.s || 1);
    rr(c, -170, -220, 340, 440, 10); fillStroke(c, '#C99A3E', 10, '#5A3B12'); rr(c, -140, -190, 280, 380, 6); c.fillStyle = '#EDE3CF'; c.fill();
    c.save(); rr(c, -140, -190, 280, 380, 6); c.clip();
    const figs = p.n || 1; for (let i = 0; i < figs; i++) { const x = (i - (figs - 1) / 2) * 90; ell(c, x, -40, 44, 50); c.fillStyle = '#6C5D4E'; c.fill(); ell(c, x, 130, 70, 110); c.fill(); }
    c.restore(); c.restore();
    if (p.candles) for (const dx of [-230, 230]) { const x = p.x + dx * (p.s || 1), y = p.y + 230 * (p.s || 1); c.fillStyle = '#F3EBDD'; c.fillRect(x - 16, y - 90, 32, 90); const f = Math.sin(t * 13 + dx) * 4; ell(c, x + f * 0.3, y - 112, 11, 22); c.fillStyle = '#FFC34A'; c.fill(); ell(c, x, y - 112, 50, 50); c.fillStyle = 'rgba(255,200,90,0.15)'; c.fill(); }
  },
  gift(c, p, t) {
    c.save(); c.translate(p.x, p.y); c.scale(p.s || 1, p.s || 1);
    rr(c, -150, -150, 300, 260, 10); fillStroke(c, '#6A5ACD', 10); c.fillStyle = '#F2C94C'; c.fillRect(-25, -150, 50, 260);
    rr(c, -170, -200, 340, 70, 10); fillStroke(c, '#7B6BE0', 10); c.fillStyle = '#F2C94C'; c.fillRect(-25, -200, 50, 70);
    ell(c, -50, -225, 55, 30, -0.3); fillStroke(c, '#F2C94C', 8); ell(c, 50, -225, 55, 30, 0.3); fillStroke(c, '#F2C94C', 8);
    if (t > (p.xAt || 0.5)) { const k = easeBack((t - (p.xAt || 0.5)) / 0.25); c.scale(k, k); c.strokeStyle = '#E02424'; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.moveTo(-170, -230); c.lineTo(170, 120); c.moveTo(170, -230); c.lineTo(-170, 120); c.stroke(); }
    c.restore();
  },
  clock(c, p, t) { c.save(); c.translate(p.x, p.y); ell(c, 0, 0, 120, 120); fillStroke(c, '#F6F1E6', 12, '#5A3B12'); c.lineCap = 'round'; c.strokeStyle = OUT; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(t * 4 - 1.5) * 85, Math.sin(t * 4 - 1.5) * 85); c.stroke(); c.lineWidth = 14; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(t * 0.4) * 55, Math.sin(t * 0.4) * 55); c.stroke(); c.restore(); },
  door(c, p, t) {
    c.save(); c.translate(p.x, p.y);
    c.fillStyle = '#2B1A12'; c.fillRect(-250, -900, 500, 900); rr(c, -220, -880, 440, 880, 6); fillStroke(c, '#7A4B2E', 10, '#2B1A12');
    for (const [x, y] of [[-170, -820], [20, -820], [-170, -420], [20, -420]]) { rr(c, x, y, 150, 340, 8); c.lineWidth = 8; c.strokeStyle = '#5E3820'; c.stroke(); }
    ell(c, 170, -440, 22, 22); fillStroke(c, '#E9C24A', 6);
    if (p.knock) { const k = Math.floor(t * 4) % 2; if (k) { c.font = '900 64px Poppins'; c.fillStyle = '#FFFFFF'; c.textAlign = 'center'; c.fillText('?', 0, -960); } }
    c.restore();
  },
  car(c, p, t) {
    const x = p.x + (p.vx || 0) * t; c.save(); c.translate(x, p.y); c.scale((p.s || 1) * (p.flip ? -1 : 1), p.s || 1);
    if (p.lights) { c.fillStyle = 'rgba(255,240,180,0.22)'; poly(c, [[190, -60], [700, -160], [700, 40]]); c.fill(); }
    rr(c, -200, -110, 400, 90, 30); fillStroke(c, p.col || '#D33A3A', 8);
    c.beginPath(); c.moveTo(-120, -110); c.lineTo(-80, -180); c.lineTo(90, -180); c.lineTo(140, -110); c.closePath(); fillStroke(c, shade(p.col || '#D33A3A', -0.1), 8);
    c.fillStyle = '#A9D3EE'; poly(c, [[-100, -115], [-70, -168], [0, -168], [0, -115]]); c.fill(); poly(c, [[12, -115], [12, -168], [84, -168], [120, -115]]); c.fill();
    for (const wx of [-120, 120]) { ell(c, wx, -18, 42, 42); fillStroke(c, '#1A1A1E', 8); ell(c, wx, -18, 16, 16); c.fillStyle = '#AAA'; c.fill(); }
    ell(c, 194, -78, 12, 10); c.fillStyle = '#FFF4C2'; c.fill();
    if (p.police) { const on = Math.floor(t * 6) % 2; rr(c, -40, -205, 80, 26, 8); c.fillStyle = '#222'; c.fill(); c.fillStyle = on ? '#FF2B2B' : '#2B6BFF'; ell(c, on ? -20 : 20, -192, 22, 14); c.fill(); ell(c, 0, -190, 120, 60); c.fillStyle = on ? 'rgba(255,40,40,0.25)' : 'rgba(40,110,255,0.25)'; c.fill(); }
    c.restore();
  },
  bag(c, p) { c.save(); c.translate(p.x, p.y); rr(c, -80, -120, 160, 120, 20); fillStroke(c, '#6B4F3A', 8); c.beginPath(); c.arc(0, -120, 40, Math.PI, 0); c.lineWidth = 10; c.strokeStyle = OUT; c.stroke(); c.restore(); },
  heart(c, p, t) {
    const pulse = 1 + Math.sin(t * 6) * 0.04, s = (p.s || 1) * pulse; c.save(); c.translate(p.x, p.y); c.scale(s, s);
    if (p.glow !== false) { ell(c, 0, 0, 330, 330); c.fillStyle = 'rgba(255,90,130,0.18)'; c.fill(); }
    const path = () => { c.beginPath(); c.moveTo(0, 210); c.bezierCurveTo(-320, -20, -200, -300, 0, -140); c.bezierCurveTo(200, -300, 320, -20, 0, 210); c.closePath(); };
    if (p.broken) {
      const k = easeOut((t - (p.breakAt || 0.3)) / 0.5) * 50;
      for (const sg of [-1, 1]) { c.save(); c.translate(sg * k, k * 0.3); c.rotate(sg * k * 0.004); c.beginPath(); c.rect(sg < 0 ? -400 : 0, -400, 400, 800); c.clip();
        path(); fillStroke(c, '#E03A5A', 14); c.restore(); }
      c.beginPath(); c.moveTo(0, -140); c.lineTo(-30, -60); c.lineTo(30, 10); c.lineTo(-20, 90); c.lineTo(0, 210); c.lineWidth = 10; c.strokeStyle = OUT; if (k < 4) c.stroke();
    } else { path(); fillStroke(c, '#E8436A', 14); ell(c, -110, -90, 40, 26, -0.6); c.fillStyle = 'rgba(255,255,255,0.45)'; c.fill(); }
    c.restore();
  },
  money_stack(c, p) { c.save(); c.translate(p.x, p.y); for (let i = 0; i < 6; i++) { rr(c, -110 + (i % 2) * 8, -40 - i * 34, 220, 40, 6); fillStroke(c, '#5DB65A', 6, '#2C5A2A'); } c.restore(); },
  photo_wall(c, p, t) { // conspiracy board photos + strings
    const pts = [[260, 520], [780, 480], [540, 860], [230, 1180], [820, 1150], [540, 1380]];
    const k = clamp(t / 1.0, 0, 1);
    c.strokeStyle = '#D62828'; c.lineWidth = 6;
    for (const [a, b] of [[0, 2], [1, 2], [2, 3], [2, 4], [3, 5], [4, 5], [0, 1]]) { c.beginPath(); c.moveTo(...pts[a]); c.lineTo(lerp(pts[a][0], pts[b][0], k), lerp(pts[a][1], pts[b][1], k)); c.stroke(); }
    pts.forEach(([x, y], i) => { c.save(); c.translate(x, y); c.rotate((hash(i) - 0.5) * 0.25); rr(c, -110, -130, 220, 260, 4); c.fillStyle = '#F4EFE3'; c.fill(); c.fillStyle = '#5C5650'; ell(c, 0, -30, 50, 58); c.fill(); ell(c, 0, 110, 85, 80); c.fill();
      c.fillStyle = '#2E2A26'; c.font = '900 50px Poppins'; c.textAlign = 'center'; c.fillText('?', 0, -12); ell(c, 0, -120, 14, 14); c.fillStyle = '#D62828'; c.fill(); c.restore(); });
  },
  table(c, p, t) { // dark poker table with lamp
    c.save(); c.translate(p.x, p.y);
    c.fillStyle = 'rgba(255,230,150,0.10)'; poly(c, [[-60, -760], [60, -760], [420, 0], [-420, 0]]); c.fill();
    c.fillStyle = '#111'; c.fillRect(-4, -1100, 8, 300); poly(c, [[-90, -760], [90, -760], [50, -810], [-50, -810]]); c.fillStyle = '#2F6B3A'; c.fill();
    ell(c, 0, 0, 420, 90); fillStroke(c, '#2F6B3A', 10, '#4A2A16'); ell(c, 0, 0, 380, 70); c.lineWidth = 4; c.strokeStyle = 'rgba(255,255,255,0.15)'; c.stroke();
    for (let i = 0; i < 5; i++) { rr(c, -200 + i * 90, -30, 60, 36, 6); c.fillStyle = i % 2 ? '#5DB65A' : '#F4EFE3'; c.fill(); }
    c.fillStyle = '#4A2A16'; c.fillRect(-20, 60, 40, 300);
    c.restore();
  },
  boat(c, p, t) { const y = p.y + Math.sin(t * 2) * 8; c.save(); c.translate(p.x + (p.vx || 0) * t, y); c.beginPath(); c.moveTo(-220, -60); c.lineTo(220, -60); c.lineTo(170, 20); c.lineTo(-170, 20); c.closePath(); fillStroke(c, '#F2F2F2', 8); c.fillStyle = '#1F6FB2'; c.fillRect(-180, -30, 360, 14); rr(c, -80, -140, 160, 80, 10); fillStroke(c, '#E9E9E9', 8);
    for (let i = 0; i < 3; i++) { rr(c, 60 + i * 44, -110, 40, 50, 4); fillStroke(c, '#B98B4F', 5); } c.restore(); },
  newhouse(c, p, t) { c.save(); c.translate(p.x, p.y); c.scale(p.s || 1, p.s || 1); c.fillStyle = '#F6E7C8'; c.fillRect(-260, -380, 520, 380); poly(c, [[-300, -380], [0, -600], [300, -380]]); fillStroke(c, '#C0504D', 10); c.fillStyle = '#8FC9E8'; c.fillRect(-200, -300, 120, 110); c.fillRect(80, -300, 120, 110); c.fillStyle = '#7A4B2E'; c.fillRect(-55, -220, 110, 220);
    c.strokeStyle = '#FFFFFF'; c.lineWidth = 10; for (let x = -420; x <= 420; x += 50) { if (Math.abs(x) < 300) continue; c.beginPath(); c.moveTo(x, 0); c.lineTo(x, -110); c.stroke(); } c.beginPath(); c.moveTo(-420, -70); c.lineTo(-300, -70); c.moveTo(300, -70); c.lineTo(420, -70); c.stroke(); c.restore(); },
  bars(c, p, t) { // foreground cell bars (optionally slamming down)
    const drop = p.slam ? (1 - easeOut((t - (p.at || 0)) / 0.25)) * -1900 : 0; c.save(); c.translate(0, drop);
    c.fillStyle = '#23252B'; c.fillRect(0, 140, W, 40); c.fillRect(0, 1640, W, 40);
    for (let x = 40; x < W; x += 150) { c.fillStyle = '#2A2C33'; c.fillRect(x, 0, 34, H); c.fillStyle = 'rgba(255,255,255,0.15)'; c.fillRect(x + 6, 0, 6, H); }
    c.restore();
  },
  shadow_bars(c, p) { c.fillStyle = 'rgba(0,0,0,0.38)'; for (let x = 60; x < W; x += 170) { c.save(); c.translate(x, 0); c.transform(1, 0, 0.18, 1, 0, 0); c.fillRect(0, 300, 46, 1400); c.restore(); } },
  phone(c, p, t) { c.save(); c.translate(p.x, p.y + Math.sin(t * 30) * (Math.floor(t * 2) % 2 ? 4 : 0)); rr(c, -170, -320, 340, 640, 46); fillStroke(c, '#16161C', 10, '#000'); rr(c, -145, -290, 290, 580, 30); c.fillStyle = '#20263E'; c.fill();
    c.textAlign = 'center'; c.fillStyle = '#FFFFFF'; c.font = '700 28px Poppins'; c.fillText('Appel entrant…', 0, -170); c.font = '900 54px Poppins'; c.fillText(p.text || 'JASON', 0, -105);
    ell(c, -70, 200, 42, 42); c.fillStyle = '#E53935'; c.fill(); ell(c, 70, 200, 42, 42); c.fillStyle = '#43A047'; c.fill(); c.restore(); },
  sparkle_star(c, p, t) { c.save(); c.translate(p.x, p.y); c.rotate(t); const s = p.s || 1; c.scale(s, s); c.beginPath(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, r = i % 2 ? 18 : 60; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.fillStyle = '#FFF2A8'; c.fill(); c.restore(); },
  text3d(c, p, t) { c.save(); c.translate(p.x, p.y); const k = easeBack(t / 0.3); c.scale(k, k); c.font = `900 ${p.size || 120}px Poppins`; c.textAlign = 'center'; c.lineWidth = 16; c.strokeStyle = OUT; c.strokeText(p.text, 0, 0); c.fillStyle = p.col || '#FFFFFF'; c.fillText(p.text, 0, 0); c.restore(); },
  goon_crowd(c, p, t) { for (let i = 0; i < (p.n || 6); i++) { const x = (i + 0.5) * W / (p.n || 6) + (hash(i) - 0.5) * 60; drawPerson(c, i % 3 ? 'goon' : 'boss', { x, y: p.y + (i % 2) * 40, scale: p.s || 0.55, shadow: true, eyes: p.eyes || null, t: t + i, flip: i % 2 }); if (p.dollar) { c.font = '900 70px Poppins'; c.textAlign = 'center'; c.fillStyle = '#5DD35A'; c.fillText('$', x, p.y - 640 * (p.s || 0.55) - 20 + Math.sin(t * 4 + i) * 10); } } },
};

Object.assign(window, { BG, PROPS, GROUND });

Object.assign(PROP_MOTION, { boat: (p, t) => ({ dx: (p.vx || 0) * t, dy: Math.sin(t * 2) * 8 }), car: (p, t) => ({ dx: (p.vx || 0) * t }) });
