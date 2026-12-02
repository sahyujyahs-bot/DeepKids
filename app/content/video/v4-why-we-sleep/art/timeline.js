// The film: global time T (s) -> shots, camera, transitions, speech bubbles. Voice cues here must match voice/cues.json.
const ez = E.ease, sg = E.seg;
const CUES = { child: 2.0, dolphin: 7.0, scientist: 19.3, fly: 36.2, sage: 48.8, mother: 67.2 };
const END = 89.5;
const camK = (z, fx, fy) => (c) => { c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy); };
// where each speaker's bubble sits on screen (tail points to the mouth)
const BUB = { child: [300, 210, 330, 600], dolphin: [270, 150, 300, 330], scientist: [250, 720, 380, 430], fly: [270, 160, 270, 330], sage: [270, 150, 200, 360], mother: [290, 160, 270, 360] };
const SHOTS = [
  { a: 0, b: 6.4, s: 'room', o: () => ({}), cam: (l) => camK(1.12 - .1 * sg(l, 0, 6.4), 300, 620), paint: true },
  { a: 6.0, b: 10.7, s: 'sea', o: (l, T) => ({ px: l * 7, brain: sg(T, 8.3, 8.9) * (1 - sg(T, 10.4, 10.7)) }), cam: (l) => camK(1.18 - .06 * sg(l, 0, 4.7), 290, 520), xf: .5 },
  { a: 10.5, b: 12.6, s: 'seaEye', o: () => ({}), cam: (l) => camK(1 + .3 * sg(l, 0, 2.1), 270, 470), xf: .3 },
  { a: 12.4, b: 19.6, s: 'sea', o: (l) => ({ px: 30 + l * 5, u: sg(l, .2, 6.6) * .92 }), cam: (l) => camK(1.12, 285, 480 - 50 * sg(l, 0, 3.5) + 40 * sg(l, 4.5, 7)), xf: .3 },
  { a: 19.2, b: 32.9, s: 'seminar', o: (l, T) => ({ split: sg(T, 28.2, 29.2), capA: sg(T, 21, 22) }), cam: (l) => camK(1.06 + .14 * sg(l, 0, 13.7), 250, 360), xf: .5 },
  { a: 32.6, b: 36.0, s: 'lab', o: () => ({ shake: 1 }), cam: (l) => camK(1 + .35 * sg(l, .3, 3.4), 270, 560), xf: .4 },
  { a: 35.6, b: 42.8, s: 'fly', o: (l) => ({ shake: 1 - sg(l, .4, 1.0), blur: 7 * (1 - sg(l, 0, 1.0)) }), cam: (l) => camK(1.05 + .15 * sg(l, 1, 7.2), 270, 430), xf: .4 },
  { a: 42.4, b: 47.4, s: 'room', o: () => ({}), cam: (l) => camK(1 + 15 * Math.pow(sg(l, .8, 5), 2.2), 505, 628), xf: .5, white: (l) => sg(l, 3.6, 5) },
  { a: 47.4, b: 65.6, s: 'ashram', o: (l, T) => ({ capA: sg(T, 49.5, 50.5) * (1 - sg(T, 64.4, 65)) }), cam: (l, T) => T < 64.4 ? camK(1 + 9 * Math.pow(1 - sg(l, 0, 3.8), 2.2) + .14 * sg(l, 3.8, 17), 282 - 12 * sg(l, 0, 3.8) - 70 * sg(l, 3.8, 17), 842 - 362 * sg(l, 0, 3.8) + 60 * sg(l, 3.8, 17)) : camK(1 + 11 * Math.pow(sg(T, 64.4, 65.6), 2.2), 282, 836), white: (l, T) => (1 - sg(l, 0, 1.2)) + sg(T, 65, 65.6) },
  { a: 65.6, b: 83.2, s: 'room', o: (l, T) => ({ asleep: T > 81.6 }), cam: (l, T) => T < 68.2 ? camK(1 + 12 * Math.pow(1 - sg(T, 65.6, 68.2), 2.2), 505 - 200 * sg(T, 65.6, 68.2), 628 + 10 * sg(T, 65.6, 68.2)) : camK(1 + .3 * sg(T, 68.2, 83), 305 + 15 * sg(T, 68.2, 83), 628 + 120 * sg(T, 68.2, 83)), white: (l) => 1 - sg(l, 0, 1.1) },
  { a: 82.2, b: END, s: 'end', o: (l) => ({ txt: sg(l, .8, 2.4), url: sg(l, 3, 4) }), cam: () => camK(1.3, 320, 748), xf: 1.4 },
];
window.shotsAt = (T) => SHOTS.filter((s) => T >= s.a && T < s.b);
window.TL = { SHOTS, CUES, END, BUB };
