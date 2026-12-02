// People: a proper face and hand kit. Local head space: x -45..45, y -55..55 (head height ~105), facing +x; dir=-1 mirrors.
const SK = { warm: ['#e8b088', '#b87850'], brown: ['#d49a6c', '#9a6038'], child: ['#eebb90', '#c28458'], deep: ['#c28458', '#80482c'] };
function eyeP(cx, cy, w, k) { // k: open | sleepy | closed
  const h = w * .5;
  if (k === 'closed') return { line: `M${cx - w / 2} ${cy - 1}Q${cx} ${cy + h * .75} ${cx + w / 2} ${cy - 1}`, lash: `M${cx + w / 2} ${cy - 1}l3 3M${cx + w / 4} ${cy + h * .45}l1.5 3.5M${cx - w / 4} ${cy + h * .45}l-1 3.5` };
  const top = k === 'sleepy' ? cy - h * .12 : cy - h * .9;
  return { sclera: `M${cx - w / 2} ${cy}Q${cx} ${top} ${cx + w / 2} ${cy}Q${cx} ${cy + h * .7} ${cx - w / 2} ${cy}Z`, line: `M${cx - w / 2 - 1} ${cy + 1}Q${cx} ${top - 1.5} ${cx + w / 2 + 1} ${cy}`, lash: `M${cx + w / 2} ${cy}l3.5 -2.5M${cx + w / 2 - 3} ${cy - h * .5}l2.5 -3` };
}
function hair(c, kind, col, s, back) {
  const hl = (d, a) => wash(c, d, col, { alpha: a == null ? 1 : a });
  if (back) { // behind the head
    if (kind === 'long') hl('M-48 -20C-62 30,-56 80,-42 120L36 120C52 70,54 14,46 -30C44 -62,-44 -70,-48 -20Z');
    if (kind === 'bun') { hl('M-34 -50a22 22 0 1 0 1 0Z'.replace('a22 22 0 1 0 1 0', 'a21 21 0 1 0 1 0')); }
    if (kind === 'knot') hl('M-4 -64a13 13 0 1 0 1 0Z');
    return;
  }
  if (kind === 'long' || kind === 'bun' || kind === 'swept') {
    hl('M-43 -8C-48 -48,-14 -64,12 -60C38 -56,48 -36,43 -6C36 -30,12 -44,-14 -38C-30 -34,-38 -22,-43 -8Z');
    ink(c, 'M-10 -58C-2 -48,0 -42,-2 -36M-24 -50C-22 -44,-22 -40,-24 -34', { w: .9, col: '#6a5a74', alpha: .7, glow: 0, pass: 1 });
  }
  if (kind === 'knot') { hl('M-42 -8C-46 -40,-18 -56,6 -54C34 -52,46 -34,42 -6C32 -26,10 -38,-12 -34C-28 -30,-38 -20,-42 -8Z'); }
  if (kind === 'white') { hl('M-42 -8C-46 -40,-18 -56,6 -54C34 -52,46 -34,42 -6C32 -26,10 -38,-12 -34C-28 -30,-38 -20,-42 -8Z'); }
}
// gouache face: o = {dir, skin, eyes, mouth, hair, hairCol, beard, glasses, bindi, lit(0..1 rim from the facing side), rot}
function face(c, x, y, s, o = {}) {
  const dir = o.dir || 1, sk = o.skin || SK.warm, ink0 = o.line || '#fff1d8', lw = 1.5 / s;
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s * dir, s);
  const H = 'M-39 -8C-41 -42,-18 -55,4 -55C28 -55,44 -35,42 -8C41 14,32 34,16 46C7 53,-6 53,-15 46C-31 35,-38 17,-39 -8Z';
  hair(c, o.hair, o.hairCol || '#150c14', s, true);
  wash(c, 'M-18 38L-20 90L24 90L19 40Z', sk[1]); // neck, in shadow
  ink(c, 'M-18 40L-20 90M19 42L24 90', { w: lw, col: ink0, alpha: .8, glow: 0 });
  wash(c, 'M-39 -6C-52 -10,-52 12,-38 14', sk[0]); ink(c, 'M-39 -6C-52 -10,-52 12,-38 14', { w: lw, col: ink0, glow: 0 });
  wash(c, H, lin(c, -40, 0, 42, 0, [[0, sk[1]], [.45, sk[0]], [1, sk[0]]]));
  wash(c, H, rad(c, 30, 4, 0, 60, [[0, 'rgba(255,225,170,.45)'], [1, 'rgba(255,225,170,0)']]), { comp: 'lighter' }); // key light on the facing cheek
  wash(c, 'M-26 18a10 7 0 1 0 1 0Z', 'rgba(220,90,90,.28)', { blur: 3 }); wash(c, 'M18 18a10 7 0 1 0 1 0Z', 'rgba(220,90,90,.3)', { blur: 3 });
  ink(c, H, { w: lw * 1.2, col: ink0, glow: 1 });
  // eyes
  [[-16, -4, 21], [19, -4, 18]].forEach(([cx, cy, w], i) => {
    const e = eyeP(cx, cy, w, o.eyes || 'open');
    if (e.sclera) { wash(c, e.sclera, '#fff8ea'); c.save(); c.clip(P(e.sclera).p); c.fillStyle = o.iris || '#3a2010'; c.beginPath(); c.arc(cx + 2.5 + (o.gaze || 0), cy + 1, w * .3, 0, 6.3); c.fill(); c.fillStyle = '#0a0404'; c.beginPath(); c.arc(cx + 2.5 + (o.gaze || 0), cy + 1, w * .15, 0, 6.3); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(cx + 4.5 + (o.gaze || 0), cy - 1, 1.5, 0, 6.3); c.fill(); c.restore(); }
    ink(c, e.line, { w: lw * 1.6, col: '#2a1410', glow: 0, pass: 1 }); ink(c, e.lash, { w: lw * .9, col: '#2a1410', glow: 0, pass: 1 });
    if (o.glasses) { ink(c, `M${cx - w / 2 - 3} ${cy}a${w / 2 + 3} ${w / 2 + 3} 0 1 0 ${w + 6} 0a${w / 2 + 3} ${w / 2 + 3} 0 1 0 ${-w - 6} 0`, { w: lw * 1.1, col: '#ffe9b8', glow: 2 }); }
  });
  if (o.glasses) ink(c, 'M-2 -4Q2 -7 6 -4', { w: lw, col: '#ffe9b8', glow: 0 });
  ink(c, 'M-28 -17Q-17 -25 -5 -19M9 -19Q20 -26 31 -19', { w: lw * 1.7, col: o.brow || '#1a0c10', glow: 0, pass: 1 });
  ink(c, 'M4 -2C7 5,10 10,11 14C7 18,-1 17,-4 14', { w: lw, col: '#7a4a30', glow: 0, alpha: .9 }); ink(c, 'M1 14Q4 16 8 15', { w: lw * .8, col: '#5a2a20', glow: 0, pass: 1 });
  const m = o.mouth || 'soft';
  if (m === 'o') { wash(c, 'M-4 29C0 24,8 24,12 29C8 37,0 37,-4 29Z', '#6a1c20'); ink(c, 'M-4 29C0 24,8 24,12 29C8 37,0 37,-4 29Z', { w: lw * 1.2, col: '#c46a5a', glow: 0, pass: 1 }); }
  else if (m === 'smile') { ink(c, 'M-10 28Q3 40 17 27', { w: lw * 1.5, col: '#a04038', glow: 0, pass: 1 }); ink(c, 'M-4 35Q4 38 10 34', { w: lw, col: '#c46a5a', glow: 0, pass: 1, alpha: .7 }); }
  else if (m === 'neutral') ink(c, 'M-8 31Q3 33 13 30', { w: lw * 1.5, col: '#a04038', glow: 0, pass: 1 });
  else { ink(c, 'M-9 30Q3 35 15 29', { w: lw * 1.5, col: '#a04038', glow: 0, pass: 1 }); ink(c, 'M-2 36Q5 38 9 35', { w: lw, col: '#c46a5a', glow: 0, pass: 1, alpha: .7 }); }
  if (o.bindi) wash(c, 'M0 -26a2.6 2.6 0 1 0 1 0Z', '#c8202a');
  if (o.beard) { const B = 'M-36 16C-40 52,-22 96,4 108C30 96,44 52,40 14C30 34,16 40,2 36C-12 40,-26 34,-36 16Z'; wash(c, B, o.beard); for (let i = 0; i < 9; i++) ink(c, `M${-26 + i * 7} 36C${-24 + i * 7} 60 ${-20 + i * 6} 82 ${-14 + i * 5} 100`, { w: lw * .8, col: '#9a8a74', glow: 0, pass: 1, alpha: .7 }); ink(c, B, { w: lw * 1.1, col: '#fff', glow: 1 }); wash(c, 'M-16 26C-6 20,6 22,18 26C8 32,-6 32,-16 26Z', o.beard); }
  hair(c, o.hair, o.hairCol || '#150c14', s, false);
  c.restore();
}
// a simple expressive hand (fingers together, slightly curled): x,y = wrist, rotated by ang, scale s
function hand(c, x, y, s, ang, sk, o = {}) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * (o.dir || 1), s);
  const Hd = 'M-9 0C-12 -12,-10 -26,-5 -34C-3 -40,3 -40,4 -34C6 -40,12 -39,11 -32C14 -37,19 -34,17 -27C17 -14,14 -6,10 2Z';
  wash(c, Hd, lin(c, -10, 0, 18, -30, [[0, sk[1]], [1, sk[0]]])); ink(c, Hd, { w: 1.2 / s, col: '#fff1d8', glow: 0 }); ink(c, 'M2 -34V-18M10 -31V-18', { w: .8 / s, col: '#7a4a30', glow: 0, pass: 1, alpha: .8 });
  c.restore();
}
