function rnd(s){ s=Math.sin(s*127.1+311.7)*43758.5453; return s-Math.floor(s); }
// limb with a sleeve over the first part
function sleeved(pts, w0, w1, skin, sleeve, frac) {
  const pt = (t) => { const u=1-t; return [u*u*pts[0][0]+2*u*t*pts[1][0]+t*t*pts[2][0], u*u*pts[0][1]+2*u*t*pts[1][1]+t*t*pts[2][1]]; };
  const m = pt(frac * .5), e = pt(frac);
  return limb(pts, w0, w1, skin) + limb([pts[0], m, e], w0 + 10, w0 + 6, sleeve);
}

function scene1(p = {}) {
  const br = p.b || 0, tt = p.t || 0, up = p.up || 0, arm = p.arm || 0, lap = p.lap || 0, UP = (v) => mix(0, v, up);
  let s = `<g filter="url(#calm)">`;
  s += `<rect width="1080" height="1920" fill="url(#wall)"/>`;
  // window, curtains, daylight
  s += rect(90, 150, 360, 470, 16, '#BFE3F2', 8) + path('M270 150 V620 M90 385 H450', 'none', 8);
  s += circ(380, 240, 32, '#FFE17A', 0) + path('M130 520 q60 -50 120 -10 t140 -30', 'none', 12, '#fff', 'opacity=".8"');
  s += path('M40 130 Q110 400 60 690 L20 690 L20 130 Z', COL.turmeric, 7) + path('M500 130 Q430 400 480 690 L520 690 L520 130 Z', COL.turmeric, 7);
  s += `<path d="M90 620 L450 620 L820 1500 L60 1500 Z" fill="#FFF6C8" opacity=".35"/>`;
  s += circ(800, 290, 88, '#fff', 8) + path('M800 290 V234 M800 290 L846 314', 'none', 8) + path('M722 268 l-14 -6 M878 268 l14 -6', 'none', 4);
  s += rect(640, 500, 380, 14, 4, '#9C6232', 6);
  [[COL.red, 650, 420, 40], [COL.teal, 694, 436, 36], [COL.indigo, 734, 410, 44], [COL.turmeric, 782, 442, 34]].forEach(b => (s += rect(b[1], b[2], b[3], 500 - b[2], 4, b[0], 6)));
  s += `<rect y="1520" width="1080" height="400" fill="#C99A62"/>`;
  for (let i = 0; i < 5; i++) s += path(`M0 ${1580 + i * 80} H1080`, 'none', 4, '#A97A44');
  // back table legs, chair (legs, seat, back), her lower body: all visible under the table
  s += rect(235, 1300, 44, 270, 8, '#8A5528', 7) + rect(800, 1300, 44, 270, 8, '#8A5528', 7);
  s += rect(330, 1380, 22, 330, 6, '#6B3F22', 7) + rect(728, 1380, 22, 330, 6, '#6B3F22', 7);
  s += path('M300 1000 Q290 740 340 680 Q540 640 740 680 Q790 740 780 1000 Z', '#7A4A2A', 7);
  s += rect(320, 1360, 440, 34, 10, '#8A5528', 7);
  s += limb([[450, 1400], [436, 1540], [440, 1684]], 66, 46, COL.turmeric) + limb([[640, 1400], [654, 1540], [650, 1684]], 66, 46, COL.turmeric);
  s += path('M372 1694 Q440 1650 500 1694 Q440 1716 372 1694 Z', COL.maroonS, 7) + path('M580 1694 Q650 1650 710 1694 Q650 1716 580 1694 Z', COL.maroonS, 7);
  s += path('M360 1330 Q350 1400 380 1450 Q540 1480 700 1450 Q730 1400 720 1330 Z', COL.maroon, 7);
  // slumped torso behind the table (sits up when she wakes)
  s += `<g transform="translate(0 ${-up * 34})">`;
  s += path('M310 1140 Q300 990 400 950 Q540 925 680 950 Q780 990 770 1140 L720 1340 L360 1340 Z', COL.maroon, 7);
  s += shade('M620 940 Q780 990 770 1140 L720 1340 L630 1340 Z', '#000', .16);
  s += path('M660 950 Q800 1010 780 1140 Q730 1040 650 990 Z', COL.teal, 7);
  s += `</g>`;
  // table (narrower, so the hands can hang past its ends)
  s += path('M120 1040 H960 L990 1270 H90 Z', '#D8995A', 8);
  for (let i = 0; i < 4; i++) s += path(`M${130 + i * 8} ${1075 + i * 52} H${950 - i * 8}`, 'none', 3, '#B9783E');
  s += rect(90, 1270, 900, 64, 14, '#B9783E', 8);
  s += rect(130, 1334, 64, 370, 10, '#9C6232', 8) + rect(886, 1334, 64, 370, 10, '#9C6232', 8);
  // props, all well inside the table
  s += at(mix(140, 330, lap), mix(1108, 1150, lap), mix(0.78, 0.92, lap), 0, laptop());
  s += at(380, 1112, 0.62, 0, openBook());
  s += at(700, 1112, 0.8, 0, books()) + at(668, 1010, 0.46, -4, openBook());
  s += at(880, 1138, 0.6, 0, chai());
  s += at(430, 1070, 0.5, 0, glasses());
  // her back and shoulders slumped forward onto the table
  s += `<g opacity="${1 - cl(up * 2.2)}" transform="translate(0 ${-br * 4 - up * 40})">` + path('M330 1160 Q316 1050 410 1018 Q540 996 670 1018 Q764 1050 750 1160 Z', COL.maroon, 7) + shade('M640 1016 Q764 1050 750 1160 L640 1160 Z', '#000', .16) + path('M440 1030 Q540 1052 640 1030', 'none', 5, COL.gold) + `</g>`;
  // arms flopped across the table, hands hanging off the ends
  const shy = mix(1100, 985, up), eL = lp2([130, 1236], [330, 1180], arm), eR = lp2([950, 1236], [580, 1150], arm);
  const cL = [mix(250, 275, arm), mix(1175, 1135, arm)], cR = [mix(830, 810, arm), mix(1175, 1115, arm)];
  s += sleeved([[385, shy], cL, eL], 46, 36, COL.skinM, COL.maroon, .5) + sleeved([[695, shy], cR, eR], 46, 36, COL.skinM, COL.maroon, .5);
  const hAng = (c, e) => Math.atan2(e[1] - c[1], e[0] - c[0]) * 180 / Math.PI - 90;
  s += at(eL[0], eL[1] + 6, 1.15, hAng(cL, eL), hand(arm > 0.8 ? 'open' : 'limp')) + at(eR[0], eR[1] + 6, 1.15, hAng(cR, eR), hand(arm > 0.8 ? 'open' : 'limp'));
  s += at(300, 1246, 0.9, -3, pencil());
  // head flat on the table, tilted, snoring + a puddle of drool
  s += ell(612, 1243, 14, 4, '#BFE3F2', 2.5, 'opacity=".9"');
  MOUTH = p.m ?? 0.5;
  const hy = mix(1120, 720, up) - br * 6 * (1 - up), mood = up < 0.18 ? 'snore' : up < 0.6 ? 'tired' : 'pumped';
  if (up > 0.2) s += rect(512, hy + 60, 56, 150 * sm(0.2, 0.6, up), 14, COL.skinMs, 6);
  s += at(540, hy, mix(1.12, 1.0, up), mix(-9, 0, up) + br * 0.5 * (1 - up), momHead(mood));
  s += `</g>`;
  s += [0, 1, 2].map((i) => { const u = ((tt / 2.4 + i / 3) % 1), o = Math.sin(u * Math.PI); return `<text x="${660 + i * 60 + u * 30}" y="${1000 - u * 190 - i * 40}" font-family="Rozha One,serif" font-size="${84 - i * 20}" fill="${INK}" opacity="${o * 0.85 * (1 - cl(up * 4))}">${i ? 'z' : 'Z'}</text>`; }).join('');
  s += `<text x="560" y="630" font-family="Mukta,sans-serif" font-weight="700" font-size="48" fill="${INK}" opacity="${0.75 * (1 - cl(up * 4))}" transform="rotate(-5 560 630)">khrrrr…</text>`;
  s += `<rect width="1080" height="1920" filter="url(#grain)" opacity=".5" style="mix-blend-mode:multiply"/>`;
  return s;
}

function scene2(t = 0) {
  let s = `<g filter="url(#trip)">`;
  s += `<rect x="-60" y="-60" width="1200" height="2040" fill="url(#dreamSky)"/>`;
  const bands = ['#5B4BB7', '#0F8E88', '#D7372B', '#E8A317', '#7B2E8C'];
  for (let i = 0; i < 9; i++) {
    const y = 120 + i * 210, a = 60 + 40 * rnd(i + 1), ph = rnd(i + 9) * 6.28 + t;
    s += `<path d="M-60 ${y} Q200 ${y - a * Math.sin(ph)} 540 ${y + 30} T1140 ${y - 20} V${y + 180} Q800 ${y + 140 + a} 540 ${y + 200} T-60 ${y + 170} Z" fill="${bands[i % 5]}" opacity=".28"/>`;
  }
  s += `<circle cx="820" cy="300" r="260" fill="url(#sunGlow)"/>` + at(830, 300, 0.7, 8, laptop().replace(/url\(#sunGlow\)/, 'none'));
  for (let i = 0; i < 26; i++) s += circ(40 + rnd(i * 3) * 1000, 60 + rnd(i * 5 + 1) * 1800, 4 + rnd(i) * 9, '#FFE9A0', 0, 'opacity=".8"');
  [[150, 520, 70], [940, 1010, 60], [120, 1500, 54]].forEach(([x, y, r]) => (s += circ(x, y, r, 'rgba(255,255,255,.18)', 6) + circ(x + r * .2, y - r * .1, r * .32, '#7B2E8C', 5)));
  s += at(950, 600, 0.7, 18, books()) + at(110, 1020, 0.6, -22, openBook());
  const cx = 540, A = 230, lam = 330, y0 = 60, y1 = 1860, sa = [], sb = [];
  const rc = ['#FFE17A', '#7FE3D6', '#FF8FA3', '#B9A6FF'], L = ['A', 'T', 'C', 'G'];
  for (let y = y0; y <= y1; y += 20) {
    const ph = (y / lam) * Math.PI * 2 + t * .6, sw = 60 * Math.sin(y / 500 + t * .4);
    sa.push([cx + sw + A * Math.sin(ph), y]); sb.push([cx + sw - A * Math.sin(ph), y]);
  }
  let ri = 0;
  for (let y = y0 + 40; y <= y1; y += 80, ri++) {
    const ph = (y / lam) * Math.PI * 2 + t * .6, sw = 60 * Math.sin(y / 500 + t * .4);
    const xa = cx + sw + A * Math.sin(ph), xb = cx + sw - A * Math.sin(ph), m = (xa + xb) / 2, k = ri % 4, k2 = (k + 2) % 4;
    s += `<path d="M${xa} ${y} L${m} ${y}" stroke="${INK}" stroke-width="40" stroke-linecap="round"/><path d="M${xa} ${y} L${m} ${y}" stroke="${rc[k]}" stroke-width="28" stroke-linecap="round"/>`;
    s += `<path d="M${xb} ${y} L${m} ${y}" stroke="${INK}" stroke-width="40" stroke-linecap="round"/><path d="M${xb} ${y} L${m} ${y}" stroke="${rc[k2]}" stroke-width="28" stroke-linecap="round"/>`;
    s += `<text x="${(xa + m) / 2}" y="${y + 13}" font-family="Rozha One,serif" font-size="40" fill="${INK}" text-anchor="middle">${L[k]}</text><text x="${(xb + m) / 2}" y="${y + 13}" font-family="Rozha One,serif" font-size="40" fill="${INK}" text-anchor="middle">${L[k2]}</text>`;
  }
  const strand = (p, c) => { const d = 'M' + p.map(q => q[0].toFixed(1) + ' ' + q[1]).join(' L'); return `<path d="${d}" fill="none" stroke="${INK}" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".45" transform="translate(-6 -6)"/>`; };
  s += strand(sa, '#FF5C7A') + strand(sb, '#3ED3C6');
  for (let i = 0; i < 7; i++) s += `<path d="M-40 ${1800 + i * 24} Q270 ${1750 + i * 20 - 40 * Math.sin(t + i)} 540 ${1810 + i * 24} T1120 ${1790 + i * 24}" stroke="#7A4A2A" stroke-width="9" fill="none" opacity=".55"/>`;
  s += ell(540, 1790, 480, 44, '#FFE9A0', 8);
  s += at(300, 1790, 1.02, -4, momBody('awe', 'awe')) + at(790, 1790, 1.3, 5, girlBody('up', 'laugh'));
  [[470, 1000], [640, 960], [250, 960], [980, 1060]].forEach(([x, y]) => (s += `<path d="M${x} ${y - 26} L${x + 8} ${y - 8} L${x + 26} ${y} L${x + 8} ${y + 8} L${x} ${y + 26} L${x - 8} ${y + 8} L${x - 26} ${y} L${x - 8} ${y - 8} Z" fill="#fff" stroke="${INK}" stroke-width="4"/>`));
  s += `</g><rect width="1080" height="1920" filter="url(#grain)" opacity=".5" style="mix-blend-mode:multiply"/>`;
  return s;
}
