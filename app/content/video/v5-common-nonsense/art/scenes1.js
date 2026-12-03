// Video 1 scenes. SC.name(c, t, o): o.k pop-up amount, o.say bubble, o.mk monkeys (0..1), o.tr truth flap (0..1)
function troop(c, t, k, poses, y = 892) { if (k <= 0) return; const big = window.BIG || 0, calm = window.CALM, tx = window.TARGET || 270, j = (ph, h) => calm ? 0 : -Math.abs(Math.sin(t * 7 + ph)) * h;
  c.save(); c.translate(270, y - 410 * big); c.scale(1 + .45 * big, 1 + .45 * big); c.translate(-270, -y);
  pop(c, y + 8, k, () => { paper(c, RR(40, y - 6, 460, 26, 6), '#b9773f', { e: 6, box: [40, y - 6, 500, y + 20] }); for (let i = 0; i < 9; i++) pen(c, `M${70 + i * 50} ${y - 4}v22`, 'rgba(70,30,10,.3)', 1.5);
    monkey(c, 110, y - 4 + j(0, 10), 1.25, { t, pose: calm ? 'sit' : 'clap', fur: '#9a8a78', dir: 1 }); // grandmother: slow mocking claps
    monkey(c, 215, y - 4 + j(1, 16), 1.35, { t: t + .3, pose: calm ? 'sit' : 'laugh', dir: 1 }); monkey(c, 262, y - 4 + j(2.2, 22), .7, { t: t + .5, pose: calm ? 'sit' : 'clap', fur: '#b8926a' }); // mother laughing, her baby clapping along
    monkey(c, 345, y - 4 + j(.6, 26), 1.1, { t: t + .6, pose: calm ? 'sit' : 'point', dir: tx > 345 ? 1 : -1, fur: '#b08a5e' }); // points at the human, jumping
    if (calm) monkey(c, 440, y - 4, 1.1, { t, pose: 'sit', dir: -1 });
    else { const ph = (t * .55) % 1, fall = ph > .55 ? (ph - .55) / .45 : 0; c.save(); c.translate(440 + Math.sin(t * 3) * 14, y - 40 + fall * fall * 60); c.rotate(t * 7); c.translate(-440, -(y - 40)); monkey(c, 440, y - 4, 1.1, { t: t + .9, pose: 'laugh', dir: -1 }); c.restore(); } }); // rolls about laughing and tumbles off the shelf
  if (big > .5 && !calm) { const g = window.GAG || 0;
    if (g % 3 === 0) for (let i = 0; i < 5; i++) { const ph = (t * .9 + i / 5) % 1, bx = 345 + (tx - 345) * ph, by = y - 70 + 300 * ph - Math.sin(ph * 3.14) * 150; c.save(); c.translate(bx, by); c.rotate(t * 9 + i); paper(c, 'M-14 0Q0 14 14 0Q0 6 -14 0Z', '#f6d24a', { e: 2 }); c.restore(); } // bananas thrown at the human
    if (g % 3 === 1) [110, 215, 345].forEach((mx, i) => { const up = Math.abs(Math.sin(t * 5 + i)) * 10; paper(c, RR(mx - 20, y - 150 - up, 40, 46, 5), '#fff6df', { e: 4 }); label0(c, mx, y - 116 - up, '0'); strip(c, `M${mx} ${y - 104 - up}V${y - 84}`, 4, '#8a5a34', { e: 1 }); }); // score cards: 0, 0, 0
    if (g % 3 === 2) { const sw = Math.sin(t * 3) * .8; c.save(); c.translate(270, y - 330); c.rotate(sw); strip(c, 'M0 0V150', 4, '#58a06a', { e: 2 }); c.translate(0, 150); c.rotate(3.14); monkey(c, 0, 0, .9, { t, pose: 'laugh', dir: 1 }); c.restore(); paper(c, RR(180, y - 190, 90, 44, 6), '#d7372b', { e: 5 }); label0(c, 225, y - 160, 'LOL', '#fff6df'); } } // one swings in upside down, with a LOL sign
  c.restore(); }
function label0(c, x, y, txt, col) { c.save(); c.font = '30px "Rozha One"'; c.fillStyle = col || '#d7372b'; c.textAlign = 'center'; c.fillText(txt, x, y); c.restore(); }
function ground(c, col, y = 610) { paper(c, `M14 ${y}Q150 ${y - 26} 290 ${y - 6}T526 ${y - 14}V940H14Z`, col, { e: 5, box: [0, y - 30, W, 940], g: .25 }); }
SC.cover = (c, t, o = {}) => { const s = o.slide == null ? 1 : o.slide; c.fillStyle = '#1a1230'; c.fillRect(0, 0, W, H);
  paper(c, RR(30, 60, 480, 840, 18), '#27306e', { e: 14, g: .3, box: [30, 60, 510, 900] }); paper(c, RR(30, 60, 46, 840, 12), '#1c2356', { e: 0, g: .2 }); pen(c, RR(96, 96, 384, 768, 12), '#f2c14e', 2.5, .9);
  for (let i = 0; i < 26; i++) { const r = rng(i + 2), x = 110 + r() * 350, y = 120 + r() * 700, q = 2 + r() * 3; pen(c, `M${x - q} ${y}h${2 * q}M${x} ${y - q}v${2 * q}`, '#f2c14e', 1.2, .5); }
  paper(c, EL(288, 300, 150), '#f6e7c4', { e: 8, box: [138, 150, 438, 450] });
  c.save(); c.textAlign = 'center'; c.fillStyle = '#1f2440'; c.font = '62px "Rozha One"'; c.fillText('Common', 288, 286); c.fillText('sense?', 288, 350); c.restore();
  if (s > 0) { const x = -330 + back(s) * 406; c.save(); c.translate(x, 0); c.rotate(-.05); paper(c, RR(40, 300, 330, 76, 6), '#d7372b', { e: 9, box: [40, 300, 370, 376] }); c.textAlign = 'center'; c.fillStyle = '#fff8e8'; c.font = '56px "Rozha One"'; c.fillText('nonsense', 205, 357); c.restore(); monkey(c, 440, 420, 1.5, { t, pose: s < 1 ? 'point' : 'laugh', dir: -1 }); }
  troop(c, t, o.mk || 0, ['clap', 'laugh', 'clap', 'laugh'], 800); };
SC.rain = (c, t, o = {}) => { const k = o.k == null ? 1 : o.k, tr = o.tr || 0;
  page(c, '#5d7fa6', '#7f9a6a'); cloud(c, 130, 130, 1.5, '#cfd6e2'); cloud(c, 390, 100, 1.9, '#b9c2d2'); cloud(c, 300, 190, 1.2, '#dfe4ec');
  pop(c, 600, seg(k, 0, .6), () => { house(c, 110, 600, 1.5, '#f4e3c0', '#c8553c'); house(c, 420, 596, 1.25, '#ecd0b4', '#3f7f86'); tree(c, 270, 600, 1.1, ['#3f8a5a', '#58a06a', '#2f6f4c']); });
  ground(c, '#86a878'); paper(c, 'M200 940C230 800 250 700 290 612H360C370 700 400 800 440 940Z', '#e8d8b0', { e: 2, g: .1 });
  pop(c, 660, seg(k, .2, .8), () => { bush(c, 80, 668, 110, ['#3f8a5a', '#e9853c', '#f6c453'], 1); bush(c, 476, 690, 120, ['#2f7f86', '#58a06a', '#f08aa0'], 2); });
  pop(c, 760, seg(k, .35, 1), () => { const g = doll(c, 205, 760, 1.5, { cloth: '#7a2c5a', sari: '#c8443a', hairStyle: 'bun', hair: '#8a8088', grey: true, bindi: true, dir: 1, armF: 1.9, armB: .3, mouth: 'o', brow: true, shame: o.sh });
    paper(c, `M${g.hF[0] - 6} ${g.hF[1] - 4}l12 0l-6 22Z`, '#e8b06a', { e: 2 }); paper(c, EL(g.hF[0], g.hF[1] - 10, 11), '#f8b8c8', { e: 2 });
    doll(c, 345, 770, 1.45, { kid: true, cloth: '#f2c14e', hairStyle: 'pig', dir: -1, armF: 2.3, armB: .4, mouth: tr > .5 ? 'smile' : 'o', skin: '#d49a6c' }); });
  const r = rng(5); for (let i = 0; i < 60; i++) { const x = 20 + r() * 500, sp = 260 + r() * 160, y = ((t * sp + r() * 900) % 900) + 40, z = .7 + r() * .9; pen(c, `M${x} ${y - 34 * z}V${y - 10 * z}`, 'rgba(235,246,255,.5)', 1.6 * z); paper(c, `M${x} ${y - 12 * z}q${7 * z} ${11 * z} 0 ${16 * z}q${-7 * z} ${-5 * z} 0 ${-16 * z}Z`, '#d6ecfb', { e: 2 * z, noEdge: true }); if (y > 700 && y < 760) pen(c, `M${x - 8} ${y + 8}q8 -8 16 0`, 'rgba(235,246,255,.6)', 1.5); }
  if (tr > 0) { c.save(); c.globalAlpha = tr; // what really spreads a cold: paper viruses hopping from a sneezing child
    paper(c, RR(40, 420, 460, 150, 14), '#fff6df', { e: 8, g: .06, box: [40, 420, 500, 570] }); doll(c, 120, 556, .95, { kid: true, cloth: '#58a06a', mouth: 'o', dir: 1 }); doll(c, 420, 556, .95, { kid: true, cloth: '#e9853c', dir: -1, hairStyle: 'pig' });
    for (let i = 0; i < 5; i++) { const x = 175 + i * 46 + Math.sin(t * 3 + i) * 4, y = 478 - Math.sin(i / 4 * 3.14) * 26; paper(c, EL(x, y, 9), '#d7372b', { e: 3 }); for (let a = 0; a < 6.28; a += .9) pen(c, `M${x + Math.cos(a) * 9} ${y + Math.sin(a) * 9}l${Math.cos(a) * 6} ${Math.sin(a) * 6}`, '#d7372b', 2.2); } c.restore(); }
  if (o.say) tag(c, 190, 420, ["You'll catch", 'a cold!'], { tx: 215, ty: 560 });
  troop(c, t, o.mk || 0, ['laugh', 'clap', 'point', 'laugh']); };
SC.snake = (c, t, o = {}) => { const k = o.k == null ? 1 : o.k, mv = o.still == null ? 1 : 1 - o.still, sw = Math.sin(t * 2.6) * mv; // sw: the sway of the pipe, -1..1
  page(c, '#f0b660', '#d99a56'); paper(c, EL(400, 170, 62), '#fbe7a8', { e: 6 });
  pop(c, 600, seg(k, 0, .6), () => { paper(c, 'M14 600L120 380L210 600Z', '#c97f4a', { e: 5, box: [14, 380, 210, 600] }); paper(c, 'M150 600L300 330L450 600Z', '#b56a44', { e: 6, box: [150, 330, 450, 600] }); tree(c, 470, 600, 1.2, ['#58a06a', '#3f8a5a']); house(c, 90, 600, 1.1, '#f4e3c0', '#3f7f86'); });
  ground(c, '#e2b276'); pop(c, 680, seg(k, .2, .8), () => { bush(c, 60, 690, 90, ['#e9853c', '#f6c453', '#3f8a5a'], 3); bush(c, 486, 676, 90, ['#58a06a', '#f08aa0', '#f6c453'], 4); });
  pop(c, 790, seg(k, .35, 1), () => {
    // the cobra: coiled in her basket, risen, hood spread, following the pipe a beat behind
    const lag = Math.sin(t * 2.6 - .5) * mv, hx = 372 + lag * 34, hy = 560 + Math.abs(lag) * 8;
    paper(c, 'M296 790Q290 728 314 712H430Q454 728 448 790Z', '#c98a4a', { e: 6, box: [290, 712, 454, 790] }); for (let i = 0; i < 6; i++) pen(c, `M${300 + i * 2} ${724 + i * 11}H${444 - i * 2}`, 'rgba(90,40,10,.4)', 1.5);
    strip(c, 'M330 716Q372 690 414 716', 22, '#5c6e34', { e: 2 }); strip(c, `M400 712C350 690,${330 - lag * 16} 650,${372 + lag * 10} 620S${hx + lag * 8} 590,${hx} ${hy + 30}`, 24, '#6f8040', { e: 4 });
    for (let i = 0; i < 5; i++) pen(c, `M${352 + i * 5 + lag * i * 3} ${690 - i * 22}h20`, 'rgba(240,230,170,.5)', 2);
    c.save(); c.translate(hx, hy); c.rotate(lag * .22);
    paper(c, 'M0 -44C-58 -40,-62 20,-22 44L-12 52H12L22 44C62 20,58 -40,0 -44Z', '#7f9048', { e: 5, box: [-62, -44, 62, 52] }); paper(c, 'M0 -30C-34 -26,-38 14,-12 36H12C38 14,34 -26,0 -30Z', '#e6d89a', { e: 0, noEdge: true });
    pen(c, 'M-14 4a8 8 0 1 0 12 0M2 4a8 8 0 1 0 12 0M-2 6h4', '#5a4a1a', 2.4); // her spectacle mark
    paper(c, EL(0, -34, 15, 13), '#7f9048', { e: 2 }); c.fillStyle = '#1a1010'; [-6, 6].forEach((d) => { c.beginPath(); c.arc(d, -37, 2.6, 0, 6.3); c.fill(); }); if (Math.sin(t * 7) > .2) pen(c, 'M0 -24v10l-4 6M0 -14l4 6', '#c8202a', 1.8);
    c.restore();
    // the charmer, cross-legged, leaning with his pungi: a gourd with two reed pipes
    c.save(); c.translate(150, 790); c.rotate(sw * .07); c.translate(-150, -790);
    paper(c, 'M88 790Q84 752 150 750Q216 752 212 790Z', '#e8e0cc', { e: 4, box: [84, 750, 216, 790] }); // folded legs
    const ch = doll(c, 150, 762, 1.5, { cloth: '#e8e0cc', hairStyle: 'turban', turban: '#d7372b', beard: '#3a2a2a', dir: 1, armF: 1.25, armB: 1.0, mouth: 'flat', skin: '#b87a4c', legs: 'rgba(0,0,0,0)', shame: (o.sh || 0) * .35 });
    const mx = ch.head[0] + 16, my = ch.head[1] + 16, tx = 262 + sw * 30, ty = 660 + Math.abs(sw) * 6, gx = mx + (tx - mx) * .42, gy = my + (ty - my) * .42;
    strip(c, `M${mx} ${my}L${gx} ${gy}`, 7, '#8a5a34', { e: 3 }); strip(c, `M${gx - 3} ${gy + 4}L${tx - 5} ${ty + 6}M${gx + 5} ${gy - 2}L${tx + 5} ${ty - 2}`, 6, '#c9a05a', { e: 3 });
    paper(c, EL(gx, gy, 20, 17), '#e9a03c', { e: 4, hl: .4 }); pen(c, `M${gx - 12} ${gy - 6}q12 -8 24 0`, 'rgba(120,60,10,.5)', 2);
    paper(c, EL(gx + 14, gy + 18, 6), '#b87a4c', { e: 1 }); paper(c, EL(gx + 34, gy + 34, 6), '#b87a4c', { e: 1 }); // fingers on the pipes
    c.restore();
    { for (let i = 0; i < 3; i++) { const ph = (t * .5 + i / 3) % 1, nx = 250 + ph * 60 + Math.sin(t * 3 + i) * 6, ny = 600 - ph * 110; c.save(); c.globalAlpha = 1 - ph; pen(c, `M${nx} ${ny}v-18l10 -4v18`, '#3a2a5a', 2.2); c.fillStyle = '#3a2a5a'; c.beginPath(); c.ellipse(nx - 3, ny, 5, 3.6, -.3, 0, 6.3); c.ellipse(nx + 7, ny - 4, 5, 3.6, -.3, 0, 6.3); c.fill(); c.restore(); }
      c.save(); c.globalAlpha = .5 * mv; pen(c, `M${226 + sw * 30} 640q-10 -8 -4 -20M${300 + sw * 30} 646q10 -8 4 -20`, '#fff6df', 3); c.restore(); } });
  if (o.say) tag(c, 150, 430, ['She loves', 'the music.'], { tx: 160, ty: 580 });
  troop(c, t, o.mk || 0, ['palm', 'laugh', 'laugh', 'clap']); };
SC.shave = (c, t, o = {}) => { const k = o.k == null ? 1 : o.k;
  page(c, '#9fd0cc', '#e8dcc6'); for (let y = 60; y < 560; y += 50) for (let x = 14 + ((y / 50) % 2) * 25; x < 520; x += 50) pen(c, RR(x, y, 46, 46, 4), 'rgba(255,255,255,.35)', 1.5);
  pop(c, 600, seg(k, 0, .6), () => { paper(c, RR(150, 150, 240, 300, 120), '#d8a23c', { e: 7, box: [150, 150, 390, 450] }); paper(c, RR(166, 166, 208, 268, 104), '#dff2f4', { e: 0, g: .2, hl: .5 }); pen(c, 'M200 240l40 -50M220 280l66 -84', 'rgba(255,255,255,.7)', 5);
    c.save(); c.beginPath(); c.rect(166, 166, 208, 268); c.clip(); c.globalAlpha = .55; doll(c, 270, 500, 1.7, { cloth: '#f4efe2', dir: -1, armF: 2.4, mouth: 'flat' }); c.restore();
    paper(c, RR(60, 520, 420, 44, 10), '#f6f1e6', { e: 6 }); paper(c, RR(240, 480, 16, 44, 4), '#b8c4cc', { e: 3 }); paper(c, RR(214, 474, 60, 14, 6), '#b8c4cc', { e: 3 }); });
  pop(c, 800, seg(k, .3, 1), () => { const f = doll(c, 270, 800, 1.9, { cloth: '#f4efe2', dir: 1, armF: 2.5, armB: .3, mouth: 'flat', hair: '#2a1a22', shame: o.sh });
    [[-34, 8, 11], [-28, 24, 12], [-14, 35, 11], [2, 38, 11], [17, 33, 11], [29, 22, 12], [34, 7, 10]].forEach(([dx, dy, r]) => paper(c, EL(270 + dx, f.head[1] + dy, r), '#ffffff', { e: 1.5, g: .05 })); // shaving foam along his jaw
    paper(c, RR(f.hF[0] - 5, f.hF[1] - 26, 10, 26, 3), '#3f7f86', { e: 2 }); paper(c, RR(f.hF[0] - 12, f.hF[1] - 34, 24, 10, 3), '#c8ccd2', { e: 2 }); });
  if (o.tr) { c.save(); c.globalAlpha = o.tr; paper(c, RR(40, 290, 460, 230, 14), '#fff6df', { e: 9, g: .06, box: [40, 290, 500, 520] }); // the test: one leg shaved for months, the other never. The hairs match.
    [[150, 'shaved for months'], [390, 'never shaved']].forEach(([x, lb], i) => { paper(c, RR(x - 34, 350, 68, 150, 30), '#c98a5c', { e: 3, box: [x - 34, 350, x + 34, 500] }); for (let h = 0; h < 6; h++) { const hx = x - 34 + (h % 2 ? -1 : 69), hy = 372 + h * 22, d = h % 2 ? -1 : 1; strip(c, `M${hx} ${hy}l${d * 22} -8`, 4, '#2a1a22', { e: 1, cap: 'butt' }); } c.fillStyle = '#1f2440'; c.font = '600 18px Mukta'; c.textAlign = 'center'; c.fillText(lb, x, 326); });
    c.font = '50px "Rozha One"'; c.fillStyle = '#d7372b'; c.textAlign = 'center'; c.fillText('=', 270, 440); c.restore(); }
  if (o.say) tag(c, 380, 420, ['It grows back', 'thicker.'], { tx: 300, ty: 540 });
  troop(c, t, o.mk || 0, ['clap', 'palm', 'laugh', 'point']); };
SC.sugar = (c, t, o = {}) => { const k = o.k == null ? 1 : o.k;
  page(c, '#f6c9d0', '#f2e2b8'); const cols = ['#d7372b', '#f2c14e', '#2f7f86', '#e9853c', '#58a06a', '#7a4fa0'];
  pen(c, 'M14 110Q270 210 526 110', '#7a5a3c', 2); for (let i = 0; i < 11; i++) { const u = (i + .5) / 11, x = 14 + u * 512, y = 110 + Math.sin(u * 3.14) * 50; paper(c, `M${x - 17} ${y}H${x + 17}L${x} ${y + 36}Z`, cols[i % 6], { e: 4 }); }
  [[90, 300, 0], [450, 270, 2], [270, 250, 4]].forEach(([x, y, i]) => { pen(c, `M${x} ${y + 40}Q${x + 10} ${y + 120} ${x - 6} ${y + 200}`, '#7a5a3c', 1.2); paper(c, EL(x, y + Math.sin(t * 1.5 + i) * 4, 32, 40), cols[i], { e: 6, hl: .4 }); });
  pop(c, 660, seg(k, 0, .6), () => { paper(c, RR(170, 600, 200, 60, 8), '#b9773f', { e: 6 }); paper(c, RR(196, 556, 148, 48, 8), '#fff6e8', { e: 4 }); paper(c, 'M196 566q12 14 24 0t24 0t24 0t24 0t24 0t28 0V556H196Z', '#f08aa0', { e: 1 }); paper(c, RR(222, 520, 96, 40, 8), '#fff6e8', { e: 4 }); for (let i = 0; i < 3; i++) { strip(c, `M${246 + i * 24} 522v-22`, 5, cols[i], { e: 1 }); paper(c, EL(246 + i * 24, 494 + Math.sin(t * 9 + i) * 1.5, 4, 7), '#ffd766', { e: 0, noEdge: true }); } });
  pop(c, 790, seg(k, .3, 1), () => { const j = (i) => Math.abs(Math.sin(t * 6 + i)) * 22;
    doll(c, 70, 780 - j(0), 1.25, { kid: true, cloth: '#58a06a', armF: 2.6, armB: 2.6, mouth: 'o', dir: 1 }); doll(c, 455, 770 - j(2), 1.25, { kid: true, cloth: '#7a4fa0', hairStyle: 'pig', armF: 2.5, armB: 2.2, mouth: 'o', dir: -1 }); doll(c, 150, 800 - j(4), 1.15, { kid: true, cloth: '#e9853c', armF: 2.2, armB: 2.7, mouth: 'smile', dir: 1, skin: '#b87a4c' });
    doll(c, 370, 800, 1.5, { cloth: '#2f7f86', sari: '#f2c14e', hairStyle: 'bun', bindi: true, dir: -1, armF: 2.9, armB: 2.9, mouth: 'o', brow: true, shame: o.sh }); });
  if (o.tr) { c.save(); c.globalAlpha = o.tr; paper(c, RR(50, 320, 440, 180, 14), '#fff6df', { e: 9, g: .06, box: [50, 320, 490, 500] }); [150, 390].forEach((x, i) => { doll(c, x - 34, 480, .8, { kid: true, cloth: cols[i + 2] }); doll(c, x + 34, 480, .8, { kid: true, cloth: cols[i + 4], hairStyle: 'pig' }); paper(c, RR(x - 52, 336, 104, 34, 8), i ? '#e8e2d2' : '#f8b8c8', { e: 3 }); c.fillStyle = '#1f2440'; c.font = '600 18px Mukta'; c.textAlign = 'center'; c.fillText(i ? 'no sugar' : 'sugar', x, 359); });
    c.font = '44px "Rozha One"'; c.fillStyle = '#d7372b'; c.fillText('=', 270, 450); c.restore(); }
  if (o.say) tag(c, 370, 470, ["It's all", 'that sugar.'], { tx: 372, ty: 600 });
  troop(c, t, o.mk || 0, ['laugh', 'laugh', 'clap', 'palm']); };
SC.robe = (c, t, o = {}) => { const k = o.k == null ? 1 : o.k;
  page(c, '#f7d27a', '#e8b866'); paper(c, EL(130, 170, 70), '#fff1b8', { e: 8, hl: .5 }); for (let a = 0; a < 6.28; a += .52) pen(c, `M${130 + Math.cos(a + t * .2) * 86} ${170 + Math.sin(a + t * .2) * 86}l${Math.cos(a + t * .2) * 26} ${Math.sin(a + t * .2) * 26}`, '#fff1b8', 6, .8);
  pop(c, 620, seg(k, 0, .6), () => { paper(c, 'M14 620Q150 470 300 560T526 500V620Z', '#e0a050', { e: 6, box: [14, 470, 526, 620], g: .3 }); paper(c, 'M14 640Q200 540 330 600T526 570V660H14Z', '#eab468', { e: 6, box: [14, 540, 526, 660], g: .25 });
    strip(c, 'M450 600V500', 9, '#7a5a34'); for (let a = -1.2; a <= 1.2; a += .4) strip(c, `M450 500Q${450 + Math.sin(a) * 40} ${470 - Math.cos(a) * 10} ${450 + Math.sin(a) * 70} ${505 - Math.cos(a) * 20}`, 8, '#58a06a', { e: 2 }); });
  ground(c, '#f0c27a', 680);
  pop(c, 820, seg(k, .3, 1), () => { doll(c, 180, 820, 2, { robe: true, cloth: '#2a2432', hairStyle: 'hood', dir: 1, armF: .5, armB: .3, mouth: 'smile', skin: '#b87a4c', legs: '#2a2432' }); doll(c, 390, 810, 1.5, { cloth: '#f4efe2', hairStyle: 'turban', turban: '#f4efe2', dir: -1, armF: 2.2, armB: .3, mouth: 'o', brow: true, skin: '#c98a5c', shame: o.sh }); });
  if (o.tr) { c.save(); c.globalAlpha = o.tr; for (let i = 0; i < 4; i++) { const x = 130 + i * 32, ph = (t * .8 + i * .25) % 1, y = 800 - ph * 220; strip(c, `M${x} ${y + 60}q14 -15 0 -30t0 -30`, 5, '#bfe6f2', { e: 2 }); paper(c, `M${x - 7} ${y}l7 -12l7 12Z`, '#bfe6f2', { e: 1 }); } c.restore(); }
  if (o.say) tag(c, 390, 500, ['Black?', "You'll roast!"], { tx: 390, ty: 630 });
  troop(c, t, o.mk || 0, ['point', 'clap', 'laugh', 'laugh']); };
SC.end = (c, t, o = {}) => { SC.cover(c, t, { slide: 1 }); c.fillStyle = 'rgba(20,12,40,.72)'; c.fillRect(0, 0, W, H); paper(c, RR(50, 250, 440, 330, 18), '#fff6df', { e: 12, g: .08, box: [50, 250, 490, 580] });
  c.save(); c.textAlign = 'center'; c.fillStyle = '#d7372b'; c.font = '42px "Rozha One"'; c.fillText('Common nonsense.', 270, 330); c.fillStyle = '#1f2440'; c.font = '30px "Rozha One"'; c.fillText('Until somebody checks.', 270, 392); c.fillStyle = '#0f6e6b'; c.font = '38px "Rozha One"'; c.fillText('What will you test?', 270, 480); c.font = '600 20px Mukta'; c.fillStyle = '#1f2440'; c.fillText('DeepKids  ·  app.deepkids.in', 270, 548); c.restore();
  troop(c, t, 1, ['sit', 'sit', 'point', 'sit'], 800); };
