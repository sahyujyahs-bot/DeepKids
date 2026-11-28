// The wake-up scene: she sits up, smiling, pulls the laptop closer; the camera swishes to behind her; she types the address.
// front view = scene1() with up/arm/lap; back view drawn here. Clip time t: 0-3.4 front, 3.2-4.2 swish, 4.2-10.4 back.
function sceneWakeBack(t) {
  const tb = t - 4.2, type = 'app.deepkids.in', n = Math.floor(cl((tb - 1.0) / 3.3) * type.length), bob = n > 0 && n < type.length ? Math.sin(tb * 26) * 5 : 0;
  let s = `<rect width="1080" height="1920" fill="url(#wall)"/>`;
  // the room beyond the laptop: window, curtain, clock, shelf
  s += rect(110, 130, 360, 420, 16, '#BFE3F2', 8) + path('M290 130 V550 M110 340 H470', 'none', 8) + circ(400, 220, 30, '#FFE17A', 0);
  s += path('M60 110 Q130 330 80 590 L40 590 L40 110 Z', COL.turmeric, 7) + path('M520 110 Q450 330 500 590 L540 590 L540 110 Z', COL.turmeric, 7);
  s += circ(850, 250, 80, '#fff', 8) + path('M850 250 V200 M850 250 L890 272', 'none', 8) + rect(660, 420, 340, 14, 4, '#9C6232', 6);
  [[COL.red, 670, 350, 36], [COL.teal, 710, 364, 34], [COL.indigo, 748, 340, 40]].forEach((b) => (s += rect(b[1], b[2], b[3], 420 - b[2], 4, b[0], 6)));
  // the table, seen from behind her
  s += path('M0 1010 H1080 V1920 H0 Z', '#D8995A', 0) + path('M0 1010 H1080', 'none', 8) + [0, 1, 2, 3].map((i) => path(`M0 ${1100 + i * 140} H1080`, 'none', 3, '#B9783E')).join('');
  // laptop facing us: screen with a browser, keyboard below
  s += path('M300 1030 L1000 1030 L1070 1250 L230 1250 Z', '#B9BCD2', 7) + path('M230 1250 L1070 1250 L1070 1290 L230 1290 Z', '#8D90AC', 7) + [0, 1, 2].map((r) => [...Array(9)].map((_, c) => rect(300 + c * 80 - r * 12, 1060 + r * 56, 64, 36, 6, '#E8EAF6', 3)).join('')).join('');
  s += rect(300, 480, 640, 540, 20, '#2B2F55', 8) + rect(326, 504, 588, 490, 10, '#F6F2E2', 0);
  s += rect(326, 504, 588, 64, 10, '#E3E6F2', 0) + circ(356, 536, 9, '#FF5C7A', 0) + circ(386, 536, 9, '#FFC24A', 0) + circ(416, 536, 9, '#7FE3D6', 0);
  s += rect(446, 516, 440, 40, 10, '#fff', 3) + `<g font-family="Mukta,Arial,sans-serif" font-weight="700" font-size="26" fill="${INK}"><text x="462" y="545" opacity=".5">🔒</text><text x="500" y="545">${type.slice(0, n)}${tb > 1.0 && Math.floor(tb * 3) % 2 === 0 && n < type.length ? '|' : ''}</text></g>`;
  s += rect(350, 600, 540, 90, 12, COL.indigo, 0) + rect(350, 710, 255, 120, 12, '#BFE3F2', 0) + rect(635, 710, 255, 120, 12, '#FFE17A', 0) + rect(350, 850, 540, 110, 12, '#E9D8F8', 0);
  s += `<ellipse cx="620" cy="760" rx="430" ry="330" fill="url(#sunGlow)" opacity=".35"/>`;
  // her, from behind and a little to the side: hair, bun, one ear, the edge of a smiling cheek, shoulders and back
  s += path('M-80 1920 Q-60 1480 130 1360 Q330 1290 540 1370 Q720 1450 740 1920 Z', COL.maroon, 8) + shade('M420 1330 Q720 1450 740 1920 L520 1920 Z', '#000', .16);
  s += path('M80 1420 Q-20 1600 40 1920 L200 1920 Q150 1640 230 1440 Z', COL.teal, 7);
  s += rect(250, 1190, 130, 200, 40, COL.skinMs, 7);
  s += path('M130 1010 Q150 790 340 770 Q540 790 560 1010 Q570 1220 380 1260 Q150 1240 130 1010 Z', COL.hair, 8) + path('M200 900 Q300 850 420 900', 'none', 5, COL.hairHi) + path('M240 1000 q60 -40 160 0 M230 1090 q70 -34 190 0', 'none', 4, COL.hairHi);
  s += circ(330, 740, 84, COL.hair, 8) + path('M280 722 q50 -34 100 0', 'none', 5, COL.hairHi);
  s += ell(560, 1060, 34, 54, COL.skinM, 8) + circ(560, 1104, 8, COL.gold, 4);
  s += path('M566 1000 Q630 1050 612 1150 Q600 1210 540 1240', 'none', 10, COL.skinM) + path('M566 1000 Q630 1050 612 1150 Q600 1210 540 1240', 'none', 4, INK, 'opacity=".0"');
  // her arms reach forward to the keyboard; mitten hands tap (the left one comes out from behind her head)
  // typing hands seen from behind: flat, small, fingers pointing at the screen, wrists low (forearms slope down to the keys)
  const key = (x, y, ph) => { const dip = 5 * Math.max(0, Math.sin(tb * 20 + ph)) * (n > 0 && n < type.length ? 1 : 0); return [x, y + dip]; };
  const R = key(870, 1190, 0), L = key(730, 1200, 2);
  s += limb([[560, 1440], [800, 1470], [R[0] + 6, R[1] + 70]], 70, 48, COL.maroon) + limb([[470, 1440], [640, 1380], [L[0] - 6, L[1] + 70]], 60, 44, COL.maroon);
  s += limb([[R[0] + 6, R[1] + 64], [R[0], R[1] + 44], [R[0], R[1] + 22]], 42, 36, COL.skinM) + limb([[L[0] - 6, L[1] + 64], [L[0], L[1] + 44], [L[0], L[1] + 22]], 40, 34, COL.skinM);
  const flat = (x, y) => { const f = (dx, len) => hcap([x + dx, y + 8], [x + dx * 1.15, y - len], 22, INK) + hcap([x + dx, y + 8], [x + dx * 1.15, y - len], 15, COL.skinM); return f(-20, 46) + f(-7, 60) + f(6, 62) + f(19, 50) + `<ellipse cx="${x}" cy="${y + 12}" rx="34" ry="24" fill="${COL.skinM}" stroke="${INK}" stroke-width="5"/>`; };
  s += flat(R[0], R[1]) + flat(L[0], L[1]);
  return s;
}
function wakeFrame(t) {
  const sw = sm(3.2, 4.2, t), calm = (id) => document.getElementById(id);
  const up = sm(0.3, 2.0, t), arm = sm(1.5, 3.0, t), lap = sm(1.6, 3.2, t), br = Math.sin(t * 2.6);
  const zf = 1 + 0.18 * sm(0, 3.4, t);
  let front = '', back = '';
  if (t < 4.3) front = `<g transform="translate(${-1080 * sw} 0)" ${sw > 0 ? 'filter="url(#blurx)"' : ''}><g transform="translate(540 1000) scale(${zf}) translate(-540 -1000)">${scene1({ b: br * (1 - up), m: 0.5, t, up, arm, lap })}</g></g>`;
  if (t >= 3.2) { const z = 1 + 1.2 * sm(7.6, 10.4, t); back = `<g transform="translate(${1080 * (1 - sw)} 0)" ${sw < 1 ? 'filter="url(#blurx)"' : ''}><g transform="translate(540 960) scale(${z}) translate(${-(540 + 60 * (z - 1))} ${-(960 - 330 * (z - 1))})">${sceneWakeBack(t)}</g></g>`; }
  calm('A').innerHTML = front; calm('B').innerHTML = back;
  document.getElementById('blur').setAttribute('stdDeviation', `${Math.sin(Math.PI * sw) * 60} 0`);
}
