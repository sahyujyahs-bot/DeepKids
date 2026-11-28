// DNA world scenes for the reel: everything is a function of time. Panel coordinates are 540 x 960 (drawn at 2x).
const ez = (x) => x * x * (3 - 2 * x), cl = (x) => Math.min(1, Math.max(0, x)), sm = (a, b, x) => ez(cl((x - a) / (b - a))), mix = (a, b, k) => a + (b - a) * k;
const lp2 = (p, q, k) => [mix(p[0], q[0], k), mix(p[1], q[1], k)];
const T = (x, y, t, sz = 28, a = 'middle', c = '#fff') => `<text x="${x}" y="${y}" font-family="Mukta,Arial,sans-serif" font-weight="700" font-size="${sz}" fill="${c}" text-anchor="${a}">${t}</text>`;
const ribbon = (d, w, c, extra = '') => `<path d="${d}" fill="none" stroke="${INK}" stroke-width="${w + 10}" stroke-linecap="round" stroke-linejoin="round" ${extra}/><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${extra}/>`;
const poly = (pts) => 'M' + pts.map((p) => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' L');
const bead = (x, y, r, c) => circ(x, y, r, c, 5) + circ(x - r * 0.3, y - r * 0.3, r * 0.25, '#fff', 0, 'opacity=".6"');
const eyesBlob = (x, y) => circ(x - 16, y - 6, 10, '#fff', 4) + circ(x + 16, y - 6, 10, '#fff', 4) + circ(x - 14, y - 4, 4.5, INK, 0) + circ(x + 18, y - 4, 4.5, INK, 0);
const sparkle = (x, y, r = 22) => `<path d="M${x} ${y - r} L${x + r * .3} ${y - r * .3} L${x + r} ${y} L${x + r * .3} ${y + r * .3} L${x} ${y + r} L${x - r * .3} ${y + r * .3} L${x - r} ${y} L${x - r * .3} ${y - r * .3} Z" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
const enzyme = (x, y, c = '#8E6BE0') => `<ellipse cx="${x}" cy="${y}" rx="86" ry="58" fill="${c}" ${ST(7)}/>` + eyesBlob(x, y) + path(`M${x - 18} ${y + 16} q18 14 36 0`, 'none', 5);
const AC = { A: '#FFE17A', T: '#7FE3D6', C: '#FF8FA3', G: '#B9A6FF' }, LET = ['A', 'T', 'C', 'G'];
const LAM = 300, CX = 270;
const amp = (y, open) => 90 + open * Math.sin(Math.PI * cl((y - 260) / 340));
const strandX = (y, side, open) => { const a = amp(y, open), s = Math.sin((y / LAM) * 6.283), xa = CX + a * s, xb = CX - a * s; return side < 0 ? Math.min(xa, xb) : Math.max(xa, xb); };
const strandCol = (y, side, open) => { const a = amp(y, open), s = Math.sin((y / LAM) * 6.283), xa = CX + a * s, xb = CX - a * s; return (side < 0 ? xa < xb : xa > xb) ? '#FF5C7A' : '#3ED3C6'; };
const strandAng = (y, side, open) => Math.atan2(10, strandX(y + 5, side, open) - strandX(y - 5, side, open)) * 180 / Math.PI;
function helix(open) {
  let sa = [], sb = [], r = '';
  for (let y = 0; y <= 960; y += 16) { const a = amp(y, open), ph = (y / LAM) * 6.283; sa.push([CX + a * Math.sin(ph), y]); sb.push([CX - a * Math.sin(ph), y]); }
  let k = 0;
  for (let y = 30; y <= 940; y += 60, k++) {
    const a = amp(y, open), ph = (y / LAM) * 6.283, xa = CX + a * Math.sin(ph), xb = CX - a * Math.sin(ph), inb = y > 260 && y < 600 && open > 8;
    const to = (x) => (inb ? x + (CX - x) * 0.32 : CX);
    r += ribbon(`M${xa} ${y} L${to(xa)} ${y}`, 18, AC[LET[k % 4]]) + ribbon(`M${xb} ${y} L${to(xb)} ${y}`, 18, AC[LET[(k + 2) % 4]]);
  }
  return r + ribbon(poly(sa), 26, '#FF5C7A') + ribbon(poly(sb), 26, '#3ED3C6');
}
const bgPanel = () => `<rect x="-400" y="-700" width="1340" height="2500" fill="url(#sky)"/>` + [...Array(26)].map((_, i) => circ(-200 + ((i * 97) % 900), -300 + ((i * 211) % 1500), 3 + (i % 4), '#FFE9A0', 0, 'opacity=".7"')).join('');
// characters in profile: mom on the left faces right, daughter on the right faces left
const AN = { m: { x: 90, y: 1010, s: 0.78, f: 1, k: 'mom' }, g: { x: 450, y: 1020, s: 0.95, f: -1, k: 'girl' } };
const GR = (wa, w, c) => ({ wa, w, c });
function Pch(who, near, far, hn, hf, mood, o = {}) {
  const c = AN[who], mir = (h) => (h && typeof h === 'object' ? { ...h, wa: c.f === 1 ? h.wa : 180 - h.wa } : h);
  const cv = (p) => p && [((p[0] - c.x) / c.s) * c.f, (p[1] - c.y) / c.s];
  const body = sideBody(c.k, { L: cv(near), R: cv(far), hl: mir(hn), hr: mir(hf), bend: 24 }, mood, {});
  return `<g transform="translate(${c.x} ${c.y - (o.jump || 0)}) scale(${c.f * c.s} ${c.s})">${at(0, 0, 1, o.lean || 0, body)}</g>`;
}
const SHY = 230;
const REST = { m: [[150, 900], [165, 915]], g: [[390, 905], [375, 915]] };
// ---- scene A: DNA unzips (12-15) and RNA is copied (15-18) ----
function sceneA(t, br) {
  const tb = t - 12, open = 95 * sm(0.9, 2.6, tb), ey = mix(-60, 430, sm(-0.8, 1.2, tb));
  let s = bgPanel();
  const rnaP = sm(15, 17.4, t);
  s += `<g transform="translate(0 ${SHY})"><g filter="url(#trip)">` + helix(open);
  if (rnaP > 0) {
    const d = 'M200 600 Q190 520 200 440 Q215 380 300 380 Q380 380 400 470 Q410 540 380 590';
    s += ribbon(d, 24, COL.turmeric, `pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1 - rnaP}"`);
    s += ['U', 'A', 'G', 'C', 'A'].map((c, i) => (rnaP > i / 6 + 0.1 ? T(206 + (i % 2 ? 10 : 0), 560 - i * 30, c, 26, 'middle', INK) : '')).join('');
  }
  s += `</g>` + enzyme(270 + (rnaP > 0 ? Math.sin(t * 3) * 6 : 0), ey + (rnaP > 0 ? -rnaP * 40 : 0)) + `</g>`;
  s += T(270, 70, t < 15 ? '1. DNA unzips' : '2. RNA is copied', 30);
  // mom reaches, grips her strand and pulls; girl does the same on the other side. Later mom holds the RNA.
  const gm = sm(0.4, 1.6, tb), gg = sm(0.6, 1.8, tb), toRNA = sm(14.8, 15.6, t);
  const mN = lp2(lp2(REST.m[0], [strandX(560, -1, open), 560 + SHY], gm), [198, 520 + SHY], toRNA), mF = lp2(lp2(REST.m[1], [strandX(480, -1, open), 480 + SHY], gm), [200, 470 + SHY], toRNA);
  const gN = lp2(lp2(REST.g[0], [strandX(580, 1, open), 580 + SHY], gg), [384, 585 + SHY], toRNA), gF = lp2(lp2(REST.g[1], [strandX(510, 1, open), 510 + SHY], gg), [392, 540 + SHY], toRNA);
  const gripM = tb > 1.2, gripG = tb > 1.4;
  const rod = (c1, c2, wa1, wa2, w) => (t < 15.4 ? [GR(wa1, 26, c1), GR(wa2, 26, c2)] : [GR(90, 24, COL.turmeric), GR(90, 24, COL.turmeric)]);
  const rm = rod(strandCol(560, -1, open), strandCol(480, -1, open), strandAng(560, -1, open), strandAng(480, -1, open)), rg = rod(strandCol(580, 1, open), strandCol(510, 1, open), strandAng(580, 1, open), strandAng(510, 1, open));
  s += Pch('m', mN, mF, gripM ? rm[0] : 'open', gripM ? rm[1] : 'open', 'pumped', { lean: 3 + Math.sin(t * 2) });
  s += Pch('g', gN, gF, gripG ? rg[0] : 'open', gripG ? rg[1] : 'open', t < 15 ? 'surprise' : 'laugh', { lean: Math.sin(t * 2.3) });
  return s;
}
// ---- scene B: the ribosome reads the RNA (17.6-20.6) ----
function sceneB(t) {
  const tb = t - 17.6, shift = mix(-30, 40, cl(tb / 3)), rs = sm(0, 0.7, tb);
  let s = bgPanel() + T(270, 70, '3. the ribosome reads it', 30);
  s += `<g transform="translate(0 ${SHY})"><g filter="url(#trip)">`;
  s += `<g transform="translate(${shift} 0)">` + ribbon('M-120 540 Q20 500 100 540 T300 530 T520 520 T700 530', 22, COL.turmeric) + ['AUG', 'GCU', 'UUC', 'GAA', 'CCA', 'UAA'].map((c, i) => T(-60 + i * 120, 500 + (i % 2 ? 10 : 0), c, 26)).join('') + `</g>`;
  s += `<g transform="translate(270 ${470 + 40 * (1 - rs)}) scale(${0.4 + 0.6 * rs}) translate(-270 -470)"><ellipse cx="270" cy="470" rx="130" ry="78" fill="${COL.teal}" ${ST(8)}/><ellipse cx="270" cy="578" rx="105" ry="48" fill="#FF8FA3" ${ST(8)}/>${eyesBlob(270, 470)}</g>`;
  const cols = ['#FFE17A', '#7FE3D6', '#FF8FA3', '#B9A6FF', '#FFB36B'], n = Math.floor(sm(0.9, 3, tb) * 5.2);
  const cp = [[270, 380], [262, 330], [270, 280], [300, 235], [300, 185]];
  s += n > 1 ? ribbon(poly(cp.slice(0, n)), 14, '#fff') : '';
  s += cp.slice(0, n).map((p, i) => bead(p[0], p[1], 20, cols[i])).join('') + `</g></g>`;
  // daughter carries a bead to the ribosome, mom feeds the RNA
  const k = sm(0.2, 1.6, tb), bp = lp2([352, 822], [292, 790], k);
  if (tb < 1.7) s += bead(bp[0], bp[1], 24, '#7FE3D6');
  s += Pch('m', [150 + shift * 0.5, 745], [185 + shift * 0.5, 758], GR(5, 22, COL.turmeric), GR(5, 22, COL.turmeric), 'pumped', { lean: 3 });
  s += Pch('g', tb < 1.7 ? lp2([352, 822], [300, 790], k) : [330, 800], tb < 1.7 ? [300, 790] : [320, 815], tb < 1.7 ? GR(0, 44, '#7FE3D6') : 'open', 'open', 'smile', { lean: Math.sin(t * 2) });
  return s;
}
// ---- scene C: the protein chain grows (20.6-24) and scene D folds (23.8-27) ----
const chainPts = (n) => [...Array(n)].map((_, i) => [270 + Math.sin(i * 0.9) * (30 + i * 7), 740 - i * 40]);
function resample(pts, N) {
  const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return [...Array(N)].map((_, j) => { const d = (L[L.length - 1] * j) / (N - 1); let i = 1; while (i < L.length - 1 && L[i] < d) i++; const k = (d - L[i - 1]) / ((L[i] - L[i - 1]) || 1); return lp2(pts[i - 1], pts[i], k); });
}
const FOLD = (() => { const segs = [[[170, 560], [110, 440], [200, 400]], [[200, 400], [260, 380], [220, 310]], [[220, 310], [190, 240], [280, 220]], [[280, 220], [380, 210], [360, 300]], [[360, 300], [340, 380], [400, 400]], [[400, 400], [470, 440], [400, 520]], [[400, 520], [330, 580], [270, 520]], [[270, 520], [220, 470], [290, 440]]]; const out = []; segs.forEach(([a, b, c]) => { for (let i = 0; i < 12; i++) { const u = i / 12, v = 1 - u; out.push([v * v * a[0] + 2 * u * v * b[0] + u * u * c[0], v * v * a[1] + 2 * u * v * b[1] + u * u * c[1] + SHY]); } }); return out; })();
function sceneC(t) {
  const tb = t - 20.6, n = Math.max(2, Math.floor(2 + 14 * sm(0, 2.6, tb))), pts = chainPts(n), cols = ['#FFE17A', '#7FE3D6', '#FF8FA3', '#B9A6FF', '#FFB36B'];
  let s = bgPanel() + T(270, 70, '4. the protein chain grows', 30) + `<g filter="url(#trip)">` + `<ellipse cx="270" cy="800" rx="120" ry="70" fill="${COL.teal}" ${ST(8)}/><ellipse cx="270" cy="890" rx="95" ry="40" fill="#FF8FA3" ${ST(8)}/>${eyesBlob(270, 800)}`;
  s += ribbon(poly(pts), 10, '#fff') + pts.map((p, i) => bead(p[0], p[1], 19, cols[i % 5])).join('') + `</g>`;
  const ca = (i) => Math.atan2(pts[Math.min(i + 1, n - 1)][1] - pts[Math.max(i - 1, 0)][1], pts[Math.min(i + 1, n - 1)][0] - pts[Math.max(i - 1, 0)][0]) * 180 / Math.PI;
  const pull = Math.sin(tb * 5) * 6, g1 = Math.min(3, n - 1), g2 = Math.min(4, n - 1), h1 = Math.min(1, n - 1), h2 = Math.min(2, n - 1);
  s += Pch('m', [pts[g1][0], pts[g1][1] + pull], [pts[g2][0], pts[g2][1] + pull], GR(ca(g1), 12, '#fff'), GR(ca(g2), 12, '#fff'), 'laugh', { lean: -2 + pull * 0.3 });
  s += Pch('g', [pts[h1][0], pts[h1][1] + pull], [pts[h2][0], pts[h2][1] + pull], GR(ca(h1), 12, '#fff'), GR(ca(h2), 12, '#fff'), 'laugh', { lean: 2 - pull * 0.3 });
  return s;
}
function sceneD(t) {
  const tb = t - 23.8, mk = sm(0.5, 2.7, tb), cols = ['#FFE17A', '#7FE3D6', '#FF8FA3', '#B9A6FF', '#FFB36B'];
  let s = bgPanel() + T(270, 70, '5. it folds into a protein', 30);
  const chain = resample(chainPts(16).map((p) => [p[0], p[1]]), FOLD.length), now = chain.map((p, i) => lp2(p, FOLD[i], mk));
  s += `<circle cx="270" cy="620" r="${260 * sm(1.6, 3, tb)}" fill="url(#sunGlow)"/><g filter="url(#trip)">`;
  const seg = (a, b, c) => ribbon(poly(now.slice(a, b)), 34, c);
  s += mk < 0.6 ? ribbon(poly(now), 10, '#fff') + now.filter((_, i) => i % 6 === 0).map((p, i) => bead(p[0], p[1], 19, cols[i % 5])).join('') : seg(0, 96, COL.indigo) + seg(10, 30, '#FF5C7A') + seg(46, 62, COL.teal) + seg(66, 84, COL.turmeric);
  s += `</g>`;
  if (tb > 2.2) s += sparkle(110, 420) + sparkle(440, 430) + sparkle(270, 330 + Math.sin(t * 4) * 6, 18);
  const cr = sm(0.3, 1.3, tb);
  const mN = lp2(chainPts(16)[3], [228, 808], cr), mF = lp2(chainPts(16)[4], [250, 818], cr), gN = lp2(chainPts(16)[1], [338, 812], cr), gF = lp2(chainPts(16)[2], [318, 822], cr);
  s += Pch('m', mN, mF, cr < 0.5 ? GR(0, 12, '#fff') : 'open', cr < 0.5 ? GR(0, 12, '#fff') : 'open', 'awe', { lean: 3 });
  s += Pch('g', gN, gF, cr < 0.5 ? GR(0, 12, '#fff') : 'open', cr < 0.5 ? GR(0, 12, '#fff') : 'open', 'awe', { lean: Math.sin(t * 2) });
  return s;
}
