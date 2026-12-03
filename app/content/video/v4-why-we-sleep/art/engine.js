// DeepKids "Why do we sleep?" - tiny ink-and-light engine (canvas 2D, deterministic: same t -> same frame)
var W = 540, H = 960;
const INK = '#f3e9d2', CYAN = '#9fe3f2', WARM = '#ffd9a0';
function rng(a) { return function () { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = (x) => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const seg = (t, a, b) => ease((t - a) / (b - a)); // 0..1 between a and b
const mix = (a, b, k) => a + (b - a) * k;

const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
svg.setAttribute('style', 'position:absolute;width:0;height:0');
const mp = document.createElementNS('http://www.w3.org/2000/svg', 'path');
svg.appendChild(mp); document.documentElement.appendChild(svg);
const PC = {};
function P(d) { if (!PC[d]) { mp.setAttribute('d', d); PC[d] = { p: new Path2D(d), len: mp.getTotalLength() || 100 }; } return PC[d]; }

// ink line that can draw itself (p 0..1), double-stroked, with a soft glow
function ink(c, d, o = {}) {
  const col = o.col || INK, w = o.w || 1.4, p = Math.min(o.p == null ? 1 : o.p, E.drawT == null ? 1 : clamp((E.drawT - ((o.seed || 0) % 7) * .06) / 1.2)), q = P(d), r = rng(o.seed || 7);
  if (p <= 0) return;
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  c.shadowColor = o.gcol || col; c.shadowBlur = o.glow == null ? 1.5 : o.glow;
  for (let i = 0; i < (o.pass || 2); i++) {
    c.save(); c.translate((r() - .5) * 1.6, (r() - .5) * 1.6);
    c.globalAlpha = (o.alpha == null ? 1 : o.alpha) * (i ? .5 : 1); c.lineWidth = w * (i ? .55 : 1); c.strokeStyle = col;
    if (p < 1) c.setLineDash([q.len * p, q.len * 2 + 10]); else c.setLineDash([]);
    c.stroke(q.p); c.restore();
  }
  c.restore();
}
const BR = [0, 1, 2].map((k) => { const b = document.createElement('canvas'); b.width = b.height = 400; const g = b.getContext('2d'), r = rng(50 + k), A = -.5 + k * .45;
  g.lineCap = 'round'; for (let i = 0; i < 900; i++) { const x = r() * 400, y = r() * 400, L = 14 + r() * 60, a = A + (r() - .5) * .5, lt = r() < .5;
    g.strokeStyle = lt ? 'rgba(255,248,230,' + (.08 + r() * .22) + ')' : 'rgba(10,6,30,' + (.08 + r() * .2) + ')'; g.lineWidth = 1.5 + r() * 7;
    g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * L * .5 + (r() - .5) * 6, y + Math.sin(a) * L * .5 + (r() - .5) * 6, x + Math.cos(a) * L, y + Math.sin(a) * L); g.stroke(); }
  for (let i = 0; i < 2500; i++) { g.fillStyle = r() < .5 ? 'rgba(255,255,255,.18)' : 'rgba(0,0,0,.18)'; g.fillRect(r() * 400, r() * 400, 1 + r() * 2, 1); } return b; });
function wash(c, d, fill, o = {}) {
  const q = P(d), fade = E.drawT == null ? 1 : clamp((E.drawT - .5 - ((o.seed || 0) % 5) * .12) / 1.1);
  if (fade <= 0) return;
  c.save(); if (o.blur) c.filter = 'blur(' + o.blur + 'px)';
  c.globalAlpha = (o.alpha == null ? 1 : o.alpha) * fade; c.globalCompositeOperation = o.comp || 'source-over'; c.fillStyle = fill; c.fill(q.p);
  if (o.tex !== false && !o.comp && !o.blur) { c.clip(q.p); c.globalCompositeOperation = 'overlay'; c.globalAlpha = (o.texA || .55) * fade; const b = BR[(o.seed || d.length) % 3]; const px = (d.length * 37) % 400; c.drawImage(b, -px, -px, 800, 800); c.drawImage(b, 800 - px, -px, 800, 800); c.drawImage(b, -px, 800 - px, 800, 800); c.drawImage(b, 800 - px, 800 - px, 800, 800); }
  c.restore();
}
const scratch = document.createElement('canvas'); scratch.width = W * 2; scratch.height = H * 2;
// pen hatching inside a shape, fading out along a direction (shadow side)
function hatch(c, d, o = {}) {
  const s = scratch.getContext('2d'), q = P(d), ang = o.ang == null ? .9 : o.ang, gap = o.gap || 4, r = rng(o.seed || 3);
  s.setTransform(1, 0, 0, 1, 0, 0); s.clearRect(0, 0, scratch.width, scratch.height); s.setTransform(2, 0, 0, 2, 0, 0);
  s.strokeStyle = o.col || INK; s.lineWidth = o.w || .7; s.lineCap = 'round';
  const L = 1300; s.save(); s.translate(W / 2, H / 2); s.rotate(ang);
  for (let y = -L; y < L; y += gap) { s.beginPath(); s.moveTo(-L, y + r() * 1.2); s.lineTo(L, y + r() * 1.2); s.stroke(); }
  s.restore();
  if (o.fade) { const g = s.createLinearGradient(o.fade[0], o.fade[1], o.fade[2], o.fade[3]); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)'); s.globalCompositeOperation = 'destination-in'; s.fillStyle = g; s.fillRect(0, 0, W, H); s.globalCompositeOperation = 'source-over'; }
  c.save(); c.clip(q.p); c.globalAlpha = o.alpha == null ? .6 : o.alpha; c.drawImage(scratch, 0, 0, W, H); c.restore();
}
function glow(c, x, y, r, col, a = 1, comp = 'lighter') {
  const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col.replace('A', a)); g.addColorStop(1, col.replace('A', 0));
  c.save(); c.globalCompositeOperation = comp; c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
function lin(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([k, col]) => g.addColorStop(k, col)); return g; }
function rad(c, x, y, r0, r1, stops) { const g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([k, col]) => g.addColorStop(k, col)); return g; }
// volumetric beam: wedge from origin, angles a0..a1 (rad), length L
function beam(c, ox, oy, a0, a1, L, col, alpha, comp = 'lighter', blur = 6) {
  c.save(); c.globalCompositeOperation = comp; c.filter = 'blur(' + blur + 'px)';
  const g = c.createRadialGradient(ox, oy, 0, ox, oy, L); g.addColorStop(0, col.replace('A', alpha)); g.addColorStop(1, col.replace('A', 0));
  c.fillStyle = g; c.beginPath(); c.moveTo(ox, oy); c.lineTo(ox + Math.cos(a0) * L, oy + Math.sin(a0) * L); c.lineTo(ox + Math.cos(a1) * L, oy + Math.sin(a1) * L); c.closePath(); c.fill(); c.restore();
}
// drifting particles / dust / bokeh. depth 0..1 (1 = near, big and blurred)
function motes(c, t, o) {
  const r = rng(o.seed || 1), n = o.n || 60; c.save(); c.globalCompositeOperation = o.comp || 'lighter';
  for (let i = 0; i < n; i++) {
    const z = r(), x0 = r() * W, y0 = r() * H, sp = (o.speed || 6) * (.4 + z), ph = r() * 6.28;
    let x = (x0 + Math.sin(t * .4 + ph) * 14 * z + (o.vx || 0) * t * (.3 + z) + W * 4) % W, y = (y0 + (o.vy || -6) * t * (.3 + z) + H * 8) % H;
    if (o.box && (x < o.box[0] || x > o.box[2] || y < o.box[1] || y > o.box[3])) continue;
    const rad = (o.size || 1.2) * (.5 + z * 2.2), a = (o.alpha || .6) * (.3 + z * .7) * (.6 + .4 * Math.sin(t * 1.3 + ph));
    c.globalAlpha = a; if (z > .75) c.filter = 'blur(' + (z * 3) + 'px)'; else c.filter = 'none';
    c.fillStyle = o.col || '#ffe9c0'; c.beginPath(); c.arc(x, y, rad, 0, 6.283); c.fill();
  }
  c.restore();
}
const noise = (() => { const n = document.createElement('canvas'); n.width = n.height = 256; const g = n.getContext('2d'), im = g.createImageData(256, 256), r = rng(99); for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); return n; })();
// finishing: bloom, paper grain, vignette, film grade. k = scene overrides
function post(c, cv, t, o = {}) {
  const s = scratch.getContext('2d'); s.setTransform(1, 0, 0, 1, 0, 0); s.clearRect(0, 0, scratch.width, scratch.height);
  s.filter = 'blur(10px)'; s.drawImage(cv, 0, 0, cv.width, cv.height, 0, 0, scratch.width, scratch.height); s.filter = 'none';
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'lighter'; c.globalAlpha = o.bloom == null ? .38 : o.bloom; c.drawImage(scratch, 0, 0, cv.width, cv.height); c.restore();
  c.save(); const k = cv.width / W; c.setTransform(k, 0, 0, k, 0, 0);
  // paper grain (overlay-ish)
  c.globalCompositeOperation = 'overlay'; c.globalAlpha = o.grain == null ? .16 : o.grain;
  const ox = Math.floor(t * 24) % 7 * 37, oy = Math.floor(t * 24) % 5 * 53;
  for (let x = -256 + ox % 256; x < W; x += 256) for (let y = -256 + oy % 256; y < H; y += 256) c.drawImage(noise, x, y);
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  const v = c.createRadialGradient(W / 2, H / 2, H * .28, W / 2, H / 2, H * .72); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(3,3,12,' + (o.vig == null ? .62 : o.vig) + ')');
  c.fillStyle = v; c.fillRect(0, 0, W, H); c.restore();
}
// soft cinematic caption (hand-lettered)
function cap(c, text, x, y, o = {}) {
  c.save(); c.font = (o.size || 17) + 'px ' + (o.font || 'Caveat'); c.fillStyle = o.col || '#f6ecd6'; c.globalAlpha = o.a == null ? 1 : o.a; c.textAlign = o.align || 'center';
  c.shadowColor = o.sh || 'rgba(0,0,0,.8)'; c.shadowBlur = 6; (o.lines || [text]).forEach((l, i) => c.fillText(l, x, y + i * (o.lh || 21))); c.restore();
}
function flame(c, x, y, s, t, o = {}) {
  const f = Math.sin(t * 9) * .5 + Math.sin(t * 15.3 + 1) * .3, sw = f * 2.2 * s;
  const body = `M${x} ${y + 14 * s} C${x - 11 * s} ${y + 6 * s},${x - 8 * s} ${y - 14 * s},${x + sw} ${y - 40 * s - f * 3 * s} C${x + 8 * s} ${y - 14 * s},${x + 11 * s} ${y + 6 * s},${x} ${y + 14 * s}Z`;
  wash(c, body, rad(c, x, y, 0, 26 * s, [[0, '#fff6d8'], [.45, '#ffc260'], [1, 'rgba(255,110,20,.0)']]), { blur: 1.5 * s, comp: 'lighter' });
  wash(c, `M${x} ${y + 12 * s} C${x - 5 * s} ${y + 6 * s},${x - 3 * s} ${y - 6 * s},${x + sw * .6} ${y - 18 * s} C${x + 4 * s} ${y - 6 * s},${x + 5 * s} ${y + 6 * s},${x} ${y + 12 * s}Z`, '#fffbea', { blur: 1 * s, comp: 'lighter', alpha: .95 });
  glow(c, x, y - 10 * s, (o.r || 90) * s, 'rgba(255,170,70,A)', o.a == null ? .55 : o.a);
}
window.E = { W, H, INK, CYAN, WARM, rng, clamp, ease, seg, mix, P, ink, wash, hatch, glow, lin, rad, beam, motes, post, cap, flame };
window.SCENES = {};
