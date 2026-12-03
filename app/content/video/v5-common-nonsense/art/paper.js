// Papercraft engine: layered cut paper with soft shadows, grain and lit edges. Deterministic (same t -> same frame).
var W = 540, H = 960;
function rng(a) { return function () { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = (x) => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const seg = (t, a, b) => ease((t - a) / (b - a));
const back = (x) => { x = clamp(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }; // pop with a little overshoot
const PC = {}; const Pp = (d) => PC[d] || (PC[d] = new Path2D(d));
const GR = (() => { const g = document.createElement('canvas'); g.width = g.height = 512; const x = g.getContext('2d'), r = rng(7); x.fillStyle = '#808080'; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 26000; i++) { const v = r() < .5 ? 255 : 0; x.fillStyle = `rgba(${v},${v},${v},${.03 + r() * .06})`; x.fillRect(r() * 512, r() * 512, 1 + r() * 2, 1 + r() * 2); }
  x.lineCap = 'round'; for (let i = 0; i < 900; i++) { const a = r() * 6.28, px = r() * 512, py = r() * 512, L = 6 + r() * 26; x.strokeStyle = r() < .5 ? 'rgba(255,255,255,.10)' : 'rgba(0,0,0,.08)'; x.lineWidth = .6; x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * L, py + Math.sin(a) * L); x.stroke(); } return g; })();
let LIGHT = [.55, 1]; // shadow direction (light from top-left)
// one piece of cut paper. o: {e: elevation, a: alpha, g: gradient to darker bottom (0..1), noEdge}
function paper(c, d, col, o = {}) {
  const q = Pp(d), e = o.e == null ? 4 : o.e;
  c.save(); c.globalAlpha = o.a == null ? 1 : o.a;
  if (e > 0) { c.shadowColor = o.sh || 'rgba(40,18,30,.38)'; c.shadowBlur = e * 1.6; c.shadowOffsetX = e * LIGHT[0]; c.shadowOffsetY = e * LIGHT[1]; }
  c.fillStyle = col; c.fill(q); c.shadowColor = 'transparent';
  c.clip(q);
  if (o.g !== 0) { const b = o.box || [0, 0, W, H], gr = c.createLinearGradient(b[0], b[1], b[0] + (b[2] - b[0]) * .3, b[3]); gr.addColorStop(0, 'rgba(255,250,235,' + (o.hl == null ? .16 : o.hl) + ')'); gr.addColorStop(1, 'rgba(30,10,40,' + (o.g == null ? .16 : o.g) + ')'); c.fillStyle = gr; c.fill(q); }
  c.globalCompositeOperation = 'overlay'; c.globalAlpha = .9; const ox = (d.length * 53) % 512; for (let x = -ox; x < W + 200; x += 512) for (let y = -ox; y < H + 200; y += 512) c.drawImage(GR, x, y);
  c.globalCompositeOperation = 'source-over';
  if (!o.noEdge) { c.globalAlpha = .5; c.lineWidth = 2.4; c.strokeStyle = 'rgba(255,252,240,.8)'; c.translate(1, 1.2); c.stroke(q); c.translate(-2, -2.4); c.strokeStyle = 'rgba(40,20,30,.35)'; c.stroke(q); }
  c.restore();
}
// a paper strip (arms, tails, stems): stroked path with shadow
function strip(c, d, w, col, o = {}) { const q = Pp(d), e = o.e == null ? 3 : o.e; c.save(); c.lineCap = o.cap || 'round'; c.lineJoin = 'round'; c.shadowColor = 'rgba(40,18,30,.35)'; c.shadowBlur = e * 1.6; c.shadowOffsetX = e * LIGHT[0]; c.shadowOffsetY = e * LIGHT[1]; c.strokeStyle = col; c.lineWidth = w; c.stroke(q); c.shadowColor = 'transparent'; c.globalAlpha = .25; c.strokeStyle = '#fff8e8'; c.lineWidth = Math.max(1, w * .25); c.translate(-w * .18, -w * .18); c.stroke(q); c.restore(); }
function pen(c, d, col, w = 2, a = 1) { c.save(); c.globalAlpha = a; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = col; c.lineWidth = w; c.stroke(Pp(d)); c.restore(); }
const RR = (x, y, w, h, r = 8) => `M${x + r} ${y}H${x + w - r}Q${x + w} ${y} ${x + w} ${y + r}V${y + h - r}Q${x + w} ${y + h} ${x + w - r} ${y + h}H${x + r}Q${x} ${y + h} ${x} ${y + h - r}V${y + r}Q${x} ${y} ${x + r} ${y}Z`;
const EL = (x, y, rx, ry = rx) => `M${x - rx} ${y}A${rx} ${ry} 0 1 0 ${x + rx} ${y}A${rx} ${ry} 0 1 0 ${x - rx} ${y}Z`;
// a pop-up: draws fn() standing up from base line y0, k = 0 (flat) .. 1 (up)
function pop(c, y0, k, fn) { const kk = back(k); if (k <= 0) return; c.save(); c.translate(0, y0); c.scale(1, Math.max(.001, kk)); c.translate(0, -y0); c.globalAlpha *= clamp(k * 3); fn(); c.restore(); }
// scalloped paper bush (like fanned paper shells)
function bush(c, x, y, w, cols, seed = 1) { const r = rng(seed), n = cols.length; for (let L = 0; L < n; L++) { const ww = w * (1 - L * .22), rr = ww / 2, yy = y - L * 0, k = 5 - L; let d = `M${x - rr} ${yy}`; for (let i = 0; i < k; i++) { const a0 = Math.PI + i * Math.PI / k, a1 = Math.PI + (i + 1) * Math.PI / k, bx = x + Math.cos(a1) * rr, by = yy + Math.sin(a1) * rr * .78, mx = x + Math.cos((a0 + a1) / 2) * rr * 1.16, my = yy + Math.sin((a0 + a1) / 2) * rr * .78 * 1.16; d += `Q${mx.toFixed(1)} ${my.toFixed(1)} ${bx.toFixed(1)} ${by.toFixed(1)}`; } d += 'Z'; paper(c, d, cols[L], { e: 3, box: [x - rr, yy - rr, x + rr, yy] }); } pen(c, `M${x} ${y - 4}V${y - w * .22}M${x} ${y - w * .12}l${-w * .07} ${-w * .07}M${x} ${y - w * .16}l${w * .07} ${-w * .07}`, '#4a6a3a', 2, .8); }
function house(c, x, y, s, wall, roof) { paper(c, RR(x - 40 * s, y - 60 * s, 80 * s, 60 * s, 3), wall, { e: 5, box: [x - 40 * s, y - 60 * s, x + 40 * s, y] }); paper(c, `M${x - 50 * s} ${y - 58 * s}L${x} ${y - 100 * s}L${x + 50 * s} ${y - 58 * s}Z`, roof, { e: 5, box: [x - 50 * s, y - 100 * s, x + 50 * s, y - 58 * s] }); for (let i = 0; i < 3; i++) pen(c, `M${x - (34 - i * 11) * s} ${y - (70 + i * 9) * s}H${x + (34 - i * 11) * s}`, 'rgba(60,20,20,.35)', 1.4);
  paper(c, RR(x - 8 * s, y - 28 * s, 16 * s, 28 * s, 6 * s), '#2f7f86', { e: 1 }); [-26, 16].forEach((dx) => { paper(c, RR(x + dx * s, y - 46 * s, 12 * s, 14 * s, 2), '#ffd766', { e: 1 }); pen(c, `M${x + (dx + 6) * s} ${y - 46 * s}v${14 * s}M${x + dx * s} ${y - 39 * s}h${12 * s}`, '#b5762a', 1.2); }); }
function tree(c, x, y, s, cols) { strip(c, `M${x} ${y}V${y - 60 * s}`, 9 * s, '#8a5a34'); [[0, -86, 34], [-22, -66, 26], [22, -66, 26]].forEach(([dx, dy, r], i) => paper(c, EL(x + dx * s, y + dy * s, r * s), cols[i % cols.length], { e: 4, box: [x - 50 * s, y - 120 * s, x + 50 * s, y - 40 * s] })); }
function cloud(c, x, y, s, col = '#f4efe2') { paper(c, EL(x - 26 * s, y, 22 * s, 16 * s) + EL(x, y - 10 * s, 28 * s, 22 * s) + EL(x + 28 * s, y, 22 * s, 16 * s) + RR(x - 44 * s, y - 2 * s, 90 * s, 18 * s, 9 * s), col, { e: 6, box: [x - 50 * s, y - 34 * s, x + 50 * s, y + 18 * s] }); }
// a paper doll. o: {skin, cloth, hair, dir, armL, armR (angles), sari, kid, robe, mouth:'o'|'smile'|'flat', hairStyle}
function doll(c, x, y, s, o = {}) {
  const sh = o.shame || 0; if (sh > 0) { o = Object.assign({}, o, { armF: (o.armF == null ? .25 : o.armF) * (1 - sh) + 2.75 * sh, armB: (o.armB == null ? .25 : o.armB) * (1 - sh) + 2.75 * sh }); c.save(); c.translate(x, y); const T0 = window.TT || 0; if (sh > .75 && !o.noRoll) { c.translate(Math.sin(T0 * 2.6) * 34 * s, -15 * s); c.rotate((x > 270 ? -1.52 : 1.52) + Math.sin(T0 * 2.6 + 1.2) * .1); o.kick = Math.sin(T0 * 14) * 5; } else { c.scale(1 - .05 * sh, 1 - .12 * sh); c.rotate(Math.sin(T0 * 30) * .012 * sh); } c.translate(-x, -y); }
  const sk = o.skin || '#c98a5c', cl = o.cloth || '#c8443a', dir = o.dir || 1, hs = o.kid ? 1.18 : 1, bh = o.kid ? 62 : 92, bw = o.kid ? 30 : 36, hy = y - (bh + 22 * hs) * s;
  const arm = (side, ang) => { const sx = x + side * bw * .42 * s, sy = y - (bh - 12) * s, L = (o.kid ? 30 : 42) * s, ex = sx + Math.sin(ang) * L * side, ey = sy + Math.cos(ang) * L; strip(c, `M${sx} ${sy}L${ex} ${ey}`, 9 * s, o.sleeve || cl, { e: 2 }); paper(c, EL(ex, ey, 5.5 * s), sk, { e: 1 }); return [ex, ey]; };
  strip(c, `M${x - 9 * s} ${y - 14 * s}L${x - 9 * s + (o.kick || 0) * s} ${y}M${x + 9 * s} ${y - 14 * s}L${x + 9 * s - (o.kick || 0) * s} ${y}`, 8 * s, o.legs || '#4a3a5a', { e: 1 });
  const hB = arm(-dir, o.armB == null ? .25 : o.armB);
  const bd = o.robe ? `M${x - bw * .5 * s} ${y - bh * s}Q${x} ${y - (bh + 10) * s} ${x + bw * .5 * s} ${y - bh * s}L${x + bw * .85 * s} ${y - 4 * s}H${x - bw * .85 * s}Z` : `M${x - bw * .5 * s} ${y - bh * s}Q${x} ${y - (bh + 8) * s} ${x + bw * .5 * s} ${y - bh * s}L${x + bw * .62 * s} ${y - 12 * s}Q${x} ${y - 6 * s} ${x - bw * .62 * s} ${y - 12 * s}Z`;
  paper(c, bd, cl, { e: 4, box: [x - bw * s, y - bh * s, x + bw * s, y] });
  if (o.sari) { paper(c, `M${x - bw * .5 * s} ${y - bh * s}L${x + bw * .56 * s} ${y - bh * .45 * s}L${x + bw * .6 * s} ${y - 14 * s}L${x - bw * .2 * s} ${y - bh * .6 * s}Z`, o.sari, { e: 2 }); pen(c, `M${x - bw * .46 * s} ${y - (bh - 4) * s}L${x + bw * .56 * s} ${y - (bh * .45 - 4) * s}`, '#f2c14e', 2.2); }
  const hF = arm(dir, o.armF == null ? .25 : o.armF);
  paper(c, EL(x, hy, 20 * hs * s), sk, { e: 3, box: [x - 20 * s, hy - 20 * s, x + 20 * s, hy + 20 * s] });
  const hc = o.hair || '#2a1a22', R = 20 * hs * s;
  if (o.hairStyle === 'bun') { paper(c, EL(x - dir * 16 * s, hy - 12 * s, 10 * s), hc, { e: 2 }); paper(c, `M${x - R} ${hy - 2 * s}A${R} ${R} 0 0 1 ${x + R} ${hy - 2 * s}Q${x + dir * 4 * s} ${hy - 16 * s} ${x - R} ${hy - 2 * s}Z`, hc, { e: 2 }); }
  else if (o.hairStyle === 'pig') { paper(c, `M${x - R} ${hy}A${R} ${R} 0 0 1 ${x + R} ${hy}Q${x} ${hy - 18 * s} ${x - R} ${hy}Z`, hc, { e: 2 }); [-1, 1].forEach((d2) => paper(c, EL(x + d2 * (R + 4 * s), hy + 6 * s, 6 * s, 10 * s), hc, { e: 2 })); }
  else if (o.hairStyle === 'turban') { paper(c, `M${x - R * 1.1} ${hy - 4 * s}A${R * 1.1} ${R * 1.15} 0 0 1 ${x + R * 1.1} ${hy - 4 * s}Q${x} ${hy - 12 * s} ${x - R * 1.1} ${hy - 4 * s}Z`, o.turban || '#e8843a', { e: 3 }); pen(c, `M${x - R} ${hy - 12 * s}Q${x} ${hy - 28 * s} ${x + R} ${hy - 12 * s}`, 'rgba(90,30,10,.4)', 1.5); }
  else if (o.hairStyle === 'hood') { paper(c, `M${x - R * 1.25} ${hy + 14 * s}A${R * 1.25} ${R * 1.4} 0 0 1 ${x + R * 1.25} ${hy + 14 * s}L${x + R * .8} ${hy + 4 * s}A${R * .85} ${R * .9} 0 0 0 ${x - R * .8} ${hy + 4 * s}Z`, cl, { e: 3 }); }
  else paper(c, `M${x - R} ${hy}A${R} ${R} 0 0 1 ${x + R} ${hy}Q${x + dir * 6 * s} ${hy - 14 * s} ${x - R} ${hy}Z`, hc, { e: 2 });
  if (o.grey) pen(c, `M${x - R * .6} ${hy - R * .7}Q${x} ${hy - R} ${x + R * .6} ${hy - R * .7}`, '#e8e2d8', 2);
  const ex = x + dir * 3 * s; c.fillStyle = '#2a1418'; if (sh > .4) pen(c, `M${ex - 10 * s} ${hy + 1 * s}q${3 * s} ${4 * s} ${6 * s} 0M${ex + 4 * s} ${hy + 1 * s}q${3 * s} ${4 * s} ${6 * s} 0`, '#2a1418', 1.8 * s); else [-7, 7].forEach((dx) => { c.beginPath(); c.arc(ex + dx * s, hy + 2 * s, 2.3 * s, 0, 6.3); c.fill(); });
  c.fillStyle = `rgba(226,60,60,${.35 + .5 * sh})`; [-12, 12].forEach((dx) => { c.beginPath(); c.arc(ex + dx * s, hy + 8 * s, (4 + 3.5 * sh) * s, 0, 6.3); c.fill(); });
  if (sh > .75) for (let e2 = -1; e2 <= 1; e2 += 2) for (let i = 0; i < 4; i++) { const ph = ((window.TT || 0) * 2.2 + i / 4) % 1; paper(c, EL(ex + e2 * (7 + ph * 26) * s, hy + (2 - 30 * ph + 60 * ph * ph) * s, 3 * s), '#8fd0f0', { e: 1, noEdge: true }); }
  if (o.glasses) pen(c, `M${ex - 12 * s} ${hy + 2 * s}a${5 * s} ${5 * s} 0 1 0 ${10 * s} 0a${5 * s} ${5 * s} 0 1 0 ${-10 * s} 0M${ex + 2 * s} ${hy + 2 * s}a${5 * s} ${5 * s} 0 1 0 ${10 * s} 0a${5 * s} ${5 * s} 0 1 0 ${-10 * s} 0M${ex - 2 * s} ${hy + 2 * s}h${4 * s}`, '#1f2440', 1.6);
  if (sh > .4) { o = Object.assign({}, o, { mouth: 'shy', brow: false }); const dy = ((window.TT || 0) * 30 % 20) * s * .5; paper(c, `M${x + 24 * s} ${hy - 12 * s + dy}q${5 * s} ${8 * s} 0 ${11 * s}q${-5 * s} ${-3 * s} 0 ${-11 * s}Z`, '#bfe6f2', { e: 1, noEdge: true }); }
  if (o.mouth === 'shy') pen(c, `M${ex - 6 * s} ${hy + 12 * s}q${3 * s} ${-3 * s} ${6 * s} 0t${6 * s} 0`, '#7a2a2a', 1.8); else if (o.mouth === 'o') { c.fillStyle = '#7a2a2a'; c.beginPath(); c.ellipse(ex, hy + 11 * s, 3.4 * s, 4.4 * s, 0, 0, 6.3); c.fill(); } else if (o.mouth === 'flat') pen(c, `M${ex - 4 * s} ${hy + 11 * s}h${8 * s}`, '#7a2a2a', 1.8); else pen(c, `M${ex - 5 * s} ${hy + 9 * s}Q${ex} ${hy + 14 * s} ${ex + 5 * s} ${hy + 9 * s}`, '#7a2a2a', 1.8);
  if (o.bindi) { c.fillStyle = '#c8202a'; c.beginPath(); c.arc(ex, hy - 6 * s, 1.8 * s, 0, 6.3); c.fill(); }
  if (o.brow) pen(c, `M${ex - 11 * s} ${hy - 6 * s}l${7 * s} ${3 * s}M${ex + 11 * s} ${hy - 6 * s}l${-7 * s} ${3 * s}`, '#2a1418', 1.8);
  if (o.beard) paper(c, `M${x - R * .8} ${hy + 6 * s}Q${x} ${hy + R * 1.5} ${x + R * .8} ${hy + 6 * s}Q${x} ${hy + 14 * s} ${x - R * .8} ${hy + 6 * s}Z`, o.beard, { e: 1 });
  if (sh > 0) c.restore();
  return { hF, hB, head: [x, hy] };
}
// a bonnet macaque made of paper. pose: 'laugh' | 'clap' | 'point' | 'palm' | 'sit'; t animates
function monkey(c, x, y, s, o = {}) {
  const t = o.t || 0, pose = o.pose || 'sit', fur = o.fur || '#a9825a', dk = '#7a5a3c', face = '#e2b294', dir = o.dir || 1, bob = pose === 'laugh' ? Math.sin(t * 16) * 2.5 * s : 0;
  c.save(); c.translate(x, y + bob); if (pose === 'laugh' && o.roll) c.rotate(-1.2 * dir); c.translate(-x, -y);
  strip(c, `M${x - dir * 14 * s} ${y - 8 * s}C${x - dir * 44 * s} ${y - 4 * s},${x - dir * 50 * s} ${y - 50 * s},${x - dir * 34 * s} ${y - 62 * s}`, 5 * s, dk, { e: 2 }); // long tail
  paper(c, `M${x - 20 * s} ${y}Q${x - 26 * s} ${y - 46 * s} ${x} ${y - 50 * s}Q${x + 26 * s} ${y - 46 * s} ${x + 20 * s} ${y}Z`, fur, { e: 3, box: [x - 24 * s, y - 50 * s, x + 24 * s, y] });
  paper(c, EL(x, y - 20 * s, 11 * s, 16 * s), '#e6d2b0', { e: 0, noEdge: true });
  const hy = y - 62 * s; [-1, 1].forEach((d) => { paper(c, EL(x + d * 19 * s, hy - 1 * s, 6 * s), face, { e: 1 }); });
  paper(c, EL(x, hy, 19 * s, 18 * s), fur, { e: 3, box: [x - 19 * s, hy - 18 * s, x + 19 * s, hy + 18 * s] });
  paper(c, `M${x} ${hy - 9 * s}C${x - 16 * s} ${hy - 14 * s},${x - 16 * s} ${hy + 4 * s},${x - 9 * s} ${hy + 12 * s}Q${x} ${hy + 18 * s} ${x + 9 * s} ${hy + 12 * s}C${x + 16 * s} ${hy + 4 * s},${x + 16 * s} ${hy - 14 * s},${x} ${hy - 9 * s}Z`, face, { e: 1 });
  paper(c, `M${x - 17 * s} ${hy - 8 * s}Q${x - 8 * s} ${hy - 26 * s} ${x} ${hy - 13 * s}Q${x + 8 * s} ${hy - 26 * s} ${x + 17 * s} ${hy - 8 * s}Q${x} ${hy - 30 * s} ${x - 17 * s} ${hy - 8 * s}Z`, dk, { e: 1 }); // the bonnet: hair parted in the middle
  const happy = pose === 'laugh' || pose === 'clap';
  if (happy) pen(c, `M${x - 9 * s} ${hy - 1 * s}q${3 * s} ${-4 * s} ${6 * s} 0M${x + 3 * s} ${hy - 1 * s}q${3 * s} ${-4 * s} ${6 * s} 0`, '#2a1418', 1.8 * s + .6);
  else { c.fillStyle = '#2a1418'; [-6, 6].forEach((dx) => { c.beginPath(); c.arc(x + dx * s, hy - 1 * s, 2 * s, 0, 6.3); c.fill(); }); }
  c.fillStyle = '#5a2a22'; c.beginPath(); c.arc(x - 1.6 * s, hy + 5 * s, .9 * s, 0, 6.3); c.arc(x + 1.6 * s, hy + 5 * s, .9 * s, 0, 6.3); c.fill();
  if (pose === 'laugh') { c.fillStyle = '#6a1c22'; c.beginPath(); c.ellipse(x, hy + 11 * s, 6 * s, (3.5 + Math.abs(Math.sin(t * 16)) * 2) * s, 0, 0, 6.3); c.fill(); c.fillStyle = '#fff'; c.fillRect(x - 4 * s, hy + 8.4 * s, 8 * s, 1.8 * s); }
  else if (pose === 'palm') pen(c, `M${x - 4 * s} ${hy + 11 * s}q${4 * s} ${-3 * s} ${8 * s} 0`, '#5a2a22', 1.6); else pen(c, `M${x - 5 * s} ${hy + 9 * s}q${5 * s} ${5 * s} ${10 * s} 0`, '#5a2a22', 1.6);
  const A = (sx, sy, ex, ey) => { strip(c, `M${sx} ${sy}Q${(sx + ex) / 2 + (ey - sy) * .2} ${(sy + ey) / 2 + 8 * s} ${ex} ${ey}`, 6 * s, fur, { e: 2 }); paper(c, EL(ex, ey, 4.4 * s), face, { e: 1 }); };
  const shL = [x - 16 * s, y - 40 * s], shR = [x + 16 * s, y - 40 * s];
  if (pose === 'clap') { const k = Math.abs(Math.sin(t * 5)) * 7 * s; A(...shL, x - 2 * s - k, y - 30 * s); A(...shR, x + 2 * s + k, y - 30 * s); }
  else if (pose === 'laugh') { A(...shL, x - 8 * s, y - 16 * s); A(...shR, x + 8 * s, y - 16 * s); }
  else if (pose === 'point') { A(shL[0], shL[1], x - 10 * s, y - 14 * s); A(dir > 0 ? shR[0] : shL[0], shR[1], x + dir * 46 * s, y - 52 * s); }
  else if (pose === 'palm') { A(...shL, x - 14 * s, y - 12 * s); A(...shR, x + 4 * s, hy - 2 * s); }
  else { A(...shL, x - 14 * s, y - 10 * s); A(...shR, x + 14 * s, y - 10 * s); }
  c.restore();
}
// a paper speech tag with a pointer
function tag(c, x, y, lines, o = {}) { c.save(); c.font = `600 ${o.size || 21}px Mukta`; const w = Math.max(...lines.map((l) => c.measureText(l).width)) + 34, lh = (o.size || 21) + 6, h = lines.length * lh + 20, tx = o.tx == null ? x : o.tx, ty = o.ty == null ? y + h : o.ty;
  paper(c, RR(x - w / 2, y - h / 2, w, h, 14) + `M${x - 12} ${y + h / 2 - 2}L${tx} ${ty}L${x + 12} ${y + h / 2 - 2}Z`, o.col || '#fffaf0', { a: c.globalAlpha, e: 6, g: .06, box: [x - w / 2, y - h / 2, x + w / 2, y + h / 2] });
  c.fillStyle = o.ink || '#1f2440'; c.textAlign = 'center'; c.textBaseline = 'middle'; lines.forEach((l, i) => c.fillText(l, x, y - h / 2 + 10 + lh / 2 + i * lh)); c.restore(); }
// the open book: a page with a centre fold, lit from the top-left
function page(c, col, col2, foldY = 560) { c.fillStyle = '#2a1c3a'; c.fillRect(0, 0, W, H); paper(c, RR(14, 20, W - 28, foldY - 20, 10), col, { e: 0, g: .1, noEdge: true, box: [0, 0, W, foldY] }); paper(c, RR(14, foldY, W - 28, H - foldY - 20, 10), col2 || col, { e: 0, g: .22, noEdge: true, box: [0, foldY, W, H] });
  const g = c.createLinearGradient(0, foldY - 26, 0, foldY + 30); g.addColorStop(0, 'rgba(40,15,40,0)'); g.addColorStop(.48, 'rgba(40,15,40,.28)'); g.addColorStop(.52, 'rgba(255,250,235,.22)'); g.addColorStop(1, 'rgba(255,250,235,0)'); c.fillStyle = g; c.fillRect(14, foldY - 26, W - 28, 56); }
// finishing: warm key light, tilt-shift blur at top and bottom, vignette
function finish(c, cv) { const K = cv.width / W; c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  const s = document.createElement('canvas'); s.width = cv.width; s.height = cv.height; const g = s.getContext('2d'); g.filter = `blur(${5 * K}px)`; g.drawImage(cv, 0, 0); g.filter = 'none'; g.globalCompositeOperation = 'destination-in'; const m = g.createLinearGradient(0, 0, 0, cv.height); m.addColorStop(0, 'rgba(0,0,0,1)'); m.addColorStop(.2, 'rgba(0,0,0,0)'); m.addColorStop(.82, 'rgba(0,0,0,0)'); m.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = m; g.fillRect(0, 0, cv.width, cv.height); c.drawImage(s, 0, 0);
  c.setTransform(K, 0, 0, K, 0, 0); c.globalCompositeOperation = 'soft-light'; const l = c.createRadialGradient(120, 160, 40, 270, 480, 760); l.addColorStop(0, 'rgba(255,225,160,.75)'); l.addColorStop(.5, 'rgba(255,200,150,.1)'); l.addColorStop(1, 'rgba(30,10,70,.7)'); c.fillStyle = l; c.fillRect(0, 0, W, H);
  c.globalCompositeOperation = 'source-over'; const v = c.createRadialGradient(270, 480, 300, 270, 480, 720); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(20,6,30,.6)'); c.fillStyle = v; c.fillRect(0, 0, W, H); c.restore(); }
window.SC = {};
