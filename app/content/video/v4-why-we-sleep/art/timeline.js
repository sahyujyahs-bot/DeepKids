// The film: global time T (s) -> shots, camera, transitions, speech bubbles. Voice cues here must match voice/cues.json.
const ez = E.ease, sg = E.seg;
const CUES = { child: 2.0, dolphin: 7.0, scientist: 20.0, fly: 38.0, sage: 50.6, mother: 72.8 };
const END = 94.5;
const camK = (z, fx, fy) => (c) => { c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy); };
// where each speaker's bubble sits on screen (tail points to the mouth)
const BUB = { child: [300, 210, 330, 600], dolphin: [270, 600, 290, 420], scientist: [250, 720, 380, 430], fly: [270, 160, 270, 330], sage: [270, 150, 200, 360], mother: [290, 160, 270, 360] };
const SHOTS = [
  { a: 0, b: 6.4, s: 'room', o: () => ({}), cam: (l) => camK(1.12 - .1 * sg(l, 0, 6.4), 300, 620), paint: true },
  { a: 6.0, b: 11.1, s: 'sea', o: (l, T) => ({ px: l * 7, brain: sg(T, 8.4, 9.0) * (1 - sg(T, 10.7, 11.0)) }), cam: (l) => camK(1.18 - .06 * sg(l, 0, 5.1), 290, 520), xf: .5 },
  { a: 10.9, b: 12.9, s: 'seaEye', o: () => ({}), cam: (l) => camK(1 + .3 * sg(l, 0, 2), 270, 470), xf: .3 },
  { a: 12.7, b: 20.2, s: 'sea', o: (l) => ({ px: 30 + l * 5, u: sg(l, .2, 6.8) * .92 }), cam: (l) => camK(1.12, 285, 480 - 50 * sg(l, 0, 3.5) + 40 * sg(l, 4.5, 7.5)), xf: .3 },
  { a: 19.8, b: 34.4, s: 'seminar', o: (l, T) => ({ split: sg(T, 29.7, 30.7), capA: sg(T, 22, 23) }), cam: (l) => camK(1.06 + .14 * sg(l, 0, 14.6), 250, 360), xf: .5 },
  { a: 34.0, b: 37.5, s: 'lab', o: () => ({ shake: 1 }), cam: (l) => camK(1 + .35 * sg(l, .3, 3.5), 270, 560), xf: .4 },
  { a: 37.1, b: 44.6, s: 'fly', o: (l) => ({ shake: 1 - sg(l, .4, 1.0), blur: 7 * (1 - sg(l, 0, 1.0)) }), cam: (l) => camK(1.05 + .15 * sg(l, 1, 7.5), 270, 430), xf: .4 },
  { a: 44.2, b: 49.2, s: 'room', o: () => ({}), cam: (l) => camK(1 + 15 * Math.pow(sg(l, .8, 5), 2.2), 505, 628), xf: .5, white: (l) => sg(l, 3.6, 5) },
  { a: 49.2, b: 70.8, s: 'ashram', o: (l, T) => ({ capA: sg(T, 51, 52) * (1 - sg(T, 69, 69.6)) }), cam: (l, T) => T < 69.6 ? camK(1 + 9 * Math.pow(1 - sg(l, 0, 3.8), 2.2) + .06 * sg(l, 3.8, 20), 285 - 15 * sg(l, 0, 3.8) - 20 * sg(l, 3.8, 20), 770 - 290 * sg(l, 0, 3.8) + 30 * sg(l, 3.8, 20)) : camK(1 + 11 * Math.pow(sg(T, 69.6, 70.8), 2.2), 285, 764), white: (l, T) => (1 - sg(l, 0, 1.2)) + sg(T, 70.2, 70.8) },
  { a: 70.8, b: 89.4, s: 'room', o: (l, T) => ({ asleep: T > 88.0 }), cam: (l, T) => T < 73.4 ? camK(1 + 12 * Math.pow(1 - sg(T, 70.8, 73.4), 2.2), 505 - 200 * sg(T, 70.8, 73.4), 628 + 10 * sg(T, 70.8, 73.4)) : camK(1 + .3 * sg(T, 73.4, 89), 305 + 15 * sg(T, 73.4, 89), 628 + 120 * sg(T, 73.4, 89)), white: (l) => 1 - sg(l, 0, 1.1) },
  { a: 88.4, b: END, s: 'end', o: (l) => ({ txt: sg(l, .8, 2.4), url: sg(l, 3, 4) }), cam: () => camK(1.3, 320, 748), xf: 1.4 },
];
window.shotsAt = (T) => SHOTS.filter((s) => T >= s.a && T < s.b);
window.TL = { SHOTS, CUES, END, BUB };
