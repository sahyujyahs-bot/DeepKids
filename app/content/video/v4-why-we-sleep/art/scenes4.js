// The lab (4): a wide shot of the shaker that keeps flies awake, then her close-up.
function flyTube(c, x, y, len, r, t, sh, who) { // a glass tube with a cotton plug and food, a fly inside
  c.save(); c.translate(x, y);
  wash(c, `M0 ${-r}H${len}V${r}H0Z`, lin(c, 0, -r, 0, r, [[0, 'rgba(200,240,255,.35)'], [.5, 'rgba(120,180,220,.1)'], [1, 'rgba(200,240,255,.3)']]), { tex: false });
  wash(c, `M${len - 22} ${-r + 1}H${len}V${r - 1}H${len - 22}Z`, '#e8c860', { seed: 5 }); // food
  wash(c, `M-4 ${-r - 1}C-14 ${-r},-14 ${r},-4 ${r + 1}H10V${-r - 1}Z`, '#f4f0e6', { seed: 6 }); // cotton plug
  ink(c, `M0 ${-r}H${len}M0 ${r}H${len}`, { col: '#d8f4ff', w: 1.2, glow: 3 }); ink(c, `M4 ${-r + 2}H${len - 4}`, { col: '#fff', w: .6, alpha: .7 });
  const fx = len * (.35 + (who || 0) * .07) + Math.sin(t * 9 + x) * sh * 6, fy = r * .5 + Math.cos(t * 11 + y) * sh * 2;
  c.fillStyle = '#5a3a1a'; c.beginPath(); c.ellipse(fx, fy, 8, 4, 0, 0, 6.3); c.fill(); c.fillStyle = '#c82a1a'; c.beginPath(); c.arc(fx + 8, fy - 1, 2.8, 0, 6.3); c.fill();
  c.restore();
}
SCENES.lab = (c, t, o = {}) => {
  const sh = o.shake == null ? 1 : o.shake, j = Math.sin(t * 31) * 2.2 * sh, j2 = Math.cos(t * 27) * 1.4 * sh;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#0c1c30'], [.55, '#14304a'], [1, '#0a1420']]); c.fillRect(0, 0, W, H);
  // cold LED panel light from above
  wash(c, 'M60 40H480V70H60Z', '#eef8ff', { tex: false }); glow(c, 270, 60, 420, 'rgba(190,230,255,A)', .55); beam(c, 270, 60, 1.2, 1.94, 900, 'rgba(200,235,255,A)', .2, 'lighter', 10);
  // shelf of glassware, out of focus
  c.save(); c.filter = 'blur(4px)'; for (let i = 0; i < 6; i++) { const x = 40 + i * 90; wash(c, `M${x} 330C${x - 26} 330,${x - 30} 400,${x - 34} 420H${x + 34}C${x + 30} 400,${x + 26} 330,${x} 330Z`, 'rgba(150,210,240,.25)', { tex: false }); wash(c, `M${x - 8} 290H${x + 8}V332H${x - 8}Z`, 'rgba(150,210,240,.25)', { tex: false }); } c.restore();
  wash(c, 'M-20 430H560V446H-20Z', '#2a4a66', { seed: 3 });
  // bench
  wash(c, 'M-20 760H560V980H-20Z', lin(c, 0, 760, 0, 980, [[0, '#3a5670'], [1, '#101a26']]), { seed: 4 }); ink(c, 'M-20 760H560', { col: '#cfe8ff', w: 1.5, glow: 4 });
  // the shaker: a grey box with a dial and a green light, a tray of tubes on top that jolts
  wash(c, 'M90 640H450V770H90Z', lin(c, 0, 640, 0, 770, [[0, '#8aa0b4'], [1, '#3a4a5a']]), { seed: 7 }); ink(c, 'M90 640H450V770H90Z', { col: '#e0f0ff', w: 1.4 });
  c.fillStyle = '#20303c'; c.beginPath(); c.arc(150, 705, 22, 0, 6.3); c.fill(); ink(c, 'M150 705L' + (150 + Math.cos(-.6) * 18) + ' ' + (705 + Math.sin(-.6) * 18), { col: '#fff', w: 2 });
  glow(c, 400, 700, 20, 'rgba(90,255,140,A)', .9 * (Math.sin(t * 8) > -.3 ? 1 : .3)); c.fillStyle = '#6aff9a'; c.beginPath(); c.arc(400, 700, 4, 0, 6.3); c.fill();
  c.save(); c.translate(j, j2);
  wash(c, 'M70 470H470V640H70Z', lin(c, 0, 470, 0, 640, [[0, '#5a7088'], [1, '#2c3c4c']]), { seed: 8 }); ink(c, 'M70 470H470V640H70Z', { col: '#e0f0ff', w: 1.2 });
  for (let i = 0; i < 6; i++) flyTube(c, 100, 490 + i * 25, 340, 8, t, sh, i % 3);
  c.restore();
  if (sh > .2) { c.save(); c.globalAlpha = .5 * sh; ink(c, 'M40 520H62M36 560H60M40 600H62M478 520H500M480 560H504M478 600H500', { col: '#9fe3f2', w: 1.6, glow: 3 }); c.restore(); }
  cap(c, 'a shaker keeps the flies awake, for a sleep experiment', 270, 830, { size: 19, font: 'Mukta', col: '#e6f4ff', a: o.capA == null ? 1 : o.capA });
  motes(c, t, { n: 60, seed: 4, size: 1, alpha: .4, col: '#cfeaff', vy: -3 });
};
// her close-up: a female fruit fly, face to us, in the glass. Red compound eyes with the dark pseudopupil that seems to look back at you.
SCENES.fly = (c, t, o = {}) => {
  const sh = o.shake == null ? 0 : o.shake, jx = Math.sin(t * 29) * 7 * sh, jy = Math.cos(t * 23) * 4 * sh, tr = Math.sin(t * 13) * .8; // a small tremble always
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#08182a'], [.5, '#10304a'], [1, '#06101c']]); c.fillRect(0, 0, W, H);
  const rb = rng(21); c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(6px)';
  for (let i = 0; i < 30; i++) { const x = rb() * W, y = rb() * H, r = 14 + rb() * 40; c.globalAlpha = .06 + rb() * .12; c.fillStyle = rb() < .7 ? '#7fd8ff' : '#e8fbff'; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); } c.restore();
  glow(c, 270, 120, 520, 'rgba(170,225,255,A)', .45);
  c.save(); c.translate(270 + jx, 470 + jy);
  // the glass wall around her, very close
  wash(c, 'M-330 -300H330V300H-330Z', 'rgba(140,200,240,.06)', { tex: false }); ink(c, 'M-330 -250Q0 -290 330 -250M-330 260Q0 300 330 260', { col: '#cff2ff', w: 3, glow: 10, alpha: .8 });
  // wings behind, folded over her back, glassy with veins
  [-1, 1].forEach((sd) => { const wd = `M${sd * 40} -20C${sd * 140} -120,${sd * 260} -90,${sd * 290} 40C${sd * 250} 90,${sd * 140} 60,${sd * 40} 20Z`; wash(c, wd, 'rgba(210,235,245,.22)', { tex: false }); ink(c, wd, { col: '#e6f6ff', w: 1.2, alpha: .7 }); ink(c, `M${sd * 50} 0C${sd * 140} -40,${sd * 210} -30,${sd * 280} 30M${sd * 60} 10C${sd * 150} 10,${sd * 220} 30,${sd * 260} 60`, { col: '#c8dce8', w: .8, alpha: .6 }); });
  // thorax and a glimpse of her striped abdomen
  const th = 'M-110 60C-120 -10,-60 -60,0 -62C60 -60,120 -10,110 60C100 130,-100 130,-110 60Z';
  wash(c, th, lin(c, 0, -60, 0, 130, [[0, '#c89a5c'], [1, '#6a4420']]), { seed: 2 }); ink(c, th, { col: '#ffe8c0', w: 1.4, glow: 3 });
  for (let i = 0; i < 14; i++) { const a = -2.6 + i * .17, rr = 70 + (i % 3) * 14; ink(c, `M${Math.cos(a) * rr} ${10 + Math.sin(a) * rr * .8}l${Math.cos(a - .6) * 16} ${Math.sin(a - .6) * 16}`, { col: '#1a0e06', w: 1.6, glow: 0, pass: 1 }); }
  const ab = 'M-90 110C-100 200,-40 260,0 262C40 260,100 200,90 110Z'; wash(c, ab, '#a8783c', { seed: 9 }); for (let i = 0; i < 4; i++) ink(c, `M${-86 + i * 6} ${140 + i * 30}Q0 ${150 + i * 30} ${86 - i * 6} ${140 + i * 30}`, { col: '#2a1608', w: 7 - i, glow: 0, pass: 1, alpha: .85 }); ink(c, ab, { col: '#ffe0b0', w: 1.2 });
  // legs gripping the glass
  ['M-80 90C-140 140,-170 210,-200 280', 'M80 90C140 140,170 210,200 280', 'M-60 110C-80 180,-90 240,-110 300', 'M60 110C80 180,90 240,110 300'].forEach((d, i) => ink(c, d, { col: '#b88a50', w: 4, glow: 2, seed: i }));
  // head, tipped a little to one side
  c.save(); c.translate(0, -70); c.rotate(-.1 + tr * .01);
  const hd = 'M-150 -20C-150 -120,150 -120,150 -20C150 60,90 110,0 112C-90 110,-150 60,-150 -20Z'; wash(c, hd, lin(c, 0, -110, 0, 110, [[0, '#b88a54'], [1, '#e8c088']]), { seed: 1 }); ink(c, hd, { col: '#ffe8c0', w: 1.4, glow: 3 });
  // ocelli on top, antennae with feathery aristae
  [[-8, -96], [8, -96], [0, -108]].forEach(([x, y]) => { c.fillStyle = '#ffd0a0'; c.beginPath(); c.arc(x, y, 3, 0, 6.3); c.fill(); });
  [-1, 1].forEach((sd) => { ink(c, `M${sd * 14} -30L${sd * 22} 10`, { col: '#8a5a2a', w: 7, glow: 0, pass: 1 }); ink(c, `M${sd * 22} 6C${sd * 50} -10,${sd * 60} -40,${sd * 56} -70`, { col: '#2a1608', w: 1.4, glow: 0 }); for (let i = 0; i < 6; i++) ink(c, `M${sd * (52 - i)} ${-14 - i * 9}l${sd * 10} -6`, { col: '#2a1608', w: .9, glow: 0, pass: 1 }); });
  // compound eyes: deep red facets, a wet shine on the lower rim, the dark pseudopupil turned to us
  [-1, 1].forEach((sd) => { c.save(); c.translate(sd * 92, -10); c.rotate(sd * .18);
    const ey = 'M-62 0C-62 -70,62 -70,62 0C62 70,-62 70,-62 0Z';
    wash(c, ey, rad(c, -sd * 10, -20, 6, 80, [[0, '#ff5a3a'], [.55, '#b81a14'], [1, '#3a0408']]), { tex: false });
    c.save(); c.clip(P(ey).p); c.strokeStyle = 'rgba(255,190,160,.22)'; c.lineWidth = .7;
    for (let yy = -66; yy < 70; yy += 7) for (let xx = -66 + ((yy / 7) % 2) * 4; xx < 66; xx += 8) { c.beginPath(); for (let k = 0; k < 6; k++) { const a = k * 1.047; c.lineTo(xx + Math.cos(a) * 4, yy + Math.sin(a) * 4); } c.closePath(); c.stroke(); }
    c.fillStyle = 'rgba(20,0,4,.85)'; c.beginPath(); c.ellipse(-sd * 8, 6, 15, 17, 0, 0, 6.3); c.fill(); // pseudopupil looking at us
    c.restore();
    glow(c, -sd * 18, -28, 22, 'rgba(255,255,255,A)', .9); ink(c, 'M-50 30Q0 66 50 30', { col: '#dff6ff', w: 2.4, glow: 8, alpha: .9 }); // the welling tear-line
    ink(c, ey, { col: '#ffd8c8', w: 1.6, glow: 4 });
    // sad slant of the bristles above each eye
    for (let i = 0; i < 4; i++) ink(c, `M${-34 + i * 20} ${-60 + i * sd * 3 - (sd > 0 ? 0 : 9)}l${-6} ${-16 + i * 2}`, { col: '#1a0e06', w: 1.8, glow: 0, pass: 1 });
    c.restore(); });
  // tears running down
  [[-60, 46], [70, 50]].forEach(([x, y], i) => { const k = ((t * .45 + i * .5) % 1), yy = y + k * 70; wash(c, `M${x} ${yy - 12}C${x - 9} ${yy + 2} ${x - 8} ${yy + 14} ${x} ${yy + 16}C${x + 8} ${yy + 14} ${x + 9} ${yy + 2} ${x} ${yy - 12}Z`, rad(c, x - 2, yy, 0, 14, [[0, 'rgba(255,255,255,.95)'], [1, 'rgba(170,225,255,.55)']]), { tex: false }); ink(c, `M${x} ${y}V${yy - 12}`, { col: '#cfeeff', w: 1.4, alpha: .6 }); glow(c, x, yy, 26, 'rgba(180,235,255,A)', .5); });
  // her mouthparts, trembling as she speaks
  const op = E.spk === 'fly' ? E.amp : 0; ink(c, `M-16 102C-12 ${90 - op * 6},12 ${90 - op * 6},16 102`, { col: '#7a4a24', w: 5, glow: 0, pass: 1 }); ink(c, 'M-8 110L0 ' + (124 + op * 6) + 'L8 110', { col: '#5a3418', w: 3, glow: 0, pass: 1 });
  c.restore(); c.restore();
  if (sh > .2) { c.save(); c.globalAlpha = .45 * sh; ink(c, 'M20 430H70M10 470H60M20 510H64M520 430H470M530 470H480', { col: '#9fe3f2', w: 1.6, glow: 3 }); c.restore(); }
  motes(c, t, { n: 40, seed: 4, size: 1, alpha: .35, col: '#cfeaff', vy: -3 });
};
