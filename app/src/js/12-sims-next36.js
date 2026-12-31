/* 3D scenes about the inside of the Earth, food chains and webs, and the family tree of life (lists:
   app/content/3d_sims/batch03.md and 08). Engine and the way a scene is written: 12-sim-engine.js. Shared pieces:
   12-sims-00-shared.js, life4Name and life4Lift (12-sims-life4.js), DEG (12-sims-seasons.js). Everything here that is not a
   scene starts with n36. The scenes are drawn flat, facing the child, in a space 10 wide and 5 tall. */

// the view for a flat scene: straight on, with the picture lifted clear of the text panel
const n36View = (S, far = 10.5) => {
  S.camera.position.set(0, 0, far);
  S.orbit.target.set(0, 0, 0);
  S.orbit.minDistance = far * 0.5;
  S.orbit.maxDistance = far * 1.7;
  life4Lift(S);
};
// a name tag of the size used in these scenes
const n36Tag = (S, text, at) => life4Name(S, text, at, 0.52);
// new words on a name tag, with the letters kept the same size (a tag is made for the words it starts with)
const n36Retag = (tag, text) => {
  tag.scale.multiplyScalar(Math.max(1, text.length / 12.5) / Math.max(1, tag.userData.text.length / 12.5));
  tag.userData.set(text);
};
// a plain colour that needs no light
const n36Flat = (T, color, opacity = 1) =>
  new T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity, depthWrite: opacity >= 1, side: T.DoubleSide });
// a shape put in the scene
const n36Add = (S, geo, mat, at = [0, 0, 0]) => {
  const mesh = simAt(new S.T.Mesh(geo, mat), ...at);
  S.scene.add(mesh);
  return mesh;
};
const n36Box = (S, size, color, at, opacity) =>
  n36Add(S, new S.T.BoxGeometry(...size), n36Flat(S.T, color, opacity), at);
const n36Disc = (S, r, color, at, opacity) =>
  n36Add(S, new S.T.CircleGeometry(r, 64), n36Flat(S.T, color, opacity), at);
const n36Ball = (S, r, color, at) => n36Add(S, new S.T.SphereGeometry(r, 20, 14), simMat(S.T, color, 0.6), at);
// many small balls drawn as one: gives put([[x, y, z, size], …]), which shows that many (size 1 when left out)
const n36Dots = (S, color, r, max) => {
  const { T } = S,
    mesh = new T.InstancedMesh(new T.SphereGeometry(r, 10, 8), simMat(T, color, 0.5), max),
    m = new T.Matrix4();
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  const put = (pts) => {
    pts.forEach(([x, y, z, s = 1], i) => mesh.setMatrixAt(i, m.makeScale(s, s, s).setPosition(x, y, z)));
    mesh.count = pts.length;
    mesh.instanceMatrix.needsUpdate = true;
  };
  put([]);
  return put;
};
// a rod that can be laid between two points again and again: gives lay([x, y, z], [x, y, z])
const n36Rod = (S, color, r) => {
  const { T } = S,
    rod = n36Add(S, new T.CylinderGeometry(r, r, 1, 10), simMat(T, color, 0.6));
  return (a, b) => simLay(T, rod, new T.Vector3(...a), new T.Vector3(...b));
};
// a simple body made of round parts: each part is [colour, [x, y, z], [wide, tall, deep]]; `size` makes all of it bigger.
// Gives the group
const n36Body = (S, parts, at, size = 1) => {
  const g = new S.T.Group();
  parts.forEach(([color, [x, y, z], [w, h, d]]) => {
    const part = simShape(S.T, new S.T.SphereGeometry(0.5, 18, 12), color, [x, y, z]);
    part.scale.set(w, h, d);
    g.add(part);
  });
  g.scale.setScalar(size);
  S.scene.add(simAt(g, ...at));
  return g;
};
// buttons of which one is chosen; marks the chosen one
const n36Chips = (S, names, start, pick) => {
  const mark = (i) => chips.forEach((b, j) => b.setAttribute("aria-pressed", i === j)),
    chips = S.buttons(names.map((name, i) => [name, () => (mark(i), pick(i))]));
  mark(start);
  return chips;
};
// the same "random" numbers every time
const n36Numbers = (seed, count) => Array.from({ length: count }, simRandom(seed));

/* ---------- inside the Earth ---------- */
// where the core begins and where its solid centre begins, as shares of the Earth's radius
const N36_CORE = 0.546,
  N36_CENTRE = 0.191;
// how fast an earthquake wave goes, in kilometres a second, at r (1 is the surface): faster the deeper it is in the
// mantle, slow again in the liquid core. Rounded from the real Earth
const n36WaveSpeed = (r, push, solidCentre) => {
  const deep = Math.sqrt(simSpan(1 - r, 0, 1 - N36_CORE));
  if (r >= N36_CORE) return push ? simMix(8, 13.7, deep) : simMix(4.5, 7.3, deep);
  return solidCentre && r < N36_CENTRE ? 11.1 : simMix(8, 10.3, simSpan(N36_CORE - r, 0, N36_CORE - N36_CENTRE));
};
// the path of one ray that leaves the earthquake `deg` degrees away from straight down: a list of [r, angle round the
// Earth, minutes], and where it comes up (degrees round from the earthquake, or -1 when it never does). The ray bends
// because the speed changes (the same rule as light in glass); a wiggle wave ends at the liquid
const n36Ray = (deg, push, solidCentre) => {
  const bend = Math.sin(deg * DEG) / n36WaveSpeed(1, push, solidCentre),
    STEP = 0.006,
    pts = [[1, 0, 0]];
  let r = 1,
    th = 0,
    dir = -1,
    t = 0;
  for (let n = 0; n < 2400; n++) {
    if (!push && r < N36_CORE) return { pts, lands: -1 };
    const v = n36WaveSpeed(r, push, solidCentre),
      lean = Math.min((bend * v) / r, 0.9999);
    if (lean >= 0.9999) dir = 1;
    r += dir * Math.max(Math.sqrt(1 - lean * lean), 0.03) * STEP;
    t += (STEP * 6371) / v / 60;
    if (r < 0.01) {
      // straight through the middle and out the other side
      r = 0.01;
      th += Math.PI;
      dir = 1;
    } else th += (lean * STEP) / r;
    pts.push([r, th, t]);
    if (r >= 1) return { pts, lands: th / DEG };
  }
  return { pts, lands: -1 };
};
// thin lines that are drawn again when they change: gives set([x, y, x, y, …]) with two points for each piece
const n36Lines = (S, color) => {
  const { T } = S,
    lines = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color }));
  lines.frustumCulled = false;
  S.scene.add(lines);
  return (flat) => {
    const xyz = new Float32Array((flat.length / 2) * 3);
    for (let i = 0; i < flat.length / 2; i++) xyz.set([flat[i * 2], flat[i * 2 + 1], 0.05], i * 3);
    lines.geometry.dispose();
    lines.geometry = new T.BufferGeometry();
    lines.geometry.setAttribute("position", new T.BufferAttribute(xyz, 3));
  };
};
SIMS["quake-shadow-zone"] = {
  title: "Earthquake waves and the shadow",
  run(S) {
    const [R, CX, CY] = [2.5, 0, -0.05],
      rays = {},
      // every ray of one kind of wave, worked out once
      fan = (push, solid) =>
        (rays[`${push}${solid}`] ||= [
          ...Array.from({ length: 45 }, (_, i) => 1 + i * 2),
          ...(push && solid ? [6.5, 7.5, 8, 8.5] : []),
        ].map((deg) => n36Ray(deg, push, solid))),
      drawP = n36Lines(S, 0x8fe9ff),
      drawS = n36Lines(S, 0xff9ad8),
      heard = [0x6b7280, 0x8fe9ff, 0xff9ad8, 0xffe066].map((color) => n36Dots(S, color, 0.11, 40)),
      at = (r, th, side) => [CX + R * r * Math.sin(th) * side, CY + R * r * Math.cos(th)],
      centre = n36Disc(S, R * N36_CENTRE, 0xfff3b0, [CX, CY, 0.02]),
      centreTag = n36Tag(S, "Solid centre", [CX, CY - 0.05, 0]);
    let minutes = 25,
      showP = true,
      showS = true,
      solid = false;
    n36Disc(S, R * 1.012, 0xd9c7a3, [CX, CY, 0]);
    n36Disc(S, R, 0x8a4b2a, [CX, CY, 0.005]);
    n36Disc(S, R * N36_CORE, 0xd9822b, [CX, CY, 0.01]);
    n36Ball(S, 0.13, 0xff3b30, [CX, CY + R, 0.1]);
    n36Tag(S, "Earthquake", [CX, CY + R + 0.33, 0]);
    n36Tag(S, "Mantle: solid", [CX - 1.75, CY - 0.1, 0]);
    n36Tag(S, "Liquid core", [CX, CY + 0.85, 0]);
    n36Tag(S, "Blue: push, P", [-4.4, 2.55, 0]);
    n36Tag(S, "Pink: wiggle, S", [-4.3, 1.9, 0]);
    n36Tag(S, "Yellow dot: both", [4.25, 2.55, 0]);
    n36Tag(S, "Grey dot: none", [4.35, 1.9, 0]);
    n36Tag(S, "Model: simple rays", [-4.1, -2.3, 0]);
    n36View(S);
    const draw = () => {
      const lists = [[], [], [], []],
        // the pieces of every ray that the wave has reached by now, on both sides of the Earth
        lines = (push) => {
          const flat = [];
          for (const { pts } of fan(push, solid))
            for (let i = 1; i < pts.length && pts[i][2] <= minutes; i++)
              for (const side of [-1, 1])
                flat.push(...at(pts[i - 1][0], pts[i - 1][1], side), ...at(pts[i][0], pts[i][1], side));
          return flat;
        },
        // has a wave of this kind come up near a place `deg` degrees round from the earthquake?
        came = (push, deg) =>
          fan(push, solid).some(({ pts, lands }) => Math.abs(lands - deg) < 4.5 && pts[pts.length - 1][2] <= minutes);
      drawP(showP ? lines(true) : []);
      drawS(showS ? lines(false) : []);
      for (let deg = 10; deg <= 180; deg += 10)
        for (const side of deg < 180 ? [-1, 1] : [1]) {
          const p = showP && came(true, deg),
            s = showS && came(false, deg);
          lists[p && s ? 3 : p ? 1 : s ? 2 : 0].push([...at(1.05, deg * DEG, side), 0.1]);
        }
      heard.forEach((put, i) => put(lists[i]));
      centre.visible = centreTag.visible = solid;
      S.say(
        minutes < 1.5
          ? "An earthquake has just begun at the top. Slide the minutes to send its waves through the Earth."
          : solid && showP
            ? "With a solid centre, a few push waves bounce into the quiet band. Inge Lehmann found them in 1936, and so found the inner core."
            : showS
              ? "Wiggle waves (S) end at the core, so the far side gets none. A wiggle cannot cross a liquid: the outer core must be liquid."
              : "Push waves (P) bend as they enter the core and leave a quiet band on each side. Nobody has seen inside: this is worked out from waves.",
      );
    };
    S.slider("Minutes", [0, 25, 25, 0.5], " min", (v) => ((minutes = v), draw()));
    S.toggle("Push, P", true, (on) => ((showP = on), draw()));
    S.toggle("Wiggle, S", true, (on) => ((showS = on), draw()));
    S.toggle("Solid centre", false, (on) => ((solid = on), draw()));
  },
};

SIMS["wiggle-meets-liquid"] = {
  title: "A push gets through, a wiggle does not",
  run(S) {
    const [COLS, GAP, LEFT, EDGE] = [44, 0.214, -4.6, 1.2],
      lanes = [1.25, -0.95],
      grains = [n36Dots(S, 0xf2c078, 0.075, COLS * 3), n36Dots(S, 0xf2c078, 0.075, COLS * 3)],
      liquid = n36Box(S, [5.4 - EDGE, 3.9, 0.1], 0x2f7fc4, [(5.4 + EDGE) / 2, 0.15, -0.2], 0.45),
      liquidTag = n36Tag(S, "Liquid", [3.3, -2.15, 0]),
      pulseTags = [n36Tag(S, "Squeeze", [0, 0, 0]), n36Tag(S, "Sideways shake", [0, 0, 0])],
      endTags = [n36Tag(S, "No S arrives", [4.2, 2.55, 0]), n36Tag(S, "No S arrives", [4.2, 0.4, 0])];
    let time = 2.5,
      wet = true;
    n36Box(S, [10.8, 3.9, 0.1], 0x7a4a2b, [0, 0.15, -0.3], 0.55);
    n36Tag(S, "Push wave, P", [-3.9, 2.55, 0]);
    n36Tag(S, "Wiggle wave, S", [-3.8, 0.4, 0]);
    n36Tag(S, "Solid rock", [-2.2, -2.15, 0]);
    n36Tag(S, "Model: grains", [0.6, -2.15, 0]);
    n36View(S);
    const draw = () => {
      // how far each wave has gone; the push is the faster one, and both go slower in the liquid
      const far = (speed) => {
          const x = LEFT + speed * time;
          return wet && x > EDGE ? EDGE + (x - EDGE) * 0.7 : x;
        },
        at = [far(1.4), far(0.8)],
        stopped = wet && at[1] > EDGE + 0.5;
      grains.forEach((put, lane) =>
        put(
          Array.from({ length: COLS * 3 }, (_, i) => {
            const x = LEFT + (i % COLS) * GAP,
              u = (x - at[lane]) / 0.45,
              bump = Math.exp(-u * u),
              // a wiggle fades where the liquid begins: its grains slide and do not pull their neighbours along
              fade = lane && wet && x > EDGE ? Math.exp(-(x - EDGE) / 0.3) : 1;
            return [
              x - (lane ? 0 : 0.26 * u * bump),
              lanes[lane] + (Math.floor(i / COLS) - 1) * 0.22 + (lane ? 0.5 * bump * fade : 0),
              0,
            ];
          }),
        ),
      );
      liquid.visible = liquidTag.visible = wet;
      pulseTags[0].position.set(simClamp(at[0], -4.3, 2.9), lanes[0] + 0.62, 0);
      pulseTags[1].position.set(simClamp(stopped ? EDGE : at[1], -4, 2.6), lanes[1] + 0.95, 0);
      n36Retag(pulseTags[1], stopped ? "Fades here" : "Sideways shake");
      n36Retag(endTags[0], at[0] > 4.4 ? "P arrives" : "Waiting");
      n36Retag(endTags[1], stopped ? "No S arrives" : at[1] > 4.4 ? "S arrives" : "Waiting");
      S.say(
        stopped
          ? "The wiggle dies where the liquid begins: a liquid slides and does not spring back. The push squeezes through, which is how the liquid core was found."
          : !wet && at[1] > 4.4
            ? "All solid: both waves arrive, the push wave first."
            : "Two waves leave together: the push wave (P) squeezes the rock and runs ahead. The wiggle wave (S) shakes it sideways and follows.",
      );
    };
    S.slider("Time", [0, 12, 2.5, 0.1], "", (v) => ((time = v), draw()));
    S.toggle("Liquid part", true, (on) => ((wet = on), draw()));
  },
};

// the times, in million years ago, when the Earth's magnetic field pointed the other way from today (rounded from the
// record kept in lava)
const N36_FLIPPED = [
  [0.78, 0.99],
  [1.07, 1.77],
  [1.95, 2.58],
  [3.03, 3.12],
  [3.21, 3.33],
  [3.6, 4.19],
  [4.3, 4.49],
  [4.63, 4.8],
  [4.9, 5],
];
const n36Flipped = (ago) => N36_FLIPPED.some(([from, to]) => ago >= from && ago < to);
SIMS["seafloor-stripes"] = {
  title: "The sea floor keeps a record",
  run(S) {
    const { T, scene } = S,
      [COLS, WIDE] = [70, 4.9 / 70],
      strips = new T.InstancedMesh(new T.BoxGeometry(WIDE * 1.02, 1.5, 0.1), n36Flat(T, 0xffffff), COLS * 2),
      m = new T.Matrix4(),
      colour = new T.Color(),
      fieldTag = n36Tag(S, "Field: as today", [3.5, 2.6, 0]),
      keys = [n36Tag(S, "Dark: as today", [-3.6, 0.3, 0]), n36Tag(S, "Pale: flipped", [3.6, 0.3, 0])],
      arrows = [simArrow(S, 0xffffff, 0.06), simArrow(S, 0xffffff, 0.06)];
    let ago = 0,
      speed = 4,
      ages = false;
    scene.add(strips);
    n36Box(S, [10, 1.3, 0.2], 0x7a2e1c, [0, -2.0, -0.1]);
    [-1, 1].forEach((side) => n36Box(S, [4.75, 0.55, 0.3], 0x59606e, [side * 2.63, -1.05, 0]));
    n36Add(S, new T.ConeGeometry(0.5, 1.3, 4), n36Flat(T, 0xff7a2f), [0, -1.45, 0.1]);
    n36Tag(S, "From above", [-3.7, 2.6, 0]);
    n36Tag(S, "Grey: older", [0, 0.3, 0]);
    n36Tag(S, "Ridge", [0, 2.6, 0]);
    n36Tag(S, "Plate", [-3.2, -1.05, 0.3]);
    n36Tag(S, "Plate", [3.2, -1.05, 0.3]);
    n36Tag(S, "Hot rock rises", [0, -2.2, 0.3]);
    n36Tag(S, "Cut through", [-3.9, -0.4, 0]);
    arrows[0].set(-1.3, -0.45, 0, -1.2, 0, 0);
    arrows[1].set(1.3, -0.45, 0, 1.2, 0, 0);
    n36View(S);
    const draw = () => {
      // one unit across is about 87 kilometres; a plate moving 1 centimetre a year goes 10 kilometres in a million years
      for (let i = 0; i < COLS * 2; i++) {
        const far = ((i % COLS) + 0.5) * WIDE,
          made = ago + far / (speed * 0.115);
        if (made > 5) colour.set(0x39404d);
        else if (ages) colour.set(0xff5a3c).lerp(new T.Color(0x3b6fd9), made / 5);
        else colour.set(n36Flipped(made) ? 0xf2e2b0 : 0x1f5f7a);
        strips.setMatrixAt(i, m.makeTranslation(i < COLS ? -far : far, 1.35, 0));
        strips.setColorAt(i, colour);
      }
      strips.instanceMatrix.needsUpdate = true;
      strips.instanceColor.needsUpdate = true;
      n36Retag(fieldTag, n36Flipped(ago) ? "Field: flipped" : "Field: as today");
      n36Retag(keys[0], ages ? "Red: young rock" : "Dark: as today");
      n36Retag(keys[1], ages ? "Blue: older" : "Pale: flipped");
      S.say(
        ages
          ? "The youngest rock lies at the ridge, and older rock farther out on both sides. Ships drilled the sea floor and found just this."
          : n36Flipped(ago)
            ? `${ago} million years ago the Earth's field was flipped: a compass would have pointed south. The new rock at the ridge records it.`
            : ago > 4.9
              ? "Slide towards today. New floor forms at the ridge, records the Earth's field of its day, and moves aside."
              : "Each stripe is rock that recorded the Earth's field as it cooled, and the two sides match like a mirror. Time is sped up hugely.",
      );
    };
    S.slider("Plate speed", [1, 8, 4, 0.5], " cm a year", (v) => ((speed = v), draw()));
    S.slider("Million years ago", [0, 5, 0, 0.05], "", (v) => ((ago = v), draw()));
    S.toggle("Rock ages", false, (on) => ((ages = on), draw()));
  },
};

SIMS["iron-sinks"] = {
  title: "Heavy iron sinks to the middle",
  run(S) {
    const { T } = S,
      [R, CX, CY, IRON, ALL] = [2.3, 0, 0.15, 110, 320],
      CORE = Math.sqrt(IRON / ALL),
      rnd = n36Numbers(36, ALL * 2),
      ground = n36Disc(S, R * 1.03, 0x2b2f38, [CX, CY, -0.1]),
      iron = n36Dots(S, 0xe3e9f2, 0.085, IRON),
      rock = n36Dots(S, 0xe09a55, 0.085, ALL - IRON),
      midTag = n36Tag(S, "Iron and rock mixed", [CX, CY, 0.3]),
      rimTag = n36Tag(S, "Lighter rock", [CX, CY + 1.85, 0.3]);
    let time = 35,
      heat = 100;
    n36Tag(S, "White: iron", [-4.3, 2.5, 0]);
    n36Tag(S, "Orange: rock", [4.2, 2.5, 0]);
    n36Tag(S, "Model: a slice", [4.1, -1.9, 0]);
    n36View(S);
    const draw = () => {
      const melted = simSpan(heat, 30, 80),
        sunk = simEase(time, 0, 100) * melted,
        spots = (from, to) =>
          Array.from({ length: to - from }, (_, n) => {
            const i = from + n,
              r0 = Math.sqrt(rnd[i * 2]),
              // iron ends packed in the middle, rock in the shell round it
              r1 = i < IRON ? r0 * CORE : Math.sqrt(CORE * CORE + r0 * r0 * (1 - CORE * CORE)),
              r = R * simMix(r0, r1, sunk),
              th = rnd[i * 2 + 1] * 6.283;
            return [CX + r * Math.cos(th), CY + r * Math.sin(th), 0];
          });
      iron(spots(0, IRON));
      rock(spots(IRON, ALL));
      ground.material.color.set(0x2b2f38).lerp(new T.Color(0x6e1d0c), heat / 100);
      n36Retag(midTag, sunk > 0.8 ? "Iron core" : "Iron and rock mixed");
      rimTag.visible = sunk > 0.8;
      S.say(
        melted < 0.05
          ? "A cold, solid Earth: iron and rock stay mixed, because nothing can flow."
          : sunk > 0.8
            ? "Sorted: an iron core inside and lighter rock outside. Heavy things sink in a liquid, as honey sinks under oil."
            : "The young Earth is so hot that much of it has melted. Slide the time: heavy iron sinks to the middle and light rock rises.",
      );
    };
    S.slider("Time", [0, 100, 35, 1], "", (v) => ((time = v), draw()));
    S.slider("Heat", [0, 100, 100, 5], "", (v) => ((heat = v), draw()));
  },
};

SIMS["rock-too-light"] = {
  title: "Too heavy to be only rock",
  run(S) {
    const [R, CX, CY, BASE, TALL] = [1.75, -2.7, 0.75, -2.0, 0.4],
      core = n36Disc(S, R, 0xc9d1dc, [CX, CY, 0.01]),
      coreTag = n36Tag(S, "Iron core", [CX, CY, 0.1]),
      bar = n36Box(S, [1, 1, 0.3], 0xffb347, [3.7, 0, 0]),
      barTag = n36Tag(S, "Yours: 4.5 kg", [3.7, 0, 0]),
      match = n36Tag(S, "They match!", [2.6, 2.6, 0]);
    n36Disc(S, R, 0x8a4b2a, [CX, CY, 0]);
    n36Box(S, [1, 5.5 * TALL, 0.3], 0x7fd3ff, [1.5, BASE + (5.5 * TALL) / 2, 0]);
    n36Tag(S, "Real: 5.5 kg", [1.5, BASE + 5.5 * TALL + 0.3, 0]);
    n36Tag(S, "Mass of one litre", [2.6, BASE - 0.4, 0]);
    n36Tag(S, "Rock", [CX, CY + 1.4, 0.1]);
    n36Tag(S, "Deep rock: 4.5 kg", [CX, CY - R - 0.35, 0]);
    n36Tag(S, "Deep iron: 11 kg", [CX, CY - R - 0.9, 0]);
    n36View(S);
    S.slider("Iron core", [0, 100, 0, 1], "%", (v) => {
      const share = (v / 100) ** 3, // how much of the ball the core fills
        litre = 4.5 + (11 - 4.5) * share,
        fits = Math.abs(litre - 5.5) < 0.12;
      core.scale.setScalar(Math.max(v / 100, 0.001));
      coreTag.visible = v > 22;
      bar.scale.y = litre * TALL;
      bar.position.y = BASE + (litre * TALL) / 2;
      n36Retag(barTag, `Yours: ${litre.toFixed(1)} kg`);
      barTag.position.y = BASE + litre * TALL + 0.3;
      match.visible = fits;
      S.say(
        fits
          ? "A match! A core about half-way out makes the whole Earth weigh right, and earthquake waves find the core at that same depth."
          : litre > 5.5
            ? "Too heavy now: this iron core is too big for the real Earth."
            : v < 5
              ? "An Earth of rock alone is lighter than the real Earth, which Cavendish weighed in 1798. Something heavier hides inside."
              : "Grow the iron core until a litre of your Earth weighs the same as a litre of the real one. Rounded numbers.",
      );
    });
  },
};

// the trail of the hot spot that is under Réunion today: [name, million years ago when it was made, is it land]
const N36_TRAIL = [
  ["Deccan lava", 66, true],
  ["Lakshadweep", 60],
  ["Maldives", 55],
  ["Chagos", 48],
  ["Réunion", 2],
];
SIMS["hot-spot-trail"] = {
  title: "A hot spot leaves a trail",
  run(S) {
    const { T } = S,
      [SPOT, PLATE, SEA, PACE] = [-3.5, -0.7, 0.25, 0.108],
      hills = N36_TRAIL.map(([name, , land]) => ({
        hill: land
          ? n36Box(S, [2.1, 1.25, 0.6], 0x4a4038, [0, 0, 0])
          : n36Add(S, new T.ConeGeometry(0.55, 1, 20), n36Flat(T, 0x6b5a4c)),
        fire: n36Ball(S, 0.16, 0xff4b1f, [0, 0, 0.2]),
        coral: n36Box(S, [0.6, 0.09, 0.4], 0xffd9c7, [0, SEA, 0.2]),
        tag: n36Tag(S, name, [0, 0, 0.4]),
      })),
      arrow = simArrow(S, 0xffffff, 0.06);
    n36Box(S, [10.8, 1.5, 0.3], 0x7a2e1c, [0, -2.05, -0.2]);
    n36Box(S, [10.8, 0.6, 0.4], 0x59606e, [0, PLATE - 0.3, 0]);
    n36Box(S, [10.8, SEA - PLATE, 0.5], 0x2f7fc4, [0, (SEA + PLATE) / 2, 0.1], 0.4);
    n36Box(S, [0.5, 1.5, 0.35], 0xff8a2f, [SPOT, -2.05, 0]);
    n36Tag(S, "Hot spot stays", [SPOT + 0.2, -2.3, 0.4]);
    n36Tag(S, "Plate moves north", [1.6, PLATE - 0.3, 0.4]);
    n36Tag(S, "Sea", [-4.7, -0.2, 0.4]);
    n36Tag(S, "Mantle", [3.8, -2.0, 0.4]);
    n36Tag(S, "Depth: argued", [-0.9, -2.3, 0.4]);
    n36Tag(S, "Pink: coral", [3.6, -2.55, 0.4]);
    arrow.set(3.2, PLATE - 0.3, 0.4, 1.3, 0, 0);
    n36View(S);
    S.slider("Million years ago", [0, 66, 0, 1], "", (ago) => {
      hills.forEach(({ hill, fire, coral, tag }, i) => {
        const [, made, land] = N36_TRAIL[i],
          age = made - ago,
          x = SPOT + age * PACE + (land ? 0.75 : 0),
          // a new volcano stands above the sea; an old one is worn down and sinks under it
          tall = land ? 1.25 : simMix(1.5, 0.78, simSpan(age, 2, 14));
        hill.visible = tag.visible = age >= 0;
        fire.visible = age >= 0 && age < 3;
        coral.visible = !land && age > 14;
        hill.position.set(x, PLATE + tall / 2, 0);
        if (!land) hill.scale.y = tall;
        fire.position.set(land ? SPOT : x, PLATE + tall, 0.2);
        coral.position.x = x;
        tag.position.set(x, Math.max(PLATE + tall, SEA) + 0.35 + [0, 0.8, 1.25, 1.7, 0][i], 0.4);
        n36Retag(tag, age >= 0 && age < 3 ? `${N36_TRAIL[i][0]}: erupting` : N36_TRAIL[i][0]);
      });
      S.say(
        ago > 62
          ? "About 66 million years ago India sat over the hot spot. Lava poured out and built the Deccan."
          : ago < 3
            ? "Today the hot spot is under Réunion, whose volcano still erupts; the older ones rode north with India. Simplified to one plate, with rounded ages."
            : "The plate carries each volcano away from the hot spot. It goes cold, wears down and sinks, and corals build islands on top, as at Lakshadweep.",
      );
    });
  },
};

/* ---------- food chains and food webs ---------- */
// where the energy of a meal goes, in parts of 100: [name, not taken in, heat, new body, colour]. Rounded, and they vary
const N36_EATERS = [
  ["A caterpillar", 50, 35, 15, 0x9bd66a],
  ["A chital", 55, 43, 2, 0xc58a4a],
  ["A tiger", 15, 83, 2, 0xf09a3e],
  ["A child", 8, 90, 2, 0x7fb0ff],
];
SIMS["meal-three-exits"] = {
  title: "Where the energy of a meal goes",
  run(S) {
    const food = n36Dots(S, 0xd8f08a, 0.1, 100),
      bins = [0x9c7a55, 0xff6b4a, 0x7fd3ff].map((color) => n36Dots(S, color, 0.1, 100)),
      tops = [1.75, 0.3, -1.85],
      tags = ["Not taken in: 00", "Heat: 00", "New body: 00"].map((t, i) => n36Tag(S, t, [2.7, tops[i] + 0.45, 0])),
      foodTag = n36Tag(S, "Meal: 100 parts", [-4.1, 1.5, 0]),
      body = n36Body(
        S,
        [
          [0xffffff, [0, 0, 0], [1.5, 1.1, 0.9]],
          [0xffffff, [0.75, 0.35, 0], [0.7, 0.65, 0.6]],
        ],
        [-1.6, 0.1, 0],
      ),
      nameTag = n36Tag(S, "A caterpillar", [-1.6, -0.95, 0]);
    let bites = 60,
      who = 1;
    n36Tag(S, "Model: shares vary", [-3.7, -2.3, 0]);
    n36View(S);
    const draw = () => {
      const [name, ...shares] = N36_EATERS[who],
        got = [0, 0, 0],
        lists = [[], [], []];
      // each bite goes to the exit that is furthest behind its share, so the shares hold all the way through the meal
      for (let n = 1; n <= bites; n++) {
        const to = [0, 1, 2].reduce((a, b) => (shares[b] * n - got[b] * 100 > shares[a] * n - got[a] * 100 ? b : a));
        lists[to].push([0.5 + (got[to] % 20) * 0.23, tops[to] - Math.floor(got[to] / 20) * 0.23, 0]);
        got[to]++;
      }
      bins.forEach((put, i) => put(lists[i]));
      food(Array.from({ length: 100 - bites }, (_, i) => [-5 + (i % 10) * 0.2, -1.05 + Math.floor(i / 10) * 0.2, 0]));
      body.children.forEach((part) => part.material.color.set(shares[3]));
      n36Retag(nameTag, name);
      n36Retag(foodTag, `Meal: ${100 - bites} left`);
      ["Not taken in", "Heat", "New body"].forEach((t, i) => n36Retag(tags[i], `${t}: ${got[i]}`));
      S.say(
        bites < 5
          ? "A meal of 100 equal parts of energy. Slide the bites and watch the three ways the energy goes."
          : `${name}: of 100 parts of a meal's energy, about ${shares[0]} are not taken in, ${shares[1]} leave as heat and ${shares[2]} become new body. Dung and leftovers feed beetles and fungi.`,
      );
    };
    S.slider("Bites", [0, 100, 60, 1], "", (v) => ((bites = v), draw()));
    n36Chips(S, ["Caterpillar", "Chital", "Tiger", "Child"], 1, (i) => ((who = i), draw()));
    draw();
  },
};

SIMS["otter-urchin-kelp"] = {
  title: "Sea otter, urchin, kelp",
  run(S) {
    const { T } = S,
      [FLOOR, TOP] = [-1.9, 2.15],
      rnd = n36Numbers(8, 120),
      stalks = Array.from({ length: 10 }, (_, i) =>
        n36Add(S, new T.BoxGeometry(0.16, 1, 0.1).translate(0, 0.5, 0), n36Flat(T, i % 2 ? 0x5fa83a : 0x7cc24a), [
          -4.7 + i * 0.68,
          FLOOR,
          0,
        ]),
      ),
      blades = n36Dots(S, 0x8fd45a, 0.16, 80),
      urchins = n36Dots(S, 0x9b5de5, 0.17, 34),
      fish = n36Dots(S, 0xffb347, 0.11, 12),
      otters = Array.from({ length: 6 }, (_, i) =>
        n36Body(
          S,
          [
            [0x8a5a3c, [0, 0, 0], [1.0, 0.4, 0.4]],
            [0xa8754f, [0.55, 0.1, 0], [0.4, 0.36, 0.36]],
          ],
          [-4.2 + i * 1.65, TOP - 0.2, 0.2],
        ),
      ),
      otterTag = n36Tag(S, "Sea otters: 0", [-2.6, 2.65, 0]),
      kelpTag = n36Tag(S, "Kelp", [0, 0, 0.3]),
      urchinTag = n36Tag(S, "Urchins: 00", [3.7, FLOOR + 0.75, 0.3]),
      fishTag = n36Tag(S, "Fish: 00", [3.7, 0.45, 0.3]);
    n36Box(S, [10.8, TOP - FLOOR, 0.1], 0x2f7fc4, [0, (TOP + FLOOR) / 2, -0.3], 0.45);
    n36Box(S, [10.8, 0.45, 0.6], 0x7a6248, [0, FLOOR - 0.22, 0]);
    n36Tag(S, "Alaska, 1974", [3.6, 2.65, 0]);
    n36View(S);
    S.slider("Otters", [0, 6, 4, 1], "", (n) => {
      const eaters = Math.round(30 * (1 - n / 6) ** 1.6) + 2,
        level = simClamp(1 - eaters / 30, 0.08, 1);
      otters.forEach((o, i) => (o.visible = i < n));
      stalks.forEach((s, i) => (s.scale.y = 3.8 * level * (0.8 + 0.2 * rnd[i])));
      blades(
        Array.from({ length: 80 }, (_, i) => [
          -4.7 + (i % 10) * 0.68 + (i % 2 ? 0.14 : -0.14),
          FLOOR + 0.3 + Math.floor(i / 10) * 0.42,
          0.05,
        ]).filter(([, y], i) => y < FLOOR + 3.8 * level * (0.8 + 0.2 * rnd[i % 10])),
      );
      urchins(Array.from({ length: eaters }, (_, i) => [-5 + rnd[20 + i] * 10, FLOOR + 0.15, 0.25 + (i % 3) * 0.05]));
      fish(
        Array.from({ length: Math.round(12 * level) }, (_, i) => [
          -4.6 + rnd[60 + i] * 6.2,
          FLOOR + 0.5 + rnd[80 + i] * 3 * level,
          0.2,
        ]),
      );
      n36Retag(otterTag, `Sea otters: ${n}`);
      n36Retag(urchinTag, `Urchins: ${eaters}`);
      n36Retag(fishTag, `Fish: ${Math.round(12 * level)}`);
      kelpTag.position.set(-1.6, FLOOR + Math.min(3.8 * level, 2.4) + 0.35, 0.3);
      S.say(
        n === 0
          ? "No otters: the urchins multiply and graze the kelp down to stumps. The fish lose their hiding place."
          : n >= 4
            ? "Otters eat urchins, so few urchins are left and the kelp grows tall, with fish sheltering in it. Other seas can differ."
            : "Fewer otters, more urchins, less kelp: a change among the hunters passes down three steps to the seaweed.",
      );
    });
    S.frame((dt, t) => {
      if (!S.calm) stalks.forEach((s, i) => (s.rotation.z = 0.05 * Math.sin(t * 0.9 + i)));
    });
  },
};

SIMS["dead-leaf-chain"] = {
  title: "A dead leaf starts a food chain",
  run(S) {
    const { T } = S,
      [LEAVES, EATEN, MUD] = [50, 8, -1.9],
      rnd = n36Numbers(52, LEAVES * 3 + 40),
      green = n36Dots(S, 0x6fbf4a, 0.13, LEAVES),
      brown = n36Dots(S, 0xa87442, 0.13, LEAVES),
      fuzz = n36Dots(S, 0xf4f1e8, 0.05, 40),
      grazers = n36Dots(S, 0xffa6c9, 0.06, 16),
      links = [
        [-1.55, -1.5, 0.55, 0.12],
        [-1.55, -1.8, 2.0, 0],
        [1.95, -1.65, 0.5, 0.1],
        [3.45, -1.4, 0.55, 0.4],
      ].map((line) => ({ arrow: simArrow(S, 0xffffff, 0.05), line })),
      aliveTag = n36Tag(S, "Eaten alive: 0", [-1.5, 1.75, 0]),
      pileTag = n36Tag(S, "Fallen: 00", [-2.75, -1.0, 0.3]);
    n36Box(S, [10.8, 0.45, 0.6], 0x5c4a3a, [0, MUD - 0.22, 0]);
    n36Box(S, [6.2, 1.0, 0.1], 0x2f7fc4, [2.3, MUD + 0.5, -0.2], 0.45);
    n36Box(S, [0.3, 2.4, 0.2], 0x7a5a3c, [-4.0, MUD + 1.2, -0.1]);
    n36Disc(S, 1.25, 0x2f6b3a, [-4.0, 1.3, -0.15]);
    // a caterpillar, a crab, a prawn and a heron
    n36Body(S, [[0xd9e04a, [0, 0, 0], [0.6, 0.2, 0.2]]], [-3.3, 2.2, 0.2]);
    n36Body(
      S,
      [
        [0xe2553a, [0, 0, 0], [0.6, 0.36, 0.4]],
        [0xe2553a, [-0.36, 0.2, 0], [0.24, 0.2, 0.2]],
        [0xe2553a, [0.36, 0.2, 0], [0.24, 0.2, 0.2]],
      ],
      [-0.6, MUD + 0.4, 0.2],
    );
    n36Body(S, [[0xffa07a, [0, 0, 0], [0.8, 0.26, 0.26]]], [2.95, MUD + 0.4, 0.2]);
    n36Body(
      S,
      [
        [0xe9edf2, [0, 1.25, 0], [0.9, 0.6, 0.5]],
        [0xe9edf2, [0.3, 1.8, 0], [0.16, 0.9, 0.16]],
        [0xe9edf2, [0.36, 2.25, 0], [0.3, 0.26, 0.26]],
        [0xf2c94c, [0.66, 2.2, 0], [0.5, 0.08, 0.08]],
        [0x4a4a4a, [0, 0.5, 0], [0.07, 1.1, 0.07]],
      ],
      [4.4, MUD, 0.2],
    );
    n36Tag(S, "Caterpillar", [-4.1, 2.75, 0]);
    n36Tag(S, "Mangrove", [-4.2, -0.45, 0]);
    n36Tag(S, "Crab", [-0.6, MUD + 1.0, 0.3]);
    n36Tag(S, "Tiny grazers", [1.2, MUD + 1.5, 0.3]);
    n36Tag(S, "Prawn", [2.95, MUD + 1.0, 0.3]);
    n36Tag(S, "Heron", [3.7, 0.95, 0.3]);
    n36Tag(S, "Arrow: to eater", [1.6, 2.55, 0]);
    n36View(S);
    S.slider("Time", [0, 100, 30, 1], "", (time) => {
      const up = [],
        down = [];
      let fallen = 0;
      for (let i = 0; i < LEAVES; i++) {
        const th = rnd[i * 3] * 6.283,
          from = [
            -4.0 + Math.sqrt(rnd[i * 3 + 1]) * 1.05 * Math.cos(th),
            1.3 + Math.sqrt(rnd[i * 3 + 1]) * Math.sin(th),
          ];
        if (i < EATEN) {
          // eaten alive on the tree: the leaf gets smaller and is gone
          const left = 1 - simSpan(time, 2 + i * 2, 6 + i * 2);
          if (left > 0) up.push([...from, 0.1, left]);
          continue;
        }
        const fall = simSpan(time, 14 + (i - EATEN) * 0.7, 20 + (i - EATEN) * 0.7),
          to = [-3.4 + rnd[i * 3 + 2] * 1.7, MUD + 0.12 + (i % 3) * 0.14];
        if (fall >= 1) fallen++;
        (fall >= 1 ? down : up).push([simMix(from[0], to[0], fall), simMix(from[1], to[1], fall * fall), 0.1]);
      }
      green(up);
      brown(down);
      // fungi and bacteria grow as a thin coat on the fallen leaves, then tiny animals graze on the coat
      fuzz(
        Array.from({ length: Math.round(40 * simSpan(time, 50, 66)) }, (_, i) => [
          -3.4 + rnd[150 + i] * 1.7,
          MUD + 0.2 + (i % 3) * 0.14,
          0.25,
        ]),
      );
      grazers(
        Array.from({ length: Math.round(16 * simSpan(time, 62, 76)) }, (_, i) => [
          0.65 + (i % 8) * 0.16,
          MUD + 0.2 + Math.floor(i / 8) * 0.18,
          0.25,
        ]),
      );
      links.forEach(({ arrow, line }, i) =>
        arrow.set(line[0], line[1], 0.3, ...(time >= 48 + i * 12 ? [line[2], line[3], 0] : [0, 0, 0])),
      );
      n36Retag(aliveTag, `Eaten alive: ${Math.min(EATEN, Math.floor(Math.max(0, time - 2) / 2))}`);
      n36Retag(pileTag, time > 55 ? "Fungi on leaves" : `Fallen: ${fallen}`);
      S.say(
        time < 14
          ? "Fifty leaves on a mangrove tree. Caterpillars eat a few alive: in a forest, fewer than one leaf in five."
          : time < 48
            ? "The rest fall. Most leaves are never eaten alive, so most of a forest's food starts as dead leaves."
            : time < 72
              ? "Crabs pull the leaves into burrows. Fungi and bacteria soften them and grow on them as a thin coat."
              : "Tiny animals graze the coat, prawns eat them, and a heron eats the prawn. A dead leaf is the start of another chain.",
      );
    });
    n36Add(S, new T.BoxGeometry(0.5, 0.3, 0.3), n36Flat(T, 0x2a2118), [-1.2, MUD + 0.05, 0.1]);
  },
};

SIMS["mautam-rat-boom"] = {
  title: "Bamboo fruit, rats and owls",
  run(S) {
    const { T } = S,
      GROUND = -1.9,
      rnd = n36Numbers(48, 700),
      fruit = n36Dots(S, 0xe8e36a, 0.1, 45),
      rats = n36Dots(S, 0xb9b3ad, 0.075, 200),
      rice = n36Dots(S, 0xf2d24b, 0.11, 60),
      owls = n36Dots(S, 0xb388eb, 0.2, 10),
      ratTag = n36Tag(S, "Rats: 000", [-0.2, -0.75, 0.3]),
      owlTag = n36Tag(S, "Owls, snakes: 00", [2.9, 2.6, 0]),
      riceTag = n36Tag(S, "Rice left: 100%", [2.9, 0.1, 0]),
      fruitTag = n36Tag(S, "Bamboo fruit", [-3, 2.6, 0]);
    for (let i = 0; i < 9; i++)
      n36Add(S, new T.BoxGeometry(0.14, 3.7, 0.1), n36Flat(T, i % 2 ? 0x4f9a3a : 0x6fb84a), [
        -5 + i * 0.52,
        GROUND + 1.85,
        -0.1,
      ]);
    n36Box(S, [10.8, 0.45, 0.6], 0x5c4a3a, [0, GROUND - 0.22, 0]);
    n36Box(S, [4.6, 0.5, 0.1], 0x3f6b2a, [2.9, GROUND + 0.25, -0.15]);
    n36Tag(S, "Model numbers", [-3.6, GROUND - 0.45, 0.4]);
    n36View(S);
    S.slider("Month", [0, 36, 8, 1], "", (m) => {
      const fruiting = simEase(m, 0, 4) * (1 - simEase(m, 11, 15)),
        ratCount = Math.round(12 + 188 * simEase(m, 3, 13) * (1 - 0.94 * simEase(m, 17, 27))),
        hunters = Math.round(4 + 6 * simEase(m, 9, 22) - 5 * simEase(m, 26, 36)),
        moved = simEase(m, 12.5, 16.5),
        left = Math.round(100 - 85 * simEase(m, 13.5, 20));
      fruit(
        Array.from({ length: Math.round(45 * fruiting) }, (_, i) => [
          -5 + (i % 9) * 0.52 + 0.12,
          GROUND + 1.3 + rnd[i] * 2.2,
          0.05,
        ]),
      );
      rats(
        Array.from({ length: ratCount }, (_, i) => [
          i / 200 < moved ? 0.7 + rnd[100 + i] * 4.4 : -5.1 + rnd[100 + i] * 4.6,
          GROUND + 0.08 + rnd[300 + i] * 0.75,
          0.3,
        ]),
      );
      rice(
        Array.from({ length: Math.round(0.6 * left) }, (_, i) => [
          0.75 + (i % 20) * 0.225,
          GROUND + 0.62 + (i % 3) * 0.2,
          0,
        ]),
      );
      owls(Array.from({ length: hunters }, (_, i) => [0.8 + i * 0.46, 1.9 - (i % 2) * 0.4, 0]));
      n36Retag(ratTag, `Rats: ${ratCount}`);
      ratTag.position.set(simMix(-2.7, 2.9, moved), -0.6, 0.3);
      n36Retag(fruitTag, fruiting > 0.05 ? "Bamboo fruit" : "Bamboo: no fruit");
      n36Retag(owlTag, `Owls, snakes: ${hunters}`);
      n36Retag(riceTag, `Rice left: ${left}%`);
      S.say(
        m < 3
          ? "About once in 48 years the bamboo of Mizoram fruits all together. A feast begins for the rats."
          : m < 12
            ? "Rats multiply fast on the fruit. Owls and snakes have young slowly, so the hunters rise late."
            : m < 18
              ? "The fruit is finished, and the crowd of rats turns to the rice fields. People in Mizoram call this mautam."
              : m < 28
                ? "With little food left, the rats crash. The hunters, who rose late, now find few rats."
                : "Numbers settle again. Eaters follow their food late, so numbers swing up and down.",
      );
    });
  },
};

SIMS["atoms-round-energy-through"] = {
  title: "Atoms go round, energy goes through",
  run(S) {
    const { T } = S,
      [CX, CY, R] = [0.5, 0.25, 2.0],
      spot = (turn) => [CX + R * Math.cos(turn * 6.283), CY + R * Math.sin(turn * 6.283)],
      // air at the top, then round to the plant, the chital and the fungi
      homes = [0.25, 0.5, 0.75, 1].map(spot),
      atoms = n36Dots(S, 0x5eead4, 0.11, 12),
      light = n36Dots(S, 0xffe066, 0.11, 10),
      heat = n36Dots(S, 0xff6b4a, 0.13, 12),
      arrows = [0.375, 0.875].map(() => simArrow(S, 0x5eead4, 0.05)),
      lightTag = n36Tag(S, "Light in", [-2.7, 2.05, 0]);
    let sun = 70,
      turned = 0,
      last = 0;
    n36Add(S, new T.RingGeometry(R - 0.03, R + 0.03, 64), n36Flat(T, 0x35507a), [CX, CY, -0.1]);
    n36Ball(S, 0.5, 0xffd23f, [-4.5, 2.1, 0]);
    n36Body(
      S,
      [
        [0xdfe8f5, [-0.25, 0, 0], [0.7, 0.45, 0.3]],
        [0xdfe8f5, [0.25, 0.05, 0], [0.8, 0.55, 0.3]],
      ],
      [homes[0][0], homes[0][1], 0],
      1.4,
    );
    n36Body(
      S,
      [
        [0x7a5a3c, [0, -0.3, 0], [0.16, 0.6, 0.16]],
        [0x4fae4a, [0, 0.2, 0], [0.9, 0.8, 0.5]],
      ],
      [homes[1][0], homes[1][1], 0],
      1.4,
    );
    n36Body(
      S,
      [
        [0xc58a4a, [0, 0, 0], [1.0, 0.5, 0.4]],
        [0xc58a4a, [0.5, 0.3, 0], [0.36, 0.34, 0.3]],
      ],
      [homes[2][0], homes[2][1], 0],
      1.4,
    );
    n36Body(
      S,
      [
        [0xf2e6d0, [0, -0.15, 0], [0.2, 0.5, 0.2]],
        [0xd9695a, [0, 0.2, 0], [0.8, 0.36, 0.5]],
      ],
      [homes[3][0], homes[3][1], 0],
      1.4,
    );
    n36Tag(S, "Sun", [-4.5, 1.3, 0]);
    n36Tag(S, "Air", [homes[0][0] + 1.15, homes[0][1] + 0.35, 0.3]);
    n36Tag(S, "Plant", [homes[1][0] + 0.75, homes[1][1] - 0.75, 0.3]);
    n36Tag(S, "Chital", [homes[2][0] + 1.35, homes[2][1] - 0.35, 0.3]);
    n36Tag(S, "Fungi", [homes[3][0] - 0.75, homes[3][1] - 0.7, 0.3]);
    n36Tag(S, "Carbon atoms", [CX, CY + 0.25, 0.3]);
    n36Tag(S, "go round", [CX, CY - 0.25, 0.3]);
    n36Tag(S, "Heat out", [4.5, 1.6, 0]);
    n36Tag(S, "Heat out", [-4.1, -0.6, 0]);
    n36Tag(S, "Model: one loop", [-3.7, -2.4, 0]);
    arrows.forEach((arrow, i) => {
      const [x, y] = spot([0.375, 0.875][i]),
        [x2, y2] = spot([0.375, 0.875][i] + 0.02);
      arrow.set(x, y, 0.2, (x2 - x) * 2.6, (y2 - y) * 2.6, 0);
    });
    n36View(S);
    const draw = () => {
      const lit = Math.round(sun / 10);
      atoms(Array.from({ length: 12 }, (_, j) => [...spot(0.25 + turned + j / 12), 0.15]));
      // light comes from the Sun to the plant; heat leaves the plant, the chital and the fungi and does not come back
      light(
        Array.from({ length: lit }, (_, j) => {
          const u = (((turned * 4 + j / lit) % 1) + 1) % 1;
          return [simMix(-4.1, homes[1][0] - 0.5, u), simMix(1.9, homes[1][1] + 0.45, u), 0.15];
        }),
      );
      heat(
        sun
          ? Array.from({ length: 12 }, (_, j) => {
              const [x, y] = homes[1 + (j % 3)],
                u = (((turned * 3 + j / 12) % 1) + 1) % 1,
                out = 0.6 + u * 1.5;
              return [x + ((x - CX) / R) * out, y + ((y - CY) / R) * out + 0.3 * u, 0.15, 1 - 0.6 * u];
            })
          : [],
      );
      lightTag.visible = lit > 0;
      S.say(
        sun
          ? "The same carbon atoms go round and round. Energy does not: it comes in as light and leaves every living being as heat."
          : "No sunlight: every atom is still here, but nothing moves them on. Life runs on energy that keeps arriving.",
      );
    };
    // the atoms go round faster in strong light, and stop without any
    S.slider("Time", [0, 100, 0, 1], "", (v) => ((turned += ((v - last) / 100) * (sun / 70)), (last = v), draw()));
    S.slider("Sunlight", [0, 100, 70, 10], "%", (v) => ((sun = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      turned += dt * 0.05 * (sun / 70);
      draw();
    });
  },
};

// the ten beings of the Two Webs Test (sci.ecology.food-chains L5): [name, across, up, colour], then who eats whom in the
// narrow web and in the wide web, as [eater, foods…] by their place in the list
const N36_WEB = [
  ["Grass", -4.3, 1.9, 0x7cc24a],
  ["Shrubs", -4.3, 0, 0x4f9a3a],
  ["Fig tree", -4.3, -1.9, 0x2f8f5a],
  ["Grasshopper", -1.5, 2.2, 0xd9e04a],
  ["Hare", -1.5, 0.75, 0xd9b38c],
  ["Chital", -1.5, -0.7, 0xc58a4a],
  ["Langur", -1.5, -2.15, 0xb9b3ad],
  ["Peafowl", 1.3, 1.6, 0x3f7fe0],
  ["Dhole", 4.1, 0.9, 0xe2703a],
  ["Leopard", 4.1, -1.0, 0xf2c94c],
];
const N36_LINKS = [
  [
    [3, 0],
    [4, 0],
    [5, 1],
    [6, 2],
    [7, 3],
    [8, 4],
    [9, 5],
  ],
  [
    [3, 0, 1],
    [4, 0, 1],
    [5, 0, 1, 2],
    [6, 1, 2],
    [7, 0, 2, 3],
    [8, 4, 5],
    [9, 4, 5, 6, 7],
  ],
];
SIMS["narrow-wide-web"] = {
  title: "Two webs: which one holds?",
  run(S) {
    const balls = N36_WEB.map(([, x, y, color]) => n36Ball(S, 0.3, color, [x, y, 0])),
      arrows = Array.from({ length: 18 }, () => simArrow(S, 0xc9d4ee, 0.03)),
      leftTag = n36Tag(S, "Left: 10 of 10", [3.7, 2.6, 0]),
      goneTag = n36Tag(S, "Gone: Grasshopper", [3.7, 1.9, 0]);
    let wide = 0,
      gone = 1;
    N36_WEB.forEach(([name, x, y]) => n36Tag(S, name, [x, y - 0.52, 0]));
    n36Tag(S, "Fungi eat all who die", [1.3, -2.5, 0]);
    n36View(S);
    const draw = () => {
      const alive = N36_WEB.map((_, i) => i !== gone - 1);
      // an eater whose foods are all gone goes hungry, and then so may the ones who eat her
      for (let pass = 0; pass < 4; pass++)
        N36_LINKS[wide].forEach(([eater, ...foods]) => (alive[eater] &&= foods.some((f) => alive[f])));
      let n = 0;
      N36_LINKS[wide].forEach(([eater, ...foods]) =>
        foods.forEach((f) => {
          const [, x1, y1] = N36_WEB[f],
            [, x2, y2] = N36_WEB[eater],
            len = Math.hypot(x2 - x1, y2 - y1),
            k = alive[f] && alive[eater] ? (len - 0.75) / len : 0;
          arrows[n++].set(
            x1 + ((x2 - x1) * 0.38) / len,
            y1 + ((y2 - y1) * 0.38) / len,
            -0.05,
            (x2 - x1) * k,
            (y2 - y1) * k,
            0,
          );
        }),
      );
      for (; n < 18; n++) arrows[n].set(0, 0, 0, 0, 0, 0);
      balls.forEach((ball, i) => {
        ball.visible = i !== gone - 1;
        ball.material.color.set(alive[i] ? N36_WEB[i][3] : 0x4a4f5a);
        ball.scale.setScalar(alive[i] ? 1 : 0.6);
      });
      const left = alive.filter(Boolean).length,
        hungry = 10 - left - (gone ? 1 : 0);
      n36Retag(leftTag, `Left: ${left} of 10`);
      n36Retag(goneTag, gone ? `Gone: ${N36_WEB[gone - 1][0]}` : "Nobody gone");
      S.say(
        !gone
          ? `Arrows point from food to eater; real webs are far bigger. In the ${wide ? "wide web most eaters have several foods" : "narrow web every eater has one food"}: take a being away.`
          : `Without the ${N36_WEB[gone - 1][0].toLowerCase()}, ${hungry || "no"} other${hungry === 1 ? "" : "s"} go${hungry === 1 ? "es" : ""} hungry (grey) in the ${wide ? "wide" : "narrow"} web${wide && !hungry ? ": eaters with several foods can switch" : ""}. The model follows hunger only.`,
      );
    };
    S.slider("Take away", [0, 10, 1, 1], "", (v) => ((gone = v), draw()));
    n36Chips(S, ["Narrow web", "Wide web"], 0, (i) => ((wide = i), draw()));
    draw();
  },
};

/* ---------- the family tree of life ---------- */
// eight features of a shark, a dolphin and a cow (sci.evolution.family-tree-of-life L5): the first six are shared by the
// dolphin and the cow (lungs, milk, hair, three ear bones, a warm body, arm bones), the last two by the dolphin and the
// shark (a fish shape, a life in the sea). Each tree: the two sisters, then the third
const N36_TREES = [
  ["Dolphin", "Cow", "Shark"],
  ["Dolphin", "Shark", "Cow"],
  ["Shark", "Cow", "Dolphin"],
];
SIMS["fewest-changes"] = {
  title: "Which tree needs the fewest changes?",
  run(S) {
    const TIPS = [
        [-3.2, 1.5],
        [0.2, 1.5],
        [3.6, 1.5],
      ],
      FORK = [-1.5, -0.2],
      ROOT = [0.4, -1.9],
      rods = [0, 1, 2, 3].map(() => n36Rod(S, 0xd8dee9, 0.06)),
      body = n36Dots(S, 0xffa94d, 0.13, 12),
      shape = n36Dots(S, 0x6fc3ff, 0.13, 4),
      names = TIPS.map(([x, y]) => n36Tag(S, "Dolphin", [x, y + 0.75, 0])),
      beings = TIPS.map(([x, y]) => n36Ball(S, 0.3, 0xffffff, [x, y + 0.2, 0])),
      count = n36Tag(S, "Changes: 10", [3.5, -0.9, 0]);
    let tree = 0,
      few = false;
    n36Tag(S, "Orange: 6 body clues", [-3.5, -1.7, 0]);
    n36Tag(S, "Blue: 2 shape clues", [-3.55, -2.25, 0]);
    n36Tag(S, "Sisters", [FORK[0] - 0.95, FORK[1] + 0.05, 0]);
    n36Tag(S, "Older", [ROOT[0] + 0.9, ROOT[1], 0]);
    n36View(S);
    const draw = () => {
      const order = N36_TREES[tree],
        // the branch each animal has to herself, and the branch the two sisters share
        own = [
          [TIPS[0], FORK],
          [TIPS[1], FORK],
          [TIPS[2], ROOT],
        ],
        stem = [FORK, ROOT],
        marks = [[], []],
        used = new Map(),
        // a mark for one change, set along a branch behind the marks already there
        mark = (kind, [a, b]) => {
          const n = used.get(a) || 0,
            u = 0.22 + n * 0.11;
          used.set(a, n + 1);
          marks[kind].push([simMix(a[0], b[0], u), simMix(a[1], b[1], u), 0.1]);
        };
      let changes = 0;
      // a feature that two sisters share appeared once, on their shared branch; otherwise it took two changes
      for (let f = few ? 6 : 0; f < 8; f++) {
        const owners = (f < 6 ? ["Dolphin", "Cow"] : ["Dolphin", "Shark"]).map((name) => order.indexOf(name));
        if (!owners.includes(2)) mark(+(f >= 6), stem), changes++;
        else owners.forEach((who) => (mark(+(f >= 6), own[who]), changes++));
      }
      own.forEach(([a, b], i) => rods[i]([...a, 0], [...b, 0]));
      rods[3]([...FORK, 0], [...ROOT, 0]);
      body(marks[0]);
      shape(marks[1]);
      order.forEach((name, i) => {
        n36Retag(names[i], name);
        beings[i].material.color.set({ Dolphin: 0x8fb8d9, Cow: 0xe9d8c0, Shark: 0x7d8a99 }[name]);
      });
      n36Retag(count, `Changes: ${changes}`);
      const best = few ? tree === 1 : tree === 0;
      S.say(
        few
          ? `With only the fish shape and the sea as clues, this tree needs ${changes} changes${best ? ", the fewest: now the shark looks like the sister. Two clues are too few, for lookalikes can fool us." : ". Try the other trees."}`
          : `Each dot is one change, and this tree needs ${changes}. ${best ? "That is the fewest, so scientists try it first: the fish shape appeared twice, a lookalike." : "Here milk, lungs and hair would each have to appear twice: try another tree."}`,
      );
    };
    S.slider("Tree", [1, 3, 1, 1], "", (v) => ((tree = v - 1), draw()));
    S.toggle("Shape clues only", false, (on) => ((few = on), draw()));
  },
};

// when the lines of four kitchen plants split, in million years ago (middle values, TimeTree; each has a range of a few
// million years): [name, up, where the line joins the rest, colour]
const N36_PLANTS = [
  ["Tomato", 2.0, 8.5, 0xe5484d],
  ["Potato", 1.0, 8.5, 0xd9b38c],
  ["Brinjal", -0.1, 15.8, 0x9b5de5],
  ["Chilli", -1.2, 21, 0x5fbf4a],
];
SIMS["brinjal-ruler"] = {
  title: "The brinjal family on a ruler",
  run(S) {
    const { T } = S,
      [TODAY, UNIT] = [3.3, 0.36],
      x = (ago) => TODAY - ago * UNIT,
      // the forks: [million years ago, from up, to up]
      forks = [
        [8.5, 2.0, 1.0],
        [15.8, 1.5, -0.1],
        [21, 0.7, -1.2],
      ],
      line = (a, b, color) => S.scene.add(simRod(T, a, b, 0.07, simMat(T, color, 0.6))),
      marker = n36Box(S, [0.06, 4.3, 0.05], 0xffffff, [0, 0.35, 0.2]),
      spans = forks.map(([ago, a, b]) =>
        n36Box(S, [5 * UNIT, 0.14, 0.05], 0xffe066, [x(ago), (a + b) / 2, 0.15], 0.75),
      ),
      linesTag = n36Tag(S, "4 lines", [0, 2.7, 0.3]);
    N36_PLANTS.forEach(([name, y, joins, color]) => {
      line([x(joins), y, 0], [TODAY, y, 0], color);
      n36Ball(S, 0.22, color, [TODAY + 0.25, y, 0]);
      n36Tag(S, name, [TODAY + 1.25, y, 0.3]);
    });
    forks.forEach(([ago, a, b], i) => {
      line([x(ago), a, 0], [x(ago), b, 0], 0xd8dee9);
      line([x(ago), (a + b) / 2, 0], [x(i < 2 ? forks[i + 1][0] : 23.5), (a + b) / 2, 0], 0xd8dee9);
    });
    // the ruler: a mark for every million years, a longer one for every five
    n36Box(S, [24 * UNIT, 0.5, 0.1], 0xf2e2b0, [x(12), -2.15, 0]);
    for (let ago = 0; ago <= 24; ago++)
      n36Box(S, [0.03, ago % 5 ? 0.16 : 0.3, 0.12], 0x3a2f1f, [x(ago), -1.9 - (ago % 5 ? 0.08 : 0.15), 0.02]);
    n36Tag(S, "Today", [x(0), -2.65, 0]);
    n36Tag(S, "10", [x(10), -2.65, 0]);
    n36Tag(S, "20 million years ago", [x(19.2), -2.65, 0]);
    n36View(S);
    const draw = (ago, ranges) => {
      const lines = 1 + forks.filter(([at]) => at > ago).length;
      marker.position.x = x(ago);
      linesTag.position.x = simClamp(x(ago), -4.3, 2.3);
      n36Retag(linesTag, lines === 1 ? "1 line" : `${lines} lines`);
      spans.forEach((span) => (span.visible = ranges));
      S.say(
        ranges
          ? "Each fork is a best estimate. The yellow bars show the range: a few million years either way."
          : ago < 8.5
            ? "Today there are four lines. Slide back in time: one small mark on the ruler is one million years."
            : ago < 15.8
              ? "8.5 million years back, the tomato and the potato lines join. The potato is the tomato's closest relative here."
              : ago < 21
                ? "15.8 million years back the brinjal line joins. The brinjal is equally close to the tomato and to the potato."
                : "21 million years back all four are one line. On this ruler, your own fork with a tomato lies 14.5 metres further left.",
      );
    };
    let ago = 0,
      ranges = false;
    S.slider("Million years ago", [0, 23, 0, 0.5], "", (v) => ((ago = v), draw(ago, ranges)));
    S.toggle("Ranges", false, (on) => ((ranges = on), draw(ago, ranges)));
  },
};

SIMS["fast-slow-gene"] = {
  title: "Fast gene, slow gene",
  run(S) {
    const [CELLS, WIDE, ROUNDS] = [12, 0.8, 48],
      rnd = n36Numbers(36, ROUNDS * 4),
      // the dice: in each round the fast gene changes on a 3, 4, 5 or 6 and the slow gene only on a 6, and a chit picks
      // which of the twelve places is hit
      hits = [2 / 3, 1 / 6].map((chance, gene) =>
        Array.from({ length: ROUNDS }, (_, r) =>
          rnd[r * 4 + gene * 2] < chance ? Math.floor(rnd[r * 4 + gene * 2 + 1] * CELLS) : -1,
        ),
      ),
      ups = [1.2, -1.2],
      cells = ups.map((y) =>
        Array.from({ length: CELLS }, (_, i) =>
          n36Box(S, [WIDE * 0.9, WIDE * 0.9, 0.1], 0x39404d, [(i - 5.5) * WIDE, y, 0]),
        ),
      ),
      extra = n36Dots(S, 0xb9c2d0, 0.09, ROUNDS * 2),
      tags = ups.map((y) => n36Tag(S, "Seen 00, real hits 00", [1.6, y - 0.75, 0]));
    n36Tag(S, "Fast gene", [-3.6, ups[0] - 0.75, 0]);
    n36Tag(S, "Slow gene", [-3.6, ups[1] - 0.75, 0]);
    n36Tag(S, "Grey dots: hidden hits", [0, -2.6, 0]);
    n36View(S);
    S.slider("Rounds", [0, ROUNDS, 12, 1], "", (rounds) => {
      const dots = [],
        seen = hits.map((list, gene) => {
          const times = Array(CELLS).fill(0);
          list.slice(0, rounds).forEach((cell) => cell >= 0 && times[cell]++);
          times.forEach((n, i) => {
            cells[gene][i].material.color.set(n ? (gene ? 0x6fc3ff : 0xffa94d) : 0x39404d);
            // a place that is hit again looks the same as before: those hits are hidden
            for (let k = 1; k < n; k++) dots.push([(i - 5.5) * WIDE, ups[gene] + 0.35 + k * 0.21, 0.1]);
          });
          const all = times.reduce((a, b) => a + b, 0),
            show = times.filter(Boolean).length;
          n36Retag(tags[gene], `Seen ${show}, real hits ${all}`);
          return show;
        });
      extra(dots);
      S.say(
        rounds < 3
          ? "Two genes of 12 letters each: chance changes the fast gene often and the slow gene rarely. Slide the rounds."
          : rounds <= 16
            ? `After ${rounds} rounds the fast gene shows ${seen[0]} changes and the slow gene only ${seen[1]}. For a short time, the fast gene is the better clock.`
            : `The fast gene is filling up: new hits land on places already changed, so its count stops growing. The slow gene still counts steadily, so scientists pick the gene to suit the question.`,
      );
    });
  },
};

// genes that passed sideways between branches (sci.evolution.family-tree-of-life L4): [from which tip's branch (-1 the
// bacteria's shared branch, -2 viruses, who are not on the tree), to which (6 is the branch that plants, fungi and animals
// share), what happened]
const N36_SIDEWAYS = [
  [
    0,
    1,
    "One bacterium hands a small loop of DNA to a neighbour of another kind. This is how resisting a medicine can spread.",
  ],
  [
    -1,
    6,
    "A bacterium moved into a bigger cell and stayed, as the power-making part of our cells. Lynn Margulis said so in 1967, and was turned down many times.",
  ],
  [1, 3, "A blue-green bacterium was taken in by a cell and became the green, sunlight-catching part of plants."],
  [
    -2,
    5,
    "Viruses entered the DNA of animals long ago and stayed: about 8 of every 100 letters of human DNA came this way.",
  ],
  [3, 5, "A sea slug who eats green algae keeps their sunlight-catching parts working inside her own body for months."],
];
SIMS["sideways-genes"] = {
  title: "A tree or a web?",
  run(S) {
    const { T, scene } = S,
      [CX, CY] = [0, 0.1],
      at = (r, deg) => [CX + r * Math.cos(deg * DEG), CY + r * Math.sin(deg * DEG), 0],
      branch = (a, b) => scene.add(simRod(T, a, b, 0.06, simMat(T, 0xd8dee9, 0.6))),
      part = (a, b, k) => [simMix(a[0], b[0], k), simMix(a[1], b[1], k), 0.15],
      // the forks of the tree, from the root outwards
      bacteria = at(1.2, 150),
      others = at(0.55, 320),
      nucleus = at(1.15, 350),
      cousins = at(1.75, 30),
      tips = [
        ["Gut bacteria", 118, bacteria, 0xffa94d],
        ["Blue-green bacteria", 180, bacteria, 0x4fd1c5],
        ["Archaea", 262, others, 0xe58fb1],
        ["Plants", 318, nucleus, 0x6fbf4a],
        ["Fungi", 8, cousins, 0xd9695a],
        ["Animals", 55, cousins, 0x7fb0ff],
      ],
      // a place on a branch for a gene to leave from or arrive at
      place = (which) =>
        which === -2
          ? [4.3, -1.55, 0.15]
          : which === -1
            ? part([CX, CY], bacteria, 0.6)
            : which === 6
              ? part(others, nucleus, 0.5)
              : part(tips[which][2], at(2.45, tips[which][1]), which === 3 ? 0.45 : 0.7),
      jumps = N36_SIDEWAYS.map(([from, to], i) => {
        const a = place(from),
          b = place(to),
          bow = [
            (a[0] + b[0]) / 2 + (b[1] - a[1]) * 0.2,
            (a[1] + b[1]) / 2 - (b[0] - a[0]) * (i === 2 ? -0.35 : 0.2),
            0.15,
          ],
          tube = simTube(T, [a, bow, b], 0.05, n36Flat(T, 0xffe066)),
          head = n36Ball(S, 0.13, 0xffe066, b);
        scene.add(tube);
        return [tube, head];
      });
    [bacteria, others].forEach((fork) => branch([CX, CY, 0], fork));
    [nucleus, cousins].forEach((fork, i) => branch(i ? nucleus : others, fork));
    tips.forEach(([name, deg, fork, color]) => {
      const tip = at(2.45, deg),
        out = at(2.95, deg);
      branch(fork, tip);
      n36Ball(S, 0.2, color, tip);
      // the name sits just beyond the tip, moved sideways by half its own width (a long name on the left sits above)
      n36Tag(
        S,
        name,
        deg === 180
          ? [tip[0] - 0.75, tip[1] + 0.45, 0.2]
          : [out[0] + Math.cos(deg * DEG) * name.length * 0.085, out[1], 0.2],
      );
    });
    const argued = n36Tag(S, "Tree or web? Argued", [3.9, 1.55, 0.2]);
    n36Tag(S, "Root: not sure", [CX - 1.15, CY - 0.85, 0.2]);
    n36Tag(S, "Viruses", [4.4, -1.95, 0.2]);
    n36Tag(S, "Yellow: gene moves", [-3.8, -2.5, 0.2]);
    n36Tag(S, "Ball: gene arrives", [-3.9, -1.95, 0.2]);
    n36View(S);
    S.slider("Sideways moves", [0, 5, 2, 1], "", (n) => {
      jumps.forEach((parts, i) => parts.forEach((piece) => (piece.visible = i < n)));
      argued.visible = n > 2;
      S.say(
        n
          ? N36_SIDEWAYS[n - 1][2]
          : "A tree: genes pass only from parent to young, so branches split and never join. Add sideways moves.",
      );
    });
  },
};
