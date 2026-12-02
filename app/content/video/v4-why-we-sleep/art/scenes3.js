// v4 scenes: the rich ocean (2), Maiken Nedergaard's seminar (3). Overrides earlier versions.
SKIN.maiken = ['#c4927a', '#f6d8c2'];
function bottlenose(c, x, y, s, rot, t, o = {}) {
  c.save(); c.translate(x, y); c.rotate(rot + Math.sin(t * 1.3 + (o.ph || 0)) * .025); c.scale(s, s);
  const kick = Math.sin(t * 2.6 + (o.ph || 0)) * 10;
  const body = `M250 2C238 -4,222 -6,206 -9C196 -22,182 -36,160 -46C120 -60,60 -64,10 -62C-60 -58,-130 -44,-190 -24C-215 -16,-232 -12,-246 ${-10 + kick * .3}L-300 ${-40 + kick}C-296 ${-26 + kick},-280 ${-12 + kick * .6},-262 ${-2 + kick * .5}C-280 ${8 + kick * .6},-296 ${22 + kick},-302 ${34 + kick}L-244 ${6 + kick * .3}C-200 22,-120 42,-40 54C40 62,120 54,170 34C196 22,212 12,226 8C234 6,244 5,250 2Z`;
  wash(c, body, lin(c, 0, -64, 0, 60, [[0, o.dark || '#2a4a78'], [.45, o.mid || '#5f86b0'], [.62, '#b8cfe0'], [1, '#eef0ea']]), { seed: 2 });
  // caustic light dancing on her back
  c.save(); c.clip(P(body).p); c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(170,250,255,.16)'; c.lineWidth = 1.4; c.filter = 'blur(1.5px)';
  const r = rng(77); for (let k = 0; k < 14; k++) { const cx = -240 + r() * 480, cy = -60 + r() * 30, rr = 8 + r() * 12; c.beginPath(); c.ellipse(cx + Math.sin(t * 1.1 + k) * 10, cy + Math.cos(t * .9 + k) * 4, rr, rr * .45, r() * 3, 0, 6.3); c.stroke(); } c.restore();
  hatch(c, body, { ang: -.15, gap: 3.5, alpha: .25, col: '#0a1840', fade: [0, 40, 0, -20] });
  ink(c, body, { w: 1.6 / s * .8, col: '#e8fbff', glow: 4 });
  const fin = 'M40 -58C30 -86,6 -116,-26 -128C-20 -108,-22 -84,-46 -58Z';
  wash(c, fin, lin(c, 0, -128, 0, -58, [[0, '#1c3460'], [1, o.dark || '#2a4a78']]), { seed: 3 }); ink(c, fin, { w: 1.4 / s * .8, col: '#e8fbff', glow: 3 });
  const pec = 'M120 40C108 62,84 86,52 100C66 78,74 60,78 46Z';
  wash(c, pec, '#3e6290', { seed: 4 }); ink(c, pec, { w: 1.3 / s * .8, col: '#e8fbff' });
  ink(c, 'M250 3C236 9,220 12,206 8', { w: 1.3 / s * .8, col: '#0c1a34', glow: 0, pass: 1 });
  ink(c, 'M206 -9C196 -4,192 2,194 8', { w: 1 / s * .8, col: '#0c1a34', glow: 0, pass: 1, alpha: .6 });
  if (o.eye !== false) { c.fillStyle = '#06101e'; c.beginPath(); c.ellipse(178, -10, 6, 5, 0, 0, 6.3); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(180, -12, 1.6, 0, 6.3); c.fill(); ink(c, 'M170 -15Q178 -20 187 -14', { w: 1 / s, col: '#e8fbff', glow: 2 }); }
  if (o.brain) { // one half awake (gold), one half resting (deep blue)
    const k = o.brain; c.save(); c.translate(110, -30); c.globalAlpha = k;
    glow(c, 0, 0, 70, 'rgba(255,200,110,A)', .7 * k);
    wash(c, 'M0 -26C-30 -26,-44 -6,-40 10C-36 24,-16 28,0 24Z', 'rgba(255,196,96,.95)', { tex: false }); wash(c, 'M0 -26C30 -26,44 -6,40 10C36 24,16 28,0 24Z', 'rgba(40,70,150,.95)', { tex: false });
    ink(c, 'M0 -26C-30 -26,-44 -6,-40 10C-36 24,-16 28,0 24C16 28,36 24,40 10C44 -6,30 -26,0 -26M0 -26V24', { w: 1.8, col: '#fff6e0', glow: 6 });
    ink(c, 'M-30 -8C-22 -14,-14 -4,-8 -12M-30 8C-20 2,-12 14,-6 6M10 -12C18 -4,24 -14,32 -6M10 8C18 14,26 4,32 10', { w: 1.2, col: '#fff6e0', glow: 2, alpha: .8 });
    c.restore(); }
  c.restore();
}
SCENES.sea = (c, t, o = {}) => {
  const up = o.up || 0, px = o.px || 0; // up: 0..1 the pair rises toward the surface; px: camera drift for parallax
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#7fe6e0'], [.12, '#2bb3c4'], [.35, '#127a9c'], [.62, '#163e7e'], [.85, '#1c1d5a'], [1, '#120c30']]); c.fillRect(0, 0, W, H);
  // Snell's window: the sun seen through the moving surface
  const sx = 330 - px * .2; glow(c, sx, 20, 260, 'rgba(255,250,220,A)', .7); glow(c, sx, 20, 80, 'rgba(255,255,240,A)', .9);
  for (let i = 0; i < 10; i++) { const a = 1.57 + (i - 4.5) * .085 + Math.sin(t * .3 + i * 1.7) * .03; beam(c, sx + (i - 4.5) * 6, 0, a - .025, a + .025 + (i % 3) * .01, 1000, 'rgba(200,255,250,A)', .18 - (i % 3) * .04, 'lighter', 6); }
  // surface, seen from below: bright wavy sheet with caustic net
  const sf = `M-20 0H560V${70 + Math.sin(t) * 3}C470 ${84 + Math.sin(t * 1.2) * 5},400 ${62 + Math.sin(t * .8) * 4},300 ${76 + Math.sin(t * 1.4) * 5}C200 ${90 + Math.sin(t) * 4},100 ${64 + Math.sin(t * .9) * 5},-20 ${78}Z`;
  wash(c, sf, lin(c, 0, 0, 0, 90, [[0, '#e8fff8'], [1, 'rgba(150,240,240,.3)']]), { tex: false });
  c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(220,255,250,.4)'; c.lineWidth = 1; c.filter = 'blur(.8px)'; const rg = rng(4);
  for (let k = 0; k < 70; k++) { const x0 = rg() * W, y0 = 70 + Math.pow(rg(), 1.5) * 300, rx = 6 + rg() * 16 * (1 - y0 / 420); c.globalAlpha = .55 * (1 - (y0 - 70) / 330); c.beginPath(); c.ellipse(x0 + Math.sin(t * .7 + k) * 9, y0 + Math.cos(t * .6 + k) * 4, rx, rx * .4, Math.sin(k) * .4, 0, 6.3); c.stroke(); } c.restore();
  ink(c, sf.split('V')[1].replace(/^[^C]*/, `M560 ${70 + Math.sin(t) * 3}`).replace('Z', ''), { col: '#ffffff', w: 2, glow: 10 });
  // far school of fish, drifting
  c.save(); c.fillStyle = 'rgba(20,50,110,.55)'; const rf = rng(9); for (let i = 0; i < 46; i++) { const fx = ((rf() * 700 + t * 18 - px * .3) % 700) - 80, fy = 300 + rf() * 90 + Math.sin(t + i) * 6; c.save(); c.translate(fx, fy); c.beginPath(); c.ellipse(0, 0, 6, 2.2, 0, 0, 6.3); c.moveTo(-5, 0); c.lineTo(-10, -3); c.lineTo(-10, 3); c.fill(); c.restore(); } c.restore();
  // coral reef far below, peach and rose against the deep blue
  const reef = (y, col, a, k, sh) => { let d = `M-20 ${y}`; const rr = rng(k); for (let x = -20; x <= 580; x += 30) d += `Q${x + 15 - sh} ${y - 30 - rr() * 70} ${x + 30 - sh} ${y - rr() * 20}`; d += 'V980H-20Z'; wash(c, d, col, { alpha: a, seed: k }); ink(c, d.replace('V980H-20Z', ''), { w: 1, col: '#ffd8c8', alpha: a * .5, glow: 2 }); };
  reef(860, '#3a2a6a', .8, 11, px * .3); reef(910, '#8a4a6a', .85, 12, px * .5);
  for (let i = 0; i < 7; i++) { const bx = 40 + i * 80 - px * .5, by = 900; ink(c, `M${bx} ${by}C${bx - 10} ${by - 40},${bx + 14} ${by - 60},${bx + 4} ${by - 90}M${bx + 2} ${by - 50}C${bx + 20} ${by - 60},${bx + 26} ${by - 70},${bx + 30} ${by - 84}`, { w: 2.4, col: i % 2 ? '#f6a888' : '#f08aa0', glow: 4, alpha: .85, seed: i }); }
  bottlenose(c, 470 - px * .6, 640, .28, -.05, t + 2, { eye: false, dark: '#24406e', mid: '#4a6e9a', ph: 2 }); // a far pod member
  const my = 520 - up * 330, cy = 690 - up * 360;
  bottlenose(c, 260 - px, my, .82, -.16 - up * .35, t, { brain: o.brain || 0 }); // the mother
  bottlenose(c, 230 - px * 1.1, cy, .42, -.12 - up * .38, t + .7, { dark: '#3a5a8a', mid: '#7a9cc4', ph: 1 }); // her calf, close under her
  if (up > .6) { const k = (up - .6) / .4; for (let i = 0; i < 14; i++) { const bx = 300 + Math.sin(i * 3) * 30, by = 200 - k * 160 - i * 9 - (t * 60 % 40); c.strokeStyle = 'rgba(230,255,255,.8)'; c.lineWidth = 1; c.beginPath(); c.arc(bx, by, 2 + (i % 3), 0, 6.3); c.stroke(); } }
  motes(c, t, { n: 170, seed: 6, speed: 4, size: 1, alpha: .55, col: '#e6fbff', vy: -6, vx: -px * .05 });
};
SCENES.seaEye = (c, t) => {
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#4fc8d4'], [.4, '#137096'], [1, '#141a50']]); c.fillRect(0, 0, W, H);
  glow(c, 360, 0, 520, 'rgba(230,255,250,A)', .55);
  for (let i = 0; i < 6; i++) beam(c, 300 + i * 30, -40, 1.75 + i * .05, 1.78 + i * .05, 1000, 'rgba(210,255,250,A)', .14, 'lighter', 6);
  c.save(); c.translate(270, 470); c.rotate(-.08);
  const skin = 'M-700 -700H700V700H-700Z';
  wash(c, skin, lin(c, 0, -520, 0, 560, [[0, '#1c3466'], [.45, '#4a74a8'], [.72, '#a8c4dc'], [1, '#e8eee8']]), { seed: 5 });
  c.save(); c.clip(P(skin).p); c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(170,250,255,.14)'; c.lineWidth = 2; c.filter = 'blur(3px)'; const r = rng(31);
  for (let k = 0; k < 18; k++) { const cx = -400 + r() * 800, cy = -300 + r() * 600; c.beginPath(); c.ellipse(cx + Math.sin(t + k) * 14, cy + Math.cos(t * .8 + k) * 8, 30 + r() * 40, 12 + r() * 14, r() * 3, 0, 6.3); c.stroke(); } c.restore();
  const R = 130, lid = `M${-R} 0C${-R * .5} ${-R * .9},${R * .5} ${-R * .9},${R} 0C${R * .5} ${R * .7},${-R * .5} ${R * .7},${-R} 0Z`;
  wash(c, `M${-R - 30} 0C${-R * .5} ${-R * 1.2},${R * .6} ${-R * 1.2},${R + 34} 0C${R * .6} ${R},${-R * .5} ${R},${-R - 30} 0Z`, '#1e3462', { seed: 6 });
  wash(c, lid, '#0a0e1a', { tex: false });
  c.save(); c.clip(P(lid).p);
  c.fillStyle = rad(c, 0, 0, 0, 84, [[0, '#050505'], [.4, '#1a1008'], [.55, '#7a4a18'], [.82, '#c8903a'], [1, '#3a2408']]); c.beginPath(); c.arc(Math.sin(t * .4) * 6, 0, 84, 0, 6.3); c.fill();
  for (let i = 0; i < 80; i++) { const a = i / 80 * 6.283; c.strokeStyle = 'rgba(255,220,150,.25)'; c.lineWidth = .9; c.beginPath(); c.moveTo(Math.cos(a) * 36, Math.sin(a) * 36); c.lineTo(Math.cos(a) * 80, Math.sin(a) * 80); c.stroke(); }
  c.fillStyle = '#020202'; c.beginPath(); c.ellipse(Math.sin(t * .4) * 6, 0, 30, 40, 0, 0, 6.3); c.fill();
  c.globalCompositeOperation = 'lighter'; glow(c, -40, -50, 46, 'rgba(255,255,255,A)', .95); glow(c, 46, 34, 20, 'rgba(180,240,255,A)', .7);
  c.strokeStyle = 'rgba(200,250,255,.5)'; c.lineWidth = 1.2; for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(-30, -40, 26 + i * 9, 7 + i * 2, .3 + Math.sin(t + i) * .06, 0, 6.3); c.stroke(); }
  // in the eye's reflection: her calf, swimming close
  c.save(); c.translate(30, -10); c.scale(-.11, .11); c.globalAlpha = .7; bottlenose(c, 0, 0, 1, 0, t, { eye: false, dark: '#9ad8f0', mid: '#c8f0ff' }); c.restore();
  c.restore();
  ink(c, lid, { w: 2.4, col: '#e8fbff', glow: 8 });
  ink(c, `M${-R - 30} 0C${-R * .5} ${-R * 1.2},${R * .6} ${-R * 1.2},${R + 34} 0`, { w: 1.4, col: '#e8fbff', alpha: .7 });
  c.restore();
  motes(c, t, { n: 90, seed: 9, size: 1.3, col: '#e6fbff', vy: -9 });
};

// ---------- 3: the seminar (Maiken Nedergaard) ----------
SCENES.seminar = (c, t, o = {}) => {
  const k = o.split || 0; // 0: the washed brain; 1: awake vs asleep
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#0c1030'], [1, '#05061a']]); c.fillRect(0, 0, W, H);
  // the hall: wooden panels catching a little warm light
  for (let i = 0; i < 9; i++) wash(c, `M${i * 64 - 10} 60H${i * 64 + 50}V520H${i * 64 - 10}Z`, i % 2 ? '#1a1430' : '#201838', { seed: i, texA: .35 });
  beam(c, 250, 990, -1.93, -1.40, 760, 'rgba(255,240,214,A)', .42, 'lighter', 8); beam(c, 250, 990, -1.75, -1.55, 760, 'rgba(255,255,255,A)', .18, 'lighter', 4);
  const sc = 'M26 104H334V368H26Z';
  wash(c, sc, lin(c, 26, 104, 334, 368, [[0, '#123a64'], [1, '#081a3a']]), { tex: false }); glow(c, 180, 236, 300, 'rgba(120,200,255,A)', .45); ink(c, sc, { w: 2, col: '#d8ecff' });
  if (k < 1) { c.save(); c.globalAlpha = 1 - k; brain(c, 180, 240, .8, t, 1); c.restore(); }
  if (k > 0) { c.save(); c.globalAlpha = k;
    // awake: cells packed tight, sun; asleep: cells apart, blue fluid rinsing between them, moon
    const cells = (cx, gap, flow) => { const r = rng(5); for (let i = 0; i < 26; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * 52; const x = cx + Math.cos(a) * d * (1 + gap), y = 250 + Math.sin(a) * d * (1 + gap); c.fillStyle = '#f2b48a'; c.beginPath(); c.arc(x, y, 9, 0, 6.3); c.fill(); c.strokeStyle = '#fff1dc'; c.lineWidth = 1; c.stroke(); }
      if (flow) { c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(110,230,255,.9)'; c.lineWidth = 2.4; c.shadowColor = '#8ff'; c.shadowBlur = 8; c.setLineDash([12, 10]); c.lineDashOffset = -t * 50; for (let j = 0; j < 4; j++) { c.beginPath(); c.moveTo(cx - 80, 205 + j * 28); c.bezierCurveTo(cx - 30, 190 + j * 30, cx + 30, 230 + j * 26, cx + 80, 210 + j * 28); c.stroke(); } c.restore(); } };
    cells(100, 0, false); cells(262, .45, true);
    ink(c, 'M180 120V350', { w: 1, col: '#d8ecff', alpha: .5 });
    c.fillStyle = '#ffd86a'; c.beginPath(); c.arc(100, 140, 10, 0, 6.3); c.fill(); for (let i = 0; i < 8; i++) { const a = i * .785; ink(c, `M${100 + Math.cos(a) * 14} ${140 + Math.sin(a) * 14}L${100 + Math.cos(a) * 20} ${140 + Math.sin(a) * 20}`, { w: 1.6, col: '#ffd86a', glow: 3 }); }
    c.fillStyle = '#eee6c8'; c.beginPath(); c.arc(262, 140, 11, 0, 6.3); c.fill(); c.fillStyle = '#0d2a50'; c.beginPath(); c.arc(268, 136, 10, 0, 6.3); c.fill();
    cap(c, 'awake', 100, 352, { size: 18, col: '#ffe6a8' }); cap(c, 'asleep', 262, 352, { size: 18, col: '#bfeeff' });
    c.restore(); }
  // Maiken Nedergaard, at the lectern, lit by her own slide
  fig(c, 420, 330, 1.4, -1, 0, (lw) => {
    const body = 'M-40 92C-62 120,-74 220,-78 330C-80 420,-80 470,-80 560L120 560C116 440,108 360,100 290C92 220,82 160,60 124C46 104,26 94,6 92C-10 90,-26 90,-40 92Z';
    wash(c, body, lin(c, -80, 0, 120, 0, [[0, '#2a3a5c'], [.5, '#8aa0c0'], [1, '#e8eef6']]), { seed: 1 });
    wash(c, 'M6 92L40 190L60 124C46 104 26 94 6 92Z', '#6a2a4a', { seed: 2 });
    ink(c, 'M40 190L34 290M60 124L86 200', { w: lw * 1.3, col: '#4a5a7a', glow: 0 });
    ink(c, 'M6 92C26 94,46 104,60 124C82 160,92 220,100 290', { w: lw * 2, col: '#bfe4ff', glow: 6 });
    const reach = 1 - k * .35; limb(c, `M18 125Q70 190 100 ${178 + (1 - reach) * 40}Q135 ${160 + (1 - reach) * 50} 168 ${132 + (1 - reach) * 70}`, 30, '#e4eaf2', lw, '#203048');
    ink(c, `M100 ${178 + (1 - reach) * 40}Q135 ${160 + (1 - reach) * 50} 168 ${132 + (1 - reach) * 70}`, { w: lw * 2, col: '#bfe4ff', glow: 5 });
    handS(c, 168, 132 + (1 - reach) * 70, -.75 + (1 - reach) * .6, 1.7, SKIN.maiken);
  });
  profile(c, 420, 330, 1.4, { dir: -1, skin: SKIN.maiken, hair: 'bob', hairCol: '#e2c48a', browCol: '#a88a5a', eyes: 'open', talk: 'scientist', rim: '#bfe4ff', iris: '#3a5a7a' });
  ink(c, `M120 448L${176 - k * 20} ${280 - k * 30}`, { col: '#ff6a5a', w: 1.2, glow: 8, alpha: .9 * (1 - k * .6) }); glow(c, 176 - k * 20, 280 - k * 30, 14, 'rgba(255,90,80,A)', .9 * (1 - k * .6));
  // lectern
  wash(c, 'M300 640L470 640L452 980H318Z', lin(c, 300, 640, 470, 640, [[0, '#2a1a14'], [1, '#6a4028']]), { seed: 7 }); ink(c, 'M300 640L470 640', { w: 2, col: '#ffcf96', glow: 4 });
  const ra = rng(12);
  for (let i = 0; i < 6; i++) { const hx = i * 100 - 5 + ra() * 14, hy = 905 + ra() * 10;
    c.fillStyle = '#03040c'; c.beginPath(); c.ellipse(hx, hy, 36, 42, 0, 0, 6.3); c.fill(); c.beginPath(); c.moveTo(hx - 60, hy + 70); c.quadraticCurveTo(hx, hy - 30, hx + 60, hy + 70); c.fill();
    c.strokeStyle = 'rgba(255,230,190,.45)'; c.lineWidth = 1.3; c.beginPath(); c.arc(hx, hy, 36, -2.3, -.8); c.stroke(); }
  motes(c, t, { n: 140, seed: 2, box: [40, 160, 500, 960], size: 1, alpha: .6, vy: -3, vx: 2 });
  if (o.capA) cap(c, '', 22, 420, { size: 15, a: o.capA, align: 'left', lh: 18, lines: ['Maiken Nedergaard,', 'her words, 2013.', 'Studied in mice.', '', 'Other scientists think:', 'tidying memories,', 'saving energy.'] });
};
