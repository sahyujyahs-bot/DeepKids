// v4 scenes: the rich ocean (2), Maiken Nedergaard's seminar (3). Overrides earlier versions.
SKIN.maiken = ['#c4927a', '#f6d8c2'];
// A living dolphin: a spine that bends, a body built around it, flukes that beat up and down.
// (x,y) = rostrum tip, ang = heading, L = length, beat = tail phase; o.bend = steady curve of the body (turning up or down)
function dolphinSkel(x, y, ang, L, beat, bend, amp) {
  const N = 40, pts = []; let px = x, py = y, a = ang + Math.PI;
  for (let i = 0; i <= N; i++) { const s = i / N; pts.push([px, py, a - Math.PI, s]);
    const da = (bend || 0) / N + (amp == null ? .55 : amp) * (Math.pow(s, 2.2) * Math.cos(beat - 5 * s) - Math.pow(Math.max(0, s - 1 / N), 2.2) * Math.cos(beat - 5 * (s - 1 / N)));
    a += da; px += Math.cos(a) * L / N; py += Math.sin(a) * L / N; }
  return pts;
}
function wTop(s) { return s < .07 ? .016 + s * .12 : s < .2 ? .024 + (s - .07) * .62 : s < .45 ? .105 - (s - .2) * .02 : s < .9 ? .1 - Math.pow((s - .45) / .45, 1.3) * .085 : .015; }
function wBot(s) { return s < .07 ? .014 + s * .06 : s < .3 ? .018 + (s - .07) * .36 : s < .55 ? .1 - (s - .3) * .04 : s < .9 ? .09 - Math.pow((s - .55) / .35, 1.2) * .078 : .012; }
function bottlenose(c, x, y, ang, L, t, o = {}) {
  const beat = t * (o.hz || 2.4) * 6.283 + (o.ph || 0), P0 = dolphinSkel(x, y, ang, L, beat, o.bend, o.amp);
  const nrm = (p) => [Math.sin(p[2]), -Math.cos(p[2])]; // dorsal side
  const top = P0.map((p) => { const n = nrm(p); return [p[0] + n[0] * wTop(p[3]) * L, p[1] + n[1] * wTop(p[3]) * L]; });
  const bot = P0.map((p) => { const n = nrm(p); return [p[0] - n[0] * wBot(p[3]) * L, p[1] - n[1] * wBot(p[3]) * L]; });
  const tail = P0[P0.length - 1], tn = nrm(tail), tt = [Math.cos(tail[2]), Math.sin(tail[2])], fl = L * .13;
  const pt = (q) => q[0].toFixed(1) + ' ' + q[1].toFixed(1);
  let d = 'M' + pt(top[0]); for (let i = 1; i < top.length; i++) d += 'L' + pt(top[i]);
  d += 'L' + pt([tail[0] - tt[0] * fl * .9 + tn[0] * fl * .55, tail[1] - tt[1] * fl * .9 + tn[1] * fl * .55]) + 'L' + pt([tail[0] - tt[0] * fl * .35, tail[1] - tt[1] * fl * .35]) + 'L' + pt([tail[0] - tt[0] * fl * .9 - tn[0] * fl * .55, tail[1] - tt[1] * fl * .9 - tn[1] * fl * .55]);
  for (let i = bot.length - 1; i >= 0; i--) d += 'L' + pt(bot[i]); d += 'Z';
  const m = P0[12], mn = nrm(m), back = [m[0] + mn[0] * L * .12, m[1] + mn[1] * L * .12], belly = [m[0] - mn[0] * L * .1, m[1] - mn[1] * L * .1];
  // fins, drawn behind/around the body
  const fp = P0[17], fn = nrm(fp), fa = fp[2] + Math.PI;
  const fin = `M${pt([fp[0] + fn[0] * L * .08 + Math.cos(fa) * -L * .05, fp[1] + fn[1] * L * .08 + Math.sin(fa) * -L * .05])}Q${pt([fp[0] + fn[0] * L * .19 + Math.cos(fa) * L * .02, fp[1] + fn[1] * L * .19 + Math.sin(fa) * L * .02])} ${pt([fp[0] + fn[0] * L * .23 + Math.cos(fa) * L * .12, fp[1] + fn[1] * L * .23 + Math.sin(fa) * L * .12])}Q${pt([fp[0] + fn[0] * L * .12 + Math.cos(fa) * L * .07, fp[1] + fn[1] * L * .12 + Math.sin(fa) * L * .07])} ${pt([fp[0] + fn[0] * L * .07 + Math.cos(fa) * L * .12, fp[1] + fn[1] * L * .07 + Math.sin(fa) * L * .12])}Z`;
  wash(c, fin, o.dark || '#22406e', { seed: 3 }); ink(c, fin, { w: 1.2, col: '#e8fbff', glow: 3 });
  wash(c, d, lin(c, back[0], back[1], belly[0], belly[1], [[0, o.dark || '#22406e'], [.45, o.mid || '#5f86b0'], [.72, '#c4d8e8'], [1, '#f2f2ea']]), { seed: 2 });
  c.save(); c.clip(P(d).p); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(2px)'; // sunlight rippling on her back
  const r = rng(77); for (let k = 0; k < 10; k++) { const q = P0[3 + Math.floor(r() * 30)], qn = nrm(q); c.fillStyle = 'rgba(170,250,255,.12)'; c.beginPath(); c.ellipse(q[0] + qn[0] * L * .06 + Math.sin(t * 1.3 + k) * 6, q[1] + qn[1] * L * .06, L * .05, L * .018, q[2], 0, 6.3); c.fill(); } c.restore();
  ink(c, d, { w: Math.max(.8, L / 300), col: '#e8fbff', glow: 4 });
  const pp = P0[9], pn = nrm(pp), pa = pp[2] + Math.PI + .5 + Math.sin(beat * .5) * .12;
  const pec = `M${pt([pp[0] - pn[0] * L * .05, pp[1] - pn[1] * L * .05])}Q${pt([pp[0] - pn[0] * L * .1 + Math.cos(pa) * L * .06, pp[1] - pn[1] * L * .1 + Math.sin(pa) * L * .06])} ${pt([pp[0] - pn[0] * L * .1 + Math.cos(pa) * L * .14, pp[1] - pn[1] * L * .1 + Math.sin(pa) * L * .14])}Q${pt([pp[0] - pn[0] * L * .06 + Math.cos(pa) * L * .05, pp[1] - pn[1] * L * .06 + Math.sin(pa) * L * .05])} ${pt([pp[0] - pn[0] * L * .02 + Math.cos(pa) * L * .04, pp[1] - pn[1] * L * .02 + Math.sin(pa) * L * .04])}Z`;
  wash(c, pec, o.dark || '#22406e', { seed: 4 }); ink(c, pec, { w: 1, col: '#e8fbff', glow: 2 });
  // mouth line (opens a little when she speaks), eye, blowhole
  const jaw = o.talk && E.spk === o.talk ? E.amp * .025 : 0, m0 = P0[0], m1 = P0[4], mn1 = nrm(m1);
  ink(c, `M${pt(m0)}Q${pt([m1[0] - mn1[0] * L * (.004 + jaw), m1[1] - mn1[1] * L * (.004 + jaw)])} ${pt([P0[5][0] + mn1[0] * L * .005, P0[5][1] + mn1[1] * L * .005])}`, { w: 1, col: '#0c1a34', glow: 0, pass: 1 });
  const ep = P0[6], en = nrm(ep), ex = ep[0] + en[0] * L * .012, ey = ep[1] + en[1] * L * .012;
  if (o.eye !== false) { c.fillStyle = '#06101e'; c.beginPath(); c.ellipse(ex, ey, L * .011, L * .009, ep[2], 0, 6.3); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(ex + L * .003, ey - L * .004, Math.max(.6, L * .003), 0, 6.3); c.fill(); }
  const bh = P0[8], bn = nrm(bh); o.blowhole && o.blowhole([bh[0] + bn[0] * wTop(.2) * L, bh[1] + bn[1] * wTop(.2) * L], bh[2]);
  if (o.brain) { const k = o.brain, h = P0[7], hn = nrm(h); c.save(); c.translate(h[0] + hn[0] * L * .05, h[1] + hn[1] * L * .05); c.rotate(h[2]); c.scale(L / 380, L / 380); c.globalAlpha = k;
    glow(c, 0, 0, 70, 'rgba(255,200,110,A)', .7 * k);
    wash(c, 'M0 -26C-30 -26,-44 -6,-40 10C-36 24,-16 28,0 24Z', 'rgba(40,70,150,.95)', { tex: false }); wash(c, 'M0 -26C30 -26,44 -6,40 10C36 24,16 28,0 24Z', 'rgba(255,196,96,.95)', { tex: false });
    ink(c, 'M0 -26C-30 -26,-44 -6,-40 10C-36 24,-16 28,0 24C16 28,36 24,40 10C44 -6,30 -26,0 -26M0 -26V24', { w: 1.8, col: '#fff6e0', glow: 6 });
    ink(c, 'M-30 -8C-22 -14,-14 -4,-8 -12M-30 8C-20 2,-12 14,-6 6M10 -12C18 -4,24 -14,32 -6M10 8C18 14,26 4,32 10', { w: 1.2, col: '#fff6e0', glow: 2, alpha: .8 }); c.restore(); }
  if (o.talk && E.spk === o.talk && E.amp > .1) { const h = P0[5]; c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 3; i++) { const rr = L * (.06 + ((t * .9 + i / 3) % 1) * .22); c.strokeStyle = `rgba(200,250,255,${.45 * E.amp * (1 - ((t * .9 + i / 3) % 1))})`; c.lineWidth = 1.6; c.beginPath(); c.arc(h[0], h[1], rr, h[2] - .7, h[2] + .7); c.stroke(); } c.restore(); }
  return P0;
}
// the sea; o.u: 0..1 her rise to the surface and back; o.px: camera drift; o.brain: half-awake brain inset
SCENES.sea = (c, t, o = {}) => {
  const px = o.px || 0, u = o.u || 0;
  c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#7fe6e0'], [.12, '#2bb3c4'], [.35, '#127a9c'], [.62, '#163e7e'], [.85, '#1c1d5a'], [1, '#120c30']]); c.fillRect(0, 0, W, H);
  const sx = 330 - px * .2; glow(c, sx, 20, 260, 'rgba(255,250,220,A)', .7); glow(c, sx, 20, 80, 'rgba(255,255,240,A)', .9);
  for (let i = 0; i < 10; i++) { const a = 1.57 + (i - 4.5) * .085 + Math.sin(t * .3 + i * 1.7) * .03; beam(c, sx + (i - 4.5) * 6, 0, a - .025, a + .025 + (i % 3) * .01, 1000, 'rgba(200,255,250,A)', .18 - (i % 3) * .04, 'lighter', 6); }
  const sy = (x) => 70 + Math.sin(x * .02 + t * 1.3) * 4 + Math.sin(x * .05 - t * 2) * 2;
  let sf = 'M-20 0H560'; for (let x = 560; x >= -20; x -= 20) sf += `L${x} ${sy(x).toFixed(1)}`; sf += 'Z';
  wash(c, sf, lin(c, 0, 0, 0, 80, [[0, '#e8fff8'], [1, 'rgba(150,240,240,.35)']]), { tex: false });
  ink(c, sf.replace('M-20 0H560L', 'M').replace('Z', ''), { col: '#ffffff', w: 1.8, glow: 10 });
  c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(220,255,250,.35)'; c.lineWidth = 1; c.filter = 'blur(.8px)'; const rg = rng(4);
  for (let k = 0; k < 60; k++) { const x0 = rg() * W, y0 = 80 + Math.pow(rg(), 1.5) * 280, rx = 5 + rg() * 14 * (1 - y0 / 420); c.globalAlpha = .5 * (1 - (y0 - 80) / 300); c.beginPath(); c.ellipse(x0 + Math.sin(t * .7 + k) * 9, y0 + Math.cos(t * .6 + k) * 4, rx, rx * .4, Math.sin(k) * .4, 0, 6.3); c.stroke(); } c.restore();
  c.save(); c.fillStyle = 'rgba(20,50,110,.55)'; const rf = rng(9); for (let i = 0; i < 46; i++) { const fx = ((rf() * 700 + t * 18 - px * .3) % 700) - 80, fy = 300 + rf() * 90 + Math.sin(t + i) * 6; c.save(); c.translate(fx, fy); c.beginPath(); c.ellipse(0, 0, 6, 2.2, 0, 0, 6.3); c.moveTo(-5, 0); c.lineTo(-10, -3); c.lineTo(-10, 3); c.fill(); c.restore(); } c.restore();
  const reef = (y, col, a, k, sh) => { let d = `M-40 ${y}`; const rr = rng(k); for (let x = -40; x <= 600; x += 30) d += `Q${x + 15 - sh} ${y - 30 - rr() * 70} ${x + 30 - sh} ${y - rr() * 20}`; d += 'V980H-40Z'; wash(c, d, col, { alpha: a, seed: k }); ink(c, d.replace('V980H-40Z', ''), { w: 1, col: '#ffd8c8', alpha: a * .5, glow: 2 }); };
  reef(860, '#3a2a6a', .8, 11, px * .3); reef(910, '#8a4a6a', .85, 12, px * .5);
  for (let i = 0; i < 7; i++) { const bx = 40 + i * 80 - px * .5, by = 900, sw = Math.sin(t * 1.2 + i) * 6; ink(c, `M${bx} ${by}C${bx - 10} ${by - 40},${bx + 14 + sw} ${by - 60},${bx + 4 + sw * 1.5} ${by - 90}M${bx + 2} ${by - 50}C${bx + 20} ${by - 60},${bx + 26 + sw} ${by - 70},${bx + 30 + sw * 1.4} ${by - 84}`, { w: 2.4, col: i % 2 ? '#f6a888' : '#f08aa0', glow: 4, alpha: .85, seed: i }); }
  bottlenose(c, 560 - ((t * 22) % 700) + px * .2, 640 + Math.sin(t * .8) * 8, Math.PI + .03, 120, t + 2, { eye: false, dark: '#24406e', mid: '#4a6e9a', ph: 2, amp: .45 }); // a far pod member swimming by
  // mother's path: cruising, then a curve up to the surface, a breath, and back down
  const path = (k) => { const q = Math.max(0, Math.min(1, k)); const x0 = 300, y0 = 520; if (q <= 0) return [x0 + Math.sin(t * .5) * 10, y0 + Math.sin(t * .9) * 10];
    const bx = (1 - q) * (1 - q) * x0 + 2 * q * (1 - q) * 420 + q * q * 300, by = (1 - q) * (1 - q) * y0 + 2 * q * (1 - q) * 380 + q * q * 52; return [bx, by]; };
  const up = Math.min(1, u * 1.6), down = Math.max(0, u * 1.6 - 1) / .6;
  let p = path(up), p2 = path(up + .02); if (down > 0) { p = [300 - down * 40, 52 + down * 150]; p2 = [300 - down * 40 - 3, 52 + down * 150 + 6]; }
  let ang = u > 0 ? Math.atan2(p2[1] - p[1], p2[0] - p[0]) : -.12 + Math.sin(t * .6) * .03; if (u > 0 && Math.hypot(p2[1] - p[1], p2[0] - p[0]) < .01) ang = -1.4;
  const L = 330, head = [p[0] + Math.cos(ang) * L * .5, p[1] + Math.sin(ang) * L * .5];
  const spout = (bh, a) => { if (u > .55 && u < .78) { const k = (u - .55) / .23; c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 30; i++) { const rr = rng(i + 3), dy = -k * 90 * rr() - 10, dx = (rr() - .5) * 40 * k; c.strokeStyle = 'rgba(235,255,255,' + (.8 * (1 - k)) + ')'; c.lineWidth = 1.2; c.beginPath(); c.arc(bh[0] + dx, bh[1] + dy, 2 + rr() * 5, 0, 6.3); c.stroke(); } c.restore(); } };
  // her calf swims tucked in beside and a little below her (echelon swimming)
  bottlenose(c, head[0] - Math.cos(ang) * 120 + Math.sin(ang) * -60, head[1] - Math.sin(ang) * 120 + Math.cos(ang) * 70, ang + .05, 160, t + .35, { dark: '#3a5a8a', mid: '#7a9cc4', ph: 1.2, hz: 3.1, bend: u > 0 && u < .62 ? -.25 : 0 });
  bottlenose(c, head[0], head[1], ang, L, t, { brain: o.brain || 0, talk: 'dolphin', bend: u > 0 && u < .62 ? -.3 : (down > 0 ? .25 : 0), blowhole: spout });
  if (up >= 1 && down < .4) { const k = Math.min(1, (u - .62) / .1); c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 3; i++) { c.strokeStyle = 'rgba(255,255,255,' + (.6 * (1 - ((k + i * .3) % 1))) + ')'; c.lineWidth = 1.5; c.beginPath(); c.ellipse(head[0], 70, 20 + ((k + i * .3) % 1) * 90, 5 + ((k + i * .3) % 1) * 10, 0, 0, 6.3); c.stroke(); } c.restore(); }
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
  c.save(); c.globalAlpha = .6; bottlenose(c, 60, -12, Math.PI + .1, 60, t, { eye: false, dark: '#9ad8f0', mid: '#c8f0ff' }); c.restore();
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
