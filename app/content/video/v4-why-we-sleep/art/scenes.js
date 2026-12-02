// Scenes: SCENES.name(c, t, o) draws one frame at time t (seconds) on a 540x960 space.

// ---------- 2: the sea ----------
function dolphin(c, x, y, s, rot, t, o = {}) {
  c.save(); c.translate(x, y); c.rotate(rot + Math.sin(t * 1.4) * .02); c.scale(s, s);
  const sway = Math.sin(t * 2.2) * 6;
  const body = 'M210 0C195 -8 170 -14 150 -22C120 -42 70 -52 10 -50C-50 -48 -110 -34 -160 -10C-190 4 -215 12 -240 8C-262 -4 -278 -20 -292 -34C-272 -26 -258 -18 -242 -12C-250 -2 -252 6 -244 10C-262 22 -278 38 -290 46C-270 40 -254 30 -240 16C-200 20 -150 24 -100 34C-30 52 50 56 110 36C150 26 180 14 205 6Z';
  wash(c, body, lin(c, 0, -50, 0, 56, [[0, '#2c5f86'], [.55, '#6f9fba'], [1, '#d4e8ee']]));
  wash(c, body, lin(c, 0, -60, 0, 0, [[0, 'rgba(120,230,255,.75)'], [1, 'rgba(120,230,255,0)']]), { comp: 'lighter' });
  hatch(c, body, { ang: -.2, gap: 4, alpha: .35, col: '#06223e', fade: [0, 20, 0, -60] });
  ink(c, body, { w: 1.7 / 1, col: '#d9f6ff', glow: 7 });
  ink(c, 'M-20 -48C-30 -80 -10 -98 10 -100C8 -80 20 -62 40 -50', { w: 1.5, col: '#d9f6ff' });
  ink(c, 'M100 34C90 60 60 80 30 92C50 70 56 50 62 40', { w: 1.5, col: '#d9f6ff' });
  ink(c, 'M205 2C180 12 160 12 140 8', { w: 1.2, col: '#0a2a44', glow: 0 });
  if (o.eye !== false) { c.fillStyle = '#04101c'; c.beginPath(); c.arc(128, -8, 6, 0, 6.3); c.fill(); ink(c, 'M118 -8A10 10 0 0 1 138 -8', { w: 1, col: '#d9f6ff' }); glow(c, 128, -8, 22, 'rgba(160,240,255,A)', .5); }
  c.restore();
}
SCENES.sea = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#2a9ac0'], [.25, '#116a96'], [.6, '#0a3560'], [1, '#030c22']]); c.fillRect(0, 0, W, H);
  // surface + caustics
  c.save(); c.globalCompositeOperation = 'lighter';
  const rg = rng(4);
  for (let i = 0; i < 9; i++) { const a = -1.9 + i * .26 + Math.sin(t * .35 + i) * .05; beam(c, 270 + (i - 4) * 38, -60, a + 1.57 - .08, a + 1.57 + .08 + (i % 3) * .03, 980, 'rgba(170,240,255,A)', .20 - i % 3 * .03, 'lighter', 9); }
  c.restore();
  c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = .55; c.strokeStyle = '#c6f6ff'; c.lineWidth = .8; c.shadowColor = '#9fe8ff'; c.shadowBlur = 5;
  for (let k = 0; k < 60; k++) { const x0 = rg() * W, y0 = rg() * 340, ph = rg() * 6.3, rx = 10 + rg() * 22; c.globalAlpha = .5 * (1 - y0 / 380); c.beginPath(); c.ellipse(x0 + Math.sin(t * .7 + ph) * 8, y0 + Math.cos(t * .6 + ph) * 5, rx, rx * .45, ph, 0, 6.3); c.stroke(); }
  c.restore();
  ink(c, 'M0 54Q70 40 140 56T280 52T420 58T540 50', { col: '#e8fbff', w: 2, glow: 12 });
  // far shapes in the blue (parallax depth)
  wash(c, 'M-10 700C100 640 200 690 330 650C430 620 500 660 560 640V980H-10Z', '#06234a', { alpha: .7, blur: 6 });
  wash(c, 'M-10 800C120 760 240 800 380 770C470 750 520 780 560 770V980H-10Z', '#031433', { alpha: .85, blur: 3 });
  dolphin(c, 150, 700, .32, -.12, t + 1, { eye: false });
  dolphin(c, 318, 480, 0.95, -.2, t, {}); // mother
  dolphin(c, 210, 640, .42, -.12, t + 2, {}); // calf under her fin
  motes(c, t, { n: 140, seed: 6, speed: 4, size: 1, alpha: .6, col: '#d6f6ff', vy: -5 });
  cap(c, 'half a brain awake · one eye open', 270, 905, { size: 19, a: .9 });
};
SCENES.seaEye = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#1c6f96'], [.5, '#0b3d66'], [1, '#04122b']]); c.fillRect(0, 0, W, H);
  const cx = 270, cy = 470, R = 150;
  // skin
  c.fillStyle = lin(c, 0, 250, 540, 700, [[0, '#5b8aa6'], [.5, '#3c6683'], [1, '#17344c']]); c.fillRect(0, 200, W, 560);
  for (let i = 0; i < 40; i++) ink(c, `M${-20} ${230 + i * 14}Q${270} ${210 + i * 14 + Math.sin(i) * 20} ${560} ${236 + i * 14}`, { col: '#bfe9f6', w: .6, alpha: .18, pass: 1, glow: 0 });
  glow(c, 270, 140, 520, 'rgba(160,240,255,A)', .5);
  // eye
  const lid = `M${cx - R} ${cy}C${cx - R * .5} ${cy - R * .95},${cx + R * .5} ${cy - R * .95},${cx + R} ${cy}C${cx + R * .5} ${cy + R * .8},${cx - R * .5} ${cy + R * .8},${cx - R} ${cy}Z`;
  wash(c, lid, '#0a0f18');
  c.save(); c.clip(P(lid).p);
  c.fillStyle = rad(c, cx, cy, 0, 92, [[0, '#050505'], [.38, '#14100a'], [.5, '#8a5a1c'], [.8, '#c48a30'], [1, '#3a2408']]); c.beginPath(); c.arc(cx + Math.sin(t * .3) * 3, cy, 92, 0, 6.3); c.fill();
  for (let i = 0; i < 70; i++) { const a = i / 70 * 6.283; c.strokeStyle = 'rgba(255,220,150,.28)'; c.lineWidth = .8; c.beginPath(); c.moveTo(cx + Math.cos(a) * 40, cy + Math.sin(a) * 40); c.lineTo(cx + Math.cos(a) * 86, cy + Math.sin(a) * 86); c.stroke(); }
  c.fillStyle = '#020202'; c.beginPath(); c.ellipse(cx, cy, 38, 44, 0, 0, 6.3); c.fill();
  c.restore();
  // reflections: window of light and ripples of the surface
  c.save(); c.clip(P(lid).p); c.globalCompositeOperation = 'lighter';
  glow(c, cx - 44, cy - 56, 46, 'rgba(255,255,255,A)', .95); glow(c, cx + 50, cy + 36, 22, 'rgba(180,240,255,A)', .7);
  c.strokeStyle = 'rgba(190,245,255,.55)'; c.lineWidth = 1; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(cx - 30 + i * 3, cy - 40, 30 + i * 9, 8 + i * 2, .3 + Math.sin(t + i) * .05, 0, 6.3); c.stroke(); } c.restore();
  ink(c, lid, { w: 2.2, col: '#d9f6ff', glow: 10 });
  ink(c, `M${cx - R - 20} ${cy + 4}C${cx - R * .6} ${cy - R * 1.2},${cx + R * .6} ${cy - R * 1.2},${cx + R + 20} ${cy + 4}`, { w: 1.2, col: '#d9f6ff', alpha: .7 });
  ink(c, `M${cx - R - 10} ${cy + 20}C${cx - R * .5} ${cy + R * 1.05},${cx + R * .5} ${cy + R * 1.05},${cx + R + 10} ${cy + 20}`, { w: 1.2, col: '#d9f6ff', alpha: .5 });
  motes(c, t, { n: 90, seed: 9, size: 1.3, col: '#d6f6ff', vy: -9 });
  cap(c, 'the open eye watches for danger and keeps her near her calf', 270, 860, { size: 18, a: .9 });
};

// ---------- 3: the seminar ----------
function brain(c, x, y, s, t, p = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const sh = 'M-120 20C-130 -40 -90 -90 -30 -98C10 -108 60 -96 95 -62C130 -40 134 10 110 40C100 60 70 66 52 58C40 78 10 84 -6 70C-30 90 -80 80 -96 55C-112 50 -122 40 -120 20Z';
  wash(c, sh, rad(c, 0, 0, 0, 140, [[0, 'rgba(120,200,255,.35)'], [1, 'rgba(40,110,200,.15)']]));
  ink(c, sh, { w: 2, col: '#bfeaff', p });
  ['M-90 -40C-60 -60 -30 -40 -50 -20', 'M-20 -70C10 -60 0 -30 30 -40', 'M50 -60C80 -40 60 -10 90 -5', 'M-70 20C-40 0 -20 25 -5 5', 'M20 10C40 30 70 10 85 30', 'M-30 50C-10 40 10 60 30 45'].forEach((d, i) => ink(c, d, { w: 1.4, col: '#bfeaff', p: seg(p, i * .05, .5 + i * .08), alpha: .85 }));
  // washing flow: blue streams moving through, brightening as the cleaning goes
  c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(120,230,255,.9)'; c.lineWidth = 2; c.shadowColor = '#8ff'; c.shadowBlur = 8; c.setLineDash([10, 12]); c.lineDashOffset = -t * 40;
  [[-110, -30, 100, 30], [-100, 10, 110, -10], [-90, 40, 100, 50], [-100, -60, 90, -30]].forEach(([a, b, d, e], i) => { c.beginPath(); c.moveTo(a, b); c.bezierCurveTo(a + 80, b - 30 + i * 10, d - 80, e + 30, d, e); c.stroke(); });
  c.restore();
}


// ---------- 4: the lab, macro ----------
SCENES.fly = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#06121e'], [.5, '#0b2234'], [1, '#04080f']]); c.fillRect(0, 0, W, H);
  // bokeh: out-of-focus cold lab lights and other tubes
  const rb = rng(21); c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(5px)';
  for (let i = 0; i < 38; i++) { const x = rb() * W, y = rb() * H, r = 14 + rb() * 38; c.globalAlpha = .08 + rb() * .16; c.fillStyle = rb() < .7 ? '#7fd8ff' : '#e8fbff'; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); }
  c.restore();
  for (let i = 0; i < 4; i++) wash(c, `M${-50 + i * 160} 0L${60 + i * 160} 0L${300 + i * 160} 960L${190 + i * 160} 960Z`, 'rgba(160,220,255,.05)', { blur: 12 });
  glow(c, 120, 80, 520, 'rgba(160,225,255,A)', .5);
  // shaking: ghost copies of the tube
  const shake = Math.sin(t * 24) * 3.5;
  const tube = (dx, dy, a) => { c.save(); c.translate(270 + dx, 480 + dy); c.rotate(-.22);
    const T = 'M-420 -170H420V170H-420Z'; wash(c, T, lin(c, 0, -170, 0, 170, [[0, 'rgba(160,230,255,.22)'], [.5, 'rgba(90,160,200,.07)'], [1, 'rgba(160,230,255,.25)']]), { alpha: a });
    ink(c, 'M-420 -170H420M-420 170H420', { col: '#bff0ff', w: 2.2, alpha: a, glow: 9 }); ink(c, 'M-420 -150H420', { col: '#fff', w: 1, alpha: a * .8, glow: 3 }); ink(c, 'M-420 120H420', { col: '#9fe3f2', w: .8, alpha: a * .5 }); c.restore(); };
  tube(-shake * 2.4, shake, .28); tube(shake * 1.6, -shake * .6, .35); tube(0, 0, 1);
  // the fly (a she), in sharp focus, head toward us
  c.save(); c.translate(270 + shake * .5, 480); c.rotate(-.22);
  // body behind, soft
  wash(c, 'M60 40C150 -10 260 0 330 60C380 110 330 170 250 160C170 150 100 120 60 40Z', lin(c, 60, 0, 330, 160, [[0, '#4a3a28'], [1, '#1c1408']]), { blur: 3 });
  wash(c, 'M120 -30C200 -110 300 -90 360 -20C320 -50 220 -50 120 -30Z', 'rgba(190,225,240,.35)', { blur: 1 }); ink(c, 'M120 -30C200 -110 300 -90 360 -20', { w: 1, col: '#cfeaf6', alpha: .6 });
  ['M200 -60C230 -40 260 -20 290 -10', 'M230 -80C260 -50 300 -30 330 -25'].forEach((d, i) => ink(c, d, { w: .8, col: '#cfeaf6', alpha: .4, seed: i }));
  // legs gripping the glass
  ['M-50 60C-40 120 -30 150 -20 168', 'M30 70C60 130 70 150 90 168', 'M-70 20C-110 70 -130 110 -150 168'].forEach((d, i) => ink(c, d, { w: 2.2, col: '#d8c8a0', glow: 3, seed: i + 4 }));
  // head
  const eye = (ex, ey, rot) => { c.save(); c.translate(ex, ey); c.rotate(rot); const E = 'M-52 0C-52 -48 52 -48 52 0C52 56 -52 56 -52 0Z';
    wash(c, E, rad(c, -14, -16, 4, 72, [[0, '#ff6a4a'], [.5, '#c4251c'], [1, '#4a0a0c']]));
    c.save(); c.clip(P(E).p); c.strokeStyle = 'rgba(255,200,170,.28)'; c.lineWidth = .7; for (let a = -70; a < 70; a += 9) { c.beginPath(); c.moveTo(-60, a); c.lineTo(60, a + 14); c.stroke(); c.beginPath(); c.moveTo(a, -60); c.lineTo(a + 14, 60); c.stroke(); } c.restore();
    ink(c, E, { w: 1.5, col: '#ffd0c0', glow: 6 }); glow(c, -18, -20, 20, 'rgba(255,255,255,A)', .9); c.restore(); };
  wash(c, 'M-110 60C-90 -20 80 -20 100 60C110 120 -120 120 -110 60Z', '#7a5a38', { alpha: .9 });
  eye(-52, 28, -.12); eye(60, 30, .12);
  // face and a sad little brow, the way a child reads a feeling
  ink(c, 'M-100 -26Q-70 -40 -30 -26', { w: 1.6, col: '#e8d4b0', glow: 0 }); ink(c, 'M12 -22Q50 -40 106 -22', { w: 1.6, col: '#e8d4b0', glow: 0 });
  wash(c, 'M-14 58C-10 78 14 80 20 58Z', '#a88a5a'); ink(c, 'M-14 92Q3 80 18 92', { w: 1.8, col: '#e8d4b0', glow: 2 });
  ['M-110 6L-140 -4', 'M-108 26L-140 28', 'M104 8L136 -4', 'M110 30L140 30'].forEach((d, i) => ink(c, d, { w: 1, col: '#e8d4b0', alpha: .7, seed: i })); // bristles
  // tears
  const tear = (x, y, k) => { const yy = y + k * 22; wash(c, `M${x} ${yy - 10}C${x - 8} ${yy + 2} ${x - 7} ${yy + 12} ${x} ${yy + 14}C${x + 7} ${yy + 12} ${x + 8} ${yy + 2} ${x} ${yy - 10}Z`, rad(c, x - 2, yy, 0, 12, [[0, 'rgba(255,255,255,.95)'], [1, 'rgba(160,220,255,.5)']])); ink(c, `M${x} ${yy - 10}C${x - 8} ${yy + 2} ${x - 7} ${yy + 12} ${x} ${yy + 14}C${x + 7} ${yy + 12} ${x + 8} ${yy + 2} ${x} ${yy - 10}Z`, { w: 1, col: '#e8fbff' }); glow(c, x, yy, 30, 'rgba(180,235,255,A)', .5); ink(c, `M${x} ${y - 14}V${yy - 10}`, { w: 1, col: '#bfeaff', alpha: .6 }); };
  tear(-44, 74, .5 + .5 * Math.sin(t * 1.1)); tear(70, 78, .3 + .5 * Math.sin(t * 1.1 + 1));
  c.restore();
  // plug and food at the ends
  wash(c, 'M-170 300L-110 296L-110 360L-170 366Z', '#d8cfae', { alpha: .0 });
  // motion lines
  c.save(); c.globalAlpha = .35; ink(c, 'M20 460H70M10 500H60M20 540H64M500 430H460M510 470H466', { w: 1.4, col: '#9fe3f2', glow: 0, pass: 1 }); c.restore();
  motes(c, t, { n: 50, seed: 4, size: 1, alpha: .4, col: '#cfeaff', vy: -3 });
  // frame-edge foreground blur (shallow depth of field)
  wash(c, 'M0 0H540V70C380 40 160 40 0 70Z', '#04080f', { blur: 14, alpha: .8 }); wash(c, 'M0 960H540V890C380 920 160 920 0 890Z', '#04080f', { blur: 14, alpha: .8 });
  cap(c, '“I don’t know the answer. But does your wanting to know it make it right to hurt me?”', 270, 880, { size: 19, lines: ['“I don’t know the answer. But does your wanting', 'to know it make it right to hurt me?”'], a: .95 });
};

