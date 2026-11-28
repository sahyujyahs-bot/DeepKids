// Reel stage 2 (27 s to 73 s): boat, giant numbers, chemistry, IAm, wake-up. Everything is a function of time.
function side(k, x, y, s, f, near, far, hn, hf, mood, o = {}) {
  const hy = k === 'girl' ? -143 : -230, b = (o.bend || 0) * Math.PI / 180, cs = Math.cos(b), sn = Math.sin(b);
  const mir = (h) => (h && typeof h === 'object' ? { ...h, wa: f === 1 ? h.wa : 180 - h.wa } : h);
  const cv = (p) => { if (!p) return p; const lx = ((p[0] - x) / s) * f, ly = (p[1] - y + (o.jump || 0)) / s - hy; return [lx * cs + ly * sn, -lx * sn + ly * cs + hy]; };
  const body = sideBody(k, { L: cv(near), R: cv(far), hl: mir(hn), hr: mir(hf), bend: 24 }, mood, { bendDeg: o.bend || 0 });
  return `<g transform="translate(${x} ${y - (o.jump || 0)}) scale(${f * s} ${s * (o.squash || 1)})">${at(0, 0, 1, o.lean || 0, body)}</g>`;
}
// keyframe track: keys {t, n, f, hn, hf, bend, lean, squash, mood}; hands switch as they arrive
function track(keys, t) {
  if (t <= keys[0].t) return { ...keys[0], bend: keys[0].bend || 0, lean: keys[0].lean || 0, squash: keys[0].squash || 1 };
  for (let i = 1; i < keys.length; i++) if (t <= keys[i].t) {
    const a = keys[i - 1], b = keys[i], k = ez(cl((t - a.t) / (b.t - a.t))), g = (u) => u || 0;
    return { n: lp2(a.n, b.n, k), f: lp2(a.f, b.f, k), hn: k > 0.85 ? b.hn : a.hn, hf: k > 0.85 ? b.hf : a.hf, bend: mix(g(a.bend), g(b.bend), k), lean: mix(g(a.lean), g(b.lean), k), squash: mix(a.squash || 1, b.squash || 1, k), mood: k > 0.5 ? b.mood : a.mood, jump: mix(g(a.jump), g(b.jump), k) };
  }
  const l = keys[keys.length - 1]; return { ...l, bend: l.bend || 0, lean: l.lean || 0, squash: l.squash || 1 };
}
const numGlyph = (t, x, y, sz, col, dark, rot = 0) => { let s = ''; for (let i = 10; i > 0; i--) s += `<text x="${x + i * 1.4}" y="${y + i * 1.4}" font-family="Rozha One,Georgia,serif" font-size="${sz}" fill="${dark}" stroke="${INK}" stroke-width="3" text-anchor="middle">${t}</text>`; return `<g transform="rotate(${rot} ${x} ${y})">${s}<text x="${x}" y="${y}" font-family="Rozha One,Georgia,serif" font-size="${sz}" fill="${col}" stroke="${INK}" stroke-width="5" text-anchor="middle">${t}</text></g>`; };
const NC = { 7: [COL.turmeric, '#B97A0E'], 3: [COL.teal, '#0A6662'], '+': [COL.red, '#8E1F18'], 10: [COL.indigo, '#3A2F85'] };
const NUM = (k, x, y, sz, rot) => numGlyph(k, x, y, sz, NC[k][0], NC[k][1], rot);
const dusk = () => `<rect x="-400" y="-700" width="1340" height="2500" fill="url(#dusk)"/>`;
// ---- boat (29-38): relative motion, the tree slides backwards ----
function sceneBoat(t) {
  const tb = Math.max(0, t - 29), bob = Math.sin(t * 1.7) * 5, spd = 46;
  let s = dusk() + [...Array(14)].map((_, i) => circ(-100 + ((i * 97) % 740), 20 + ((i * 53) % 300), 3 + (i % 3), '#FFE9A0', 0, 'opacity=".7"')).join('') + circ(430, 190, 70, '#FFE9A0', 0, 'opacity=".9"');
  s += `<g filter="url(#trip)"><path d="M-400 520 Q-100 480 270 520 T940 500 V1500 H-400 Z" fill="#3ED3C6"/>`;
  for (let i = 0; i < 7; i++) s += `<path d="M${-420 - ((tb * 60 + i * 90) % 360)} ${570 + i * 55} q90 -24 180 0 t180 0 t180 0 t180 0 t180 0 t180 0" fill="none" stroke="#fff" stroke-width="6" opacity=".5" transform="translate(${((tb * 70 + i * 130) % 360) * -1 + 360} 0)"/>`;
  const tree = (x) => `<g transform="translate(${x} 0)">` + path('M-120 470 Q-20 430 90 470 L90 540 L-120 540 Z', '#6AA84F', 7) + rect(-22, 330, 26, 150, 6, '#7A4A2A', 6) + circ(-10, 300, 70, '#3C8A3F', 7) + circ(-50, 330, 44, '#4FA14A', 6) + circ(30, 334, 44, '#4FA14A', 6) + `</g>`;
  const tx = (base) => ((base - spd * tb) % 760 + 760) % 760 - 160;
  s += tree(tx(90)) + tree(tx(470)) + `</g>`;
  // the boat bobs; both of them row, hands tracing a circle, oars pivoting at the side of the boat
  const w = tb * 3.2, boatY = 840 + bob;
  const oar = (px, ph, who, y0, sc, kind) => {
    const py = boatY - 4, H = [px + 24 + 34 * Math.cos(w + ph), py - 50 + 16 * Math.sin(w + ph)], E = [px + (px - H[0]) * 1.8, py + (py - H[1]) * 1.8 + 40];
    const wa = Math.atan2(py - H[1], px - H[0]) * 180 / Math.PI;
    return { H, wa, svg: ribbon(`M${H[0]} ${H[1]} L${E[0]} ${E[1]}`, 9, '#8A5528') + `<ellipse cx="${E[0]}" cy="${E[1]}" rx="30" ry="12" fill="#B9783E" stroke="${INK}" stroke-width="6" transform="rotate(${wa} ${E[0]} ${E[1]})"/>` };
  };
  const o1 = oar(215, 0, 'm', 0, 0, 0), o2 = oar(345, 0.7, 'g', 0, 0, 0);
  const point = tb > 6, look = tb > 6.4;
  s += side('mom', 175, 955 + bob, 0.68, 1, o1.H, [o1.H[0] - 16, o1.H[1] - 6], GR(o1.wa, 12, '#8A5528'), 'open', look ? 'awe' : 'pumped', {});
  s += side('girl', 330, 960 + bob, 0.8, 1, point ? [430, 640 + bob] : o2.H, point ? [370, 700 + bob] : [o2.H[0] - 14, o2.H[1] - 5], point ? 'point' : GR(o2.wa, 12, '#8A5528'), 'open', point ? 'surprise' : 'laugh', {});
  s += o1.svg + o2.svg;
  s += `<path d="M40 ${850 + bob} Q270 ${930 + bob} 500 ${850 + bob} L450 ${950 + bob} Q270 ${985 + bob} 90 ${950 + bob} Z" fill="${COL.red}" stroke="${INK}" stroke-width="8"/><path d="M52 ${866 + bob} Q270 ${940 + bob} 488 ${866 + bob}" fill="none" stroke="${COL.gold}" stroke-width="8"/>`;
  if (tb > 4.6 && tb < 8.8) s += `<g opacity="${sm(4.6, 5.2, tb) * (1 - sm(8, 8.8, tb))}">` + ribbon('M360 410 H260', 6, '#fff') + `<path d="M262 410 l16 -12 v24 Z" fill="#fff" stroke="${INK}" stroke-width="4"/>` + T(300, 380, 'the tree slides BACK!', 26) + `</g>`;
  return s;
}
// ---- numbers (40-48): pick up, wind-up, throw, duck, jump ----
const GY = 900, AM = { x: 90, y: GY, s: 0.78 }, AG = { x: 455, y: GY, s: 0.95 };
const MK = (t, n, f, hn, hf, bend, lean, mood, squash, jump) => ({ t, n, f, hn, hf, bend, lean, mood, squash, jump });
const G7 = GR(90, 28, COL.turmeric), G3 = GR(90, 26, COL.teal), GP = GR(30, 26, COL.red), G10 = GR(90, 28, COL.indigo), GW = (c) => GR(80, 28, c);
const momKeys = [
  MK(0, [150, 650], [165, 665], 'limp', 'limp', 0, 0, 'laugh'), MK(0.5, [213, 850], [236, 855], 'open', 'open', 50, 0, 'laugh'), MK(0.75, [213, 850], [236, 855], G7, G7, 50, 0, 'laugh'), MK(1.45, [98, 392], [110, 470], GW(COL.turmeric), 'open', 0, -8, 'pumped'),
  MK(1.9, [300, 540], [150, 640], 'open', 'open', 0, 10, 'pumped'), MK(2.4, [215, 650], [225, 665], 'limp', 'limp', 0, 0, 'laugh'), MK(2.9, [208, 850], [232, 855], 'open', 'open', 45, 0, 'laugh'), MK(3.1, [208, 850], [232, 855], G3, G3, 45, 0, 'laugh'),
  MK(3.75, [98, 392], [110, 470], GW(COL.teal), 'open', 0, -8, 'pumped'), MK(4.15, [300, 540], [150, 640], 'open', 'open', 0, 10, 'pumped'), MK(4.7, [215, 650], [225, 665], 'limp', 'limp', 0, 0, 'laugh'),
  MK(5.2, [215, 850], [238, 855], 'open', 'open', 50, 0, 'laugh'), MK(5.45, [215, 850], [238, 855], GP, GP, 50, 0, 'laugh'), MK(6.1, [98, 392], [110, 470], GW(COL.red), 'open', 0, -8, 'pumped'), MK(6.45, [300, 545], [150, 645], 'open', 'open', 0, 10, 'pumped'),
  MK(7.0, [215, 650], [225, 665], 'limp', 'limp', 0, 0, 'laugh'), MK(7.3, [165, 560], [172, 572], 'open', 'open', 0, 0, 'laugh'), MK(8, [165, 560], [172, 572], 'open', 'open', 0, 0, 'laugh')];
const girlKeys = [
  MK(0, [395, 790], [405, 780], 'open', 'open', 0, 0, 'laugh'), MK(1.7, [395, 790], [405, 780], 'open', 'open', 0, 0, 'surprise'), MK(2.1, [430, 690], [440, 700], 'open', 'open', 58, 0, 'laugh', 0.82), MK(3.0, [430, 690], [440, 700], 'open', 'open', 58, 0, 'laugh', 0.82), MK(3.4, [395, 790], [405, 780], 'open', 'open', 0, 0, 'surprise'),
  MK(4.0, [395, 790], [405, 780], 'open', 'open', 0, 0, 'surprise'), MK(4.35, [430, 700], [440, 710], 'open', 'open', 58, 0, 'laugh', 0.82), MK(5.1, [430, 700], [440, 710], 'open', 'open', 58, 0, 'laugh', 0.82), MK(5.4, [345, 865], [375, 860], 'open', 'open', 62, 0, 'laugh'), MK(5.65, [345, 865], [375, 860], G10, G10, 62, 0, 'laugh'),
  MK(6.3, [430, 440], [445, 450], G10, 'open', 0, 0, 'laugh'), MK(6.55, [430, 420], [445, 430], 'open', 'open', 0, 0, 'laugh'), MK(7.3, [375, 640], [368, 652], 'open', 'open', 0, 0, 'laugh'), MK(8, [375, 640], [368, 652], 'open', 'open', 0, 0, 'laugh')];
const arcPos = (a, b, u, h) => [mix(a[0], b[0], u), mix(a[1], b[1], u) - h * Math.sin(Math.PI * u)];
function sceneNums(t) {
  const tn = t - 40, mom = track(momKeys, tn), girl = track(girlKeys, tn), jm = tn > 7.3 ? 70 * Math.abs(Math.sin((tn - 7.3) * 5)) : 0;
  const pile = [['1', 250, GY - 10, 90, -12, '#5B4BB7', '#3A2F85'], ['4', 330, GY - 6, 100, 10, '#FF8FA3', '#B34E66'], ['8', 420, GY - 8, 95, -6, '#7FE3D6', '#3E8F86'], ['2', 210, GY - 60, 80, 18, '#FFE17A', '#B49A2E'], ['6', 300, GY - 90, 84, -20, '#FF8FA3', '#B34E66'], ['9', 385, GY - 80, 86, 14, '#B9A6FF', '#6E5BC0']];
  let s = `<rect x="-400" y="-700" width="1340" height="2500" fill="url(#sky)"/>` + [...Array(16)].map((_, i) => circ(-100 + ((i * 97) % 740), 30 + ((i * 211) % 800), 3 + (i % 4), '#FFE9A0', 0, 'opacity=".7"')).join('');
  s += `<g filter="url(#trip)"><path d="M-400 ${GY + 4} Q270 ${GY - 30} 940 ${GY + 4} V1500 H-400 Z" fill="#E8A317" opacity=".95"/>` + pile.map(([k, x, y, sz, r, c, d]) => numGlyph(k, x, y, sz, c, d, r)).join('') + `</g>`;
  // each special number: waits on the pile, is carried in the throwing hand, then flies
  const handOf = (tt) => track(momKeys, tt).n;
  const spec = [['7', [225, 815], 0.75, 1.45, 1.9, [620, 220], 130, 10, 'm'], ['3', [300, 825], 3.1, 3.75, 4.15, [600, 260], 130, 10, 'm'], ['+', [235, 815], 5.45, 6.1, 6.45, [600, 400], 120, 25, 'm'], ['10', [360, 825], 5.65, 6.3, 6.55, [275, 300], 95, 8, 'g']];
  let nums = '';
  spec.forEach(([k, home, pick, wind, rel, end, sz, rot, who]) => {
    let p;
    const hn = (who === 'm' ? track(momKeys, wind) : track(girlKeys, 6.3)).n;
    if (tn < pick) p = home;
    else if (tn < wind) { const h = (who === 'm' ? track(momKeys, tn) : track(girlKeys, tn)).n; p = lp2(home, [h[0] + 7, h[1] - 7], sm(pick, pick + 0.3, tn)); }
    else if (tn < rel) { const h = (who === 'm' ? track(momKeys, tn) : track(girlKeys, tn)).n; p = [h[0] + 7, h[1] - 7]; }
    else { const from = who === 'm' ? [track(momKeys, rel).n[0] + 7, track(momKeys, rel).n[1] - 7] : [track(girlKeys, rel).n[0] + 7, track(girlKeys, rel).n[1] - 7], u = cl((tn - rel) / (k === '10' ? 0.9 : 1.1)); p = k === '10' && u >= 1 ? [end[0], end[1] + Math.sin(tn * 3) * 8] : arcPos(from, end, u, k === '10' ? 40 : 90); }
    if (tn > rel + 1.3 && k !== '10') return;
    nums += NUM(k, p[0], p[1], sz, rot + (tn > rel ? (tn - rel) * 200 : 0));
    if (tn > rel && tn < rel + 0.9) nums += `<g opacity=".7">` + [0, 1, 2].map((i) => `<path d="M${p[0] - 70 - i * 10} ${p[1] - 30 + i * 22} h50" stroke="#fff" stroke-width="6" stroke-linecap="round"/>`).join('') + `</g>`;
  });
  s += nums;
  if (tn > 7.3) s += [[110, 230], [430, 210], [270, 130]].map(([x, y]) => sparkle(x, y + Math.sin(tn * 6 + x) * 6)).join('');
  s += side('mom', AM.x, AM.y, AM.s, 1, mom.n, mom.f, mom.hn, mom.hf, mom.mood, { bend: mom.bend, lean: mom.lean, jump: jm });
  s += side('girl', AG.x, AG.y, AG.s, -1, girl.n, girl.f, girl.hn, girl.hf, girl.mood, { bend: girl.bend, squash: girl.squash, jump: jm });
  return s;
}
// ---- chemistry (50-57): lab coats and goggles, facing us behind the lab table, the test tube erupts ----
function eruptionT(cx, y0, p, t) {
  if (p <= 0) return '';
  const cols = ['#FF5C7A', '#FF8A3D', '#FFC24A'], pu = 1 + Math.sin(t * 9) * 0.04; let s = '';
  for (let i = 0; i < 5; i++) s += circ(cx - 140 + i * 70 + (i % 2) * 14, y0 - 400 * p - (i % 3) * 20, (44 + (i % 2) * 14) * sm(0.45, 1, p), '#9AA0B8', 6, 'opacity=".92"');
  [[-210, 300], [-150, 380], [-80, 430], [80, 430], [150, 380], [210, 300]].forEach(([dx, h], i) => { const q = cl(p * 1.3 - i * 0.04), ex = cx + dx * 1.15 * q, ey = y0 - h * 0.15 * q; s += ribbon(`M${cx + dx * 0.05} ${y0 - 30} Q${cx + dx * 0.55 * q} ${y0 - h * 1.25 * q} ${ex} ${ey}`, 22 - Math.abs(dx) / 30, cols[i % 3]) + circ(ex, ey, 20 * q, cols[(i + 1) % 3], 5); });
  [[0, 0, 34], [4, -50, 40], [-6, -100, 46], [8, -150, 54], [-8, -205, 62], [10, -262, 70], [-4, -320, 60]].forEach(([dx, dy, r], i) => { if (dy * -1 <= 330 * p) s += circ(cx + dx, y0 + dy * p / Math.max(p, 0.001) * (dy ? 1 : 1), r * pu, cols[(i + 1) % 3], 6); });
  [[-200, -300], [190, -290], [-110, -420], [120, -440], [-250, -120], [250, -100]].forEach(([dx, dy]) => (s += p > 0.6 ? sparkle(cx + dx, y0 + dy * p, 15) : ''));
  return s;
}
function sceneChem(t) {
  const tc = t - 50, p = sm(1.3, 3.6, tc) * (1 - 0.15 * sm(5.2, 6.8, tc)), up = sm(1.3, 1.9, tc), shake = tc > 1.2 && tc < 5 ? 1 : 0;
  let s = `<rect x="-400" y="-700" width="1340" height="2500" fill="#CFEAE0"/>` + rect(30, 150, 200, 12, 3, '#9C6232', 5) + rect(310, 230, 200, 12, 3, '#9C6232', 5);
  [[60, 95, '#FF8FA3'], [110, 80, '#7FE3D6'], [160, 100, '#FFE17A'], [340, 175, '#B9A6FF'], [400, 160, '#FF8FA3'], [450, 180, '#7FE3D6']].forEach(([x, y, c]) => (s += path(`M${x} ${y} h26 l-4 -30 h-18 Z`, c, 5)));
  const mood = tc < 1.3 ? ['pumped', 'happy'] : tc < 3.8 ? ['awe', 'laugh'] : ['laugh', 'laugh'];
  const armsM = { L: lp2([-70, -250], [-125, -470], up), R: lp2([80, -250], [150, -480], up), hl: 'open', hr: 'open', bend: 30 }, armsG = { L: lp2([-55, -160], [-95, -330], up), R: lp2([60, -160], [105, -345], up), hl: 'open', hr: 'open', bend: 28 };
  const bobM = tc > 3.6 ? Math.abs(Math.sin((tc - 3.6) * 6)) * 14 : 0;
  s += at(150, 905 - bobM, 0.62, 0, momBody(armsM, mood[0], { coat: 1, goggles: 1, look: [0.7, -0.6] })) + at(405, 905 - bobM, 0.8, 0, girlBody(armsG, mood[1], { coat: 1, goggles: 1, look: [-0.7, -0.6] }));
  s += `<g filter="url(#trip)">` + eruptionT(270, 520, p, t) + `</g>`;
  const jx = shake ? Math.sin(t * 90) * 3 * (1 - sm(3.6, 5, tc)) : (tc > 0.9 && tc < 1.3 ? Math.sin(t * 90) * 2.5 : 0);
  s += path('M-400 740 H940 L960 790 H-420 Z', '#2F7F86', 8) + rect(-420, 790, 1360, 400, 0, '#245F66', 8);
  s += `<g transform="translate(${jx} 0)">` + rect(244, 520, 52, 230, 14, 'rgba(200,235,250,.55)', 7) + `<path d="M246 ${640 - 80 * p} H294 V736 Q294 748 270 748 Q246 748 246 736 Z" fill="#FF5C7A"/>` + rect(244, 520, 52, 230, 14, 'none', 7);
  if (p > 0) s += `<path d="M246 560 q-14 60 -6 130 M296 560 q14 70 6 140" fill="none" stroke="#FF5C7A" stroke-width="12" stroke-linecap="round"/>`;
  s += `</g><ellipse cx="270" cy="756" rx="${90 * p}" ry="12" fill="#FF8A3D" opacity=".9"/>` + rect(190, 752, 160, 14, 4, '#9C6232', 5);
  return s;
}
// ---- IAm arrives (56-63) ----
function sceneIAm(t) {
  const ti = t - 56, k = sm(0, 1.6, ti), bob = Math.sin(t * 2) * 6;
  let s = `<rect x="-400" y="-700" width="1340" height="2500" fill="url(#sky)"/>` + [...Array(26)].map((_, i) => circ(-200 + ((i * 97) % 900), -300 + ((i * 211) % 1500), 3 + (i % 4), '#FFE9A0', 0, 'opacity=".7"')).join('');
  s += `<circle cx="270" cy="${420 + bob}" r="${260 * k}" fill="url(#sunGlow)"/>`;
  s += `<g transform="translate(270 ${400 + bob + 60 * (1 - k)}) scale(${0.55 + 0.45 * k}) translate(-270 -400)" opacity="${k}"><image href="../../media/ui/iam.webp" x="85" y="170" width="370" height="436"/></g>`;
  if (ti > 1.6) { const b = sm(1.6, 2.0, ti); s += `<g transform="translate(270 100) scale(${0.6 + 0.4 * b})" opacity="${b}"><path d="M-230 -20 H230 Q250 -20 250 0 V90 Q250 110 230 110 H60 L30 150 L20 110 H-230 Q-250 110 -250 90 V0 Q-250 -20 -230 -20 Z" fill="#fff" stroke="${INK}" stroke-width="7"/><text x="0" y="62" font-family="Mukta,Arial,sans-serif" font-weight="800" font-size="40" fill="${INK}" text-anchor="middle">Try app.deepkids.in</text></g>`; }
  const up = sm(0.8, 2.0, ti), nm = lp2([100, 760], [100, 660], up), nf = lp2([170, 780], [170, 700], up);
  s += side('mom', 130, 1020, 0.74, 1, nm, nf, 'open', 'open', 'awe', {}) + side('girl', 400, 1030, 0.9, -1, [360, 700 - 40 * up], [430, 720 - 40 * up], 'open', 'open', 'surprise', {});
  return s + (ti > 2.2 ? [[60, 300], [490, 330]].map(([x, y]) => sparkle(x, y + Math.sin(t * 5 + x) * 6)).join('') : '');
}
// ---- she wakes (63-73): head lifts, smile, pulls the laptop, types the address ----
function sceneWake(t) {
  const tw = t - 63, lift = sm(0.4, 2.4, tw), pull = sm(3.2, 4.6, tw), txt = 'app.deepkids.in', n = Math.floor(cl((tw - 4.8) / 3.2) * txt.length);
  let s = `<rect x="-400" y="-700" width="1340" height="2500" fill="url(#wall)"/>` + rect(30, 60, 200, 260, 10, '#BFE3F2', 7) + path('M130 60 V320 M30 190 H230', 'none', 6) + circ(190, 110, 18, '#FFE17A', 0) + circ(420, 150, 56, '#fff', 7) + path('M420 150 V112 M420 150 L448 166', 'none', 6);
  s += `<rect x="-400" y="760" width="1340" height="900" fill="#C99A62"/>` + path('M20 620 H520 L540 760 H0 Z', '#D8995A', 8) + rect(-20, 760, 580, 50, 10, '#B9783E', 8);
  const hy = 1060 + (1 - lift) * 70, mood = tw < 1.2 ? 'snore' : tw < 2.4 ? 'tired' : 'pumped';
  const arms = { L: lp2([-90, -300], [-60, -250 + 0 * pull], pull), R: lp2([90, -300], [70, -250], pull), hl: 'open', hr: 'open', bend: 30 };
  s += at(270, hy, 0.95, 0, momBody({ L: [-120, -200 + 0], R: [120, -200], hl: 'limp', hr: 'limp', bend: 40 }, mood, {}));
  const lz = 0.85 + 0.4 * pull, lx = mix(170, 130, pull), ly = mix(790, 930, pull);
  s += at(lx, ly, lz, 0, laptop().replace(/<ellipse[^>]*sunGlow[^>]*\/>/, ''));
  const sx = lx + 98 * lz, sy = ly - 63 * lz;
  s += `<g transform="translate(${sx} ${sy}) rotate(-6) scale(${lz})"><rect x="-92" y="-44" width="184" height="88" rx="8" fill="#FFF3C4" stroke="${INK}" stroke-width="4"/><text x="-80" y="9" font-family="Mukta,Arial,sans-serif" font-weight="800" font-size="23" fill="${INK}">${txt.slice(0, n)}${tw > 4.8 && n < txt.length ? '|' : ''}</text></g>`;
  const ty = Math.sin(tw * 22) * 5 * (n > 0 && n < txt.length ? 1 : 0);
  s += at(lx + 80 * lz, ly + 28 * lz + ty, 0.8, 72, hand('limp')) + at(lx + 160 * lz, ly + 16 * lz - ty, 0.8, 72, hand('limp'));
  return s;
}
