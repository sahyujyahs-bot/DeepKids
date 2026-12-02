// Scenes: SCENES.name(c, t, o) draws one frame at time t (seconds) on a 540x960 space.

// ---------- 1 & 6: the lamp-lit room ----------
function room(c, t, o = {}) {
  const asleep = !!o.asleep, fx = 442, fy = 600, z = o.zoom || 1;
  c.save();
  if (z !== 1) { c.translate(o.cx == null ? W / 2 : o.cx, o.cy == null ? H / 2 : o.cy); c.scale(z, z); c.translate(-fx, -fy); }
  const dim = asleep ? .55 : 1;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#120d24'], [.6, '#241626'], [1, '#2a1a1c']]); c.fillRect(-400, -400, W + 800, H + 800);
  // wall doodles (faint ink stars)
  const r = rng(5); for (let i = 0; i < 26; i++) { const x = r() * W, y = 80 + r() * 520, s = 3 + r() * 5; ink(c, `M${x - s} ${y}H${x + s}M${x} ${y - s}V${y + s}`, { col: '#8f84c8', w: .8, alpha: .35, glow: 2, pass: 1 }); }
  // window with moon
  const win = 'M40 420V215Q40 120 120 120Q200 120 200 215V420Z';
  wash(c, win, lin(c, 0, 120, 0, 420, [[0, '#0a1a52'], [1, '#33327e']]));
  c.save(); c.clip(P(win).p); const rr = rng(8); for (let i = 0; i < 40; i++) { c.globalAlpha = .4 + .5 * Math.abs(Math.sin(t * 1.2 + i)); c.fillStyle = '#fff'; c.fillRect(40 + rr() * 160, 120 + rr() * 300, 1.4, 1.4); }
  c.globalAlpha = 1; const mx = 140, my = 210; glow(c, mx, my, 70, 'rgba(190,210,255,A)', asleep ? .8 : .5);
  c.fillStyle = '#f4f0dc'; c.beginPath(); c.arc(mx, my, 24, 0, 6.3); c.fill(); c.fillStyle = '#17206a'; c.beginPath(); c.arc(mx + 10, my - 6, 22, 0, 6.3); c.fill(); c.restore();
  ink(c, win, { col: '#c9c0ee', w: 1.8 }); ink(c, 'M120 120V420M40 300H200', { col: '#c9c0ee', w: 1.4, alpha: .8 });
  beam(c, 120, 300, 1.2, 2.0, 520, 'rgba(110,140,255,A)', asleep ? .22 : .12);
  // lamp light on wall
  glow(c, fx, fy - 20, 560, 'rgba(255,150,60,A)', .5 * dim); glow(c, fx, fy - 10, 260, 'rgba(255,200,120,A)', .45 * dim);
  // mother's shadow on the wall (long, soft, thrown away from the lamp)
  wash(c, 'M-20 760C-10 560 20 420 80 340C120 290 170 300 200 360C230 430 250 600 270 780Z', '#05030c', { blur: 14, alpha: .55 * dim });
  // bed
  const blanket = 'M-10 800C80 770 170 790 250 772C330 756 420 770 560 740V980H-10Z';
  wash(c, blanket, lin(c, 0, 740, 540, 980, [[0, '#6b3a3a'], [.5, '#8a4a3a'], [1, '#3a2030']]));
  wash(c, blanket, rad(c, fx, fy + 120, 0, 380, [[0, 'rgba(255,180,90,.55)'], [1, 'rgba(255,180,90,0)']]), { comp: 'lighter', alpha: dim });
  hatch(c, blanket, { ang: .7, gap: 5, alpha: .35, fade: [200, 780, 80, 960] });
  ['M60 830C110 850 170 850 220 835', 'M250 860C310 880 380 870 440 850', 'M20 900C120 925 230 915 330 890', 'M360 910C420 930 480 920 540 900'].forEach((d, i) => ink(c, d, { w: 1.1, alpha: .7, seed: i + 2, col: '#e9c9a0' }));
  // pillow + girl
  wash(c, 'M232 760C240 705 340 690 395 722C410 745 395 790 340 800C280 806 238 790 232 760Z', '#e8dcc4', { alpha: .85 });
  ink(c, 'M232 760C240 705 340 690 395 722C410 745 395 790 340 800C280 806 238 790 232 760Z', { w: 1.2, col: '#f0d9b0' });
  wash(c, 'M250 735C250 690 330 680 372 715C380 750 310 790 270 780Z', '#1c1018'); // hair spread
  const face = 'M290 712C320 700 362 716 364 748C364 780 330 800 304 790C280 780 272 730 290 712Z';
  wash(c, face, lin(c, 280, 700, 370, 800, [[0, '#f0b98c'], [1, '#c98a62']]));
  wash(c, face, rad(c, fx - 60, fy + 120, 0, 120, [[0, 'rgba(255,200,130,.6)'], [1, 'rgba(255,200,130,0)']]), { comp: 'lighter' });
  ink(c, face, { w: 1.2, col: '#ffe0c0' });
  if (asleep) { ink(c, 'M300 745Q310 751 320 745M336 745Q346 751 356 745', { w: 1.3, col: '#3a1d18', glow: 0 }); ink(c, 'M318 772Q328 777 338 772', { w: 1.2, col: '#7a3a30', glow: 0 }); }
  else { ink(c, 'M300 745Q310 739 320 745M336 745Q346 739 356 745', { w: 1.3, col: '#3a1d18', glow: 0 }); wash(c, 'M320 768Q330 782 340 768Z', '#7a2a28'); }
  ink(c, 'M326 748L324 760L331 760', { w: .9, col: '#b06a4a', glow: 0, alpha: .8 });
  // blanket up to chin
  wash(c, 'M262 788C300 770 350 772 400 765C440 760 470 770 500 780L500 800C420 800 330 810 262 800Z', '#9a5340'); ink(c, 'M262 788C300 770 350 772 400 765C440 760 470 770 500 780', { w: 1.3, col: '#f0c8a0' });
  // mother, seated, bending toward her
  const body = 'M70 800C50 700 70 610 125 570C150 552 180 548 200 556C225 575 232 620 236 665C240 710 262 760 280 800Z';
  wash(c, body, lin(c, 70, 560, 280, 800, [[0, '#4a1d2e'], [1, '#7a2c3a']]));
  wash(c, body, rad(c, fx, fy, 0, 380, [[0, 'rgba(255,170,90,.7)'], [1, 'rgba(255,170,90,0)']]), { comp: 'lighter', alpha: dim });
  hatch(c, body, { ang: 1.1, gap: 4, alpha: .5, fade: [270, 650, 70, 700] });
  ink(c, body, { w: 1.5, col: '#ffd9b0' });
  ink(c, 'M200 570C230 610 262 650 300 700M215 600C240 640 270 665 306 690', { w: 1.1, col: '#ffd9b0', alpha: .8 }); // arm and sleeve
  wash(c, 'M296 690C312 680 332 690 330 704C326 716 306 716 296 706Z', '#e8a878'); ink(c, 'M296 690C312 680 332 690 330 704C326 716 306 716 296 706Z', { w: 1, col: '#ffe4c8' });
  wash(c, 'M200 556C190 575 150 585 125 575C140 540 170 540 200 556Z', '#e8a878', { alpha: .0 });
  // head (profile facing right toward the girl)
  const head = 'M168 500C170 470 205 462 225 482C232 492 232 503 238 510L228 514C232 522 226 530 222 534C220 545 205 556 188 552C170 546 164 522 168 500Z';
  wash(c, head, lin(c, 160, 470, 240, 560, [[0, '#d8946a'], [1, '#f2b98c']]));
  wash(c, head, rad(c, fx, fy - 70, 0, 260, [[0, 'rgba(255,190,110,.75)'], [1, 'rgba(255,190,110,0)']]), { comp: 'lighter', alpha: dim });
  ink(c, head, { w: 1.4, col: '#ffe4c8' });
  wash(c, 'M160 505C150 460 180 440 215 458C225 470 215 480 205 474C190 470 180 490 182 520C172 525 162 520 160 505Z', '#150b12'); wash(c, 'M130 478C118 462 140 442 160 452C165 470 148 488 130 478Z', '#150b12');
  ink(c, 'M158 470C170 450 205 445 220 462', { w: 1, col: '#ffd9b0', alpha: .8 });
  ink(c, 'M212 497Q220 493 227 497', { w: 1.2, col: '#2a1410', glow: 0 }); ink(c, 'M224 528Q230 531 235 527', { w: 1, col: '#7a3a30', glow: 0 });
  // bedside table + oil lamp
  wash(c, 'M360 800V690H550V800Z', '#2a1810'); ink(c, 'M360 690H550', { w: 1.6, col: '#c99a60' }); ink(c, 'M372 690V800M540 690V800', { w: 1, col: '#7a5a38', alpha: .8 });
  const base = 'M412 690C410 668 420 656 442 656C464 656 474 668 472 690Z';
  wash(c, base, lin(c, 410, 656, 475, 690, [[0, '#e8b860'], [1, '#7a4a18']])); ink(c, base, { w: 1.3, col: '#ffe0a0' });
  const chimney = 'M424 656C418 620 420 580 430 560Q442 548 454 560C464 580 466 620 460 656Z';
  wash(c, chimney, 'rgba(255,230,170,.18)', { comp: 'lighter' }); ink(c, chimney, { w: 1.2, col: '#ffe9b8', alpha: .85 });
  flame(c, fx, 628, 1.1, t, { a: .75 * (asleep ? .6 : 1) });
  // dust in the lamp light
  motes(c, t, { n: 70, seed: 3, box: [250, 380, 540, 800], size: 1, alpha: .7, vy: -4, vx: -2 });
  c.restore();
}
SCENES.roomWide = (c, t) => room(c, t, { zoom: 1 });
SCENES.roomFlame = (c, t) => room(c, t, { zoom: 3, cx: 330, cy: 330 });
SCENES.roomAsleep = (c, t) => { room(c, t, { asleep: true }); };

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
SCENES.seminar = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#0a0d1c'], [1, '#050610']]); c.fillRect(0, 0, W, H);
  // projector beam from behind the audience to the screen
  beam(c, 270, 990, -1.95, -1.19, 760, 'rgba(255,244,214,A)', .5, 'lighter', 8);
  beam(c, 270, 990, -1.75, -1.39, 760, 'rgba(255,255,255,A)', .22, 'lighter', 4);
  // screen
  const sc = 'M70 120H470V400H70Z';
  wash(c, sc, lin(c, 70, 120, 470, 400, [[0, '#14304e'], [1, '#07142c']]));
  glow(c, 270, 260, 330, 'rgba(120,190,255,A)', .5);
  ink(c, sc, { w: 2, col: '#cfe6ff' });
  brain(c, 230, 262, .95, t, 1);
  // moon and small droplets on the slide
  c.save(); c.fillStyle = '#e8e2c8'; c.beginPath(); c.arc(408, 170, 15, 0, 6.3); c.fill(); c.fillStyle = '#14304e'; c.beginPath(); c.arc(415, 165, 13, 0, 6.3); c.fill(); c.restore();
  cap(c, 'sleep: the brain is washed', 270, 372, { size: 17, col: '#cfe6ff', a: .9 });
  // scientist, lit cold from the slide, warm rim from the beam
  const sx = 395;
  const coat = `M${sx - 36} 470C${sx - 52} 560 ${sx - 60} 680 ${sx - 70} 800L${sx + 60} 800C${sx + 52} 680 ${sx + 44} 560 ${sx + 34} 470C${sx + 20} 452 ${sx - 20} 452 ${sx - 36} 470Z`;
  wash(c, coat, lin(c, sx - 60, 470, sx + 60, 800, [[0, '#2a4a8a'], [1, '#0c1430']]));
  wash(c, coat, rad(c, 270, 260, 0, 460, [[0, 'rgba(150,210,255,.5)'], [1, 'rgba(150,210,255,0)']]), { comp: 'lighter' });
  hatch(c, coat, { ang: 1.2, gap: 4, alpha: .45, fade: [sx + 60, 600, sx - 60, 640] }); ink(c, coat, { w: 1.5, col: '#cfe6ff' });
  ink(c, `M${sx - 30} 480C${sx - 70} 450 ${sx - 100} 420 ${sx - 128} 395`, { w: 8, col: '#2a4a8a', glow: 0, alpha: .9 }); // pointing arm
  ink(c, `M${sx - 30} 480C${sx - 70} 450 ${sx - 100} 420 ${sx - 128} 395`, { w: 1.4, col: '#cfe6ff' });
  ink(c, `M${sx - 128} 395L${sx - 158} 362`, { w: 1.6, col: '#ffefc0', glow: 8 });
  ink(c, `M${sx + 30} 480C${sx + 50} 540 ${sx + 36} 590 ${sx + 10} 610`, { w: 1.3, col: '#cfe6ff', alpha: .8 });
  const hd = `M${sx - 22} 410C${sx - 24} 380 ${sx + 2} 366 ${sx + 20} 382C${sx + 30} 394 ${sx + 28} 410 ${sx + 22} 424C${sx + 16} 440 ${sx - 12} 442 ${sx - 22} 410Z`;
  wash(c, hd, lin(c, sx - 20, 380, sx + 30, 440, [[0, '#e8b48a'], [1, '#b88060']])); wash(c, hd, rad(c, 270, 260, 0, 300, [[0, 'rgba(170,220,255,.6)'], [1, 'rgba(170,220,255,0)']]), { comp: 'lighter' }); ink(c, hd, { w: 1.3, col: '#d8ecff' });
  wash(c, `M${sx - 26} 404C${sx - 34} 366 ${sx + 4} 352 ${sx + 26} 376C${sx + 10} 372 ${sx - 10} 380 ${sx - 12} 406Z`, '#0a0612'); wash(c, `M${sx + 16} 358a16 16 0 1 1 1 0Z`, '#0a0612'); ink(c, `M${sx + 16} 358a16 16 0 1 1 1 0Z`, { w: 1, col: '#ffe0b0', alpha: .7 });
  ink(c, `M${sx - 14} 402Q${sx - 10} 399 ${sx - 6} 402`, { w: 1.1, col: '#2a1410', glow: 0 });
  ink(c, `M${sx - 10} 800C${sx - 14} 860 ${sx - 12} 900 ${sx - 10} 940M${sx + 30} 800C${sx + 34} 860 ${sx + 32} 900 ${sx + 30} 940`, { w: 1.4, col: '#cfe6ff', alpha: .7 });
  // audience heads in the dark foreground (low camera)
  const ra = rng(12);
  for (let row = 0; row < 2; row++) for (let i = 0; i < 6; i++) { const hx = i * 100 + (row ? 40 : -5) + ra() * 14, hy = 880 + row * 70 + ra() * 8, s = 1 + row * .25;
    c.fillStyle = row ? '#020208' : '#04050e'; c.beginPath(); c.ellipse(hx, hy, 34 * s, 40 * s, 0, 0, 6.3); c.fill(); c.beginPath(); c.moveTo(hx - 55 * s, hy + 60); c.quadraticCurveTo(hx, hy - 30 * s, hx + 55 * s, hy + 60); c.fill();
    c.strokeStyle = 'rgba(255,230,190,.45)'; c.lineWidth = 1.3; c.shadowColor = '#ffe9c0'; c.shadowBlur = 5; c.beginPath(); c.arc(hx, hy, 34 * s, -2.3, -.8); c.stroke(); c.shadowBlur = 0; }
  motes(c, t, { n: 140, seed: 2, box: [60, 160, 480, 960], size: 1, alpha: .6, vy: -3, vx: 2 });
  cap(c, '', 24, 640, { size: 15, a: .95, align: 'left', lh: 18, lines: ['Nedergaard lab, 2013, in mice.', 'Other scientists think:', 'tidying memories,', 'saving energy.'] });
};
SCENES.seminar.__dummy = 0;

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

// ---------- 5: the ashram under the banyan ----------
SCENES.ashram = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#c8702a'], [.35, '#d89048'], [.62, '#a8682c'], [1, '#3a2410']]); c.fillRect(0, 0, W, H);
  const sx = 400, sy = 300;
  glow(c, sx, sy, 420, 'rgba(255,200,110,A)', .5); glow(c, sx, sy, 110, 'rgba(255,240,200,A)', .6);
  c.fillStyle = '#fff6d8'; c.beginPath(); c.arc(sx, sy, 34, 0, 6.3); c.fill();
  // far hut and ground
  wash(c, 'M300 640L380 590L460 640V700H300Z', '#6a4020', { alpha: .7, blur: 2 });
  wash(c, 'M-10 700C120 680 300 690 560 700V980H-10Z', lin(c, 0, 690, 0, 960, [[0, '#a86a30'], [1, '#2a1808']]));
  // banyan: canopy and hanging roots, lit from behind
  const can = 'M-20 -10H560V170C520 250 470 190 430 250C390 190 340 230 300 160C250 250 190 200 150 260C110 200 60 250 20 190C-10 220 -20 190 -20 170Z';
  wash(c, can, lin(c, 0, 0, 0, 260, [[0, '#1c2410'], [1, '#3a3a14']]));
  const rl = rng(31); c.save(); c.clip(P(can).p); for (let i = 0; i < 120; i++) { const x = rl() * W, y = rl() * 240, r = 10 + rl() * 26; c.fillStyle = rl() < .5 ? 'rgba(70,80,20,.5)' : 'rgba(250,200,100,.18)'; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); } c.restore();
  ink(c, can, { w: 1.5, col: '#ffd890', alpha: .7 });
  for (let i = 0; i < 16; i++) { const x = 20 + i * 34 + rl() * 12, y0 = 200 + rl() * 40, y1 = 420 + rl() * 240; ink(c, `M${x} ${y0}C${x + 8} ${y0 + 60} ${x - 8} ${y1 - 60} ${x + Math.sin(i) * 5} ${y1}`, { w: 1.3 + (i % 3) * .5, col: '#f3c37a', alpha: .75, seed: i, glow: 3 }); }
  // trunk of roots on the left
  const tr = 'M-20 160C30 200 60 330 40 480C20 620 60 700 70 760L-20 780Z';
  wash(c, tr, lin(c, -20, 0, 160, 0, [[0, '#2a1808'], [1, '#6a4420']])); for (let i = 0; i < 6; i++) ink(c, `M${-10 + i * 12} 180C${20 + i * 10} 360 ${i * 16} 560 ${30 + i * 8} 760`, { w: 1.4, col: '#f0c080', alpha: .7, seed: i + 9 });
  ink(c, tr, { w: 1.8, col: '#ffd890' });
  // sun shafts through leaves
  beam(c, sx, sy, 1.75, 2.05, 800, 'rgba(255,225,150,A)', .16, 'lighter', 7); beam(c, sx, sy, 2.2, 2.45, 800, 'rgba(255,225,150,A)', .12, 'lighter', 7); beam(c, sx, sy, 1.45, 1.62, 800, 'rgba(255,225,150,A)', .12, 'lighter', 7);
  // sage Uddalaka (left) and the boy Shvetaketu (right), the fire between
  const sage = 'M110 800C90 740 100 660 135 620C150 604 190 604 205 624C240 670 250 740 235 800Z';
  wash(c, sage, lin(c, 100, 610, 240, 800, [[0, '#f6ead0'], [1, '#c8a870']])); wash(c, sage, rad(c, sx, sy, 0, 500, [[0, 'rgba(255,220,140,.5)'], [1, 'rgba(255,220,140,0)']]), { comp: 'lighter' });
  hatch(c, sage, { ang: .8, gap: 4, alpha: .35, col: '#5a3a14', fade: [100, 700, 240, 700] }); ink(c, sage, { w: 1.5, col: '#fff0c8' });
  wash(c, 'M138 598C138 568 190 566 196 596C196 622 178 640 166 640C150 640 138 624 138 598Z', '#b07848'); ink(c, 'M138 598C138 568 190 566 196 596C196 622 178 640 166 640C150 640 138 624 138 598Z', { w: 1.3, col: '#ffe8c0' });
  wash(c, 'M150 622C160 670 176 676 190 628C176 650 160 650 150 622Z', '#f4efe2'); ink(c, 'M150 622C160 670 176 676 190 628', { w: 1, col: '#fff' });
  wash(c, 'M140 580C136 556 160 548 180 552C194 556 198 572 194 584C176 566 156 568 140 580Z', '#f1ead8'); // white hair
  ink(c, 'M182 600Q188 597 192 600', { w: 1, col: '#3a2410', glow: 0 });
  ink(c, 'M205 650C240 640 262 628 276 612', { w: 1.4, col: '#fff0c8' }); // teaching hand
  const boy = 'M330 800C320 750 330 710 350 690C366 678 392 678 408 692C426 712 430 760 424 800Z';
  wash(c, boy, lin(c, 320, 680, 430, 800, [[0, '#e07a30'], [1, '#8a3a18']])); hatch(c, boy, { ang: 1, gap: 4, alpha: .35, fade: [430, 740, 330, 740] }); ink(c, boy, { w: 1.4, col: '#ffe0a8' });
  wash(c, 'M346 662C346 640 392 640 396 662C396 682 384 692 372 692C356 692 346 680 346 662Z', '#c88858'); ink(c, 'M346 662C346 640 392 640 396 662C396 682 384 692 372 692C356 692 346 680 346 662Z', { w: 1.3, col: '#ffe8c0' });
  wash(c, 'M352 646C352 630 388 628 392 646C378 640 366 642 352 646Z', '#150b08'); wash(c, 'M366 630a8 8 0 1 1 1 0Z', '#150b08');
  ink(c, 'M356 660Q362 657 368 660M376 660Q382 657 388 660', { w: 1, col: '#2a1410', glow: 0 });
  // sacred fire between them, smoke rising through the light
  wash(c, 'M232 800L346 800L336 776L242 776Z', '#3a2210'); ink(c, 'M232 800L346 800L336 776L242 776Z', { w: 1.2, col: '#d8a860' });
  flame(c, 289, 772, 1.5, t, { a: .8, r: 120 }); flame(c, 268, 776, .9, t + 1, { a: .3 }); flame(c, 310, 776, .8, t + 2, { a: .3 });
  for (let i = 0; i < 3; i++) { let d = 'M' + (289 + i * 4) + ' 730'; for (let k = 1; k < 8; k++) d += `Q${289 + i * 4 + Math.sin(t * .8 + k + i) * 22} ${730 - k * 34 + 17} ${289 + i * 4 + Math.sin(t * .8 + k * 1.3 + i) * 26} ${730 - k * 34}`; ink(c, d, { w: 5 - i, col: '#7a5a3a', alpha: .3, glow: 14, pass: 1 }); }
  motes(c, t, { n: 160, seed: 8, size: 1, alpha: .9, col: '#fff0c0', vy: -5, vx: 4 });
  cap(c, 'a tradition’s teaching · Chandogya Upanishad 6.8.1', 270, 868, { size: 17, a: .95 });
  cap(c, '“…svapiti: he has gone to his own self (sva).”', 270, 892, { size: 17, a: .95, col: '#ffe9b8' });
};

// ---------- 6 end card ----------
SCENES.end = (c, t) => {
  room(c, t, { asleep: true });
  c.fillStyle = 'rgba(8,6,20,.55)'; c.fillRect(0, 0, W, H);
  c.save(); c.textAlign = 'center'; c.fillStyle = '#fff6e0'; c.shadowColor = 'rgba(0,0,0,.9)'; c.shadowBlur = 10;
  c.font = '34px "Rozha One"'; c.fillText('Nobody knows', 270, 410); c.fillText('why we sleep.', 270, 452);
  c.font = '30px "Rozha One"'; c.fillStyle = '#ffd98a'; c.fillText('What do you think?', 270, 520);
  c.font = '600 18px Mukta'; c.fillStyle = '#e8ecff'; c.fillText('DeepKids  ·  app.deepkids.in', 270, 840); c.restore();
};
