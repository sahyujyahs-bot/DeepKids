// Drawing library for the dream reel: characters, hands, faces, props. All code, no images.
// Strokes keep their screen width when scaled (vector-effect), so line weight is the same everywhere.
const INK = '#1F2440';
let LOOK = [0, 0];
let GOG = false;
let MOUTH = 0.5;
const goggles = (y) => circ(-34, y, 25, 'rgba(150,215,255,.5)', 6) + circ(34, y, 25, 'rgba(150,215,255,.5)', 6) + path(`M-9 ${y} h18`, 'none', 6) + path(`M-88 ${y - 4} H-59 M59 ${y - 4} H88`, 'none', 10, '#2B2F55');
const coatShape = (k) => path(`M-98 ${-400 * k} Q-122 ${-280 * k} -118 ${-110 * k} L-58 ${-100 * k} L-28 ${-330 * k} L0 ${-300 * k} L28 ${-330 * k} L58 ${-100 * k} L118 ${-110 * k} Q122 ${-280 * k} 98 ${-400 * k} Q0 ${-440 * k} -98 ${-400 * k} Z`, '#F4F6FF', 6);
const COL = {
  skinM: '#C98A5B', skinMs: '#A8693F', skinD: '#D79A68', skinDs: '#B87A4C',
  hair: '#2A1B2E', hairHi: '#5A3A5E', blush: '#E0735F',
  maroon: '#A8324A', maroonS: '#7E2237', gold: '#F4C531', teal: '#0F8E88', tealS: '#0A6662',
  turmeric: '#E8A317', red: '#D7372B', indigo: '#5B4BB7', paper: '#FFF8E4',
};
const ST = (w = 6, c = INK) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"`;
const path = (d, fill = 'none', w = 6, c = INK, extra = '') => `<path d="${d}" fill="${fill}" ${w ? ST(w, c) : ''} ${extra}/>`;
const circ = (x, y, r, fill, w = 6, extra = '') => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" ${w ? ST(w) : ''} ${extra}/>`;
const ell = (x, y, rx, ry, fill, w = 6, extra = '') => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${fill}" ${w ? ST(w) : ''} ${extra}/>`;
const rect = (x, y, w, h, r, fill, sw = 6, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" ${sw ? ST(sw) : ''} ${extra}/>`;
const at = (x, y, s, rot, inner) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">${inner}</g>`;
const shade = (d, col = '#000', op = 0.14) => `<path d="${d}" fill="${col}" opacity="${op}"/>`;

// tapered limb: ink outline under flat colour. pts = [a, b, c] (quadratic) or [a, b] (line); w0 -> w1 width
function limb(pts, w0, w1, col, shadeCol) {
  const seg = (extra) => {
    const d = pts.length === 3 ? `M${pts[0].join(' ')} Q${pts[1].join(' ')} ${pts[2].join(' ')}` : `M${pts[0].join(' ')} L${pts[1].join(' ')}`;
    return d;
  };
  // draw as a chain of short round-capped pieces with interpolated width (cheap taper)
  let out = '', n = 14;
  const pt = (t) => {
    if (pts.length === 2) return [pts[0][0] + (pts[1][0] - pts[0][0]) * t, pts[0][1] + (pts[1][1] - pts[0][1]) * t];
    const u = 1 - t;
    return [u * u * pts[0][0] + 2 * u * t * pts[1][0] + t * t * pts[2][0], u * u * pts[0][1] + 2 * u * t * pts[1][1] + t * t * pts[2][1]];
  };
  let ink = '', fill = '';
  for (let i = 0; i < n; i++) {
    const a = pt(i / n), b = pt((i + 1) / n), w = w0 + (w1 - w0) * ((i + 0.5) / n);
    ink += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${INK}" stroke-width="${w + 9}" stroke-linecap="round"/>`;
    fill += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`;
  }
  return ink + fill;
}


// ---- mitten hands: one smooth silhouette per pose (round palm, fat thumb, no separate fingers) ----
// drawn pointing DOWN from the wrist at (0,0). kinds: open | limp | fist | point | cup | {wa,w,c} = grip around a held thing
function mitt(parts, skin, extra = '') {
  // parts: [{d:'svg path', w:'stroke width for a capsule'}|{pts,w}] drawn ink-first then colour so the outline is one clean shape
  const ink = parts.map((p) => (p.d ? `<path d="${p.d}" fill="${INK}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>` : `<path d="${p.pts}" fill="none" stroke="${INK}" stroke-width="${p.w + 9}" stroke-linecap="round" stroke-linejoin="round"/>`)).join('');
  const col = parts.map((p) => (p.d ? `<path d="${p.d}" fill="${skin}" stroke="none"/>` : `<path d="${p.pts}" fill="none" stroke="${skin}" stroke-width="${p.w}" stroke-linecap="round" stroke-linejoin="round"/>`)).join('');
  return ink + col + extra;
}
function hand(kind = 'open', skin = COL.skinM, sh = COL.skinMs, s = 1) {
  const crease = (d) => path(d, 'none', 3.2, INK, 'opacity=".55"');
  const shd = (d) => shade(d, '#000', 0.13);
  let o = '';
  if (kind && typeof kind === 'object') return gripHand(kind, skin, sh, s);
  if (kind === 'fist') {
    o = mitt([{ d: 'M-23 4 C-30 30 -26 58 0 62 C26 58 30 30 23 4 Z' }, { pts: 'M-20 34 Q-34 40 -24 54 Q-14 60 -6 48', w: 17 }], skin, crease('M-6 30 q-2 14 2 26 M8 28 q0 14 4 24') + shd('M8 6 Q28 30 12 60 L4 60 Z'));
  } else if (kind === 'point') {
    o = mitt([{ d: 'M-23 4 C-30 30 -26 50 -4 54 C20 52 28 30 23 4 Z' }, { pts: 'M-4 44 L-4 88', w: 17 }, { pts: 'M-20 30 Q-32 38 -22 50', w: 16 }], skin, crease('M8 30 q2 12 6 20') + shd('M8 6 Q28 30 12 50 L4 50 Z'));
  } else if (kind === 'cup') {
    // palm up, a shallow bowl with the thumb to the side: for carrying a bead
    o = mitt([{ d: 'M-26 8 C-34 40 -14 60 6 58 C28 56 38 30 26 8 Z' }, { pts: 'M-24 14 Q-40 26 -32 46', w: 16 }], skin, crease('M-6 36 Q6 46 18 34') + shd('M12 10 Q32 34 14 54 L6 54 Z'));
  } else if (kind === 'limp') {
    o = mitt([{ d: 'M-21 2 C-26 30 -20 56 6 64 C26 62 30 34 22 4 Z' }, { pts: 'M-18 12 Q-32 28 -22 46', w: 16 }], skin, crease('M-4 40 q6 12 14 16') + shd('M10 6 Q30 34 14 60 L6 60 Z'));
  } else {
    // open: flat mitt, thumb out, three little scallops at the tip to say "fingers"
    o = mitt([{ d: 'M-22 2 C-28 26 -26 46 -18 58 Q-12 70 -4 62 Q0 72 8 64 Q16 70 20 56 C28 40 28 20 22 2 Z' }, { pts: 'M-18 12 Q-38 24 -36 46', w: 17 }], skin, crease('M-4 62 L-4 42 M8 64 L8 44') + shd('M10 6 Q30 30 20 56 L12 62 Z'));
  }
  return `<g transform="scale(${s})">${o}</g>`;
}
// grip: palm behind, the held thing across it, then one fat rounded finger-wrap and the thumb in front
function gripHand(g, skin, sh, s) {
  const a = (g.a || 0) * Math.PI / 180, u = [Math.cos(a), Math.sin(a)], v = [-u[1], u[0]], cy = 30, w = g.w ?? 20;
  const P0 = (k, d) => [k * u[0] + d * v[0], cy + k * u[1] + d * v[1]];
  const ln = (p, q, wd, col) => `<line x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="${col}" stroke-width="${wd}" stroke-linecap="round"/>`;
  let o = `<ellipse cx="0" cy="24" rx="27" ry="27" fill="${skin}" stroke="${INK}" stroke-width="6"/>`;
  if (w > 0) o += ln(P0(-40, 0), P0(40, 0), w + 8, INK) + ln(P0(-40, 0), P0(40, 0), w, g.c || '#fff');
  const len = Math.max(w, 14) + 28;
  o += ln(P0(-17, -len / 2), P0(-17, len / 2), 36 + 9, INK) + ln(P0(-17, -len / 2), P0(-17, len / 2), 36, skin) * 0;
  // finger wrap: one fat rounded bar across the thing, with three creases for the fingers
  o = o.replace(/<line[^>]*stroke-width="45"[^>]*\/>/, '');
  o += ln(P0(2, -len / 2), P0(2, len / 2 + 6), 40 + 9, INK) + ln(P0(2, -len / 2), P0(2, len / 2 + 6), 40, skin);
  [-9, 2, 13].forEach((k) => (o += `<line x1="${P0(k, -len / 2 + 4)[0]}" y1="${P0(k, -len / 2 + 4)[1]}" x2="${P0(k, len / 2 + 2)[0]}" y2="${P0(k, len / 2 + 2)[1]}" stroke="${INK}" stroke-width="3.2" opacity=".6"/>`));
  o += ln(P0(-26, -len / 2 + 2), P0(-22, len / 4), 20 + 9, INK) + ln(P0(-26, -len / 2 + 2), P0(-22, len / 4), 20, skin);
  return `<g transform="scale(${s})">${o}</g>`;
}

// ---- faces: mom (adult) and daughter (child). centre (0,0); expressions drawn on top ----
function eyes(kind, x, y, big = 1, lashes = false) {
  const L = (sx) => {
    const ex = sx * x, ey = y;
    if (kind === 'closed') return path(`M${ex - 17 * big} ${ey} q${17 * big} ${14 * big} ${34 * big} 0`, 'none', 6) + (lashes ? path(`M${ex + sx * 17 * big} ${ey} l${sx * 7} 6`, 'none', 4) : '');
    if (kind === 'happy') return path(`M${ex - 17 * big} ${ey + 4} q${17 * big} -${20 * big} ${34 * big} 0`, 'none', 6);
    if (kind === 'tired') return ell(ex, ey, 16 * big, 11 * big, '#fff', 5) + circ(ex, ey + 2, 7 * big, '#3A2418', 0) + path(`M${ex - 17 * big} ${ey - 3} Q${ex} ${ey - 15 * big} ${ex + 17 * big} ${ey - 3}`, COL.skinM, 6) +
      path(`M${ex - 14} ${ey + 16} q14 8 28 0`, 'none', 3.5, COL.skinMs);
    const open = kind === 'wide' ? 1.15 : 1;
    return ell(ex, ey, 16 * big * open, 20 * big * open, '#fff', 5) + circ(ex + sx * -1 + LOOK[0] * 7, ey + 2 + LOOK[1] * 7, 9 * big, '#3A2418', 0) + circ(ex + sx * -1 + 3 + LOOK[0] * 7, ey - 3 + LOOK[1] * 7, 3 * big, '#fff', 0) +
      (lashes ? path(`M${ex + sx * 15 * big} ${ey - 10 * big} l${sx * 8} -6`, 'none', 4) : '');
  };
  return L(-1) + L(1);
}
function brows(kind, x, y, w = 1) {
  const up = kind === 'up' ? -10 : kind === 'sad' ? 6 : 0, tilt = kind === 'sad' ? -8 : kind === 'cross' ? 8 : 0;
  const b = (sx) => path(`M${sx * (x + 20)} ${y + up - tilt * sx * -0.3} q${-sx * 20} ${-10 + up * 0.3} ${-sx * 40} ${tilt * sx * 0.3 + 2}`, 'none', 7 * w);
  return b(-1) + b(1);
}
// mouth: closed | smile | grin | O | snore | laugh | flat
function mouth(kind, y) {
  switch (kind) {
    case 'smile': return path(`M-22 ${y} Q0 ${y + 18} 22 ${y}`, 'none', 6);
    case 'grin': return path(`M-30 ${y - 4} Q0 ${y + 30} 30 ${y - 4} Z`, '#fff', 6) + path(`M-26 ${y} H26`, 'none', 3);
    case 'O': return ell(0, y + 6, 14, 20, '#5A1D2B', 6);
    case 'laugh': return path(`M-34 ${y - 8} Q0 ${y + 48} 34 ${y - 8} Z`, '#5A1D2B', 6) + path(`M-18 ${y + 22} Q0 ${y + 6} 18 ${y + 22} Q0 ${y + 40} -18 ${y + 22}`, '#E8697A', 0);
    case 'snore': return `<g transform="rotate(7 4 ${y})">` + path(`M-22 ${y + 1} Q-10 ${y - 7} 0 ${y - 3} Q10 ${y - 7} 22 ${y + 1} Q16 ${y + 4 + 14 * MOUTH} 0 ${y + 5 + 14 * MOUTH} Q-16 ${y + 4 + 14 * MOUTH} -22 ${y + 1} Z`, '#5A1D2B', 6) + `<path d="M-14 ${y - 1} Q0 ${y - 4} 14 ${y - 1} L12 ${y + 5} Q0 ${y + 3} -12 ${y + 5} Z" fill="#fff"/>` + `</g>`;
    case 'flat': return path(`M-16 ${y + 4} q16 -6 32 0`, 'none', 6);
    default: return path(`M-14 ${y} q14 8 28 0`, 'none', 6);
  }
}

// `mood` picks the whole expression
function momHead(mood = 'tired') {
  let s = '';
  s += circ(0, -128, 38, COL.hair, 6) + path('M-24 -138 q24 -16 48 0', 'none', 4, COL.hairHi); // bun
  s += path('M-90 20 Q-98 -90 0 -112 Q98 -90 90 20 Q84 -20 0 -40 Q-84 -20 -90 20 Z', COL.hair, 6);  // back hair
  s += ell(-86, 14, 14, 20, COL.skinM, 6) + ell(86, 14, 14, 20, COL.skinM, 6);                       // ears
  s += circ(-86, 42, 6, COL.gold, 4) + circ(86, 42, 6, COL.gold, 4);                                   // jhumkas
  s += path('M-82 -18 C-86 60 -52 112 0 114 C52 112 86 60 82 -18 C80 -84 40 -104 0 -104 C-40 -104 -80 -84 -82 -18 Z', COL.skinM, 6); // face
  s += shade('M30 -100 C70 -90 84 -40 82 -10 C86 60 52 112 0 114 C40 100 60 40 52 -20 Z');         // cheek shade
  // front hair with a centre parting
  s += path('M-86 -16 C-98 -92 -40 -118 0 -116 C40 -118 98 -92 86 -16 C78 -56 46 -82 4 -92 C-4 -90 -4 -90 -4 -92 C-46 -82 -78 -56 -86 -16 Z', COL.hair, 6);
  s += path('M-60 -80 q20 -14 44 -16 M30 -96 q24 6 40 24', 'none', 3, COL.hairHi);
  if (mood === 'tired' || mood === 'snore') s += path('M-70 -10 q-8 40 -2 70 M70 -10 q8 40 2 70', 'none', 5, COL.hair); // loose strands
  s += circ(0, -70, 6, COL.red, 0);                                                                    // bindi
  s += path('M-5 34 Q0 44 10 38', 'none', 5, COL.skinMs);                                              // nose
  s += ell(-52, 46, 16, 9, COL.blush, 0, 'opacity=".5"') + ell(52, 46, 16, 9, COL.blush, 0, 'opacity=".5"');
  const M = {
    tired: [eyes('tired', 34, 0, 1, true), brows('sad', 34, -34), mouth('flat', 74)],
    snore: [eyes('closed', 34, 4, 1, true), brows('none', 34, -30), mouth('snore', 70)],
    awe: [eyes('wide', 34, 0, 1.05, true), brows('up', 34, -34), mouth('O', 72)],
    laugh: [eyes('happy', 34, 4, 1, true), brows('up', 34, -34), mouth('laugh', 66)],
    pumped: [eyes('open', 34, 0, 1, true), brows('up', 34, -32, 1), mouth('grin', 70)],
  }[mood];
  s += M.join('');
  if (mood === 'snore') s += path('M26 84 Q30 98 27 110', 'none', 4, 'rgba(190,225,245,.95)') + circ(27, 114, 5, 'rgba(190,225,245,.95)', 2);
  if (mood === 'tired') s += path('M-52 20 q12 8 24 0 M28 20 q12 8 24 0', 'none', 3, COL.skinMs);       // eye bags
  return s;
}
function girlHead(mood = 'happy') {
  let s = '';
  // two pigtail braids hang behind the face
  const br = (sx) => path(`M${sx * 70} -30 Q${sx * 116} 20 ${sx * 96} 90 Q${sx * 92} 130 ${sx * 100} 160`, 'none', 34, INK) + path(`M${sx * 70} -30 Q${sx * 116} 20 ${sx * 96} 90 Q${sx * 92} 130 ${sx * 100} 160`, 'none', 22, COL.hair) +
    path(`M${sx * 96} 60 l${sx * 8} 8 M${sx * 100} 96 l${sx * 6} 8 M${sx * 98} 128 l${sx * 6} 8`, 'none', 3, COL.hairHi) + circ(sx * 100, 166, 12, COL.red, 5);
  s += br(-1) + br(1);
  s += ell(-84, 12, 12, 18, COL.skinD, 6) + ell(84, 12, 12, 18, COL.skinD, 6);
  s += path('M-80 -14 C-84 58 -52 110 0 112 C52 110 84 58 80 -14 C78 -78 40 -100 0 -100 C-40 -100 -78 -78 -80 -14 Z', COL.skinD, 6);
  s += shade('M30 -96 C68 -86 82 -40 80 -10 C84 58 52 110 0 112 C40 98 58 40 50 -20 Z');
  // fringe (bangs) + side hair + clips
  s += path('M-84 -10 C-96 -88 -40 -116 0 -114 C40 -116 96 -88 84 -10 C76 -40 50 -52 20 -56 C10 -44 -20 -44 -34 -58 C-58 -50 -76 -34 -84 -10 Z', COL.hair, 6);
  s += path('M-54 -78 q22 -14 46 -14', 'none', 3, COL.hairHi);
  s += path('M-60 -48 l22 -14 M60 -48 l-22 -14', 'none', 7, COL.gold);
  s += circ(0, -44, 5, COL.red, 0);
  s += path('M-4 30 Q0 38 8 33', 'none', 4.5, COL.skinDs);
  s += ell(-52, 44, 15, 9, COL.blush, 0, 'opacity=".55"') + ell(52, 44, 15, 9, COL.blush, 0, 'opacity=".55"');
  const M = {
    happy: [eyes('open', 33, 2, 1.15), brows('up', 33, -30, .9), mouth('smile', 72)],
    awe: [eyes('wide', 33, 2, 1.25), brows('up', 33, -32, .9), mouth('O', 70)],
    laugh: [eyes('happy', 33, 6, 1.1), brows('up', 33, -30, .9), mouth('laugh', 64)],
    mischief: [eyes('open', 33, 4, 1.1), brows('cross', 33, -26, .9), mouth('grin', 68)],
    surprise: [eyes('wide', 33, 2, 1.3), brows('up', 33, -36, .9), mouth('O', 74)],
  }[mood];
  return s + M.join('') + (GOG ? goggles(4) : '');
}

// full bodies, origin at the feet, ~5 heads tall
function momBody(arms = 'awe', mood = 'awe', o = {}) {
  let s = '';
  LOOK = o.look || [0, 0]; GOG = !!o.goggles; GOG = !!o.goggles;
  // churidar legs
  s += limb([[-30, -230], [-34, -120], [-40, -14]], 44, 34, COL.turmeric) + limb([[30, -230], [34, -120], [40, -14]], 44, 34, COL.turmeric);
  s += path('M-80 8 Q-40 -22 -10 8 Q-40 22 -80 8 Z', COL.maroonS, 6) + path('M10 8 Q40 -22 80 8 Q40 22 10 8 Z', COL.maroonS, 6);
  // arms
  const A = {
    awe: [[[-86, -390], [-150, -430], [-180, -520]], [[86, -390], [150, -430], [180, -520]]],
    down: [[[-86, -390], [-110, -320], [-100, -250]], [[86, -390], [110, -320], [100, -250]]],
  }[arms] || [];
  A.forEach((a, i) => {
    const sx = i ? 1 : -1;
    s += limb(a, 38, 28, COL.skinM);
    s += limb([a[0], [a[0][0] + (a[1][0] - a[0][0]) * 0.5, a[0][1] + (a[1][1] - a[0][1]) * 0.5], [a[0][0] + (a[1][0] - a[0][0]) * 0.9, a[0][1] + (a[1][1] - a[0][1]) * 0.9]], 46, 40, COL.maroon);
    s += at(a[2][0], a[2][1], 1.2, arms === 'awe' ? 180 + sx * 8 : 0, hand(arms === 'awe' ? 'open' : 'limp'));
    s += path(`M${a[2][0] - 16} ${a[2][1] + (arms === 'awe' ? 30 : -22)} h32`, 'none', 7, COL.gold);
  });
  // kurta with embroidered neckline and side slits
  s += path('M-92 -392 Q0 -432 92 -392 Q108 -320 94 -270 Q104 -240 112 -208 Q0 -176 -112 -208 Q-104 -240 -94 -270 Q-108 -320 -92 -392 Z', COL.maroon, 6);
  s += shade('M30 -410 Q92 -396 92 -392 L112 -208 Q60 -190 30 -188 Z', '#000', 0.16);
  s += path('M-34 -406 Q0 -380 34 -406', 'none', 6, COL.gold) + path('M-26 -400 Q0 -372 26 -400', 'none', 3, COL.gold);
  s += path('M-112 -208 Q0 -176 112 -208 L108 -190 Q0 -160 -108 -190 Z', COL.gold, 4);
  s += path('M0 -380 V-200', 'none', 3, COL.maroonS);
  // dupatta: teal scarf over the shoulders
  s += path('M-96 -396 Q-130 -300 -118 -170 Q-96 -260 -58 -390 Z', COL.teal, 6) + path('M96 -396 Q70 -310 84 -220 Q112 -300 100 -392 Z', COL.teal, 6);
  s += path('M-112 -180 q8 8 14 -2 M-104 -210 q6 6 12 -2', 'none', 3, COL.gold);
  if (typeof arms === 'object') s += (o.coat ? coatShape(1) : '') + customArms(arms, [-86, -390], [86, -390], 38, 28, COL.skinM, COL.skinMs, o.coat ? '#F4F6FF' : COL.maroon, 1.2);
  // neck + head
  s += path('M-24 -452 Q-22 -420 -42 -388 L42 -388 Q22 -420 24 -452 Z', COL.skinMs, 6);
  s += at(0, -520, 0.9, o.tilt || 0, momHead(mood));
  LOOK = [0, 0]; GOG = false;
  return o.lean ? at(0, 0, 1, o.lean, s) : s;
}
function girlBody(arms = 'up', mood = 'happy', o = {}) {
  let s = '';
  LOOK = o.look || [0, 0]; GOG = !!o.goggles;
  s += limb([[-20, -150], [-24, -76], [-30, -12]], 30, 24, COL.red) + limb([[20, -150], [24, -76], [30, -12]], 30, 24, COL.red);
  s += path('M-62 6 Q-30 -22 -6 6 Q-30 20 -62 6 Z', COL.maroonS, 6) + path('M6 6 Q30 -22 62 6 Q30 20 6 6 Z', COL.maroonS, 6);
  const A = typeof arms === 'object' ? [] : arms === 'up' ? [[[-58, -250], [-120, -290], [-140, -380]], [[58, -250], [120, -290], [140, -380]]] : [[[-58, -250], [-80, -190], [-74, -140]], [[58, -250], [80, -190], [74, -140]]];
  A.forEach((a, i) => {
    const sx = i ? 1 : -1;
    s += limb(a, 28, 22, COL.skinD);
    s += limb([a[0], [a[0][0] + (a[1][0] - a[0][0]) * 0.5, a[0][1] + (a[1][1] - a[0][1]) * 0.5], [a[0][0] + (a[1][0] - a[0][0]) * 0.6, a[0][1] + (a[1][1] - a[0][1]) * 0.6]], 34, 30, COL.gold);
    s += at(a[2][0], a[2][1], 0.95, arms === 'up' ? 180 + sx * 8 : 0, hand(arms === 'up' ? 'open' : 'limp', COL.skinD, COL.skinDs));
  });
  s += path('M-62 -266 Q0 -296 62 -266 Q72 -210 62 -180 Q76 -150 84 -118 Q0 -92 -84 -118 Q-76 -150 -62 -180 Q-72 -210 -62 -266 Z', COL.gold, 6);
  s += shade('M22 -284 Q62 -272 62 -266 L84 -118 Q50 -102 22 -100 Z', '#000', 0.16);
  s += path('M-24 -276 Q0 -254 24 -276', 'none', 5, COL.red) + path('M-84 -118 Q0 -92 84 -118 L82 -102 Q0 -76 -82 -102 Z', COL.red, 4);
  if (typeof arms === 'object') s += (o.coat ? coatShape(.64) : '') + customArms(arms, [-58, -250], [58, -250], 28, 22, COL.skinD, COL.skinDs, o.coat ? '#F4F6FF' : COL.gold, 0.95);
  s += path('M-17 -318 Q-15 -292 -30 -266 L30 -266 Q15 -292 17 -318 Z', COL.skinDs, 6);
  s += at(0, -380, 0.76, o.tilt || 0, girlHead(mood));
  LOOK = [0, 0]; GOG = false;
  return o.lean ? at(0, 0, 1, o.lean, s) : s;
}

// ---- props ----
function laptop(open = 1) {
  // three-quarter view: base (keyboard) and screen glowing with a weekly plan
  let s = '';
  s += path('M0 60 L230 30 L330 70 L100 108 Z', '#B9BCD2', 6);                       // base top
  s += path('M0 60 L100 108 L100 126 L0 78 Z', '#8D90AC', 6) + path('M100 108 L330 70 L330 88 L100 126 Z', '#A5A8C4', 6);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 8; c++) {
    const u = (c + 0.5) / 8, v = (r + 0.5) / 5 + 0.1;
    const x = 18 + u * 220 + v * 80 - u * 0 , y = 62 - u * 24 + v * 40 + u * 6;
    s += path(`M${x} ${y} l18 -3 l5 6 l-18 3 Z`, '#E8EAF6', 2.5, INK);
  }
  s += path('M150 84 L210 76 L216 88 L156 96 Z', '#D4D6E6', 3);                         // trackpad
  // screen (hinged at the back edge of the base)
  s += path('M0 60 L230 30 L238 -190 L-6 -170 Z', '#2B2F55', 7);                       // lid / bezel
  s += path('M12 48 L218 22 L226 -176 L6 -156 Z', '#FFF3C4', 0);                        // glowing display
  const TL = [6, -156], TR = [226, -176], BL = [12, 48], BR = [218, 22];
  const lp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
  const Q = (u, v) => { const t = lp(TL, TR, u), bo = lp(BL, BR, u); return lp(t, bo, v); };
  const cell = (u0, v0, u1, v1, c, w = 2.5) => `<path d="M${Q(u0, v0).join(' ')} L${Q(u1, v0).join(' ')} L${Q(u1, v1).join(' ')} L${Q(u0, v1).join(' ')} Z" fill="${c}" ${ST(w)}/>`;
  s += cell(0.06, 0.05, 0.94, 0.16, COL.indigo);                 // title bar
  const cols = [COL.teal, COL.turmeric, COL.indigo, COL.red, COL.teal];
  for (let c = 0; c < 5; c++) {
    const u0 = 0.06 + c * 0.18, u1 = u0 + 0.16;
    s += cell(u0, 0.22, u1, 0.34, '#fff');
    s += cell(u0, 0.38, u1, 0.62, cols[c]) + cell(u0, 0.66, u1, 0.78, cols[(c + 2) % 5]) + cell(u0, 0.82, u1, 0.94, c % 2 ? '#fff' : cols[(c + 3) % 5]);
  }
  s += `<ellipse cx="116" cy="-60" rx="190" ry="150" fill="url(#sunGlow)" opacity=".5"/>`;
  return s;
}
function chai() {
  let s = '';
  s += ell(0, 28, 74, 20, '#fff', 6) + ell(0, 22, 56, 13, '#E7E2F2', 4);                // saucer
  s += path('M-44 -22 Q-44 30 0 32 Q44 30 44 -22 Z', '#fff', 6);
  s += shade('M18 -22 Q18 26 0 32 Q44 30 44 -22 Z', '#000', .1);
  s += path('M44 -8 Q76 -8 70 14 Q64 30 40 24', 'none', 7);
  s += ell(0, -22, 44, 13, '#B5703A', 6);                                                 // chai
  s += path('M-26 -34 q8 -26 -6 -46 q-12 -18 4 -36 M6 -34 q10 -24 -4 -42 q-12 -18 4 -34', 'none', 6, '#fff', 'opacity=".9"');
  s += path('M-26 -34 q8 -26 -6 -46 q-12 -18 4 -36 M6 -34 q10 -24 -4 -42 q-12 -18 4 -34', 'none', 2.5, '#C7CCE0', 'opacity=".9"');
  return s;
}
function books() {
  let s = '', y = 0;
  [[COL.teal, 230, 36], [COL.red, 206, 34], [COL.indigo, 220, 38], [COL.turmeric, 188, 32]].forEach(([c, w, h], i) => {
    const o = i % 2 ? 8 : -6;
    s += `<g transform="translate(${o} ${y - h})">` + rect(0, 0, w, h, 6, c, 6) + rect(w - 12, 6, 12, h - 12, 3, '#FFF8E4', 4) + path(`M18 ${h / 2} H${w - 36}`, 'none', 4, '#fff', 'opacity=".6"') + `</g>`;
    y -= h;
  });
  return s;
}
function openBook() {
  return path('M0 36 Q60 4 120 30 V96 Q60 70 0 100 Z', '#FFF8E4', 6) + path('M240 36 Q180 4 120 30 V96 Q180 70 240 100 Z', '#FFF8E4', 6) +
    path('M0 100 Q60 74 120 100 Q180 74 240 100 V112 Q180 86 120 112 Q60 86 0 112 Z', '#E7DDBF', 5) +
    path('M16 46 Q50 28 104 46 M16 60 Q50 42 104 60 M16 74 Q50 56 104 74 M136 46 Q190 28 224 46 M136 60 Q190 42 224 60 M136 74 Q190 56 224 74', 'none', 3, '#7E86B8') +
    circ(60, 58, 0, 'none', 0) + path('M150 52 q18 -10 40 -2', 'none', 9, COL.turmeric, 'opacity=".5"');
}
function pencil() { return path('M0 0 H120', 'none', 18, INK) + path('M0 0 H120', 'none', 9, COL.gold) + path('M120 -5 L146 0 L120 5 Z', '#E7C79C', 4) + path('M-6 0 h-12', 'none', 16, '#E8697A'); }
function glasses() { return circ(0, 0, 26, 'rgba(180,210,240,.35)', 6) + circ(66, 0, 26, 'rgba(180,210,240,.35)', 6) + path('M26 -4 q7 -8 14 0', 'none', 5) + path('M-26 -2 l-30 -12 M92 -2 l30 -12', 'none', 5); }

// arms given as wrist targets: {L:[x,y], R:[x,y], hl:'open', hr:'point', bend:30}
function customArms(a, shL, shR, w0, w1, skin, sh, sleeve, hs) {
  let s = '';
  [['L', shL, -1], ['R', shR, 1]].forEach(([k, sp, sx]) => {
    const to0 = a[k]; if (!to0) return;
    const mxl = hs > 1 ? 300 : 215, d0 = Math.hypot(to0[0] - sp[0], to0[1] - sp[1]) || 1, cl = Math.min(1, mxl / d0), to = [sp[0] + (to0[0] - sp[0]) * cl, sp[1] + (to0[1] - sp[1]) * cl];
    const dx = to[0] - sp[0], dy = to[1] - sp[1], len = Math.hypot(dx, dy) || 1, b = (a.bend ?? 30) * (k === 'L' ? 1 : -1);
    const el = [sp[0] + dx / 2 - dy / len * b, sp[1] + dy / 2 + dx / len * b];
    const f = 0.55, mx = (p, q, t) => p + (q - p) * t;
    const hk = a['h' + k.toLowerCase()] || 'open', grip = hk && typeof hk === 'object';
    const ang = Math.atan2(to[1] - el[1], to[0] - el[0]) * 180 / Math.PI - 90;
    let wr = to;
    if (grip) { const dl = Math.hypot(to[0] - el[0], to[1] - el[1]) || 1; wr = [to[0] - (to[0] - el[0]) / dl * 30 * hs, to[1] - (to[1] - el[1]) / dl * 30 * hs]; }
    s += limb([sp, el, wr], w0, w1, skin);
    s += limb([sp, [mx(sp[0], el[0], .5), mx(sp[1], el[1], .5)], [mx(sp[0], el[0], .9), mx(sp[1], el[1], .9)]], w0 + 8, w0 + 4, sleeve);
    s += at(wr[0], wr[1], hs, ang, hand(grip && hk.wa !== undefined ? { ...hk, a: hk.wa - ang } : hk, skin, sh));
  });
  return s;
}

// ---- side (profile) views, facing right; flip with scale(-1,1) ----
function sideHead(kind, mood = 'smile') {
  const girl = kind === 'girl', sk = girl ? COL.skinD : COL.skinM, ss = girl ? COL.skinDs : COL.skinMs;
  let s = '';
  if (!girl) s += circ(-62, -92, 34, COL.hair, 6) + path('M-84 -104 q22 -16 44 0', 'none', 4, COL.hairHi);
  else {
    const br = 'M-60 -10 Q-98 40 -84 100 Q-80 130 -90 160';
    s += path(br, 'none', 34, INK) + path(br, 'none', 22, COL.hair) + path('M-86 60 l8 8 M-84 100 l7 8', 'none', 3, COL.hairHi) + circ(-90, 166, 11, COL.red, 5);
  }
  s += path('M-26 62 Q-24 100 -54 146 L48 146 Q24 100 30 62 Z', sk, 6) + shade('M-26 62 Q-24 100 -54 146 L-20 146 Q-14 100 -10 62 Z', '#000', .1) + shade('M-20 70 Q10 96 30 72 L30 62 L-26 62 Z', '#000', .16);
  s += path('M-70 -20 C-74 -80 -30 -104 14 -100 C60 -92 74 -60 74 -36 C76 -24 90 -8 96 10 C100 20 88 26 80 26 C82 34 80 40 78 44 C80 52 76 58 72 62 C72 78 56 96 30 100 C-10 104 -56 90 -66 50 C-70 30 -70 0 -70 -20 Z', sk, 6);
  s += shade('M-30 60 C0 98 56 96 72 62 C72 78 56 96 30 100 C-10 104 -40 90 -30 60 Z');
  s += ell(-14, 16, 14, 20, sk, 6) + circ(-14, 40, 5, COL.gold, 3.5);
  s += path('M72 -50 C62 -98 6 -112 -44 -92 C-92 -70 -88 4 -68 48 C-60 64 -56 74 -62 84 L-26 74 L-30 0 C-24 -30 40 -52 72 -50 Z', COL.hair, 6);
  if (girl) s += path('M30 -86 l22 12', 'none', 8, COL.gold) + path('M70 -48 q10 8 4 22 q-18 -10 -20 -26 Z', COL.hair, 5);
  s += circ(76, -28, 5, COL.red, 0);
  s += ell(46, 36, 15, 9, COL.blush, 0, 'opacity=".5"');
  const wide = mood === 'awe' || mood === 'surprise', shut = mood === 'laugh';
  if (shut) s += path('M38 -12 q12 -14 26 0', 'none', 6) + path('M34 -38 q18 -12 36 -2', 'none', 6);
  else s += ell(52, -14, 12, wide ? 17 : 14, '#fff', 5) + circ(58, -12, 7, '#3A2418', 0) + circ(61, -17, 2.6, '#fff', 0) + path(`M34 ${wide ? -46 : -38} q18 -10 36 -2`, 'none', 6);
  if (mood === 'awe' || mood === 'surprise') s += ell(88, 54, 8, 11, '#5A1D2B', 6);
  else if (mood === 'laugh') s += path('M70 48 Q88 80 100 46 Z', '#5A1D2B', 6) + ell(88, 62, 8, 5, '#E8697A', 0);
  else if (mood === 'pumped') s += path('M68 50 Q86 72 98 46 Z', '#fff', 5);
  else s += path('M72 54 Q86 62 96 50', 'none', 5);
  return s;
}
function sideBody(kind, arms = {}, mood = 'smile', o = {}) {
  const girl = kind === 'girl';
  let s = '';
  LOOK = [0, 0];
  const legC = girl ? COL.red : COL.turmeric, w = girl ? [30, 24] : [44, 34], k = girl ? 0.62 : 1;
  s += limb([[-8, -230 * k], [-16, -120 * k], [-10, -14]], w[0], w[1], legC) + limb([[2, -230 * k], [8, -120 * k], [18, -14]], w[0], w[1], legC);
  s += ell(0, 8, girl ? 30 : 38, 13, COL.maroonS, 6) + ell(34, 8, girl ? 34 : 42, 14, COL.maroonS, 6);
  const hipY = girl ? -143 : -230;
  s += `<g transform="rotate(${o.bendDeg || 0} 0 ${hipY})">`;
  const sh = girl ? [[-2, -258], [8, -258]] : [[-4, -386], [10, -388]], sl = girl ? COL.gold : (o.coat ? '#F4F6FF' : COL.maroon), sk = girl ? COL.skinD : COL.skinM, ss = girl ? COL.skinDs : COL.skinMs;
  const farArm = { R: arms.R, hr: arms.hr, bend: arms.bend }, nearArm = { L: arms.L, hl: arms.hl, bend: arms.bend };
  s += customArms(farArm, sh[0], sh[1], girl ? 28 : 38, girl ? 22 : 28, sk, ss, sl, girl ? 0.95 : 1.2);
  if (girl) s += path('M-36 -268 Q0 -292 38 -268 Q46 -200 42 -170 Q48 -140 50 -118 Q0 -96 -50 -118 Q-46 -140 -42 -170 Q-46 -220 -36 -268 Z', COL.gold, 6) + path('M-50 -118 Q0 -96 50 -118 L48 -104 Q0 -82 -48 -104 Z', COL.red, 4);
  else s += (o.coat ? path('M-56 -396 Q-70 -300 -64 -180 Q0 -160 66 -180 Q70 -300 56 -396 Q0 -424 -56 -396 Z', '#F4F6FF', 6) : path('M-50 -396 Q0 -424 52 -396 Q62 -300 56 -250 Q60 -228 62 -200 Q0 -178 -62 -200 Q-58 -230 -56 -260 Q-60 -330 -50 -396 Z', COL.maroon, 6) + shade('M20 -410 Q52 -396 52 -396 Q62 -300 56 -250 L62 -200 Q30 -190 20 -190 Z', '#000', .16) + path('M-62 -200 Q0 -178 62 -200 L58 -184 Q0 -162 -58 -184 Z', COL.gold, 4) + path('M-48 -396 Q-92 -300 -82 -180 Q-60 -260 -28 -380 Z', COL.teal, 6));
  s += customArms(nearArm, sh[0], sh[1], girl ? 28 : 38, girl ? 22 : 28, sk, ss, sl, girl ? 0.95 : 1.2);
  GOG = !!o.goggles;
  s += at(girl ? 2 : 4, girl ? -380 : -520, girl ? 0.76 : 0.9, o.tilt || 0, sideHead(kind, mood));
  GOG = false;
  s += `</g>`;
  return o.lean ? at(0, 0, 1, o.lean, s) : s;
}
