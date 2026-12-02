// Scenes with people: the room (1, 6), the seminar (3), the ashram (5), the end card.
function limb(c, d, w, col, lw, edge) { const q = P(d).p; c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = edge || '#2a140c'; c.lineWidth = w + 3 * lw; c.stroke(q); c.strokeStyle = col; c.lineWidth = w; c.stroke(q); c.restore(); }

// ---------- 1 & 6: the lamp-lit room ----------
function room(c, t, o = {}) {
  const asleep = !!o.asleep, fx = 505, fy = 632, z = o.zoom || 1, dim = asleep ? .6 : 1;
  c.save();
  if (z !== 1) { c.translate(o.cx, o.cy); c.scale(z, z); c.translate(-fx, -fy); }
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#0e0b22'], [.6, '#21142a'], [1, '#2a1a1c']]); c.fillRect(-400, -400, W + 800, H + 800);
  const win = 'M40 420V215Q40 120 120 120Q200 120 200 215V420Z';
  wash(c, win, lin(c, 0, 120, 0, 420, [[0, '#0a1a52'], [1, '#33327e']]));
  c.save(); c.clip(P(win).p); const rr = rng(8);
  for (let i = 0; i < 40; i++) { c.globalAlpha = .4 + .5 * Math.abs(Math.sin(t * 1.2 + i)); c.fillStyle = '#fff'; c.fillRect(40 + rr() * 160, 120 + rr() * 300, 1.4, 1.4); }
  c.globalAlpha = 1; glow(c, 140, 210, 70, 'rgba(190,210,255,A)', .6);
  c.fillStyle = '#f4f0dc'; c.beginPath(); c.arc(140, 210, 24, 0, 6.3); c.fill(); c.fillStyle = '#17206a'; c.beginPath(); c.arc(150, 204, 22, 0, 6.3); c.fill(); c.restore();
  ink(c, win, { col: '#c9c0ee', w: 1.8 }); ink(c, 'M120 120V420M40 300H200', { col: '#c9c0ee', w: 1.4, alpha: .8 });
  beam(c, 120, 300, 1.2, 2.0, 560, 'rgba(110,140,255,A)', asleep ? .2 : .12);
  glow(c, fx, fy, 620, 'rgba(255,150,60,A)', .55 * dim); glow(c, fx, fy, 240, 'rgba(255,205,130,A)', .5 * dim);
  // her shadow, thrown big onto the wall by the lamp
  wash(c, 'M-60 960C-60 700 -40 520 0 430C30 350 100 320 140 370C180 430 190 640 210 960Z', '#05030c', { blur: 18, alpha: .5 * dim });
  // the mother, bending over her
  fig(c, 190, 425, 1.55, 1, .12, (lw) => {
    const sr = 'M-34 92C-58 120,-78 210,-92 330C-100 400,-104 460,-104 560L120 560C116 470,110 380,100 300C92 236,80 170,58 128C42 104,20 94,0 92C-12 90,-24 90,-34 92Z';
    wash(c, sr, lin(c, -100, 0, 160, 0, [[0, '#3a0c18'], [.6, '#7a1f2e'], [1, '#b8443a']]));
    wash(c, sr, rad(c, 160, 200, 0, 260, [[0, 'rgba(255,170,90,.45)'], [1, 'rgba(255,170,90,0)']]), { comp: 'lighter', alpha: dim });
    ['M-20 96C10 160,60 250,110 340', 'M-26 100C4 170,50 262,98 360'].forEach((d, i) => ink(c, d, { w: lw * 2.4, col: '#e8b860', glow: 3, seed: i })); // pallu border
    ['M-60 200C-40 300,-30 400,-40 520', 'M0 260C20 340,40 430,50 540', 'M60 330C80 400,96 470,110 550'].forEach((d, i) => ink(c, d, { w: lw * 1.2, col: '#ffb8a0', alpha: .5, seed: i + 3 }));
    ink(c, 'M0 92C20 94,42 104,58 128C82 170,98 236,116 300', { w: lw * 2, col: '#ffcf96', glow: 5 });
  });
  // bed, pillow
  wash(c, 'M-20 846C100 836 200 850 300 852C400 854 480 842 560 834V980H-20Z', lin(c, 0, 836, 0, 980, [[0, '#c8a888'], [1, '#5a3a30']]));
  c.save(); c.translate(55, 0);
  const pil = 'M150 866C150 816 230 801 320 804C410 808 450 836 440 876C430 911 330 921 240 916C180 912 150 896 150 866Z';
  wash(c, pil, lin(c, 150, 820, 440, 930, [[0, '#a89888'], [1, '#f0e2c8']])); ink(c, pil, { w: 1.3, col: '#ffe8c4' });
  // the child, lying on her back, face up
  profile(c, 300, 790, 1.15, { skin: SKIN.child, nose: .55, rot: -1.5, hair: 'long', eyes: asleep ? 'closed' : 'sleepy', mouth: asleep ? 'closed' : 'open', rim: '#ffe2b0' });
  const bl = 'M352 758C420 738 480 746 560 726V980H250C300 950 330 900 346 850C352 820 352 790 352 758Z';
  wash(c, bl, lin(c, 350, 740, 560, 980, [[0, '#b05a3c'], [.5, '#8a3a30'], [1, '#3a1824']]));
  wash(c, bl, rad(c, fx, fy, 0, 330, [[0, 'rgba(255,190,110,.6)'], [1, 'rgba(255,190,110,0)']]), { comp: 'lighter', alpha: dim });
  ink(c, bl, { w: 1.4, col: '#ffd0a0' }); ['M380 800C420 820 470 815 520 800', 'M360 870C420 890 480 880 540 860', 'M330 930C400 945 470 940 540 925'].forEach((d, i) => ink(c, d, { w: 1, col: '#f0b890', alpha: .7, seed: i }));
  ink(c, 'M352 758C420 738 480 746 560 726', { w: 3, col: '#e8b860', glow: 3 }); // gold border
  handS(c, 384, 758, 2.3, .95, SKIN.child);
  c.restore();
  fig(c, 190, 425, 1.55, 1, .12, (lw) => {
    limb(c, 'M8 125Q-34 205 -30 262Q14 252 58 218', 30, SKIN.mother[1], lw, '#3a1a10');
    limb(c, 'M8 125Q-22 175 -27 212', 36, '#0f4e4a', lw, '#3a1a10'); ink(c, 'M-40 205Q-27 220 -12 210', { w: lw * 2, col: '#e8b860', glow: 2 }); // blouse sleeve
    ink(c, 'M-30 262Q14 252 58 218', { w: lw * 1.8, col: '#ffcf96', glow: 4 });
    handS(c, 56, 220, .2, 1.9, SKIN.mother);
  });
  profile(c, 267, 457, 1.55, { skin: SKIN.mother, rot: .75, hair: 'bun', eyes: 'sleepy', mouth: 'smile', bindi: true, rim: '#ffd49a' });
  // bedside table and brass lamp
  wash(c, 'M462 980V700H560V980Z', '#24140c'); ink(c, 'M462 700H560', { w: 1.6, col: '#c99a60' });
  const base = 'M478 700C476 680 485 668 505 668C525 668 534 680 532 700Z';
  wash(c, base, lin(c, 478, 668, 532, 700, [[0, '#f0c060'], [1, '#7a4a18']])); ink(c, base, { w: 1.3, col: '#ffe0a0' });
  const ch = 'M489 668C484 636 486 602 494 586Q505 575 516 586C524 602 526 636 521 668Z';
  wash(c, ch, 'rgba(255,230,170,.16)', { comp: 'lighter' }); ink(c, ch, { w: 1.2, col: '#ffe9b8', alpha: .85 });
  flame(c, 505, 640, 1.1, t, { a: .75 * dim });
  motes(c, t, { n: 70, seed: 3, box: [250, 380, 540, 860], size: 1, alpha: .7, vy: -4, vx: -2 });
  c.restore();
}
SCENES.roomWide = (c, t) => room(c, t);
SCENES.roomFlame = (c, t) => room(c, t, { zoom: 3, cx: 270, cy: 420 });
SCENES.roomAsleep = (c, t) => room(c, t, { asleep: true });
SCENES.end = (c, t) => {
  room(c, t, { asleep: true }); c.fillStyle = 'rgba(8,6,20,.55)'; c.fillRect(0, 0, W, H);
  c.save(); c.textAlign = 'center'; c.fillStyle = '#fff6e0'; c.shadowColor = 'rgba(0,0,0,.9)'; c.shadowBlur = 10;
  c.font = '34px "Rozha One"'; c.fillText('Nobody knows', 270, 300); c.fillText('why we sleep.', 270, 342);
  c.font = '30px "Rozha One"'; c.fillStyle = '#ffd98a'; c.fillText('What do you think?', 270, 410);
  c.font = '600 18px Mukta'; c.fillStyle = '#e8ecff'; c.fillText('DeepKids  ·  app.deepkids.in', 270, 900); c.restore();
};

// ---------- 3: the seminar ----------
SCENES.seminar = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#0a0d1c'], [1, '#050610']]); c.fillRect(0, 0, W, H);
  beam(c, 240, 990, -1.93, -1.40, 760, 'rgba(255,244,214,A)', .45, 'lighter', 8); beam(c, 240, 990, -1.75, -1.55, 760, 'rgba(255,255,255,A)', .2, 'lighter', 4);
  const sc = 'M30 110H330V370H30Z';
  wash(c, sc, lin(c, 30, 110, 330, 370, [[0, '#14304e'], [1, '#07142c']])); glow(c, 180, 240, 300, 'rgba(120,190,255,A)', .5); ink(c, sc, { w: 2, col: '#cfe6ff' });
  brain(c, 170, 245, .78, t, 1);
  c.save(); c.fillStyle = '#e8e2c8'; c.beginPath(); c.arc(298, 140, 12, 0, 6.3); c.fill(); c.fillStyle = '#14304e'; c.beginPath(); c.arc(304, 136, 11, 0, 6.3); c.fill(); c.restore();
  // the scientist, facing the slide, its cold light on her face
  const coat = '#e8eef4';
  fig(c, 420, 330, 1.4, -1, 0, (lw) => {
    const body = 'M-40 92C-62 120,-74 220,-78 330C-80 420,-80 470,-80 560L120 560C116 440,108 360,100 290C92 220,82 160,60 124C46 104,26 94,6 92C-10 90,-26 90,-40 92Z';
    wash(c, body, lin(c, -80, 0, 120, 0, [[0, '#3a4a66'], [.5, '#9aaac4'], [1, coat]]));
    wash(c, 'M6 92L40 190L60 124C46 104 26 94 6 92Z', '#123a7a'); ink(c, 'M6 92L40 190', { w: lw * 2, col: '#e8b860' });
    ink(c, 'M40 190L34 290M60 124L86 200', { w: lw * 1.3, col: '#5a6a84', glow: 0 }); ink(c, body, { w: lw * 1.3, col: '#203048', glow: 0, alpha: .6, pass: 1 });
    ink(c, 'M6 92C26 94,46 104,60 124C82 160,92 220,100 290', { w: lw * 2, col: '#bfe4ff', glow: 6 });
    limb(c, 'M18 125Q70 190 100 178Q135 160 168 132', 30, '#dfe6ee', lw, '#203048'); ink(c, 'M100 178Q135 160 168 132', { w: lw * 2, col: '#bfe4ff', glow: 5 });
    handS(c, 168, 132, -.75, 1.7, SKIN.sci);
  });
  profile(c, 420, 330, 1.4, { dir: -1, skin: SKIN.sci, hair: 'bun', glasses: true, eyes: 'open', mouth: 'open', bindi: true, rim: '#bfe4ff' });
  ink(c, 'M120 448L176 280', { col: '#ff6a5a', w: 1.2, glow: 8, alpha: .9 }); glow(c, 176, 280, 14, 'rgba(255,90,80,A)', .9);
  const ra = rng(12);
  for (let i = 0; i < 6; i++) { const hx = i * 100 - 5 + ra() * 14, hy = 905 + ra() * 10;
    c.fillStyle = '#03040c'; c.beginPath(); c.ellipse(hx, hy, 36, 42, 0, 0, 6.3); c.fill(); c.beginPath(); c.moveTo(hx - 60, hy + 70); c.quadraticCurveTo(hx, hy - 30, hx + 60, hy + 70); c.fill();
    c.strokeStyle = 'rgba(255,230,190,.45)'; c.lineWidth = 1.3; c.beginPath(); c.arc(hx, hy, 36, -2.3, -.8); c.stroke(); }
  motes(c, t, { n: 140, seed: 2, box: [40, 160, 500, 960], size: 1, alpha: .6, vy: -3, vx: 2 });
  cap(c, '', 24, 640, { size: 15, a: .95, align: 'left', lh: 18, lines: ['Nedergaard lab, 2013, in mice.', 'Other scientists think:', 'tidying memories,', 'saving energy.'] });
};

// ---------- 5: the ashram under the banyan, golden hour ----------
SCENES.ashram = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#b8602a'], [.4, '#e09048'], [.62, '#a8682c'], [1, '#2a1808']]); c.fillRect(0, 0, W, H);
  const sx = 285, sy = 560;
  glow(c, sx, sy, 460, 'rgba(255,210,120,A)', .6); glow(c, sx, sy, 110, 'rgba(255,245,210,A)', .8);
  c.fillStyle = '#fff4d0'; c.beginPath(); c.arc(sx, sy, 30, 0, 6.3); c.fill();
  wash(c, 'M380 700L440 664L500 700V730H380Z', '#5a3418', { alpha: .8, blur: 1.5 }); ink(c, 'M376 702L440 660L504 702', { w: 1.2, col: '#ffd890', alpha: .6 });
  wash(c, 'M-10 720C120 704 300 712 560 722V980H-10Z', lin(c, 0, 710, 0, 960, [[0, '#9a6230'], [1, '#2a1808']]));
  const rl = rng(31);
  for (let i = 0; i < 420; i++) { const x = rl() * 600 - 30, y = Math.pow(rl(), 1.6) * 300 - 20, r = 7 + rl() * 16, lit = rl() < .3 && y > 120;
    c.fillStyle = lit ? 'rgba(240,180,80,.55)' : (rl() < .5 ? '#1a220c' : '#2c3410'); c.beginPath(); c.ellipse(x, y, r, r * .55, rl() * 3, 0, 6.3); c.fill();
    if (lit || rl() < .12) { c.strokeStyle = 'rgba(255,220,140,.6)'; c.lineWidth = .8; c.beginPath(); c.ellipse(x, y, r, r * .55, rl() * 3, 3.4, 5.6); c.stroke(); } }
  for (let i = 0; i < 16; i++) { const x = 20 + i * 34 + rl() * 12, y0 = 230 + rl() * 40, y1 = 440 + rl() * 220; ink(c, `M${x} ${y0}C${x + 8} ${y0 + 60} ${x - 8} ${y1 - 60} ${x + Math.sin(i + t * .3) * 5} ${y1}`, { w: 1.2 + (i % 3) * .5, col: '#f3c37a', alpha: .7, seed: i, glow: 3 }); }
  const tr = 'M-20 190C30 230,60 360,40 500C24 620,50 700,60 760L-20 780Z';
  wash(c, tr, lin(c, -20, 0, 70, 0, [[0, '#1c1006'], [1, '#5a3818']])); for (let i = 0; i < 5; i++) ink(c, `M${-10 + i * 12} 210C${20 + i * 8} 380 ${i * 14} 560 ${28 + i * 7} 760`, { w: 1.3, col: '#f0c080', alpha: .6, seed: i + 9 });
  [[1.35, 1.55], [1.75, 1.9], [2.2, 2.35]].forEach(([a, b]) => beam(c, sx, sy, a + 3.14, b + 3.14, 700, 'rgba(255,225,150,A)', .12, 'lighter', 7));
  // smoke from the sacred fire, rising through the light
  for (let i = 0; i < 3; i++) { let d = 'M' + (282 + i * 4) + ' 800'; for (let k = 1; k < 9; k++) d += `Q${282 + i * 4 + Math.sin(t * .8 + k + i) * 22} ${800 - k * 38 + 19} ${282 + i * 4 + Math.sin(t * .8 + k * 1.3 + i) * 28} ${800 - k * 38}`; ink(c, d, { w: 6 - i, col: '#b89a7a', alpha: .25, glow: 14, pass: 1 }); }
  // Uddalaka Aruni, seated, teaching
  fig(c, 150, 470, 1.3, 1, 0, (lw) => {
    const legs = 'M-96 326C-116 350,-112 404,-80 414L206 414C236 402,232 352,192 336C150 320,60 318,-60 322Z';
    wash(c, legs, lin(c, 0, 320, 0, 414, [[0, '#f4ead4'], [1, '#a88a60']])); ['M-60 360C0 350,80 352,150 372', 'M-40 392C20 384,100 386,170 400'].forEach((d, i) => ink(c, d, { w: lw * 1.2, col: '#7a5a34', glow: 0, alpha: .6, seed: i })); ink(c, legs, { w: lw * 1.6, col: '#ffe8b0', glow: 4 });
    const tor = 'M-36 92C-56 120,-66 200,-64 280C-62 310,-58 330,-56 340L96 340C96 300,92 250,84 200C76 150,62 118,44 104C30 96,14 92,0 92C-12 92,-24 92,-36 92Z';
    wash(c, tor, lin(c, -60, 0, 96, 0, [[0, SKIN.sage[0]], [.6, SKIN.sage[0]], [1, SKIN.sage[1]]]));
    wash(c, 'M-36 92C-20 130,10 200,40 340L-56 340C-60 250,-58 150,-36 92Z', '#efe4cc'); ink(c, 'M-36 92C-20 130,10 200,40 340', { w: lw * 1.4, col: '#a08860', glow: 0 });
    ink(c, 'M-6 96C20 170,52 250,82 330', { w: lw * 1.3, col: '#fff4dc', glow: 2 }); // sacred thread
    ink(c, 'M0 92C14 92,30 96,44 104C62 118,76 150,84 200', { w: lw * 2, col: '#ffe0a0', glow: 5 });
    limb(c, 'M8 125Q20 200 30 252Q66 236 92 186', 26, SKIN.sage[1], lw, '#2a140c'); ink(c, 'M30 252Q66 236 92 186', { w: lw * 2, col: '#ffe0a0', glow: 4 });
    handS(c, 92, 186, -1.25, 1.6, SKIN.sage);
  });
  profile(c, 150, 470, 1.3, { skin: SKIN.sage, hair: 'jata', hairCol: '#eae4d8', beard: true, eyes: 'open', mouth: 'open', rim: '#ffe0a0', brow: 'M18 -15Q28 -20 37 -12' });
  // Shvetaketu, listening
  fig(c, 405, 575, 1.0, -1, 0, (lw) => {
    const legs = 'M-70 232C-86 250,-84 290,-60 298L150 298C172 290,170 252,140 238C100 228,30 228,-70 232Z';
    wash(c, legs, lin(c, 0, 230, 0, 298, [[0, '#e8902c'], [1, '#8a4414']])); ink(c, legs, { w: lw * 1.6, col: '#ffd890', glow: 4 });
    const tor = 'M-30 88C-46 110,-52 170,-50 240L74 240C74 200,70 160,62 130C54 108,40 94,22 90C10 88,-10 86,-30 88Z';
    wash(c, tor, lin(c, -50, 0, 74, 0, [[0, SKIN.boy[0]], [.6, SKIN.boy[0]], [1, SKIN.boy[1]]]));
    wash(c, 'M-30 88C-10 120,20 170,40 240L-50 240C-52 170,-46 110,-30 88Z', '#e8902c'); ink(c, 'M-30 88C-10 120,20 170,40 240', { w: lw * 1.4, col: '#8a4414', glow: 0 });
    ink(c, 'M22 90C40 94,54 108,62 130C70 160,74 200,74 240', { w: lw * 2, col: '#ffe0a0', glow: 5 });
    limb(c, 'M6 115Q12 170 16 204Q40 216 66 222', 22, SKIN.boy[1], lw, '#2a140c'); handS(c, 64, 222, .05, 1.4, SKIN.boy);
  });
  profile(c, 405, 575, 1.0, { dir: -1, skin: SKIN.boy, nose: .6, hair: 'knot', eyes: 'open', mouth: 'closed', rim: '#ffe0a0' });
  // the fire between them
  wash(c, 'M228 876L336 876L328 846L236 846Z', '#4a2a14'); ink(c, 'M228 876L336 876L328 846L236 846Z', { w: 1.3, col: '#e8b060' });
  flame(c, 282, 842, 1.6, t, { a: .9, r: 130 }); flame(c, 262, 846, .9, t + 1, { a: .3 }); flame(c, 304, 846, .8, t + 2, { a: .3 });
  motes(c, t, { n: 160, seed: 8, size: 1, alpha: .9, col: '#fff0c0', vy: -5, vx: 4 });
  cap(c, 'a tradition’s teaching · Chandogya Upanishad 6.8.1', 270, 40, { size: 17, a: .95 });
  cap(c, '“...he is gone to his own (self): svapiti”', 270, 64, { size: 17, a: .95, col: '#ffe9b8' });
};
