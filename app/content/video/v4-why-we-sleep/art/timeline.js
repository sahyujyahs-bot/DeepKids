// The film: global time T (s) -> scene, camera, transitions. Voice cue times must match ../voice/cues.json
const ez = E.ease, sg = E.seg;
const CUES = { child: 2.5, dolphin: 9.0, scientist: 21.8, fly: 36.6, sage: 49.4, mother: 69.0 };
const END = 90;
// camera: zoom z about focus (fx, fy), placed at screen centre
const camK = (z, fx, fy) => (c) => { c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy); };
const SHOTS = [
  { a: 0, b: 8.2, s: 'room', o: (l) => ({}), cam: (l) => camK(1.12 - .1 * sg(l, 0, 8), 300, 620), paint: true, fadeIn: 1.2 },
  { a: 8.0, b: 13.2, s: 'sea', o: (l) => ({ px: l * 7, brain: sg(l, 2.6, 3.4) * (1 - sg(l, 4.6, 5.0)) }), cam: (l) => camK(1.2 - .08 * sg(l, 0, 5), 280, 520), xf: .5 },
  { a: 12.9, b: 15.8, s: 'seaEye', o: () => ({}), cam: (l) => camK(1 + .3 * sg(l, 0, 2.9), 270, 470), xf: .35 },
  { a: 15.5, b: 20.8, s: 'sea', o: (l) => ({ px: 36 + l * 7, up: sg(l, 0, 4.8) }), cam: (l) => camK(1.12, 270, 480 - 50 * sg(l, 0, 5.3)), xf: .35 },
  { a: 20.5, b: 34.2, s: 'seminar', o: (l, T) => ({ split: sg(T, 28.9, 29.9), capA: sg(T, 23, 24) }), cam: (l) => camK(1.06 + .16 * sg(l, 0, 13.7), 250, 360), xf: .5 },
  { a: 33.8, b: 43.4, s: 'fly', o: (l) => ({ shake: 1 - sg(l, 2.0, 2.6), blur: 9 * (1 - sg(l, 0, 1.6)) }), cam: (l) => camK(1 + .22 * sg(l, 2.6, 9.6), 230, 470), xf: .5 },
  { a: 43.0, b: 47.8, s: 'room', o: () => ({}), cam: (l) => camK(1 + 15 * Math.pow(sg(l, .9, 4.8), 2.2), 505 - 0, 628), xf: .5, white: (l) => sg(l, 3.4, 4.8) },
  { a: 47.8, b: 67.2, s: 'ashram', o: (l, T) => ({ capA: sg(T, 50.5, 51.5) * (1 - sg(T, 65.8, 66.6)) }), cam: (l, T) => T < 66 ? camK(1 + 9 * Math.pow(1 - sg(l, 0, 4.2), 2.2) + .14 * sg(l, 4.2, 18), 282 - 12 * sg(l, 0, 4.2) - 70 * sg(l, 4.2, 18), 842 - 362 * sg(l, 0, 4.2) + 60 * sg(l, 4.2, 18)) : camK(1 + 11 * Math.pow(sg(T, 66, 67.2), 2.2), 282, 836), white: (l, T) => (1 - sg(l, 0, 1.2)) + sg(T, 66.6, 67.2) },
  { a: 67.2, b: 84, s: 'room', o: (l, T) => ({ asleep: T > 80.2 }), cam: (l, T) => T < 70 ? camK(1 + 12 * Math.pow(1 - sg(T, 67.2, 70), 2.2), 505 - 200 * sg(T, 67.2, 70), 628 + 10 * sg(T, 67.2, 70)) : camK(1 + .3 * sg(T, 70, 84), 305 + 15 * sg(T, 70, 84), 628 + 120 * sg(T, 70, 84)), white: (l) => 1 - sg(l, 0, 1.1) },
  { a: 82.6, b: END, s: 'end', o: (l) => ({ txt: sg(l, .8, 2.4), url: sg(l, 3, 4) }), cam: (l) => camK(1.3, 320, 748), xf: 1.4 },
];
window.shotsAt = (T) => SHOTS.filter((s) => T >= s.a && T < s.b);
window.TL = { SHOTS, CUES, END };
