// People in profile. Local units: head height ~100 (crown y -58, chin y 51), facing +x. Body proportions in head units:
// adult 7.5 heads, child 5.5. Shoulders ~1.1 heads below head centre, elbow ~2.6, waist ~3.2.
const SKIN = { mother: ['#a46c46', '#e7ad7a'], child: ['#b47c52', '#f2c08e'], sci: ['#9c6440', '#dca070'], sage: ['#8a5430', '#d8955a'], boy: ['#9c5e38', '#e6a66c'] };
function headPath(n) { // n = nose length (child ~.55)
  const nx = 38 + 13 * n, ny = 6 + 7 * n;
  return `M-20 96C-22 60,-26 46,-30 34C-46 18,-48 -22,-34 -40C-20 -58,12 -60,26 -46C34 -38,38 -26,38 -16C39 -12,40 -9,38 -6C${39 + 3 * n} 0,${nx - 4} ${ny - 5},${nx} ${ny}C${nx - 1} ${ny + 4},${nx - 6} ${ny + 5},41 18C43 21,43 24,41 25C40 26,40 27,41 28C42 31,40 33,38 34C37 36,38 40,38 43C37 49,30 52,22 51C16 51,14 56,14 62C14 70,15 84,16 96Z`;
}
function facePath(n) { return 'M26 -46' + headPath(n).split('C-20 -58,12 -60,26 -46')[1].replace(/Z$/, ''); }
function fig(c, x, y, s, dir, rot, fn) { c.save(); c.translate(x, y); c.rotate(rot || 0); c.scale(s * (dir || 1), s); fn(1 / s); c.restore(); }
// light: 'front' = key light on the face side, 'back' = backlit (rim only)
function profile(c, x, y, s, o = {}) {
  const sk = o.skin || SKIN.mother, n = o.nose == null ? 1 : o.nose, rim = o.rim || '#ffd9a0', H = headPath(n), hc = o.hairCol || '#120a10';
  fig(c, x, y, s, o.dir, o.rot, (lw) => {
    if (o.hair === 'bun') { wash(c, 'M-61 -18a17 17 0 1 0 34 0a17 17 0 1 0 -34 0Z', hc); ink(c, 'M-58 -26Q-44 -14 -30 -22M-60 -14Q-46 -4 -32 -12', { w: lw, col: '#5a4a64', glow: 0, pass: 1, alpha: .8 });
      for (let i = 0; i < 9; i++) { const a = -1.2 + i * .33; wash(c, `M${-44 + Math.cos(a) * 19} ${-18 + Math.sin(a) * 19}a2.6 2.6 0 1 0 1 0Z`, '#fff8ec'); } } // jasmine gajra
    if (o.hair === 'bob') { wash(c, 'M-34 -50C-70 -40,-78 20,-70 64C-60 76,-40 74,-26 62C-34 30,-30 0,-20 -20Z', hc); ink(c, 'M-56 -20C-64 20,-62 50,-56 68M-44 -10C-50 24,-48 50,-42 66', { w: 1, col: '#fff6d0', glow: 0, pass: 1, alpha: .6 }); }
    if (o.hair === 'long') { wash(c, 'M-30 -50C-80 -46,-104 10,-96 70C-80 50,-62 40,-40 30Z', hc); wash(c, 'M-40 10C-70 40,-84 70,-70 110C-60 80,-44 60,-30 40Z', hc); }
    const lit = o.light === 'back' ? [[0, sk[0]], [1, sk[0]]] : [[0, sk[0]], [.55, sk[0]], [1, sk[1]]];
    wash(c, H, lin(c, -46, 0, 52, 0, lit));
    if (o.light !== 'back') wash(c, H, rad(c, 40, 0, 0, 46, [[0, 'rgba(255,230,190,.35)'], [1, 'rgba(255,230,190,0)']]), { comp: 'lighter' });
    wash(c, 'M10 4a13 10 0 1 0 26 0a13 10 0 1 0 -26 0Z', 'rgba(210,80,80,.22)', { blur: 4 });
    ink(c, H, { w: lw * 1.3, col: '#2a1410', glow: 0, pass: 1, alpha: .55 });
    ink(c, facePath(n), { w: lw * 2, col: rim, glow: 6 }); // rim light along forehead, nose, lips, chin
    wash(c, 'M-4 -8C-14 -10,-16 8,-6 15C-3 11,-1 3,-4 -8Z', sk[0]); ink(c, 'M-4 -8C-14 -10,-16 8,-6 15M-7 -2Q-10 3 -7 8', { w: lw, col: '#3a1a10', glow: 0, pass: 1, alpha: .8 });
    ink(c, 'M-2 32C8 44,16 49,24 51', { w: lw * .8, col: '#3a1a10', glow: 0, pass: 1, alpha: .35 });
    // eye
    let e = o.eyes || 'open'; if (e !== 'closed' && o.blink !== false && ((E.t || 0) + (o.bph || 0)) % 4.1 < .13) e = 'closed';
    if (e === 'closed') { ink(c, 'M21 -5Q27 0 33 -5', { w: lw * 1.8, col: '#1a0a08', glow: 0, pass: 1 }); ink(c, 'M31 -3l1.5 3M27 -2l.5 3.2M23 -3l-.5 3', { w: lw * .9, col: '#1a0a08', glow: 0, pass: 1 }); }
    else { const top = e === 'sleepy' ? -6.5 : -10; wash(c, `M21 -5Q27 ${top} 33 -5Q27 -1 21 -5Z`, '#fbf2e2');
      c.save(); c.clip(P(`M21 -5Q27 ${top} 33 -5Q27 -1 21 -5Z`).p); c.fillStyle = '#20100a'; c.beginPath(); c.ellipse(30 + (o.gaze || 0), -4.6, 2.8, 3.6, 0, 0, 6.3); c.fill(); c.restore();
      wash(c, 'M30.6 -6.4a.9 .9 0 1 0 1.8 0a.9 .9 0 1 0 -1.8 0Z', '#fff');
      ink(c, `M20.5 -5Q27 ${top - .5} 33.5 -5.5`, { w: lw * 1.8, col: '#1a0a08', glow: 0, pass: 1 }); ink(c, 'M33 -6l2.5 -2M31.5 -7.5l1.5 -2.6', { w: lw * .9, col: '#1a0a08', glow: 0, pass: 1 }); }
    ink(c, o.brow || 'M18 -15Q28 -19 36 -13', { w: lw * 2, col: o.browCol || (hc === '#eae4d8' ? '#d8d0c0' : '#1a0a08'), glow: 0, pass: 1 });
    ink(c, `M${38 + 3 * n} ${10 + 4 * n}Q${41 + 3 * n} ${13 + 4 * n} ${44 + 3 * n} ${11 + 4 * n}`, { w: lw, col: '#4a2014', glow: 0, pass: 1 });
    let m = o.mouth || 'closed'; if (o.talk && E.spk === o.talk && E.amp > .12) m = E.amp > .35 ? 'open' : 'smile';
    if (m === 'open') wash(c, 'M41 25L35 26.5L40.5 30Z', '#4a1014'); else if (m === 'smile') ink(c, 'M41 27Q38 29 34.5 26', { w: lw * 1.2, col: '#5a1a14', glow: 0, pass: 1 }); else ink(c, 'M41 26.6L36 27.2', { w: lw * 1.1, col: '#5a1a14', glow: 0, pass: 1 });
    if (o.bindi) wash(c, 'M34.5 -24a1.8 1.8 0 1 0 3.6 0a1.8 1.8 0 1 0 -3.6 0Z', '#c8202a');
    // hair cap over the skull, ear left showing
    if (o.hair && o.hair !== 'bald') { const blond = hc !== '#120a10' && hc !== '#eae4d8'; const cap = 'M31 -38C22 -60,-22 -66,-42 -40C-54 -22,-52 14,-34 40C-30 26,-26 12,-18 4C-16 -6,-12 -14,-4 -20C8 -28,20 -30,31 -38Z';
      wash(c, cap, hc); wash(c, cap, lin(c, 30, -40, -40, 20, [[0, 'rgba(255,200,150,.12)'], [.4, 'rgba(255,200,150,0)']]), { comp: 'lighter' });
      ['M28 -40C10 -56,-20 -56,-36 -36', 'M20 -36C2 -48,-22 -46,-34 -24', 'M8 -30C-8 -38,-26 -32,-34 -10'].forEach((d, i) => ink(c, d, { w: lw * .9, col: hc === '#eae4d8' || blond ? '#fff6dc' : '#6a5a7a', glow: 0, pass: 1, alpha: .6, seed: i }));
      ink(c, 'M31 -38C22 -60,-22 -66,-42 -40', { w: lw * 1.6, col: rim, glow: 5, alpha: .8 }); }
    if (o.hair === 'knot' || o.hair === 'jata') { const r = o.hair === 'jata' ? 15 : 10; wash(c, `M${-12 - r} -62a${r} ${r * .85} 0 1 0 ${2 * r} 0a${r} ${r * .85} 0 1 0 ${-2 * r} 0Z`, hc); ink(c, `M${-12 - r} -62a${r} ${r * .85} 0 1 0 ${2 * r} 0`, { w: lw * 1.3, col: rim, glow: 4 }); }
    if (o.glasses) { ink(c, 'M22 -5a7.5 6 0 1 0 15 0a7.5 6 0 1 0 -15 0M22 -5L-4 -6', { w: lw * 1.2, col: '#f0e6c8', glow: 3 }); }
    if (o.beard) { const B = 'M-4 12C-10 46,6 80,32 112C42 88,47 62,42 32C36 36,30 42,22 46C12 40,4 28,-4 12Z'; wash(c, B, '#e6e0d2'); for (let i = 0; i < 8; i++) ink(c, `M${2 + i * 5} ${26 + i * 2}C${4 + i * 5} 60,${10 + i * 4} 84,${18 + i * 3} 104`, { w: lw * .8, col: '#9a8e7c', glow: 0, pass: 1, alpha: .7, seed: i });
      ink(c, B, { w: lw * 1.4, col: rim, glow: 5 }); wash(c, 'M41 19C45 27,34 31,22 27C30 26,36 23,41 19Z', '#efe8da'); ink(c, 'M41 19C45 27,34 31,22 27', { w: lw, col: '#fff', glow: 2 }); }
  });
}
// side-view hand, wrist at origin, fingers along +x
function handS(c, x, y, ang, s, sk, dir) {
  fig(c, x, y, s, dir, ang, (lw) => { const Hd = 'M0 -6C8 -8,16 -8,25 -6C29 -5,30 -2,27 -1C29 0,29 3,26 3C20 4,14 4,9 5C12 8,11 12,6 10C3 9,1 8,-1 6Z';
    wash(c, Hd, lin(c, 0, 8, 10, -8, [[0, sk[0]], [1, sk[1]]])); ink(c, Hd, { w: lw * 1.2, col: '#ffdcae', glow: 3, alpha: .8 }); ink(c, 'M12 -1L26 -1M12 2.5L25 2', { w: lw * .7, col: '#5a2a14', glow: 0, pass: 1, alpha: .6 }); });
}
